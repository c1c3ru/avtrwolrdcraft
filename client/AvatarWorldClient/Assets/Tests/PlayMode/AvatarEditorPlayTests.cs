using System.Collections;
using System.IO;
using AvatarWorld.Core.Avatar;
using AvatarWorld.Core.Economy;
using AvatarWorld.Runtime;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;

namespace AvatarWorld.PlayModeTests
{
    /// <summary>Abre o editor de avatar de verdade (assets em Resources) e confere que ha o que escolher.</summary>
    public class AvatarEditorPlayTests
    {
        GameObject _go;
        string _savePath;

        [TearDown]
        public void TearDown()
        {
            if (_go != null) Object.DestroyImmediate(_go);
            if (File.Exists(_savePath)) File.Delete(_savePath);
        }

        [UnityTest]
        public IEnumerator OpeningEditorListsItemsForHairAndShirt()
        {
            _savePath = Path.Combine(Application.temporaryCachePath, "editor_play_test.json");
            _go = new GameObject("PlayTest_AvatarEditor");
            var editor = _go.AddComponent<AvatarEditorScreen>();

            editor.Begin(new SaveStore(_savePath), PlayerState.CreateNew(0), () => { });
            for (int frame = 0; frame < 300 && editor.VisibleItemCount == 0; frame++) yield return null;

            Assert.Greater(editor.VisibleItemCount, 0, "cabelo sem opcoes");
            editor.SelectCategory(AvatarCatalog.CategoryShirt);
            Assert.Greater(editor.VisibleItemCount, 0, "camisa sem opcoes");
        }
    }
}
