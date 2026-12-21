using System.Collections.Generic;
using AvatarWorld.Core.Avatar;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    public class CAEligibilityTests
    {
        static CAHandlerEntry Handler(string name, int spineType) => new CAHandlerEntry {
            name = name, spineType = spineType, folderName = "F",
            configs = new[] { new CAConfigEntry { name = "Play", repetitions = 1 } }
        };

        static SceneCAInstanceInfo Source(string name, int spineType, int count = 1) =>
            new SceneCAInstanceInfo { CatalogName = name, SpineType = spineType, Count = count };

        [Test]
        public void MapsHumanAvatarKindsToOriginalSpineTypes()
        {
            Assert.AreEqual(1, CAEligibilityRules.SpineTypeOf(AvatarKind.Adult));
            Assert.AreEqual(13, CAEligibilityRules.SpineTypeOf(AvatarKind.Toddler));
            Assert.AreEqual(2, CAEligibilityRules.SpineTypeOf(AvatarKind.Baby));
        }

        [Test]
        public void OnlyExtractedSpineTypesAreKnown()
        {
            foreach (int known in new[] { 1, 2, 3, 4, 13, 14 })
                Assert.IsTrue(CAEligibilityRules.IsExtracted(known));
            foreach (int unknown in new[] { 0, 5, 8, 11, 15, 16, -1 })
                Assert.IsFalse(CAEligibilityRules.IsExtracted(unknown));
        }

        [Test]
        public void EligibleOnlyForTheHandlerSpineType()
        {
            var toddler = Handler("ToddlerSlide", 13);
            Assert.AreEqual(CAEligibility.Eligible, CAEligibilityRules.Check(Source("ToddlerSlide", 13), toddler, 13));
            Assert.AreEqual(CAEligibility.OtherSpineType, CAEligibilityRules.Check(Source("ToddlerSlide", 13), toddler, 1));
            Assert.AreEqual(CAEligibility.OtherSpineType, CAEligibilityRules.Check(Source("ToddlerSlide", 13), toddler, -1));
        }

        [Test]
        public void UnknownSpineTypeIsNeverOfferedEvenIfTheAvatarMatches()
        {
            var unknown = Handler("Mystery", 5);
            Assert.AreEqual(CAEligibility.SpineTypeNotExtracted, CAEligibilityRules.Check(Source("Mystery", 5), unknown, 5));
        }

        [Test]
        public void MissingHandlerOrMismatchedSourceIsRejected()
        {
            Assert.AreEqual(CAEligibility.NoHandler, CAEligibilityRules.Check(Source("A", 1), null, 1));
            var noConfigs = Handler("A", 1);
            noConfigs.configs = null;
            Assert.AreEqual(CAEligibility.NoHandler, CAEligibilityRules.Check(Source("A", 1), noConfigs, 1));
            Assert.AreEqual(CAEligibility.SourceMismatch, CAEligibilityRules.Check(Source("B", 1), Handler("A", 1), 1));
            Assert.AreEqual(CAEligibility.SourceMismatch, CAEligibilityRules.Check(Source("A", 13), Handler("A", 1), 1));
            Assert.AreEqual(CAEligibility.SourceMismatch, CAEligibilityRules.Check(Source("A", 1, 0), Handler("A", 1), 1));
        }

        [Test]
        public void ForAvatarKeepsOrderAndCountsExclusions()
        {
            var list = new List<(SceneCAInstanceInfo, CAHandlerEntry)> {
                (Source("Hat", 1), Handler("Hat", 1)),
                (Source("Crib", 2), Handler("Crib", 2)),
                (Source("Chair", 1), Handler("Chair", 1)),
                (Source("Mystery", 5), Handler("Mystery", 5)),
                (Source("Slide", 13), Handler("Slide", 13)),
            };
            var adult = CAEligibilityRules.ForAvatar(list, 1, out var excluded);
            Assert.AreEqual(2, adult.Count);
            Assert.AreEqual("Hat", adult[0].handler.name);
            Assert.AreEqual("Chair", adult[1].handler.name);
            Assert.AreEqual(2, excluded[CAEligibility.OtherSpineType]);
            Assert.AreEqual(1, excluded[CAEligibility.SpineTypeNotExtracted]);

            var baby = CAEligibilityRules.ForAvatar(list, 2, out _);
            Assert.AreEqual(1, baby.Count);
            Assert.AreEqual("Crib", baby[0].handler.name);

            Assert.AreEqual(0, CAEligibilityRules.ForAvatar(null, 1, out var none).Count);
            Assert.AreEqual(0, none.Count);
        }
    }
}
