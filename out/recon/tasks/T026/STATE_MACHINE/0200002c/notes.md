# Notes — T026/STATE_MACHINE/0200002c

- Machine: `<ThrowFrisbee>d__12` — Reconcile lifecycle LevelCAFrisbeeItemHandler::<ThrowFrisbee>d__12
- Owner: `LevelCAFrisbeeItemHandler` (type_definition_index 42, type_token 0x0200002c)
- Queue: state `pending`, disposition `unresolved_scope_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `ccad28e0`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/LevelCAFrisbeeItemHandler.cs` — 2909 bytes, blob `d54ededb7ae7`, verified against main@ccad28e0.
- Machine class: lines 24-60. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public LevelCAFrisbeeItemHandler <>4__this; //Field offset: 0x20`
  - `private <>c__DisplayClass12_0 <>8__1; //Field offset: 0x28`
- Iterator link: `[IteratorStateMachine(typeof(<ThrowFrisbee>d__12))]` at line 92; declaring method (line 93): `protected IEnumerator ThrowFrisbee() { }`.
- MoveNext: line 46 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker, referenced by 461 tasks).

## Status in this package

- Claim status: **evidence_anchored_pending**. The child stays pending in the queue.
