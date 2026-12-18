# Notes — T026/STATE_MACHINE/02001033

- Machine: `<InitInternal>d__32` — Reconcile lifecycle PWC.Multiplayer.MPHost::<InitInternal>d__32
- Owner: `PWC.Multiplayer.MPHost` (type_definition_index 4145, type_token 0x02001033)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPHost.cs` — 6037 bytes, blob `59275e78c352`, verified against main@c8abc18b; byte-identical to the prior owner.cs (sha256 `ba5e6330f0fd8f04bb8349d56b0105dd8ca606df9f2733a4e262a5405da933b9`).
- Machine struct: lines 74-87. Declaration: `private struct <InitInternal>d__32 : IAsyncStateMachine`. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncTaskMethodBuilder <>t__builder; //Field offset: 0x8`
  - `public MPHost <>4__this; //Field offset: 0x20`
  - `private TaskAwaiter <>u__1; //Field offset: 0x28`
  - `private TaskAwaiter<String> <>u__2; //Field offset: 0x30`
- Async link: `[AsyncStateMachine(typeof(<InitInternal>d__32))]` at line 188; declaring method (line 189): `protected virtual Task InitInternal() { }`.
- MoveNext: line 82 — `private override void MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).
- These are async state machines (`IAsyncStateMachine`, `[AsyncStateMachine]`), not iterator machines: there is no `IEnumerator`/`MoveNext() -> bool` contract here, and no `IteratorStateMachine` attribute.

## Prior work (batch-04, sub-batch 18)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Original review (review_sub-batch-18.json) already accept-partial with blocking U1; the re-review (rereview_sub-batch-18.json) confirmed accept-partial after the branch-table count was corrected and re-measured from zero (23 entries `b 0x20ca100`, only the first reachable, 22 extras).
- Full prior package carried verbatim in `prior-batch-04/02001033/` (files listed in result.json `prior_work.files`, with bytes and SHA-256).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown — why U1

- U1 (verbatim from the prior result.json): Exception landing-pad entry and null-sink semantics (blocking for full certification). How the runtime reaches the landing pad at 0x20ca100 is unproven (only the first of 23 identical branch-table entries is census-reachable); which exception type the w1==1 filter and the 0x1b88dac type check select is unknown; and whether the null-failure sink helper 0x1b88980 (8 cbz sites) throws, returns, or never returns is unknown.
- Justification: U1 is the single unknown that blocks lifecycle certification here. The prior review names it explicitly as the pending justification ("pending justified" / "segue pending por U1"). The other unknowns (U2 unidentified helpers, U3 scheduler semantics, U4 un-disassembled callee bodies) are real gaps but are not the certification blocker the reviewer pinned: they concern helper identities and runtime observation, while U1 is the semantic core of the fault path — without the exception-table data (in libil2cpp.so data, absent from the repo and from the census .bin) the protected-region -> landing-pad mapping cannot be established, so no claim can be made that every throw reaches a handler or that the fault path terminates correctly. Note: for these async machines the blocker is an exception-table unknown, not a jump-table / case-assignment unknown — no jump table gates the lifecycle here.
- What would resolve it: recovery of the exception tables / protected regions from global-metadata.dat + libil2cpp.so (both absent locally, hash-pinned to the user PC/Drive); or a decompiler run with a narrow range and no full-program timeout (per the prior U5/U1 `what_would_resolve_it`).

## Status in this package

- Claim status: **pending_candidate (U1)**. The child stays pending in the queue.
