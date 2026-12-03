using AvatarWorld.Core.Avatar;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    /// <summary>Regras extraidas do asm de LevelCharacterAnimator/LevelToddler/LevelAnimal.OnMovement (docs/RECON_CHARACTER_CONTRACT.md).</summary>
    public class LocomotionStateMachineTests
    {
        [Test]
        public void StandStartsWalkingOnlyAboveStartSpeed()
        {
            var c = LocomotionConfig.Animal;
            Assert.AreEqual(MovementKind.Stand, LocomotionStateMachine.Next(c, MovementKind.Stand, 0.06f, true));
            Assert.AreEqual(MovementKind.Walk, LocomotionStateMachine.Next(c, MovementKind.Stand, 0.0601f, true));
        }

        [Test]
        public void StandNeverJumpsStraightToRun()
        {
            Assert.AreEqual(MovementKind.Walk, LocomotionStateMachine.Next(LocomotionConfig.Animal, MovementKind.Stand, 100f, true));
        }

        [Test]
        public void WalkStopsBelowStopSpeedAndKeepsWalkingAtOrAbove()
        {
            var c = LocomotionConfig.Toddler;
            Assert.AreEqual(MovementKind.Stand, LocomotionStateMachine.Next(c, MovementKind.Walk, 0.0059f, false));
            Assert.AreEqual(MovementKind.Walk, LocomotionStateMachine.Next(c, MovementKind.Walk, 0.006f, false));
        }

        [Test]
        public void HysteresisKeepsWalkingBetweenStopAndStartSpeed()
        {
            var c = LocomotionConfig.Animal;
            Assert.AreEqual(MovementKind.Stand, LocomotionStateMachine.Next(c, MovementKind.Stand, 0.03f, true));
            Assert.AreEqual(MovementKind.Walk, LocomotionStateMachine.Next(c, MovementKind.Walk, 0.03f, true));
        }

        [Test]
        public void RecoveredAnimalCapabilityNeverEntersRun()
        {
            var c = LocomotionConfig.Animal;
            Assert.IsFalse(c.CanEnterRun);
            Assert.AreEqual(MovementKind.Walk, LocomotionStateMachine.Next(c, MovementKind.Walk, 18.1f, true));
            Assert.AreEqual(MovementKind.Walk, LocomotionStateMachine.Next(c, MovementKind.Walk, 18f, true));
            Assert.AreEqual(MovementKind.Walk, LocomotionStateMachine.Next(c, MovementKind.Walk, 50f, false));
        }

        [Test]
        public void SpineTypesResolveToTheirOwnLocomotionFamily()
        {
            LocomotionFamily family;
            Assert.IsTrue(LocomotionAnimations.TryFamilyForSpineType(1, out family));
            Assert.AreEqual(LocomotionFamily.Character, family);
            Assert.IsTrue(LocomotionAnimations.TryFamilyForSpineType(13, out family));
            Assert.AreEqual(LocomotionFamily.Toddler, family);
            Assert.IsTrue(LocomotionAnimations.TryFamilyForSpineType(2, out family));
            Assert.AreEqual(LocomotionFamily.Baby, family);
            foreach (var spineType in new[] { 3, 4, 5, 7, 8, 9, 10, 11, 12, 14, 15, 16 })
            {
                Assert.IsTrue(LocomotionAnimations.TryFamilyForSpineType(spineType, out family));
                Assert.AreEqual(LocomotionFamily.Animal, family);
            }
            foreach (var spineType in new[] { 0, 6, 17 })
            {
                Assert.IsFalse(LocomotionAnimations.TryFamilyForSpineType(spineType, out family));
                Assert.AreEqual(LocomotionFamily.PhysicalOnly, family);
            }
        }

        [Test]
        public void BabyAndPhysicalOnlyTypesDoNotUseCharacterMovementAnimations()
        {
            Assert.IsFalse(LocomotionAnimations.HasLocomotionAnimation(LocomotionFamily.Baby));
            Assert.AreEqual("General/Idle", LocomotionAnimations.NameFor(LocomotionFamily.Baby, MovementKind.Walk, PostureKind.None));
            Assert.IsFalse(LocomotionAnimations.HasLocomotionAnimation(LocomotionFamily.PhysicalOnly));
            Assert.IsNull(LocomotionAnimations.NameFor(LocomotionFamily.PhysicalOnly, MovementKind.Walk, PostureKind.None));
        }

        [Test]
        public void RunReturnsToWalkBelowSixAndStaysAtOrAbove()
        {
            var c = LocomotionConfig.Animal;
            Assert.AreEqual(MovementKind.Walk, LocomotionStateMachine.Next(c, MovementKind.Run, 5.99f, true));
            Assert.AreEqual(MovementKind.Run, LocomotionStateMachine.Next(c, MovementKind.Run, 6f, true));
        }

        [Test]
        public void RunNeverDropsStraightToStand()
        {
            Assert.AreEqual(MovementKind.Walk, LocomotionStateMachine.Next(LocomotionConfig.Animal, MovementKind.Run, 0f, true));
        }

        [Test]
        public void ToddlerAndCharacterNeverEnterRunFromWalk()
        {
            Assert.AreEqual(MovementKind.Walk, LocomotionStateMachine.Next(LocomotionConfig.Toddler, MovementKind.Walk, 1000f, true));
            Assert.AreEqual(MovementKind.Walk, LocomotionStateMachine.Next(LocomotionConfig.Character, MovementKind.Walk, 1000f, true));
        }

        [Test]
        public void ToddlerAndCharacterShareTheSameThresholds()
        {
            var t = LocomotionConfig.Toddler;
            var c = LocomotionConfig.Character;
            Assert.AreEqual(t.StartWalkSpeed, c.StartWalkSpeed);
            Assert.AreEqual(t.StopSpeed, c.StopSpeed);
            Assert.AreEqual(t.RunExitSpeed, c.RunExitSpeed);
        }

        [Test]
        public void NoneBecomesStandRegardlessOfSpeed()
        {
            Assert.AreEqual(MovementKind.Stand, LocomotionStateMachine.Next(LocomotionConfig.Animal, MovementKind.None, 10f, true));
            Assert.AreEqual(MovementKind.Stand, LocomotionStateMachine.Next(LocomotionConfig.Character, MovementKind.None, 0f, false));
        }

        [Test]
        public void ToddlerWalksStandingAndCrawlsOtherwise()
        {
            Assert.AreEqual("Movement_Cycles/Walking_Loop", LocomotionStateMachine.ToddlerMoveAnimation(PostureKind.Standing));
            Assert.AreEqual("Movement_Cycles/Crawling_Loop", LocomotionStateMachine.ToddlerMoveAnimation(PostureKind.Sitting));
            Assert.AreEqual("Movement_Cycles/Crawling_Loop", LocomotionStateMachine.ToddlerMoveAnimation(PostureKind.None));
        }
    }
}
