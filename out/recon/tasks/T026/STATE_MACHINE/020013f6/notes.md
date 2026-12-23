# Notes — T026/STATE_MACHINE/020013f6

- Machine: `<StartTestsAsync>d__12` — Reconcile lifecycle PWC.QA.RTA.RTAManager::<StartTestsAsync>d__12
- Owner: `PWC.QA.RTA.RTAManager` (type_definition_index 5108, type_token 0x020013f6)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD eee8f52f (merge of PR #299), index rev 2425, fragment T026 rev 2289–2425 (SHA `54c24661…`, counts 353/0/97/0/0/450). Drift note: base verified by the coordinator 2026-12-23 ~10:55 by fresh download; the live files given to this worker re-verify locally (live_T026.json SHA-256 54c24661…); PR #301 (lote 28) is OPEN and unmerged — no drift noticed.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAManager.cs` — 3509 bytes, blob `81f074000ce272eee81dc8f025d1cf2704fce2c0`, SHA-256 `5f2db9b8b47c12ca30f8e37e68fd1cf13668c7947e0c6383d4953d76fb119fcc` (verified against main via the contents API + fresh download in lote 28; byte-identical to the prior owner.cs).
- Machine struct: lines 44-61. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0` (line 46)
  - `public AsyncTaskMethodBuilder <>t__builder; //Field offset: 0x8` (line 47)
  - `public bool testStore; //Field offset: 0x20` (line 48)
  - `public bool testLevels; //Field offset: 0x21` (line 49)
  - `public List<ValueTuple`2<Int32, Item>> items; //Field offset: 0x28` (line 51)
  - `public Dictionary<LevelWorldType, List`1<LevelType>> levelsToTest; //Field offset: 0x30` (line 52)
  - `public bool runWithSwitchers; //Field offset: 0x38` (line 53)
  - `private TaskAwaiter <>u__1; //Field offset: 0x40` (line 54)
- Iterator link: `[AsyncStateMachine(typeof(<StartTestsAsync>d__12))]` at line 92; declaring method (line 93): `public static Task StartTestsAsync(bool testStore, bool testLevels, List<ValueTuple`2<Int32, Item>> items = null, Dictionary<LevelWorldType, List`1<LevelType>> levelsToTest = null, bool runWithSwitchers = true) { }`.
- MoveNext: line 56 — `private override void MoveNext() { }` (empty stub in DiffableCs output). SetStateMachine: line 59, `[DebuggerHidden]` (line 58).
- StartCoroutine mentions in file: 0.

## Disassembly re-measurement (lote 29, fresh .so)

- libil2cpp.so fresco: 74.680.624 B, SHA `b63661fa…` (== input_ref da fila; `il2cpp_in/libil2cpp.so` on main). ELF code delta (sections .text/.il2cpp/.plt): 0x4000; .rodata delta 0x0 (PT_LOAD 1).
- MoveNext: vaddr 0x2223c68, file_offset 0x221fc68 (delta 0x4000, re-derived from this child's own census metadata_targets (11 pinned, all delta 0x4000)).
- Window: start 0x2223c68, exclusive stop 0x2223ef4, 652 bytes, SHA `31f63ee4076a…`; window SHA matches the census inspection SHA: True; window bytes byte-identical to the prior .bin: True; .bin SHA matches inspection SHA: True.
- Linear disassembly: 163 instructions; census reachable set: 153; CFG-reachable set recomputed from the fresh disassembly: 153 (identical to the census set: census-not-CFG [], CFG-not-census []); linear-not-CFG: 10 instructions (b-table entries 1..N and, for 020013f5, post-RET/unreached blocks — see below).
- Strict taken (gate, CFG set): 18 {'tbnz': 4, 'cbz': 2, 'tbz': 3, 'cbnz': 4, 'b.cond': 2, 'b': 3} (census taken: 18; sites match census: True; census-scope recount: 18, match: True). RET is counted separately, never as taken: ['0x2223e1c'] (1; census RET sites: ['0x2223e1c']).
- Calls crosscheck: census 31 vs fresh CFG 31 vs fresh linear 31; mismatch: []; fresh extra calls: 0. Linear-only BL sites (not CFG-reachable, not in calls[]): 0.
- Census verbatim: status `bounded_flow_only`; edges by kind {'fallthrough': 149, 'taken': 18, 'RET': 1}; unknown_control []; exception_edges_recovered False; complete_body_proven False.
- Census assumptions (verbatim):
  - All calls may return for this local graph; nonreturning/throwing callees are not classified.
  - A next-metadata-start/capped range is an inspection bound, not body extent proof.
  - State dispatch/yield/field semantics have not been recovered by this graph extraction.
- Async completion pattern (shape observation only): 0x2223dec (`mov w8, #-2`; then `str w8, [x19], #8`) , 0x2223e8c (`mov w8, #-2`; then `str w8, [x19], #8`)  — each site decodes `mov w8, #-2`; no state/yield semantics are claimed.
- BL target 0x1914dc0: site(s) ['0x2223ef0'] (1 call); last call of the window: True. Bytes at file offset 0x1910dc0 in the in-repo .so do not decode as ARM64 (prior D2).

## Dispatch (async) — re-measured

- Kind: direct branches (no jump table, no `br` in the window). State load: `ldr w8, [x19]` at 0x2223cac (this-base x19, moved from x0 at 0x2223c7c).
- Following instructions:
  - 0x2223cb0 ldr x21, [x21, #0xce0]
  - 0x2223cb4 cbz w8, #0x2223dcc
  - 0x2223cb8 bl #0x2220cb4
  - 0x2223cbc tbz w0, #0, #0x2223dec
  - 0x2223cc0 adrp x20, #0x44fd000
  - 0x2223cc4 ldrb w8, [x20, #0x6af]
  - 0x2223cc8 tbnz w8, #0, #0x2223ce0
  - 0x2223ccc adrp x0, #0x41d4000
  - 0x2223cd0 ldr x0, [x0, #0x7a0]
  - 0x2223cd4 bl #0x1b886e8
  - 0x2223cd8 mov w8, #1
  - 0x2223cdc strb w8, [x20, #0x6af]
- Direction re-measured: `cbz w8, #0x2223dcc` — state==0 → RESUME at 0x2223dcc (verified: first insn `ldr x8, [x19, #0x40]`, loads the awaiter at [x19, #0x40] — offset matches the .cs <>u__1 field).
- Awaiter offsets in the .cs: ['0x40']. All resume targets are in the CFG-reachable set.

## calls[] (regenerated from the fresh CFG-reachable disassembly)

- Total: 31 calls (census: 31, linear: 31), 23 distinct targets; resolved: 11 calls / 10 distinct (census metadata_targets, verbatim); unresolved: 20 calls / 13 distinct (file_offset derived by this child's own measured delta 0x4000).
- By classification (distinct targets / calls): il2cpp_helper_thunk_cluster 6/12; plt_stub 4/5; real_method_prologue_unresolved 12/13; undecodable_in_inrepo_so 1/1.
- Classification rule (mechanical, validated 187/187 against the batch-23 prior calls[] before use): no-decode → undecodable_in_inrepo_so; inside .plt (section headers of the fresh .so) → plt_stub; first insn `ret` → ret_first_stub; bare `b` / no-op-mov+`b` / str-push+bl plumbing → il2cpp_helper_thunk_cluster; otherwise real_method_prologue_unresolved. No address-range literal is used except .plt from the ELF headers.
- Game-code callees (central check (a), verified site-by-site against the regenerated calls[]):
  - None: every resolved callee is QA-internal (PWC.QA.RTA.*), mscorlib/System or UnityEngine — verified against the prior named-call list (10 named callees, all matched).
- Unresolved tail: 20 calls / 13 distinct targets have no metadata_targets in the census; the local metadata table resolves none of them either (see below). No claim is made about what they are.

## Fallthrough b-tables (measured)

- Run of 11 consecutive `b` instructions at 0x2223e24-0x2223e50, all targeting 0x2223e50; 1/11 entries are in the CFG-reachable set: entry 0 (0x2223e24), reached by fallthrough from 0x2223e20 (`bl #0x1b88980`). The remaining 10 entries decode as `b` but are reached by no CFG edge. The table is entered by fallthrough, not by an indirect branch; how an index selects an entry is not recovered.

## Local metadata crosscheck

- metadata_methods.jsonl (local only, 404 on main): 120743 lines, 110407 with vaddr, 10336 null-vaddr; delta counts {'0x4000': 110407} (all 0x4000); SHA `7d6a73ceae5f…` (== queue input_ref). global-metadata.dat local SHA `1ea14cf5829d…` (== queue input_ref).
- Census-resolved targets agreeing with the local table: 10; disagreements: []. Local-table resolved: 11 calls / 10 distinct — exactly the census-resolved set, nothing further.
- Consequence: U1 stands unchanged. Repo-side resolution still needs the file in the repo (404 on main); the local crosscheck is local-only evidence, SHA-pinned, and does not close any unknown by itself.

## Limits

- MoveNext body is an empty stub in the DiffableCs output; no state, transition, yield or error path is established from that file.
- No lifecycle/temporal contract is claimed in this package for this child.
- The hidden-dependency proof is NOT PROVEN: the callee inventory is incomplete (see U1) and no resolved callee is game code; 13 distinct targets (20 of 31 calls) are unresolved and cannot be excluded from being game code.
- Prior contract is PARTIAL; it does not certify the lifecycle and does not propose done.
- No claim is made about what the unresolved BL targets are (thunk cluster, PLT stubs, 0x1914dc0, ret-first stubs, real-method prologues without MethodDefs).

## Prior work (batch-23)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent review: independent-review-batch-23 (batch-20-24/review/review_batch-23.json, 2026-12-12); adjudicated verdict **partial** (worker verdict: partial).
- Prior census: census reachable 153 instructions; 31 call sites, 11 metadata_targets.
- Review reason, verbatim from `batch-20-24/review/review_batch-23.json`: "Partial mantido: 13 alvos distintos sem metadata, 12 caracterizáveis por faixa/pin; residual = 1 (0x24d1340, wrapper de instanciação genérica, endereço nunca pinado). Um único alvo sem caracterização basta para P2 falhar; o registro não o enumera."
- Worker verdict reason, verbatim from `prior-batch-23/result.json`: "The recorded QA/automation exclusion matches what the bytes and the owner .cs show (QA test driver in PWC.QA.RTA; named callees are RTAManager itself, mscorlib and UnityEngine.Debug; transitive named callees of PerformTests_Internal stay in PWC.QA.RTA / framework), but the proof that no required dependency is hidden does NOT close: 20 of 31 call sites (13 distinct targets) have no metadata target and cannot be identified without metadata_methods.jsonl; no caller of StartTestsAsync is visible (Cpp2IL bodies are empty; the plausible QA-panel entry RTAPanelUIHandler.StartTests() is a name only); and the machine's fields carry game data types (Item, LevelWorldType, LevelType). Per the task rule, any central check that does not close makes hidden_dependency_proof NOT PROVEN and the verdict partial; the child stays pending, documented."
- Full prior package carried verbatim in `prior-batch-23`, `prior-batch-23-fresh23/` (files and SHA-256 in `result.json`, section `prior_work.files`). The _fresh23 re-downloads are SHA-identical to the batch-23 census/.bin/.cs.
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work discrepancy (recorded, not corrected)

- The live queue record for this child still shows `attempts=[]` and `review=null`, although the prior package in `batch-20-24/batch-23/020013f6` exists and was independently reviewed (independent-review-batch-23, 2026-12-12). The work of batch-23 was never imported into the queue — the same discrepancy as lotes 27/28. This package copies the prior verbatim and cites it; it does not modify the queue.

## Prior-work check (other batches)

- No executed work on this child in batch-20, batch-21, batch-22 or batch-24: the id appears there only in queue-snapshot files, if at all — no child directory, no result/claim/notes.
- No work in batch-25, batch-26 or batch-27 (children lists do not include this id). No work in batch-28 (children list does not include this id).
- The only prior executed work is batch-23 (+ the _fresh23 re-downloads), cited above.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U2) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity of the 20 unnamed call sites (13 distinct targets: 0x1b886e8, 0x1b88694, 0x1b8885c, 0x1b88980, 0x1b886fc, 0x1b88dac, 0x24d1340, 0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0, 0x1c4d150, 0x1914dc0) — whether any of them reaches managed game code that the reimplementation would need.
  - Evidência (verbatim do prévio): Census calls list (verified against the independent capstone sweep: all 31 BL sites confirmed): 20 sites have metadata_targets []. The same addresses appear with empty metadata_targets in the sibling 020013f5 census (144 of 185 sites unnamed). Call-site patterns (adrp+ldr of a class pointer immediately before BL 0x1b886e8; null-check before BL 0x1b8885c; exception-path BLs 0x3f93xxx near the code-registration address 0x3f9a2d0) are consistent with IL2CPP runtime helpers, but that is a pattern observation, not an identification.
  - O que resolveria: metadata_methods.jsonl (SHA 7d6a73ce…) mapping these vaddrs to methods, or read-only disassembly of the targets in il2cpp_in/libil2cpp.so at file_offset vaddr-0x4000.
  - Lote-29 update: numbers re-measured against the CFG-reachable set and unchanged (resolved 11 calls / 10 distinct; unresolved 20 calls / 13 distinct); the local metadata table resolves nothing further; the CFG set equals the census set exactly.
- **U2** — Who drives this machine: the caller of the public static StartTestsAsync, and what awaits its returned Task.
  - Evidência (verbatim do prévio): No caller of StartTestsAsync is visible in RTAManager.cs or the 6 other RTA .cs files checked (Cpp2IL bodies are empty). RTAPanelUIHandler.StartTests() (line 110) is a plausible QA-panel entry by name only. No StartCoroutine mention exists in any checked file (grep: 0).
  - O que resolveria: A native cross-reference search for callers of the StartTestsAsync wrapper / the MoveNext vaddr, or source-level call-site evidence; then confirmation the caller is QA-only.
  - Lote-29 update: the dispatch is re-measured (state load ldr w8, [x19] at 0x2223cac; cbz state==0 → RESUME, resume target loads the awaiter field — see Dispatch); the direct caller of the start function is still not established — no caller is visible in the owner file.
- **U3** — Whether the game data types carried by the machine's fields (Item, LevelWorldType, LevelType) make the machine a required dependency of the reimplementation, or whether they are only test parameters passed through QA code.
  - Evidência (verbatim do prévio): Owner .cs lines 51-52: items List<ValueTuple`2<Int32, Item>> at offset 0x28, levelsToTest Dictionary<LevelWorldType, List`1<LevelType>> at offset 0x30; the same types appear in the StartTestsAsync and PerformTests_Internal signatures (lines 90, 93). The disassembly loads these fields ([x19, #0x28], [x19, #0x30]) and passes them to PerformTests_Internal at 0x2223d60.
  - O que resolveria: The T024/T025 reconciliation and the parent scope decision on whether QA drivers over game data types are required dependencies; no game-code caller of this machine has been found (U2).
- **U4** — Dependencies T022, T023, T024, T025 — all four are state pending in the queue (rev 2210); none was examined in this run. The final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.
  - Evidência (verbatim do prévio): Queue record (tasks_main.json rev 2210, SHA c1c36dfa…): this child lists T022, T023, T024, T025 as dependencies; attempts [], review null. Parent acceptance lists T024 and T025 as blockers.
  - O que resolveria: Reconciliation/acceptance of T022-T025 under the parent T026 plan, then a re-check of this record against what they establish (especially the method mapping U1 and any scheduler semantics).
- **U5** — Jump-table dispatch and exception-path semantics: how the 11-entry table at 0x2223e24-0x2223e50 is indexed, what the handler at 0x2223e50 does for each state, and the full exception edges (exception_edges_recovered false, complete_body_proven false).
  - Evidência (verbatim do prévio): Census: unknown_control [], exception_edges_recovered false, complete_body_proven false, assumption 'A next-metadata-start/capped range is an inspection bound, not body extent proof.' Capstone sweep: no br/blr in the window; all 12 table entries decode as b #0x2223e50; the window ends at 0x2223ef4 with two trailing BLs (0x2223eec, 0x2223ef0) and no RET after them.
  - O que resolveria: Read-only disassembly of the dispatcher and of the handler region beyond the window in il2cpp_in/libil2cpp.so, plus the exception-handling metadata.
  - Lote-29 update: 11 entries at 0x2223e24-0x2223e50 (prior said 12 — off-by-one, see D-b-table-0x2223e24); how an index selects an entry is still not recovered, and exception-path semantics remain unanalysed.
- **U6** — Entry/factory/ctor — how the state machine struct is created and what initial state it starts in; the async builder setup before MoveNext runs.
  - Evidência (verbatim do prévio): StartTestsAsync() body empty in Cpp2IL (lines 92-93); no factory/ctor/wrapper bytes exist locally; the MoveNext prologue reads the state field at [x19] offset 0x0 and branches on it, but the initial-state value is not measured.
  - O que resolveria: The StartTestsAsync wrapper bytes (factory/builder setup) and the ctor window, once recoverable.
- **U7** — QA boundary/timing — whether this machine ever runs in the shipped game, on what trigger, and what happens on stop/host destruction; whether the RTA panel is reachable in the shipped build or only in a QA build.
  - Evidência (verbatim do prévio): Owner class is a public static class in namespace PWC.QA.RTA (QA/RTA tooling); the machine is an async Task state machine, not a Unity coroutine; no runtime observation exists in this run.
  - O que resolveria: Build/panel reachability evidence for the RTA panel plus runtime observation; out of scope for this static child.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U8: Global async/event/coroutine coverage scope statement, not an unknown of this child: it states that this record covers exactly one machine of the parent inventory (448 other T026 children), which is a scope boundary, not a fact that blocks certifying this child. Precedent: the lote 27 group C removal of the same global-coverage id was verified and SUSTAINED by the independent re-review (batch-27-verdicts.md), and the lote 28 group D removal of the equivalent id (U8) was sustained the same way.

## Divergences vs prior (measured in this run)

- **D-b-table-0x2223e24 — Fallthrough b-table measured (entry-0 reachability re-measured against the CFG set)**: Prior jump_table record: address_range 0x2223e24-0x2223e4c, 12 entries, all decoding as `b` to 0x2223e50; census treatment: '0x2223e28-0x2223e4c excluded from reachable addresses; 0x2223e24 counted reachable'. The prior count (12) differs from the word-aligned addresses in its own named range (11 words) — an off-by-one in the prior count, recorded here, not corrected in the prior. Measured 11 consecutive `b` instructions at 0x2223e24-0x2223e50, all targeting 0x2223e50 — one fewer entry than the prior count. 1/11 entries are in the CFG-reachable set: entry 0 (0x2223e24), reached by fallthrough from 0x2223e20 (`bl #0x1b88980`). The remaining 10 entries decode as `b` but are reached by no CFG edge. The table is entered by fallthrough, not by an indirect branch; how an index selects an entry is not recovered.
- **D-completion-sites — Async completion sites measured (prior listed 0)**: Prior reachable_sites [] vs measured ['0x2223dec', '0x2223e8c'] (each decodes `mov w8, #-2` with a `str w8, [xBase...]` store of the state field within 6 instructions); shape observation only, no state/yield semantics claimed.

## Regras aplicadas

- Scheduler as blocker: the scheduler unknown (U2) stays in `blocking_unknowns[]`; no prior id was removed without a per-id justification in "Excluded from blocking_unknowns[]" above.
- Every address cited in this package comes from the fresh disassembly, from the census verbatim, or from a verbatim prior quote (marked as such); no hex was hand-typed into the prose.
- `file_offset` is present for MoveNext and for every entry of `calls[]`, re-derived from this child's own census metadata_targets (delta 0x4000); never copied from a global delta.
- Strict taken vs RET: RET is named separately and never counted as taken (taken 18, RET 1).
- Gate measured against the CFG-reachable set recomputed from the fresh disassembly (lote-28 lesson): in these 4 children the CFG set equals the census reachable set exactly, so no verdict is re-based by the change of denominator — the agreement itself is the measured finding.
- U-ids are semantically unique within this child (one unknown text per id, copied verbatim from the prior).
- Metadata table header labels: par 10 = parameters, par 11 = fields, stride 12 (recorded as the standing rule; no table-header label was rewritten in this package).
- Non-token block: 6.390 entries (the "6.389" in the source doc was an off-by-one; corrected). This count does not affect the numbers of this child.
- Zero-target census rule: not triggered here — this child's census carries 11 metadata_targets, so the delta was re-derived, not judged.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7)**. The child stays pending in the queue.
- Proposed verdict (worker, to be adjudicated by independent review): **accept-partial** — the prior contract is partial, the hidden-dependency proof is NOT PROVEN, and no lifecycle is certified. No child becomes done in this lote.
