import json, hashlib, os
CID="0200141e"
census=json.load(open(f"{CID}/{CID}.json"))
CS_SHA=hashlib.sha256(open("RTATaskCoroutineBridge.cs","rb").read()).hexdigest()
BIN_SHA=hashlib.sha256(open(f"{CID}/{CID}.bin","rb").read()).hexdigest()
ASM_SHA=hashlib.sha256(open(f"{CID}/{CID}.asm.txt","rb").read()).hexdigest()
CENSUS_SHA=hashlib.sha256(open(f"{CID}/{CID}.json","rb").read()).hexdigest()
assert CENSUS_SHA=="3ff07d49a9283efb51b5dbd39f2622e96873a5cdaf536ada26bd7154103e4439"
assert BIN_SHA==census["inspection"]["sha256"]
DELTA=0x4000
def fo(v): return hex(int(v,16)-DELTA)
ROLE={
 "0x1b886e8": "IL2CPP runtime helper, lazy class-init guard shape (pilot pattern; exact internals unknown)",
 "0x1b88970": "IL2CPP runtime helper, allocation shape (pilot pattern; exact internals unknown)",
 "0x1b88694": "IL2CPP runtime helper, write-barrier shape (pilot pattern; exact internals unknown)",
}
calls=[]
for e in census["flow"]["calls"]:
    mt=e.get("metadata_targets") or []
    calls.append({"site": e["site"], "kind": e["kind"], "target": e["target"],
        "file_offset": mt[0]["file_offset"] if mt else fo(e["target"]),
        "file_offset_source": "census metadata_targets verbatim" if mt else "derived: vaddr - 0x4000, delta pinned by this census's own single metadata_target (WaitForEndOfFrame..ctor) and consistent with the batch delta 0x4000",
        "metadata_targets": mt, "note": ROLE.get(e["target"], "UNIDENTIFIED")})
calls.sort(key=lambda x: int(x["site"],16))
result={
 "task": "T026/STATE_MACHINE/0200141e",
 "title": "Reconcile lifecycle PWC.QA.RTA.RTATaskCoroutineBridge::<<WaitEndOfFrame>g__EndOfFrame|3_0>d",
 "schema_version": 2,
 "scope": "EXCLUSION VERDICT ONLY. This file reviews the recorded scope exclusion for T026/STATE_MACHINE/0200141e against the flow census, an independent capstone disassembly of the verified MoveNext .bin, the owner .cs and the coroutine inventory. It is NOT a lifecycle contract: no states, transitions, effects or behaviors of MoveNext are certified, because the proof that no required dependency hides behind the exclusion did not close. The child stays pending.",
 "classification": "PARTIAL_exclusion_reviewed_hidden_dependency_NOT_PROVEN",
 "disposition": "excluded_reimplementation_scope_only",
 "verdict": {"recommendation": "partial", "reason": "Hidden-dependency check did not close on (b): no caller of the public QA entry points (WaitEndOfFrame(), Run()) is established in this run, and no call-graph index exists locally to prove game code never drives the machine. Checks (a), (c) and (d) closed: every callee is identified or classified as runtime/UnityEngine with no game code, the machine holds no game types, and the recorded exclusion reason matches the owner namespace and the documented QA/RTA exclusion. The child stays pending."},
 "scope_exclusion_reviewed": {
  "exclusion_as_recorded": "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies. (Queue scope.reason; census scope_disposition excluded_reimplementation_scope_only agrees.)",
  "hidden_dependency_proof": "NOT PROVEN",
  "evidence": "Checks (a), (c), (d) closed; check (b) did not close. (a) All 4 call sites are accounted for: UnityEngine.WaitForEndOfFrame..ctor (metadata-identified) plus the shared IL2CPP runtime helpers 0x1b886e8 (lazy init), 0x1b88970 (allocation) and 0x1b88694 (write barrier) — none is game code. (b) The machine is the iterator of a compiler-generated local function inside WaitEndOfFrame() in the QA bridge class, but no caller of WaitEndOfFrame() or Run() is visible in any file consulted, and no call-graph index exists locally; game-code drive can neither be shown nor excluded. (c) The machine holds only <>1__state (int) and <>2__current (object, the yielded WaitForEndOfFrame); no game types or fields. (d) Owner namespace PWC.QA.RTA, and docs/RECON_COROUTINES.md line 28 documents that QA/automation (PWC.QA.*, RTA*) stays excluded from reimplementation.",
  "checks": {
   "a_callees_reach_game_code": "CLOSED — 4/4 call sites accounted for (UnityEngine..ctor + 3 shared runtime helpers); no game code, no unidentified target.",
   "b_driven_by_game_code_or_QA_harness_only": "NOT CLOSED — drive funnel is QA-contained as declared, but callers of the public QA entry points are unmeasured; no call-graph index locally.",
   "c_types_fields_shared_with_game_systems": "CLOSED — only <>1__state (int) and <>2__current (object holding the engine yield object).",
   "d_recorded_reason_matches_bytes_and_cs": "CLOSED — owner PWC.QA.RTA; RECON_COROUTINES.md line 28 documents the PWC.QA.*/RTA* exclusion; queue reason agrees."
  }
 },
 "identity": {"kind": "enumerator_metadata_interface", "machine": "<<WaitEndOfFrame>g__EndOfFrame|3_0>d", "owner": "PWC.QA.RTA.RTATaskCoroutineBridge", "title": "Reconcile lifecycle PWC.QA.RTA.RTATaskCoroutineBridge::<<WaitEndOfFrame>g__EndOfFrame|3_0>d", "type_definition_index": 5148, "type_token": "0x0200141e"},
 "base": {"dependencies": ["T022","T023","T024","T025"], "main_head": "5b583264", "queue_revision": 2210, "state_in_queue": "pending",
          "queue_counts": {"done": 667, "ready": 11, "pending": 209, "blocked": 20, "rejected": 1, "total": 908},
          "tasks_json_sha256": "c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd"},
 "flow_census": {
  "file": "out/recon/t026-flow-census/0200141e.json", "sha256": CENSUS_SHA, "bytes_on_disk": 8868,
  "status": "bounded_flow_only", "scope_disposition": "excluded_reimplementation_scope_only",
  "semantic_completion": False, "can_accept_machine": False,
  "method": census["method"], "inspection": census["inspection"],
  "reachable_instructions": census["flow"]["reachable_instruction_count"],
  "instruction_edges": {"total": 40, "fallthrough": 35, "taken": 4, "RET": 1},
  "calls_in_census": 4, "unknown_control": [], "complete_body_proven": False, "exception_edges_recovered": False,
  "assumptions": census["flow"]["assumptions"]
 },
 "disassembly_crosscheck": {
  "tool": "capstone 5.0.7 (python, pip-installed system tool — not repo code)",
  "bin_file": "out/recon/t026-flow-census/0200141e.bin", "bin_sha256": BIN_SHA, "bin_bytes": 148,
  "bin_sha_matches_inspection": True, "bin_len_matches_inspection_bytes": True,
  "window": "0x223659c..0x2236630 (148 bytes, next metadata start, capped=false)",
  "disassembled_instructions": 37, "reachable_addresses_match_census": "37/37",
  "calls_match_census": "4/4", "taken_edges_match_census": "4/4",
  "edge_counts": "35 fallthrough + 4 taken + 1 RET = 40; RET is named separately and never counted as taken",
  "ret_instructions": ["0x223662c"],
  "extra_disassembled_not_in_census_reachable": {"count": 0, "note": "Every disassembled instruction is in the census reachable set."},
  "asm_file": "0200141e.asm.txt (local supporting evidence, capstone output from the verified .bin)",
  "asm_sha256": ASM_SHA
 },
 "methods": {
  "move": {"declaring_type": "<<WaitEndOfFrame>g__EndOfFrame|3_0>d", "file_offset": fo("0x223659c"), "file_offset_source": "derived: vaddr 0x223659c - 0x4000; delta pinned by this census's own single metadata_target (WaitForEndOfFrame..ctor, 0x3cd11b4 -> 0x3ccd1b4) and consistent with the batch delta 0x4000 (7 targets in sibling 0200141b)", "image": "Assembly-CSharp.dll", "method_definition_index": 29123, "name": "MoveNext", "parameter_count": 0, "token": "0x060071c4", "vaddr": "0x223659c", "window": "0x223659c..0x2236630", "bytes": 148, "disassembled_in_this_run": True, "complete_body_proven": False}
 },
 "methods_not_measured": "No .bin or window exists in this run for .ctor, Dispose, get_Current (x2), Reset, or the Current properties of <<WaitEndOfFrame>g__EndOfFrame|3_0>d, and no factory/start-function window was disassembled. Nothing is claimed about them.",
 "calls": calls,
 "file_offset_derivation": {
  "delta": "0x4000",
  "pinned_by": "This child's own single metadata_target (UnityEngine.WaitForEndOfFrame..ctor, vaddr 0x3cd11b4, file_offset 0x3ccd1b4). One target only — flagged explicitly; the same delta 0x4000 is pinned by 7 metadata_targets in sibling 0200141b's census in this same batch. No global delta was copied.",
  "applied_to": "methods.move and every calls[] entry; the entry whose file_offset comes from census metadata_targets is marked verbatim, the rest derived."
 },
 "flow_observed": {
  "note": "Shape only, from the disassembly and the census edges. This is NOT a semantic lifecycle contract: no state meaning, yield, completion, error or timing claim is certified.",
  "entry": "Standard prologue (str x30, stp x20/x19) at 0x223659c; lazy class-init guard: flag byte load at 0x22365a8, tbnz to 0x22365c8, else 1x BL 0x1b886e8 then flag set at 0x22365c4.",
  "dispatch": "State word loaded from [x19,#0x10] at 0x22365c8; w0=0 at 0x22365cc; cmp #1, b.eq -> 0x223661c (state 1); cbnz w8 -> 0x2236624 (any other state); fall-through is state 0. States 0 and 1 are visible as dispatch targets; what each state means semantically is NOT claimed.",
  "state_0": "0x22365dc: state=-1 stored; allocates a UnityEngine.WaitForEndOfFrame (BL 0x1b88970, .ctor 0x3cd11b4), stores it at +0x18 (Current) with a write barrier (BL 0x1b88694), state=1, w0=1, b 0x2236620 (store state) then the shared epilogue.",
  "state_1": "0x223661c: state=-1 stored, then the shared epilogue with w0=0.",
  "other_states": "0x2236624 (via cbnz): shared epilogue with w0=0, no state write.",
  "epilogue": "0x2236624..0x223662c: register restore + single RET at 0x223662c. The only RET in the window.",
  "direction": "Flow runs entry -> dispatch -> (state 0: allocate one WaitForEndOfFrame, store as Current, return true) or (state 1 / other: return false) -> shared epilogue."
 },
 "owner_cs": {
  "file": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATaskCoroutineBridge.cs", "sha256": CS_SHA, "bytes": 4792,
  "namespace": "PWC.QA.RTA (line 1)", "class": "public static class RTATaskCoroutineBridge (line 3)",
  "machine_class": "private sealed class <<WaitEndOfFrame>g__EndOfFrame|3_0>d : IEnumerator<Object>, IEnumerator, IDisposable (lines 6-40)",
  "machine_fields": [
   {"name": "<>1__state", "type": "int", "line": 8, "offset_display": "0x10"},
   {"name": "<>2__current", "type": "object", "line": 9, "offset_display": "0x18"}
  ],
  "machine_methods_shown_empty": [
   {"line": 24, "name": ".ctor(int <>1__state) [DebuggerHidden]"},
   {"line": 26, "name": "MoveNext()"},
   {"line": 29, "name": "System.Collections.Generic.IEnumerator<System.Object>.get_Current() [DebuggerHidden]"},
   {"line": 32, "name": "System.Collections.IEnumerator.get_Current() [DebuggerHidden]"},
   {"line": 35, "name": "System.Collections.IEnumerator.Reset() [DebuggerHidden]"},
   {"line": 38, "name": "System.IDisposable.Dispose() [DebuggerHidden]"}
  ],
  "machine_properties_shown_empty": [
   {"line": 11, "name": "System.Collections.Generic.IEnumerator<System.Object>.Current (get) [DebuggerHidden], Length: 8"},
   {"line": 18, "name": "System.Collections.IEnumerator.Current (get) [DebuggerHidden], Length: 8"}
  ],
  "field_offset_caveat": "Offsets are Cpp2IL display values only; they were not verified against metadata (global-metadata.dat absent). No field-offset claim is made beyond the display.",
  "sibling_machines_in_file": {
   "wait_next_frame_enumerator": "<<WaitNextFrame>g__EndOfFrame|4_0>d lines 43-77 (same 2-field shape; child 0200141f)",
   "wait_end_of_frame_async": "<WaitEndOfFrame>d__3 lines 80-91 (child 02001420)",
   "wait_next_frame_async": "<WaitNextFrame>d__4 lines 94-105 (child 02001421)",
   "wrapper": "<Wrapper_Internal>d__5 lines 108-144 (fields routine IEnumerator line 112, tcs TaskCompletionSource<Boolean> line 113)"
  },
  "bridge_members": {
   "runner_field": "private static RTACoroutineRunner _runner (line 146)",
   "ensure_runner": "private static void EnsureRunner_Internal() (line 156)",
   "run": "public static Task Run(IEnumerator routine) (line 158)",
   "wait_end_of_frame": "[AsyncStateMachine(typeof(<WaitEndOfFrame>d__3))] public static Task WaitEndOfFrame() (lines 160-161)",
   "wait_next_frame": "[AsyncStateMachine(typeof(<WaitNextFrame>d__4))] public static Task WaitNextFrame() (lines 163-164)",
   "wrapper_internal": "[IteratorStateMachine(typeof(<Wrapper_Internal>d__5))] private static IEnumerator Wrapper_Internal(IEnumerator routine, TaskCompletionSource<Boolean> tcs) (lines 166-167)"
  },
  "start_function": {"attribute": "[CompilerGenerated] + [IteratorStateMachine(typeof(<<WaitEndOfFrame>g__EndOfFrame|3_0>d))]", "lines": "148-150", "name": "<WaitEndOfFrame>g__EndOfFrame|3_0() — internal static, returns IEnumerator", "body": "empty in Cpp2IL output"},
  "start_function_note": "The start function alone does NOT certify the coroutine. The local-function factory carries the [IteratorStateMachine] attribute in Cpp2IL, but its body is empty, no factory/ctor/wrapper bytes were disassembled in this run, and no StartCoroutine call exists anywhere in the owner file (grep: 0 matches) — the runner field suggests engine-side driving, but nothing in this file shows how, or whether, the machine is ever driven.",
  "callers_visible": "None in this file: it contains only RTATaskCoroutineBridge and its nested machines. The public entry points WaitEndOfFrame(), WaitNextFrame() and Run(IEnumerator) are in this same QA class; their callers elsewhere are not visible here.",
  "what_it_does_not_show": "No MoveNext behavior beyond the empty stub, no state values, no yield order, no completion/error/cancel behavior, no Dispose/Current/Reset bodies, no evidence that any code in the game ever runs this machine."
 },
 "coroutine_inventory": {
  "file": "out/recon/tasks/T032/coroutines.jsonl", "sha256": "cd2f04fb27ca363c6543cba4867b63eb77d5c19df405cce37f2718d9eb4e2601", "bytes": 87603,
  "note": "No entry for this inner enumerator: the 3 RTATaskCoroutineBridge lines cover only the async wrappers (<WaitEndOfFrame>d__3 vaddr 0x2236714, <WaitNextFrame>d__4 vaddr 0x2236948, <Wrapper_Internal>d__5 vaddr 0x2236b80). The inventory adds nothing to this child."
 },
 "divergences": [
  {"id": "D1", "correction": "The spec's external_inputs_missing says libil2cpp.so is '404 on main' at out/recon/il2cpp/libil2cpp.so. That path IS 404, but the file is present on main at il2cpp_in/libil2cpp.so (commit d59ef7f3, 200, 74,680,624 bytes, SHA b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728, verified by download in the 0200141b run of this batch). The spec's path is outdated; the absence claim for the old path is correct.", "evidence": "raw.githubusercontent GET il2cpp_in/libil2cpp.so 200; GET out/recon/il2cpp/libil2cpp.so 404."}
 ],
 "unknowns": [
  {"evidence": "Owner .cs contains only RTATaskCoroutineBridge; 0 StartCoroutine matches; the local-function factory body is empty in Cpp2IL; no caller of WaitEndOfFrame(), WaitNextFrame() or Run() is visible in any file consulted in this run; coroutines.jsonl has no entry for this inner enumerator.", "id": "U1", "unknown": "Entry/drive — who calls the public QA entry points (WaitEndOfFrame, WaitNextFrame, Run), on what timing, and whether anything in the game (as opposed to the QA/RTA harness) ever drives this machine. The start function alone does not certify it, and the drive funnel is declared, not measured.", "what_would_resolve_it": "A call-graph index (metadata_methods.jsonl + all call sites, both absent locally) resolving the callers of RTATaskCoroutineBridge.WaitEndOfFrame/Run, plus runtime observation; out of scope for this static child."},
  {"evidence": "0x1b886e8 (lazy init), 0x1b88970 (allocation), 0x1b88694 (write barrier) are called from MoveNext; all lie outside the managed MethodDef range; only call sites and return-normal assumption are measured. Same addresses serve the same roles in the pilot machines and in sibling 0200141b.", "id": "U2", "unknown": "IL2CPP runtime helper internals — exact semantics of the 3 helper addresses, including whether any can throw or return abnormally.", "what_would_resolve_it": "A non-managed runtime/codegen address index, or a narrow-range disassembly of libil2cpp.so at those addresses with the metadata."},
  {"evidence": "UnityEngine.WaitForEndOfFrame..ctor (0x3cd11b4) is called at 0x22365fc; its behavior is engine-side and was not observed.", "id": "U3", "unknown": "Engine semantics of the yielded WaitForEndOfFrame (end-of-frame scheduling, timescale, pause) and of the runner that drives the enumerator.", "what_would_resolve_it": "Runtime observation of the original APK with the coroutine started, or a libunity-side analysis. Out of scope for this static child."},
  {"evidence": "No .bin or window in this run for .ctor, Dispose, get_Current (x2), Reset or the Current properties of <<WaitEndOfFrame>g__EndOfFrame|3_0>d; no factory/start-function window disassembled.", "id": "U4", "unknown": "Internal structure of the .ctor, Dispose, Current getters, Reset and the Current properties beyond the empty Cpp2IL stubs; whether Dispose cancels or clears anything.", "what_would_resolve_it": "Narrow-range disassembly of libil2cpp.so at the sibling method vaddrs (requires metadata_methods.jsonl to locate them)."},
  {"evidence": "Census: complete_body_proven=false, exception_edges_recovered=false; inspection window ends at the next metadata start (0x2236630), an inspection bound, not body-extent proof.", "id": "U5", "unknown": "Full exception regions and complete method bodies for MoveNext.", "what_would_resolve_it": "Exception tables / non-contiguous body regions from global-metadata.dat + libil2cpp.so (metadata absent locally)."},
  {"evidence": "Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; no T022–T025 record was examined in this run. Parent acceptance lists T024 and T025 as blockers.", "id": "U6", "unknown": "Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut. The exclusion review is likewise incomplete: it documents the recorded exclusion and the checks that closed, it does not prove the exclusion hides nothing.", "what_would_resolve_it": "Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish."},
  {"evidence": "Parent T026: 449 children, 458 events, 1147 closure candidates (reconciliation record); this record covers exactly one machine.", "id": "U7", "unknown": "Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.", "what_would_resolve_it": "Per-child verdicts for the remaining 448 machines plus the discovery round for events/closures (parent T026 scope, not this child)."}
 ],
 "acceptance_gate_assessment": {
  "assessment": "NOT MET — and not claimable from the evidence in this run. The parent acceptance requires entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. This record measures MoveNext's bytes and flow shape only; it does not certify any lifecycle behavior, and the exclusion review itself is incomplete (hidden_dependency_proof NOT PROVEN on check (b)). The documented acceptance for this child is VERDICT ONLY: the exclusion as recorded, the checks that closed, the check that did not, and the explicit unknowns. This record is NOT a lifecycle contract and does NOT certify the machine.",
  "documented_acceptance": "exclusion verdict only (recorded exclusion + checks + unknowns); child stays pending",
  "parent_acceptance": "For required lifecycle certification: entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. For an excluded candidate, review only the existing scope exclusion and prove no required dependency is hidden; do not fabricate a semantic lifecycle contract.",
  "start_function_note": "The start function alone does NOT certify the coroutine. The local-function factory (lines 148-150) carries the [IteratorStateMachine] attribute in Cpp2IL, but its body is empty, no factory/ctor/wrapper bytes were disassembled in this run, and no StartCoroutine call exists anywhere in the owner file; the machine's drive is unmeasured."
 },
 "evidence_provenance": [
  {"bytes": 8868, "file": "out/recon/t026-flow-census/0200141e.json", "note": "Flow census: status bounded_flow_only, 37 reachable instructions, 148-byte MoveNext window, 4 calls, 40 edges. SHA re-verified in this run.", "sha256": CENSUS_SHA},
  {"bytes": 148, "file": "out/recon/t026-flow-census/0200141e.bin", "note": "MoveNext window 0x223659c..0x2236630; disassembled in this run with capstone 5.0.7; SHA matches inspection.sha256.", "sha256": BIN_SHA},
  {"bytes": 4792, "file": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATaskCoroutineBridge.cs", "note": "Owner .cs: namespace PWC.QA.RTA; RTATaskCoroutineBridge; <<WaitEndOfFrame>g__EndOfFrame|3_0>d lines 6-40; factory lines 148-150; _runner line 146; Run line 158; 0 StartCoroutine matches. SHA re-verified in this run.", "sha256": CS_SHA},
  {"bytes": 8909, "file": "docs/RECON_COROUTINES.md", "note": "Line 28 documents the QA/automation exclusion (PWC.QA.*, RTA* excluded from reimplementation). SHA matches the queue input_ref (763bf4e8...).", "sha256": "763bf4e8a7c53206938917675756795b13e5d321fd659909ab63fbeee5253653"},
  {"bytes": 87603, "file": "out/recon/tasks/T032/coroutines.jsonl", "note": "No entry for this inner enumerator; 3 RTATaskCoroutineBridge lines cover only the async wrappers. SHA matches the queue input_ref (cd2f04fb...).", "sha256": "cd2f04fb27ca363c6543cba4867b63eb77d5c19df405cce37f2718d9eb4e2601"},
  {"bytes": 74680624, "file": "il2cpp_in/libil2cpp.so", "note": "Read-only checks in the 0200141b run of this batch (same file): ELF program headers, prologue bytes, .rela.plt, .dynsym scan. SHA matches the pinned value; kept in the batch evidence area for the remaining children.", "sha256": "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728"},
  {"file": "batch-20-24/tasks_main.json (queue rev 2210)", "note": "Child record: state pending, dependencies T022/T023/T024/T025, 0 attempts, lease=null, review=null, scope.reason 'Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.' Read-only in this run.", "sha256": "c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd"},
  {"file": "batch-20-24/specs_batch-24.json", "note": "Child spec: id, title, acceptance, allowed_paths (out/recon/tasks/T026/STATE_MACHINE/0200141e/**), outputs (result.json), evidence pointers (flow census SHA + owner .cs path), external_inputs_missing (3 il2cpp files; libil2cpp.so path outdated — see D1), batch=24."},
  {"file": "batch-20-24/BASE_NOTE.md", "note": "Base note: main HEAD 5b583264, tasks.json rev 2210, PR #204 still open; libil2cpp.so now in repo at il2cpp_in/."},
  {"file": "pilot-results/020013cf/result.json + notes.md + claim.json; pilot-results/02000278/result.json + notes.md", "note": "FORMAT MODEL ONLY: verdict/exclusion-review structure (020013cf) and disassembly cross-check structure (02000278). No content copied."}
 ],
 "external_inputs_absent": [
  {"path": "out/recon/il2cpp/global-metadata.dat", "sha256": "1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6", "status": "404 on main — user PC/Drive only; NOT present locally; NOT depended on"},
  {"path": "out/recon/il2cpp/metadata_methods.jsonl", "sha256": "7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb", "status": "404 on main — user PC/Drive only; NOT present locally; NOT depended on"},
  {"path": "reports/recon/loading_fade_contract.json", "sha256": "7101aaff91c018fae1f576e7745b22f3c611c53f2e9d25d90a0beba8b785cf0b", "status": "Listed as an input_ref of this child in the queue; NOT consulted in this run; NOT depended on"}
 ],
 "external_inputs_present_correction": {"path": "il2cpp_in/libil2cpp.so", "sha256": "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728", "status": "200 on main — PRESENT (see D1); used read-only in the 0200141b run of this batch. The spec's path out/recon/il2cpp/libil2cpp.so is 404."},
 "review_gate": {"note": "No independent review exists for this record. The queue record for this child has attempts=[], review=null. This record is the worker output awaiting independent review; it does not close the child.", "required": "Independent review before done (child acceptance + parent acceptance).", "status": "NOT YET DONE in this run — this record is a partial exclusion verdict awaiting independent review; the child stays pending."},
 "claim": {"claimed_locally": "2026-12-12", "github_modified": False, "queue_modified": False, "scope": "local-only exclusion verdict; no GitHub write, no queue modification, no clone, no repo code executed", "worker": "batch-24-child-2-of-5"},
 "queue_modified": False
}
os.makedirs("/home/hatch/workspace/avtrwolrdcraft-t026/batch-20-24/batch-24/0200141e", exist_ok=True)
json.dump(result, open("/home/hatch/workspace/avtrwolrdcraft-t026/batch-20-24/batch-24/0200141e/result.json","w"), indent=1, ensure_ascii=False)
r=json.load(open("/home/hatch/workspace/avtrwolrdcraft-t026/batch-20-24/batch-24/0200141e/result.json"))
print("verdict:", r["verdict"]["recommendation"], "| proof:", r["scope_exclusion_reviewed"]["hidden_dependency_proof"], "| calls:", len(r["calls"]))
