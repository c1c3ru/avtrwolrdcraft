# Notes — T026/STATE_MACHINE/02000274

- Machine: `<DownloadTexture>d__58` — Reconcile lifecycle PazuCore.Utils::<DownloadTexture>d__58
- Owner: `PazuCore.Utils` (type_definition_index 626, type_token 0x02000274)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `ccad28e0`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/Utils.cs` — 28301 bytes, blob `3654173c3ddc`, verified against main@ccad28e0.
- Machine class: lines 211-252. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public Action<Texture2D> assign; //Field offset: 0x20`
  - `public Action<Byte[]> assignData; //Field offset: 0x28`
  - `public string uri; //Field offset: 0x30`
  - `private UnityWebRequest <webRequest>5__2; //Field offset: 0x38`
  - `private UnityWebRequest <>7__wrap2; //Field offset: 0x40`
- Iterator link: `[IteratorStateMachine(typeof(<DownloadTexture>d__58))]` at line 698; declaring method (line 699): `public static IEnumerator DownloadTexture(string uri, Action<Texture2D> assign = null, Action<Byte[]> assignData = null) { }`.
- MoveNext: line 238 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker, referenced by 461 tasks).

## Prior work (batch-04, sub-batch 15)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Independent re-review (independent-re-rereview-sub-batch-15): verdict **accept-partial**, blocking unknown **U5**.
- Full prior package carried verbatim in `prior-batch-04/02000274/` (result.json, claim.json, notes.md, _evidence.json, owner.cs, move-next.asm.txt, census.json/bin).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Status in this package

- Claim status: **pending_candidate** (blocking unknown U5). The child stays pending in the queue.
