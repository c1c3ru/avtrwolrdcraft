#if UNITY_EDITOR
using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Reflection;
using AvatarWorld.Core.Avatar;
using AvatarWorld.Core.Economy;
using AvatarWorld.Runtime;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;

namespace AvatarWorld.PlayModeTests
{
    /// <summary>
    /// NPCs dos interiores: cada "look" exportado em Resources/Interiors/*/*_npcs.json precisa virar um sprite via o mesmo caminho do
    /// jogo (InteriorRuntime.ToAppearance -> AvatarGpuRuntime.CaptureLook). No aparelho quase todos falhavam com
    /// "ArgumentNullException: Value cannot be null. Parameter name: key".
    /// </summary>
    public class InteriorNpcPlayTests
    {
        static readonly string[] SampleInteriors = { "bakery_build_t1s3", "courthouse_t1s4", "hospital_t1s4" };

        [UnityTest, Timeout(600000)]
        public IEnumerator EveryNpcLookInSampleInteriorsCanBeCaptured()
        {
            var state = PlayerState.CreateNew(0);
            var saves = new SaveStore(Path.Combine(Application.temporaryCachePath, "interior_npc_playtest_save.json"));
            var host = new GameObject("NpcTestAvatar");
            var avatar = host.AddComponent<AvatarGpuRuntime>();
            avatar.ConfigureAsWorldAvatar(saves, state, Vector3.zero, 1f, 10);
            float waited = 0f;
            while (!avatar.IsReady && waited < 120f) { waited += Time.unscaledDeltaTime; yield return null; }
            Assert.IsTrue(avatar.IsReady, "avatar do jogador pronto");
            yield return null;

            var runtime = typeof(InteriorRuntime);
            var fileType = runtime.GetNestedType("NpcFile", BindingFlags.NonPublic);
            var toAppearance = runtime.GetMethod("ToAppearance", BindingFlags.NonPublic | BindingFlags.Static);
            Assert.IsNotNull(fileType, "InteriorRuntime.NpcFile");
            Assert.IsNotNull(toAppearance, "InteriorRuntime.ToAppearance");

            var failures = new List<string>();
            int total = 0;
            foreach (var key in SampleInteriors)
            {
                var json = Resources.Load<TextAsset>("Interiors/" + key + "/" + key + "_npcs");
                Assert.IsNotNull(json, key + " _npcs.json");
                var file = JsonUtility.FromJson(json.text, fileType);
                var npcs = (IList)fileType.GetField("npcs").GetValue(file);
                foreach (var npc in npcs)
                {
                    total++;
                    var id = npc.GetType().GetField("id").GetValue(npc);
                    var look = npc.GetType().GetField("look").GetValue(npc);
                    try
                    {
                        var appearance = (AvatarAppearance)toAppearance.Invoke(null, new[] { look });
                        var sprite = avatar.CaptureLook(appearance);
                        if (sprite == null) failures.Add(key + " NPC " + id + ": CaptureLook devolveu null");
                    }
                    catch (TargetInvocationException e) { failures.Add(key + " NPC " + id + ": " + e.InnerException); }
                    catch (Exception e) { failures.Add(key + " NPC " + id + ": " + e); }
                    yield return null;
                }
            }
            UnityEngine.Object.Destroy(host);
            if (failures.Count > 0)
                File.WriteAllText(Path.Combine(Application.temporaryCachePath, "interior_npc_failures.txt"), string.Join("\n----\n", failures));
            Assert.IsEmpty(failures, failures.Count + " de " + total + " NPCs falharam. Primeira falha:\n" + (failures.Count > 0 ? failures[0] : ""));
        }

        [UnityTest, Timeout(600000)]
        public IEnumerator CabinNpcExtrasChangeTheSpriteWithoutChangingPlayerAppearance()
        {
            var state = PlayerState.CreateNew(0);
            var host = new GameObject("NpcExtraCaptureTest");
            Sprite withExtras = null, withoutExtras = null;
            try
            {
                var avatar = host.AddComponent<AvatarGpuRuntime>();
                var saves = new SaveStore(Path.Combine(Application.temporaryCachePath, "npc_extra_playtest_save.json"));
                avatar.ConfigureAsWorldAvatar(saves, state, Vector3.zero, 1f, 10);
                float waited = 0f;
                while (!avatar.IsReady && waited < 120f) { waited += Time.unscaledDeltaTime; yield return null; }
                Assert.IsTrue(avatar.IsReady);
                yield return null;

                var runtime = typeof(InteriorRuntime);
                var fileType = runtime.GetNestedType("NpcFile", BindingFlags.NonPublic);
                var toAppearance = runtime.GetMethod("ToAppearance", BindingFlags.NonPublic | BindingFlags.Static);
                var data = Resources.Load<TextAsset>("Interiors/cabin/cabin_npcs");
                var file = JsonUtility.FromJson(data.text, fileType);
                AvatarAppearance look = null;
                foreach (var npc in (IList)fileType.GetField("npcs").GetValue(file))
                {
                    if ((int)npc.GetType().GetField("id").GetValue(npc) != 100004) continue;
                    look = (AvatarAppearance)toAppearance.Invoke(null, new[] { npc.GetType().GetField("look").GetValue(npc) });
                    break;
                }
                Assert.IsNotNull(look, "NPC 100004 da cabana");
                Assert.IsTrue(look.Extras.Exists(extra => extra.Id == "accessories_body_bags_4"));

                var original = state.Appearance;
                var originalColors = original.ItemColors;
                var originalLook = original.Clone();
                var originalTarget = RenderTexture.active;
                // Clone é do editor por contrato, sem os extras temporários do NPC.
                withoutExtras = avatar.CaptureLook(look.Clone());
                withExtras = avatar.CaptureLook(look);

                Assert.IsNotNull(withExtras);
                Assert.IsNotNull(withoutExtras);
                var actual = withExtras.texture.GetPixels32();
                var control = withoutExtras.texture.GetPixels32();
                Assert.IsTrue(Array.Exists(actual, p => p.a != 0), "captura com extras não vazia");
                Assert.IsTrue(Array.Exists(control, p => p.a != 0), "captura de controle não vazia");
                Assert.That(actual, Is.Not.EqualTo(control), "os extras devem mudar o sprite capturado");
                Assert.AreSame(original, state.Appearance);
                Assert.AreSame(originalColors, state.Appearance.ItemColors);
                Assert.IsTrue(state.Appearance.SameAs(originalLook));
                Assert.AreSame(originalTarget, RenderTexture.active);
            }
            finally
            {
                DestroyCapture(withExtras);
                DestroyCapture(withoutExtras);
                UnityEngine.Object.Destroy(host);
            }
        }

        static void DestroyCapture(Sprite sprite)
        {
            if (sprite == null) return;
            UnityEngine.Object.Destroy(sprite.texture);
            UnityEngine.Object.Destroy(sprite);
        }

        static readonly string[] KindInteriors =
        {
            "daycare_t1z2", "toddlerbaby_t1s3", "toddler_baby_skater_t1z3", "res_street_t1s1", "school_street_t1s2",
            "shopboulevard_l59", "metro_build_t1z3",
        };

        // Plano de paridade §10: cada NPC Toddler/Baby e capturado por um AvatarGpuRuntime do proprio kind (nao pelo do jogador).
        [UnityTest, Timeout(600000)]
        public IEnumerator ToddlerAndBabyNpcsAreCapturedWithTheirOwnSkeleton()
        {
            var runtime = typeof(InteriorRuntime);
            var fileType = runtime.GetNestedType("NpcFile", BindingFlags.NonPublic);
            var toAppearance = runtime.GetMethod("ToAppearance", BindingFlags.NonPublic | BindingFlags.Static);
            var capturers = new Dictionary<AvatarKind, AvatarGpuRuntime>();
            var failures = new List<string>();
            int kids = 0;
            foreach (var key in KindInteriors)
            {
                var json = Resources.Load<TextAsset>("Interiors/" + key + "/" + key + "_npcs");
                Assert.IsNotNull(json, key + " _npcs.json");
                var npcs = (IList)fileType.GetField("npcs").GetValue(JsonUtility.FromJson(json.text, fileType));
                foreach (var npc in npcs)
                {
                    var kindText = (string)npc.GetType().GetField("kind").GetValue(npc);
                    if (!NpcKinds.TryParse(kindText, out var kind) || kind == AvatarKind.Adult) continue;
                    kids++;
                    if (!capturers.TryGetValue(kind, out var capturer))
                    {
                        capturer = new GameObject("NpcCapture_" + kind).AddComponent<AvatarGpuRuntime>();
                        capturer.ConfigureAsNpcCapture(kind);
                        capturers[kind] = capturer;
                        float waited = 0f;
                        while (!capturer.IsReady && waited < 120f) { waited += Time.unscaledDeltaTime; yield return null; }
                        Assert.IsTrue(capturer.IsReady, kind + " pronto");
                        Assert.AreEqual(kind, capturer.Kind);
                    }
                    var id = npc.GetType().GetField("id").GetValue(npc);
                    try
                    {
                        var look = (AvatarAppearance)toAppearance.Invoke(null, new[] { npc.GetType().GetField("look").GetValue(npc) });
                        if (capturer.CaptureLook(look) == null) failures.Add(key + " NPC " + id + " (" + kind + "): CaptureLook devolveu null");
                    }
                    catch (Exception e) { failures.Add(key + " NPC " + id + " (" + kind + "): " + (e.InnerException ?? e)); }
                    yield return null;
                }
            }
            foreach (var c in capturers.Values) UnityEngine.Object.Destroy(c.gameObject);
            Assert.AreEqual(15, kids);
            Assert.IsEmpty(failures, string.Join("\n", failures));
        }
    }
}
#endif
