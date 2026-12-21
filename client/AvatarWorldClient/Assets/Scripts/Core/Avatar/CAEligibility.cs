using System;
using System.Collections.Generic;

namespace AvatarWorld.Core.Avatar
{
    /// <summary>Por que uma interação contextual é (ou não) oferecida a um avatar.</summary>
    public enum CAEligibility
    {
        Eligible = 0,
        NoHandler = 1,
        SourceMismatch = 2,
        SpineTypeNotExtracted = 3,
        OtherSpineType = 4
    }

    /// <summary>
    /// Elegibilidade por SpineType (#219, etapa 1). Cada handler de CA do catálogo declara o SpineType do
    /// alvo (LevelCAItemHandler.GetSpineType); a interação só é oferecida quando esse tipo é o do avatar
    /// atual. Tipos sem esqueleto extraído (5, 8, 11, 15, 16 e 0 no catálogo) ficam fora, sem palpite.
    /// Não trata posição, objeto preso ao osso, transições nem variantes.
    /// </summary>
    public static class CAEligibilityRules
    {
        /// <summary>SpineType do original para os avatares humanos do cliente (ver AvatarKind).</summary>
        public static int SpineTypeOf(AvatarKind kind)
        {
            switch (kind)
            {
                case AvatarKind.Adult: return (int)ContextualAnimationRules.SpineKind.Character;
                case AvatarKind.Toddler: return (int)ContextualAnimationRules.SpineKind.Toddler;
                case AvatarKind.Baby: return (int)ContextualAnimationRules.SpineKind.Baby;
                default: throw new ArgumentOutOfRangeException(nameof(kind), kind, "AvatarKind sem SpineType");
            }
        }

        /// <summary>Verdadeiro só para os SpineType com esqueleto extraído (ContextualAnimationRules.SpineKind).</summary>
        public static bool IsExtracted(int spineType) =>
            Enum.IsDefined(typeof(ContextualAnimationRules.SpineKind), spineType);

        public static CAEligibility Check(SceneCAInstanceInfo source, CAHandlerEntry handler, int avatarSpineType)
        {
            if (handler == null || handler.configs == null) return CAEligibility.NoHandler;
            if (source.Count < 1 || source.SpineType != handler.spineType ||
                !string.Equals(source.CatalogName, handler.name, StringComparison.Ordinal))
                return CAEligibility.SourceMismatch;
            if (!IsExtracted(handler.spineType)) return CAEligibility.SpineTypeNotExtracted;
            if (handler.spineType != avatarSpineType) return CAEligibility.OtherSpineType;
            return CAEligibility.Eligible;
        }

        /// <summary>
        /// Separa as interações resolvidas da cena: devolve só as elegíveis, na ordem original, e conta as demais
        /// por motivo para a interface explicar o que ficou de fora.
        /// </summary>
        public static List<(SceneCAInstanceInfo info, CAHandlerEntry handler)> ForAvatar(
            IEnumerable<(SceneCAInstanceInfo info, CAHandlerEntry handler)> interactions, int avatarSpineType,
            out Dictionary<CAEligibility, int> excluded)
        {
            var eligible = new List<(SceneCAInstanceInfo, CAHandlerEntry)>();
            excluded = new Dictionary<CAEligibility, int>();
            if (interactions == null) return eligible;
            foreach (var (info, handler) in interactions)
            {
                var result = Check(info, handler, avatarSpineType);
                if (result == CAEligibility.Eligible) eligible.Add((info, handler));
                else excluded[result] = excluded.TryGetValue(result, out int n) ? n + 1 : 1;
            }
            return eligible;
        }
    }
}
