using System.Collections.Generic;

namespace AvatarWorld.Core.Avatar
{
    /// <summary>Uma entrada de Resources/Interiors/&lt;chave&gt;/&lt;chave&gt;_ca.json (tools/export_scene_ca_instances.py):
    /// quantas instâncias de um handler de animação contextual já identificado existem na cena. Não traz
    /// posição (precisaria do datapack original, não disponível) - só confirma que a interação existe
    /// aqui e com qual entrada real de CACatalog.</summary>
    public struct SceneCAInstanceInfo
    {
        public string CatalogName;
        public int SpineType;
        public int Count;
    }

    [System.Serializable]
    public class SceneCAInstancesFile
    {
        public List<SceneCAEntryRaw> handlers = new List<SceneCAEntryRaw>();
    }

    [System.Serializable]
    public class SceneCAEntryRaw
    {
        public string catalogName;
        public int spineType;
        public int count;
    }

    /// <summary>Resolve as entradas de uma cena contra o CACatalog já carregado no cliente. Entradas sem
    /// correspondência no catálogo (não deveria acontecer, mas não finge) ficam de fora.</summary>
    public static class SceneCAInstances
    {
        public static List<(SceneCAInstanceInfo info, CAHandlerEntry handler)> ResolveAgainst(SceneCAInstancesFile file, CACatalog catalog)
        {
            var result = new List<(SceneCAInstanceInfo, CAHandlerEntry)>();
            if (file?.handlers == null || catalog == null) return result;
            foreach (var h in file.handlers)
            {
                var handler = catalog.Find(h.catalogName, h.spineType);
                if (handler == null) continue;
                result.Add((new SceneCAInstanceInfo { CatalogName = h.catalogName, SpineType = h.spineType, Count = h.count }, handler));
            }
            return result;
        }
    }
}
