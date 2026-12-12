using System.Collections.Generic;

namespace AvatarWorld.Core.Economy
{
    /// <summary>
    /// Selecao atual de pecas do carro-maker (CM01): categoria -> id do item ("" para nenhum, usado
    /// pelas categorias opcionais como amuleto/adesivo). Pura e testavel; nao sabe de arte nem de
    /// Resources - isso fica em Runtime.CarMakerCatalog e Runtime.CarGpuRuntime. Persiste via
    /// FromPlayerState/SaveTo (PlayerState.CarSelection), igual ao padrao de PetEditorScreen: a tela
    /// edita uma copia e só grava no PlayerState/SaveStore quando o jogador confirma.
    /// </summary>
    public sealed class CarMakerState
    {
        // Selecao do CM01 em repouso (o estado que o jogo mostra sem nenhuma escolha do jogador):
        // hub_caps/body_base/seat_* sempre tem algo visivel; car_charm/roof_elements/sticker_* comecam
        // "" (nenhum) porque os respectivos nos da carroceria ficam inativos por padrao. seat_* nao tem
        // tela propria ainda (CarEditorScreen expoe so as 6 categorias do jogador: pintura, rodas,
        // amuleto, teto, adesivo e adesivo grande) mas o CarGpuRuntime ja sabe trocar qualquer uma.
        /// <summary>As 4 carrocerias do carro-maker; CM01 e a padrao (primeira do catalogo original).</summary>
        public static readonly IReadOnlyList<string> Breeds = new[] { "cm01", "cm02", "cm03", "cm04" };

        static readonly IReadOnlyDictionary<string, string> DefaultSelection = new Dictionary<string, string>
        {
            { "breed", "cm01" },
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

        /// <summary>Categorias que comecam sem nada selecionado no carro em repouso (a tela so oferece
        /// "nenhum" nessas - rodas/pintura/banco sempre mostram alguma peca).</summary>
        public static readonly HashSet<string> OptionalCategories =
            new HashSet<string> { "car_charm", "roof_elements", "sticker_f", "sticker_full" };

        readonly Dictionary<string, string> _selection = new Dictionary<string, string>();

        public CarMakerState() => Reset();

        /// <summary>Carroceria selecionada (cm01..cm04); nunca vazia - Reset/FromPlayerState sempre
        /// comecam em "cm01".</summary>
        public string Breed => Get("breed");

        public void SelectBreed(string breedId) => Select("breed", breedId);

        public string Get(string category) => _selection.TryGetValue(category, out var id) ? id : "";

        public void Select(string category, string itemId) => _selection[category] = itemId ?? "";

        public void Reset()
        {
            _selection.Clear();
            foreach (var kv in DefaultSelection) _selection[kv.Key] = kv.Value;
        }

        /// <summary>Comeca dos padroes e aplica por cima o que estiver salvo em PlayerState.CarSelection
        /// (save antigo, sem o campo ou vazio, fica exatamente nos padroes - compatibilidade).</summary>
        public static CarMakerState FromPlayerState(PlayerState state)
        {
            var car = new CarMakerState();
            if (state?.CarSelection != null)
            {
                foreach (var entry in state.CarSelection)
                    if (entry != null && !string.IsNullOrEmpty(entry.Category)) car.Select(entry.Category, entry.ItemId);
            }
            return car;
        }

        /// <summary>Grava a selecao atual em PlayerState.CarSelection (nao chama SaveStore.Save - quem
        /// chama decide quando persistir em disco, igual ao Concluir do editor).</summary>
        public void SaveTo(PlayerState state)
        {
            foreach (var kv in _selection) state.SetCarSelection(kv.Key, kv.Value);
        }
    }
}
