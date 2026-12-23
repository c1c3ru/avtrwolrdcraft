# Notes — T026/STATE_MACHINE/020014a6

- Machine: `<Slide>d__69` — Reconcile lifecycle PWC.Level.LevelSkateboardItemHandlerBase::<Slide>d__69
- Owner: `PWC.Level.LevelSkateboardItemHandlerBase` (type_definition_index 5284, type_token 0x020014a6)
- Queue: state `pending`, disposition `required_historical_169`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025; `attempts=[]`, `review=null`, `evidence_refs=[]` in the live shard (rev 2425) — no prior work exists to import. Discrepancy recorded, not corrected.
- Base of this package: main HEAD eee8f52f (merge of PR #299), index rev 2425, fragment T026 rev 2289–2425 (SHA `54c24661…`, counts 353/0/97/0/0/450). Drift note: no drift; main HEAD and index rev re-verified by fresh download 2026-12-23 ~11:05; PR #301 (lote 28) still open, not merged.

## Standing measurement rules applied in this lote

- Gate measured against the CFG-reachable set, not the census scope (lote-28 lesson: the census-scope gate downgraded 3 lote-28 verdicts — b9 omitted 1 reachable BL, bc omitted 3, d2 recorded taken 3 where the reachable count was 53). Strict taken vs RET: RET named separately, never counted as taken.
- Bloco não-token tem 6.390 entradas (o "6.389" era off-by-one do doc-fonte; a reconciliação do T022 confirmou que o bloco EXISTE, tabela `.got`→`.data`).
- Rótulos do header de tabelas: par 10 = parameters, par 11 = fields, stride 12.
- `file_offset` para todos os filhos, incluindo em `calls[]` (BLR: target/file_offset null, `blr_indirect_no_target`).
- Direção do despacho async re-medida em cada filho, incluindo variantes (`w22`, `b.ne`, jump table com `ldrh`).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Level/LevelSkateboardItemHandlerBase.cs` — 12098 bytes, blob `53d66fc1ca3363d619b92cd8806cbc84d58141c3`, SHA-256 `c641094fd1afe6f02ec3ba79b2186bbb724e4fe00cbca1568401fc22cdfa243d` (fresh from main via GitHub MCP get_file_contents, 2026-12-23 ~11:05; byte-identical to the prior local copy).
- Machine class: lines 200-237. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10` (line 202)
  - `private object <>2__current; //Field offset: 0x18` (line 203)
  - `public LevelSkateboardItemHandlerBase <>4__this; //Field offset: 0x20` (line 204)
  - `private float <angle>5__2; //Field offset: 0x28` (line 205)
  - `private bool <isStartSlide>5__3; //Field offset: 0x2C` (line 206)
- Link: `[IteratorStateMachine(typeof(<Slide>d__69))]` at line 414; declaring method (line 415): `public IEnumerator Slide() { }`.
- MoveNext: line 223 — `private override bool MoveNext() { }` (empty stub in DiffableCs output). Enumerator: no SetStateMachine.
- StartCoroutine mentions in file: 0.

## Disassembly re-measurement (lote 29, fresh .so)

- libil2cpp.so fresco: 74.680.624 B, SHA `b63661fa…` (== input_ref da fila; `il2cpp_in/libil2cpp.so` on main). ELF code delta (sections .text/.il2cpp/.plt): 0x4000; .rodata delta 0x0 (PT_LOAD 1).
- MoveNext: vaddr 0x2254114, file_offset 0x2250114 (delta 0x4000, re-derived from the local metadata table (SHA-pinned): MoveNext file_offset 0x2250114 == vaddr - 0x4000, and every locally resolved call target agrees on delta 0x4000; no census exists for this child).
- Window: start 0x2254114, exclusive stop 0x2254918, 2052 bytes, SHA `8886b23e4ba2…` (synthetic inspection, SHA computed from the fresh .so slice in this run; no prior census or .bin exists).
- Linear disassembly: 513 instructions; CFG-reachable set: 513 (no prior census; the CFG set is the reachable set).
- Strict taken (CFG basis): 80 {'tbnz': 3, 'b.cond': 9, 'cbz': 47, 'cbnz': 7, 'tbz': 3, 'b': 11} (no prior census to compare). RET is counted separately, never as taken: ['0x22546d8'] (1; no prior census).
- Calls crosscheck: no prior census; fresh linear calls: 78 (all measured in this run); mismatch: n/a.
- No prior census: inspection built from the local metadata table + assembly_csharp_methods.jsonl + coroutines.jsonl (T032); status `bounded_flow_only`; exception_edges_recovered False; complete_body_proven False.
- Census assumptions (verbatim):
  - All calls may return for this local graph; nonreturning/throwing callees are not classified.
  - A next-metadata-start/capped range is an inspection bound, not body extent proof.
  - State dispatch/yield/field semantics have not been recovered by this graph extraction.
- Async completion pattern: none (enumerator child; no `mov w8, #-2` site in the window).
- BL target 0x1914dc0: site(s) [] (0 call); last call of the window: False.

## Dispatch — re-measured

- Kind: jump table. State load: `ldr w8, [x19, #0x10]` at 0x225418c.
- Sequence:
  - 0x225418c ldr w8, [x19, #0x10]
  - 0x2254190 cmp w8, #7
  - 0x2254194 b.hi #0x2254488
  - 0x2254198 ldr x20, [x19, #0x20]
  - 0x225419c adrp x9, #0xb56000
  - 0x22541a0 add x9, x9, #0x70e
  - 0x22541a4 adr x10, #0x22541b4
  - 0x22541a8 ldrh w11, [x9, x8, lsl #1]
  - 0x22541ac add x10, x10, x11, lsl #2
  - 0x22541b0 br x10
- cmp max state: 7 (8 states); table vaddr 0xb5670e, file_offset 0xb5670e (.rodata, delta 0x0), 2-byte entries (ldrh), base 0x22541b4, table SHA-256 `71904fed6843…`.
- Resume entries (every entry target is an instruction start and CFG-reachable):
  - state 0: entry 0x3b → 0x22542a0 — `mov w8, #-1`; resume stub: 3 insns (mov w8, #-1; str w8, [x19, #0x10]; cbz x20, #0x2254914).
  - state 1: entry 0xb7 → 0x2254490 — `mov x21, x19`; resume stub: 5 insns (mov x21, x19; ldr s8, [x21, #0x28]!; mov w8, #-1; stur w8, [x21, #-0x18]; cbz x20, #0x2254914).
  - state 2: entry 0x0 → 0x22541b4 — `mov w8, #-1`; resume stub: 3 insns (mov w8, #-1; str w8, [x19, #0x10]; cbz x20, #0x2254914).
  - state 3: entry 0x0 → 0x22541b4 — `mov w8, #-1`; resume stub: 3 insns (mov w8, #-1; str w8, [x19, #0x10]; cbz x20, #0x2254914).
  - state 4: entry 0x119 → 0x2254618 — `mov w8, #-1`; resume stub: 3 insns (mov w8, #-1; str w8, [x19, #0x10]; cbz x20, #0x2254914).
  - state 5: entry 0x121 → 0x2254638 — `mov w8, #-1`; resume stub: 3 insns (mov w8, #-1; str w8, [x19, #0x10]; cbz x20, #0x2254914).
  - state 6: entry 0x129 → 0x2254658 — `mov w8, #-1`; resume stub: 3 insns (mov w8, #-1; str w8, [x19, #0x10]; cbz x20, #0x2254914).
  - state 7: entry 0x141 → 0x22546b8 — `mov w0, wzr`; resume stub: 9 insns (mov w0, wzr; mov w8, #-1; str w8, [x19, #0x10]; ldp x20, x19, [sp, #0x40]; ldp x22, x21, [sp, #0x30]; ldp x30, x23, [sp, #0x20]; ldp d9, d8, [sp, #0x10]; add sp, sp, #0x50; ret ).
- States 2 and 3 share the target 0x22541b4 (the block right after the `br`). Out-of-range states (`b.hi` at 0x2254194) go to 0x2254488 (`mov w0, wzr`, return false).
- 32 resume-stub instructions across the 8 entries (awaiter/field loads before each state's body).

## calls[] (regenerated from the fresh linear disassembly)

- Total: 78 calls (census: None), 38 distinct targets; resolved: 48 calls / 26 distinct (local metadata table, SHA-pinned); unresolved: 30 calls / 12 distinct (file_offset derived by this child's own measured delta 0x4000).
- By classification (distinct targets / calls): blr_indirect_no_target 7/7; il2cpp_helper_thunk_cluster 6/25; real_method_prologue_unresolved 25/46.
- Classification rule (mechanical, validated 187/187 against the batch-23 prior calls[] before use): no-decode → undecodable_in_inrepo_so; inside .plt (section headers of the fresh .so) → plt_stub; first insn `ret` → ret_first_stub; bare `b` / no-op-mov+`b` / str-push+bl plumbing → il2cpp_helper_thunk_cluster; otherwise real_method_prologue_unresolved; BLR → blr_indirect_no_target. No address-range literal is used except .plt from the ELF headers.
- Resolved callees (from the local metadata table; no prior calls[] to compare):
  - LeanTween.cancel: target 0x1c6e33c (x1), real_method_prologue_unresolved, Assembly-CSharp.dll.
  - PWC.LevelRamp.StartFalling: target 0x2060cb8 (x1), real_method_prologue_unresolved, Assembly-CSharp.dll.
  - PWC.LevelRamp.GetNextPointWhileFalling: target 0x2060f58 (x1), real_method_prologue_unresolved, Assembly-CSharp.dll.
  - PWC.LevelRamp.OnStartSlide: target 0x20615a0 (x1), real_method_prologue_unresolved, Assembly-CSharp.dll.
  - ChangeDiractionAction..ctor: target 0x206171c (x1), real_method_prologue_unresolved, Assembly-CSharp.dll.
  - PWC.Level.LevelSkateboardItemHandlerBase.ExitFromRamp: target 0x224ea78 (x1), real_method_prologue_unresolved, Assembly-CSharp.dll.
  - PWC.Level.LevelSkateboardItemHandlerBase.EnterRamp: target 0x224f640 (x3), real_method_prologue_unresolved, Assembly-CSharp.dll.
  - PWC.Level.LevelSkateboardItemHandlerBase.ShowCAMenu: target 0x22519e0 (x1), real_method_prologue_unresolved, Assembly-CSharp.dll.
  - PWC.Level.LevelSkateboardItemHandlerBase.HideCAMenu: target 0x22533a4 (x2), real_method_prologue_unresolved, Assembly-CSharp.dll.
  - PWC.Level.LevelSkateboardItemHandlerBase.Slide: target 0x22536d8 (x1), real_method_prologue_unresolved, Assembly-CSharp.dll.
  - PWC.Level.LevelSkateboardItemHandlerBase.ChangeMoveAnimationIfNeeded: target 0x225376c (x1), real_method_prologue_unresolved, Assembly-CSharp.dll.
  - PWC.Level.LevelSkateboardItemHandlerBase.StartIdleAnimation: target 0x2253884 (x1), real_method_prologue_unresolved, Assembly-CSharp.dll.
  - PWC.Level.LevelItem.SetSortingOrder: target 0x22f5d94 (x2), il2cpp_helper_thunk_cluster, Assembly-CSharp.dll.
  - PWC.Level.LevelItem.GetPDSceneObjectGuid: target 0x22fa8bc (x2), real_method_prologue_unresolved, Assembly-CSharp.dll.
  - UnityEngine.Quaternion.Internal_FromEulerRad: target 0x3cc0c68 (x1), real_method_prologue_unresolved, UnityEngine.CoreModule.dll.
  - UnityEngine.Behaviour.set_enabled: target 0x3cc79b8 (x1), real_method_prologue_unresolved, UnityEngine.CoreModule.dll.
  - UnityEngine.Component.get_transform: target 0x3cc84a8 (x9), real_method_prologue_unresolved, UnityEngine.CoreModule.dll.
  - UnityEngine.Component.get_gameObject: target 0x3cc84e4 (x1), real_method_prologue_unresolved, UnityEngine.CoreModule.dll.
  - UnityEngine.Object.op_Inequality: target 0x3ccab90 (x1), real_method_prologue_unresolved, UnityEngine.CoreModule.dll.
  - UnityEngine.Object.op_Equality: target 0x3ccb8d8 (x2), real_method_prologue_unresolved, UnityEngine.CoreModule.dll.
  - UnityEngine.MonoBehaviour.StartCoroutine: target 0x3ccbf8c (x4), real_method_prologue_unresolved, UnityEngine.CoreModule.dll.
  - UnityEngine.WaitForSeconds..ctor: target 0x3cd11cc (x2), real_method_prologue_unresolved, UnityEngine.CoreModule.dll.
  - UnityEngine.Transform.get_position: target 0x3cd4584 (x5), real_method_prologue_unresolved, UnityEngine.CoreModule.dll.
  - UnityEngine.Transform.set_position: target 0x3cd4624 (x1), real_method_prologue_unresolved, UnityEngine.CoreModule.dll.
  - UnityEngine.Transform.set_rotation: target 0x3cd47fc (x1), real_method_prologue_unresolved, UnityEngine.CoreModule.dll.
  - UnityEngine.Transform.SetParent: target 0x3cd4fac (x1), real_method_prologue_unresolved, UnityEngine.CoreModule.dll.
- Of the 26 resolved distinct targets, 14 are Assembly-CSharp (game) code — exactly the coroutines.jsonl callee_count 14 crosscheck. The machine calls game code directly; it is a required gameplay machine (disposition `required_historical_169`), not an excluded candidate.
- BLR indirect calls (7 sites, no static target): 0x22541d8 (x9), 0x2254298 (x9), 0x225467c (x9), 0x2254714 (x9), 0x225479c (x9), 0x2254814 (x9), 0x2254868 (x9).
- Unresolved tail: 30 calls / 12 distinct targets have no metadata_targets in the census; the local metadata table resolves none of them either (see below). No claim is made about what they are.

## Local metadata crosscheck

- metadata_methods.jsonl (local only, 404 on main): 120743 lines, 110407 with vaddr, 10336 null-vaddr; delta counts {'0x4000': 110407} (all 0x4000); SHA `7d6a73ceae5f…` (== queue input_ref). global-metadata.dat local SHA `1ea14cf5829d…` (== queue input_ref).
No census exists for this child. Local-table resolved: 48 calls / 26 distinct — the only resolution source for this child (no census).
- Consequence: U1 stands unchanged. Repo-side resolution still needs the file in the repo (404 on main); the local crosscheck is local-only evidence, SHA-pinned, and does not close any unknown by itself.

## Limits

- MoveNext body is an empty stub in the DiffableCs output; no state, transition, yield or error path is established from that file.
- No lifecycle/temporal contract is claimed in this package for this child.
- The hidden-dependency proof is NOT PROVEN: the callee inventory is incomplete (see U1) and resolved callees already reach game code (see disassembly.resolved_callees_verified).
- This contract is PARTIAL (blocking unknowns U1, U2, U3, U4, U5); it does not certify the lifecycle and does not propose done.
- No claim is made about what the unresolved BL targets are (thunk cluster, PLT stubs, 0x1914dc0, ret-first stubs, real-method prologues without MethodDefs, BLR indirect).

## Prior work — none executed

- No executed prior work exists for this child. The only prior records located are queue-snapshot mentions in `batch-20-24/review/_fresh21/tasks.json`, `_fresh22/tasks.json` and `_fresh23/tasks.json` (state `pending`, `attempts=[]`, `review=null`; no disassembly, claim or verdict package). Searched: `batch-20-24/`, `batch-27/` and `batch-28/` (children, evidence, review, queue proposals).
- This lote executed the child from zero: MoveNext located via the local metadata table (SHA-pinned), cross-checked in `assembly_csharp_methods.jsonl` (T021 tables-verify: first 16 bytes match the fresh .so) and `coroutines.jsonl` (T032, SHA == queue input_ref: vaddr + 2052 bytes + callee_count 14).
- The live queue record still shows `attempts=[]` and `review=null` for this child. Discrepancy recorded, not corrected.

## Blocking unknowns

- **U1**: Identities of the 5 unresolved BL targets and the 7 BLR indirect calls. The 5 BL targets decode as il2cpp helper thunks (write barrier, lazy init, exception path, null/failure helpers - shapes matching the helper cluster measured in the sibling RTATaskCoroutineBridge machines); the 7 BLR targets are statically unknown (virtual/interface dispatch). No name, no behavior, no proof they are not game code.
  - Evidence (verbatim from the fresh definition in this lote): calls[] regenerated from the fresh linear disassembly: 5 distinct unresolved BL targets (23 BL calls) classified il2cpp_helper_thunk_cluster, plus 7 BLR sites classified blr_indirect_no_target. The local metadata table (SHA-pinned) has no entry for any of them; metadata_methods.jsonl is 404 on main.
  - What would resolve it: metadata_methods.jsonl + global-metadata.dat (both 404 on main, user PC/Drive only) mapping those vaddrs to MethodDefs, or a decompiler/index run against libil2cpp.so with the metadata.
- **U2**: Entry/drive - who calls the public Slide() (and StartSlide), on what timing, and what drives this coroutine (Unity scheduler / StartCoroutine callers). The machine itself calls MonoBehaviour.StartCoroutine at 4 sites, but no caller of Slide() is established in this run and no call-graph index exists locally.
  - Evidence (verbatim from the fresh definition in this lote): Owner .cs contains only LevelSkateboardItemHandlerBase; Slide() is public with [IteratorStateMachine] (lines 414 and 415) and its body is empty in Cpp2IL; no caller of Slide() or StartSlide() is visible in any file consulted in this run.
  - What would resolve it: A call-graph index (metadata_methods.jsonl + all call sites, both absent locally) resolving the callers of LevelSkateboardItemHandlerBase.Slide/StartSlide, plus runtime observation; out of scope for this static child.
- **U3**: Full exception regions and complete method bodies for MoveNext; exception behavior beyond the measured window. The window ends at the next metadata start (get_Current), an inspection bound, not body-extent proof.
  - Evidence (verbatim from the fresh definition in this lote): Inspection window 0x2254114-0x2254918 (2052 bytes, coroutines.jsonl T032), capped false, complete_body_proven false; no exception edges recovered in this run.
  - What would resolve it: Exception tables / non-contiguous body regions from global-metadata.dat + libil2cpp.so (metadata absent locally).
- **U4**: Semantics of the 8 jump-table states - which state corresponds to which yield/resume point (WaitForSeconds, LeanTween, ramp/rail transitions), and the meaning of the shared return-false paths. States 2 and 3 share the fresh-entry target; state meanings are not established from the bytes alone.
  - Evidence (verbatim from the fresh definition in this lote): Jump table measured from the fresh .so: 8 states, table in .rodata, base at the block right after the br; entries 0x3b/0xb7/0x0/0x0/0x119/0x121/0x129/0x141; each resume target is an instruction start and CFG-reachable, but no state is labeled with a yield meaning by the bytes.
  - What would resolve it: State/yield semantics from a decompiled MoveNext or a runtime trace of the Slide coroutine.
- **U5**: Dependency unknowns T022, T023, T024, T025 - the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. No required dependency is hidden or fabricated: whatever T022-T025 certify (helpers, generics, scheduler contracts) is outside this recut.
  - Evidence (verbatim from the fresh definition in this lote): Queue record (live_T026.json rev 2425): this child lists T022, T023, T024, T025 as dependencies; no T022-T025 record was examined in this run. Parent acceptance lists T024 and T025 as blockers.
  - What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish.
- **U6**: Global async/event/coroutine coverage - this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
  - Evidence (verbatim from the fresh definition in this lote): Parent T026: 449 children, 458 events, 1147 closure candidates (reconciliation record); this record covers exactly one machine.
  - What would resolve it: Not applicable - scope statement, not a resolvable unknown.
- Why U2 (scheduler/entry-drive) is a blocker here and not a detail: per the batch-26 scheduler-as-blocker rule, when unblocking depends on the scheduler it is recorded as a blocker in `blocking_unknowns[]`. This machine's lifecycle certification (completion, error, cancel, continuation timing and caller) depends on scheduler semantics that were never measured — the contract covers MoveNext only, inside its window.

## Excluded from `blocking_unknowns[]`

- **U6**: Global-coverage scope statement, not an unknown of this child: it states that this record covers exactly one machine of the parent inventory (449 children), which is a scope boundary, not a fact that blocks certifying this child. Precedent: the lote 27 group C removal of the same global-coverage id was verified and SUSTAINED by the independent re-review (batch-27-verdicts.md); the lote 28 group D removals follow the same precedent.

## Divergences vs prior / briefing

- **D-a6-noprior — No executed prior work exists for this child**: The only prior records located are queue-snapshot mentions in batch-20-24/review/_fresh21/tasks.json, _fresh22/tasks.json and _fresh23/tasks.json (state pending, attempts=[], review=null; no disassembly, claim or verdict package). No work was found in batch-20-24, batch-27 or batch-28 beyond those snapshots. The child was executed from zero in this lote: MoveNext located via the local metadata table (SHA-pinned) and cross-checked in assembly_csharp_methods.jsonl (T021 tables-verify) and coroutines.jsonl (T032, SHA == queue input_ref).
- **D-a6-callee-count — coroutines.jsonl callee_count crosscheck closes**: coroutines.jsonl (T032) records callee_count 14 for <Slide>d__69; the regenerated calls[] resolve exactly 14 distinct Assembly-CSharp (game) callees. The remaining resolved targets are UnityEngine (12 distinct) and the unresolved tail is 5 il2cpp helper targets + 7 BLR sites.
- **D-dispatch-fix — Dispatch detector pattern fixed in this lote's generator**: The batch-28 detector matched only offset-less loads (`[x19]`); the state load here is `ldr w8, [x19, #0x10]` (offset 0x10), so the pattern missed it. Fixed in measure_group_d29.py with regex `\[x19(,|\])`. Dispatch is now measured (direct_branches for 02001422, jump_table for 020014a6). No prior datum was changed: neither child had a measured dispatch before.
- **D-a6-1 (lote-29 fix-up)** — `window_sha256_matches_census` set to null in result.json disassembly.inspection and in verify.json: no census exists for this child, so the flag was tautological (the synthetic inspection SHA compared against itself). The sibling flags already use null for the not-applicable (window_bytes_match_prior_bin, cfg_equals_census_reachable, taken_cfg_matches_census). The inspection remains synthetic (SHA computed from the fresh .so slice in this run).

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5)**. Proposed verdict: **accept-partial**. The child stays pending in the queue; no lifecycle is certified; nothing proposes `done`.
