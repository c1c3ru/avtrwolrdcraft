using System.Collections.Generic;
using AvatarWorld.Core.World;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    public class SceneMusicSessionTests
    {
        sealed class FakeChannel
        {
            public readonly HashSet<string> Available = new HashSet<string>();
            public SceneMusicSnapshot State;
            public void Stop() => State = new SceneMusicSnapshot(null, false, State.Revision + 1);
            public bool Play(string path, bool loop)
            {
                if (!Available.Contains(path)) return false;
                if (State.Track != path || State.Loop != loop)
                    State = new SceneMusicSnapshot(path, loop, State.Revision + 1);
                return true;
            }

            public SceneMusicSession Session() => new SceneMusicSession(() => State, Play, Stop);
        }

        static SceneSpeakerState Speaker(string name, bool loop = true) =>
            new SceneSpeakerState(new SceneSpeakerData { track = name, isOn = true, selfStarts = true, loop = loop });

        [Test]
        public void MissingFirstClipDoesNotHideAPlayableSpeaker()
        {
            var channel = new FakeChannel();
            channel.Available.Add("Sound/Music/Real");
            Assert.IsTrue(channel.Session().SyncSpeakers(new[] { Speaker("Missing"), Speaker("Real", false) }));
            Assert.AreEqual("Sound/Music/Real", channel.State.Track);
            Assert.IsFalse(channel.State.Loop);
        }

        [Test]
        public void SwitchAndTurnOffRestoresExactPreviousMusicOnlyOnce()
        {
            var channel = new FakeChannel();
            channel.Available.UnionWith(new[] { "Audio/home_music", "Sound/Music/A", "Sound/Music/B" });
            channel.Play("Audio/home_music", false);
            var session = channel.Session();
            Assert.IsTrue(session.SyncSpeakers(new[] { Speaker("A") }));
            Assert.IsTrue(session.SyncSpeakers(new[] { Speaker("B") }));
            Assert.IsFalse(session.SyncSpeakers(new SceneSpeakerState[0]));
            Assert.AreEqual("Audio/home_music", channel.State.Track);
            Assert.IsFalse(channel.State.Loop);
            long released = channel.State.Revision;
            session.Restore();
            Assert.AreEqual(released, channel.State.Revision);
        }

        [Test]
        public void DestroyingAnOlderInteriorCannotClobberMusicFromAnotherScene()
        {
            var channel = new FakeChannel();
            channel.Available.UnionWith(new[] { "Audio/home_music", "Sound/Music/A", "Audio/next" });
            channel.Play("Audio/home_music", true);
            var session = channel.Session();
            Assert.IsTrue(session.SyncSpeakers(new[] { Speaker("A") }));
            channel.Play("Audio/next", true);
            session.Restore();
            Assert.AreEqual("Audio/next", channel.State.Track);
        }

        [Test]
        public void NoPreviousTrackMeansStopOnExit()
        {
            var channel = new FakeChannel();
            channel.Available.Add("Sound/Music/A");
            var session = channel.Session();
            Assert.IsTrue(session.TryPlay("Sound/Music/A", true));
            session.Restore();
            Assert.IsNull(channel.State.Track);
        }

        [Test]
        public void FailedRestoreDoesNotLeaveTheInteriorMusicPlaying()
        {
            var channel = new FakeChannel();
            channel.Available.UnionWith(new[] { "Audio/home_music", "Sound/Music/A" });
            channel.Play("Audio/home_music", true);
            var session = channel.Session();
            Assert.IsTrue(session.TryPlay("Sound/Music/A", true));
            channel.Available.Remove("Audio/home_music");
            session.Restore();
            Assert.IsNull(channel.State.Track);
        }

        [Test]
        public void MissingInteriorClipPreservesBackground()
        {
            var channel = new FakeChannel();
            channel.Available.Add("Audio/home_music");
            channel.Play("Audio/home_music", true);
            var session = channel.Session();
            Assert.IsFalse(session.SyncSpeakers(new[] { Speaker("Missing") }));
            session.Restore();
            Assert.AreEqual("Audio/home_music", channel.State.Track);
            Assert.AreEqual(1, channel.State.Revision);
        }
    }
}
