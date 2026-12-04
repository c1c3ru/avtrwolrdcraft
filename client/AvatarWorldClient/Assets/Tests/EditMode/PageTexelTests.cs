using System.IO;
using AvatarWorld.Runtime;
using NUnit.Framework;
using UnityEngine;

namespace AvatarWorld.Core.Tests
{
    // T034: "_ST" = Second Texture. Original shader Custom/SkeletonMultiColor (USE_SECOND_TEXTURE):
    // out = lerp(tinted main, second, second.a) on all four channels; the page is then premultiplied for Spine.
    public class PageTexelTests
    {
        static readonly Color32 Clear = new Color32(0, 0, 0, 0);

        [Test]
        public void WithoutTintOrSecondItOnlyPremultiplies()
        {
            Assert.AreEqual(new Color32(100, 50, 0, 128), PageTexel.Shade(new Color32(200, 100, 0, 128), PageTint.None, Color.white, false, Clear));
        }

        [Test]
        public void OpaqueSecondReplacesTheTintedMain()
        {
            var second = new Color32(10, 200, 30, 255);
            Assert.AreEqual(second, PageTexel.Shade(new Color32(255, 255, 255, 255), PageTint.Multiply, Color.red, true, second));
        }

        [Test]
        public void TransparentSecondKeepsTheTintedMain()
        {
            var red = PageTexel.Shade(new Color32(255, 255, 255, 255), PageTint.Multiply, Color.red, true, new Color32(0, 255, 0, 0));
            Assert.AreEqual(new Color32(255, 0, 0, 255), red);
        }

        [Test]
        public void HalfAlphaSecondLerpsAllChannelsIncludingAlpha()
        {
            // main = transparent, second = white at a=0.5: lerp -> rgb 0.5*1, a = 0 + 0.5*(0.5-0) = 0.25 -> premultiplied
            var o = PageTexel.Shade(Clear, PageTint.None, Color.white, true, new Color32(255, 255, 255, 128));
            Assert.AreEqual(64, o.a, 1);
            Assert.AreEqual(32, o.r, 1);
        }

        [Test]
        public void OverlayMatchesTheOriginalOverlayBlend()
        {
            // b < 0.5: 2*b*t ; b >= 0.5: 1 - 2(1-b)(1-t)
            Assert.AreEqual(0.25f, PageTexel.OverlayChannel(0.25f, 0.5f), 1e-5f);
            Assert.AreEqual(0.75f, PageTexel.OverlayChannel(0.75f, 0.5f), 1e-5f);
        }

        [Test]
        public void ManifestSecondTexturesExistAsClothingPngs()
        {
            var text = File.ReadAllText(Path.Combine(Application.dataPath, "Resources/AvatarSpine/clothing-manifest.json"));
            var manifest = JsonUtility.FromJson<ManifestProbe>(text);
            int seconds = 0;
            foreach (var item in manifest.items)
                foreach (var piece in item.pieces)
                {
                    if (string.IsNullOrEmpty(piece.second)) continue;
                    seconds++;
                    StringAssert.EndsWith("_color", item.id, "so itens coloriveis tem segunda textura");
                    Assert.IsTrue(File.Exists(Path.Combine(Application.dataPath, "Resources/AvatarSpine/Clothing", piece.second)), piece.second);
                }
            Assert.AreEqual(179, seconds);
        }

        [System.Serializable] class PieceProbe { public string template; public string file; public string second; }
        [System.Serializable] class ItemProbe { public string id; public System.Collections.Generic.List<PieceProbe> pieces; }
        [System.Serializable] class ManifestProbe { public System.Collections.Generic.List<ItemProbe> items; }
    }
}
