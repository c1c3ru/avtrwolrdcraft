using System;
using System.Collections.Generic;
using AvatarWorld.Core.Economy;
using AvatarWorld.Core.Localization;
using UnityEngine;
using UnityEngine.UI;

namespace AvatarWorld.Runtime
{
    /// <summary>
    /// Editor do carro CM01 (video 3 da evidencia de gameplay: fundo rosa, cadeado nos itens de pacote
    /// DLC): preview ao vivo a esquerda (CarGpuRuntime) e, a direita, abas de categoria + grade de
    /// miniaturas com a arte real extraida de resources.assets (ver docs/AVATAR_PETS_VEHICLES_PLAN.md,
    /// atualizacao 2026-12-11). 7 categorias do jogador: pintura, rodas, amuleto, teto, adesivo,
    /// adesivo grande e banco (seat_center - a unica sub-parte do banco com variedade real,
    /// confirmada pela aba propria "seat" em avatarmaker/thumbs/car/seat; base/encosto/puxador
    /// ficam fixos no padrao, ver CarMakerState.DefaultSelection). 4 carrocerias (CM01-CM04)
    /// trocaveis por uma faixa de icones (so CM01 tem icone proprio extraido - as demais usam o icone
    /// generico "UI_Icon_Car_Preview" com o numero sobreposto, ver tools/export_carmaker_sprites.py).
    /// Itens com sufixo de pacote (_p232/_p235/_p246) aparecem com cadeado e nao sao aplicaveis aqui -
    /// ver NOT_REPRODUCED.md: posse de pacote nao e simulada, so a marcacao visual. Edita uma copia
    /// (_working) que só é gravada em PlayerState.CarSelection e no SaveStore ao confirmar; Voltar
    /// descarta (mesmo padrao de PetEditorScreen/AvatarEditorScreen).
    /// </summary>
    public sealed class CarEditorScreen : MonoBehaviour
    {
        static readonly (string category, string label)[] Tabs =
        {
            ("body_base", "car.cat.body"), ("hub_caps", "car.cat.wheels"), ("car_charm", "car.cat.charm"),
            ("roof_elements", "car.cat.roof"), ("sticker_f", "car.cat.sticker"), ("sticker_full", "car.cat.stickerfull"),
            ("seat_center", "car.cat.seat"),
        };
        const float TabHeight = 110f, CellSize = 180f;
        static readonly Vector3 CarCenter = new Vector3(1.2f, 2.3f, 0f);
        static readonly Color BreedOn = new Color(0.9f, 0.6f, 0.75f), BreedOff = Color.white;

        SaveStore _saves;
        PlayerState _playerState;
        Action _onClose;
        Camera _camera;
        Canvas _frontCanvas;
        CarGpuRuntime _car;
        CarMakerState _working;
        RectTransform _grid;
        Text _toast;
        float _toastUntil;
        bool _closing;
        Font _font;
        string _category = "hub_caps";
        readonly Dictionary<string, Sprite> _art = new Dictionary<string, Sprite>();
        readonly Dictionary<string, Image> _tabButtons = new Dictionary<string, Image>();
        readonly Dictionary<string, Image> _breedButtons = new Dictionary<string, Image>();

        public bool Saved { get; private set; }

        public void Begin(SaveStore saves, PlayerState state, Action onClose)
        {
            _saves = saves ?? throw new ArgumentNullException(nameof(saves));
            _playerState = state ?? throw new ArgumentNullException(nameof(state));
            _onClose = onClose;
            _font = Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf");
            _working = CarMakerState.FromPlayerState(_playerState);
            UiSceneBuilder.EnsureEventSystem();

            _camera = new GameObject("CarEditorCamera", typeof(Camera)).GetComponent<Camera>();
            _camera.transform.SetParent(transform, false);
            _camera.tag = "MainCamera";
            _camera.orthographic = true;
            _camera.orthographicSize = 6.4f;
            _camera.clearFlags = CameraClearFlags.SolidColor;
            _camera.backgroundColor = new Color(0.98f, 0.86f, 0.90f); // fundo rosa (video 3)
            _camera.transform.position = new Vector3(CarCenter.x - 2.3f, CarCenter.y, -10f);

            var carHost = new GameObject("Carro em edicao");
            carHost.transform.SetParent(transform, false);
            _car = carHost.AddComponent<CarGpuRuntime>();
            _car.Configure(_working, Vector3.zero, 1f);

            _frontCanvas = NewCanvas();
            BuildFront();
            SelectCategory(_category);
        }

        Canvas NewCanvas()
        {
            var go = new GameObject("CarEditorCanvas", typeof(RectTransform), typeof(Canvas), typeof(CanvasScaler), typeof(GraphicRaycaster));
            go.transform.SetParent(transform, false);
            var canvas = go.GetComponent<Canvas>();
            canvas.renderMode = RenderMode.ScreenSpaceCamera;
            canvas.worldCamera = _camera;
            canvas.planeDistance = 10f;
            var scaler = go.GetComponent<CanvasScaler>();
            scaler.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
            scaler.referenceResolution = new Vector2(2048f, 1024f);
            scaler.screenMatchMode = CanvasScaler.ScreenMatchMode.Expand;
            return canvas;
        }

        void BuildFront()
        {
            Button("BackButton", _frontCanvas.transform, Art("Slots/back"), new Vector2(0, 1), new Vector2(92.5f, -91f), new Vector2(146f, 143f), Back);
            Button("DoneButton", _frontCanvas.transform, Art("AvatarMaker/done"), new Vector2(0, 0), new Vector2(95f, 94f), new Vector2(151f, 149f), Done);
            BuildBreedSwitcher();

            var panel = NewImage("Panel", _frontCanvas.transform, null, new Color(0.995f, 0.94f, 0.96f));
            var pr = panel.rectTransform;
            pr.anchorMin = new Vector2(1, 0); pr.anchorMax = new Vector2(1, 1);
            pr.pivot = new Vector2(1, 0.5f); pr.sizeDelta = new Vector2(820f, 0); pr.anchoredPosition = Vector2.zero;
            panel.raycastTarget = true;

            for (int i = 0; i < Tabs.Length; i++)
            {
                var (category, labelKey) = Tabs[i];
                var tab = Button("Tab_" + category, pr, null, new Vector2(0.5f, 1f),
                    new Vector2(0f, -40f - i * TabHeight), new Vector2(760f, TabHeight - 10f), () => SelectCategory(category));
                _tabButtons[category] = tab;
                var label = NewText("Tab_" + category + "_Label", tab.transform, 44, new Color(0.45f, 0.2f, 0.6f));
                Stretch(label.rectTransform);
                label.text = Loc.Get(labelKey);
            }

            var gridViewportGo = new GameObject("GridViewport", typeof(RectTransform), typeof(RectMask2D), typeof(ScrollRect));
            gridViewportGo.transform.SetParent(pr, false);
            var viewportRect = (RectTransform)gridViewportGo.transform;
            viewportRect.anchorMin = new Vector2(0, 0); viewportRect.anchorMax = new Vector2(1, 1);
            viewportRect.offsetMin = new Vector2(20f, 20f);
            viewportRect.offsetMax = new Vector2(-20f, -40f - Tabs.Length * TabHeight);
            var content = new GameObject("GridContent", typeof(RectTransform), typeof(GridLayoutGroup), typeof(ContentSizeFitter));
            content.transform.SetParent(gridViewportGo.transform, false);
            _grid = (RectTransform)content.transform;
            _grid.anchorMin = new Vector2(0, 1); _grid.anchorMax = new Vector2(0, 1); _grid.pivot = new Vector2(0, 1);
            var layout = content.GetComponent<GridLayoutGroup>();
            layout.cellSize = new Vector2(CellSize, CellSize);
            layout.spacing = new Vector2(10f, 10f);
            var fitter = content.GetComponent<ContentSizeFitter>();
            fitter.verticalFit = ContentSizeFitter.FitMode.PreferredSize;
            var scroll = gridViewportGo.GetComponent<ScrollRect>();
            scroll.content = _grid; scroll.horizontal = false; scroll.vertical = true;

            _toast = NewText("Toast", _frontCanvas.transform, 46, Color.white);
            Place(_toast.rectTransform, new Vector2(0.5f, 0.08f), Vector2.zero, new Vector2(1400f, 90f));
            _toast.enabled = false;
        }

        void BuildBreedSwitcher()
        {
            var breeds = CarMakerState.Breeds;
            for (int i = 0; i < breeds.Count; i++)
            {
                string breed = breeds[i];
                var sprite = Art(breed == "cm01" ? "CarsMaker/sprites/CM01" : "CarsMaker/sprites/UI_Icon_Car_Preview");
                var btn = Button("Breed_" + breed, _frontCanvas.transform, sprite, new Vector2(0, 1),
                    new Vector2(260f + i * 150f, -75f), new Vector2(130f, 130f), () => SelectBreed(breed));
                _breedButtons[breed] = btn;
                if (breed != "cm01") // sem icone proprio extraido - numero sobreposto no icone generico
                {
                    var label = NewText("Breed_" + breed + "_Label", btn.transform, 48, Color.white);
                    Stretch(label.rectTransform);
                    label.text = (i + 1).ToString();
                }
            }
            HighlightBreed(_working.Breed);
        }

        void SelectBreed(string breed)
        {
            if (_working.Breed == breed) return;
            UiSound.PlayClick();
            _working.SelectBreed(breed);
            _car.Configure(_working, Vector3.zero, 1f);
            HighlightBreed(breed);
        }

        void HighlightBreed(string breed)
        {
            foreach (var kv in _breedButtons) kv.Value.color = kv.Key == breed ? BreedOn : BreedOff;
        }

        void SelectCategory(string category)
        {
            _category = category;
            foreach (var kv in _tabButtons) kv.Value.color = kv.Key == category ? new Color(0.9f, 0.6f, 0.75f) : new Color(0.98f, 0.9f, 0.93f);
            foreach (Transform child in _grid) Destroy(child.gameObject);

            // "Nenhum" so para categorias opcionais no original (comecam sem nada selecionado); rodas
            // e pintura sempre mostram algo, entao nao oferecem a opcao de remover.
            if (CarMakerState.OptionalCategories.Contains(category))
            {
                var noneCell = BuildCell("(nenhum)", null, false);
                noneCell.GetComponent<Button>().onClick.AddListener(() => Apply(category, ""));
            }
            foreach (var item in CarMakerCatalog.ItemsFor(category))
            {
                var tex = Resources.Load<Texture2D>("CarsMaker/sprites/" + item.sprite);
                var sprite = tex != null ? Sprite.Create(tex, new Rect(0, 0, tex.width, tex.height), new Vector2(item.pivotX, item.pivotY), item.ppu) : null;
                var cell = BuildCell(null, sprite, item.locked);
                string id = item.id; bool locked = item.locked;
                cell.GetComponent<Button>().onClick.AddListener(() => { if (locked) ShowToast(Loc.Get("car.locked")); else Apply(category, id); });
            }
        }

        GameObject BuildCell(string textFallback, Sprite sprite, bool locked)
        {
            var go = new GameObject("Cell", typeof(RectTransform), typeof(Image), typeof(Button));
            go.transform.SetParent(_grid, false);
            var image = go.GetComponent<Image>();
            image.sprite = sprite; image.color = Color.white; image.preserveAspect = true;
            if (image.sprite == null) image.color = new Color(0.9f, 0.9f, 0.9f);
            var button = go.GetComponent<Button>();
            button.targetGraphic = image;
            if (textFallback != null)
            {
                var label = NewText("Label", go.transform, 30, new Color(0.4f, 0.4f, 0.4f));
                Stretch(label.rectTransform);
                label.text = textFallback;
            }
            if (locked)
            {
                var overlay = NewImage("LockOverlay", go.transform, null, new Color(0f, 0f, 0f, 0.45f));
                Stretch(overlay.rectTransform);
                var lockLabel = NewText("LockGlyph", go.transform, 56, Color.white);
                Stretch(lockLabel.rectTransform);
                lockLabel.text = "\U0001F512"; // cadeado: sem icone proprio extraido (ver video 3)
            }
            return go;
        }

        void Apply(string category, string itemId)
        {
            UiSound.PlayClick();
            _working.Select(category, itemId);
            _car.Apply(_working);
        }

        void ShowToast(string message)
        {
            _toast.text = message; _toast.enabled = true; _toastUntil = Time.unscaledTime + 2f;
        }

        void Update()
        {
            if (_toast != null && _toast.enabled && Time.unscaledTime > _toastUntil) _toast.enabled = false;
        }

        void Done()
        {
            if (_closing) return;
            UiSound.PlayClick();
            _working.SaveTo(_playerState);
            try { _saves.Save(_playerState); }
            catch (Exception e) when (e is System.IO.IOException || e is UnauthorizedAccessException)
            {
                ShowToast(Loc.Get("car.savefail"));
                return;
            }
            Saved = true;
            Close();
        }

        void Back()
        {
            if (_closing) return;
            UiSound.PlayClick();
            Close(); // descarta _working: PlayerState so e tocado em Done
        }

        void Close()
        {
            _closing = true;
            var close = _onClose;
            _onClose = null;
            close?.Invoke();
        }

        // ---------- helpers ----------

        Sprite Art(string path)
        {
            if (_art.TryGetValue(path, out var cached)) return cached;
            var tex = Resources.Load<Texture2D>(path);
            if (tex == null) return null;
            var sprite = Sprite.Create(tex, new Rect(0, 0, tex.width, tex.height), new Vector2(0.5f, 0.5f), 100f);
            _art[path] = sprite;
            return sprite;
        }

        static void Stretch(RectTransform rect)
        {
            rect.anchorMin = Vector2.zero; rect.anchorMax = Vector2.one; rect.offsetMin = rect.offsetMax = Vector2.zero;
        }

        static void Place(RectTransform rect, Vector2 anchor, Vector2 position, Vector2 size)
        {
            rect.anchorMin = rect.anchorMax = anchor;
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
            Place(image.rectTransform, anchor, position, size);
            image.raycastTarget = true;
            var button = image.gameObject.AddComponent<Button>();
            button.targetGraphic = image;
            button.onClick.AddListener(() => onClick());
            return image;
        }
    }
}
