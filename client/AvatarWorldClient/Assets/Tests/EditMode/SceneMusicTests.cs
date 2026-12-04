using System.Collections.Generic;
using System.IO;
using AvatarWorld.Core.World;
using NUnit.Framework;
using UnityEngine;

namespace AvatarWorld.Core.Tests
{
    // Plano de paridade §12: <chave>_music.json (tools/export_scene_music.py) -> qual trilha tocar ao entrar no interior.
    public class SceneMusicTests
    {
        [System.Serializable] class MusicProbe { public string track; public bool autoplay; }

        static string Decide(string json)
        {
            if (string.IsNullOrEmpty(json)) return null;
            var f = JsonUtility.FromJson<MusicProbe>(json);
            return SceneMusic.TrackToPlayOnEnter(f.track, f.autoplay);
        }

        [Test]
        public void OnlyAutoplayTracksPlayOnEnter()
        {
            Assert.AreEqual("Sound/Music/Ballet_Loop", Decide("{\"track\":\"Ballet_Loop\",\"autoplay\":true}"));
            // caixa desligada no original (_isOn=0): so toca quando o jogador liga
            Assert.IsNull(Decide("{\"track\":\"Italian_Restaurant_Loop\",\"autoplay\":false}"));
            // farmacia: caixa que cicla, track nulo
            Assert.IsNull(Decide("{\"track\":null,\"source\":\"level_speaker_cycle\",\"autoplay\":false}"));
            Assert.IsNull(Decide("{\"track\":null,\"autoplay\":null}"));
        }

        [Test]
        public void MissingOrBrokenFileMeansNoMusicChange()
        {
            Assert.IsNull(SceneMusic.TrackToPlayOnEnter(null, true));
            Assert.IsNull(Decide(""));
            Assert.IsNull(Decide("{\"track\":\"\",\"autoplay\":true}"));
        }

        [Test]
        public void RealInteriorsHaveFourteenAutoplayTracksAllPresentAsClips()
        {
            var dir = Path.Combine(Application.dataPath, "Resources/Interiors");
            var found = new List<string>();
            foreach (var file in Directory.GetFiles(dir, "*_music.json", SearchOption.AllDirectories))
            {
                var path = Decide(File.ReadAllText(file));
                if (path == null) continue;
                found.Add(path);
                Assert.IsTrue(File.Exists(Path.Combine(Application.dataPath, "Resources", path + ".ogg")), path + " sem .ogg");
            }
            Assert.AreEqual(14, found.Count);
            CollectionAssert.Contains(found, "Sound/Music/Metro_Station_Loop");
        }
    }
}
