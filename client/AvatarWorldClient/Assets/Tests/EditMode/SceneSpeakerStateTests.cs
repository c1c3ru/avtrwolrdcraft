using AvatarWorld.Core.World;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    public class SceneSpeakerStateTests
    {
        [Test]
        public void OffSpeakerStartsOnlyAfterTapAndStopsAfterAnotherTap()
        {
            var state = new SceneSpeakerState(new SceneSpeakerData { track = "Bank_Loop", selfStarts = true });
            Assert.AreEqual(null, state.Track);
            state.Toggle();
            Assert.AreEqual("Bank_Loop", state.Track);
            state.Toggle();
            Assert.AreEqual(null, state.Track);
            Assert.IsFalse(state.IsOn);
        }

        [Test]
        public void InitiallyOnSpeakerCanBeStopped()
        {
            var state = new SceneSpeakerState(new SceneSpeakerData { track = "Ballet_Loop", selfStarts = true, isOn = true });
            Assert.AreEqual("Ballet_Loop", state.Track);
            state.Toggle();
            Assert.AreEqual(null, state.Track);
        }

        [Test]
        public void StationaryItemDoesNotAutoplayEvenWhenSerializedOn()
        {
            var state = new SceneSpeakerState(new SceneSpeakerData { track = "Loop", isOn = true, selfStarts = false });
            Assert.AreEqual(null, state.Track);
            state.Toggle(); // serialized on -> off
            Assert.AreEqual(null, state.Track);
            state.Toggle();
            Assert.AreEqual("Loop", state.Track);
        }

        [Test]
        public void PharmacyStartsSilentThenSecondTrackThenOffThenFirstTrack()
        {
            var state = new SceneSpeakerState(new SceneSpeakerData {
                cycle = true, isOn = true, selfStarts = true, loop = true,
                tracks = new[] { "Doctor_Office_Loop_1", "Doctor_Office_Loop_2" }
            });
            Assert.AreEqual(null, state.Track);
            state.Toggle();
            Assert.AreEqual("Doctor_Office_Loop_2", state.Track);
            state.Toggle();
            Assert.AreEqual(null, state.Track);
            Assert.IsFalse(state.IsOn);
            state.Toggle();
            Assert.AreEqual("Doctor_Office_Loop_1", state.Track);
            state.Toggle();
            Assert.AreEqual("Doctor_Office_Loop_2", state.Track);
        }

        [Test]
        public void EmptyCycleDoesNotThrowOrInventTrack()
        {
            var state = new SceneSpeakerState(new SceneSpeakerData { cycle = true, tracks = null });
            state.Toggle();
            Assert.AreEqual(null, state.Track);
            Assert.IsFalse(state.IsOn);
        }

        [Test]
        public void TwoSpeakersKeepIndependentState()
        {
            var data = new SceneSpeakerData { track = "Loop", isOn = true, selfStarts = true };
            var first = new SceneSpeakerState(data);
            var second = new SceneSpeakerState(data);
            first.Toggle();
            Assert.AreEqual(null, first.Track);
            Assert.AreEqual("Loop", second.Track);
        }
    }
}
