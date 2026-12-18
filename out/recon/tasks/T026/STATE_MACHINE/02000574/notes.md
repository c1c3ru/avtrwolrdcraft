# Notes — T026/STATE_MACHINE/02000574

- Machine: `<LevelUpCoroutine>d__31` — Reconcile lifecycle BWYW.BWYWSkillLevelProgressBarManager::<LevelUpCoroutine>d__31
- Owner: `BWYW.BWYWSkillLevelProgressBarManager` (type_definition_index 1394, type_token 0x02000574)
- Queue: state `pending`, disposition `unresolved_scope_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/BWYW/BWYWSkillLevelProgressBarManager.cs` — 3904 bytes, blob `70512c0e817c0e9b203a3c4cc8b55cd45d150354`, verified against main@c8abc18b. Byte-identical to the prior owner.cs (sha256 `4eb80934c582e41b89bb6d5cab23f6c521192cfb1e1d6daac8c9f89ff3e4303e`).
- Machine class: lines 20-57. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public BWYWSkillLevelProgressBarManager <>4__this; //Field offset: 0x20`
  - `public Action OnComplete; //Field offset: 0x28`
  - `private Vector2 <position>5__2; //Field offset: 0x30`
- Iterator link: `[IteratorStateMachine(typeof(<LevelUpCoroutine>d__31))]` at line 109; declaring method (line 110): `public IEnumerator LevelUpCoroutine(Action OnComplete) { }`.
- MoveNext: line 43 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).

## Prior work (batch-03, sub-batch 13)

- Base: main HEAD d59ef7f3, queue rev 2210, 2026-12-12.
- First independent review (independent-review-sub-batch-13, review_sub-batch-13.json): verdict **accept-partial**.
- Re-review (independent-rereview-sub-batch-13, rereview_sub-batch-13.json): path/tool-string fix-up verified (claim.json deliverables resolve, evidence SHAs recompute); final verdict **accept-partial**, blocking unknown **U8**.
- Full prior package carried verbatim in `prior-batch-03/02000574/` (result.json, claim.json, notes.md, owner.cs, move-next.asm.txt, census.json/bin, crosscheck.json, owner_parsed.json, _download.json, jumptable.json, 02000574_profile.json).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown — why U8

- The jump table itself is NOT the blocker here: it is resolved in the prior contract and re-verified by the reviewer — table at vaddr 0xb55916, 7 halfwords [0,80,114,149,182,261,316], entries state 0->0x1d5eef0, 1->0x1d5f030, 2->0x1d5f0b8, 3->0x1d5f144, 4->0x1d5f1c8, 5->0x1d5f304, 6->0x1d5f3e0 (jumptable.json in the carried dir). State-to-entry assignment is therefore established.
- What blocks certification is what the assigned case bodies DO: U8 — "Unidentified callee identities and semantics (14 targets: 0x3cd4584, 0x3cd4ce8, 0x1c6e39c, 0x1d91ccc, 0x1c77f90, 0x1c787a0, 0x1d91d60, 0x1d5ebf0, 0x1d5e9cc, 0x2128d80, 0x3ccad98, 0x3ccb2d4, 0x3ccacdc, 0x1d5f424)". Every case body (states 0-6) calls into this unidentified set, so no case body's effect is established even though its entry address is known. U9 (OnComplete delegate layout at the final state-6 invoke) and U6/U7 (WaitForSeconds..ctor / get_transform / get_gameObject identifications resting only on sibling-contract address matches) are real gaps, but U8 is the one that spans all seven case bodies and therefore blocks the lifecycle as a whole.
- U8 is recorded as the single blocking_unknown for this child; the other 14 unknowns (U1-U7, U9-U15) remain open in the carried prior contract.

## Status in this package

- Claim status: **pending_candidate** (blocking unknown U8). The child stays pending in the queue.
