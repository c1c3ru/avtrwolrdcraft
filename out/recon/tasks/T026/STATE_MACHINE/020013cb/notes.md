# Notes — T026/STATE_MACHINE/020013cb (lote 28, Grupo B)

Machine: `<MoveCamera>d__3`, typedef 5065, token `0x020013cb`, owner `PWC.QA.Autoplay.QAAutoPlayUtils`. Base: index rev 2425, T026 rev 2289–2425 (SHA `54c246614c2f…`, counts 353/0/97/0/0/450); queue counts 743/11/175/20/1, total 950. Child state `pending`, disposition `excluded_reimplementation_scope_only`, dependencies `T022, T023, T024, T025`. Local work only: no GitHub write, no queue modification, no clone, no repo code executed.

**Proposed verdict: accept** — the batch-22 partial contract is confirmed by independent mechanical re-measurement from the fresh libil2cpp.so (see the gate below); the blocking set is carried in full with no silent narrowing; the claim stays `pending_candidate` and the child stays pending. Independent review adjudicates.

## Mechanical gate (this run)

- libil2cpp.so downloaded fresh: 74,680,624 bytes, SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` (matches the expected SHA and the queue input_ref).
- MoveNext window 0x21fc528..0x21fc818 (752 bytes): SHA-256 of the fresh .so bytes matches the census inspection.sha256: True.
- Linear disassembly (capstone 5.0.7): 188 instructions; census reachable: 188; reachable-not-disassembled: []; linear-not-reachable: 0 ().
- Strict taken count: 21 (census taken: 21); taken sites match the census: True. RET named separately, never counted as taken: 0x21fc810 (1).
- Calls: 26 fresh (census: 26); mismatches vs census: []; extra fresh calls vs census: 0.
- Resolved BL sites (local metadata table): 9 (9 distinct targets); unresolved BL sites: 16 (6 distinct targets).
- file_offset delta: 0x4000 (re-derived from this child's own census metadata_targets (9 pinned)). MoveNext file_offset: 0x21f8528.
- Metadata table (local, SHA 7d6a73ce…): 120,743 lines, 110,407 entries with a vaddr; all 110,407 give delta 0x4000. Table vaddr range 0x1c51210..0x3f9323c; no entry with vaddr in (0x23dcc04, 0x31956a4).
- State dispatch re-measured: 0x21fc5a0 ldr w8, [x19, #0x10]; 0x21fc5a4 cmp w8, #1; 0x21fc5a8 b.eq #0x21fc6e4; 0x21fc5ac cbnz w8, #0x21fc6dc.

## DiffableCs evidence

- File: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayUtils.cs` — 12318 bytes, SHA `4736b274fb8fde52…` (fresh download, identical to the batch-22 copy).
- Machine class: lines 191-227: `private sealed class <MoveCamera>d__3 : IEnumerator<Object>, IEnumerator, IDisposable`.
- Fields (line: text):
- MoveNext() line 213 (empty body in Cpp2IL); .ctor line 211; get_Current() lines 216, 219; Reset() line 222; Dispose() line 225.
- Start function: [IteratorStateMachine(typeof(<MoveCamera>d__3))] (line 411); `public static IEnumerator MoveCamera(float amount, Action onLoopAction = null) { }` (line 412).
- Closure: lines 86-96; lambda lines: 92, 94.
- StartCoroutine mentions in the owner file: 0; StopCoroutine: 0. No caller of the start function is visible in this file.
- What the .cs does NOT show: no MoveNext bytes, no state values, no yield order, no completion/error/cancel behavior, no Dispose/Current/Reset behavior, no factory/ctor bytes, no evidence that any code in the game ever runs this machine.

## Disassembly (flow, copied verbatim from the prior record unless marked batch-28)

- Entry: sub sp,sp,#0x70 with register saves, then class-init guards (BL 0x1b886e8 at 0x21fc558-0x21fc594, guarded by the flag byte at [x20,#0x59f]).
- State dispatch: 0x21fc5a0 ldr w8,[x19,#0x10]; 0x21fc5a4 cmp w8,#1; 0x21fc5a8 b.eq 0x21fc6e4 (state==1); 0x21fc5ac cbnz w8,0x21fc6dc (any other state incl. -1 -> return false).
- State 0 (0x21fc5b0): state=-1; allocate a closure (BL 0x1b88970 + System.Object..ctor at 0x21fc5c4/0x21fc5d0); amount field +0x20 checked against 0.0f (ldr s0,[x19,#0x20]; fcmp s0,#0.0; b.eq 0x21fc6dc at 0x21fc5d4-0x21fc5dc — amount==0 returns false); load the camera-bounds target through the [x23] vtable path; BL Component.get_transform 0x3cc84a8 at 0x21fc61c + BL Transform.get_position 0x3cd4584 at 0x21fc628; Camera.get_main (BL 0x3ca4a80 at 0x21fc674); BL PWC.PWCUtils.GetCameraBounds 0x2081dbc at 0x21fc6a8 (bounds result on the stack at sp+8); float compares against the bounds (b.le 0x21fc6f4, b.le 0x21fc720); onLoopAction delegate invoke BLR x9 at 0x21fc71c (x9=[x8,#0x18] method pointer, x0=[x8,#0x40] target, x1=[x8,#0x28], loaded from the field at +0x28 at 0x21fc710-0x21fc718) on the in-range paths; build a System.Action delegate (BL 0x1b88970 at 0x21fc754 + System.Action..ctor at 0x21fc770) for the tween callback; BL PWC.CameraMovementClampper.TweenToXPosition 0x206d4bc at 0x21fc790 with s0 = computed X and s1 = float from .rodata (adrp 0xb30000, ldr s1,[x8,#0x110] at 0x21fc778-0x21fc77c); Environment.get_StackTrace (BL 0x339e360 at 0x21fc798); build the WaitFor arguments (BL 0x2b2b114 at 0x21fc7cc); BL QAAutoPlayUtils.WaitFor 0x21f9880 at 0x21fc7dc; result stored to Current (+0x18) with write barrier; state=1 (stur w0,[x19,#-8] at 0x21fc7f4); return true.
- State 1 (0x21fc6e4): w0=0, state=-1, return false (b 0x21fc7f8).
- Epilogue 0x21fc7f8-0x21fc810 RET. Null-failure helper BL 0x1b88980 at 0x21fc814, reached via the cbz sites at 0x21fc614, 0x21fc620, 0x21fc62c, 0x21fc664 and 0x21fc774.

Resolved call targets in this run (site: name — file_offset basis in result.json):
- 0x21fc5d0: System.Object..ctor (0x339a46c)
- 0x21fc61c: UnityEngine.Component.get_transform (0x3cc84a8)
- 0x21fc628: UnityEngine.Transform.get_position (0x3cd4584)
- 0x21fc674: UnityEngine.Camera.get_main (0x3ca4a80)
- 0x21fc6a8: PWC.PWCUtils.GetCameraBounds (0x2081dbc)
- 0x21fc770: System.Action..ctor (0x32cd13c)
- 0x21fc790: PWC.CameraMovementClampper.TweenToXPosition (0x206d4bc)
- 0x21fc798: System.Environment.get_StackTrace (0x339e360)
- 0x21fc7dc: PWC.QA.Autoplay.QAAutoPlayUtils.WaitFor (0x21f9880)
Unresolved BL targets (site count per target is in result.json; file_offset derived, NOT metadata-pinned): 0x1b88694, 0x1b886e8, 0x1b8885c, 0x1b88970, 0x1b88980, 0x2b2b114.

## file_offset

- Delta 0x4000: re-derived from this child's own census metadata_targets (9 pinned).
- MoveNext: vaddr 0x21fc528 → file_offset 0x21f8528.
- calls[] file_offset policy: verbatim from census metadata_targets where pinned; verbatim from the local metadata table where newly resolved in batch-28; derived by the delta (flagged as derived) otherwise; BLR has file_offset null (indirect call, no target).

## Prior work (batch-22, carried verbatim)

- Base: main HEAD 5b583264, queue rev 2210, 2026-12-12. Verdict: **partial**.
- Verdict reason, verbatim from `prior-batch-22/020013cb/result.json`: "Exclusion reviewed as recorded, but hidden_dependency_proof is NOT PROVEN — and for this child the gap is concrete: the measured MoveNext directly calls PWC game code (PWCUtils.GetCameraBounds, CameraMovementClampper.TweenToXPosition), invokes a delegate whose concrete target is unknown (BLR at 0x21fc71c), and has one unidentified direct call (BL 0x2b2b114), so the recorded QA/automation exclusion cannot be certified to hide no required dependency. The trigger question is additionally unclosed (no caller enumerable without metadata_methods.jsonl, 404 on main). The child therefore stays pending, documented, with explicit unknowns."
- Prior census: bounded_flow_only, reachable 188 instructions, 26 call sites, 9 metadata_targets; inspection window 0x21fc528..0x21fc818, 752 bytes, SHA `2978bffac34fba61…`, complete_body_proven False.
- Full prior package carried verbatim in `prior-batch-22/020013cb/` (files and SHA-256 in `result.json`, section `prior_work.files`); the _fresh22 census files are copied there as `_fresh22-census.json` / `_fresh22-census.bin` (byte-identical to the batch-22 census where both exist: {"census.json": true, "census.bin": true}).
- The prior contract is a partial disassembly contract; it does not certify the lifecycle and does not propose done. The child stays pending.

### Discrepancy (recorded, NOT corrected)

- The live T026 record for this child says `attempts=[]`, `review=null`, state `pending` — but executed batch-22 work exists (base main 5b583264, queue rev 2210, 2026-12-12) and was never imported into the queue. The same discrepancy was recorded for lote 27 (batches 4/20/21 never imported). This run records it and does NOT correct it: importing prior work into the queue is the coordinator's decision.

## Blocking unknowns

The blocking set is the prior contract's full unknown set, carried verbatim. The scheduler unknown (U3) is listed as a blocker, not a detail, per the scheduler-as-blocker rule: the unlock depends on knowing who creates and drives this machine.

- **U1** — Whether the inspection window is the complete MoveNext body. The window ends at the next metadata start, which is an inspection bound, not body-extent proof.
  Evidence: Census inspection window 0x21fc528..0x21fc818 (752 bytes, next_metadata_start 0x21fc818, capped=false, complete_body_proven=false); census status bounded_flow_only, semantic_completion=false, can_accept_machine=false.
  What would resolve it: A body-extent proof for MoveNext (MethodDef 28818, token 0x06007093) — e.g. the next-method boundary confirmed against metadata_methods.jsonl + libil2cpp.so (now in-repo at il2cpp_in/libil2cpp.so).
- **U2** — Transitive reach of the game-code callees: what GetCameraBounds reads (level/camera state?) and what TweenToXPosition drives downstream, and whether any of that is required by the reimplementation scope. The direct calls already prove game-system coupling; the transitive extent is unmeasured.
  Evidence: Named game-code callees in the window: PWC.PWCUtils.GetCameraBounds (BL 0x2081dbc) and PWC.CameraMovementClampper.TweenToXPosition (BL 0x206d4bc); plus QA helper QAAutoPlayUtils.WaitFor. None of their bodies was downloaded or disassembled in this run.
  What would resolve it: Disassembly of GetCameraBounds (0x2081dbc) and TweenToXPosition (0x206d4bc) and the QA WaitFor chain, until each terminates or reaches further game systems; then a scope decision on whether QA-driven camera coupling is inside or outside the required reimplementation.
- **U3** (scheduler unknown) — Entry/factory/trigger: who calls MoveCamera, whether the returned enumerator is ever driven as a Unity coroutine, on what timing, and what happens on stop/host destruction. The start function alone does not certify the coroutine.
  Evidence: Start function MoveCamera (lines 411-412, [IteratorStateMachine], public static) has an empty body in Cpp2IL; the name occurs once as a start-function definition in the owner file; no StartCoroutine/StopCoroutine mention in the owner file (0 occurrences); coroutines.jsonl records no caller/scheduler for this machine.
  What would resolve it: Call-site resolution for QAAutoPlayUtils.MoveCamera (metadata_methods.jsonl, 404 on main) or a full call-graph search in libil2cpp.so (now in-repo at il2cpp_in/libil2cpp.so), plus runtime observation of the QA autoplay driver.
- **U4** — Exact internals of the runtime helpers (roles assumed from pattern and prior batches, not proven here) and the identity of BL 0x2b2b114 — it could be further game or framework code, since the census gives it no metadata target.
  Evidence: Helper calls with no metadata target: BL 0x1b886e8 x9 (class-init guards), BL 0x1b88970 x3 (allocation), BL 0x1b8885c at 0x21fc694 (after a [x8,#0xe0] flag check), BL 0x1b88694 at 0x21fc7ec (write barrier), BL 0x1b88980 at 0x21fc814 (null-failure helper); plus one direct BL with no metadata target and no runtime-helper pattern: 0x2b2b114 at 0x21fc7cc (builds the WaitFor arguments).
  What would resolve it: Method resolution for 0x2b2b114 via metadata_methods.jsonl (404 on main) or a full symbol/table search in libil2cpp.so; disassembly of the runtime helpers in libil2cpp.so (now in-repo at il2cpp_in/libil2cpp.so).
- **U5** — The concrete target of the onLoopAction delegate invoked at 0x21fc71c; which lambda the System.Action built at 0x21fc754-0x21fc770 wraps (the <>c__DisplayClass3_0 b__0/b__1 pair is a candidate from the .cs shape, not proven by bytes here). The .rodata float at 0xb30000+0x110 is resolved in this run: 0.3 (second TweenToXPosition argument).
  Evidence: Machine fields from .cs lines 193-196 (all offsets recovered: 0x10/0x18/0x20/0x28) and from the disassembly (state +0x10, Current +0x18, amount +0x20, onLoopAction +0x28). The BLR delegate invoke at 0x21fc71c loads its method pointer/target/argument from the onLoopAction delegate object ([x8,#0x18]/[x8,#0x40]/[x8,#0x28]); the concrete target is not identifiable from this window. The float passed as the second TweenToXPosition argument is loaded from .rodata (adrp 0xb30000, ldr s1,[x8,#0x110] at 0x21fc778-0x21fc77c); its value was not read. The <>c__DisplayClass3_0 closure (.cs lines 86-96) holds didComplete and the <MoveCamera>b__0/b__1 lambdas. Batch-28 update: the .rodata float was read in this run from the fresh libil2cpp.so at file offset 0xb30110 (first LOAD segment, delta 0x0): bytes 9a99993e, float32 LE 0.3.
  What would resolve it: Resolution of BL 0x2b2b114 and of the delegate construction at 0x21fc754-0x21fc770; runtime observation for the onLoopAction target.
- **U6** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. The exclusion review is likewise incomplete: it documents the recorded exclusion, it does not prove it hides no required dependency.
  Evidence: Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; no T022-T025 record was examined in this run. Parent acceptance lists T024 and T025 as blockers.
  What would resolve it: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish, plus a dependency check of the exclusion itself once caller (U3) and transitive-callee (U2) evidence exists.
- **U7** — QA/autoplay boundary — whether anything in the game runs this machine at all, on what timing, what happens on stop/host destruction, and whether the camera movement it performs is part of the required game behavior or purely test scaffolding.
  Evidence: This machine is a compiler-generated IEnumerator<Object> state machine (Cpp2IL); QAAutoPlayUtils.cs contains no StartCoroutine/StopCoroutine mention, and no caller of MoveCamera is visible in the local inputs. The owner class sits in namespace PWC.QA.Autoplay (QA autoplay tooling), but that is a naming observation, not runtime evidence — and the measured body drives the game's camera system directly.
  What would resolve it: Call-site resolution for MoveCamera plus runtime observation; and a scope decision on QA-driven game-system coupling (see U2).
- **U8** — Global async/event/coroutine coverage — no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
  Evidence: Parent acceptance (queue): 449 T026 children; this record covers exactly one machine.
  What would resolve it: Per-child contracts for the remaining 448 machines plus the discovery round for events/closures (parent T026 scope, not this child).

Excluded from `blocking_unknowns[]`: none. No prior unknown id was removed; cb U5 and d2 U1 had evidence updates from batch-28 measurement, with their ids, meanings and blocking status unchanged.

## New findings and divergences in batch-28

- Spec staleness (as recorded by batch-22): the spec lists `out/recon/il2cpp/libil2cpp.so` as 404/not versioned; the old path is 404 but the file is present at `il2cpp_in/libil2cpp.so` (SHA b63661fa…). It does not change the verdict: the .so alone cannot name BL targets (that needs the metadata table, now local) or the Task producer.
- .rodata float resolved: the float at 0xb30000+0x110 (second TweenToXPosition argument) was read from the fresh .so at file offset 0xb30110 (first LOAD segment, delta 0x0): bytes 9a99993e, float32 LE 0.3. U5 stays open (delegate target and lambda identity still unknown).
- Standing rules applied, not re-verified here: table-header labels par 10 = parameters, par 11 = fields, stride 12, and the non-token block with 6,390 entries govern global-metadata.dat table parsing; no global-metadata table was parsed in this run (field offsets come from the .cs and the disassembly).
- U<n> ids are per-child and semantically unique within this child: each id denotes exactly one unknown, as in the prior contract.

## Limits

- The DiffableCs file proves existence, structure, fields and the iterator/async link. It does not prove any state, transition, yield, completion, error or cancel path.
- No lifecycle contract is claimed for this child in this package.
- Disassembly re-measurement covers the MoveNext inspection window only; sibling windows (ctor, Dispose, Current, Reset / SetStateMachine) were not recovered.
- The census metadata is copied verbatim, never re-typed; addresses cited here come from the capstone disassembly of the fresh .so or from the census/table records quoted verbatim.

## Status in this package

- Claim status: **pending_candidate (U1, U2, U3, U4, U5, U6, U7, U8)**. Proposed verdict: **accept**. The child stays pending in the queue.
