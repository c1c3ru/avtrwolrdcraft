# Notes — T026/STATE_MACHINE/020013a7

- Machine: `<DragCharacterToClosestRestArea>d__17` — Reconcile lifecycle PWC.QA.Autoplay.QAAutoPlayLevel::<DragCharacterToClosestRestArea>d__17
- Owner: `PWC.QA.Autoplay.QAAutoPlayLevel` (type_definition_index 5029, type_token 0x020013a7)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `357deda8` (observed at download 2026-12-21 ~23:35), index rev 2405, T026 shard rev 2339 (SHA `5b01cfee3a2f...`, counts 353/0/97/0/0/450). Drift recorded by the coordinator: index revs 2396–2405 reopened 4 done children of T023/T024 (done 747→743); the T026 shard was not touched.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` — 56562 bytes, blob `55340d7858da50881db0d15865f39a12b64ce7c4`, verified against main@357deda8 (git blob SHA recomputed locally from the downloaded bytes; byte-identical to the prior owner.cs, SHA-256 `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`).
- Machine class: lines 736-772. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public LevelCharacter character; //Field offset: 0x20`
  - `public QAAutoPlayLevel <>4__this; //Field offset: 0x28`
- Iterator link: `[IteratorStateMachine(typeof(<DragCharacterToClosestRestArea>d__17))]` at line 1711; declaring method (line 1712): `private IEnumerator DragCharacterToClosestRestArea(LevelCharacter character) { }`.
- MoveNext: line 758 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).
- No mention of `StartCoroutine`/`StopCoroutine` anywhere in the file (grep: 0 occurrences, re-checked on the fresh download) — nothing shows how, or whether, the machine is driven.

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker; 404 on main, verified 2026-12-21).

## Prior work (batch-20, base main 5b583264, queue rev 2210, 2026-12-12)

- Verdict: **partial — hidden_dependency_proof NOT PROVEN.** Same unclassified callees as sibling 020013a6: MoveNext calls 0x25cb120, a substantial il2cpp-section method whose identity and purpose cannot be established without metadata_methods.jsonl, and 0x2eae6ec, a delegate-construction-like helper whose delegate type and purpose are likewise unestablished.
- Independent review (lotes 20–24, `batch-20-24-report.md` §2–3): this child is listed as Partial; final count 46 accept / 45 partial / 0 reject. Report partial reason: 0x25cb120, método gerenciado substancial sem identidade, P2.
- The prior package was copied verbatim into `prior-batch-20/020013a7/` (SHA-256 verified file by file against the source; see `result.json` > `prior_work.files`). Nothing was re-measured here.
- Prior `file_offset` (verbatim, not re-derived here): MoveNext vaddr 0x21f3fd8 → file_offset 0x21effd8; derivation recorded in the prior package: vaddr - 0x4000; delta re-derived from the R E LOAD program header of il2cpp_in/libil2cpp.so (offset 0x1910d6c, vaddr 0x1914d6c) and confirmed by every resolved metadata_target in this census (all delta 0x4000).
- Prior-work check in the other earlier lots: batch-02/03/04 and batch-25 hold no work package for this child — the short id appears there only inside queue snapshots / queue-proposal JSONs (listings, not work). No disassembly contract with an independent accept-partial verdict exists for this child outside batch-20.
- Queue-record discrepancy (read, not fixed): the live queue record (rev 2339) still lists `attempts=[]` and `review=null` for this child, although the batch-20 package above exists locally; the prior work was never imported into the queue. This package does not modify the queue.

## Blocking unknowns (verbatim from the prior result.json)

Per the lot-26 decision applied to lot 27, the blocker is recorded as a list (`blocking_unknowns[]`), not a single slot. The scheduler/driver unknown is registered as a blocker, not as a detail (lot-26 "scheduler as blocker" rule).

Fix-up revisor 2 (lote 27, 2026-12-22): U1, U2, U6 restaurado(s) em blocking_unknowns[] — estavam no result.json prévio verbatim e tinham sido retirados sem justificativa; nenhum id excluído.

Exclusão adjudicada (lote 27, 2026-12-22): U6 excluído de blocking_unknowns[] — global-coverage scope statement, not a blocker of this child (adjudicação da re-revisão do revisor 2; precedente: U9 no grupo C, trabalhador 3).

- **U1** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.
- **U2** — All lifecycle behavior: entry, states, yields, completion, error, cancel, Dispose, Current, Reset, and any memory/callback/dependency effects; the inspection window is a bound, not a proven complete body.
- **U3** — Entry/driver — which QA code creates and drives this machine, on what timing, and what happens on stop/host destruction. The start function alone would not certify the coroutine even if it were measured.
- **U4** — Identity and purpose of 0x25cb120 — which managed method it is, whether it is game, QA or Unity code, and what game logic (if any) it implements.
- **U5** — Delegate type and purpose of 0x2eae6ec — which delegate is constructed and what it will invoke.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U6: global-coverage scope statement, not a blocker of this child

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5)**. The child stays pending in the queue.
