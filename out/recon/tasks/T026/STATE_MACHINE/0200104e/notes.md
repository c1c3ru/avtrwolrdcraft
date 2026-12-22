# Notes — T026/STATE_MACHINE/0200104e

- Machine: `<WaitingForPlayers>d__89` — Reconcile lifecycle PWC.Multiplayer.MPManager::<WaitingForPlayers>d__89
- Owner: `PWC.Multiplayer.MPManager` (type_definition_index 4172, type_token 0x0200104e)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `357deda8` (merge PR #293, 2026-12-21 23:31 -03), queue rev 2405, shard T026 rev 2339 (SHA `5b01cfee3a2faea81ed6e90376f81996a8ddbd1b551696a6f60cfd5032c81a93`, contagens 353/0/97/0/0/450). The shard was NOT touched by the revs 2396–2405 drift (hash-review-187 reopened 4 done children of T023/T024; done 747→743).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPManager.cs` — 12788 bytes, blob `1bc1046bd4f1`, verified against main@357deda8 (blob SHA via API + SHA-256 of the downloaded content); byte-identical to the prior owner.cs (sha256 `db865b7d7a2c341759fd412018417d9ea0b1078bc59e09273111bd4fca671244`).
- Machine class: lines 96-131.
- Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public MPManager <>4__this; //Field offset: 0x20`
- Iterator link: `[IteratorStateMachine(typeof(<WaitingForPlayers>d__89))]` at line 452; declaring method (line 453): `private IEnumerator WaitingForPlayers() { }`.
- MoveNext: line 117 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).

## Prior work (batch-04, sub-batch 19)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Independent review (`batch-04/review/review_sub-batch-19.json`, 901 mechanical checks, 901 PASS, 0 FAIL): verdict **accept-partial**, blocking unknown **U1**.
- Reviewer divergence D4 (group A): evidence_provenance omits the inputs/t026_flow_census.json entry, and flow_census_crosscheck.calls_confirmed drops the target to null for the metadata-identified calls while result.json calls[] carries the verbatim metadata dicts — representation only; the deliverable calls[] are correct. The reviewer also verified the enumerator dispatch (ldr w8,[x19,#0x10]; cmp #1, b.eq state-1 resume; cbnz w8 -> return false) and the wait check at 0x20d9894 (count==0 -> bl ContinueGame 0x20d370c; count>0 -> yield-null path with state=1).
- Full prior package carried verbatim in `prior-batch-04/0200104e/` (files listed in result.json `prior_work.files`, with bytes and SHA-256).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.
- Note on the queue record: the live T026 fragment (rev 2339) lists this child with `attempts: []`, but the batch-04 sub-batch-19 contract above exists and was independently reviewed — the same situation as the 20 children of batch 26, whose prior contracts were also carried verbatim. No attempt was fabricated or hidden.

## Blocking unknowns

- **U1** — Exception landing-pad entry and failure-sink semantics: how the runtime reaches the landing pad at 0x20d990c is unproven (only the first of 6 identical `b 0x20d990c` branch-table entries, 0x20d98f4..0x20d9908, is census-reachable); what the w1==1 vs w1!=1 filter means is unknown; why the pad resumes at the wait check when the saved value x21 is null — vs rethrowing via 0x1b88978 when it is non-null — is unknown; and whether the null-failure sink helper 0x1b88980 (6 cbz sites) throws, returns, or never returns is unknown.
- **U3 (scheduler, co-equal blocker under the batch-26 scheduler-as-blocker rule)** — Coroutine scheduler semantics: no measured StartCoroutine caller, no measured frame timing for `yield return null`, no measured StopCoroutine/StopAllCoroutines behavior, no measured host-destruction behavior with the machine suspended at the yield, and no measured Dispose timing. The start function alone does NOT certify the coroutine lifecycle: continuation timing/context, the caller, completion observation and host-destruction behavior all live outside the disassembly recut, so unblocking this child depends on the scheduler as well as on U1. Per the batch-26 decision applied to batch 27, the scheduler is registered here as a blocker in `blocking_unknowns[]`, not as a detail.

## Status in this package

- Claim status: **pending_candidate (U1, U3)**. The child stays pending in the queue.
