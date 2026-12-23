# Notes — T026/STATE_MACHINE/020013ee

- Machine: `<TestBuildingByLevelTypeAsync_Internal>d__14` — Reconcile lifecycle PWC.QA.RTA.RTALevelsTester::<TestBuildingByLevelTypeAsync_Internal>d__14
- Owner: `PWC.QA.RTA.RTALevelsTester` (type_definition_index 5100, type_token 0x020013ee)
- Queue: state `pending`, disposition `excluded_reimplementation_scope_only`, kind `async_metadata_interface`; dependencies T022, T023, T024, T025.
- Base of this package: main HEAD eee8f52f (merge of PR #299), index rev 2425, fragment T026 rev 2289–2425 (SHA `54c24661…`, counts 353/0/97/0/0/450). Drift note: no drift since the PR #299 merge; index rev 2425 and the T026 fragment re-verified by fresh download of reports/recon/tasks/T026.json (SHA-256 match) 2026-12-23 08:34.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTALevelsTester.cs` — 11284 bytes, blob `0db6b51e6d63acf0dc07b6182f4c9205bdd04965`, SHA-256 `0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8` (verified against main via the contents API + fresh download; byte-identical to the prior owner.cs).
- Machine struct: lines 143-170. Implements `IAsyncStateMachine`.
- Fields:
  - `public int <>1__state; //Field offset: 0x0` (line 145)
  - `public AsyncTaskMethodBuilder<List`1<String>> <>t__builder; //Field offset: 0x8` (line 146)
  - `public Type buildingType; //Field offset: 0x20` (line 147)
  - `public LevelType levelType; //Field offset: 0x28` (line 148)
  - `public string parentDirectory; //Field offset: 0x30` (line 149)
  - `public string worldName; //Field offset: 0x38` (line 150)
  - `private <>c__DisplayClass14_0 <>8__1; //Field offset: 0x40` (line 151)
  - `public bool runWithSwitchers; //Field offset: 0x48` (line 152)
  - `private List<String> <errors>5__2; //Field offset: 0x50` (line 153)
  - `private string <filesName>5__3; //Field offset: 0x58` (line 154)
  - `private string <directory>5__4; //Field offset: 0x60` (line 155)
  - `private RTALogger <logger>5__5; //Field offset: 0x68` (line 156)
  - `private string <clickBuildErrorMessage>5__6; //Field offset: 0x70` (line 157)
  - `private string <sceneLoadError>5__7; //Field offset: 0x78` (line 158)
  - `private string <error>5__8; //Field offset: 0x80` (line 159)
  - `private TaskAwaiter <>u__1; //Field offset: 0x88` (line 160)
  - `private TaskAwaiter<String> <>u__2; //Field offset: 0x90` (line 161)
  - `private LevelLevelSwitcher[] <switchers>5__9; //Field offset: 0x98` (line 162)
  - `private int <i>5__10; //Field offset: 0xA0` (line 163)
- Iterator link: `[AsyncStateMachine(typeof(<TestBuildingByLevelTypeAsync_Internal>d__14))]` at line 268; declaring method (line 269): `private static Task<List`1<String>> TestBuildingByLevelTypeAsync_Internal(LevelType levelType, Type buildingType, string worldName, string parentDirectory, bool runWithSwitchers) { }`.
- MoveNext: line 165 — `private override void MoveNext() { }` (empty stub in DiffableCs output). SetStateMachine: line 168, `[DebuggerHidden]` (line 167).
- StartCoroutine mentions in file: 0.

## Disassembly re-measurement (lote 28, fresh .so)

- libil2cpp.so fresco: 74.680.624 B, SHA `b63661fa…` (== input_ref da fila; `il2cpp_in/libil2cpp.so` on main). ELF code delta (sections .text/.il2cpp/.plt): 0x4000; .rodata delta 0x0 (PT_LOAD 1).
- MoveNext: vaddr 0x2206220, file_offset 0x2202220 (delta 0x4000, re-derived from this child's own census metadata_targets (103 pinned, all delta 0x4000)).
- Window: start 0x2206220, exclusive stop 0x2208614, 9204 bytes, SHA `f8e2e2e5ddf5…`; window SHA matches the census inspection SHA: True; window bytes byte-identical to the prior .bin: True; .bin SHA matches inspection SHA: True.
- Linear disassembly: 2301 instructions; census reachable set: 1936; reachable_not_disassembled: []; linear_not_reachable: 365 instructions.
- Strict taken: 208 {'tbnz': 9, 'b.cond': 10, 'cbz': 71, 'b': 37, 'cbnz': 51, 'tbz': 30} (census taken: 208; sites match census: True). RET is counted separately, never as taken: ['0x2207540'] (1; census RET sites: ['0x2207540']).
- Calls crosscheck: census 414 vs fresh linear 414; mismatch: []; fresh extra calls: 0.
- Census verbatim: status `bounded_flow_only`; edges by kind {'fallthrough': 1897, 'taken': 208, 'BR': 1, 'RET': 1}; unknown_control []; exception_edges_recovered False; complete_body_proven False.
- Census assumptions (verbatim):
  - All calls may return for this local graph; nonreturning/throwing callees are not classified.
  - A next-metadata-start/capped range is an inspection bound, not body extent proof.
  - State dispatch/yield/field semantics have not been recovered by this graph extraction.
- Async completion pattern (shape observation only): 0x220738c (mov w8, #-2; then mov x0, x19), 0x2207478 (mov w8, #-2; then mov x0, x19) — each site decodes `mov w8, #-2`; no state/yield semantics are claimed.
- BL target 0x1914dc0: site(s) ['0x2207470'] (1 call); last call of the window: False. Bytes at file offset 0x1910dc0 in the in-repo .so do not decode as ARM64 (prior D2).

## Dispatch (async) — re-measured

- Kind: jump table. State load: `ldr w8, [x19]` at 0x22063fc.
- Sequence:
  - 0x22063fc ldr w8, [x19]
  - 0x2206400 adrp x29, #0x41ca000
  - 0x2206404 adrp x25, #0x41ac000
  - 0x2206408 ldr x29, [x29, #0xfd0]
  - 0x220640c ldr x25, [x25, #0xd10]
  - 0x2206410 cmp w8, #0x16
  - 0x2206414 b.hi #0x22066c4
  - 0x2206418 adrp x9, #0xb56000
  - 0x220641c add x9, x9, #0x650
  - 0x2206420 adr x10, #0x2206430
  - 0x2206424 ldrb w11, [x9, x8]
  - 0x2206428 add x10, x10, x11, lsl #2
  - 0x220642c br x10
- cmp max state: 22 (23 states); table vaddr 0xb56650, file_offset 0xb56650 (.rodata, delta 0x0), 1-byte entries (ldrb), base 0x2206430, table SHA-256 `63f73681e55c…`.
- Resume entries (state == 0 → RESUME at the state-0 target; every entry loads an awaiter field whose offset matches the .cs):
  - state 0: entry 0x0 → 0x2206430 — `ldr x8, [x19, #0x88]`; instruction start: True; in census reachable: False; resume stub: 5 insns (ldr x8, [x19, #0x88]; mov w9, #-1; str x8, [sp, #0x18]; str xzr, [x19, #0x88]; str w9, [x19]).
  - state 1: entry 0x5c → 0x22065a0 — `ldr x8, [x19, #0x90]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x90]; mov w9, #-1; str x8, [sp, #0x10]; str xzr, [x19, #0x90]; str w9, [x19]; b #0x22068d8).
  - state 2: entry 0x44 → 0x2206540 — `ldr x8, [x19, #0x88]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x88]; mov w9, #-1; str x8, [sp, #0x18]; str xzr, [x19, #0x88]; str w9, [x19]; b #0x2206978).
  - state 3: entry 0x50 → 0x2206570 — `ldr x8, [x19, #0x90]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x90]; mov w9, #-1; str x8, [sp, #0x10]; str xzr, [x19, #0x90]; str w9, [x19]; b #0x2206a2c).
  - state 4: entry 0x32 → 0x22064f8 — `ldr x8, [x19, #0x90]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x90]; mov w9, #-1; str x8, [sp, #0x10]; str xzr, [x19, #0x90]; str w9, [x19]; b #0x2206aa8).
  - state 5: entry 0x6e → 0x22065e8 — `ldr x8, [x19, #0x88]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x88]; mov w9, #-1; str x8, [sp, #0x18]; str xzr, [x19, #0x88]; str w9, [x19]; b #0x2206b48).
  - state 6: entry 0x80 → 0x2206630 — `ldr x8, [x19, #0x90]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x90]; mov w9, #-1; str x8, [sp, #0x10]; str xzr, [x19, #0x90]; str w9, [x19]; b #0x2206c50).
  - state 7: entry 0x56 → 0x2206588 — `ldr x8, [x19, #0x88]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x88]; mov w9, #-1; str x8, [sp, #0x18]; str xzr, [x19, #0x88]; str w9, [x19]; b #0x2206d0c).
  - state 8: entry 0x92 → 0x2206678 — `ldr x8, [x19, #0x88]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x88]; mov w9, #-1; str x8, [sp, #0x18]; str xzr, [x19, #0x88]; str w9, [x19]; b #0x22075c8).
  - state 9: entry 0x3e → 0x2206528 — `ldr x8, [x19, #0x90]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x90]; mov w9, #-1; str x8, [sp, #0x10]; str xzr, [x19, #0x90]; str w9, [x19]; b #0x2207648).
  - state 10: entry 0x8c → 0x2206660 — `ldr x8, [x19, #0x88]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x88]; mov w9, #-1; str x8, [sp, #0x18]; str xzr, [x19, #0x88]; str w9, [x19]; b #0x22076e8).
  - state 11: entry 0x2c → 0x22064e0 — `ldr x8, [x19, #0x90]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x90]; mov w9, #-1; str x8, [sp, #0x10]; str xzr, [x19, #0x90]; str w9, [x19]; b #0x22077c4).
  - state 12: entry 0x38 → 0x2206510 — `ldr x8, [x19, #0x90]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x90]; mov w9, #-1; str x8, [sp, #0x10]; str xzr, [x19, #0x90]; str w9, [x19]; b #0x22077fc).
  - state 13: entry 0x7a → 0x2206618 — `ldr x8, [x19, #0x88]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x88]; mov w9, #-1; str x8, [sp, #0x18]; str xzr, [x19, #0x88]; str w9, [x19]; b #0x220789c).
  - state 14: entry 0x26 → 0x22064c8 — `ldr x8, [x19, #0x90]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x90]; mov w9, #-1; str x8, [sp, #0x10]; str xzr, [x19, #0x90]; str w9, [x19]; b #0x2207950).
  - state 15: entry 0x4a → 0x2206558 — `ldr x8, [x19, #0x90]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x90]; mov w9, #-1; str x8, [sp, #0x10]; str xzr, [x19, #0x90]; str w9, [x19]; b #0x22079cc).
  - state 16: entry 0x20 → 0x22064b0 — `ldr x8, [x19, #0x88]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x88]; mov w9, #-1; str x8, [sp, #0x18]; str xzr, [x19, #0x88]; str w9, [x19]; b #0x2207b58).
  - state 17: entry 0x62 → 0x22065b8 — `ldr x8, [x19, #0x88]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x88]; mov w9, #-1; str x8, [sp, #0x18]; str xzr, [x19, #0x88]; str w9, [x19]; b #0x2207b8c).
  - state 18: entry 0x86 → 0x2206648 — `ldr x8, [x19, #0x88]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x88]; mov w9, #-1; str x8, [sp, #0x18]; str xzr, [x19, #0x88]; str w9, [x19]; b #0x2207bc0).
  - state 19: entry 0x9f → 0x22066ac — `ldr x8, [x19, #0x90]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x90]; mov w9, #-1; str x8, [sp, #0x10]; str xzr, [x19, #0x90]; str w9, [x19]; b #0x2207c08).
  - state 20: entry 0x68 → 0x22065d0 — `ldr x8, [x19, #0x88]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x88]; mov w9, #-1; str x8, [sp, #0x18]; str xzr, [x19, #0x88]; str w9, [x19]; b #0x2207ce8).
  - state 21: entry 0x74 → 0x2206600 — `ldr x8, [x19, #0x90]`; instruction start: True; in census reachable: False; resume stub: 6 insns (ldr x8, [x19, #0x90]; mov w9, #-1; str x8, [sp, #0x10]; str xzr, [x19, #0x90]; str w9, [x19]; b #0x2207d34).
  - state 22: entry 0x98 → 0x2206690 — `ldr x8, [x19, #0x90]`; instruction start: True; in census reachable: False; resume stub: 7 insns (ldr x8, [x19, #0x90]; mov w9, #-1; add x20, sp, #0x10; str x8, [sp, #0x10]; str xzr, [x19, #0x90]; str w9, [x19]; b #0x2207dac).
- Census gap: 0/23 resume targets are in the census reachable set; 138 resume-stub instructions lie outside it (the census graph did not follow the BR edge).

## calls[] (regenerated from the fresh linear disassembly)

- Total: 414 calls (census: 414), 57 distinct targets; resolved: 103 calls / 30 distinct (census metadata_targets, verbatim); unresolved: 311 calls / 27 distinct (file_offset derived by this child's own measured delta 0x4000).
- By classification (distinct targets / calls): il2cpp_helper_thunk_cluster 10/233; plt_stub 4/5; real_method_prologue_unresolved 41/174; ret_first_stub 1/1; undecodable_in_inrepo_so 1/1.
- Classification rule (mechanical, validated 187/187 against the batch-23 prior calls[] before use): no-decode → undecodable_in_inrepo_so; inside .plt (section headers of the fresh .so) → plt_stub; first insn `ret` → ret_first_stub; bare `b` / no-op-mov+`b` / str-push+bl plumbing → il2cpp_helper_thunk_cluster; otherwise real_method_prologue_unresolved. No address-range literal is used except .plt from the ELF headers.
- Game-code callees (central check (a), verified site-by-site against the regenerated calls[]):
  - PWC.CoreExtensions.GetSceneName: target 0x206a798, count 2, sites ['0x220675c', '0x2206898'] — match with prior: True.
  - PazuCore.WindowManager.HideClickBlocker: target 0x1cb12f8, count 2, sites ['0x220759c', '0x2207b1c'] — match with prior: True.
  - PWC.GameSceneManager.GetActiveSceneName: target 0x2072c64, count 1, sites ['0x2207770'] — match with prior: True.
- ret_first_stub targets (first instruction at the target is `ret`; a real prologue at target+4 belongs to the following method): 0x339a46c (x1, System.Object..ctor).
- Unresolved tail: 311 calls / 27 distinct targets have no metadata_targets in the census; the local metadata table resolves none of them either (see below). No claim is made about what they are.

## Local metadata crosscheck

- metadata_methods.jsonl (local only, 404 on main): 120743 lines, 110407 with vaddr, 10336 null-vaddr; delta counts {'0x4000': 110407} (all 0x4000); SHA `7d6a73ceae5f…` (== queue input_ref). global-metadata.dat local SHA `1ea14cf5829d…` (== queue input_ref).
- Census-resolved targets agreeing with the local table: 30; disagreements: []. Local-table resolved: 103 calls / 30 distinct — exactly the census-resolved set, nothing further.
- Consequence: U1 stands unchanged. Repo-side resolution still needs the file in the repo (404 on main); the local crosscheck is local-only evidence, SHA-pinned, and does not close any unknown by itself.

## Limits

- MoveNext body is an empty stub in the DiffableCs output; no state, transition, yield or error path is established from that file.
- No lifecycle/temporal contract is claimed in this package for this child.
- The hidden-dependency proof is NOT PROVEN: the callee inventory is incomplete (see U1) and resolved callees already reach game code (see disassembly.game_code_callees_verified).
- Prior contract is PARTIAL; it does not certify the lifecycle and does not propose done.
- No claim is made about what the unresolved BL targets are (thunk cluster, PLT stubs, 0x1914dc0, ret-first stubs, real-method prologues without MethodDefs).

## Prior work (batch-22)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12.
- Independent review (`batch-20-24/review/review_batch-22.json`): verdict **partial**; final tally for the batch: 8 accept / 12 partial — this child is one of the 12 partials. The batch-22 package was NOT sent to GitHub, so the child is still pending in the queue with no attempts, as the shard states.
- Prior census: census reachable 1936 instructions; 414 call sites, 103 metadata_targets.
- Verdict reason, verbatim from `prior-batch-22/result.json`: "MoveNext calls game code outside QA scope: BL at 0x220675c and 0x2206898 target 0x206a798 (PWC.CoreExtensions.GetSceneName, x2), BL at 0x220759c and 0x2207b1c target 0x1cb12f8 (PazuCore.WindowManager.HideClickBlocker, x2), and BL at 0x2207770 targets 0x2072c64 (PWC.GameSceneManager.GetActiveSceneName) — all census metadata_targets, confirmed by independent capstone disassembly of the verified .bin. A required-scope dependency is therefore hidden behind the recorded QA/automation exclusion. It also invokes sibling batch-22 child 020013e9's local-function machine twice (sites 0x22068b4 and 0x22077d8 -> 0x2201950), and that sibling is itself partial. hidden_dependency_proof is NOT PROVEN; the exclusion record cannot be accepted as done. The child stays pending, documented."
- Review verdict reason, verbatim from `review_batch-22.json`: "0x28fb570 remains uncharacterized (calls a method with 3x BLR x9 virtual dispatch); jump table resolved 23/23 is not the ground."
- Review residuals (uncharacterized targets remaining after all same-address pins, verbatim from the review reason): 0x23f7824, 0x23fe8c4, 0x28fb570.
- Review checks, verbatim: {"calls": "414/414 BL == census; no BLR in the machine window; no br except the jump table", "evidence_sha": "census.json == spec SHA; census.bin SHA == census inspection.sha256; owner .cs byte-identical", "file_offset": "delta 0x4000 re-derived from own census (103 metadata_targets)", "instructions": "linear window has 365 extra instructions (awaiter resume-entry blocks, no calls hidden)", "jump_table": "br x10 at 0x220642c — jump table resolved 23/23 state targets, all real instructions (ldr awaiter-field loads); table bytes at file_offset 0xb56650 verified against the .so (23 entries) and state_targets == base + entry*4 verified.", "named_callees": "GetSceneName / HideClickBlocker / GetActiveSceneName QA->game (not the ground)", "p1_p6": "P1: named callees classified. P2 FAILS: 0x28fb570 uncharacterized (and the 0x23f7824/0x23fe8c4 shape classification is not needed to decide). P3: no BLR in the machine window. P4-P6: clean.", "taken_strict": "verified; landing-pad b-chains disclosed", "unresolved_targets": "3 targets: 0x23f7824/0x23fe8c4 are await-suspension shape family (P2(ii), same as 0x23edc08 — but with the extra 0x307bb04/0x2fdee40 leg); 0x28fb570 is NOT characterizable: 112 bytes, calls 0x28fa424 (which itself contains 3x BLR x9 virtual dispatch + calls 0x3368d80, 0x24acba4, 0x3378928) + 0x337a1b0/0x3377e90/0x3379efc/0x336fcac/0x3378710."}
- Full prior package carried verbatim in `prior-batch-22`, `prior-batch-22-fresh22/` (files and SHA-256 in `result.json`, section `prior_work.files`).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.
- The prior package was NOT sent to GitHub (`SEND_STOPPED_2026-12-12_batch20-24.md`); the child is still pending in the queue with no attempts, as the shard states (attempts=[], review=null). Discrepancy recorded, not corrected: the live queue record still shows attempts=[] / review=null although this work exists — the work was never imported into the queue.

## Prior-work check (other batches)

- No executed work on this child in batch-02, batch-03 or batch-04: the id appears there only in queue-snapshot files (`tasks_main.json`, `tasks_fresh.json`, review snapshots) — no child directory, no result/claim/notes.
- No work in batch-20, batch-21 or batch-24 (no child directory for this id).
- No work in batch-25 or batch-26 (the id appears only in queue-snapshot T026.json files). No work in batch-27 (children list does not include this id).
- The only prior executed work is batch-22 (+ the _fresh22 re-downloads), cited above.

## Blocking unknowns

The blocking set is the prior contract's unknown ids, minus the exclusions below. The scheduler unknown (U6) is listed as a blocker, not a detail, per the lote-26 scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Hidden required dependencies: this QA machine reads game scene names, toggles the game's click-blocker UI overlay and queries the active game scene. Whether the exclusion still holds for a QA machine that drives game UI/scene state, and what those contracts are, is unresolved.
  - Evidência (verbatim do prévio): Census flow.calls + capstone disassembly: BL sites 0x220675c and 0x2206898 target 0x206a798 (PWC.CoreExtensions.GetSceneName, token 0x0600561e, def idx 22045); BL sites 0x220759c and 0x2207b1c target 0x1cb12f8 (PazuCore.WindowManager.HideClickBlocker, token 0x060010f5, def idx 4340); BL site 0x2207770 targets 0x2072c64 (PWC.GameSceneManager.GetActiveSceneName, token 0x06005705, def idx 22276). Owner .cs never mentions any of the three.
  - O que resolveria: A scope ruling on QA machines that call game UI/scene helpers, plus the CoreExtensions.GetSceneName, WindowManager.HideClickBlocker and GameSceneManager.GetActiveSceneName contracts (game scope), then a re-check of this exclusion record against them.
  - Lote-28 update: numbers re-measured and unchanged (resolved 103 calls / 30 distinct; unresolved 311 calls / 27 distinct); the local metadata table resolves nothing further.
- **U2** — Dependency unknowns T022, T023, T024, T025 — T024 is pending/unreconciled and T025 is partial (parent acceptance blockers); T022/T023 not examined here. Final certification depends on them.
  - Evidência (verbatim do prévio): Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; attempts=[], review=null. No T022-T025 record was examined in this run.
  - O que resolveria: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish.
- **U3** — Complete MoveNext body — what lies past 0x2208614, the full extent of each state's handler, and whether the 365 non-reachable linear instructions are dead code or missed flow.
  - Evidência (verbatim do prévio): Census inspection: start 0x2206220, exclusive_stop 0x2208614 == next_metadata_start, bytes 9204, capped false, complete_body_proven false. 365 linearly disassembled instructions are not in the census reachable set; the 23 jump-table resume entries are among the missing. Last window instruction is 0x2208610 b #0x2207358 (backward branch).
  - O que resolveria: Disassembly past next_metadata_start with a proven body extent, plus a reachability re-check that follows the resolved jump-table targets.
- **U4** — Per-state behavior after the resume entry: await order, GetResult handling, completion/error/cancel behavior, and which awaiter resumes which state beyond the entry load. No state values or transitions are claimed.
  - Evidência (verbatim do prévio): Jump-table dispatch resolved (see jump_table_resolved): 23 states, each resume entry loads one awaiter field (<>u__1 at 0x88 or <>u__2 at 0x90). Census assumptions still say state dispatch/yield/field semantics have not been recovered by the graph extraction; the resume blocks after each ldr were not analyzed.
  - O que resolveria: Resolution of U3 plus awaiter/state-field analysis of each state's handler block starting at the 23 resolved targets.
  - Lote-28 update: the jump-table gap is re-confirmed — 0/23 resume targets in the census reachable set; 138 resume-stub instructions outside it; table entries re-read from the fresh .so and identical to the prior list.
- **U5** — Exception behavior: which callees throw or never return, and what happens to the async task on failure.
  - Evidência (verbatim do prévio): Census flow: exception_edges_recovered false; every call carries exceptions 'not modeled' and returns 'assumed for local fallthrough only'.
  - O que resolveria: Exception-edge recovery for the full body (requires the exception table / metadata_methods.jsonl, currently 404 on main).
- **U6** — Entry/factory — who calls this private entry, when, and whether any scheduler ever drives this machine. The start function alone does not certify async execution.
  - Evidência (verbatim do prévio): Start function lines 268-269 carries [AsyncStateMachine]; body empty in Cpp2IL; no caller of TestBuildingByLevelTypeAsync_Internal is visible in RTALevelsTester.cs (private static entry). No StartCoroutine mention in the file (grep 0). NOTE: the reverse direction IS measured — this machine's MoveNext calls sibling child 020013e9's local-function entry twice (sites 0x22068b4, 0x22077d8 -> 0x2201950) — but who calls THIS entry remains unknown.
  - O que resolveria: Call-site resolution for TestBuildingByLevelTypeAsync_Internal across the codebase (notably the TestWorldByNameAndGetErrorsAsync_Internal machine) plus the driver/scheduler contract.
  - Lote-28 update: the dispatch is re-measured (jump table, 23 states); the direct caller of the private static entry is still not established — no caller is visible in the owner file.
- **U7** — Identity of the immediate-BL targets without metadata_targets — runtime thunks, type/method resolution helpers, or further game/QA calls. No claim is made about what they are.
  - Evidência (verbatim do prévio): 414 reachable calls; 103 call entries carry census metadata_targets. The remaining immediate-BL targets have no metadata_target. metadata_methods.jsonl is 404 on main. No BLR in this window; the one BR (0x220642c) was resolved via the jump table in this run.
  - O que resolveria: metadata_methods.jsonl (SHA 7d6a73ce..., 404 on main, user PC/Drive only) mapping each target vaddr to a method, plus global-metadata.dat for type arguments.
- **U8** — QA boundary — the machine is QA-owned and is the per-building test driver, but it reads and drives game scene/UI state and depends on a sibling machine whose own exclusion review failed; the boundary is not clean for this machine.
  - Evidência (verbatim do prévio): Owner is PWC.QA.RTA.RTALevelsTester (QA RTA tooling); the machine drives game UI/scene state (HideClickBlocker, GetActiveSceneName, GetSceneName), invokes sibling QA child 020013e9 (partial) and another T026 machine (TestSwitcherFlowAsync_Internal).
  - O que resolveria: Resolution of U1, U6 and U7, plus the verdict of sibling child 020013e9 and the TestSwitcherFlowAsync_Internal machine: once every callee is identified, the boundary can be drawn from measured calls instead of namespace names.

Excluded from `blocking_unknowns[]` (not blockers of this child):

- U9: Global-coverage scope statement, not an unknown of this child: it states that this record covers exactly one machine of the parent inventory (449 children), which is a scope boundary, not a fact that blocks certifying this child. Precedent: the lote 27 group C removal of the same global-coverage id was verified and SUSTAINED by the independent re-review (batch-27-verdicts.md).

## Divergences vs prior (measured in this run)

- **Independent-review file labels this child with a different machine/owner.**
  - review_label: <GetAllLevelsToTestAsync>d__? (RTAPanelUIHandler, async; GetSceneName/HideClickBlocker/GetActiveSceneName)
  - queue_and_census: <TestBuildingByLevelTypeAsync_Internal>d__14 / PWC.QA.RTA.RTALevelsTester
  - recorded_as: The review's checks themselves match this child (call counts, named callees and delta counts agree with this child's own census), so the verdict attaches to this child; the label is a mislabel in the review file, recorded here and not corrected there.
- **Independent review: characterization note on unresolved targets.**
  - review_text_verbatim: 3 targets: 0x23f7824/0x23fe8c4 are await-suspension shape family (P2(ii), same as 0x23edc08 — but with the extra 0x307bb04/0x2fdee40 leg); 0x28fb570 is NOT characterizable: 112 bytes, calls 0x28fa424 (which itself contains 3x BLR x9 virtual dispatch + calls 0x3368d80, 0x24acba4, 0x3378928) + 0x337a1b0/0x3377e90/0x3379efc/0x336fcac/0x3378710.
  - recorded_as: Carried verbatim from review_batch-22.json. 0x23f7824/0x23fe8c4 classify by await-suspension shape family (P2(ii), same as 0x23edc08 — but with the extra 0x307bb04/0x2fdee40 leg); 0x28fb570 is NOT characterizable and blocks promotion. Verdict unaffected (partial).

- **D-jt-confirmed — Jump-table census gap re-confirmed (prior already recorded it)**: 0/23 jump-table targets in census reachable set; 138 resume-stub instructions outside the reachable set; table entries re-read from the fresh .so and identical to the prior list
- **D-ee-completion — Async completion sites measured (prior listed none)**: Two `mov w8, #-2` completion-epilogue sites measured in this run (see disassembly.async_completion_pattern); shape observation only, no state/yield semantics claimed.

## Regras aplicadas

- Scheduler as blocker: the scheduler unknown (U6) stays in `blocking_unknowns[]`; no prior id was removed without a per-id justification in "Excluded from blocking_unknowns[]" above.
- Every address cited in this package comes from the fresh disassembly, from the census verbatim, or from a verbatim prior quote (marked as such); no hex was hand-typed into the prose.
- `file_offset` is present for MoveNext and for every entry of `calls[]`, re-derived from this child's own census metadata_targets (delta 0x4000); never copied from a global delta.
- Strict taken vs RET: RET is named separately and never counted as taken (taken 208, RET 1).
- U-ids are semantically unique within this child (one unknown text per id, copied verbatim from the prior).
- Metadata table header labels: par 10 = parameters, par 11 = fields, stride 12 (recorded as the standing rule; no table-header label was rewritten in this package).
- Non-token block: 6.390 entries (the "6.389" in the source doc was an off-by-one; corrected). This count does not affect the numbers of this child.
- Zero-target census rule: not triggered here — this child's census carries 103 metadata_targets, so the delta was re-derived, not judged.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. The child stays pending in the queue.
- Proposed verdict (worker, to be adjudicated by independent review): **accept-partial** — the prior contract is partial, the hidden-dependency proof is NOT PROVEN, and no lifecycle is certified. No child becomes done in this lote.
