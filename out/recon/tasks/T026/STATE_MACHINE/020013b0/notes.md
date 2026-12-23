# Notes — T026/STATE_MACHINE/020013b0

- Machine: `<DragVisibleLevelItemsToRandomDragActionConsumers>d__23` — Reconcile lifecycle PWC.QA.Autoplay.QAAutoPlayLevel::<DragVisibleLevelItemsToRandomDragActionConsumers>d__23
- Owner: `PWC.QA.Autoplay.QAAutoPlayLevel` (type_definition_index 5038, type_token 0x020013b0)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425 (main HEAD `eee8f52f507b`), fragment T026 rev 2289–2425 (SHA `54c246614c2f`, counts 353/0/97/0/0/450). No drift since the PR #299 merge.
- Proposed verdict in this package: **accept** (the independent review adjudicates; nothing here proposes done).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` — 56562 bytes, blob `55340d7858da`, verified against main (blob SHA recomputed from the downloaded bytes and matched against the GitHub API contents record; SHA-256 `e065409612cc`). Fresh SHA-256 matches the prior prior owner.cs file owner.cs (SHA-256 e065409612cc).
- Machine class: lines 1147-1188. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public Dictionary<MonoBehaviour, HashSet`1<ILevelConsumer>> usedConsumersForLevelItems; //Field offset: 0x20`
  - `public QAAutoPlayLevel <>4__this; //Field offset: 0x28`
  - `private <>c__DisplayClass23_0 <>8__1; //Field offset: 0x30`
  - `public int maxLevelItems; //Field offset: 0x38`
  - `private List<LevelItem> <levelItems>5__2; //Field offset: 0x40`
  - `private int <counter>5__3; //Field offset: 0x48`
  - `private Dictionary<LevelItem, ILevelConsumer> <itemsOnConsumerTries>5__4; //Field offset: 0x50`
- Iterator link: `[IteratorStateMachine(typeof(<DragVisibleLevelItemsToRandomDragActionConsumers>d__23))]` at line 1738; declaring method (line 1739): `private IEnumerator DragVisibleLevelItemsToRandomDragActionConsumers(int maxLevelItems = 5, Dictionary<MonoBehaviour, HashSet`1<ILevelConsumer>> usedConsumersForLevelItems = null) { }`.
- MoveNext: line 1174 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).
- `StartCoroutine` mentions in the owner file: 0; `StopCoroutine` mentions: 0 — nothing shows how, or whether, the machine is driven.

## Disassembly re-measurement (fresh, this run)

- Tool: capstone 5.0.7 (python, pip-installed system tool — not repo code). Input: `il2cpp_in/libil2cpp.so`, 74680624 bytes, SHA-256 `b63661fa60c2`, verified against the live queue input_refs.
- ELF deltas parsed from the program headers of the SHA-verified .so (p_vaddr - p_offset): executable LOAD delta 0x4000; first LOAD delta 0x0.
- Window 0x21f6798–0x21f74c0, 3368 bytes, SHA-256 `46c8b21af5ed`: bytes extracted from the fresh .so at file offset vaddr - 0x4000 match the census inspection SHA-256 exactly; the carried prior census.bin is byte-identical to the fresh window.
- Linear disassembly: 842 instructions; census reachable set: 842 instructions. Linear-only addresses (decoded but outside the census reachable graph): none.
- Edge counts, strict recount from the fresh disassembly: RET 1, fallthrough 831, taken 96. Every census instruction_edge was re-checked against capstone (site is a real instruction; fallthrough target is site+4; taken target is the capstone branch target; RET sites are ret). RET is named separately and never counted as taken; RET sites: 0x21f72dc.
- State dispatch (re-measured from the fresh disassembly):
  - `0x21f69f0 ldr w8, [x19, #0x10]`
  - `0x21f69f4 ldr x27, [x19, #0x28]`
  - `0x21f69f8 cmp w8, #1`
  - `0x21f69fc b.eq #0x21f6c4c`
  - `0x21f6a00 cbnz w8, #0x21f72b4`
  - Reading: state 0 falls through to the fresh-entry body; state==1 resumes at 0x21f6c4c; any other state branches to 0x21f72b4 (return-false epilogue).
- Calls: 138 total (134 BL, 4 BLR); 28 with a metadata-pinned file_offset, 106 with a derived-delta file_offset; 138 from the census reachable set, 0 from the jump-table span.
- file_offset: Re-derived from this child's own census metadata_targets: 28 targets agree on delta 0x4000 (vaddr - file_offset); MoveNext file_offset = vaddr - 0x4000. The delta was cross-checked against the ELF executable-segment delta parsed from the program headers of the SHA-verified libil2cpp.so.
- MoveNext: vaddr 0x21f6798, file_offset 0x21f2798.
- metadata_targets: 28 checked against the local `metadata_methods.jsonl` (SHA `7d6a73ceae5f`, 120,743 lines); all match verbatim (image, declaring_type, name, token, method_definition_index, parameter_count, vaddr, file_offset).

## Prior work (batch-21)

- Base: main HEAD `5b583264`, queue rev 2210, 2026-12-12.
- Worker: batch-21-verdict-worker. Independent review: independent-review-batch-21 (batch-20-24/review/review_batch-21.json, 2026-12-12); verdict **partial**.
- Review wording (verbatim from batch-20-24/review/review_batch-21.json): Partial: 4 unbound indirect calls plus an unclassified unnamed set. Agrees with the adjudication (partial). Stays pending.
- Worker verdict reason (verbatim from prior-batch-2x/020013b0/result.json): The measured MoveNext window (842 instructions, 3368 bytes) calls game-namespace code the reimplementation needs: 9 distinct game methods at 10 sites, including a mutating game call (PWC.Level.LevelItemOrientationHandler.SetOrientation at 0x21f6fd0) and shape/world queries (CShapes.CShape.UpdateTransformDataIfNeeded, PWC.GameShapeBase.GetWorldPosition, Area.GetWorldPosition, LevelCharacterInteractionHandler.GetAreaByType, LevelConsumerExtensionMethods.IsAlive, LevelUndroppableArea.SortedUndroppableAreas, LevelUtils.IsTouchingPointVisibleToUser x2). The machine also holds game-type fields (Dictionary<MonoBehaviour, HashSet<ILevelConsumer>>, List<LevelItem>, Dictionary<LevelItem, ILevelConsumer>, a <>c__DisplayClass23_0 closure) and performs 4 BLR indirect calls with statically unknown targets (vtable slot 0x138), plus 106 unnamed BL sites (28 distinct targets) that cannot be classified without metadata_methods.jsonl. Central checks (a) and (c) do not close, so hidden_dependency_proof is NOT PROVEN. No lifecycle contract is fabricated; the child stays pending, documented.
- Prior census: batch-20-24/batch-21/020013b0/census.json; 842 reachable instructions, 138 call sites, 28 metadata_targets.
- Full prior package carried verbatim in `prior-batch-2x/020013b0/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work discrepancy (recorded, not corrected)

- The live queue record for this child still shows `attempts=[]` and `review=null`, although the prior package in `batch-20-24/batch-21/020013b0` exists and was independently reviewed (independent-review-batch-21). The work of batch-20/21/22 was never imported into the queue — the same discrepancy as lote 27. This package copies the prior verbatim and cites it; it does not modify the queue.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusion below. The scheduler unknown (U4) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.
- **U2** — Identities of the 28 unnamed BL targets and the 4 BLR targets — which methods they are and whether any is game code.
- **U3** — All lifecycle behavior beyond the measured window: entry, states, yields, completion, error, cancel, Dispose, Current, Reset, and any memory/callback/dependency effects. No transition table is claimed.
- **U4** — Entry/factory/ctor — how the machine is created, what initial state it starts in, and whether any scheduler or caller ever drives it. The start function alone would not certify the coroutine even if it were measured.
- **U5** — Whether any of the game methods this machine calls (especially the mutating SetOrientation) is itself required-scope game logic whose only driver is this QA machine, and what each of those methods does (their own contracts live outside this child).
- **U6** — Field value semantics at runtime — which level items/consumers are collected, how the tries dictionary evolves, what the closure captures, and what the drag decisions depend on.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U7: global-coverage scope statement, not a blocker of this child — it states that this record covers exactly one machine and makes no claim about the other T026 children, events or closure candidates. The same exclusion was sustained by the batch-27 independent review for the equivalent id. The id stays documented in `prior_unknowns` and in `not_established`; only the blocking flag is withheld.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6)**. The child stays pending in the queue.
