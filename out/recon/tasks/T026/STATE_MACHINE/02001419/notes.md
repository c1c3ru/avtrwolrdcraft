# Notes — T026/STATE_MACHINE/02001419

- Machine: `<<WaitUntilAsync>g__CheckPredicates|0>d` — Reconcile lifecycle PWC.QA.RTA.RTATasksUtils::<<WaitUntilAsync>g__CheckPredicates|0>d
- Owner: `PWC.QA.RTA.RTATasksUtils` (type_definition_index 5142, type_token 0x02001419)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425 (shard T026 rev 2289–2425, SHA `54c246614c2f`, counts 353/0/97/0/0/450). No drift observed in this run; PR #301 (lote 28) was still open at base verification.
- Proposed verdict in this package: **accept** (the independent review adjudicates; nothing here proposes done).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATasksUtils.cs` — 2681 bytes, fresh download from main in this run, SHA-256 `9521e9ade2d62f308ad70ad10667faabac1ce7829914d8fe3e74eda6ffd931cf` (identical to the prior copy).
- Machine struct: lines 8-20. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncTaskMethodBuilder<Boolean> <>t__builder; //Field offset: 0x8`
  - `public <>c__DisplayClass1_0 <>4__this; //Field offset: 0x20`
  - `private TaskAwaiter<Boolean> <>u__1; //Field offset: 0x28`
- Async link: `[AsyncStateMachine(typeof(<<WaitUntilAsync>g__CheckPredicates|0>d))]` at line 27; declaring method (line 28): `internal Task<Boolean> <WaitUntilAsync>g__CheckPredicates|0() { }`.
- MoveNext: line 15 — `private override void MoveNext() { }` (empty stub in DiffableCs output).
- `StartCoroutine` mentions in the owner file: 0; `StopCoroutine` mentions: 0 — nothing shows how, or whether, the machine is driven.

## Disassembly re-measurement (fresh, this run)

- Tool: capstone 5.0.7 (python, pip-installed system tool — not repo code). Input: `il2cpp_in/libil2cpp.so`, 74680624 bytes, SHA-256 `b63661fa60c2`, verified against the live queue input_refs.
- ELF deltas parsed from the program headers of the SHA-verified .so (p_vaddr - p_offset): executable LOAD delta 0x4000; first LOAD delta 0x0.
- Window 0x2235420–0x22356a4, 644 bytes, SHA-256 `76925da8843c`: bytes extracted from the fresh .so at file offset vaddr - 0x4000 match the census inspection SHA-256 exactly; the carried prior census.bin is byte-identical to the fresh window.
- Linear disassembly: 161 instructions; CFG-reachable set (walk from the window entry): 155 instructions. The CFG-reachable set EQUALS the census reachable set (difference: none). Linear-only addresses (decoded but outside the CFG-reachable graph): 0x22355dc, 0x22355e0, 0x22355e4, 0x22355e8, 0x22355ec, 0x22355f0.
- Edge counts, strict recount over the CFG-reachable set from the fresh disassembly: RET 1, fallthrough 149, taken 18, BR 0. Taken matches the census taken set exactly: true. Every census instruction_edge was re-checked against capstone (site is a real instruction; fallthrough target is site+4; taken target is the capstone branch target; RET sites are ret). RET is named separately and never counted as taken; RET sites: 0x22355cc.
- State dispatch (re-measured from the fresh disassembly):
  - `0x2235494 ldr w8, [x19]`
  - `0x2235498 ldr x21, [x21, #0x690]`
  - `0x223549c cbz w8, #0x223555c`
  - `0x22354a0 ldr x20, [x19, #0x20]`
  - `0x22354a4 cbz x20, #0x22355d0`
  - `0x22354a8 ldr x8, [x20, #0x10]`
  - `0x22354ac cbz x8, #0x22354cc`
  - `0x22354b0 ldr x0, [x8, #0x40]`
  - Reading: state 0 branches to 0x223555c (cbz); non-zero state falls through to the display-class/predicate load chain; no second state comparison is isolated at the head of the window.
- Calls: 31 total (29 BL, 2 BLR); 0 with a metadata-pinned file_offset, 29 with a derived-delta file_offset; 31 from the CFG-reachable set, 0 from any jump-table span (no `br` in this window).
- file_offset: census has ZERO metadata_targets; delta judged by the established 0x4000 (siblings + ELF RX segment + direct .so probe: window bytes at vaddr-0x4000 match the census .bin SHA).
- MoveNext: vaddr 0x2235420, file_offset 0x2231420.
- metadata_targets: 0 checked against the local `metadata_methods.jsonl` (SHA `7d6a73ceae5f`, 120,743 lines); all match verbatim (image, declaring_type, name, token, method_definition_index, parameter_count, vaddr, file_offset); 0 newly resolved beyond the census pins.

## Prior work (batch-24)

- Base: main HEAD `5b583264`, queue rev 2210, 2026-12-12.
- Worker: batch-24-verdict-child-4-of-5. Independent review: independent-review-batch-24 (batch-20-24/review/review_batch-24.json, 2026-12-12); adjudicated verdict **partial**.
- Worker verdict reason (verbatim from prior-batch-2x/02001419/result.json): The recorded QA/automation exclusion is consistent with the owner namespace (PWC.QA.RTA) and the QA parent machine (WaitUntilAsync), but the hidden-dependency proof cannot close at all for this child: ZERO of 31 call sites is named (0 metadata_targets), and 2 of the sites are BLR delegate invocations (0x22354bc, 0x22354e0) whose targets are caller-supplied predicates (Func<Boolean> / Func<Task`1<Boolean>>) - runtime data that could check any game state. The callee set cannot be proven game-free, and no caller evidence for the predicates exists in the owner file. The child stays pending, documented.
- Review verdict reason (verbatim from batch-20-24/review/review_batch-24.json): Partial stands on P2 + P3: 0x23e2bb0 is an unidentified substantial method, and the two BLR sites invoke caller-supplied predicates whose targets cannot be bounded without the caller. The off-by-one .cs citation is a cosmetic defect with an exact fix-up, not a reject (it changes no verdict ground).
- Review scope notes (verbatim): Stays pending until 0x23e2bb0 is characterized and the predicate targets are resolved (call-site resolution of WaitUntilAsync callers, as the worker's U2 states). Fix the two line numbers in U2 in the next fix-up round.
- Review correction carried in this package: The worker's U2 cites the predicate fields as '(line 21)' and '(line 22)'; the fresh RTATasksUtils.cs has line 21 BLANK, predicate at line 22, predicateAsync at line 23 (independent-review-batch-24, review_batch-24.json). This package cites lines 22/23, following the review's exact fix-up; the worker's verbatim text is carried below with the correction noted, not silently edited.
- Prior census: batch-20-24/batch-24/02001419/census_02001419.json; 155 reachable instructions, 31 call sites, 0 metadata_targets.
- Full prior package carried verbatim in `prior-batch-2x/02001419/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial exclusion-review verdict; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work discrepancy (recorded, not corrected)

- The live queue record for this child still shows `attempts=[]` and `review=null`, although the prior package in `batch-20-24/batch-24/02001419` exists and was independently reviewed (independent-review-batch-24, 2026-12-12). The work of batch-20/21/22/23/24 was never imported into the queue — the same discrepancy as lotes 27/28. This package copies the prior verbatim and cites it; it does not modify the queue.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U4) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity (declaring type, name, token) of every call site of this machine. No callee at all is named, so the callee set cannot be proven free of game code even in part.
- **U2** — Whether any of the 8 real functions is Assembly-CSharp game code, and - more importantly - what the two invoked predicates actually check. The predicates are caller-supplied: they could read any game state (UI, objects, timers). Their targets are runtime data, unknowable from static bytes of this machine. Display-class fields predicate (line 22) / predicateAsync (line 23), verified against the fresh RTATasksUtils.cs: line 21 is blank. (Review fix-up for the worker's off-by-one citation, independent-review-batch-24.)
- **U3** — What the epilogue's final call (0x1914dc0) does, and why its bytes are not ARM64 code in the verified .so. It may be a data address, a veneer, or a region whose purpose is not recoverable from the repo copy.
- **U4** — What triggers this machine and what its predicates check: the machine is driven by its QA parent WaitUntilAsync, but WaitUntilAsync itself is public static and its predicates come from its own caller, so the ultimate trigger and the checked conditions are open. A public static entry point is callable from anywhere in principle.
- **U5** — Dependency unknowns T022, T023, T024, T025 - the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. In particular T024 (pending, not reconciled) and T025 (partial) may establish helper/scheduler semantics this review cannot assume.
- **U6** — All lifecycle semantics: entry states, yield points, completion/error/cancel paths, exception edges, and the body beyond the inspection window. No lifecycle contract is fabricated from this record.
- U7 — Why the compiler emitted this dead branch block (6 identical-target branches) and whether it is a remnant of state dispatch, a switch table, or padding. It has no in-window entry, so it affects no measured flow, but its purpose is unproven. (EXCLUDED from blocking_unknowns[]: see below.)
- U8 — Global async/event/coroutine coverage - nothing in this record claims anything about the other 448 T026 children, the 458 events or the 1147 closure candidates. (EXCLUDED from blocking_unknowns[]: see below.)

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U7: dead-branch-block purpose — the block has no in-window entry and affects no measured flow; the prior record itself states it is "not needed for the verdict". The id stays documented in `prior_unknowns` and in `not_established`; only the blocking flag is withheld.
- U8: global-coverage scope statement, not a blocker of this child — it states that this record covers exactly one machine and makes no claim about the other T026 children, events or closure candidates. The same exclusion was sustained by the batch-27 independent review for the equivalent id. The id stays documented in `prior_unknowns` and in `not_established`; only the blocking flag is withheld.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6)**. The child stays pending in the queue.
