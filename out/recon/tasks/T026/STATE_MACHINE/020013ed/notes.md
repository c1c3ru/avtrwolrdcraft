# Notes — T026/STATE_MACHINE/020013ed

- Machine: `<StartTestAsync>d__12` — Reconcile lifecycle PWC.QA.RTA.RTALevelsTester::<StartTestAsync>d__12
- Owner: `PWC.QA.RTA.RTALevelsTester` (type_definition_index 5099, type_token 0x020013ed)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425, fragment T026 rev 2289-2425 (SHA `54c246614c2f88de...`, counts 353/0/97/0/0/450). Base viva verificada pelo coordenador em 2026-12-23 05:29: main indice rev 2425, fragmento T026 vivo rev 2289-2425. Sem deriva desde o merge da PR #299.

## DiffableCs evidence (fresh from main, re-verified)

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTALevelsTester.cs` — 11284 bytes, blob `0db6b51e6d63acf0dc07b6182f4c9205bdd04965`, verified against main (blob SHA recomputed from the downloaded bytes and matched against the GitHub API contents record; SHA-256 `0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8`). Byte-identical to the batch-22 owner.cs (SHA-256 0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8).
- Machine struct: lines 115-140. Declaration: `private struct <StartTestAsync>d__12 : IAsyncStateMachine`. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncTaskMethodBuilder<List`1<RTAErrorData>> <>t__builder; //Field offset: 0x8`
  - `public Dictionary<LevelWorldType, List`1<LevelType>> levelsToTest; //Field offset: 0x20`
  - `public bool runWithSwitchers; //Field offset: 0x28`
  - `private Stopwatch <stopWatch>5__2; //Field offset: 0x30`
  - `private string <name>5__3; //Field offset: 0x38`
  - `private string <directory>5__4; //Field offset: 0x40`
  - `private RTALogger <logger>5__5; //Field offset: 0x48`
  - `private List<LevelType> <levelsToTestList>5__6; //Field offset: 0x50`
  - `private List<RTAErrorData> <failedWorldNameWithErrors>5__7; //Field offset: 0x58`
  - `private TaskAwaiter <>u__1; //Field offset: 0x60`
  - `private TaskAwaiter<List`1<RTAErrorData>> <>u__2; //Field offset: 0x68`
  - `private TaskAwaiter<String> <>u__3; //Field offset: 0x70`
  - `private TaskAwaiter<Dictionary`2<LevelWorldType, List`1<LevelType>>> <>u__4; //Field offset: 0x78`
  - `private int <i>5__8; //Field offset: 0x80`
  - `private string <worldName>5__9; //Field offset: 0x88`
  - `private TaskAwaiter<List`1<String>> <>u__5; //Field offset: 0x90`
- Async link: `[AsyncStateMachine(typeof(<StartTestAsync>d__12))]` at line 265; declaring method (line 266): `public static Task<List`1<RTAErrorData>> StartTestAsync(Dictionary<LevelWorldType, List`1<LevelType>> levelsToTest = null, bool runWithSwitchers = true) { }`.
- MoveNext: line 135 — `private override void MoveNext() { }` (empty stub in DiffableCs output).
- SetStateMachine: line 138 (declaration; the `[DebuggerHidden]` attribute is on line 137).

## Mechanical re-measurement (fresh libil2cpp.so, this lote)

- Fresh `libil2cpp.so` (SHA `b63661fa60c23ebe...`, 74680624 bytes, from `il2cpp_in/libil2cpp.so` on main). MoveNext window sliced at file_offset 0x220057c (vaddr minus the delta re-derived below): window SHA `564483869398e8b5...` equals the census inspection SHA and the prior census.bin — the bytes the prior measured are the bytes on main now.
- Capstone 5.0.7 (AArch64, base = MoveNext vaddr): 1802 linear instructions, of which 1587 are the census reachable set; 215 linear-only instructions. Calls: 331 BL/BLR linear vs 324 census calls — all 324 census calls found in the linear disassembly (site+target for immediate BL, site for the 0 BLR). Linear-only call sites (real instructions outside the census reachable set, enumerated mechanically from the fresh disassembly, not inherited): 0x2205854 -> 0x3f939e0; 0x220585c -> 0x3f939f0; 0x2205d88 -> 0x3f939e0; 0x2205d90 -> 0x3f939f0; 0x2205db8 -> 0x29c0b1c; 0x22060d4 -> 0x3f939f0; 0x2206180 -> 0x1914dc0. They are recorded, not used as evidence; their targets remain uncharacterized.
- Indirect BLR sites: none.
- Strict counts from the census edges (fallthrough 1559, taken 145, BR 1, RET 1): taken 145, RET 1 (site 0x2205fd0), RET never counted as taken; all taken targets inside the window: True.
- Dispatch re-measured from the fresh disassembly (cmp + b.cond variant): state in w11 (machine register x19), `w11, #6` at 0x2204978, `b.hi` at 0x220497c to 0x2204ea4; the jump table resolves 7 states (see result.json gate_mechanical.jump_table).
- file_offset: delta 0x4000 re-derived from this child's own census metadata_targets (68 targets, all delta 0x4000); ELF PT_LOAD cross-check agrees: True. MoveNext file_offset 0x220057c. Every call file_offset in the prior result.json was re-checked against target minus this delta (0 mismatches).
- Cited-address gate over the prior result.json + notes.md (570 addresses checked): 0 failures. Method tokens, file_offset citations and adrp page operands are classified, not counted as instruction addresses.
- Jump table re-read from the fresh .so (file_offset 0xb56642, 7 uint16 entries 0x0, 0x157, 0x3b, 0xa7, 0x35, 0x163, 0x16b): targets 0x2204998, 0x2204ef4, 0x2204a84, 0x2204c34, 0x2204a6c, 0x2204f24, 0x2204f44 — entries, targets and first instructions all equal the prior record; all 7 targets are real instructions whose first instruction loads the awaiter field matching the .cs offsets.

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- The re-measurement re-verifies the prior census against the fresh .so; it does not extend the census reachable set or name unidentified call targets.
- No `file_offset`, `calls[]` or crosscheck value in this package is copied from a global delta: the delta is re-derived per child from its own census metadata_targets and cross-checked against the ELF program headers.

## Prior work (batch-22) + independent review

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent review (`batch-20-24/review/review_batch-22.json`): verdict **partial**; final tally for the batch: 6 accept / 14 partial — this child is one of the 14 partials. The batch-22 package was NOT sent to GitHub, so the child is still pending in the queue with no attempts, as the shard states.
- Prior verdict reason, verbatim from `prior-batch-22/020013ed/result.json`: "MoveNext calls game code outside QA scope: BL at 0x2204ee8 and 0x2205294 target 0x1cb12f8 (PazuCore.WindowManager.HideClickBlocker, x2) and BL at 0x2204d88 targets 0x209a8f8 (PWC.UGC.UGCManager.ToggleEditMode) — all census metadata_targets, confirmed by independent capstone disassembly of the verified .bin. A required-scope dependency is therefore hidden behind the recorded QA/automation exclusion. It also awaits sibling child 020013ec (GetAllLevelsToTestAsync, itself partial) and calls TestWorldByNameAndGetErrorsAsync_Internal (another T026 machine). hidden_dependency_proof is NOT PROVEN; the exclusion record cannot be accepted as done. The child stays pending, documented."
- Review verdict reason, verbatim from `review_batch-22.json`: "6 uncharacterized direct BL targets remain after probing all 11; jump table is resolved 7/7 and is not the ground."
- Review checks, verbatim: {"calls": "worker missed 7 extra BLs (PLT stubs + 0x29c0b1c x2) in the unreachable region. Verdict unaffected.", "evidence_sha": "census.json == spec SHA; census.bin SHA == census inspection.sha256; owner .cs byte-identical", "file_offset": "delta 0x4000 re-derived from own census (68 metadata_targets)", "instructions": "linear window has 215 extra instructions beyond census reachable", "jump_table": "br x9 at 0x2204994 — jump table resolved 7/7 state targets, all real instructions (ldr awaiter-field loads); table bytes at file_offset 0xb56642 verified against the .so (entries [0, 343, 59, 167, 53, 355, 363]) and state_targets == base + entry*4 verified.", "named_callees": "HideClickBlocker / ToggleEditMode QA->game (not the ground)", "p1_p6": "P1: named callees classified. P2 FAILS: 6 uncharacterized targets. P3: no BLR in the machine window itself. P4-P6: clean.", "taken_strict": "verified", "unresolved_targets": "11 targets probed: 0x23f7610/0x23fe6b0 (await-suspension shape family, +0x307bb04 leg — characterizable by P2(ii) shape); 0x2509300/0x250b264 (728/736 bytes, BLR x8 — NOT); 0x2513248 (calls 0x317cbc0/0x318535c — NOT); 0x29c0b20 (calls 0x29c0bb8 — NOT); 0x2cf12b4 (-> 0x29c0ae0 — NOT); 0x2cf1e18 (BLR x9 — NOT); 0x28b18e0 (16-byte trivial accessor: ldr w8,[x0,#0x20]; ldr w9,[x0,#0x28]; sub w0,w8,w9; ret — characterizable); 0x29c0b1c (4-byte ret stub — characterizable); 0x2b2db6c (136 bytes, runtime helpers only — characterizable by P2(iii)). 6 remain uncharacterized."}
- Prior census: bounded_flow_only; 1587 reachable instructions; 324 calls; 68 metadata_targets in the own census (delta 0x4000).
- Full prior package carried verbatim in `prior-batch-22/020013ed/` (files and SHA-256 in `result.json`, section `prior_work.files_batch22`) and the reviewer re-run census in `prior-fresh22/020013ed/` (files in `prior_work.files_fresh22`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work check (other batches)

- batch-02: no child directory for this id.
- batch-03: no child directory for this id.
- batch-04: no child directory for this id.
- batch-25: no child directory for this id.
- batch-26: no child directory for this id.
- batch-27: no child directory for this id.
- batch-20-24/batch-20: no child directory for this id.
- batch-20-24/batch-21: no child directory for this id.
- batch-20-24/batch-23: no child directory for this id.
- batch-20-24/batch-24: no child directory for this id.
- The only prior executed work is batch-22, cited above, plus the independent review and its fresh22 census re-run.

## Divergences (measured in this lote, not inherited)

- **Independent-review file labels this child with a different machine/owner.**
  - review_label: <HideClickBlocker/ToggleEditMode>d__? (RTAPanelUIHandler, async)
  - queue_and_census: <StartTestAsync>d__12 / PWC.QA.RTA.RTALevelsTester
  - recorded_as: The review's checks themselves match this child (call counts, named callees and delta counts agree with this child's own census), so the verdict attaches to this child; the label is a mislabel in the review file, recorded here and not corrected there.
- **Independent review: worker-missed inventory in the prior record.**
  - review_text_verbatim: 020013ed: worker missed 7 extra BLs (PLT stubs + 0x29c0b1c x2) in the unreachable region. Verdict unaffected.
  - recorded_as: Carried verbatim from review_batch-22.json; the linear-only call sites are now enumerated mechanically in this package's gate section (see gate_mechanical.linear_only_calls), still uncharacterized.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U6) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Hidden required dependencies: this QA machine toggles the game's click-blocker UI overlay and the game's UGC edit mode. Whether the exclusion still holds for a QA machine that drives game UI and UGC mode, and what those contracts are, is unresolved.
  - Evidence: Census flow.calls + capstone disassembly: BL sites 0x2204ee8 and 0x2205294 target 0x1cb12f8 (PazuCore.WindowManager.HideClickBlocker, token 0x060010f5, def idx 4340); BL site 0x2204d88 targets 0x209a8f8 (PWC.UGC.UGCManager.ToggleEditMode, token 0x06005b0c, def idx 23307). Owner .cs never mentions HideClickBlocker or ToggleEditMode.
  - What would resolve it: A scope ruling on QA machines that call game UI/UGC helpers, plus the WindowManager.HideClickBlocker and UGCManager.ToggleEditMode contracts (game scope), then a re-check of this exclusion record against them.
- **U2** — Dependency unknowns T022, T023, T024, T025 — T024 is pending/unreconciled and T025 is partial (parent acceptance blockers); T022/T023 not examined here. Final certification depends on them.
  - Evidence: Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; attempts=[], review=null. No T022-T025 record was examined in this run.
  - What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish.
- **U3** — Complete MoveNext body — what lies past 0x22061a4, the full extent of each state's handler, and whether the 215 non-reachable linear instructions are dead code or missed flow.
  - Evidence: Census inspection: start 0x220457c, exclusive_stop 0x22061a4 == next_metadata_start, bytes 7208, capped false, complete_body_proven false. 215 linearly disassembled instructions are not in the census reachable set; the 7 jump-table resume entries are among the missing. Last window instruction is 0x22061a0 b #0x2205dc0 (backward branch).
  - What would resolve it: Disassembly past next_metadata_start with a proven body extent, plus a reachability re-check that follows the resolved jump-table targets.
- **U4** — Per-state behavior after the resume entry: await order, GetResult handling, completion/error/cancel behavior, and which awaiter resumes which state beyond the entry load. No state values or transitions are claimed.
  - Evidence: Jump-table dispatch resolved (see jump_table_resolved): 7 states, each resume entry loads one awaiter field (<>u__1 states 0/2/4, <>u__2 state 1, <>u__3 state 3, <>u__4 state 5, <>u__5 state 6). Census assumptions still say state dispatch/yield/field semantics have not been recovered by the graph extraction; the resume blocks after each ldr were not analyzed.
  - What would resolve it: Resolution of U3 plus awaiter/state-field analysis of each state's handler block starting at the 7 resolved targets.
- **U5** — Exception behavior: which callees throw or never return, and what happens to the async task on failure.
  - Evidence: Census flow: exception_edges_recovered false; every call carries exceptions 'not modeled' and returns 'assumed for local fallthrough only'.
  - What would resolve it: Exception-edge recovery for the full body (requires the exception table / metadata_methods.jsonl, currently 404 on main).
- **U6** — Entry/factory — who calls this public entry, when, and whether any scheduler ever drives this machine; and why its MoveNext re-enters its own entry wrapper. The start function alone does not certify async execution.
  - Evidence: Start function lines 265-266 carries [AsyncStateMachine]; body empty in Cpp2IL; no caller of StartTestAsync is visible in RTALevelsTester.cs (public static entry; callers would be in other files, e.g. the RTA panel UI). The machine's own MoveNext calls the StartTestAsync entry wrapper at 0x22049e4 (self-entry). No StartCoroutine mention in the file (grep 0).
  - What would resolve it: Call-site resolution for StartTestAsync across the codebase plus the driver/scheduler contract, and analysis of the self-entry call at 0x22049e4 in the full body.
- **U7** — Identity of the immediate-BL targets without metadata_targets — runtime thunks, type/method resolution helpers, or further game/QA calls. No claim is made about what they are.
  - Evidence: 324 reachable calls; 68 call entries carry census metadata_targets. The remaining immediate-BL targets have no metadata_target. metadata_methods.jsonl is 404 on main. No BLR in this window; the one BR (0x2204994) was resolved via the jump table in this run.
  - What would resolve it: metadata_methods.jsonl (SHA 7d6a73ce..., 404 on main, user PC/Drive only) mapping each target vaddr to a method, plus global-metadata.dat for type arguments.
- **U8** — QA boundary — the machine is QA-owned and is the top-level test driver, but it mutates game UI/UGC state and the filesystem, and it depends on sibling machines whose own exclusion reviews failed; the boundary is not clean for this machine.
  - Evidence: Owner is PWC.QA.RTA.RTALevelsTester (QA RTA tooling); the machine drives game UI (HideClickBlocker), game UGC edit mode (ToggleEditMode), deletes directories (System.IO.Directory.Delete, site 0x2204b18), and awaits sibling QA child 020013ec (partial) and another T026 machine.
  - What would resolve it: Resolution of U1, U6 and U7, plus the verdicts of sibling children 020013ec and the TestWorldByNameAndGetErrorsAsync_Internal machine: once every callee is identified, the boundary can be drawn from measured calls instead of namespace names.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U9: Global-coverage scope statement, not an unknown of this child: it states this record covers exactly one of the parent's machines, which bounds the record's scope rather than blocking this child's exclusion review. (Same justification sustained for group C in lote 27.)

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. Proposed verdict: **accept-partial** (the independent review adjudicates). The child stays pending in the queue.
- Proposed verdict reason: Package is faithful and the mechanical gate is clean, including the jump-table re-verification (7/7 state targets, all real instructions, first instructions matching the .cs awaiter offsets), but the prior record carries a review-flagged inventory gap that remains open: the independent review found further call sites in the census-unreachable region that the worker had not individually enumerated. This package now enumerates them mechanically from the fresh disassembly (sites listed in result.json), but they remain uncharacterized, so the exclusion review cannot close on this record.
