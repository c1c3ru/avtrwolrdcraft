# Notes — T026/STATE_MACHINE/020013f1

- Machine: `<TryMoveToWorld_Internal>d__9` — Reconcile lifecycle PWC.QA.RTA.RTALevelsTester::<TryMoveToWorld_Internal>d__9
- Owner: `PWC.QA.RTA.RTALevelsTester` (type_definition_index 5103, type_token 0x020013f1)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD eee8f52f (merge of PR #299), index rev 2425, fragment T026 rev 2289–2425 (SHA `54c24661…`, counts 353/0/97/0/0/450). Drift note: no drift since the PR #299 merge; index rev 2425 and the T026 fragment re-verified by fresh download of reports/recon/tasks/T026.json (SHA-256 match) 2026-12-23 08:34.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTALevelsTester.cs` — 11284 bytes, blob `0db6b51e6d63acf0dc07b6182f4c9205bdd04965`, SHA-256 `0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8` (verified against main via the contents API + fresh download; byte-identical to the prior owner.cs).
- Machine struct: lines 224-238. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0` (line 226)
  - `public AsyncTaskMethodBuilder<String> <>t__builder; //Field offset: 0x8` (line 227)
  - `public string worldName; //Field offset: 0x20` (line 228)
  - `private <>c__DisplayClass9_0 <>8__1; //Field offset: 0x28` (line 229)
  - `private TaskAwaiter<String> <>u__1; //Field offset: 0x30` (line 230)
  - `private TaskAwaiter<Boolean> <>u__2; //Field offset: 0x38` (line 231)
- Iterator link: `[AsyncStateMachine(typeof(<TryMoveToWorld_Internal>d__9))]` at line 277; declaring method (line 278): `private static Task<String> TryMoveToWorld_Internal(string worldName) { }`.
- MoveNext: line 233 — `private override void MoveNext() { }` (empty stub in DiffableCs output). SetStateMachine: line 236, `[DebuggerHidden]` (line 235).
- StartCoroutine mentions in file: 0.

## Disassembly re-measurement (lote 28, fresh .so)

- libil2cpp.so fresco: 74.680.624 B, SHA `b63661fa…` (== input_ref da fila; `il2cpp_in/libil2cpp.so` on main). ELF code delta (sections .text/.il2cpp/.plt): 0x4000; .rodata delta 0x0 (PT_LOAD 1).
- MoveNext: vaddr 0x2220f20, file_offset 0x221cf20 (delta 0x4000, re-derived from this child's own census metadata_targets (17 pinned, all delta 0x4000)).
- Window: start 0x2220f20, exclusive stop 0x222196c, 2636 bytes, SHA `d38aadb6a963…`; window SHA matches the census inspection SHA: True; window bytes byte-identical to the prior .bin: True; .bin SHA matches inspection SHA: True.
- Linear disassembly: 659 instructions; census reachable set: 583; reachable_not_disassembled: []; linear_not_reachable: 76 instructions.
- Strict taken: 56 {'tbnz': 4, 'b.cond': 6, 'b': 11, 'cbz': 13, 'cbnz': 15, 'tbz': 7} (census taken: 56; sites match census: True). RET is counted separately, never as taken: ['0x22215c4'] (1; census RET sites: ['0x22215c4']).
- Calls crosscheck: census 132 vs fresh linear 132; mismatch: []; fresh extra calls: 0.
- Census verbatim: status `bounded_flow_only`; edges by kind {'fallthrough': 570, 'taken': 56, 'BR': 1, 'RET': 1}; unknown_control []; exception_edges_recovered False; complete_body_proven False.
- Census assumptions (verbatim):
  - All calls may return for this local graph; nonreturning/throwing callees are not classified.
  - A next-metadata-start/capped range is an inspection bound, not body extent proof.
  - State dispatch/yield/field semantics have not been recovered by this graph extraction.
- Async completion pattern (shape observation only): 0x2221578 (mov w8, #-2; then mov x21, x19), 0x22218e8 (mov w8, #-2; then mov x0, x19) — each site decodes `mov w8, #-2`; no state/yield semantics are claimed.
- BL target 0x1914dc0: site(s) ['0x2221968'] (1 call); last call of the window: True. Bytes at file offset 0x1910dc0 in the in-repo .so do not decode as ARM64 (prior D2).

## Dispatch (async) — re-measured

- Kind: jump table. State load: `ldr w8, [x19]` at 0x22210cc.
- Sequence:
  - 0x22210cc ldr w8, [x19]
  - 0x22210d0 adrp x23, #0x41ca000
  - 0x22210d4 ldr x23, [x23, #0xf08]
  - 0x22210d8 cmp w8, #3
  - 0x22210dc b.hi #0x2221280
  - 0x22210e0 adrp x9, #0xb56000
  - 0x22210e4 add x9, x9, #0x689
  - 0x22210e8 adr x10, #0x22210f8
  - 0x22210ec ldrb w11, [x9, x8]
  - 0x22210f0 add x10, x10, x11, lsl #2
  - 0x22210f4 br x10
- cmp max state: 3 (4 states); table vaddr 0xb56689, file_offset 0xb56689 (.rodata, delta 0x0), 1-byte entries (ldrb), base 0x22210f8, table SHA-256 `4310b5df577b…`.
- Resume entries (state == 0 → RESUME at the state-0 target; every entry loads an awaiter field whose offset matches the .cs):
  - state 0: entry 0x0 → 0x22210f8 — `ldr x8, [x19, #0x30]`; instruction start: True; in census reachable: False; resume stub: 5 insns (ldr x8, [x19, #0x30]; mov w9, #-1; str x8, [sp, #8]; str xzr, [x19, #0x30]; str w9, [x19]).
  - state 1: entry 0x5c → 0x2221268 — `ldr x8, [x19, #0x38]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x38]; mov w9, #-1; str x8, [sp]; str xzr, [x19, #0x38]; str w9, [x19]; b #0x22213bc).
  - state 2: entry 0xb → 0x2221124 — `ldr x8, [x19, #0x38]`; instruction start: True; in census reachable: False; resume stub: 5 insns (ldr x8, [x19, #0x38]; mov w9, #-1; str x8, [sp]; str xzr, [x19, #0x38]; str w9, [x19]).
  - state 3: entry 0x4b → 0x2221224 — `ldr x8, [x19, #0x30]`; instruction start: True; in census reachable: False; resume stub: 5 insns (ldr x8, [x19, #0x30]; mov w9, #-1; str x8, [sp, #8]; str xzr, [x19, #0x30]; str w9, [x19]).
- Census gap: 0/4 resume targets are in the census reachable set; 21 resume-stub instructions lie outside it (the census graph did not follow the BR edge).

## calls[] (regenerated from the fresh linear disassembly)

- Total: 132 calls (census: 132), 43 distinct targets; resolved: 17 calls / 14 distinct (census metadata_targets, verbatim); unresolved: 115 calls / 29 distinct (file_offset derived by this child's own measured delta 0x4000).
- By classification (distinct targets / calls): il2cpp_helper_thunk_cluster 9/86; plt_stub 4/5; real_method_prologue_unresolved 29/40; undecodable_in_inrepo_so 1/1.
- Classification rule (mechanical, validated 187/187 against the batch-23 prior calls[] before use): no-decode → undecodable_in_inrepo_so; inside .plt (section headers of the fresh .so) → plt_stub; first insn `ret` → ret_first_stub; bare `b` / no-op-mov+`b` / str-push+bl plumbing → il2cpp_helper_thunk_cluster; otherwise real_method_prologue_unresolved. No address-range literal is used except .plt from the ELF headers.
- Game-code callees (central check (a), verified site-by-site against the regenerated calls[]):
  - PWC.GameSceneManager.GetActiveSceneName: target 0x2072c64, count 1, sites ['0x2221340'] — match with prior: True.
- Unresolved tail: 115 calls / 29 distinct targets have no metadata_targets in the census; the local metadata table resolves none of them either (see below). No claim is made about what they are.

## Local metadata crosscheck

- metadata_methods.jsonl (local only, 404 on main): 120743 lines, 110407 with vaddr, 10336 null-vaddr; delta counts {'0x4000': 110407} (all 0x4000); SHA `7d6a73ceae5f…` (== queue input_ref). global-metadata.dat local SHA `1ea14cf5829d…` (== queue input_ref).
- Census-resolved targets agreeing with the local table: 14; disagreements: []. Local-table resolved: 17 calls / 14 distinct — exactly the census-resolved set, nothing further.
- Consequence: U1 stands unchanged. Repo-side resolution still needs the file in the repo (404 on main); the local crosscheck is local-only evidence, SHA-pinned, and does not close any unknown by itself.

## Limits

- MoveNext body is an empty stub in the DiffableCs output; no state, transition, yield or error path is established from that file.
- No lifecycle/temporal contract is claimed in this package for this child.
- The hidden-dependency proof is NOT PROVEN: the callee inventory is incomplete (see U1) and resolved callees already reach game code (see disassembly.game_code_callees_verified).
- Prior contract is PARTIAL; it does not certify the lifecycle and does not propose done.
- No claim is made about what the unresolved BL targets are (thunk cluster, PLT stubs, 0x1914dc0, ret-first stubs, real-method prologues without MethodDefs).

## Prior work (batch-23)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent review (`batch-20-24/review/review_batch-23.json`): verdict **partial**; final tally for the batch: 10 accept / 9 partial / 1 reject (total 20) — this child is one of the 9 partials. The batch-23 package was NOT sent to GitHub, so the child is still pending in the queue with no attempts, as the shard states.
- Prior census: census reachable 583 instructions; 132 call sites, 17 metadata_targets.
- Verdict reason, verbatim from `prior-batch-23/result.json`: "Exclusion reviewed against bytes + owner .cs + coroutines inventory, but the hidden-dependency proof does not close: the full callee set cannot be enumerated (29 of 43 distinct BL targets, 115 of 132 calls, have no metadata_targets in the census and metadata_methods.jsonl is 404 on main), and resolved callees already reach game code (PWC.GameSceneManager.GetActiveSceneName (x1)). The child stays pending, documented; no lifecycle contract was fabricated."
- Review verdict reason, verbatim from `review_batch-23.json`: "Partial mantido: 29 alvos distintos sem metadata; residual após faixas+pins = 2 (0x23ed7e0, 0x23f7e60). GetActiveSceneName nomeado é QA→game, não é o fundamento."
- Review residuals (uncharacterized targets remaining after all same-address pins, verbatim from the review reason): 0x23ed7e0, 0x23f7e60.
- Full prior package carried verbatim in `prior-batch-23`, `prior-batch-23-fresh23/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.
- The prior package was NOT sent to GitHub (`SEND_STOPPED_2026-12-12_batch20-24.md`); the child is still pending in the queue with no attempts, as the shard states (attempts=[], review=null). Discrepancy recorded, not corrected: the live queue record still shows attempts=[] / review=null although this work exists — the work was never imported into the queue.

## Prior-work check (other batches)

- No executed work on this child in batch-02, batch-03 or batch-04: the id appears there only in queue-snapshot files (`tasks_main.json`, `tasks_fresh.json`, review snapshots) — no child directory, no result/claim/notes.
- No work in batch-20, batch-21 or batch-24 (no child directory for this id).
- No work in batch-25 or batch-26 (the id appears only in queue-snapshot T026.json files). No work in batch-27 (children list does not include this id).
- The only prior executed work is batch-23 (+ the _fresh23 re-downloads), cited above.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U3) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Unresolved callee identities
  - Evidência (verbatim do prévio): 29 of 43 distinct BL targets (115 of 132 calls) have no metadata_targets in the census.
  - O que resolveria: metadata_methods.jsonl + global-metadata.dat (both 404 on main) mapping native targets to MethodDefs, or a fresh per-target resolution against the in-repo libil2cpp.so once a method index exists.
  - Lote-28 update: numbers re-measured and unchanged (resolved 17 calls / 14 distinct; unresolved 115 calls / 29 distinct); the local metadata table resolves nothing further.
- **U2** — BL target 0x1914dc0 (1 reachable call, the last call of the MoveNext window)
  - Evidência (verbatim do prévio): Bytes at file offset 0x1910dc0 in in-repo libil2cpp.so (SHA b63661fa…) do not decode as ARM64 code; the ELF entry point region of that file holds non-code bytes. The target cannot be identified or disassembled from the in-repo .so.
  - O que resolveria: The .so build the census was produced from, or a method index naming 0x1914dc0.
  - Lote-28 update: the 0x1914dc0 call site is re-measured at 0x2221968; last call of the window: True.
- **U3** — Exact QA call chain / direct caller of the start function
  - Evidência (verbatim do prévio): All method bodies are empty in Cpp2IL, so no caller of the start function is visible in the owner file; the async wrapper address is unknown without metadata.
  - O que resolveria: Caller-side disassembly (the MoveNext windows of the sibling QA machines that await this one) once wrapper addresses are known, or a whole-program call graph from metadata.
- **U4** — Lifecycle semantics: states, yields, completion/error/cancel, Dispose/Current/Reset behavior
  - Evidência (verbatim do prévio): Census assumption: 'State dispatch/yield/field semantics have not been recovered by this graph extraction.' Only the entry prologue, the call inventory, the taken/RET counts and the completion-epilogue shape were measured.
  - O que resolveria: A semantic read of the MoveNext body against resolved callee names (U1) plus the sibling windows (ctor, Dispose, Current, Reset).
  - Lote-28 update: the jump-table census gap is now measured — 0/4 resume targets are in the census reachable set; 21 resume-stub instructions lie outside it (see Dispatch). Per-state behavior after each resume entry remains unanalysed.
- **U5** — Dependencies T022, T023, T024, T025
  - Evidência (verbatim do prévio): Queue record lists T022/T023/T024/T025 as dependencies; none was examined in this run. Parent context: T024 pending (not reconciled), T025 partial (9 ready handlers, awaiting third-party review).
  - O que resolveria: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish.
- **U6** — Field semantics at runtime (values/effects of the game-type fields and awaiters)
  - Evidência (verbatim do prévio): Field offsets are recovered in the .cs, but no runtime values were measured; the fields name game objects (see central check (c)) without showing what the machine does with them.
  - O que resolveria: Resolution of U1/U4 (named callees + state semantics) and the metadata field table (global-metadata.dat).
- **U7** — QA/automation boundary at runtime
  - Evidência (verbatim do prévio): Owner is PWC.QA.RTA and the machine is async Task-based with no StartCoroutine in the file, but that is a static-shape observation, not runtime evidence of when/how the harness drives it.
  - O que resolveria: Call-site resolution for the start function (U3) plus runtime observation; out of scope for this static child.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U8: Global-coverage scope statement, not an unknown of this child: it states that this record covers exactly one machine of the parent inventory (449 children), which is a scope boundary, not a fact that blocks certifying this child. Precedent: the lote 27 group C removal of the same global-coverage id was verified and SUSTAINED by the independent re-review (batch-27-verdicts.md).

## Divergences vs prior (measured in this run)

- **D-cs-class — Machine class lines differ from prior (off-by-one in prior)**: prior class_lines 224-239 vs measured closing brace at line 238 (line 239 is blank; the struct closes at 238)
- **D-jt-gap — Jump-table census gap NOT recorded by the prior**: The census graph did not follow the BR edge, so 0/4 jump-table targets are in the census reachable set; 21 resume-stub instructions (awaiter load + state reset) lie outside the reachable set. The table was resolved in this run from the fresh .so; the gap is documented, not an unresolvable unknown. Linear and census call sets still agree except where noted (see D-calls-total).

## Regras aplicadas

- Scheduler as blocker: the scheduler unknown (U3) stays in `blocking_unknowns[]`; no prior id was removed without a per-id justification in "Excluded from blocking_unknowns[]" above.
- Every address cited in this package comes from the fresh disassembly, from the census verbatim, or from a verbatim prior quote (marked as such); no hex was hand-typed into the prose.
- `file_offset` is present for MoveNext and for every entry of `calls[]`, re-derived from this child's own census metadata_targets (delta 0x4000); never copied from a global delta.
- Strict taken vs RET: RET is named separately and never counted as taken (taken 56, RET 1).
- U-ids are semantically unique within this child (one unknown text per id, copied verbatim from the prior).
- Metadata table header labels: par 10 = parameters, par 11 = fields, stride 12 (recorded as the standing rule; no table-header label was rewritten in this package).
- Non-token block: 6.390 entries (the "6.389" in the source doc was an off-by-one; corrected). This count does not affect the numbers of this child.
- Zero-target census rule: not triggered here — this child's census carries 17 metadata_targets, so the delta was re-derived, not judged.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7)**. The child stays pending in the queue.
- Proposed verdict (worker, to be adjudicated by independent review): **accept-partial** — the prior contract is partial, the hidden-dependency proof is NOT PROVEN, and no lifecycle is certified. No child becomes done in this lote.
