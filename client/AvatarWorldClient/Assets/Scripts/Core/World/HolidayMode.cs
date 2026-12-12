using System.Collections.Generic;

namespace AvatarWorld.Core.World
{
    /// <summary>
    /// Regras do "modo feriado" lidas do binario original (Game.World.HolidayGameModeButton, 2026-11-23): ao ligar, o botao grava o clima
    /// do feriado ativo (Halloween, WeatherType 8, ou Natal/neve, Snow_Xmas, WeatherType 7) nos mundos de uma lista estatica de 4
    /// (World, StarDustCity, Countryside, College), lida no global-metadata como o array [1, 3, 4, 6] de PWC.Game.LevelWorldType.
    /// Vacation e SnowyMountain ficam de fora. O original decide qual feriado esta ativo (e se algum esta) por configuracao remota -
    /// nao reproduzida aqui; ActiveHolidayWeather usa o mes do calendario como aproximacao local, documentada (outubro = Halloween,
    /// novembro a janeiro = Natal/neve; fora disso nenhum feriado esta ativo e o botao, embora ligado, nao muda o clima).
    /// O original tambem liga caçadas de evento e reseta um pacote da loja ao ligar o modo - nada disso foi reproduzido.
    /// </summary>
    public static class HolidayMode
    {
        /// <summary>WeatherType do original: Clear 0, Rain 1, Snow 6, Snow_Xmas 7, Halloween 8.</summary>
        public const int SnowXmasWeather = 7, HalloweenWeather = 8;

        // PWC.Game.LevelWorldType
        public const int World = 1, Vacation = 2, StarDustCity = 3, Countryside = 4, SnowyMountain = 5, College = 6;

        public static readonly IReadOnlyList<int> Worlds = new[] { World, StarDustCity, Countryside, College };

        public static bool AppliesTo(int worldType)
        {
            foreach (var w in Worlds) if (w == worldType) return true;
            return false;
        }

        /// <summary>Feriado ativo no mes dado (1-12), ou null se nenhum - aproximacao local do que o original decide por
        /// configuracao remota (ver comentario da classe). Outubro: Halloween. Novembro a janeiro: Natal/neve.</summary>
        public static int? ActiveHolidayWeather(int month)
        {
            if (month == 10) return HalloweenWeather;
            if (month == 11 || month == 12 || month == 1) return SnowXmasWeather;
            return null;
        }

        /// <summary>Clima efetivo de um mundo: o do feriado ativo (ver ActiveHolidayWeather) nos mundos do feriado quando o
        /// modo esta ligado; senao (ou fora de qualquer feriado) o clima salvo.</summary>
        public static int WeatherFor(int worldType, int savedWeather, bool holidayOn, int month)
        {
            if (!holidayOn || !AppliesTo(worldType)) return savedWeather;
            return ActiveHolidayWeather(month) ?? savedWeather;
        }
    }
}
