# Notes — T026/STATE_MACHINE/02001060

- Machine: `<SignUserWithCustomTokenWithAutoRefresh>d__31` — Reconcile lifecycle PWC.Multiplayer.MPRelayConnectionBase::<SignUserWithCustomTokenWithAutoRefresh>d__31
- Owner: `PWC.Multiplayer.MPRelayConnectionBase` (type_definition_index 4190, type_token 0x02001060)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `357deda8` (merge PR #293, 2026-12-21 23:31 -03), queue rev 2405, shard T026 rev 2339 (SHA `5b01cfee3a2faea81ed6e90376f81996a8ddbd1b551696a6f60cfd5032c81a93`, contagens 353/0/97/0/0/450). The shard was NOT touched by the revs 2396–2405 drift (hash-review-187 reopened 4 done children of T023/T024; done 747→743).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPRelayConnectionBase.cs` — 7648 bytes, blob `23cadb2450a4`, verified against main@357deda8 (blob SHA via API + SHA-256 of the downloaded content); byte-identical to the prior owner.cs (sha256 `7f4f2889580aacdfe51fef1d452c011f8567dde2b39c154f1132494c95a26707`).
- Machine struct: lines 131-144. Declaration: `private struct <SignUserWithCustomTokenWithAutoRefresh>d__31 : IAsyncStateMachine`.
- DIVERGÊNCIA (medida, não herdada): as notas prévias (batch-04/sub-batch-19/02001060/notes.md) declaram a struct nas linhas 131-143; a re-medição mecânica por contagem de chaves no arquivo byte-idêntico (owner.cs SHA-256 7f4f2889...) dá linhas 131-144 — a chave de fechamento está na linha 144 e a linha 143 está em branco. Este pacote registra 131-144.
- Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncTaskMethodBuilder <>t__builder; //Field offset: 0x8`
  - `public MPRelayConnectionBase <>4__this; //Field offset: 0x20`
  - `private TaskAwaiter <>u__1; //Field offset: 0x28`
  - `private TaskAwaiter<CustomIDSignInData> <>u__2; //Field offset: 0x30`
- Async link: `[AsyncStateMachine(typeof(<SignUserWithCustomTokenWithAutoRefresh>d__31))]` at line 256; declaring method (line 257): `protected Task SignUserWithCustomTokenWithAutoRefresh() { }`.
- MoveNext: line 139 — `private override void MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).
- These are async state machines (`IAsyncStateMachine`, `[AsyncStateMachine]`), not iterator machines: there is no `IEnumerator`/`MoveNext() -> bool` contract here, and no `IteratorStateMachine` attribute.

## Prior work (batch-04, sub-batch 19)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Independent review (`batch-04/review/review_sub-batch-19.json`, 901 mechanical checks, 901 PASS, 0 FAIL): verdict **accept-partial**, blocking unknown **U12**.
- Reviewer divergences D1/D3/D5 (representation/wording only): D1 — _evidence.json crosscheck uses a linear scope for addresses_disassembled (524) while the other children use census scope; result.json tallies are census-scoped and correct (487/487, calls 91/91 with 92 linear noted). D3 — unassigned_case_bodies entry 1 names 'jump-table entries 0x20dddd0..0x20dde30 (26x b 0x20dde40)' but that range holds 25 words; the 26th `b 0x20dde40` is at 0x20dde3c. D5 — T1 says 'cmp #2 -> 0x20dd95c (state==2, T4)'; 0x20dd95c is the fallthrough target of `b.ne 0x20dda8c`, not a branch target; the address and state assignment are correct (state-2 resume). None affects the verdict.
- Full prior package carried verbatim in `prior-batch-04/02001060/` (files listed in result.json `prior_work.files`, with bytes and SHA-256).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.
- Note on the queue record: the live T026 fragment (rev 2339) lists this child with `attempts: []`, but the batch-04 sub-batch-19 contract above exists and was independently reviewed — the same situation as the 20 children of batch 26, whose prior contracts were also carried verbatim. No attempt was fabricated or hidden.

## Blocking unknowns

- **U12** — Jump-table / exception-dispatch mapping (U12): the 28-entry table at 0x20dddd0..0x20dde3c decodes as identical `b 0x20dde40` words (25x, 0x20dddd0..0x20dde30, plus `mov x20,x0` at 0x20dde34 + `b 0x20dde44` at 0x20dde38, plus `b 0x20dde40` at 0x20dde3c) with no in-window dispatch site (no `br`, no branch target equal to any table word) and no case assignment; the entries and the 9-instruction handler-entry block at 0x20ddfcc..0x20ddfec are reachable only from outside the window via unknown paths (exception-dispatch machinery), and the entry mapping (protected region -> table entry -> catch clause 0x10/0x11/0x12) is unclaimed. The 4 unassigned_case_bodies are present and unassigned as claimed.
- **U3 (scheduler, co-equal blocker under the batch-26 scheduler-as-blocker rule)** — Unity/.NET Task scheduler semantics of the three awaits and the builder — no measured resumption timing or SynchronizationContext; resumption order, host destruction and Task observation unobserved. The start function alone does NOT certify the async lifecycle: continuation timing/context, the caller, completion observation and host-destruction behavior all live outside the disassembly recut, so unblocking this child depends on the scheduler as well as on U12. Per the batch-26 decision applied to batch 27, the scheduler is registered here as a blocker in `blocking_unknowns[]`, not as a detail.

## Status in this package

- Claim status: **pending_candidate (U12, U3)**. The child stays pending in the queue.
