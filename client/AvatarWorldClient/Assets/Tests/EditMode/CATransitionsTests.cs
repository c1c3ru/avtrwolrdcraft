using AvatarWorld.Core.Avatar;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    public class CATransitionsTests
    {
        static CAHandlerEntry Handler(CAConfigEntry config) => new CAHandlerEntry {
            name = "H", spineType = 1, folderName = "Gift", configs = new[] { config }
        };

        [Test]
        public void PreAnimationStartsFirstOnlyWhenPresentAndAllowed()
        {
            var config = new CAConfigEntry { name = "Sleep", preAnimation = "General/Falling_Asleep" };
            Assert.AreEqual(CAPlayType.PlayingPreAnimation, CATransitions.InitialPlayType(config));
            Assert.AreEqual(CAPlayType.PlayingNormalAnimation, CATransitions.InitialPlayType(config, false));
            Assert.AreEqual(CAPlayType.PlayingNormalAnimation, CATransitions.InitialPlayType(new CAConfigEntry { name = "A" }));
        }

        [Test]
        public void NormalLoopsWhenRepetitionsBelowOneAndPlaysOnceWhenOne()
        {
            var loop = CATransitions.Step(Handler(new CAConfigEntry { name = "Wave", repetitions = 0 }), 0, CAPlayType.PlayingNormalAnimation);
            Assert.IsTrue(loop.SetsAnimation);
            Assert.AreEqual("CA/Gift/Wave", loop.Animation);
            Assert.IsTrue(loop.Loop);
            Assert.IsTrue(loop.HasCompletion);

            var once = CATransitions.Step(Handler(new CAConfigEntry { name = "Wave", repetitions = 1 }), 0, CAPlayType.PlayingNormalAnimation);
            Assert.IsFalse(once.Loop);
            Assert.IsTrue(once.HasCompletion);
        }

        [Test]
        public void MoreThanOneRepetitionIsNotSupportedInTheOriginal()
        {
            var step = CATransitions.Step(Handler(new CAConfigEntry { name = "Wave", repetitions = 3 }), 0, CAPlayType.PlayingNormalAnimation);
            Assert.IsTrue(step.SetsAnimation);
            Assert.IsFalse(step.Loop);
            Assert.IsFalse(step.HasCompletion);
        }

        [Test]
        public void PreAndAlternateUseTheRawNamesFromTheConfig()
        {
            var config = new CAConfigEntry { name = "Present_Gift_Start", repetitions = 1,
                preAnimation = "General/Falling_Asleep", alternateIdleAnimation = "CA/Gift/Present_Gift_Loop" };
            var pre = CATransitions.Step(Handler(config), 0, CAPlayType.PlayingPreAnimation);
            Assert.AreEqual("General/Falling_Asleep", pre.Animation);
            Assert.IsFalse(pre.Loop);
            Assert.IsTrue(pre.HasCompletion);
            var alt = CATransitions.Step(Handler(config), 0, CAPlayType.PlayingAlternateIdle);
            Assert.AreEqual("CA/Gift/Present_Gift_Loop", alt.Animation);
            Assert.IsTrue(alt.Loop);
        }

        [Test]
        public void KeepCurrentAnimationAndUnknownTypeSetNothing()
        {
            var keep = Handler(new CAConfigEntry { name = "Look", repetitions = 1, keepCurrentAnimation = true });
            Assert.IsFalse(CATransitions.Step(keep, 0, CAPlayType.PlayingNormalAnimation).SetsAnimation);
            var normal = Handler(new CAConfigEntry { name = "Look", repetitions = 1 });
            Assert.IsFalse(CATransitions.Step(normal, 0, CAPlayType.None).SetsAnimation);
        }

        [Test]
        public void CompletionChainFollowsTheOriginalOrder()
        {
            var withAlt = new CAConfigEntry { name = "Start", alternateIdleAnimation = "CA/Gift/Loop" };
            var plain = new CAConfigEntry { name = "Start" };
            Assert.AreEqual(CACompletion.PlayNormal, CATransitions.AfterNotLooped(CAPlayType.PlayingPreAnimation, plain));
            Assert.AreEqual(CACompletion.PlayAlternateIdle, CATransitions.AfterNotLooped(CAPlayType.PlayingNormalAnimation, withAlt));
            Assert.AreEqual(CACompletion.ReturnToIdle, CATransitions.AfterNotLooped(CAPlayType.PlayingNormalAnimation, plain));
            Assert.AreEqual(CACompletion.PlayLockedAnimation, CATransitions.AfterNotLooped(CAPlayType.PlayingNormalAnimation, plain, true));
            Assert.AreEqual(CACompletion.PlayLockedAnimation, CATransitions.AfterNotLooped(CAPlayType.PlayingNormalAnimation, withAlt, true, false));
            Assert.AreEqual(CACompletion.None, CATransitions.AfterNotLooped(CAPlayType.PlayingNormalAnimation, withAlt, false, false));
            Assert.AreEqual(CACompletion.None, CATransitions.AfterNotLooped(CAPlayType.PlayingAlternateIdle, withAlt));
        }
    }
}
