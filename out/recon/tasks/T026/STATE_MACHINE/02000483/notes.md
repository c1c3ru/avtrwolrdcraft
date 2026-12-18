# Notes — T026/STATE_MACHINE/02000483

- Machine: `<GetProductInfo>d__5` — Reconcile lifecycle PazuCore.PazuCoreAddressables.AFC.AFCPriceText::<GetProductInfo>d__5
- Owner: `PazuCore.PazuCoreAddressables.AFC.AFCPriceText` (type_definition_index 1153, type_token 0x02000483)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/PazuCoreAddressables/AFC/AFCPriceText.cs` — 2042 bytes, blob `247a2c2aa3ce`, verified against main@c8abc18b (byte-identical to the prior owner.cs, SHA-256 `0bc72f0a383d...`).
- Machine class: lines 6-47. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public AFCPriceText <>4__this; //Field offset: 0x20`
  - `private string <productName>5__2; //Field offset: 0x28`
  - `private string <originalLocalizedText>5__3; //Field offset: 0x30`
  - `private string <loadingString>5__4; //Field offset: 0x38`
  - `private int <counter>5__5; //Field offset: 0x40`
  - `private bool <showLoadingDots>5__6; //Field offset: 0x44`
  - `private WaitForSeconds <waitForPrice>5__7; //Field offset: 0x48`
- Iterator link: `[IteratorStateMachine(typeof(<GetProductInfo>d__5))]` at line 62; declaring method (line 63): `private IEnumerator GetProductInfo() { }`.
- MoveNext: line 33 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).

## Prior work (batch-04, sub-batch 18)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Independent review (independent-review-sub-batch-18): verdict **accept-partial**, blocking unknown **U1**.
- The review (independent-review-sub-batch-18) verified the 4-byte jump table at 0xb55903 in libil2cpp.so data (adrp/add/cmp/b.hi/ldrb/br verified) and the 4 case bodies loading 4 different statics, described without counter assignment — the correct partial treatment — and records the contract as pending_candidate (blocking U1).
- Full prior package carried verbatim in `prior-batch-04/02000483/` (_evidence.json, analysis.json, census.bin, census.json, claim.json, crosscheck.json, move-next.asm.txt, notes.md, owner.cs, result.json).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown

- **U1** — U1 is the single lifecycle blocker: the state-1 counter dispatch goes through a 4-byte jump table at 0xb55903 (counter 0-3) in libil2cpp.so data, not in the repo and not in the census .bin, so which counter value selects which loading-string static — i.e. which state enters which case body — cannot be established. The review states the contract 'declares pending_candidate (blocking U1)'.

## Status in this package

- Claim status: **pending_candidate (U1)**. The child stays pending in the queue.
