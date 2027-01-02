using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text.Json;
using AvatarWorld.Core.Avatar;
using Microsoft.VisualBasic.FileIO;
using NUnit.Framework;

// Compare exact names in versioned static skeleton inventories, never another species' inventory.
public class CAClipInventoryTests
{
    static string Root => AppContext.BaseDirectory;
    static CACatalogData ReadCatalog() => JsonSerializer.Deserialize<CACatalogData>(
        File.ReadAllText(Path.Combine(Root, "ca-catalog.json")), new JsonSerializerOptions { IncludeFields = true });

    static Dictionary<int, HashSet<string>> Inventories()
    {
        var adult = new HashSet<string>(StringComparer.Ordinal);
        using (var csv = new TextFieldParser(Path.Combine(Root, "spine-animation-rows.csv")))
        {
            csv.SetDelimiters(",");
            csv.TrimWhiteSpace = false;
            Assert.AreEqual("skeleton_file", csv.ReadFields()[0]);
            while (!csv.EndOfData)
            {
                var row = csv.ReadFields();
                if (row[0] == "Avatar_Spine.skel_108595.txt")
                    adult.Add(row[2]);
            }
        }
        var result = new Dictionary<int, HashSet<string>> { [1] = adult };
        var files = new Dictionary<int, string> {
            [2] = "Baby_Spine.skel_108922.txt",
            [3] = "Pet_Cat_Spine.skel_109400.txt",
            [4] = "Pet_Dog_Spine.skel_109762.txt",
            [13] = "Toddler_Spine.skel_109615.txt",
            [14] = "Pet_Horse.skel_108494.txt",
        };
        using var species = JsonDocument.Parse(File.ReadAllText(Path.Combine(Root, "species-animations.json")));
        foreach (var (kind, file) in files)
            result[kind] = species.RootElement.GetProperty(file).GetProperty("animations").EnumerateArray()
                .Select(x => x.GetString()).ToHashSet(StringComparer.Ordinal);
        foreach (var inventory in result.Values) Assert.Greater(inventory.Count, 0);
        return result;
    }

    [Test]
    public void EverySupportedNormalClipResolvesInItsOwnSkeletonInventory()
    {
        var inventory = Inventories();
        var catalog = ReadCatalog();
        int supported = 0, unsupported = 0;
        foreach (var handler in catalog.handlers)
        {
            if (!CAEligibilityRules.IsExtracted(handler.spineType))
            {
                unsupported += handler.configs.Length;
                continue;
            }
            var clips = inventory[handler.spineType];
            for (int i = 0; i < handler.configs.Length; i++)
            {
                string name = handler.AnimationName(i);
                Assert.IsFalse(!clips.Contains(name), $"{handler.name}/{handler.spineType}/{i}: {name}");
                supported++;
            }
        }
        Assert.AreEqual(3097, supported);
        Assert.AreEqual(53, unsupported);
    }

    [Test]
    public void RawTransitionNamesHaveExactlyTheDocumentedToddlerException()
    {
        var inventory = Inventories();
        var missing = new List<string>();
        var outsidePolicy = new List<string>();
        int pre = 0, alternate = 0;
        foreach (var handler in ReadCatalog().handlers)
        {
            bool supported = CAEligibilityRules.IsExtracted(handler.spineType);
            var clips = supported ? inventory[handler.spineType] : null;
            for (int i = 0; i < handler.configs.Length; i++)
            {
                var cfg = handler.configs[i];
                if (!string.IsNullOrEmpty(cfg.preAnimation))
                {
                    pre++;
                    if (!supported) outsidePolicy.Add($"{handler.name}/{handler.spineType}/{i}/pre:{cfg.preAnimation}");
                    else if (!clips.Contains(cfg.preAnimation))
                        missing.Add($"{handler.name}/{handler.spineType}/{i}/pre:{cfg.preAnimation}");
                }
                if (!string.IsNullOrEmpty(cfg.alternateIdleAnimation))
                {
                    alternate++;
                    if (!supported) outsidePolicy.Add($"{handler.name}/{handler.spineType}/{i}/alternate:{cfg.alternateIdleAnimation}");
                    else if (!clips.Contains(cfg.alternateIdleAnimation))
                        missing.Add($"{handler.name}/{handler.spineType}/{i}/alternate:{cfg.alternateIdleAnimation}");
                }
            }
        }
        Assert.AreEqual(1, pre);
        Assert.AreEqual(21, alternate);
        CollectionAssert.AreEqual(new[] { "IcecreamToddler/13/2/alternate:Crying_Loop" }, missing);
        CollectionAssert.AreEqual(new[] {
            "Bunny_Bed_P218/11/1/pre:General/Falling_Asleep",
            "LevelCACowSleepingAreaDropAreaHandler/15/0/alternate:General/Laying_Idle"
        }, outsidePolicy);
        Assert.IsTrue(inventory[13].Contains("CA/Ice_Cream/Crying_Loop"));
    }
}
