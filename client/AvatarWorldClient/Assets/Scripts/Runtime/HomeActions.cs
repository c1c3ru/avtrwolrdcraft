using System;
using System.Collections.Generic;
using System.IO;
using AvatarWorld.Core.Avatar;
using AvatarWorld.Core.Economy;
using AvatarWorld.Core.Localization;
using UnityEngine;
using UnityEngine.UI;

namespace AvatarWorld.Runtime
{
    /// <summary>Navegacao e estado local da Home, sem dependencias de servicos online.</summary>
    public sealed class HomeActions : MonoBehaviour
    {
        const string SoundKey = "home.sound.enabled";
        const string SfxKey = "home.sfx.enabled";
        const string MusicKey = "home.music.enabled";
        const string LanguageKey = "home.language";
        readonly List<Button> boundButtons = new List<Button>();
        GameObject panel;
        RectTransform content;
        SaveStore saves;
        PlayerState state;
        Font font;
        readonly List<Canvas> homeCanvases = new List<Canvas>();
        GameObject settingsMenu;
        GameObject languagesPanel;
        Text backLabel;
        bool inGameplay;
        public string CurrentPage { get; private set; }
        public int BoundButtonCount => boundButtons.Count;

        Action play;
        Action<int> starterPack;
        Action openStore;
        Action openAvatarPass;
        Action openCatalogs;
        /// <summary>Instante (UTC) usado para decidir o drop vigente (injetavel em teste).</summary>
        public Func<DateTime> Today = () => DateTime.UtcNow;
        public readonly List<string> PendingButtons = new List<string>();

        public void Initialize(IReadOnlyList<GameObject> objects, SaveStore saveStore,
            PlayerState sharedState, Action openPlay, Action<int> openStarterPack = null,
            Action openStoreScreen = null, Action openAvatarPassScreen = null, Action openCatalogScreen = null)
        {
            openStore = openStoreScreen;
            openAvatarPass = openAvatarPassScreen;
            openCatalogs = openCatalogScreen;
            starterPack = openStarterPack;
            saves = saveStore ?? throw new ArgumentNullException(nameof(saveStore));
            state = sharedState ?? throw new ArgumentNullException(nameof(sharedState));
            play = openPlay ?? throw new ArgumentNullException(nameof(openPlay));
            font = Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf");
            foreach (var go in objects)
            {
                var canvas = go.GetComponent<Canvas>();
                if (canvas != null && canvas.isRootCanvas) homeCanvases.Add(canvas);
            }
            if (!PlayerPrefs.HasKey(SfxKey) && PlayerPrefs.HasKey(SoundKey))
            {
                int legacyEnabled = PlayerPrefs.GetInt(SoundKey, 1);
                PlayerPrefs.SetInt(SfxKey, legacyEnabled);
                PlayerPrefs.SetInt(MusicKey, legacyEnabled);
                PlayerPrefs.Save();
            }
            if (Loc.TryParse(PlayerPrefs.GetString(LanguageKey, ""), out var savedLanguage)) Loc.Current = savedLanguage;
            UiSound.SetMuted(PlayerPrefs.GetInt(SfxKey, 1) == 0);
            BackgroundMusic.SetMuted(PlayerPrefs.GetInt(MusicKey, 1) == 0);
            BuildPanel();
            foreach (var go in objects)
            {
                if (go.name == "MultiplayerCanvas" || go.name == "MultiplayerClickBlocker" ||
                    go.name == "SignedUserButton " || go.name == "NotSignedUserButton" ||
                    go.name == "SettingsMenu" || go.name == "UserMenu") go.SetActive(false);
                if (go.name == "SettingsMenu") settingsMenu = go;
                if (go.name == "ChatLanguagesPanel") languagesPanel = go;
                var button = go.GetComponent<Button>();
                if (button == null) continue;
                string action = go.name.Trim();
                // Preserva os listeners existentes, inclusive o som de clique.
                switch (action)
                {
                    case "PlayButton":
                    case "SettingsButton":
                    case "AccountButton":
                    case "AchievementsAppWidget":
                        button.onClick.AddListener(() => Open(action));
                        boundButtons.Add(button);
                        break;
                    case "ShopButton":
                        // Loja com a moldura do original; compra so com moedas (sem dinheiro real).
                        if (openStore == null) goto default;
                        button.onClick.AddListener(() => Open(action));
                        boundButtons.Add(button);
                        break;
                    case "SFX":
                    case "Music":
                        // Botoes do SettingsMenu original: liga/desliga com os icones On/Off do proprio menu.
                        bool isSfx = action == "SFX";
                        button.onClick.AddListener(() => ToggleSound(isSfx));
                        boundButtons.Add(button);
                        break;
                    case "AvatarPassButton":
                    case "AvatarPassButton_Small":
                        // No original abre a compra da assinatura (IAP); aqui abre a loja no Passe de Avatar, pago com moedas dos desafios.
                        if (openAvatarPass == null) goto default;
                        button.onClick.AddListener(() => Open(action));
                        boundButtons.Add(button);
                        break;
                    case "GiftsWidget":
                    case "ClothesDropGiftsWidget":
                        // No original e a bolinha de "novo drop de roupas" (HomeNewClothesDropBadge) e o atalho para o drop da loja.
                        if (ClothesDropStore.Load().stores.Length == 0) goto default;
                        button.onClick.AddListener(() => Open("ClothesDropGiftsWidget"));
                        boundButtons.Add(button);
                        break;
                    case "HolidayButton":
                        // No original liga o clima Halloween em 4 mundos (HolidayGameModeButton); aqui e uma chave local sempre disponivel.
                        button.onClick.AddListener(() => Open(action));
                        boundButtons.Add(button);
                        break;
                    case "WorldResetButton":
                        // No original entra no "modo reset" e zera os dados de cada cena (WorldResetManager); aqui o unico estado
                        // persistente e o save local, entao reinicia o progresso (com confirmacao dupla e copia de seguranca).
                        button.onClick.AddListener(() => Open(action));
                        boundButtons.Add(button);
                        break;
                    case "ChatLanguageButton":
                        // No original e o idioma do CHAT (multiplayer). Aqui o mesmo seletor troca o idioma da interface.
                        button.onClick.AddListener(() => Open(action));
                        boundButtons.Add(button);
                        break;
                    case "enButton":
                    case "idButton":
                    case "esButton":
                    case "ptButton":
                        Loc.TryParse(action.Substring(0, 2), out var chosen);
                        button.onClick.AddListener(() => SetLanguage(chosen));
                        boundButtons.Add(button);
                        break;
                    case "World_ShopButton StarterPack":
                        // No original abre a compra (dinheiro real); aqui abre desafios que pagam moedas.
                        if (starterPack == null) goto default;
                        button.onClick.AddListener(() => Open(action));
                        boundButtons.Add(button);
                        break;
                    default:
                        // Sem implementacao real: nao conta modal de aviso como funcionalidade.
                        button.interactable = false;
                        PendingButtons.Add(action);
                        break;
                }
            }
            AddCatalogButton();
            ShowLanguageFlag(Loc.Current);
            RefreshDropBadge();
        }

        /// <summary>
        /// "Catalogos" nas Configuracoes: ferramentas internas do estudio (EditorApp) abertas ao jogador, so leitura.
        /// O botao e um clone do WorldResetButton do SettingsMenu original (mesma moldura e som de clique), com a arte de pilula
        /// do app e o texto traduzido, ao lado dele.
        /// </summary>
        void AddCatalogButton()
        {
            if (openCatalogs == null || settingsMenu == null) return;
            var template = Array.Find(settingsMenu.GetComponentsInChildren<Button>(true), b => b.name.Trim() == "WorldResetButton");
            if (template == null) return;
            var clone = Instantiate(template.gameObject, template.transform.parent);
            clone.name = "StudioCatalogButton";
            var button = clone.GetComponent<Button>();
            button.onClick.RemoveAllListeners();
            button.onClick.AddListener(() => Open("StudioCatalogButton"));
            boundButtons.Add(button);
            catalogButtonRect = (RectTransform)clone.transform;
            var source = (RectTransform)template.transform;
            catalogButtonRect.anchorMin = source.anchorMin; catalogButtonRect.anchorMax = source.anchorMax;
            catalogButtonRect.pivot = source.pivot; catalogButtonRect.sizeDelta = source.sizeDelta;
            catalogButtonRect.anchoredPosition = source.anchoredPosition + new Vector2(0f, -(source.rect.height + 24f));
            Debug.Log("[Catalogos] WorldResetButton anchors " + source.anchorMin + "-" + source.anchorMax + " pos " + source.anchoredPosition + " size " + source.sizeDelta + " rect " + source.rect);
            foreach (var sibling in template.transform.parent.GetComponentsInChildren<RectTransform>(true))
                if (sibling.parent == template.transform.parent)
                    Debug.Log("[Catalogos] irmao " + sibling.name.Trim() + " pos " + sibling.anchoredPosition + " size " + sibling.sizeDelta);
            var graphic = clone.transform.Find("Graphic");
            if (graphic != null)
            {
                var image = graphic.GetComponent<Image>();
                var pill = Resources.Load<Texture2D>("Icons/pill_green");
                if (image != null && pill != null)
                    image.sprite = Sprite.Create(pill, new Rect(0, 0, pill.width, pill.height), new Vector2(0.5f, 0.5f), 100f);
                var label = new GameObject("Label", typeof(RectTransform), typeof(Text));
                label.transform.SetParent(clone.transform, false);
                var text = label.GetComponent<Text>();
                text.font = font; text.fontSize = 40; text.alignment = TextAnchor.MiddleCenter;
                text.color = new Color(0.2f, 0.1f, 0.3f); text.raycastTarget = false;
                text.horizontalOverflow = HorizontalWrapMode.Overflow;
                text.text = Loc.Get("catalog.title");
                var rect = (RectTransform)label.transform;
                rect.anchorMin = Vector2.zero; rect.anchorMax = Vector2.one; rect.offsetMin = rect.offsetMax = Vector2.zero;
            }
        }

        RectTransform catalogButtonRect;

        public void Open(string action)
        {
            switch (action)
            {
                case "PlayButton":
                    Close();
                    inGameplay = true;
                    SetHomeVisible(false);
                    play();
                    break;
                case "World_ShopButton StarterPack":
                    // A Home continua visivel atras do balao de desafios (como no dialogo de referencia).
                    Close();
                    starterPack(AvatarWorld.Core.Literacy.ChallengeDifficulty.StarterPackValue);
                    break;
                case "ShopButton":
                    if (openStore == null) break;
                    Close();
                    inGameplay = true;
                    SetHomeVisible(false);
                    openStore();
                    break;
                case "SettingsButton": ShowSettings(); break;
                case "AccountButton": ShowProfile(); break;
                case "AchievementsAppWidget": ShowProgress(); break;
                case "AvatarPassButton":
                case "AvatarPassButton_Small":
                    if (openAvatarPass == null) break;
                    Close();
                    inGameplay = true;
                    SetHomeVisible(false);
                    openAvatarPass();
                    break;
                case "HolidayButton": ToggleHoliday(); break;
                case "ClothesDropGiftsWidget": ShowClothesDrops(); break;
                case "WorldResetButton": ShowResetWarning(); break;
                case "StudioCatalogButton":
                    if (settingsMenu != null) settingsMenu.SetActive(false);
                    CurrentPage = Loc.Get("catalog.title");
                    openCatalogs?.Invoke();
                    break;
                case "ChatLanguageButton":
                    if (languagesPanel != null) languagesPanel.SetActive(!languagesPanel.activeSelf);
                    break;
            }
        }

        public void ReturnFromGameplay() => ReturnToHome();

        public void ReturnToHome()
        {
            inGameplay = false;
            SetHomeVisible(true);
        }

        void SetHomeVisible(bool visible)
        {
            foreach (var canvas in homeCanvases)
            {
                if (canvas == null) continue;
                canvas.enabled = visible;
                var raycaster = canvas.GetComponent<GraphicRaycaster>();
                if (raycaster != null) raycaster.enabled = visible;
            }
        }

        void ShowProgress()
        {
            Show(Loc.Get("progress.title"), Loc.Format("progress.body", state.CompletedChallenges.Count, state.PazuCurrency, state.LoyaltyPoints));
            foreach (var id in state.CompletedChallenges) AddText(id, 24);
        }

        public void Close()
        {
            panel.SetActive(false);
            if (settingsMenu != null) settingsMenu.SetActive(false);
            CurrentPage = null;
        }

        /// <summary>Abre o SettingsMenu original (janela, SFX, Musica); fecha tocando fora ou com voltar.</summary>
        void ShowSettings()
        {
            if (settingsMenu == null) return;
            CurrentPage = Loc.Get("settings");
            settingsMenu.transform.SetAsLastSibling();
            settingsMenu.SetActive(true);
            var background = settingsMenu.transform.Find("Background");
            if (background != null)
            {
                var image = background.GetComponent<Image>() ?? background.gameObject.AddComponent<Image>();
                if (image.sprite == null && image.color.a < 0.01f) image.color = new Color(0, 0, 0, 0.55f);
                image.raycastTarget = true;
                var close = background.GetComponent<Button>() ?? background.gameObject.AddComponent<Button>();
                close.onClick.RemoveAllListeners();
                close.onClick.AddListener(Close);
            }
            RefreshSoundIcons();
        }

        void ToggleSound(bool sfx)
        {
            string key = sfx ? SfxKey : MusicKey;
            bool next = PlayerPrefs.GetInt(key, 1) == 0;
            PlayerPrefs.SetInt(key, next ? 1 : 0);
            PlayerPrefs.Save();
            if (sfx) UiSound.SetMuted(!next); else BackgroundMusic.SetMuted(!next);
            RefreshSoundIcons();
        }

        void RefreshSoundIcons()
        {
            if (settingsMenu == null) return;
            foreach (var button in settingsMenu.GetComponentsInChildren<Button>(true))
            {
                string name = button.name.Trim();
                if (name != "SFX" && name != "Music") continue;
                bool enabled = PlayerPrefs.GetInt(name == "SFX" ? SfxKey : MusicKey, 1) != 0;
                var on = button.transform.Find("On");
                var off = button.transform.Find("Off");
                if (on != null) on.gameObject.SetActive(enabled);
                if (off != null) off.gameObject.SetActive(!enabled);
            }
        }

        /// <summary>Troca o idioma da interface, grava a preferencia e atualiza o que ja esta na tela.</summary>
        public void SetLanguage(Language language)
        {
            Loc.Current = language;
            PlayerPrefs.SetString(LanguageKey, Loc.Code(language));
            PlayerPrefs.Save();
            if (backLabel != null) { backLabel.text = Loc.Get("back"); backLabel.transform.parent.name = backLabel.text; }
            ShowLanguageFlag(language);
            if (languagesPanel != null) languagesPanel.SetActive(false);
        }

        // O botao do seletor mostra a bandeira do idioma atual (mesmo sprite do botao daquele idioma).
        void ShowLanguageFlag(Language language)
        {
            if (settingsMenu == null) return;
            var chat = Array.Find(settingsMenu.GetComponentsInChildren<Button>(true), b => b.name.Trim() == "ChatLanguageButton");
            var chosen = Array.Find(settingsMenu.GetComponentsInChildren<Button>(true), b => b.name.Trim() == Loc.Code(language) + "Button");
            var target = chat != null ? chat.transform.Find("Image")?.GetComponent<Image>() : null;
            var source = chosen != null ? chosen.transform.Find("Image")?.GetComponent<Image>() : null;
            if (target != null && source != null) target.sprite = source.sprite;
        }

        // Bolinha de "novo": o GiftsWidget so aparece enquanto ha drop vigente nao visto (como HomeNewClothesDropBadge).
        void RefreshDropBadge()
        {
            bool anyNew = ClothesDropStore.AnyNew(Today());
            foreach (var button in boundButtons)
                if (button != null && button.name.Trim() == "GiftsWidget") button.gameObject.SetActive(anyNew);
        }

        void ShowClothesDrops()
        {
            var today = Today();
            Show(Loc.Get("drops.title"), "");
            bool any = false;
            foreach (var store in ClothesDropStore.Load().stores)
            {
                var drop = ClothesDrops.Current(store, today);
                if (drop == null) continue;
                any = true;
                var available = ClothesDrops.Available(drop, id => CategoryOf(id) != null);
                string theme = drop.name.Replace('_', ' ');
                AddText(Loc.Format("drops.line", theme, drop.date, available.Count, drop.items.Length), 24);
                var captured = drop;
                AddButton(Loc.Format("drops.wear", theme), () => WearDrop(captured));
            }
            if (!any) AddText(Loc.Get("drops.none"), 26);
            ClothesDropStore.MarkAllSeen(today);
            RefreshDropBadge();
        }

        // Categoria do editor (para o tipo do avatar ativo) que contem a peca, ou null.
        string CategoryOf(string itemId)
        {
            var kind = state.Appearance.Kind;
            foreach (var pair in AvatarCatalog.OptionsByCategory)
                if (AvatarCatalog.IsValidOption(kind, pair.Key, itemId)) return pair.Key;
            return null;
        }

        void WearDrop(ClothesDrop drop)
        {
            var used = new HashSet<string>();
            int worn = 0;
            foreach (var id in drop.items)
            {
                var category = CategoryOf(id);
                if (category == null || used.Contains(category)) continue;
                if (state.Appearance.TrySelect(category, id)) { used.Add(category); worn++; }
            }
            if (worn == 0) { Show(Loc.Get("drops.title"), Loc.Get("drops.noneavail")); return; }
            TryStorage(() => { saves.Save(state); Show(Loc.Get("drops.title"), Loc.Format("drops.worn", worn)); });
        }

        void ToggleHoliday()
        {
            HolidayModeStore.IsOn = !HolidayModeStore.IsOn;
            Show(Loc.Get("holiday.title"), Loc.Get(HolidayModeStore.IsOn ? "holiday.on" : "holiday.off"));
        }

        // Reiniciar progresso: dois passos (aviso -> "Tem certeza?") antes de apagar.
        void ShowResetWarning()
        {
            if (settingsMenu != null) settingsMenu.SetActive(false);
            Show(Loc.Get("reset.title"), Loc.Get("reset.warn"));
            AddButton(Loc.Get("reset.continue"), ShowResetConfirm);
        }

        void ShowResetConfirm()
        {
            Show(Loc.Get("reset.confirm.title"), Loc.Get("reset.confirm.body"));
            AddButton(Loc.Get("reset.confirm.do"), ConfirmReset);
        }

        void ConfirmReset()
        {
            TryStorage(() =>
            {
                saves.ResetToNew();
                SaveStore.ResetInPlace(state, HomeBootstrap.StartingPazuCurrency);
                saves.Save(state);
                Show(Loc.Get("reset.title"), Loc.Get("reset.done"));
            });
        }

        void ShowProfile()
        {
            Show(Loc.Get("profile.title"), Loc.Format("profile.body", state.PazuCurrency, state.LoyaltyPoints));
            AddButton(Loc.Get("profile.save"), SaveProgress);
        }

        void SaveProgress()
        {
            TryStorage(() => { saves.Save(state); Show(Loc.Get("profile.title"), Loc.Get("profile.saved")); });
        }

        void TryStorage(Action action)
        {
            try { action(); }
            catch (Exception e) when (e is IOException || e is UnauthorizedAccessException)
            {
                Debug.LogWarning("Home: falha no armazenamento local: " + e.GetType().Name);
                Show(Loc.Get("storage.title"), Loc.Get("storage.error"));
            }
        }

        void BuildPanel()
        {
            panel = new GameObject("HomeNavigation", typeof(RectTransform), typeof(Canvas),
                typeof(CanvasScaler), typeof(GraphicRaycaster));
            panel.transform.SetParent(transform, false);
            var canvas = panel.GetComponent<Canvas>();
            canvas.renderMode = RenderMode.ScreenSpaceOverlay;
            canvas.overrideSorting = true;
            canvas.sortingOrder = 1000;
            var scaler = panel.GetComponent<CanvasScaler>();
            scaler.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
            scaler.referenceResolution = new Vector2(1280, 720);
            scaler.screenMatchMode = CanvasScaler.ScreenMatchMode.Expand;
            var shade = new GameObject("Backdrop", typeof(RectTransform), typeof(Image), typeof(Button));
            shade.transform.SetParent(panel.transform, false);
            Stretch((RectTransform)shade.transform, Vector2.zero, Vector2.one);
            shade.GetComponent<Image>().color = new Color(0, 0, 0, 0.65f);
            shade.GetComponent<Button>().onClick.AddListener(Close);
            var card = new GameObject("Card", typeof(RectTransform), typeof(Image));
            card.transform.SetParent(panel.transform, false);
            Stretch((RectTransform)card.transform, new Vector2(0.12f, 0.08f), new Vector2(0.88f, 0.92f));
            card.GetComponent<Image>().color = new Color(0.96f, 0.94f, 1);

            var scrollGo = new GameObject("Scroll", typeof(RectTransform), typeof(Image), typeof(Mask), typeof(ScrollRect));
            scrollGo.transform.SetParent(card.transform, false);
            Stretch((RectTransform)scrollGo.transform, new Vector2(0.04f, 0.16f), new Vector2(0.96f, 0.96f));
            scrollGo.GetComponent<Mask>().showMaskGraphic = false;
            var contentGo = new GameObject("Content", typeof(RectTransform), typeof(VerticalLayoutGroup), typeof(ContentSizeFitter));
            content = (RectTransform)contentGo.transform;
            content.SetParent(scrollGo.transform, false);
            content.anchorMin = new Vector2(0, 1);
            content.anchorMax = Vector2.one;
            content.pivot = new Vector2(0.5f, 1);
            content.sizeDelta = Vector2.zero;
            var layout = contentGo.GetComponent<VerticalLayoutGroup>();
            layout.spacing = 16;
            layout.childControlWidth = layout.childControlHeight = true;
            layout.childForceExpandWidth = true;
            layout.childForceExpandHeight = false;
            contentGo.GetComponent<ContentSizeFitter>().verticalFit = ContentSizeFitter.FitMode.PreferredSize;
            var scroll = scrollGo.GetComponent<ScrollRect>();
            scroll.viewport = (RectTransform)scrollGo.transform;
            scroll.content = content;
            scroll.horizontal = false;
            scroll.movementType = ScrollRect.MovementType.Clamped;
            var close = MakeButton(card.transform, Loc.Get("back"), Close);
            backLabel = close.GetComponentInChildren<Text>();
            Stretch((RectTransform)close.transform, new Vector2(0.1f, 0.025f), new Vector2(0.9f, 0.13f));
            // O ScrollRect ocupa quase todo o Card. Garante que o botão permaneça no topo
            // da ordem de raycast depois de criar a máscara/viewport.
            close.transform.SetAsLastSibling();
            Close();
        }

        void Show(string title, string message)
        {
            for (int i = content.childCount - 1; i >= 0; i--)
            {
                var child = content.GetChild(i).gameObject;
                child.SetActive(false);
                if (Application.isPlaying) Destroy(child);
                else DestroyImmediate(child);
            }
            CurrentPage = title;
            panel.SetActive(true);
            AddText(title, 36);
            AddText(message, 26);
            content.anchoredPosition = Vector2.zero;
        }

        void AddText(string value, int size)
        {
            var go = new GameObject("Text", typeof(RectTransform), typeof(Text));
            go.transform.SetParent(content, false);
            var text = go.GetComponent<Text>();
            text.font = font;
            text.text = value;
            text.fontSize = size;
            text.color = new Color(0.18f, 0.12f, 0.24f);
            text.raycastTarget = false;
        }

        void AddButton(string label, Action action) => MakeButton(content, label, action);

        GameObject MakeButton(Transform parent, string label, Action action)
        {
            var go = new GameObject(label, typeof(RectTransform), typeof(Image), typeof(Button), typeof(LayoutElement));
            go.transform.SetParent(parent, false);
            go.GetComponent<LayoutElement>().preferredHeight = 64;
            var image = go.GetComponent<Image>();
            image.color = new Color(0.45f, 0.2f, 0.6f);
            var button = go.GetComponent<Button>();
            button.targetGraphic = image;
            button.onClick.AddListener(() => { UiSound.PlayClick(); action(); });
            var caption = new GameObject("Label", typeof(RectTransform), typeof(Text));
            caption.transform.SetParent(go.transform, false);
            Stretch((RectTransform)caption.transform, Vector2.zero, Vector2.one);
            var text = caption.GetComponent<Text>();
            text.font = font;
            text.text = label;
            text.fontSize = 24;
            text.alignment = TextAnchor.MiddleCenter;
            text.color = Color.white;
            text.raycastTarget = false;
            return go;
        }

        static void Stretch(RectTransform rect, Vector2 min, Vector2 max)
        {
            rect.anchorMin = min;
            rect.anchorMax = max;
            rect.offsetMin = rect.offsetMax = Vector2.zero;
        }

        void Update()
        {
            bool settingsOpen = settingsMenu != null && settingsMenu.activeSelf;
            if ((panel == null || !panel.activeSelf) && !settingsOpen) return;
#if ENABLE_INPUT_SYSTEM && !ENABLE_LEGACY_INPUT_MANAGER
            if (UnityEngine.InputSystem.Keyboard.current != null &&
                UnityEngine.InputSystem.Keyboard.current.escapeKey.wasPressedThisFrame) Close();
#else
            if (Input.GetKeyDown(KeyCode.Escape)) Close();
#endif
        }

    }
}
