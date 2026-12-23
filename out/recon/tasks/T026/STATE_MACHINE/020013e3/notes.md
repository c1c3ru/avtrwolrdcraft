# Notes — T026/STATE_MACHINE/020013e3

- Machine: `<ShowPanel>d__19` — Reconcile lifecycle PWC.QA.RTA.RTAPanelUIHandler::<ShowPanel>d__19
- Owner: `PWC.QA.RTA.RTAPanelUIHandler` (type_definition_index 5089, type_token 0x020013e3)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main index rev 2425, fragment T026 rev 2289-2425 (SHA `54c246614c2f88de...`, counts 353/0/97/0/0/450). Base viva verificada pelo coordenador em 2026-12-23 05:29: main indice rev 2425, fragmento T026 vivo rev 2289-2425. Sem deriva desde o merge da PR #299.

## DiffableCs evidence (fresh from main, re-verified)

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAPanelUIHandler.cs` — 3552 bytes, blob `a444613fe950b30ce8cc9ca676dba5d4be19fc98`, verified against main (blob SHA recomputed from the downloaded bytes and matched against the GitHub API contents record; SHA-256 `32bc7a757380dc9089dc718bbaf439f3d75e0f883c86d54d2049d037e97afb0a`). Byte-identical to the batch-22 owner.cs (SHA-256 32bc7a757380dc9089dc718bbaf439f3d75e0f883c86d54d2049d037e97afb0a).
- Machine struct: lines 35-46. Declaration: `private struct <ShowPanel>d__19 : IAsyncStateMachine`. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0`
  - `public AsyncVoidMethodBuilder <>t__builder; //Field offset: 0x8`
  - `private TaskAwaiter <>u__1; //Field offset: 0x28`
- Async link: `[AsyncStateMachine(typeof(<ShowPanel>d__19))]` at line 101; declaring method (line 102): `public static void ShowPanel() { }`.
- MoveNext: line 41 — `private override void MoveNext() { }` (empty stub in DiffableCs output).
- SetStateMachine: line 44 (declaration; the `[DebuggerHidden]` attribute is on line 43).

## Mechanical re-measurement (fresh libil2cpp.so, this lote)

- Fresh `libil2cpp.so` (SHA `b63661fa60c23ebe...`, 74680624 bytes, from `il2cpp_in/libil2cpp.so` on main). MoveNext window sliced at file_offset 0x21fc6b0 (vaddr minus the delta re-derived below): window SHA `708836c388bf8f5b...` equals the census inspection SHA and the prior census.bin — the bytes the prior measured are the bytes on main now.
- Capstone 5.0.7 (AArch64, base = MoveNext vaddr): 166 linear instructions, of which 156 are the census reachable set; 10 linear-only instructions. Calls: 33 BL/BLR linear vs 33 census calls — all 33 census calls found in the linear disassembly (site+target for immediate BL, site for the 0 BLR). No linear-only call sites: every BL/BLR in the linear disassembly is in the census call list.
- Indirect BLR sites: none.
- Strict counts from the census edges (fallthrough 152, taken 13, RET 1): taken 13, RET 1 (site 0x2200884), RET never counted as taken; all taken targets inside the window: True.
- Dispatch re-measured from the fresh disassembly: `cbz w8, #0x22007c4` at 0x2200734 (state register w8, machine register x19) — state==0 branches to 0x22007c4 (RESUME); the target's first instruction is `ldr x8, [x19, #0x28]`, loading the awaiter field. Fallthrough is the initial-entry path.
- file_offset: delta 0x4000 re-derived from this child's own census metadata_targets (9 targets, all delta 0x4000); ELF PT_LOAD cross-check agrees: True. MoveNext file_offset 0x21fc6b0. Every call file_offset in the prior result.json was re-checked against target minus this delta (0 mismatches).
- Cited-address gate over the prior result.json + notes.md (232 addresses checked): 0 failures. Method tokens, file_offset citations and adrp page operands are classified, not counted as instruction addresses.

## Limits

- The DiffableCs file proves existence, structure, fields and the async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- The re-measurement re-verifies the prior census against the fresh .so; it does not extend the census reachable set or name unidentified call targets.
- No `file_offset`, `calls[]` or crosscheck value in this package is copied from a global delta: the delta is re-derived per child from its own census metadata_targets and cross-checked against the ELF program headers.

## Prior work (batch-22) + independent review

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent review (`batch-20-24/review/review_batch-22.json`): verdict **partial**; final tally for the batch: 6 accept / 14 partial — this child is one of the 14 partials. The batch-22 package was NOT sent to GitHub, so the child is still pending in the queue with no attempts, as the shard states.
- Prior verdict reason, verbatim from `prior-batch-22/020013e3/result.json`: "Do NOT accept the exclusion record for this child. The recorded QA/automation exclusion does not hold as stated: the machine awaits ResetWorldAsync_Internal, which sibling record 020013e2 (same batch, verified census + disassembly) proves calls PazuCore.WindowManager.ShowClickBlocker/HideClickBlocker (game code); and the machine itself stores an object produced by two unidentified calls (0x25d6298, 0x25bb278) into a field and marks it UnityEngine.Object.DontDestroyOnLoad — scene-persistence behaviour whose object and producer methods are unknown. 24 of 33 BL targets are unidentified (metadata_methods.jsonl 404 on main). The child stays pending and needs a scope re-decision."
- Review verdict reason, verbatim from `review_batch-22.json`: "0x25d6298 remains uncharacterized after a .so probe; the DontDestroyOnLoad target is an unknown object (U2)."
- Review checks, verbatim: {"calls": "33/33 BL == census; no BLR; no br", "cs_lines": "L102 public static void ShowPanel verified; machine struct L35 verified", "evidence_sha": "census.json == spec SHA; census.bin SHA == census inspection.sha256; owner .cs byte-identical", "file_offset": "delta 0x4000 re-derived from own census (9 metadata_targets)", "instructions": "verified (linear == census reachable)", "named_callees": "QA + mscorlib", "p1_p6": "P1: named callees classified. P2 FAILS: 0x25d6298 uncharacterized. P3: no BLR. P4: trigger QA-only. P5: complete. P6: clean.", "taken_strict": "13 census; 10 extra landing-pad b instructions disclosed", "unresolved_targets": "0x25d6298 UNCHARACTERIZED after probe: 192 bytes, calls 0x33659d0, 0x3bc1cac, 0x335569c, 0x28f9ce4 (all uncharacterized). 0x25bb278 IS characterizable by P2(iii) (pre-RET calls are Unity 0x3cce9f8/0x3ccee18/0x3ccb8d8 + runtime only) — worker missed this, but it does not save the child. 0x24e2280 = await-suspension shape (P2(ii)). DontDestroyOnLoad on an unknown object (U2) + section 6.4 flag (re-evaluate once producers are named)."}
- Prior census: bounded_flow_only; 156 reachable instructions; 33 calls; 9 metadata_targets in the own census (delta 0x4000).
- Full prior package carried verbatim in `prior-batch-22/020013e3/` (files and SHA-256 in `result.json`, section `prior_work.files_batch22`) and the reviewer re-run census in `prior-fresh22/020013e3/` (files in `prior_work.files_fresh22`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

## Prior-work check (other batches)

- batch-02: no child directory for this id.
- batch-03: no child directory for this id.
- batch-04: no child directory for this id.
- batch-25: no child directory for this id.
- batch-26: no child directory for this id.
- batch-27: no child directory for this id.
- batch-20-24/batch-20: no child directory for this id.
- batch-20-24/batch-21: no child directory for this id.
- batch-20-24/batch-23: no child directory for this id.
- batch-20-24/batch-24: no child directory for this id.
- The only prior executed work is batch-22, cited above, plus the independent review and its fresh22 census re-run.

## Divergences (measured in this lote, not inherited)

- **census.json/census.bin exist for this child only in the reviewer re-run.**
  - measured: batch-22/020013e3/ holds claim.json, notes.md and result.json only; the census files live in review/_fresh22/020013e3/ (census.json SHA 035a9e814bbd2f13...).
  - recorded_as: Both locations are carried verbatim (prior-batch-22/ without census files, prior-fresh22/ with them); nothing was moved or renamed.
- **Independent review: worker-missed inventory in the prior record.**
  - review_text_verbatim: 020013e3: 0x25bb278 is characterizable by P2(iii) (pre-RET calls Unity + runtime only). Verdict unaffected (0x25d6298 blocks).
  - recorded_as: Carried verbatim from review_batch-22.json; the finding remains open — this package re-verifies the MoveNext window mechanically but does not probe the named target bodies.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U3) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Identity of 24 of 33 call targets — whether any further game-code dependency hides among them, beyond the transitive PazuCore link already established. The two 0x25xxxxxx targets are the most decision-relevant: they produce the object that gets scene persistence.
  - Evidence: Census calls list (33 BL) vs metadata_targets: only 9 have metadata_targets. Unresolved: 0x1b886e8 (6 sites), 0x1b8885c (0x2200750, 0x2200810), 0x1b88694 (0x22007a0, 0x2200838), 0x24e2280 (0x22007bc, await-suspension wiring), 0x25d6298 (0x22007fc), 0x25bb278 (0x2200824), 0x1b88980 (0x2200888, 0x220088c), 0x3f939e0 (0x22008cc), 0x1b886fc (0x22008dc), 0x1b88dac (0x22008e8), 0x3f939f0 (0x22008f4, 0x2200938), 0x3f93aa0 (0x2200918), 0x3f93ab0 (0x2200930), 0x1c4d150 (0x2200940), 0x1914dc0 (0x2200944).
  - What would resolve it: metadata_methods.jsonl (SHA 7d6a73ce..., 404 on main) mapping each BL target vaddr to a method, plus global-metadata.dat (SHA 1ea14cf5..., 404 on main) for declaring types.
- **U2** — What 0x25d6298 and 0x25bb278 compute — which object is produced (a panel GameObject? a component? a prefab instance?), what the two static-field arguments are, and what the field at offset 8 holds. This is the machine's observable effect on the scene, and it is entirely unidentified.
  - Evidence: BL 0x25d6298 at 0x22007fc (args from two static fields) and BL 0x25bb278 at 0x2200824 (args: the first result + a static field) produce the value stored into field offset 8 and then given DontDestroyOnLoad at 0x220084c. Neither has a metadata target; both sit in the 0x25xxxxxx range, unlike the 0x1b88xxx/0x3f93xxx il2cpp-helper clusters.
  - What would resolve it: metadata_methods.jsonl for both targets; global-metadata.dat for the static fields and the field at offset 8; the Unity object-creation/load records for whatever they resolve to.
- **U3** — Trigger proof — what calls ShowPanel() (panel lifecycle, test code, or something else) and when. The owner is QA panel UI, but that is a naming/scope observation, not a byte-proven call graph.
  - Evidence: Owner .cs has no caller of ShowPanel and 0 StartCoroutine mentions; ShowPanel() is public static void (line 102). The sibling ResetWorld (020013e1) calls ShowPanel after its own await, but that is a different machine's flow, not a caller of this one.
  - What would resolve it: Call-site resolution for ShowPanel() plus the Unity/panel lifecycle wiring; runtime observation if static resolution stays ambiguous.
- **U4** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. The exclusion review is likewise incomplete: it documents the recorded exclusion and the evidence against it, it does not prove what the full dependency set is.
  - Evidence: Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; no T022-T025 record was examined in this run. Parent acceptance lists T024 and T025 as blockers.
  - What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish (especially the call-target mapping U1 and the object producers U2).
- **U5** — Full lifecycle behaviour: the null-check branch's meaning, completion/error/cancel paths beyond the observed branches, Dispose/Current/Reset (async machine: SetStateMachine behaviour), and any memory/callback/dependency effects. Nothing about what happens to the panel or the persisted object on scene change/destruction is measured.
  - Evidence: Disassembly shows one await (of ResetWorldAsync_Internal), state writes 0/-1/-2, SetResult/SetException calls, and a single RET at 0x2200884; SetStateMachine is [DebuggerHidden] and empty in Cpp2IL; the exception path's callees are unresolved (U1).
  - What would resolve it: Resolution of U1/U2, then a full contract built from the recovered MoveNext body plus the sibling windows (ctor, SetStateMachine) and the awaited/producer methods.
- **U6** — Why ten identical branch instructions sit between the throw-path entries (0x2200888-0x2200890) and the exception path entry (0x22008bc) — padding, dead jump-table slots, or another artifact. They are unreachable per the census and were not counted as taken.
  - Evidence: Linear capstone disassembly decodes 0x2200894-0x22008b8 as ten identical 'b #0x22008bc' instructions; the census reachable_addresses list excludes all ten and no census edge targets them.
  - What would resolve it: The inventory's flow extraction notes for this window, or a wider disassembly showing what precedes/follows the window; does not block the verdict (unreachable either way).

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U7: Global-coverage scope statement, not an unknown of this child: it states this record covers exactly one of the parent's machines, which bounds the record's scope rather than blocking this child's exclusion review. (Same justification sustained for group C in lote 27.)

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6)**. Proposed verdict: **accept** (the independent review adjudicates). The child stays pending in the queue.
- Proposed verdict reason: Mechanical gate fully clean against the fresh .so and fresh .cs: window SHA, linear counts, 33/33 BL match, strict taken 13 with RET named separately, dispatch re-measured (cbz state==0 -> RESUME), file_offset delta re-derived from the child's own census. The prior partial contract and its independent review verdict are carried verbatim; the review's characterization note on one producer is recorded and does not change the verdict.
