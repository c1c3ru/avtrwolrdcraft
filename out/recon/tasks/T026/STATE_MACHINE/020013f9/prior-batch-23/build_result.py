#!/usr/bin/env python3
"""Build result.json for T026/STATE_MACHINE/020013f9 from the verified census.
Census method/inspection/flow metadata copied verbatim from the downloaded
census file (SHA-verified), never re-typed.
"""
import json, hashlib

CHILD = "020013f9"
D = f"/home/hatch/workspace/avtrwolrdcraft-t026/batch-20-24/batch-23/{CHILD}"
census = json.load(open(f"{D}/census_{CHILD}.json"))
census_sha = hashlib.sha256(open(f"{D}/census_{CHILD}.json", "rb").read()).hexdigest()
bin_sha = hashlib.sha256(open(f"{D}/census_{CHILD}.bin", "rb").read()).hexdigest()
cs_sha = hashlib.sha256(open(f"{D}/RTAStoreTester.cs", "rb").read()).hexdigest()
assert census_sha == "d45bfeb2b5d52c4aaf06892be8e5ff184cf847cc09deadccad8f46ed459e584c"
assert bin_sha == census["inspection"]["sha256"]
assert census["inspection"]["bytes"] == 1432

DELTA = 0x4000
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
taken_sites = [e["site"] for e in census["flow"]["instruction_edges"] if e["kind"] == "taken"]
ret_sites = [e["site"] for e in census["flow"]["instruction_edges"] if e["kind"] == "RET"]

result = {
  "schema_version": 2,
  "task": "T026/STATE_MACHINE/020013f9",
  "identity": {
    "kind": "async_metadata_interface",
    "machine": "<<TryClaimItem_Internal>g__TryClickClaimButton|13_2>d",
    "owner": "PWC.QA.RTA.RTAStoreTester",
    "title": "Reconcile lifecycle PWC.QA.RTA.RTAStoreTester::<<TryClaimItem_Internal>g__TryClickClaimButton|13_2>d",
    "type_definition_index": 5111,
    "type_token": "0x020013f9"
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
    "reason": "Check (a) affirmatively fails: the named callees reach live game UI code — PazuCore.WindowManager.ShowClickBlocker (0x2225360 and 0x2225280), i.e. the QA machine shows a click-blocker overlay in the game UI — and the machine's own struct carries a UnityEngine.Component field (game type). In addition, 62 of 68 call sites (24 distinct targets, including managed-range addresses 0x23e2788, 0x24f0964, 0x24f13a8, 0x250f6f0, 0x25baf74, 0x2b311e0, 0x2fc0e34, 0x2fc0e64, 0x2fda800, 0x3077750, 0x3077980) have no metadata target and cannot be identified without metadata_methods.jsonl. The recorded exclusion matches the owner class nominally (PWC.QA.RTA), but hidden_dependency_proof is NOT PROVEN; the child stays pending, documented."
  },
  "scope_exclusion_reviewed": {
    "exclusion_as_recorded": "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies. (Queue scope.reason; census scope_disposition excluded_reimplementation_scope_only agrees.)",
    "hidden_dependency_proof": "NOT PROVEN",
    "evidence": "Named callees include PazuCore.WindowManager.ShowClickBlocker (game UI framework, Assembly-CSharp.dll, called twice) — the machine manipulates a game UI overlay — plus RTAInput.TryClickAsync (QA input driver) and UnityEngine.Object equality checks. The struct field 'component' is a UnityEngine.Component (game type). 62 of 68 call sites are unidentified. The exclusion is reviewed and consistent with the owner class, but NOT proven to hide no required dependency — on the contrary, the measured bytes show a direct dependence on game UI state and objects."
  },
  "flow_census": {
    "file": "out/recon/t026-flow-census/020013f9.json",
    "sha256": census_sha,
    "file_bytes_on_disk": 72259,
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
    "tool": "capstone 5.0.7 (independent linear sweep of census_020013f9.bin, base 0x222511c)",
    "bin_file": "out/recon/t026-flow-census/020013f9.bin",
    "bin_sha256": bin_sha,
    "bin_bytes": 1432,
    "linear_instruction_count": 358,
    "reachable_instruction_count": 333,
    "linear_minus_reachable": "25 words at 0x22255a0-0x2225600 are jump-table data, not instructions (census correctly excludes them)",
    "gaps_in_linear_sweep": [],
    "last_instruction": {"address": "0x22256b0", "mnemonic": "bl", "op": "#0x1914dc0"},
    "edges_strict": {"fallthrough": 326, "taken": 32, "RET": 1, "total": 359,
                     "note": "RET is named separately and never counted as taken; RET site is 0x222549c"},
    "taken_edge_sites": taken_sites,
    "ret_sites": ret_sites,
    "indirect_branches_br_blr_in_window": [],
    "flow_shape": "Entry prologue (0x222511c) with static-init byte guards; state field read at [x19] (offset 0x0) with tbnz dispatch to 0x2225204. Named game-UI sequence: PazuCore.WindowManager.ShowClickBlocker (BL 0x2225280 and BL 0x2225360), UnityEngine.Object.op_Equality/op_Inequality checks, RTAInput.TryClickAsync (BL 0x22252f8 and BL 0x22254bc). The machine's Component field is read from [x19, #0x20] (matches the .cs field offset 0x20). Completion/RET at 0x222549c; exception path from 0x2225604 after the jump table. No semantic state values, yields or transitions are claimed: the census assumption states state dispatch/yield/field semantics were not recovered.",
    "jump_table": {"address_range": "0x22255a0-0x2225600", "entries": 25,
                   "entries_decode_as": "b #0x2225604 (all 25 entries target 0x2225604)",
                   "dispatch_mechanism": "NOT recovered: no br/blr indirect branch exists in the window; the table is entered by fallthrough after the BL at 0x222559c (taken edge 0x222559c -> 0x2225604 is the first table word counted as a taken edge by the census); how an index selects an entry is unknown",
                   "census_treatment": "0x22255a0-0x2225600 excluded from reachable addresses"},
    "methods": {"move": {"vaddr": "0x222511c", "file_offset": "0x222111c",
                          "file_offset_source": "derived_from_measured_delta_0x4000",
                          "window_bytes": 1432, "exclusive_stop": "0x22256b4",
                          "capped": False, "complete_body_proven": False}},
    "calls_named": named,
    "calls_unnamed_count": len(unnamed),
    "calls_unnamed_sites": len(unnamed),
    "calls_unnamed_distinct_targets": distinct_unnamed,
    "calls_all": calls,
    "calls_summary": "68 BL sites: 6 with metadata targets (PazuCore.WindowManager.ShowClickBlocker x2, UnityEngine.Object.op_Equality x1, UnityEngine.Object.op_Inequality x1, RTAInput.TryClickAsync x2), 62 without metadata targets (24 distinct addresses). All 68 BL sites and targets were confirmed by the independent capstone sweep; the census call list agrees exactly with the sweep."
  },
  "file_offset_derivation": {
    "delta": "0x4000",
    "delta_source": "re-derived from this child's own census metadata_targets: 6 of 6 give vaddr - file_offset == 0x4000 (PazuCore.WindowManager.ShowClickBlocker x2, UnityEngine.Object.op_Equality, UnityEngine.Object.op_Inequality, RTAInput.TryClickAsync x2)",
    "methods_move_file_offset": "0x222111c",
    "calls_file_offsets": "verbatim from census where a metadata target exists; derived as vaddr - 0x4000 (marked derived_from_measured_delta_0x4000) for the 62 unnamed call sites"
  },
  "owner_cs": {
    "file": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAStoreTester.cs",
    "sha256": cs_sha,
    "bytes": 10211,
    "lines": 281,
    "namespace": "PWC.QA.RTA (line 1)",
    "class_declaration": "public static class RTAStoreTester (line 3)",
    "machine_declaration": "private struct <<TryClaimItem_Internal>g__TryClickClaimButton|13_2>d : IAsyncStateMachine (lines 20-32)",
    "fields": [
      {"name": "<>1__state", "type": "int", "line": 22, "offset": "0x0"},
      {"name": "<>t__builder", "type": "AsyncTaskMethodBuilder<Boolean>", "line": 23, "offset": "0x8"},
      {"name": "component", "type": "Component", "line": 24, "offset": "0x20"},
      {"name": "<>u__1", "type": "TaskAwaiter<Boolean>", "line": 25, "offset": "0x28"}
    ],
    "methods_shown_empty": [
      {"name": "MoveNext()", "line": 27},
      {"name": "SetStateMachine(IAsyncStateMachine) [DebuggerHidden]", "line": 30}
    ],
    "start_function": {"name": "<TryClaimItem_Internal>g__TryClickClaimButton|13_2(Component component)",
                        "signature": "internal static Task<Boolean>",
                        "attribute": "[AsyncStateMachine(typeof(<<TryClaimItem_Internal>g__TryClickClaimButton|13_2>d))]", "lines": "258-260",
                        "body": "empty in Cpp2IL output",
                        "note": "The start function alone does NOT certify the coroutine/task driver: its body is empty, no factory/ctor bytes exist locally. This machine is a compiler-generated local function of TryClaimItem_Internal (parent machine <TryClaimItem_Internal>d__13, child 02001404, also excluded); it is driven from inside that QA parent (its sibling 020013f8 calls it directly at 0x2224ef0), not directly by game code — but its bytes manipulate live game UI (see scope_exclusion_reviewed)."},
    "neighbouring_members_cited": [
      {"name": "<<TryClaimItem_Internal>g__EnsureClaimMade|13_1>d struct", "lines": "6-18"},
      {"name": "<TryClaimItem_Internal>g__EnsureClaimMade|13_1()", "attribute": "[AsyncStateMachine]", "lines": "254-256"},
      {"name": "TryClaimItem_Internal(int itemIndex, Item item)", "attribute": "[AsyncStateMachine(typeof(<TryClaimItem_Internal>d__13))]", "lines": "277-278"}
    ],
    "shared_game_types_in_fields": ["Component (UnityEngine.Component, field 'component', line 24, offset 0x20) — a game object type held by the machine itself; the disassembly reads it from [x19, #0x20]"],
    "start_coroutine_mentions_in_file": 0,
    "cpp2il_caveats": ["Every method body in this file is empty ('{ }'). Cpp2IL gives interface shape only; it proves no behavior, no callers and no state values.",
                       "Field offsets shown are the Cpp2IL-displayed values; they agree with the disassembly (state at [x19] offset 0x0, component read at [x19, #0x20]), but no independent field-table verification exists (global-metadata.dat absent)."]
  },
  "caller_search": {
    "checked_files": ["RTAStoreTester.cs (owner)"],
    "start_coroutine_mentions_in_checked_files": 0,
    "drivers_visible": "This machine is a local function of TryClaimItem_Internal; its sibling 020013f8 calls it directly (BL 0x2224ef0 -> 0x2224a30, verified in the sibling's census and disassembly). No game-code caller is visible in the owner file (Cpp2IL bodies are empty).",
    "note": "This is an async-Task state machine (AsyncTaskMethodBuilder<Boolean>), not a Unity IEnumerator coroutine, so no StartCoroutine is expected; its driver is whoever awaits the returned Task<Boolean> — the QA parent chain. The machine's dependence on game code is on the callee side (PazuCore UI manipulation) and in its own Component field, not on the caller side."
  },
  "acceptance_gate_assessment": {
    "assessment": "NOT MET — and not claimable from the evidence in this run. The parent acceptance requires entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. This record measures a bounded MoveNext window (1432 bytes, 333 reachable instructions, complete_body_proven false, exception edges not recovered, jump-table dispatch not recovered) and reviews the recorded exclusion; it does NOT build a semantic lifecycle contract and does NOT certify the machine. The exclusion review itself is incomplete: hidden_dependency_proof is NOT PROVEN (see unknowns U1, U2, U3, U5) — and check (a) affirmatively shows game-UI reach and check (c) affirmatively shows a game-typed field.",
    "documented_acceptance": "exclusion review (partial) + bounded MoveNext measurement only",
    "parent_acceptance": "For required lifecycle certification: entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. For an excluded candidate, review only the existing scope exclusion and prove no required dependency is hidden; do not fabricate a semantic lifecycle contract.",
    "start_function_note": "The start function alone does NOT certify the coroutine/task driver. <TryClaimItem_Internal>g__TryClickClaimButton|13_2(Component) (lines 258-260) carries [AsyncStateMachine] but its body is empty in Cpp2IL, no factory/ctor bytes exist locally, so no entry claim is made at all."
  },
  "unknowns": [
    {"id": "U1", "unknown": "Identity of the 62 unnamed call sites (24 distinct targets), in particular the managed-range targets 0x23e2788, 0x24f0964, 0x24f13a8, 0x250f6f0, 0x25baf74, 0x2b311e0, 0x2fc0e34, 0x2fc0e64, 0x2fda800, 0x3077750, 0x3077980 — whether any of them is game code beyond the ShowClickBlocker calls already identified.",
     "evidence": "Census calls list (verified against the independent capstone sweep: all 68 BL sites confirmed): 62 sites have metadata_targets []. The named ShowClickBlocker calls prove that at least some callees in this window are game UI code; the unnamed managed-range targets cannot be excluded from being game code either.",
     "what_would_resolve_it": "metadata_methods.jsonl (SHA 7d6a73ce…) mapping these vaddrs to methods, or read-only disassembly of the targets in il2cpp_in/libil2cpp.so at file_offset vaddr-0x4000."},
    {"id": "U2", "unknown": "Full driver chain: which code awaits this local function's Task<Boolean>, and whether the parent TryClaimItem_Internal itself is ever driven by game code rather than the QA test runner.",
     "evidence": "The machine is a local function of TryClaimItem_Internal (parent child 02001404, excluded, pending); its sibling 020013f8 calls it directly (BL 0x2224ef0 -> 0x2224a30). Cpp2IL bodies are empty, so no wider call chain is visible in .cs text. No StartCoroutine mention exists in the owner file (grep: 0).",
     "what_would_resolve_it": "A native cross-reference search for callers of TryClaimItem_Internal / StartTestAsync, or source-level call-site evidence; then confirmation the chain is QA-only."},
    {"id": "U3", "unknown": "Whether the PazuCore UI dependence (ShowClickBlocker) and the Component field make this machine a required dependency of the reimplementation — i.e. whether reimplementing the store-claim flow would need this QA click step — or whether the dependence is one-way driving that the reimplementation can drop.",
     "evidence": "Named calls at 0x2225280 and 0x2225360 (PazuCore.WindowManager.ShowClickBlocker), both Assembly-CSharp.dll; field 'component' is a UnityEngine.Component (line 24, offset 0x20), read from [x19, #0x20] in the disassembly; RTAInput.TryClickAsync called twice (0x22252f8, 0x22254bc).",
     "what_would_resolve_it": "The T024/T025 reconciliation and the parent scope decision on QA machines that manipulate live game UI; a semantic contract of what the claim click means in the game would be needed to judge substitutability."},
    {"id": "U4", "unknown": "Dependencies T022, T023, T024, T025 — all four are state pending in the queue (rev 2210); none was examined in this run. The final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.",
     "evidence": "Queue record (tasks_main.json rev 2210, SHA c1c36dfa…): this child lists T022, T023, T024, T025 as dependencies; attempts [], review null. Parent acceptance lists T024 and T025 as blockers.",
     "what_would_resolve_it": "Reconciliation/acceptance of T022-T025 under the parent T026 plan, then a re-check of this record against what they establish (especially the method mapping U1 and any scheduler semantics)."},
    {"id": "U5", "unknown": "Jump-table dispatch and exception-path semantics: how the 25-entry table at 0x22255a0-0x2225600 is indexed, what the handler at 0x2225604 does for each state, and the full exception edges (exception_edges_recovered false, complete_body_proven false).",
     "evidence": "Census: unknown_control [], exception_edges_recovered false, complete_body_proven false. Capstone sweep: no br/blr in the window; all 25 table entries decode as b #0x2225604; the window ends at 0x22256b4 with two trailing BLs (0x22256ac/0x22256b0 area — last instruction BL 0x22256b0) and no RET after them.",
     "what_would_resolve_it": "Read-only disassembly of the dispatcher and of the handler region beyond the window in il2cpp_in/libil2cpp.so, plus the exception-handling metadata."},
    {"id": "U6", "unknown": "Entry/factory/ctor — how the state machine struct is created and what initial state it starts in; the async builder setup before MoveNext runs; what Component is passed in.",
     "evidence": "Start function body empty in Cpp2IL (lines 258-260); no factory/ctor/wrapper bytes exist locally; the MoveNext prologue reads the state field at [x19] offset 0x0 and dispatches on it, but the initial-state value and the passed Component are not measured.",
     "what_would_resolve_it": "The start-function wrapper bytes (factory/builder setup) and the ctor window, once recoverable."},
    {"id": "U7", "unknown": "QA boundary/timing — whether this machine ever runs in the shipped game, on what trigger, and what happens on stop/host destruction; whether the RTA store tests are reachable in the shipped build or only in a QA build.",
     "evidence": "Owner class is a public static class in namespace PWC.QA.RTA (QA/RTA tooling); the machine is an async Task state machine, not a Unity coroutine; no runtime observation exists in this run.",
     "what_would_resolve_it": "Build/panel reachability evidence for the RTA tests plus runtime observation; out of scope for this static child."},
    {"id": "U8", "unknown": "Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.",
     "evidence": "Parent T026 scope: 449 children; this verdict covers 020013f9 only.",
     "what_would_resolve_it": "Per-child verdicts/contracts for the remaining children plus the discovery round for events/closures (parent T026 scope, not this child)."}
  ],
  "evidence_provenance": [
    {"file": "batch-23/020013f9/census_020013f9.json", "sha256": census_sha, "bytes": 72259,
     "note": "Flow census downloaded from main in this run; SHA matches the spec (d45bfeb2…). Status bounded_flow_only, 333 reachable instructions, inspection window 0x222511c-0x22256b4, 1432 bytes. Spec 'bytes' 1432 is the inspection-window byte count, not the JSON file size (72259)."},
    {"file": "batch-23/020013f9/census_020013f9.bin", "sha256": bin_sha, "bytes": 1432,
     "note": "Raw window downloaded from main in this run; SHA matches inspection.sha256. Independently disassembled with capstone 5.0.7: 358 linear instructions, 0 gaps; census call list agrees exactly with the sweep (68 BL sites)."},
    {"file": "batch-23/020013f9/RTAStoreTester.cs", "sha256": cs_sha, "bytes": 10211,
     "note": "Owner .cs downloaded from main in this run (same file as for sibling 020013f8; SHA identical). Class <<TryClaimItem_Internal>g__TryClickClaimButton|13_2>d lines 20-32; start function lines 258-260; no StartCoroutine in the file."},
    {"file": "batch-20-24/tasks_main.json", "sha256": "c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd",
     "note": "Queue copy, rev 2210, main HEAD 5b583264. Child record: state pending, dependencies T022/T023/T024/T025, 0 attempts, lease null, review null, scope.reason 'Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.' Read-only in this run."},
    {"file": "batch-20-24/specs_batch-23.json",
     "note": "Child spec: id, title, acceptance, allowed_paths, evidence pointers (flow census SHA d45bfeb2…, owner .cs path), external_inputs_missing, batch 23. Spec values re-derived and re-checked against main in this run; one divergence found (see divergences)."}
  ],
  "external_inputs_absent": [
    {"path": "out/recon/il2cpp/libil2cpp.so", "sha256": "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728",
     "status": "404 on main at this path (confirmed in this run, child 1 of this batch) — BUT the file IS present at il2cpp_in/libil2cpp.so (HTTP 200 confirmed in this run; commit d59ef7f3 per BASE_NOTE). See divergences; NOT downloaded in this run (74 MB) and NOT depended on."},
    {"path": "out/recon/il2cpp/global-metadata.dat", "sha256": "1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6",
     "status": "404 on main (confirmed in this run, child 1 of this batch); NOT present locally; NOT depended on"},
    {"path": "out/recon/il2cpp/metadata_methods.jsonl", "sha256": "7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb",
     "status": "404 on main (confirmed in this run, child 1 of this batch); NOT present locally; NOT depended on — its absence is what blocks U1"}
  ],
  "divergences": [
    {"field": "spec.external_inputs_missing[0]",
     "spec_says": "out/recon/il2cpp/libil2cpp.so: 404 on main (not versioned; user PC/Drive only)",
     "found": "The path out/recon/il2cpp/libil2cpp.so is indeed 404, but libil2cpp.so IS versioned on main at il2cpp_in/libil2cpp.so (HTTP 200 confirmed in this run; BASE_NOTE: commit d59ef7f3, 74,680,624 bytes, SHA b63661fa…). The spec entry is OUTDATED as written. The .so was not downloaded in this run; its SHA/size were not re-verified here."},
    {"field": "spec.evidence.flow_census.bytes",
     "spec_says": "bytes 1432",
     "found": "1432 is the inspection-window byte count (inspection.bytes), not the JSON file size (72259 bytes on disk). No contradiction once the field meaning is fixed; recorded to prevent a false mismatch."}
  ],
  "review_gate": {
    "required": "Independent review before done (child acceptance + parent acceptance).",
    "status": "NOT YET DONE in this run — this record is a worker verdict (partial) awaiting independent review; it does not close the child.",
    "mechanical_gate": "All cited addresses are real instructions confirmed by the capstone sweep (358 linear, 0 gaps) or census reachable addresses; all cited .cs lines are declarations (no [DebuggerHidden]/blank lines cited as declarations except where explicitly noted as the attribute line); strict edge count: fallthrough 326, taken 32, RET 1 (RET never counted as taken); census method/inspection metadata copied verbatim from the downloaded file by script; no hex hand-written in prose — every hex value in this file comes from the census JSON, the capstone output, or the .cs file."
  },
  "claim": {
    "claimed_locally": "2026-12-12",
    "github_modified": False,
    "queue_modified": False,
    "scope": "local-only verdict record; no GitHub write, no queue modification, no clone, no repo code executed",
    "worker": "batch-23-child-3-of-5"
  },
  "queue_modified": False,
  "semantic_completion": False,
  "scope": "PARTIAL EXCLUSION-REVIEW RECORD ONLY. This file reviews the recorded QA/automation exclusion for T026/STATE_MACHINE/020013f9 against a bounded MoveNext measurement (1432 bytes, 333 reachable instructions) and the owner .cs, documents the central checks that close and those that do not, and records the explicit unknowns with what would resolve them. It is NOT a lifecycle contract: no states, transitions, effects or behaviors of MoveNext are certified, because the window is bounded (complete_body_proven false, exception edges not recovered) and 62 of 68 call sites are unidentified."
}

with open(f"{D}/result.json", "w") as f:
    json.dump(result, f, indent=1, ensure_ascii=False)
print("wrote result.json")
print("named calls:", len(named), "unnamed:", len(unnamed), "distinct unnamed:", distinct_unnamed)
