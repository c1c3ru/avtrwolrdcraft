# Notes — T026/STATE_MACHINE/02000396

- Machine: `<Timer>d__52` — Reconcile lifecycle PazuCore.AF.TimeLimit.TimeLimitDataManager::<Timer>d__52
- Owner: `PazuCore.AF.TimeLimit.TimeLimitDataManager` (type_definition_index 916, type_token 0x02000396)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `ccad28e0`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/AF/TimeLimit/TimeLimitDataManager.cs` — 12114 bytes, blob `f35aa80efcf3`, verified against main@ccad28e0.
- Machine class: lines 224-260. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public TimeLimitDataManager <>4__this; //Field offset: 0x20`
  - `private float <timerLimitCheckCounter>5__2; //Field offset: 0x28`
- Iterator link: `[IteratorStateMachine(typeof(<Timer>d__52))]` at line 437; declaring method (line 438): `private IEnumerator Timer() { }`.
- MoveNext: line 246 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker, referenced by 461 tasks).

## Prior work (batch-04, sub-batch 17)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Independent review (independent-review-sub-batch-17): verdict **accept-partial**, blocking unknown **U1**.
- Full prior package carried verbatim in `prior-batch-04/02000396/` (result.json, claim.json, notes.md, _evidence.json, owner.cs, move-next.asm.txt, census.json/bin).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Status in this package

- Claim status: **pending_candidate** (blocking unknown U1). The child stays pending in the queue.
