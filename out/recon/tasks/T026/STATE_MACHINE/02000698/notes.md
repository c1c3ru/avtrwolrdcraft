# Notes — T026/STATE_MACHINE/02000698

- Machine: `<OnWeatherChangeCoroutine>d__13` — Reconcile lifecycle Game.World.LevelWeatherInteractionHandler::<OnWeatherChangeCoroutine>d__13
- Owner: `Game.World.LevelWeatherInteractionHandler` (type_definition_index 1686, type_token 0x02000698)
- Queue: state `pending`, disposition `required_additional_game_candidate`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/Game/World/LevelWeatherInteractionHandler.cs` — 2226 bytes, blob `90575fac2532`, verified against main@c8abc18b.
- Downloaded file is byte-identical to the prior `owner.cs` (sha256 `fd5eb3c9ce1e798d95813bb8edf8d703dd7ebdb131fdec1c5913b536062b4b68`); no divergence.
- Machine class: lines 6-42. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public WeatherType weatherType; //Field offset: 0x20`
  - `public LevelWeatherInteractionHandler <>4__this; //Field offset: 0x28`
- Iterator link: `[IteratorStateMachine(typeof(<OnWeatherChangeCoroutine>d__13))]` at line 71; declaring method (line 72): `private IEnumerator OnWeatherChangeCoroutine(WeatherType weatherType) { }`.
- MoveNext: line 28 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).

## Prior work (batch-02, sub-batch 10)

- Base: main HEAD 08a0ac61, queue rev 2087, 2026-12-11.
- Independent review (independent-rereview-sub-batch-10, batch-02/review/rereview_sub-batch-10.json): verdict **accept-partial**, blocking unknown **U1**.
- Full prior package carried verbatim in `prior-batch-02/02000698/` (11 unknowns, result.json, claim.json, notes.md, _evidence.json, owner.cs, move-next.asm.txt, census.json/bin).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown

**U1** — U1: the semantic core of this machine — which WeatherType value fires which UnityEvent, and which state-1 cases re-yield vs terminate — depends on 18 jump-table bytes in libil2cpp.so data (state-0 table at 0xb5596e, state-1 table at 0xb55965, 9 bytes each) that are not in the repo and not in the census .bin. The first review (review_sub-batch-10.json) was reject; the re-review (rereview_sub-batch-10.json) corrected the jump-table addresses and the B4/B5 termination reading and confirmed accept-partial with U1 still blocking.

## Status in this package

- Claim status: **pending_candidate (U1)**. The child stays pending in the queue.
