using System.Collections.Generic;
using System.IO;
using AvatarWorld.Core.Avatar;
using NUnit.Framework;
using UnityEngine;

namespace AvatarWorld.Core.Tests
{
    // Plano de paridade §10: NPCs Toddler/Baby de cena usam o esqueleto do proprio kind (campo "kind" do <chave>_npcs.json).
    public class NpcKindsTests
    {
        static readonly string[] KindInteriors =
        {
            "daycare_t1z2", "toddlerbaby_t1s3", "toddler_baby_skater_t1z3", "res_street_t1s1", "school_street_t1s2",
            "shopboulevard_l59", "metro_build_t1z3",
        };

        [Test]
        public void MissingKindIsAdultAndKnownHumanKindsParse()
        {
            Assert.IsTrue(NpcKinds.TryParse(null, out var k)); Assert.AreEqual(AvatarKind.Adult, k);
            Assert.IsTrue(NpcKinds.TryParse("", out k)); Assert.AreEqual(AvatarKind.Adult, k);
            Assert.IsTrue(NpcKinds.TryParse("Toddler", out k)); Assert.AreEqual(AvatarKind.Toddler, k);
            Assert.IsTrue(NpcKinds.TryParse("Baby", out k)); Assert.AreEqual(AvatarKind.Baby, k);
        }

        [Test]
        public void NonHumanKindsAreRejectedNotDrawnAsAdults()
        {
            // airport_t1s6 tem NPC Cat (SpineType 3): fora de escopo, nao pode virar adulto por engano
            Assert.IsFalse(NpcKinds.TryParse("Cat", out _));
            Assert.IsFalse(NpcKinds.TryParse("toddler", out _), "o exportador grava o nome exato do enum");
        }

        [Test]
        public void KindsNeededIsDistinctInFixedOrderAndSkipsUnknown()
        {
            CollectionAssert.AreEqual(new[] { AvatarKind.Adult, AvatarKind.Toddler, AvatarKind.Baby },
                NpcKinds.KindsNeeded(new[] { "Baby", null, "Cat", "Toddler", "Baby", "" }));
            CollectionAssert.IsEmpty(NpcKinds.KindsNeeded(new string[0]));
        }

        [Test]
        public void TheSevenKindInteriorsDeclareFifteenToddlerOrBabyNpcs()
        {
            int kids = 0;
            foreach (var key in KindInteriors)
            {
                var path = Path.Combine(Application.dataPath, "Resources/Interiors", key, key + "_npcs.json");
                var file = JsonUtility.FromJson<NpcFileProbe>(File.ReadAllText(path));
                var kinds = new List<string>();
                foreach (var n in file.npcs) kinds.Add(n.kind);
                var needed = NpcKinds.KindsNeeded(kinds);
                Assert.IsTrue(needed.Contains(AvatarKind.Toddler) || needed.Contains(AvatarKind.Baby), key);
                foreach (var n in file.npcs)
                    if (n.kind == "Toddler" || n.kind == "Baby") kids++;
            }
            Assert.AreEqual(15, kids);
        }

        [System.Serializable] class NpcProbe { public int id; public string kind; }
        [System.Serializable] class NpcFileProbe { public List<NpcProbe> npcs = new List<NpcProbe>(); }
    }
}
