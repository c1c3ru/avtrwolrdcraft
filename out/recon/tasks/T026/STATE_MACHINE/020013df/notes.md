# Notes — T026/STATE_MACHINE/020013df (lote 28, Grupo B)

Machine: `<StartTests>d__0`, typedef 5085, token `0x020013df`, owner `PWC.QA.RTA.RTAPanelStoreSettingsPageUI`. Base: index rev 2425, T026 rev 2289–2425 (SHA `54c246614c2f…`, counts 353/0/97/0/0/450); queue counts 743/11/175/20/1, total 950. Child state `pending`, disposition `excluded_reimplementation_scope_only`, dependencies `T022, T023, T024, T025`. Local work only: no GitHub write, no queue modification, no clone, no repo code executed.

**Proposed verdict: accept** — the batch-22 partial contract is confirmed by independent mechanical re-measurement from the fresh libil2cpp.so (see the gate below); the blocking set is carried in full with no silent narrowing; the claim stays `pending_candidate` and the child stays pending. Independent review adjudicates.

## Mechanical gate (this run)

- libil2cpp.so downloaded fresh: 74,680,624 bytes, SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` (matches the expected SHA and the queue input_ref).
- MoveNext window 0x21ff53c..0x21ff844 (776 bytes): SHA-256 of the fresh .so bytes matches the census inspection.sha256: True.
- Linear disassembly (capstone 5.0.7): 194 instructions; census reachable: 182; reachable-not-disassembled: []; linear-not-reachable: 12 (0x21ff788, 0x21ff78c, 0x21ff790, 0x21ff794, 0x21ff798, 0x21ff79c, 0x21ff7a0, 0x21ff7a4, 0x21ff7a8, 0x21ff7ac, 0x21ff7b0, 0x21ff7b4).
- Strict taken count: 15 (census taken: 15); taken sites match the census: True. RET named separately, never counted as taken: 0x21ff774 (1).
- Calls: 36 fresh (census: 36); mismatches vs census: []; extra fresh calls vs census: 0.
- Resolved BL sites (local metadata table): 9 (9 distinct targets); unresolved BL sites: 27 (15 distinct targets).
- file_offset delta: 0x4000 (re-derived from this child's own census metadata_targets (9 pinned)). MoveNext file_offset: 0x21fb53c.
- Metadata table (local, SHA 7d6a73ce…): 120,743 lines, 110,407 entries with a vaddr; all 110,407 give delta 0x4000. Table vaddr range 0x1c51210..0x3f9323c; no entry with vaddr in (0x23dcc04, 0x31956a4).
- State dispatch re-measured: 0x21ff5b0 ldr w8, [x19]; 0x21ff5b4 cbz w8, #0x21ff730.
- Exception-path variant re-measured: 0x21ff7c0 b.ne #0x21ff838 (b.ne).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAPanelStoreSettingsPageUI.cs` — 785 bytes, SHA `29b6d07729dcd4ea…` (fresh download, identical to the batch-22 copy).
- Machine class: lines 6-18: `private struct <StartTests>d__0 : IAsyncStateMachine`.
- Fields (line: text):
- MoveNext() line 13 (empty body in Cpp2IL); SetStateMachine() line 16.
- Start function: [AsyncStateMachine(typeof(<StartTests>d__0))] (line 27); `public virtual void StartTests() { }` (line 28).
- StartCoroutine mentions in the owner file: 0; StopCoroutine: 0. No caller of the start function is visible in this file.
- What the .cs does NOT show: no MoveNext bytes, no state values, no yield order, no completion/error/cancel behavior, no Dispose/Current/Reset behavior, no factory/ctor bytes, no evidence that any code in the game ever runs this machine.

## Disassembly (flow, copied verbatim from the prior record unless marked batch-28)

- **prologue**: 0x21ff53c-0x21ff5a8: stack frame + six one-time static-init guards (ldrb + tbnz to 0x21ff5ac; BL 0x1b886e8 x6, unresolved).
- **state_dispatch**: 0x21ff5ac-0x21ff5b4: ldr w8,[x19] (state field, offset 0x0 per .cs); cbz w8 -> 0x21ff730 (state==0 resume path); nonzero falls through to the entry path.
- **entry_path_log**: 0x21ff5b8-0x21ff648: x20=[x19,#0x28] (<>4__this, the owner instance); cbz x20 -> 0x21ff778 (BL 0x1b88980 throw path); two ints read from [x20,#0x50] and [x20,#0x54] (base-class _currentStartIndex/_currentEndIndex), each passed through BL 0x1b88864 (unresolved) and combined by BL System.String.Format (0x31e040c); BL UnityEngine.Component.get_gameObject (0x3cc84e4) on the owner; BL UnityEngine.Debug.Log (0x3ca5680) with the formatted string and the gameObject.
- **entry_path_await**: 0x21ff64c-0x21ff6d8: static manager object loaded; [x0,#0xb8] -> [x8,#0x28]; cbz x0 -> 0x21ff77c (BL 0x1b88980 throw path); ldp w1,w9,[x20,#0x50] (start/end indexes), w2=w9-w1 (count); BL 0x2c558d0 (unresolved) -> x0; then BL PWC.QA.RTA.RTAManager.StartTestsAsync (0x22221b4) with that result as an argument; cbz x0 -> 0x21ff780 (BL 0x1b88980 throw path).
- **await_setup**: 0x21ff6dc-0x21ff72c: BL Task.GetAwaiter (0x33cbf2c); BL TaskAwaiter.get_IsCompleted (0x3283b04); tbnz w0 -> 0x21ff744 (already completed); else state:=0 (0x21ff6f8), awaiter stored at [x19,#0x30] (matches .cs <>u__1 offset 0x30), BL 0x1b88694 (unresolved), BL 0x24e1dc0 (unresolved, await-suspension wiring), b 0x21ff764 (epilogue).
- **resume_path**: 0x21ff730-0x21ff744: awaiter reloaded from [x19,#0x30], state:=-1 (0x21ff734-0x21ff740), then BL TaskAwaiter.GetResult (0x3283bd0), state:=-2 (0x21ff750), BL AsyncVoidMethodBuilder.SetResult (0x3284328), fall through to epilogue.
- **epilogue**: 0x21ff764-0x21ff774: ldp restore, ldr x30, add sp, ret (single RET, 0x21ff774).
- **exception_path**: 0x21ff7b8-0x21ff840: mov x20,x0; cmp w1,#1; b.ne 0x21ff838; BL 0x3f939e0, BL 0x1b886fc, BL 0x1b88dac (all unresolved); tbz w0 -> 0x21ff810; else BL 0x3f939f0, state:=-2, BL AsyncVoidMethodBuilder.SetException (0x3284498), b 0x21ff764; 0x21ff810 branch: mov w0,#8, BL 0x3f93aa0, BL 0x3f93ab0, BL 0x3f939f0; 0x21ff838 tail: mov x0,x20, BL 0x1c4d150, BL 0x1914dc0 (unresolved), fallthrough to 0x21ff844 (exclusive_stop / next_metadata_start, outside the window).
- **state_values_written**: 0 (suspend, 0x21ff6f8), -1 (resume, 0x21ff734), -2 (complete, 0x21ff750 and 0x21ff7f4). Observed writes only; no semantic state table is claimed.
- **field_offset_crosscheck**: Disassembly addressing agrees with .cs field offsets: state at [x19] (offset 0x0), builder base at x19+8 (0x21ff718; offset 0x8), owner instance at [x19,#0x28] (offset 0x28, <>4__this), awaiter at [x19,#0x30] (offset 0x30, <>u__1), start/end indexes at [x20,#0x50]/[x20,#0x54] (base-class _currentStartIndex/_currentEndIndex).

Resolved call targets in this run (site: name — file_offset basis in result.json):
- 0x21ff60c: System.String.Format (0x31e040c)
- 0x21ff61c: UnityEngine.Component.get_gameObject (0x3cc84e4)
- 0x21ff648: UnityEngine.Debug.Log (0x3ca5680)
- 0x21ff6d4: PWC.QA.RTA.RTAManager.StartTestsAsync (0x22221b4)
- 0x21ff6e0: System.Threading.Tasks.Task.GetAwaiter (0x33cbf2c)
- 0x21ff6f0: System.Runtime.CompilerServices.TaskAwaiter.get_IsCompleted (0x3283b04)
- 0x21ff74c: System.Runtime.CompilerServices.TaskAwaiter.GetResult (0x3283bd0)
- 0x21ff760: System.Runtime.CompilerServices.AsyncVoidMethodBuilder.SetResult (0x3284328)
- 0x21ff808: System.Runtime.CompilerServices.AsyncVoidMethodBuilder.SetException (0x3284498)
Unresolved BL targets (site count per target is in result.json; file_offset derived, NOT metadata-pinned): 0x1914dc0, 0x1b88694, 0x1b886e8, 0x1b886fc, 0x1b8885c, 0x1b88864, 0x1b88980, 0x1b88dac, 0x1c4d150, 0x24e1dc0, 0x2c558d0, 0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0.

Full linear listing (capstone 5.0.7, from the fresh .so window bytes):

```
0x21ff53c sub sp, sp, #0x40
0x21ff540 str x30, [sp, #0x10]
0x21ff544 stp x22, x21, [sp, #0x20]
0x21ff548 stp x20, x19, [sp, #0x30]
0x21ff54c adrp x20, #0x44fd000
0x21ff550 ldrb w8, [x20, #0x5c0]
0x21ff554 mov x19, x0
0x21ff558 tbnz w8, #0, #0x21ff5ac
0x21ff55c adrp x0, #0x41d3000
0x21ff560 ldr x0, [x0, #0xa88]
0x21ff564 bl #0x1b886e8
0x21ff568 adrp x0, #0x41ac000
0x21ff56c ldr x0, [x0, #0xae8]
0x21ff570 bl #0x1b886e8
0x21ff574 adrp x0, #0x41ad000
0x21ff578 ldr x0, [x0, #0xb78]
0x21ff57c bl #0x1b886e8
0x21ff580 adrp x0, #0x41d3000
0x21ff584 ldr x0, [x0, #0xa90]
0x21ff588 bl #0x1b886e8
0x21ff58c adrp x0, #0x41d3000
0x21ff590 ldr x0, [x0, #0x950]
0x21ff594 bl #0x1b886e8
0x21ff598 adrp x0, #0x41d3000
0x21ff59c ldr x0, [x0, #0xa98]
0x21ff5a0 bl #0x1b886e8
0x21ff5a4 mov w8, #1
0x21ff5a8 strb w8, [x20, #0x5c0]
0x21ff5ac str xzr, [sp, #0x18]
0x21ff5b0 ldr w8, [x19]
0x21ff5b4 cbz w8, #0x21ff730
0x21ff5b8 ldr x20, [x19, #0x28]
0x21ff5bc cbz x20, #0x21ff778
0x21ff5c0 adrp x22, #0x41ad000
0x21ff5c4 ldr x22, [x22, #0xb78]
0x21ff5c8 ldr w8, [x20, #0x50]
0x21ff5cc ldr x0, [x22]
0x21ff5d0 str w8, [sp, #0xc]
0x21ff5d4 add x1, sp, #0xc
0x21ff5d8 bl #0x1b88864
0x21ff5dc mov x21, x0
0x21ff5e0 ldr w8, [x20, #0x54]
0x21ff5e4 ldr x0, [x22]
0x21ff5e8 str w8, [sp, #8]
0x21ff5ec add x1, sp, #8
0x21ff5f0 bl #0x1b88864
0x21ff5f4 adrp x8, #0x41d3000
0x21ff5f8 ldr x8, [x8, #0xa98]
0x21ff5fc mov x2, x0
0x21ff600 ldr x0, [x8]
0x21ff604 mov x1, x21
0x21ff608 mov x3, xzr
0x21ff60c bl #0x31e040c
0x21ff610 mov x21, x0
0x21ff614 mov x0, x20
0x21ff618 mov x1, xzr
0x21ff61c bl #0x3cc84e4
0x21ff620 adrp x8, #0x41ac000
0x21ff624 ldr x8, [x8, #0xae8]
0x21ff628 mov x22, x0
0x21ff62c ldr x0, [x8]
0x21ff630 ldr w8, [x0, #0xe0]
0x21ff634 cbnz w8, #0x21ff63c
0x21ff638 bl #0x1b8885c
0x21ff63c mov x0, x21
0x21ff640 mov x1, x22
0x21ff644 mov x2, xzr
0x21ff648 bl #0x3ca5680
0x21ff64c adrp x21, #0x41d3000
0x21ff650 ldr x21, [x21, #0x950]
0x21ff654 ldr x0, [x21]
0x21ff658 ldr w8, [x0, #0xe0]
0x21ff65c cbnz w8, #0x21ff664
0x21ff660 bl #0x1b8885c
0x21ff664 adrp x22, #0x44fd000
0x21ff668 ldrb w8, [x22, #0x5ec]
0x21ff66c cbnz w8, #0x21ff684
0x21ff670 adrp x0, #0x41d3000
0x21ff674 ldr x0, [x0, #0x950]
0x21ff678 bl #0x1b886e8
0x21ff67c mov w8, #1
0x21ff680 strb w8, [x22, #0x5ec]
0x21ff684 ldr x0, [x21]
0x21ff688 ldr w8, [x0, #0xe0]
0x21ff68c cbnz w8, #0x21ff698
0x21ff690 bl #0x1b8885c
0x21ff694 ldr x0, [x21]
0x21ff698 ldr x8, [x0, #0xb8]
0x21ff69c ldr x0, [x8, #0x28]
0x21ff6a0 cbz x0, #0x21ff77c
0x21ff6a4 adrp x8, #0x41d3000
0x21ff6a8 ldr x8, [x8, #0xa90]
0x21ff6ac ldp w1, w9, [x20, #0x50]
0x21ff6b0 ldr x3, [x8]
0x21ff6b4 sub w2, w9, w1
0x21ff6b8 bl #0x2c558d0
0x21ff6bc mov x2, x0
0x21ff6c0 mov w0, #1
0x21ff6c4 mov w4, #1
0x21ff6c8 mov w1, wzr
0x21ff6cc mov x3, xzr
0x21ff6d0 mov x5, xzr
0x21ff6d4 bl #0x22221b4
0x21ff6d8 cbz x0, #0x21ff780
0x21ff6dc mov x1, xzr
0x21ff6e0 bl #0x33cbf2c
0x21ff6e4 str x0, [sp, #0x18]
0x21ff6e8 add x0, sp, #0x18
0x21ff6ec mov x1, xzr
0x21ff6f0 bl #0x3283b04
0x21ff6f4 tbnz w0, #0, #0x21ff744
0x21ff6f8 str wzr, [x19]
0x21ff6fc ldr x8, [sp, #0x18]
0x21ff700 mov x0, x19
0x21ff704 str x8, [x0, #0x30]!
0x21ff708 mov x1, xzr
0x21ff70c bl #0x1b88694
0x21ff710 adrp x8, #0x41d3000
0x21ff714 ldr x8, [x8, #0xa88]
0x21ff718 add x0, x19, #8
0x21ff71c ldr x3, [x8]
0x21ff720 add x1, sp, #0x18
0x21ff724 mov x2, x19
0x21ff728 bl #0x24e1dc0
0x21ff72c b #0x21ff764
0x21ff730 ldr x8, [x19, #0x30]
0x21ff734 mov w9, #-1
0x21ff738 str x8, [sp, #0x18]
0x21ff73c str xzr, [x19, #0x30]
0x21ff740 str w9, [x19]
0x21ff744 add x0, sp, #0x18
0x21ff748 mov x1, xzr
0x21ff74c bl #0x3283bd0
0x21ff750 mov w8, #-2
0x21ff754 str w8, [x19], #8
0x21ff758 mov x0, x19
0x21ff75c mov x1, xzr
0x21ff760 bl #0x3284328
0x21ff764 ldp x20, x19, [sp, #0x30]
0x21ff768 ldp x22, x21, [sp, #0x20]
0x21ff76c ldr x30, [sp, #0x10]
0x21ff770 add sp, sp, #0x40
0x21ff774 ret 
0x21ff778 bl #0x1b88980
0x21ff77c bl #0x1b88980
0x21ff780 bl #0x1b88980
0x21ff784 b #0x21ff7b8
0x21ff788 b #0x21ff7b8
0x21ff78c b #0x21ff7b8
0x21ff790 b #0x21ff7b8
0x21ff794 b #0x21ff7b8
0x21ff798 b #0x21ff7b8
0x21ff79c b #0x21ff7b8
0x21ff7a0 b #0x21ff7b8
0x21ff7a4 b #0x21ff7b8
0x21ff7a8 b #0x21ff7b8
0x21ff7ac b #0x21ff7b8
0x21ff7b0 b #0x21ff7b8
0x21ff7b4 b #0x21ff7b8
0x21ff7b8 mov x20, x0
0x21ff7bc cmp w1, #1
0x21ff7c0 b.ne #0x21ff838
0x21ff7c4 mov x0, x20
0x21ff7c8 bl #0x3f939e0
0x21ff7cc mov x20, x0
0x21ff7d0 adrp x0, #0x41ae000
0x21ff7d4 ldr x0, [x0, #0xd8]
0x21ff7d8 bl #0x1b886fc
0x21ff7dc ldr x8, [x20]
0x21ff7e0 ldr x1, [x8]
0x21ff7e4 bl #0x1b88dac
0x21ff7e8 tbz w0, #0, #0x21ff810
0x21ff7ec ldr x20, [x20]
0x21ff7f0 bl #0x3f939f0
0x21ff7f4 mov w8, #-2
0x21ff7f8 str w8, [x19], #8
0x21ff7fc mov x0, x19
0x21ff800 mov x1, x20
0x21ff804 mov x2, xzr
0x21ff808 bl #0x3284498
0x21ff80c b #0x21ff764
0x21ff810 mov w0, #8
0x21ff814 bl #0x3f93aa0
0x21ff818 ldr x8, [x20]
0x21ff81c str x8, [x0]
0x21ff820 adrp x1, #0x3f99000
0x21ff824 add x1, x1, #0xd88
0x21ff828 mov x2, xzr
0x21ff82c bl #0x3f93ab0
0x21ff830 mov x20, x0
0x21ff834 bl #0x3f939f0
0x21ff838 mov x0, x20
0x21ff83c bl #0x1c4d150
0x21ff840 bl #0x1914dc0
```

## file_offset

- Delta 0x4000: re-derived from this child's own census metadata_targets (9 pinned).
- MoveNext: vaddr 0x21ff53c → file_offset 0x21fb53c.
- calls[] file_offset policy: verbatim from census metadata_targets where pinned; verbatim from the local metadata table where newly resolved in batch-28; derived by the delta (flagged as derived) otherwise; BLR has file_offset null (indirect call, no target).

## Prior work (batch-22, carried verbatim)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12. Verdict: **partial**.
- Verdict reason, verbatim from `prior-batch-22/020013df/result.json`: "Exclusion as recorded is consistent with what bytes + .cs show (QA RTA panel, async void StartTests, awaited Task produced by PWC.QA.RTA.RTAManager.StartTestsAsync, only QA/Unity/mscorlib callees resolved), but hidden_dependency_proof is NOT PROVEN: 27 of 36 BL targets have no metadata target and cannot be named without metadata_methods.jsonl (404 on main), including 0x2c558d0 whose return value is passed as an argument to StartTestsAsync and the 0x1b88864 pair feeding String.Format. The child stays pending."
- Prior census: bounded_flow_only, reachable 182 instructions, 36 call sites, 9 metadata_targets; inspection window 0x21ff53c..0x21ff844, 776 bytes, SHA `179a5992854e3572…`, complete_body_proven False.
- Full prior package carried verbatim in `prior-batch-22/020013df/` (files and SHA-256 in `result.json`, section `prior_work.files`); the _fresh22 census files are copied there as `_fresh22-census.json` / `_fresh22-census.bin` (no batch-22 census files exist to compare — the _fresh22 files are the only census copy).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

### Discrepancy (recorded, NOT corrected)

- The live T026 record for this child says `attempts=[]`, `review=null`, state `pending` — but executed batch-22 work exists (base main 5b583264, queue rev 2210, 2026-12-12) and was never imported into the queue. The same discrepancy was recorded for lote 27 (batches 4/20/21 never imported). This run records it and does NOT correct it: importing prior work into the queue is the coordinator's decision.

## Blocking unknowns

The blocking set is the prior contract's full unknown set, carried verbatim. The scheduler unknown (U3) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity of 27 of 36 call targets — whether any of them reaches game code (namespaces outside QA/lobby/automation) that the reimplementation would need. This is the blocker for hidden_dependency_proof.
  Evidence: Census calls list (36 BL) vs metadata_targets: only 9 have metadata_targets. Unresolved: 0x1b886e8 (7 sites), 0x1b88864 (0x21ff5d8, 0x21ff5f0), 0x1b8885c (3 sites), 0x1b88694 (0x21ff70c), 0x24e1dc0 (0x21ff728, await-suspension wiring), 0x1b88980 (0x21ff778, 0x21ff77c, 0x21ff780), 0x3f939e0 (0x21ff7c8), 0x1b886fc (0x21ff7d8), 0x1b88dac (0x21ff7e4), 0x3f939f0 (0x21ff7f0, 0x21ff834), 0x3f93aa0 (0x21ff814), 0x3f93ab0 (0x21ff82c), 0x1c4d150 (0x21ff83c), 0x1914dc0 (0x21ff840), 0x2c558d0 (0x21ff6b8).
  What would resolve it: metadata_methods.jsonl (SHA 7d6a73ce..., 404 on main) mapping each BL target vaddr to a method, plus global-metadata.dat (SHA 1ea14cf5..., 404 on main) for declaring types.
- **U2** — What 0x2c558d0 computes (plausibly a test-range/list for the given indexes, but unproven) and what RTAManager.StartTestsAsync does internally — which tests it runs, what game state it touches, and what its Task's completion means.
  Evidence: BL 0x2c558d0 at 0x21ff6b8 takes the manager object and the start/end indexes (w2 = end-start) and returns the value passed as an argument (x2) to RTAManager.StartTestsAsync at 0x21ff6d4. No metadata target names 0x2c558d0, and StartTestsAsync's own body was not examined in this run.
  What would resolve it: metadata_methods.jsonl for 0x2c558d0; the census/disassembly of RTAManager.StartTestsAsync (its own MoveNext, if async) and of whatever test runner it drives.
- **U3** (scheduler unknown) — Trigger proof — whether anything outside the QA panel ever calls StartTests, and what the button wiring actually invokes at runtime. The visible chain is QA-only, but it is a name-level observation, not a byte-proven call graph.
  Evidence: Owner .cs has no caller of StartTests and 0 StartCoroutine mentions; the two base-class files show only the QA button-press local function and the abstract StartTests(). All Cpp2IL bodies are empty.
  What would resolve it: Call-site resolution for StartTests (callers of the virtual override) plus the Unity UI wiring for _startTestsButton; runtime observation if static resolution stays ambiguous.
- **U4** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. The exclusion review is likewise incomplete: it documents the recorded exclusion, it does not prove it hides nothing.
  Evidence: Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; no T022-T025 record was examined in this run. Parent acceptance lists T024 and T025 as blockers.
  What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish (especially the call-target mapping U1 and the StartTestsAsync internals U2).
- **U5** — Full lifecycle behaviour: what the awaited test run does, completion/error/cancel paths beyond the observed branches, Dispose/Current/Reset (async machine: SetStateMachine behaviour), and any memory/callback/dependency effects. Nothing about which tests run or what happens on panel destruction is measured.
  Evidence: Disassembly shows one await (of StartTestsAsync), state writes 0/-1/-2, SetResult/SetException calls, and a single RET at 0x21ff774; SetStateMachine is [DebuggerHidden] and empty in Cpp2IL; the exception path's callees are unresolved (U1).
  What would resolve it: Resolution of U1/U2, then a full contract built from the recovered MoveNext body plus the sibling windows (ctor, SetStateMachine) and the StartTestsAsync method.
- **U6** — Why twelve identical branch instructions sit between the throw-path entries (0x21ff778-0x21ff784) and the exception path entry (0x21ff7b8) — padding, dead jump-table slots, or another artifact. They are unreachable per the census and were not counted as taken.
  Evidence: Linear capstone disassembly decodes 0x21ff788-0x21ff7b4 as twelve identical 'b #0x21ff7b8' instructions; the census reachable_addresses list excludes all twelve and no census edge targets them.
  What would resolve it: The inventory's flow extraction notes for this window, or a wider disassembly showing what precedes/follows the window; does not block the verdict (unreachable either way).
- **U7** — Global async/event/coroutine coverage — no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
  Evidence: This record covers exactly one machine; the parent acceptance and the batch scope cover 449 T026 children, 458 events and 1147 closure candidates (per pilot record).
  What would resolve it: Per-child records for the remaining machines plus the discovery round for events/closures (parent T026 scope, not this child).

Excluded from `blocking_unknowns[]`: none. No prior unknown id was removed; cb U5 and d2 U1 had evidence updates from batch-28 measurement, with their ids, meanings and blocking status unchanged.

## New findings and divergences in batch-28

- Spec staleness (as recorded by batch-22): the spec lists `out/recon/il2cpp/libil2cpp.so` as 404/not versioned; the old path is 404 but the file is present at `il2cpp_in/libil2cpp.so` (SHA b63661fa…). It does not change the verdict: the .so alone cannot name BL targets (that needs the metadata table, now local) or the Task producer.
- .cs line citation corrected: machine struct line range in the owner .cs — prior 6-17 (notes.md), batch-28 measured 6-18. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- Standing rules applied, not re-verified here: table-header labels par 10 = parameters, par 11 = fields, stride 12, and the non-token block with 6,390 entries govern global-metadata.dat table parsing; no global-metadata table was parsed in this run (field offsets come from the .cs and the disassembly).
- U<n> ids are per-child and semantically unique within this child: each id denotes exactly one unknown, as in the prior contract.

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator/async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement covers the MoveNext inspection window only; sibling windows (ctor, Dispose, Current, Reset / SetStateMachine) were not recovered.
- The census metadata is copied verbatim, never re-typed; addresses cited here come from the capstone disassembly of the fresh .so or from the census/table records quoted verbatim.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7)**. Proposed verdict: **accept**. The child stays pending in the queue.
