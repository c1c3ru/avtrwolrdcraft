using AvatarWorld.Core.Economy;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    public class CarMakerStateTests
    {
        [Test]
        public void DefaultSelectionMatchesTheCarAtRest()
        {
            var car = new CarMakerState();
            Assert.AreEqual("cm01", car.Breed);
            Assert.AreEqual("hub_caps_01", car.Get("hub_caps"));
            Assert.AreEqual("body_base_01", car.Get("body_base"));
            Assert.AreEqual("", car.Get("car_charm"), "amuleto comeca sem nenhum escolhido");
            Assert.AreEqual("", car.Get("roof_elements"));
            Assert.AreEqual("", car.Get("sticker_full"));
        }

        [Test]
        public void SelectBreedChangesBreedWithoutTouchingOtherCategories()
        {
            var car = new CarMakerState();
            car.Select("hub_caps", "hub_caps_04");
            car.SelectBreed("cm03");
            Assert.AreEqual("cm03", car.Breed);
            Assert.AreEqual("hub_caps_04", car.Get("hub_caps"));
        }

        [Test]
        public void ResetRestoresTheDefaultBreedToo()
        {
            var car = new CarMakerState();
            car.SelectBreed("cm04");
            car.Reset();
            Assert.AreEqual("cm01", car.Breed);
        }

        [Test]
        public void SelectThenGetReturnsTheChoice()
        {
            var car = new CarMakerState();
            car.Select("hub_caps", "hub_caps_04");
            Assert.AreEqual("hub_caps_04", car.Get("hub_caps"));
        }

        [Test]
        public void SelectingNullClearsTheCategory()
        {
            var car = new CarMakerState();
            car.Select("car_charm", "car_charm_02");
            car.Select("car_charm", null);
            Assert.AreEqual("", car.Get("car_charm"));
        }

        [Test]
        public void ResetRestoresTheDefaults()
        {
            var car = new CarMakerState();
            car.Select("car_charm", "car_charm_02");
            car.Select("hub_caps", "hub_caps_05");
            car.Reset();
            Assert.AreEqual("", car.Get("car_charm"));
            Assert.AreEqual("hub_caps_01", car.Get("hub_caps"));
        }

        [Test]
        public void UnknownCategoryStartsEmptyInsteadOfThrowing()
        {
            var car = new CarMakerState();
            Assert.AreEqual("", car.Get("not_a_real_category"));
        }

        [Test]
        public void SaveToThenFromPlayerStateRoundTripsTheSelection()
        {
            var car = new CarMakerState();
            car.Select("hub_caps", "hub_caps_04");
            car.Select("car_charm", "car_charm_02");
            var state = PlayerState.CreateNew(0);

            car.SaveTo(state);
            var reloaded = CarMakerState.FromPlayerState(state);

            Assert.AreEqual("hub_caps_04", reloaded.Get("hub_caps"));
            Assert.AreEqual("car_charm_02", reloaded.Get("car_charm"));
        }

        [Test]
        public void FromPlayerStateOnAnOldSaveWithoutTheFieldFallsBackToTheDefaults()
        {
            var state = PlayerState.CreateNew(0); // CarSelection vazio, como um save anterior a este recurso
            var car = CarMakerState.FromPlayerState(state);
            Assert.AreEqual("hub_caps_01", car.Get("hub_caps"));
            Assert.AreEqual("", car.Get("car_charm"));
        }

        [Test]
        public void FromPlayerStateAcceptsANullPlayerStateAsEmpty()
        {
            var car = CarMakerState.FromPlayerState(null);
            Assert.AreEqual("hub_caps_01", car.Get("hub_caps"));
        }
    }
}
