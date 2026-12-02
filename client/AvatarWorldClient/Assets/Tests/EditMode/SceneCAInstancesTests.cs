using System.IO;
using AvatarWorld.Core.Avatar;
using NUnit.Framework;
using UnityEngine;

namespace AvatarWorld.Core.Tests
{
    public class SceneCAInstancesTests
    {
        static CACatalog _catalog;

        static CACatalog Catalog
        {
            get
            {
                if (_catalog == null)
                {
                    string path = Path.Combine(Application.dataPath, "Resources/ContextualAnimations/ca-catalog.json");
                    _catalog = new CACatalog(JsonUtility.FromJson<CACatalogData>(File.ReadAllText(path)));
                }
                return _catalog;
            }
        }

        [Test]
        public void CabinPilotResolvesTheRealHatHandler()
        {
            string path = Path.Combine(Application.dataPath, "Resources/Interiors/cabin/cabin_ca.json");
            Assert.IsTrue(File.Exists(path), path);
            var file = JsonUtility.FromJson<SceneCAInstancesFile>(File.ReadAllText(path));
            var resolved = SceneCAInstances.ResolveAgainst(file, Catalog);
            Assert.AreEqual(1, resolved.Count);
            Assert.AreEqual("LevelCAHatItemHandler", resolved[0].info.CatalogName);
            Assert.AreEqual(2, resolved[0].info.Count);
            Assert.AreEqual("Hats", resolved[0].handler.folderName);
            Assert.AreEqual(2, resolved[0].handler.configs.Length);
        }

        [Test]
        public void UnknownCatalogNameIsSkippedNotInvented()
        {
            var file = new SceneCAInstancesFile();
            file.handlers.Add(new SceneCAEntryRaw { catalogName = "NaoExisteDeVerdade", spineType = 1, count = 1 });
            var resolved = SceneCAInstances.ResolveAgainst(file, Catalog);
            Assert.AreEqual(0, resolved.Count);
        }

        [Test]
        public void EmptyFileResolvesToNoInteractions()
        {
            var resolved = SceneCAInstances.ResolveAgainst(new SceneCAInstancesFile(), Catalog);
            Assert.AreEqual(0, resolved.Count);
        }

        [Test]
        public void NullFileOrCatalogIsHandledSafely()
        {
            Assert.AreEqual(0, SceneCAInstances.ResolveAgainst(null, Catalog).Count);
            Assert.AreEqual(0, SceneCAInstances.ResolveAgainst(new SceneCAInstancesFile(), null).Count);
        }
    }
}
