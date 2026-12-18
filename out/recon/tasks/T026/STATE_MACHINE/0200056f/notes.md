# Notes — T026/STATE_MACHINE/0200056f

- Machine: `<Init>d__67` — Reconcile lifecycle BWYW.BWYWMenuManager::<Init>d__67
- Owner: `BWYW.BWYWMenuManager` (type_definition_index 1389, type_token 0x0200056f)
- Queue: state `pending`, disposition `unresolved_scope_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/BWYW/BWYWMenuManager.cs` — 9422 bytes, blob `4ef5666b74a89b5a01761dfaa464d55c0d117841`, verified against main@c8abc18b. Byte-identical to the prior owner.cs (sha256 `2eff9e0b2ad4147bb5c4ac721edb19b4529ac7dbfb4e913170d85faf03a8c9ea`).
- Machine class: lines 58-93. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public BWYWMenuManager <>4__this; //Field offset: 0x20`
- Iterator link: `[IteratorStateMachine(typeof(<Init>d__67))]` at line 237; declaring method (line 238): `private IEnumerator Init() { }`.
- MoveNext: line 79 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).

## Prior work (batch-03, sub-batch 13)

- Base: main HEAD d59ef7f3, queue rev 2210, 2026-12-12.
- First independent review (independent-review-sub-batch-13, review_sub-batch-13.json): verdict **accept-partial**.
- Re-review (independent-rereview-sub-batch-13, rereview_sub-batch-13.json): path/tool-string fix-up verified (claim.json deliverables resolve, evidence SHAs recompute); final verdict **accept-partial**, blocking unknown **U5**.
- Full prior package carried verbatim in `prior-batch-03/0200056f/` (result.json, claim.json, notes.md, owner.cs, move-next.asm.txt, census.json/bin, crosscheck.json, owner_parsed.json, _download.json, jumptable.json, 0200056f_profile.json).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown — why U5

- The jump table itself is NOT the blocker here: it is resolved in the prior contract and re-verified by the reviewer — table at vaddr 0xb55912, bytes [17,0,0,57], entries state 0->0x1d5e090 (body B), 1->0x1d5e04c (body A), 2->0x1d5e04c (body A), 3->0x1d5e130 (body C), each landing on `mov w8,#-1` (jumptable.json in the carried dir). State-to-entry assignment is therefore established.
- What blocks certification is what happens INSIDE the assigned case bodies: U5 — "Predicate 0x1cdcc60 (x0=null) — identity and semantics; gates yield-state-2 vs the shared continuation at 0x1d5e138". Body A serves states 1 AND 2 (half the dispatch table); whether it yields null with next state 2 or falls into the shared continuation (body C) depends entirely on this unidentified predicate. Until U5 is resolved, the case assignment for states 1 and 2 is undecidable even though the jump-table entries are known. U7 (predicate 0x1c9a210, gating body C's self-loop yield vs the long body) is the second such gate and is noted here, but U5 is first in the case flow and covers two of the four states.
- U5 is recorded as the single blocking_unknown for this child; the other 13 unknowns (U1-U4, U6-U14) remain open in the carried prior contract.

## Status in this package

- Claim status: **pending_candidate** (blocking unknown U5). The child stays pending in the queue.
