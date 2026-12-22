# Notes — T026/STATE_MACHINE/02001388

- Machine: `<Init>d__7` — Reconcile lifecycle PWC.QA.Level.LevelQAManager::<Init>d__7
- Owner: `PWC.QA.Level.LevelQAManager` (type_definition_index 4998, type_token 0x02001388)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2405, fragment T026 rev 2339 (SHA `5b01cfee3a2f...`, counts 353/0/97/0/0/450). Drift note: revs 2396–2405 came from a "hash-review-187" that reopened 4 done children of T023/T024 (queue done 747→743); the T026 shard was NOT touched.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Level/LevelQAManager.cs` — 5115 bytes, blob `e198968fb35f`, verified against main (blob SHA recomputed from the downloaded bytes and matched against the GitHub API contents record; SHA-256 `2d78fe0c836b...`). Byte-identical to the batch-20 owner.cs (SHA-256 2d78fe0c836b...).
- Machine class: lines 56-104. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public LevelQAManager <>4__this; //Field offset: 0x20`
  - `private <>c__DisplayClass7_0 <>8__1; //Field offset: 0x28`
  - `private List<PDPrefab> <itemsPrefabs>5__2; //Field offset: 0x30`
  - `private List<Int32> <babiesIds>5__3; //Field offset: 0x38`
  - `private List<Int32> <ids>5__4; //Field offset: 0x40`
  - `private Bounds <bounds>5__5; //Field offset: 0x48`
  - `private int <charactersCount>5__6; //Field offset: 0x60`
  - `private Dictionary<LevelCharacter, Vector2> <charactersPositions>5__7; //Field offset: 0x68`
  - `private int <nextItemIndex>5__8; //Field offset: 0x70`
  - `private int <i>5__9; //Field offset: 0x74`
  - `private Enumerator<LevelCharacter> <>7__wrap9; //Field offset: 0x78`
  - `private LevelCharacter <character>5__11; //Field offset: 0x90`
- Iterator link: `[IteratorStateMachine(typeof(<Init>d__7))]` at line 165; declaring method (line 166): `private IEnumerator Init() { }`.
- MoveNext: line 90 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (404, verified 2026-12-21; local only).
- No `file_offset`, `calls[]` or crosscheck is claimed here: no disassembly was re-measured in this package, so there is no census delta to re-derive and nothing copied from a global delta. The prior census data is carried verbatim, never re-typed.

## Prior work (batch-20)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent re-review (`review/rereview_batch-20.json`): verdict **partial**; lote 20 final 13 accept / 7 partial / 0 reject — this child is one of the 7 partials. The batch-20-24 package was NOT sent to GitHub (`SEND_STOPPED_2026-12-12_batch20-24.md`), so the child is still pending in the queue with no attempts, as the shard states.
- Prior census: census reachable 235 of 1808 disassembled instructions; 64 call sites, 0 metadata_targets.
- Verdict reason, verbatim from `prior-batch-20/02001388/result.json`: "The exclusion review does NOT close. The census reachable set covers only the prologue (64 lazy class-init calls) and the state dispatch; the actual MoveNext body - 1307 instructions with 176 BL + 7 BLR call sites - lies outside the census reachable set because the census did not follow the indirect branch 'br x10' at 0x21ed530, and the census names ZERO call targets (0 metadata_targets in 64 calls). The owner .cs proves the machine shares game-system types and drives game behavior: its fields are List<PDPrefab>, List<Int32>, Bounds, Dictionary<LevelCharacter, Vector2>, Enumerator<LevelCharacter> and LevelCharacter, and its closures play animations, run actions on characters and spawn during gameplay (CallSpawnDuringGameplayIfPossible), while the owner offers SwitchHands/TryPutInHand(LevelCharacter, LevelItem, AvatarHandType). Check (c) of the central review FAILS on the .cs alone, and check (a) cannot be answered for the 259 unmeasured call sites. The child stays pending, documented, until the switch-case bodies are censused/named or the exclusion is re-scoped with evidence."
- Full prior package carried verbatim in `prior-batch-20/02001388/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work check (batch-02/03/04, batch-25, batch-26)

- No executed work on this child in batch-02, batch-03 or batch-04: the id appears there only in queue-snapshot files (`tasks_main.json`, `queue_proposal/tasks_*.json`, review snapshots) — no child directory, no result/claim/notes.
- No work in batch-25 (no children directory) or batch-26 (children list does not include this id).
- The only prior executed work is batch-20, cited above.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U7) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identities and namespaces of the 72 distinct call targets in the switch-case bodies (and the 7 delegate targets behind the BLR sites) - whether any is PWC game code (level/character/item systems) that the reimplementation needs.
- **U2** — How deep the machine's dependence on game systems runs: which level/character/item/spawn/animation systems the 10 switch states drive, and whether any of them is required by the reimplementation (i.e. whether the exclusion hides a required dependency even if no single call target is game code).
- **U3** — Ultimate import targets of the PLT stubs in this window, the identity of 0x1c4d150, and what the BLs to 0x1914dc0 / 0x1916ddc target.
- **U4** — Why the census reachability analysis omits the switch case bodies and the landing-pad blocks, and what the 10 switch states (state range 0-9, cmp w8, #9 at 0x21ed514) each do.
- **U5** — Dependency unknowns T022, T023, T024, T025 - the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. The exclusion review is bounded to this child's bytes and owner .cs; whatever T022-T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U6** — All lifecycle behavior: entry state, the 10 switch states and their yields, completion, error, cancel, Dispose, Current, Reset, the <>m__Finally1() behavior, and any memory/callback/dependency effects of this machine.
- **U7** — Entry/factory/ctor - how the Init coroutine is created and started (Awake? Start? another caller?), what initial state it starts in, and whether the QA manager runs on scene load in the shipped game. The start function alone does not certify the coroutine.
- **U8** — QA/game boundary - whether this QA manager runs in the shipped game (e.g. left enabled) or only in QA builds, and what happens to the live level if it is excluded from the reimplementation. No claim is made either way.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U9: global-coverage scope statement, not a blocker of this child

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. The child stays pending in the queue.
