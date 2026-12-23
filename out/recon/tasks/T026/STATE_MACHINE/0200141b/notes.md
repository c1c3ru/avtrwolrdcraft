# Notes — T026/STATE_MACHINE/0200141b

- Machine: `<WaitUntilAsync>d__1` — Reconcile lifecycle PWC.QA.RTA.RTATasksUtils::<WaitUntilAsync>d__1
- Owner: `PWC.QA.RTA.RTATasksUtils` (type_definition_index 5145, type_token 0x0200141b)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425 (shard T026 rev 2289–2425, SHA `54c246614c2f`, counts 353/0/97/0/0/450). No drift observed in this run; PR #301 (lote 28) was still open at base verification.
- Proposed verdict in this package: **accept** (the independent review adjudicates; nothing here proposes done).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATasksUtils.cs` — 2681 bytes, fresh download from main in this run, SHA-256 `9521e9ade2d62f308ad70ad10667faabac1ce7829914d8fe3e74eda6ffd931cf` (identical to the prior copy).
- Machine struct: lines 51-70. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncTaskMethodBuilder<Boolean> <>t__builder; //Field offset: 0x8`
  - `public Func<Boolean> predicate; //Field offset: 0x20`
  - `public Func<Task`1<Boolean>> predicateAsync; //Field offset: 0x28`
  - `public int checkIntervalMilliseconds; //Field offset: 0x30`
  - `private <>c__DisplayClass1_0 <>8__1; //Field offset: 0x38`
  - `public float timeout; //Field offset: 0x40`
  - `private float <timer>5__2; //Field offset: 0x44`
  - `private float <step>5__3; //Field offset: 0x48`
  - `private TaskAwaiter<Boolean> <>u__1; //Field offset: 0x50`
  - `private TaskAwaiter <>u__2; //Field offset: 0x58`
- Async link: `[AsyncStateMachine(typeof(<WaitUntilAsync>d__1))]` at line 76; declaring method (line 77): `public static Task<Boolean> WaitUntilAsync(float timeout, Func<Boolean> predicate = null, Func<Task`1<Boolean>> predicateAsync = null, int checkIntervalMilliseconds = 10) { }`.
- MoveNext: line 65 — `private override void MoveNext() { }` (empty stub in DiffableCs output).
- `StartCoroutine` mentions in the owner file: 0; `StopCoroutine` mentions: 0 — nothing shows how, or whether, the machine is driven.

## Disassembly re-measurement (fresh, this run)

- Tool: capstone 5.0.7 (python, pip-installed system tool — not repo code). Input: `il2cpp_in/libil2cpp.so`, 74680624 bytes, SHA-256 `b63661fa60c2`, verified against the live queue input_refs.
- ELF deltas parsed from the program headers of the SHA-verified .so (p_vaddr - p_offset): executable LOAD delta 0x4000; first LOAD delta 0x0.
- Window 0x2235bdc–0x2236098, 1212 bytes, SHA-256 `a7f7e4ba795f`: bytes extracted from the fresh .so at file offset vaddr - 0x4000 match the census inspection SHA-256 exactly; the carried prior census.bin is byte-identical to the fresh window.
- Linear disassembly: 303 instructions; CFG-reachable set (walk from the window entry): 283 instructions. The CFG-reachable set EQUALS the census reachable set (difference: none). Linear-only addresses (decoded but outside the CFG-reachable graph): 0x2235d5c, 0x2235d60, 0x2235f90, 0x2235f94, 0x2235f98, 0x2235f9c, 0x2235fa0, 0x2235fa4, 0x2235fa8, 0x2235fac, 0x2235fb0, 0x2235fb4, 0x2235fb8, 0x2235fbc, 0x2235fc0, 0x2235fc4, 0x2235fc8, 0x2235fcc, 0x2235fd0, 0x2235fd4.
- Edge counts, strict recount over the CFG-reachable set from the fresh disassembly: RET 1, fallthrough 271, taken 34, BR 0. Taken matches the census taken set exactly: true. Every census instruction_edge was re-checked against capstone (site is a real instruction; fallthrough target is site+4; taken target is the capstone branch target; RET sites are ret). RET is named separately and never counted as taken; RET sites: 0x2235f74.
- State dispatch (re-measured from the fresh disassembly):
  - `0x2235c70 ldr w8, [x19]`
  - `0x2235c74 ldr x22, [x22, #0x690]`
  - `0x2235c78 ldr x21, [x21, #0xc70]`
  - `0x2235c7c cbz w8, #0x2235cc0`
  - `0x2235c80 cmp w8, #1`
  - `0x2235c84 b.eq #0x2235ca8`
  - `0x2235c88 cmp w8, #2`
  - `0x2235c8c b.ne #0x2235cd8`
  - Reading: state 0 branches to 0x2235cc0 (cbz); state==1 resumes at 0x2235ca8 (b.eq); any other state branches to 0x2235cd8 (b.ne after cmp #2); fall-through is state 2.
- Calls: 58 total (58 BL, 0 BLR); 7 with a metadata-pinned file_offset, 51 with a derived-delta file_offset; 58 from the CFG-reachable set, 0 from any jump-table span (no `br` in this window).
- file_offset: re-derived from this child's own census metadata_targets (7 pinned).
- MoveNext: vaddr 0x2235bdc, file_offset 0x2231bdc.
- metadata_targets: 6 checked against the local `metadata_methods.jsonl` (SHA `7d6a73ceae5f`, 120,743 lines); all match verbatim (image, declaring_type, name, token, method_definition_index, parameter_count, vaddr, file_offset); 0 newly resolved beyond the census pins.

## Prior work (batch-24)

- Base: main HEAD `5b583264`, queue rev 2210, 2026-12-12.
- Worker: batch-24-child-1-of-5. Independent review: independent-review-batch-24 (batch-20-24/review/review_batch-24.json, 2026-12-12); adjudicated verdict **partial**.
- Worker verdict reason (verbatim from prior-batch-2x/0200141b/result.json): Hidden-dependency check did not close: 13 distinct BL targets (18 call sites) have no metadata identity in this census or in the two sibling censuses re-checked, and one of them (0x1914dc0) points into a region of libil2cpp.so that does not disassemble as AArch64 code. The exclusion reason itself matches the owner namespace and the documented QA/RTA exclusion, but that does not prove no required dependency is hidden. The child stays pending.
- Review verdict reason (verbatim from batch-20-24/review/review_batch-24.json): Partial stands on P2: 0x23e299c and 0x23e3838 are substantial unidentified methods. Everything else verified (58/58 calls, 34/34 taken strict, RET 0x2235f74, file_offset correct, .cs citations correct).
- Review scope notes (verbatim): Stays pending until 0x23e299c and 0x23e3838 are named or characterized by P2. Note the dependency: this machine drives partial sibling 02001419 (CheckPredicates).
- Prior census: batch-20-24/batch-24/evidence/0200141b/0200141b.json; 283 reachable instructions, 58 call sites, 6 metadata_targets.
- Full prior package carried verbatim in `prior-batch-2x/0200141b/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial exclusion-review verdict; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work discrepancy (recorded, not corrected)

- The live queue record for this child still shows `attempts=[]` and `review=null`, although the prior package in `batch-20-24/batch-24/evidence/0200141b` exists and was independently reviewed (independent-review-batch-24, 2026-12-12). The work of batch-20/21/22/23/24 was never imported into the queue — the same discrepancy as lotes 27/28. This package copies the prior verbatim and cites it; it does not modify the queue.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U3) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identities of the 13 unidentified BL targets (0x1914dc0, 0x1c4d150, 0x23e299c, 0x23e3838, 0x2fda800, 0x2fc0e34, 0x2fc0e64, 0x3077750, 0x3077980 and the 4 __cxa trampolines now resolved by .rela.plt — the last 4 are resolved, the other 9 are not). Only their call positions and prologue shapes are measured; no name, no behavior, no proof they are not game code. Review correction (independent-review-batch-24, 2026-12-12): the P2 ground is only 0x23e299c (2 sites) and 0x23e3838 (1 site, substantial unidentified methods); 0x1c4d150 (landing-pad helper) and 0x1914dc0 (non-code) are characterized, not blockers; the 4 __cxa trampolines are resolved by .rela.plt. The other 5 prologues (0x2fda800, 0x2fc0e34, 0x2fc0e64, 0x3077750, 0x3077980) were not pronounced on by the review and remain open in U1.
- **U2** — What the call to 0x1914dc0 does — its target bytes are statically undecodable, so neither its behavior nor its classification (game code or not) can be established statically.
- **U3** — Entry/drive — who calls WaitUntilAsync, with which predicates, on what timing, and whether anything in the game (as opposed to the QA/RTA harness) ever drives this machine. The start function alone does not certify it.
- **U4** — Callback targets, side effects, exceptions and reentrancy of the caller-supplied predicates. Whether a predicate reads game state or triggers game behavior is unmodeled.
- **U5** — Full exception regions and complete method bodies for MoveNext; exception behavior on the predicate/delay/awaiter paths beyond the measured __cxa calls.
- **U6** — IL2CPP runtime helper internals — exact semantics of the 7 helper addresses, including whether any can throw, return abnormally, or touch game state.
- **U7** — Internal structure of the .ctor, Dispose, Current getters, Reset and SetStateMachine beyond the empty Cpp2IL stubs; whether Dispose cancels or clears anything.
- **U8** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut. The exclusion review is likewise incomplete: it documents the recorded exclusion and the checks that closed, it does not prove the exclusion hides nothing.
- U9 — Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates. (EXCLUDED from blocking_unknowns[]: see below.)

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U9: global-coverage scope statement, not a blocker of this child — it states that this record covers exactly one machine and makes no claim about the other T026 children, events or closure candidates. The same exclusion was sustained by the batch-27 independent review for the equivalent id. The id stays documented in `prior_unknowns` and in `not_established`; only the blocking flag is withheld.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. The child stays pending in the queue.
