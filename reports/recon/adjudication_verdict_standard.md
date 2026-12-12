# Adjudication of the Verdict Standard — T026 batches 20–24

**Adjudicator:** independent (not a worker or a reviewer of any of batches 20–24).
**Date:** 2026-12-12.
**Scope:** the 91 `excluded_reimplementation_scope_only` children of `T026/STATE_MACHINE`
(`batch-{20,21,22,23,24}`), whose workers applied two different verdict standards.
**Outputs:** this document + `adjudication_reclassification.json` (one row per child).
**No worker file was modified. No GitHub write. No code of the repo was executed.
`~/workspace/avtrwolrdcraft` was not touched (not even `git status`).**

## 0. Bottom line (read this first)

- **The merged precedent tolerates the bounded standard and refutes the strict one.**
  The only merged exclusion record, `020013cf`, was accepted as done with
  `hidden_dependency_proof: NOT PROVEN`, 8 open unknowns (including "no caller of
  WaitForObjects is visible" and "T022–T025 not examined"), `semantic_completion=false`
  and `can_accept_machine=false`. A strict standard ("any open check → partial")
  applied retroactively would reject the merged precedent itself.
- **The unique standard fixed here is the bounded / directionality standard (§4).**
  It requires: (P1) every *named* callee classified, with any game-namespace callee
  being a **QA→game** call (the QA machine consumes the game; the game does not
  depend on the machine); (P2) every *unnamed* target characterized as non-game by
  address range, disassembly shape/probe, one-level-deep disassembly, or a pinned
  cross-record characterization of the same address; (P3) no unbound indirect call
  (BLR / virtual dispatch / caller-supplied delegate whose concrete target is
  unknown); (P4) trigger confined to QA, or absence of a visible caller recorded as
  the 020013cf-class U7 unknown; (P5) a complete review inventory of the measured
  window (no hidden state bodies); (P6) no fabricated lifecycle; parent-T026
  acceptance not claimed.
- **Reclassification: worker 25 accept / 66 partial → adjudicated 42 accept / 49 partial.
  17 partials rise to accept; 0 accepts fall to partial.** Every one of the 25
  worker accepts stands. The 49 that stay partial do so on evidence grounds
  (uncharacterized callees, unbound indirect calls, incomplete review), not on scope.
- **No child carries positive evidence *against* the exclusion in the directionality
  sense** — no game→QA edge carrying required logic, no required game logic owned by
  the machine, no machine-as-only-path to a required callee. **No child therefore
  requires a scope re-decision (disposition change) on current evidence.** One open
  scope question is flagged (§6.4) for the user to decide: the event-subscription in
  `020013ca` (the game invokes a QA override delegate at runtime).
- **What "accept" means here is bounded.** Following the pilot review of `020013cf`:
  an accepted record is "a documented review of the recorded exclusion, not
  verification of the exclusion". None of the 42 accepted records proves the
  exclusion for the parent T026; the parent-level verdict only closes when the
  required set is known (pilot review; `execution_plan.md`: excluded batches last
  for exactly this reason). The queue note on `020013cf` already says it:
  "accepted as a documented record of the scope exclusion, NOT as verification of it".

## 1. What the merged work actually tolerates (measured, not claimed)

Base: main HEAD `5b583264`, `tasks.json` revision 2210, 4,567,858 bytes,
SHA-256 `c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd`
(local copy `~/workspace/avtrwolrdcraft-t026/batch-20-24/tasks_main.json`).
PR #204 (batch 3) is still open, not merged.

### 1.1 The only merged exclusion precedent: `020013cf` (pilot, done)

`result.json` re-downloaded from `raw.githubusercontent.com/c1c3ru/avtrwolrdcraft`
(main) in this round; SHA-256 `eb9cf3ddff8096db4c8e32c3d71d42497f9106db55efefdff3bbd3d23008ef63`
(matches `evidence_refs` in `tasks_main.json`).

- `scope_exclusion_reviewed.hidden_dependency_proof`:
  **"NOT PROVEN in this run… recorded as unknown U6. The exclusion is documented,
  not verified."**
- `semantic_completion: false`, `can_accept_machine: false`, acceptance documented as
  **"SLOT DOCUMENTATION ONLY"**.
- **8 unknowns, all open at merge time**, including:
  - **U6 — T022–T025 not examined** (the required set is unknown);
  - **U7 — "no caller of WaitForObjects is visible in the local inputs"**;
  - **U2 — generic target unresolved** (identity of a callee unknown).
- **The start function `WaitForObjects(Action<T[]> onComplete)` is `public static`**
  (owner `.cs`, lines 431–432). So the merged precedent covers exactly the case
  that strict workers treated as a blocker: **public start + no caller visible →
  unknown documented, not a block.**
- Pilot review (`pilot-results/review/review_pilot_t026.json`), verdict `accept`:
  "Accepting the record as a documented review of the recorded exclusion, not as
  verification of the exclusion. The parent must not treat this as proof that no
  required dependency is hidden; that proof requires the required set to be known
  (execution_plan.md: excluded batches last for exactly this reason)."

### 1.2 `0200019d` (done on main, measured in the batch-3 adjudication)

- `semantic_completion: false`, `complete_body_proven: false` in every window,
  **11 open unknowns** including Dispose / factory / `.ctor` / `Current` / `Reset`
  unmeasured and T022–T025 open (U9).
- The batch-3 adjudication (`batch-03/review/adjudication_done_standard_sb12.md`)
  already refuted the strict rule "Dispose/factory unmeasured + open unknowns →
  never accept" **by measurement** on this record. The same method is used here.

### 1.3 The acceptance text in the specs (identical in all 91)

> "For required lifecycle certification: entry and all states/yields,
> completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects
> and temporal boundaries explained with pinned bytes and independent review.
> **For an excluded candidate, review only the existing scope exclusion and prove no
> required dependency is hidden; do not fabricate a semantic lifecycle contract.**"

The lifecycle half does not apply to excluded candidates; the exclusion half is the
test — and §2/§3 below decide what "prove no required dependency is hidden" can
mean given what the merged work tolerates.

### 1.4 What the merged work tolerates and does not tolerate

| Tolerated (present in merged dones) | Not tolerated (no merged done shows it) |
|---|---|
| `hidden_dependency_proof: NOT PROVEN` recorded as unknown | A *claim* of proof with no evidence behind it |
| Open unknowns of every class found in these 91 records (U2 identity, U4 callee internals, U7 no caller, U6/U9 T022–T025 open) | A callee set that was never inventoried (bodies hidden behind an unresolved jump table, census covering only the prologue) |
| `semantic_completion: false`, `complete_body_proven: false`, lifecycle unmeasured | A fabricated lifecycle contract |
| Public start with no caller visible | An indirect call whose concrete target is supplied by the caller and never identified |
| Named callees reaching game code (see §3) | An uncharacterized substantial managed method in the Assembly-CSharp range whose identity/purpose is unestablished |

## 2. The conflict, mapped

I read all 91 `result.json` files (`scope_exclusion_reviewed`, `hidden_dependency_proof`,
`acceptance_gate_assessment`, `unknowns`, `calls[]` with `family`/`metadata_target`) and
classified the standard each worker applied. The coordinator's count is confirmed:
**25 `accept_exclusion_record` / 66 `partial`.**

Two standards were in play:

- **(a) STRICT** — any check left open → `NOT PROVEN` → `partial`. Under it, check (b)
  (enumerate the caller) **never closes** without `metadata_methods.jsonl`, so every
  public-start machine is partial forever; any named callee reaching game code is
  evidence against the exclusion; any unnamed target without a name is a gap.
  Batches 22 and 24 are entirely strict (0 accepts each). Batch 23's worker is
  mostly strict but accepted 9; batch 20 is mostly bounded; batch 21 is mixed.
- **(b) BOUNDED / DIRECTIONALITY** — `PROVEN` when no *named* callee reaches game
  code **as a required dependency** (QA→game: the machine consumes the game, the game
  does not depend on the machine), unnamed targets are characterized as runtime
  stubs/wrappers, the trigger is confined to the QA class, and unknowns are explicit.
  Batches 20/21 accepted on this reading; batch 23's `02001402/03/04/08/09/0a/0b/0c/0d`
  are bounded accepts.

Direct inconsistencies (each resolved in §6):

| Pair | Conflict |
|---|---|
| `02001402/03/04/08` (accept; WindowManager/StoreManager/UGCManager/ToggleEditMode named) vs `020013f8/f9`, `020013e2`, `02001416` (partial; same callees) | Same named callees, opposite verdicts |
| `020013b3` (accept; `GetCameraBounds`) vs `020013cb` (partial; `PWCUtils.GetCameraBounds`) | Same callee, opposite verdicts |
| `020013b5` (accept; `TweenToXPosition`) vs `0200140f` (partial; `TweenToXPosition`) | Same callee, opposite verdicts |
| `020013a9/ab` (partial under strict; worker notes they would be accept under bounded) vs `020013ae` (accept bounded) | Worker self-flags the standard split |
| `020013b6/b7` (accept; thin QA→QA delegation wrappers) vs `0200141e/1f` (partial under strict because (b) never closes) | (b) as the only open check |
| `020000dc–df` (accept bounded; LobbyHelloWorld demo chain, SDKs/Unity only) vs the strict standard | Strict reading would reject them |

## 3. Directionality: what "hidden required dependency" means

The key question is: is a callee the machine *calls* (QA→game) the same thing as a
dependency the *reimplementation requires* (game→machine)? The answer measured from
the corpus is **no**, for three reasons, each with evidence.

1. **The reimplementation needs a game callee iff the *game* needs it.**
   Whether `WindowManager`, `StoreManager`, `PWCUtils` or `CameraMovementClampper`
   must be reimplemented is decided by the game's own call graph (T024/T025), not by
   a QA machine calling it. The QA machine is a consumer. Excluding it hides nothing
   about the callee, which exists independently under its own owning type.
   Evidence in the records themselves: check (a) of `020013b3` — "excluding the
   caller hides nothing about the callee, which exists independently under its own
   owning type"; `02001402` — "WindowManager stays in required scope independently".
2. **Positive evidence against an exclusion would look like the reverse edge.**
   It would be: a game→QA edge (the game invokes QA code at runtime), required game
   logic *owned* by the machine, or the machine as the only path to a required
   callee. **None of the 91 records evidences any of these** (§6.4 lists the two
   cases that come closest and why they do not qualify, and the one open question).
3. **The strict reading collapses the exclusion test into the lifecycle test.**
   It demands full identification of every callee and every caller — i.e. the
   lifecycle certification the specs explicitly say *not* to fabricate for excluded
   candidates — and it would reject the merged `020013cf` and `0200019d`, which is a
   contradiction with the merged work. A standard that rejects its own precedent is
   not the standard the merged work uses.

## 4. The unique standard (fixed)

`accept_exclusion_record` requires **all** of P1–P6. Failing any one of P1–P5
(and P6 by definition) → `partial`.

- **(P1) Named callees classified.** Every callee with metadata is classified.
  Any game-namespace callee must be a **QA→game** call — a drive, a query, or a
  subscription — into a class of independent scope: the callee exists independently
  and does not leave required scope by this exclusion. **Not** permitted: a game→QA
  edge that carries required logic (a game→QA edge is tolerated only if the QA-side
  effect is test-local state only, as in `02001403`), or required game logic owned
  by the machine.
- **(P2) Unnamed targets characterized as non-game** by at least one of:
  (i) known address range (runtime helpers `0x1b88xxx`, PLT stubs `0x3f93xxx`,
  Unity region `0x3ccxxxx`/`0x3caxxxx`, QA region `0x21exxxx`/`0x22xxxxxx`);
  (ii) disassembly shape/probe (short stub/trampoline, generic/async-builder/
  awaiter instantiation, Task/GetAwaiter wrapper, PLT veneer, landing-pad/finally
  helper, generic-lookup shape);
  (iii) one-level-deep disassembly with no call into Assembly-CSharp ranges;
  (iv) pinned cross-record characterization of the **same address** (same bytes) in
  a sibling record of this batch or a merged earlier record, cited explicitly;
  (v) target `0x1914dc0` (data region, non-code: 0 valid AArch64 instructions in the
  pinned `.so`).
  **Not** a characterization: a substantial managed method (tens to hundreds of bytes,
  real prologue) in the Assembly-CSharp range whose identity/purpose is unestablished,
  even if its prologue was disassembled.
- **(P3) No unbound indirect call.** No BLR / virtual dispatch / delegate invoke
  whose concrete target is supplied by the caller and unidentified (the target
  cannot be bounded without the caller). Exception: the delegate target is
  identified in the record (e.g. the QA local function `g__SetResponse|0` in
  `02001403`, which only writes test-local state).
- **(P4) Trigger.** Entry confined to QA (private start function, or a caller chain
  measured as QA-only) **OR** absence of a visible caller recorded as an explicit
  unknown of the `020013cf` U7 class (public start + no caller visible is tolerated).
- **(P5) Review completeness.** The record inventories the call sites of the measured
  window (census or independent linear disassembly). A census covering only the
  prologue with the body uninventoried fails (`02001388`). A resolved jump table, or
  state bodies disassembled and inventoried, is complete; an unresolved jump table
  hiding uninventoried bodies fails (`0200139f`, `020013a0`).
- **(P6)** No fabricated lifecycle; parent-T026 acceptance not claimed; unknowns explicit
  (true of all 91; not a discriminator).

The standard does **NOT** require (measured on the merged work):
(N1) complete naming of every callee — identities may stay unknown if the target is
characterized by range/shape/cross-record (cf. `0200019d` U2/U10, `020013cf` U2);
(N2) an enumerated caller / a closed check (b); (N3) lifecycle certification
(Dispose/`Current`/`Reset`/factory measured, `complete_body_proven`,
`semantic_completion`); (N4) closure of T024/T025; (N5) that no named callee reaches
game code — a QA→game call into an independently-scoped class is **not** a hidden
required dependency. What matters is the reverse direction and ownership of logic.

### Cross-record characterizations relied on (pinned addresses)

- `0x1914dc0` — data region, non-code, 0 valid AArch64 instructions (`020000dc` U4;
  `0200140a` U3).
- `0x1c4d150` — shared landing-pad/finally helper, corroborated in batch 01
  (`020000dc` U2; family in `0200140a–d`).
- Cluster `0x1b88xxx` — runtime helpers by role: `0x1b886e8` lazy init, `0x1b88694`
  write barrier, `0x1b88970` alloc, `0x1b88980`/`0x1b88988` throw, `0x1b8885c`
  exception-path, `0x1b886fc`/`0x1b88dac` jump-table entries.
- `0x3f93xxx` — PLT stubs. `0x2b2b114` — async awaiter-setup instantiation, twin of
  `0x2b311e0` (`0200140b` `calls[].family`).
- `0x2eae6ec` — delegate-construction / generic-LINQ plumbing, no direct call into
  game ranges (HDP of `0200139d`; disassembly in `020013a6` U5).
- `0x25cb0d0` — engine/framework lookup plumbing, one level down, no direct call into
  game ranges (HDP of `0200139e`); generic-lookup shape (`020013b4`).
- `0x2fc0e34`/`0x2fc0e64`/`0x2fc1134`/`0x2fc1164` — Task/GetAwaiter wrappers
  (`0200140a–d`); `0x3077750`/`0x3077980` — AsyncTaskMethodBuilder SetResult/
  SetException; `0x2fda800`/`0x2fdf860` — async awaiter/task infrastructure.
- `020000dd` U1: 13 probed targets (128 bytes each) — `0x2cf071c`, `0x2fdf860`,
  `0x2fc1134`, `0x2fc1164`, `0x24cffe0`, `0x28f9d64`, `0x24d0dec`, `0x28f9d50`,
  `0x2cefee8`, `0x2500f28`, `0x2cf044c`, `0x28f8fa8`, `0x2e58b9c` — generic-context /
  generic-sharing / TaskAwaiter-adjacent shapes.
- Sibling census pins (same address): `0x339a46c` = `System.Object..ctor` (`020013ac`);
  `0x3ccb8d8` = `UnityEngine.Object.op_Equality` (a9/ab/ac); `0x3cd11cc` =
  `WaitForSeconds..ctor` (b3); `0x2083e3c` = `PWC.PWCUtils.GetRandomNumberInRange`
  (a5 U4).

### Recurrent targets NOT characterized in any record

`0x25cb120`, `0x25cb4f8`, `0x28802a0`, `0x25cd578`, `0x25256dc`,
`0x24d14b4`/`0x24d1530`/`0x24d1438`/`0x24d15ac`/`0x24d3cec`,
`0x23e2dc4`/`0x23e3408`/`0x23e2fe0`/`0x23e3624`/`0x23e299c`/`0x23e3838`,
`0x25d6298`/`0x25bb278`, `0x2c558d0`, `0x25cc588`/`0x25751c8`,
`0x23edc08`/`0x23fd1d8`/`0x2507400`. These are the exact blockers of the 49 that
stay partial; a re-review that characterizes any of them by P2 can promote the
child that depends only on it (most directly: `020013e9` — only 3 targets).

## 5. Reclassification summary (per batch)

Full per-child rows with reasons: `adjudication_reclassification.json`.

**Batch 20 — 12 accept / 8 partial (worker 10/10). Rises: `02001389`, `020013a2`.**
- `02001389` rises: `IsManagerPostInit` is a QA→game query (gate of QA flow);
  the 7 other targets are all `0x1b88xxx` runtime helpers; private start. It drives
  QA sibling `02001388`, which stays pending on its own record — note the dependency.
- `020013a2` rises: only gap is `0x25cb0d0`, characterized in `0200139e` + `020013b4`.
- Accept stands: `020000dc`, `020000dd`, `020000de`, `020000df`, `0200139b`, `0200139c`,
  `0200139d`, `0200139e`, `020013a5`, `020013a8`.
- Stay partial: `02001388` (census covers only the prologue; 259 sites uninventoried),
  `0200139f` (census 37/178 + unresolved jump-table BR), `020013a0` (census 60/246 +
  unresolved jump-table BR + BLR), `020013a1` (`0x25cb4f8` uncharacterized),
  `020013a3` (`0x28802a0`, `0x25cd578`, `0x265dfc4`), `020013a4` (virtual-dispatch
  wrappers `0x290daa0`/`0x29fb0c8`, slots 0x168/0x38), `020013a6`, `020013a7`
  (`0x25cb120` substantial, uncharacterized).

**Batch 21 — 12 accept / 8 partial (worker 6/14). Rises: `020013a9`, `020013ab`,
`020013b2`, `020013b8`, `020013ba`, `020013bb`.**
- `020013a9`/`ab` rise: the 4 unnamed targets are all `0x1b88xxx` runtime helpers of
  characterized role; private start; game-entity fields passed to QA getters/engine.
- `020013b2` rises: only gap is `0x2eae6ec`, characterized in `0200139d`.
- `020013b8` rises: named callees identical to accepted `020013a8` (`GetAreaByType`,
  `Area.GetWorldPosition`) + `TryGetHandItem` (QA→game query); unnamed are runtime
  helpers only; LevelCharacter/LevelItem fields are test subjects, as in accepted
  `02001402`.
- `020013ba` rises: only gap is the transitive QA→QA→game call via `PutItemInCharacterHand`
  (factory of `020013b8`, which rises); `020013bb` rises: same transitive call +
  `0x2eae6ec` characterized.
- Accept stands: `020013ae`, `020013b3`, `020013b4`, `020013b5`, `020013b6`, `020013b7`.
  `020013b3` verified in full this round: U5's `0x24a8f90` is a generic-collection-helper
  shape (`calls[]` note: called with x0 = list pointer, x2 = [type table]).
- Stay partial: `020013aa` (`0x28802a0`, `0x229e510`, `0x22e8320`, `0x339e360` in
  jump-table bodies), `020013ac` (`0x25cb4f8`), `020013ad` (BLR of caller-supplied
  `onFinish` delegate + uncharacterized jump-table targets), `020013af` (90 unnamed
  sites, non-stub subset unclassified + 6 BLR), `020013b0` (106 unnamed sites,
  28 distinct + 4 BLR), `020013b1` (41/42 sites unclassified), `020013b9`
  (`0x251279c`, `0x2520358`, `0x2cf1f90`), `020013bc` (`0x28802a0`, `0x31df5c8`,
  `0x32cd13c`).

**Batch 22 — 6 accept / 14 partial (worker 0/20). Rises: `020013bd`, `020013c9`,
`020013cc`, `020013ce`, `020013e1`, `020013e2`.**
- `020013bd` rises: named callee is QA (`WaitFor`); only unnamed target is the write
  barrier; public static start with no caller is the `020013cf`-U7 tolerated unknown;
  transitive `WaitFor` body unmeasured is the `0200019d`-U4 tolerated unknown.
- `020013c9` rises: named callees are QA/UnityEngine; GameObject field is an engine
  type; same U7/U4 classes as `020013bd`.
- `020013cc` rises: `TweenToXPosition` is a QA→game drive (as accepted `020013b5`);
  `0x2b2b114` classified as async infrastructure in `0200140b`; no caller is U7.
- `020013ce` rises: named callee QA `ShouldConsiderObject`; 7 unnamed are runtime
  helpers; private static start.
- `020013e1` rises: all 14 unresolved targets are runtime/PLT/await-wiring/`0x1c4d150`/
  `0x1914dc0` (all characterized); named callees are same-QA-class; awaited sibling
  `020013e2` rises.
- `020013e2` rises (the central case): all 27 unresolved targets are runtime/PLT/
  await-wiring/`0x1c4d150`/`0x1914dc0` (all characterized, U1 read in full); the named
  `PazuCore.WindowManager.ShowClickBlocker`/`HideClickBlocker` calls are QA→game drives
  into independently-scoped WindowManager; awaited QA methods' internals unexamined is
  the `0200019d`-U4 tolerated unknown. The worker's "Do NOT accept" was driven only
  by the strict reading of the named game calls.
- Stay partial: `020013ca` (uncharacterized `0x25cc588`, `0x25751c8`, `0x25256dc`,
  `0x25cbf8c`, `0x28837a8`; plus the scope flag in §6.4), `020013cb` (BLR of
  caller-supplied `onLoopAction` delegate), `020013cd` (BLR of caller-supplied
  `Func<Boolean>`), `020013d2` (29 uncharacterized targets + virtual BLR), `020013d7`,
  `020013da` (31/27 unnamed targets incl. Assembly-CSharp-range calls on awaited
  level data), `020013dc` (awaited Task's producer unidentified), `020013df`
  (`0x2c558d0` uncharacterized), `020013e3` (`0x25d6298` + `0x25bb278` uncharacterized,
  producers of the DontDestroyOnLoad object), `020013e9` (`0x23edc08`, `0x23fd1d8`,
  `0x2507400` — promotable if re-review classifies those three), `020013eb` (8 BLR x8
  virtual-dispatch calls), `020013ec` (14 uncharacterized), `020013ed` (11
  uncharacterized; `0x2cefee8`/`0x2cf071c`/`0x2eae6ec` covered by sibling
  characterizations), `020013ee` (3 uncharacterized: `0x23f7824`, `0x23fe8c4`,
  `0x28fb570`; `0x2cefee8`/`0x2cf071c` covered by `020000dd`).

**Batch 23 — 10 accept / 10 partial (worker 9/11). Rises: `0200140f`.**
- `0200140f` rises: the only gap was the named `TweenToXPosition` call (QA→game,
  identical to accepted `020013b5`); all unnamed targets are family-classified
  exactly as in accepted siblings `0200140a–d`. This resolves the direct b5 vs 0200140f
  inconsistency in favour of the bounded reading.
- Accept stands: `02001402`, `02001403`, `02001404`, `02001408`, `02001409`, `0200140a`,
  `0200140b`, `0200140c`, `0200140d`. `02001403` keeps accept: the only game→QA edge is
  a test-time subscription to the claim-success event, whose QA delegate only writes
  test-local state.
- Stay partial: `020013ef` (27/49 targets unidentified), `020013f0` (39/67),
  `020013f1` (29/43), `020013f4` (17/28), `020013f5` (24/48), `020013f6` (20/31 sites,
  13 distinct, not enumerated; worker: "pattern observation, not an identification"),
  `020013f8` (51/59 sites; worker: "cannot be excluded from being game code"),
  `020013f9` (62/68), `020013fe` (143/162), `02001401` (124/131). In all ten, the
  named game calls are QA→game and are **not** the ground — the uncharacterized
  unnamed sets are.

**Batch 24 — 2 accept / 9 partial (worker 0/11). Rises: `0200141e`, `0200141f`.**
- `0200141e`/`1f` rise: the central case of the batch-24 worker's question. Checks
  (a), (c), (d) are closed (UnityEngine callees + runtime helpers, no game types,
  exclusion reason matches); **only (b) is open** — no caller of the public QA entry
  points visible. The merged precedent (`020013cf`, public static start, U7 "no
  caller of WaitForObjects is visible", accepted as done) says (b) open is a
  documented unknown, not a block. `0200141f`'s only BL is the write barrier.
- Stay partial: `02001410` (`0x23e2dc4`, `0x23e3408`, `0x25256dc`), `02001411`
  (`0x23e2fe0`, `0x23e3624`, `0x25256dc`, `0x3cbbd00`), `02001416` (`0x24d1438` +
  `0x31dfffc`, `0x32849c0`, `0x32a6838`, `0x3caca80`, …; the named WindowManager calls
  are QA→game and are not the ground), `02001419` (0/31 named + 2 BLR of
  caller-supplied predicates + `0x23e2bb0`), `0200141a` (`0x24d15ac`, `0x24d3cec`,
  `0x32849c0`, `0x3285b9c`, `0x33d1e68`), `0200141b` (`0x23e299c`, `0x23e3838` +
  caller-supplied predicates via `CheckPredicates`), `02001420` (`0x24d14b4`),
  `02001421` (`0x24d1530`), `02001422` (4 unidentified BL callees + caller-supplied
  wrapped routine, public `Run(IEnumerator)`).

### Totals

| Batch | Worker accept | Adjudicated accept | Rises | Falls |
|---|---|---|---|---|
| 20 | 10 | 12 | 2 | 0 |
| 21 | 6 | 12 | 6 | 0 |
| 22 | 0 | 6 | 6 | 0 |
| 23 | 9 | 10 | 1 | 0 |
| 24 | 0 | 2 | 2 | 0 |
| **Total** | **25** | **42** | **17** | **0** |

## 6. Inconsistencies resolved, and scope flags

### 6.1 Named game callees do not decide the verdict

- `02001402/03/04/08` (accept) vs `020013f8/f9`, `020013e2`, `02001416` (partial):
  resolved by directionality. The calls are QA→game drives/queries into
  independently-scoped classes (`WindowManager`, `StoreManager`, `UGCManager`,
  `ToggleEditMode`). `020013e2` rises. `020013f8/f9` and `02001416` stay partial
  **not** because of the named callees but because of their uncharacterized unnamed
  sets (51/59 and 62/68 sites; 46/81 sites with uncharacterized prologues).
- `020013b3` (accept, `GetCameraBounds`) vs `020013cb` (partial, `PWCUtils.GetCameraBounds`):
  the named callee does not decide; `cb` stays partial because of the BLR of the
  caller-supplied `onLoopAction` delegate (P3).
- `020013b5` (accept, `TweenToXPosition`) vs `0200140f` (partial, `TweenToXPosition`):
  resolved — `0200140f` rises; same callee, same unnamed-classification method as
  `0200140a–d`.
- `020013a9/ab` (partial under strict; the worker itself records they would be accept
  under bounded) vs `020013ae` (accept bounded): `a9/ab` rise — the 4 unnamed targets
  are `0x1b88xxx` helpers of characterized role.
- `020013b6/b7` (accept; thin QA→QA delegation wrappers) vs `0200141e/1f` (partial
  under strict because (b) never closes): `1e/1f` rise — (b) open is the `020013cf`-U7
  tolerated unknown, not a block.
- `020000dc–df` (accept bounded; LobbyHelloWorld demo chain, SDKs/Unity only) vs the
  strict standard: stands — the unnamed targets were probed (128 bytes each) and
  characterized by shape.

### 6.2 Check (b) never closes — measured answer

The batch-24 worker's point is correct as a fact: without `metadata_methods.jsonl`,
no caller is visible in any consulted file, so check (b) never closes under the
strict reading. The merged precedent answers it: `020013cf` was accepted as done
with U7 ("no caller of WaitForObjects is visible in the local inputs") open and a
**public static** start function. Absence of a visible caller is a documented
unknown of that class, not a block. This directly resolves `0200141e/1f` (only (b)
open) and the U7-class unknowns in `020013bd`, `020013c9`, `020013cc`, `020013ce`,
`020013e1`.

### 6.3 Dependencies between the rises

- `02001389` (rises) drives QA sibling `02001388`, which stays partial on its own
  incomplete record. The dependency should be noted when the queue is built.
- `020013ba`/`bb` rise on the transitive call to `PutItemInCharacterHand`, factory of
  `020013b8`, which rises. `020013e1` rises partly on awaited sibling `020013e2`,
  which rises. These are consistent under the standard, not circular: each record
  was judged on its own callees plus the sibling's own record.

### 6.4 Scope re-decision flags (user's decision, not the adjudicator's)

Under the fixed standard, **no child has positive evidence against the exclusion** in
the directionality sense, so **no child requires a scope re-decision (disposition
change) on current evidence**. The children that stay partial stay partial on
evidence grounds. The following are flagged for the user / for re-review, not decided
here:

- **`020013ca` — the one open scope question.** `add/remove_TryOverrideGetPointerPositionForDragAction`
  subscribes a QA delegate that the game invokes at runtime, and the delegate affects
  drag pointer position — a game→QA edge whose effect is game behaviour, not test-local
  state. The child stays partial anyway on uncharacterized targets (`0x25cc588`,
  `0x25751c8`, `0x25256dc`), but the subscription deserves a scope decision by the
  user: if the override delegate is game behaviour the game relies on, the exclusion
  of this machine would need re-deciding. Resolving it requires the delegate's target
  and body, not more of the current record.
- **`02001403` (accept kept) — note the edge.** Test-time subscription to the game's
  claim-success event; the QA delegate only writes test-local state. Tolerated under
  P1, but the parent record should note the game→QA edge exists.
- **`02001388` (partial) — re-evaluate after inventory.** The worker's check-(c)
  claim ("shares game-system types and drives game behaviour") is irrelevant under
  directionality, but the review is materially incomplete (259 sites). Once inventoried,
  re-evaluate whether the machine *owns* required game logic (spawning during gameplay
  is the closest thing to game logic in this batch).
- **`020013e3` (partial) — re-evaluate after identification.** `DontDestroyOnLoad` on
  an object produced by uncharacterized `0x25d6298`/`0x25bb278` is an evidence gap,
  not scope evidence; once the producers are named, check whether the persisted object
  is required game state.

## 7. Method and limitations

- **Measured, not claimed.** Every premise in §1 is a value read from the merged
  `tasks.json` / `result.json` / pilot review / batch-3 adjudication, with SHAs and
  counts. The strict standard was refuted the same way the batch-3 adjudication
  refuted its strict rule: by applying it to the merged precedent and watching it
  reject the precedent.
- **Cross-record characterizations** were used only for the *same address* (same bytes
  in the pinned `.so`), and only where the sibling record pins the characterization
  (disassembly, probe, or `calls[].family`). Re-review of the promoted children should
  confirm the family mapping — most directly for `020013a2`, `020013b2`, `020013bb`,
  `020013cc`, `020013e1`, `020013e2`, where the promotion rests partly on a sibling's
  characterization.
- **No new evidence was gathered beyond the records.** `global-metadata.dat` and
  `metadata_methods.jsonl` remain outside the repo; `libil2cpp.so` is now in the repo
  (commit `d59ef7f3`, SHA `b63661fa…`). Nothing here closes check (b) in general, and
  nothing here certifies any lifecycle.
- **Verification of the last open item:** the full U5 of `020013b3` was read in this
  round (`batch-21/020013b3/result.json`): `0x24a8f90` is a generic-collection-helper
  shape (called with x0 = list pointer, x2 = [type table]). `020013b3`'s accept stands.
- **HDP=PROVEN claims in worker records are bounded proofs** — "within the stated
  evidence boundary" in the workers' own words. This adjudication accepts the
  *records* as complete and honest under the fixed standard; it does not upgrade any
  of them into an absolute proof of the exclusion for the parent T026.

## Appendix — sources

- Merged precedent: `raw.githubusercontent.com/c1c3ru/avtrwolrdcraft` main,
  `tasks.json` rev 2210, SHA `c1c36dfa…`; `020013cf` `result.json` SHA
  `eb9cf3ddff8096db4c8e32c3d71d42497f9106db55efefdff3bbd3d23008ef63`.
- Pilot review: `~/workspace/avtrwolrdcraft-t026/pilot-results/review/review_pilot_t026.json`,
  `rereview_pilot_t026.json`.
- Batch-3 method model: `~/workspace/avtrwolrdcraft-t026/batch-03/review/adjudication_done_standard_sb12.md`.
- The 91 records: `~/workspace/avtrwolrdcraft-t026/batch-20-24/batch-{20..24}/<id>/result.json`.
- Specs acceptance text: `~/workspace/avtrwolrdcraft-t026/batch-20-24/specs_batch-{20..24}.json`.
- Base note: `~/workspace/avtrwolrdcraft-t026/batch-20-24/BASE_NOTE.md`.
- Reclassification (machine-readable): `adjudication_reclassification.json` in this directory.
