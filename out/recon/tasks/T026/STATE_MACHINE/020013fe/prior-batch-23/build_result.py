#!/usr/bin/env python3
"""Build result.json for T026/STATE_MACHINE/020013fe from the verified census.
Census method/inspection/flow metadata copied verbatim from the downloaded
census file (SHA-verified), never re-typed. The state-dispatch byte table was
resolved read-only from il2cpp_in/libil2cpp.so via HTTP range fetches.
"""
import json, hashlib

CHILD = "020013fe"
D = f"/home/hatch/workspace/avtrwolrdcraft-t026/batch-20-24/batch-23/{CHILD}"
census = json.load(open(f"{D}/census_{CHILD}.json"))
census_sha = hashlib.sha256(open(f"{D}/census_{CHILD}.json", "rb").read()).hexdigest()
bin_sha = hashlib.sha256(open(f"{D}/census_{CHILD}.bin", "rb").read()).hexdigest()
cs_sha = hashlib.sha256(open(f"{D}/RTAStoreTester.cs", "rb").read()).hexdigest()
byte_table = open(f"{D}/bytetable.bin", "rb").read()[:5]
assert census_sha == "89b9d268e28a74b0d2d25f1a0d638d648efd0abb71b441f14ed9489f219cda93"
assert bin_sha == census["inspection"]["sha256"]
assert census["inspection"]["bytes"] == 3480
assert list(byte_table) == [0, 65, 48, 59, 42]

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
br_sites = [e["site"] for e in census["flow"]["instruction_edges"] if e["kind"] == "BR"]

result = {
  "schema_version": 2,
  "task": "T026/STATE_MACHINE/020013fe",
  "identity": {
    "kind": "async_metadata_interface",
    "machine": "<<TestStorePackItemAsync_Internal>g__ClickStoreButton|1>d",
    "owner": "PWC.QA.RTA.RTAStoreTester",
    "title": "Reconcile lifecycle PWC.QA.RTA.RTAStoreTester::<<TestStorePackItemAsync_Internal>g__ClickStoreButton|1>d",
    "type_definition_index": 5115,
    "type_token": "0x020013fe"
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
    "reason": "Check (a) affirmatively fails: the named callees reach live game systems — PWC.UGC.UGCManager.ToggleEditMode (0x2226134) toggles the game's UGC edit mode, and UnityEngine.SceneManagement.SceneManager.GetActiveScene / Scene.get_name (0x2226154, 0x2226164) read the active game scene — on top of the QA helpers (RTAInput.TryClickAsync, RTAGameUtils.WaitUntilScenesLoadedAsync / TryClickBackButtonAsync, RTATasksUtils.SafeDelayAsync / WaitUntilAsync). The machine's closure also holds game types (Item, StoreClaimItemCloudResponse). In addition, 143 of 162 call sites (29 distinct targets, including managed-range addresses) have no metadata target and cannot be identified without metadata_methods.jsonl. The state-dispatch jump table WAS resolved in this run (see jump_table), but that does not close the dependency proof. The recorded exclusion matches the owner class nominally (PWC.QA.RTA), but hidden_dependency_proof is NOT PROVEN; the child stays pending, documented."
  },
  "scope_exclusion_reviewed": {
    "exclusion_as_recorded": "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies. (Queue scope.reason; census scope_disposition excluded_reimplementation_scope_only agrees.)",
    "hidden_dependency_proof": "NOT PROVEN",
    "evidence": "Named callees include PWC.UGC.UGCManager.ToggleEditMode and UnityEngine.SceneManagement.SceneManager.GetActiveScene / Scene.get_name (game systems, Assembly-CSharp.dll / UnityEngine.CoreModule.dll) — the machine toggles the game's UGC edit mode and reads the active scene name to decide what to click. Its closure <>c__DisplayClass12_0 holds Item and StoreClaimItemCloudResponse (game types). 143 of 162 call sites are unidentified. The exclusion is reviewed and consistent with the owner class, but NOT proven to hide no required dependency — on the contrary, the measured bytes show direct dependence on live game systems."
  },
  "flow_census": {
    "file": "out/recon/t026-flow-census/020013fe.json",
    "sha256": census_sha,
    "file_bytes_on_disk": 170517,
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
    "tool": "capstone 5.0.7 (independent linear sweep of census_020013fe.bin, base 0x2225aec)",
    "bin_file": "out/recon/t026-flow-census/020013fe.bin",
    "bin_sha256": bin_sha,
    "bin_bytes": 3480,
    "linear_instruction_count": 870,
    "reachable_instruction_count": 777,
    "linear_minus_reachable": "93 words are jump-table data / dispatch-table entries, not instructions: 5 words at 0x2225cd4-0x2225ce4 (state-0 resume block, reachable only via the resolved br — the census could not resolve it), 22 words interleaved in 0x2225d7c-0x2225de8 (resume blocks for states 1-4, likewise reachable only via the resolved br), 66 words at 0x22266bc-0x22267c0 (exception-dispatch table entries, all targeting the handler at 0x22267c4)",
    "gaps_in_linear_sweep": [],
    "last_instruction": {"address": "0x2226880", "mnemonic": "bl", "op": "#0x1914dc0"},
    "edges_strict": {"fallthrough": 764, "taken": 85, "BR": 1, "RET": 1, "total": 851,
                     "note": "BR and RET are named separately and never counted as taken; BR site is 0x2225cd0 (census target null); RET site is 0x22264d0"},
    "taken_edge_sites": taken_sites,
    "ret_sites": ret_sites,
    "br_sites": br_sites,
    "indirect_branches_br_blr_in_window": ["0x2225cd0 br x10"],
    "flow_shape": "Entry prologue (0x2225aec) with static-init byte guards; state field read at [x19] (offset 0x0), cmp w8, #4 with b.hi to 0x2226008 for states above 4, then the resolved byte-table dispatch (see jump_table). Named game-system sequence: PWC.UGC.UGCManager.ToggleEditMode (BL 0x2226134), SceneManager.GetActiveScene (BL 0x2226154) + Scene.get_name (BL 0x2226164) with a String.op_Equality scene-name comparison (BL 0x2226190), RTAInput.TryClickAsync (BL 0x222653c), RTAGameUtils.WaitUntilScenesLoadedAsync (BL 0x2225edc) and TryClickBackButtonAsync (BL 0x22265d4), RTATasksUtils.SafeDelayAsync (BL 0x2225d0c) and WaitUntilAsync (BL 0x2226424), Task await machinery (GetAwaiter/get_IsCompleted/GetResult). Awaiters stored at [x19, #0x30] / #0x38 / #0x40 (match the .cs field offsets 0x30/0x38/0x40). Completion/RET at 0x22264d0; exception handler from 0x22267c4 after the exception-dispatch table. No semantic state values, yields or transitions beyond the dispatch mapping are claimed: the census assumption states state dispatch/yield/field semantics were not recovered (the dispatch mapping itself is recovered here from .rodata, see jump_table).",
    "jump_table": {
      "state_dispatch": {"status": "RESOLVED in this run",
        "dispatch_code": "0x2225ca4 ldr w8, [x19]; 0x2225cb4 cmp w8, #4; 0x2225cb8 b.hi #0x2226008; 0x2225cbc adrp x9, #0xb56000; 0x2225cc0 add x9, x9, #0x68d; 0x2225cc4 adr x10, #0x2225cd4; 0x2225cc8 ldrb w11, [x9, x8]; 0x2225ccc add x10, x10, x11, lsl #2; 0x2225cd0 br x10",
        "byte_table_vaddr": "0xB5668D",
        "byte_table_file": "il2cpp_in/libil2cpp.so",
        "byte_table_file_offset": 11888269,
        "byte_table_segment": "first PT_LOAD (R, vaddr 0x0, delta 0) — .rodata; NOT the RX code segment (delta 0x4000)",
        "byte_table_bytes_states_0_to_4": [0, 65, 48, 59, 42],
        "byte_table_sha256_16_bytes": "e612a5dfe0573c1d56f53934969b23d85bb379e07af965c7360f9e837c425de8",
        "state_to_entry": {"0": "0x2225cd4 (resume, awaiter [x19, #0x30] = <>u__1 TaskAwaiter<Boolean>)",
                            "1": "0x2225dd8 (resume, awaiter [x19, #0x38] = <>u__2 TaskAwaiter)",
                            "2": "0x2225d94 (resume, awaiter [x19, #0x40] = <>u__3 TaskAwaiter<String>)",
                            "3": "0x2225dc0 (resume, awaiter [x19, #0x40] = <>u__3 TaskAwaiter<String>)",
                            "4": "0x2225d7c (resume, awaiter [x19, #0x30] = <>u__1 TaskAwaiter<Boolean>)"},
        "cross_validation": "Each resolved entry is a resume block that loads the awaiter at the offset the owner .cs assigns to that awaiter field (0x30/0x38/0x40); the byte values [0, 65, 48, 59, 42] are exactly the offsets of the five resume blocks from the table base 0x2225cd4. The .so build was verified to match the census code: 16 bytes at vaddr 0x2225aec (file offset 35789548) are byte-identical to the census .bin start (codecheck.bin).",
        "method_note": "The adrp operand printed by capstone (#0xb56000) is the absolute page target, not a relative offset; the table vaddr is 0xB5668D (file offset 11888269, delta 0). Two earlier wrong offsets (0x2d7b68d and 11894669) were computed by misreading the operand and by a decimal slip, and were discarded after the fetched bytes did not form a table; only the verified fetch is recorded here.",
        "census_treatment": "The census could not resolve the br (BR edge target null) and therefore excluded the five resume blocks from reachable addresses; with the table resolved, states 0-4 map to the five blocks above. The census reachable count (777) is therefore a lower bound; the resolved reachable set is 777 + 27 words in the five resume blocks (5 + 22 words listed in linear_minus_reachable that belong to the blocks)."},
      "exception_dispatch_table": {"address_range": "0x22266bc-0x22267c0", "entries": 66,
        "entries_decode_as": "b #0x22267c4 (all 66 entries target the handler at 0x22267c4)",
        "dispatch_mechanism": "NOT recovered: entered by fallthrough after the BL sequence at 0x2226688-0x22266b4 (BL 0x1b88980 / 0x1b88988) and the b at 0x22266b8; how an entry is selected is unknown",
        "census_treatment": "0x22266bc-0x22267c0 excluded from reachable addresses"}
    },
    "methods": {"move": {"vaddr": "0x2225aec", "file_offset": "0x2221aec",
                          "file_offset_source": "derived_from_measured_delta_0x4000",
                          "window_bytes": 3480, "exclusive_stop": "0x2226884",
                          "capped": False, "complete_body_proven": False}},
    "calls_named": named,
    "calls_unnamed_count": len(unnamed),
    "calls_unnamed_sites": len(unnamed),
    "calls_unnamed_distinct_targets": distinct_unnamed,
    "calls_all": calls,
    "calls_summary": "162 BL sites: 19 with metadata targets (UnityEngine.Object.op_Inequality x1, PWC.UGC.UGCManager.ToggleEditMode x1, SceneManager.GetActiveScene x1, Scene.get_name x1, System.String.op_Equality x1, UnityEngine.Object.op_Equality x2, System.String.Concat x3, RTAInput.TryClickAsync x1, RTATasksUtils.SafeDelayAsync x1, Task.GetAwaiter x1, TaskAwaiter.get_IsCompleted x1, TaskAwaiter.GetResult x1, RTAGameUtils.WaitUntilScenesLoadedAsync x1, System.String.IsNullOrEmpty x1, RTATasksUtils.WaitUntilAsync x1, RTAGameUtils.TryClickBackButtonAsync x1), 143 without metadata targets (29 distinct addresses). All 162 BL sites and targets were confirmed by the independent capstone sweep; the census call list agrees exactly with the sweep."
  },
  "file_offset_derivation": {
    "delta": "0x4000",
    "delta_source": "re-derived from this child's own census metadata_targets: 19 of 19 give vaddr - file_offset == 0x4000; confirmed independently by the ELF program headers of il2cpp_in/libil2cpp.so (RX LOAD: offset 0x1910d6c, vaddr 0x1914d6c, delta 0x4000) and by the byte-identical code check at vaddr 0x2225aec",
    "methods_move_file_offset": "0x2221aec",
    "calls_file_offsets": "verbatim from census where a metadata target exists; derived as vaddr - 0x4000 (marked derived_from_measured_delta_0x4000) for the 143 unnamed call sites",
    "segment_note": "The .rodata byte table used for the jump table lives in the first PT_LOAD (R, delta 0), NOT under the 0x4000 code delta — file offsets for .rodata use delta 0. This distinction is what the resolution required."
  },
  "owner_cs": {
    "file": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAStoreTester.cs",
    "sha256": cs_sha,
    "bytes": 10211,
    "lines": 281,
    "namespace": "PWC.QA.RTA (line 1)",
    "class_declaration": "public static class RTAStoreTester (line 3)",
    "machine_declaration": "private struct <<TestStorePackItemAsync_Internal>g__ClickStoreButton|1>d : IAsyncStateMachine (lines 81-96)",
    "fields": [
      {"name": "<>1__state", "type": "int", "line": 83, "offset": "0x0"},
      {"name": "<>t__builder", "type": "AsyncTaskMethodBuilder<String>", "line": 84, "offset": "0x8"},
      {"name": "<>4__this", "type": "<>c__DisplayClass12_0", "line": 85, "offset": "0x20"},
      {"name": "<sceneName>5__2", "type": "string", "line": 86, "offset": "0x28"},
      {"name": "<>u__1", "type": "TaskAwaiter<Boolean>", "line": 87, "offset": "0x30"},
      {"name": "<>u__2", "type": "TaskAwaiter", "line": 88, "offset": "0x38"},
      {"name": "<>u__3", "type": "TaskAwaiter<String>", "line": 89, "offset": "0x40"}
    ],
    "methods_shown_empty": [
      {"name": "MoveNext()", "line": 91},
      {"name": "SetStateMachine(IAsyncStateMachine) [DebuggerHidden]", "line": 94}
    ],
    "start_function": {"name": "<TestStorePackItemAsync_Internal>g__ClickStoreButton|1()",
                        "signature": "internal Task<String>",
                        "attribute": "[AsyncStateMachine(typeof(<<TestStorePackItemAsync_Internal>g__ClickStoreButton|1>d))]", "lines": "105-106",
                        "body": "empty in Cpp2IL output",
                        "note": "The start function alone does NOT certify the coroutine/task driver: its body is empty, no factory/ctor bytes exist locally. This machine is a compiler-generated local function of TestStorePackItemAsync_Internal (parent machine <TestStorePackItemAsync_Internal>d__12, child 02001403, also excluded); it is driven from inside that QA parent, not directly by game code — but its bytes toggle game systems (see scope_exclusion_reviewed)."},
    "closure_class": {"name": "<>c__DisplayClass12_0", "lines": "98-99 (fields); 101-108 (members)",
                       "fields": [{"name": "response", "type": "StoreClaimItemCloudResponse", "line": 98, "offset": "0x10"},
                                  {"name": "item", "type": "Item", "line": 99, "offset": "0x18"}],
                       "note": "The closure held in <>4__this (offset 0x20) carries game types; the disassembly reads <>4__this from [x19, #0x20] (ldr x23 at 0x2225cac)."},
    "neighbouring_members_cited": [
      {"name": "<TestStorePackItemAsync_Internal>d__12 struct (parent machine)", "lines": "180-213",
       "note": "Parent fields include Item item (line 184), DeliverySystemDrone (line 201), LevelDropArea (line 202), LevelItem / List<LevelItem> (lines 203-204), LevelPDBulkDataShopPack (line 206) — game types throughout the parent machine."},
      {"name": "TestStorePackItemAsync_Internal(int itemIndex, Item item, string parentDirectory)", "attribute": "[AsyncStateMachine(typeof(<TestStorePackItemAsync_Internal>d__12))]", "lines": "274-275"}
    ],
    "shared_game_types_in_fields": ["Item and StoreClaimItemCloudResponse (closure <>c__DisplayClass12_0, lines 98-99, reached via <>4__this at offset 0x20)",
                                     "string <sceneName>5__2 (line 86) — the scene name read via SceneManager.GetActiveScene/Scene.get_name and compared with String.op_Equality"],
    "start_coroutine_mentions_in_file": 0,
    "cpp2il_caveats": ["Every method body in this file is empty ('{ }'). Cpp2IL gives interface shape only; it proves no behavior, no callers and no state values.",
                       "Field offsets shown are the Cpp2IL-displayed values; they agree with the disassembly (state at [x19] offset 0x0, awaiters stored at [x19, #0x30/#0x38/#0x40], <>4__this read at [x19, #0x20]), but no independent field-table verification exists (global-metadata.dat absent)."]
  },
  "caller_search": {
    "checked_files": ["RTAStoreTester.cs (owner)"],
    "start_coroutine_mentions_in_checked_files": 0,
    "drivers_visible": "This machine is a local function of TestStorePackItemAsync_Internal; the only visible driver is its QA parent machine <TestStorePackItemAsync_Internal>d__12 (child 02001403, excluded). No game-code caller is visible in the owner file (Cpp2IL bodies are empty).",
    "note": "This is an async-Task state machine (AsyncTaskMethodBuilder<String>), not a Unity IEnumerator coroutine, so no StartCoroutine is expected; its driver is whoever awaits the returned Task<String> — the QA parent chain. The machine's dependence on game code is on the callee side (UGC edit mode, scene reads) and in its closure fields, not on the caller side."
  },
  "acceptance_gate_assessment": {
    "assessment": "NOT MET — and not claimable from the evidence in this run. The parent acceptance requires entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. This record measures a bounded MoveNext window (3480 bytes, 777 reachable instructions in the census graph — 804 with the resolved resume blocks — complete_body_proven false, exception edges not recovered, exception-table dispatch not recovered) and reviews the recorded exclusion; it does NOT build a semantic lifecycle contract and does NOT certify the machine. The exclusion review itself is incomplete: hidden_dependency_proof is NOT PROVEN (see unknowns U1, U2, U3) — and check (a) affirmatively shows game-system reach. The one check that DID close in this run is the state-dispatch mapping (U5, resolved via .rodata).",
    "documented_acceptance": "exclusion review (partial) + bounded MoveNext measurement with resolved state dispatch only",
    "parent_acceptance": "For required lifecycle certification: entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. For an excluded candidate, review only the existing scope exclusion and prove no required dependency is hidden; do not fabricate a semantic lifecycle contract.",
    "start_function_note": "The start function alone does NOT certify the coroutine/task driver. <TestStorePackItemAsync_Internal>g__ClickStoreButton|1() (lines 105-106) carries [AsyncStateMachine] but its body is empty in Cpp2IL, no factory/ctor bytes exist locally, so no entry claim is made at all."
  },
  "unknowns": [
    {"id": "U1", "unknown": "Identity of the 143 unnamed call sites (29 distinct targets), in particular the managed-range targets 0x23ede24, 0x23fd3f4, 0x23ff53c, 0x250e30c, 0x25bb11c, 0x2b2b114, 0x2fc0e34, 0x2fc0e64, 0x2fc1134, 0x2fc1164, 0x2fda800, 0x2fdf860, 0x307bb90, 0x307bdc0 — whether any of them is game code beyond the UGC/Scene calls already identified.",
     "evidence": "Census calls list (verified against the independent capstone sweep: all 162 BL sites confirmed): 143 sites have metadata_targets []. The named UGC/Scene calls prove that at least some callees in this window are game systems; the unnamed managed-range targets cannot be excluded from being game code either.",
     "what_would_resolve_it": "metadata_methods.jsonl (SHA 7d6a73ce…) mapping these vaddrs to methods, or read-only disassembly of the targets in il2cpp_in/libil2cpp.so at file_offset vaddr-0x4000."},
    {"id": "U2", "unknown": "Full driver chain: which code awaits this local function's Task<String>, and whether the parent TestStorePackItemAsync_Internal itself is ever driven by game code rather than the QA test runner.",
     "evidence": "The machine is a local function of TestStorePackItemAsync_Internal (parent child 02001403, excluded, pending). Cpp2IL bodies are empty, so no wider call chain is visible in .cs text. No StartCoroutine mention exists in the owner file (grep: 0).",
     "what_would_resolve_it": "A native cross-reference search for callers of TestStorePackItemAsync_Internal / StartTestAsync, or source-level call-site evidence; then confirmation the chain is QA-only."},
    {"id": "U3", "unknown": "Whether the game-system dependence (UGCManager.ToggleEditMode, SceneManager reads, closure Item/StoreClaimItemCloudResponse) makes this machine a required dependency of the reimplementation — i.e. whether reimplementing the store-pack test flow would need this QA click step — or whether the dependence is one-way driving that the reimplementation can drop.",
     "evidence": "Named calls at 0x2226134 (PWC.UGC.UGCManager.ToggleEditMode), 0x2226154/0x2226164 (SceneManager.GetActiveScene / Scene.get_name), 0x2226190 (String.op_Equality on the scene name); closure fields Item and StoreClaimItemCloudResponse (lines 98-99); RTAInput.TryClickAsync at 0x222653c and RTAGameUtils.TryClickBackButtonAsync at 0x22265d4 drive input into the game.",
     "what_would_resolve_it": "The T024/T025 reconciliation and the parent scope decision on QA machines that toggle and read live game systems; a semantic contract of what the store-button click means in the game would be needed to judge substitutability."},
    {"id": "U4", "unknown": "Dependencies T022, T023, T024, T025 — all four are state pending in the queue (rev 2210); none was examined in this run. The final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.",
     "evidence": "Queue record (tasks_main.json rev 2210, SHA c1c36dfa…): this child lists T022, T023, T024, T025 as dependencies; attempts [], review null. Parent acceptance lists T024 and T025 as blockers.",
     "what_would_resolve_it": "Reconciliation/acceptance of T022-T025 under the parent T026 plan, then a re-check of this record against what they establish (especially the method mapping U1 and any scheduler semantics)."},
    {"id": "U5", "unknown": "Exception-path semantics: how the 66-entry exception-dispatch table at 0x22266bc-0x22267c0 is indexed, what the handler at 0x22267c4 does per entry, and the full exception edges (exception_edges_recovered false, complete_body_proven false). NOTE: the STATE dispatch is RESOLVED (see jump_table.state_dispatch) — only the exception dispatch remains unknown.",
     "evidence": "Census: unknown_control [], exception_edges_recovered false, complete_body_proven false. Capstone sweep: the 66 table entries all decode as b #0x22267c4; the table is entered by fallthrough after the BL sequence at 0x2226688-0x22266b4; no selector for the entries is visible in the window.",
     "what_would_resolve_it": "Read-only disassembly of the exception dispatcher (the BL 0x1b88980/0x1b88988 sequence) and of the handler region beyond the window in il2cpp_in/libil2cpp.so, plus the exception-handling metadata."},
    {"id": "U6", "unknown": "Entry/factory/ctor — how the state machine struct is created and what initial state it starts in; the async builder setup before MoveNext runs; what <>4__this closure is passed in.",
     "evidence": "Start function body empty in Cpp2IL (lines 105-106); no factory/ctor/wrapper bytes exist locally; the MoveNext prologue reads the state field at [x19] offset 0x0 and dispatches on it (states 0-4 resolved, above 4 -> 0x2226008), but the initial-state value and the passed closure are not measured.",
     "what_would_resolve_it": "The start-function wrapper bytes (factory/builder setup) and the ctor window, once recoverable."},
    {"id": "U7", "unknown": "QA boundary/timing — whether this machine ever runs in the shipped game, on what trigger, and what happens on stop/host destruction; whether the RTA store tests are reachable in the shipped build or only in a QA build.",
     "evidence": "Owner class is a public static class in namespace PWC.QA.RTA (QA/RTA tooling); the machine is an async Task state machine, not a Unity coroutine; no runtime observation exists in this run.",
     "what_would_resolve_it": "Build/panel reachability evidence for the RTA tests plus runtime observation; out of scope for this static child."},
    {"id": "U8", "unknown": "Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.",
     "evidence": "Parent T026 scope: 449 children; this verdict covers 020013fe only.",
     "what_would_resolve_it": "Per-child verdicts/contracts for the remaining children plus the discovery round for events/closures (parent T026 scope, not this child)."}
  ],
  "evidence_provenance": [
    {"file": "batch-23/020013fe/census_020013fe.json", "sha256": census_sha, "bytes": 170517,
     "note": "Flow census downloaded from main in this run; SHA matches the spec (89b9d268…). Status bounded_flow_only, 777 reachable instructions, inspection window 0x2225aec-0x2226884, 3480 bytes. Spec 'bytes' 3480 is the inspection-window byte count, not the JSON file size (170517)."},
    {"file": "batch-23/020013fe/census_020013fe.bin", "sha256": bin_sha, "bytes": 3480,
     "note": "Raw window downloaded from main in this run; SHA matches inspection.sha256. Independently disassembled with capstone 5.0.7: 870 linear instructions, 0 gaps; census call list agrees exactly with the sweep (162 BL sites); one BR at 0x2225cd0 confirmed."},
    {"file": "batch-23/020013fe/RTAStoreTester.cs", "sha256": cs_sha, "bytes": 10211,
     "note": "Owner .cs downloaded from main in this run (same file as for siblings 020013f8/020013f9; SHA identical). Class <<TestStorePackItemAsync_Internal>g__ClickStoreButton|1>d lines 81-96; start function lines 105-106; closure <>c__DisplayClass12_0 fields lines 98-99; no StartCoroutine in the file."},
    {"file": "batch-23/020013fe/bytetable.bin", "sha256": "e612a5dfe0573c1d56f53934969b23d85bb379e07af965c7360f9e837c425de8",
     "note": "16 bytes fetched by HTTP range (file offset 11888269-11888284) from il2cpp_in/libil2cpp.so on main, read-only. First 5 bytes [0, 65, 48, 59, 42] are the state-dispatch table for states 0-4 (vaddr 0xB5668D)."},
    {"file": "batch-23/020013fe/so_head.bin", "sha256": "1a4d897c8f5407518af92dfebda32dfde64bc0449e330e2a20abb0d896463061",
     "note": "First 4096 bytes of il2cpp_in/libil2cpp.so (HTTP range fetch, read-only). ELF magic confirmed; program headers give RX LOAD delta 0x4000 (offset 0x1910d6c, vaddr 0x1914d6c) and R LOAD delta 0 (offset 0x0, vaddr 0x0) — the segment mapping the jump-table resolution required."},
    {"file": "batch-23/020013fe/codecheck.bin", "sha256": "80799d2d79753023b5ef138bdb9e6de1cd55707a759ede8ba79edaba4706e057",
     "note": "16 bytes fetched by HTTP range (file offset 35789548) from il2cpp_in/libil2cpp.so, read-only: byte-identical to the census .bin start, proving the repo .so is the same build the census window came from."},
    {"file": "batch-20-24/tasks_main.json", "sha256": "c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd",
     "note": "Queue copy, rev 2210, main HEAD 5b583264. Child record: state pending, dependencies T022/T023/T024/T025, 0 attempts, lease null, review null, scope.reason 'Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.' Read-only in this run."},
    {"file": "batch-20-24/specs_batch-23.json",
     "note": "Child spec: id, title, acceptance, allowed_paths, evidence pointers (flow census SHA 89b9d268…, owner .cs path), external_inputs_missing, batch 23. Spec values re-derived and re-checked against main in this run; one divergence found (see divergences)."}
  ],
  "external_inputs_absent": [
    {"path": "out/recon/il2cpp/libil2cpp.so", "sha256": "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728",
     "status": "404 on main at this path (confirmed in this run, child 1 of this batch) — BUT the file IS present at il2cpp_in/libil2cpp.so (HTTP 200 confirmed in this run; commit d59ef7f3 per BASE_NOTE). Read-only range fetches from il2cpp_in/libil2cpp.so were used in this run ONLY to resolve the jump table (byte table + ELF headers + code-identity check); the whole file was NOT downloaded. See divergences."},
    {"path": "out/recon/il2cpp/global-metadata.dat", "sha256": "1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6",
     "status": "404 on main (confirmed in this run, child 1 of this batch); NOT present locally; NOT depended on"},
    {"path": "out/recon/il2cpp/metadata_methods.jsonl", "sha256": "7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb",
     "status": "404 on main (confirmed in this run, child 1 of this batch); NOT present locally; NOT depended on — its absence is what blocks U1"}
  ],
  "divergences": [
    {"field": "spec.external_inputs_missing[0]",
     "spec_says": "out/recon/il2cpp/libil2cpp.so: 404 on main (not versioned; user PC/Drive only)",
     "found": "The path out/recon/il2cpp/libil2cpp.so is indeed 404, but libil2cpp.so IS versioned on main at il2cpp_in/libil2cpp.so (HTTP 200 confirmed in this run; BASE_NOTE: commit d59ef7f3, 74,680,624 bytes, SHA b63661fa…). The spec entry is OUTDATED as written. The .so was used read-only via range fetches in this run (jump-table resolution only); its full SHA/size were not re-verified here."},
    {"field": "spec.evidence.flow_census.bytes",
     "spec_says": "bytes 3480",
     "found": "3480 is the inspection-window byte count (inspection.bytes), not the JSON file size (170517 bytes on disk). No contradiction once the field meaning is fixed; recorded to prevent a false mismatch."},
    {"field": "census reachable count vs resolved dispatch",
     "census_says": "777 reachable instructions; BR edge at 0x2225cd0 with target null",
     "found": "With the .rodata byte table resolved, the five resume blocks (27 words in the 0x2225cd4-0x2225de8 ranges) are reachable via the br — the census count of 777 is a lower bound that misses them because the census extractor could not resolve the indirect branch. The resolved reachable set is 804 instructions. The exception-dispatch table (66 words at 0x22266bc-0x22267c0) remains data, correctly excluded."}
  ],
  "review_gate": {
    "required": "Independent review before done (child acceptance + parent acceptance).",
    "status": "NOT YET DONE in this run — this record is a worker verdict (partial) awaiting independent review; it does not close the child.",
    "mechanical_gate": "All cited addresses are real instructions confirmed by the capstone sweep (870 linear, 0 gaps) or census reachable addresses; all cited .cs lines are declarations (no [DebuggerHidden]/blank lines cited as declarations except where explicitly noted as the attribute line); strict edge count: fallthrough 764, taken 85, BR 1, RET 1 (BR and RET never counted as taken); census method/inspection metadata copied verbatim from the downloaded file by script; the byte-table bytes were fetched by range and are recorded with their SHA; no hex hand-written in prose — every hex value in this file comes from the census JSON, the capstone output, the .so range fetches, or the .cs file."
  },
  "claim": {
    "claimed_locally": "2026-12-12",
    "github_modified": False,
    "queue_modified": False,
    "scope": "local-only verdict record; no GitHub write, no queue modification, no clone, no repo code executed; read-only HTTP range fetches from il2cpp_in/libil2cpp.so (jump-table resolution only)",
    "worker": "batch-23-child-4-of-5"
  },
  "queue_modified": False,
  "semantic_completion": False,
  "scope": "PARTIAL EXCLUSION-REVIEW RECORD ONLY. This file reviews the recorded QA/automation exclusion for T026/STATE_MACHINE/020013fe against a bounded MoveNext measurement (3480 bytes, 777 reachable instructions in the census graph — 804 with the resolved resume blocks) and the owner .cs, documents the central checks that close and those that do not (the state dispatch is resolved; the dependency proof is not), and records the explicit unknowns with what would resolve them. It is NOT a lifecycle contract: no states, transitions, effects or behaviors of MoveNext are certified, because the window is bounded (complete_body_proven false, exception edges not recovered) and 143 of 162 call sites are unidentified."
}

with open(f"{D}/result.json", "w") as f:
    json.dump(result, f, indent=1, ensure_ascii=False)
print("wrote result.json")
print("named calls:", len(named), "unnamed:", len(unnamed), "distinct unnamed:", distinct_unnamed)
