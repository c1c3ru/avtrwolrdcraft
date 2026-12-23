# Notes — T026/STATE_MACHINE/02001416

- Machine: `<SaveScreenCaptureAsync>d__0` — Reconcile lifecycle PWC.QA.RTA.RTAScreenCapturer::<SaveScreenCaptureAsync>d__0
- Owner: `PWC.QA.RTA.RTAScreenCapturer` (type_definition_index 5140, type_token 0x02001416)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425 (shard T026 rev 2289–2425, SHA `54c246614c2f`, counts 353/0/97/0/0/450). No drift observed in this run; PR #301 (lote 28) was still open at base verification.
- Proposed verdict in this package: **accept** (the independent review adjudicates; nothing here proposes done).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAScreenCapturer.cs` — 956 bytes, fresh download from main in this run, SHA-256 `921317a22b28037092519c3d79667333ddf1fb74a4966e33675e7c2aae6eb7ff` (identical to the prior copy).
- Machine struct: lines 6-22. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncTaskMethodBuilder <>t__builder; //Field offset: 0x8`
  - `public string fileName; //Field offset: 0x20`
  - `public string directory; //Field offset: 0x28`
  - `public bool forceOverrideFile; //Field offset: 0x30`
  - `private string <fullPath>5__2; //Field offset: 0x38`
  - `private Texture2D <texture>5__3; //Field offset: 0x40`
  - `private TaskAwaiter <>u__1; //Field offset: 0x48`
- Async link: `[AsyncStateMachine(typeof(<SaveScreenCaptureAsync>d__0))]` at line 27; declaring method (line 28): `public static Task SaveScreenCaptureAsync(string fileName, string directory, bool forceOverrideFile) { }`.
- MoveNext: line 17 — `private override void MoveNext() { }` (empty stub in DiffableCs output).
- `StartCoroutine` mentions in the owner file: 0; `StopCoroutine` mentions: 0 — nothing shows how, or whether, the machine is driven.
- Related file (hidden-dependency evidence, re-checked fresh): `out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/WindowManager.cs` — 4120 bytes, SHA-256 `2c6b342e234d1335a82600b2cab7f0ab852b515199f8703ee456a76d98ab27f1`, 144 lines; namespace `PazuCore` line 1, `public class WindowManager : MonoBehaviour` line 3, `public static WindowManager instance` line 47, `ClickBlocker clickBlocker` line 56, `HideClickBlocker` line 104, `ShowClickBlocker(float visibleAfterDuration = 0)` line 131.

## Disassembly re-measurement (fresh, this run)

- Tool: capstone 5.0.7 (python, pip-installed system tool — not repo code). Input: `il2cpp_in/libil2cpp.so`, 74680624 bytes, SHA-256 `b63661fa60c2`, verified against the live queue input_refs.
- ELF deltas parsed from the program headers of the SHA-verified .so (p_vaddr - p_offset): executable LOAD delta 0x4000; first LOAD delta 0x0.
- Window 0x2234970–0x2234fbc, 1612 bytes, SHA-256 `e8a2ed802eeb`: bytes extracted from the fresh .so at file offset vaddr - 0x4000 match the census inspection SHA-256 exactly; the carried prior census.bin is byte-identical to the fresh window.
- Linear disassembly: 403 instructions; CFG-reachable set (walk from the window entry): 370 instructions. The CFG-reachable set EQUALS the census reachable set (difference: none). Linear-only addresses (decoded but outside the CFG-reachable graph): 0x2234e70, 0x2234e74, 0x2234e78, 0x2234e7c, 0x2234e80, 0x2234e84, 0x2234e88, 0x2234e8c, 0x2234e90, 0x2234e94, 0x2234e98, 0x2234e9c, 0x2234ea0, 0x2234ea4, 0x2234ea8, 0x2234eac, 0x2234eb0, 0x2234eb4, 0x2234eb8, 0x2234ebc, 0x2234ec0, 0x2234ec4, 0x2234ec8, 0x2234ecc, 0x2234ed0, 0x2234ed4, 0x2234ed8, 0x2234edc, 0x2234ee0, 0x2234ee4, 0x2234ee8, 0x2234eec, 0x2234ef0.
- Edge counts, strict recount over the CFG-reachable set from the fresh disassembly: RET 1, fallthrough 361, taken 35, BR 0. Taken matches the census taken set exactly: true. Every census instruction_edge was re-checked against capstone (site is a real instruction; fallthrough target is site+4; taken target is the capstone branch target; RET sites are ret). RET is named separately and never counted as taken; RET sites: 0x2234d48.
- State dispatch (re-measured from the fresh disassembly):
  - `0x2234a0c ldr w8, [x19]`
  - `0x2234a10 ldr x23, [x23, #0xce0]`
  - `0x2234a14 cbz w8, #0x2234a58`
  - `0x2234a18 cmp w8, #1`
  - `0x2234a1c b.eq #0x2234a40`
  - `0x2234a20 cmp w8, #2`
  - `0x2234a24 b.ne #0x2234c18`
  - `0x2234a28 ldr x8, [x19, #0x48]`
  - Reading: state 0 branches to 0x2234a58 (cbz); state==1 resumes at 0x2234a40 (b.eq); any other state branches to 0x2234c18 (b.ne after cmp #2); fall-through is state 2.
- Calls: 81 total (81 BL, 0 BLR); 35 with a metadata-pinned file_offset, 46 with a derived-delta file_offset; 81 from the CFG-reachable set, 0 from any jump-table span (no `br` in this window).
- file_offset: re-derived from this child's own census metadata_targets (35 pinned).
- MoveNext: vaddr 0x2234970, file_offset 0x2230970.
- metadata_targets: 25 checked against the local `metadata_methods.jsonl` (SHA `7d6a73ceae5f`, 120,743 lines); all match verbatim (image, declaring_type, name, token, method_definition_index, parameter_count, vaddr, file_offset); 0 newly resolved beyond the census pins.

## Prior work (batch-24)

- Base: main HEAD `5b583264`, queue rev 2210, 2026-12-12.
- Worker: batch-24-verdict-child-3-of-5. Independent review: independent-review-batch-24 (batch-20-24/review/review_batch-24.json, 2026-12-12); adjudicated verdict **partial**.
- Worker verdict reason (verbatim from prior-batch-2x/02001416/result.json): HIDDEN DEPENDENCY FOUND (named): the machine calls PazuCore.WindowManager ShowClickBlocker (BL site 0x2234c10) and HideClickBlocker (BL site 0x2234c34) - game UI code (MonoBehaviour singleton with ClickBlocker field and window management), reached through the loaded WindowManager.instance. A reimplementation of this machine would need WindowManager's ClickBlocker behaviour, so the recorded QA/automation exclusion DOES hide a required dependency on game code and cannot be accepted as a pure exclusion record. In addition, 46 of 81 call sites (14 distinct targets) have no metadata identity, and no caller of SaveScreenCaptureAsync is visible in the owner file. The child stays pending, documented.
- Review verdict reason (verbatim from batch-20-24/review/review_batch-24.json): Partial stands, but on a narrower ground than the adjudication stated: the sole genuine blocker is 0x24d1438 (3 sites, substantial unidentified method). The named WindowManager calls are QA->game drives, not a hidden required dependency. Everything else verified (81/81 calls, 35/35 taken strict, RET 0x2234d48, file_offset correct).
- Review scope notes (verbatim): Stays pending until 0x24d1438 is named or characterized by P2. The adjudication's reason for this child should be corrected to remove the six metadata-named addresses from the blocker list; no re-review of the verdict itself is needed.
- .cs divergence (machine class line range in the owner .cs): prior citation 6-20; measured 6-22. The .cs file is unchanged (SHA identical to the prior copy). The prior end line 20 reads `private override void SetStateMachine(IAsyncStateMachine stateMachine) { }`; the measured range is the declaration line through the matching close brace.
- Prior census: batch-20-24/batch-24/02001416/census_02001416.json; 370 reachable instructions, 81 call sites, 25 metadata_targets.
- Full prior package carried verbatim in `prior-batch-2x/02001416/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial exclusion-review verdict; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work discrepancy (recorded, not corrected)

- The live queue record for this child still shows `attempts=[]` and `review=null`, although the prior package in `batch-20-24/batch-24/02001416` exists and was independently reviewed (independent-review-batch-24, 2026-12-12). The work of batch-20/21/22/23/24 was never imported into the queue — the same discrepancy as lotes 27/28. This package copies the prior verbatim and cites it; it does not modify the queue.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U4) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity (declaring type, name, token) of 46 call sites / 14 distinct targets. The callee set beyond the named 35 sites cannot be proven free of further game code.
- **U2** — Whether any of those 3 real functions is further Assembly-CSharp game code (vs UnityEngine/mscorlib/runtime). Shape alone cannot rule game code out. The WindowManager dependency itself is NOT unknown: it is named, measured and recorded in scope_exclusion_reviewed. Review correction (independent-review-batch-24, 2026-12-12): the sole genuine blocker is 0x24d1438 (3 sites, substantial unidentified method); 0x1b88980 (runtime helper) and 0x1c4d150 (landing-pad helper) are characterized, not blockers. The six metadata-named addresses in the adjudication do not block (review checks verbatim in result.json prior_work).
- **U3** — What the epilogue's final call (0x1914dc0) does, and why its bytes are not ARM64 code in the verified .so. It may be a data address, a veneer, or a region whose purpose is not recoverable from the repo copy.
- **U4** — What triggers this machine: which QA harness (or game code) calls SaveScreenCaptureAsync, on what timing, and what happens on stop/host destruction. A public static entry point is callable from anywhere in principle.
- **U5** — Dependency unknowns T022, T023, T024, T025 - the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. In particular T024 (pending, not reconciled) and T025 (partial) may establish helper/scheduler semantics this review cannot assume.
- **U6** — All lifecycle semantics: entry states, yield points, completion/error/cancel paths, exception edges, and the body beyond the inspection window. No lifecycle contract is fabricated from this record. The filesystem side effects (Directory.CreateDirectory, File.WriteAllBytes/Delete) and the ClickBlocker toggling are observed as named calls, not as a certified sequence.
- U7 — Why the compiler emitted this dead branch block (33 identical-target branches) and whether it is a remnant of state dispatch, a switch table, or padding. It has no in-window entry, so it affects no measured flow, but its purpose is unproven. (EXCLUDED from blocking_unknowns[]: see below.)
- U8 — Global async/event/coroutine coverage - nothing in this record claims anything about the other 448 T026 children, the 458 events or the 1147 closure candidates. (EXCLUDED from blocking_unknowns[]: see below.)

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U7: dead-branch-block purpose — the block has no in-window entry and affects no measured flow; the prior record itself states it is "not needed for the verdict". The id stays documented in `prior_unknowns` and in `not_established`; only the blocking flag is withheld.
- U8: global-coverage scope statement, not a blocker of this child — it states that this record covers exactly one machine and makes no claim about the other T026 children, events or closure candidates. The same exclusion was sustained by the batch-27 independent review for the equivalent id. The id stays documented in `prior_unknowns` and in `not_established`; only the blocking flag is withheld.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6)**. The child stays pending in the queue.
