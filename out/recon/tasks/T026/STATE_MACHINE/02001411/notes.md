# Notes — T026/STATE_MACHINE/02001411 (lote 29, Grupo B)

Machine: `<TrySwipeAsync>d__3`, typedef 5135, token `0x02001411`, owner `PWC.QA.RTA.RTAInput`. Base: index rev 2425, T026 rev 2289–2425 (SHA `54c246614c2f…`, counts 353/0/97/0/0/450); queue counts 743/11/175/20/1, total 950. Child state `pending`, disposition `excluded_reimplementation_scope_only`, dependencies `T022, T023, T024, T025`. Local work only: no GitHub write, no queue modification, no clone, no repo code executed.

**Proposed verdict: accept** — the batch-24 partial contract is confirmed by independent mechanical re-measurement from the fresh libil2cpp.so (see the gate below); the blocking set is carried in full with no silent narrowing; the claim stays `pending_candidate` and the child stays pending. Independent review adjudicates.

## Mechanical gate (this run)

- libil2cpp.so: 74,680,624 bytes, SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` (matches the expected SHA and the queue input_ref).
- MoveNext window 0x223312c..0x2233980 (2132 bytes): SHA-256 of the fresh .so bytes matches the census inspection.sha256: True; window bytes match the census .bin: True.
- Linear disassembly (capstone 5.0.7): 533 instructions; census reachable: 465; **CFG-reachable: 490** (gate set, BFS from the window entry over fallthrough + taken targets + resolved jump-table targets).
- CFG-reachable but not in the census set (25): 0x2233234, 0x2233238, 0x223323c, 0x2233240, 0x2233244, 0x2233248, 0x223324c, 0x2233250, 0x2233254, 0x2233258, 0x223325c, 0x2233260, 0x2233264, 0x2233268, 0x223326c, 0x2233270, 0x2233274, 0x2233278, 0x223327c, 0x2233280, 0x2233284, 0x2233288, 0x223328c, 0x2233290, 0x2233294.
- Unreachable run in the window: 0x2233814..0x22338bc (43 words).
- Strict taken count, CFG set: 47 (census taken: 43); only-in-CFG taken sites: 0x2233248, 0x2233260, 0x2233278, 0x2233294; only-in-census: . RET named separately, never counted as taken: 0x22337f0 (1).
- Calls: window 91, CFG-reachable 91 (census: 91); mismatches vs census: []; extra fresh calls vs census: [].
- Resolved BL sites (local metadata table): CFG 17 (9 distinct targets); unresolved BL sites: CFG 74, window 74 (20 distinct targets). Newly resolved in batch-29: .
- file_offset delta: 0x4000 (re-derived from this child's own census metadata_targets (17 pinned)). MoveNext file_offset: 0x222f12c.
- Metadata table (local, SHA 7d6a73ce…): 120,743 lines, 110,407 entries with a vaddr; all 110,407 give delta 0x4000. Table vaddr range 0x1c51210..0x3f9323c; no entry with vaddr in (0x23dcc04, 0x31956a4).
- State dispatch re-measured (byte jump table): 0x2233214 cmp w8, #3; 0x2233218 b.hi #0x2233298; 0x223321c adrp x9, #0xb56000; 0x2233220 add x9, x9, #0x6d6; 0x2233224 adr x10, #0x2233234; 0x2233228 ldrb w11, [x9, x8]; 0x223322c add x10, x10, x11, lsl #2; 0x2233230 br x10.
- Table vaddr/file_offset 0xb566d6 (first LOAD segment, delta 0x0); adrp target confirmed by raw word decode: True; adr target confirmed: True; table bytes (16): `0012060c030600000909090909090909` (SHA 2739058c71a7c642…); 4/4 targets verified as real instruction starts.
  - state 0 (entry 0) -> 0x2233234 (real instruction start)
  - state 1 (entry 18) -> 0x223327c (real instruction start)
  - state 2 (entry 6) -> 0x223324c (real instruction start)
  - state 3 (entry 12) -> 0x2233264 (real instruction start)

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAInput.cs` — 2576 bytes, SHA `839d6d18c5d24a30…` (copied from the prior batch dir; SHA identical to the prior copy).
- Machine struct: lines 39-55: `private struct <TrySwipeAsync>d__3 : IAsyncStateMachine`.
- Owner class: lines 3-75: `public static class RTAInput`.
- Fields (line: text):
  - 41: `public int <>1__state; //Field offset: 0x0`
  - 42: `public AsyncTaskMethodBuilder<Boolean> <>t__builder; //Field offset: 0x8`
  - 43: `public Component component; //Field offset: 0x20`
  - 44: `public float swipeXDelta; //Field offset: 0x28`
  - 45: `private Vector2 <worldPos>5__2; //Field offset: 0x2C`
  - 46: `private PointerEventData <eventData>5__3; //Field offset: 0x38`
  - 47: `private TaskAwaiter<PointerEventData> <>u__1; //Field offset: 0x40`
  - 48: `private TaskAwaiter <>u__2; //Field offset: 0x48`
- MoveNext() line 50 (empty body in Cpp2IL); SetStateMachine() line 53.
- Start function: [AsyncStateMachine(typeof(<TrySwipeAsync>d__3))] (line 72); `public static Task<Boolean> TrySwipeAsync(Component component, float swipeXDelta) { }` (line 73).
- StartCoroutine mentions in the owner file: 0; StopCoroutine: 0. No caller of the start function is visible in this file.
- What the .cs does NOT show: no MoveNext bytes, no state values, no yield order, no completion/error/cancel behavior, no Dispose/Current/Reset behavior, no factory/ctor bytes, no evidence that any code in the game ever runs this machine.

## Disassembly (flow, copied verbatim from the prior record unless marked batch-29)

- **prologue**: sub sp, sp, #0x80; str d12; stp d11/d10, d9/d8, x30/x25, x24/x23, x22/x21, x20/x19; adrp x20 + ldrb w8 (static-init guard, offset 0x706) + tbnz w8, #0, #0x2233200; then adrp+ldr+bl #0x1b886e8 initialisation calls.
- **state_field_access**: x19 holds 'this' (mov x19, x0 at 0x2233154). <>1__state is [x19] (offset 0x0): ldr w8, [x19] at 0x2233208. Field accesses match the Cpp2IL offsets: [x19, #0x20] component, [x19, #0x28] swipeXDelta (float, ldr s12), [x19, #0x2c] worldPos (Vector2, stp s0/s1 and ldp s9/s8), [x19, #0x38] eventData, [x19, #0x40] awaiter <>u__1, [x19, #0x48] awaiter <>u__2.
- **epilogue_tail**: 0x2233968 bl #0x3f93ab0; 0x223396c mov x20, x0; 0x2233970 bl #0x3f939f0; 0x2233974 mov x0, x20; 0x2233978 bl #0x1c4d150; 0x223397c bl #0x1914dc0 (last instruction in window; window ends at exclusive_stop 0x2233980, so no RET is in-window on this path).
- Unreachable block (prior): 0x2233234..0x2233294, 25 instructions.
- Unreachable block (prior): 0x2233814..0x22338bc, 43 instructions.
- Prior dispatch note (verbatim; the table reading in it is corrected in batch-29, see divergences): State dispatch IS present and partly measured: 0x2233208 ldr w8, [x19] (state); 0x2233214 cmp w8, #3; 0x2233218 b.hi #0x2233298 (first-run path for state -1 as unsigned); 0x223321c adrp x9, #0xb56000; 0x2233220 add x9, x9, #0x6d6 (table at vaddr 0x2d896d6); 0x2233224 adr x10, #0x2233234; 0x2233228 ldrb w11, [x9, x8]; 0x223322c add x10, x10, x11, lsl #2; 0x2233230 br x10 (census BR edge, target null, inside false). Table bytes read from il2cpp_in/libil2cpp.so at file offset 0x2d856d6 (probe_dispatch_table.bin): [183, 151, 84, 0] -> BR targets 0x2233510 (state 0), 0x2233490 (state 1), 0x2233384 (state 2), 0x2233234 (state 3). The four awaiter-load blocks at 0x2233234 / 0x223324c / 0x2233264 / 0x223327c (each: ldr awaiter from [x19, #0x40] or [x19, #0x48], stash to stack, clear field, set state to -1, branch to a GetResult continuation at 0x22332f8 / 0x223355c / 0x2233648 / 0x2233474) are NOT in the census reachable set, and only 0x2233234 coincides with a computed BR target (state 3); the other three blocks have no measured entry (no direct branch lands on them). The mapping state->resume-block therefore does not reconcile and is recorded as unknown U6, not interpreted as dispatch. The continuations the blocks branch to (0x22332f8, 0x2233474, 0x223355c, 0x2233648) ARE in the census reachable set. Capstone linear 533 vs census reachable 465: difference 68 = block 0x2233234-0x2233294 (25 insns, dispatch-entered resume region, entered via the BR, not via any direct edge) + block 0x2233814-0x22338bc (43 x 'b #0x22338c0', dead branch table, no entry). Census reachable set also includes 8 addresses after the RET at 0x22337f0 (0x22337f4-0x2233810: seven bl #0x1b88980 plus b #0x22338c0) - a fallthrough-after-RET modelling quirk, recorded not interpreted.

Resolved call targets in this run (site: name — file_offset basis in result.json):
- 0x22332b8: PWC.QA.RTA.RTAInput.GetComponentPosition_Internal (0x223210c)
- 0x22332c4: PWC.QA.RTA.RTAInput.PrepareInteractionAsync_Internal (0x223228c)
- 0x2233330: UnityEngine.Component.get_gameObject (0x3cc84e4)
- 0x22333d0: UnityEngine.Object.op_Inequality (0x3ccab90)
- 0x2233440: PWC.QA.RTA.RTAInput.PrepareInteractionAsync_Internal (0x223228c)
- 0x22334a4: UnityEngine.Cursor.set_lockState (0x3cbbd00)
- 0x22334b4: UnityEngine.Component.get_gameObject (0x3cc84e4)
- 0x2233538: PWC.QA.RTA.RTATasksUtils.SafeDelayAsync (0x2234fbc)
- 0x2233544: System.Threading.Tasks.Task.GetAwaiter (0x33cbf2c)
- 0x2233554: System.Runtime.CompilerServices.TaskAwaiter.get_IsCompleted (0x3283b04)
- 0x2233564: System.Runtime.CompilerServices.TaskAwaiter.GetResult (0x3283bd0)
- 0x2233574: UnityEngine.Component.get_gameObject (0x3cc84e4)
- 0x22335f4: UnityEngine.Cursor.set_lockState (0x3cbbd00)
- 0x2233624: PWC.QA.RTA.RTATasksUtils.SafeDelayAsync (0x2234fbc)
- 0x2233630: System.Threading.Tasks.Task.GetAwaiter (0x33cbf2c)
- 0x2233640: System.Runtime.CompilerServices.TaskAwaiter.get_IsCompleted (0x3283b04)
- 0x2233650: System.Runtime.CompilerServices.TaskAwaiter.GetResult (0x3283bd0)
Unresolved BL targets, CFG set (20 distinct): 0x1914dc0, 0x1b88694, 0x1b886e8, 0x1b886fc, 0x1b8885c, 0x1b88980, 0x1b88dac, 0x1c4d150, 0x23e2fe0, 0x23e3624, 0x25256dc, 0x2fc1134, 0x2fc1164, 0x2fdf860, 0x3077750, 0x3077980, 0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0.
Newly resolved in batch-29: none — the local metadata table names no target beyond the census pins for this child.

## file_offset

- Delta 0x4000: re-derived from this child's own census metadata_targets (17 pinned).
- MoveNext: vaddr 0x223312c → file_offset 0x222f12c.
- calls[] file_offset policy: verbatim from census metadata_targets where pinned; verbatim from the local metadata table where newly resolved in batch-29; derived by the delta (flagged as derived) otherwise; BLR has file_offset null (indirect call, no target). Each calls[] entry carries a `cfg_reachable` flag (whether its site is in the CFG-reachable gate set).

## Prior work (batch-24, carried verbatim)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12. Verdict: **partial**.
- Verdict reason, verbatim from `prior-batch-24/02001411/result.json`: "The recorded QA/automation exclusion is consistent with the owner namespace (PWC.QA.RTA) and with every named callee (QA-internal, UnityEngine, mscorlib), and no named callee reaches game code. But 74 of 91 call sites (20 distinct targets) have no metadata identity because metadata_methods.jsonl is absent from the repo, and 10 of those targets are real function prologues whose declaring type cannot be pinned, so the callee set cannot be proven game-free. No caller of TrySwipeAsync is visible in the owner file either, so the trigger check does not close. The child stays pending, documented."
- Prior census: bounded_flow_only, reachable 465 instructions, 91 call sites, 17 metadata_targets; inspection window 0x223312c..0x2233980, 2132 bytes, SHA `2683cadd8c461186…`, complete_body_proven False.
- Full prior package carried verbatim in `prior-batch-24/02001411/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

### Discrepancy (recorded, NOT corrected)

- The live T026 record for this child says `attempts=[]`, `review=null`, state `pending` — but executed batch-24 work exists (base main 5b583264, queue rev 2210, 2026-12-12) and was never imported into the queue. The same discrepancy was recorded for lotes 27/28 (batches 4/20/21/22 never imported). This run records it and does NOT correct it: importing prior work into the queue is the coordinator's decision.

## Blocking unknowns

The blocking set is the prior contract's full unknown set, carried verbatim. The scheduler unknown (U4) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity (declaring type, name, token) of 74 call sites / 20 distinct targets. The callee set therefore cannot be proven free of game code.
  Evidence: Census flow.calls: 91 sites, 17 with metadata_targets, 74 without (20 distinct targets). metadata_methods.jsonl is 404 on main (HEAD probe in the 02001410 run).
  What would resolve it: metadata_methods.jsonl (SHA 7d6a73ce...) + global-metadata.dat (SHA 1ea14cf5...) naming every BL target, or an equivalent metadata/codegen index.
- **U2** — Whether any of those 10 real functions is Assembly-CSharp game code (vs UnityEngine/mscorlib/runtime). Shape alone cannot rule game code out.
  Evidence: Range-read probes: 10 unnamed targets are real function prologues (0x1b88980, 0x1c4d150, 0x23e2fe0, 0x23e3624, 0x25256dc, 0x2fc1134, 0x2fc1164, 0x2fdf860, 0x3077750, 0x3077980), 23 sites total. First instructions recorded in unnamed_target_probes; no name is pinned for any of them.
  What would resolve it: Resolution of U1; with names, a namespace check per target.
- **U3** — What the epilogue's final call (0x1914dc0) does, and why its bytes are not ARM64 code in the verified .so. It may be a data address, a veneer, or a region whose purpose is not recoverable from the repo copy.
  Evidence: Final BL in the window (0x223397c) targets 0x1914dc0. Range read at file offset 0x1910dc0: 64 bytes (b32213e2..., identical first bytes to child 02001410) disassemble to 0 valid ARM64 instructions; .text+0x54. The repo .so is otherwise proven to be the census binary (MoveNext bytes byte-identical in the 02001410 run).
  What would resolve it: A symbolled/metadata-backed identification of 0x1914dc0, or the original binary's section map for .text start; out of scope for this static verdict.
- **U4** (scheduler unknown) — What triggers this machine: which QA harness (or game code) calls TrySwipeAsync, on what timing, and what happens on stop/host destruction. A public static entry point is callable from anywhere in principle.
  Evidence: RTAInput.cs (76 lines, SHA 839d6d18...): TrySwipeAsync is public static Task<Boolean> (lines 72-73); no caller of TrySwipeAsync appears in the file; no StartCoroutine/StopCoroutine mention (grep 0). The machine is Task-based async, not an IEnumerator coroutine.
  What would resolve it: Call-site resolution for TrySwipeAsync across the repo (needs a whole-repo index; not available from the per-child evidence) plus runtime observation; out of scope for this static child.
- **U5** — Dependency unknowns T022, T023, T024, T025 - the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. In particular T024 (pending, not reconciled) and T025 (partial) may establish helper/scheduler semantics this review cannot assume.
  Evidence: Queue record (tasks_main.json rev 2210): dependencies T022, T023, T024, T025; attempts [], review null. Parent acceptance lists T024 and T025 as blockers.
  What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish.
- **U6** — All lifecycle semantics: entry states, yield points, completion/error/cancel paths, exception edges, and the body beyond the inspection window. The state->resume-block mapping itself is RESOLVED in batch-29 (see evidence) and is no longer part of this unknown. No lifecycle contract is fabricated from this record.
  Evidence: Census: status bounded_flow_only, complete_body_proven false, exception_edges_recovered false; assumptions: 'All calls may return for this local graph; nonreturning/throwing callees are not classified', 'A next-metadata-start/capped range is an inspection bound, not body extent proof', 'State dispatch/yield/field semantics have not been recovered by this graph extraction.' Batch-29 CORRECTION of the prior dispatch reading: the prior worker read the table bytes from the WRONG file offset (0x2d856d6) — the adrp-operand trap documented in lote 23 (capstone prints the adrp page target as an absolute address; the prior worker added it to the PC page and subtracted the RX delta 0x4000). Re-read from the fresh .so at the correct address, vaddr/file_offset 0xb566d6 (first LOAD segment, delta 0x0; adrp target 0xb56000 confirmed by raw word decode, add #0x6d6): bytes 00 12 06 0c (SHA 2739058c71a7...), entries [0, 18, 6, 12] -> state 0 -> 0x2233234, state 1 -> 0x223327c, state 2 -> 0x223324c, state 3 -> 0x2233264. All four targets are real instruction starts and are EXACTLY the four awaiter-load resume blocks (each: ldr awaiter from [x19, #0x40] or [x19, #0x48], stash to stack, clear field, set state to -1, branch to a GetResult continuation at 0x22332f8 / 0x2233474 / 0x223355c / 0x2233648). The state->resume-block mapping RECONCILES. The CFG walk confirms the 25 resume instructions reachable (490 vs census 465) with 4 extra taken sites (the block-ending branches 0x2233248, 0x2233260, 0x2233278, 0x2233294).
  What would resolve it: A complete-body proof (full MoveNext extent + sibling windows: ctor, SetStateMachine, builder completion) plus exception-edge recovery; depends on U1/U5. The dispatch-table part is already resolved by the batch-29 re-read above.
- **U7** — Why the compiler emitted the dead 43-branch block. (The post-RET addresses are resolved in batch-29: they are genuine `cbz x0` branch targets, not a fallthrough quirk — see evidence.) Neither affects the measured flow, but the purpose of the dead block is unproven.
  Evidence: Capstone: 43-instruction block 0x2233814-0x22338bc, every instruction 'b #0x22338c0'; no branch target lands inside it (only landing found is adr x10 at 0x2233224 into the dispatch region); no entry from the BR (computed BR targets do not include it); census reachable set excludes it. Separately the census reachable set includes 8 addresses after the RET at 0x22337f0 (0x22337f4-0x2233810), a fallthrough-after-RET modelling quirk. Batch-29 update: the post-RET part is RESOLVED — the 8 addresses after the `ret` at 0x22337f0 (0x22337f4-0x2233810) are genuine branch targets: seven `cbz x0` branches (0x22332c8, 0x2233328, 0x2233444, 0x22334ac, 0x223353c, 0x223356c, 0x2233628) land in the shared block of seven `bl #0x1b88980` plus a `b #0x22338c0`. The prior 'fallthrough-after-RET modelling quirk' explanation was wrong. Only the dead 43-branch block's purpose stays unknown.
  What would resolve it: A full-body disassembly with the surrounding methods' layout, or compiler-output knowledge for this IL2CPP build; not needed for the verdict.
- **U8** — Global async/event/coroutine coverage - nothing in this record claims anything about the other 448 T026 children, the 458 events or the 1147 closure candidates.
  Evidence: This record covers exactly one of 449 T026 children; the census/queue context mentions 458 events and 1147 closure candidates as a separate discovery round.
  What would resolve it: Per-child verdicts for the remaining children plus the discovery round for events/closures (parent T026 scope, not this child).

Excluded from `blocking_unknowns[]`: none. No prior unknown id was removed; fe U5, 01 U1/U5, 10 U6 and 11 U6/U7 had evidence updates from batch-29 measurement, with their ids and blocking status unchanged (11 U6's unknown text was narrowed to remove the now-resolved dispatch-mapping clause, and 11 U7's to remove the now-resolved post-RET clause; the ids and blocking status are unchanged).

## New findings and divergences in batch-29

- Spec staleness (as recorded by batch-24): the spec lists `out/recon/il2cpp/libil2cpp.so` as 404/not versioned; the old path is 404 but the file is present at `il2cpp_in/libil2cpp.so` (SHA b63661fa…). It does not change the verdict: the .so alone cannot name BL targets (that needs the metadata table, now local) or the Task producer.
- Jump-table reading CORRECTED (prior error): the batch-24 record read the table from file offset 0x2d856d6 (adrp-operand trap) and got bytes [183, 151, 84, 0], which do not reconcile. Re-read at the correct address 0xb566d6 (first LOAD segment, delta 0x0; adrp target confirmed by raw word decode): bytes 00 12 06 0c, entries [0, 18, 6, 12] -> state 0 -> 0x2233234, state 1 -> 0x223327c, state 2 -> 0x223324c, state 3 -> 0x2233264 — exactly the four awaiter-load resume blocks. The state->resume-block mapping RECONCILES. U6 narrowed accordingly; the rest of lifecycle semantics stays unknown.
- The dead block of 43 `b #0x22338c0` (0x2233814–0x22338bc) is confirmed unreachable by the CFG walk. The census post-RET quirk is CORRECTED: the 8 addresses after the `ret` at 0x22337f0 (0x22337f4–0x2233810) are NOT fallthrough artifacts — the CFG walk reaches them via seven `cbz x0` branches (0x22332c8, 0x2233328, 0x2233444, 0x22334ac, 0x223353c, 0x223356c, 0x2233628) targeting into a shared block of seven `bl #0x1b88980` plus a `b #0x22338c0`. The prior 'fallthrough after ret' explanation was wrong; the addresses are genuine branch targets.
- Standing rules applied, not re-verified here: table-header labels par 10 = parameters, par 11 = fields, stride 12, and the non-token block with 6,390 entries govern global-metadata.dat table parsing; no global-metadata table was parsed in this run (field offsets come from the .cs and the disassembly).
- U<n> ids are per-child and semantically unique within this child: each id denotes exactly one unknown, as in the prior contract.

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement covers the MoveNext inspection window only; sibling windows (ctor, SetStateMachine) were not recovered.
- The census metadata is copied verbatim, never re-typed; addresses cited here come from the capstone disassembly of the fresh .so or from the census/table records quoted verbatim.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. Proposed verdict: **accept**. The child stays pending in the queue.
