using System.Collections.Generic;

namespace AvatarWorld.Core.Economy
{
    /// <summary>
    /// Selecao atual de pecas do carro-maker (CM01): categoria -> id do item ("" para nenhum, usado
    /// pelas categorias opcionais como amuleto/adesivo). Pura e testavel; nao sabe de arte, Resources
    /// nem posse de pacote DLC - isso fica na tela (CarEditorScreen) e no CarGpuRuntime.
    /// </summary>
    public sealed class CarMakerState
    {
        readonly Dictionary<string, string> _selection = new Dictionary<string, string>();

        public CarMakerState() => Reset();

        public string Get(string category) => _selection.TryGetValue(category, out var id) ? id : "";

        public void Select(string category, string itemId) => _selection[category] = itemId ?? "";

        public void Reset()
        {
            _selection.Clear();
            foreach (var kv in CarMakerCatalog.DefaultSelection) _selection[kv.Key] = kv.Value;
        }
    }
}
