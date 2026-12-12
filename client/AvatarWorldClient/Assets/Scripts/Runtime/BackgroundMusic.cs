using AvatarWorld.Core.World;
using UnityEngine;

namespace AvatarWorld.Runtime
{
    /// <summary>
    /// Musica de fundo em loop. HomeManager da level3 serializa _themeSoundName como
    /// On_The_Go_Splash_Screen_Loop; este clip foi mapeado ao arquivo local extraído com esse nome.
    /// </summary>
    public static class BackgroundMusic
    {
        static AudioSource _source;
        static string _currentTrack;
        static bool _muted;
        static long _revision;
        public static bool IsMuted => _muted;
        public static string CurrentTrack => _currentTrack;
        public static SceneMusicSnapshot Snapshot =>
            new SceneMusicSnapshot(_currentTrack, _source != null && _source.loop, _revision);

        /// <summary>Atalho compatível com as trilhas globais que sempre tocam em loop.</summary>
        public static void Play(string resourcePath)
        {
            if (!TryPlay(resourcePath, true))
                Debug.LogWarning("BackgroundMusic: clipe nao encontrado em " + resourcePath);
        }

        public static bool TryPlay(string resourcePath, bool loop)
        {
            if (string.IsNullOrEmpty(resourcePath)) return false;
            if (_currentTrack == resourcePath && _source != null && _source.isPlaying)
            {
                if (_source.loop != loop)
                {
                    _source.loop = loop;
                    _revision++;
                }
                return true;
            }

            var clip = Resources.Load<AudioClip>(resourcePath);
            if (clip == null) return false;

            if (_source == null)
            {
                var go = new GameObject("BackgroundMusic");
                if (Application.isPlaying) Object.DontDestroyOnLoad(go);
                _source = go.AddComponent<AudioSource>();
                _source.playOnAwake = false;
                _source.spatialBlend = 0f;
                _source.volume = 0.5f;
                _source.mute = _muted;
            }

            _source.clip = clip;
            _source.loop = loop;
            _source.mute = _muted;
            _source.Play();
            _currentTrack = resourcePath;
            _revision++;
            return true;
        }

        public static void Stop()
        {
            if (_source != null) _source.Stop();
            if (_currentTrack != null) _revision++;
            _currentTrack = null;
        }

        public static void SetMuted(bool muted)
        {
            _muted = muted;
            if (_source != null) _source.mute = muted;
        }
    }
}
