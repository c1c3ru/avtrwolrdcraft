using AvatarWorld.Core.Localization;
using System;
using AvatarWorld.Core.Avatar;
using AvatarWorld.Core.Economy;
using UnityEngine;
using UnityEngine.UI;

namespace AvatarWorld.Runtime
{
    /// <summary>
    /// Tela de slots (AvatarMakerLobby do original, prints 16.07.17 e 16.07.35): voltar, abas humano/pet/carro,
    /// slots com silhueta tracejada e lixeira. Cada slot humano mostra o avatar salvo (ou a silhueta para criar) e abre o editor;
    /// os slots humanos 1-3 criam/editam avatares; o slot de pet abre o PetEditorScreen e, com a vaga de
    /// veiculo desbloqueada, o CarSlot2 abre o CarEditorScreen (carro CM01; selecao da sessao, ainda nao
    /// persistida em PlayerState). O slot de veiculo bloqueado leva a tela de compra da vaga (VehicleSlotPurchaseScreen), nao a loja geral.
    /// Posicoes em unidades do canvas 2048x1024 convertidas dos prints (x1,42); arte em Resources/Slots.
    /// O pedestal rosa nao foi extraido: e desenhado em codigo.
    /// </summary>
    public sealed class AvatarSlotsScreen : MonoBehaviour
    {
        public const string TabHuman = "human", TabPet = "pet", TabCar = "car";
        const float SlotSpacing = 455f;

        SaveStore _saves;
        PlayerState _state;
        Action _onClose, _onPurchaseVehicleSlot;
        Camera _camera;
        Canvas _backCanvas, _frontCanvas;
        Transform _slotsRoot;
        Text _toast;
        float _toastUntil;
        GameObject _editorHost;
        readonly System.Collections.Generic.List<GameObject> _avatarHosts = new System.Collections.Generic.List<GameObject>();
        GameObject _picker;
        int _editingSlot, _returnSlot;
        bool _editingNew;
        readonly System.Collections.Generic.Dictionary<string, Sprite> _sprites = new System.Collections.Generic.Dictionary<string, Sprite>();
        readonly System.Collections.Generic.Dictionary<string, Image> _tabs = new System.Collections.Generic.Dictionary<string, Image>();
        Font _font;

        public string Tab { get; private set; }
        public bool EditorOpen => _editorHost != null;

        public void Begin(SaveStore saves, PlayerState state, Action onClose, Action onPurchaseVehicleSlot)
        {
            _saves = saves; _state = state; _onClose = onClose; _onPurchaseVehicleSlot = onPurchaseVehicleSlot;
            _font = Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf");
            UiSceneBuilder.EnsureEventSystem();
            BuildCamera();
            _backCanvas = NewCanvas("Back", 0);
            _frontCanvas = NewCanvas("Front", 10);
            BuildBackground();
            _slotsRoot = Rect("Slots", _backCanvas.transform);
            BuildFront();
            SelectTab(TabHuman);
        }

        void BuildCamera()
        {
            _camera = new GameObject("SlotsCamera", typeof(Camera)).GetComponent<Camera>();
            _camera.transform.SetParent(transform, false);
            _camera.tag = "MainCamera";
            _camera.orthographic = true;
            _camera.orthographicSize = 5.12f; // 1 unidade do mundo = 100 unidades do canvas 2048x1024
            _camera.clearFlags = CameraClearFlags.SolidColor;
            _camera.backgroundColor = new Color(0.97f, 0.89f, 0.89f);
            _camera.transform.position = new Vector3(0, 0, -10);
        }

        Canvas NewCanvas(string name, int order)
        {
            var go = new GameObject("SlotsCanvas_" + name, typeof(RectTransform), typeof(Canvas), typeof(CanvasScaler), typeof(GraphicRaycaster));
            go.transform.SetParent(transform, false);
            var canvas = go.GetComponent<Canvas>();
            canvas.renderMode = RenderMode.ScreenSpaceCamera;
            canvas.worldCamera = _camera;
            canvas.planeDistance = 10f;
            canvas.overrideSorting = true;
            canvas.sortingOrder = order;
            var scaler = go.GetComponent<CanvasScaler>();
            scaler.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
            scaler.referenceResolution = new Vector2(2048f, 1024f);
            scaler.screenMatchMode = CanvasScaler.ScreenMatchMode.Expand;
            return canvas;
        }

        void BuildBackground()
        {
            // Degradê rosa dos prints (faixa central mais escura).
            var tex = new Texture2D(1, 64, TextureFormat.RGBA32, false) { wrapMode = TextureWrapMode.Clamp, filterMode = FilterMode.Bilinear };
            for (int y = 0; y < 64; y++)
            {
                float t = y / 63f;
                float band = Mathf.Exp(-Mathf.Pow((t - 0.55f) / 0.12f, 2f));
                tex.SetPixel(0, y, Color.Lerp(new Color(0.98f, 0.91f, 0.91f), new Color(0.96f, 0.82f, 0.83f), band));
            }
            tex.Apply();
            var bg = new GameObject("Background", typeof(RectTransform), typeof(RawImage));
            bg.transform.SetParent(_backCanvas.transform, false);
            Stretch((RectTransform)bg.transform);
            bg.GetComponent<RawImage>().texture = tex;
            bg.GetComponent<RawImage>().raycastTarget = false;
        }

        // ---------- frente: voltar, abas, lixeira ----------

        void BuildFront()
        {
            var back = Button("BackButton", _frontCanvas.transform, Art("Slots/back"), new Vector2(0, 1), new Vector2(92.5f, -91f), new Vector2(146f, 143f),
                () => { UiSound.PlayClick(); _onClose?.Invoke(); });
            AddTab(TabHuman, "human", -92.5f);
            AddTab(TabPet, "pet", -244f);
            AddTab(TabCar, "car", -400f);
            Button("DeleteButton", _frontCanvas.transform, Art("Slots/delete"), new Vector2(0.5f, 0.5f), new Vector2(0f, -375f), new Vector2(146f, 143f),
                () => { UiSound.PlayClick(); OnDeletePressed(); });
            _toast = new GameObject("Toast", typeof(RectTransform), typeof(Text)).GetComponent<Text>();
            _toast.transform.SetParent(_frontCanvas.transform, false);
            var rect = _toast.rectTransform;
            rect.anchorMin = rect.anchorMax = new Vector2(0.5f, 0f);
            rect.anchoredPosition = new Vector2(0, 52f); rect.sizeDelta = new Vector2(1500f, 90f);
            _toast.font = _font; _toast.fontSize = 46; _toast.alignment = TextAnchor.MiddleCenter; _toast.color = new Color(0.45f, 0.2f, 0.6f);
            _toast.raycastTarget = false; _toast.enabled = false;
        }

        void AddTab(string tab, string art, float x)
        {
            string captured = tab;
            var image = Button("Tab_" + tab, _frontCanvas.transform, Art("Slots/" + art), new Vector2(1, 1), new Vector2(x, -91f), new Vector2(146f, 143f),
                () => { UiSound.PlayClick(); SelectTab(captured); });
            _tabs[tab] = image;
        }

        public void SelectTab(string tab)
        {
            Tab = tab;
            _tabs[TabHuman].sprite = Art(tab == TabHuman ? "Slots/human_sel" : "Slots/human");
            _tabs[TabPet].sprite = Art(tab == TabPet ? "Slots/pet_sel" : "Slots/pet");
            _tabs[TabCar].sprite = Art(tab == TabCar ? "Slots/car_sel" : "Slots/car");
            for (int i = _slotsRoot.childCount - 1; i >= 0; i--) { var c = _slotsRoot.GetChild(i).gameObject; c.SetActive(false); Destroy(c); }
            ClearAvatarHosts();
            if (tab == TabHuman) BuildHumanSlots();
            else if (tab == TabPet) BuildPetSlots();
            else BuildCarSlots();
        }

        // ---------- slots ----------

        void BuildHumanSlots()
        {
            // Um slot por avatar humano: o avatar salvo (mesmo runtime Spine da quadra, sem camera propria) sobre o pedestal,
            // ou a silhueta tracejada para criar um novo. Slots extras mostram uma copia so de leitura (PlayerState temporario).
            for (int slot = 0; slot < PlayerState.HumanSlotCount; slot++)
            {
                int captured = slot;
                float x = SlotSpacing * slot;
                if (_state.HasHumanAvatar(slot))
                {
                    var pedestal = NewImage("Pedestal" + (slot + 1), _slotsRoot, PedestalSprite(), Color.white);
                    Place(pedestal.rectTransform, new Vector2(x, -205f), new Vector2(420f, 130f));
                    var hit = Button("Slot" + (slot + 1), _slotsRoot, null, new Vector2(0.5f, 0.5f), new Vector2(x, 0f), new Vector2(330f, 480f), () => OpenEditor(captured));
                    hit.color = new Color(0, 0, 0, 0);
                    var host = new GameObject("Avatar salvo no slot " + (slot + 1));
                    host.transform.SetParent(transform, false);
                    var shown = slot == _state.ActiveHumanSlot ? _state : new PlayerState { Appearance = _state.GetHumanAppearance(slot).Clone() };
                    host.AddComponent<AvatarGpuRuntime>().ConfigureAsWorldAvatar(_saves, shown, new Vector3(x / 100f, -1.95f, 0f), 0.9f);
                    _avatarHosts.Add(host);
                    var kindLabel = NewText("Kind" + (slot + 1), _slotsRoot, 40, new Color(0.45f, 0.2f, 0.6f));
                    Place(kindLabel.rectTransform, new Vector2(x, -300f), new Vector2(420f, 60f));
                    kindLabel.text = AvatarKinds.DisplayName(_state.GetHumanAppearance(slot).Kind);
                }
                else
                {
                    Button("Slot" + (slot + 1), _slotsRoot, Art("Slots/empty_human"), new Vector2(0.5f, 0.5f), new Vector2(x, 3f), new Vector2(279f, 461f),
                        () => ShowKindPicker(captured));
                    var plus = NewImage("Plus" + (slot + 1), _slotsRoot, Art("Slots/plus"), Color.white);
                    Place(plus.rectTransform, new Vector2(x, 3f), new Vector2(110f, 110f));
                }
            }
        }

        void BuildCarSlots()
        {
            var pedestal = NewImage("Pedestal", _slotsRoot, PedestalSprite(), Color.white);
            Place(pedestal.rectTransform, new Vector2(0f, -190f), new Vector2(620f, 130f));
            Button("CarSlot1", _slotsRoot, Art("Slots/empty_vehicle"), new Vector2(0.5f, 0.5f), new Vector2(0f, 20f), new Vector2(519f, 217f),
                () => { UiSound.PlayClick(); ShowToast(Loc.Get("slots.novehicles")); });

            bool unlocked = VehicleSlotCatalog.IsUnlocked(_state);
            if (unlocked)
            {
                // Vaga ja comprada (VehicleSlotPurchaseScreen): abre o editor do carro CM01
                // (CarEditorScreen), agora que o esqueleto/arte do carro foi localizado e extraido
                // (ver docs/AVATAR_PETS_VEHICLES_PLAN.md, atualizacao 2026-12-11).
                Button("CarSlot2", _slotsRoot, Art("Slots/empty_vehicle"), new Vector2(0.5f, 0.5f), new Vector2(SlotSpacing + 90f, 20f), new Vector2(519f, 217f),
                    OpenCarEditor);
                var ownedLabel = NewText("CarSlot2Label", _slotsRoot, 40,
                    VehicleSlotCatalog.IsPremium(_state) ? new Color(0.72f, 0.52f, 0.1f) : new Color(0.45f, 0.2f, 0.6f));
                Place(ownedLabel.rectTransform, new Vector2(SlotSpacing + 90f, -120f), new Vector2(520f, 60f));
                ownedLabel.text = Loc.Get(VehicleSlotCatalog.IsPremium(_state) ? "slots.reserved.premium" : "slots.reserved");
            }
            else
            {
                // Slot bloqueado (laranja) com o carrinho de compras do original: leva a tela de compra da vaga.
                Button("CarSlot2", _slotsRoot, Art("Slots/banner_vehicle"), new Vector2(0.5f, 0.5f), new Vector2(SlotSpacing + 90f, 20f), new Vector2(437f, 218f),
                    () => { UiSound.PlayClick(); _onPurchaseVehicleSlot?.Invoke(); });
                var cartLabel = NewText("CarSlot2Label", _slotsRoot, 40, new Color(0.45f, 0.2f, 0.6f));
                Place(cartLabel.rectTransform, new Vector2(SlotSpacing + 90f, -120f), new Vector2(520f, 60f));
                cartLabel.text = Loc.Get("slots.unlock");
            }
        }

        void BuildPetSlots()
        {
            // Um slot por pet: o pet salvo (animado) sobre o pedestal, ou a silhueta para criar um novo.
            for (int slot = 0; slot < PlayerState.PetSlotCount; slot++)
            {
                int captured = slot;
                float x = -SlotSpacing + SlotSpacing * slot;
                var pet = _state.GetPet(slot);
                if (pet != null)
                {
                    var pedestal = NewImage("PetPedestal" + (slot + 1), _slotsRoot, PedestalSprite(), Color.white);
                    Place(pedestal.rectTransform, new Vector2(x, -150f), new Vector2(380f, 110f));
                    var hit = Button("PetSlot" + (slot + 1), _slotsRoot, null, new Vector2(0.5f, 0.5f), new Vector2(x, 0f), new Vector2(330f, 360f), () => OpenPetEditor(captured));
                    hit.color = new Color(0, 0, 0, 0);
                    var host = new GameObject("Pet salvo no slot " + (slot + 1));
                    host.transform.SetParent(transform, false);
                    host.AddComponent<PetGpuRuntime>().Configure(pet, new Vector3(x / 100f, -1.5f, 0f), 2.3f, 3.4f);
                    _avatarHosts.Add(host);
                    var label = NewText("PetName" + (slot + 1), _slotsRoot, 40, new Color(0.45f, 0.2f, 0.6f));
                    Place(label.rectTransform, new Vector2(x, -260f), new Vector2(420f, 60f));
                    label.text = PetCatalog.DisplayName(pet.Species);
                }
                else
                {
                    Button("PetSlot" + (slot + 1), _slotsRoot, Art("Slots/empty_pet"), new Vector2(0.5f, 0.5f), new Vector2(x, 0f), new Vector2(262f, 260f),
                        () => OpenPetEditor(captured));
                    var plus = NewImage("PetPlus" + (slot + 1), _slotsRoot, Art("Slots/plus"), Color.white);
                    Place(plus.rectTransform, new Vector2(x, 0f), new Vector2(100f, 100f));
                }
            }
        }

        void OpenPetEditor(int slot)
        {
            if (_editorHost != null) return;
            UiSound.PlayClick();
            SetVisible(false);
            ClearAvatarHosts();
            _editorHost = new GameObject("PetEditorSession");
            _editorHost.transform.SetParent(transform, false);
            _editorHost.AddComponent<PetEditorScreen>().Begin(_saves, _state, slot, CloseEditor);
        }

        // ---------- editor do carro (CarSlot2 desbloqueado) ----------

        void OpenCarEditor()
        {
            if (_editorHost != null) return;
            UiSound.PlayClick();
            SetVisible(false);
            ClearAvatarHosts();
            _editorHost = new GameObject("CarEditorSession");
            _editorHost.transform.SetParent(transform, false);
            _editorHost.AddComponent<CarEditorScreen>().Begin(_saves, _state, CloseCarEditor);
        }

        void CloseCarEditor()
        {
            if (_editorHost != null) Destroy(_editorHost);
            _editorHost = null;
            SetVisible(true);
            SelectTab(Tab);
        }

        // ---------- editor do avatar (slot 1) ----------

        void ClearAvatarHosts()
        {
            foreach (var host in _avatarHosts) if (host != null) Destroy(host);
            _avatarHosts.Clear();
        }

        // Escolha do tipo (adulto, crianca, bebe) ao criar um avatar num slot vazio.
        void ShowKindPicker(int slot)
        {
            if (_picker != null) return;
            UiSound.PlayClick();
            _picker = new GameObject("KindPicker", typeof(RectTransform));
            _picker.transform.SetParent(_frontCanvas.transform, false);
            Stretch((RectTransform)_picker.transform);
            var dim = NewImage("Dim", _picker.transform, null, new Color(0f, 0f, 0f, 0.5f));
            Stretch(dim.rectTransform);
            dim.raycastTarget = true;
            var title = NewText("Title", _picker.transform, 62, Color.white);
            Place(title.rectTransform, new Vector2(0f, 270f), new Vector2(1400f, 100f));
            title.text = Loc.Get("slots.pickkind");
            var kinds = AvatarKinds.All;
            for (int i = 0; i < kinds.Length; i++)
            {
                var kind = kinds[i];
                var card = Button("Kind_" + kind, _picker.transform, null, new Vector2(0.5f, 0.5f), new Vector2((i - 1) * 440f, 20f), new Vector2(390f, 330f),
                    () => { HidePicker(); OpenEditor(slot, kind); });
                card.color = new Color(1f, 0.93f, 0.96f);
                var label = NewText("Label", card.transform, 58, new Color(0.45f, 0.2f, 0.6f));
                Stretch(label.rectTransform);
                label.text = AvatarKinds.DisplayName(kind);
            }
            var cancel = Button("Cancel", _picker.transform, null, new Vector2(0.5f, 0.5f), new Vector2(0f, -250f), new Vector2(360f, 100f),
                () => { UiSound.PlayClick(); HidePicker(); });
            cancel.color = new Color(0.95f, 0.72f, 0.84f);
            var cancelLabel = NewText("Label", cancel.transform, 46, Color.white);
            Stretch(cancelLabel.rectTransform);
            cancelLabel.text = Loc.Get("store.cancel");
        }

        void HidePicker()
        {
            if (_picker != null) Destroy(_picker);
            _picker = null;
        }

        // Botão lixeira (central, uma única para os três slots - "lixeira central" do original): abre um
        // seletor com os slots ocupados da aba atual; tocar numa entrada abre o diálogo ERASE de confirmação
        // (evidência de vídeo) antes de apagar de fato. Carro não tem avatar/pet salvo para remover
        // (a vaga comprada não é reembolsável aqui).
        void OnDeletePressed()
        {
            if (Tab == TabHuman) ShowDeleteHumanPicker();
            else if (Tab == TabPet) ShowDeletePetPicker();
            else ShowToast(Loc.Get("slots.nothing"));
        }

        void ShowDeleteHumanPicker()
        {
            if (_state.HumanAvatarCount() <= 1) { ShowToast(Loc.Get("slots.atleastone")); return; }
            var entries = new System.Collections.Generic.List<(int slot, string label)>();
            for (int slot = 0; slot < PlayerState.HumanSlotCount; slot++)
                if (_state.HasHumanAvatar(slot))
                    entries.Add((slot, AvatarKinds.DisplayName(_state.GetHumanAppearance(slot).Kind) + (slot == _state.ActiveHumanSlot ? Loc.Get("slots.active") : "")));
            ShowDeletePicker(Loc.Get("slots.pickremove.avatar"), entries, slot =>
            {
                _state.DeleteHumanSlot(slot);
                try { _saves.Save(_state); }
                catch (System.Exception e) when (e is System.IO.IOException || e is UnauthorizedAccessException) { Debug.LogWarning("Slots: nao gravou remocao de avatar: " + e.Message); }
                SelectTab(Tab);
                ShowToast(Loc.Get("slots.avatarremoved"));
            });
        }

        void ShowDeletePetPicker()
        {
            var entries = new System.Collections.Generic.List<(int slot, string label)>();
            for (int slot = 0; slot < PlayerState.PetSlotCount; slot++)
            {
                var pet = _state.GetPet(slot);
                if (pet != null) entries.Add((slot, PetCatalog.DisplayName(pet.Species)));
            }
            if (entries.Count == 0) { ShowToast(Loc.Get("slots.nothing")); return; }
            ShowDeletePicker(Loc.Get("slots.pickremove.pet"), entries, slot =>
            {
                _state.RemovePet(slot);
                try { _saves.Save(_state); }
                catch (System.Exception e) when (e is System.IO.IOException || e is UnauthorizedAccessException) { Debug.LogWarning("Slots: nao gravou remocao de pet: " + e.Message); }
                SelectTab(Tab);
                ShowToast(Loc.Get("slots.petremoved"));
            });
        }

        // Mesma estrutura visual do seletor de tipo (dim + cartoes + cancelar), reaproveitada para a remocao.
        void ShowDeletePicker(string title, System.Collections.Generic.List<(int slot, string label)> entries, Action<int> onPick)
        {
            if (_picker != null) return;
            _picker = new GameObject("DeletePicker", typeof(RectTransform));
            _picker.transform.SetParent(_frontCanvas.transform, false);
            Stretch((RectTransform)_picker.transform);
            var dim = NewImage("Dim", _picker.transform, null, new Color(0f, 0f, 0f, 0.5f));
            Stretch(dim.rectTransform);
            dim.raycastTarget = true;
            var titleLabel = NewText("Title", _picker.transform, 62, Color.white);
            Place(titleLabel.rectTransform, new Vector2(0f, 270f), new Vector2(1600f, 100f));
            titleLabel.text = title;
            float startX = -(entries.Count - 1) * 220f;
            for (int i = 0; i < entries.Count; i++)
            {
                int slot = entries[i].slot;
                string entryLabel = entries[i].label;
                var card = Button("Entry_" + slot, _picker.transform, null, new Vector2(0.5f, 0.5f), new Vector2(startX + i * 440f, 20f), new Vector2(390f, 330f),
                    () => { UiSound.PlayClick(); HidePicker(); ShowEraseConfirm(entryLabel, () => onPick(slot)); });
                card.color = new Color(0.98f, 0.78f, 0.78f);
                var label = NewText("Label", card.transform, 52, new Color(0.55f, 0.1f, 0.15f));
                Stretch(label.rectTransform);
                label.text = Loc.Get("slots.remove") + "\n" + entries[i].label;
            }
            var cancel = Button("Cancel", _picker.transform, null, new Vector2(0.5f, 0.5f), new Vector2(0f, -250f), new Vector2(360f, 100f),
                () => { UiSound.PlayClick(); HidePicker(); });
            cancel.color = new Color(0.95f, 0.72f, 0.84f);
            var cancelLabel = NewText("Label", cancel.transform, 46, Color.white);
            Stretch(cancelLabel.rectTransform);
            cancelLabel.text = Loc.Get("store.cancel");
        }

        // Dialogo "ERASE" (evidencia de video, assets/exemplo_jogo_original): fundo rosa, titulo ERASE,
        // lixeira e um aviso; "X" vermelho cancela sem apagar, "check" verde confirma a exclusao. So depois
        // dessa confirmacao e que o slot escolhido no seletor acima e de fato apagado.
        void ShowEraseConfirm(string entryLabel, Action confirmedDelete)
        {
            if (_picker != null) return;
            _picker = new GameObject("ErasePicker", typeof(RectTransform));
            _picker.transform.SetParent(_frontCanvas.transform, false);
            Stretch((RectTransform)_picker.transform);
            var dim = NewImage("Dim", _picker.transform, null, new Color(0f, 0f, 0f, 0.5f));
            Stretch(dim.rectTransform);
            dim.raycastTarget = true;
            var card = NewImage("Card", _picker.transform, null, new Color(0.98f, 0.82f, 0.86f));
            Place(card.rectTransform, new Vector2(0f, 0f), new Vector2(900f, 560f));
            card.raycastTarget = true;
            var title = NewText("Title", card.transform, 64, new Color(0.55f, 0.1f, 0.15f));
            Place(title.rectTransform, new Vector2(0f, 210f), new Vector2(800f, 100f));
            title.text = Loc.Get("slots.erase.title");
            var trash = NewImage("Trash", card.transform, Art("Slots/delete"), Color.white);
            Place(trash.rectTransform, new Vector2(-180f, 20f), new Vector2(146f, 143f));
            // Triangulo de aviso sem arte extraida: aproximacao textual (glifo de alerta), como outras telas do
            // projeto usam texto onde nao ha sprite do original.
            var warn = NewText("Warning", card.transform, 90, new Color(0.85f, 0.35f, 0.1f));
            Place(warn.rectTransform, new Vector2(180f, 30f), new Vector2(160f, 160f));
            warn.text = "⚠";
            var label = NewText("Label", card.transform, 40, new Color(0.45f, 0.2f, 0.6f));
            Place(label.rectTransform, new Vector2(0f, -110f), new Vector2(800f, 90f));
            label.text = entryLabel;
            var cancel = Button("Cancel", card.transform, null, new Vector2(0.5f, 0.5f), new Vector2(-180f, -220f), new Vector2(220f, 110f),
                () => { UiSound.PlayClick(); HidePicker(); });
            cancel.color = new Color(0.85f, 0.2f, 0.25f);
            var cancelLabel = NewText("Label", cancel.transform, 58, Color.white);
            Stretch(cancelLabel.rectTransform);
            cancelLabel.text = "✕";
            var confirm = Button("Confirm", card.transform, null, new Vector2(0.5f, 0.5f), new Vector2(180f, -220f), new Vector2(220f, 110f),
                () => { UiSound.PlayClick(); HidePicker(); confirmedDelete(); });
            confirm.color = new Color(0.25f, 0.65f, 0.35f);
            var confirmLabel = NewText("Label", confirm.transform, 58, Color.white);
            Stretch(confirmLabel.rectTransform);
            confirmLabel.text = "✓";
        }

        void OpenEditor(int slot, AvatarKind kind = AvatarKind.Adult)
        {
            if (_editorHost != null) return;
            UiSound.PlayClick();
            SetVisible(false);
            ClearAvatarHosts();
            // O slot escolhido vira o avatar ativo (o editor e o mundo leem PlayerState.Appearance).
            _editingSlot = slot; _returnSlot = _state.ActiveHumanSlot;
            _editingNew = _state.SwitchHumanSlot(slot, kind);
            _editorHost = new GameObject("AvatarEditorSession");
            _editorHost.transform.SetParent(transform, false);
            // Editor com o layout da cena AvatarMaker do original (AvatarEditorScreen).
            _editorHost.AddComponent<AvatarEditorScreen>().Begin(_saves, _state, CloseEditor);
        }

        void CloseEditor()
        {
            var avatarEditor = _editorHost != null ? _editorHost.GetComponent<AvatarEditorScreen>() : null;
            bool saved = avatarEditor != null && avatarEditor.Saved;
            if (_editorHost != null) Destroy(_editorHost);
            _editorHost = null;
            if (_editingNew && !saved)
            {
                // Criacao cancelada: o slot volta a ficar vazio e o avatar anterior continua ativo.
                _state.DiscardHumanSlot(_editingSlot, _returnSlot);
            }
            else
            {
                // Persiste a troca de slot ativo (o Concluir do editor ja gravou o resto).
                try { _saves.Save(_state); }
                catch (System.Exception e) when (e is System.IO.IOException || e is UnauthorizedAccessException) { Debug.LogWarning("Slots: nao gravou slot ativo: " + e.Message); }
            }
            _editingNew = false;
            SetVisible(true);
            SelectTab(Tab);
        }

        void SetVisible(bool visible)
        {
            _camera.enabled = visible;
            _backCanvas.enabled = visible;
            _frontCanvas.enabled = visible;
        }

        void ShowToast(string message)
        {
            _toast.text = message; _toast.enabled = true; _toastUntil = Time.unscaledTime + 2f;
        }

        void Update()
        {
            if (_toast != null && _toast.enabled && Time.unscaledTime > _toastUntil) _toast.enabled = false;
        }

        // ---------- helpers ----------

        Sprite Art(string path)
        {
            if (_sprites.TryGetValue(path, out var cached)) return cached;
            var tex = Resources.Load<Texture2D>(path);
            if (tex == null) { Debug.LogWarning("Slots: arte ausente " + path); return null; }
            var sprite = Sprite.Create(tex, new Rect(0, 0, tex.width, tex.height), new Vector2(0.5f, 0.5f), 100f);
            _sprites[path] = sprite;
            return sprite;
        }

        Sprite PedestalSprite()
        {
            if (_sprites.TryGetValue("pedestal", out var cached)) return cached;
            const int w = 256, h = 80;
            var tex = new Texture2D(w, h, TextureFormat.RGBA32, false) { filterMode = FilterMode.Bilinear };
            for (int y = 0; y < h; y++)
                for (int x = 0; x < w; x++)
                {
                    float nx = (x + 0.5f) / w * 2f - 1f, ny = (y + 0.5f) / h * 2f - 1f;
                    float d = nx * nx + ny * ny;
                    var c = new Color(0.94f, 0.66f, 0.68f, 0f);
                    if (d <= 1f) c.a = d > 0.9f ? 0.9f : 0.45f;
                    tex.SetPixel(x, y, c);
                }
            tex.Apply();
            var sprite = Sprite.Create(tex, new Rect(0, 0, w, h), new Vector2(0.5f, 0.5f), 100f);
            _sprites["pedestal"] = sprite;
            return sprite;
        }

        static Transform Rect(string name, Transform parent)
        {
            var go = new GameObject(name, typeof(RectTransform));
            go.transform.SetParent(parent, false);
            Stretch((RectTransform)go.transform);
            return go.transform;
        }

        static void Stretch(RectTransform rect)
        {
            rect.anchorMin = Vector2.zero; rect.anchorMax = Vector2.one; rect.offsetMin = rect.offsetMax = Vector2.zero;
        }

        static void Place(RectTransform rect, Vector2 position, Vector2 size)
        {
            rect.anchorMin = rect.anchorMax = new Vector2(0.5f, 0.5f);
            rect.pivot = new Vector2(0.5f, 0.5f);
            rect.anchoredPosition = position; rect.sizeDelta = size;
        }

        static Image NewImage(string name, Transform parent, Sprite sprite, Color color)
        {
            var go = new GameObject(name, typeof(RectTransform), typeof(Image));
            go.transform.SetParent(parent, false);
            var image = go.GetComponent<Image>();
            image.sprite = sprite; image.color = color; image.raycastTarget = false;
            return image;
        }

        Text NewText(string name, Transform parent, int size, Color color)
        {
            var go = new GameObject(name, typeof(RectTransform), typeof(Text));
            go.transform.SetParent(parent, false);
            var text = go.GetComponent<Text>();
            text.font = _font; text.fontSize = size; text.alignment = TextAnchor.MiddleCenter; text.color = color; text.raycastTarget = false;
            return text;
        }

        static Image Button(string name, Transform parent, Sprite sprite, Vector2 anchor, Vector2 position, Vector2 size, Action onClick)
        {
            var image = NewImage(name, parent, sprite, Color.white);
            var rect = image.rectTransform;
            rect.anchorMin = rect.anchorMax = anchor;
            rect.pivot = new Vector2(0.5f, 0.5f);
            rect.anchoredPosition = position; rect.sizeDelta = size;
            image.raycastTarget = true;
            var button = image.gameObject.AddComponent<Button>();
            button.targetGraphic = image;
            button.onClick.AddListener(() => onClick());
            return image;
        }
    }
}
