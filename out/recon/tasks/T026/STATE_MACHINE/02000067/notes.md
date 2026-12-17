# Notes — T026/STATE_MACHINE/02000067

- Machine: `<timeoutCheck>d__2` — Reconcile lifecycle LeanTester::<timeoutCheck>d__2
- Owner: `LeanTester` (type_definition_index 101, type_token 0x02000067)
- Queue: state `pending`, disposition `unresolved_scope_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `ccad28e0`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/LeanTester.cs` — 1350 bytes, blob `24c24dc6ad9a`, verified against main@ccad28e0.
- Machine class: lines 6-42. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public LeanTester <>4__this; //Field offset: 0x20`
  - `private float <pauseEndTime>5__2; //Field offset: 0x28`
- Iterator link: `[IteratorStateMachine(typeof(<timeoutCheck>d__2))]` at line 50; declaring method (line 51): `private IEnumerator timeoutCheck() { }`.
- MoveNext: line 28 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker, referenced by 461 tasks).

## Status in this package

- Claim status: **evidence_anchored_pending**. The child stays pending in the queue.
