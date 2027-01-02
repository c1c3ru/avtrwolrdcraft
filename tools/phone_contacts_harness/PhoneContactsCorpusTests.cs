using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text.Json;
using AvatarWorld.Core.World;
using NUnit.Framework;

// Host adapter for the real DTO; not Unity JsonUtility or UI evidence.
public class PhoneContactsCorpusTests
{
    static readonly JsonSerializerOptions Options = new() { IncludeFields = true };
    static string Read(string file) => File.ReadAllText(Path.Combine(AppContext.BaseDirectory, file));

    [Test]
    public void RealSourceAndResourcePreserveEveryScenesContactsAndPages()
    {
        using var source = JsonDocument.Parse(Read("interior_npcs.json"));
        var resource = JsonSerializer.Deserialize<ScenePhoneContactsFile>(Read("phone_contacts.json"), Options);
        var keys = source.RootElement.EnumerateObject().Select(x => x.Name).OrderBy(k => k, StringComparer.Ordinal);
        CollectionAssert.AreEqual(keys, resource.scenes.Select(s => s.key).OrderBy(k => k, StringComparer.Ordinal));
        Assert.AreEqual(58, resource.scenes.Length);
        int total = 0;
        foreach (var scene in source.RootElement.EnumerateObject())
        {
            var expected = scene.Value.GetProperty("avatars").EnumerateArray()
                .Where(a => a.GetProperty("onPhone").GetBoolean())
                .Select(a => a.GetProperty("id").GetInt32()).Distinct().ToArray();
            var session = new OfflinePhoneSession(resource.IdsForScene(scene.Name));
            session.Open();
            Assert.IsTrue(session.TryOpenApp(OfflinePhoneSession.ContactsAppId));
            var observed = new List<int>();
            do
            {
                var page = session.VisibleContacts().ToArray();
                Assert.IsTrue(page.Length <= OfflinePhoneSession.ContactsPerPage);
                CollectionAssert.AreEqual(expected.Skip(session.ContactPage * OfflinePhoneSession.ContactsPerPage)
                    .Take(OfflinePhoneSession.ContactsPerPage), page);
                observed.AddRange(page);
            } while (session.MoveContactPage(1));
            CollectionAssert.AreEqual(expected, observed);
            Assert.AreEqual(Math.Max(1, (expected.Length + 6) / 7), session.ContactPageCount);
            Assert.AreEqual(session.ContactPageCount - 1, session.ContactPage);
            session.Back();
            Assert.AreEqual(OfflinePhonePage.Launcher, session.Page);
            Assert.AreEqual(0, session.ContactPage);
            Assert.IsEmpty(session.VisibleContacts());
            Assert.IsTrue(session.TryOpenApp(OfflinePhoneSession.ContactsAppId));
            CollectionAssert.AreEqual(expected.Take(7), session.VisibleContacts());
            session.Close();
            Assert.IsEmpty(session.VisibleContacts());
            total += observed.Count;
        }
        Assert.AreEqual(394, total);
    }

    [Test]
    public void JsonDtoAcceptsInt32MaximumButNotOverflow()
    {
        var data = JsonSerializer.Deserialize<ScenePhoneContactsFile>(
            "{\"scenes\":[{\"key\":\"a\",\"ids\":[2147483647]}]}", Options);
        CollectionAssert.AreEqual(new[] { int.MaxValue }, data.IdsForScene("a"));
        bool rejected = false;
        try
        {
            JsonSerializer.Deserialize<ScenePhoneContactsFile>(
                "{\"scenes\":[{\"key\":\"a\",\"ids\":[2147483648]}]}", Options);
        }
        catch (JsonException) { rejected = true; }
        Assert.IsTrue(rejected);
    }
}
