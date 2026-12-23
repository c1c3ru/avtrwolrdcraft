import json, hashlib

def sha(p):
    return hashlib.sha256(open(p,'rb').read()).hexdigest()

cen = json.load(open('census.json'))
q = json.load(open('../../tasks_main.json'))
child = next(t for t in q['tasks'] if t['id']=='T026/STATE_MACHINE/020013e9')
census_sha = sha('census.json'); bin_sha = sha('census.bin'); cs_sha = sha('owner.cs')
queue_sha = sha('../../tasks_main.json')

# file_offset derivation: delta measured from this child's own metadata_targets (all 0x4000)
deltas = set()
for call in cen['flow']['calls']:
    for mt in call['metadata_targets']:
        deltas.add(int(mt['vaddr'],16)-int(mt['file_offset'],16))
assert deltas == {0x4000}, deltas
DELTA = 0x4000
mv_vaddr = int(cen['method']['vaddr'],16)
mv_fo = mv_vaddr - DELTA

calls = []
for call in cen['flow']['calls']:
    tgt = int(call['target'],16)
    mt = call['metadata_targets'][0] if call['metadata_targets'] else None
    calls.append({
        "site": call['site'],
        "kind": call['kind'],
        "target": call['target'],
        "file_offset": "0x%x" % (tgt - DELTA),
        "file_offset_source": "census verbatim" if mt else "derived from this child's own measured delta 0x4000",
        "metadata_target": ({
            "image": mt['image'], "declaring_type": mt['declaring_type'], "name": mt['name'],
            "token": mt['token'], "method_definition_index": mt['method_definition_index'],
            "parameter_count": mt['parameter_count'], "vaddr": mt['vaddr'],
            "file_offset": mt['file_offset']} if mt else None),
        "exceptions": call['exceptions'], "returns": call['returns']})

result = {
 "schema_version": 2,
 "task": "T026/STATE_MACHINE/020013e9",
 "identity": {
   "kind": "async_metadata_interface",
   "machine": "<<TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0>d",
   "owner": "PWC.QA.RTA.RTALevelsTester",
   "title": "Reconcile lifecycle PWC.QA.RTA.RTALevelsTester::<<TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0>d",
   "type_definition_index": 5094,
   "type_token": "0x020013e9"
 },
 "disposition": "excluded_reimplementation_scope_only",
 "base": {
   "main_head": "5b583264",
   "queue_revision": 2210,
   "state_in_queue": "pending",
   "dependencies": ["T022","T023","T024","T025"],
   "queue_counts": {"done": 667, "ready": 11, "pending": 209, "blocked": 20, "rejected": 1, "total": 908},
   "queue_sha256": queue_sha,
   "pr_204_open_unmerged": True
 },
 "verdict": {
   "recommendation": "partial",
   "reason": "MoveNext calls game code outside QA scope: BL at 0x2201f1c targets 0x2109220, census metadata_target PWC.World.Buildings.WorldBuildingsDataManager.SaveBuildingData (Assembly-CSharp.dll, token 0x060060cb, def idx 24778), confirmed by independent capstone disassembly of the verified .bin. A required-scope dependency is therefore hidden behind the recorded QA/automation exclusion, so hidden_dependency_proof is NOT PROVEN and the exclusion record cannot be accepted as done. The child stays pending, documented."
 },
 "scope_exclusion_reviewed": {
   "exclusion_as_recorded": "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies. (Queue scope.reason; census scope_disposition excluded_reimplementation_scope_only agrees.)",
   "hidden_dependency_proof": "NOT PROVEN",
   "evidence": "Census flow.calls + independent capstone disassembly agree on 71/71 BL sites/targets. One callee is game code: site 0x2201f1c, BL to 0x2109220, metadata_target PWC.World.Buildings.WorldBuildingsDataManager.SaveBuildingData (file_offset 0x2105220, delta 0x4000). The machine also calls QA helpers (RTAGameUtils.LoadSceneAsync, RTAInput.TryClickAsync x2), UnityEngine.Object.FindObjectsOfType, System.String.Format and System.Type.op_Equality. The SaveBuildingData call means this machine writes game world-building data; its reimplementation would need the WorldBuildingsDataManager contract. The exclusion is documented, not verified."
 },
 "flow_census": {
   "file": "out/recon/t026-flow-census/020013e9.json",
   "sha256": census_sha,
   "bytes": cen['inspection']['bytes'],
   "status": cen['status'],
   "scope_disposition": cen['scope_disposition'],
   "semantic_completion": cen['semantic_completion'],
   "can_accept_machine": cen['can_accept_machine'],
   "method": cen['method'],
   "inspection": cen['inspection'],
   "flow": {
     "reachable_instruction_count": cen['flow']['reachable_instruction_count'],
     "instruction_edges_count": len(cen['flow']['instruction_edges']),
     "calls_count": len(cen['flow']['calls']),
     "unknown_control": cen['flow']['unknown_control'],
     "complete_body_proven": cen['flow']['complete_body_proven'],
     "exception_edges_recovered": cen['flow']['exception_edges_recovered'],
     "assumptions": cen['flow']['assumptions']
   }
 },
 "disassembly_verification": {
   "tool": "capstone 5.0.7, AArch64 little-endian, base 0x2201a50, .bin SHA 81004e215338b6544fafc0f32cabdec585991bbabcac2ce708b8115a626e7b46 (1712 bytes, verified)",
   "linear_instructions": 428,
   "census_reachable_instructions": 399,
   "census_addresses_all_real_instructions": True,
   "linear_only_not_reachable_per_census": 29,
   "bl_blr_total": 71,
   "bl_indirect_register": 0,
   "calls_match_census_site_and_target": "71/71",
   "distinct_bl_targets": 30,
   "edge_kinds": {"fallthrough": 390, "taken": 44, "RET": 1},
   "ret_sites": ["0x2201c68"],
   "ret_counted_as_taken": False,
   "taken_targets_all_inside_window": True,
   "window_last_instruction": "0x22020fc bl #0x1914dc0 (window ends mid-body; exclusive_stop 0x2202100 == next_metadata_start)",
   "prologue": "0x2201a50 sub sp, sp, #0x70; frame saves; 0x2201a6c adrp x20 + 0x2201a70 ldrb w8 guard byte; 0x2201a78 tbnz w8, #0, #0x2201b68",
   "game_code_call": {"site": "0x2201f1c", "mnemonic": "bl", "target": "0x2109220", "metadata_target": "PWC.World.Buildings.WorldBuildingsDataManager.SaveBuildingData"}
 },
 "methods": {
   "move": {
     "name": "MoveNext",
     "method_definition_index": 28960,
     "token": "0x06007121",
     "rid": 28961,
     "slot": 4,
     "vaddr": "0x2201a50",
     "file_offset": "0x%x" % mv_fo,
     "file_offset_delta": "0x4000",
     "file_offset_delta_source": "measured from this child's own 7 census metadata_targets (6 unique methods), all delta 0x4000"
   }
 },
 "calls": calls,
 "owner_cs": {
   "file": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTALevelsTester.cs",
   "sha256": cs_sha,
   "lines": 281,
   "owner_class": "public static class RTALevelsTester, namespace PWC.QA.RTA (line 3)",
   "machine_declaration": "private struct <<TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0>d : IAsyncStateMachine, nested in private sealed class <>c__DisplayClass14_0, lines 45-58",
   "machine_lines": "45-58",
   "fields": [
     {"name": "<>1__state", "type": "int", "offset": "0x0", "line": 46},
     {"name": "<>t__builder", "type": "AsyncTaskMethodBuilder<String>", "offset": "0x8", "line": 47},
     {"name": "<>4__this", "type": "<>c__DisplayClass14_0", "offset": "0x20", "line": 48},
     {"name": "<>u__1", "type": "TaskAwaiter<String>", "offset": "0x28", "line": 49},
     {"name": "<>u__2", "type": "TaskAwaiter<Boolean>", "offset": "0x30", "line": 50}
   ],
   "methods_shown_empty": [
     {"line": 52, "name": "MoveNext()"},
     {"line": 55, "name": "SetStateMachine(IAsyncStateMachine) [DebuggerHidden]"}
   ],
   "display_class_fields": [
     {"name": "buildingType", "type": "Type", "offset": "0x10", "line": 61},
     {"name": "sceneName", "type": "string", "offset": "0x18", "line": 62},
     {"name": "levelType", "type": "LevelType", "offset": "0x20", "line": 63}
   ],
   "start_function": {
     "lines": "66-67",
     "attribute": "[AsyncStateMachine(typeof(<<TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0>d))]",
     "signature": "internal Task<String> <TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0() { }",
     "note": "Local function inside TestBuildingByLevelTypeAsync_Internal (declared line 269, private static). Body empty in Cpp2IL. The start function alone does NOT certify the coroutine/async execution; no caller of the local function is visible in this file."
   },
   "startcoroutine_mentions_in_file": 0,
   "savebuildingdata_mentions_in_file": 0,
   "what_it_does_not_show": "No MoveNext bytes, no state values, no yield/await order, no completion/error/cancel behavior, no evidence of which game objects are found or what is saved, no caller of the local function, no evidence of what the 24 unidentified BL targets are."
 },
 "acceptance_gate_assessment": {
   "parent_acceptance": "For required lifecycle certification: entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. For an excluded candidate, review only the existing scope exclusion and prove no required dependency is hidden; do not fabricate a semantic lifecycle contract.",
   "assessment": "NOT MET. The parent lifecycle certification is not attempted for an excluded candidate, and the exclusion review itself is NOT PROVEN: MoveNext demonstrably calls game code (WorldBuildingsDataManager.SaveBuildingData), so a required dependency is hidden behind the exclusion. In addition the inspection window is not a complete body (complete_body_proven false, window ends mid-body at 0x2202100), exception edges are not recovered, and state dispatch/yield semantics are not recovered per the census assumptions. This record documents the measured exclusion failure and the explicit unknowns; it is NOT a lifecycle contract and does NOT certify the machine.",
   "documented_acceptance": "exclusion review only (measured failure: hidden game-code dependency) + unknowns"
 },
 "unknowns": [
   {"id": "U1", "evidence": "Census flow.calls + capstone disassembly: BL site 0x2201f1c targets 0x2109220; census metadata_target PWC.World.Buildings.WorldBuildingsDataManager.SaveBuildingData (Assembly-CSharp.dll, token 0x060060cb, def idx 24778, file_offset 0x2105220). Owner .cs (281 lines) never mentions SaveBuildingData.", "unknown": "Hidden required dependency: this QA machine writes game world-building data through SaveBuildingData. Whether the exclusion still holds for a QA machine that mutates game state, and what the SaveBuildingData contract is, is unresolved.", "what_would_resolve_it": "A scope ruling on QA machines that call game mutators, plus the WorldBuildingsDataManager.SaveBuildingData contract (game scope, T025 or a game-code task), then a re-check of this exclusion record against it."},
   {"id": "U2", "evidence": "Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; attempts=[], review=null. No T022-T025 record was examined in this run.", "unknown": "Dependency unknowns T022, T023, T024, T025 — T024 is pending/unreconciled and T025 is partial (parent acceptance blockers); T022/T023 not examined here. Final certification depends on them.", "what_would_resolve_it": "Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish (especially helper/async-scheduler semantics)."},
   {"id": "U3", "evidence": "Census inspection: start 0x2201a50, exclusive_stop 0x2202100 == next_metadata_start, bytes 1712, capped false, complete_body_proven false. Last linear instruction is 0x22020fc bl #0x1914dc0 — the window ends mid-body. 29 linearly disassembled instructions are not in the census reachable set.", "unknown": "Complete MoveNext body — what lies past 0x2202100, and whether the 29 non-reachable linear instructions are dead code or missed flow.", "what_would_resolve_it": "Disassembly past next_metadata_start with a proven body extent, plus a reachability re-check against the full body."},
   {"id": "U4", "evidence": "Census assumptions: 'State dispatch/yield/field semantics have not been recovered by this graph extraction.' Async machine with TaskAwaiter<String> <>u__1 and TaskAwaiter<Boolean> <>u__2; awaits of LoadSceneAsync and TryClickAsync visible only as BL targets.", "unknown": "State dispatch, await order, completion/error/cancel behavior, and which awaiter resumes which state. No state values or transitions are claimed.", "what_would_resolve_it": "Resolution of U3 plus awaiter/state-field analysis of the full MoveNext body."},
   {"id": "U5", "evidence": "Census flow: exception_edges_recovered false; every call carries exceptions 'not modeled' and returns 'assumed for local fallthrough only'.", "unknown": "Exception behavior: which callees throw or never return, and what happens to the async task on failure.", "what_would_resolve_it": "Exception-edge recovery for the full body (requires the exception table / metadata_methods.jsonl, currently 404 on main)."},
   {"id": "U6", "evidence": "Start function lines 66-67 carries [AsyncStateMachine]; body empty in Cpp2IL; no caller of the local function <TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0 is visible in RTALevelsTester.cs; the enclosing method TestBuildingByLevelTypeAsync_Internal is declared line 269 (private static). No StartCoroutine mention in the file (grep 0).", "unknown": "Entry/factory — how and when the local function is invoked, and whether any scheduler or caller ever drives this machine. The start function alone does not certify async execution.", "what_would_resolve_it": "Call-site resolution for the local function inside TestBuildingByLevelTypeAsync_Internal (needs the caller's MoveNext bytes, child 020013ee) plus the driver/scheduler contract."},
   {"id": "U7", "evidence": "71 BL calls, 30 distinct targets; only 7 call entries carry census metadata_targets (6 unique methods). 24 distinct targets (e.g. 0x1b886e8 x19, 0x1b8885c x10, 0x1b88980 x5, 0x2fc0e34, 0x2fc0e64, 0x3f939e0/0x3f939f0/0x3f93aa0/0x3f93ab0) have no metadata_target. metadata_methods.jsonl is 404 on main.", "unknown": "Identity of the 24 unidentified BL targets — runtime thunks, type/method resolution helpers, or further game/QA calls. No claim is made about what they are.", "what_would_resolve_it": "metadata_methods.jsonl (SHA 7d6a73ce..., 404 on main, user PC/Drive only) mapping each target vaddr to a method, plus global-metadata.dat for type arguments."},
   {"id": "U8", "evidence": "Owner is PWC.QA.RTA.RTALevelsTester (QA RTA tooling); the machine is invoked only from within QA tester code as far as this file shows, yet it calls SaveBuildingData (game) and FindObjectsOfType (Unity scene query).", "unknown": "QA boundary — the machine is QA-owned and QA-driven, but it reads scene objects and writes game building data, so the QA/game boundary is not clean for this machine.", "what_would_resolve_it": "Resolution of U1 and U7: once every callee is identified, the boundary can be drawn from measured calls instead of namespace names."},
   {"id": "U9", "evidence": "Parent acceptance (t026_acceptance): 449 children; machine inventory and bounded-flow census are discovery, not 449 recovered contracts; 458 events and 1147 closure candidates are a separate discovery round.", "unknown": "Global async/event coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.", "what_would_resolve_it": "Per-child records for the remaining 448 machines plus the discovery round for events/closures (parent T026 scope, not this child)."}
 ],
 "divergences": [
   {"what": "Spec external_inputs_missing says out/recon/il2cpp/libil2cpp.so is '404 on main (not versioned; user PC/Drive only)'.", "found": "That path is indeed 404, but libil2cpp.so IS in the repo at il2cpp_in/libil2cpp.so (commit d59ef7f3, HEAD 200 on main 2026-12-12). The spec's path is outdated; the SHA b63661fa... matches the in-repo file. Recorded as a divergence in every verdict of this batch. Not needed for this child (unknown_control 0, no jump table in the window)."},
   {"what": "Spec flow_census.bytes 1712.", "found": "1712 is the inspection window byte count (census inspection.bytes), not the census JSON file size (84450 bytes on disk). No contradiction; recorded to avoid confusion."}
 ],
 "evidence_provenance": [
   {"file": "out/recon/t026-flow-census/020013e9.json", "sha256": census_sha, "bytes_on_disk": 84450, "note": "Census record re-downloaded from main and SHA-verified against the spec before use. Method MoveNext def idx 28960, token 0x06007121, rid 28961, slot 4, vaddr 0x2201a50; status bounded_flow_only; 399 reachable instructions; inspection window 0x2201a50-0x2202100, 1712 bytes, SHA 81004e21..., capped false, complete_body_proven false; 435 edges (390 fallthrough, 44 taken, 1 RET); 71 calls; unknown_control 0."},
   {"file": "out/recon/t026-flow-census/020013e9.bin", "sha256": bin_sha, "bytes_on_disk": 1712, "note": "Raw window re-downloaded from main; SHA verified against census inspection.sha256 before disassembly. Independent capstone disassembly: 428 linear instructions, 71/71 BL sites+targets match the census, RET at 0x2201c68, taken 44, all taken targets inside the window."},
   {"file": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTALevelsTester.cs", "sha256": cs_sha, "lines": 281, "note": "Owner .cs re-downloaded from main. Machine struct lines 45-58 nested in <>c__DisplayClass14_0; fields lines 46-50; MoveNext line 52 empty; start function lines 66-67 with [AsyncStateMachine]; grep StartCoroutine 0 matches, SaveBuildingData 0 matches."},
   {"file": "batch-20-24/tasks_main.json (queue rev 2210)", "sha256": queue_sha, "note": "Child record: state pending, dependencies T022/T023/T024/T025, attempts=[], lease=null, review=null, scope.reason 'Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.' Read-only in this run."},
   {"file": "batch-20-24/specs_batch-22.json", "note": "Child spec: id, title, acceptance, allowed_paths, outputs, evidence pointers (flow census SHA 5daf9ab1... + owner .cs path), external_inputs_missing (3 il2cpp files), batch=22. Spec SHA for the census JSON verified by re-download before use."},
   {"file": "pilot-results/020013cf/result.json + notes.md + claim.json", "note": "FORMAT MODEL ONLY: identity/flow_census/owner_cs/scope_exclusion_reviewed/unknowns/provenance/external_inputs_absent structure. Content is this child's own measured evidence; the pilot child was a null slot, this one has 1712 bytes of MoveNext."}
 ],
 "external_inputs_absent": [
   {"path": "out/recon/il2cpp/global-metadata.dat", "sha256": "1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6", "status": "404 on main — confirmed by HEAD request 2026-12-12; user PC/Drive only; NOT present locally; NOT depended on"},
   {"path": "out/recon/il2cpp/metadata_methods.jsonl", "sha256": "7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb", "status": "404 on main — confirmed by HEAD request 2026-12-12; user PC/Drive only; NOT present locally; NOT depended on"},
   {"path": "out/recon/il2cpp/libil2cpp.so", "sha256": "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728", "status": "404 on main at this path — confirmed by HEAD request 2026-12-12 — BUT present in-repo at il2cpp_in/libil2cpp.so (200 on main, commit d59ef7f3). See divergences. NOT downloaded, NOT depended on in this run (no jump table in the window)."},
   {"path": "out/recon/tasks/T032/coroutines.jsonl", "sha256": "cd2f04fb27ca363c6543cba4867b63eb77d5c19df405cce37f2718d9eb4e2601", "status": "Listed as an input_ref of this child in the queue; NOT present locally; NOT depended on"},
   {"path": "docs/RECON_COROUTINES.md", "sha256": "763bf4e8a7c53206938917675756795b13e5d321fd659909ab63fbeee5253653", "status": "Listed as an input_ref of this child in the queue; NOT present locally; NOT depended on"},
   {"path": "reports/recon/loading_fade_contract.json", "sha256": "7101aaff91c018fae1f576e7745b22f3c611c53f2e9d25d90a0beba8b785cf0b", "status": "Listed as an input_ref of this child in the queue; NOT present locally; NOT depended on"},
   {"path": "docs/AVATAR_WORLD_MASTER_PLAN.md", "sha256": "7c2bd4dbb3a3e29c12e347cfd66e232996a25ae36303de2e33d29d8cfd70611f", "status": "Listed as an input_ref of this child in the queue; NOT present locally; NOT depended on"}
 ],
 "review_gate": {
   "required": "Independent review before done (child acceptance + parent acceptance).",
   "status": "NOT YET DONE in this run — this record is a worker verdict (partial) awaiting independent review; the child stays pending."
 },
 "claim": {
   "claimed_locally": "2026-12-12",
   "github_modified": False,
   "queue_modified": False,
   "scope": "local-only exclusion-review verdict (partial); no GitHub write, no queue modification, no clone, no repo code executed",
   "worker": "batch-22-child-1-of-5"
 },
 "scope": "EXCLUSION-REVIEW VERDICT ONLY (partial). This file records that T026/STATE_MACHINE/020013e9 has 1712 bytes of MoveNext with a measured call to game code (WorldBuildingsDataManager.SaveBuildingData), which the recorded QA/automation exclusion does not cover; the hidden-dependency proof is NOT PROVEN, so the exclusion record cannot be accepted as done. It is NOT a lifecycle contract: no states, transitions, effects or full-body claims are made, because the body is incomplete and its semantics were not recovered."
}
json.dump(result, open('result.json','w'), indent=1, ensure_ascii=False)
print("wrote result.json, calls:", len(calls))
print("move file_offset: 0x%x" % mv_fo)
print("census sha:", census_sha)
print("bin sha:", bin_sha)
print("cs sha:", cs_sha)
print("queue sha:", queue_sha)
