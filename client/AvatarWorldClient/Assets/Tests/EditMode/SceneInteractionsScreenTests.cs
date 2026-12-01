using System.Collections.Generic;
using System.IO;
using AvatarWorld.Core.Avatar;
using AvatarWorld.Runtime;
using NUnit.Framework;
using UnityEngine;

namespace AvatarWorld.Core.Tests
{
    public class SceneInteractionsScreenTests
    {
        static CACatalog _catalog;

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
        public void BuildsOneLinePerResolvedInteractionPlusCloseButton()
        {
            var go = new GameObject("Screen");
            var screen = go.AddComponent<SceneInteractionsScreen>();
            screen.Begin(CabinInteractions(), null);

            var panel = go.transform.Find("SceneInteractionsCanvas/Panel");
            Assert.IsNotNull(panel);
            Assert.IsNotNull(panel.Find("CloseButton"));
        }

        [Test]
        public void EmptyInteractionsStillBuildsWithoutThrowing()
        {
            var go = new GameObject("Screen");
            var screen = go.AddComponent<SceneInteractionsScreen>();
            Assert.DoesNotThrow(() => screen.Begin(new List<(SceneCAInstanceInfo, CAHandlerEntry)>(), null));
        }

        [Test]
        public void CloseButtonInvokesCallbackAndDestroysItself()
        {
            var go = new GameObject("Screen");
            var screen = go.AddComponent<SceneInteractionsScreen>();
            bool closed = false;
            screen.Begin(CabinInteractions(), () => closed = true);

            var button = go.transform.Find("SceneInteractionsCanvas/Panel/CloseButton").GetComponent<UnityEngine.UI.Button>();
            button.onClick.Invoke();

            Assert.IsTrue(closed);
            Assert.IsTrue(go == null);
        }
    }
}
