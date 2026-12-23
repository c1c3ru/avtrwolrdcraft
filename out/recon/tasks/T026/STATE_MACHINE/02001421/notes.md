# Notes — T026/STATE_MACHINE/02001421

- Machine: `<WaitNextFrame>d__4` — Reconcile lifecycle PWC.QA.RTA.RTATaskCoroutineBridge::<WaitNextFrame>d__4
- Owner: `PWC.QA.RTA.RTATaskCoroutineBridge` (type_definition_index 5151, type_token 0x02001421)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025; `attempts=[]`, `review=null`, `evidence_refs=[]` in the live shard (rev 2425) — the prior work below was never imported into the queue. Discrepancy recorded, not corrected.
- Base of this package: main HEAD eee8f52f (merge of PR #299), index rev 2425, fragment T026 rev 2289–2425 (SHA `54c24661…`, counts 353/0/97/0/0/450). Drift note: no drift; main HEAD and index rev re-verified by fresh download 2026-12-23 ~11:05; PR #301 (lote 28) still open, not merged.

## Standing measurement rules applied in this lote

- Gate measured against the CFG-reachable set, not the census scope (lote-28 lesson: the census-scope gate downgraded 3 lote-28 verdicts — b9 omitted 1 reachable BL, bc omitted 3, d2 recorded taken 3 where the reachable count was 53). Strict taken vs RET: RET named separately, never counted as taken.
- Bloco não-token tem 6.390 entradas (o "6.389" era off-by-one do doc-fonte; a reconciliação do T022 confirmou que o bloco EXISTE, tabela `.got`→`.data`).
- Rótulos do header de tabelas: par 10 = parameters, par 11 = fields, stride 12.
- `file_offset` para todos os filhos, incluindo em `calls[]` (BLR: target/file_offset null, `blr_indirect_no_target`).
- Direção do despacho async re-medida em cada filho, incluindo variantes (`w22`, `b.ne`, jump table com `ldrh`).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATaskCoroutineBridge.cs` — 4792 bytes, blob `c84c025d01b722bc67f051d0b04bdad0c7afccca`, SHA-256 `c33931152498c2407e302ef67ace852b425341e9b6e5ba51ba861ac241ee1ad3` (fresh from main via GitHub MCP get_file_contents, 2026-12-23 ~11:05; byte-identical to the prior local copy).
- Machine struct: lines 94-105. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0` (line 96)
  - `public AsyncTaskMethodBuilder <>t__builder; //Field offset: 0x8` (line 97)
  - `private TaskAwaiter <>u__1; //Field offset: 0x20` (line 98)
- Link: `[AsyncStateMachine(typeof(<WaitNextFrame>d__4))]` at line 163; declaring method (line 164): `public static Task WaitNextFrame() { }`.
- MoveNext: line 100 — `private override void MoveNext() { }` (empty stub in DiffableCs output). SetStateMachine: line 103, `[DebuggerHidden]` (line 102).
- StartCoroutine mentions in file: 0.

## Disassembly re-measurement (lote 29, fresh .so)

- libil2cpp.so fresco: 74.680.624 B, SHA `b63661fa…` (== input_ref da fila; `il2cpp_in/libil2cpp.so` on main). ELF code delta (sections .text/.il2cpp/.plt): 0x4000; .rodata delta 0x0 (PT_LOAD 1).
- MoveNext: vaddr 0x2236948, file_offset 0x2232948 (delta 0x4000, re-derived from this child's own census metadata_targets (7 pinned, all delta 0x4000)).
- Window: start 0x2236948, exclusive stop 0x2236b14, 460 bytes, SHA `e22621f891fd…`; window SHA matches the census inspection SHA: True; window bytes byte-identical to the prior .bin: True; .bin SHA matches inspection SHA: True.
- Linear disassembly: 115 instructions; CFG-reachable set: 110; census reachable set: 110; CFG==census: True; reachable_not_disassembled: []; linear_not_reachable: 5 instructions (0x2236a5c, 0x2236a60, 0x2236a64, 0x2236a68, 0x2236a6c).
- Strict taken (CFG basis): 12 {'tbnz': 2, 'cbz': 2, 'cbnz': 3, 'b': 3, 'b.cond': 1, 'tbz': 1} (census taken: 12; sites match census: True). RET is counted separately, never as taken: ['0x2236a50'] (1; census RET sites: ['0x2236a50']).
- Calls crosscheck: census 25 vs fresh linear 25; mismatch: []; fresh extra calls: 0.
- Census verbatim: status `bounded_flow_only`; edges by kind {'fallthrough': 106, 'taken': 12, 'RET': 1}; unknown_control []; exception_edges_recovered False; complete_body_proven False.
- Census assumptions (verbatim):
  - All calls may return for this local graph; nonreturning/throwing callees are not classified.
  - A next-metadata-start/capped range is an inspection bound, not body extent proof.
  - State dispatch/yield/field semantics have not been recovered by this graph extraction.
- Async completion pattern (shape observation only): 0x2236a24 (mov w8, #-2; then str w8, [x19], #8), 0x2236aac (mov w8, #-2; then str w8, [x19], #8) — each site decodes `mov w8, #-2`; no state/yield semantics are claimed.
- BL target 0x1914dc0: site(s) ['0x2236b10'] (1 call); last call of the window: True. Bytes at file offset 0x1910dc0 in the in-repo .so do not decode as ARM64 (prior D2).

## Dispatch — re-measured

- Kind: direct branches (no jump table). State load: `ldr w8, [x19]` at 0x2236988.
- Following instructions:
  - 0x223698c ldr x20, [x20, #0xce0]
  - 0x2236990 cbz w8, #0x2236a04
  - 0x2236994 bl #0x2236518
  - 0x2236998 bl #0x2236254
  - 0x223699c cbz x0, #0x2236a54
  - 0x22369a0 mov x1, xzr
  - 0x22369a4 bl #0x33cbf2c
  - 0x22369a8 str x0, [sp, #8]
  - 0x22369ac add x0, sp, #8
  - 0x22369b0 mov x1, xzr
  - 0x22369b4 bl #0x3283b04
  - 0x22369b8 tbnz w0, #0, #0x2236a18
- Dispatch targets verified (instruction start + CFG-reachable + first instruction):
  - 0x2236990 `cbz w8, #0x2236a04` → 0x2236a04 — `ldr x8, [x19, #0x20]`.
  - 0x223699c `cbz x0, #0x2236a54` → 0x2236a54 — `bl #0x1b88980`.
  - 0x22369b8 `tbnz w0, #0, #0x2236a18` → 0x2236a18 — `add x0, sp, #8`.
- Direction re-measured: `cbz w8` — state==0 → RESUME (first insn `ldr x8, [x19, #0x20]`, loads <>u__1, state=-1 stored); any other state falls through to the entry path (factory + Run). Matches the prior flow_observed direction.

## calls[] (regenerated from the fresh linear disassembly)

- Total: 25 calls (census: 25), 20 distinct targets; resolved: 7 calls / 7 distinct (census metadata_targets, verbatim); unresolved: 18 calls / 13 distinct (file_offset derived by this child's own measured delta 0x4000).
- By classification (distinct targets / calls): il2cpp_helper_thunk_cluster 6/10; plt_stub 4/5; real_method_prologue_unresolved 9/9; undecodable_in_inrepo_so 1/1.
- Classification rule (mechanical, validated 187/187 against the batch-23 prior calls[] before use): no-decode → undecodable_in_inrepo_so; inside .plt (section headers of the fresh .so) → plt_stub; first insn `ret` → ret_first_stub; bare `b` / no-op-mov+`b` / str-push+bl plumbing → il2cpp_helper_thunk_cluster; otherwise real_method_prologue_unresolved; BLR → blr_indirect_no_target. No address-range literal is used except .plt from the ELF headers.
- Resolved callees (verified site-by-site against the prior calls[] metadata_targets):
  - PWC.QA.RTA.RTATaskCoroutineBridge.Run: target 0x2236254 — match with prior: True.
  - PWC.QA.RTA.RTATaskCoroutineBridge.<WaitNextFrame>g__EndOfFrame|4_0: target 0x2236518 — match with prior: True.
  - System.Runtime.CompilerServices.TaskAwaiter.get_IsCompleted: target 0x3283b04 — match with prior: True.
  - System.Runtime.CompilerServices.TaskAwaiter.GetResult: target 0x3283bd0 — match with prior: True.
  - System.Runtime.CompilerServices.AsyncTaskMethodBuilder.SetResult: target 0x32849c0 — match with prior: True.
  - System.Runtime.CompilerServices.AsyncTaskMethodBuilder.SetException: target 0x3284a64 — match with prior: True.
  - System.Threading.Tasks.Task.GetAwaiter: target 0x33cbf2c — match with prior: True.
- Unresolved tail: 18 calls / 13 distinct targets have no metadata_targets in the census; the local metadata table resolves none of them either (see below). No claim is made about what they are.

## Local metadata crosscheck

- metadata_methods.jsonl (local only, 404 on main): 120743 lines, 110407 with vaddr, 10336 null-vaddr; delta counts {'0x4000': 110407} (all 0x4000); SHA `7d6a73ceae5f…` (== queue input_ref). global-metadata.dat local SHA `1ea14cf5829d…` (== queue input_ref).
- Census-resolved targets agreeing with the local table: 7; disagreements: []. Local-table resolved: 7 calls / 7 distinct — exactly the census-resolved set, nothing further.
- Consequence: U1 stands unchanged. Repo-side resolution still needs the file in the repo (404 on main); the local crosscheck is local-only evidence, SHA-pinned, and does not close any unknown by itself.

## Limits

- MoveNext body is an empty stub in the DiffableCs output; no state, transition, yield or error path is established from that file.
- No lifecycle/temporal contract is claimed in this package for this child.
- The hidden-dependency proof is NOT PROVEN: the callee inventory is incomplete (see U1) and resolved callees already reach game code (see disassembly.resolved_callees_verified).
- Prior contract is PARTIAL; it does not certify the lifecycle and does not propose done.
- No claim is made about what the unresolved BL targets are (thunk cluster, PLT stubs, 0x1914dc0, ret-first stubs, real-method prologues without MethodDefs, BLR indirect).

## Prior work (batch-24)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent review: independent-review-batch-24 (batch-20-24/review/review_batch-24.json, SHA-256 a6f07b4da54293c8d7348e9a4c009fc78b865b21ed7713b500f81d9402a45994, 38825 bytes, 2026-12-12); adjudicated verdict **partial**. (Lote-29 fix-up D-GD-1: the prior package falsely stated that no independent review existed — the batch-24 review existed. Recorded here; the verbatim prior package is not rewritten.)
- Review verdict reason (verbatim from batch-20-24/review/review_batch-24.json): Partial stands on P2 alone: the single uncharacterized target 0x24d1530 (substantial unidentified method). Everything else verified (25/25 calls, 12/12 taken strict, RET 0x2236a50, file_offset correct).
- Review scope notes (verbatim): Stays pending until 0x24d1530 is named or characterized by P2. Same dependency note as 02001420 (drives accepted sibling 0200141f).
- Review residual (carried, not resolved): 0x24d1530 (1 site) — the sole genuinely uncharacterized target. 0x1c4d150 (landing-pad helper) and 0x1914dc0 (0 valid instructions, non-code) are characterized, not ground.
- Review note carried (cosmetic, not in the lote-29 defect list, not fixed in this round): the calls[] notes for the metadata-pinned factory, Run and GetAwaiter entries say 'UNIDENTIFIED' while their own metadata_targets pin the identities — stale label.
- Prior census: census reachable 110 instructions; 25 call sites, 7 metadata_targets.
- Verdict reason, verbatim from `prior-batch-24/result.json`: "Hidden-dependency check did not close on (a) and (b). (a) 3 distinct BL targets (3 sites) are unidentified — 0x24d1530, 0x1c4d150 and 0x1914dc0, the last pointing into a region of libil2cpp.so that does not disassemble as AArch64 code. (b) No caller of the public QA entry point WaitNextFrame() is established in this run, and no call-graph index exists locally. Checks (c) and (d) closed. The child stays pending."
- Full prior package carried verbatim in `prior-batch-24/` (files listed in result.json `prior_work.files`, with bytes and SHA-256).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.
- The live queue record still shows `attempts=[]` and `review=null` for this child: the batch-24 work was never imported into the queue. Discrepancy recorded, not corrected.

## Blocking unknowns

- **U1**: Identities of the 3 unidentified BL targets. Only their call positions and prologue shapes are measured (0x24d1530 and 0x1c4d150 decode as function entries — 0x24d1530 shares its first 4 instructions with 0x24d14b4 in sibling 02001420; 0x1914dc0 does not decode at all); no name, no behavior, no proof they are not game code. Review correction (independent-review-batch-24, 2026-12-12): the sole genuinely uncharacterized target is 0x24d1530 (1 site); 0x1c4d150 (landing-pad helper) and 0x1914dc0 (0 valid instructions, non-code) are characterized, not ground.
  - Evidence (verbatim from the prior result.json): Census calls: 3 distinct BL targets (0x24d1530, 0x1c4d150, 0x1914dc0) carry empty metadata_targets; 0x24d1530 has no .dynsym hit either (checked in this run); 0x1c4d150/0x1914dc0 were already unidentified in siblings 0200141b/02001420.
  - What would resolve it: metadata_methods.jsonl + global-metadata.dat (both 404 on main, user PC/Drive only) mapping those vaddrs to MethodDefs, or a decompiler/index run against libil2cpp.so with the metadata.
- **U2**: What the call to 0x1914dc0 does — its target bytes are statically undecodable, so neither its behavior nor its classification (game code or not) can be established statically. Review characterization (independent-review-batch-24, 2026-12-12): 0x1914dc0 is characterized as non-code (0 valid instructions) and is not a verdict ground. The question of what the call does is recorded, not closed; the id stays in the blocking set pending re-review.
  - Evidence (verbatim from the prior result.json): BL 0x1914dc0 at site 0x2236b10 (last instruction of the shared handler region); bytes at file offset 0x1910dc0 do not disassemble as AArch64; RX prefix 0x1914d6c..0x1922000 yields 0-4 instructions per 256 bytes vs 64/64 from 0x1922000 (measured in the 0200141b run).
  - What would resolve it: Runtime observation of the original code path, or recovery of the region's decoding (if it is packed/encrypted code, the unpacking step). Out of scope for this static child.
- **U3**: Entry/drive — who calls the public QA entry points (WaitEndOfFrame, WaitNextFrame, Run), on what timing, and whether anything in the game (as opposed to the QA/RTA harness) ever drives this machine. This machine measures the funnel downstream (factory + Run), not its own callers.
  - Evidence (verbatim from the prior result.json): Owner .cs contains only RTATaskCoroutineBridge; the start function body is empty in Cpp2IL; no caller of WaitEndOfFrame(), WaitNextFrame() or Run() is visible in any file consulted in this run.
  - What would resolve it: A call-graph index (metadata_methods.jsonl + all call sites, both absent locally) resolving the callers of RTATaskCoroutineBridge.WaitNextFrame/Run, plus runtime observation; out of scope for this static child.
- **U4**: Full exception regions and complete method bodies for MoveNext; exception behavior on the factory/Run/awaiter paths beyond the measured __cxa calls and the identified SetException.
  - Evidence (verbatim from the prior result.json): Census: complete_body_proven=false, exception_edges_recovered=false; inspection window ends at the next metadata start (0x2236b14), an inspection bound, not body-extent proof.
  - What would resolve it: Exception tables / non-contiguous body regions from global-metadata.dat + libil2cpp.so (metadata absent locally).
- **U5**: IL2CPP runtime helper internals — exact semantics of the 6 helper addresses, including whether any can throw, return abnormally, or touch game state.
  - Evidence (verbatim from the prior result.json): 0x1b886e8 (lazy init), 0x1b88694 (write barrier), 0x1b8885c (exception path), 0x1b88980 (null/failure), 0x1b886fc / 0x1b88dac (jump-table entries) are called from MoveNext; all lie outside the managed MethodDef range; only call sites and return-normal assumption are measured.
  - What would resolve it: A non-managed runtime/codegen address index, or a narrow-range disassembly of libil2cpp.so at those addresses with the metadata.
- **U6**: Internal structure of the .ctor, Dispose and SetStateMachine beyond the empty Cpp2IL stubs; whether Dispose cancels or clears anything.
  - Evidence (verbatim from the prior result.json): No .bin or window in this run for .ctor, Dispose or SetStateMachine of <WaitNextFrame>d__4; no factory/start-function window disassembled.
  - What would resolve it: Narrow-range disassembly of libil2cpp.so at the sibling method vaddrs (requires metadata_methods.jsonl to locate them).
- **U7**: Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut. The exclusion review is likewise incomplete: it documents the recorded exclusion and the checks that closed, it does not prove the exclusion hides nothing.
  - Evidence (verbatim from the prior result.json): Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; no T022–T025 record was examined in this run. Parent acceptance lists T024 and T025 as blockers.
  - What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish (especially the unidentified callees U1/U2 and any scheduler semantics).
- **U8**: Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
  - Evidence (verbatim from the prior result.json): Parent T026: 449 children, 458 events, 1147 closure candidates (reconciliation record); this record covers exactly one machine.
  - What would resolve it: Per-child verdicts for the remaining 448 machines plus the discovery round for events/closures (parent T026 scope, not this child).
- Why U3 (scheduler/entry-drive) is a blocker here and not a detail: per the batch-26 scheduler-as-blocker rule, when unblocking depends on the scheduler it is recorded as a blocker in `blocking_unknowns[]`. This machine's lifecycle certification (completion, error, cancel, continuation timing and caller) depends on scheduler semantics that were never measured — the contract covers MoveNext only, inside its window.

## Excluded from `blocking_unknowns[]`

- **U8**: Global-coverage scope statement, not an unknown of this child: it states that this record covers exactly one machine of the parent inventory (449 children), which is a scope boundary, not a fact that blocks certifying this child. Precedent: the lote 27 group C removal of the same global-coverage id was verified and SUSTAINED by the independent re-review (batch-27-verdicts.md); the lote 28 group D removals follow the same precedent.

## Divergences vs prior / briefing

- **D-briefing-21 — Briefing understated the prior work for this child**: The lote-29 briefing states there is no own directory for 02001421 (only mentions in build_0200141e.py / build_0200141f.py / build_02001420.py). Executed prior work WAS found and carried verbatim: batch-24/02001421/ (result.json, claim.json, notes.md) and batch-24/evidence/02001421/ (02001421.json census, 02001421.bin, 02001421.asm.txt). The mentions in the three build scripts are additional citations, not the only prior work.
- **D-extra-stubs — Linear-only `b` stubs confirmed unreachable in CFG and census**: 5 linear-only instructions (0x2236a5c, 0x2236a60, 0x2236a64, 0x2236a68, 0x2236a6c), all `b` to the shared handler entry, have no incoming edge in the census and none in the CFG-reachable set either; their shared target IS reachable. Same shape as the prior D2 note; confirmed, not re-interpreted.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7)**. Proposed verdict: **accept-partial**. The child stays pending in the queue; no lifecycle is certified; nothing proposes `done`.
