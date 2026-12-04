#if UNITY_EDITOR
using System.Collections;
using AvatarWorld.Runtime;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;

namespace AvatarWorld.PlayModeTests
{
    /// <summary>Plano §12: entrar num interior com caixa ligada no original toca a trilha dela; sair volta a musica anterior.</summary>
    public class InteriorMusicPlayTests
    {
        [UnityTest]
        public IEnumerator AutoplayInteriorPlaysItsTrackAndRestoresThePreviousOnExit()
        {
            BackgroundMusic.Play("Audio/home_music");
            Assert.AreEqual("Audio/home_music", BackgroundMusic.CurrentTrack);
            var host = new GameObject("Interior");
            host.AddComponent<InteriorRuntime>().Begin("ballet", null, null, () => { });
            yield return null;
            Assert.AreEqual("Sound/Music/Ballet_Loop", BackgroundMusic.CurrentTrack);
            Object.Destroy(host);
            yield return null;
            Assert.AreEqual("Audio/home_music", BackgroundMusic.CurrentTrack);
            BackgroundMusic.Stop();
        }

        [UnityTest]
        public IEnumerator SpeakerOffInteriorKeepsTheCurrentMusic()
        {
            BackgroundMusic.Play("Audio/home_music");
            var host = new GameObject("Interior");
            host.AddComponent<InteriorRuntime>().Begin("fancyrestaurant_t1z3", null, null, () => { }); // autoplay false
            yield return null;
            Assert.AreEqual("Audio/home_music", BackgroundMusic.CurrentTrack);
            Object.Destroy(host);
            yield return null;
            Assert.AreEqual("Audio/home_music", BackgroundMusic.CurrentTrack);
            BackgroundMusic.Stop();
        }
    }
}
#endif
