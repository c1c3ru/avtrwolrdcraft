# Notes — T026/STATE_MACHINE/0200139f

- Machine: `<ClickOnRandomCAAnimationUIItem>d__16` — Reconcile lifecycle PWC.QA.Autoplay.QAAutoPlayLevel::<ClickOnRandomCAAnimationUIItem>d__16
- Owner: `PWC.QA.Autoplay.QAAutoPlayLevel` (type_definition_index 5021, type_token 0x0200139f)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2405, fragment T026 rev 2339 (SHA `5b01cfee3a2f...`, counts 353/0/97/0/0/450). Drift note: revs 2396–2405 came from a "hash-review-187" that reopened 4 done children of T023/T024 (queue done 747→743); the T026 shard was NOT touched.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` — 56562 bytes, blob `55340d7858da`, verified against main (blob SHA recomputed from the downloaded bytes and matched against the GitHub API contents record; SHA-256 `e065409612cc...`).
- Machine class: lines 420-459. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public QAAutoPlayLevel <>4__this; //Field offset: 0x20`
  - `private LevelContextualAnimationMenu <menu>5__2; //Field offset: 0x28`
  - `private float <safeTimer>5__3; //Field offset: 0x30`
  - `private LevelContextualAnimationItem[] <animationItems>5__4; //Field offset: 0x38`
  - `private float <timeToWait>5__5; //Field offset: 0x40`
- Iterator link: `[IteratorStateMachine(typeof(<ClickOnRandomCAAnimationUIItem>d__16))]` at line 1687; declaring method (line 1688): `private IEnumerator ClickOnRandomCAAnimationUIItem() { }`.
- MoveNext: line 445 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (404, verified 2026-12-21; local only).
- No `file_offset`, `calls[]` or crosscheck is claimed here: no disassembly was re-measured in this package, so there is no census delta to re-derive and nothing copied from a global delta. The prior census data is carried verbatim, never re-typed.

## Prior work (batch-20)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent re-review (`review/rereview_batch-20.json`): verdict **partial**; lote 20 final 13 accept / 7 partial / 0 reject — this child is one of the 7 partials. The batch-20-24 package was NOT sent to GitHub (`SEND_STOPPED_2026-12-12_batch20-24.md`), so the child is still pending in the queue with no attempts, as the shard states.
- Prior census: census reachable 37 of 178 linear instructions; jump-table BR unresolved.
- Verdict reason, verbatim from `prior-batch-20/0200139f/result.json`: "Census graph covers only 37 of 178 linear instructions; state dispatch is an unresolved jump-table BR and the linear window holds 25 BLs to 13 distinct targets, of which only 2 are resolvable (UnityEngine.Object.op_Equality, QAAutoPlayLevel::Click); the machine holds game-type fields (LevelContextualAnimationMenu, LevelContextualAnimationItem[]); no caller/StartCoroutine is visible; metadata_methods.jsonl is absent (404)."
- Full prior package carried verbatim in `prior-batch-20/0200139f/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work check (batch-02/03/04, batch-25, batch-26)

- No executed work on this child in batch-02, batch-03 or batch-04: the id appears there only in queue-snapshot files (`tasks_main.json`, `queue_proposal/tasks_*.json`, review snapshots) — no child directory, no result/claim/notes.
- No work in batch-25 (no children directory) or batch-26 (children list does not include this id).
- The only prior executed work is batch-20, cited above.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U5) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — MoveNext body coverage — reachable 37 of 178 linear instructions; state dispatch via unresolved jump-table BR.
- **U2** — Unresolved BL targets: 0x1b88694, 0x1b886e8, 0x1b8885c, 0x1b88970, 0x1b88980, 0x213654c, 0x21f090c, 0x25cb0d0, 0x25cb4f8, 0x3cd11cc, 0x3cd1b3c (23 of 25 BL sites).
- **U3** — Jump-table dispatch — state-to-handler mapping is not proven.
- **U4** — All lifecycle semantics: entry states, yields, completion, error, cancel, Dispose, Current, Reset, memory/callback/dependency effects, temporal boundaries. No semantic contract is fabricated.
- **U5** — Entry/factory/ctor — how the machine is created, its initial state, and whether any scheduler or caller ever drives it. The start function alone does NOT certify the coroutine.
- **U6** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled and T025 is partial (parent acceptance blockers).
- **U7** — QA/autoplay boundary — whether anything in the game runs this machine at all, on what timing, and what happens on stop/host destruction. Game-type fields are present: LevelContextualAnimationMenu <menu>5__2; LevelContextualAnimationItem[] <animationItems>5__4. No claim is made that it is a running Unity coroutine.
- **U8** — Field layout beyond the Cpp2IL offsets shown (all offsets are shown recovered in this file, but no values were measured) and, where present, closure-class contents (DisplayClass) and their captured variables.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U9: global-coverage scope statement, not a blocker of this child

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. The child stays pending in the queue.
