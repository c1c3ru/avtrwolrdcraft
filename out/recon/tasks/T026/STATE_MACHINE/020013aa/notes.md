# Notes — T026/STATE_MACHINE/020013aa

- Machine: `<DragLevelItemTo>d__47` — Reconcile lifecycle PWC.QA.Autoplay.QAAutoPlayLevel::<DragLevelItemTo>d__47
- Owner: `PWC.QA.Autoplay.QAAutoPlayLevel` (type_definition_index 5032, type_token 0x020013aa)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `357deda8` (observed at download 2026-12-21 ~23:35), index rev 2405, T026 shard rev 2339 (SHA `5b01cfee3a2f...`, counts 353/0/97/0/0/450). Drift recorded by the coordinator: index revs 2396–2405 reopened 4 done children of T023/T024 (done 747→743); the T026 shard was not touched.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` — 56562 bytes, blob `55340d7858da50881db0d15865f39a12b64ce7c4`, verified against main@357deda8 (git blob SHA recomputed locally from the downloaded bytes; byte-identical to the prior owner.cs, SHA-256 `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`).
- Machine class: lines 855-894. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public LevelItem levelItem; //Field offset: 0x20`
  - `public QAAutoPlayLevel <>4__this; //Field offset: 0x28`
  - `public Vector2 position; //Field offset: 0x30`
  - `public float durationInTarget; //Field offset: 0x38`
  - `private <>c__DisplayClass47_0 <>8__1; //Field offset: 0x40`
- Iterator link: `[IteratorStateMachine(typeof(<DragLevelItemTo>d__47))]` at line 1720; declaring method (line 1721): `private IEnumerator DragLevelItemTo(LevelItem levelItem, Vector2 position, float durationInTarget = 0) { }`.
- MoveNext: line 880 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).
- No mention of `StartCoroutine`/`StopCoroutine` anywhere in the file (grep: 0 occurrences, re-checked on the fresh download) — nothing shows how, or whether, the machine is driven.

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker; 404 on main, verified 2026-12-21).

## Prior work (batch-21, base main 5b583264, queue rev 2210, 2026-12-12)

- Verdict: **partial — hidden_dependency_proof NOT PROVEN.** Hidden-dependency proof does not close: the census reachable set names no callee at all (all BL targets unresolved) and the jump-table state bodies add further unnamed callees; no caller/driver is visible in the owner file; and T024/T025 are unresolved blockers. The recorded QA/automation/lobby exclusion is documented, not verified. Child stays pending.
- Independent review (lotes 20–24, `batch-20-24-report.md` §2–3): this child is listed as Partial; final count 46 accept / 45 partial / 0 reject. Report partial reason: 0x339e360 e resolvers de interface sem caracterizar.
- The prior package was copied verbatim into `prior-batch-21/020013aa/` (SHA-256 verified file by file against the source; see `result.json` > `prior_work.files`). Nothing was re-measured here.
- Prior `file_offset` (verbatim, not re-derived here): delta 0x4000; methods_move_file_offset 0x21f0608 (vaddr 0x21f4608 minus delta 0x4000). Basis as recorded in the prior package (flag preserved): No metadata_targets in this child's census (0 resolved calls), so no delta can be derived from this child. The 0x4000 delta is taken from the batch: siblings 020013a9, 020013ab and 020013ac each re-derive 0x4000 unanimously from their own census metadata_targets, and the ELF program headers of il2cpp_in/libil2cpp.so (read in this run: RX segment off 0x1910d6c, vaddr 0x1914d6c) show vaddr minus file_offset = 0x4000 for code. All file_offset values for this child are therefore batch-derived, NOT this-child-derived, and are flagged as such..
- Prior-work check in the other earlier lots: batch-02/03/04 and batch-25 hold no work package for this child — the short id appears there only inside queue snapshots / queue-proposal JSONs (listings, not work). No disassembly contract with an independent accept-partial verdict exists for this child outside batch-21.
- Queue-record discrepancy (read, not fixed): the live queue record (rev 2339) still lists `attempts=[]` and `review=null` for this child, although the batch-21 package above exists locally; the prior work was never imported into the queue. This package does not modify the queue.

## Blocking unknowns (verbatim from the prior result.json)

Per the lot-26 decision applied to lot 27, the blocker is recorded as a list (`blocking_unknowns[]`), not a single slot. The scheduler/driver unknown is registered as a blocker, not as a detail (lot-26 "scheduler as blocker" rule).

Fix-up revisor 2 (lote 27, 2026-12-22): U4, U5, U6, U7 restaurado(s) em blocking_unknowns[] — estavam no result.json prévio verbatim e tinham sido retirados sem justificativa; nenhum id excluído.

Exclusão adjudicada (lote 27, 2026-12-22): U7 excluído de blocking_unknowns[] — global-coverage scope statement, not a blocker of this child (adjudicação da re-revisão do revisor 2; precedente: U9 no grupo C, trabalhador 3).

- **U1** — Identity of all unresolved BL targets: the 9 census sites (all 0x1b886e8) plus the 25 extra sites found by linear disassembly beyond the census reachable set — 15 distinct targets (0x1b886e8, 0x1b88694, 0x1b8885c, 0x1b88970, 0x1b88980, 0x21f0ac8, 0x21f0b60, 0x339a46c, 0x3ccb8d8, 0x3ccab90, 0x28802a0, 0x229e510, 0x22e8320, 0x339e360, 0x2b2b114). Whether any of them reaches game code is unestablished. Two addresses coincide with resolved targets in sibling censuses (0x339a46c, 0x3ccb8d8) but that is not a metadata pin for this child.
- **U2** — Jump-table state-body semantics and the coroutines.jsonl callee_count: the census reachable set excludes the four state bodies, so their semantics are only what this run's linear disassembly + jump-table resolution shows (flow_observed), with no census pin; and callee_count 4 in coroutines.jsonl (line 243) is not reproducible from any count derived here.
- **U3** — Trigger/activation — who calls the private DragLevelItemTo factory besides the native calls from siblings 020013a9 (site 0x21f4568) and 020013ab (site 0x21f4ab8), what passes the LevelItem/position/duration arguments, and how (or whether) the returned enumerator is driven as a coroutine. No StartCoroutine call and no .cs caller is visible in the owner file.
- **U4** — All lifecycle behaviour beyond the measured window: entry/factory/ctor bytes, full state/yield set in semantic terms, completion, error, cancel, Dispose, Current, Reset, and any memory/callback/dependency effects. The window is bounded (892 bytes, complete_body_proven false) and the BL at 0x21f4980 is the last instruction, its fallthrough exiting the window.
- **U5** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this verdict.
- **U6** — QA/autoplay boundary — whether anything in the game runs this machine at all, on what timing, and what happens on stop/host destruction. No claim is made that it is a running Unity coroutine. Two QA siblings do call its factory natively, which shows QA-internal driving, not game driving.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U7: global-coverage scope statement, not a blocker of this child

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6)**. The child stays pending in the queue.
