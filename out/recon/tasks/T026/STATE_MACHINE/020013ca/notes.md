# Notes — T026/STATE_MACHINE/020013ca

- Machine: `<DragGameObjectTo>d__12` — Reconcile lifecycle PWC.QA.Autoplay.QAAutoPlayUtils::<DragGameObjectTo>d__12
- Owner: `PWC.QA.Autoplay.QAAutoPlayUtils` (type_definition_index 5064, type_token 0x020013ca)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425 (main HEAD `eee8f52f507b`), fragment T026 rev 2289–2425 (SHA `54c246614c2f`, counts 353/0/97/0/0/450). No drift since the PR #299 merge.
- Proposed verdict in this package: **accept-partial** (the independent review adjudicates; nothing here proposes done).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayUtils.cs` — 12318 bytes, blob `476b6073a7de`, verified against main (blob SHA recomputed from the downloaded bytes and matched against the GitHub API contents record; SHA-256 `4736b274fb8f`). Fresh SHA-256 matches the prior prior owner.cs file QAAutoPlayUtils.cs (SHA-256 4736b274fb8f).
- Machine class: lines 150-188. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public GameObject gameObject; //Field offset: 0x20`
  - `public Vector2 destination; //Field offset: 0x28`
  - `public float durationInTarget; //Field offset: 0x30`
  - `private <>c__DisplayClass12_0 <>8__1; //Field offset: 0x38`
- Iterator link: `[IteratorStateMachine(typeof(<DragGameObjectTo>d__12))]` at line 394; declaring method (line 395): `public static IEnumerator DragGameObjectTo(GameObject gameObject, Vector2 destination, float durationInTarget = 0) { }`.
- MoveNext: line 174 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).
- `StartCoroutine` mentions in the owner file: 0; `StopCoroutine` mentions: 0 — nothing shows how, or whether, the machine is driven.

## Disassembly re-measurement (fresh, this run)

- Tool: capstone 5.0.7 (python, pip-installed system tool — not repo code). Input: `il2cpp_in/libil2cpp.so`, 74680624 bytes, SHA-256 `b63661fa60c2`, verified against the live queue input_refs.
- ELF deltas parsed from the program headers of the SHA-verified .so (p_vaddr - p_offset): executable LOAD delta 0x4000; first LOAD delta 0x0.
- Window 0x21fbc78–0x21fc4dc, 2148 bytes, SHA-256 `ab1fe151b46f`: bytes extracted from the fresh .so at file offset vaddr - 0x4000 match the census inspection SHA-256 exactly; the carried prior census.bin is byte-identical to the fresh window.
- Linear disassembly: 537 instructions; census reachable set: 537 instructions. Linear-only addresses (decoded but outside the census reachable graph): none.
- Edge counts, strict recount from the fresh disassembly: RET 1, fallthrough 532, taken 77. Every census instruction_edge was re-checked against capstone (site is a real instruction; fallthrough target is site+4; taken target is the capstone branch target; RET sites are ret). RET is named separately and never counted as taken; RET sites: 0x21fc07c.
- State dispatch (re-measured from the fresh disassembly):
  - `0x21fbd74 ldr w8, [x19, #0x10]`
  - `0x21fbd78 cmp w8, #2`
  - `0x21fbd7c b.eq #0x21fc010`
  - `0x21fbd80 cmp w8, #1`
  - `0x21fbd84 b.eq #0x21fc020`
  - `0x21fbd88 cbnz w8, #0x21fc060`
  - Reading: state 0 falls through to the fresh-entry body; state==2 resumes at 0x21fc010; state==1 resumes at 0x21fc020; any other state branches to 0x21fc060 (return-false epilogue).
- Calls: 85 total (85 BL, 0 BLR); 31 with a metadata-pinned file_offset, 54 with a derived-delta file_offset; 85 from the census reachable set, 0 from the jump-table span.
- file_offset: Re-derived from this child's own census metadata_targets: 31 targets agree on delta 0x4000 (vaddr - file_offset); MoveNext file_offset = vaddr - 0x4000. The delta was cross-checked against the ELF executable-segment delta parsed from the program headers of the SHA-verified libil2cpp.so.
- MoveNext: vaddr 0x21fbc78, file_offset 0x21f7c78.
- metadata_targets: 31 checked against the local `metadata_methods.jsonl` (SHA `7d6a73ceae5f`, 120,743 lines); all match verbatim (image, declaring_type, name, token, method_definition_index, parameter_count, vaddr, file_offset).

## Prior work (batch-22)

- Base: main HEAD `5b583264`, queue rev 2210, 2026-12-12.
- Worker: batch-22-verdict-worker. Independent review: independent reviewer (did not produce any lote-22 verdict); review of workers' verdicts from files on disk, not from their reports (batch-20-24/review/review_batch-22.json, 2026-12-12); verdict **partial**.
- Review wording (verbatim from batch-20-24/review/review_batch-22.json): 4 distinct direct BL targets remain uncharacterized after .so probes; the add/remove delegate subscription is an open scope question for the user.
- Worker verdict reason (verbatim from prior-batch-2x/020013ca/result.json): Exclusion reviewed as recorded, but hidden_dependency_proof is NOT PROVEN — and for this child the gap is concrete, not only procedural: the measured MoveNext directly calls PWC game code (DragDropItemBase add/remove_TryOverrideGetPointerPositionForDragAction, LeanTween.value/setOnUpdate/setOnComplete) and 7 further call sites are unidentified, so the recorded QA/automation exclusion cannot be certified to hide no required dependency. The trigger question is additionally unclosed (no caller enumerable without metadata_methods.jsonl, 404 on main). The child therefore stays pending, documented, with explicit unknowns.
- Prior census: batch-20-24/batch-22/020013ca/census.json; 537 reachable instructions, 85 call sites, 31 metadata_targets.
- Full prior package carried verbatim in `prior-batch-2x/020013ca/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- Independent-review refetch of the census, carried verbatim in `prior-batch-22-fresh22/020013ca/` (byte-identical to the review's re-fetch; files and SHA-256 in `result.json`, section `prior_work.review_refetch_files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work discrepancy (recorded, not corrected)

- The live queue record for this child still shows `attempts=[]` and `review=null`, although the prior package in `batch-20-24/batch-22/020013ca` exists and was independently reviewed (independent reviewer (did not produce any lote-22 verdict); review of workers' verdicts from files on disk, not from their reports). The work of batch-20/21/22 was never imported into the queue — the same discrepancy as lote 27. This package copies the prior verbatim and cites it; it does not modify the queue.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusion below. The scheduler unknown (U3) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Whether the inspection window is the complete MoveNext body. The window ends at the next metadata start, which is an inspection bound, not body-extent proof.
- **U2** — Transitive reach of the game-code callees: what DragDropItemBase's add/remove and the LeanTween calls do downstream, whether they touch further game systems (input, UI, level state), and whether any of that is required by the reimplementation scope. The direct calls already prove game-system coupling; the transitive extent is unmeasured.
- **U3** — Entry/factory/trigger: who calls DragGameObjectTo, whether the returned enumerator is ever driven as a Unity coroutine, on what timing, and what happens on stop/host destruction. The start function alone does not certify the coroutine.
- **U4** — Exact internals of all of these: the runtime helpers' roles are assumed from pattern and prior batches, not proven here; the six non-helper addresses (0x25cc588, 0x25751c8, 0x25256dc, 0x25cbf8c, 0x28837a8, 0x2b2b114) are entirely unidentified — any of them could be further game code, since the census gives them no metadata target.
- **U5** — The two .rodata float values (tween/distance parameters), the runtime contents of the closure (which DragDropItemBase, which camera), and the concrete targets of the delegates built for LeanTween (via BL 0x28837a8) and for the drag override.
- **U6** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. The exclusion review is likewise incomplete: it documents the recorded exclusion, it does not prove it hides no required dependency.
- **U7** — QA/autoplay boundary — whether anything in the game runs this machine at all, on what timing, what happens on stop/host destruction, and whether the drag/tween side effects it performs are part of the required game behavior or purely test scaffolding.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U8: global-coverage scope statement, not a blocker of this child — it states that this record covers exactly one machine and makes no claim about the other T026 children, events or closure candidates. The same exclusion was sustained by the batch-27 independent review for the equivalent id. The id stays documented in `prior_unknowns` and in `not_established`; only the blocking flag is withheld.

## Scope note (accept-partial, not accept)

- scope decision pending with the user (TryOverrideGetPointerPositionForDragAction subscription, review_batch-22.json section 6.4 open scope flag)
- The independent review's section 6.4 open scope flag applies: the add/remove subscription of `TryOverrideGetPointerPositionForDragAction` is a game->QA edge whose effect is game behaviour, not test-local state. The user decision is pending; this child is proposed accept-partial, not accept.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7)**. The child stays pending in the queue.
