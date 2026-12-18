# Notes — T026/STATE_MACHINE/02001022

- Machine: `<HandleChangeSceneRequest>d__8` — Reconcile lifecycle PWC.Multiplayer.MPChangeSceneRequestsHandler::<HandleChangeSceneRequest>d__8
- Owner: `PWC.Multiplayer.MPChangeSceneRequestsHandler` (type_definition_index 4128, type_token 0x02001022)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPChangeSceneRequestsHandler.cs` — 2686 bytes, blob `95ca4c721648`, verified against main@c8abc18b.
- Downloaded file is byte-identical to the prior `owner.cs` (sha256 `74bee0fcbd473a8f1195e23dfddd1f5d4fe52e472b29389ee8db86288c6ccdb7`); no divergence.
- Machine class: lines 28-65. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public MPChangeSceneRequestsHandler <>4__this; //Field offset: 0x20`
  - `private MPChangeSceneCollectedData <data>5__2; //Field offset: 0x28`
  - `private float <innerTimer>5__3; //Field offset: 0x30`
- Iterator link: `[IteratorStateMachine(typeof(<HandleChangeSceneRequest>d__8))]` at line 79; declaring method (line 80): `private IEnumerator HandleChangeSceneRequest() { }`.
- MoveNext: line 51 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).

## Prior work (batch-04, sub-batch 18)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Independent review (independent-review-sub-batch-18, batch-04/review/review_sub-batch-18.json): verdict **accept-partial**, blocking unknown **U1**.
- Full prior package carried verbatim in `prior-batch-04/02001022/` (11 unknowns, result.json, claim.json, notes.md, _evidence.json, owner.cs, move-next.asm.txt, census.json/bin).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown

**U1** — U1: the semantic core of this machine — which of states 0-4 maps to which observed case block (0x20c3774, 0x20c37b4, 0x20c37dc, 0x20c3840, 0x20c3880), what the later states do on resume, and whether the machine ever terminates after yield 4 — depends on 5 jump-table bytes in libil2cpp.so data (0xb55ad2) that are not in the repo and not in the census .bin.

## Status in this package

- Claim status: **pending_candidate (U1)**. The child stays pending in the queue.
