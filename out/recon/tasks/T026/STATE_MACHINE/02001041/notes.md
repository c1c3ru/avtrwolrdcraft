# Notes — T026/STATE_MACHINE/02001041

- Machine: `<DeleteInstance>d__7` — Reconcile lifecycle PWC.Multiplayer.MPLobby::<DeleteInstance>d__7
- Owner: `PWC.Multiplayer.MPLobby` (type_definition_index 4159, type_token 0x02001041)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `357deda8`, queue rev 2405, shard T026 rev 2339.
- Base viva verificada pelo coordenador em 2026-12-21 23:31: main indice rev 2405, fragmento T026 vivo rev 2339. Deriva registrada: revs 2396-2405 vieram de um 'hash-review-187' que REABRIU 4 filhos done de T023/T024 (done 747 para 743); o shard T026 NAO foi tocado.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPLobby.cs` — 5189 bytes, blob `5bcad166b4b7`, verified against main@357deda8 (contents API, ref=main; blob SHA matches the locally computed blob SHA of the raw download); byte-identical to the prior owner.cs (SHA-256 `20ab9eb84b4c4e0fcf7b107b15c545ba9f2cebc86e1e9be3aa56ea8dacdf739b`).
- Machine struct: lines 55-66. Declaration: `private struct <DeleteInstance>d__7 : IAsyncStateMachine`. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncVoidMethodBuilder <>t__builder; //Field offset: 0x8`
  - `private TaskAwaiter <>u__1; //Field offset: 0x28`
- Async link: `[AsyncStateMachine(typeof(<DeleteInstance>d__7))]` at line 152; declaring method (line 153): `public static void DeleteInstance() { }`.
- MoveNext: line 61 — `private override void MoveNext() { }` (empty stub in DiffableCs output).
- DIVERGÊNCIA (medida, não herdada): as notas prévias (batch-04/sub-batch-18/02001041/notes.md) declaram a struct nas linhas 55-65; a re-medição mecânica por contagem de chaves no arquivo byte-idêntico (owner.cs SHA-256 20ab9eb8...) dá linhas 55-66 — a chave de fechamento está na linha 66 e a linha 65 está em branco. Este pacote registra 55-66.

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker). Nothing in this lot depends on it.
- This is an async state machine (`IAsyncStateMachine`, `[AsyncStateMachine]`), not an iterator machine: there is no `IEnumerator`/`MoveNext() -> bool` contract here, and no `IteratorStateMachine` attribute. This machine is async void.

## Prior work (batch-04, sub-batch 18)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Original review (review_sub-batch-18.json): accept-partial. Final tally confirmed in rereview_sub-batch-18.json (accept-partial 11, reject 0).
- Full prior package carried verbatim in `prior-batch-04/02001041/` (files listed in result.json `prior_work.files`, with bytes and SHA-256).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.
- No other prior work for this child was found: batch-02/03, batch-20-24, batch-25 and batch-26 contain only queue snapshots (tasks.json / T026.json) mentioning this id, no disassembly or claim package.

## Blocking unknowns — why U1 and U3

- **U1** (review-pinned primary blocker; verbatim from the prior notes.md): entrada no landing pad de exceção, tipo filtrado (w1==1 + 0x1b88dac) e semântica do sumidouro 0x1b88980.
- Review wording (verbatim from batch-04/review/review_sub-batch-18.json): how the runtime reaches the exception landing pad at 0x20d0984 is unproven (10 identical `b 0x20d0984` branch-table entries at 0x20d095c..0x20d0980, only the first reachable; the other 9 are outside the census reachable set), which exception type the w1==1 filter and the 0x1b88dac type check select is unknown, and the null-sink helper semantics are unproven.
- **U3** (scheduler; verbatim from the prior notes.md): semântica do scheduler async void (sem Task para observar; timing, contexto, chamador, destruição do host; timing do Destroy; recriação posterior via CreateInstance). O chamador de DeleteInstance não foi medido (U3).
- Why U3 is a blocker here and not a detail: per the batch-26 scheduler-as-blocker rule, when unblocking depends on the scheduler it is recorded as a blocker in `blocking_unknowns[]`. This is an async machine: its lifecycle certification (completion, error, cancel, continuation timing and caller) depends on scheduler semantics that were never measured — the prior contract covers MoveNext only, inside its window. U1 gates the fault path; U3 gates the temporal/continuation half of the lifecycle.
- What would resolve them: U1 — recovery of the exception tables / protected regions from global-metadata.dat + libil2cpp.so (both absent locally, hash-pinned in the queue input_refs), or a runtime trace; U3 — scheduler semantics for this async machine (continuation context, caller, cancellation) measured or supplied by the scheduler owner.

## Status in this package

- Claim status: **pending_candidate (U1, U3)**. The child stays pending in the queue.
