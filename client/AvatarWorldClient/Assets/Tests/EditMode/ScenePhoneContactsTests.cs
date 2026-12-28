using System;
using System.Linq;
using AvatarWorld.Core.World;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    public class ScenePhoneContactsTests
    {
        static ScenePhoneContactsFile Catalog() => new ScenePhoneContactsFile
        {
            scenes = new[]
            {
                new ScenePhoneContacts { key = "office_build_t1s3_1", ids = new[] {100391, 100392, 100394, 100395, 100396, 100397} },
                new ScenePhoneContacts { key = "office_build_t1s3", ids = Array.Empty<int>() },
                new ScenePhoneContacts { key = "cabin", ids = new[] {100003, 100004} }
            }
        };

        [Test]
        public void SceneWithoutLookManifestStillHasContacts()
        {
            var session = new OfflinePhoneSession(Catalog().IdsForScene("office_build_t1s3_1"));
            session.Open();
            Assert.IsTrue(session.TryOpenApp(OfflinePhoneSession.ContactsAppId));
            Assert.AreEqual(6, session.VisibleContacts().Count());
            Assert.AreEqual(100391, session.VisibleContacts().First());
        }

        [Test]
        public void ExactSceneKeyAndMissingOrEmptyAreIsolated()
        {
            var data = Catalog();
            Assert.IsTrue(data.IdsForScene("office_build_t1s3").SequenceEqual(Array.Empty<int>()));
            Assert.IsTrue(data.IdsForScene("CABIN").SequenceEqual(Array.Empty<int>()));
            Assert.IsTrue(data.IdsForScene("cabin").SequenceEqual(new[] {100003, 100004}));
            Assert.IsTrue(data.IdsForScene(null).SequenceEqual(Array.Empty<int>()));
        }

        [Test]
        public void NullAndDuplicateSceneRecordsDoNotLeakContacts()
        {
            var data = new ScenePhoneContactsFile { scenes = null };
            Assert.AreEqual(0, data.IdsForScene("a").Count());
            data.scenes = new[] { null, new ScenePhoneContacts { key = "a", ids = null } };
            Assert.AreEqual(0, data.IdsForScene("a").Count());
            data.scenes = new[] { new ScenePhoneContacts { key = "a", ids = new[] { 1 } },
                                  new ScenePhoneContacts { key = "a", ids = new[] { 2 } } };
            Assert.AreEqual(0, data.IdsForScene("a").Count());
        }
    }
}
