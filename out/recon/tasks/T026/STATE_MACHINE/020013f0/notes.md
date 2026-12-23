# Notes — T026/STATE_MACHINE/020013f0

- Machine: `<TestWorldByNameAndGetErrorsAsync_Internal>d__13` — Reconcile lifecycle PWC.QA.RTA.RTALevelsTester::<TestWorldByNameAndGetErrorsAsync_Internal>d__13
- Owner: `PWC.QA.RTA.RTALevelsTester` (type_definition_index 5102, type_token 0x020013f0)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD eee8f52f (merge of PR #299), index rev 2425, fragment T026 rev 2289–2425 (SHA `54c24661…`, counts 353/0/97/0/0/450). Drift note: no drift since the PR #299 merge; index rev 2425 and the T026 fragment re-verified by fresh download of reports/recon/tasks/T026.json (SHA-256 match) 2026-12-23 08:34.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTALevelsTester.cs` — 11284 bytes, blob `0db6b51e6d63acf0dc07b6182f4c9205bdd04965`, SHA-256 `0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8` (verified against main via the contents API + fresh download; byte-identical to the prior owner.cs).
- Machine struct: lines 198-221. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0` (line 200)
  - `public AsyncTaskMethodBuilder<List`1<String>> <>t__builder; //Field offset: 0x8` (line 201)
  - `public string worldName; //Field offset: 0x20` (line 202)
  - `public string parentDirectory; //Field offset: 0x28` (line 203)
  - `public List<LevelType> levelTypes; //Field offset: 0x30` (line 204)
  - `public bool runWithSwitchers; //Field offset: 0x38` (line 205)
  - `private List<String> <errors>5__2; //Field offset: 0x40` (line 206)
  - `private string <directory>5__3; //Field offset: 0x48` (line 207)
  - `private RTALogger <logger>5__4; //Field offset: 0x50` (line 208)
  - `private List<ValueTuple`2<Type, LevelType>> <buildingsToTest>5__5; //Field offset: 0x58` (line 210)
  - `private TaskAwaiter <>u__1; //Field offset: 0x60` (line 211)
  - `private TaskAwaiter<List`1<String>> <>u__2; //Field offset: 0x68` (line 212)
  - `private TaskAwaiter<String> <>u__3; //Field offset: 0x70` (line 213)
  - `private int <i>5__6; //Field offset: 0x78` (line 214)
- Iterator link: `[AsyncStateMachine(typeof(<TestWorldByNameAndGetErrorsAsync_Internal>d__13))]` at line 274; declaring method (line 275): `private static Task<List`1<String>> TestWorldByNameAndGetErrorsAsync_Internal(string worldName, string parentDirectory, List<LevelType> levelTypes, bool runWithSwitchers) { }`.
- MoveNext: line 216 — `private override void MoveNext() { }` (empty stub in DiffableCs output). SetStateMachine: line 219, `[DebuggerHidden]` (line 218).
- StartCoroutine mentions in file: 0.

## Disassembly re-measurement (lote 28, fresh .so)

- libil2cpp.so fresco: 74.680.624 B, SHA `b63661fa…` (== input_ref da fila; `il2cpp_in/libil2cpp.so` on main). ELF code delta (sections .text/.il2cpp/.plt): 0x4000; .rodata delta 0x0 (PT_LOAD 1).
- MoveNext: vaddr 0x221ebf0, file_offset 0x221abf0 (delta 0x4000, re-derived from this child's own census metadata_targets (69 pinned, all delta 0x4000)).
- Window: start 0x221ebf0, exclusive stop 0x2220cb4, 8388 bytes, SHA `f625d193de98…`; window SHA matches the census inspection SHA: True; window bytes byte-identical to the prior .bin: True; .bin SHA matches inspection SHA: True.
- Linear disassembly: 2097 instructions; census reachable set: 1798; reachable_not_disassembled: []; linear_not_reachable: 299 instructions.
- Strict taken: 180 {'tbnz': 13, 'b.cond': 17, 'cbnz': 41, 'cbz': 47, 'b': 42, 'tbz': 20} (census taken: 180; sites match census: True). RET is counted separately, never as taken: ['0x221ff74'] (1; census RET sites: ['0x221ff74']).
- Calls crosscheck: census 343 vs fresh linear 351; mismatch: []; fresh extra calls: 8 (0x221fe90 -> 0x3f939e0, 0x221fe98 -> 0x3f939f0, 0x221fec0 -> 0x29bc288, 0x221fecc -> 0x1b88978, 0x222044c -> 0x3f939e0, 0x2220454 -> 0x3f939f0, 0x22209f8 -> 0x29c0b1c, 0x2220bf0 -> 0x3f939f0).
- Census verbatim: status `bounded_flow_only`; edges by kind {'fallthrough': 1754, 'taken': 180, 'BR': 1, 'RET': 1}; unknown_control []; exception_edges_recovered False; complete_body_proven False.
- Census assumptions (verbatim):
  - All calls may return for this local graph; nonreturning/throwing callees are not classified.
  - A next-metadata-start/capped range is an inspection bound, not body extent proof.
  - State dispatch/yield/field semantics have not been recovered by this graph extraction.
- Async completion pattern (shape observation only): 0x221fedc (mov w8, #-2; then mov x0, x19), 0x2220a38 (mov w8, #-2; then mov x0, x19) — each site decodes `mov w8, #-2`; no state/yield semantics are claimed.
- BL target 0x1914dc0: site(s) ['0x2220bfc'] (1 call); last call of the window: True. Bytes at file offset 0x1910dc0 in the in-repo .so do not decode as ARM64 (prior D2).

## Dispatch (async) — re-measured

- Kind: jump table. State load: `ldr w11, [x19]` at 0x221ef30.
- Sequence:
  - 0x221ef30 ldr w11, [x19]
  - 0x221ef34 cmp w11, #0xc
  - 0x221ef38 b.hi #0x221f1c8
  - 0x221ef3c adrp x8, #0xb56000
  - 0x221ef40 add x8, x8, #0x67c
  - 0x221ef44 adr x9, #0x221ef54
  - 0x221ef48 ldrb w10, [x8, x11]
  - 0x221ef4c add x9, x9, x10, lsl #2
  - 0x221ef50 br x9
- cmp max state: 12 (13 states); table vaddr 0xb5667c, file_offset 0xb5667c (.rodata, delta 0x0), 1-byte entries (ldrb), base 0x221ef54, table SHA-256 `15884a5ddac0…`.
- Resume entries (state == 0 → RESUME at the state-0 target; every entry loads an awaiter field whose offset matches the .cs):
  - state 0: entry 0x0 → 0x221ef54 — `ldr x8, [x19, #0x60]`; instruction start: True; in census reachable: False; resume stub: 5 insns (ldr x8, [x19, #0x60]; mov w9, #-1; str x8, [sp, #0x88]; str xzr, [x19, #0x60]; str w9, [x19]).
  - state 1: entry 0x8b → 0x221f180 — `ldr x8, [x19, #0x68]`; instruction start: True; in census reachable: False; resume stub: 5 insns (ldr x8, [x19, #0x68]; mov w9, #-1; str x8, [sp, #0x80]; str xzr, [x19, #0x68]; str w9, [x19]).
  - state 2: entry 0x55 → 0x221f0a8 — `ldr x8, [x19, #0x70]`; instruction start: True; in census reachable: False; resume stub: 7 insns (ldr x8, [x19, #0x70]; mov w9, #-1; str x8, [sp, #0x78]; mov w8, #-1; str xzr, [x19, #0x70]; str x8, [sp, #0x10]; str w9, [x19]).
  - state 3: entry 0x7b → 0x221f140 — `ldr x8, [x19, #0x60]`; instruction start: True; in census reachable: False; resume stub: 8 insns (ldr x8, [x19, #0x60]; mov w9, #-1; str x8, [sp, #0x88]; mov w8, #-1; str xzr, [x19, #0x60]; str x8, [sp, #0x10]; str w9, [x19]; b #0x221f3a0).
  - state 4: entry 0x3d → 0x221f048 — `ldr x8, [x19, #0x70]`; instruction start: True; in census reachable: False; resume stub: 8 insns (ldr x8, [x19, #0x70]; mov w9, #-1; str x8, [sp, #0x78]; mov w8, #-1; str xzr, [x19, #0x70]; str x8, [sp, #0x10]; str w9, [x19]; b #0x221f400).
  - state 5: entry 0x95 → 0x221f1a8 — `ldr x8, [x19, #0x60]`; instruction start: True; in census reachable: False; resume stub: 8 insns (ldr x8, [x19, #0x60]; mov w9, #-1; str x8, [sp, #0x88]; mov w8, #-1; str xzr, [x19, #0x60]; str x8, [sp, #0x10]; str w9, [x19]; b #0x221f448).
  - state 6: entry 0xd0 → 0x221f294 — `ldr x8, [x19, #0x60]`; instruction start: True; in census reachable: False; resume stub: 8 insns (ldr x8, [x19, #0x60]; mov w9, #-1; str x8, [sp, #0x88]; mov w8, #-1; str xzr, [x19, #0x60]; str x8, [sp, #0x10]; str w9, [x19]; b #0x22200a0).
  - state 7: entry 0x83 → 0x221f160 — `ldr x8, [x19, #0x68]`; instruction start: True; in census reachable: False; resume stub: 8 insns (ldr x8, [x19, #0x68]; mov w9, #-1; str x8, [sp, #0x80]; mov w8, #-1; str xzr, [x19, #0x68]; str x8, [sp, #0x10]; str w9, [x19]; b #0x2220158).
  - state 8: entry 0xe1 → 0x221f2d8 — `ldr x8, [x19, #0x60]`; instruction start: True; in census reachable: False; resume stub: 8 insns (ldr x8, [x19, #0x60]; mov w9, #-1; str x8, [sp, #0x88]; mov w8, #-1; str xzr, [x19, #0x60]; str x8, [sp, #0x10]; str w9, [x19]; b #0x22205d0).
  - state 9: entry 0x4d → 0x221f088 — `ldr x8, [x19, #0x70]`; instruction start: True; in census reachable: False; resume stub: 8 insns (ldr x8, [x19, #0x70]; mov w9, #-1; str x8, [sp, #0x78]; mov w8, #-1; str xzr, [x19, #0x70]; str x8, [sp, #0x10]; str w9, [x19]; b #0x2220630).
  - state 10: entry 0xd8 → 0x221f2b4 — `ldr x8, [x19, #0x70]`; instruction start: True; in census reachable: False; resume stub: 9 insns (ldr x8, [x19, #0x70]; mov w9, #-1; add x20, sp, #0x78; str x8, [sp, #0x78]; mov w8, #-1; str xzr, [x19, #0x70]; str x8, [sp, #0x10]; str w9, [x19]; b #0x22206cc).
  - state 11: entry 0x35 → 0x221f028 — `ldr x8, [x19, #0x60]`; instruction start: True; in census reachable: False; resume stub: 8 insns (ldr x8, [x19, #0x60]; mov w9, #-1; str x8, [sp, #0x88]; mov w8, #-1; str xzr, [x19, #0x60]; str x8, [sp, #0x10]; str w9, [x19]; b #0x22207c8).
  - state 12: entry 0x45 → 0x221f068 — `ldr x8, [x19, #0x70]`; instruction start: True; in census reachable: False; resume stub: 8 insns (ldr x8, [x19, #0x70]; mov w9, #-1; str x8, [sp, #0x78]; mov w8, #-1; str xzr, [x19, #0x70]; str x8, [sp, #0x10]; str w9, [x19]; b #0x2220828).
- Census gap: 0/13 resume targets are in the census reachable set; 98 resume-stub instructions lie outside it (the census graph did not follow the BR edge).

## calls[] (regenerated from the fresh linear disassembly)

- Total: 351 calls (census: 343), 67 distinct targets; resolved: 69 calls / 28 distinct (census metadata_targets, verbatim); unresolved: 282 calls / 39 distinct (file_offset derived by this child's own measured delta 0x4000).
- By classification (distinct targets / calls): il2cpp_helper_thunk_cluster 11/203; plt_stub 4/9; real_method_prologue_unresolved 49/134; ret_first_stub 2/4; undecodable_in_inrepo_so 1/1.
- Classification rule (mechanical, validated 187/187 against the batch-23 prior calls[] before use): no-decode → undecodable_in_inrepo_so; inside .plt (section headers of the fresh .so) → plt_stub; first insn `ret` → ret_first_stub; bare `b` / no-op-mov+`b` / str-push+bl plumbing → il2cpp_helper_thunk_cluster; otherwise real_method_prologue_unresolved. No address-range literal is used except .plt from the ELF headers.
- Game-code callees (central check (a), verified site-by-site against the regenerated calls[]):
  - PazuCore.WindowManager.HideClickBlocker: target 0x1cb12f8, count 5, sites ['0x221f268', '0x221fabc', '0x2220074', '0x2220278', '0x2220298'] — match with prior: True.
- ret_first_stub targets (first instruction at the target is `ret`; a real prologue at target+4 belongs to the following method): 0x29bc288 (x2, unresolved), 0x29c0b1c (x2, unresolved).
- Unresolved tail: 282 calls / 39 distinct targets have no metadata_targets in the census; the local metadata table resolves none of them either (see below). No claim is made about what they are.

## Local metadata crosscheck

- metadata_methods.jsonl (local only, 404 on main): 120743 lines, 110407 with vaddr, 10336 null-vaddr; delta counts {'0x4000': 110407} (all 0x4000); SHA `7d6a73ceae5f…` (== queue input_ref). global-metadata.dat local SHA `1ea14cf5829d…` (== queue input_ref).
- Census-resolved targets agreeing with the local table: 28; disagreements: []. Local-table resolved: 69 calls / 28 distinct — exactly the census-resolved set, nothing further.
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
- Prior census: census reachable 1798 instructions; 343 call sites, 69 metadata_targets.
- Verdict reason, verbatim from `prior-batch-23/result.json`: "Exclusion reviewed against bytes + owner .cs + coroutines inventory, but the hidden-dependency proof does not close: the full callee set cannot be enumerated (39 of 67 distinct BL targets, 274 of 343 calls, have no metadata_targets in the census and metadata_methods.jsonl is 404 on main), and resolved callees already reach game code (PazuCore.WindowManager.HideClickBlocker (x5)). The child stays pending, documented; no lifecycle contract was fabricated."
- Review verdict reason, verbatim from `review_batch-23.json`: "Partial mantido: 39 alvos distintos sem metadata; residual após faixas+pins = 9 (0x23f7c4c, 0x23fecec, 0x29bc288, 0x29bc28c, 0x2c5c414, 0x2c5c978, 0x2c5cc94, 0x2ca6b54, 0x30dfd3c). HideClickBlocker nomeado é QA→game, não é o fundamento."
- Review residuals (uncharacterized targets remaining after all same-address pins, verbatim from the review reason): 0x23f7c4c, 0x23fecec, 0x29bc288, 0x29bc28c, 0x2c5c414, 0x2c5c978, 0x2c5cc94, 0x2ca6b54, 0x30dfd3c.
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
  - Evidência (verbatim do prévio): 39 of 67 distinct BL targets (274 of 343 calls) have no metadata_targets in the census.
  - O que resolveria: metadata_methods.jsonl + global-metadata.dat (both 404 on main) mapping native targets to MethodDefs, or a fresh per-target resolution against the in-repo libil2cpp.so once a method index exists.
  - Lote-28 update: census numbers were 39 distinct / 274 calls unresolved; the fresh linear disassembly measures 39 distinct / 282 calls unresolved (total 351 vs census 343) — the 8 extra calls target already-known targets (PLT stubs x5, ret-first stubs x2, thunk x1).
- **U2** — BL target 0x1914dc0 (1 reachable call, the last call of the MoveNext window)
  - Evidência (verbatim do prévio): Bytes at file offset 0x1910dc0 in in-repo libil2cpp.so (SHA b63661fa…) do not decode as ARM64 code; the ELF entry point region of that file holds non-code bytes. The target cannot be identified or disassembled from the in-repo .so.
  - O que resolveria: The .so build the census was produced from, or a method index naming 0x1914dc0.
  - Lote-28 update: the 0x1914dc0 call site is re-measured at 0x2220bfc; last call of the window: True.
- **U3** — Exact QA call chain / direct caller of the start function
  - Evidência (verbatim do prévio): All method bodies are empty in Cpp2IL, so no caller of the start function is visible in the owner file; the async wrapper address is unknown without metadata.
  - O que resolveria: Caller-side disassembly (the MoveNext windows of the sibling QA machines that await this one) once wrapper addresses are known, or a whole-program call graph from metadata.
- **U4** — Lifecycle semantics: states, yields, completion/error/cancel, Dispose/Current/Reset behavior
  - Evidência (verbatim do prévio): Census assumption: 'State dispatch/yield/field semantics have not been recovered by this graph extraction.' Only the entry prologue, the call inventory, the taken/RET counts and the completion-epilogue shape were measured.
  - O que resolveria: A semantic read of the MoveNext body against resolved callee names (U1) plus the sibling windows (ctor, Dispose, Current, Reset).
  - Lote-28 update: the jump-table census gap is now measured — 0/13 resume targets are in the census reachable set; 98 resume-stub instructions lie outside it (see Dispatch). Per-state behavior after each resume entry remains unanalysed.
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

- **D-review-0x29bc288 — Review residual 0x29bc288 resolved by this run's reclassification**: of the 9 review residuals, 8 remain `real_method_prologue_unresolved` in this run's calls[] and 0x29bc288 is now `ret_first_stub` (see D-calls-class-0x29bc288 above: first instruction at target is `ret`; a real prologue follows at target+4 and belongs to the following method). The residual list itself is carried verbatim from review_batch-23.json in the Prior work section.
- **D-review-8bl — Independent review corroborates this run's refutation of the 8 linear-only BLs**: the review measured the same regions and reached the same conclusion independently (see D-extra-calls above).
  - review_text_verbatim: "Grupo ef/f0/f1/f4/f5 (020013ef, 020013f0, 020013f1, 020013f4, 020013f5): a nota 'linear-only decodes are embedded data words (jump-table / constant regions), NOT instructions' está ERRADA como afirmação geral. Medi: as regiões linear-only contêm instruções reais — blocos de restore de awaiter pós-BR (ex.: 020013ef 0x221d410 ldr x8,[x19,#0x68]; mov w9,#-1) e, em 020013f0/020013f5, blocos de cleanup de exceção com BLs reais (8 e 9 BLs: PLT __cxa, 0x29bc288/0x29c0b1c Dispose-shaped, 0x1b88978). Os trabalhadores de 02001402/02001403/02001404/020013fe descreveram as mesmas regiões corretamente (case blocks / dispatch resolvido), o que corrobora o erro. Não muda os vereditos (os alvos extras são todos formas non-game), mas a nota deve ser corrigida."
  - review_text_verbatim (inventory): "Blocos linear-only com BLs fora do censo (cleanup de exceção pós-RET / case bodies não alcançáveis): 020013f0 +8 BLs, 020013f5 +9, 02001401 +6, 02001402 +3, 02001403 +9. Nenhum trabalhador os inventariou (calls[] == censo). Medi cada alvo extra por sonda: todos PLT __cxa, Dispose-shaped (0x29bc288/0x29c0b1c/0x29bb8d0), runtime 0x1b88978 ou data 0x1914dc0 — nenhum é game code. Divergência de completude do inventário, não de veredito; o censo é bounded_flow_only com complete_body_proven=false em todos, e os trabalhadores de 02001402/02001403 ao menos enumeraram as runs linear-only."
  - recorded_as: Carried verbatim from review_batch-23.json; the prior note 'linear-only decodes are embedded data words' does not hold on the bytes, and the 8 extra BLs are real instructions (PLT __cxa, 0x29bc288/0x29c0b1c Dispose-shaped, 0x1b88978). No verdict change (partial).

- **D-cs-fields — Owner .cs field types: prior omits generic arity markers**: The .cs is SHA-identical to the prior owner.cs; the only difference is rendering: the prior field-type strings omit generic arity markers (List`1 -> List, ValueTuple`2 -> ValueTuple, Dictionary`2 -> Dictionary), while the measured strings keep them verbatim from the file. No content difference; diffablecs.fields in this run carries the verbatim file text.
- **D-calls-total — Total call count differs from prior census counts**: prior census total 343 vs measured linear total 351 (distinct targets 67 in both; 8 extra linear-only BL sites, all real instructions in code blocks absent from the census reachable set)
- **D-calls-class-0x29bc288 — Call-target classification differs from prior**: target 0x29bc288: prior real_method_prologue_unresolved vs measured ret_first_stub (first instruction at target is `ret`; a real prologue follows at target+4 and belongs to the following method)
- **D-calls-class-0x29c0b1c — Call-target classification differs from prior**: target 0x29c0b1c: prior real_method_prologue_unresolved vs measured ret_first_stub (first instruction at target is `ret`; a real prologue follows at target+4 and belongs to the following method)
- **D-jt-gap — Jump-table census gap NOT recorded by the prior**: The census graph did not follow the BR edge, so 0/13 jump-table targets are in the census reachable set; 98 resume-stub instructions (awaiter load + state reset) lie outside the reachable set. The table was resolved in this run from the fresh .so; the gap is documented, not an unresolvable unknown. Linear and census call sets still agree except where noted (see D-calls-total).
- **D-extra-calls — Linear-only BL sites are real code, not data-region decodes (prior claim refuted)**: 8 linear-only BL sites (0x221fe90, 0x221fe98, 0x221fec0, 0x221fecc, 0x222044c, 0x2220454, 0x22209f8, 0x2220bf0) sit in coherent code blocks (PLT calls, awaiter handling, completion epilogue surroundings, loop back-edges) absent from the census reachable set; the prior note calling them 'BL-like decodes in data regions' does not hold on the bytes. calls[] is rebuilt from the linear disassembly in this run.

## Regras aplicadas

- Scheduler as blocker: the scheduler unknown (U3) stays in `blocking_unknowns[]`; no prior id was removed without a per-id justification in "Excluded from blocking_unknowns[]" above.
- Every address cited in this package comes from the fresh disassembly, from the census verbatim, or from a verbatim prior quote (marked as such); no hex was hand-typed into the prose.
- `file_offset` is present for MoveNext and for every entry of `calls[]`, re-derived from this child's own census metadata_targets (delta 0x4000); never copied from a global delta.
- Strict taken vs RET: RET is named separately and never counted as taken (taken 180, RET 1).
- U-ids are semantically unique within this child (one unknown text per id, copied verbatim from the prior).
- Metadata table header labels: par 10 = parameters, par 11 = fields, stride 12 (recorded as the standing rule; no table-header label was rewritten in this package).
- Non-token block: 6.390 entries (the "6.389" in the source doc was an off-by-one; corrected). This count does not affect the numbers of this child.
- Zero-target census rule: not triggered here — this child's census carries 69 metadata_targets, so the delta was re-derived, not judged.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7)**. The child stays pending in the queue.
- Proposed verdict (worker, to be adjudicated by independent review): **accept-partial** — the prior contract is partial, the hidden-dependency proof is NOT PROVEN, and no lifecycle is certified. No child becomes done in this lote.
