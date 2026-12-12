using System.Linq;
using AvatarWorld.Core.World;
using AvatarWorld.Core.Localization;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    public class OfflinePhoneSessionTests
    {
        [Test]
        public void ClosedPhoneRejectsAppsAndBackIsSafe()
        {
            var session = new OfflinePhoneSession(new[] { 7 });
            Assert.AreEqual(OfflinePhonePage.Closed, session.Page);
            Assert.IsFalse(session.TryOpenApp(OfflinePhoneSession.ContactsAppId));
            session.Back();
            Assert.AreEqual(OfflinePhonePage.Closed, session.Page);
            Assert.IsEmpty(session.VisibleContacts());
        }

        [Test]
        public void ContactsIsTheOnlyLaunchableAppAndBackReturnsToLauncher()
        {
            var session = new OfflinePhoneSession(new[] { 100003, 100004 });
            session.Open();
            Assert.AreEqual(OfflinePhonePage.Launcher, session.Page);
            foreach (var id in new[] { "Delivery", "StoreWidget", "Camera", "Vehicles", "BWYW", "Achievements", "Apps", null })
                Assert.IsFalse(session.TryOpenApp(id), id);
            Assert.IsTrue(session.TryOpenApp(OfflinePhoneSession.ContactsAppId));
            CollectionAssert.AreEqual(new[] { 100003, 100004 }, session.VisibleContacts());
            session.Back();
            Assert.AreEqual(OfflinePhonePage.Launcher, session.Page);
            Assert.IsEmpty(session.VisibleContacts());
            session.Back();
            Assert.AreEqual(OfflinePhonePage.Closed, session.Page);
        }

        [Test]
        public void ContactsRemainUniqueInSceneOrderAndDoNotReadMutatedInput()
        {
            int[] source = { 8, 3, 8, 0, -1, 5 };
            var session = new OfflinePhoneSession(source);
            source[0] = 999;
            session.Open();
            session.TryOpenApp(OfflinePhoneSession.ContactsAppId);
            CollectionAssert.AreEqual(new[] { 8, 3, 5 }, session.VisibleContacts());
        }

        [Test]
        public void SecondInteriorGetsItsOwnContactsAndPage()
        {
            var cabin = new OfflinePhoneSession(new[] { 100003, 100004 });
            var bakery = new OfflinePhoneSession(Enumerable.Range(100210, 8));
            cabin.Open();
            bakery.Open();
            Assert.IsTrue(cabin.TryOpenApp(OfflinePhoneSession.ContactsAppId));
            Assert.IsTrue(bakery.TryOpenApp(OfflinePhoneSession.ContactsAppId));
            Assert.IsTrue(bakery.MoveContactPage(1));
            Assert.IsFalse(bakery.MoveContactPage(1));
            CollectionAssert.AreEqual(new[] { 100217 }, bakery.VisibleContacts());
            CollectionAssert.AreEqual(new[] { 100003, 100004 }, cabin.VisibleContacts());
            bakery.Close();
            bakery.Open();
            bakery.TryOpenApp(OfflinePhoneSession.ContactsAppId);
            Assert.AreEqual(0, bakery.ContactPage);
            Assert.AreEqual(7, bakery.VisibleContacts().Count());
        }

        [Test]
        public void EmptyInteriorHasSafeEmptyStateAndNoPageChanges()
        {
            var session = new OfflinePhoneSession(null);
            session.Open();
            Assert.IsTrue(session.TryOpenApp(OfflinePhoneSession.ContactsAppId));
            Assert.AreEqual(1, session.ContactPageCount);
            Assert.IsFalse(session.MoveContactPage(-1));
            Assert.IsFalse(session.MoveContactPage(1));
            Assert.IsEmpty(session.VisibleContacts());
        }

        [Test]
        public void PhoneLabelsExistInEachSupportedLanguage()
        {
            var previous = Loc.Current;
            try
            {
                foreach (Language language in System.Enum.GetValues(typeof(Language)))
                {
                    Loc.Current = language;
                    foreach (var key in new[] { "phone.title", "phone.apps", "phone.contacts", "phone.empty", "phone.contact", "phone.close" })
                        Assert.AreNotEqual(key, Loc.Get(key));
                }
            }
            finally { Loc.Current = previous; }
        }
    }
}
