#if UNITY_EDITOR
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using System.Reflection;
using AvatarWorld.Core.World;
using AvatarWorld.Runtime;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.LowLevel;
using UnityEngine.TestTools;

namespace AvatarWorld.PlayModeTests
{
    /// <summary>Plano §12: tocar na caixa de som do interior (mouse virtual) liga, desliga e troca a faixa.</summary>
    public class InteriorSpeakerTapPlayTests
    {
        const string Previous = "Audio/home_music";
        Mouse _mouse;
        GameObject _host;
        InputSettings.EditorInputBehaviorInPlayMode _oldEditorBehavior;
        InputSettings.BackgroundBehavior _oldBackground;

        [SetUp]
        public void SetUp()
        {
            // Em batchmode nenhum Game View tem foco; sem isto o Input System descarta os eventos do mouse virtual.
            _oldEditorBehavior = InputSystem.settings.editorInputBehaviorInPlayMode;
            _oldBackground = InputSystem.settings.backgroundBehavior;
            InputSystem.settings.editorInputBehaviorInPlayMode = InputSettings.EditorInputBehaviorInPlayMode.AllDeviceInputAlwaysGoesToGameView;
            InputSystem.settings.backgroundBehavior = InputSettings.BackgroundBehavior.IgnoreFocus;
            _mouse = InputSystem.AddDevice<Mouse>();
        }

        [TearDown]
        public void TearDown()
        {
            InputSystem.settings.editorInputBehaviorInPlayMode = _oldEditorBehavior;
            InputSystem.settings.backgroundBehavior = _oldBackground;
            if (_mouse != null) InputSystem.RemoveDevice(_mouse);
            if (_host != null) Object.Destroy(_host);
            BackgroundMusic.Stop();
        }

        IEnumerator Mouse_(Vector2 position, bool pressed)
        {
            var state = new MouseState { position = position };
            if (pressed) state = state.WithButton(MouseButton.Left);
            InputSystem.QueueStateEvent(_mouse, state);
            _mouse.MakeCurrent();
            yield return null;
        }

        IEnumerator Tap(Vector2 position)
        {
            yield return Mouse_(position, true);
            yield return Mouse_(position, false);
        }

        // Abre o interior, centraliza a camera na caixa e devolve o ponto de tela dela.
        IEnumerator Open(string key, Vector2[] screen)
        {
            BackgroundMusic.Play(Previous);
            _host = new GameObject("Interior");
            var interior = _host.AddComponent<InteriorRuntime>();
            interior.Begin(key, null, null, () => { });
            yield return null;
            var speakers = (Dictionary<SpriteRenderer, SceneSpeakerState>)typeof(InteriorRuntime)
                .GetField("_speakerRenderers", BindingFlags.Instance | BindingFlags.NonPublic).GetValue(interior);
            Assert.IsNotEmpty(speakers, key + ": nenhuma caixa ligada a um sprite");
            var center = speakers.Keys.First().bounds.center;
            var camera = _host.GetComponentInChildren<Camera>();
            camera.transform.position = new Vector3(center.x, center.y, camera.transform.position.z);
            yield return null;
            screen[0] = camera.WorldToScreenPoint(center);
        }

        [UnityTest]
        public IEnumerator TappingTheSpeakerTurnsItOffAndOnAgain()
        {
            var at = new Vector2[1];
            yield return Open("ballet", at);
            Assert.AreEqual("Sound/Music/Ballet_Loop", BackgroundMusic.CurrentTrack);
            yield return Tap(at[0]);
            Assert.AreEqual(Previous, BackgroundMusic.CurrentTrack, "toque desliga a caixa");
            yield return Tap(at[0]);
            Assert.AreEqual("Sound/Music/Ballet_Loop", BackgroundMusic.CurrentTrack, "segundo toque religa");
        }

        [UnityTest]
        public IEnumerator DraggingFromTheSpeakerDoesNotToggleIt()
        {
            var at = new Vector2[1];
            yield return Open("ballet", at);
            yield return Mouse_(at[0], true);
            yield return Mouse_(at[0] + new Vector2(120f, 0f), true);
            yield return Mouse_(at[0] + new Vector2(120f, 0f), false);
            Assert.AreEqual("Sound/Music/Ballet_Loop", BackgroundMusic.CurrentTrack);
        }

        [UnityTest]
        public IEnumerator TappingTheCyclingSpeakerStartsATrack()
        {
            var at = new Vector2[1];
            yield return Open("pharmacy_t1s2", at);
            Assert.AreEqual(Previous, BackgroundMusic.CurrentTrack, "faixa inicial vazia: nada toca ao entrar");
            yield return Tap(at[0]);
            StringAssert.StartsWith("Sound/Music/", BackgroundMusic.CurrentTrack);
        }
    }
}
#endif
