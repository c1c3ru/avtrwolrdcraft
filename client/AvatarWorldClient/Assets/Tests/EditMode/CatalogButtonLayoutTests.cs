using System;
using System.IO;
using AvatarWorld.Core.Economy;
using AvatarWorld.Runtime;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.UI;
using Object = UnityEngine.Object;

namespace AvatarWorld.Core.Tests
{
    public class CatalogButtonLayoutTests
    {
        GameObject _root;
        string _path;

        [TearDown]
        public void TearDown()
        {
            Object.DestroyImmediate(_root);
            if (File.Exists(_path)) File.Delete(_path);
        }

        [Test]
        public void CatalogButtonDoesNotCoverOtherSettingsControls()
        {
            _path = Path.Combine(Path.GetTempPath(), Guid.NewGuid() + ".json");
            _root = new GameObject("TestHome");
            var desc = JsonUtility.FromJson<SceneDescription>(Resources.Load<TextAsset>("HomeSlice/level3").text);
            var objects = UiSceneBuilder.Build(desc, null, parent: _root.transform);
            var actions = _root.AddComponent<HomeActions>();
            actions.Initialize(objects, new SaveStore(_path), PlayerState.CreateNew(0), () => { },
                openCatalogScreen: () => { });
            actions.Open("SettingsButton");
            Canvas.ForceUpdateCanvases();

            var buttons = objects.Find(o => o.name == "SettingsMenu").GetComponentsInChildren<Button>(true);
            Transform Find(string name) => Array.Find(buttons, b => b.name.Trim() == name).transform;

            var catalog = Find("StudioCatalogButton");
            var panel = catalog.parent;
            Bounds Area(Transform t) => RectTransformUtility.CalculateRelativeRectTransformBounds(panel, t);
            var area = Area(catalog);
            foreach (var name in new[] { "SFX", "Music", "ChatLanguageButton", "WorldResetButton" })
                Assert.IsFalse(area.Intersects(Area(Find(name))), "Catalogos cobre " + name);
        }
    }
}
