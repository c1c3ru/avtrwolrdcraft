using System;
using System.Collections.Generic;
using AvatarWorld.Core.Avatar;
using UnityEngine;
using UnityEngine.UI;

namespace AvatarWorld.Runtime
{
    /// <summary>
    /// Piloto da ligação cena→catálogo de animação contextual (Fase 4, 2026-12-01): mostra, pra esta
    /// cena, quais interações já têm nome de catálogo real resolvido (`tools/export_scene_ca_instances.py`,
    /// via `out/recon/tasks/T035/contextual-links.json` - sem desmontagem) e quais animações cada uma tem.
    /// Só informativo por enquanto: o avatar desta tela usa `AvatarGpuRuntime`, não
    /// `CharacterDragController` (de quem `BehaviorMenuScreen`/`PlayContextualAnimation` dependem), então
    /// tocar numa animação ainda não a reproduz de verdade - isso é o próximo passo real, não fingido
    /// aqui. Posição exata de cada instância na cena também não está disponível (precisaria do datapack
    /// original); por isso é uma lista "o que existe aqui", não um toque no objeto exato.
    /// </summary>
    public sealed class SceneInteractionsScreen : MonoBehaviour
    {
        Font _font;
        RectTransform _root;
        Action _onClose;

        public void Begin(List<(SceneCAInstanceInfo info, CAHandlerEntry handler)> interactions, Action onClose)
        {
            _onClose = onClose;
            _font = Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf");
            Build(interactions);
        }

        void Build(List<(SceneCAInstanceInfo info, CAHandlerEntry handler)> interactions)
        {
            var canvasGo = new GameObject("SceneInteractionsCanvas", typeof(RectTransform), typeof(Canvas), typeof(CanvasScaler), typeof(GraphicRaycaster));
            canvasGo.transform.SetParent(transform, false);
            _root = (RectTransform)canvasGo.transform;
            var canvas = canvasGo.GetComponent<Canvas>();
            canvas.renderMode = RenderMode.ScreenSpaceOverlay;
            canvas.overrideSorting = true;
            canvas.sortingOrder = 720;
            var scaler = canvasGo.GetComponent<CanvasScaler>();
            scaler.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
            scaler.referenceResolution = new Vector2(2048f, 1024f);
            scaler.screenMatchMode = CanvasScaler.ScreenMatchMode.Expand;

            var panelGo = new GameObject("Panel", typeof(RectTransform), typeof(Image));
            panelGo.transform.SetParent(_root, false);
            var panelRect = (RectTransform)panelGo.transform;
            panelRect.anchorMin = panelRect.anchorMax = new Vector2(0.5f, 0.5f);
            panelRect.sizeDelta = new Vector2(820f, 700f);
            panelGo.GetComponent<Image>().color = new Color(0.08f, 0.08f, 0.1f, 0.96f);

            AddLine(panelGo.transform, "Interações desta cena", 0, 36);

            if (interactions == null || interactions.Count == 0)
            {
                AddLine(panelGo.transform, "Nenhuma interação com nome de catálogo resolvido ainda nesta cena.", 1, 26);
            }
            else
            {
                int row = 1;
                foreach (var (info, handler) in interactions)
                {
                    var configNames = new List<string>();
                    if (handler.configs != null)
                        for (int i = 0; i < handler.configs.Length; i++)
                            configNames.Add(handler.AnimationName(i));
                    string line = handler.folderName + " (" + info.Count + "x na cena): " + string.Join(", ", configNames);
                    AddLine(panelGo.transform, line, row, 24);
                    row++;
                }
            }

            var closeGo = new GameObject("CloseButton", typeof(RectTransform), typeof(Image), typeof(Button));
            closeGo.transform.SetParent(panelGo.transform, false);
            var closeRect = (RectTransform)closeGo.transform;
            closeRect.anchorMin = closeRect.anchorMax = new Vector2(1f, 1f);
            closeRect.anchoredPosition = new Vector2(-50f, -40f);
            closeRect.sizeDelta = new Vector2(70f, 60f);
            var closeImage = closeGo.GetComponent<Image>();
            closeImage.color = new Color(0.3f, 0.3f, 0.3f);
            closeGo.GetComponent<Button>().targetGraphic = closeImage;
            closeGo.GetComponent<Button>().onClick.AddListener(Close);
            var closeLabel = NewText(closeGo.transform, "X", 28);
            var closeLabelRect = (RectTransform)closeLabel.transform;
            closeLabelRect.anchorMin = Vector2.zero;
            closeLabelRect.anchorMax = Vector2.one;
            closeLabelRect.sizeDelta = Vector2.zero;
        }

        void Close()
        {
            _onClose?.Invoke();
            if (Application.isPlaying) Destroy(gameObject);
            else DestroyImmediate(gameObject);
        }

        void AddLine(Transform parent, string text, int row, int fontSize)
        {
            var go = NewText(parent, text, fontSize);
            var rect = (RectTransform)go.transform;
            rect.anchorMin = rect.anchorMax = new Vector2(0f, 1f);
            rect.anchoredPosition = new Vector2(20f, -20f - row * 48f);
            rect.sizeDelta = new Vector2(780f, 44f);
        }

        GameObject NewText(Transform parent, string text, int fontSize)
        {
            var go = new GameObject("Label", typeof(RectTransform), typeof(Text));
            go.transform.SetParent(parent, false);
            var t = go.GetComponent<Text>();
            t.font = _font;
            t.fontSize = fontSize;
            t.text = text;
            t.color = Color.white;
            t.alignment = TextAnchor.UpperLeft;
            t.horizontalOverflow = HorizontalWrapMode.Wrap;
            return go;
        }
    }
}
