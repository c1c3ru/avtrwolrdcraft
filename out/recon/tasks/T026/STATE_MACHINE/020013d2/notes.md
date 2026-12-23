# Notes — T026/STATE_MACHINE/020013d2 (lote 28, Grupo B)

Machine: `<RunCoroutine>d__5`, typedef 5072, token `0x020013d2`, owner `PWC.QA.Autoplay.QAAutoPlayWorld`. Base: index rev 2425, T026 rev 2289–2425 (SHA `54c246614c2f…`, counts 353/0/97/0/0/450); queue counts 743/11/175/20/1, total 950. Child state `pending`, disposition `excluded_reimplementation_scope_only`, dependencies `T022, T023, T024, T025`. Local work only: no GitHub write, no queue modification, no clone, no repo code executed.

**Proposed verdict: accept** — the batch-22 partial contract is confirmed by independent mechanical re-measurement from the fresh libil2cpp.so (see the gate below); the blocking set is carried in full with no silent narrowing; the claim stays `pending_candidate` and the child stays pending. Independent review adjudicates.

## Mechanical gate (this run)

- libil2cpp.so downloaded fresh: 74,680,624 bytes, SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` (matches the expected SHA and the queue input_ref).
- MoveNext window 0x21fce30..0x21fd634 (2052 bytes): SHA-256 of the fresh .so bytes matches the census inspection.sha256: True.
- Linear disassembly (capstone 5.0.7): 513 instructions; census reachable: 102; reachable-not-disassembled: []; linear-not-reachable: 411 (0x21fcfa0, 0x21fcfa4, 0x21fcfa8, 0x21fcfac, 0x21fcfb0, 0x21fcfb4, 0x21fcfb8, 0x21fcfbc, 0x21fcfc0, 0x21fcfc4, 0x21fcfc8, 0x21fcfcc, 0x21fcfd0, 0x21fcfd4, 0x21fcfd8, 0x21fcfdc, 0x21fcfe0, 0x21fcfe4, 0x21fcfe8, 0x21fcfec…).
- Strict taken count (CFG-reachable recount): 53 (census taken: 3, unchanged — the census 3 are a subset of the 53); taken sites match the census: False (the recount now covers the full 513-instruction window, not the census prologue). RET named separately, never counted as taken: 0x21fd628 (1).
- Calls: 89 fresh (census: 23); mismatches vs census: []; extra fresh calls vs census: 66.
- Resolved BL sites (local metadata table): 20 (13 distinct targets); unresolved BL sites: 68 (16 distinct targets).
- file_offset delta: 0x4000 (census has ZERO metadata_targets; delta judged by the established 0x4000 (siblings + ELF RX segment + direct .so probe)). MoveNext file_offset: 0x21f8e30.
- Metadata table (local, SHA 7d6a73ce…): 120,743 lines, 110,407 entries with a vaddr; all 110,407 give delta 0x4000. Table vaddr range 0x1c51210..0x3f9323c; no entry with vaddr in (0x23dcc04, 0x31956a4).
- State dispatch re-measured: 0x21fcf88 adrp x9, #0xb56000; 0x21fcf8c add x9, x9, #0x630; 0x21fcf90 adr x10, #0x21fcfa0; 0x21fcf94 ldrh w11, [x9, x8, lsl #1]; 0x21fcf98 add x10, x10, x11, lsl #2; 0x21fcf9c br x10.
- Range guard re-measured: 0x21fcf80 b.hi #0x21fd4f0 (state > 8 goes to the return-false path).
- Jump table re-verified from the fresh .so: table vaddr/file_offset 0xb56630 (first LOAD segment, delta 0x0); 9/9 targets verified as real instruction starts; adrp at 0x21fcf88 decodes to page 0xb56000 (raw bytes c94affd0, i.e. word 0xd0ff4ac9).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayWorld.cs` — 1954 bytes, SHA `d41c9e10faddb645…` (fresh download, identical to the batch-22 copy).
- Machine class: lines 17-56: `private sealed class <RunCoroutine>d__5 : IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields (line: text):
- MoveNext() line 42 (empty body in Cpp2IL); .ctor line 40; get_Current() lines 45, 48; Reset() line 51; Dispose() line 54.
- Start function: [IteratorStateMachine(typeof(<RunCoroutine>d__5))] (line 66); `private IEnumerator RunCoroutine() { }` (line 67).
- Closure: lines 6-14; lambda lines: 12.
- StartCoroutine mentions in the owner file: 0; StopCoroutine: 0. No caller of the start function is visible in this file.
- What the .cs does NOT show: no MoveNext bytes, no state values, no yield order, no completion/error/cancel behavior, no Dispose/Current/Reset behavior, no factory/ctor bytes, no evidence that any code in the game ever runs this machine.

## Disassembly (flow, copied verbatim from the prior record unless marked batch-28)

- Entry saves registers and issues 23 BL to 0x1b886e8 with class pointers loaded (init prologue). Dispatch reads the int at field offset 0x10 (<>1__state), compares with 8, branches to the return-false path if above 8, otherwise indexes a jump table (see jump_table) and branches indirectly via BR x10. State 0 is the yield-true block. State 1 initialises state to -1, loads the <>4__this owner (offset 0x20) and its buildings list, and enters the building loop. States 2-8 implement the building/level iteration: loading WorldBuilding entries and WorldBuildingLevel arrays (fields at offsets 0x28, 0x30, 0x38, 0x40), calling into 0x2xxxxxx/0x3xxxxxx targets, constructing waits with float constants 0.5, 1.0 and 5.0, and yielding. One virtual dispatch occurs at 0x21fd5cc (ldp x8, x2, [x0]; blr x8) after a vtable-slot scan. The null/error path converges on BL 0x1b88980 at 0x21fd62c and BL 0x1b88988 at 0x21fd630. Return-false is mov w0, wzr at 0x21fd4f0; return-true is mov w0, #1 at 0x21fd608; both reach the epilogue and RET at 0x21fd628. Only one callee is nameable by address-matching with a sibling census: 0x3ccb8d8 is UnityEngine.Object.op_Equality (pinned in child 020013ce). No other callee name is claimed: no metadata_targets exist for this child. No state values, yield order, completion, error, cancel, Dispose, Current or Reset behaviour beyond this measured window is claimed.

Resolved call targets in this run (site: name — file_offset basis in result.json):
- 0x21fd0b4: UnityEngine.Object.op_Equality (0x3ccb8d8)
- 0x21fd0ec: System.Object..ctor (0x339a46c)
- 0x21fd1a4: UnityEngine.Object.op_Equality (0x3ccb8d8)
- 0x21fd240: UnityEngine.Component.get_transform (0x3cc84a8)
- 0x21fd24c: UnityEngine.Transform.get_position (0x3cd4584)
- 0x21fd268: PWC.CameraMovementClampper.TweenToXPosition (0x206d4bc)
- 0x21fd288: UnityEngine.WaitForSeconds..ctor (0x3cd11cc)
- 0x21fd2b8: UnityEngine.Component.get_gameObject (0x3cc84e4)
- 0x21fd2bc: PWC.QA.Autoplay.QAAutoPlayUtils.ClickOnGameObjectWhenPossible (0x21f2284)
- 0x21fd2fc: UnityEngine.WaitForSeconds..ctor (0x3cd11cc)
- 0x21fd398: UnityEngine.Component.get_gameObject (0x3cc84e4)
- 0x21fd39c: PWC.QA.Autoplay.QAAutoPlayUtils.ClickOnGameObjectWhenPossible (0x21f2284)
- 0x21fd3dc: UnityEngine.WaitForSeconds..ctor (0x3cd11cc)
- 0x21fd430: System.Enum.ToString (0x338d9a0)
- 0x21fd458: System.String.Concat (0x31dfa68)
- 0x21fd484: UnityEngine.Debug.LogError (0x3ca5b88)
- 0x21fd514: UnityEngine.EventSystems.EventSystem.get_current (0x3f313b0)
- 0x21fd53c: UnityEngine.EventSystems.PointerEventData..ctor (0x3f30380)
- 0x21fd54c: UnityEngine.Component.get_gameObject (0x3cc84e4)
- 0x21fd5ec: UnityEngine.WaitForSeconds..ctor (0x3cd11cc)
Unresolved BL targets (site count per target is in result.json; file_offset derived, NOT metadata-pinned): 0x1b7ba44, 0x1b88694, 0x1b886e8, 0x1b8885c, 0x1b88970, 0x1b88980, 0x1b88988, 0x24f13a8, 0x2520358, 0x2573f38, 0x25cbf8c, 0x2ca58b4, 0x2ca5cf0, 0x2ca7800, 0x2cf0d84, 0x2eae6ec.
Newly resolved in batch-28 (absent from the census metadata_targets): 0x206d4bc, 0x21f2284, 0x31dfa68, 0x338d9a0, 0x339a46c, 0x3ca5b88, 0x3cc84a8, 0x3cc84e4, 0x3ccb8d8, 0x3cd11cc, 0x3cd4584, 0x3f30380, 0x3f313b0.

## file_offset

- Delta 0x4000: census has ZERO metadata_targets; delta judged by the established 0x4000 (siblings + ELF RX segment + direct .so probe).
- MoveNext: vaddr 0x21fce30 → file_offset 0x21f8e30.
- The delta for this child is now confirmed three ways: the ELF RX-segment delta (0x4000, read from the fresh .so program headers), the direct .so probe (bytes at file_offset 0x21f8e30 match the census .bin head), and the local metadata table — which lists this very MoveNext with file_offset 0x21f8e30 (token 0x060070b6, method_definition_index 28853).
- calls[] file_offset policy: verbatim from census metadata_targets where pinned; verbatim from the local metadata table where newly resolved in batch-28; derived by the delta (flagged as derived) otherwise; BLR has file_offset null (indirect call, no target).

## Prior work (batch-22, carried verbatim)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12. Verdict: **partial**.
- Verdict reason, verbatim from `prior-batch-22/020013d2/result.json`: "The recorded exclusion matches the owner's QA role, but hidden_dependency_proof does not close: the census covers only 102/513 instructions and 23/89 call sites (jump table not followed); the 66 omitted call sites reach 29 distinct unresolved targets plus a virtual BLR dispatch (U1, U2); the machine's fields hold game-domain objects whose namespaces are unshown (U6); no caller or driver was located (U3). Per the task rule, the verdict is partial and the child stays pending."
- Prior census: bounded_flow_only, reachable 102 instructions, 23 call sites, 0 metadata_targets; inspection window 0x21fce30..0x21fd634, 2052 bytes, SHA `536fb8b7db8456ed…`, complete_body_proven False.
- Full prior package carried verbatim in `prior-batch-22/020013d2/` (files and SHA-256 in `result.json`, section `prior_work.files`); the _fresh22 census files are copied there as `_fresh22-census.json` / `_fresh22-census.bin` (no batch-22 census files exist to compare — the _fresh22 files are the only census copy).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

### Discrepancy (recorded, NOT corrected)

- The live T026 record for this child says `attempts=[]`, `review=null`, state `pending` — but executed batch-22 work exists (base main 5b583264, queue rev 2210, 2026-12-12) and was never imported into the queue. The same discrepancy was recorded for lote 27 (batches 4/20/21 never imported). This run records it and does NOT correct it: importing prior work into the queue is the coordinator's decision.

## Blocking unknowns

The blocking set is the prior contract's full unknown set, carried verbatim. The scheduler unknown (U3) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity of the 16 distinct unresolved BL targets in the state bodies (68 sites) — which are game code, which are engine/QA helpers, and what each does. Without their names the 'no game-code callee' check cannot close; it now FAILS outright on the resolved callee (see scope_exclusion_reviewed check (a)).
  Evidence: Independent capstone disassembly of the full window: 89 BL/BLR sites with 30 distinct targets (29 BL + x8). The census lists only 23 (all BL 0x1b886e8 in the init prologue). Batch-28 resolution against the LOCAL metadata_methods.jsonl (SHA 7d6a73ce..., 120,743 lines, identical to the queue input_ref) newly names 13 distinct targets (20 sites): PWC.CameraMovementClampper.TweenToXPosition (0x21fd268); PWC.QA.Autoplay.QAAutoPlayUtils.ClickOnGameObjectWhenPossible (0x21fd2bc, 0x21fd39c); System.Enum.ToString (0x21fd430); System.Object..ctor (0x21fd0ec); System.String.Concat (0x21fd458); UnityEngine.Component.get_gameObject (0x21fd2b8, 0x21fd398, 0x21fd54c); UnityEngine.Component.get_transform (0x21fd240); UnityEngine.Debug.LogError (0x21fd484); UnityEngine.EventSystems.EventSystem.get_current (0x21fd514); UnityEngine.EventSystems.PointerEventData..ctor (0x21fd53c); UnityEngine.Object.op_Equality (0x21fd0b4, 0x21fd1a4); UnityEngine.Transform.get_position (0x21fd24c); UnityEngine.WaitForSeconds..ctor (0x21fd288, 0x21fd2fc, 0x21fd3dc, 0x21fd5ec). The remaining 16 distinct BL targets (68 sites) are absent from that table: 0x1b7ba44, 0x1b88694, 0x1b886e8, 0x1b8885c, 0x1b88970, 0x1b88980, 0x1b88988, 0x24f13a8, 0x2520358, 0x2573f38, 0x25cbf8c, 0x2ca58b4, 0x2ca5cf0, 0x2ca7800, 0x2cf0d84, 0x2eae6ec. The 0x1b8xxxx helpers and 0x1b7ba44 sit below the table minimum vaddr (0x1c51210); the 0x24xxxxxx/0x25xxxxxx/0x2xxxxxx targets sit in the table gap (no entry with vaddr in (0x23dcc04, 0x31956a4)).
  What would resolve it: A method table covering the missing range (the local metadata_methods.jsonl holds no entry with vaddr in (0x23dcc04, 0x31956a4)) and the runtime-helper identities below the table minimum, plus global-metadata.dat; libil2cpp.so is in the repo at il2cpp_in/libil2cpp.so and can supply the callee bytes read-only.
- **U2** — Target of the virtual BLR dispatch at 0x21fd5cc — which method is invoked through the vtable slot and whether it reaches game code.
  Evidence: At 0x21fd5cc the window performs a virtual dispatch: ldp x8, x2, [x0] loads a vtable slot, then blr x8. The target depends on the runtime type of the object and cannot be resolved statically from the window alone.
  What would resolve it: The vtable layout for the object type involved (global-metadata.dat + the callee's class) plus the identity of the object at that point; runtime observation if needed.
- **U3** (scheduler unknown) — Who calls RunCoroutine(), whether Run() drives it, and how (or whether) the machine is driven as a coroutine. The start function alone does not certify the coroutine.
  Evidence: RunCoroutine() is private (lines 58-59) with [IteratorStateMachine]. No call to it appears in QAAutoPlayWorld.cs; Run() (line 56, public void) has an empty Cpp2IL body so its content is unobservable in .cs. No StartCoroutine in QAAutoPlayWorld.cs, QAAutoPlayUtils.cs or QAAutoPlayLevel.cs (grep counts 0).
  What would resolve it: A codebase-wide call-site search for QAAutoPlayWorld.RunCoroutine and QAAutoPlayWorld.Run plus the driver/scheduler contract for the returned enumerator; runtime observation if the harness ever runs it.
- **U4** — All lifecycle behaviour beyond the measured MoveNext window: entry/factory/ctor, full state/yield set, completion, error, cancel, Dispose, Current, Reset, and any memory/callback/dependency effects.
  Evidence: Only the MoveNext inspection window was disassembled. Cpp2IL shows empty bodies for .ctor, Dispose, both Current getters and Reset; no windows for them exist in the census.
  What would resolve it: Recovery of the sibling windows (ctor, Dispose, Current getters, Reset) and resolution of U1-U3, then a transition table with pinned bytes.
- **U5** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. No required dependency is hidden or fabricated: whatever T022-T025 certify (helpers, generics, scheduler contracts) is outside this verdict.
  Evidence: Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; T024 is pending (not reconciled) and T025 is pending with ready handlers not yet accepted; T022/T023 were not examined in this run. Parent acceptance lists T024 and T025 as blockers.
  What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish (especially the callee identities in U1 and any scheduler semantics).
- **U6** — Shared types with game systems — whether WorldBuilding, WorldBuildingLevel, WorldBuildingType and QAAutoPlayManager are game code (in which case this QA machine operates directly on game objects and calls game methods) or QA-owned types, and which of the 0x2xxxxxx callees are game methods the reimplementation would need.
  Evidence: Machine fields (owner .cs lines 17-50): <buildings>5__2 List<WorldBuilding>, <building>5__3 WorldBuilding, <>7__wrap3 WorldBuildingLevel[]; owner class fields _allWorldBuildings WorldBuildingType[], _buildingsToPlay List<WorldBuildingType>; closure <>c__DisplayClass5_0 with <RunCoroutine>b__0(WorldBuilding). The .cs file shows no declaring namespaces for WorldBuilding, WorldBuildingLevel, WorldBuildingType or QAAutoPlayManager. The state bodies call into 0x2xxxxxx Assembly-CSharp methods whose identities are unknown (U1).
  What would resolve it: The declaring namespaces/types for WorldBuilding, WorldBuildingLevel, WorldBuildingType (global-metadata.dat / full DiffableCs tree) plus the callee identities from U1; then a judgement on whether operating on those types is a required dependency or a QA-only traversal.
- **U7** — QA/autoplay boundary — whether anything in the game runs this machine at all, on what timing, and what happens on stop/host destruction. No claim is made that it is a running Unity coroutine.
  Evidence: QAAutoPlayWorld.cs, QAAutoPlayUtils.cs and QAAutoPlayLevel.cs contain no StartCoroutine/StopCoroutine mention (grep counts 0 in all three). The owner class sits in namespace PWC.QA.Autoplay (QA autoplay tooling), but that is a naming observation, not runtime evidence.
  What would resolve it: Call-site resolution for RunCoroutine/Run plus runtime observation; out of scope for this static child.
- **U8** — Global async/event/coroutine coverage — no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
  Evidence: This record covers exactly one machine of the 449 T026 children; 458 events and 1147 closure candidates are a separate discovery round (per the batch BASE_NOTE and the pilot record).
  What would resolve it: Per-child verdicts/contracts for the remaining machines plus the discovery round for events/closures (parent T026 scope, not this child).

Excluded from `blocking_unknowns[]`: none. No prior unknown id was removed; cb U5 and d2 U1 had evidence updates from batch-28 measurement, with their ids, meanings and blocking status unchanged.

## New findings and divergences in batch-28

- Spec staleness (as recorded by batch-22): the spec lists `out/recon/il2cpp/libil2cpp.so` as 404/not versioned; the old path is 404 but the file is present at `il2cpp_in/libil2cpp.so` (SHA b63661fa…). It does not change the verdict: the .so alone cannot name BL targets (that needs the metadata table, now local) or the Task producer.
- .cs line citation corrected: machine class line range in the owner .cs — prior 17-50, batch-28 measured 17-56. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- .cs line citation corrected: method line: .ctor(int <>1__state) — prior 37, batch-28 measured 40. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- .cs line citation corrected: method line: MoveNext() — prior 40, batch-28 measured 42. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- .cs line citation corrected: method line: System.Collections.IEnumerator.Reset() — prior 46, batch-28 measured 51. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- .cs line citation corrected: method line: System.IDisposable.Dispose() — prior 48, batch-28 measured 54. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- .cs line citation corrected: get_Current() lines — prior [42, 44], batch-28 measured [45, 48]. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- .cs line citation corrected: owner method Run() line — prior 56, batch-28 measured 64. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- .cs line citation corrected: RunCoroutine() attribute line — prior 58, batch-28 measured 66. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- .cs line citation corrected: closure <>c__DisplayClass5_0 line range — prior 5-13 (notes.md), batch-28 measured 5-14. The .cs file is unchanged (SHA identical); the prior citation was wrong.
- Local-table resolution: 13 distinct BL targets (20 sites) newly named, including the direct game-code callee PWC.CameraMovementClampper.TweenToXPosition (BL 0x206d4bc, 1 site). Check (a) of the exclusion review now FAILS outright. U1 stays open with 16 distinct unresolved targets (68 sites) plus the virtual BLR dispatch.
- Unresolved targets, characterised against the local table: the 0x1b8xxxx helpers and 0x1b7ba44 sit below the table minimum vaddr (0x1c51210); the 0x24xxxxxx/0x25xxxxxx/0x2xxxxxx targets sit in the table gap (no entry with vaddr in (0x23dcc04, 0x31956a4)).
- Standing rules applied, not re-verified here: table-header labels par 10 = parameters, par 11 = fields, stride 12, and the non-token block with 6,390 entries govern global-metadata.dat table parsing; no global-metadata table was parsed in this run (field offsets come from the .cs and the disassembly).
- U<n> ids are per-child and semantically unique within this child: each id denotes exactly one unknown, as in the prior contract.

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator/async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement covers the MoveNext inspection window only; sibling windows (ctor, Dispose, Current, Reset / SetStateMachine) were not recovered.
- The census metadata is copied verbatim, never re-typed; addresses cited here come from the capstone disassembly of the fresh .so or from the census/table records quoted verbatim.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. Proposed verdict: **accept**. The child stays pending in the queue.
