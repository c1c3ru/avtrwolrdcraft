using System;

namespace AvatarWorld.Core.Avatar
{
    /// <summary>Isolated avatar pose preview, not an avatar–item interaction.</summary>
    public static class SceneCAPreview
    {
        public static string ClipFor(SceneCAInstanceInfo source, CAHandlerEntry handler, int index, int avatarSpineType)
        {
            if (avatarSpineType != (int)ContextualAnimationRules.SpineKind.Character ||
                source.SpineType != avatarSpineType || source.Count < 1 || handler == null ||
                handler.spineType != source.SpineType ||
                !string.Equals(source.CatalogName, handler.name, StringComparison.Ordinal) ||
                !string.IsNullOrEmpty(handler.lockedAnimation) ||
                handler.configs == null || index < 0 || index >= handler.configs.Length)
                return null;

            var cfg = handler.configs[index];
            if (cfg == null || string.IsNullOrWhiteSpace(cfg.name) || cfg.trackIndex != 0 ||
                cfg.repetitions != 1 || !string.IsNullOrEmpty(cfg.preAnimation) ||
                !string.IsNullOrEmpty(cfg.alternateIdleAnimation) || cfg.keepCurrentAnimation ||
                cfg.isDisableOtherAnimations || cfg.ensureRequiredTextures)
                return null;

            return handler.AnimationName(index);
        }
    }
}
