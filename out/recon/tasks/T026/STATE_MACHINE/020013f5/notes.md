# Notes — T026/STATE_MACHINE/020013f5

- Machine: `<PerformTests_Internal>d__13` — Reconcile lifecycle PWC.QA.RTA.RTAManager::<PerformTests_Internal>d__13
- Owner: `PWC.QA.RTA.RTAManager` (type_definition_index 5107, type_token 0x020013f5)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD eee8f52f (merge of PR #299), index rev 2425, fragment T026 rev 2289–2425 (SHA `54c24661…`, counts 353/0/97/0/0/450). Drift note: base verified by the coordinator 2026-12-23 ~10:55 by fresh download; the live files given to this worker re-verify locally (live_T026.json SHA-256 54c24661…); PR #301 (lote 28) is OPEN and unmerged — no drift noticed.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAManager.cs` — 3509 bytes, blob `81f074000ce272eee81dc8f025d1cf2704fce2c0`, SHA-256 `5f2db9b8b47c12ca30f8e37e68fd1cf13668c7947e0c6383d4953d76fb119fcc` (verified against main via the contents API + fresh download in lote 28; byte-identical to the prior owner.cs).
- Machine struct: lines 21-41. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0` (line 23)
  - `public AsyncTaskMethodBuilder <>t__builder; //Field offset: 0x8` (line 24)
  - `public bool testStore; //Field offset: 0x20` (line 25)
  - `public List<ValueTuple`2<Int32, Item>> items; //Field offset: 0x28` (line 27)
  - `public bool testLevels; //Field offset: 0x30` (line 28)
  - `public Dictionary<LevelWorldType, List`1<LevelType>> levelsToTest; //Field offset: 0x38` (line 29)
  - `public bool runWithSwitchers; //Field offset: 0x40` (line 30)
  - `private RTALogger <currentLogger>5__2; //Field offset: 0x48` (line 31)
  - `private Stopwatch <stopWatch>5__3; //Field offset: 0x50` (line 32)
  - `private List<RTAErrorData> <storeErrorsList>5__4; //Field offset: 0x58` (line 33)
  - `private TaskAwaiter<List`1<RTAErrorData>> <>u__1; //Field offset: 0x60` (line 34)
- Iterator link: `[AsyncStateMachine(typeof(<PerformTests_Internal>d__13))]` at line 89; declaring method (line 90): `private static Task PerformTests_Internal(bool testStore, bool testLevels, List<ValueTuple`2<Int32, Item>> items, Dictionary<LevelWorldType, List`1<LevelType>> levelsToTest, bool runWithSwitchers) { }`.
- MoveNext: line 36 — `private override void MoveNext() { }` (empty stub in DiffableCs output). SetStateMachine: line 39, `[DebuggerHidden]` (line 38).
- StartCoroutine mentions in file: 0.

## Disassembly re-measurement (lote 29, fresh .so)

- libil2cpp.so fresco: 74.680.624 B, SHA `b63661fa…` (== input_ref da fila; `il2cpp_in/libil2cpp.so` on main). ELF code delta (sections .text/.il2cpp/.plt): 0x4000; .rodata delta 0x0 (PT_LOAD 1).
- MoveNext: vaddr 0x22229b8, file_offset 0x221e9b8 (delta 0x4000, re-derived from this child's own census metadata_targets (41 pinned, all delta 0x4000)).
- Window: start 0x22229b8, exclusive stop 0x2223af8, 4416 bytes, SHA `36b0c2712abf…`; window SHA matches the census inspection SHA: True; window bytes byte-identical to the prior .bin: True; .bin SHA matches inspection SHA: True.
- Linear disassembly: 1104 instructions; census reachable set: 973; CFG-reachable set recomputed from the fresh disassembly: 973 (identical to the census set: census-not-CFG [], CFG-not-census []); linear-not-CFG: 131 instructions (b-table entries 1..N and, for 020013f5, post-RET/unreached blocks — see below).
- Strict taken (gate, CFG set): 116 {'tbnz': 4, 'cbz': 31, 'b.cond': 11, 'b': 20, 'cbnz': 34, 'tbz': 16} (census taken: 116; sites match census: True; census-scope recount: 116, match: True). RET is counted separately, never as taken: ['0x222375c'] (1; census RET sites: ['0x222375c']).
- Calls crosscheck: census 185 vs fresh CFG 185 vs fresh linear 194; mismatch: []; fresh extra calls: 0. Linear-only BL sites (not CFG-reachable, not in calls[]): 9 (0x2223354 -> 0x3f939e0, 0x222335c -> 0x3f939f0, 0x2223610 -> 0x3f939e0, 0x2223618 -> 0x3f939f0, 0x222377c -> 0x29c0b1c, 0x222378c -> 0x1b88978, 0x22239d0 -> 0x3f939e0, 0x22239d8 -> 0x3f939f0, 0x2223ae8 -> 0x3f939f0).
- Census verbatim: status `bounded_flow_only`; edges by kind {'fallthrough': 952, 'taken': 116, 'RET': 1}; unknown_control []; exception_edges_recovered False; complete_body_proven False.
- Census assumptions (verbatim):
  - All calls may return for this local graph; nonreturning/throwing callees are not classified.
  - A next-metadata-start/capped range is an inspection bound, not body extent proof.
  - State dispatch/yield/field semantics have not been recovered by this graph extraction.
- Async completion pattern (shape observation only): 0x2223a44 (`mov w8, #-2`; then `str w8, [x28]`)  — each site decodes `mov w8, #-2`; no state/yield semantics are claimed.
- BL target 0x1914dc0: site(s) ['0x2223af4'] (1 call); last call of the window: True. Bytes at file offset 0x1910dc0 in the in-repo .so do not decode as ARM64 (prior D2).

## Dispatch (async) — re-measured

- Kind: direct branches (no jump table, no `br` in the window). State load: `ldr w26, [x28]` at 0x2222bd0 (this-base x28, moved from x0 at 0x22229dc).
- Following instructions:
  - 0x2222bd4 ldr x22, [x22, #0xf18]
  - 0x2222bd8 ldr x27, [x27, #0xae8]
  - 0x2222bdc cbz w26, #0x2222c00
  - 0x2222be0 cmp w26, #1
  - 0x2222be4 b.ne #0x2222c18
  - 0x2222be8 ldr x8, [x28, #0x60]
  - 0x2222bec mov w26, #-1
  - 0x2222bf0 str x8, [sp, #0xa0]
  - 0x2222bf4 str xzr, [x28, #0x60]
  - 0x2222bf8 str w26, [x28]
  - 0x2222bfc b #0x2222e28
  - 0x2222c00 ldr x8, [x28, #0x60]
- Direction re-measured: `cbz w26, #0x2222c00` — state==0 → RESUME at 0x2222c00 (verified: first insn `ldr x8, [x28, #0x60]`, loads the awaiter at [x28, #0x60] — offset matches the .cs <>u__1 field).
- state==1 falls through to 0x2222be8 (verified: first insn `ldr x8, [x28, #0x60]`, loads the awaiter at [x28, #0x60] — offset matches the .cs <>u__1 field).
- Any other state branches to 0x2222c18 (first insn `adrp x8, #0x41d4000` — the invalid-state/error path, not a resume).
- Awaiter offsets in the .cs: ['0x60']. All resume targets are in the CFG-reachable set.

## calls[] (regenerated from the fresh CFG-reachable disassembly)

- Total: 185 calls (census: 185, linear: 194), 48 distinct targets; resolved: 41 calls / 24 distinct (census metadata_targets, verbatim); unresolved: 144 calls / 24 distinct (file_offset derived by this child's own measured delta 0x4000).
- By classification (distinct targets / calls): il2cpp_helper_thunk_cluster 9/108; plt_stub 4/6; real_method_prologue_unresolved 33/63; ret_first_stub 1/7; undecodable_in_inrepo_so 1/1.
- Classification rule (mechanical, validated 187/187 against the batch-23 prior calls[] before use): no-decode → undecodable_in_inrepo_so; inside .plt (section headers of the fresh .so) → plt_stub; first insn `ret` → ret_first_stub; bare `b` / no-op-mov+`b` / str-push+bl plumbing → il2cpp_helper_thunk_cluster; otherwise real_method_prologue_unresolved. No address-range literal is used except .plt from the ELF headers.
- Game-code callees (central check (a), verified site-by-site against the regenerated calls[]):
  - None: every resolved callee is QA-internal (PWC.QA.RTA.*), mscorlib/System or UnityEngine — verified against the prior named-call list (22 named callees, all matched).
- ret_first_stub targets (first instruction at the target is `ret`; a real prologue at target+4 belongs to the following method): 0x29c0b1c (x7, unresolved).
- Unresolved tail: 144 calls / 24 distinct targets have no metadata_targets in the census; the local metadata table resolves none of them either (see below). No claim is made about what they are.

## Fallthrough b-tables (measured)

- Run of 15 consecutive `b` instructions at 0x2223838-0x2223874, all targeting 0x2223908; 0/15 entries are in the CFG-reachable set — no CFG edge reaches any entry of this run (entry 0 has no reachable incoming edge; the run sits in dead code). No CFG edge enters this run at all; how an index selects an entry is not recovered.
- Run of 19 consecutive `b` instructions at 0x2223894-0x22238e0, all targeting 0x2223908; 0/19 entries are in the CFG-reachable set — no CFG edge reaches any entry of this run (entry 0 has no reachable incoming edge; the run sits in dead code). No CFG edge enters this run at all; how an index selects an entry is not recovered.
- Run of 5 consecutive `b` instructions at 0x22238f4-0x2223908, all targeting 0x2223908; 0/5 entries are in the CFG-reachable set — no CFG edge reaches any entry of this run (entry 0 has no reachable incoming edge; the run sits in dead code). No CFG edge enters this run at all; how an index selects an entry is not recovered.
- Run of 6 consecutive `b` instructions at 0x222391c-0x2223934, all targeting 0x222395c; 0/6 entries are in the CFG-reachable set — no CFG edge reaches any entry of this run (entry 0 has no reachable incoming edge; the run sits in dead code). No CFG edge enters this run at all; how an index selects an entry is not recovered.
- Run of 6 consecutive `b` instructions at 0x2223934-0x222394c, all targeting 0x22239c0; 0/6 entries are in the CFG-reachable set — no CFG edge reaches any entry of this run (entry 0 has no reachable incoming edge; the run sits in dead code). No CFG edge enters this run at all; how an index selects an entry is not recovered.

## Local metadata crosscheck

- metadata_methods.jsonl (local only, 404 on main): 120743 lines, 110407 with vaddr, 10336 null-vaddr; delta counts {'0x4000': 110407} (all 0x4000); SHA `7d6a73ceae5f…` (== queue input_ref). global-metadata.dat local SHA `1ea14cf5829d…` (== queue input_ref).
- Census-resolved targets agreeing with the local table: 24; disagreements: []. Local-table resolved: 41 calls / 24 distinct — exactly the census-resolved set, nothing further.
- Consequence: U1 stands unchanged. Repo-side resolution still needs the file in the repo (404 on main); the local crosscheck is local-only evidence, SHA-pinned, and does not close any unknown by itself.

## Limits

- MoveNext body is an empty stub in the DiffableCs output; no state, transition, yield or error path is established from that file.
- No lifecycle/temporal contract is claimed in this package for this child.
- The hidden-dependency proof is NOT PROVEN: the callee inventory is incomplete (see U1) and no resolved callee is game code; 24 distinct targets (144 of 185 calls) are unresolved and cannot be excluded from being game code.
- Prior contract is PARTIAL; it does not certify the lifecycle and does not propose done.
- No claim is made about what the unresolved BL targets are (thunk cluster, PLT stubs, 0x1914dc0, ret-first stubs, real-method prologues without MethodDefs).

## Prior work (batch-23)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent review: independent-review-batch-23 (batch-20-24/review/review_batch-23.json, 2026-12-12); adjudicated verdict **partial** (worker verdict: partial).
- Prior census: census reachable 973 instructions; 185 call sites, 41 metadata_targets.
- Review reason, verbatim from `batch-20-24/review/review_batch-23.json`: "Partial mantido: 24 alvos distintos sem metadata; residual após faixas+pins = 2 (0x24d03c0, 0x28b18e0 — este último é um acessor mínimo de 4 instruções, mas sem pin em nenhum registro)."
- Worker verdict reason, verbatim from `prior-batch-23/result.json`: "Exclusion reviewed against bytes + owner .cs + coroutines inventory, but the hidden-dependency proof does not close: the full callee set cannot be enumerated (24 of 48 distinct BL targets, 144 of 185 calls, have no metadata_targets in the census and metadata_methods.jsonl is 404 on main), and resolved callees already reach game code (no game-code callee resolved, but 24 distinct targets unresolved). The child stays pending, documented; no lifecycle contract was fabricated."
- Full prior package carried verbatim in `prior-batch-23`, `prior-batch-23-fresh23/` (files and SHA-256 in `result.json`, section `prior_work.files`). The _fresh23 re-downloads are SHA-identical to the batch-23 census/.bin/.cs.
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work discrepancy (recorded, not corrected)

- The live queue record for this child still shows `attempts=[]` and `review=null`, although the prior package in `batch-20-24/batch-23/020013f5` exists and was independently reviewed (independent-review-batch-23, 2026-12-12). The work of batch-23 was never imported into the queue — the same discrepancy as lotes 27/28. This package copies the prior verbatim and cites it; it does not modify the queue.

## Prior-work check (other batches)

- No executed work on this child in batch-20, batch-21, batch-22 or batch-24: the id appears there only in queue-snapshot files, if at all — no child directory, no result/claim/notes.
- No work in batch-25, batch-26 or batch-27 (children lists do not include this id). No work in batch-28 (children list does not include this id).
- The only prior executed work is batch-23 (+ the _fresh23 re-downloads), cited above.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U3) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Unresolved callee identities
  - Evidência (verbatim do prévio): 24 of 48 distinct BL targets (144 of 185 calls) have no metadata_targets in the census.
  - O que resolveria: metadata_methods.jsonl + global-metadata.dat (both 404 on main) mapping native targets to MethodDefs, or a fresh per-target resolution against the in-repo libil2cpp.so once a method index exists.
  - Lote-29 update: numbers re-measured against the CFG-reachable set and unchanged (resolved 41 calls / 24 distinct; unresolved 144 calls / 24 distinct); the local metadata table resolves nothing further; the CFG set equals the census set exactly.
- **U2** — BL target 0x1914dc0 (1 reachable call, the last call of the MoveNext window)
  - Evidência (verbatim do prévio): Bytes at file offset 0x1910dc0 in in-repo libil2cpp.so (SHA b63661fa…) do not decode as ARM64 code; the ELF entry point region of that file holds non-code bytes. The target cannot be identified or disassembled from the in-repo .so.
  - O que resolveria: The .so build the census was produced from, or a method index naming 0x1914dc0.
  - Lote-29 update: the 0x1914dc0 call site is re-measured at 0x2223af4; last call of the window: True.
- **U3** — Exact QA call chain / direct caller of the start function
  - Evidência (verbatim do prévio): All method bodies are empty in Cpp2IL, so no caller of the start function is visible in the owner file; the async wrapper address is unknown without metadata.
  - O que resolveria: Caller-side disassembly (the MoveNext windows of the sibling QA machines that await this one) once wrapper addresses are known, or a whole-program call graph from metadata.
  - Lote-29 update: the dispatch is re-measured (state load ldr w26, [x28] at 0x2222bd0; cbz state==0 → RESUME, resume target loads the awaiter field — see Dispatch); the direct caller of the start function is still not established — no caller is visible in the owner file.
- **U4** — Lifecycle semantics: states, yields, completion/error/cancel, Dispose/Current/Reset behavior
  - Evidência (verbatim do prévio): Census assumption: 'State dispatch/yield/field semantics have not been recovered by this graph extraction.' Only the entry prologue, the call inventory, the taken/RET counts and the completion-epilogue shape were measured.
  - O que resolveria: A semantic read of the MoveNext body against resolved callee names (U1) plus the sibling windows (ctor, Dispose, Current, Reset).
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

- U8: Global async/event/coroutine coverage scope statement, not an unknown of this child: it states that this record covers exactly one machine of the parent inventory (448 other T026 children), which is a scope boundary, not a fact that blocks certifying this child. Precedent: the lote 27 group C removal of the same global-coverage id was verified and SUSTAINED by the independent re-review (batch-27-verdicts.md), and the lote 28 group D removal of the equivalent id (U8) was sustained the same way.

## Divergences vs prior (measured in this run)

- **D-cs-fields — Owner .cs field types: prior omits generic arity markers**: The .cs is SHA-identical to the prior owner.cs; the only difference is rendering: the prior field-type strings omit generic arity markers (List`1 -> List, ValueTuple`2 -> ValueTuple, Dictionary`2 -> Dictionary), while the measured strings keep them verbatim from the file. No content difference; diffablecs.fields in this run carries the verbatim file text.
- **D-calls-class-0x29c0b1c — Call-target classification differs from prior**: target 0x29c0b1c: prior real_method_prologue_unresolved vs measured ret_first_stub (first instruction at target is `ret`; a real prologue follows at target+4: `stp x30, x19, [sp, #-0x10]!`, belonging to the following method)
- **D-b-table-0x2223838 — Fallthrough b-table measured (entry-0 reachability re-measured against the CFG set)**: No b-table recorded by the prior (disassembly.jump_table is null; the only table mention is the generic linear-only note). Measured run: 15 consecutive `b` instructions at 0x2223838-0x2223874, all targeting 0x2223908; 0/15 entries are in the CFG-reachable set — no CFG edge reaches any entry of this run (entry 0 has no reachable incoming edge; the run sits in dead code). How an index selects an entry is not recovered.
- **D-b-table-0x2223894 — Fallthrough b-table measured (entry-0 reachability re-measured against the CFG set)**: No b-table recorded by the prior (disassembly.jump_table is null; the only table mention is the generic linear-only note). Measured run: 19 consecutive `b` instructions at 0x2223894-0x22238e0, all targeting 0x2223908; 0/19 entries are in the CFG-reachable set — no CFG edge reaches any entry of this run (entry 0 has no reachable incoming edge; the run sits in dead code). How an index selects an entry is not recovered.
- **D-b-table-0x22238f4 — Fallthrough b-table measured (entry-0 reachability re-measured against the CFG set)**: No b-table recorded by the prior (disassembly.jump_table is null; the only table mention is the generic linear-only note). Measured run: 5 consecutive `b` instructions at 0x22238f4-0x2223908, all targeting 0x2223908; 0/5 entries are in the CFG-reachable set — no CFG edge reaches any entry of this run (entry 0 has no reachable incoming edge; the run sits in dead code). How an index selects an entry is not recovered.
- **D-b-table-0x222391c — Fallthrough b-table measured (entry-0 reachability re-measured against the CFG set)**: No b-table recorded by the prior (disassembly.jump_table is null; the only table mention is the generic linear-only note). Measured run: 6 consecutive `b` instructions at 0x222391c-0x2223934, all targeting 0x222395c; 0/6 entries are in the CFG-reachable set — no CFG edge reaches any entry of this run (entry 0 has no reachable incoming edge; the run sits in dead code). How an index selects an entry is not recovered.
- **D-b-table-0x2223934 — Fallthrough b-table measured (entry-0 reachability re-measured against the CFG set)**: No b-table recorded by the prior (disassembly.jump_table is null; the only table mention is the generic linear-only note). Measured run: 6 consecutive `b` instructions at 0x2223934-0x222394c, all targeting 0x22239c0; 0/6 entries are in the CFG-reachable set — no CFG edge reaches any entry of this run (entry 0 has no reachable incoming edge; the run sits in dead code). How an index selects an entry is not recovered.
- **D-linear-only-calls — Linear-only BL sites are real instructions outside the CFG-reachable set (not counted in calls[])**: 9 linear-only BL sites (0x2223354 -> 0x3f939e0, 0x222335c -> 0x3f939f0, 0x2223610 -> 0x3f939e0, 0x2223618 -> 0x3f939f0, 0x222377c -> 0x29c0b1c, 0x222378c -> 0x1b88978, 0x22239d0 -> 0x3f939e0, 0x22239d8 -> 0x3f939f0, 0x2223ae8 -> 0x3f939f0) sit in code blocks the census graph also excludes (post-RET dead code and unreached blocks); the prior census call list (verified: census_calls_equal_capstone_reachable_calls True) does not contain them either. calls[] is built from the CFG-reachable set in this run, so the counts agree with the census exactly.
- **D-f5-dispatch-base — Dispatch this-base is x28, not x19 (measured; prior did not record the base)**: The prologue moves `this` (x0) to x28 at 0x22229dc (x19 holds the static-init guard base from `adrp x19, #0x44fd000`); the state load is `ldr w26, [x28]` at 0x2222bd0 and both resume paths load the awaiter at [x28, #0x60] (the single <>u__1 field). The prior flow record does not name the base register; the direction (cbz state==0 -> RESUME) is re-measured here.

## Regras aplicadas

- Scheduler as blocker: the scheduler unknown (U3) stays in `blocking_unknowns[]`; no prior id was removed without a per-id justification in "Excluded from blocking_unknowns[]" above.
- Every address cited in this package comes from the fresh disassembly, from the census verbatim, or from a verbatim prior quote (marked as such); no hex was hand-typed into the prose.
- `file_offset` is present for MoveNext and for every entry of `calls[]`, re-derived from this child's own census metadata_targets (delta 0x4000); never copied from a global delta.
- Strict taken vs RET: RET is named separately and never counted as taken (taken 116, RET 1).
- Gate measured against the CFG-reachable set recomputed from the fresh disassembly (lote-28 lesson): in these 4 children the CFG set equals the census reachable set exactly, so no verdict is re-based by the change of denominator — the agreement itself is the measured finding.
- U-ids are semantically unique within this child (one unknown text per id, copied verbatim from the prior).
- Metadata table header labels: par 10 = parameters, par 11 = fields, stride 12 (recorded as the standing rule; no table-header label was rewritten in this package).
- Non-token block: 6.390 entries (the "6.389" in the source doc was an off-by-one; corrected). This count does not affect the numbers of this child.
- Zero-target census rule: not triggered here — this child's census carries 41 metadata_targets, so the delta was re-derived, not judged.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7)**. The child stays pending in the queue.
- Proposed verdict (worker, to be adjudicated by independent review): **accept-partial** — the prior contract is partial, the hidden-dependency proof is NOT PROVEN, and no lifecycle is certified. No child becomes done in this lote.
