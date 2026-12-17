# Notes — T026/STATE_MACHINE/0200036d

- Machine: `<PrepareIntegrityToken>d__42` — Reconcile lifecycle PazuCore.PazuCloud.PazuCloudManager::<PrepareIntegrityToken>d__42
- Owner: `PazuCore.PazuCloud.PazuCloudManager` (type_definition_index 875, type_token 0x0200036d)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `ccad28e0`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/PazuCloud/PazuCloudManager.cs` — 16141 bytes, blob `b7ac1224f84d`, verified against main@ccad28e0.
- Machine class: lines 220-259. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public Action onFinish; //Field offset: 0x20`
  - `public PazuCloudManager <>4__this; //Field offset: 0x28`
  - `private PlayAsyncOperation<StandardIntegrityTokenProvider, StandardIntegrityErrorCode> <integrityTokenProviderOperation>5__2; //Field offset: 0x30`
  - `private StandardIntegrityTokenProvider <integrityTokenProvider>5__3; //Field offset: 0x38`
  - `private PlayAsyncOperation<StandardIntegrityToken, StandardIntegrityErrorCode> <integrityTokenOperation>5__4; //Field offset: 0x40`
- Iterator link: `[IteratorStateMachine(typeof(<PrepareIntegrityToken>d__42))]` at line 508; declaring method (line 509): `private IEnumerator PrepareIntegrityToken(Action onFinish = null) { }`.
- MoveNext: line 245 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker, referenced by 461 tasks).

## Prior work (batch-04, sub-batch 16)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Independent re-review (independent-re-rereview-sub-batch-16): verdict **accept-partial**, blocking unknown **U13**.
- Full prior package carried verbatim in `prior-batch-04/0200036d/` (result.json, claim.json, notes.md, _evidence.json, owner.cs, move-next.asm.txt, census.json/bin).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Status in this package

- Claim status: **pending_candidate** (blocking unknown U13). The child stays pending in the queue.
