using System;
using System.Collections.Generic;
using AvatarWorld.Core.Avatar;
using AvatarWorld.Core.Localization;
using UnityEngine;
using UnityEngine.UI;

namespace AvatarWorld.Runtime
{
    /// <summary>Offline speech picker owned by one interior and bound to its player avatar.</summary>
    public sealed class AvatarSpeechOverlay : MonoBehaviour
    {
        const int PageSize = 8;
        const float BubbleSeconds = 3f;
        RectTransform _canvas, _menu, _panel, _rows, _bubble;
        Button _toggle;
        Camera _camera;
        AvatarGpuRuntime _avatar;
        Transform _speaker;
        Font _font;
        Text _title, _bubbleText, _pageLabel;
        Button _prev, _next, _back;
        InputField _search;
        Text _empty;
        bool _searching;
        readonly List<Choice> _choices = new List<Choice>();
        AvatarSpeechCatalog _catalog;
        AvatarSpeechGroup _group;
        string _category;
        int _page;
        float _expires;
        bool _showingBubble;

        struct Choice
        {
            public string Text;
            public Action Pick;
        }

        public void Begin(RectTransform canvas, Camera camera, AvatarGpuRuntime avatar)
        {
            var source = Resources.Load<TextAsset>("AvatarSpeech/character");
            if (source == null || avatar == null) return;
            _catalog = JsonUtility.FromJson<AvatarSpeechCatalog>(source.text);
            if (_catalog == null || _catalog.groups == null || _catalog.groups.Length == 0) return;
            _canvas = canvas;
            _camera = camera;
            _avatar = avatar;
            _font = Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf");
            _toggle = MakeButton("SpeechToggle", canvas, Loc.Get("speech.title"), Open,
                new Vector2(1f, 0f), new Vector2(1f, 0f), new Vector2(-244f, 30f), new Vector2(-24f, 118f));
            _toggle.gameObject.SetActive(false);
        }

        bool CanSpeak => _camera != null && _avatar != null && _avatar.isActiveAndEnabled && _avatar.IsReady &&
            _avatar.Kind == AvatarKind.Adult && _avatar.AvatarTransform != null;

        void LateUpdate()
        {
            if (_toggle == null) return;
            bool available = CanSpeak;
            _toggle.gameObject.SetActive(available);
            if (!available)
            {
                CloseMenu();
                HideBubble();
                return;
            }
            if (_menu != null && _menu.gameObject.activeSelf && _speaker != _avatar.AvatarTransform) CloseMenu();
            if (!_showingBubble) return;
            if (_speaker == null || _speaker != _avatar.AvatarTransform || Time.unscaledTime >= _expires)
            {
                HideBubble();
                return;
            }
            PlaceBubble();
        }

        void OnDisable()
        {
            CloseMenu();
            HideBubble();
        }

        void Open()
        {
            if (!CanSpeak || (_menu != null && _menu.gameObject.activeSelf)) return;
            UiSound.PlayClick();
            HideBubble();
            _speaker = _avatar.AvatarTransform;
            if (_menu == null) BuildMenu();
            _menu.gameObject.SetActive(true);
            _menu.SetAsLastSibling();
            _category = null;
            _group = null;
            _searching = false;
            Refresh();
        }

        void CloseMenu()
        {
            _searching = false;
            if (_menu != null) _menu.gameObject.SetActive(false);
            if (!_showingBubble) _speaker = null;
            _category = null;
            _group = null;
        }

        void BuildMenu()
        {
            _menu = Rect("SpeechMenu", _canvas, Vector2.zero, Vector2.one);
            _menu.gameObject.AddComponent<Image>().color = new Color(0, 0, 0, 0.53f);
            _panel = Rect("Panel", _menu, new Vector2(0.14f, 0.09f), new Vector2(0.86f, 0.91f));
            _panel.gameObject.AddComponent<Image>().color = new Color(0.14f, 0.13f, 0.22f, 1f);
            _title = Label("Title", _panel, "", new Vector2(0.13f, 0.88f), new Vector2(0.86f, 0.99f), 40);
            MakeButton("Close", _panel, "×", CloseMenu, new Vector2(0.865f, 0.88f), new Vector2(0.99f, 0.99f));
            _back = MakeButton("Back", _panel, "‹", GoBack, new Vector2(0.01f, 0.88f), new Vector2(0.135f, 0.99f));
            _rows = Rect("Choices", _panel, new Vector2(0.035f, 0.13f), new Vector2(0.965f, 0.865f));
            BuildSearch();
            _empty = Label("NoSearchResults", _panel, Loc.Get("speech.search.empty"),
                new Vector2(0.035f, 0.22f), new Vector2(0.965f, 0.60f), 36);
            _pageLabel = Label("Page", _panel, "", new Vector2(0.32f, 0.005f), new Vector2(0.68f, 0.115f), 32);
            _prev = MakeButton("PreviousPage", _panel, "‹", () => ChangePage(-1), new Vector2(0.15f, 0.01f), new Vector2(0.32f, 0.11f));
            _next = MakeButton("NextPage", _panel, "›", () => ChangePage(1), new Vector2(0.68f, 0.01f), new Vector2(0.85f, 0.11f));
        }

        void BuildSearch()
        {
            var rect = Rect("SearchField", _panel, new Vector2(0.035f, 0.74f), new Vector2(0.965f, 0.86f));
            var image = rect.gameObject.AddComponent<Image>();
            image.color = new Color(0.29f, 0.20f, 0.43f);
            var text = Label("Query", rect, "", new Vector2(0.025f, 0.04f), new Vector2(0.975f, 0.96f), 36);
            text.alignment = TextAnchor.MiddleLeft;
            text.resizeTextForBestFit = false;
            var placeholder = Label("Placeholder", rect, Loc.Get("speech.search"),
                new Vector2(0.025f, 0.04f), new Vector2(0.975f, 0.96f), 36);
            placeholder.alignment = TextAnchor.MiddleLeft;
            placeholder.color = new Color(1f, 1f, 1f, 0.64f);

            _search = rect.gameObject.AddComponent<InputField>();
            _search.targetGraphic = image;
            _search.textComponent = text;
            _search.placeholder = placeholder;
            _search.lineType = InputField.LineType.SingleLine;
            _search.characterLimit = 64;
            _search.onValueChanged.AddListener(_ => { if (_searching) Refresh(); });
        }

        void OpenSearch()
        {
            _search.SetTextWithoutNotify("");
            _searching = true;
            Refresh();
        }

        void GoBack()
        {
            if (_searching) _searching = false;
            else if (_group != null) _group = null;
            else _category = null;
            Refresh();
        }

        void Refresh()
        {
            _page = 0;
            _choices.Clear();
            _search.gameObject.SetActive(_searching);
            _rows.anchorMax = new Vector2(0.965f, _searching ? 0.725f : 0.865f);
            if (_searching)
            {
                _title.text = Loc.Get("speech.search");
                AddPhrases(_catalog.Search(_search.text, Loc.Current));
            }
            else if (_group != null)
            {
                _title.text = GroupLabel(_group);
                AddPhrases(_group.phrases);
            }
            else if (_category != null)
            {
                _title.text = Loc.Get("speech." + _category);
                foreach (var group in _catalog.groups)
                    if (group.category == _category)
                        _choices.Add(new Choice { Text = GroupLabel(group), Pick = () => { _group = group; Refresh(); } });
            }
            else
            {
                _title.text = Loc.Get("speech.title");
                _choices.Add(new Choice { Text = Loc.Get("speech.search"), Pick = OpenSearch });
                var added = new HashSet<string>();
                foreach (var group in _catalog.groups)
                {
                    var category = group.category;
                    if (added.Add(category))
                        _choices.Add(new Choice { Text = Loc.Get("speech." + category), Pick = () => { _category = category; Refresh(); } });
                }
            }
            _back.gameObject.SetActive(_searching || _category != null);
            _empty.text = Loc.Get("speech.search.empty");
            _empty.gameObject.SetActive(_searching && !string.IsNullOrWhiteSpace(_search.text) && _choices.Count == 0);
            RenderPage();
        }

        void AddPhrases(IEnumerable<AvatarSpeechPhrase> phrases)
        {
            foreach (var phrase in phrases)
            {
                string text = phrase.Text(Loc.Current);
                if (!string.IsNullOrWhiteSpace(text))
                    _choices.Add(new Choice { Text = text, Pick = () => Speak(phrase) });
            }
        }

        static string GroupLabel(AvatarSpeechGroup group) => Loc.Get("speech." + group.subcategory);

        void ChangePage(int delta)
        {
            int selected = _page + delta;
            if (selected < 0 || selected >= PageCount) return;
            _page = selected;
            RenderPage();
        }

        int PageCount => Mathf.Max(1, (_choices.Count + PageSize - 1) / PageSize);

        void RenderPage()
        {
            foreach (Transform row in _rows)
            {
                row.gameObject.SetActive(false);
                Destroy(row.gameObject);
            }
            for (int i = 0; i < PageSize && _page * PageSize + i < _choices.Count; i++)
            {
                var choice = _choices[_page * PageSize + i];
                MakeButton("Choice", _rows, choice.Text, choice.Pick,
                    new Vector2(0f, 1f - (i + 1f) / PageSize + 0.008f),
                    new Vector2(1f, 1f - i / (float)PageSize - 0.008f));
            }
            _prev.gameObject.SetActive(PageCount > 1);
            _next.gameObject.SetActive(PageCount > 1);
            _prev.interactable = _page > 0;
            _next.interactable = _page + 1 < PageCount;
            _pageLabel.text = PageCount > 1 ? (_page + 1) + " / " + PageCount : "";
        }

        void Speak(AvatarSpeechPhrase phrase)
        {
            if (!CanSpeak || _speaker != _avatar.AvatarTransform)
            {
                CloseMenu();
                HideBubble();
                return;
            }
            string text = phrase.Text(Loc.Current);
            if (string.IsNullOrWhiteSpace(text)) return;
            _avatar.TryPreviewAnimation(phrase.animationName, AvatarKinds.IdleAnimation(_avatar.Kind));
            if (_bubble == null)
            {
                _bubble = Rect("SpeechBubble", _canvas, new Vector2(0.5f, 0.5f), new Vector2(0.5f, 0.5f));
                var image = _bubble.gameObject.AddComponent<Image>();
                image.color = new Color(0.16f, 0.12f, 0.22f, 0.94f);
                image.raycastTarget = false;
                _bubbleText = Label("Text", _bubble, "", new Vector2(0.045f, 0.06f), new Vector2(0.955f, 0.94f), 32);
            }
            _bubbleText.text = text;
            _bubble.SetAsLastSibling();
            _showingBubble = true;
            _expires = Time.unscaledTime + BubbleSeconds;
            CloseMenu();
            PlaceBubble();
        }

        void HideBubble()
        {
            _showingBubble = false;
            _speaker = null;
            if (_bubble != null) _bubble.gameObject.SetActive(false);
        }

        void PlaceBubble()
        {
            var screen = _camera.WorldToScreenPoint(_speaker.position + Vector3.up * 1.28f);
            var pixels = _camera.pixelRect;
            Vector2 point;
            bool projected = RectTransformUtility.ScreenPointToLocalPointInRectangle(_canvas, screen, null, out point);
            bool visible = screen.z > 0f && pixels.Contains(new Vector2(screen.x, screen.y)) && projected;
            _bubble.gameObject.SetActive(visible);
            if (!visible) return;
            var bounds = _canvas.rect;
            _bubble.sizeDelta = new Vector2(Mathf.Min(520f, bounds.width * 0.8f), 108f);
            var halfSize = _bubble.sizeDelta * 0.5f;
            // Convert the local projection to the centre-based anchor used by the bubble.
            point.x = Mathf.Clamp(point.x, bounds.xMin + halfSize.x, bounds.xMax - halfSize.x);
            point.y = Mathf.Clamp(point.y, bounds.yMin + halfSize.y, bounds.yMax - halfSize.y);
            _bubble.anchoredPosition = point - bounds.center;
        }

        static RectTransform Rect(string name, Transform parent, Vector2 min, Vector2 max,
            Vector2 offsetMin = default, Vector2 offsetMax = default)
        {
            var rect = (RectTransform)new GameObject(name, typeof(RectTransform)).transform;
            rect.SetParent(parent, false);
            rect.anchorMin = min;
            rect.anchorMax = max;
            rect.offsetMin = offsetMin;
            rect.offsetMax = offsetMax;
            return rect;
        }

        Button MakeButton(string name, Transform parent, string text, Action click, Vector2 min, Vector2 max,
            Vector2 offsetMin = default, Vector2 offsetMax = default)
        {
            var rect = Rect(name, parent, min, max, offsetMin, offsetMax);
            var image = rect.gameObject.AddComponent<Image>();
            image.color = new Color(0.37f, 0.24f, 0.54f, 1f);
            var button = rect.gameObject.AddComponent<Button>();
            button.targetGraphic = image;
            button.onClick.AddListener(() => click());
            Label("Text", rect, text, new Vector2(0.03f, 0.04f), new Vector2(0.97f, 0.96f), 36);
            return button;
        }

        Text Label(string name, Transform parent, string value, Vector2 min, Vector2 max, int size)
        {
            var label = Rect(name, parent, min, max).gameObject.AddComponent<Text>();
            label.font = _font;
            label.color = Color.white;
            label.alignment = TextAnchor.MiddleCenter;
            label.fontSize = size;
            label.resizeTextForBestFit = true;
            label.resizeTextMinSize = 12;
            label.resizeTextMaxSize = size;
            label.supportRichText = false;
            label.raycastTarget = false;
            label.text = value;
            return label;
        }
    }
}
