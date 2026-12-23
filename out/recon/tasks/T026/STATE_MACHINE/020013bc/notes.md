# Notes — T026/STATE_MACHINE/020013bc

- Machine: `<RunGeneralCoroutine>d__5` — Reconcile lifecycle PWC.QA.Autoplay.QAAutoPlayLevel::<RunGeneralCoroutine>d__5
- Owner: `PWC.QA.Autoplay.QAAutoPlayLevel` (type_definition_index 5050, type_token 0x020013bc)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425 (main HEAD `eee8f52f507b`), fragment T026 rev 2289–2425 (SHA `54c246614c2f`, counts 353/0/97/0/0/450). No drift since the PR #299 merge.
- Proposed verdict in this package: **accept** (the independent review adjudicates; nothing here proposes done).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` — 56562 bytes, blob `55340d7858da`, verified against main (blob SHA recomputed from the downloaded bytes and matched against the GitHub API contents record; SHA-256 `e065409612cc`). Fresh SHA-256 matches the prior prior result.json owner_cs.sha256 (no .cs file carried in the prior dir) (SHA-256 e065409612cc).
- Machine class: lines 1584-1621. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public QAAutoPlayLevel <>4__this; //Field offset: 0x20`
  - `private <>c__DisplayClass5_0 <>8__1; //Field offset: 0x28`
  - `private int <i>5__2; //Field offset: 0x30`
- Iterator link: `[IteratorStateMachine(typeof(<RunGeneralCoroutine>d__5))]` at line 1806; declaring method (line 1807): `private IEnumerator RunGeneralCoroutine() { }`.
- MoveNext: line 1607 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).
- `StartCoroutine` mentions in the owner file: 0; `StopCoroutine` mentions: 0 — nothing shows how, or whether, the machine is driven.

## Disassembly re-measurement (fresh, this run)

- Tool: capstone 5.0.7 (python, pip-installed system tool — not repo code). Input: `il2cpp_in/libil2cpp.so`, 74680624 bytes, SHA-256 `b63661fa60c2`, verified against the live queue input_refs.
- ELF deltas parsed from the program headers of the SHA-verified .so (p_vaddr - p_offset): executable LOAD delta 0x4000; first LOAD delta 0x0.
- Window 0x21f90d0–0x21f97b0, 1760 bytes, SHA-256 `3e154a8c6478`: bytes extracted from the fresh .so at file offset vaddr - 0x4000 match the census inspection SHA-256 exactly; no prior census.bin was carried for this child, so the window was verified from the fresh .so alone.
- Linear disassembly: 440 instructions; census reachable set: 55 instructions. Linear-only addresses (decoded but outside the census reachable graph): 385 addresses in 3 range(s): 0x21f9194–0x21f919c, 0x21f91a8–0x21f9764, 0x21f9778–0x21f97ac.
- Edge counts, strict recount over the CFG-reachable set (window entry + 19 resolved jump-table targets) from the fresh disassembly: BR 1, RET 1, fallthrough 416, taken 59. Every CFG-reachable instruction_edge was re-checked against capstone (site is a real instruction; fallthrough target is site+4; taken target is the capstone branch target; RET sites are ret). RET is named separately and never counted as taken; RET sites: 0x21f9774.
- State dispatch (re-measured from the fresh disassembly):
  - `0x21f916c ldr w8, [x19, #0x10]`
  - `0x21f9170 cmp w8, #0x12`
  - `0x21f9174 b.hi #0x21f91a0`
  - `0x21f9178 ldr x20, [x19, #0x20]`
  - `0x21f917c adrp x9, #0xb56000`
  - `0x21f9180 add x9, x9, #0x60a`
  - `0x21f9184 adr x10, #0x21f9194`
  - `0x21f9188 ldrh w11, [x9, x8, lsl #1]`
  - `0x21f918c add x10, x10, x11, lsl #2`
  - `0x21f9190 br x10`
  - Reading: state 0 falls through to the fresh-entry body; state above the maximum branches to 0x21f91a0 (return-false epilogue); the jump table selects the state body.
- Calls: 73 total (73 BL, 0 BLR); 2 with a metadata-pinned file_offset, 71 with a derived-delta file_offset; 10 from the census reachable set, 60 from the jump-table span, 3 from the tail block at 0x21f9778–0x21f97ac (incl. RunGeneralCoroutine and MonoBehaviour.StartCoroutine). Distinct call targets: 27 reachable (24 recorded before this fix-up; the 3 tail-block targets are all new).
- file_offset: This child's census carries 0 metadata_targets, so no delta can be re-derived from its own census. Delta 0x4000 is the established text-segment delta, verified independently from the ELF executable-segment program headers of the SHA-verified libil2cpp.so (p_vaddr - p_offset); MoveNext file_offset = vaddr - 0x4000. Flagged explicitly as derived, not metadata-pinned.
- MoveNext: vaddr 0x21f90d0, file_offset 0x21f50d0.
- metadata_targets: this census carries 0, so there was nothing to cross-check; the local `metadata_methods.jsonl` itself was verified by SHA-256 (`7d6a73ceae5f`, 120,743 lines) against the live queue input_refs.
- Jump table (re-resolved from the fresh .so): vaddr 0xb5660a, file offset 0xb5660a (first LOAD segment delta 0x0 (ELF program headers, il2cpp_in/libil2cpp.so)); entry size 2 byte(s); entries [5, 31, 45, 75, 87, 0, 91, 0, 103, 115, 131, 148, 166, 181, 244, 270, 287, 320, 337]; base 0x21f9194; scale x4; targets 0->0x21f91a8, 1->0x21f9210, 2->0x21f9248, 3->0x21f92c0, 4->0x21f92f0, 5->0x21f9194, 6->0x21f9300, 7->0x21f9194, 8->0x21f9330, 9->0x21f9360, 10->0x21f93a0, 11->0x21f93e4, 12->0x21f942c, 13->0x21f9468, 14->0x21f9564, 15->0x21f95cc, 16->0x21f9610, 17->0x21f9694, 18->0x21f96d8; `br` site 0x21f9190; span 0x21f9194-0x21f9768 with 60 BL sites and 23 distinct targets. The span calls were rewritten against the fresh disassembly, not inherited from the census.

## Prior work (batch-21)

- Base: main HEAD `5b583264`, queue rev 2210, 2026-12-12.
- Worker: batch-21-verdict-worker. Independent review: independent-review-batch-21 (batch-20-24/review/review_batch-21.json, 2026-12-12); verdict **partial**.
- Review wording (verbatim from batch-20-24/review/review_batch-21.json): Partial: a single remaining blocker, 0x31df5c8 (computed jump + virtual dispatch + managed chains). Agrees with the adjudication (partial) on narrowed grounds — it is the only uncharacterized target left in this child. Stays pending.
- Worker verdict reason (verbatim from prior-batch-2x/020013bc/result.json): Partial: the exclusion is NOT verified — the census reachable graph covers only the static-init prologue, and the 19-state jump-table bodies (resolved in this run) call 23 distinct targets, 7 of them unidentified outside the QA neighbourhood (plus 13 unnamed QA-neighbourhood targets), with no metadata available to name them; T024/T025 are still pending and no driver is evidenced (RunGeneral() is a name only). The child stays pending, documented.
- Prior census: batch-20-24/review/_fresh21/020013bc.json; 55 reachable instructions, 10 call sites, 0 metadata_targets.
- Full prior package carried verbatim in `prior-batch-2x/020013bc/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work discrepancy (recorded, not corrected)

- The live queue record for this child still shows `attempts=[]` and `review=null`, although the prior package in `batch-20-24/batch-21/020013bc` exists and was independently reviewed (independent-review-batch-21). The work of batch-20/21/22 was never imported into the queue — the same discrepancy as lote 27. This package copies the prior verbatim and cites it; it does not modify the queue.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusion below. The scheduler unknown (U3) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Dependencies T022/T023/T024/T025 — the queue record for this child lists T022, T023, T024, T025 as dependencies; no T022–T025 record was examined in this run. Parent acceptance lists T024 and T025 as blockers. The final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.
- **U2** — Runtime-helper callee identities — the repeated BL targets in the 0x1b88xxx range (0x1b886e8, 0x1b8885c, 0x1b88694, 0x1b88970, 0x1b88980) are unidentified in every census of this batch: no metadata_targets name them. They are most plausibly il2cpp runtime helpers (class-init / cast / throw helpers, by position and by the static-init guard pattern that precedes them), but that is an inference, not a measurement.
- **U3** — Driver/scheduler — how (or whether) any code ever drives this enumerator: no StartCoroutine/StopCoroutine mention exists anywhere in the owner file, no caller of the start function is visible in the file, and the start function body is empty in Cpp2IL. No claim is made that this is a running Unity coroutine. Fix-up (DEF-BC-1, reviewer 1): the CFG-reachable tail block calls `UnityEngine.MonoBehaviour.StartCoroutine` at 0x21f9794 (target 0x3ccbf8c, token 0x0600075c) — the call site is now evidence in `calls[]`; U3 stays open because what is started is not established.
- **U4** — Lifecycle behaviour beyond the MoveNext window — entry/factory/ctor bytes, Dispose, Current getters and Reset have no census windows in this run (only the MoveNext inspection window exists); completion, error, cancel and yield semantics are therefore NOT certified. No semantic lifecycle contract is fabricated here.
- **U5** — Field values and effects — the .cs field offsets agree with the disassembly loads from the machine pointer (see owner_cs), but no field values, no yield values and no memory/callback/dependency effects were measured; the fields are names + offsets + types only.
- **U6** — State-body callee identities — the 5 unidentified targets outside the QA neighbourhood (0x28802a0, 0x2cf044c, 0x31df5c8, 0x32cd13c, 0x339a46c), the 2 unidentified UnityEngine-range targets (0x3ccab90, 0x3cd11cc) and the 13 QA-neighbourhood targets (0x21ef17c, 0x21ef36c, 0x21ef3fc, 0x21ef470, 0x21ef500, 0x21ef584, 0x21ef6f8, 0x21ef7fc, 0x21efb64, 0x21efbf4, 0x21efc4c, 0x21efd60, 0x21f0898) have no names: the census for this child carries 0 metadata_targets, and metadata_methods.jsonl + global-metadata.dat are 404 on main.
- **U7** — Jump-table provenance in the census — the census records the BR edge at 0x21f9190 with target null and unknown_control [], i.e. the census itself does not resolve the 19-state dispatch; the 19 state entries used here were resolved in this run from il2cpp_in/libil2cpp.so (.rodata halfword table at file offset 0xb5660a, first LOAD delta 0x0 per ELF program headers) and need independent review.
- **U8** — Loop/closure semantics — the machine carries a loop counter <i>5__2 (int) and a <>c__DisplayClass5_0 closure holding a LevelCharacter; how many iterations RunGeneralCoroutine performs, in what order it visits characters, and what the b__0/b__1 lambdas do is not measured (all bodies empty in Cpp2IL; only the MoveNext state bodies were disassembled).

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U9: global-coverage scope statement, not a blocker of this child — it states that this record covers exactly one machine and makes no claim about the other T026 children, events or closure candidates. The same exclusion was sustained by the batch-27 independent review for the equivalent id. The id stays documented in `prior_unknowns` and in `not_established`; only the blocking flag is withheld.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. The child stays pending in the queue.
