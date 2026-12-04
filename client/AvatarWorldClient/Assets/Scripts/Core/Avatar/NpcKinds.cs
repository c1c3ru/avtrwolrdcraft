using System.Collections.Generic;

namespace AvatarWorld.Core.Avatar
{
    /// <summary>
    /// Campo "kind" dos NPCs de cena (&lt;chave&gt;_npcs.json, tools/merge_kind_npcs.py): ausente = adulto; "Toddler"/"Baby" usam o
    /// esqueleto proprio. Outros valores (ex. "Cat", SpineType 3) nao sao humanos e ficam de fora em vez de virar adulto.
    /// </summary>
    public static class NpcKinds
    {
        public static bool TryParse(string kind, out AvatarKind result)
        {
            switch (kind)
            {
                case null:
                case "":
                case "Adult":
                case "Character": result = AvatarKind.Adult; return true;
                case "Toddler": result = AvatarKind.Toddler; return true;
                case "Baby": result = AvatarKind.Baby; return true;
                default: result = AvatarKind.Adult; return false;
            }
        }

        /// <summary>Kinds humanos distintos pedidos pelos NPCs, na ordem de AvatarKinds.All (um capturador por kind).</summary>
        public static List<AvatarKind> KindsNeeded(IEnumerable<string> kinds)
        {
            var seen = new HashSet<AvatarKind>();
            foreach (var k in kinds)
                if (TryParse(k, out var parsed)) seen.Add(parsed);
            var ordered = new List<AvatarKind>();
            foreach (var k in AvatarKinds.All)
                if (seen.Contains(k)) ordered.Add(k);
            return ordered;
        }
    }
}
