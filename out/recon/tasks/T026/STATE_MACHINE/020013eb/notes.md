# Notes — T026/STATE_MACHINE/020013eb

- Machine: `<GetAllCachedLevelTypesAsync>d__8` — Reconcile lifecycle PWC.QA.RTA.RTALevelsTester::<GetAllCachedLevelTypesAsync>d__8
- Owner: `PWC.QA.RTA.RTALevelsTester` (type_definition_index 5097, type_token 0x020013eb)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425, fragment T026 rev 2289-2425 (SHA `54c246614c2f88de...`, counts 353/0/97/0/0/450). Base viva verificada pelo coordenador em 2026-12-23 05:29: main indice rev 2425, fragmento T026 vivo rev 2289-2425. Sem deriva desde o merge da PR #299.

## DiffableCs evidence (fresh from main, re-verified)

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTALevelsTester.cs` — 11284 bytes, blob `0db6b51e6d63acf0dc07b6182f4c9205bdd04965`, verified against main (blob SHA recomputed from the downloaded bytes and matched against the GitHub API contents record; SHA-256 `0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8`). Byte-identical to the batch-22 owner.cs (SHA-256 0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8).
- Machine struct: lines 83-96. Declaration: `private struct <GetAllCachedLevelTypesAsync>d__8 : IAsyncStateMachine`. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncTaskMethodBuilder<List`1<LevelType>> <>t__builder; //Field offset: 0x8`
  - `private TaskAwaiter<String> <>u__1; //Field offset: 0x20`
  - `private IEnumerator<LevelWorldType> <>7__wrap1; //Field offset: 0x28`
  - `private LevelWorldType <worldType>5__3; //Field offset: 0x30`
- Async link: `[AsyncStateMachine(typeof(<GetAllCachedLevelTypesAsync>d__8))]` at line 259; declaring method (line 260): `public static Task<List`1<LevelType>> GetAllCachedLevelTypesAsync() { }`.
- MoveNext: line 91 — `private override void MoveNext() { }` (empty stub in DiffableCs output).
- SetStateMachine: line 94 (declaration; the `[DebuggerHidden]` attribute is on line 93).

## Mechanical re-measurement (fresh libil2cpp.so, this lote)

- Fresh `libil2cpp.so` (SHA `b63661fa60c23ebe...`, 74680624 bytes, from `il2cpp_in/libil2cpp.so` on main). MoveNext window sliced at file_offset 0x21fe208 (vaddr minus the delta re-derived below): window SHA `c6c0f239f7463dba...` equals the census inspection SHA and the prior census.bin — the bytes the prior measured are the bytes on main now.
- Capstone 5.0.7 (AArch64, base = MoveNext vaddr): 1500 linear instructions, of which 1330 are the census reachable set; 170 linear-only instructions. Calls: 238 BL/BLR linear vs 227 census calls — all 227 census calls found in the linear disassembly (site+target for immediate BL, site for the 8 BLR). Linear-only call sites (real instructions outside the census reachable set, enumerated mechanically from the fresh disassembly, not inherited): 0x2202e88 -> 0x3f939e0; 0x2202e90 -> 0x3f939f0; 0x2203160 -> 0x29b3a54; 0x22037fc -> 0x3f939f0; 0x22038b8 -> 0x3f939e0; 0x22038c4 -> 0x3f939f0; 0x22038f0 -> 0x1b88860; 0x2203934 -> 0x1b7ba44; 0x2203960 -> 0x1b88978; 0x2203974 -> 0x1914dc0. They are recorded, not used as evidence; their targets remain uncharacterized.
- Indirect BLR sites: 0x2202768, 0x2202f24, 0x2202f90, 0x2203328, 0x2203388, 0x220359c, 0x22035c4, 0x22036c4, 0x2203950.
- Strict counts from the census edges (fallthrough 1296, taken 166, RET 1): taken 166, RET 1 (site 0x2202984), RET never counted as taken; all taken targets inside the window: True.
- Dispatch re-measured from the fresh disassembly: `cbz w8, #0x2202588` at 0x22024e8 (state register w8, machine register x19) — state==0 branches to 0x2202588 (RESUME); the target's first instruction is `ldr x8, [x19, #0x20]`, loading the awaiter field. Fallthrough is the initial-entry path.
- file_offset: delta 0x4000 re-derived from this child's own census metadata_targets (23 targets, all delta 0x4000); ELF PT_LOAD cross-check agrees: True. MoveNext file_offset 0x21fe208. Every call file_offset in the prior result.json was re-checked against target minus this delta (0 mismatches).
- Cited-address gate over the prior result.json + notes.md (384 addresses checked): 0 failures. Method tokens, file_offset citations and adrp page operands are classified, not counted as instruction addresses.

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- The re-measurement re-verifies the prior census against the fresh .so; it does not extend the census reachable set or name unidentified call targets.
- No `file_offset`, `calls[]` or crosscheck value in this package is copied from a global delta: the delta is re-derived per child from its own census metadata_targets and cross-checked against the ELF program headers.

## Prior work (batch-22) + independent review

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent review (`batch-20-24/review/review_batch-22.json`): verdict **partial**; final tally for the batch: 6 accept / 14 partial — this child is one of the 14 partials. The batch-22 package was NOT sent to GitHub, so the child is still pending in the queue with no attempts, as the shard states.
- Prior verdict reason, verbatim from `prior-batch-22/020013eb/result.json`: "MoveNext calls game code outside QA scope: BL at 0x22025d8 targets 0x1cb12dc (PazuCore.WindowManager.ShowClickBlocker), BL at 0x2203668 targets 0x1cb12f8 (PazuCore.WindowManager.HideClickBlocker), and BL at 0x22033fc targets 0x206a798 (PWC.CoreExtensions.GetSceneName) — all census metadata_targets, confirmed by independent capstone disassembly of the verified .bin. A required-scope dependency is therefore hidden behind the recorded QA/automation exclusion. In addition, 8 reachable BLR x8 indirect calls have data-dependent targets that cannot be resolved statically here. hidden_dependency_proof is NOT PROVEN; the exclusion record cannot be accepted as done. The child stays pending, documented."
- Review verdict reason, verbatim from `review_batch-22.json`: "9 vtable BLR x8 dispatches (P3) plus many uncharacterized immediate-BL targets (P2)."
- Review checks, verbatim: {"blr": "9x BLR x8, vtable-slot dispatch shape (add x8,x8,x9,lsl #4; add x0,x8,#0x138; ldp x8,x1,[x0]; blr x8) at 0x2202768, 0x2202f24, 0x2202f90, 0x2203328, 0x2203388, 0x220359c, 0x22035c4, 0x22036c4, 0x2203950. P3 FAILS.", "calls": "worker records 8 BLR x8; linear disassembly shows 9 — the 9th at 0x2203950 sits in the census-unreachable (exception-handler) region. Worker also missed 11 extra BLs in that region (incl. PLT stubs 0x3f939e0/0x3f939f0 and 0x29b3a54). Verdict unaffected (partial on the 8 + uncharacterized targets).", "evidence_sha": "census.json == spec SHA; census.bin SHA == census inspection.sha256; owner .cs byte-identical", "file_offset": "delta 0x4000 re-derived from own census (23 metadata_targets)", "instructions": "linear window has 170 extra b-chain/handler-body instructions beyond census reachable", "named_callees": "WindowManager / CoreExtensions QA->game (not the ground)", "p1_p6": "P1: named callees classified. P2 FAILS: many uncharacterized targets. P3 FAILS: 9 virtual BLRs. P4-P6: clean.", "taken_strict": "verified; landing-pad b-chains disclosed", "unresolved_targets": "many uncharacterized immediate-BL targets probed: 0x25bb11c (588 bytes, calls 0x33659d0 + Unity), 0x251591c (calls 0x31805f4/0x318d1dc), 0x2508b68 (728 bytes, BLR x8), 0x2ca578c (924 bytes, BLR x8). Characterizable but not saving: 0x29b3a54 is a 4-byte ret stub (first instruction ret); 0x2b31650 calls only runtime helpers (P2(iii)); 0x23f71e0 is await-suspension shape (P2(ii))."}
- Prior census: bounded_flow_only; 1330 reachable instructions; 227 calls; 23 metadata_targets in the own census (delta 0x4000).
- Full prior package carried verbatim in `prior-batch-22/020013eb/` (files and SHA-256 in `result.json`, section `prior_work.files_batch22`) and the reviewer re-run census in `prior-fresh22/020013eb/` (files in `prior_work.files_fresh22`).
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
  - review_label: <Refresh>d__? (RTAPanelUIHandler, async; WindowManager/CoreExtensions)
  - queue_and_census: <GetAllCachedLevelTypesAsync>d__8 / PWC.QA.RTA.RTALevelsTester
  - recorded_as: The review's checks themselves match this child (call counts, named callees and delta counts agree with this child's own census), so the verdict attaches to this child; the label is a mislabel in the review file, recorded here and not corrected there.
- **Independent review: worker-missed inventory in the prior record.**
  - review_text_verbatim: 020013eb: worker records 8 BLR x8; linear disassembly shows 9 — the 9th at 0x2203950 sits in the census-unreachable (exception-handler) region. Worker also missed 11 extra BLs in that region (incl. PLT stubs 0x3f939e0/0x3f939f0 and 0x29b3a54). Verdict unaffected (partial on the 8 + uncharacterized targets).
  - recorded_as: Carried verbatim from review_batch-22.json; the linear-only call sites are now enumerated mechanically in this package's gate section (see gate_mechanical.linear_only_calls), still uncharacterized.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U6) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Hidden required dependencies: this QA machine toggles the game's click-blocker UI overlay (PazuCore.WindowManager) and reads game scene names (PWC.CoreExtensions). Whether the exclusion still holds for a QA machine that drives game UI, and what those contracts are, is unresolved.
  - Evidence: Census flow.calls + capstone disassembly: BL site 0x22025d8 targets 0x1cb12dc (PazuCore.WindowManager.ShowClickBlocker, token 0x060010f4, def idx 4339); BL site 0x2203668 targets 0x1cb12f8 (HideClickBlocker, token 0x060010f5, def idx 4340); BL site 0x22033fc targets 0x206a798 (PWC.CoreExtensions.GetSceneName, token 0x0600561e, def idx 22045). Owner .cs never mentions any of the three.
  - What would resolve it: A scope ruling on QA machines that call game UI/core helpers, plus the WindowManager.ShowClickBlocker/HideClickBlocker and CoreExtensions.GetSceneName contracts (game scope), then a re-check of this exclusion record against them.
- **U2** — Dependency unknowns T022, T023, T024, T025 — T024 is pending/unreconciled and T025 is partial (parent acceptance blockers); T022/T023 not examined here. Final certification depends on them.
  - Evidence: Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; attempts=[], review=null. No T022-T025 record was examined in this run.
  - What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish.
- **U3** — Complete MoveNext body — what lies past 0x2203978, and whether the 170 non-reachable linear instructions are dead code or missed flow.
  - Evidence: Census inspection: start 0x2202208, exclusive_stop 0x2203978 == next_metadata_start, bytes 6000, capped false, complete_body_proven false. 170 linearly disassembled instructions are not in the census reachable set (8 unreachable ranges, e.g. 0x22037b8-0x2203974).
  - What would resolve it: Disassembly past next_metadata_start with a proven body extent, plus a reachability re-check against the full body.
- **U4** — State dispatch, await order, completion/error/cancel behavior, and which awaiter resumes which state. No state values or transitions are claimed.
  - Evidence: Census assumptions: 'State dispatch/yield/field semantics have not been recovered by this graph extraction.' Async machine with TaskAwaiter<String> <>u__1 and IEnumerator<LevelWorldType> <>7__wrap1; awaits of LoadSceneAsync and TryMoveToWorld_Internal visible only as BL targets.
  - What would resolve it: Resolution of U3 plus awaiter/state-field analysis of the full MoveNext body.
- **U5** — Exception behavior: which callees throw or never return, and what happens to the async task on failure.
  - Evidence: Census flow: exception_edges_recovered false; every call carries exceptions 'not modeled' and returns 'assumed for local fallthrough only'.
  - What would resolve it: Exception-edge recovery for the full body (requires the exception table / metadata_methods.jsonl, currently 404 on main).
- **U6** — Entry/factory — who calls this public entry, when, and whether any scheduler ever drives this machine. The start function alone does not certify async execution.
  - Evidence: Start function lines 259-260 carries [AsyncStateMachine]; body empty in Cpp2IL; no caller of GetAllCachedLevelTypesAsync is visible in RTALevelsTester.cs (public static entry; callers would be in other files). No StartCoroutine mention in the file (grep 0).
  - What would resolve it: Call-site resolution for GetAllCachedLevelTypesAsync across the codebase plus the driver/scheduler contract.
- **U7** — Identity of the 8 indirect BLR x8 targets and of the immediate-BL targets without metadata_targets — runtime thunks, type/method resolution helpers, or further game/QA calls. No claim is made about what they are.
  - Evidence: 227 reachable calls; 23 call entries carry census metadata_targets. 8 reachable BLR x8 indirect calls (sites 0x2202768, 0x2202f24, 0x2202f90, 0x2203328, 0x2203388, 0x220359c, 0x22035c4, 0x22036c4) share a data-dependent dispatch shape (table + index, add x0, x8, #0x138; ldp x8, x1, [x0]; blr x8) with target null in the census. The remaining immediate-BL targets without metadata_targets are likewise unidentified. metadata_methods.jsonl is 404 on main; libil2cpp.so is in-repo at il2cpp_in/ but the table contents were not read in this run.
  - What would resolve it: metadata_methods.jsonl (SHA 7d6a73ce..., 404 on main, user PC/Drive only) mapping each target vaddr to a method, plus read-only resolution of the dispatch tables in il2cpp_in/libil2cpp.so (.rodata) for the BLR sites, plus global-metadata.dat for type arguments.
- **U8** — QA boundary — the machine is QA-owned, but it loads game scenes, enumerates game world types and drives game UI, so the QA/game boundary is not clean for this machine.
  - Evidence: Owner is PWC.QA.RTA.RTALevelsTester (QA RTA tooling); the machine enumerates level types by loading scenes and toggling the game click blocker.
  - What would resolve it: Resolution of U1 and U7: once every callee is identified, the boundary can be drawn from measured calls instead of namespace names.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U9: Global-coverage scope statement, not an unknown of this child: it states this record covers exactly one of the parent's machines, which bounds the record's scope rather than blocking this child's exclusion review. (Same justification sustained for group C in lote 27.)

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. Proposed verdict: **accept-partial** (the independent review adjudicates). The child stays pending in the queue.
- Proposed verdict reason: Package is faithful and the mechanical gate is clean, but the prior record carries review-flagged inventory gaps that remain open: the independent review found a 9th indirect call and further call sites in the census-unreachable region that the worker had not individually enumerated. This package now enumerates them mechanically from the fresh disassembly (sites listed in result.json), but they remain uncharacterized, so the exclusion review cannot close on this record.
