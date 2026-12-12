using AvatarWorld.Core.Localization;
using AvatarWorld.Core.World;
using AvatarWorld.Runtime;
using NUnit.Framework;
using UnityEngine;

namespace AvatarWorld.Core.Tests
{
    public class HolidayModeTests
    {
        [Test] public void HolidayWorldsAreTheFourReadFromTheOriginalStaticArray()
        {
            CollectionAssert.AreEqual(new[] { 1, 3, 4, 6 }, HolidayMode.Worlds);
            Assert.IsTrue(HolidayMode.AppliesTo(HolidayMode.World));
            Assert.IsTrue(HolidayMode.AppliesTo(HolidayMode.StarDustCity));
            Assert.IsTrue(HolidayMode.AppliesTo(HolidayMode.Countryside));
            Assert.IsTrue(HolidayMode.AppliesTo(HolidayMode.College));
            Assert.IsFalse(HolidayMode.AppliesTo(HolidayMode.Vacation));
            Assert.IsFalse(HolidayMode.AppliesTo(HolidayMode.SnowyMountain));
        }

        [Test] public void HolidayForcesTheActiveHolidayWeatherOnlyInTheHolidayWorlds()
        {
            Assert.AreEqual(8, HolidayMode.HalloweenWeather);
            Assert.AreEqual(7, HolidayMode.SnowXmasWeather);
            Assert.AreEqual(8, HolidayMode.WeatherFor(HolidayMode.College, WorldWeather.Rain, true, 10), "outubro: Halloween");
            Assert.AreEqual(7, HolidayMode.WeatherFor(HolidayMode.College, WorldWeather.Rain, true, 12), "dezembro: Natal/neve");
            Assert.AreEqual(WorldWeather.Rain, HolidayMode.WeatherFor(HolidayMode.College, WorldWeather.Rain, true, 6), "junho: nenhum feriado ativo");
            Assert.AreEqual(WorldWeather.Rain, HolidayMode.WeatherFor(HolidayMode.College, WorldWeather.Rain, false, 10), "desligado: clima salvo");
            Assert.AreEqual(WorldWeather.Snow, HolidayMode.WeatherFor(HolidayMode.SnowyMountain, WorldWeather.Snow, true, 12), "montanha nao participa");
            Assert.AreEqual(WorldWeather.Clear, HolidayMode.WeatherFor(HolidayMode.Vacation, WorldWeather.Clear, true, 10), "resort nao participa");
        }

        [Test] public void ActiveHolidayWeatherCoversOctoberThroughJanuaryOnly()
        {
            Assert.AreEqual(HolidayMode.HalloweenWeather, HolidayMode.ActiveHolidayWeather(10));
            foreach (var month in new[] { 11, 12, 1 })
                Assert.AreEqual(HolidayMode.SnowXmasWeather, HolidayMode.ActiveHolidayWeather(month), "mes " + month);
            foreach (var month in new[] { 2, 3, 4, 5, 6, 7, 8, 9 })
                Assert.IsNull(HolidayMode.ActiveHolidayWeather(month), "mes " + month);
        }

        [Test] public void HalloweenAndSnowXmasAreBothSupportedWeathers()
        {
            Assert.IsTrue(WorldWeather.IsSupported(WorldWeather.Halloween));
            Assert.IsTrue(WorldWeather.IsSupported(WorldWeather.SnowXmas));
            Assert.AreEqual(HolidayMode.HalloweenWeather, WorldWeather.Halloween);
            Assert.AreEqual(HolidayMode.SnowXmasWeather, WorldWeather.SnowXmas);
        }

        [Test] public void SkyHasAHalloweenAndSnowXmasConfigWithAllPhases()
        {
            var file = JsonUtility.FromJson<SkyFile>(Resources.Load<TextAsset>("WorldSlice/sky").text);
            foreach (var weather in new[] { WorldWeather.Clear, WorldWeather.Rain, WorldWeather.Snow, WorldWeather.SnowXmas, WorldWeather.Halloween })
                Assert.IsNotNull(file.For(weather), "clima " + weather + " (tools/export_sky.py)");
        }

        [Test] public void StoreDefaultsToOffAndRemembersTheChoice()
        {
            bool had = PlayerPrefs.HasKey(HolidayModeStore.PrefsKey);
            int old = PlayerPrefs.GetInt(HolidayModeStore.PrefsKey, 0);
            try
            {
                PlayerPrefs.DeleteKey(HolidayModeStore.PrefsKey);
                Assert.IsFalse(HolidayModeStore.IsOn);
                HolidayModeStore.IsOn = true;
                Assert.IsTrue(HolidayModeStore.IsOn);
                HolidayModeStore.IsOn = false;
                Assert.IsFalse(HolidayModeStore.IsOn);
            }
            finally
            {
                if (had) PlayerPrefs.SetInt(HolidayModeStore.PrefsKey, old); else PlayerPrefs.DeleteKey(HolidayModeStore.PrefsKey);
                PlayerPrefs.Save();
            }
        }

        [Test] public void HolidayTextsExistInEveryLanguage()
        {
            foreach (var key in new[] { "holiday.title", "holiday.on", "holiday.off" })
                foreach (Language l in System.Enum.GetValues(typeof(Language)))
                    Assert.IsFalse(string.IsNullOrWhiteSpace(Loc.Get(key, l)), key + " / " + l);
        }
    }
}
