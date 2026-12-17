# Notes — T026/STATE_MACHINE/0200009b

- Machine: `<TweenRestart>d__147` — Reconcile lifecycle iTween::<TweenRestart>d__147
- Owner: `iTween` (type_definition_index 153, type_token 0x0200009b)
- Queue: state `pending`, disposition `unresolved_scope_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `ccad28e0`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/iTween.cs` — 22606 bytes, blob `f04710e4c5a6`, verified against main@ccad28e0.
- Machine class: lines 82-117. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public iTween <>4__this; //Field offset: 0x20`
- Iterator link: `[IteratorStateMachine(typeof(<TweenRestart>d__147))]` at line 745; declaring method (line 746): `private IEnumerator TweenRestart() { }`.
- MoveNext: line 103 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker, referenced by 461 tasks).

## Status in this package

- Claim status: **evidence_anchored_pending**. The child stays pending in the queue.
