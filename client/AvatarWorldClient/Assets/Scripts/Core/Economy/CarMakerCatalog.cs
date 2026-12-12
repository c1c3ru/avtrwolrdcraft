using System;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;

namespace AvatarWorld.Core.Economy
{
    /// <summary>
    /// Carrega Resources/CarsMaker/catalog.json (gerado por tools/export_carmaker_sprites.py a partir do
    /// corpo CM01 e das categorias carsmaker/parts/* do resources.assets original): a carroceria em
    /// repouso (porta fechada, farol apagado, porta-malas fechado) e as categorias trocaveis (hub_caps,
    /// car_charm, roof_elements, sticker_f, sticker_full, seat_*). Itens com sufixo _p232/_p235/_p246 vem
    /// de pacote DLC (Jeep/RV/Family Car) e ficam marcados "locked" (ver NOT_REPRODUCED.md: posse de
    /// pacote nao e simulada aqui, so a marcacao visual do cadeado que a evidencia de video mostra).
    /// </summary>
    public static class CarMakerCatalog
    {
        [Serializable]
        public sealed class Item
        {
            public string id, sprite, unlockFlag;
            public float pivotX, pivotY, ppu;
            public int w, h;
            public bool locked;
        }

        [Serializable]
        public sealed class Category
        {
            public string name;
            public List<Item> items;
        }

        [Serializable]
        public sealed class ShellNode
        {
            public string path, sprite, category;
            public float x, y;
            public int sortingOrder;
        }

        [Serializable]
        sealed class SpriteInfo
        {
            public string name;
            public float pivotX, pivotY, ppu;
            public int w, h;
        }

        [Serializable]
        sealed class CatalogFile
        {
            public List<ShellNode> shell;
            public List<Category> categories;
            public List<SpriteInfo> sprites;
        }

        // Selecao do CM01 em repouso (o estado que o jogo mostra sem nenhuma escolha do jogador):
        // hub_caps/body_base/seat_* sempre tem algo visivel; car_charm/roof_elements/sticker_* comecam
        // "" (nenhum) porque os respectivos nos da carroceria ficam inativos por padrao. seat_* nao tem
        // tela propria ainda (CarEditorScreen expoe so as 6 categorias do jogador: pintura, rodas,
        // amuleto, teto, adesivo e adesivo grande) mas o CarGpuRuntime ja sabe trocar qualquer uma.
        public static readonly IReadOnlyDictionary<string, string> DefaultSelection = new Dictionary<string, string>
        {
            { "body_base", "body_base_01" },
            { "hub_caps", "hub_caps_01" },
            { "car_charm", "" },
            { "roof_elements", "" },
            { "sticker_f", "" },
            { "sticker_full", "" },
            { "seat_base", "seat_base_01" },
            { "seat_center", "seat_center_01" },
            { "seat_headrest", "seat_headrest_01" },
            { "seat_handle_f", "seat_handle_f_01" },
            { "seat_handle_b", "seat_handle_b_01" },
        };

        static CatalogFile _file;
        static Dictionary<string, SpriteInfo> _spriteInfoByName;

        static CatalogFile File
        {
            get
            {
                if (_file == null)
                {
                    var text = Resources.Load<TextAsset>("CarsMaker/catalog");
                    _file = text != null
                        ? JsonUtility.FromJson<CatalogFile>(text.text)
                        : new CatalogFile { shell = new List<ShellNode>(), categories = new List<Category>(), sprites = new List<SpriteInfo>() };
                    _spriteInfoByName = _file.sprites.ToDictionary(s => s.name, s => s);
                }
                return _file;
            }
        }

        public static IReadOnlyList<ShellNode> Shell => File.shell;
        public static IReadOnlyList<Category> Categories => File.categories;

        public static IReadOnlyList<Item> ItemsFor(string category)
        {
            var found = Categories.FirstOrDefault(c => c.name == category);
            return found != null ? (IReadOnlyList<Item>)found.items : Array.Empty<Item>();
        }

        public static Item FindItem(string category, string id)
        {
            if (string.IsNullOrEmpty(id)) return null;
            return ItemsFor(category).FirstOrDefault(i => i.id == id);
        }

        // Pivo/PPU de qualquer sprite exportado (carroceria fixa ou item de categoria), para montar o
        // Sprite.Create igual ao original; (0.5,0.5)/100 se o nome nao estiver no catalogo.
        public static void SpriteInfoFor(string spriteName, out Vector2 pivot, out float ppu)
        {
            _ = File; // garante que o catalogo (e _spriteInfoByName) ja foi carregado
            if (_spriteInfoByName.TryGetValue(spriteName, out var info))
            {
                pivot = new Vector2(info.pivotX, info.pivotY);
                ppu = info.ppu;
                return;
            }
            pivot = new Vector2(0.5f, 0.5f);
            ppu = 100f;
        }
    }
}
