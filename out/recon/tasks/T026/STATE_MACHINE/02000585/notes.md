# Notes — T026/STATE_MACHINE/02000585

- Machine: `<AnimateCoroutine>d__8` — Reconcile lifecycle BWYW.BWYWSkillLevel::<AnimateCoroutine>d__8
- Owner: `BWYW.BWYWSkillLevel` (type_definition_index 1411, type_token 0x02000585)
- Queue: state `pending`, disposition `unresolved_scope_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/BWYW/BWYWSkillLevel.cs` — 2344 bytes, blob `f8add951f8fd`, verified against main@c8abc18b.
- Downloaded file is byte-identical to the prior `owner.cs` (sha256 `d00597de6371dd50084a8ebff307e483d28527e9d11754907579733d7bd93ead`); no divergence.
- Machine class: lines 6-46. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public BWYWSkillLevel <>4__this; //Field offset: 0x20`
  - `public bool isIncrement; //Field offset: 0x28`
  - `public Action onLevelIncremented; //Field offset: 0x30`
  - `private int <levelText>5__2; //Field offset: 0x38`
  - `private Vector3 <startScale>5__3; //Field offset: 0x3C`
  - `private float <startZRotation>5__4; //Field offset: 0x48`
- Iterator link: `[IteratorStateMachine(typeof(<AnimateCoroutine>d__8))]` at line 69; declaring method (line 70): `private IEnumerator AnimateCoroutine(bool isIncrement, Action onLevelIncremented) { }`.
- MoveNext: line 32 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).

## Prior work (batch-03, sub-batch 13)

- Base: main HEAD d59ef7f3, queue rev 2210, 2026-12-12.
- Independent review (independent-review-sub-batch-13, batch-03/review/review_sub-batch-13.json): verdict **accept-partial**, no single blocking unknown named.
- Full prior package carried verbatim in `prior-batch-03/02000585/` (13 unknowns, result.json, claim.json, notes.md, _evidence.json, owner.cs, move-next.asm.txt, census.json/bin).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown

**None — no single jump-table / case-assignment blocking unknown.** No single jump-table / case-assignment blocking unknown exists for this child and none was named by the review: the dispatch is cmp w8,#1 / b.eq / cbnz with no jump table and no indirect branch (review_sub-batch-13.json, targeted check), and the prior notes record 'sem corpos sem atribuição' — no unassigned case bodies and no jumptable.json because there is no table to resolve. The pending reasons are a set of 13 unknowns (U1-U13). No unknown was forced into the blocking slot.

## Status in this package

- Claim status: **pending_candidate**. The child stays pending in the queue.
