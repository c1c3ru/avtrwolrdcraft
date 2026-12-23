#!/usr/bin/env python3
"""Build result.json for T026/STATE_MACHINE/020013f6 from the verified census.
Census method/inspection/flow metadata are copied verbatim from the downloaded
census file (SHA-verified), never re-typed. All addresses come from the capstone
disassembly run in this session or from the census file itself.
"""
import json, hashlib

CHILD = "020013f6"
D = f"/home/hatch/workspace/avtrwolrdcraft-t026/batch-20-24/batch-23/{CHILD}"
census = json.load(open(f"{D}/census_{CHILD}.json"))
census_sha = hashlib.sha256(open(f"{D}/census_{CHILD}.json", "rb").read()).hexdigest()
bin_sha = hashlib.sha256(open(f"{D}/census_{CHILD}.bin", "rb").read()).hexdigest()
cs_sha = hashlib.sha256(open(f"{D}/RTAManager.cs", "rb").read()).hexdigest()
xref_sha = hashlib.sha256(open(f"{D}/xref_020013f5.json", "rb").read()).hexdigest()
assert census_sha == "abb2de7bbd93557d6f9c1dfde8882a9f577daa5d0685a67da811b8bce504c131"
assert bin_sha == census["inspection"]["sha256"]
assert census["inspection"]["bytes"] == 652

DELTA = 0x4000  # measured: all 11 metadata_targets in this child's census give vaddr-file_offset == 0x4000
calls = []
for c in census["flow"]["calls"]:
    entry = {"site": c["site"], "kind": c["kind"], "target": c["target"],
             "exceptions": c["exceptions"], "returns": c["returns"]}
    mts = []
    for t in c["metadata_targets"]:
        assert int(t["vaddr"], 16) - int(t["file_offset"], 16) == DELTA
        mts.append({"image": t["image"], "declaring_type": t["declaring_type"],
                    "name": t["name"], "token": t["token"],
                    "method_definition_index": t["method_definition_index"],
                    "parameter_count": t["parameter_count"],
                    "vaddr": t["vaddr"], "file_offset": t["file_offset"],
                    "file_offset_source": "verbatim_from_census"})
    entry["metadata_targets"] = mts
    if not mts:
        entry["file_offset"] = hex(int(c["target"], 16) - DELTA)
        entry["file_offset_source"] = "derived_from_measured_delta_0x4000"
    calls.append(entry)

named = [c for c in calls if c["metadata_targets"]]
unnamed = [c for c in calls if not c["metadata_targets"]]
distinct_unnamed = sorted({c["target"] for c in unnamed})

result = {
  "schema_version": 2,
  "task": "T026/STATE_MACHINE/020013f6",
  "identity": {
    "kind": "async_metadata_interface",
    "machine": "<StartTestsAsync>d__12",
    "owner": "PWC.QA.RTA.RTAManager",
    "title": "Reconcile lifecycle PWC.QA.RTA.RTAManager::<StartTestsAsync>d__12",
    "type_definition_index": 5108,
    "type_token": "0x020013f6"
  },
  "base": {
    "main_head": "5b583264",
    "queue_revision": 2210,
    "state_in_queue": "pending",
    "dependencies": ["T022", "T023", "T024", "T025"],
    "queue_counts": {"done": 667, "ready": 11, "pending": 209, "blocked": 20, "rejected": 1, "total": 908},
    "queue_sha256": "c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd",
    "pr_204_batch3": "open, not merged at base verification"
  },
  "disposition": "excluded_reimplementation_scope_only",
  "classification": "VERDICT_PARTIAL_exclusion_reviewed_hidden_dependency_not_proven",
  "verdict": {
    "recommendation": "partial",
    "reason": "The recorded QA/automation exclusion matches what the bytes and the owner .cs show (QA test driver in PWC.QA.RTA; named callees are RTAManager itself, mscorlib and UnityEngine.Debug; transitive named callees of PerformTests_Internal stay in PWC.QA.RTA / framework), but the proof that no required dependency is hidden does NOT close: 20 of 31 call sites (13 distinct targets) have no metadata target and cannot be identified without metadata_methods.jsonl; no caller of StartTestsAsync is visible (Cpp2IL bodies are empty; the plausible QA-panel entry RTAPanelUIHandler.StartTests() is a name only); and the machine's fields carry game data types (Item, LevelWorldType, LevelType). Per the task rule, any central check that does not close makes hidden_dependency_proof NOT PROVEN and the verdict partial; the child stays pending, documented."
  },
  "scope_exclusion_reviewed": {
    "exclusion_as_recorded": "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies. (Queue scope.reason; census scope_disposition excluded_reimplementation_scope_only agrees.)",
    "hidden_dependency_proof": "NOT PROVEN",
    "evidence": "Named callees are QA/framework only (see disassembly.calls_named); the direct callee PerformTests_Internal (sibling child 020013f5, census SHA-verified in this run) itself calls only PWC.QA.RTA classes, mscorlib/System and UnityEngine.Debug among its 41 named call sites. BUT 20 of 31 call sites in this MoveNext have no metadata target (13 distinct runtime-helper addresses, identities unknown without metadata_methods.jsonl), no caller of the public static StartTestsAsync is visible in any checked RTA .cs file, and the machine fields carry game data types (Item, LevelWorldType, LevelType). The exclusion is therefore reviewed and consistent with the evidence, but NOT proven to hide no required dependency."
  },
  "flow_census": {
    "file": "out/recon/t026-flow-census/020013f6.json",
    "sha256": census_sha,
    "file_bytes_on_disk": 37372,
    "method": census["method"],
    "status": census["status"],
    "semantic_completion": census["semantic_completion"],
    "can_accept_machine": census["can_accept_machine"],
    "inspection": census["inspection"],
    "reachable_instructions": census["flow"]["reachable_instruction_count"],
    "reachable_addresses_count": len(census["flow"]["reachable_addresses"]),
    "complete_body_proven": census["flow"]["complete_body_proven"],
    "exception_edges_recovered": census["flow"]["exception_edges_recovered"],
    "unknown_control": census["flow"]["unknown_control"],
    "assumptions": census["flow"]["assumptions"]
  },
  "disassembly": {
    "tool": "capstone 5.0.7 (independent linear sweep of census_020013f6.bin, base 0x2223c68)",
    "bin_file": "out/recon/t026-flow-census/020013f6.bin",
    "bin_sha256": bin_sha,
    "bin_bytes": 652,
    "linear_instruction_count": 163,
    "reachable_instruction_count": 153,
    "linear_minus_reachable": "10 words at 0x2223e28-0x2223e4c are jump-table data, not instructions (census correctly excludes them); the first table word at 0x2223e24 is counted reachable by the census via fallthrough from the BL at 0x2223e20",
    "gaps_in_linear_sweep": [],
    "last_instruction": {"address": "0x2223ef0", "mnemonic": "bl", "op": "#0x1914dc0"},
    "edges_strict": {"fallthrough": 149, "taken": 18, "RET": 1, "total": 168,
                     "note": "RET is named separately and never counted as taken; RET site is 0x2223e1c"},
    "taken_edge_sites": ["0x2223c80", "0x2223cb4", "0x2223cbc", "0x2223cc8", "0x2223cf4",
                          "0x2223d00", "0x2223d2c", "0x2223d3c", "0x2223d64", "0x2223d80",
                          "0x2223da4", "0x2223dc8", "0x2223dfc", "0x2223e24", "0x2223e58",
                          "0x2223e80", "0x2223ea4", "0x2223ebc"],
    "ret_sites": ["0x2223e1c"],
    "indirect_branches_br_blr_in_window": [],
    "flow_shape": "Entry prologue (0x2223c68) with static-init byte guards; state field read at [x19] (offset 0x0) with cbz to the resume path at 0x2223dcc; IsActive gate (BL 0x2220cb4) with tbz to the completion path at 0x2223dec; GetDirectoryPath + Directory.Exists/Delete sequence (0x2223d30-0x2223d4c); PerformTests_Internal call (0x2223d60) whose Task is awaited via GetAwaiter/get_IsCompleted/GetResult (0x2223d6c-0x2223de8) with the awaiter stored at [x19, #0x40]; completion path via AsyncTaskMethodBuilder.SetResult (0x2223e0c) and RET at 0x2223e1c; exception path from 0x2223e50 (SetException at 0x2223eb8, tail BLs at 0x2223eec/0x2223ef0 with no return inside the window). No semantic state values, yields or transitions are claimed: the census assumption states state dispatch/yield/field semantics were not recovered.",
    "jump_table": {"address_range": "0x2223e24-0x2223e4c", "entries": 12,
                   "entries_decode_as": "b #0x2223e50 (all 12 entries target 0x2223e50)",
                   "dispatch_mechanism": "NOT recovered: no br/blr indirect branch exists in the window; the table is entered by fallthrough after the BL at 0x2223e20; how an index selects an entry is unknown",
                   "census_treatment": "0x2223e28-0x2223e4c excluded from reachable addresses; 0x2223e24 counted reachable"},
    "methods": {"move": {"vaddr": "0x2223c68", "file_offset": "0x221fc68",
                          "file_offset_source": "derived_from_measured_delta_0x4000",
                          "window_bytes": 652, "exclusive_stop": "0x2223ef4",
                          "capped": False, "complete_body_proven": False}},
    "calls_named": [c for c in named],
    "calls_unnamed_count": len(unnamed),
    "calls_unnamed_sites": len(unnamed),
    "calls_unnamed_distinct_targets": distinct_unnamed,
    "calls_all": calls,
    "calls_summary": "31 BL sites: 11 with metadata targets (RTAManager.IsActive x1, RTAManager.GetDirectoryPath x2, System.IO.Directory.Exists x1, System.IO.Directory.Delete x1, RTAManager.PerformTests_Internal x1, System.Threading.Tasks.Task.GetAwaiter x1, System.Runtime.CompilerServices.TaskAwaiter.get_IsCompleted x1, TaskAwaiter.GetResult x1, AsyncTaskMethodBuilder.SetResult x1, AsyncTaskMethodBuilder.SetException x1), 20 without metadata targets (13 distinct addresses in the 0x1b88xxx / 0x3f93xxx / 0x24d1340 / 0x1c4d150 / 0x1914dc0 ranges). All 31 targets were confirmed as BL instructions at the cited sites by the independent capstone sweep; the census call list agrees exactly with the sweep."
  },
  "file_offset_derivation": {
    "delta": "0x4000",
    "delta_source": "re-derived from this child's own census metadata_targets: 11 of 11 give vaddr - file_offset == 0x4000 (RTAManager.IsActive, GetDirectoryPath x2, Directory.Exists, Directory.Delete, PerformTests_Internal, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult, AsyncTaskMethodBuilder.SetResult, AsyncTaskMethodBuilder.SetException)",
    "methods_move_file_offset": "0x221fc68",
    "calls_file_offsets": "verbatim from census where a metadata target exists; derived as vaddr - 0x4000 (marked derived_from_measured_delta_0x4000) for the 20 unnamed call sites"
  },
  "owner_cs": {
    "file": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAManager.cs",
    "sha256": cs_sha,
    "bytes": 3509,
    "lines": 104,
    "namespace": "PWC.QA.RTA (line 1)",
    "class_declaration": "public static class RTAManager (line 3)",
    "machine_declaration": "private struct <StartTestsAsync>d__12 : IAsyncStateMachine (lines 44-61)",
    "fields": [
      {"name": "<>1__state", "type": "int", "line": 46, "offset": "0x0"},
      {"name": "<>t__builder", "type": "AsyncTaskMethodBuilder", "line": 47, "offset": "0x8"},
      {"name": "testStore", "type": "bool", "line": 48, "offset": "0x20"},
      {"name": "testLevels", "type": "bool", "line": 49, "offset": "0x21"},
      {"name": "items", "type": "List<ValueTuple`2<Int32, Item>>", "line": 51, "offset": "0x28"},
      {"name": "levelsToTest", "type": "Dictionary<LevelWorldType, List`1<LevelType>>", "line": 52, "offset": "0x30"},
      {"name": "runWithSwitchers", "type": "bool", "line": 53, "offset": "0x38"},
      {"name": "<>u__1", "type": "TaskAwaiter", "line": 54, "offset": "0x40"}
    ],
    "methods_shown_empty": [
      {"name": "MoveNext()", "line": 56},
      {"name": "SetStateMachine(IAsyncStateMachine) [DebuggerHidden]", "line": 59}
    ],
    "start_function": {"name": "StartTestsAsync(bool testStore, bool testLevels, List<ValueTuple`2<Int32, Item>> items = null, Dictionary<LevelWorldType, List`1<LevelType>> levelsToTest = null, bool runWithSwitchers = true)",
                        "attribute": "[AsyncStateMachine(typeof(<StartTestsAsync>d__12))]", "lines": "92-93",
                        "body": "empty in Cpp2IL output",
                        "note": "The start function alone does NOT certify the coroutine/task driver: its body is empty, no factory/ctor bytes exist locally, and no caller is visible in this file."},
    "neighbouring_members_cited": [
      {"name": "GetDirectoryPath()", "line": 74},
      {"name": "IsActive()", "line": 79},
      {"name": "PerformTests_Internal(...)", "attribute": "[AsyncStateMachine(typeof(<PerformTests_Internal>d__13))]", "lines": "89-90"}
    ],
    "shared_game_types_in_fields": ["Item (in List<ValueTuple`2<Int32, Item>> items, line 51)",
                                     "LevelWorldType and LevelType (in Dictionary<LevelWorldType, List`1<LevelType>> levelsToTest, line 52)"],
    "start_coroutine_mentions_in_file": 0,
    "cpp2il_caveats": ["Every method body in this file is empty ('{ }'). Cpp2IL gives interface shape only; it proves no behavior, no callers and no state values.",
                       "Field offsets shown are the Cpp2IL-displayed values; they agree with the disassembly (state at [x19] offset 0x0, awaiter stored at [x19, #0x40]), but no independent field-table verification exists (global-metadata.dat absent)."]
  },
  "caller_search": {
    "checked_files": ["RTAManager.cs", "xref_RTAPanelUIHandler.cs", "xref_RTAMonoBehaviour.cs",
                      "xref_RTACoroutineRunner.cs", "xref_RTATaskCoroutineBridge.cs",
                      "xref_RTATasksUtils.cs", "xref_RTAPanelAllTestsSettingsPageUI.cs"],
    "start_coroutine_mentions_in_checked_files": 0,
    "start_tests_async_callers_visible": "none: no checked file contains a call to StartTestsAsync (Cpp2IL bodies are empty, so call sites are not visible in .cs text at all)",
    "plausible_qa_panel_entry": "RTAPanelUIHandler.cs line 110: public static void StartTests() { } — name-only; its body is empty in Cpp2IL, so the call to RTAManager.StartTestsAsync is NOT visible and NOT claimed",
    "note": "This is an async-Task state machine (AsyncTaskMethodBuilder), not a Unity IEnumerator coroutine, so no StartCoroutine is expected; its driver is whoever awaits the returned Task. That driver is unidentified."
  },
  "transitive_callee_check": {
    "direct_qa_callee": "RTAManager.PerformTests_Internal (sibling child 020013f5)",
    "source": "xref_020013f5.json — census of the sibling, SHA-verified in this run (37c6ee769afca35c1f94bfb470b718c836ece1bc16332719a405856750194988)",
    "sibling_status": "bounded_flow_only, 973 reachable instructions, 185 calls, 41 named sites",
    "sibling_named_callees": ["PWC.QA.RTA.RTALevelsTester.DictionaryToList / StartTestAsync / get_AllCachedLevelTypes",
                              "PWC.QA.RTA.RTALogger..ctor / Stop",
                              "PWC.QA.RTA.RTAManager.GetDirectoryPath",
                              "PWC.QA.RTA.RTAStoreTester.StartTestAsync",
                              "System.Diagnostics.Stopwatch, System.String, System.TimeSpan",
                              "UnityEngine.Debug.Log / LogError"],
    "sibling_named_callees_outside_qa_framework": "none among the 41 named sites",
    "sibling_unnamed_sites": "144 of 185 call sites in the sibling also lack metadata targets (same runtime-helper address ranges) — the unnamed-target gap is systematic, not specific to this child",
    "conclusion": "The transitive named-callee chain stays inside PWC.QA.RTA + mscorlib/System + UnityEngine.Debug. The unnamed runtime-helper sites remain unidentified in both machines."
  },
  "acceptance_gate_assessment": {
    "assessment": "NOT MET — and not claimable from the evidence in this run. The parent acceptance requires entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. This record measures a bounded MoveNext window (652 bytes, 153 reachable instructions, complete_body_proven false, exception edges not recovered, jump-table dispatch not recovered) and reviews the recorded exclusion; it does NOT build a semantic lifecycle contract and does NOT certify the machine. The exclusion review itself is incomplete: hidden_dependency_proof is NOT PROVEN (see unknowns U1, U2, U3, U5).",
    "documented_acceptance": "exclusion review (partial) + bounded MoveNext measurement only",
    "parent_acceptance": "For required lifecycle certification: entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. For an excluded candidate, review only the existing scope exclusion and prove no required dependency is hidden; do not fabricate a semantic lifecycle contract.",
    "start_function_note": "The start function alone does NOT certify the coroutine/task driver. StartTestsAsync() (lines 92-93) carries [AsyncStateMachine] but its body is empty in Cpp2IL, no factory/ctor bytes exist locally, and no caller or StartCoroutine is visible in the checked files, so no entry claim is made at all."
  },
  "unknowns": [
    {"id": "U1", "unknown": "Identity of the 20 unnamed call sites (13 distinct targets: 0x1b886e8, 0x1b88694, 0x1b8885c, 0x1b88980, 0x1b886fc, 0x1b88dac, 0x24d1340, 0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0, 0x1c4d150, 0x1914dc0) — whether any of them reaches managed game code that the reimplementation would need.",
     "evidence": "Census calls list (verified against the independent capstone sweep: all 31 BL sites confirmed): 20 sites have metadata_targets []. The same addresses appear with empty metadata_targets in the sibling 020013f5 census (144 of 185 sites unnamed). Call-site patterns (adrp+ldr of a class pointer immediately before BL 0x1b886e8; null-check before BL 0x1b8885c; exception-path BLs 0x3f93xxx near the code-registration address 0x3f9a2d0) are consistent with IL2CPP runtime helpers, but that is a pattern observation, not an identification.",
     "what_would_resolve_it": "metadata_methods.jsonl (SHA 7d6a73ce…) mapping these vaddrs to methods, or read-only disassembly of the targets in il2cpp_in/libil2cpp.so at file_offset vaddr-0x4000."},
    {"id": "U2", "unknown": "Who drives this machine: the caller of the public static StartTestsAsync, and what awaits its returned Task.",
     "evidence": "No caller of StartTestsAsync is visible in RTAManager.cs or the 6 other RTA .cs files checked (Cpp2IL bodies are empty). RTAPanelUIHandler.StartTests() (line 110) is a plausible QA-panel entry by name only. No StartCoroutine mention exists in any checked file (grep: 0).",
     "what_would_resolve_it": "A native cross-reference search for callers of the StartTestsAsync wrapper / the MoveNext vaddr, or source-level call-site evidence; then confirmation the caller is QA-only."},
    {"id": "U3", "unknown": "Whether the game data types carried by the machine's fields (Item, LevelWorldType, LevelType) make the machine a required dependency of the reimplementation, or whether they are only test parameters passed through QA code.",
     "evidence": "Owner .cs lines 51-52: items List<ValueTuple`2<Int32, Item>> at offset 0x28, levelsToTest Dictionary<LevelWorldType, List`1<LevelType>> at offset 0x30; the same types appear in the StartTestsAsync and PerformTests_Internal signatures (lines 90, 93). The disassembly loads these fields ([x19, #0x28], [x19, #0x30]) and passes them to PerformTests_Internal at 0x2223d60.",
     "what_would_resolve_it": "The T024/T025 reconciliation and the parent scope decision on whether QA drivers over game data types are required dependencies; no game-code caller of this machine has been found (U2)."},
    {"id": "U4", "unknown": "Dependencies T022, T023, T024, T025 — all four are state pending in the queue (rev 2210); none was examined in this run. The final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.",
     "evidence": "Queue record (tasks_main.json rev 2210, SHA c1c36dfa…): this child lists T022, T023, T024, T025 as dependencies; attempts [], review null. Parent acceptance lists T024 and T025 as blockers.",
     "what_would_resolve_it": "Reconciliation/acceptance of T022-T025 under the parent T026 plan, then a re-check of this record against what they establish (especially the method mapping U1 and any scheduler semantics)."},
    {"id": "U5", "unknown": "Jump-table dispatch and exception-path semantics: how the 12-entry table at 0x2223e24-0x2223e4c is indexed, what the handler at 0x2223e50 does for each state, and the full exception edges (exception_edges_recovered false, complete_body_proven false).",
     "evidence": "Census: unknown_control [], exception_edges_recovered false, complete_body_proven false, assumption 'A next-metadata-start/capped range is an inspection bound, not body extent proof.' Capstone sweep: no br/blr in the window; all 12 table entries decode as b #0x2223e50; the window ends at 0x2223ef4 with two trailing BLs (0x2223eec, 0x2223ef0) and no RET after them.",
     "what_would_resolve_it": "Read-only disassembly of the dispatcher and of the handler region beyond the window in il2cpp_in/libil2cpp.so, plus the exception-handling metadata."},
    {"id": "U6", "unknown": "Entry/factory/ctor — how the state machine struct is created and what initial state it starts in; the async builder setup before MoveNext runs.",
     "evidence": "StartTestsAsync() body empty in Cpp2IL (lines 92-93); no factory/ctor/wrapper bytes exist locally; the MoveNext prologue reads the state field at [x19] offset 0x0 and branches on it, but the initial-state value is not measured.",
     "what_would_resolve_it": "The StartTestsAsync wrapper bytes (factory/builder setup) and the ctor window, once recoverable."},
    {"id": "U7", "unknown": "QA boundary/timing — whether this machine ever runs in the shipped game, on what trigger, and what happens on stop/host destruction; whether the RTA panel is reachable in the shipped build or only in a QA build.",
     "evidence": "Owner class is a public static class in namespace PWC.QA.RTA (QA/RTA tooling); the machine is an async Task state machine, not a Unity coroutine; no runtime observation exists in this run.",
     "what_would_resolve_it": "Build/panel reachability evidence for the RTA panel plus runtime observation; out of scope for this static child."},
    {"id": "U8", "unknown": "Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.",
     "evidence": "Parent T026 scope: 449 children; this verdict covers 020013f6 only.",
     "what_would_resolve_it": "Per-child verdicts/contracts for the remaining children plus the discovery round for events/closures (parent T026 scope, not this child)."}
  ],
  "evidence_provenance": [
    {"file": "batch-23/020013f6/census_020013f6.json", "sha256": census_sha, "bytes": 37372,
     "note": "Flow census downloaded from main in this run; SHA matches the spec (abb2de7b…). Status bounded_flow_only, 153 reachable instructions, inspection window 0x2223c68-0x2223ef4, 652 bytes. Spec 'bytes' 652 is the inspection-window byte count, not the JSON file size (37372)."},
    {"file": "batch-23/020013f6/census_020013f6.bin", "sha256": bin_sha, "bytes": 652,
     "note": "Raw window downloaded from main in this run; SHA matches inspection.sha256. Independently disassembled with capstone 5.0.7: 163 linear instructions, 0 gaps; census call list agrees exactly with the sweep."},
    {"file": "batch-23/020013f6/RTAManager.cs", "sha256": cs_sha, "bytes": 3509,
     "note": "Owner .cs downloaded from main in this run. Class <StartTestsAsync>d__12 lines 44-61; start function lines 92-93; no StartCoroutine in the file."},
    {"file": "batch-23/020013f6/xref_020013f5.json", "sha256": xref_sha,
     "note": "Cross-reference only (not a deliverable of this child): census of sibling 020013f5 (PerformTests_Internal), SHA matches its batch-23 spec entry (37c6ee76…). Used to check the transitive named-callee chain and to confirm the unnamed-target gap is systematic."},
    {"file": "batch-23/020013f6/xref_RTAPanelUIHandler.cs, xref_RTAMonoBehaviour.cs, xref_RTACoroutineRunner.cs, xref_RTATaskCoroutineBridge.cs, xref_RTATasksUtils.cs, xref_RTAPanelAllTestsSettingsPageUI.cs",
     "note": "Other RTA .cs files downloaded from main in this run for the caller search. No StartTestsAsync caller and no StartCoroutine mention in any of them; RTAPanelUIHandler.StartTests() at line 110 is name-only."},
    {"file": "batch-20-24/tasks_main.json", "sha256": "c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd",
     "note": "Queue copy, rev 2210, main HEAD 5b583264. Child record: state pending, dependencies T022/T023/T024/T025, 0 attempts, lease null, review null, scope.reason 'Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.' Read-only in this run."},
    {"file": "batch-20-24/specs_batch-23.json",
     "note": "Child spec: id, title, acceptance, allowed_paths, evidence pointers (flow census SHA abb2de7b…, owner .cs path), external_inputs_missing, batch 23. Spec values re-derived and re-checked against main in this run; one divergence found (see divergences)."}
  ],
  "external_inputs_absent": [
    {"path": "out/recon/il2cpp/libil2cpp.so", "sha256": "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728",
     "status": "404 on main at this path (confirmed in this run) — BUT the file IS present at il2cpp_in/libil2cpp.so (HTTP 200 confirmed in this run; commit d59ef7f3 per BASE_NOTE). See divergences; NOT downloaded in this run (74 MB) and NOT depended on."},
    {"path": "out/recon/il2cpp/global-metadata.dat", "sha256": "1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6",
     "status": "404 on main (confirmed in this run); NOT present locally; NOT depended on"},
    {"path": "out/recon/il2cpp/metadata_methods.jsonl", "sha256": "7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb",
     "status": "404 on main (confirmed in this run); NOT present locally; NOT depended on — its absence is what blocks U1"}
  ],
  "divergences": [
    {"field": "spec.external_inputs_missing[0]",
     "spec_says": "out/recon/il2cpp/libil2cpp.so: 404 on main (not versioned; user PC/Drive only)",
     "found": "The path out/recon/il2cpp/libil2cpp.so is indeed 404, but libil2cpp.so IS versioned on main at il2cpp_in/libil2cpp.so (HTTP 200 confirmed in this run; BASE_NOTE: commit d59ef7f3, 74,680,624 bytes, SHA b63661fa…). The spec entry is OUTDATED as written. The .so was not downloaded in this run; its SHA/size were not re-verified here."},
    {"field": "spec.evidence.flow_census.bytes",
     "spec_says": "bytes 652",
     "found": "652 is the inspection-window byte count (inspection.bytes), not the JSON file size (37372 bytes on disk). No contradiction once the field meaning is fixed; recorded to prevent a false mismatch."
    }
  ],
  "review_gate": {
    "required": "Independent review before done (child acceptance + parent acceptance).",
    "status": "NOT YET DONE in this run — this record is a worker verdict (partial) awaiting independent review; it does not close the child.",
    "mechanical_gate": "All cited addresses are real instructions confirmed by the capstone sweep (163 linear, 0 gaps) or census reachable addresses; all cited .cs lines are declarations (no [DebuggerHidden]/blank lines cited as declarations except where explicitly noted as the attribute line 58/92); strict edge count: fallthrough 149, taken 18, RET 1 (RET never counted as taken); census method/inspection metadata copied verbatim from the downloaded file by script; no hex hand-written in prose — every hex value in this file comes from the census JSON, the capstone output, or the .cs file."
  },
  "claim": {
    "claimed_locally": "2026-12-12",
    "github_modified": False,
    "queue_modified": False,
    "scope": "local-only verdict record; no GitHub write, no queue modification, no clone, no repo code executed",
    "worker": "batch-23-child-1-of-5"
  },
  "queue_modified": False,
  "semantic_completion": False,
  "scope": "PARTIAL EXCLUSION-REVIEW RECORD ONLY. This file reviews the recorded QA/automation exclusion for T026/STATE_MACHINE/020013f6 against a bounded MoveNext measurement (652 bytes, 153 reachable instructions) and the owner .cs, documents the central checks that close and those that do not, and records the explicit unknowns with what would resolve them. It is NOT a lifecycle contract: no states, transitions, effects or behaviors of MoveNext are certified, because the window is bounded (complete_body_proven false, exception edges not recovered) and 20 of 31 call sites are unidentified."
}

with open(f"{D}/result.json", "w") as f:
    json.dump(result, f, indent=1, ensure_ascii=False)
print("wrote result.json")
print("named calls:", len(named), "unnamed:", len(unnamed), "distinct unnamed:", distinct_unnamed)
