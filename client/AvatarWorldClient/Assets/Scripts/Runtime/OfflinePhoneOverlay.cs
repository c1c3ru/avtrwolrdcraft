using System;
using System.Collections.Generic;
using AvatarWorld.Core.Localization;
using AvatarWorld.Core.World;
using UnityEngine;
using UnityEngine.UI;

namespace AvatarWorld.Runtime
{
    /// <summary>Local launcher and scene contacts, owned by the interior canvas.</summary>
    public sealed class OfflinePhoneOverlay : MonoBehaviour
    {
        static readonly Vector2 Center = new Vector2(0.5f, 0.5f);
        static readonly Color Ink = new Color(0.13f, 0.18f, 0.29f);
        static readonly Color Paper = new Color(0.97f, 0.98f, 1f);
        static readonly Color ButtonColor = new Color(0.12f, 0.31f, 0.60f);

        OfflinePhoneSession _phone;
        RectTransform _modal, _launcher, _contacts;
        Font _font;
        Text _title, _empty, _page;
        Button _prev, _next;
        readonly Text[] _rows = new Text[OfflinePhoneSession.ContactsPerPage];

        public bool IsOpen => _phone != null && _phone.Page != OfflinePhonePage.Closed;

        public void Begin(RectTransform canvas, IEnumerable<int> sceneAvatarIds)
        {
            _phone = new OfflinePhoneSession(sceneAvatarIds);
            _font = Resources.GetBuiltinResource<Font>("LegacyRuntime.ttf");
            MakeButton("PhoneToggle", canvas, Loc.Get("phone.title"), Open,
                Vector2.zero, 24f, 30f, 244f, 118f);
            _modal = Rect("OfflinePhone", canvas, Vector2.zero, Vector2.one, 0f, 0f, 0f, 0f);
            AddImage(_modal, new Color(0.05f, 0.09f, 0.15f, 0.68f));
            var card = Rect("PhoneCard", _modal, Center, Center, -340f, -420f, 340f, 420f);
            AddImage(card, Paper);
            _title = Label("PhoneTitle", card, "", 48, TextAnchor.MiddleLeft, -296f, 310f, 118f, 383f);
            MakeButton("PhoneClose", card, Loc.Get("phone.close"), Close,
                Center, 142f, 306f, 305f, 384f);

            _launcher = Rect("PhoneApps", card, Center, Center, -303f, -286f, 303f, 270f);
            MakeButton("ContactsApp", _launcher, Loc.Get("phone.contacts"), OpenContacts,
                Center, -275f, 92f, 275f, 210f);

            _contacts = Rect("ContactsPage", card, Center, Center, -303f, -399f, 303f, 284f);
            _empty = Label("ContactsEmpty", _contacts, Loc.Get("phone.empty"), 37,
                TextAnchor.MiddleCenter, -285f, 115f, 285f, 230f);
            for (int i = 0; i < _rows.Length; i++)
            {
                float top = 329f - i * 70f;
                _rows[i] = Label("Contact_" + i, _contacts, "", 35,
                    TextAnchor.MiddleLeft, -267f, top - 67f, 267f, top);
            }
            _prev = MakeButton("ContactsPrevious", _contacts, "‹", () => Move(-1),
                Center, -278f, -263f, -183f, -175f);
            _next = MakeButton("ContactsNext", _contacts, "›", () => Move(1),
                Center, 183f, -263f, 278f, -175f);
            _page = Label("ContactsPageNumber", _contacts, "", 31,
                TextAnchor.MiddleCenter, -174f, -263f, 174f, -175f);
            MakeButton("ContactsBack", _contacts, Loc.Get("back"), Back,
                Center, -152f, -332f, 152f, -268f);
            Refresh();
        }

        void Open()
        {
            _phone.Open();
            // Put the modal above other controls sharing the interior overlay canvas.
            _modal.SetAsLastSibling();
            UiSound.PlayClick();
            Refresh();
        }

        void Close()
        {
            _phone.Close();
            UiSound.PlayClick();
            Refresh();
        }

        void OpenContacts()
        {
            if (!_phone.TryOpenApp(OfflinePhoneSession.ContactsAppId)) return;
            UiSound.PlayClick();
            Refresh();
        }

        void Back()
        {
            _phone.Back();
            UiSound.PlayClick();
            Refresh();
        }

        void Move(int delta)
        {
            if (!_phone.MoveContactPage(delta)) return;
            UiSound.PlayClick();
            Refresh();
        }

        void OnDisable()
        {
            _phone?.Close();
            if (_modal != null) _modal.gameObject.SetActive(false);
        }

        void Refresh()
        {
            _modal.gameObject.SetActive(IsOpen);
            if (!IsOpen) return;
            bool contacts = _phone.Page == OfflinePhonePage.Contacts;
            _title.text = Loc.Get(contacts ? "phone.contacts" : "phone.apps");
            _launcher.gameObject.SetActive(!contacts);
            _contacts.gameObject.SetActive(contacts);
            if (!contacts) return;
            int i = 0;
            foreach (int id in _phone.VisibleContacts())
            {
                _rows[i].text = string.Format(Loc.Get("phone.contact"), id);
                _rows[i++].gameObject.SetActive(true);
            }
            _empty.gameObject.SetActive(i == 0);
            for (; i < _rows.Length; i++) _rows[i].gameObject.SetActive(false);
            _prev.interactable = _phone.ContactPage > 0;
            _next.interactable = _phone.ContactPage + 1 < _phone.ContactPageCount;
            _page.text = (_phone.ContactPage + 1) + " / " + _phone.ContactPageCount;
        }

        Button MakeButton(string name, RectTransform parent, string title, Action click,
            Vector2 anchor, float left, float bottom, float right, float top)
        {
            var rect = Rect(name, parent, anchor, anchor, left, bottom, right, top);
            var graphic = AddImage(rect, ButtonColor);
            var button = rect.gameObject.AddComponent<Button>();
            button.targetGraphic = graphic;
            button.onClick.AddListener(() => click());
            var label = Rect("Label", rect, Vector2.zero, Vector2.one, 6f, 4f, -6f, -4f);
            MakeText(label, title, 32, TextAnchor.MiddleCenter, Color.white);
            return button;
        }

        Text Label(string name, RectTransform parent, string value, int size, TextAnchor align,
            float left, float bottom, float right, float top) =>
            MakeText(Rect(name, parent, Center, Center, left, bottom, right, top), value, size, align, Ink);

        Text MakeText(RectTransform owner, string value, int size, TextAnchor align, Color color)
        {
            var text = owner.gameObject.AddComponent<Text>();
            text.font = _font;
            text.fontSize = size;
            text.alignment = align;
            text.color = color;
            text.text = value;
            text.raycastTarget = false;
            return text;
        }

        static Image AddImage(RectTransform rect, Color color)
        {
            var image = rect.gameObject.AddComponent<Image>();
            image.color = color;
            return image;
        }

        static RectTransform Rect(string name, Transform parent, Vector2 min, Vector2 max,
            float left, float bottom, float right, float top)
        {
            var rect = (RectTransform)new GameObject(name, typeof(RectTransform)).transform;
            rect.SetParent(parent, false);
            rect.anchorMin = min;
            rect.anchorMax = max;
            rect.offsetMin = new Vector2(left, bottom);
            rect.offsetMax = new Vector2(right, top);
            return rect;
        }
    }
}
