using AvatarWorld.Core.Localization;
using System;
using AvatarWorld.Core.Economy;
using AvatarWorld.Core.World;
using UnityEngine;

namespace AvatarWorld.Runtime
{
    /// <summary>Primeira fatia offline de gameplay: quadra original, avatar salvo e arremesso por arraste.</summary>
    public sealed class BasketballCourtRuntime : MonoBehaviour
    {
        SaveStore _saves;
        PlayerState _state;
        Action _onExit;
        Camera _camera;
        SpriteRenderer _ball;
        Vector3 _ballHome;
        Vector3 _shotStart;
        Vector3 _shotTarget;
        float _shotTime;
        float _fallTime;
        bool _falling;
        // Centro do aro em relacao ao centro do sprite da cesta (ja na escala 0,8), medido no aparelho.
        static readonly Vector2 RingOffset = new Vector2(0.65f, 1.57f);
        const float HoopX = 6.25f, HoopY = -0.4f, FallSeconds = 0.45f, FallDistance = 1.0f;
        const float SecretMessageSeconds = 2.5f; // tempo de exibicao do aviso de segredo revelado
        readonly BasketballCourtState _court = new BasketballCourtState();
        float _secretMessageUntil;
        bool _dragging;
        bool _shooting;
        string _messageKey = "court.hint"; // chave de Loc, resolvida a cada quadro (o idioma pode mudar)

        public int Score => _court.Score;
        public bool IsDragging => _dragging;

        public void Begin(SaveStore saves, PlayerState state, Action onExit)
        {
            _saves = saves ?? throw new ArgumentNullException(nameof(saves));
            _state = state ?? throw new ArgumentNullException(nameof(state));
            _onExit = onExit;
            BuildCourt();
        }

        void BuildCourt()
        {
            _camera = new GameObject("CourtCamera", typeof(Camera)).GetComponent<Camera>();
            _camera.transform.SetParent(transform, false);
            _camera.tag = "MainCamera";
            _camera.orthographic = true;
            _camera.orthographicSize = 5.25f;
            _camera.clearFlags = CameraClearFlags.SolidColor;
            _camera.backgroundColor = new Color(0.72f, 0.76f, 0.82f);
            _camera.transform.position = new Vector3(0, 0, -10);

            AddSprite("Quadra", "BasketballCourt/BG_01", Vector3.zero, 0, true);
            AddSprite("Cesta esquerda", "BasketballCourt/Hoop", new Vector3(-6.25f, -0.4f, 0), 2, false);
            // A cesta direita e a esquerda espelhada, para o poste ficar do lado de fora da quadra.
            AddSprite("Cesta direita", "BasketballCourt/Hoop", new Vector3(6.25f, -0.4f, 0), 2, false).flipX = true;
            _ball = AddSprite("Bola arremessável", "BasketballCourt/Ball", new Vector3(0, -2.25f, 0), 5, false);
            _ballHome = _ball.transform.position;

            var avatarHost = new GameObject("Avatar salvo na quadra");
            avatarHost.transform.SetParent(transform, false);
            var avatar = avatarHost.AddComponent<AvatarGpuRuntime>();
            avatar.ConfigureAsWorldAvatar(_saves, _state, new Vector3(-3.2f, -2.7f, 0), 0.55f);
            Debug.Log("BasketballCourt: quadra e avatar carregados; arraste a bola para jogar");
        }

        SpriteRenderer AddSprite(string objectName, string resource, Vector3 position, int order, bool fitCourt)
        {
            var texture = Resources.Load<Texture2D>(resource);
            if (texture == null) throw new InvalidOperationException("Asset da quadra ausente: " + resource);
            var sprite = Sprite.Create(texture, new Rect(0, 0, texture.width, texture.height), new Vector2(0.5f, 0.5f), 100f);
            var go = new GameObject(objectName);
            go.transform.SetParent(transform, false);
            go.transform.localPosition = position;
            var renderer = go.AddComponent<SpriteRenderer>();
            renderer.sprite = sprite;
            renderer.sortingOrder = order;
            if (fitCourt)
            {
                float width = _camera.orthographicSize * 2f * _camera.aspect;
                go.transform.localScale = new Vector3(width / sprite.bounds.size.x,
                    (_camera.orthographicSize * 2f) / sprite.bounds.size.y, 1f);
            }
            else if (objectName.StartsWith("Cesta")) go.transform.localScale = Vector3.one * 0.8f;
            else go.transform.localScale = Vector3.one * 0.65f;
            return renderer;
        }

        void Update()
        {
            if (_falling)
            {
                // A bola atravessa o aro e some; volta ao centro quando a queda termina.
                _fallTime += Time.deltaTime;
                float f = Mathf.Clamp01(_fallTime / FallSeconds);
                _ball.transform.position = new Vector3(_shotTarget.x, _shotTarget.y - FallDistance * f * f, 0);
                if (f >= 1f)
                {
                    _falling = false;
                    _shooting = false;
                    _ball.transform.position = _ballHome;
                }
                return;
            }
            if (_shooting)
            {
                _shotTime += Time.deltaTime * 1.6f;
                float t = Mathf.Clamp01(_shotTime);
                var p = Vector3.Lerp(_shotStart, _shotTarget, t);
                p.y += Mathf.Sin(t * Mathf.PI) * 2.4f;
                _ball.transform.position = p;
                if (t >= 1f)
                {
                    bool revealedNow = _court.RegisterBasket();
                    if (revealedNow)
                    {
                        _messageKey = "court.secret";
                        _secretMessageUntil = Time.time + SecretMessageSeconds;
                    }
                    else if (Time.time >= _secretMessageUntil)
                        _messageKey = "court.scored";
                    _falling = true;
                    _fallTime = 0f;
                }
                return;
            }

#if ENABLE_INPUT_SYSTEM
            var touchscreen = UnityEngine.InputSystem.Touchscreen.current;
            if (touchscreen != null && (touchscreen.primaryTouch.press.isPressed || touchscreen.primaryTouch.press.wasReleasedThisFrame))
            {
                var touch = touchscreen.primaryTouch;
                Vector2 position = touch.position.ReadValue();
                Vector3 world = _camera.ScreenToWorldPoint(new Vector3(position.x, position.y, 10));
                if (touch.press.wasPressedThisFrame && Vector2.Distance(world, _ball.transform.position) < 1.4f)
                {
                    _dragging = true;
                    _shotStart = _ball.transform.position;
                }
                else if (_dragging && touch.press.isPressed)
                    _ball.transform.position = new Vector3(world.x, world.y, 0);
                else if (_dragging && touch.press.wasReleasedThisFrame)
                    FinishDrag(world);
                return;
            }
#endif
#if ENABLE_INPUT_SYSTEM
            var mouse = UnityEngine.InputSystem.Mouse.current;
            if (mouse != null)
            {
                Vector2 position = mouse.position.ReadValue();
                Vector3 world = _camera.ScreenToWorldPoint(new Vector3(position.x, position.y, 10));
                if (mouse.leftButton.wasPressedThisFrame && Vector2.Distance(world, _ball.transform.position) < 1.4f)
                {
                    _dragging = true;
                    _shotStart = _ball.transform.position;
                }
                else if (_dragging && mouse.leftButton.isPressed)
                    _ball.transform.position = new Vector3(world.x, world.y, 0);
                else if (_dragging && mouse.leftButton.wasReleasedThisFrame)
                    FinishDrag(world);
                if (mouse.leftButton.isPressed || mouse.leftButton.wasReleasedThisFrame) return;
            }
#endif
#if ENABLE_LEGACY_INPUT_MANAGER
            if (Input.touchCount > 0)
            {
                var touch = Input.GetTouch(0);
                Vector3 world = _camera.ScreenToWorldPoint(new Vector3(touch.position.x, touch.position.y, 10));
                if (touch.phase == TouchPhase.Began && Vector2.Distance(world, _ball.transform.position) < 1.4f)
                {
                    _dragging = true;
                    _shotStart = _ball.transform.position;
                }
                else if (_dragging && (touch.phase == TouchPhase.Moved || touch.phase == TouchPhase.Stationary))
                    _ball.transform.position = new Vector3(world.x, world.y, 0);
                else if (_dragging && (touch.phase == TouchPhase.Ended || touch.phase == TouchPhase.Canceled))
                    FinishDrag(world);
            }
            else
            if (Input.GetMouseButtonDown(0))
            {
                Vector3 world = _camera.ScreenToWorldPoint(new Vector3(Input.mousePosition.x, Input.mousePosition.y, 10));
                if (Vector2.Distance(world, _ball.transform.position) < 1.4f) { _dragging = true; _shotStart = _ball.transform.position; }
            }
            else if (_dragging && Input.GetMouseButton(0))
            {
                Vector3 world = _camera.ScreenToWorldPoint(new Vector3(Input.mousePosition.x, Input.mousePosition.y, 10));
                _ball.transform.position = new Vector3(world.x, world.y, 0);
            }
            else if (_dragging && Input.GetMouseButtonUp(0))
            {
                Vector3 world = _camera.ScreenToWorldPoint(new Vector3(Input.mousePosition.x, Input.mousePosition.y, 10));
                FinishDrag(world);
            }
#endif
        }

        void FinishDrag(Vector3 release)
        {
            _dragging = false;
            float upward = release.y - _shotStart.y;
            if (upward < 0.55f)
            {
                _ball.transform.position = _ballHome;
                _messageKey = "court.pull";
                return;
            }
            _shotStart = _ball.transform.position;
            float side = release.x < 0 ? -1f : 1f;
            _shotTarget = new Vector3(side * (HoopX - RingOffset.x), HoopY + RingOffset.y, 0);
            _shotTime = 0;
            _shooting = true;
            _messageKey = "court.throwing";
        }

        void OnGUI()
        {
            GUIStyle label = new GUIStyle(GUI.skin.label) { fontSize = Mathf.Max(18, Screen.height / 32), alignment = TextAnchor.MiddleCenter };
            label.normal.textColor = Color.white;
            GUI.Box(new Rect(Screen.width * 0.38f, 12, Screen.width * 0.24f, 100), "");
            GUI.Label(new Rect(Screen.width * 0.38f, 16, Screen.width * 0.24f, 42), Loc.Format("court.score", _court.Score), label);
            GUI.Label(new Rect(Screen.width * 0.2f, 62, Screen.width * 0.6f, 40), Loc.Get(_messageKey), label);
            if (GUI.Button(new Rect(16, 16, Mathf.Max(120, Screen.width * 0.12f), 56), Loc.Get("court.back"))) _onExit?.Invoke();
            if (GUI.Button(new Rect(Screen.width - Mathf.Max(136, Screen.width * 0.14f) - 16, 16, Mathf.Max(136, Screen.width * 0.14f), 56), Loc.Get("court.reset")))
                ResetCourt();
        }

        /// <summary>Modo de reinicio da cena (evidencia do PDF): bola e placar voltam ao comeco, sem sair da quadra.</summary>
        void ResetCourt()
        {
            UiSound.PlayClick();
            _dragging = false;
            _shooting = false;
            _falling = false;
            _ball.transform.position = _ballHome;
            _court.Reset();
            _messageKey = "court.hint";
            _secretMessageUntil = 0f;
        }
    }
}
