using System.Collections.Generic;
using AvatarWorld.Core.Avatar;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    public class CAMenuPagesTests
    {
        static (SceneCAInstanceInfo, CAHandlerEntry) Entry(string name, int configs, int spineType = 1)
        {
            var list = new CAConfigEntry[configs];
            for (int i = 0; i < configs; i++) list[i] = new CAConfigEntry { name = "V" + i, repetitions = 1 };
            return (new SceneCAInstanceInfo { CatalogName = name, SpineType = spineType, Count = 1 },
                new CAHandlerEntry { name = name, spineType = spineType, folderName = name, configs = list });
        }

        [Test]
        public void MaxItemsPerPageFollowsTheOriginalTargetKinds()
        {
            Assert.AreEqual(7, CAMenuPages.MaxItemsPerPage(1));
            Assert.AreEqual(7, CAMenuPages.MaxItemsPerPage(13));
            Assert.AreEqual(7, CAMenuPages.MaxItemsPerPage(2));
            Assert.AreEqual(6, CAMenuPages.MaxItemsPerPage(3));
            Assert.AreEqual(6, CAMenuPages.MaxItemsPerPage(4));
            Assert.AreEqual(6, CAMenuPages.MaxItemsPerPage(14));
            Assert.AreEqual(0, CAMenuPages.MaxItemsPerPage(5));
        }

        [Test]
        public void EachHandlerStartsItsOwnPage()
        {
            var pages = CAMenuPages.Build(new List<(SceneCAInstanceInfo, CAHandlerEntry)> {
                Entry("Hat", 2), Entry("Chair", 3) }, 7);
            Assert.AreEqual(2, pages.Count);
            Assert.AreEqual("Hat", pages[0].Handler.name);
            Assert.AreEqual(2, pages[0].ConfigIndices.Count);
            Assert.AreEqual("Chair", pages[1].Handler.name);
            Assert.AreEqual(3, pages[1].ConfigIndices.Count);
        }

        [Test]
        public void LongHandlersSplitAtTheMaximum()
        {
            var pages = CAMenuPages.Build(new List<(SceneCAInstanceInfo, CAHandlerEntry)> { Entry("Big", 15) }, 7);
            Assert.AreEqual(3, pages.Count);
            Assert.AreEqual(7, pages[0].ConfigIndices.Count);
            Assert.AreEqual(7, pages[1].ConfigIndices.Count);
            Assert.AreEqual(1, pages[2].ConfigIndices.Count);
            Assert.AreEqual(14, pages[2].ConfigIndices[0]);
            Assert.AreEqual(2, CAMenuPages.Build(new List<(SceneCAInstanceInfo, CAHandlerEntry)> { Entry("Dog", 7, 4) }, 6).Count);
        }

        [Test]
        public void SkipsInvalidConfigsAndEmptyHandlers()
        {
            var e = Entry("Mixed", 3);
            e.Item2.configs[1] = null;
            e.Item2.configs[2].name = "";
            var empty = Entry("Empty", 0);
            var pages = CAMenuPages.Build(new List<(SceneCAInstanceInfo, CAHandlerEntry)> { e, empty, (e.Item1, null) }, 7);
            Assert.AreEqual(1, pages.Count);
            Assert.AreEqual(1, pages[0].ConfigIndices.Count);
            Assert.AreEqual(0, pages[0].ConfigIndices[0]);
        }

        [Test]
        public void NoPagesWithoutAMaximum()
        {
            Assert.AreEqual(0, CAMenuPages.Build(new List<(SceneCAInstanceInfo, CAHandlerEntry)> { Entry("Hat", 2) }, 0).Count);
            Assert.AreEqual(0, CAMenuPages.Build(null, 7).Count);
        }
    }
}
