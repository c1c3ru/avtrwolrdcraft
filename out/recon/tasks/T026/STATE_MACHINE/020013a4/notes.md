# Notes — T026/STATE_MACHINE/020013a4

- Machine: `<DragAllSavedLevelItemsToTheirSavedPositions>d__40` — Reconcile lifecycle PWC.QA.Autoplay.QAAutoPlayLevel::<DragAllSavedLevelItemsToTheirSavedPositions>d__40
- Owner: `PWC.QA.Autoplay.QAAutoPlayLevel` (type_definition_index 5026, type_token 0x020013a4)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2405, fragment T026 rev 2339 (SHA `5b01cfee3a2f...`, counts 353/0/97/0/0/450). Drift note: revs 2396–2405 came from a "hash-review-187" that reopened 4 done children of T023/T024 (queue done 747→743); the T026 shard was NOT touched.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` — 56562 bytes, blob `55340d7858da`, verified against main (blob SHA recomputed from the downloaded bytes and matched against the GitHub API contents record; SHA-256 `e065409612cc...`).
- Machine class: lines 618-653. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public QAAutoPlayLevel <>4__this; //Field offset: 0x20`
- Iterator link: `[IteratorStateMachine(typeof(<DragAllSavedLevelItemsToTheirSavedPositions>d__40))]` at line 1702; declaring method (line 1703): `private IEnumerator DragAllSavedLevelItemsToTheirSavedPositions() { }`.
- MoveNext: line 639 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (404, verified 2026-12-21; local only).
- No `file_offset`, `calls[]` or crosscheck is claimed here: no disassembly was re-measured in this package, so there is no census delta to re-derive and nothing copied from a global delta. The prior census data is carried verbatim, never re-typed.

## Prior work (batch-20)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent re-review (`review/rereview_batch-20.json`): verdict **partial**; lote 20 final 13 accept / 7 partial / 0 reject — this child is one of the 7 partials. The batch-20-24 package was NOT sent to GitHub (`SEND_STOPPED_2026-12-12_batch20-24.md`), so the child is still pending in the queue with no attempts, as the shard states.
- Prior census: census reachable 154 instructions; bounded_flow_only, complete body not proven.
- Verdict reason, verbatim from `prior-batch-20/020013a4/result.json`: "Two MoveNext call targets cannot be accounted for: BL to 0x1914dc0 points at bytes that do not decode as ARM64 in the repo libil2cpp.so (identity unconfirmed), and the virtual-dispatch wrappers 0x290daa0/0x29fb0c8 invoke vtable slots (0x168, 0x38) whose ultimate callees depend on runtime type and cannot be named statically."
- Full prior package carried verbatim in `prior-batch-20/020013a4/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work check (batch-02/03/04, batch-25, batch-26)

- No executed work on this child in batch-02, batch-03 or batch-04: the id appears there only in queue-snapshot files (`tasks_main.json`, `queue_proposal/tasks_*.json`, review snapshots) — no child directory, no result/claim/notes.
- No work in batch-25 (no children directory) or batch-26 (children list does not include this id).
- The only prior executed work is batch-20, cited above.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U3) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.
- **U2** — All lifecycle behavior: entry, states, yields, completion, error, cancel, Dispose, Current, Reset, and any memory/callback/dependency effects; the inspection window is a bound, not a proven complete body.
- **U3** — Entry/driver — which QA code creates and drives this machine, on what timing, and what happens on stop/host destruction. The start function alone would not certify the coroutine even if it were measured.
- **U4** — Identity of the BL target 0x1914dc0: it lies in .text (IL2CPP runtime section, where no managed method has ever been observed — 3495/3495 resolved metadata_targets in local census files lie in the il2cpp section), but its bytes cannot be confirmed as a function in the available binary.
- **U5** — The ultimate virtual callees: they depend on the runtime type of the object the machine operates on and cannot be named statically — even with full metadata, a vtable slot is not a direct address.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U6: global-coverage scope statement, not a blocker of this child

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5)**. The child stays pending in the queue.
