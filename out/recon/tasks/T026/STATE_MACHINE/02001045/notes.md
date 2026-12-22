# Notes — T026/STATE_MACHINE/02001045

- Machine: `<JoinLobby>d__12` — Reconcile lifecycle PWC.Multiplayer.MPLobby::<JoinLobby>d__12
- Owner: `PWC.Multiplayer.MPLobby` (type_definition_index 4163, type_token 0x02001045)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `357deda8` (merge PR #293, 2026-12-21 23:31 -03), queue rev 2405, shard T026 rev 2339 (SHA `5b01cfee3a2faea81ed6e90376f81996a8ddbd1b551696a6f60cfd5032c81a93`, contagens 353/0/97/0/0/450). The shard was NOT touched by the revs 2396–2405 drift (hash-review-187 reopened 4 done children of T023/T024; done 747→743).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPLobby.cs` — 5189 bytes, blob `5bcad166b4b7`, verified against main@357deda8 (blob SHA via API + SHA-256 of the downloaded content); byte-identical to the prior owner.cs (sha256 `20ab9eb84b4c4e0fcf7b107b15c545ba9f2cebc86e1e9be3aa56ea8dacdf739b`).
- Machine struct: lines 113-126. Declaration: `private struct <JoinLobby>d__12 : IAsyncStateMachine`.
- Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncVoidMethodBuilder <>t__builder; //Field offset: 0x8`
  - `public Lobby lobby; //Field offset: 0x28`
  - `public MPLobby <>4__this; //Field offset: 0x30`
  - `private TaskAwaiter<Lobby> <>u__1; //Field offset: 0x38`
- Async link: `[AsyncStateMachine(typeof(<JoinLobby>d__12))]` at line 167; declaring method (line 168): `public void JoinLobby(Lobby lobby) { }`.
- MoveNext: line 121 — `private override void MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).
- These are async state machines (`IAsyncStateMachine`, `[AsyncStateMachine]`), not iterator machines: there is no `IEnumerator`/`MoveNext() -> bool` contract here, and no `IteratorStateMachine` attribute.

## Prior work (batch-04, sub-batch 19)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Independent review (`batch-04/review/review_sub-batch-19.json`, 901 mechanical checks, 901 PASS, 0 FAIL): verdict **accept-partial**, blocking unknown **U1**.
- Reviewer divergence D4 (group A): evidence_provenance omits the inputs/t026_flow_census.json entry, and flow_census_crosscheck.calls_confirmed drops the target to null for the metadata-identified calls while result.json calls[] carries the verbatim metadata dicts — representation only; the deliverable calls[] are correct. The reviewer also verified the _currentLobby store (`str x1,[x20,#0x20]!` at 0x20d1be8, MPLobby+0x20, owner.cs:130) and 4 measured bounds checks (4x `b.ls` to sink blocks + 5x `bl 0x1b88988`).
- Full prior package carried verbatim in `prior-batch-04/02001045/` (files listed in result.json `prior_work.files`, with bytes and SHA-256).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.
- Note on the queue record: the live T026 fragment (rev 2339) lists this child with `attempts: []`, but the batch-04 sub-batch-19 contract above exists and was independently reviewed — the same situation as the 20 children of batch 26, whose prior contracts were also carried verbatim. No attempt was fabricated or hidden.

## Blocking unknowns

- **U1** — Exception landing-pad entry and failure-sink semantics: how the runtime reaches the landing pad at 0x20d1de0 is unproven (only the first of 21 identical `b 0x20d1de0` branch-table entries, 0x20d1d8c..0x20d1ddc, is census-reachable); which exception type the w1==1 filter and the 0x1b88dac type check select is unknown; and whether the null-failure sink helper 0x1b88980 (9 cbz sites) and the bounds-failure sink helper 0x1b88988 (5 bounds checks) throw, return, or never return is unknown.
- **U3 (scheduler, co-equal blocker under the batch-26 scheduler-as-blocker rule)** — Async void scheduler semantics: no measured await timing, continuation context (SynchronizationContext / Unity main thread vs thread pool), caller of JoinLobby, join wait duration, or host-destruction behavior with the machine suspended at A0. Async void has no Task to observe: completion and failure are delivered only through the builder (SetResult/SetException) and, for unhandled exceptions, through the synchronization context. The start function alone does NOT certify the async lifecycle: continuation timing/context, the caller, completion observation and host-destruction behavior all live outside the disassembly recut, so unblocking this child depends on the scheduler as well as on U1. Per the batch-26 decision applied to batch 27, the scheduler is registered here as a blocker in `blocking_unknowns[]`, not as a detail.

## Status in this package

- Claim status: **pending_candidate (U1, U3)**. The child stays pending in the queue.
