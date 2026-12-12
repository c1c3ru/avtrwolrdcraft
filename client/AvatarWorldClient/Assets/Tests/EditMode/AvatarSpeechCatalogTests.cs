using System.Linq;
using AvatarWorld.Core.Avatar;
using AvatarWorld.Core.Localization;
using NUnit.Framework;
using UnityEngine;

namespace AvatarWorld.Core.Tests
{
    public sealed class AvatarSpeechCatalogTests
    {
        [Test]
        public void CharacterResourcePreservesBothCategoriesAndAllPhrases()
        {
            var source = Resources.Load<TextAsset>("AvatarSpeech/character");
            Assert.That(source, Is.Not.Null);
            var catalog = JsonUtility.FromJson<AvatarSpeechCatalog>(source.text);
            CollectionAssert.AreEquivalent(new[] { "Statement", "Navigation" }, catalog.groups.Select(group => group.category).Distinct());
            var phrases = catalog.groups.SelectMany(group => group.phrases).ToArray();
            Assert.That(phrases.Length, Is.EqualTo(274));
            Assert.That(phrases.Select(phrase => phrase.id).Distinct().Count(), Is.EqualTo(274));
            var hello = phrases.Single(phrase => phrase.id == "Statement/Greeting/1");
            Assert.That(hello.Text(Language.Pt), Is.EqualTo("Olá!"));
            Assert.That(hello.Text(Language.En), Is.EqualTo("Hello!"));
            Assert.That(hello.Text(Language.Es), Is.EqualTo("¡Hola!"));
            Assert.That(hello.Text(Language.Id), Is.EqualTo("Halo!"));
            Assert.That(hello.animationName, Is.EqualTo("Track_Emojis_Talking/Wave_Talking_Track"));
        }

        [Test]
        public void MissingTranslationUsesEnglishInsteadOfShowingAnEmptyPhrase()
        {
            var phrase = new AvatarSpeechPhrase { pt = " ", en = "Hello!", indonesian = "Halo!" };
            Assert.That(phrase.Text(Language.Pt), Is.EqualTo("Hello!"));
            Assert.That(new AvatarSpeechPhrase().Text(Language.En), Is.Empty);
        }
    }
}
