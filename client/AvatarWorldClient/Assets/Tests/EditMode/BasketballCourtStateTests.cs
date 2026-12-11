using AvatarWorld.Core.World;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    public class BasketballCourtStateTests
    {
        [Test]
        public void EachBasketIsWorthTwoPoints()
        {
            var court = new BasketballCourtState();
            court.RegisterBasket();
            Assert.AreEqual(2, court.Score);
            Assert.AreEqual(1, court.Baskets);
        }

        [Test]
        public void ThirdBasketRevealsTheSecretOnlyOnce()
        {
            var court = new BasketballCourtState();
            Assert.IsFalse(court.RegisterBasket());
            Assert.IsFalse(court.RegisterBasket());
            Assert.IsFalse(court.SecretRevealed);
            Assert.IsTrue(court.RegisterBasket());
            Assert.IsTrue(court.SecretRevealed);
            Assert.AreEqual(6, court.Score);
            Assert.IsFalse(court.RegisterBasket(), "ja foi revelado, nao repete o aviso");
            Assert.IsTrue(court.SecretRevealed);
        }

        [Test]
        public void ResetReturnsBallAndScoreToTheStart()
        {
            var court = new BasketballCourtState();
            court.RegisterBasket();
            court.RegisterBasket();
            court.RegisterBasket();
            court.Reset();
            Assert.AreEqual(0, court.Score);
            Assert.AreEqual(0, court.Baskets);
            Assert.IsFalse(court.SecretRevealed);
        }
    }
}
