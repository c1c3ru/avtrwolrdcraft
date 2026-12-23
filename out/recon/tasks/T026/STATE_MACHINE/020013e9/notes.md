# Notes — T026/STATE_MACHINE/020013e9

- Machine: `<<TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0>d` — Reconcile lifecycle PWC.QA.RTA.RTALevelsTester::<<TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0>d
- Owner: `PWC.QA.RTA.RTALevelsTester` (type_definition_index 5094, type_token 0x020013e9)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425, fragment T026 rev 2289-2425 (SHA `54c246614c2f88de...`, counts 353/0/97/0/0/450). Base viva verificada pelo coordenador em 2026-12-23 05:29: main indice rev 2425, fragmento T026 vivo rev 2289-2425. Sem deriva desde o merge da PR #299.

## DiffableCs evidence (fresh from main, re-verified)

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTALevelsTester.cs` — 11284 bytes, blob `0db6b51e6d63acf0dc07b6182f4c9205bdd04965`, verified against main (blob SHA recomputed from the downloaded bytes and matched against the GitHub API contents record; SHA-256 `0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8`). Byte-identical to the batch-22 owner.cs (SHA-256 0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8).
- Machine struct: lines 45-58. Declaration: `private struct <<TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0>d : IAsyncStateMachine`. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncTaskMethodBuilder<String> <>t__builder; //Field offset: 0x8`
  - `public <>c__DisplayClass14_0 <>4__this; //Field offset: 0x20`
  - `private TaskAwaiter<String> <>u__1; //Field offset: 0x28`
  - `private TaskAwaiter<Boolean> <>u__2; //Field offset: 0x30`
- Display-class fields (measured lines):
  - `public Type buildingType; //Field offset: 0x10` (line 60)
  - `public string sceneName; //Field offset: 0x18` (line 61)
  - `public LevelType levelType; //Field offset: 0x20` (line 62)
- Async link: `[AsyncStateMachine(typeof(<<TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0>d))]` at line 66; declaring method (line 67): `internal Task<String> <TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0() { }`.
- MoveNext: line 53 — `private override void MoveNext() { }` (empty stub in DiffableCs output).
- SetStateMachine: line 56 (declaration; the `[DebuggerHidden]` attribute is on line 55).

## Mechanical re-measurement (fresh libil2cpp.so, this lote)

- Fresh `libil2cpp.so` (SHA `b63661fa60c23ebe...`, 74680624 bytes, from `il2cpp_in/libil2cpp.so` on main). MoveNext window sliced at file_offset 0x21fda50 (vaddr minus the delta re-derived below): window SHA `81004e215338b654...` equals the census inspection SHA and the prior census.bin — the bytes the prior measured are the bytes on main now.
- Capstone 5.0.7 (AArch64, base = MoveNext vaddr): 428 linear instructions, of which 399 are the census reachable set; 29 linear-only instructions. Calls: 71 BL/BLR linear vs 71 census calls — all 71 census calls found in the linear disassembly (site+target for immediate BL, site for the 0 BLR). No linear-only call sites: every BL/BLR in the linear disassembly is in the census call list.
- Indirect BLR sites: none.
- Strict counts from the census edges (fallthrough 390, taken 44, RET 1): taken 44, RET 1 (site 0x2201c68), RET never counted as taken; all taken targets inside the window: True.
- Dispatch re-measured from the fresh disassembly: `cbz w8, #0x2201be8` at 0x2201b7c (state register w8, machine register x19) — state==0 branches to 0x2201be8 (RESUME); the target's first instruction is `ldr x8, [x19, #0x28]`, loading the awaiter field. Fallthrough is the initial-entry path.
- file_offset: delta 0x4000 re-derived from this child's own census metadata_targets (7 targets, all delta 0x4000); ELF PT_LOAD cross-check agrees: True. MoveNext file_offset 0x21fda50. Every call file_offset in the prior result.json was re-checked against target minus this delta (0 mismatches).
- Cited-address gate over the prior result.json + notes.md (147 addresses checked): 0 failures. Method tokens, file_offset citations and adrp page operands are classified, not counted as instruction addresses.

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- The re-measurement re-verifies the prior census against the fresh .so; it does not extend the census reachable set or name unidentified call targets.
- No `file_offset`, `calls[]` or crosscheck value in this package is copied from a global delta: the delta is re-derived per child from its own census metadata_targets and cross-checked against the ELF program headers.

## Prior work (batch-22) + independent review

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent review (`batch-20-24/review/review_batch-22.json`): verdict **partial**; final tally for the batch: 6 accept / 14 partial — this child is one of the 14 partials. The batch-22 package was NOT sent to GitHub, so the child is still pending in the queue with no attempts, as the shard states.
- Prior verdict reason, verbatim from `prior-batch-22/020013e9/result.json`: "MoveNext calls game code outside QA scope: BL at 0x2201f1c targets 0x2109220, census metadata_target PWC.World.Buildings.WorldBuildingsDataManager.SaveBuildingData (Assembly-CSharp.dll, token 0x060060cb, def idx 24778), confirmed by independent capstone disassembly of the verified .bin. A required-scope dependency is therefore hidden behind the recorded QA/automation exclusion, so hidden_dependency_proof is NOT PROVEN and the exclusion record cannot be accepted as done. The child stays pending, documented."
- Review verdict reason, verbatim from `review_batch-22.json`: "The adjudication's promotion condition (classify all three targets) is not met: 0x23edc08/0x23fd1d8 classify by shape, but 0x2507400 is a predicate with an uncharacterized body containing BLR x8."
- Review checks, verbatim: {"calls": "71/71 BL == census; no BLR; no br", "evidence_sha": "census.json == spec SHA; census.bin SHA == census inspection.sha256; owner .cs byte-identical", "file_offset": "delta 0x4000 re-derived from own census (7 metadata_targets)", "instructions": "verified (linear == census reachable)", "named_callees": "WorldBuildingsDataManager.SaveBuildingData is QA->game (not the ground)", "p1_p6": "P1: named callees classified. P2 FAILS: 0x2507400 uncharacterized. P3: no BLR in the machine window itself. P4-P6: clean.", "taken_strict": "verified; 29 extra landing-pad b instructions (to 0x2202050) disclosed", "unresolved_targets": "Adjudication's promotion condition was 'classify those three' (0x23edc08, 0x23fd1d8, 0x2507400). NOT met: 0x23edc08 and 0x23fd1d8 DO classify by await-suspension shape (same call-site shape as 0x24e2020: generic prologue + awaiter cluster; worker listed them unidentified — my probe confirms the label), BUT 0x2507400 does NOT: it is a predicate call site (ldr x0,[x20,#0x50]; ldr x2,[x28]; mov w1,w8; bl; tbnz w0,#0 — returns bool), and its full body calls the 0x24acxxx cluster (0x24ac794/0x24ac934/0x24aca04/0x24acba4/0x3543b68) and contains BLR x8. The worker never examined 0x2507400's full body."}
- Prior census: bounded_flow_only; 399 reachable instructions; 71 calls; 7 metadata_targets in the own census (delta 0x4000).
- Full prior package carried verbatim in `prior-batch-22/020013e9/` (files and SHA-256 in `result.json`, section `prior_work.files_batch22`) and the reviewer re-run census in `prior-fresh22/020013e9/` (files in `prior_work.files_fresh22`).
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

- **Prior owner_cs field line numbers disagree with the fresh file.**
  - measured: field <>1__state: prior line 46, measured line 47 (content 'public int <>1__state; //Field offset: 0x0'); field <>t__builder: prior line 47, measured line 48 (content 'public AsyncTaskMethodBuilder<String> <>t__builder; //Field offset: 0x8'); field <>4__this: prior line 48, measured line 49 (content 'public <>c__DisplayClass14_0 <>4__this; //Field offset: 0x20'); field <>u__1: prior line 49, measured line 50 (content 'private TaskAwaiter<String> <>u__1; //Field offset: 0x28'); field <>u__2: prior line 50, measured line 51 (content 'private TaskAwaiter<Boolean> <>u__2; //Field offset: 0x30'); field buildingType: prior line 61, measured line 60 (content 'public Type buildingType; //Field offset: 0x10'); field sceneName: prior line 62, measured line 61 (content 'public string sceneName; //Field offset: 0x18'); field levelType: prior line 63, measured line 62 (content 'public LevelType levelType; //Field offset: 0x20')
  - recorded_as: This package cites the measured lines; the prior values are kept verbatim in prior-batch-22/. The machine span and the start-function lines agree with the prior record.
- **Prior owner_cs methods_shown_empty line numbers are off by one.**
  - measured: MoveNext declaration is on line 53 (prior says 52, whose content is blank) and SetStateMachine declaration is on line 56 (prior says 55, whose content is the [DebuggerHidden] attribute line).
  - recorded_as: This package cites the measured declaration lines 53 and 56; the prior values are kept verbatim in prior-batch-22/.
- **Independent-review file labels this child with a different machine/owner.**
  - review_label: <SetupLevel>d__3 (RTAPanelUIHandler.SetupLevel)
  - queue_and_census: <<TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0>d / PWC.QA.RTA.RTALevelsTester
  - recorded_as: The review's checks themselves match this child (call counts, named callees and delta counts agree with this child's own census), so the verdict attaches to this child; the label is a mislabel in the review file, recorded here and not corrected there.
- **Independent review: worker-missed inventory in the prior record.**
  - review_text_verbatim: 020013e9: 0x2507400's full body (beyond the first 512 bytes) calls the 0x24acxxx cluster and contains BLR x8; the worker never examined it. Also 0x23edc08/0x23fd1d8 ARE classifiable by await-suspension shape (worker listed them unidentified) — but 0x2507400 blocks promotion. Verdict unaffected.
  - recorded_as: Carried verbatim from review_batch-22.json; the finding remains open — this package re-verifies the MoveNext window mechanically but does not probe the named target bodies.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U6) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Hidden required dependency: this QA machine writes game world-building data through SaveBuildingData. Whether the exclusion still holds for a QA machine that mutates game state, and what the SaveBuildingData contract is, is unresolved.
  - Evidence: Census flow.calls + capstone disassembly: BL site 0x2201f1c targets 0x2109220; census metadata_target PWC.World.Buildings.WorldBuildingsDataManager.SaveBuildingData (Assembly-CSharp.dll, token 0x060060cb, def idx 24778, file_offset 0x2105220). Owner .cs (281 lines) never mentions SaveBuildingData.
  - What would resolve it: A scope ruling on QA machines that call game mutators, plus the WorldBuildingsDataManager.SaveBuildingData contract (game scope, T025 or a game-code task), then a re-check of this exclusion record against it.
- **U2** — Dependency unknowns T022, T023, T024, T025 — T024 is pending/unreconciled and T025 is partial (parent acceptance blockers); T022/T023 not examined here. Final certification depends on them.
  - Evidence: Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; attempts=[], review=null. No T022-T025 record was examined in this run.
  - What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish (especially helper/async-scheduler semantics).
- **U3** — Complete MoveNext body — what lies past 0x2202100, and whether the 29 non-reachable linear instructions are dead code or missed flow.
  - Evidence: Census inspection: start 0x2201a50, exclusive_stop 0x2202100 == next_metadata_start, bytes 1712, capped false, complete_body_proven false. Last linear instruction is 0x22020fc bl #0x1914dc0 — the window ends mid-body. 29 linearly disassembled instructions are not in the census reachable set.
  - What would resolve it: Disassembly past next_metadata_start with a proven body extent, plus a reachability re-check against the full body.
- **U4** — State dispatch, await order, completion/error/cancel behavior, and which awaiter resumes which state. No state values or transitions are claimed.
  - Evidence: Census assumptions: 'State dispatch/yield/field semantics have not been recovered by this graph extraction.' Async machine with TaskAwaiter<String> <>u__1 and TaskAwaiter<Boolean> <>u__2; awaits of LoadSceneAsync and TryClickAsync visible only as BL targets.
  - What would resolve it: Resolution of U3 plus awaiter/state-field analysis of the full MoveNext body.
- **U5** — Exception behavior: which callees throw or never return, and what happens to the async task on failure.
  - Evidence: Census flow: exception_edges_recovered false; every call carries exceptions 'not modeled' and returns 'assumed for local fallthrough only'.
  - What would resolve it: Exception-edge recovery for the full body (requires the exception table / metadata_methods.jsonl, currently 404 on main).
- **U6** — Entry/factory — how and when the local function is invoked, and whether any scheduler or caller ever drives this machine. The start function alone does not certify async execution.
  - Evidence: Start function lines 66-67 carries [AsyncStateMachine]; body empty in Cpp2IL; no caller of the local function <TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0 is visible in RTALevelsTester.cs; the enclosing method TestBuildingByLevelTypeAsync_Internal is declared line 269 (private static). No StartCoroutine mention in the file (grep 0).
  - What would resolve it: Call-site resolution for the local function inside TestBuildingByLevelTypeAsync_Internal (needs the caller's MoveNext bytes, child 020013ee) plus the driver/scheduler contract.
- **U7** — Identity of the 24 unidentified BL targets — runtime thunks, type/method resolution helpers, or further game/QA calls. No claim is made about what they are.
  - Evidence: 71 BL calls, 30 distinct targets; only 7 call entries carry census metadata_targets (6 unique methods). 24 distinct targets (e.g. 0x1b886e8 x19, 0x1b8885c x10, 0x1b88980 x5, 0x2fc0e34, 0x2fc0e64, 0x3f939e0/0x3f939f0/0x3f93aa0/0x3f93ab0) have no metadata_target. metadata_methods.jsonl is 404 on main.
  - What would resolve it: metadata_methods.jsonl (SHA 7d6a73ce..., 404 on main, user PC/Drive only) mapping each target vaddr to a method, plus global-metadata.dat for type arguments.
- **U8** — QA boundary — the machine is QA-owned and QA-driven, but it reads scene objects and writes game building data, so the QA/game boundary is not clean for this machine.
  - Evidence: Owner is PWC.QA.RTA.RTALevelsTester (QA RTA tooling); the machine is invoked only from within QA tester code as far as this file shows, yet it calls SaveBuildingData (game) and FindObjectsOfType (Unity scene query).
  - What would resolve it: Resolution of U1 and U7: once every callee is identified, the boundary can be drawn from measured calls instead of namespace names.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U9: Global-coverage scope statement, not an unknown of this child: it states this record covers exactly one of the parent's machines, which bounds the record's scope rather than blocking this child's exclusion review. (Same justification sustained for group C in lote 27.)

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. Proposed verdict: **accept-partial** (the independent review adjudicates). The child stays pending in the queue.
- Proposed verdict reason: Package is faithful and the mechanical gate is clean, but the prior record carries a review-flagged inventory gap that remains open: the independent review found the full body of one unidentified call target unexamined by the worker (a predicate call site whose body calls a further cluster and contains an indirect call), so the exclusion review cannot close on this record. The prior .cs line divergence (MoveNext/SetStateMachine off by one) is corrected here and recorded as a divergence.
