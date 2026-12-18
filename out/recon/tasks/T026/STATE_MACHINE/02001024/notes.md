# Notes — T026/STATE_MACHINE/02001024

- Machine: `<InitInternal>d__16` — Reconcile lifecycle PWC.Multiplayer.MPClient::<InitInternal>d__16
- Owner: `PWC.Multiplayer.MPClient` (type_definition_index 4130, type_token 0x02001024)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPClient.cs` — 3372 bytes, blob `92175a3e393b`, verified against main@c8abc18b; byte-identical to the prior owner.cs (sha256 `1ee689d416a1ba33accb573a1bb75f4c75bb77a6d6f2f4cb59d9cdac354ba97d`).
- Machine struct: lines 6-18. Declaration: `private struct <InitInternal>d__16 : IAsyncStateMachine`. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncTaskMethodBuilder <>t__builder; //Field offset: 0x8`
  - `public MPClient <>4__this; //Field offset: 0x20`
  - `private TaskAwaiter <>u__1; //Field offset: 0x28`
- Async link: `[AsyncStateMachine(typeof(<InitInternal>d__16))]` at line 98; declaring method (line 99): `protected virtual Task InitInternal() { }`.
- MoveNext: line 13 — `private override void MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).
- These are async state machines (`IAsyncStateMachine`, `[AsyncStateMachine]`), not iterator machines: there is no `IEnumerator`/`MoveNext() -> bool` contract here, and no `IteratorStateMachine` attribute.

## Prior work (batch-04, sub-batch 18)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Original review (review_sub-batch-18.json): accept-partial; the fault path depends on exception-table data not in the repo and not in the census .bin.
- Full prior package carried verbatim in `prior-batch-04/02001024/` (files listed in result.json `prior_work.files`, with bytes and SHA-256).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown — why U5

- U5 (verbatim from the prior result.json): Exception regions (blocking for the fault path): which protected regions map to which of the 9 landing-pad stubs at 0x20c4c6c-0x20c4c8c, and whether every throw in the main body reaches the fault handler at 0x20c4c90 (SetException) or escapes. The 8 stubs at 0x20c4c70-0x20c4c8c are outside the census reachable set; exception_edges_recovered=false.
- Justification: U5 is the single unknown that blocks lifecycle certification here. The prior review names it explicitly as the pending justification ("pending justified" / "segue pending por U5"). The other unknowns (U1/U2 unidentified helpers, U3 scheduler semantics, U4 un-disassembled callee bodies) are real gaps but are not the certification blocker the reviewer pinned: they concern helper identities and runtime observation, while U5 is the semantic core of the fault path — without the exception-table data (in libil2cpp.so data, absent from the repo and from the census .bin) the protected-region -> landing-pad mapping cannot be established, so no claim can be made that every throw reaches a handler or that the fault path terminates correctly. Note: for these async machines the blocker is an exception-table unknown, not a jump-table / case-assignment unknown — no jump table gates the lifecycle here.
- What would resolve it: recovery of the exception tables / protected regions from global-metadata.dat + libil2cpp.so (both absent locally, hash-pinned to the user PC/Drive); or a decompiler run with a narrow range and no full-program timeout (per the prior U5/U1 `what_would_resolve_it`).

## Status in this package

- Claim status: **pending_candidate (U5)**. The child stays pending in the queue.
