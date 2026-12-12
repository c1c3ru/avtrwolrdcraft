using System.Collections.Generic;
using AvatarWorld.Core.Economy;
using UnityEngine;

namespace AvatarWorld.Runtime
{
    /// <summary>
    /// Desenha a carroceria (CM01-CM04, conforme CarMakerState.Breed) em repouso (porta fechada, farol
    /// apagado, porta-malas fechado) a partir de Resources/CarsMaker/catalog.json: um SpriteRenderer
    /// por no da carroceria (posicao/ordem extraidas do original, ver tools/export_carmaker_sprites.py).
    /// Pecas fixas (porta, vidro, parachoque, etc.) nunca trocam; as editaveis (hub_caps, car_charm,
    /// roof_elements, sticker_f, sticker_full, seat_*) trocam de sprite, ou ficam escondidas (selecao
    /// ""), conforme o CarMakerState. Mudar de carroceria exige Configure de novo (a arvore toda troca),
    /// nao so Apply. Doors/lights/porta-malas abertos sao estado de interacao da cena, nao de
    /// customizacao - nao reproduzidos aqui.
    /// </summary>
    public sealed class CarGpuRuntime : MonoBehaviour
    {
        static readonly Dictionary<string, Sprite> _sprites = new Dictionary<string, Sprite>();
        readonly List<(string category, SpriteRenderer renderer)> _editable = new List<(string, SpriteRenderer)>();

        public void Configure(CarMakerState state, Vector3 origin, float scale)
        {
            foreach (Transform child in transform) Destroy(child.gameObject);
            _editable.Clear();
            foreach (var node in CarMakerCatalog.ShellFor(state.Breed))
            {
                var go = new GameObject(node.path);
                go.transform.SetParent(transform, false);
                go.transform.localPosition = origin + new Vector3(node.x * scale, node.y * scale, 0f);
                go.transform.localScale = Vector3.one * scale;
                var renderer = go.AddComponent<SpriteRenderer>();
                renderer.sortingOrder = node.sortingOrder;
                if (!string.IsNullOrEmpty(node.sprite)) renderer.sprite = LoadSprite(node.sprite);
                if (!string.IsNullOrEmpty(node.category)) _editable.Add((node.category, renderer));
            }
            Apply(state);
        }

        public void Apply(CarMakerState state)
        {
            foreach (var (category, renderer) in _editable)
            {
                var item = CarMakerCatalog.FindItem(category, state.Get(category));
                if (item == null) { renderer.sprite = null; renderer.enabled = false; continue; }
                renderer.enabled = true;
                renderer.sprite = LoadSprite(item.sprite);
            }
        }

        static Sprite LoadSprite(string spriteName)
        {
            if (string.IsNullOrEmpty(spriteName)) return null;
            if (_sprites.TryGetValue(spriteName, out var cached)) return cached;
            var tex = Resources.Load<Texture2D>("CarsMaker/sprites/" + spriteName);
            if (tex == null) return null;
            CarMakerCatalog.SpriteInfoFor(spriteName, out var pivot, out var ppu);
            var sprite = Sprite.Create(tex, new Rect(0, 0, tex.width, tex.height), pivot, ppu);
            _sprites[spriteName] = sprite;
            return sprite;
        }
    }
}
