# Notes — T026/STATE_MACHINE/02000579

- Machine: `<Init>d__20` — Reconcile lifecycle BWYW.PWCSkillManager::<Init>d__20
- Owner: `BWYW.PWCSkillManager` (type_definition_index 1399, type_token 0x02000579)
- Queue: state `pending`, disposition `unresolved_scope_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/BWYW/PWCSkillManager.cs` — 3732 bytes, blob `372c35e3fcf5`, verified against main@c8abc18b.
- Downloaded file is byte-identical to the prior `owner.cs` (sha256 `d91a30afcbcd0eeeb955debd89287e3086d799cf0dc9af54aaad3d1279fa9013`); no divergence.
- Machine class: lines 20-55. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public PWCSkillManager <>4__this; //Field offset: 0x20`
- Iterator link: `[IteratorStateMachine(typeof(<Init>d__20))]` at line 107; declaring method (line 108): `private IEnumerator Init() { }`.
- MoveNext: line 41 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).

## Prior work (batch-03, sub-batch 13)

- Base: main HEAD d59ef7f3, queue rev 2210, 2026-12-12.
- Independent review (independent-rereview-sub-batch-13, batch-03/review/rereview_sub-batch-13.json): verdict **accept-partial**, no single blocking unknown named.
- Full prior package carried verbatim in `prior-batch-03/02000579/` (12 unknowns, result.json, claim.json, notes.md, _evidence.json, owner.cs, move-next.asm.txt, census.json/bin).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown

**None — no single jump-table / case-assignment blocking unknown.** No single jump-table / case-assignment blocking unknown exists for this child and none was named by the review: the machine has no jump table and no indirect branch (prior notes.md: 'Sem jump table, sem branch indireto'), and the review (rereview_sub-batch-13.json) names no blocking unknown. The pending reasons are a set, not one unknown: Dispose/get_Current/Reset unmeasured (U7), unmeasured callee bodies (U5), GetCurrentActiveChapterNameFromSkillType return type unpinned (U6), SkillType values 0/1/2 and constant 1 unpinned (U12), null-failure sink semantics (U1), and uncertified T024/T025 dependencies (U9). No unknown was forced into the blocking slot.

## Status in this package

- Claim status: **pending_candidate**. The child stays pending in the queue.
