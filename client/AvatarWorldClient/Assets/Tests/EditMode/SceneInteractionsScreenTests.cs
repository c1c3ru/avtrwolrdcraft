using System.Collections.Generic;
using System.IO;
using System.Linq;
using AvatarWorld.Core.Avatar;
using AvatarWorld.Runtime;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.UI;

namespace AvatarWorld.Core.Tests
{
    public class SceneInteractionsScreenTests
    {
        static CACatalog _catalog;
        GameObject _screenObject;

        [TearDown]
        public void CleanupScreen()
        {
            if (_screenObject != null) Object.DestroyImmediate(_screenObject);
        }

        static Button CloseButton(GameObject screen) => screen.GetComponentsInChildren<Button>()
            .Single(button => button.GetComponentInChildren<Text>().text == "Fechar");

        static List<(SceneCAInstanceInfo info, CAHandlerEntry handler)> CabinInteractions()
        {
            if (_catalog == null)
            {
                string catPath = Path.Combine(Application.dataPath, "Resources/ContextualAnimations/ca-catalog.json");
                _catalog = new CACatalog(JsonUtility.FromJson<CACatalogData>(File.ReadAllText(catPath)));
            }
            string caPath = Path.Combine(Application.dataPath, "Resources/Interiors/cabin/cabin_ca.json");
            var file = JsonUtility.FromJson<SceneCAInstancesFile>(File.ReadAllText(caPath));
            return SceneCAInstances.ResolveAgainst(file, _catalog);
        }

        [Test]
        public void BuildsInteractionPanelAndCloseButton()
        {
            var go = _screenObject = new GameObject("Screen");
            var screen = go.AddComponent<SceneInteractionsScreen>();
            screen.Begin(CabinInteractions(), null);

            var panel = go.transform.Find("SceneInteractionsCanvas/Scrim/Panel");
            Assert.IsNotNull(panel);
            Assert.IsNotNull(CloseButton(go));
            var labels = go.GetComponentsInChildren<Text>().Select(text => text.text).ToArray();
            CollectionAssert.Contains(labels, "Hats / Put_On_Hat (2×)");
            CollectionAssert.Contains(labels, "Hats / Throw_On_Hat (2×)");
        }

        [Test]
        public void EmptyInteractionsStillBuildsWithoutThrowing()
        {
            var go = _screenObject = new GameObject("Screen");
            var screen = go.AddComponent<SceneInteractionsScreen>();
            Assert.DoesNotThrow(() => screen.Begin(new List<(SceneCAInstanceInfo, CAHandlerEntry)>(), null));
        }

        [Test]
        public void CloseButtonInvokesCallbackAndDestroysItself()
        {
            var go = _screenObject = new GameObject("Screen");
            var screen = go.AddComponent<SceneInteractionsScreen>();
            bool closed = false;
            screen.Begin(CabinInteractions(), () => closed = true);

            var button = CloseButton(go);
            button.onClick.Invoke();

            Assert.IsTrue(closed);
            Assert.IsTrue(go == null);
        }
    }
}
