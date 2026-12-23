# Notes — T026/STATE_MACHINE/020013b1

- Machine: `<DragVisibleLevelItemsToRandomDragActionConsumers_Multiple>d__22` — Reconcile lifecycle PWC.QA.Autoplay.QAAutoPlayLevel::<DragVisibleLevelItemsToRandomDragActionConsumers_Multiple>d__22
- Owner: `PWC.QA.Autoplay.QAAutoPlayLevel` (type_definition_index 5039, type_token 0x020013b1)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `enumerator_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425 (main HEAD `eee8f52f507b`), fragment T026 rev 2289–2425 (SHA `54c246614c2f`, counts 353/0/97/0/0/450). No drift since the PR #299 merge.
- Proposed verdict in this package: **accept** (the independent review adjudicates; nothing here proposes done).

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` — 56562 bytes, blob `55340d7858da`, verified against main (blob SHA recomputed from the downloaded bytes and matched against the GitHub API contents record; SHA-256 `e065409612cc`). Fresh SHA-256 matches the prior prior owner.cs file owner.cs (SHA-256 e065409612cc).
- Machine class: lines 1104-1144. Implements `IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields:
  - `private int <>1__state; //Field offset: 0x10`
  - `private object <>2__current; //Field offset: 0x18`
  - `public QAAutoPlayLevel <>4__this; //Field offset: 0x20`
  - `public int maxLevelItems; //Field offset: 0x28`
  - `public int count; //Field offset: 0x2C`
  - `private Dictionary<MonoBehaviour, HashSet`1<ILevelConsumer>> <usedConsumersForItems>5__2; //Field offset: 0x30`
  - `private int <i>5__3; //Field offset: 0x38`
  - `private Dictionary<MonoBehaviour, HashSet`1<ILevelConsumer>> <before>5__4; //Field offset: 0x40`
- Iterator link: `[IteratorStateMachine(typeof(<DragVisibleLevelItemsToRandomDragActionConsumers_Multiple>d__22))]` at line 1741; declaring method (line 1742): `private IEnumerator DragVisibleLevelItemsToRandomDragActionConsumers_Multiple(int count = 5, int maxLevelItems = 5) { }`.
- MoveNext: line 1130 — `private override bool MoveNext() { }` (empty stub in DiffableCs output).
- `StartCoroutine` mentions in the owner file: 0; `StopCoroutine` mentions: 0 — nothing shows how, or whether, the machine is driven.

## Disassembly re-measurement (fresh, this run)

- Tool: capstone 5.0.7 (python, pip-installed system tool — not repo code). Input: `il2cpp_in/libil2cpp.so`, 74680624 bytes, SHA-256 `b63661fa60c2`, verified against the live queue input_refs.
- ELF deltas parsed from the program headers of the SHA-verified .so (p_vaddr - p_offset): executable LOAD delta 0x4000; first LOAD delta 0x0.
- Window 0x21f7534–0x21f78ac, 888 bytes, SHA-256 `c0eda23ea43b`: bytes extracted from the fresh .so at file offset vaddr - 0x4000 match the census inspection SHA-256 exactly; the carried prior census.bin is byte-identical to the fresh window.
- Linear disassembly: 222 instructions; census reachable set: 220 instructions. Linear-only addresses (decoded but outside the census reachable graph): 0x21f7834, 0x21f787c.
- Edge counts, strict recount from the fresh disassembly: RET 1, fallthrough 214, taken 21. Every census instruction_edge was re-checked against capstone (site is a real instruction; fallthrough target is site+4; taken target is the capstone branch target; RET sites are ret). RET is named separately and never counted as taken; RET sites: 0x21f7824.
- State dispatch (re-measured from the fresh disassembly):
  - `0x21f7610 ldr w8, [x19, #0x10]`
  - `0x21f7614 ldr x20, [x19, #0x20]`
  - `0x21f7618 cmp w8, #1`
  - `0x21f761c b.eq #0x21f7670`
  - `0x21f7620 cbnz w8, #0x21f77bc`
  - Reading: state 0 falls through to the fresh-entry body; state==1 resumes at 0x21f7670; any other state branches to 0x21f77bc (return-false epilogue).
- Calls: 42 total (42 BL, 0 BLR); 1 with a metadata-pinned file_offset, 41 with a derived-delta file_offset; 42 from the census reachable set, 0 from the jump-table span.
- file_offset: Re-derived from this child's own census metadata_targets: 1 targets agree on delta 0x4000 (vaddr - file_offset); MoveNext file_offset = vaddr - 0x4000. The delta was cross-checked against the ELF executable-segment delta parsed from the program headers of the SHA-verified libil2cpp.so.
- MoveNext: vaddr 0x21f7534, file_offset 0x21f3534.
- metadata_targets: 1 checked against the local `metadata_methods.jsonl` (SHA `7d6a73ceae5f`, 120,743 lines); all match verbatim (image, declaring_type, name, token, method_definition_index, parameter_count, vaddr, file_offset).

## Prior work (batch-21)

- Base: main HEAD `5b583264`, queue rev 2210, 2026-12-12.
- Worker: batch-21-verdict-worker. Independent review: independent-review-batch-21 (batch-20-24/review/review_batch-21.json, 2026-12-12); verdict **partial**.
- Review wording (verbatim from batch-20-24/review/review_batch-21.json): Partial: 4 uncharacterized managed targets (plus 2 characterizable-in-isolation stubs) in a 41/42-unclassified window. Agrees with the adjudication (partial). Stays pending.
- Worker verdict reason (verbatim from prior-batch-2x/020013b1/result.json): The measured MoveNext window (220 reachable instructions, 888 bytes) has only one named callee — the QA sibling start function DragVisibleLevelItemsToRandomDragActionConsumers — but 41 unnamed BL sites (17 distinct targets) that cannot be classified without metadata_methods.jsonl, including PLT-style indirect stubs (0x3f939e0, 0x3f939f0) whose GOT slots both point at the resolver stub 0x3f939a0, a real unclassified function at 0x1c4d150, and a target at 0x1914dc0 whose bytes do not decode as A64 code. The machine's fields also share game-system types (two Dictionary<MonoBehaviour, HashSet<ILevelConsumer>>). Central checks (a) and (c) do not close, so hidden_dependency_proof is NOT PROVEN. No lifecycle contract is fabricated; the child stays pending, documented.
- Prior census: batch-20-24/batch-21/020013b1/census.json; 220 reachable instructions, 42 call sites, 1 metadata_targets.
- Full prior package carried verbatim in `prior-batch-2x/020013b1/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work discrepancy (recorded, not corrected)

- The live queue record for this child still shows `attempts=[]` and `review=null`, although the prior package in `batch-20-24/batch-21/020013b1` exists and was independently reviewed (independent-review-batch-21). The work of batch-20/21/22 was never imported into the queue — the same discrepancy as lote 27. This package copies the prior verbatim and cites it; it does not modify the queue.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusion below. The scheduler unknown (U4) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.
- **U2** — Identities of the 17 unnamed BL targets — which methods they are and whether any is game code; what the PLT stubs ultimately resolve to; what lives at 0x1914dc0, whose bytes do not decode as A64 code.
- **U3** — All lifecycle behavior beyond the measured window: entry, states, yields, completion, error, cancel, Dispose, Current, Reset, and any memory/callback/dependency effects. No transition table is claimed.
- **U4** — Entry/factory/ctor — how the machine is created, what initial state it starts in, and whether any scheduler or caller ever drives it. The start function alone would not certify the coroutine even if it were measured.
- **U5** — Transitive callees of the sibling start function — this machine drives the 020013b0 machine, whose own hidden-dependency proof is open, so the dependency question propagates.
- **U6** — Field value semantics at runtime — which consumers/items are collected in the two dictionaries, how the <before> snapshot is used, and what the repetition count depends on.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U7: global-coverage scope statement, not a blocker of this child — it states that this record covers exactly one machine and makes no claim about the other T026 children, events or closure candidates. The same exclusion was sustained by the batch-27 independent review for the equivalent id. The id stays documented in `prior_unknowns` and in `not_established`; only the blocking flag is withheld.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6)**. The child stays pending in the queue.
