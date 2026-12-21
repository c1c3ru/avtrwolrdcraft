using System;
using System.Collections.Generic;
using AvatarWorld.Core.Avatar;
using UnityEngine;
using UnityEngine.UI;

namespace AvatarWorld.Runtime
{
    /// <summary>Scene-specific catalog with isolated animation previews; no item interaction is implied.</summary>
    public sealed class SceneInteractionsScreen : MonoBehaviour
    {
        const int PageSize = 7;
        readonly List<(string label, string clip)> _rows = new List<(string, string)>();
        readonly List<GameObject> _displayed = new List<GameObject>();
        RectTransform _panel;
        Font _font;
        Action _onClose;
        Func<string, bool> _canPreview, _tryPreview;
        Text _pageLabel, _status;
        Button _previous, _next;
        int _page;
        int _otherAvatarCount;

        public void Begin(List<(SceneCAInstanceInfo info, CAHandlerEntry handler)> interactions, Action onClose,
            Func<string, bool> canPreview = null, Func<string, bool> tryPreview = null,
            int avatarSpineType = (int)ContextualAnimationRules.SpineKind.Character)
        {
            _onClose = onClose;
            // Só oferece as interações do tipo de avatar atual (#219, etapa 1); as demais são contadas, não listadas.
            interactions = CAEligibilityRules.ForAvatar(interactions, avatarSpineType, out var excluded);
            excluded.TryGetValue(CAEligibility.OtherSpineType, out _otherAvatarCount);
            _canPreview = canPreview;
            _tryPreview = tryPreview;
            _font = Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf");
            if (interactions != null)
            {
                foreach (var (info, handler) in interactions)
                {
                    if (handler?.configs == null) continue;
                    for (int i = 0; i < handler.configs.Length; i++)
                    {
                        var config = handler.configs[i];
                        if (config == null || string.IsNullOrEmpty(config.name)) continue;
                        _rows.Add(($"{handler.folderName} / {config.name} ({info.Count}×)",
                            SceneCAPreview.ClipFor(info, handler, i, avatarSpineType)));
                    }
                }
            }

            var canvasGo = new GameObject("SceneInteractionsCanvas", typeof(RectTransform), typeof(Canvas),
                typeof(CanvasScaler), typeof(GraphicRaycaster));
            canvasGo.transform.SetParent(transform, false);
            var canvas = canvasGo.GetComponent<Canvas>();
            canvas.renderMode = RenderMode.ScreenSpaceOverlay;
            canvas.overrideSorting = true;
            canvas.sortingOrder = 720;
            var scaler = canvasGo.GetComponent<CanvasScaler>();
            scaler.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
            scaler.referenceResolution = new Vector2(2048f, 1024f);
            scaler.screenMatchMode = CanvasScaler.ScreenMatchMode.Expand;
            var scrim = Box("Scrim", canvasGo.transform, Vector2.zero, Vector2.one, 0, 0, 0, 0);
            scrim.gameObject.AddComponent<Image>().color = new Color(0f, 0f, 0f, .58f);
            var center = new Vector2(.5f, .5f);
            _panel = Box("Panel", scrim, center, center, -550, -390, 550, 390);
            _panel.gameObject.AddComponent<Image>().color = new Color(.08f, .08f, .10f, .98f);
            Label("Interações desta cena", 35, -508, 294, 350, 367);
            _status = Label("Prévia no avatar adulto, sem ação sobre os objetos.", 25, -508, 244, 508, 295);
            MakeButton("Fechar", 362, 296, 508, 361, Close);
            _previous = MakeButton("‹", -500, -358, -385, -290, () => Move(-1));
            _next = MakeButton("›", 386, -358, 501, -290, () => Move(1));
            _pageLabel = Label("", 27, -96, -358, 211, -290);
            RenderPage();
        }

        int PageCount => Math.Max(1, (_rows.Count + PageSize - 1) / PageSize);

        void Move(int direction)
        {
            _page = Math.Max(0, Math.Min(PageCount - 1, _page + direction));
            RenderPage();
        }

        void RenderPage()
        {
            foreach (var row in _displayed)
            {
                row.SetActive(false);
                if (Application.isPlaying) Destroy(row);
                else DestroyImmediate(row);
            }
            _displayed.Clear();
            if (_rows.Count == 0)
                _status.text = _otherAvatarCount > 0
                    ? $"Nenhuma interação para este avatar ({_otherAvatarCount} de outro tipo)."
                    : "Nenhuma interação resolvida nesta cena.";
            int start = _page * PageSize;
            for (int i = start; i < Math.Min(start + PageSize, _rows.Count); i++)
            {
                var row = _rows[i];
                int top = 236 - (i - start) * 70;
                _displayed.Add(Label(row.label, 26, -508, top - 61, 296, top).gameObject);
                string clip = row.clip;
                bool ready = clip != null && _canPreview?.Invoke(clip) == true;
                var button = MakeButton(ready ? "Prévia" : "Indisponível", 310, top - 58, 508, top - 3,
                    () =>
                    {
                        if (_tryPreview?.Invoke(clip) == true) Close();
                        else _status.text = "Prévia indisponível no avatar atual.";
                    });
                button.interactable = ready;
                _displayed.Add(button.gameObject);
            }
            _previous.interactable = _page > 0;
            _next.interactable = _page + 1 < PageCount;
            _pageLabel.text = $"{_page + 1} / {PageCount}";
        }

        void Close()
        {
            gameObject.SetActive(false);
            _onClose?.Invoke();
            if (Application.isPlaying) Destroy(gameObject);
            else DestroyImmediate(gameObject);
        }

        static RectTransform Box(string name, Transform parent, Vector2 min, Vector2 max,
            float x0, float y0, float x1, float y1)
        {
            var rect = (RectTransform)new GameObject(name, typeof(RectTransform)).transform;
            rect.SetParent(parent, false);
            rect.anchorMin = min;
            rect.anchorMax = max;
            rect.offsetMin = new Vector2(x0, y0);
            rect.offsetMax = new Vector2(x1, y1);
            return rect;
        }

        Text Label(string value, int size, float x0, float y0, float x1, float y1)
        {
            var center = new Vector2(.5f, .5f);
            return AddText(Box("Label", _panel, center, center, x0, y0, x1, y1), value, size, TextAnchor.MiddleLeft);
        }

        Text AddText(RectTransform rect, string value, int size, TextAnchor anchor)
        {
            var text = rect.gameObject.AddComponent<Text>();
            text.font = _font;
            text.fontSize = size;
            text.text = value;
            text.color = Color.white;
            text.alignment = anchor;
            text.raycastTarget = false;
            return text;
        }

        Button MakeButton(string title, float x0, float y0, float x1, float y1, Action action)
        {
            var center = new Vector2(.5f, .5f);
            var rect = Box(title, _panel, center, center, x0, y0, x1, y1);
            var image = rect.gameObject.AddComponent<Image>();
            image.color = new Color(.22f, .30f, .47f);
            var button = rect.gameObject.AddComponent<Button>();
            button.targetGraphic = image;
            button.onClick.AddListener(() => { UiSound.PlayClick(); action(); });
            AddText(Box("Text", rect, Vector2.zero, Vector2.one, 0, 0, 0, 0), title, 24, TextAnchor.MiddleCenter);
            return button;
        }
    }
}
