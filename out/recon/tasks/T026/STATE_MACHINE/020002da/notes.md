# Notes — T026/STATE_MACHINE/020002da

- Machine: `<WaitForInit>d__16` — Reconcile lifecycle PazuCore.EndSession.EndSessionCardsController::<WaitForInit>d__16
- Owner: `PazuCore.EndSession.EndSessionCardsController` (type_definition_index 728, type_token 0x020002da)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `ccad28e0`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/EndSession/EndSessionCardsController.cs` — 5086 bytes, blob `85116ec3db7c`, verified against main@ccad28e0.
- Machine class: lines 82-117. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public EndSessionCardsController <>4__this; //Field offset: 0x20`
- Iterator link: `[IteratorStateMachine(typeof(<WaitForInit>d__16))]` at line 193; declaring method (line 194): `private IEnumerator WaitForInit() { }`.
- MoveNext: line 103 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker, referenced by 461 tasks).

## Prior work (batch-04, sub-batch 16)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Independent re-review (independent-re-rereview-sub-batch-16): verdict **accept-partial**, blocking unknown **U12**.
- Full prior package carried verbatim in `prior-batch-04/020002da/` (result.json, claim.json, notes.md, _evidence.json, owner.cs, move-next.asm.txt, census.json/bin).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Status in this package

- Claim status: **pending_candidate** (blocking unknown U12). The child stays pending in the queue.
