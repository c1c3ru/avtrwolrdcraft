# Notes — T026/STATE_MACHINE/02001401 (lote 29, Grupo B)

Machine: `<CacheStoreDataItems>d__10`, typedef 5119, token `0x02001401`, owner `PWC.QA.RTA.RTAStoreTester`. Base: index rev 2425, T026 rev 2289–2425 (SHA `54c246614c2f…`, counts 353/0/97/0/0/450); queue counts 743/11/175/20/1, total 950. Child state `pending`, disposition `excluded_reimplementation_scope_only`, dependencies `T022, T023, T024, T025`. Local work only: no GitHub write, no queue modification, no clone, no repo code executed.

**Proposed verdict: accept** — the batch-23 partial contract is confirmed by independent mechanical re-measurement from the fresh libil2cpp.so (see the gate below); the blocking set is carried in full with no silent narrowing; the claim stays `pending_candidate` and the child stays pending. Independent review adjudicates.

## Mechanical gate (this run)

- libil2cpp.so: 74,680,624 bytes, SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` (matches the expected SHA and the queue input_ref).
- MoveNext window 0x2226994..0x2227570 (3036 bytes): SHA-256 of the fresh .so bytes matches the census inspection.sha256: True; window bytes match the census .bin: True.
- Linear disassembly (capstone 5.0.7): 759 instructions; census reachable: 668; **CFG-reachable: 668** (gate set, BFS from the window entry over fallthrough + taken targets + resolved jump-table targets).
- CFG-reachable set equals the census reachable set exactly.
- Unreachable run in the window: 0x2227124..0x2227184 (25 words).
- Unreachable run in the window: 0x22271c8..0x22271e8 (9 words).
- Unreachable run in the window: 0x2227208..0x2227254 (20 words).
- Unreachable run in the window: 0x2227354..0x2227358 (2 words).
- Unreachable run in the window: 0x22273d0..0x2227450 (33 words).
- Unreachable run in the window: 0x222755c..0x2227560 (2 words).
- Strict taken count, CFG set: 94 (census taken: 94); only-in-CFG taken sites: ; only-in-census: . RET named separately, never counted as taken: 0x2227348 (1).
- Calls: window 137, CFG-reachable 131 (census: 131); mismatches vs census: []; extra fresh calls vs census: [{'site': '0x2227170', 'kind': 'BL', 'target': '0x3f939e0'}, {'site': '0x2227178', 'kind': 'BL', 'target': '0x3f939f0'}, {'site': '0x22271e0', 'kind': 'BL', 'target': '0x29bb8d0'}, {'site': '0x2227240', 'kind': 'BL', 'target': '0x3f939e0'}, {'site': '0x2227248', 'kind': 'BL', 'target': '0x3f939f0'}, {'site': '0x2227560', 'kind': 'BL', 'target': '0x3f939f0'}].
- Resolved BL sites (local metadata table): CFG 7 (7 distinct targets); unresolved BL sites: CFG 124, window 130 (33 distinct targets). Newly resolved in batch-29: .
- file_offset delta: 0x4000 (re-derived from this child's own census metadata_targets (7 pinned)). MoveNext file_offset: 0x2222994.
- Metadata table (local, SHA 7d6a73ce…): 120,743 lines, 110,407 entries with a vaddr; all 110,407 give delta 0x4000. Table vaddr range 0x1c51210..0x3f9323c; no entry with vaddr in (0x23dcc04, 0x31956a4).
- State dispatch re-measured (comparison chain, no jump table): 0x2226b8c ldr w26, [x19]; 0x2226b90 ldr x25, [x25, #0x950]; 0x2226b94 ldr x24, [x24, #0xce0]; 0x2226b98 cbz w26, #0x2226dbc.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAStoreTester.cs` — 10211 bytes, SHA `618880f563db7033…` (copied from the prior batch dir; SHA identical to the prior copy).
- Machine struct: lines 139-152: `private struct <CacheStoreDataItems>d__10 : IAsyncStateMachine`.
- Owner class: lines 3-280: `public static class RTAStoreTester`.
- Fields (line: text):
  - 141: `public int <>1__state; //Field offset: 0x0`
  - 142: `public AsyncTaskMethodBuilder <>t__builder; //Field offset: 0x8`
  - 143: `private <>c__DisplayClass10_0 <>8__1; //Field offset: 0x20`
  - 144: `private HashSet<Int32> <_cachedIndexes>5__2; //Field offset: 0x28`
  - 145: `private TaskAwaiter<Boolean> <>u__1; //Field offset: 0x30`
- MoveNext() line 147 (empty body in Cpp2IL); SetStateMachine() line 150.
- Start function: [AsyncStateMachine(typeof(<CacheStoreDataItems>d__10))] (line 262); `public static Task CacheStoreDataItems() { }` (line 263).
- Closure `<>c__DisplayClass10_0`: lines 55-65; lambda members: 61: internal void <CacheStoreDataItems>b__0() { }, 63: internal bool <CacheStoreDataItems>b__1() { }.
- StartCoroutine mentions in the owner file: 0; StopCoroutine: 0. No caller of the start function is visible in this file.
- What the .cs does NOT show: no MoveNext bytes, no state values, no yield order, no completion/error/cancel behavior, no Dispose/Current/Reset behavior, no factory/ctor bytes, no evidence that any code in the game ever runs this machine.

## Disassembly (flow, copied verbatim from the prior record unless marked batch-29)

- Entry prologue (0x2226994, sub sp, #0xe0) with static-init byte guards; state field read at [x19] (w26) with cbz to 0x2226dbc for state 0; the non-zero-state path constructs the <>c__DisplayClass10_0 closure (System.Object..ctor BL 0x2226bb4, System.Action..ctor BL 0x2226ce4) and then calls Game.Store.StoreManager.GetStoreData (BL 0x2226cf8) followed by RTATasksUtils.WaitUntilAsync (BL 0x2226d40); a long loop over the returned store data calls Item.IsRequireRealMoneyPurchase (BL 0x2226ff0) and filters items into the cached set; completion via AsyncTaskMethodBuilder.SetResult (BL 0x2227328) and RET at 0x2227348; exception path via AsyncTaskMethodBuilder.SetException (BL 0x222751c) with trailing BLs (0x222755c-0x222756c) and no RET after them. No semantic state values, yields or transitions are claimed: the census assumption states state dispatch/yield/field semantics were not recovered.

Resolved call targets in this run (site: name — file_offset basis in result.json):
- 0x2226bb4: System.Object..ctor (0x339a46c)
- 0x2226ce4: System.Action..ctor (0x32cd13c)
- 0x2226cf8: Game.Store.StoreManager.GetStoreData (0x1d6f538)
- 0x2226d40: PWC.QA.RTA.RTATasksUtils.WaitUntilAsync (0x22351c8)
- 0x2226ff0: Item.IsRequireRealMoneyPurchase (0x1d7b758)
- 0x2227328: System.Runtime.CompilerServices.AsyncTaskMethodBuilder.SetResult (0x32849c0)
- 0x222751c: System.Runtime.CompilerServices.AsyncTaskMethodBuilder.SetException (0x3284a64)
Unresolved BL targets, CFG set (33 distinct): 0x1914dc0, 0x1b88694, 0x1b886e8, 0x1b886fc, 0x1b8885c, 0x1b88970, 0x1b88978, 0x1b88980, 0x1b88dac, 0x1c4d150, 0x24cf89c, 0x25c1828, 0x29bb8d0, 0x29bb8d4, 0x29c0b1c, 0x29c0b20, 0x2b2b114, 0x2b531ec, 0x2b543f0, 0x2b5aab0, 0x2c5438c, 0x2c54c0c, 0x2ca41f8, 0x2cf044c, 0x2cf12b4, 0x2fc0e34, 0x2fc0e64, 0x2fda800, 0x30d7e38, 0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0.
Newly resolved in batch-29: none — the local metadata table names no target beyond the census pins for this child.

## file_offset

- Delta 0x4000: re-derived from this child's own census metadata_targets (7 pinned).
- MoveNext: vaddr 0x2226994 → file_offset 0x2222994.
- calls[] file_offset policy: verbatim from census metadata_targets where pinned; verbatim from the local metadata table where newly resolved in batch-29; derived by the delta (flagged as derived) otherwise; BLR has file_offset null (indirect call, no target). Each calls[] entry carries a `cfg_reachable` flag (whether its site is in the CFG-reachable gate set).

## Prior work (batch-23, carried verbatim)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12. Verdict: **partial**.
- Verdict reason, verbatim from `prior-batch-23/02001401/result.json`: "Check (a) affirmatively fails: the named callees reach the game's live store system — Game.Store.StoreManager.GetStoreData (0x2226cf8) reads the store catalog and Item.IsRequireRealMoneyPurchase (0x2226ff0) classifies items — so this machine caches live game store data, not only QA harness state. The closure also holds a game StoreData object. In addition, 124 of 131 call sites (33 distinct targets, including managed-range addresses 0x24cf89c, 0x25c1828, 0x29bb8d0/0x29bb8d4, 0x29c0b1c/0x29c0b20, 0x2b2b114, 0x2b531ec, 0x2b543f0, 0x2b5aab0, 0x2c5438c, 0x2c54c0c, 0x2ca41f8, 0x2cf044c, 0x2cf12b4, 0x2fc0e34, 0x2fc0e64, 0x2fda800, 0x30d7e38) have no metadata target and cannot be identified without metadata_methods.jsonl. The recorded exclusion matches the owner class nominally (PWC.QA.RTA), but hidden_dependency_proof is NOT PROVEN; the child stays pending, documented."
- Prior census: bounded_flow_only, reachable 668 instructions, 131 call sites, 7 metadata_targets; inspection window 0x2226994..0x2227570, 3036 bytes, SHA `8daf47ad9734de6d…`, complete_body_proven False.
- Full prior package carried verbatim in `prior-batch-23/02001401/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

### Discrepancy (recorded, NOT corrected)

- The live T026 record for this child says `attempts=[]`, `review=null`, state `pending` — but executed batch-23 work exists (base main 5b583264, queue rev 2210, 2026-12-12) and was never imported into the queue. The same discrepancy was recorded for lotes 27/28 (batches 4/20/21/22 never imported). This run records it and does NOT correct it: importing prior work into the queue is the coordinator's decision.

## Blocking unknowns

The blocking set is the prior contract's full unknown set, carried verbatim. The scheduler unknown (U2) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity of the 124 unnamed call sites (33 distinct targets), in particular the managed-range targets 0x24cf89c, 0x25c1828, 0x29bb8d0, 0x29bb8d4, 0x29c0b1c, 0x29c0b20, 0x2b2b114, 0x2b531ec, 0x2b543f0, 0x2b5aab0, 0x2c5438c, 0x2c54c0c, 0x2ca41f8, 0x2cf044c, 0x2cf12b4, 0x2fc0e34, 0x2fc0e64, 0x2fda800, 0x30d7e38 — whether any of them is game code beyond the StoreManager/Item calls already identified (the 0x29bb8d0/0x29bb8d4 and 0x29c0b1c/0x29c0b20 pairs, 4 bytes apart, look like related accessors of one game type).
  Evidence: Census calls list (verified against the independent capstone sweep: all 131 BL sites confirmed): 124 sites have metadata_targets []. The named StoreManager/Item calls prove that at least some callees in this window are game store code; the unnamed managed-range targets cannot be excluded from being game code either. Batch-29 update: the window holds 130 unnamed BL sites (124 CFG-reachable + 6 in the unentered regions); distinct unnamed targets stay 33.
  What would resolve it: metadata_methods.jsonl (SHA 7d6a73ce…) mapping these vaddrs to methods, or read-only disassembly of the targets in il2cpp_in/libil2cpp.so at file_offset vaddr-0x4000.
- **U2** (scheduler unknown) — Who drives this machine: the caller of the public static CacheStoreDataItems, and what awaits its returned Task.
  Evidence: No caller of CacheStoreDataItems is visible in RTAStoreTester.cs (Cpp2IL bodies are empty). The sibling StartTestAsync (lines 271-272) is a plausible QA-side caller by name and flow, but the call is not visible. No StartCoroutine mention exists in the owner file (grep: 0).
  What would resolve it: A native cross-reference search for callers of the CacheStoreDataItems wrapper, or source-level call-site evidence; then confirmation the caller is QA-only.
- **U3** — Whether the live-store dependence (StoreManager.GetStoreData, Item.IsRequireRealMoneyPurchase, StoreData closure, cached indexes) makes this machine a required dependency of the reimplementation — i.e. whether reimplementing the store needs this caching step — or whether the cached data is only a QA fixture that the reimplementation can drop.
  Evidence: Named calls at 0x2226cf8 (Game.Store.StoreManager.GetStoreData) and 0x2226ff0 (Item.IsRequireRealMoneyPurchase); closure field storeData StoreData (line 57); field <_cachedIndexes>5__2 HashSet<Int32> (line 144). The machine's whole function is to snapshot live store data for the tests.
  What would resolve it: The T024/T025 reconciliation and the parent scope decision on QA machines that snapshot live game state; a semantic contract of what the cached store data is used for (StartTestAsync filtering) would be needed to judge substitutability.
- **U4** — Dependencies T022, T023, T024, T025 — all four are state pending in the queue (rev 2210); none was examined in this run. The final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.
  Evidence: Queue record (tasks_main.json rev 2210, SHA c1c36dfa…): this child lists T022, T023, T024, T025 as dependencies; attempts [], review null. Parent acceptance lists T024 and T025 as blockers.
  What would resolve it: Reconciliation/acceptance of T022-T025 under the parent T026 plan, then a re-check of this record against what they establish (especially the method mapping U1 and any scheduler semantics).
- **U5** — Dispatch and content of the 6 not-reachable regions (91 words): whether they are switch/jump-table data, handler code blocks, or data; how they are entered; and the full exception edges (exception_edges_recovered false, complete_body_proven false).
  Evidence: Census: unknown_control [], exception_edges_recovered false, complete_body_proven false. Capstone sweep: no br/blr in the window; the regions do not decode as a uniform branch table (scattered/nonsense targets as b-instructions, including negative addresses; the regions contain mov instructions). Taken edges enter the regions at 0x2227188, 0x2227198, 0x2227388, 0x2227454 and 0x2227474, so at least some of the words are code — but which words, and via what dispatch, is not established. Batch-29 update: the CFG walk from the fresh .so confirms the 6 regions (91 words) are entered by NO modeled edge (no `br` in the window), but they ARE code, not data: region 1 opens with 14 identical `b #0x222715c` (a switch-style branch table) and the regions hold 6 BL sites (0x2227170/0x2227178/0x22271e0/0x2227240/0x2227248/0x2227560, targets 0x3f939e0, 0x3f939f0, 0x29bb8d0) plus a second branch table in region 4 (22 identical `b #0x2227428`). The window holds 137 BL sites, 6 more than the 131 CFG-reachable calls the census counts.
  What would resolve it: The .rodata-table method used for child 020013fe (locate the dispatch instruction and its table in il2cpp_in/libil2cpp.so) once a dispatch instruction for these regions is identified, plus the exception-handling metadata.
- **U6** — Entry/factory/ctor — how the state machine struct is created and what initial state it starts in; the async builder setup before MoveNext runs.
  Evidence: Start function body empty in Cpp2IL (lines 262-263); no factory/ctor/wrapper bytes exist locally; the MoveNext prologue reads the state field at [x19] offset 0x0 and branches on it (state 0 -> 0x2226dbc), but the initial-state value is not measured.
  What would resolve it: The start-function wrapper bytes (factory/builder setup) and the ctor window, once recoverable.
- **U7** — QA boundary/timing — whether this machine ever runs in the shipped game, on what trigger, and what happens on stop/host destruction; whether the RTA store tests are reachable in the shipped build or only in a QA build; whether the cached store data is ever read by game code.
  Evidence: Owner class is a public static class in namespace PWC.QA.RTA (QA/RTA tooling); the machine is an async Task state machine, not a Unity coroutine; CacheStoreDataItems() is a public static entry point, so in principle any caller could drive it; no runtime observation exists in this run.
  What would resolve it: Build/panel reachability evidence for the RTA tests plus runtime observation; out of scope for this static child.
- **U8** — Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
  Evidence: Parent T026 scope: 449 children; this verdict covers 02001401 only.
  What would resolve it: Per-child verdicts/contracts for the remaining children plus the discovery round for events/closures (parent T026 scope, not this child).

Excluded from `blocking_unknowns[]`: none. No prior unknown id was removed; fe U5, 01 U1/U5, 10 U6 and 11 U6/U7 had evidence updates from batch-29 measurement, with their ids and blocking status unchanged (11 U6's unknown text was narrowed to remove the now-resolved dispatch-mapping clause, and 11 U7's to remove the now-resolved post-RET clause; the ids and blocking status are unchanged).

## New findings and divergences in batch-29

- Spec staleness (as recorded by batch-23): the spec lists `out/recon/il2cpp/libil2cpp.so` as 404/not versioned; the old path is 404 but the file is present at `il2cpp_in/libil2cpp.so` (SHA b63661fa…). It does not change the verdict: the .so alone cannot name BL targets (that needs the metadata table, now local) or the Task producer.
- Unentered regions hold code: region 1 opens with 14 identical `b #0x222715c` (a switch-style branch table), region 4 holds 22 identical `b #0x2227428`, and the regions hold 6 BL sites (targets 0x3f939e0, 0x3f939f0, 0x29bb8d0). The window BL total is 137 vs the census 131; the CFG-reachable call count is unchanged at 131. U5 and U1 updated; both stay open.
- Dispatch direction re-measured: `ldr w26, [x19]` (0x2226b8c); `cbz w26, #0x2226dbc` — state==0 goes to the resume block at 0x2226dbc (loads awaiter [x19, #0x30], sets state -1); the non-zero path (including initial -1) builds the closure and calls GetStoreData. The await at 0x2226d74 writes state 0 (`str wzr, [x19]`) before storing the awaiter, consistent with the cbz direction.
- Standing rules applied, not re-verified here: table-header labels par 10 = parameters, par 11 = fields, stride 12, and the non-token block with 6,390 entries govern global-metadata.dat table parsing; no global-metadata table was parsed in this run (field offsets come from the .cs and the disassembly).
- U<n> ids are per-child and semantically unique within this child: each id denotes exactly one unknown, as in the prior contract.

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement covers the MoveNext inspection window only; sibling windows (ctor, SetStateMachine) were not recovered.
- The census metadata is copied verbatim, never re-typed; addresses cited here come from the capstone disassembly of the fresh .so or from the census/table records quoted verbatim.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. Proposed verdict: **accept**. The child stays pending in the queue.
