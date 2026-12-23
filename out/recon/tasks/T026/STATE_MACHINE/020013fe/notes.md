# Notes — T026/STATE_MACHINE/020013fe (lote 29, Grupo B)

Machine: `<<TestStorePackItemAsync_Internal>g__ClickStoreButton|1>d`, typedef 5115, token `0x020013fe`, owner `PWC.QA.RTA.RTAStoreTester`. Base: index rev 2425, T026 rev 2289–2425 (SHA `54c246614c2f…`, counts 353/0/97/0/0/450); queue counts 743/11/175/20/1, total 950. Child state `pending`, disposition `excluded_reimplementation_scope_only`, dependencies `T022, T023, T024, T025`. Local work only: no GitHub write, no queue modification, no clone, no repo code executed.

**Proposed verdict: accept** — the batch-23 partial contract is confirmed by independent mechanical re-measurement from the fresh libil2cpp.so (see the gate below); the blocking set is carried in full with no silent narrowing; the claim stays `pending_candidate` and the child stays pending. Independent review adjudicates.

## Mechanical gate (this run)

- libil2cpp.so: 74,680,624 bytes, SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` (matches the expected SHA and the queue input_ref).
- MoveNext window 0x2225aec..0x2226884 (3480 bytes): SHA-256 of the fresh .so bytes matches the census inspection.sha256: True; window bytes match the census .bin: True.
- Linear disassembly (capstone 5.0.7): 870 instructions; census reachable: 777; **CFG-reachable: 804** (gate set, BFS from the window entry over fallthrough + taken targets + resolved jump-table targets).
- CFG-reachable but not in the census set (27): 0x2225cd4, 0x2225cd8, 0x2225cdc, 0x2225ce0, 0x2225ce4, 0x2225d7c, 0x2225d80, 0x2225d84, 0x2225d88, 0x2225d8c, 0x2225d90, 0x2225d94, 0x2225d98, 0x2225d9c, 0x2225da0, 0x2225da4, 0x2225dc0, 0x2225dc4, 0x2225dc8, 0x2225dcc, 0x2225dd0, 0x2225dd4, 0x2225dd8, 0x2225ddc, 0x2225de0, 0x2225de4, 0x2225de8.
- Unreachable run in the window: 0x22266bc..0x22267c0 (66 words).
- Strict taken count, CFG set: 87 (census taken: 85); only-in-CFG taken sites: 0x2225d90, 0x2225dd4; only-in-census: . RET named separately, never counted as taken: 0x22264d0 (1).
- Calls: window 162, CFG-reachable 162 (census: 162); mismatches vs census: []; extra fresh calls vs census: [].
- Resolved BL sites (local metadata table): CFG 19 (17 distinct targets); unresolved BL sites: CFG 143, window 143 (29 distinct targets). Newly resolved in batch-29: .
- file_offset delta: 0x4000 (re-derived from this child's own census metadata_targets (19 pinned)). MoveNext file_offset: 0x2221aec.
- Metadata table (local, SHA 7d6a73ce…): 120,743 lines, 110,407 entries with a vaddr; all 110,407 give delta 0x4000. Table vaddr range 0x1c51210..0x3f9323c; no entry with vaddr in (0x23dcc04, 0x31956a4).
- State dispatch re-measured (byte jump table): 0x2225cb4 cmp w8, #4; 0x2225cb8 b.hi #0x2226008; 0x2225cbc adrp x9, #0xb56000; 0x2225cc0 add x9, x9, #0x68d; 0x2225cc4 adr x10, #0x2225cd4; 0x2225cc8 ldrb w11, [x9, x8]; 0x2225ccc add x10, x10, x11, lsl #2; 0x2225cd0 br x10.
- Table vaddr/file_offset 0xb5668d (first LOAD segment, delta 0x0); adrp target confirmed by raw word decode: True; adr target confirmed: True; table bytes (16): `0041303b2a007c0c1206a0000043004f` (SHA e612a5dfe0573c1d…); 5/5 targets verified as real instruction starts.
  - state 0 (entry 0) -> 0x2225cd4 (real instruction start)
  - state 1 (entry 65) -> 0x2225dd8 (real instruction start)
  - state 2 (entry 48) -> 0x2225d94 (real instruction start)
  - state 3 (entry 59) -> 0x2225dc0 (real instruction start)
  - state 4 (entry 42) -> 0x2225d7c (real instruction start)

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAStoreTester.cs` — 10211 bytes, SHA `618880f563db7033…` (copied from the prior batch dir; SHA identical to the prior copy).
- Machine struct: lines 81-96: `private struct <<TestStorePackItemAsync_Internal>g__ClickStoreButton|1>d : IAsyncStateMachine`.
- Owner class: lines 3-280: `public static class RTAStoreTester`.
- Fields (line: text):
  - 83: `public int <>1__state; //Field offset: 0x0`
  - 84: `public AsyncTaskMethodBuilder<String> <>t__builder; //Field offset: 0x8`
  - 85: `public <>c__DisplayClass12_0 <>4__this; //Field offset: 0x20`
  - 86: `private string <sceneName>5__2; //Field offset: 0x28`
  - 87: `private TaskAwaiter<Boolean> <>u__1; //Field offset: 0x30`
  - 88: `private TaskAwaiter <>u__2; //Field offset: 0x38`
  - 89: `private TaskAwaiter<String> <>u__3; //Field offset: 0x40`
- MoveNext() line 91 (empty body in Cpp2IL); SetStateMachine() line 94.
- Start function: [AsyncStateMachine(typeof(<<TestStorePackItemAsync_Internal>g__ClickStoreButton|1>d))] (line 105); `internal Task<String> <TestStorePackItemAsync_Internal>g__ClickStoreButton|1() { }` (line 106).
- Closure `<>c__DisplayClass12_0`: lines 79-110; lambda members: 103: internal bool <TestStorePackItemAsync_Internal>b__2() { }.
- StartCoroutine mentions in the owner file: 0; StopCoroutine: 0. No caller of the start function is visible in this file.
- What the .cs does NOT show: no MoveNext bytes, no state values, no yield order, no completion/error/cancel behavior, no Dispose/Current/Reset behavior, no factory/ctor bytes, no evidence that any code in the game ever runs this machine.

## Disassembly (flow, copied verbatim from the prior record unless marked batch-29)

- Entry prologue (0x2225aec) with static-init byte guards; state field read at [x19] (offset 0x0), cmp w8, #4 with b.hi to 0x2226008 for states above 4, then the resolved byte-table dispatch (see jump_table). Named game-system sequence: PWC.UGC.UGCManager.ToggleEditMode (BL 0x2226134), SceneManager.GetActiveScene (BL 0x2226154) + Scene.get_name (BL 0x2226164) with a String.op_Equality scene-name comparison (BL 0x2226190), RTAInput.TryClickAsync (BL 0x222653c), RTAGameUtils.WaitUntilScenesLoadedAsync (BL 0x2225edc) and TryClickBackButtonAsync (BL 0x22265d4), RTATasksUtils.SafeDelayAsync (BL 0x2225d0c) and WaitUntilAsync (BL 0x2226424), Task await machinery (GetAwaiter/get_IsCompleted/GetResult). Awaiters stored at [x19, #0x30] / #0x38 / #0x40 (match the .cs field offsets 0x30/0x38/0x40). Completion/RET at 0x22264d0; exception handler from 0x22267c4 after the exception-dispatch table. No semantic state values, yields or transitions beyond the dispatch mapping are claimed: the census assumption states state dispatch/yield/field semantics were not recovered (the dispatch mapping itself is recovered here from .rodata, see jump_table).

Resolved call targets in this run (site: name — file_offset basis in result.json):
- 0x2225d0c: PWC.QA.RTA.RTATasksUtils.SafeDelayAsync (0x2234fbc)
- 0x2225d18: System.Threading.Tasks.Task.GetAwaiter (0x33cbf2c)
- 0x2225d28: System.Runtime.CompilerServices.TaskAwaiter.get_IsCompleted (0x3283b04)
- 0x2225df4: System.Runtime.CompilerServices.TaskAwaiter.GetResult (0x3283bd0)
- 0x2225edc: PWC.QA.RTA.RTAGameUtils.WaitUntilScenesLoadedAsync (0x221e880)
- 0x2225f2c: System.String.IsNullOrEmpty (0x31dffdc)
- 0x2225f8c: UnityEngine.Object.op_Equality (0x3ccb8d8)
- 0x2225fb4: System.String.Concat (0x31dfa68)
- 0x2226084: UnityEngine.Object.op_Inequality (0x3ccab90)
- 0x2226134: PWC.UGC.UGCManager.ToggleEditMode (0x209a8f8)
- 0x2226154: UnityEngine.SceneManagement.SceneManager.GetActiveScene (0x3cdb658)
- 0x2226164: UnityEngine.SceneManagement.Scene.get_name (0x3cdad18)
- 0x2226190: System.String.op_Equality (0x31d39e4)
- 0x22261d4: UnityEngine.Object.op_Equality (0x3ccb8d8)
- 0x22262ac: System.String.Concat (0x31e0104)
- 0x2226384: System.String.Concat (0x31e0104)
- 0x2226424: PWC.QA.RTA.RTATasksUtils.WaitUntilAsync (0x22351c8)
- 0x222653c: PWC.QA.RTA.RTAInput.TryClickAsync (0x221e770)
- 0x22265d4: PWC.QA.RTA.RTAGameUtils.TryClickBackButtonAsync (0x221e980)
Unresolved BL targets, CFG set (29 distinct): 0x1914dc0, 0x1b88694, 0x1b886e8, 0x1b886fc, 0x1b887cc, 0x1b8885c, 0x1b88970, 0x1b88980, 0x1b88988, 0x1b88dac, 0x1c4d150, 0x23ede24, 0x23fd3f4, 0x23ff53c, 0x250e30c, 0x25bb11c, 0x2b2b114, 0x2fc0e34, 0x2fc0e64, 0x2fc1134, 0x2fc1164, 0x2fda800, 0x2fdf860, 0x307bb90, 0x307bdc0, 0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0.
Newly resolved in batch-29: none — the local metadata table names no target beyond the census pins for this child.

## file_offset

- Delta 0x4000: re-derived from this child's own census metadata_targets (19 pinned).
- MoveNext: vaddr 0x2225aec → file_offset 0x2221aec.
- calls[] file_offset policy: verbatim from census metadata_targets where pinned; verbatim from the local metadata table where newly resolved in batch-29; derived by the delta (flagged as derived) otherwise; BLR has file_offset null (indirect call, no target). Each calls[] entry carries a `cfg_reachable` flag (whether its site is in the CFG-reachable gate set).

## Prior work (batch-23, carried verbatim)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12. Verdict: **partial**.
- Verdict reason, verbatim from `prior-batch-23/020013fe/result.json`: "Check (a) affirmatively fails: the named callees reach live game systems — PWC.UGC.UGCManager.ToggleEditMode (0x2226134) toggles the game's UGC edit mode, and UnityEngine.SceneManagement.SceneManager.GetActiveScene / Scene.get_name (0x2226154, 0x2226164) read the active game scene — on top of the QA helpers (RTAInput.TryClickAsync, RTAGameUtils.WaitUntilScenesLoadedAsync / TryClickBackButtonAsync, RTATasksUtils.SafeDelayAsync / WaitUntilAsync). The machine's closure also holds game types (Item, StoreClaimItemCloudResponse). In addition, 143 of 162 call sites (29 distinct targets, including managed-range addresses) have no metadata target and cannot be identified without metadata_methods.jsonl. The state-dispatch jump table WAS resolved in this run (see jump_table), but that does not close the dependency proof. The recorded exclusion matches the owner class nominally (PWC.QA.RTA), but hidden_dependency_proof is NOT PROVEN; the child stays pending, documented."
- Prior census: bounded_flow_only, reachable 777 instructions, 162 call sites, 19 metadata_targets; inspection window 0x2225aec..0x2226884, 3480 bytes, SHA `08fa1a9c7e847666…`, complete_body_proven False.
- Full prior package carried verbatim in `prior-batch-23/020013fe/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

### Discrepancy (recorded, NOT corrected)

- The live T026 record for this child says `attempts=[]`, `review=null`, state `pending` — but executed batch-23 work exists (base main 5b583264, queue rev 2210, 2026-12-12) and was never imported into the queue. The same discrepancy was recorded for lotes 27/28 (batches 4/20/21/22 never imported). This run records it and does NOT correct it: importing prior work into the queue is the coordinator's decision.

## Blocking unknowns

The blocking set is the prior contract's full unknown set, carried verbatim. The scheduler unknown (U2) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity of the 143 unnamed call sites (29 distinct targets), in particular the managed-range targets 0x23ede24, 0x23fd3f4, 0x23ff53c, 0x250e30c, 0x25bb11c, 0x2b2b114, 0x2fc0e34, 0x2fc0e64, 0x2fc1134, 0x2fc1164, 0x2fda800, 0x2fdf860, 0x307bb90, 0x307bdc0 — whether any of them is game code beyond the UGC/Scene calls already identified.
  Evidence: Census calls list (verified against the independent capstone sweep: all 162 BL sites confirmed): 143 sites have metadata_targets []. The named UGC/Scene calls prove that at least some callees in this window are game systems; the unnamed managed-range targets cannot be excluded from being game code either.
  What would resolve it: metadata_methods.jsonl (SHA 7d6a73ce…) mapping these vaddrs to methods, or read-only disassembly of the targets in il2cpp_in/libil2cpp.so at file_offset vaddr-0x4000.
- **U2** (scheduler unknown) — Full driver chain: which code awaits this local function's Task<String>, and whether the parent TestStorePackItemAsync_Internal itself is ever driven by game code rather than the QA test runner.
  Evidence: The machine is a local function of TestStorePackItemAsync_Internal (parent child 02001403, excluded, pending). Cpp2IL bodies are empty, so no wider call chain is visible in .cs text. No StartCoroutine mention exists in the owner file (grep: 0).
  What would resolve it: A native cross-reference search for callers of TestStorePackItemAsync_Internal / StartTestAsync, or source-level call-site evidence; then confirmation the chain is QA-only.
- **U3** — Whether the game-system dependence (UGCManager.ToggleEditMode, SceneManager reads, closure Item/StoreClaimItemCloudResponse) makes this machine a required dependency of the reimplementation — i.e. whether reimplementing the store-pack test flow would need this QA click step — or whether the dependence is one-way driving that the reimplementation can drop.
  Evidence: Named calls at 0x2226134 (PWC.UGC.UGCManager.ToggleEditMode), 0x2226154/0x2226164 (SceneManager.GetActiveScene / Scene.get_name), 0x2226190 (String.op_Equality on the scene name); closure fields Item and StoreClaimItemCloudResponse (lines 98-99); RTAInput.TryClickAsync at 0x222653c and RTAGameUtils.TryClickBackButtonAsync at 0x22265d4 drive input into the game.
  What would resolve it: The T024/T025 reconciliation and the parent scope decision on QA machines that toggle and read live game systems; a semantic contract of what the store-button click means in the game would be needed to judge substitutability.
- **U4** — Dependencies T022, T023, T024, T025 — all four are state pending in the queue (rev 2210); none was examined in this run. The final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.
  Evidence: Queue record (tasks_main.json rev 2210, SHA c1c36dfa…): this child lists T022, T023, T024, T025 as dependencies; attempts [], review null. Parent acceptance lists T024 and T025 as blockers.
  What would resolve it: Reconciliation/acceptance of T022-T025 under the parent T026 plan, then a re-check of this record against what they establish (especially the method mapping U1 and any scheduler semantics).
- **U5** — Exception-path semantics: how the 66-entry exception-dispatch table at 0x22266bc-0x22267c0 is indexed, what the handler at 0x22267c4 does per entry, and the full exception edges (exception_edges_recovered false, complete_body_proven false). NOTE: the STATE dispatch is RESOLVED (see jump_table.state_dispatch) — only the exception dispatch remains unknown.
  Evidence: Census: unknown_control [], exception_edges_recovered false, complete_body_proven false. Capstone sweep: the 66 table entries all decode as b #0x22267c4; the table is entered by fallthrough after the BL sequence at 0x2226688-0x22266b4; no selector for the entries is visible in the window. Batch-29 update: the CFG walk from the fresh .so confirms the 66-word table (0x22266bc-0x22267c0) is entered by NO modeled edge: the `b` at 0x22266b8 jumps straight to the handler at 0x22267c4, not into the table, and no taken edge in the CFG-reachable set targets any table word. The table words decode as 66 identical `b #0x22267c4` instructions; how an entry is selected is still unrecovered.
  What would resolve it: Read-only disassembly of the exception dispatcher (the BL 0x1b88980/0x1b88988 sequence) and of the handler region beyond the window in il2cpp_in/libil2cpp.so, plus the exception-handling metadata.
- **U6** — Entry/factory/ctor — how the state machine struct is created and what initial state it starts in; the async builder setup before MoveNext runs; what <>4__this closure is passed in.
  Evidence: Start function body empty in Cpp2IL (lines 105-106); no factory/ctor/wrapper bytes exist locally; the MoveNext prologue reads the state field at [x19] offset 0x0 and dispatches on it (states 0-4 resolved, above 4 -> 0x2226008), but the initial-state value and the passed closure are not measured.
  What would resolve it: The start-function wrapper bytes (factory/builder setup) and the ctor window, once recoverable.
- **U7** — QA boundary/timing — whether this machine ever runs in the shipped game, on what trigger, and what happens on stop/host destruction; whether the RTA store tests are reachable in the shipped build or only in a QA build.
  Evidence: Owner class is a public static class in namespace PWC.QA.RTA (QA/RTA tooling); the machine is an async Task state machine, not a Unity coroutine; no runtime observation exists in this run.
  What would resolve it: Build/panel reachability evidence for the RTA tests plus runtime observation; out of scope for this static child.
- **U8** — Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
  Evidence: Parent T026 scope: 449 children; this verdict covers 020013fe only.
  What would resolve it: Per-child verdicts/contracts for the remaining children plus the discovery round for events/closures (parent T026 scope, not this child).

Excluded from `blocking_unknowns[]`: none. No prior unknown id was removed; fe U5, 01 U1/U5, 10 U6 and 11 U6/U7 had evidence updates from batch-29 measurement, with their ids and blocking status unchanged (11 U6's unknown text was narrowed to remove the now-resolved dispatch-mapping clause, and 11 U7's to remove the now-resolved post-RET clause; the ids and blocking status are unchanged).

## New findings and divergences in batch-29

- Spec staleness (as recorded by batch-23): the spec lists `out/recon/il2cpp/libil2cpp.so` as 404/not versioned; the old path is 404 but the file is present at `il2cpp_in/libil2cpp.so` (SHA b63661fa…). It does not change the verdict: the .so alone cannot name BL targets (that needs the metadata table, now local) or the Task producer.
- Jump table re-verified byte-identical: the 16 bytes at file offset 0xb5668d from the fresh .so have SHA e612a5dfe0573c1d56f53934969b23d85bb379e07af965c7360f9e837c425de8, the same SHA the batch-23 worker recorded for bytetable.bin. The CFG gate (804 reachable, 87 taken) confirms the prior resolved set exactly.
- Exception table: the `b` at 0x22266b8 jumps straight to the handler at 0x22267c4, not into the table at 0x22266bc; the CFG walk finds no modeled edge targeting any of the 66 table words. U5 stays open.
- Standing rules applied, not re-verified here: table-header labels par 10 = parameters, par 11 = fields, stride 12, and the non-token block with 6,390 entries govern global-metadata.dat table parsing; no global-metadata table was parsed in this run (field offsets come from the .cs and the disassembly).
- U<n> ids are per-child and semantically unique within this child: each id denotes exactly one unknown, as in the prior contract.

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement covers the MoveNext inspection window only; sibling windows (ctor, SetStateMachine) were not recovered.
- The census metadata is copied verbatim, never re-typed; addresses cited here come from the capstone disassembly of the fresh .so or from the census/table records quoted verbatim.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. Proposed verdict: **accept**. The child stays pending in the queue.
