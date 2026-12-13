using System;
using System.Collections.Generic;
using System.Globalization;
using AvatarWorld.Core.Localization;

namespace AvatarWorld.Core.Avatar
{
    // Fields match the array-based Resources/AvatarSpeech/character.json.
    [Serializable]
    public sealed class AvatarSpeechCatalog
    {
        public AvatarSpeechGroup[] groups = Array.Empty<AvatarSpeechGroup>();

        /// <summary>Searches only the text that the player would actually see, including its fallback.</summary>
        public IEnumerable<AvatarSpeechPhrase> Search(string query, Language language)
        {
            if (string.IsNullOrWhiteSpace(query) || groups == null) yield break;
            string needle = query.Trim();
            var comparison = CultureInfo.InvariantCulture.CompareInfo;
            const CompareOptions options = CompareOptions.IgnoreCase | CompareOptions.IgnoreNonSpace;

            foreach (var group in groups)
            {
                if (group == null || group.phrases == null) continue;
                foreach (var phrase in group.phrases)
                {
                    if (phrase == null) continue;
                    string text = phrase.Text(language);
                    if (!string.IsNullOrWhiteSpace(text) && comparison.IndexOf(text, needle, options) >= 0)
                        yield return phrase;
                }
            }
        }
    }

    [Serializable]
    public sealed class AvatarSpeechGroup
    {
        public string category;
        public string subcategory;
        public AvatarSpeechPhrase[] phrases = Array.Empty<AvatarSpeechPhrase>();
    }

    [Serializable]
    public sealed class AvatarSpeechPhrase
    {
        public string id, en, pt, es, animationName;
        // JsonUtility cannot map two fields named id: the stable ID is id and Indonesian is indonesian.
        public string indonesian;

        public string Text(Language language)
        {
            string text;
            switch (language)
            {
                case Language.En: text = en; break;
                case Language.Es: text = es; break;
                case Language.Id: text = indonesian; break;
                default: text = pt; break;
            }
            if (!string.IsNullOrWhiteSpace(text)) return text;
            if (!string.IsNullOrWhiteSpace(en)) return en;
            if (!string.IsNullOrWhiteSpace(pt)) return pt;
            if (!string.IsNullOrWhiteSpace(es)) return es;
            return indonesian ?? string.Empty;
        }
    }
}
