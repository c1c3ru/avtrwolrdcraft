# Notes — T026/STATE_MACHINE/02001040

- Machine: `<CreateLobby>d__11` — Reconcile lifecycle PWC.Multiplayer.MPLobby::<CreateLobby>d__11
- Owner: `PWC.Multiplayer.MPLobby` (type_definition_index 4158, type_token 0x02001040)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `357deda8`, queue rev 2405, shard T026 rev 2339.
- Base viva verificada pelo coordenador em 2026-12-21 23:31: main indice rev 2405, fragmento T026 vivo rev 2339. Deriva registrada: revs 2396-2405 vieram de um 'hash-review-187' que REABRIU 4 filhos done de T023/T024 (done 747 para 743); o shard T026 NAO foi tocado.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Multiplayer/MPLobby.cs` — 5189 bytes, blob `5bcad166b4b7`, verified against main@357deda8 (contents API, ref=main; blob SHA matches the locally computed blob SHA of the raw download); byte-identical to the prior owner.cs (SHA-256 `20ab9eb84b4c4e0fcf7b107b15c545ba9f2cebc86e1e9be3aa56ea8dacdf739b`).
- Machine struct: lines 36-52. Declaration: `private struct <CreateLobby>d__11 : IAsyncStateMachine`. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncVoidMethodBuilder <>t__builder; //Field offset: 0x8`
  - `public string lobbyName; //Field offset: 0x28`
  - `public int maxPlayers; //Field offset: 0x30`
  - `public Dictionary<String, DataObject> lobbyData; //Field offset: 0x38`
  - `public bool isPrivate; //Field offset: 0x40`
  - `public MPLobby <>4__this; //Field offset: 0x48`
  - `private TaskAwaiter<Lobby> <>u__1; //Field offset: 0x50`
- Async link: `[AsyncStateMachine(typeof(<CreateLobby>d__11))]` at line 149; declaring method (line 150): `public void CreateLobby(string lobbyName, int maxPlayers, Dictionary<String, DataObject> lobbyData, bool isPrivate) { }`.
- MoveNext: line 47 — `private override void MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker). Nothing in this lot depends on it.
- This is an async state machine (`IAsyncStateMachine`, `[AsyncStateMachine]`), not an iterator machine: there is no `IEnumerator`/`MoveNext() -> bool` contract here, and no `IteratorStateMachine` attribute. This machine is async void.

## Prior work (batch-04, sub-batch 18)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Original review (review_sub-batch-18.json): accept-partial. Final tally confirmed in rereview_sub-batch-18.json (accept-partial 11, reject 0).
- Full prior package carried verbatim in `prior-batch-04/02001040/` (files listed in result.json `prior_work.files`, with bytes and SHA-256).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.
- No other prior work for this child was found: batch-02/03, batch-20-24, batch-25 and batch-26 contain only queue snapshots (tasks.json / T026.json) mentioning this id, no disassembly or claim package.

## Blocking unknowns — why U1 and U3

- **U1** (review-pinned primary blocker; verbatim from the prior notes.md): entrada no landing pad de exceção, tipo filtrado (w1==1 + 0x1b88dac) e semântica dos sumidouros 0x1b88980/0x1b88988.
- Review wording (verbatim from batch-04/review/review_sub-batch-18.json): how the runtime reaches the exception landing pad at 0x20d0660 is unproven (22 identical `b 0x20d0660` branch-table entries at 0x20d0608..0x20d065c, only the first reachable; the other 21 are outside the census reachable set), which exception type the w1==1 filter and the 0x1b88dac type check select is unknown, and the null/bounds sink helper semantics are unproven.
- **U3** (scheduler; verbatim from the prior notes.md): semântica do scheduler async void (sem Task para observar; timing, contexto, chamador, destruição do host). O chamador de CreateLobby não foi medido (U3).
- Why U3 is a blocker here and not a detail: per the batch-26 scheduler-as-blocker rule, when unblocking depends on the scheduler it is recorded as a blocker in `blocking_unknowns[]`. This is an async machine: its lifecycle certification (completion, error, cancel, continuation timing and caller) depends on scheduler semantics that were never measured — the prior contract covers MoveNext only, inside its window. U1 gates the fault path; U3 gates the temporal/continuation half of the lifecycle.
- What would resolve them: U1 — recovery of the exception tables / protected regions from global-metadata.dat + libil2cpp.so (both absent locally, hash-pinned in the queue input_refs), or a runtime trace; U3 — scheduler semantics for this async machine (continuation context, caller, cancellation) measured or supplied by the scheduler owner.

## Status in this package

- Claim status: **pending_candidate (U1, U3)**. The child stays pending in the queue.
