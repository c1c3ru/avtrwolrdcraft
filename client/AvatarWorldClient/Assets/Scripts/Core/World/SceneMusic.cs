namespace AvatarWorld.Core.World
{
    /// <summary>
    /// Musica de um interior (&lt;chave&gt;_music.json, tools/export_scene_music.py). No original a trilha e o _soundName da
    /// caixa de som da cena (LevelToggleableAudio) e so toca sozinha ao entrar quando a caixa vem ligada (_isOn=1, campo
    /// "autoplay"); desligada, toca quando o jogador liga a caixa - isso ainda nao e reproduzido aqui.
    /// </summary>
    public static class SceneMusic
    {
        /// <summary>Caminho em Resources da trilha a tocar ao entrar, ou null para nao mexer na musica.</summary>
        public static string TrackToPlayOnEnter(string track, bool autoplay) =>
            autoplay && !string.IsNullOrEmpty(track) ? "Sound/Music/" + track : null;
    }
}
