namespace AvatarWorld.Core.Avatar
{
    public enum LocomotionFamily
    {
        Character = 0,
        Toddler = 1,
        Animal = 2,
        Baby = 3,
        PhysicalOnly = 4,
    }

    /// <summary>
    /// Nome de animacao por familia e estado, validado contra os esqueletos Spine (tools/recon_skel_check.py,
    /// docs/RECON_CHARACTER_CONTRACT.md secoes 6 a 8). Baby nao locomove (so General/Idle) e nao entra aqui.
    /// </summary>
    public static class LocomotionAnimations
    {
        public static LocomotionConfig ConfigFor(LocomotionFamily family)
        {
            switch (family)
            {
                case LocomotionFamily.Toddler: return LocomotionConfig.Toddler;
                case LocomotionFamily.Animal: return LocomotionConfig.Animal;
                case LocomotionFamily.Baby:
                case LocomotionFamily.PhysicalOnly: return LocomotionConfig.NonLocomoting;
                case LocomotionFamily.Character: return LocomotionConfig.Character;
                default: return LocomotionConfig.NonLocomoting;
            }
        }

        /// <summary>Resolve os tipos confirmados pelo catálogo; tipos não mapeados exigem escolha explícita.</summary>
        public static bool TryFamilyForSpineType(int spineType, out LocomotionFamily family)
        {
            switch (spineType)
            {
                case 1: family = LocomotionFamily.Character; return true;
                case 2: family = LocomotionFamily.Baby; return true;
                case 3:
                case 4:
                case 5:
                case 7:
                case 8:
                case 9:
                case 10:
                case 11:
                case 12:
                case 14:
                case 15:
                case 16: family = LocomotionFamily.Animal; return true;
                case 13: family = LocomotionFamily.Toddler; return true;
                default: family = LocomotionFamily.PhysicalOnly; return false;
            }
        }

        public static bool HasLocomotionAnimation(LocomotionFamily family)
        {
            return family == LocomotionFamily.Character || family == LocomotionFamily.Toddler
                || family == LocomotionFamily.Animal;
        }

        public static string NameFor(LocomotionFamily family, MovementKind movement, PostureKind posture)
        {
            switch (family)
            {
                case LocomotionFamily.Toddler:
                    return movement == MovementKind.Walk || movement == MovementKind.Run
                        ? LocomotionStateMachine.ToddlerMoveAnimation(posture)
                        : LocomotionStateMachine.ToddlerStandAnimation;
                case LocomotionFamily.Animal:
                    if (movement == MovementKind.Run) return "General/Running";
                    if (movement == MovementKind.Walk) return "Track_Animations/Forced_To_Walk";
                    return LocomotionStateMachine.AnimalStandAnimation;
                case LocomotionFamily.Baby: return "General/Idle";
                case LocomotionFamily.PhysicalOnly: return null;
                case LocomotionFamily.Character:
                    // Character nunca entra em Run (provado); se chegar, usa o ciclo de andar.
                    if (movement == MovementKind.Walk || movement == MovementKind.Run) return "Movement_Cycles/Walk";
                    return "Idle_Stand_1";
                default: return null;
            }
        }
    }
}
