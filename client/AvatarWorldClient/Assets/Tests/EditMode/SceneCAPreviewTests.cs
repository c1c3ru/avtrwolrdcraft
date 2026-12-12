using AvatarWorld.Core.Avatar;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    public class SceneCAPreviewTests
    {
        static CAHandlerEntry Hat() => new CAHandlerEntry {
            name = "LevelCAHatItemHandler", spineType = 1, folderName = "Hats",
            configs = new[] { new CAConfigEntry { name = "Put_On_Hat", repetitions = 1 } }
        };
        static SceneCAInstanceInfo Source => new SceneCAInstanceInfo {
            CatalogName = "LevelCAHatItemHandler", SpineType = 1, Count = 2
        };

        [Test]
        public void ResolvesSourceMatchedAdultHat()
        {
            Assert.AreEqual("CA/Hats/Put_On_Hat", SceneCAPreview.ClipFor(Source, Hat(), 0, 1));
        }

        [Test]
        public void RejectsOtherAvatarAndMismatchedSource()
        {
            Assert.IsNull(SceneCAPreview.ClipFor(Source, Hat(), 0, 13));
            var source = Source;
            source.CatalogName = "AnotherHandler";
            Assert.IsNull(SceneCAPreview.ClipFor(source, Hat(), 0, 1));
            source = Source;
            source.Count = 0;
            Assert.IsNull(SceneCAPreview.ClipFor(source, Hat(), 0, 1));
        }

        [Test]
        public void RejectsConfigsOutsideTheIsolatedPreviewContract()
        {
            var handler = Hat();
            Assert.IsNull(SceneCAPreview.ClipFor(Source, handler, 1, 1));
            var config = handler.configs[0];
            config.trackIndex = 1;
            Assert.IsNull(SceneCAPreview.ClipFor(Source, handler, 0, 1));
            config.trackIndex = 0;
            config.repetitions = 2;
            Assert.IsNull(SceneCAPreview.ClipFor(Source, handler, 0, 1));
            config.repetitions = 1;
            config.preAnimation = "Prepare";
            Assert.IsNull(SceneCAPreview.ClipFor(Source, handler, 0, 1));
            config.preAnimation = null;
            config.alternateIdleAnimation = "Hold";
            Assert.IsNull(SceneCAPreview.ClipFor(Source, handler, 0, 1));
            config.alternateIdleAnimation = null;
            config.ensureRequiredTextures = true;
            Assert.IsNull(SceneCAPreview.ClipFor(Source, handler, 0, 1));
        }
    }
}
