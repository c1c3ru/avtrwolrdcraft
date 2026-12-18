# Notes — T026/STATE_MACHINE/0200043e

- Machine: `<PlayAnimation>d__8` — Reconcile lifecycle PazuCore.AF.ActionBar.RateUsButton::<PlayAnimation>d__8
- Owner: `PazuCore.AF.ActionBar.RateUsButton` (type_definition_index 1084, type_token 0x0200043e)
- Queue: state `pending`, disposition `conditional_dependency_pending`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD `c8abc18b`, queue rev 2289.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/AF/ActionBar/RateUsButton.cs` — 1737 bytes, blob `4732b8877a5f`, verified against main@c8abc18b (byte-identical to the prior owner.cs, SHA-256 `39024590ef2c...`).
- Machine class: lines 6-41. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public RateUsButton <>4__this; //Field offset: 0x20`
- Iterator link: `[IteratorStateMachine(typeof(<PlayAnimation>d__8))]` at line 65; declaring method (line 66): `private IEnumerator PlayAnimation() { }`.
- MoveNext: line 27 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement was not done here: method-address resolution needs `metadata_methods.jsonl`, absent from the repo (known dominant blocker).

## Prior work (batch-04, sub-batch 17)

- Base: main HEAD 91983211, queue rev 2124, 2026-12-12.
- Independent review (independent-rereview-sub-batch-17): verdict **accept-partial**, blocking unknown **U12**.
- The rereview (independent-rereview-sub-batch-17) corrected a misattributed corroboration source and confirmed the contract stays pending on the justified U12 jump-table gap (table 0xb558ee, 4 uint8 entries, 4 bytes, .rodata absent; the 4th state's entry not even identified).
- Full prior package carried verbatim in `prior-batch-04/0200043e/` (_evidence.json, analysis.json, census.bin, census.json, claim.json, move-next.asm.txt, notes.md, owner.cs, result.json).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Blocking unknown

- **U12** — U12 is the single lifecycle blocker: the jump-table mapping (which state 0..3 enters which case body) is unreadable without the 4 table bytes at 0xb558ee, which are in .rodata, absent from the repo. The three entry blocks yield different states (A -> 2; B -> 1; C -> 3), but without the state->body assignment no state, transition or yield can be certified. The rereview states this explicitly: 'The contract stays pending on the justified U12 jump-table gap'.

## Status in this package

- Claim status: **pending_candidate (U12)**. The child stays pending in the queue.
