# Notes — T026/STATE_MACHINE/02001042

- Machine: `<GetAvailableLobbies>d__10` — Reconcile lifecycle PWC.Multiplayer.MPLobby::<GetAvailableLobbies>d__10
- Owner: `PWC.Multiplayer.MPLobby` (type_definition_index 4160, type_token 0x02001042)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `357deda8`, queue rev 2405, shard T026 rev 2339.
- Base viva verificada pelo coordenador em 2026-12-21 23:31: main indice rev 2405, fragmento T026 vivo rev 2339. Deriva registrada: revs 2396-2405 vieram de um 'hash-review-187' que REABRIU 4 filhos done de T023/T024 (done 747 para 743); o shard T026 NAO foi tocado.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPLobby.cs` — 5189 bytes, blob `5bcad166b4b7`, verified against main@357deda8 (contents API, ref=main; blob SHA matches the locally computed blob SHA of the raw download); byte-identical to the prior owner.cs (SHA-256 `20ab9eb84b4c4e0fcf7b107b15c545ba9f2cebc86e1e9be3aa56ea8dacdf739b`).
- Machine struct: lines 69-80. Declaration: `private struct <GetAvailableLobbies>d__10 : IAsyncStateMachine`. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncTaskMethodBuilder<List`1<Lobby>> <>t__builder; //Field offset: 0x8`
  - `private TaskAwaiter<QueryResponse> <>u__1; //Field offset: 0x20`
- Async link: `[AsyncStateMachine(typeof(<GetAvailableLobbies>d__10))]` at line 158; declaring method (line 159): `private Task<List`1<Lobby>> GetAvailableLobbies() { }`.
- MoveNext: line 75 — `private override void MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker). Nothing in this lot depends on it.
- This is an async state machine (`IAsyncStateMachine`, `[AsyncStateMachine]`), not an iterator machine: there is no `IEnumerator`/`MoveNext() -> bool` contract here, and no `IteratorStateMachine` attribute. This machine is async Task<List<Lobby>>.

## Prior work (batch-04, sub-batch 19)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Review (review_sub-batch-19.json): accept-partial, counts accept 8 / accept-partial 6 / reject 0 / total 14, 2026-12-12. The review file records no reviewer field.
- Full prior package carried verbatim in `prior-batch-04/02001042/` (files listed in result.json `prior_work.files`, with bytes and SHA-256).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.
- No other prior work for this child was found: batch-02/03, batch-20-24, batch-25 and batch-26 contain only queue snapshots (tasks.json / T026.json) mentioning this id, no disassembly or claim package.

## Blocking unknowns — why U1 and U3

- **U1** (review-pinned primary blocker; verbatim from the prior notes.md): entrada no landing pad de exceção, tipo filtrado (w1==1 + 0x1b88dac) e semântica do sumidouro 0x1b88980.
- Review wording (verbatim from batch-04/review/review_sub-batch-19.json): Pending candidate justified. Landing-pad entry unproven: 14 identical `b 0x20d0ef0` branch-table entries (0x20d0eb8..0x20d0eec), only the first census-reachable; filtered exception type (w1==1 + 0x1b88dac) unknown; null-sink helper 0x1b88980 semantics unknown (8 BL sites, verified). Dispatch direction verified correct: cbz w8 at 0x20d0b08 -> resume 0x20d0ba4 (awaiter [x19,#0x20], state=-1), fallthrough initial. file_offset 0x20cca1c == vaddr - 0x4000 (own-census pin, 5 metadata_targets). Gate 64/64.
- **U3** (scheduler; verbatim from the prior notes.md): semântica do scheduler async Task (timing, contexto, chamador, duração da consulta de rede, destruição do host). O chamador de GetAvailableLobbies não foi medido (U3).
- Why U3 is a blocker here and not a detail: per the batch-26 scheduler-as-blocker rule, when unblocking depends on the scheduler it is recorded as a blocker in `blocking_unknowns[]`. This is an async machine: its lifecycle certification (completion, error, cancel, continuation timing and caller) depends on scheduler semantics that were never measured — the prior contract covers MoveNext only, inside its window. U1 gates the fault path; U3 gates the temporal/continuation half of the lifecycle.
- What would resolve them: U1 — recovery of the exception tables / protected regions from global-metadata.dat + libil2cpp.so (both absent locally, hash-pinned in the queue input_refs), or a runtime trace; U3 — scheduler semantics for this async machine (continuation context, caller, cancellation) measured or supplied by the scheduler owner.

## Status in this package

- Claim status: **pending_candidate (U1, U3)**. The child stays pending in the queue.
