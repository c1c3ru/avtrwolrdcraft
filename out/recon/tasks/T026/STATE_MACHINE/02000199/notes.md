# Notes — T026/STATE_MACHINE/02000199

- Machine: `<Init>d__19` — Reconcile lifecycle PazuCore.FullGamePackButton::<Init>d__19
- Owner: `PazuCore.FullGamePackButton` (type_definition_index 407, type_token 0x02000199)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `ccad28e0`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/FullGamePackButton.cs` — 3146 bytes, blob `96c200914734`, verified against main@ccad28e0.
- Machine class: lines 20-56. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public FullGamePackButton <>4__this; //Field offset: 0x20`
  - `private bool <isSubscriptionMode>5__2; //Field offset: 0x28`
- Iterator link: `[IteratorStateMachine(typeof(<Init>d__19))]` at line 103; declaring method (line 104): `private IEnumerator Init() { }`.
- MoveNext: line 42 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker, referenced by 461 tasks).

## Prior work (batch-04, sub-batch 14)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Independent review (independent-review-sub-batch-14): verdict **accept-partial**, blocking unknown **U13**.
- Full prior package carried verbatim in `prior-batch-04/02000199/` (result.json, claim.json, notes.md, _evidence.json, owner.cs, move-next.asm.txt, census.json/bin).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Status in this package

- Claim status: **pending_candidate** (blocking unknown U13). The child stays pending in the queue.
