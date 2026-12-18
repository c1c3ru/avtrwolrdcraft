# Notes — T026/STATE_MACHINE/02001031

- Machine: `<AllocateHost>d__33` — Reconcile lifecycle PWC.Multiplayer.MPHost::<AllocateHost>d__33
- Owner: `PWC.Multiplayer.MPHost` (type_definition_index 4143, type_token 0x02001031)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPHost.cs` — 6037 bytes, blob `59275e78c352`, verified against main@c8abc18b; byte-identical to the prior owner.cs (sha256 `ba5e6330f0fd8f04bb8349d56b0105dd8ca606df9f2733a4e262a5405da933b9`).
- Machine struct: lines 43-56. Declaration: `private struct <AllocateHost>d__33 : IAsyncStateMachine`. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncTaskMethodBuilder <>t__builder; //Field offset: 0x8`
  - `public MPHost <>4__this; //Field offset: 0x20`
  - `private int <maxConnections>5__2; //Field offset: 0x28`
  - `private TaskAwaiter<Allocation> <>u__1; //Field offset: 0x30`
- Async link: `[AsyncStateMachine(typeof(<AllocateHost>d__33))]` at line 159; declaring method (line 160): `private Task AllocateHost() { }`.
- MoveNext: line 51 — `private override void MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).
- These are async state machines (`IAsyncStateMachine`, `[AsyncStateMachine]`), not iterator machines: there is no `IEnumerator`/`MoveNext() -> bool` contract here, and no `IteratorStateMachine` attribute.

## Prior work (batch-04, sub-batch 18)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Original review (review_sub-batch-18.json) REJECTED this child: the contract falsely claimed 'no metadata_targets' while its own census had 9 calls with metadata_targets. The fix-up eliminated the false denial everywhere (9/51 calls with metadata_targets, 42 without) and the re-review (rereview_sub-batch-18.json) gave the FINAL verdict accept-partial, pending on U5 (exception regions).
- Full prior package carried verbatim in `prior-batch-04/02001031/` (files listed in result.json `prior_work.files`, with bytes and SHA-256).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown — why U5

- U5 (verbatim from the prior result.json): Exception regions (blocking for the fault paths): which protected regions map to which of the 16 landing-pad stubs at 0x20c9694-0x20c96d0 (15 outside the census reachable set, 1 reachable by fallthrough after the sink BL at 0x20c9690), what the w1 discriminator at 0x20c96d8 means (handler/region index passed by the runtime), and whether every throw in the main body reaches the single handler at 0x20c96d4. The 15 instructions at 0x20c9698-0x20c96d0 are outside the census reachable set; exception_edges_recovered=false.
- Justification: U5 is the single unknown that blocks lifecycle certification here. The prior review names it explicitly as the pending justification ("pending justified" / "segue pending por U5"). The other unknowns (U1/U2 unidentified helpers, U3 scheduler semantics, U4 un-disassembled callee bodies) are real gaps but are not the certification blocker the reviewer pinned: they concern helper identities and runtime observation, while U5 is the semantic core of the fault path — without the exception-table data (in libil2cpp.so data, absent from the repo and from the census .bin) the protected-region -> landing-pad mapping cannot be established, so no claim can be made that every throw reaches a handler or that the fault path terminates correctly. Note: for these async machines the blocker is an exception-table unknown, not a jump-table / case-assignment unknown — no jump table gates the lifecycle here.
- What would resolve it: recovery of the exception tables / protected regions from global-metadata.dat + libil2cpp.so (both absent locally, hash-pinned to the user PC/Drive); or a decompiler run with a narrow range and no full-program timeout (per the prior U5/U1 `what_would_resolve_it`).

## Status in this package

- Claim status: **pending_candidate (U5)**. The child stays pending in the queue.
