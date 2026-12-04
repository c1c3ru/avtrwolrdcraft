using UnityEngine;

namespace AvatarWorld.Runtime
{
    /// <summary>Como a cor do item e assada na pagina de textura (o tint do slot so cobre Multiply sem segunda textura).</summary>
    public enum PageTint { None, Overlay, Multiply }

    /// <summary>
    /// Texel final (pre-multiplicado, como o Spine espera) de uma pagina de roupa.
    /// Segunda textura ("_ST", T034): o shader original Custom/SkeletonMultiColor com USE_SECOND_TEXTURE faz
    /// out = lerp(principal tingida, second, second.a) nas quatro componentes; a arte "_ST" nao recebe tinta.
    /// </summary>
    public static class PageTexel
    {
        public static float OverlayChannel(float b, float t) => b < 0.5f ? 2f * b * t : 1f - 2f * (1f - b) * (1f - t);

        public static Color32 Shade(Color32 main, PageTint tint, Color color, bool hasSecond, Color32 second)
        {
            float r = main.r / 255f, g = main.g / 255f, b = main.b / 255f, a = main.a / 255f;
            if (tint == PageTint.Overlay)
            {
                r = OverlayChannel(r, color.r); g = OverlayChannel(g, color.g); b = OverlayChannel(b, color.b);
            }
            else if (tint == PageTint.Multiply)
            {
                r *= color.r; g *= color.g; b *= color.b;
            }
            if (hasSecond)
            {
                float s = second.a / 255f;
                r += s * (second.r / 255f - r);
                g += s * (second.g / 255f - g);
                b += s * (second.b / 255f - b);
                a += s * (s - a);
            }
            if (!hasSecond && tint == PageTint.None)
                return new Color32((byte)(main.r * a), (byte)(main.g * a), (byte)(main.b * a), main.a); // igual ao caminho antigo
            byte A = (byte)Mathf.Clamp(Mathf.RoundToInt(a * 255f), 0, 255);
            return new Color32(Byte(r * a), Byte(g * a), Byte(b * a), A);
        }

        static byte Byte(float v) => (byte)Mathf.Clamp(Mathf.RoundToInt(v * 255f), 0, 255);
    }
}
