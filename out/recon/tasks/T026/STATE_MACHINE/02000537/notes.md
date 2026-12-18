# Notes — T026/STATE_MACHINE/02000537

- Machine: `<Start>d__36` — Reconcile lifecycle StarsPass.StarsPassViewManager::<Start>d__36
- Owner: `StarsPass.StarsPassViewManager` (type_definition_index 1333, type_token 0x02000537)
- Queue: state `pending`, disposition `unresolved_scope_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/StarsPass/StarsPassViewManager.cs` — 7286 bytes, blob `3a21cac286f2`, verified against main@c8abc18b (byte-identical to the prior owner.cs, SHA-256 `639491fc2fd9...`).
- Machine class: lines 66-101. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public StarsPassViewManager <>4__this; //Field offset: 0x20`
- Iterator link: `[IteratorStateMachine(typeof(<Start>d__36))]` at line 234; declaring method (line 235): `private IEnumerator Start() { }`.
- MoveNext: line 87 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).

## Prior work (batch-03, sub-batch 13)

- Base: main HEAD d59ef7f3, queue rev 2210, 2026-12-12.
- Independent review (independent-review-sub-batch-13): verdict **accept-partial**, blocking unknown **U7**.
- The review (independent-review-sub-batch-13) passed all 31 mechanical checks (26/26 addresses, 4/4 calls, 4/4 taken edges strict, RET named separately, file_offset delta 0x4000 pinned by 2 own metadata_targets, all .cs citations resolve, 8 unknowns contiguous) and gave accept-partial. The WaitUntilStoreReady(0) linkage was verified against the disassembly (mov w0,wzr -> BL) and the callee pinned by the child's own census; the owner.cs signature (bool forceRefresh = false) confirms the meaning of the 0 argument.
- Full prior package carried verbatim in `prior-batch-03/02000537/` (_download.json, census.bin, census.json, claim.json, crosscheck.json, move-next.asm.txt, notes.md, owner.cs, owner_parsed.json, result.json).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown

- **U7** — There is NO jump-table / case-assignment unknown in this contract (its 8 unknowns U1..U8 contain no state->case dispatch table). The single lifecycle blocker is U7 (scheduler behavior): how the nested WaitUntilStoreReady enumerator is driven to completion, StopCoroutine/StopAllCoroutines/host-destruction handling, and whether MoveNext is ever called again after a callee throw. Lifecycle certification requires exactly this temporal/scheduler contract (acceptance: 'temporal boundaries explained'), and none of it was observed — only the Unity docs reference is recorded. U5 (nested enumerator lifecycle, separate child 02000539) is a dependency of this question, not a separate blocker; U8 (body extent, complete_body_proven=false) is a completeness caveat. U7 is what keeps the lifecycle uncertified.

## Status in this package

- Claim status: **pending_candidate (U7)**. The child stays pending in the queue.
