# Notes — T026/STATE_MACHINE/02001422

- Machine: `<Wrapper_Internal>d__5` — Reconcile lifecycle PWC.QA.RTA.RTATaskCoroutineBridge::<Wrapper_Internal>d__5
- Owner: `PWC.QA.RTA.RTATaskCoroutineBridge` (type_definition_index 5152, type_token 0x02001422)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025; `attempts=[]`, `review=null`, `evidence_refs=[]` in the live shard (rev 2425) — the prior work below was never imported into the queue. Discrepancy recorded, not corrected.
- Base of this package: main HEAD eee8f52f (merge of PR #299), index rev 2425, fragment T026 rev 2289–2425 (SHA `54c24661…`, counts 353/0/97/0/0/450). Drift note: no drift; main HEAD and index rev re-verified by fresh download 2026-12-23 ~11:05; PR #301 (lote 28) still open, not merged.

## Standing measurement rules applied in this lote

- Gate measured against the CFG-reachable set, not the census scope (lote-28 lesson: the census-scope gate downgraded 3 lote-28 verdicts — b9 omitted 1 reachable BL, bc omitted 3, d2 recorded taken 3 where the reachable count was 53). Strict taken vs RET: RET named separately, never counted as taken.
- Bloco não-token tem 6.390 entradas (o "6.389" era off-by-one do doc-fonte; a reconciliação do T022 confirmou que o bloco EXISTE, tabela `.got`→`.data`).
- Rótulos do header de tabelas: par 10 = parameters, par 11 = fields, stride 12.
- `file_offset` para todos os filhos, incluindo em `calls[]` (BLR: target/file_offset null, `blr_indirect_no_target`).
- Direção do despacho async re-medida em cada filho, incluindo variantes (`w22`, `b.ne`, jump table com `ldrh`).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATaskCoroutineBridge.cs` — 4792 bytes, blob `c84c025d01b722bc67f051d0b04bdad0c7afccca`, SHA-256 `c33931152498c2407e302ef67ace852b425341e9b6e5ba51ba861ac241ee1ad3` (fresh from main via GitHub MCP get_file_contents, 2026-12-23 ~11:05; byte-identical to the prior local copy).
- Machine class: lines 108-144. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10` (line 110)
  - `private object <>2__current; //Field offset: 0x18` (line 111)
  - `public IEnumerator routine; //Field offset: 0x20` (line 112)
  - `public TaskCompletionSource<Boolean> tcs; //Field offset: 0x28` (line 113)
- Link: `[IteratorStateMachine(typeof(<Wrapper_Internal>d__5))]` at line 166; declaring method (line 167): `private static IEnumerator Wrapper_Internal(IEnumerator routine, TaskCompletionSource<Boolean> tcs) { }`.
- MoveNext: line 130 — `private override bool MoveNext() { }` (empty stub in DiffableCs output). Enumerator: no SetStateMachine.
- StartCoroutine mentions in file: 0.

## Disassembly re-measurement (lote 29, fresh .so)

- libil2cpp.so fresco: 74.680.624 B, SHA `b63661fa…` (== input_ref da fila; `il2cpp_in/libil2cpp.so` on main). ELF code delta (sections .text/.il2cpp/.plt): 0x4000; .rodata delta 0x0 (PT_LOAD 1).
- MoveNext: vaddr 0x2236b80, file_offset 0x2232b80 (delta 0x4000, census has ZERO metadata_targets; delta judged by the established 0x4000 (siblings + ELF RX segment + direct .so probe)).
- Window: start 0x2236b80, exclusive stop 0x2236c18, 152 bytes, SHA `e0e139d45209…`; window SHA matches the census inspection SHA: True; window bytes byte-identical to the prior .bin: True; .bin SHA matches inspection SHA: True.
- Linear disassembly: 38 instructions; CFG-reachable set: 38; census reachable set: 38; CFG==census: True; reachable_not_disassembled: []; linear_not_reachable: 0 instructions ().
- Strict taken (CFG basis): 5 {'tbnz': 1, 'b.cond': 1, 'cbnz': 1, 'b': 1, 'cbz': 1} (census taken: 5; sites match census: True). RET is counted separately, never as taken: ['0x2236c10'] (1; census RET sites: ['0x2236c10']).
- Calls crosscheck: census 4 vs fresh linear 4; mismatch: []; fresh extra calls: 0.
- Census verbatim: status `bounded_flow_only`; edges by kind {'fallthrough': 36, 'taken': 5, 'RET': 1}; unknown_control []; exception_edges_recovered False; complete_body_proven False.
- Census assumptions (verbatim):
  - All calls may return for this local graph; nonreturning/throwing callees are not classified.
  - A next-metadata-start/capped range is an inspection bound, not body extent proof.
  - State dispatch/yield/field semantics have not been recovered by this graph extraction.
- Async completion pattern: none (enumerator child; no `mov w8, #-2` site in the window).
- BL target 0x1914dc0: site(s) [] (0 call); last call of the window: False.

## Dispatch — re-measured

- Kind: direct branches (no jump table). State load: `ldr w8, [x19, #0x10]` at 0x2236bac.
- Following instructions:
  - 0x2236bb0 cmp w8, #1
  - 0x2236bb4 b.eq #0x2236be0
  - 0x2236bb8 cbnz w8, #0x2236c04
  - 0x2236bbc ldr x1, [x19, #0x20]
  - 0x2236bc0 mov w8, #-1
  - 0x2236bc4 str x1, [x19, #0x18]!
  - 0x2236bc8 mov x0, x19
  - 0x2236bcc stur w8, [x19, #-8]
  - 0x2236bd0 bl #0x1b88694
  - 0x2236bd4 mov w0, #1
  - 0x2236bd8 stur w0, [x19, #-8]
  - 0x2236bdc b #0x2236c08
- Dispatch targets verified (instruction start + CFG-reachable + first instruction):
  - 0x2236bb4 `b.eq #0x2236be0` → 0x2236be0 — `ldr x0, [x19, #0x28]`.
  - 0x2236bb8 `cbnz w8, #0x2236c04` → 0x2236c04 — `mov w0, wzr`.
  - 0x2236bdc `b #0x2236c08` → 0x2236c08 — `ldp x20, x19, [sp, #0x10]`.
- Direction re-measured: state 0 falls through to the fresh-entry body (loads `routine` at [x19, #0x20]); state==1 (`b.eq`) resumes at the tcs path (loads `tcs` at [x19, #0x28]); any other state (`cbnz`) goes to the return-false epilogue (`mov w0, wzr`).

## calls[] (regenerated from the fresh linear disassembly)

- Total: 4 calls (census: 4), 4 distinct targets; resolved: 0 calls / 0 distinct (census metadata_targets, verbatim); unresolved: 4 calls / 4 distinct (file_offset derived by this child's own measured delta 0x4000).
- By classification (distinct targets / calls): il2cpp_helper_thunk_cluster 3/3; real_method_prologue_unresolved 1/1.
- Classification rule (mechanical, validated 187/187 against the batch-23 prior calls[] before use): no-decode → undecodable_in_inrepo_so; inside .plt (section headers of the fresh .so) → plt_stub; first insn `ret` → ret_first_stub; bare `b` / no-op-mov+`b` / str-push+bl plumbing → il2cpp_helper_thunk_cluster; otherwise real_method_prologue_unresolved; BLR → blr_indirect_no_target. No address-range literal is used except .plt from the ELF headers.
- Resolved callees (from the local metadata table; no prior calls[] to compare):
- Of the 0 resolved distinct targets, 0 are Assembly-CSharp (game) code — exactly the coroutines.jsonl callee_count 14 crosscheck. The machine calls game code directly; it is a required gameplay machine (disposition `required_historical_169`), not an excluded candidate.
- Unresolved tail: 4 calls / 4 distinct targets have no metadata_targets in the census; the local metadata table resolves none of them either (see below). No claim is made about what they are.

## Local metadata crosscheck

- metadata_methods.jsonl (local only, 404 on main): 120743 lines, 110407 with vaddr, 10336 null-vaddr; delta counts {'0x4000': 110407} (all 0x4000); SHA `7d6a73ceae5f…` (== queue input_ref). global-metadata.dat local SHA `1ea14cf5829d…` (== queue input_ref).
- Census-resolved targets agreeing with the local table: 0; disagreements: []. Local-table resolved: 0 calls / 0 distinct — exactly the census-resolved set, nothing further.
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
- Review verdict reason (verbatim from batch-20-24/review/review_batch-24.json): Partial stands on P2 + P4: 0x2fc1730 is a substantial unidentified method, and the wrapped routine is caller-supplied with no visible caller, so nothing proves the machine is driven only by QA. The ground is narrower than the adjudication stated (only 1 of the 4 BL targets is uncharacterized, not all 4).
- Review scope notes (verbatim): Stays pending until 0x2fc1730 is characterized AND a caller of Run() (or another confinement proof for the wrapped routine) is established. Add a calls[] array for uniformity in the next fix-up round (no measurement change).
- Review residual (carried, not resolved): 0x2fc1730 (1 site) — the sole genuinely uncharacterized target — plus P4: the wrapped routine is caller-supplied with no visible caller. 0x1b886e8, 0x1b88694 and 0x1b88980 are runtime helpers characterized corpus-wide, not ground. The review's calls[] request was applied in this lote (4 calls, regenerated from the fresh linear disassembly).
- Prior census: census reachable 38 instructions; 4 call sites, 0 metadata_targets.
- Verdict reason, verbatim from `prior-batch-24/result.json`: "The recorded QA/automation/lobby exclusion is consistent with the owner namespace (PWC.QA.RTA) and the wrapper shape visible in bytes and Cpp2IL, but the hidden-dependency proof does not close: all 4 BL callees have empty metadata_targets in the census and metadata_methods.jsonl is 404 on main, so no callee can be shown to be QA-only or game code; the wrapped routine is caller-supplied (public Run(IEnumerator)) and no caller of Run() is visible in the owner file, so nothing proves the machine is driven only by the QA harness; and the inspection window ends at the fallthrough of the last BL, so the body past the window is unmeasured (complete_body_proven false). The child stays pending, documented."
- Full prior package carried verbatim in `prior-batch-24/` (files listed in result.json `prior_work.files`, with bytes and SHA-256).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.
- The live queue record still shows `attempts=[]` and `review=null` for this child: the batch-24 work was never imported into the queue. Discrepancy recorded, not corrected.

## Blocking unknowns

- **U1**: Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. No required dependency is hidden or fabricated: whatever T022-T025 certify (helpers, generics, scheduler contracts) is outside this recut. The exclusion review is likewise incomplete: it documents the recorded exclusion, it does not prove it hides nothing.
  - Evidence (verbatim from the prior result.json): Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; no T022-T025 record was examined in this run. Parent acceptance lists T024 and T025 as blockers.
  - What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish (especially the callee mapping U2 and any scheduler semantics), plus a dependency check of the exclusion itself once callee identities exist.
- **U2**: Identities of all 4 callees — which methods they are, whether any of them reaches game code (namespaces outside QA/lobby/automation) that the reimplementation would need, and what the 0x2fc1730 pointer-chain call does with the TaskCompletionSource. Review correction (independent-review-batch-24, 2026-12-12): only 0x2fc1730 (1 site) is genuinely uncharacterized; 0x1b886e8, 0x1b88694 and 0x1b88980 are runtime helpers characterized corpus-wide. P4 stands: the wrapped routine is caller-supplied with no visible caller.
  - Evidence (verbatim from the prior result.json): Census calls[]: 4 BL calls (sites 0x2236ba0, 0x2236bd0, 0x2236c00, 0x2236c14), all with metadata_targets []. metadata_methods.jsonl is 404 on main (confirmed). Callee windows read-only from il2cpp_in/libil2cpp.so show thunk/jump-table stubs (0x1b886e8, 0x1b88694, 0x1b88980) and a pointer-chain dereferencing function (0x2fc1730), none named.
  - What would resolve it: metadata_methods.jsonl (SHA 7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb, 404 on main, user PC/Drive only) plus global-metadata.dat to map the 4 native targets to MethodDefs; then a namespace check of each resolved callee.
- **U3**: Body continuation past 0x2236c18 — what MoveNext does after the BL at 0x2236c14 returns, and whether the window is the whole body. The state-1-with-null-tcs path's continuation is unmeasured.
  - Evidence (verbatim from the prior result.json): Census inspection: start 0x2236b80, exclusive_stop 0x2236c18, bytes 152, capped false, complete_body_proven false, next_metadata_start 0x2236c18. The last reachable instruction is the BL at 0x2236c14, whose fallthrough (0x2236c18) is outside the window (census edge inside: false).
  - What would resolve it: A wider inspection window past 0x2236c18 (fresh census with a larger range, or a disassembly of the following bytes from libil2cpp.so once the body extent is established) plus a complete-body proof.
- **U4**: Entry/caller — who calls Run(), what concrete IEnumerator is ever wrapped, whether any game code drives this machine, and how the runner drives it. The start function alone would not certify the coroutine even if it were measured.
  - Evidence (verbatim from the prior result.json): Owner .cs: public static Task Run(IEnumerator routine) (line 158) takes the wrapped routine as a caller-supplied argument; private static IEnumerator Wrapper_Internal(IEnumerator routine, TaskCompletionSource<Boolean> tcs) (line 167) with [IteratorStateMachine]. No caller of Run() or Wrapper_Internal is visible in the file; grep for StartCoroutine/StopCoroutine: 0 matches in the whole file. RTACoroutineRunner field declared only (line 146).
  - What would resolve it: Call-site resolution for Run() across the codebase plus runtime observation of which routines are wrapped; out of scope for this static child.
- **U5**: What the state-1 completion path does — whether the 0x2fc1730 call completes the TaskCompletionSource, signals an error, or does something else — and what the null-tcs branch at 0x1b88980 does.
  - Evidence (verbatim from the prior result.json): Disassembly: state-1 path loads tcs from [x19, #0x28], stores -1 to the state field, and either BLs to 0x2fc1730 with w1 = 1 (tcs non-null) or BLs to 0x1b88980 (tcs null). The 0x2fc1730 window dereferences a pointer chain from x2 and tail-calls 0x33783f0. No metadata maps any of these addresses to a method name.
  - What would resolve it: Resolution of U2 (callee identities), then disassembly of the resolved callees' bodies.
- **U6**: Which class/type the static-init guard belongs to and what the init BL (0x1b886e8 -> 0x1bc8270) initializes.
  - Evidence (verbatim from the prior result.json): Disassembly prologue: adrp x20 page base, ldrb w8, [x20, #0x727] static flag; init path loads a pointer from a table slot and BLs to 0x1b886e8 (thunk to 0x1bc8270), then stores 1 to the flag. The flag's owning type and the table slot's identity are not in the census.
  - What would resolve it: Resolution of U2 plus the metadata type table (global-metadata.dat) for the static field at that address.
- **U7**: All lifecycle behaviour beyond the measured window: states beyond the 0/1 dispatch, yields, completion, error, cancel, Dispose, Current, Reset, and any memory/callback/dependency effects.
  - Evidence (verbatim from the prior result.json): Census status bounded_flow_only, semantic_completion false, can_accept_machine false; Cpp2IL shows only empty method stubs and the interface list (IEnumerator<Object>, IEnumerator, IDisposable).
  - What would resolve it: Resolution of U2/U3, then disassembly of the full MoveNext body and its sibling windows (ctor, Dispose, Current getters, Reset).
- **U8**: Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
  - Evidence (verbatim from the prior result.json): This record covers exactly one machine of 449 T026 children; the queue (rev 2210) still lists 458 events and 1147 closure candidates as a separate discovery round (per parent scope).
  - What would resolve it: Per-child verdicts for the remaining 448 machines plus the discovery round for events/closures (parent T026 scope, not this child).
- Why U4 (scheduler/entry-drive) is a blocker here and not a detail: per the batch-26 scheduler-as-blocker rule, when unblocking depends on the scheduler it is recorded as a blocker in `blocking_unknowns[]`. This machine's lifecycle certification (completion, error, cancel, continuation timing and caller) depends on scheduler semantics that were never measured — the contract covers MoveNext only, inside its window.

## Excluded from `blocking_unknowns[]`

- **U8**: Global-coverage scope statement, not an unknown of this child: it states that this record covers exactly one machine of the parent inventory (449 children), which is a scope boundary, not a fact that blocks certifying this child. Precedent: the lote 27 group C removal of the same global-coverage id was verified and SUSTAINED by the independent re-review (batch-27-verdicts.md); the lote 28 group D removals follow the same precedent.

## Divergences vs prior / briefing

- **D-22-delta-zero — Census has ZERO metadata_targets; delta judged, not pinned**: The prior census records 0 metadata_targets, so no delta can be re-derived from this child's own census. Delta 0x4000 is judged by the established 0x4000 (siblings 02001420/02001421 with 7 pinned targets each, ELF RX segment delta, direct .so probe) and recorded explicitly as delta_zero_targets=true. MoveNext file_offset and every calls[] file_offset use this judged delta.
- **D-dispatch-fix — Dispatch detector pattern fixed in this lote's generator**: The batch-28 detector matched only offset-less loads (`[x19]`); the state load here is `ldr w8, [x19, #0x10]` (offset 0x10), so the pattern missed it. Fixed in measure_group_d29.py with regex `\[x19(,|\])`. Dispatch is now measured (direct_branches for 02001422, jump_table for 020014a6). No prior datum was changed: neither child had a measured dispatch before.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7)**. Proposed verdict: **accept-partial**. The child stays pending in the queue; no lifecycle is certified; nothing proposes `done`.
