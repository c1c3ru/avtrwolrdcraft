# Notes — T026/STATE_MACHINE/020013ec

- Machine: `<GetAllLevelsToTestAsync>d__10` — Reconcile lifecycle PWC.QA.RTA.RTALevelsTester::<GetAllLevelsToTestAsync>d__10
- Owner: `PWC.QA.RTA.RTALevelsTester` (type_definition_index 5098, type_token 0x020013ec)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425, fragment T026 rev 2289-2425 (SHA `54c246614c2f88de...`, counts 353/0/97/0/0/450). Base viva verificada pelo coordenador em 2026-12-23 05:29: main indice rev 2425, fragmento T026 vivo rev 2289-2425. Sem deriva desde o merge da PR #299.

## DiffableCs evidence (fresh from main, re-verified)

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTALevelsTester.cs` — 11284 bytes, blob `0db6b51e6d63acf0dc07b6182f4c9205bdd04965`, verified against main (blob SHA recomputed from the downloaded bytes and matched against the GitHub API contents record; SHA-256 `0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8`). Byte-identical to the batch-22 owner.cs (SHA-256 0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8).
- Machine struct: lines 99-112. Declaration: `private struct <GetAllLevelsToTestAsync>d__10 : IAsyncStateMachine`. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncTaskMethodBuilder<Dictionary`2<LevelWorldType, List`1<LevelType>>> <>t__builder; //Field offset: 0x8`
  - `public int count; //Field offset: 0x20`
  - `public int startIndex; //Field offset: 0x24`
  - `private TaskAwaiter<List`1<LevelType>> <>u__1; //Field offset: 0x28`
- Async link: `[AsyncStateMachine(typeof(<GetAllLevelsToTestAsync>d__10))]` at line 262; declaring method (line 263): `public static Task<Dictionary`2<LevelWorldType, List`1<LevelType>>> GetAllLevelsToTestAsync(int startIndex = 0, int count = -1) { }`.
- MoveNext: line 107 — `private override void MoveNext() { }` (empty stub in DiffableCs output).
- SetStateMachine: line 110 (declaration; the `[DebuggerHidden]` attribute is on line 109).

## Mechanical re-measurement (fresh libil2cpp.so, this lote)

- Fresh `libil2cpp.so` (SHA `b63661fa60c23ebe...`, 74680624 bytes, from `il2cpp_in/libil2cpp.so` on main). MoveNext window sliced at file_offset 0x21ff9f4 (vaddr minus the delta re-derived below): window SHA `c1b7714a19cbedce...` equals the census inspection SHA and the prior census.bin — the bytes the prior measured are the bytes on main now.
- Capstone 5.0.7 (AArch64, base = MoveNext vaddr): 707 linear instructions, of which 642 are the census reachable set; 65 linear-only instructions. Calls: 133 BL/BLR linear vs 130 census calls — all 130 census calls found in the linear disassembly (site+target for immediate BL, site for the 0 BLR). Linear-only call sites (real instructions outside the census reachable set, enumerated mechanically from the fresh disassembly, not inherited): 0x2204404 -> 0x3f939e0; 0x220440c -> 0x3f939f0; 0x22044f0 -> 0x3f939f0. They are recorded, not used as evidence; their targets remain uncharacterized.
- Indirect BLR sites: none.
- Strict counts from the census edges (fallthrough 631, taken 57, RET 1): taken 57, RET 1 (site 0x2203e18), RET never counted as taken; all taken targets inside the window: True.
- Dispatch re-measured from the fresh disassembly: `cbz w29, #0x2203cd0` at 0x2203c40 (state register w29, machine register x28) — state==0 branches to 0x2203cd0 (RESUME); the target's first instruction is `ldr x8, [x28, #0x28]`, loading the awaiter field. Fallthrough is the initial-entry path.
- file_offset: delta 0x4000 re-derived from this child's own census metadata_targets (18 targets, all delta 0x4000); ELF PT_LOAD cross-check agrees: True. MoveNext file_offset 0x21ff9f4. Every call file_offset in the prior result.json was re-checked against target minus this delta (0 mismatches).
- Cited-address gate over the prior result.json + notes.md (254 addresses checked): 0 failures. Method tokens, file_offset citations and adrp page operands are classified, not counted as instruction addresses.

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- The re-measurement re-verifies the prior census against the fresh .so; it does not extend the census reachable set or name unidentified call targets.
- No `file_offset`, `calls[]` or crosscheck value in this package is copied from a global delta: the delta is re-derived per child from its own census metadata_targets and cross-checked against the ELF program headers.

## Prior work (batch-22) + independent review

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent review (`batch-20-24/review/review_batch-22.json`): verdict **partial**; final tally for the batch: 6 accept / 14 partial — this child is one of the 14 partials. The batch-22 package was NOT sent to GitHub, so the child is still pending in the queue with no attempts, as the shard states.
- Prior verdict reason, verbatim from `prior-batch-22/020013ec/result.json`: "MoveNext calls game code outside QA scope: BL at 0x2203fc4 targets 0x223d73c (PWC.Game.Level.LevelTypeToWorldTypeMap.GetDictionary) and BL at 0x2204080, 0x22040ec and 0x220422c target 0x206a798 (PWC.CoreExtensions.GetSceneName, x3) — all census metadata_targets, confirmed by independent capstone disassembly of the verified .bin. A required-scope dependency is therefore hidden behind the recorded QA/automation exclusion, so hidden_dependency_proof is NOT PROVEN and the exclusion record cannot be accepted as done. The child stays pending, documented."
- Review verdict reason, verbatim from `review_batch-22.json`: "12+ uncharacterized direct BL targets remain after probing all 14; the named GetDictionary/GetSceneName reads are not the ground."
- Review checks, verbatim: {"calls": "worker missed 3 extra BLs (PLT stubs 0x3f939e0/0x3f939f0) in the unreachable region. Verdict unaffected.", "evidence_sha": "census.json == spec SHA; census.bin SHA == census inspection.sha256; owner .cs byte-identical", "file_offset": "delta 0x4000 re-derived from own census (18 metadata_targets)", "instructions": "linear window has 65 extra instructions beyond census reachable", "named_callees": "GetDictionary (PWC.Game.Level) / GetSceneName (PWC.CoreExtensions) QA->game reads (not the ground)", "p1_p6": "P1: named callees classified. P2 FAILS: 12+ uncharacterized targets after crediting the two characterizable ones. P3: no BLR in the machine window itself. P4-P6: clean.", "taken_strict": "verified", "unresolved_targets": "14 targets, ALL probed per-method to first RET; none characterizable as a whole set: substantial methods with uncharacterized callees and/or BLR (e.g. 0x28b1c30 BLR x8; 0x2ca578c 924 bytes, BLR x8; 0x2b5aab0 BLR x8; 0x28b00ac -> 0x28af084; 0x29bc28c; 0x2ca5fe0/0x2ca6b54/0x2ca6c2c; 0x25d6298; 0x28b1b90; 0x28b1e24 -> 0x28b22f8 uncharacterized; 0x28b0e50). Characterizable but not saving: 0x23f73fc is await-suspension shape (P2(ii)); 0x29bc288 is a 4-byte ret stub (first instruction ret)."}
- Prior census: bounded_flow_only; 642 reachable instructions; 130 calls; 18 metadata_targets in the own census (delta 0x4000).
- Full prior package carried verbatim in `prior-batch-22/020013ec/` (files and SHA-256 in `result.json`, section `prior_work.files_batch22`) and the reviewer re-run census in `prior-fresh22/020013ec/` (files in `prior_work.files_fresh22`).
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
  - review_label: <GetAllLevelsToTestAsync>d__? (RTAPanelUIHandler, async; GetDictionary/GetSceneName)
  - queue_and_census: <GetAllLevelsToTestAsync>d__10 / PWC.QA.RTA.RTALevelsTester
  - recorded_as: The review's checks themselves match this child (call counts, named callees and delta counts agree with this child's own census), so the verdict attaches to this child; the label is a mislabel in the review file, recorded here and not corrected there.
- **Independent review: worker-missed inventory in the prior record.**
  - review_text_verbatim: 020013ec: worker missed 3 extra BLs (PLT stubs 0x3f939e0/0x3f939f0) in the unreachable region. Verdict unaffected.
  - recorded_as: Carried verbatim from review_batch-22.json; the linear-only call sites are now enumerated mechanically in this package's gate section (see gate_mechanical.linear_only_calls), still uncharacterized.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U6) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Hidden required dependencies: this QA machine reads the game's level-to-world map and game scene names. Whether the exclusion still holds for a QA machine that reads game level data, and what those contracts are, is unresolved.
  - Evidence: Census flow.calls + capstone disassembly: BL site 0x2203fc4 targets 0x223d73c (PWC.Game.Level.LevelTypeToWorldTypeMap.GetDictionary, token 0x0600728e, def idx 29325); BL sites 0x2204080, 0x22040ec, 0x220422c target 0x206a798 (PWC.CoreExtensions.GetSceneName, token 0x0600561e, def idx 22045). Owner .cs never mentions GetDictionary or GetSceneName.
  - What would resolve it: A scope ruling on QA machines that read game level/world data, plus the LevelTypeToWorldTypeMap.GetDictionary and CoreExtensions.GetSceneName contracts (game scope), then a re-check of this exclusion record against them.
- **U2** — Dependency unknowns T022, T023, T024, T025 — T024 is pending/unreconciled and T025 is partial (parent acceptance blockers); T022/T023 not examined here. Final certification depends on them.
  - Evidence: Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; attempts=[], review=null. No T022-T025 record was examined in this run.
  - What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish.
- **U3** — Complete MoveNext body — what lies past 0x2204500, and whether the 65 non-reachable linear instructions are dead code or missed flow.
  - Evidence: Census inspection: start 0x22039f4, exclusive_stop 0x2204500 == next_metadata_start, bytes 2828, capped false, complete_body_proven false. 65 linearly disassembled instructions are not in the census reachable set.
  - What would resolve it: Disassembly past next_metadata_start with a proven body extent, plus a reachability re-check against the full body.
- **U4** — State dispatch, await order, completion/error/cancel behavior, and which awaiter resumes which state. No state values or transitions are claimed.
  - Evidence: Census assumptions: 'State dispatch/yield/field semantics have not been recovered by this graph extraction.' Async machine with TaskAwaiter<List`1<LevelType>> <>u__1; the await of GetAllCachedLevelTypesAsync is visible only as a BL target.
  - What would resolve it: Resolution of U3 plus awaiter/state-field analysis of the full MoveNext body.
- **U5** — Exception behavior: which callees throw or never return, and what happens to the async task on failure.
  - Evidence: Census flow: exception_edges_recovered false; every call carries exceptions 'not modeled' and returns 'assumed for local fallthrough only'.
  - What would resolve it: Exception-edge recovery for the full body (requires the exception table / metadata_methods.jsonl, currently 404 on main).
- **U6** — Entry/factory — who calls this public entry, when, and whether any scheduler ever drives this machine. The start function alone does not certify async execution.
  - Evidence: Start function lines 262-263 carries [AsyncStateMachine]; body empty in Cpp2IL; no caller of GetAllLevelsToTestAsync is visible in RTALevelsTester.cs (public static entry; callers would be in other files, e.g. StartTestAsync's machine, child 020013ed). No StartCoroutine mention in the file (grep 0).
  - What would resolve it: Call-site resolution for GetAllLevelsToTestAsync across the codebase (notably the StartTestAsync machine, child 020013ed) plus the driver/scheduler contract.
- **U7** — Identity of the immediate-BL targets without metadata_targets — runtime thunks, type/method resolution helpers, or further game/QA calls. No claim is made about what they are.
  - Evidence: 130 reachable calls; 18 call entries carry census metadata_targets. The remaining immediate-BL targets have no metadata_target. metadata_methods.jsonl is 404 on main. No BLR in this window.
  - What would resolve it: metadata_methods.jsonl (SHA 7d6a73ce..., 404 on main, user PC/Drive only) mapping each target vaddr to a method, plus global-metadata.dat for type arguments.
- **U8** — QA boundary — the machine is QA-owned and QA-driven, but it reads the game's level-to-world map and scene names, and it depends on a sibling QA machine whose own exclusion review failed; the boundary is not clean for this machine.
  - Evidence: Owner is PWC.QA.RTA.RTALevelsTester (QA RTA tooling); the machine awaits sibling QA child 020013eb (itself partial) and reads game level/world data.
  - What would resolve it: Resolution of U1, U6 and U7, plus the verdict of sibling child 020013eb: once every callee is identified, the boundary can be drawn from measured calls instead of namespace names.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U9: Global-coverage scope statement, not an unknown of this child: it states this record covers exactly one of the parent's machines, which bounds the record's scope rather than blocking this child's exclusion review. (Same justification sustained for group C in lote 27.)

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. Proposed verdict: **accept-partial** (the independent review adjudicates). The child stays pending in the queue.
- Proposed verdict reason: Package is faithful and the mechanical gate is clean, but the prior record carries a review-flagged inventory gap that remains open: the independent review found further call sites in the census-unreachable region that the worker had not individually enumerated. This package now enumerates them mechanically from the fresh disassembly (sites listed in result.json), but they remain uncharacterized, so the exclusion review cannot close on this record.
