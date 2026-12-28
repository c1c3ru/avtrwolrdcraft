using System;
using System.Collections.Generic;

namespace AvatarWorld.Core.World
{
    public enum OfflinePhonePage { Closed, Launcher, Contacts }

    // Array-shaped DTO for the generated Unity Resources catalog.
    [Serializable]
    public sealed class ScenePhoneContacts
    {
        public string key;
        public int[] ids;
    }

    [Serializable]
    public sealed class ScenePhoneContactsFile
    {
        public ScenePhoneContacts[] scenes;

        public IEnumerable<int> IdsForScene(string key)
        {
            if (string.IsNullOrEmpty(key) || scenes == null) return Array.Empty<int>();
            ScenePhoneContacts match = null;
            foreach (var scene in scenes)
            {
                if (scene == null || scene.key != key) continue;
                if (match != null) return Array.Empty<int>(); // ambiguous scene key
                match = scene;
            }
            return match?.ids ?? Array.Empty<int>();
        }
    }

    /// <summary>One read-only phone session per interior; no save, account, or network access.</summary>
    public sealed class OfflinePhoneSession
    {
        public const string ContactsAppId = "Contacts";
        public const int ContactsPerPage = 7;
        readonly List<int> _contacts = new List<int>();

        public OfflinePhonePage Page { get; private set; }
        public int ContactPage { get; private set; }
        public int ContactPageCount => Math.Max(1, (_contacts.Count + ContactsPerPage - 1) / ContactsPerPage);

        public OfflinePhoneSession(IEnumerable<int> sceneAvatarIds)
        {
            if (sceneAvatarIds == null) return;
            var seen = new HashSet<int>();
            foreach (int id in sceneAvatarIds)
                if (id > 0 && seen.Add(id)) _contacts.Add(id);
        }

        public void Open()
        {
            if (Page == OfflinePhonePage.Closed) Page = OfflinePhonePage.Launcher;
        }

        public void Close()
        {
            Page = OfflinePhonePage.Closed;
            ContactPage = 0;
        }

        public void Back()
        {
            if (Page == OfflinePhonePage.Contacts)
            {
                Page = OfflinePhonePage.Launcher;
                ContactPage = 0;
            }
            else Close();
        }

        public bool TryOpenApp(string id)
        {
            if (Page != OfflinePhonePage.Launcher || id != ContactsAppId) return false;
            Page = OfflinePhonePage.Contacts;
            return true;
        }

        public bool MoveContactPage(int direction)
        {
            if (Page != OfflinePhonePage.Contacts) return false;
            int next = ContactPage + Math.Sign(direction);
            if (next < 0 || next >= ContactPageCount || next == ContactPage) return false;
            ContactPage = next;
            return true;
        }

        public IEnumerable<int> VisibleContacts()
        {
            if (Page != OfflinePhonePage.Contacts) yield break;
            int start = ContactPage * ContactsPerPage;
            int end = Math.Min(start + ContactsPerPage, _contacts.Count);
            for (int i = start; i < end; i++) yield return _contacts[i];
        }
    }
}
