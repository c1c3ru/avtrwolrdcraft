# Notes — T026/STATE_MACHINE/0200051d

- Machine: `<SpawnStarsAndMoveToRandomPositions>d__5` — Reconcile lifecycle StarsPass.StarsAnimationUtils::<SpawnStarsAndMoveToRandomPositions>d__5
- Owner: `StarsPass.StarsAnimationUtils` (type_definition_index 1307, type_token 0x0200051d)
- Queue: state `pending`, disposition `unresolved_scope_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/StarsPass/StarsAnimationUtils.cs` — 5522 bytes, blob `658588674071`, verified against main@c8abc18b (byte-identical to the prior owner.cs, SHA-256 `6d8ecdb77886...`).
- Machine class: lines 93-136. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public Func<Vector3, GameObject> acquireStar; //Field offset: 0x20`
  - `public Vector3 spawnPosition; //Field offset: 0x28`
  - `public float spawnRadius; //Field offset: 0x34`
  - `public float minSpawnDistance; //Field offset: 0x38`
  - `public List<GameObject> spawnedStars; //Field offset: 0x40`
  - `public int spawnedStarsAmount; //Field offset: 0x48`
  - `public Action onEndAction; //Field offset: 0x50`
  - `private List<Vector3> <finalRandomPositions>5__2; //Field offset: 0x58`
  - `private int <i>5__3; //Field offset: 0x60`
- Iterator link: `[IteratorStateMachine(typeof(<SpawnStarsAndMoveToRandomPositions>d__5))]` at line 151; declaring method (line 152): `public static IEnumerator SpawnStarsAndMoveToRandomPositions(Vector3 spawnPosition, Func<Vector3, GameObject> acquireStar, List<GameObject> spawnedStars, int spawnedStarsAmount, float spawnRadius = 1, float minSpawnDistance = 1, Action onEndAction = null) { }`.
- MoveNext: line 122 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).

## Prior work (batch-03, sub-batch 13)

- Base: main HEAD d59ef7f3, queue rev 2210, 2026-12-12.
- Independent review (independent-rereview-sub-batch-13): verdict **accept-partial**, blocking unknown **U12**.
- The first review (independent-review-sub-batch-13) was reject, on a single defect (calls[20].file_offset); the rereview (independent-rereview-sub-batch-13) verified the fix-up correct and complete — the only defect corrected, re-derived from the child's own census pin and confirmed by prologue disassembly, no trace of the old value remaining — and gave the final verdict accept-partial, NOT done: Dispose/Current/Reset/factory remain unmeasured.
- Full prior package carried verbatim in `prior-batch-03/0200051d/` (_download.json, census.bin, census.json, claim.json, crosscheck.json, move-next.asm.txt, notes.md, owner.cs, owner_parsed.json, result.json).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown

- **U12** — There is NO jump-table / case-assignment unknown in this contract (its 13 unknowns U1..U13 contain no state->case dispatch table: the machine's dispatch is not jump-table based). The single lifecycle blocker is U12 (scheduler behavior): resume timing of the WaitForSeconds yields (0.02s / 0.4s scaled time), StopCoroutine/StopAllCoroutines/host-destruction handling, and whether MoveNext is ever called again after a callee throw. Lifecycle certification requires exactly this temporal/scheduler contract (acceptance: 'temporal boundaries explained'), and none of it was observed — only the Unity docs reference is recorded. U13 (body extent, complete_body_proven=false) is a completeness caveat, not the lifecycle blocker; U12 is what keeps the lifecycle uncertified.

## Status in this package

- Claim status: **pending_candidate (U12)**. The child stays pending in the queue.
