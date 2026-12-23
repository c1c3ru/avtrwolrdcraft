# Notes — T026/STATE_MACHINE/02001410 (lote 29, Grupo B)

Machine: `<TryClickAsync>d__2`, typedef 5134, token `0x02001410`, owner `PWC.QA.RTA.RTAInput`. Base: index rev 2425, T026 rev 2289–2425 (SHA `54c246614c2f…`, counts 353/0/97/0/0/450); queue counts 743/11/175/20/1, total 950. Child state `pending`, disposition `excluded_reimplementation_scope_only`, dependencies `T022, T023, T024, T025`. Local work only: no GitHub write, no queue modification, no clone, no repo code executed.

**Proposed verdict: accept** — the batch-24 partial contract is confirmed by independent mechanical re-measurement from the fresh libil2cpp.so (see the gate below); the blocking set is carried in full with no silent narrowing; the claim stays `pending_candidate` and the child stays pending. Independent review adjudicates.

## Mechanical gate (this run)

- libil2cpp.so: 74,680,624 bytes, SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` (matches the expected SHA and the queue input_ref).
- MoveNext window 0x2232a00..0x22330b0 (1712 bytes): SHA-256 of the fresh .so bytes matches the census inspection.sha256: True; window bytes match the census .bin: True.
- Linear disassembly (capstone 5.0.7): 428 instructions; census reachable: 394; **CFG-reachable: 394** (gate set, BFS from the window entry over fallthrough + taken targets + resolved jump-table targets).
- CFG-reachable set equals the census reachable set exactly.
- Unreachable run in the window: 0x2232f78..0x2232ffc (34 words).
- Strict taken count, CFG set: 45 (census taken: 45); only-in-CFG taken sites: ; only-in-census: . RET named separately, never counted as taken: 0x2232d08 (1).
- Calls: window 78, CFG-reachable 78 (census: 78); mismatches vs census: []; extra fresh calls vs census: [].
- Resolved BL sites (local metadata table): CFG 15 (8 distinct targets); unresolved BL sites: CFG 63, window 63 (20 distinct targets). Newly resolved in batch-29: .
- file_offset delta: 0x4000 (re-derived from this child's own census metadata_targets (15 pinned)). MoveNext file_offset: 0x222ea00.
- Metadata table (local, SHA 7d6a73ce…): 120,743 lines, 110,407 entries with a vaddr; all 110,407 give delta 0x4000. Table vaddr range 0x1c51210..0x3f9323c; no entry with vaddr in (0x23dcc04, 0x31956a4).
- State dispatch re-measured (comparison chain, no jump table): 0x2232ad0 ldr w8, [x19]; 0x2232ad4 ldr x22, [x22, #0x690]; 0x2232ad8 cbz w8, #0x2232b28.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAInput.cs` — 2576 bytes, SHA `839d6d18c5d24a30…` (copied from the prior batch dir; SHA identical to the prior copy).
- Machine struct: lines 23-36: `private struct <TryClickAsync>d__2 : IAsyncStateMachine`.
- Owner class: lines 3-75: `public static class RTAInput`.
- Fields (line: text):
  - 25: `public int <>1__state; //Field offset: 0x0`
  - 26: `public AsyncTaskMethodBuilder<Boolean> <>t__builder; //Field offset: 0x8`
  - 27: `public Component component; //Field offset: 0x20`
  - 28: `private TaskAwaiter<PointerEventData> <>u__1; //Field offset: 0x28`
  - 29: `private TaskAwaiter <>u__2; //Field offset: 0x30`
- MoveNext() line 31 (empty body in Cpp2IL); SetStateMachine() line 34.
- Start function: [AsyncStateMachine(typeof(<TryClickAsync>d__2))] (line 69); `public static Task<Boolean> TryClickAsync(Component component) { }` (line 70).
- StartCoroutine mentions in the owner file: 0; StopCoroutine: 0. No caller of the start function is visible in this file.
- What the .cs does NOT show: no MoveNext bytes, no state values, no yield order, no completion/error/cancel behavior, no Dispose/Current/Reset behavior, no factory/ctor bytes, no evidence that any code in the game ever runs this machine.

## Disassembly (flow, copied verbatim from the prior record unless marked batch-29)

- **prologue**: sub sp, sp, #0x50; stp x30/x25, x24/x23, x22/x21, x20/x19; adrp x20 + ldrb w8 (static-init guard) + tbnz w8, #0, #0x2232ac8; then 13 adrp+ldr+bl #0x1b886e8 initialisation calls.
- **state_field_access**: x19 holds 'this' (mov x19, x0 at 0x2232a1c). <>1__state is [x19] (offset 0x0): ldr w8, [x19] at 0x2232ad0; str w9, [x19] at 0x2232afc / 0x2232b20 / 0x2232b38. [x19, #0x20] is the component field, [x19, #0x28] and [x19, #0x30] are the two awaiter fields - matching the Cpp2IL field offsets (0x0/0x20/0x28/0x30).
- **epilogue_tail**: 0x22330a4 mov x0, x20; 0x22330a8 bl #0x1c4d150; 0x22330ac bl #0x1914dc0 (last instruction in window; window ends at exclusive_stop 0x22330b0, so no RET is in-window on this path).
- **difference_explained**: 428 - 394 = 34: one contiguous block 0x2232f78-0x2232ffc of 34 'b #0x2233000' instructions, not in the census reachable set. No branch target (capstone scan of all b/b.cond/cbz/cbnz/tbz/tbnz, and no census taken edge) lands inside the block, and there is no indirect branch (br) anywhere in the window, so the block has no in-window entry and is recorded as unreachable, not interpreted as state dispatch. It is not counted as flow.

Resolved call targets in this run (site: name — file_offset basis in result.json):
- 0x2232b08: System.Runtime.CompilerServices.TaskAwaiter.GetResult (0x3283bd0)
- 0x2232b60: PWC.QA.RTA.RTAInput.GetComponentPosition_Internal (0x223210c)
- 0x2232b68: PWC.QA.RTA.RTAInput.PrepareInteractionAsync_Internal (0x223228c)
- 0x2232bc0: UnityEngine.Component.get_gameObject (0x3cc84e4)
- 0x2232c5c: UnityEngine.Object.op_Inequality (0x3ccab90)
- 0x2232c90: PWC.QA.RTA.RTATasksUtils.SafeDelayAsync (0x2234fbc)
- 0x2232c9c: System.Threading.Tasks.Task.GetAwaiter (0x33cbf2c)
- 0x2232cac: System.Runtime.CompilerServices.TaskAwaiter.get_IsCompleted (0x3283b04)
- 0x2232cbc: System.Runtime.CompilerServices.TaskAwaiter.GetResult (0x3283bd0)
- 0x2232d18: UnityEngine.Component.get_gameObject (0x3cc84e4)
- 0x2232da4: UnityEngine.Object.op_Inequality (0x3ccab90)
- 0x2232db8: UnityEngine.Component.get_gameObject (0x3cc84e4)
- 0x2232e50: PWC.QA.RTA.RTATasksUtils.SafeDelayAsync (0x2234fbc)
- 0x2232e5c: System.Threading.Tasks.Task.GetAwaiter (0x33cbf2c)
- 0x2232e6c: System.Runtime.CompilerServices.TaskAwaiter.get_IsCompleted (0x3283b04)
Unresolved BL targets, CFG set (20 distinct): 0x1914dc0, 0x1b88694, 0x1b886e8, 0x1b886fc, 0x1b8885c, 0x1b88980, 0x1b88dac, 0x1c4d150, 0x23e2dc4, 0x23e3408, 0x25256dc, 0x2fc1134, 0x2fc1164, 0x2fdf860, 0x3077750, 0x3077980, 0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0.
Newly resolved in batch-29: none — the local metadata table names no target beyond the census pins for this child.

## file_offset

- Delta 0x4000: re-derived from this child's own census metadata_targets (15 pinned).
- MoveNext: vaddr 0x2232a00 → file_offset 0x222ea00.
- calls[] file_offset policy: verbatim from census metadata_targets where pinned; verbatim from the local metadata table where newly resolved in batch-29; derived by the delta (flagged as derived) otherwise; BLR has file_offset null (indirect call, no target). Each calls[] entry carries a `cfg_reachable` flag (whether its site is in the CFG-reachable gate set).

## Prior work (batch-24, carried verbatim)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12. Verdict: **partial**.
- Verdict reason, verbatim from `prior-batch-24/02001410/result.json`: "The recorded QA/automation exclusion is consistent with the owner namespace (PWC.QA.RTA) and with every named callee (QA-internal, UnityEngine, mscorlib), and no named callee reaches game code. But 63 of 78 call sites (20 distinct targets) have no metadata identity because metadata_methods.jsonl is absent from the repo, and 9 of those targets are real function prologues whose declaring type cannot be pinned, so the callee set cannot be proven game-free. No caller of TryClickAsync is visible in the owner file either, so the trigger check does not close. The child stays pending, documented."
- Prior census: bounded_flow_only, reachable 394 instructions, 78 call sites, 15 metadata_targets; inspection window 0x2232a00..0x22330b0, 1712 bytes, SHA `2703d7d090a80f84…`, complete_body_proven False.
- Full prior package carried verbatim in `prior-batch-24/02001410/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

### Discrepancy (recorded, NOT corrected)

- The live T026 record for this child says `attempts=[]`, `review=null`, state `pending` — but executed batch-24 work exists (base main 5b583264, queue rev 2210, 2026-12-12) and was never imported into the queue. The same discrepancy was recorded for lotes 27/28 (batches 4/20/21/22 never imported). This run records it and does NOT correct it: importing prior work into the queue is the coordinator's decision.

## Blocking unknowns

The blocking set is the prior contract's full unknown set, carried verbatim. The scheduler unknown (U4) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity (declaring type, name, token) of 63 call sites / 20 distinct targets. The callee set therefore cannot be proven free of game code.
  Evidence: Census flow.calls: 78 sites, 15 with metadata_targets, 63 without (20 distinct targets). metadata_methods.jsonl is 404 on main (HEAD probe in this run).
  What would resolve it: metadata_methods.jsonl (SHA 7d6a73ce...) + global-metadata.dat (SHA 1ea14cf5...) naming every BL target, or an equivalent metadata/codegen index.
- **U2** — Whether any of those 9 real functions is Assembly-CSharp game code (vs UnityEngine/mscorlib/runtime). Shape alone cannot rule game code out.
  Evidence: Range-read probes: 9 unnamed targets are real function prologues (0x1c4d150, 0x23e2dc4, 0x23e3408, 0x25256dc, 0x2fc1134, 0x2fc1164, 0x2fdf860, 0x3077750, 0x3077980), 12 sites total. First instructions recorded in unnamed_target_probes; no name is pinned for any of them.
  What would resolve it: Resolution of U1; with names, a namespace check per target.
- **U3** — What the epilogue's final call (0x1914dc0) does, and why its bytes are not ARM64 code in the verified .so. It may be a data address, a veneer, or a region whose purpose is not recoverable from the repo copy.
  Evidence: Final BL in the window (0x22330ac) targets 0x1914dc0. Range read at file offset 0x1910dc0: 64 bytes (b32213e2...) disassemble to 0 valid ARM64 instructions; the .text section start (addr 0x1914d6c, size 0x33c4a4) samples at 0-3 spurious decodes per 256 bytes over its first 16 KiB, entropy about 7.6 bits/byte. The repo .so is otherwise proven to be the census binary (MoveNext bytes byte-identical).
  What would resolve it: A symbolled/metadata-backed identification of 0x1914dc0, or the original binary's section map for .text start; out of scope for this static verdict.
- **U4** (scheduler unknown) — What triggers this machine: which QA harness (or game code) calls TryClickAsync, on what timing, and what happens on stop/host destruction. A public static entry point is callable from anywhere in principle.
  Evidence: RTAInput.cs (76 lines, SHA 839d6d18...): TryClickAsync is public static Task<Boolean> (lines 69-70); no caller of TryClickAsync appears in the file; no StartCoroutine/StopCoroutine mention (grep 0). The machine is Task-based async, not an IEnumerator coroutine.
  What would resolve it: Call-site resolution for TryClickAsync across the repo (needs a whole-repo index; not available from the per-child evidence) plus runtime observation; out of scope for this static child.
- **U5** — Dependency unknowns T022, T023, T024, T025 - the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. In particular T024 (pending, not reconciled) and T025 (partial) may establish helper/scheduler semantics this review cannot assume.
  Evidence: Queue record (tasks_main.json rev 2210): dependencies T022, T023, T024, T025; attempts [], review null. Parent acceptance lists T024 and T025 as blockers.
  What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish.
- **U6** — All lifecycle semantics: entry states, yield points, completion/error/cancel paths, exception edges, and the body beyond the inspection window. No lifecycle contract is fabricated from this record.
  Evidence: Census: status bounded_flow_only, complete_body_proven false, exception_edges_recovered false; assumptions: 'All calls may return for this local graph; nonreturning/throwing callees are not classified', 'A next-metadata-start/capped range is an inspection bound, not body extent proof', 'State dispatch/yield/field semantics have not been recovered by this graph extraction.' Window ends at 0x22330b0 (next_metadata_start) with no RET on the final path in-window. Batch-29 update: the state dispatch IS a decoded comparison chain in the fresh disassembly: `ldr w8, [x19]` (0x2232ad0); `cbz w8, #0x2232b28` (state==0 -> resume block loading awaiter [x19, #0x28]); `cmp w8, #1; b.eq #0x2232b10` (state==1 -> resume block loading [x19, #0x30]); `cmp w8, #2; b.ne #0x2232b40` (state==2 -> resume block at 0x2232aec loading [x19, #0x30]; anything else, including initial -1, -> first-run path at 0x2232b40). The dispatch direction is now measured; the rest of lifecycle semantics (completion/error/cancel, body beyond the window) stays unproven.
  What would resolve it: A complete-body proof (full MoveNext extent + sibling windows: ctor, SetStateMachine, builder completion) plus exception-edge recovery; depends on U1/U5.
- **U7** — Why the compiler emitted this dead branch block (34 identical-target branches) and whether it is a remnant of state dispatch, a switch table, or padding. It has no in-window entry, so it affects no measured flow, but its purpose is unproven.
  Evidence: Capstone: 34-instruction block 0x2232f78-0x2232ffc, every instruction 'b #0x2233000'; no branch target lands inside it (capstone scan + census taken edges); no indirect branch (br) in the window; census reachable set excludes it; unknown_control is empty.
  What would resolve it: A full-body disassembly with the surrounding methods' layout, or compiler-output knowledge for this IL2CPP build; not needed for the verdict.
- **U8** — Global async/event/coroutine coverage - nothing in this record claims anything about the other 448 T026 children, the 458 events or the 1147 closure candidates.
  Evidence: This record covers exactly one of 449 T026 children; the census/queue context mentions 458 events and 1147 closure candidates as a separate discovery round.
  What would resolve it: Per-child verdicts for the remaining children plus the discovery round for events/closures (parent T026 scope, not this child).

Excluded from `blocking_unknowns[]`: none. No prior unknown id was removed; fe U5, 01 U1/U5, 10 U6 and 11 U6/U7 had evidence updates from batch-29 measurement, with their ids and blocking status unchanged (11 U6's unknown text was narrowed to remove the now-resolved dispatch-mapping clause, and 11 U7's to remove the now-resolved post-RET clause; the ids and blocking status are unchanged).

## New findings and divergences in batch-29

- Spec staleness (as recorded by batch-24): the spec lists `out/recon/il2cpp/libil2cpp.so` as 404/not versioned; the old path is 404 but the file is present at `il2cpp_in/libil2cpp.so` (SHA b63661fa…). It does not change the verdict: the .so alone cannot name BL targets (that needs the metadata table, now local) or the Task producer.
- .cs line citation corrected: method line: MoveNext() — prior 32, batch-29 measured 31. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- .cs line citation corrected: method line: SetStateMachine(IAsyncStateMachine stateMachine) — prior 35, batch-29 measured 34. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- Dispatch chain decoded (new): state==0 -> resume block at 0x2232b28 (awaiter [x19, #0x28]); state==1 -> resume block at 0x2232b10 (awaiter [x19, #0x30]); state==2 -> resume block at 0x2232aec (awaiter [x19, #0x30]); anything else, including initial -1, -> first-run path at 0x2232b40. U6 updated; stays open.
- The dead block of 34 `b #0x2233000` (0x2232f78–0x2232ffc) is confirmed unreachable by the CFG walk: no edge targets it. The census reachable set equals the CFG set exactly.
- Standing rules applied, not re-verified here: table-header labels par 10 = parameters, par 11 = fields, stride 12, and the non-token block with 6,390 entries govern global-metadata.dat table parsing; no global-metadata table was parsed in this run (field offsets come from the .cs and the disassembly).
- U<n> ids are per-child and semantically unique within this child: each id denotes exactly one unknown, as in the prior contract.

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement covers the MoveNext inspection window only; sibling windows (ctor, SetStateMachine) were not recovered.
- The census metadata is copied verbatim, never re-typed; addresses cited here come from the capstone disassembly of the fresh .so or from the census/table records quoted verbatim.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. Proposed verdict: **accept**. The child stays pending in the queue.
