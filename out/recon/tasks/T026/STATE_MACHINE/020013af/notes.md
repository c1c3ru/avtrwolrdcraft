# Notes — T026/STATE_MACHINE/020013af

- Machine: `<DragVisibleLevelItemsToRandomConsumers>d__24` — Reconcile lifecycle PWC.QA.Autoplay.QAAutoPlayLevel::<DragVisibleLevelItemsToRandomConsumers>d__24
- Owner: `PWC.QA.Autoplay.QAAutoPlayLevel` (type_definition_index 5037, type_token 0x020013af)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `357deda8` (observed at download 2026-12-21 ~23:35), index rev 2405, T026 shard rev 2339 (SHA `5b01cfee3a2f...`, counts 353/0/97/0/0/450). Drift recorded by the coordinator: index revs 2396–2405 reopened 4 done children of T023/T024 (done 747→743); the T026 shard was not touched.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` — 56562 bytes, blob `55340d7858da50881db0d15865f39a12b64ce7c4`, verified against main@357deda8 (git blob SHA recomputed locally from the downloaded bytes; byte-identical to the prior owner.cs, SHA-256 `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`).
- Machine class: lines 1058-1101. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public QAAutoPlayLevel <>4__this; //Field offset: 0x20`
  - `public Predicate<ILevelConsumer> consumerCondition; //Field offset: 0x28`
  - `public int maxLevelItems; //Field offset: 0x30`
  - `private List<LevelItem> <levelItems>5__2; //Field offset: 0x38`
  - `private List<ILevelConsumer> <consumers>5__3; //Field offset: 0x40`
  - `private int <counter>5__4; //Field offset: 0x48`
  - `private Dictionary<ILevelConsumer, Int32> <usedConsumersCounters>5__5; //Field offset: 0x50`
  - `private ILevelConsumer <consumer>5__6; //Field offset: 0x58`
  - `private int <i>5__7; //Field offset: 0x60`
- Iterator link: `[IteratorStateMachine(typeof(<DragVisibleLevelItemsToRandomConsumers>d__24))]` at line 1735; declaring method (line 1736): `private IEnumerator DragVisibleLevelItemsToRandomConsumers(int maxLevelItems = 5, Predicate<ILevelConsumer> consumerCondition = null) { }`.
- MoveNext: line 1087 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).
- No mention of `StartCoroutine`/`StopCoroutine` anywhere in the file (grep: 0 occurrences, re-checked on the fresh download) — nothing shows how, or whether, the machine is driven.

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker; 404 on main, verified 2026-12-21).

## Prior work (batch-21, base main 5b583264, queue rev 2210, 2026-12-12)

- Verdict: **partial — hidden_dependency_proof NOT PROVEN.** The measured MoveNext window (1053 instructions, 4212 bytes) calls game-namespace code the reimplementation needs: 14 distinct PWC.Level/Area/Bounds1D methods at 20 sites (IsAlive, CanEatOrDrink, GetRandomPositionForItem, PerformBasicTests, GetAreaByType, TryGetClothingArea, HasLevelItemsOnSelf, IsTouchingPointVisibleToUser x5, SortedUndroppableAreas, GetCategoryType, GetLevelClothingType, UpdateBoneData, GetWorldPosition). The machine also holds game-type fields (List<LevelItem>, List<ILevelConsumer>, Dictionary<ILevelConsumer, Int32>, ILevelConsumer, Predicate<ILevelConsumer>) and performs 6 BLR indirect calls with statically unknown targets (vtable slots and a Predicate<ILevelConsumer> delegate invoke), plus 90 unnamed BL sites (21 distinct targets) that cannot be classified without metadata_methods.jsonl. Central check (a) does not close and check (c) does not close, so hidden_dependency_proof is NOT PROVEN. No lifecycle contract is fabricated; the child stays pending, documented.
- Independent review (lotes 20–24, `batch-20-24-report.md` §2–3): this child is listed as Partial; final count 46 accept / 45 partial / 0 reject. Report partial reason: 6 chamadas indiretas sem limite.
- The prior package was copied verbatim into `prior-batch-21/020013af/` (SHA-256 verified file by file against the source; see `result.json` > `prior_work.files`). Nothing was re-measured here.
- Prior `file_offset` (verbatim, not re-derived here): MoveNext vaddr 0x21f5594 → file_offset 0x21f1594; derivation recorded in the prior package: child's own census metadata_targets (all agree).
- Prior-work check in the other earlier lots: batch-02/03/04 and batch-25 hold no work package for this child — the short id appears there only inside queue snapshots / queue-proposal JSONs (listings, not work). No disassembly contract with an independent accept-partial verdict exists for this child outside batch-21.
- Queue-record discrepancy (read, not fixed): the live queue record (rev 2339) still lists `attempts=[]` and `review=null` for this child, although the batch-21 package above exists locally; the prior work was never imported into the queue. This package does not modify the queue.

## Blocking unknowns (verbatim from the prior result.json)

Per the lot-26 decision applied to lot 27, the blocker is recorded as a list (`blocking_unknowns[]`), not a single slot. The scheduler/driver unknown is registered as a blocker, not as a detail (lot-26 "scheduler as blocker" rule).

Fix-up revisor 2 (lote 27, 2026-12-22): U1, U3, U6, U7 restaurado(s) em blocking_unknowns[] — estavam no result.json prévio verbatim e tinham sido retirados sem justificativa; nenhum id excluído.

Exclusão adjudicada (lote 27, 2026-12-22): U7 excluído de blocking_unknowns[] — global-coverage scope statement, not a blocker of this child (adjudicação da re-revisão do revisor 2; precedente: U9 no grupo C, trabalhador 3).

- **U1** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.
- **U2** — Identities of the 21 unnamed BL targets and the 6 BLR targets — which methods they are, whether any is game code, and what the delegate invoked at 0x21f624c (consumerCondition Predicate<ILevelConsumer>) resolves to at runtime.
- **U3** — All lifecycle behavior beyond the measured window: entry, states, yields, completion, error, cancel, Dispose, Current, Reset, and any memory/callback/dependency effects. No transition table is claimed.
- **U4** — Entry/factory/ctor — how the machine is created, what initial state it starts in, and whether any scheduler or caller ever drives it. The start function alone would not certify the coroutine even if it were measured.
- **U5** — Whether any of the game methods this machine calls is itself required-scope game logic whose only driver is this QA machine, and what each of those methods does (their own contracts live outside this child).
- **U6** — Field value semantics at runtime — which level items/consumers are collected, how the used-consumers counters evolve, and what the drag decisions depend on.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U7: global-coverage scope statement, not a blocker of this child

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6)**. The child stays pending in the queue.
