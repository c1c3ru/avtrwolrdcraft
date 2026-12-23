# Notes — T026/STATE_MACHINE/0200141a

- Machine: `<SafeDelayAsync>d__0` — Reconcile lifecycle PWC.QA.RTA.RTATasksUtils::<SafeDelayAsync>d__0
- Owner: `PWC.QA.RTA.RTATasksUtils` (type_definition_index 5144, type_token 0x0200141a)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425 (shard T026 rev 2289–2425, SHA `54c246614c2f`, counts 353/0/97/0/0/450). No drift observed in this run; PR #301 (lote 28) was still open at base verification.
- Proposed verdict in this package: **accept** (the independent review adjudicates; nothing here proposes done).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATasksUtils.cs` — 2681 bytes, fresh download from main in this run, SHA-256 `9521e9ade2d62f308ad70ad10667faabac1ce7829914d8fe3e74eda6ffd931cf` (identical to the prior copy).
- Machine struct: lines 33-48. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncTaskMethodBuilder <>t__builder; //Field offset: 0x8`
  - `public float miliseconds; //Field offset: 0x20`
  - `private float <seconds>5__2; //Field offset: 0x24`
  - `private float <elapsed>5__3; //Field offset: 0x28`
  - `private YieldAwaiter <>u__1; //Field offset: 0x2C`
  - `private TaskAwaiter <>u__2; //Field offset: 0x30`
- Async link: `[AsyncStateMachine(typeof(<SafeDelayAsync>d__0))]` at line 73; declaring method (line 74): `public static Task SafeDelayAsync(float miliseconds) { }`.
- MoveNext: line 43 — `private override void MoveNext() { }` (empty stub in DiffableCs output).
- `StartCoroutine` mentions in the owner file: 0; `StopCoroutine` mentions: 0 — nothing shows how, or whether, the machine is driven.

## Disassembly re-measurement (fresh, this run)

- Tool: capstone 5.0.7 (python, pip-installed system tool — not repo code). Input: `il2cpp_in/libil2cpp.so`, 74680624 bytes, SHA-256 `b63661fa60c2`, verified against the live queue input_refs.
- ELF deltas parsed from the program headers of the SHA-verified .so (p_vaddr - p_offset): executable LOAD delta 0x4000; first LOAD delta 0x0.
- Window 0x2235720–0x2235b74, 1108 bytes, SHA-256 `6eab8a619b1a`: bytes extracted from the fresh .so at file offset vaddr - 0x4000 match the census inspection SHA-256 exactly; the carried prior census.bin is byte-identical to the fresh window.
- Linear disassembly: 277 instructions; CFG-reachable set (walk from the window entry): 261 instructions. The CFG-reachable set EQUALS the census reachable set (difference: none). Linear-only addresses (decoded but outside the CFG-reachable graph): 0x2235a90, 0x2235a94, 0x2235a98, 0x2235a9c, 0x2235aa0, 0x2235aa4, 0x2235aa8, 0x2235aac, 0x2235ab0, 0x2235ab4, 0x2235ab8, 0x2235abc, 0x2235ac0, 0x2235ac4, 0x2235ac8, 0x2235acc.
- Edge counts, strict recount over the CFG-reachable set from the fresh disassembly: RET 1, fallthrough 251, taken 33, BR 0. Taken matches the census taken set exactly: true. Every census instruction_edge was re-checked against capstone (site is a real instruction; fallthrough target is site+4; taken target is the capstone branch target; RET sites are ret). RET is named separately and never counted as taken; RET sites: 0x2235a84.
- State dispatch (re-measured from the fresh disassembly):
  - `0x2235798 ldr w8, [x19]`
  - `0x223579c ldr x21, [x21, #0xd00]`
  - `0x22357a0 ldr x20, [x20, #0x3d8]`
  - `0x22357a4 cbz w8, #0x22357e8`
  - `0x22357a8 cmp w8, #1`
  - `0x22357ac b.eq #0x22357d0`
  - `0x22357b0 cmp w8, #2`
  - `0x22357b4 b.ne #0x2235800`
  - Reading: state 0 branches to 0x22357e8 (cbz); state==1 resumes at 0x22357d0 (b.eq); any other state branches to 0x2235800 (b.ne after cmp #2); fall-through is state 2.
- Calls: 48 total (48 BL, 0 BLR); 16 with a metadata-pinned file_offset, 32 with a derived-delta file_offset; 48 from the CFG-reachable set, 0 from any jump-table span (no `br` in this window).
- file_offset: re-derived from this child's own census metadata_targets (16 pinned).
- MoveNext: vaddr 0x2235720, file_offset 0x2231720.
- metadata_targets: 12 checked against the local `metadata_methods.jsonl` (SHA `7d6a73ceae5f`, 120,743 lines); all match verbatim (image, declaring_type, name, token, method_definition_index, parameter_count, vaddr, file_offset); 0 newly resolved beyond the census pins.

## Prior work (batch-24)

- Base: main HEAD `5b583264`, queue rev 2210, 2026-12-12.
- Worker: batch-24-verdict-child-5-of-5. Independent review: independent-review-batch-24 (batch-20-24/review/review_batch-24.json, 2026-12-12); adjudicated verdict **partial**.
- Worker verdict reason (verbatim from prior-batch-2x/0200141a/result.json): The recorded QA/automation exclusion is consistent with the owner namespace (PWC.QA.RTA) and with every named callee (System/UnityEngine timing primitives only), and this machine is a shared helper called by its QA siblings in the same batch. But 32 of 48 call sites (14 distinct targets) have no metadata identity because metadata_methods.jsonl is absent from the repo, and 4 of those targets are real function prologues whose declaring type cannot be pinned, so the callee set cannot be proven game-free. No ultimate caller evidence exists in the owner file either, so the trigger check does not close. The child stays pending, documented.
- Review verdict reason (verbatim from batch-20-24/review/review_batch-24.json): Partial stands, but on a narrower ground than the adjudication stated: the sole genuine blockers are 0x24d15ac and 0x24d3cec (substantial unidentified methods). Everything else verified (48/48 calls, 33/33 taken strict, RET 0x2235a84, file_offset correct).
- Review scope notes (verbatim): Stays pending until 0x24d15ac and 0x24d3cec are named or characterized by P2. The adjudication's reason for this child should be corrected to remove the four metadata-named addresses from the blocker list.
- .cs divergence (machine class line range in the owner .cs): prior citation 33-50; measured 33-48. The .cs file is unchanged (SHA identical to the prior copy). The prior end line 50 reads `[CompilerGenerated]`; the measured range is the declaration line through the matching close brace.
- Prior census: batch-20-24/batch-24/0200141a/census_0200141a.json; 261 reachable instructions, 48 call sites, 12 metadata_targets.
- Full prior package carried verbatim in `prior-batch-2x/0200141a/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial exclusion-review verdict; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work discrepancy (recorded, not corrected)

- The live queue record for this child still shows `attempts=[]` and `review=null`, although the prior package in `batch-20-24/batch-24/0200141a` exists and was independently reviewed (independent-review-batch-24, 2026-12-12). The work of batch-20/21/22/23/24 was never imported into the queue — the same discrepancy as lotes 27/28. This package copies the prior verbatim and cites it; it does not modify the queue.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U4) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity (declaring type, name, token) of 32 call sites / 14 distinct targets. The callee set therefore cannot be proven free of game code.
- **U2** — Whether any of those 4 real functions is Assembly-CSharp game code (vs UnityEngine/mscorlib/runtime). Shape alone cannot rule game code out. Review correction (independent-review-batch-24, 2026-12-12): the sole genuine blockers are 0x24d15ac (1 site) and 0x24d3cec (2 sites, substantial unidentified methods); 0x1b88980 and 0x1c4d150 are characterized helpers, not blockers. The four metadata-named addresses in the adjudication do not block (review checks verbatim in result.json prior_work).
- **U3** — What the epilogue's final call (0x1914dc0) does, and why its bytes are not ARM64 code in the verified .so. It may be a data address, a veneer, or a region whose purpose is not recoverable from the repo copy.
- **U4** — What triggers this machine at the top: its direct QA callers are known (the three sibling machines), but the ultimate callers of those entries are not visible in the owner file. A public static entry point is callable from anywhere in principle.
- **U5** — Dependency unknowns T022, T023, T024, T025 - the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. In particular T024 (pending, not reconciled) and T025 (partial) may establish helper/scheduler semantics this review cannot assume. Note the dependency direction is reversed here: this machine is a dependency OF its siblings, so its own acceptance gates theirs.
- **U6** — All lifecycle semantics: entry states, yield points, completion/error/cancel paths, exception edges, and the body beyond the inspection window. The timing behaviour (deltaTime/timeScale reads) is observed as named calls, not as a certified sequence. No lifecycle contract is fabricated from this record.
- U7 — Why the compiler emitted this dead branch block (16 identical-target branches) and whether it is a remnant of state dispatch, a switch table, or padding. It has no in-window entry, so it affects no measured flow, but its purpose is unproven. (EXCLUDED from blocking_unknowns[]: see below.)
- U8 — Global async/event/coroutine coverage - nothing in this record claims anything about the other 448 T026 children, the 458 events or the 1147 closure candidates. (EXCLUDED from blocking_unknowns[]: see below.)

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U7: dead-branch-block purpose — the block has no in-window entry and affects no measured flow; the prior record itself states it is "not needed for the verdict". The id stays documented in `prior_unknowns` and in `not_established`; only the blocking flag is withheld.
- U8: global-coverage scope statement, not a blocker of this child — it states that this record covers exactly one machine and makes no claim about the other T026 children, events or closure candidates. The same exclusion was sustained by the batch-27 independent review for the equivalent id. The id stays documented in `prior_unknowns` and in `not_established`; only the blocking flag is withheld.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6)**. The child stays pending in the queue.
