using System;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;

namespace AvatarWorld.Runtime
{
    /// <summary>
    /// Carrega Resources/CarsMaker/catalog.json (gerado por tools/export_carmaker_sprites.py a partir
    /// das 4 carrocerias CM01-CM04 e das categorias carsmaker/parts/* do resources.assets original):
    /// uma lista "shell" por carroceria, em repouso (porta fechada, farol apagado, porta-malas
    /// fechado), e as categorias trocaveis compartilhadas entre carrocerias (hub_caps, car_charm,
    /// roof_elements, sticker_f, sticker_full, seat_*, body_base). Itens com sufixo _p232/_p235/_p246
    /// vem de pacote DLC (Jeep/RV/Family Car) e ficam marcados "locked" (ver NOT_REPRODUCED.md: posse
    /// de pacote nao e simulada aqui, so a marcacao visual do cadeado que a evidencia de video mostra).
    /// Em Runtime (nao em Core) porque depende de Resources/JsonUtility - AvatarWorld.Core tem
    /// noEngineReferences; a selecao padrao (inclusive a carroceria) mora em Core.Economy.CarMakerState.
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
        public sealed class Breed
        {
            public string id;
            public List<ShellNode> shell;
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
            public List<Breed> breeds;
            public List<Category> categories;
            public List<SpriteInfo> sprites;
        }

        static readonly List<ShellNode> EmptyShell = new List<ShellNode>();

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
                        : new CatalogFile { breeds = new List<Breed>(), categories = new List<Category>(), sprites = new List<SpriteInfo>() };
                    _spriteInfoByName = _file.sprites.ToDictionary(s => s.name, s => s);
                }
                return _file;
            }
        }

        public static IReadOnlyList<Breed> Breeds => File.breeds;

        /// <summary>Shell da carroceria (vazio se o id nao existir no catalogo - carro sem desenhar
        /// em vez de travar num save com um id de carroceria invalido).</summary>
        public static IReadOnlyList<ShellNode> ShellFor(string breed) =>
            (IReadOnlyList<ShellNode>)Breeds.FirstOrDefault(b => b.id == breed)?.shell ?? EmptyShell;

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
