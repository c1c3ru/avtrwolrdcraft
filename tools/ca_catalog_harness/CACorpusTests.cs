using System;
using System.IO;
using System.Linq;
using System.Text.Json;
using AvatarWorld.Core.Avatar;
using AvatarWorld.Core.World;
using NUnit.Framework;

// Host-only corpus tests. System.Text.Json reads the exported fields; this is not Unity JsonUtility evidence.
public class CACorpusTests
{
    static readonly JsonSerializerOptions Options = new() { IncludeFields = true };
    static string Root => AppContext.BaseDirectory;
    static string InteriorRoot => Path.Combine(Root, "Interiors");
    static string ScenePath(string key) => Path.Combine(InteriorRoot, key, key + "_ca.json");
    static T Read<T>(string path) => JsonSerializer.Deserialize<T>(File.ReadAllText(path), Options);
    static CACatalog LoadCatalog() => new(Read<CACatalogData>(Path.Combine(Root, "ca-catalog.json")));
    static SceneCAInstancesFile Scene(string key) => Read<SceneCAInstancesFile>(ScenePath(key));

    [Test]
    public void CorpusContainsExactlyTheExportedInteriorKeys()
    {
        var expected = InteriorCatalog.AllKeys.Select(ScenePath).OrderBy(x => x, StringComparer.Ordinal).ToArray();
        Assert.AreEqual(58, expected.Length);
        var actual = Directory.GetFiles(InteriorRoot, "*_ca.json", SearchOption.AllDirectories).OrderBy(x => x, StringComparer.Ordinal);
        CollectionAssert.AreEqual(expected, actual);
    }

    [Test]
    public void AllSceneRowsResolveWithExactIdentityAndNoExtraHandlers()
    {
        var catalog = LoadCatalog();
        Assert.AreEqual(974, catalog.HandlerCount);
        Assert.AreEqual(3150, catalog.ConfigCount);
        int total = 0;
        foreach (var key in InteriorCatalog.AllKeys)
        {
            var scene = Scene(key);
            var expected = scene.handlers.Select(x => (x.catalogName, x.spineType, x.count));
            var resolved = SceneCAInstances.ResolveAgainst(scene, catalog);
            CollectionAssert.AreEqual(expected, resolved.Select(x => (x.info.CatalogName, x.info.SpineType, x.info.Count)));
            foreach (var (info, handler) in resolved)
            {
                Assert.Greater(info.Count, 0);
                Assert.AreEqual(info.CatalogName, handler.name);
                Assert.AreEqual(info.SpineType, handler.spineType);
            }
            total += resolved.Count;
        }
        Assert.AreEqual(136, total);
    }

    [Test]
    public void MenuEligibilityAndPagesRetainEveryValidVariantForTheSelectedType()
    {
        var catalog = LoadCatalog();
        int[] types = { 1, 2, 13, 3, 4, 14 };
        int[] expectedTotals = { 127, 0, 7, 1, 1, 0 };
        int[] totals = new int[types.Length];
        int[] variantTotals = new int[types.Length];
        foreach (var key in InteriorCatalog.AllKeys)
        {
            var resolved = SceneCAInstances.ResolveAgainst(Scene(key), catalog);
            for (int i = 0; i < types.Length; i++)
            {
                int type = types[i];
                var expected = resolved.Where(x => x.info.SpineType == type).ToArray();
                var eligible = CAEligibilityRules.ForAvatar(resolved, type, out var excluded);
                CollectionAssert.AreEqual(expected, eligible);
                Assert.AreEqual(resolved.Count, eligible.Count + excluded.Values.Sum());
                totals[i] += eligible.Count;
                int max = type == 1 || type == 2 || type == 13 ? 7 : 6;
                Assert.AreEqual(max, CAMenuPages.MaxItemsPerPage(type));
                var pages = CAMenuPages.Build(eligible, max);
                foreach (var page in pages)
                {
                    Assert.Greater(page.ConfigIndices.Count, 0);
                    Assert.IsTrue(page.ConfigIndices.Count <= max);
                    Assert.IsTrue(eligible.Any(x => x.info.CatalogName == page.Source.CatalogName &&
                        x.info.SpineType == page.Source.SpineType && ReferenceEquals(x.handler, page.Handler)));
                    variantTotals[i] += page.ConfigIndices.Count;
                }
                var variants = expected.SelectMany(x => x.handler.configs.Select((cfg, index) => (cfg, index))
                    .Where(y => y.cfg != null && !string.IsNullOrEmpty(y.cfg.name))
                    .Select(y => (x.info.CatalogName, x.info.SpineType, y.index)));
                CollectionAssert.AreEqual(variants, pages.SelectMany(p => p.ConfigIndices.Select(index => (p.Source.CatalogName, p.Source.SpineType, index))));
            }
        }
        CollectionAssert.AreEqual(expectedTotals, totals);
        CollectionAssert.AreEqual(new[] { 351, 0, 15, 2, 1, 0 }, variantTotals);
    }

    [Test]
    public void CabinUsesOnlyTheTwoSourceMatchedAdultHatPreviews()
    {
        var resolved = SceneCAInstances.ResolveAgainst(Scene("cabin"), LoadCatalog());
        Assert.AreEqual(1, resolved.Count);
        var (info, handler) = resolved.Single();
        Assert.AreEqual("LevelCAHatItemHandler", info.CatalogName);
        Assert.AreEqual(2, info.Count);
        var clips = Enumerable.Range(0, handler.configs.Length).Select(i => SceneCAPreview.ClipFor(info, handler, i, 1)).ToArray();
        CollectionAssert.AreEqual(new[] { "CA/Hats/Put_On_Hat", "CA/Hats/Throw_On_Hat" }.OrderBy(x => x), clips.OrderBy(x => x));
        foreach (int type in new[] { 2, 13, 3, 4, 14 })
            foreach (int i in Enumerable.Range(0, handler.configs.Length))
                Assert.IsNull(SceneCAPreview.ClipFor(info, handler, i, type));
    }
}
