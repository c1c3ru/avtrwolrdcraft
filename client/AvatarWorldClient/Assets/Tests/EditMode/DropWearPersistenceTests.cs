using System;
using System.IO;
using System.Linq;
using AvatarWorld.Core.Avatar;
using AvatarWorld.Core.Economy;
using AvatarWorld.Runtime;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    public class DropWearPersistenceTests
    {
        static void WithFile(Action<string> test)
        {
            var dir = Path.Combine(Path.GetTempPath(), "aw_drop_" + Guid.NewGuid().ToString("N"));
            Directory.CreateDirectory(dir);
            try { test(Path.Combine(dir, "state.json")); }
            finally { Directory.Delete(dir, true); }
        }

        static ClothesDrop TwoShirts(AvatarAppearance appearance)
        {
            var items = AvatarCatalog.Options(appearance.Kind)[AvatarCatalog.CategoryShirt]
                .Where(id => id != appearance.ShirtId).Take(2).ToArray();
            Assert.AreEqual(2, items.Length);
            return new ClothesDrop { items = items };
        }

        [Test]
        public void FailedSavePreservesAppearanceAndCommittedFiles()
        {
            WithFile(path =>
            {
                var state = PlayerState.CreateNew(75);
                var store = new SaveStore(path);
                store.Save(state);
                store.Save(state);
                var before = state.Appearance;
                var snapshot = before.Clone();
                var drop = TwoShirts(before);
                var primary = File.ReadAllText(path);
                var previous = File.ReadAllText(path + ".previous");
                Directory.CreateDirectory(path + ".tmp");

                bool failed = false;
                try { ClothesDrops.WearAndSave(state, drop, store.Save); }
                catch (Exception e) when (e is IOException || e is UnauthorizedAccessException) { failed = true; }

                Assert.IsTrue(failed);
                Assert.IsTrue(ReferenceEquals(before, state.Appearance));
                Assert.IsTrue(snapshot.SameAs(state.Appearance));
                Assert.AreEqual(primary, File.ReadAllText(path));
                Assert.AreEqual(previous, File.ReadAllText(path + ".previous"));
                Directory.Delete(path + ".tmp");
                // A future successful save must not persist the failed action.
                store.Save(state);
                Assert.IsTrue(snapshot.SameAs(store.LoadOrCreate(0).Appearance));
            });
        }

        [Test]
        public void SuccessfulSaveUsesFirstAvailableItemPerCategoryAndPreservesOtherState()
        {
            WithFile(path =>
            {
                var state = PlayerState.CreateNew(75);
                state.Claims.Add(new ClaimCount { ItemGuid = "test", Count = 1 });
                state.SwitchHumanSlot(1);
                var other = state.GetHumanAppearance(0);
                var drop = TwoShirts(state.Appearance);
                var before = state.Appearance.Clone();
                var store = new SaveStore(path);
                store.Save(state);

                Assert.AreEqual(1, ClothesDrops.WearAndSave(state, drop, store.Save));
                Assert.AreEqual(drop.items[0], state.Appearance.ShirtId);
                Assert.AreEqual(before.HairId, state.Appearance.HairId);
                Assert.IsTrue(ReferenceEquals(other, state.GetHumanAppearance(0)));
                var restored = store.LoadOrCreate(0);
                Assert.IsTrue(state.Appearance.SameAs(restored.Appearance));
                Assert.AreEqual(75, restored.PazuCurrency);
                Assert.AreEqual(1, restored.GetClaimCount("test"));
                Assert.AreEqual(1, restored.ActiveHumanSlot);
            });
        }

        [Test]
        public void NoCompatibleItemDoesNotChangeStateOrWrite()
        {
            var state = PlayerState.CreateNew(75);
            var existing = state.Appearance;
            var snapshot = existing.Clone();
            bool saved = false;
            Assert.AreEqual(0, ClothesDrops.WearAndSave(state,
                new ClothesDrop { items = new[] { "not-an-editor-option" } }, _ => saved = true));
            Assert.IsFalse(saved);
            Assert.IsTrue(ReferenceEquals(existing, state.Appearance));
            Assert.IsTrue(snapshot.SameAs(state.Appearance));
        }
    }
}
