# Notes — T026/STATE_MACHINE/02000539

- Machine: `<WaitUntilStoreReady>d__0` — Reconcile lifecycle StarsPass.StarsPassStoreReady::<WaitUntilStoreReady>d__0
- Owner: `StarsPass.StarsPassStoreReady` (type_definition_index 1335, type_token 0x02000539)
- Queue: state `pending`, disposition `unresolved_scope_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/StarsPass/StarsPassStoreReady.cs` — 1244 bytes, blob `73bd1471e7476e0b4c284df4c2d5799b555405b1`, verified against main@c8abc18b. Byte-identical to the prior owner.cs (sha256 `f70e76d7f6d4db3556fe7ec2b2337d36dceb3bc3708b45f0ac4f9c0280b03ae1`).
- Machine class: lines 6-41. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public bool forceRefresh; //Field offset: 0x20`
- Iterator link: `[IteratorStateMachine(typeof(<WaitUntilStoreReady>d__0))]` at line 44; declaring method (line 45): `public static IEnumerator WaitUntilStoreReady(bool forceRefresh = false) { }`.
- MoveNext: line 27 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).

## Prior work (batch-03, sub-batch 13)

- Base: main HEAD d59ef7f3, queue rev 2210, 2026-12-12.
- Independent review (independent-review-sub-batch-13, review_sub-batch-13.json): verdict **accept-partial**, blocking unknown **U6**.
- Full prior package carried verbatim in `prior-batch-03/02000539/` (result.json, claim.json, notes.md, owner.cs, move-next.asm.txt, census.json/bin, crosscheck.json, owner_parsed.json, _download.json).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown — why U6

- This child has NO jump-table unknown: its MoveNext dispatch is cmp/b.eq based (state 2 -> block C re-check, state 1 -> block A, state 0 -> editor gate / block B), not a jump table, so no jump-table entry can be the blocker.
- U6 is the case-assignment analog here: "Byte flag at [StoreManager instance,#0x40] — identity and meaning (gates both InvalidateCurrentData and GetStoreData)". The readiness loop's core question — when the wait ends — runs through blocks B and C, and the flag at offset 0x40 decides whether the invalidate and data-fetch steps execute at all. Until its identity/meaning is pinned, which case body runs on each iteration (and hence the loop's exit condition) cannot be certified. U1 (null-failure sink), U5 (singleton static-field identity) and U10 (scheduler behavior) are real gaps but secondary: U6 sits directly on the loop's decision path.
- U6 is recorded as the single blocking_unknown for this child; the other 10 unknowns (U1-U5, U7-U11) remain open in the carried prior contract.

## Status in this package

- Claim status: **pending_candidate** (blocking unknown U6). The child stays pending in the queue.
