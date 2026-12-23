# Notes — T026/STATE_MACHINE/020013f9

- Machine: `<<TryClaimItem_Internal>g__TryClickClaimButton|13_2>d` — Reconcile lifecycle PWC.QA.RTA.RTAStoreTester::<<TryClaimItem_Internal>g__TryClickClaimButton|13_2>d
- Owner: `PWC.QA.RTA.RTAStoreTester` (type_definition_index 5111, type_token 0x020013f9)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD eee8f52f (merge of PR #299), index rev 2425, fragment T026 rev 2289–2425 (SHA `54c24661…`, counts 353/0/97/0/0/450). Drift note: base verified by the coordinator 2026-12-23 ~10:55 by fresh download; the live files given to this worker re-verify locally (live_T026.json SHA-256 54c24661…); PR #301 (lote 28) is OPEN and unmerged — no drift noticed.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAStoreTester.cs` — 10211 bytes, blob `54cb6fe122a8cee83deecac8391edc033b94b7b4` (git blob SHA computed mechanically from these bytes — SHA-256 `618880f563db70336008dcc528853fee6d26832c16ca425b4963d55d1f728521`; the computation method was validated against the API-verified RTAManager.cs blob, which it reproduces exactly), byte-identical to the prior owner.cs in batch-23/020013f8, batch-23/020013f9 and batch-23/02001404.
- Machine struct: lines 20-32. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0` (line 22)
  - `public AsyncTaskMethodBuilder<Boolean> <>t__builder; //Field offset: 0x8` (line 23)
  - `public Component component; //Field offset: 0x20` (line 24)
  - `private TaskAwaiter<Boolean> <>u__1; //Field offset: 0x28` (line 25)
- Iterator link: `[AsyncStateMachine(typeof(<<TryClaimItem_Internal>g__TryClickClaimButton|13_2>d))]` at line 258; declaring method (line 260): `internal static Task<Boolean> <TryClaimItem_Internal>g__TryClickClaimButton|13_2(Component component) { }`.
- MoveNext: line 27 — `private override void MoveNext() { }` (empty stub in DiffableCs output). SetStateMachine: line 30, `[DebuggerHidden]` (line 29).
- StartCoroutine mentions in file: 0.

## Disassembly re-measurement (lote 29, fresh .so)

- libil2cpp.so fresco: 74.680.624 B, SHA `b63661fa…` (== input_ref da fila; `il2cpp_in/libil2cpp.so` on main). ELF code delta (sections .text/.il2cpp/.plt): 0x4000; .rodata delta 0x0 (PT_LOAD 1).
- MoveNext: vaddr 0x222511c, file_offset 0x222111c (delta 0x4000, re-derived from this child's own census metadata_targets (6 pinned, all delta 0x4000)).
- Window: start 0x222511c, exclusive stop 0x22256b4, 1432 bytes, SHA `2e6157280243…`; window SHA matches the census inspection SHA: True; window bytes byte-identical to the prior .bin: True; .bin SHA matches inspection SHA: True.
- Linear disassembly: 358 instructions; census reachable set: 333; CFG-reachable set recomputed from the fresh disassembly: 333 (identical to the census set: census-not-CFG [], CFG-not-census []); linear-not-CFG: 25 instructions (b-table entries 1..N and, for 020013f5, post-RET/unreached blocks — see below).
- Strict taken (gate, CFG set): 32 {'tbnz': 2, 'cbz': 7, 'b.cond': 2, 'b': 6, 'cbnz': 11, 'tbz': 4} (census taken: 32; sites match census: True; census-scope recount: 32, match: True). RET is counted separately, never as taken: ['0x222549c'] (1; census RET sites: ['0x222549c']).
- Calls crosscheck: census 68 vs fresh CFG 68 vs fresh linear 68; mismatch: []; fresh extra calls: 0. Linear-only BL sites (not CFG-reachable, not in calls[]): 0.
- Census verbatim: status `bounded_flow_only`; edges by kind {'fallthrough': 326, 'taken': 32, 'RET': 1}; unknown_control []; exception_edges_recovered False; complete_body_proven False.
- Census assumptions (verbatim):
  - All calls may return for this local graph; nonreturning/throwing callees are not classified.
  - A next-metadata-start/capped range is an inspection bound, not body extent proof.
  - State dispatch/yield/field semantics have not been recovered by this graph extraction.
- Async completion pattern (shape observation only): 0x222545c (`mov w8, #-2`; then `str w8, [x19], #8`) , 0x2225640 (`mov w8, #-2`; then `str w8, [x19], #8`)  — each site decodes `mov w8, #-2`; no state/yield semantics are claimed.
- BL target 0x1914dc0: site(s) ['0x22256b0'] (1 call); last call of the window: True. Bytes at file offset 0x1910dc0 in the in-repo .so do not decode as ARM64 (prior D2).

## Dispatch (async) — re-measured

- Kind: direct branches (no jump table, no `br` in the window). State load: `ldr w8, [x19]` at 0x222520c (this-base x19, moved from x0 at 0x2225134).
- Following instructions:
  - 0x2225210 ldr x23, [x23, #0x690]
  - 0x2225214 cbz w8, #0x2225238
  - 0x2225218 cmp w8, #1
  - 0x222521c b.ne #0x222536c
  - 0x2225220 ldr x8, [x19, #0x28]
  - 0x2225224 mov w9, #-1
  - 0x2225228 str x8, [sp, #8]
  - 0x222522c str xzr, [x19, #0x28]
  - 0x2225230 str w9, [x19]
  - 0x2225234 b #0x222532c
  - 0x2225238 ldr x8, [x19, #0x28]
  - 0x222523c mov w9, #-1
- Direction re-measured: `cbz w8, #0x2225238` — state==0 → RESUME at 0x2225238 (verified: first insn `ldr x8, [x19, #0x28]`, loads the awaiter at [x19, #0x28] — offset matches the .cs <>u__1 field).
- state==1 falls through to 0x2225220 (verified: first insn `ldr x8, [x19, #0x28]`, loads the awaiter at [x19, #0x28] — offset matches the .cs <>u__1 field).
- Any other state branches to 0x222536c (first insn `ldr x0, [x19, #0x20]` — the invalid-state/error path, not a resume).
- Awaiter offsets in the .cs: ['0x28']. All resume targets are in the CFG-reachable set.

## calls[] (regenerated from the fresh CFG-reachable disassembly)

- Total: 68 calls (census: 68, linear: 68), 28 distinct targets; resolved: 6 calls / 4 distinct (census metadata_targets, verbatim); unresolved: 62 calls / 24 distinct (file_offset derived by this child's own measured delta 0x4000).
- By classification (distinct targets / calls): il2cpp_helper_thunk_cluster 7/40; plt_stub 4/5; real_method_prologue_unresolved 16/22; undecodable_in_inrepo_so 1/1.
- Classification rule (mechanical, validated 187/187 against the batch-23 prior calls[] before use): no-decode → undecodable_in_inrepo_so; inside .plt (section headers of the fresh .so) → plt_stub; first insn `ret` → ret_first_stub; bare `b` / no-op-mov+`b` / str-push+bl plumbing → il2cpp_helper_thunk_cluster; otherwise real_method_prologue_unresolved. No address-range literal is used except .plt from the ELF headers.
- Game-code callees (central check (a), verified site-by-site against the regenerated calls[]):
  - PazuCore.WindowManager.ShowClickBlocker: target 0x1cb12dc, count 2, sites ['0x2225280', '0x2225360'] — match with prior: True.
- Unresolved tail: 62 calls / 24 distinct targets have no metadata_targets in the census; the local metadata table resolves none of them either (see below). No claim is made about what they are.

## Fallthrough b-tables (measured)

- Run of 26 consecutive `b` instructions at 0x222559c-0x2225604, all targeting 0x2225604; 1/26 entries are in the CFG-reachable set: entry 0 (0x222559c), reached by fallthrough from 0x2225598 (`bl #0x1b88980`). The remaining 25 entries decode as `b` but are reached by no CFG edge. The table is entered by fallthrough, not by an indirect branch; how an index selects an entry is not recovered.

## Local metadata crosscheck

- metadata_methods.jsonl (local only, 404 on main): 120743 lines, 110407 with vaddr, 10336 null-vaddr; delta counts {'0x4000': 110407} (all 0x4000); SHA `7d6a73ceae5f…` (== queue input_ref). global-metadata.dat local SHA `1ea14cf5829d…` (== queue input_ref).
- Census-resolved targets agreeing with the local table: 4; disagreements: []. Local-table resolved: 6 calls / 4 distinct — exactly the census-resolved set, nothing further.
- Consequence: U1 stands unchanged. Repo-side resolution still needs the file in the repo (404 on main); the local crosscheck is local-only evidence, SHA-pinned, and does not close any unknown by itself.

## Limits

- MoveNext body is an empty stub in the DiffableCs output; no state, transition, yield or error path is established from that file.
- No lifecycle/temporal contract is claimed in this package for this child.
- The hidden-dependency proof is NOT PROVEN: the callee inventory is incomplete (see U1) and resolved callees already reach game code (see disassembly.game_code_callees_verified).
- Prior contract is PARTIAL; it does not certify the lifecycle and does not propose done.
- No claim is made about what the unresolved BL targets are (thunk cluster, PLT stubs, 0x1914dc0, ret-first stubs, real-method prologues without MethodDefs).

## Prior work (batch-23)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent review: independent-review-batch-23 (batch-20-24/review/review_batch-23.json, 2026-12-12); adjudicated verdict **partial** (worker verdict: partial).
- Prior census: census reachable 333 instructions; 68 call sites, 6 metadata_targets.
- Review reason, verbatim from `batch-20-24/review/review_batch-23.json`: "REJECT — defeito material no registro: methods.move.file_offset está '0x22211c' em file_offset_derivation.methods_move_file_offset e em disassembly.methods.move.file_offset (e em notes.md:66 e no gerador build_result.py:111,125), mas o correto é 0x222111c (vaddr 0x222511c − delta 0x4000, re-derivado dos 6 metadata_targets do próprio filho). Verificado: a cabeça do .bin NÃO casa com o .so em 0x22211c e CASA em 0x222111c. Todo o resto verificado (358/358 linear, 68/68 calls, taken 32, RET 0x222549c, calls[] file_offsets corretos). Após o fix-up estreito o veredito passa a partial (residual de 2 alvos: 0x23e2788, 0x24f0964)."
- Worker verdict reason, verbatim from `prior-batch-23/result.json`: "Check (a) affirmatively fails: the named callees reach live game UI code — PazuCore.WindowManager.ShowClickBlocker (0x2225360 and 0x2225280), i.e. the QA machine shows a click-blocker overlay in the game UI — and the machine's own struct carries a UnityEngine.Component field (game type). In addition, 62 of 68 call sites (24 distinct targets, including managed-range addresses 0x23e2788, 0x24f0964, 0x24f13a8, 0x250f6f0, 0x25baf74, 0x2b311e0, 0x2fc0e34, 0x2fc0e64, 0x2fda800, 0x3077750, 0x3077980) have no metadata target and cannot be identified without metadata_methods.jsonl. The recorded exclusion matches the owner class nominally (PWC.QA.RTA), but hidden_dependency_proof is NOT PROVEN; the child stays pending, documented."
- Full prior package carried verbatim in `prior-batch-23`, `prior-batch-23-fresh23`, `prior-batch-23-fixup-orig/` (files and SHA-256 in `result.json`, section `prior_work.files`). The _fresh23 re-downloads are SHA-identical to the batch-23 census/.bin/.cs.
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work discrepancy (recorded, not corrected)

- The live queue record for this child still shows `attempts=[]` and `review=null`, although the prior package in `batch-20-24/batch-23/020013f9` exists and was independently reviewed (independent-review-batch-23, 2026-12-12). The work of batch-23 was never imported into the queue — the same discrepancy as lotes 27/28. This package copies the prior verbatim and cites it; it does not modify the queue.

## Prior-work check (other batches)

- No executed work on this child in batch-20, batch-21, batch-22 or batch-24: the id appears there only in queue-snapshot files, if at all — no child directory, no result/claim/notes.
- No work in batch-25, batch-26 or batch-27 (children lists do not include this id). No work in batch-28 (children list does not include this id).
- The only prior executed work is batch-23 (+ the _fresh23 re-downloads and the fixup/orig preservation), cited above.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U2) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity of the 62 unnamed call sites (24 distinct targets), in particular the managed-range targets 0x23e2788, 0x24f0964, 0x24f13a8, 0x250f6f0, 0x25baf74, 0x2b311e0, 0x2fc0e34, 0x2fc0e64, 0x2fda800, 0x3077750, 0x3077980 — whether any of them is game code beyond the ShowClickBlocker calls already identified.
  - Evidência (verbatim do prévio): Census calls list (verified against the independent capstone sweep: all 68 BL sites confirmed): 62 sites have metadata_targets []. The named ShowClickBlocker calls prove that at least some callees in this window are game UI code; the unnamed managed-range targets cannot be excluded from being game code either.
  - O que resolveria: metadata_methods.jsonl (SHA 7d6a73ce…) mapping these vaddrs to methods, or read-only disassembly of the targets in il2cpp_in/libil2cpp.so at file_offset vaddr-0x4000.
  - Lote-29 update: numbers re-measured against the CFG-reachable set and unchanged (resolved 6 calls / 4 distinct; unresolved 62 calls / 24 distinct); the local metadata table resolves nothing further; the CFG set equals the census set exactly.
- **U2** — Full driver chain: which code awaits this local function's Task<Boolean>, and whether the parent TryClaimItem_Internal itself is ever driven by game code rather than the QA test runner.
  - Evidência (verbatim do prévio): The machine is a local function of TryClaimItem_Internal (parent child 02001404, excluded, pending); its sibling 020013f8 calls it directly (BL 0x2224ef0 -> 0x2224a30). Cpp2IL bodies are empty, so no wider call chain is visible in .cs text. No StartCoroutine mention exists in the owner file (grep: 0).
  - O que resolveria: A native cross-reference search for callers of TryClaimItem_Internal / StartTestAsync, or source-level call-site evidence; then confirmation the chain is QA-only.
  - Lote-29 update: the dispatch is re-measured (state load ldr w8, [x19] at 0x222520c; cbz state==0 → RESUME, resume target loads the awaiter field — see Dispatch); the direct caller of the start function is still not established — no caller is visible in the owner file.
- **U3** — Whether the PazuCore UI dependence (ShowClickBlocker) and the Component field make this machine a required dependency of the reimplementation — i.e. whether reimplementing the store-claim flow would need this QA click step — or whether the dependence is one-way driving that the reimplementation can drop.
  - Evidência (verbatim do prévio): Named calls at 0x2225280 and 0x2225360 (PazuCore.WindowManager.ShowClickBlocker), both Assembly-CSharp.dll; field 'component' is a UnityEngine.Component (line 24, offset 0x20), read from [x19, #0x20] in the disassembly; RTAInput.TryClickAsync called twice (0x22252f8, 0x22254bc).
  - O que resolveria: The T024/T025 reconciliation and the parent scope decision on QA machines that manipulate live game UI; a semantic contract of what the claim click means in the game would be needed to judge substitutability.
- **U4** — Dependencies T022, T023, T024, T025 — all four are state pending in the queue (rev 2210); none was examined in this run. The final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.
  - Evidência (verbatim do prévio): Queue record (tasks_main.json rev 2210, SHA c1c36dfa…): this child lists T022, T023, T024, T025 as dependencies; attempts [], review null. Parent acceptance lists T024 and T025 as blockers.
  - O que resolveria: Reconciliation/acceptance of T022-T025 under the parent T026 plan, then a re-check of this record against what they establish (especially the method mapping U1 and any scheduler semantics).
- **U5** — Jump-table dispatch and exception-path semantics: how the 26-entry table at 0x222559c-0x2225604 is indexed, what the handler at 0x2225604 does for each state, and the full exception edges (exception_edges_recovered false, complete_body_proven false).
  - Evidência (verbatim do prévio): Census: unknown_control [], exception_edges_recovered false, complete_body_proven false. Capstone sweep: no br/blr in the window; all 25 table entries decode as b #0x2225604; the window ends at 0x22256b4 with two trailing BLs (0x22256ac/0x22256b0 area — last instruction BL 0x22256b0) and no RET after them.
  - O que resolveria: Read-only disassembly of the dispatcher and of the handler region beyond the window in il2cpp_in/libil2cpp.so, plus the exception-handling metadata.
  - Lote-29 update: 26 entries at 0x222559c-0x2225604 (prior said 25 — the entry at 0x222559c decodes as `b`, not BL; see D-b-table-0x222559c); how an index selects an entry is still not recovered, and exception-path semantics remain unanalysed.
- **U6** — Entry/factory/ctor — how the state machine struct is created and what initial state it starts in; the async builder setup before MoveNext runs; what Component is passed in.
  - Evidência (verbatim do prévio): Start function body empty in Cpp2IL (lines 258-260); no factory/ctor/wrapper bytes exist locally; the MoveNext prologue reads the state field at [x19] offset 0x0 and dispatches on it, but the initial-state value and the passed Component are not measured.
  - O que resolveria: The start-function wrapper bytes (factory/builder setup) and the ctor window, once recoverable.
- **U7** — QA boundary/timing — whether this machine ever runs in the shipped game, on what trigger, and what happens on stop/host destruction; whether the RTA store tests are reachable in the shipped build or only in a QA build.
  - Evidência (verbatim do prévio): Owner class is a public static class in namespace PWC.QA.RTA (QA/RTA tooling); the machine is an async Task state machine, not a Unity coroutine; no runtime observation exists in this run.
  - O que resolveria: Build/panel reachability evidence for the RTA tests plus runtime observation; out of scope for this static child.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U8: Global async/event/coroutine coverage scope statement, not an unknown of this child: it states that this record covers exactly one machine of the parent inventory (448 other T026 children), which is a scope boundary, not a fact that blocks certifying this child. Precedent: the lote 27 group C removal of the same global-coverage id was verified and SUSTAINED by the independent re-review (batch-27-verdicts.md), and the lote 28 group D removal of the equivalent id (U8) was sustained the same way.

## Divergences vs prior (measured in this run)

- **D-b-table-0x222559c — Fallthrough b-table measured (entry-0 reachability re-measured against the CFG set)**: Prior jump_table record: address_range 0x22255a0-0x2225600, 25 entries, all decoding as `b` to 0x2225604; census treatment: '0x22255a0-0x2225600 excluded from reachable addresses'. Measured 26 consecutive `b` instructions at 0x222559c-0x2225604, all targeting 0x2225604 — one more entry than the prior count. 1/26 entries are in the CFG-reachable set: entry 0 (0x222559c), reached by fallthrough from 0x2225598 (`bl #0x1b88980`). The remaining 25 entries decode as `b` but are reached by no CFG edge. Correction to the prior dispatch_mechanism: it says the table is entered 'after the BL at 0x222559c', but 0x222559c decodes as `b #0x2225604`, not a BL — the last BL before the table is at 0x2225598 (`bl #0x1b88980`). The table is entered by fallthrough, not by an indirect branch; how an index selects an entry is not recovered.
- **D-f9-dispatch-prior — Prior flow_shape mislabels the static-init guard tbnz as the state dispatch**: Prior flow_shape: 'state field read at [x19] (offset 0x0) with tbnz dispatch to 0x2225204'. Measured: the tbnz at 0x2225138 (`tbnz w8, #0, #0x2225204`) tests the static-init byte loaded at 0x2225130 (`ldrb w8, [x20, #0x6c9]`) and skips the guard BLs — it is not the state dispatch. The state dispatch is `ldr w8, [x19]` at 0x222520c, `cbz w8, #0x2225238` at 0x2225214 (state==0 → RESUME at 0x2225238), `cmp w8, #1; `b.ne #0x222536c` at 0x222521c.
- **D-completion-sites — Async completion sites measured (prior listed 0)**: Prior reachable_sites [] vs measured ['0x222545c', '0x2225640'] (each decodes `mov w8, #-2` with a `str w8, [xBase...]` store of the state field within 6 instructions); shape observation only, no state/yield semantics claimed.
- **D-f9-review-reject-fixed-in-batch-23 — Independent review REJECTED the original record for a material file_offset defect; the narrow fix-up was applied in batch-23 itself**: Review (review_batch-23.json, 2026-12-12): the original methods.move.file_offset was '0x22211c' in file_offset_derivation.methods_move_file_offset and in disassembly.methods.move.file_offset (and in notes.md:66 and in the generator build_result.py:111,125), but the correct value is 0x222111c (vaddr 0x222511c minus delta 0x4000, re-derived from the 6 metadata_targets of the child itself); the .bin head did NOT match the .so at 0x22211c and DID match at 0x222111c. The fix-up was applied in batch-23 (build_result.py 21:14, result.json now 0x222111c); the defective original is preserved verbatim in prior-batch-23-fixup-orig/. This run re-derives 0x222111c independently from the child's own census metadata_targets (6 pinned, all delta 0x4000), confirming the fix. After the narrow fix-up the verdict passes to partial (residual of 2 targets: 0x23e2788, 0x24f0964).

## Regras aplicadas

- Scheduler as blocker: the scheduler unknown (U2) stays in `blocking_unknowns[]`; no prior id was removed without a per-id justification in "Excluded from blocking_unknowns[]" above.
- Every address cited in this package comes from the fresh disassembly, from the census verbatim, or from a verbatim prior quote (marked as such); no hex was hand-typed into the prose.
- `file_offset` is present for MoveNext and for every entry of `calls[]`, re-derived from this child's own census metadata_targets (delta 0x4000); never copied from a global delta.
- Strict taken vs RET: RET is named separately and never counted as taken (taken 32, RET 1).
- Gate measured against the CFG-reachable set recomputed from the fresh disassembly (lote-28 lesson): in these 4 children the CFG set equals the census reachable set exactly, so no verdict is re-based by the change of denominator — the agreement itself is the measured finding.
- U-ids are semantically unique within this child (one unknown text per id, copied verbatim from the prior).
- Metadata table header labels: par 10 = parameters, par 11 = fields, stride 12 (recorded as the standing rule; no table-header label was rewritten in this package).
- Non-token block: 6.390 entries (the "6.389" in the source doc was an off-by-one; corrected). This count does not affect the numbers of this child.
- Zero-target census rule: not triggered here — this child's census carries 6 metadata_targets, so the delta was re-derived, not judged.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7)**. The child stays pending in the queue.
- Proposed verdict (worker, to be adjudicated by independent review): **accept-partial** — the prior contract is partial, the hidden-dependency proof is NOT PROVEN, and no lifecycle is certified. No child becomes done in this lote.
