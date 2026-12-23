# Notes — T026/STATE_MACHINE/020013cd (lote 28, Grupo B)

Machine: `<WaitFor>d__5`, typedef 5067, token `0x020013cd`, owner `PWC.QA.Autoplay.QAAutoPlayUtils`. Base: index rev 2425, T026 rev 2289–2425 (SHA `54c246614c2f…`, counts 353/0/97/0/0/450); queue counts 743/11/175/20/1, total 950. Child state `pending`, disposition `excluded_reimplementation_scope_only`, dependencies `T022, T023, T024, T025`. Local work only: no GitHub write, no queue modification, no clone, no repo code executed.

**Proposed verdict: accept** — the batch-22 partial contract is confirmed by independent mechanical re-measurement from the fresh libil2cpp.so (see the gate below); the blocking set is carried in full with no silent narrowing; the claim stays `pending_candidate` and the child stays pending. Independent review adjudicates.

## Mechanical gate (this run)

- libil2cpp.so downloaded fresh: 74,680,624 bytes, SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` (matches the expected SHA and the queue input_ref).
- MoveNext window 0x21fca58..0x21fcb7c (292 bytes): SHA-256 of the fresh .so bytes matches the census inspection.sha256: True.
- Linear disassembly (capstone 5.0.7): 73 instructions; census reachable: 73; reachable-not-disassembled: []; linear-not-reachable: 0 ().
- Strict taken count: 10 (census taken: 10); taken sites match the census: True. RET named separately, never counted as taken: 0x21fcb74 (1).
- Calls: 9 fresh (census: 9); mismatches vs census: []; extra fresh calls vs census: 0.
- Resolved BL sites (local metadata table): 3 (3 distinct targets); unresolved BL sites: 5 (4 distinct targets).
- file_offset delta: 0x4000 (re-derived from this child's own census metadata_targets (3 pinned)). MoveNext file_offset: 0x21f8a58.
- Metadata table (local, SHA 7d6a73ce…): 120,743 lines, 110,407 entries with a vaddr; all 110,407 give delta 0x4000. Table vaddr range 0x1c51210..0x3f9323c; no entry with vaddr in (0x23dcc04, 0x31956a4).
- State dispatch re-measured: 0x21fca94 ldr w8, [x19, #0x10]; 0x21fca98 cmp w8, #1; 0x21fca9c b.eq #0x21fcab4; 0x21fcaa0 cbnz w8, #0x21fcb48.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayUtils.cs` — 12318 bytes, SHA `4736b274fb8fde52…` (fresh download, identical to the batch-22 copy).
- Machine class: lines 267-305: `private sealed class <WaitFor>d__5 : IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields (line: text):
- MoveNext() line 291 (empty body in Cpp2IL); .ctor line 289; get_Current() lines 294, 297; Reset() line 300; Dispose() line 303.
- Start function: [IteratorStateMachine(typeof(<WaitFor>d__5))] (line 425); `public static IEnumerator WaitFor(Func<Boolean> condition, string stackTrace, float extraTimeToWait = 0) { }` (line 426).
- StartCoroutine mentions in the owner file: 0; StopCoroutine: 0. No caller of the start function is visible in this file.
- What the .cs does NOT show: no MoveNext bytes, no state values, no yield order, no completion/error/cancel behavior, no Dispose/Current/Reset behavior, no factory/ctor bytes, no evidence that any code in the game ever runs this machine.

## Disassembly (flow, copied verbatim from the prior record unless marked batch-28)

- Entry loads a class-init flag and issues two BL to 0x1b886e8 with class pointers loaded. Dispatch reads the int at field offset 0x10 (<>1__state): value 1 branches to the timer path; any other nonzero value branches to the return-false path; value 0 initialises state to -1 and the float at offset 0x38 (<safeTimer>5__2) to 0, then falls into the condition check. Timer path (state 1): loads <safeTimer>5__2, calls UnityEngine.Time.get_deltaTime, accumulates, compares against extraTimeToWait (offset 0x20) plus 1.0; while the accumulated value is <= the bound it goes to the condition check, otherwise it builds a string from the stackTrace field (offset 0x28) via System.String.Concat and calls UnityEngine.Debug.Log, then returns false. Condition check: loads the Func<Boolean> field at offset 0x30; if null it branches to 0x21fcb78 (BL 0x1b88980) whose fallthrough exits the inspection window at the exclusive stop. Otherwise it invokes the delegate via BLR x9; a false result returns false, a true result zeroes <>2__current (offset 0x18), issues BL 0x1b88694, sets the return value to 1 and returns via RET at 0x21fcb74. No state values, yield order, completion, error, cancel, Dispose, Current or Reset behaviour beyond this measured window is claimed.

Resolved call targets in this run (site: name — file_offset basis in result.json):
- 0x21fcac4: UnityEngine.Time.get_deltaTime (0x3cd1b3c)
- 0x21fcaf8: System.String.Concat (0x31d3914)
- 0x21fcb24: UnityEngine.Debug.Log (0x3ca5578)
Unresolved BL targets (site count per target is in result.json; file_offset derived, NOT metadata-pinned): 0x1b88694, 0x1b886e8, 0x1b8885c, 0x1b88980.

## file_offset

- Delta 0x4000: re-derived from this child's own census metadata_targets (3 pinned).
- MoveNext: vaddr 0x21fca58 → file_offset 0x21f8a58.
- calls[] file_offset policy: verbatim from census metadata_targets where pinned; verbatim from the local metadata table where newly resolved in batch-28; derived by the delta (flagged as derived) otherwise; BLR has file_offset null (indirect call, no target).

## Prior work (batch-22, carried verbatim)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12. Verdict: **partial**.
- Verdict reason, verbatim from `prior-batch-22/020013cd/result.json`: "The recorded exclusion is consistent with the measured evidence (QA namespace, engine/framework named callees only, no game types in fields, wait-helper flow), but hidden_dependency_proof does not close: five BL helper targets are unnameable without metadata_methods.jsonl (U1), and the caller-supplied condition delegate plus all WaitFor call sites are unlocated (U2). Per the task rule, the verdict is partial and the child stays pending."
- Prior census: bounded_flow_only, reachable 73 instructions, 9 call sites, 3 metadata_targets; inspection window 0x21fca58..0x21fcb7c, 292 bytes, SHA `06ea9f5927b99f95…`, complete_body_proven False.
- Full prior package carried verbatim in `prior-batch-22/020013cd/` (files and SHA-256 in `result.json`, section `prior_work.files`); the _fresh22 census files are copied there as `_fresh22-census.json` / `_fresh22-census.bin` (no batch-22 census files exist to compare — the _fresh22 files are the only census copy).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

### Discrepancy (recorded, NOT corrected)

- The live T026 record for this child says `attempts=[]`, `review=null`, state `pending` — but executed batch-22 work exists (base main 5b583264, queue rev 2210, 2026-12-12) and was never imported into the queue. The same discrepancy was recorded for lote 27 (batches 4/20/21 never imported). This run records it and does NOT correct it: importing prior work into the queue is the coordinator's decision.

## Blocking unknowns

The blocking set is the prior contract's full unknown set, carried verbatim. The scheduler unknown (U2) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity of the five unresolved BL helper targets (0x1b886e8 x2, 0x1b88694, 0x1b88980, 0x1b8885c) — what runtime helpers they are and whether any of them reaches game code. Without their names the 'no game-code callee' check cannot close.
  Evidence: Census flow.calls: BL at 0x21fca7c and 0x21fca88 to 0x1b886e8, BL at 0x21fcb5c to 0x1b88694, BL at 0x21fcb78 to 0x1b88980, BL at 0x21fcb18 to 0x1b8885c — all with metadata_targets []. Capstone confirms all five sites and targets. metadata_methods.jsonl is 404 on main (HEAD check in this run).
  What would resolve it: metadata_methods.jsonl (SHA 7d6a73ce…) mapping those vaddrs to method identities, plus global-metadata.dat; libil2cpp.so is now in the repo at il2cpp_in/libil2cpp.so and could supply the callee bytes read-only.
- **U2** (scheduler unknown) — Who calls WaitFor(), which concrete Func<Boolean> is supplied as the condition, and how (or whether) the machine is driven as a coroutine. A caller-supplied delegate could in principle point at game code; that cannot be excluded from the evidence in this run.
  Evidence: The MoveNext window invokes the Func<Boolean> condition delegate via BLR x9 at 0x21fcb40; the delegate instance comes from the field at offset 0x30, supplied by whoever calls WaitFor(). No call to QAAutoPlayUtils.WaitFor appears in QAAutoPlayUtils.cs, QAAutoPlayLevel.cs (which has its own WaitFor at lines 1815-1816 and no QAAutoPlayUtils mention) or QAAutoPlayWorld.cs; Cpp2IL bodies are empty, so call sites are not visible in .cs at all. No StartCoroutine in any of the three files.
  What would resolve it: A codebase-wide call-site search for QAAutoPlayUtils.WaitFor (requires the full DiffableCs tree or a code index, not just the three QA files) plus the driver/scheduler contract for the returned enumerator; runtime observation if the harness ever runs it.
- **U3** — What happens on the null-condition path after 0x21fcb78 (whether the BL throws, returns, or continues into code outside the window) and whether the MoveNext body extends past the exclusive stop.
  Evidence: Census instruction_edges: site 0x21fcb78 (BL 0x1b88980) falls through to 0x21fcb7c with inside=false; inspection.exclusive_stop is 0x21fcb7c and complete_body_proven is false. The null-condition path therefore leaves the measured window.
  What would resolve it: Resolution of U1 for the 0x1b88980 target plus a wider inspection window past 0x21fcb7c, or a complete-body proof from metadata.
- **U4** — All lifecycle behaviour beyond the measured MoveNext window: entry/factory/ctor, full state/yield set, completion, error, cancel, Dispose, Current, Reset, and any memory/callback/dependency effects.
  Evidence: Only the MoveNext inspection window was disassembled. Cpp2IL shows empty bodies for .ctor, Dispose, both Current getters and Reset; no windows for them exist in the census.
  What would resolve it: Recovery of the sibling windows (ctor, Dispose, Current getters, Reset) and resolution of U1-U3, then a transition table with pinned bytes.
- **U5** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. No required dependency is hidden or fabricated: whatever T022-T025 certify (helpers, generics, scheduler contracts) is outside this verdict.
  Evidence: Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; T024 is pending (not reconciled) and T025 is pending with ready handlers not yet accepted; T022/T023 were not examined in this run. Parent acceptance lists T024 and T025 as blockers.
  What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish (especially the helper identities in U1 and any scheduler semantics).
- **U6** — QA/autoplay boundary — whether anything in the game runs this machine at all, on what timing, and what happens on stop/host destruction. No claim is made that it is a running Unity coroutine.
  Evidence: QAAutoPlayUtils.cs, QAAutoPlayLevel.cs and QAAutoPlayWorld.cs contain no StartCoroutine/StopCoroutine mention (grep counts 0 in all three). The owner class sits in namespace PWC.QA.Autoplay (QA autoplay tooling), but that is a naming observation, not runtime evidence.
  What would resolve it: Call-site resolution for WaitFor plus runtime observation; out of scope for this static child.
- **U7** — Global async/event/coroutine coverage — no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
  Evidence: This record covers exactly one machine of the 449 T026 children; 458 events and 1147 closure candidates are a separate discovery round (per the batch BASE_NOTE and the pilot record).
  What would resolve it: Per-child verdicts/contracts for the remaining machines plus the discovery round for events/closures (parent T026 scope, not this child).

Excluded from `blocking_unknowns[]`: none. No prior unknown id was removed; cb U5 and d2 U1 had evidence updates from batch-28 measurement, with their ids, meanings and blocking status unchanged.

## New findings and divergences in batch-28

- Spec staleness (as recorded by batch-22): the spec lists `out/recon/il2cpp/libil2cpp.so` as 404/not versioned; the old path is 404 but the file is present at `il2cpp_in/libil2cpp.so` (SHA b63661fa…). It does not change the verdict: the .so alone cannot name BL targets (that needs the metadata table, now local) or the Task producer.
- .cs line citation corrected: machine class line range in the owner .cs — prior 267-306, batch-28 measured 267-305. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- Standing rules applied, not re-verified here: table-header labels par 10 = parameters, par 11 = fields, stride 12, and the non-token block with 6,390 entries govern global-metadata.dat table parsing; no global-metadata table was parsed in this run (field offsets come from the .cs and the disassembly).
- U<n> ids are per-child and semantically unique within this child: each id denotes exactly one unknown, as in the prior contract.

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator/async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement covers the MoveNext inspection window only; sibling windows (ctor, Dispose, Current, Reset / SetStateMachine) were not recovered.
- The census metadata is copied verbatim, never re-typed; addresses cited here come from the capstone disassembly of the fresh .so or from the census/table records quoted verbatim.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7)**. Proposed verdict: **accept**. The child stays pending in the queue.
