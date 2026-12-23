# Notes — T026/STATE_MACHINE/020013dc (lote 28, Grupo B)

Machine: `<StartTests>d__7`, typedef 5082, token `0x020013dc`, owner `PWC.QA.RTA.RTAPanelLogsPageUI`. Base: index rev 2425, T026 rev 2289–2425 (SHA `54c246614c2f…`, counts 353/0/97/0/0/450); queue counts 743/11/175/20/1, total 950. Child state `pending`, disposition `excluded_reimplementation_scope_only`, dependencies `T022, T023, T024, T025`. Local work only: no GitHub write, no queue modification, no clone, no repo code executed.

**Proposed verdict: accept** — the batch-22 partial contract is confirmed by independent mechanical re-measurement from the fresh libil2cpp.so (see the gate below); the blocking set is carried in full with no silent narrowing; the claim stays `pending_candidate` and the child stays pending. Independent review adjudicates.

## Mechanical gate (this run)

- libil2cpp.so downloaded fresh: 74,680,624 bytes, SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` (matches the expected SHA and the queue input_ref).
- MoveNext window 0x21ff094..0x21ff270 (476 bytes): SHA-256 of the fresh .so bytes matches the census inspection.sha256: True.
- Linear disassembly (capstone 5.0.7): 119 instructions; census reachable: 115; reachable-not-disassembled: []; linear-not-reachable: 4 (0x21ff1d4, 0x21ff1d8, 0x21ff1dc, 0x21ff1e0).
- Strict taken count: 12 (census taken: 12); taken sites match the census: True. RET named separately, never counted as taken: 0x21ff1c8 (1).
- Calls: 22 fresh (census: 22); mismatches vs census: []; extra fresh calls vs census: 0.
- Resolved BL sites (local metadata table): 5 (5 distinct targets); unresolved BL sites: 17 (13 distinct targets).
- file_offset delta: 0x4000 (re-derived from this child's own census metadata_targets (5 pinned)). MoveNext file_offset: 0x21fb094.
- Metadata table (local, SHA 7d6a73ce…): 120,743 lines, 110,407 entries with a vaddr; all 110,407 give delta 0x4000. Table vaddr range 0x1c51210..0x3f9323c; no entry with vaddr in (0x23dcc04, 0x31956a4).
- State dispatch re-measured: 0x21ff0d4 ldr w8, [x19]; 0x21ff0d8 cbz w8, #0x21ff188.
- Exception-path variant re-measured: 0x21ff1ec b.ne #0x21ff264 (b.ne).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAPanelLogsPageUI.cs` — 1405 bytes, SHA `39984f1150ce8db6…` (fresh download, identical to the batch-22 copy).
- Machine class: lines 6-17: `private struct <StartTests>d__7 : IAsyncStateMachine`.
- Fields (line: text):
- MoveNext() line 12 (empty body in Cpp2IL); SetStateMachine() line 15.
- Start function: [AsyncStateMachine(typeof(<StartTests>d__7))] (line 52); `public virtual void StartTests() { }` (line 53).
- StartCoroutine mentions in the owner file: 0; StopCoroutine: 0. No caller of the start function is visible in this file.
- What the .cs does NOT show: no MoveNext bytes, no state values, no yield order, no completion/error/cancel behavior, no Dispose/Current/Reset behavior, no factory/ctor bytes, no evidence that any code in the game ever runs this machine.

## Disassembly (flow, copied verbatim from the prior record unless marked batch-28)

- **prologue**: 0x21ff094-0x21ff0cc: stack frame + two one-time static-init guards (ldrb + tbnz to 0x21ff0d0; BL 0x1b886e8 x2, unresolved).
- **state_dispatch**: 0x21ff0d0-0x21ff0d8: ldr w8,[x19] (state field, offset 0x0 per .cs); cbz w8 -> 0x21ff188 (state==0 resume path); nonzero falls through to the entry path.
- **entry_path**: 0x21ff0dc-0x21ff130: two guard checks on [x0,#0xe0] (cbnz to 0x21ff0f4 / 0x21ff128, else BL 0x1b8885c, unresolved); then ldr x8,[x0,#0xb8]; ldr x0,[x8,#0x30] (the awaited Task, producer unidentified); cbz x0 -> 0x21ff1cc (BL 0x1b88980, then b 0x21ff1e4 exception path).
- **await_setup**: 0x21ff134-0x21ff184: BL Task.GetAwaiter (0x33cbf2c); BL TaskAwaiter.get_IsCompleted (0x3283b04); tbnz w0 -> 0x21ff19c (already completed); else state:=0 (0x21ff150), awaiter stored at [x19,#0x28] (matches .cs <>u__1 offset 0x28), BL 0x1b88694 (unresolved), BL 0x24e1b70 (unresolved, await-suspension wiring), b 0x21ff1bc (epilogue).
- **resume_path**: 0x21ff188-0x21ff19c: awaiter reloaded from [x19,#0x28], state:=-1 (0x21ff18c-0x21ff198), then BL TaskAwaiter.GetResult (0x3283bd0), state:=-2 (0x21ff1a8), BL AsyncVoidMethodBuilder.SetResult (0x3284328), fall through to epilogue.
- **epilogue**: 0x21ff1bc-0x21ff1c8: ldp restore, add sp, ret (single RET, 0x21ff1c8).
- **exception_path**: 0x21ff1e4-0x21ff26c: mov x20,x0; cmp w1,#1; b.ne 0x21ff264; BL 0x3f939e0, BL 0x1b886fc, BL 0x1b88dac (all unresolved); tbz w0 -> 0x21ff23c; else BL 0x3f939f0, state:=-2, BL AsyncVoidMethodBuilder.SetException (0x3284498), b 0x21ff1bc; 0x21ff23c branch: mov w0,#8, BL 0x3f93aa0, BL 0x3f93ab0, BL 0x3f939f0; 0x21ff264 tail: mov x0,x20, BL 0x1c4d150, BL 0x1914dc0 (unresolved), fallthrough to 0x21ff270 (exclusive_stop / next_metadata_start, outside the window).
- **state_values_written**: 0 (suspend, 0x21ff150), -1 (resume, 0x21ff18c), -2 (complete, 0x21ff1a8 and 0x21ff224). Observed writes only; no semantic state table is claimed.
- **field_offset_crosscheck**: Disassembly addressing agrees with .cs field offsets: state at [x19] (offset 0x0), builder base at x19+8 (0x21ff170; offset 0x8), awaiter at [x19,#0x28] (offset 0x28).

Resolved call targets in this run (site: name — file_offset basis in result.json):
- 0x21ff138: System.Threading.Tasks.Task.GetAwaiter (0x33cbf2c)
- 0x21ff148: System.Runtime.CompilerServices.TaskAwaiter.get_IsCompleted (0x3283b04)
- 0x21ff1a4: System.Runtime.CompilerServices.TaskAwaiter.GetResult (0x3283bd0)
- 0x21ff1b8: System.Runtime.CompilerServices.AsyncVoidMethodBuilder.SetResult (0x3284328)
- 0x21ff234: System.Runtime.CompilerServices.AsyncVoidMethodBuilder.SetException (0x3284498)
Unresolved BL targets (site count per target is in result.json; file_offset derived, NOT metadata-pinned): 0x1914dc0, 0x1b88694, 0x1b886e8, 0x1b886fc, 0x1b8885c, 0x1b88980, 0x1b88dac, 0x1c4d150, 0x24e1b70, 0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0.

Full linear listing (capstone 5.0.7, from the fresh .so window bytes):

```
0x21ff094 sub sp, sp, #0x30
0x21ff098 stp x30, x21, [sp, #0x10]
0x21ff09c stp x20, x19, [sp, #0x20]
0x21ff0a0 adrp x20, #0x44fd000
0x21ff0a4 ldrb w8, [x20, #0x5b9]
0x21ff0a8 mov x19, x0
0x21ff0ac tbnz w8, #0, #0x21ff0d0
0x21ff0b0 adrp x0, #0x41d3000
0x21ff0b4 ldr x0, [x0, #0xa68]
0x21ff0b8 bl #0x1b886e8
0x21ff0bc adrp x0, #0x41c8000
0x21ff0c0 ldr x0, [x0, #0xd00]
0x21ff0c4 bl #0x1b886e8
0x21ff0c8 mov w8, #1
0x21ff0cc strb w8, [x20, #0x5b9]
0x21ff0d0 str xzr, [sp, #8]
0x21ff0d4 ldr w8, [x19]
0x21ff0d8 cbz w8, #0x21ff188
0x21ff0dc adrp x20, #0x41c8000
0x21ff0e0 ldr x20, [x20, #0xd00]
0x21ff0e4 ldr x0, [x20]
0x21ff0e8 ldr w8, [x0, #0xe0]
0x21ff0ec cbnz w8, #0x21ff0f4
0x21ff0f0 bl #0x1b8885c
0x21ff0f4 adrp x21, #0x44fd000
0x21ff0f8 ldrb w8, [x21, #0x5ed]
0x21ff0fc cbnz w8, #0x21ff114
0x21ff100 adrp x0, #0x41c8000
0x21ff104 ldr x0, [x0, #0xd00]
0x21ff108 bl #0x1b886e8
0x21ff10c mov w8, #1
0x21ff110 strb w8, [x21, #0x5ed]
0x21ff114 ldr x0, [x20]
0x21ff118 ldr w8, [x0, #0xe0]
0x21ff11c cbnz w8, #0x21ff128
0x21ff120 bl #0x1b8885c
0x21ff124 ldr x0, [x20]
0x21ff128 ldr x8, [x0, #0xb8]
0x21ff12c ldr x0, [x8, #0x30]
0x21ff130 cbz x0, #0x21ff1cc
0x21ff134 mov x1, xzr
0x21ff138 bl #0x33cbf2c
0x21ff13c str x0, [sp, #8]
0x21ff140 add x0, sp, #8
0x21ff144 mov x1, xzr
0x21ff148 bl #0x3283b04
0x21ff14c tbnz w0, #0, #0x21ff19c
0x21ff150 str wzr, [x19]
0x21ff154 ldr x8, [sp, #8]
0x21ff158 mov x0, x19
0x21ff15c str x8, [x0, #0x28]!
0x21ff160 mov x1, xzr
0x21ff164 bl #0x1b88694
0x21ff168 adrp x8, #0x41d3000
0x21ff16c ldr x8, [x8, #0xa68]
0x21ff170 add x0, x19, #8
0x21ff174 ldr x3, [x8]
0x21ff178 add x1, sp, #8
0x21ff17c mov x2, x19
0x21ff180 bl #0x24e1b70
0x21ff184 b #0x21ff1bc
0x21ff188 ldr x8, [x19, #0x28]
0x21ff18c mov w9, #-1
0x21ff190 str x8, [sp, #8]
0x21ff194 str xzr, [x19, #0x28]
0x21ff198 str w9, [x19]
0x21ff19c add x0, sp, #8
0x21ff1a0 mov x1, xzr
0x21ff1a4 bl #0x3283bd0
0x21ff1a8 mov w8, #-2
0x21ff1ac str w8, [x19], #8
0x21ff1b0 mov x0, x19
0x21ff1b4 mov x1, xzr
0x21ff1b8 bl #0x3284328
0x21ff1bc ldp x20, x19, [sp, #0x20]
0x21ff1c0 ldp x30, x21, [sp, #0x10]
0x21ff1c4 add sp, sp, #0x30
0x21ff1c8 ret 
0x21ff1cc bl #0x1b88980
0x21ff1d0 b #0x21ff1e4
0x21ff1d4 b #0x21ff1e4
0x21ff1d8 b #0x21ff1e4
0x21ff1dc b #0x21ff1e4
0x21ff1e0 b #0x21ff1e4
0x21ff1e4 mov x20, x0
0x21ff1e8 cmp w1, #1
0x21ff1ec b.ne #0x21ff264
0x21ff1f0 mov x0, x20
0x21ff1f4 bl #0x3f939e0
0x21ff1f8 mov x20, x0
0x21ff1fc adrp x0, #0x41ae000
0x21ff200 ldr x0, [x0, #0xd8]
0x21ff204 bl #0x1b886fc
0x21ff208 ldr x8, [x20]
0x21ff20c ldr x1, [x8]
0x21ff210 bl #0x1b88dac
0x21ff214 tbz w0, #0, #0x21ff23c
0x21ff218 ldr x20, [x20]
0x21ff21c bl #0x3f939f0
0x21ff220 mov w8, #-2
0x21ff224 str w8, [x19], #8
0x21ff228 mov x0, x19
0x21ff22c mov x1, x20
0x21ff230 mov x2, xzr
0x21ff234 bl #0x3284498
0x21ff238 b #0x21ff1bc
0x21ff23c mov w0, #8
0x21ff240 bl #0x3f93aa0
0x21ff244 ldr x8, [x20]
0x21ff248 str x8, [x0]
0x21ff24c adrp x1, #0x3f99000
0x21ff250 add x1, x1, #0xd88
0x21ff254 mov x2, xzr
0x21ff258 bl #0x3f93ab0
0x21ff25c mov x20, x0
0x21ff260 bl #0x3f939f0
0x21ff264 mov x0, x20
0x21ff268 bl #0x1c4d150
0x21ff26c bl #0x1914dc0
```

## file_offset

- Delta 0x4000: re-derived from this child's own census metadata_targets (5 pinned).
- MoveNext: vaddr 0x21ff094 → file_offset 0x21fb094.
- calls[] file_offset policy: verbatim from census metadata_targets where pinned; verbatim from the local metadata table where newly resolved in batch-28; derived by the delta (flagged as derived) otherwise; BLR has file_offset null (indirect call, no target).

## Prior work (batch-22, carried verbatim)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12. Verdict: **partial**.
- Verdict reason, verbatim from `prior-batch-22/020013dc/result.json`: "Exclusion as recorded is consistent with what bytes + .cs show (QA RTA panel, async void StartTests, only mscorlib callees resolved), but hidden_dependency_proof is NOT PROVEN: 17 of 22 BL targets have no metadata target and cannot be named without metadata_methods.jsonl (404 on main), and the awaited Task's producer is unidentified (static-field load + two indirections, no metadata target). The child stays pending."
- Prior census: bounded_flow_only, reachable 115 instructions, 22 call sites, 5 metadata_targets; inspection window 0x21ff094..0x21ff270, 476 bytes, SHA `b78f52030634b1b8…`, complete_body_proven False.
- Full prior package carried verbatim in `prior-batch-22/020013dc/` (files and SHA-256 in `result.json`, section `prior_work.files`); the _fresh22 census files are copied there as `_fresh22-census.json` / `_fresh22-census.bin` (no batch-22 census files exist to compare — the _fresh22 files are the only census copy).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

### Discrepancy (recorded, NOT corrected)

- The live T026 record for this child says `attempts=[]`, `review=null`, state `pending` — but executed batch-22 work exists (base main 5b583264, queue rev 2210, 2026-12-12) and was never imported into the queue. The same discrepancy was recorded for lote 27 (batches 4/20/21 never imported). This run records it and does NOT correct it: importing prior work into the queue is the coordinator's decision.

## Blocking unknowns

The blocking set is the prior contract's full unknown set, carried verbatim. The scheduler unknown (U3) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity of 17 of 22 call targets — whether any of them reaches game code (namespaces outside QA/lobby/automation) that the reimplementation would need. This is the blocker for hidden_dependency_proof.
  Evidence: Census calls list (22 BL) vs metadata_targets: only 5 have metadata_targets (all mscorlib async machinery). Unresolved: 0x1b886e8 (sites 0x21ff0b8, 0x21ff0c4, 0x21ff108), 0x1b8885c (0x21ff0f0, 0x21ff120), 0x1b88694 (0x21ff164), 0x24e1b70 (0x21ff180, await-suspension wiring), 0x1b88980 (0x21ff1cc), 0x3f939e0 (0x21ff1f4), 0x1b886fc (0x21ff204), 0x1b88dac (0x21ff210), 0x3f939f0 (0x21ff21c, 0x21ff260), 0x3f93aa0 (0x21ff240), 0x3f93ab0 (0x21ff258), 0x1c4d150 (0x21ff268), 0x1914dc0 (0x21ff26c).
  What would resolve it: metadata_methods.jsonl (SHA 7d6a73ce..., 404 on main) mapping each BL target vaddr to a method, plus global-metadata.dat (SHA 1ea14cf5..., 404 on main) for declaring types.
- **U2** — The awaited Task's producer — which method/object supplies the Task this machine awaits, and whether that producer is game code (e.g. a test runner that drives levels) or QA-only machinery.
  Evidence: Entry path 0x21ff0dc-0x21ff130: static-field load (adrp 0x41c8000 + 0xd00) -> x20; ldr x0,[x20]; ldr x8,[x0,#0xb8]; ldr x0,[x8,#0x30]; the Task in x0 is awaited (BL Task.GetAwaiter at 0x21ff138). No metadata target names the object, the field, or the method that produced the Task.
  What would resolve it: global-metadata.dat field table for the static field and the fields at offsets 0xb8/0x30, plus metadata_methods.jsonl; then the producer method's own census/disassembly.
- **U3** (scheduler unknown) — Trigger proof — whether anything outside the QA panel ever calls StartTests, and what the button wiring actually invokes at runtime. The visible chain is QA-only, but it is a name-level observation, not a byte-proven call graph.
  Evidence: Owner .cs has no caller of StartTests and 0 StartCoroutine mentions; base class .cs shows only the QA button-press local function <ShowSetingsPage>g__OnStartTestsButtonPressed|7_0 (line 17) and the abstract StartTests() (line 27). All Cpp2IL bodies are empty.
  What would resolve it: Call-site resolution for StartTests (callers of the virtual override) plus the Unity UI wiring for _startTestsButton; runtime observation if static resolution stays ambiguous.
- **U4** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. The exclusion review is likewise incomplete: it documents the recorded exclusion, it does not prove it hides nothing.
  Evidence: Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; no T022-T025 record was examined in this run. Parent acceptance lists T024 and T025 as blockers.
  What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish (especially the call-target mapping U1 and the Task-producer question U2).
- **U5** — Full lifecycle behaviour: what the awaited Task does, completion/error/cancel paths beyond the observed branches, Dispose/Current/Reset (async machine: SetStateMachine behaviour), and any memory/callback/dependency effects. Nothing about which test run is awaited or what happens on panel destruction is measured.
  Evidence: Disassembly shows one await (GetAwaiter/get_IsCompleted/GetResult), state writes 0/-1/-2, SetResult/SetException calls, and a single RET at 0x21ff1c8; SetStateMachine is [DebuggerHidden] and empty in Cpp2IL; the exception path's callees are unresolved (U1).
  What would resolve it: Resolution of U1/U2, then a full contract built from the recovered MoveNext body plus the sibling windows (ctor, SetStateMachine) and the producer method.
- **U6** — Why four identical branch instructions sit between the epilogue RET (0x21ff1c8) and the exception path entry (0x21ff1e4) — padding, dead jump-table slots, or another artifact. They are unreachable per the census and were not counted as taken.
  Evidence: Linear capstone disassembly decodes 0x21ff1d4, 0x21ff1d8, 0x21ff1dc, 0x21ff1e0 as four identical 'b #0x21ff1e4' instructions; the census reachable_addresses list excludes all four and no census edge targets them.
  What would resolve it: The inventory's flow extraction notes for this window, or a wider disassembly showing what precedes/follows the window; does not block the verdict (unreachable either way).
- **U7** — Global async/event/coroutine coverage — no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
  Evidence: This record covers exactly one machine; the parent acceptance and the batch scope cover 449 T026 children, 458 events and 1147 closure candidates (per pilot record).
  What would resolve it: Per-child records for the remaining machines plus the discovery round for events/closures (parent T026 scope, not this child).

Excluded from `blocking_unknowns[]`: none. No prior unknown id was removed; cb U5 and d2 U1 had evidence updates from batch-28 measurement, with their ids, meanings and blocking status unchanged.

## New findings and divergences in batch-28

- Spec staleness (as recorded by batch-22): the spec lists `out/recon/il2cpp/libil2cpp.so` as 404/not versioned; the old path is 404 but the file is present at `il2cpp_in/libil2cpp.so` (SHA b63661fa…). It does not change the verdict: the .so alone cannot name BL targets (that needs the metadata table, now local) or the Task producer.
- .cs line citation corrected: machine struct line range in the owner .cs — prior 6-16 (notes.md), batch-28 measured 6-17. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- Standing rules applied, not re-verified here: table-header labels par 10 = parameters, par 11 = fields, stride 12, and the non-token block with 6,390 entries govern global-metadata.dat table parsing; no global-metadata table was parsed in this run (field offsets come from the .cs and the disassembly).
- U<n> ids are per-child and semantically unique within this child: each id denotes exactly one unknown, as in the prior contract.

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator/async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement covers the MoveNext inspection window only; sibling windows (ctor, Dispose, Current, Reset / SetStateMachine) were not recovered.
- The census metadata is copied verbatim, never re-typed; addresses cited here come from the capstone disassembly of the fresh .so or from the census/table records quoted verbatim.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7)**. Proposed verdict: **accept**. The child stays pending in the queue.
