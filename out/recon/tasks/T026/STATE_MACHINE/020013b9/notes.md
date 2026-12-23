# Notes — T026/STATE_MACHINE/020013b9

- Machine: `<PutItemsInCharactersHandsAndPlayCAAnimations>d__33` — Reconcile lifecycle PWC.QA.Autoplay.QAAutoPlayLevel::<PutItemsInCharactersHandsAndPlayCAAnimations>d__33
- Owner: `PWC.QA.Autoplay.QAAutoPlayLevel` (type_definition_index 5047, type_token 0x020013b9)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425 (main HEAD `eee8f52f507b`), fragment T026 rev 2289–2425 (SHA `54c246614c2f`, counts 353/0/97/0/0/450). No drift since the PR #299 merge.
- Proposed verdict in this package: **accept** (the independent review adjudicates; nothing here proposes done).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` — 56562 bytes, blob `55340d7858da`, verified against main (blob SHA recomputed from the downloaded bytes and matched against the GitHub API contents record; SHA-256 `e065409612cc`). Fresh SHA-256 matches the prior prior result.json owner_cs.sha256 (no .cs file carried in the prior dir) (SHA-256 e065409612cc).
- Machine class: lines 1465-1502. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public QAAutoPlayLevel <>4__this; //Field offset: 0x20`
  - `private List<LevelCharacter> <characters>5__2; //Field offset: 0x28`
  - `private List<LevelItem> <items>5__3; //Field offset: 0x30`
- Iterator link: `[IteratorStateMachine(typeof(<PutItemsInCharactersHandsAndPlayCAAnimations>d__33))]` at line 1795; declaring method (line 1796): `private IEnumerator PutItemsInCharactersHandsAndPlayCAAnimations() { }`.
- MoveNext: line 1488 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).
- `StartCoroutine` mentions in the owner file: 0; `StopCoroutine` mentions: 0 — nothing shows how, or whether, the machine is driven.

## Disassembly re-measurement (fresh, this run)

- Tool: capstone 5.0.7 (python, pip-installed system tool — not repo code). Input: `il2cpp_in/libil2cpp.so`, 74680624 bytes, SHA-256 `b63661fa60c2`, verified against the live queue input_refs.
- ELF deltas parsed from the program headers of the SHA-verified .so (p_vaddr - p_offset): executable LOAD delta 0x4000; first LOAD delta 0x0.
- Window 0x21f87f8–0x21f8d10, 1304 bytes, SHA-256 `2419bf5ad33e`: bytes extracted from the fresh .so at file offset vaddr - 0x4000 match the census inspection SHA-256 exactly; no prior census.bin was carried for this child, so the window was verified from the fresh .so alone.
- Linear disassembly: 326 instructions; census reachable set: 83 instructions. Linear-only addresses (decoded but outside the census reachable graph): 243 addresses in 2 range(s): 0x21f892c–0x21f8cf0, 0x21f8d0c.
- Edge counts, strict recount over the CFG-reachable set (window entry + resolved jump-table targets 0x21f892c/0x21f8bcc/0x21f8bfc/0x21f8c24) from the fresh disassembly: BR 1, RET 1, fallthrough 320, taken 27. Every CFG-reachable instruction_edge was re-checked against capstone (site is a real instruction; fallthrough target is site+4; taken target is the capstone branch target; RET sites are ret). RET is named separately and never counted as taken; RET sites: 0x21f8d08.
- State dispatch (re-measured from the fresh disassembly):
  - `0x21f8904 ldr w8, [x19, #0x10]`
  - `0x21f8908 cmp w8, #3`
  - `0x21f890c b.hi #0x21f8cf4`
  - `0x21f8910 ldr x20, [x19, #0x20]`
  - `0x21f8914 adrp x9, #0xb56000`
  - `0x21f8918 add x9, x9, #0x606`
  - `0x21f891c adr x10, #0x21f892c`
  - `0x21f8920 ldrb w11, [x9, x8]`
  - `0x21f8924 add x10, x10, x11, lsl #2`
  - `0x21f8928 br x10`
  - Reading: state 0 falls through to the fresh-entry body; state above the maximum branches to 0x21f8cf4 (return-false epilogue); the jump table selects the state body.
- Calls: 57 total (57 BL, 0 BLR); 0 with a metadata-pinned file_offset, 57 with a derived-delta file_offset; 19 from the census reachable set, 37 from the jump-table span, 1 from the shared tail block at 0x21f8d0c.
- file_offset: This child's census carries 0 metadata_targets, so no delta can be re-derived from its own census. Delta 0x4000 is the established text-segment delta, verified independently from the ELF executable-segment program headers of the SHA-verified libil2cpp.so (p_vaddr - p_offset); MoveNext file_offset = vaddr - 0x4000. Flagged explicitly as derived, not metadata-pinned.
- MoveNext: vaddr 0x21f87f8, file_offset 0x21f47f8.
- metadata_targets: this census carries 0, so there was nothing to cross-check; the local `metadata_methods.jsonl` itself was verified by SHA-256 (`7d6a73ceae5f`, 120,743 lines) against the live queue input_refs.
- Jump table (re-resolved from the fresh .so): vaddr 0xb56606, file offset 0xb56606 (first LOAD segment delta 0x0 (ELF program headers, il2cpp_in/libil2cpp.so)); entry size 1 byte(s); entries [0, 168, 180, 190]; base 0x21f892c; scale x4; targets 0->0x21f892c, 1->0x21f8bcc, 2->0x21f8bfc, 3->0x21f8c24; `br` site 0x21f8928; span 0x21f892c-0x21f8cf3 with 37 BL sites and 15 distinct targets. The span calls were rewritten against the fresh disassembly, not inherited from the census.

## Prior work (batch-21)

- Base: main HEAD `5b583264`, queue rev 2210, 2026-12-12.
- Worker: batch-21-verdict-worker. Independent review: independent-review-batch-21 (batch-20-24/review/review_batch-21.json, 2026-12-12); verdict **partial**.
- Review wording (verbatim from batch-20-24/review/review_batch-21.json): Partial: two uncharacterized managed chains in the jump-table bodies (0x2520358, 0x2cf1f90). Agrees with the adjudication (partial) on narrowed grounds. Stays pending.
- Worker verdict reason (verbatim from prior-batch-2x/020013b9/result.json): Partial: the exclusion is NOT verified — the census reachable graph covers only the static-init prologue, and the jump-table state bodies (resolved in this run) call 17 distinct targets, 8 of them unidentified outside the QA neighbourhood, with no metadata available to name them; one of them (0x21efe78) is the factory of sibling machine 020013b8, which demonstrably reaches PWC.Level game code; T024/T025 are still pending and no driver is evidenced. The child stays pending, documented.
- Prior census: batch-20-24/review/_fresh21/020013b9.json; 83 reachable instructions, 19 call sites, 0 metadata_targets.
- Full prior package carried verbatim in `prior-batch-2x/020013b9/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work discrepancy (recorded, not corrected)

- The live queue record for this child still shows `attempts=[]` and `review=null`, although the prior package in `batch-20-24/batch-21/020013b9` exists and was independently reviewed (independent-review-batch-21). The work of batch-20/21/22 was never imported into the queue — the same discrepancy as lote 27. This package copies the prior verbatim and cites it; it does not modify the queue.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusion below. The scheduler unknown (U3) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Dependencies T022/T023/T024/T025 — the queue record for this child lists T022, T023, T024, T025 as dependencies; no T022–T025 record was examined in this run. Parent acceptance lists T024 and T025 as blockers. The final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.
- **U2** — Runtime-helper callee identities — the repeated BL targets in the 0x1b88xxx range (0x1b886e8, 0x1b8885c, 0x1b88694, 0x1b88970, 0x1b88980) are unidentified in every census of this batch: no metadata_targets name them. They are most plausibly il2cpp runtime helpers (class-init / cast / throw helpers, by position and by the static-init guard pattern that precedes them), but that is an inference, not a measurement.
- **U3** — Driver/scheduler — how (or whether) any code ever drives this enumerator: no StartCoroutine/StopCoroutine mention exists anywhere in the owner file, no caller of the start function is visible in the file, and the start function body is empty in Cpp2IL. No claim is made that this is a running Unity coroutine.
- **U4** — Lifecycle behaviour beyond the MoveNext window — entry/factory/ctor bytes, Dispose, Current getters and Reset have no census windows in this run (only the MoveNext inspection window exists); completion, error, cancel and yield semantics are therefore NOT certified. No semantic lifecycle contract is fabricated here.
- **U5** — Field values and effects — the .cs field offsets agree with the disassembly loads from the machine pointer (see owner_cs), but no field values, no yield values and no memory/callback/dependency effects were measured; the fields are names + offsets + types only.
- **U6** — State-body callee identities — the 8 unidentified targets outside the QA neighbourhood (0x2eae6ec, 0x2b311e0, 0x2b31888, 0x251279c, 0x2515c10, 0x2520358, 0x2cf044c, 0x2cf1f90) and the 4 QA-neighbourhood targets (0x21ef3fc, 0x21efb58, 0x21efe78, 0x21effb8) have no names: the census for this child carries 0 metadata_targets, and metadata_methods.jsonl + global-metadata.dat are 404 on main. Only 0x21efe78 is named, by cross-reference to the sibling census files 020013ba.json / 020013bb.json (QAAutoPlayLevel.PutItemInCharacterHand).
- **U7** — Jump-table provenance in the census — the census records the BR edge at 0x21f8928 with target null and unknown_control [], i.e. the census itself does not resolve the state dispatch; the 4 state entries used here were resolved in this run from il2cpp_in/libil2cpp.so (.rodata byte table at file offset 0xb56606, first LOAD delta 0x0 per ELF program headers) and need independent review.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U8: global-coverage scope statement, not a blocker of this child — it states that this record covers exactly one machine and makes no claim about the other T026 children, events or closure candidates. The same exclusion was sustained by the batch-27 independent review for the equivalent id. The id stays documented in `prior_unknowns` and in `not_established`; only the blocking flag is withheld.

## Divergences (re-measurement vs prior)

- DIVERGENCE — jump-table span BL sites (span 0x21f892c-0x21f8cf3): prior 38, re-measured 37. The prior package is kept verbatim in `prior-batch-2x/`; the re-measured values are the ones used in this package's `calls[]`. Fix-up (DEF-B9-1, reviewer 1): the prior's 38th BL is the reachable tail BL at 0x21f8d0c (target 0x1b88980), re-scoped out of the span by the 0x21f8cf3 bound; it is now restored in this package's `calls[]`.
- DIVERGENCE — jump-table span distinct targets (span 0x21f892c-0x21f8cf3): prior ['0x1b88694', '0x1b886e8', '0x1b8885c', '0x1b88970', '0x1b88980', '0x21ef3fc', '0x21efb58', '0x21efe78', '0x21effb8', '0x251279c', '0x2515c10', '0x2520358', '0x2b311e0', '0x2b31888', '0x2cf044c', '0x2cf1f90', '0x2eae6ec'], re-measured ['0x1b88694', '0x1b8885c', '0x1b88970', '0x21ef3fc', '0x21efb58', '0x21efe78', '0x21effb8', '0x251279c', '0x2515c10', '0x2520358', '0x2b311e0', '0x2b31888', '0x2cf044c', '0x2cf1f90', '0x2eae6ec']. The prior package is kept verbatim in `prior-batch-2x/`; the re-measured values are the ones used in this package's `calls[]`.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7)**. The child stays pending in the queue.
