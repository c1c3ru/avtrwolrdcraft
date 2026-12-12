using System;
using System.Collections.Generic;

namespace AvatarWorld.Core.World
{
    /// <summary>
    /// Musica de um interior (&lt;chave&gt;_music.json, tools/export_scene_music.py). No original a trilha e o _soundName da
    /// caixa de som da cena (LevelToggleableAudio) e so toca sozinha ao entrar quando a caixa vem ligada (_isOn=1, campo
    /// "autoplay"); desligada, toca quando o jogador liga a caixa.
    /// </summary>
    public static class SceneMusic
    {
        /// <summary>Caminho em Resources da trilha a tocar ao entrar, ou null para nao mexer na musica.</summary>
        public static string TrackToPlayOnEnter(string track, bool autoplay) =>
            autoplay && !string.IsNullOrEmpty(track) ? "Sound/Music/" + track : null;
    }

    public readonly struct SceneMusicSnapshot
    {
        public readonly string Track;
        public readonly bool Loop;
        public readonly long Revision;

        public SceneMusicSnapshot(string track, bool loop, long revision)
        {
            Track = track;
            Loop = loop;
            Revision = revision;
        }
    }

    /// <summary>Gerencia a sobreposição temporária do interior sem tomar o áudio de outra cena.</summary>
    public sealed class SceneMusicSession
    {
        readonly Func<SceneMusicSnapshot> _current;
        readonly Func<string, bool, bool> _play;
        readonly Action _stop;
        SceneMusicSnapshot _previous;
        long? _ownedRevision;

        public SceneMusicSession(Func<SceneMusicSnapshot> current, Func<string, bool, bool> play, Action stop)
        {
            _current = current;
            _play = play;
            _stop = stop;
        }

        public bool TryPlay(string path, bool loop)
        {
            if (string.IsNullOrEmpty(path)) return false;
            var before = _current();
            if (_ownedRevision == before.Revision && before.Track == path && before.Loop == loop) return true;
            if (!_play(path, loop)) return false;

            var after = _current();
            if (after.Revision == before.Revision) return true;
            if (_ownedRevision != before.Revision) _previous = before;
            _ownedRevision = after.Revision;
            return true;
        }

        public bool SyncSpeakers(IEnumerable<SceneSpeakerState> speakers)
        {
            foreach (var speaker in speakers)
            {
                if (TryPlay(SceneMusic.TrackToPlayOnEnter(speaker.Track, true), speaker.Loop)) return true;
            }
            Restore();
            return false;
        }

        public void Restore()
        {
            long? owned = _ownedRevision;
            _ownedRevision = null;
            if (!owned.HasValue || owned.Value != _current().Revision) return;

            if (string.IsNullOrEmpty(_previous.Track) || !_play(_previous.Track, _previous.Loop))
                _stop();
        }
    }

    [System.Serializable]
    public sealed class SceneMusicFile
    {
        public string track;
        public bool autoplay;
        public SceneSpeakerData[] speakers = new SceneSpeakerData[0];
    }

    [System.Serializable]
    public sealed class SceneSpeakerData
    {
        public int[] renderers = new int[0];
        public string track;
        public string[] tracks = new string[0];
        public bool cycle, isOn, selfStarts, loop;
    }

    /// <summary>Estado de audio por caixa. Sem persistencia: reinicia com os valores da cena.
    /// LevelToggleableMultipleAudio.ToggleState (0x22bfcf0): incrementa o indice enquanto ligada,
    /// desliga ao ultrapassar a lista e volta ao indice zero. Na farmacia o indice inicial e zero,
    /// _isOn=1 mas _soundName vazio: o primeiro toque toca a SEGUNDA faixa.</summary>
    public sealed class SceneSpeakerState
    {
        readonly SceneSpeakerData _data;
        int _index;
        public bool IsOn { get; private set; }
        public string Track { get; private set; }
        public bool Loop => _data.loop;

        public SceneSpeakerState(SceneSpeakerData data)
        {
            _data = data;
            IsOn = data.isOn;
            Track = IsOn && data.selfStarts ? data.track : null;
        }

        public void Toggle()
        {
            if (!_data.cycle)
            {
                IsOn = !IsOn;
                Track = IsOn ? _data.track : null;
                return;
            }
            var tracks = _data.tracks;
            if (tracks == null || tracks.Length == 0) return;
            if (IsOn)
            {
                if (++_index >= tracks.Length)
                {
                    _index = 0;
                    IsOn = false;
                    Track = null;
                    return;
                }
            }
            else
            {
                if (!_data.loop) _index = (_index + 1) % tracks.Length;
                IsOn = true;
            }
            Track = tracks[_index];
        }
    }
}
