using System;
using System.IO;
using System.Linq;
using System.Text.Json;
using AvatarWorld.Core.Avatar;
using AvatarWorld.Core.Localization;
using NUnit.Framework;

// Host-only corpus checks. System.Text.Json is not Unity JsonUtility.
public sealed class SpeechCorpusTests
{
    static readonly string[] Fields = { "pt", "en", "es", "indonesian" };
    static readonly Language[] Languages = { Language.Pt, Language.En, Language.Es, Language.Id };
    static string Resource => File.ReadAllText(Path.Combine(AppContext.BaseDirectory, "character.json"));

    static AvatarSpeechCatalog Load() => JsonSerializer.Deserialize<AvatarSpeechCatalog>(
        Resource, new JsonSerializerOptions { IncludeFields = true });

    [Test]
    public void AllPhrasesAreSearchableInTheirVisibleLanguage()
    {
        var catalog = Load();
        var phrases = catalog.groups.SelectMany(g => g.phrases).ToArray();
        Assert.AreEqual(274, phrases.Length);
        Assert.AreEqual(274, phrases.Select(p => p.id).Distinct().Count());
        // Independent raw-field oracle: each phrase's selected language must match the raw JSON.
        using var document = JsonDocument.Parse(Resource);
        var raw = document.RootElement.GetProperty("groups").EnumerateArray()
            .SelectMany(g => g.GetProperty("phrases").EnumerateArray())
            .ToDictionary(p => p.GetProperty("id").GetString());
        foreach (var phrase in phrases)
            for (int i = 0; i < Languages.Length; i++)
            {
                var expected = raw[phrase.id].GetProperty(Fields[i]).GetString();
                Assert.IsFalse(string.IsNullOrWhiteSpace(expected), phrase.id);
                Assert.AreEqual(expected, phrase.Text(Languages[i]));
                var original = catalog.Search(expected, Languages[i]).ToArray();
                Assert.IsTrue(original.Contains(phrase));
                var transformed = catalog.Search(" " + expected.ToUpperInvariant() + " ", Languages[i]);
                CollectionAssert.AreEqual(original, transformed);
                CollectionAssert.AreEqual(phrases.Where(original.Contains), original);
            }
    }

    [Test]
    public void EveryVisibleGroupHasLabelsInAllFourLanguages()
    {
        var groups = Load().groups;
        Assert.AreEqual(10, groups.Length);
        Assert.AreEqual(10, groups.Select(g => (g.category, g.subcategory)).Distinct().Count());
        foreach (var group in groups)
            foreach (var language in Languages)
                foreach (var key in new[] { "speech." + group.category, "speech." + group.subcategory })
                {
                    var label = Loc.Get(key, language);
                    Assert.IsFalse(string.IsNullOrWhiteSpace(label), key);
                    Assert.AreNotEqual(key, label);
                }
    }

    [Test]
    public void MissingTranslationsUseOnlyVisibleFallbackAndNullEntriesAreIgnored()
    {
        var greeting = new AvatarSpeechPhrase { id = "one", pt = "Olá!", en = "Hello!" };
        var fallback = new AvatarSpeechPhrase { id = "two", en = "Hello, friend!" };
        var catalog = new AvatarSpeechCatalog
        {
            groups = new[] { null, new AvatarSpeechGroup { phrases = null },
                new AvatarSpeechGroup { phrases = new[] { greeting, null, fallback } } }
        };
        CollectionAssert.AreEqual(new[] { greeting }, catalog.Search(" OLA ", Language.Pt));
        CollectionAssert.AreEqual(new[] { fallback }, catalog.Search("HELLO", Language.Pt));
        CollectionAssert.AreEqual(new[] { greeting, fallback }, catalog.Search("hello", Language.En));
        Assert.IsEmpty(catalog.Search(" ", Language.Pt));
        Assert.IsEmpty(catalog.Search("unmatchable sentinel 987654", Language.Pt));
        Assert.IsEmpty(new AvatarSpeechCatalog { groups = null }.Search("hello", Language.En));
    }
}
