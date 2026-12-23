#!/usr/bin/env python3
"""Build result.json for T026/STATE_MACHINE/02001401 from the verified census.
Census method/inspection/flow metadata copied verbatim from the downloaded
census file (SHA-verified), never re-typed.
"""
import json, hashlib

CHILD = "02001401"
D = f"/home/hatch/workspace/avtrwolrdcraft-t026/batch-20-24/batch-23/{CHILD}"
census = json.load(open(f"{D}/census_{CHILD}.json"))
census_sha = hashlib.sha256(open(f"{D}/census_{CHILD}.json", "rb").read()).hexdigest()
bin_sha = hashlib.sha256(open(f"{D}/census_{CHILD}.bin", "rb").read()).hexdigest()
cs_sha = hashlib.sha256(open(f"{D}/RTAStoreTester.cs", "rb").read()).hexdigest()
assert census_sha == "27065dccdb44dadbf5342e18ae3c5ef5917a6a671942c34e6a1509bb65636192"
assert bin_sha == census["inspection"]["sha256"]
assert census["inspection"]["bytes"] == 3036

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
  "task": "T026/STATE_MACHINE/02001401",
  "identity": {
    "kind": "async_metadata_interface",
    "machine": "<CacheStoreDataItems>d__10",
    "owner": "PWC.QA.RTA.RTAStoreTester",
    "title": "Reconcile lifecycle PWC.QA.RTA.RTAStoreTester::<CacheStoreDataItems>d__10",
    "type_definition_index": 5119,
    "type_token": "0x02001401"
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
    "reason": "Check (a) affirmatively fails: the named callees reach the game's live store system — Game.Store.StoreManager.GetStoreData (0x2226cf8) reads the store catalog and Item.IsRequireRealMoneyPurchase (0x2226ff0) classifies items — so this machine caches live game store data, not only QA harness state. The closure also holds a game StoreData object. In addition, 124 of 131 call sites (33 distinct targets, including managed-range addresses 0x24cf89c, 0x25c1828, 0x29bb8d0/0x29bb8d4, 0x29c0b1c/0x29c0b20, 0x2b2b114, 0x2b531ec, 0x2b543f0, 0x2b5aab0, 0x2c5438c, 0x2c54c0c, 0x2ca41f8, 0x2cf044c, 0x2cf12b4, 0x2fc0e34, 0x2fc0e64, 0x2fda800, 0x30d7e38) have no metadata target and cannot be identified without metadata_methods.jsonl. The recorded exclusion matches the owner class nominally (PWC.QA.RTA), but hidden_dependency_proof is NOT PROVEN; the child stays pending, documented."
  },
  "scope_exclusion_reviewed": {
    "exclusion_as_recorded": "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies. (Queue scope.reason; census scope_disposition excluded_reimplementation_scope_only agrees.)",
    "hidden_dependency_proof": "NOT PROVEN",
    "evidence": "Named callees include Game.Store.StoreManager.GetStoreData and Item.IsRequireRealMoneyPurchase (game store system, Assembly-CSharp.dll, outside any QA namespace) — the machine's whole function is to cache the game's live store data for the QA tests. Its closure <>c__DisplayClass10_0 holds a StoreData object (game type) and its field <_cachedIndexes>5__2 is a HashSet<Int32> of cached item indexes. 124 of 131 call sites are unidentified. The exclusion is reviewed and consistent with the owner class, but NOT proven to hide no required dependency — on the contrary, the measured bytes show a direct dependence on live game store state."
  },
  "flow_census": {
    "file": "out/recon/t026-flow-census/02001401.json",
    "sha256": census_sha,
    "file_bytes_on_disk": 142308,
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
    "tool": "capstone 5.0.7 (independent linear sweep of census_02001401.bin, base 0x2226994)",
    "bin_file": "out/recon/t026-flow-census/02001401.bin",
    "bin_sha256": bin_sha,
    "bin_bytes": 3036,
    "linear_instruction_count": 759,
    "reachable_instruction_count": 668,
    "linear_minus_reachable": "91 words in 6 regions are not in the census reachable set: 0x2227124-0x2227184 (25), 0x22271c8-0x22271e8 (9), 0x2227208-0x2227254 (20), 0x2227354-0x2227358 (2), 0x22273d0-0x2227450 (33), 0x222755c-0x2227560 (2). Unlike children 1-4, these regions do NOT decode as a uniform branch table (decoded as b-instructions they give scattered/nonsense targets, including negative addresses; the regions contain mov instructions and other code). They are most plausibly code blocks reached only via dispatch the census does not model, but no br/blr exists in the window and no dispatch was recovered — see unknowns U5.",
    "gaps_in_linear_sweep": [],
    "last_instruction": {"address": "0x222756c", "mnemonic": "bl", "op": "#0x1914dc0"},
    "edges_strict": {"fallthrough": 643, "taken": 94, "RET": 1, "total": 738,
                     "note": "RET is named separately and never counted as taken; RET site is 0x2227348"},
    "taken_edge_sites": taken_sites,
    "ret_sites": ret_sites,
    "indirect_branches_br_blr_in_window": [],
    "flow_shape": "Entry prologue (0x2226994, sub sp, #0xe0) with static-init byte guards; state field read at [x19] (w26) with cbz to 0x2226dbc for state 0; the non-zero-state path constructs the <>c__DisplayClass10_0 closure (System.Object..ctor BL 0x2226bb4, System.Action..ctor BL 0x2226ce4) and then calls Game.Store.StoreManager.GetStoreData (BL 0x2226cf8) followed by RTATasksUtils.WaitUntilAsync (BL 0x2226d40); a long loop over the returned store data calls Item.IsRequireRealMoneyPurchase (BL 0x2226ff0) and filters items into the cached set; completion via AsyncTaskMethodBuilder.SetResult (BL 0x2227328) and RET at 0x2227348; exception path via AsyncTaskMethodBuilder.SetException (BL 0x222751c) with trailing BLs (0x222755c-0x222756c) and no RET after them. No semantic state values, yields or transitions are claimed: the census assumption states state dispatch/yield/field semantics were not recovered.",
    "jump_table": {"status": "NOT recovered in this run",
                   "note": "No br/blr indirect branch exists in the window. The 6 not-reachable regions (91 words) do not decode as a uniform branch table, so no table was resolved here (contrast child 020013fe, where the state dispatch was resolved via a .rodata byte table). Whether the regions are dispatch tables, switch blocks, or data is unknown; the .rodata-table method from child 020013fe was not applied here because no in-window dispatch instruction points at a table."},
    "methods": {"move": {"vaddr": "0x2226994", "file_offset": "0x2222994",
                          "file_offset_source": "derived_from_measured_delta_0x4000",
                          "window_bytes": 3036, "exclusive_stop": "0x2227570",
                          "capped": False, "complete_body_proven": False}},
    "calls_named": named,
    "calls_unnamed_count": len(unnamed),
    "calls_unnamed_sites": len(unnamed),
    "calls_unnamed_distinct_targets": distinct_unnamed,
    "calls_all": calls,
    "calls_summary": "131 BL sites: 7 with metadata targets (System.Object..ctor x1, System.Action..ctor x1, Game.Store.StoreManager.GetStoreData x1, RTATasksUtils.WaitUntilAsync x1, Item.IsRequireRealMoneyPurchase x1, AsyncTaskMethodBuilder.SetResult x1, AsyncTaskMethodBuilder.SetException x1), 124 without metadata targets (33 distinct addresses). All 131 BL sites and targets were confirmed by the independent capstone sweep; the census call list agrees exactly with the sweep."
  },
  "file_offset_derivation": {
    "delta": "0x4000",
    "delta_source": "re-derived from this child's own census metadata_targets: 7 of 7 give vaddr - file_offset == 0x4000 (System.Object..ctor, System.Action..ctor, Game.Store.StoreManager.GetStoreData, RTATasksUtils.WaitUntilAsync, Item.IsRequireRealMoneyPurchase, AsyncTaskMethodBuilder.SetResult, AsyncTaskMethodBuilder.SetException)",
    "methods_move_file_offset": "0x2222994",
    "calls_file_offsets": "verbatim from census where a metadata target exists; derived as vaddr - 0x4000 (marked derived_from_measured_delta_0x4000) for the 124 unnamed call sites"
  },
  "owner_cs": {
    "file": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAStoreTester.cs",
    "sha256": cs_sha,
    "bytes": 10211,
    "lines": 281,
    "namespace": "PWC.QA.RTA (line 1)",
    "class_declaration": "public static class RTAStoreTester (line 3)",
    "machine_declaration": "private struct <CacheStoreDataItems>d__10 : IAsyncStateMachine (lines 139-152)",
    "fields": [
      {"name": "<>1__state", "type": "int", "line": 141, "offset": "0x0"},
      {"name": "<>t__builder", "type": "AsyncTaskMethodBuilder", "line": 142, "offset": "0x8"},
      {"name": "<>8__1", "type": "<>c__DisplayClass10_0", "line": 143, "offset": "0x20"},
      {"name": "<_cachedIndexes>5__2", "type": "HashSet<Int32>", "line": 144, "offset": "0x28"},
      {"name": "<>u__1", "type": "TaskAwaiter<Boolean>", "line": 145, "offset": "0x30"}
    ],
    "methods_shown_empty": [
      {"name": "MoveNext()", "line": 147},
      {"name": "SetStateMachine(IAsyncStateMachine) [DebuggerHidden]", "line": 150}
    ],
    "start_function": {"name": "CacheStoreDataItems()",
                        "signature": "public static Task",
                        "attribute": "[AsyncStateMachine(typeof(<CacheStoreDataItems>d__10))]", "lines": "262-263",
                        "body": "empty in Cpp2IL output",
                        "note": "The start function alone does NOT certify the coroutine/task driver: its body is empty, no factory/ctor bytes exist locally. This machine is a public static entry point of the QA class (not a local function of another machine); whoever calls CacheStoreDataItems() drives it — no caller is visible in the owner file."},
    "closure_class": {"name": "<>c__DisplayClass10_0", "lines": "55-65",
                       "fields": [{"name": "storeData", "type": "StoreData", "line": 57, "offset": "0x10"}],
                       "members": ["<CacheStoreDataItems>b__0() (line 61)", "<CacheStoreDataItems>b__1() (line 63)"],
                       "note": "The closure held in <>8__1 (offset 0x20) holds the live StoreData object returned by Game.Store.StoreManager.GetStoreData; the disassembly constructs it (Object..ctor at 0x2226bb4) and stores it at [x19, #0x20]."},
    "neighbouring_members_cited": [
      {"name": "<StartTestAsync>d__11 struct (sibling machine)", "lines": "155-177",
       "note": "Sibling fields include List<ValueTuple`2<Int32, Item>> items (line 160) and Item <item>5__7 (line 168) — game types in the sibling that plausibly consumes the cached data."},
      {"name": "StartTestAsync(List<ValueTuple`2<Int32, Item>> items = null)", "attribute": "[AsyncStateMachine(typeof(<StartTestAsync>d__11))]", "lines": "271-272"}
    ],
    "shared_game_types_in_fields": ["StoreData (closure <>c__DisplayClass10_0, line 57, reached via <>8__1 at offset 0x20)",
                                     "HashSet<Int32> <_cachedIndexes>5__2 (line 144, offset 0x28) — the cached item indexes produced from the live store data"],
    "start_coroutine_mentions_in_file": 0,
    "cpp2il_caveats": ["Every method body in this file is empty ('{ }'). Cpp2IL gives interface shape only; it proves no behavior, no callers and no state values.",
                       "Field offsets shown are the Cpp2IL-displayed values; they agree with the disassembly (state at [x19] offset 0x0, closure stored at [x19, #0x20]), but no independent field-table verification exists (global-metadata.dat absent)."]
  },
  "caller_search": {
    "checked_files": ["RTAStoreTester.cs (owner)"],
    "start_coroutine_mentions_in_checked_files": 0,
    "drivers_visible": "CacheStoreDataItems() is a public static Task entry point; no caller is visible in the owner file (Cpp2IL bodies are empty). Its sibling StartTestAsync (lines 271-272) is the plausible QA-side caller by name and by the test flow (cache first, then test), but the call is NOT visible and NOT claimed.",
    "note": "This is an async-Task state machine (AsyncTaskMethodBuilder), not a Unity IEnumerator coroutine, so no StartCoroutine is expected; its driver is whoever awaits the returned Task. The machine's dependence on game code is on the callee side (live store data) and in its closure field, not on the caller side."
  },
  "acceptance_gate_assessment": {
    "assessment": "NOT MET — and not claimable from the evidence in this run. The parent acceptance requires entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. This record measures a bounded MoveNext window (3036 bytes, 668 reachable instructions, complete_body_proven false, exception edges not recovered, dispatch of the 6 not-reachable regions not recovered) and reviews the recorded exclusion; it does NOT build a semantic lifecycle contract and does NOT certify the machine. The exclusion review itself is incomplete: hidden_dependency_proof is NOT PROVEN (see unknowns U1, U2, U3, U5) — and check (a) affirmatively shows live game-store dependence.",
    "documented_acceptance": "exclusion review (partial) + bounded MoveNext measurement only",
    "parent_acceptance": "For required lifecycle certification: entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. For an excluded candidate, review only the existing scope exclusion and prove no required dependency is hidden; do not fabricate a semantic lifecycle contract.",
    "start_function_note": "The start function alone does NOT certify the coroutine/task driver. CacheStoreDataItems() (lines 262-263) carries [AsyncStateMachine] but its body is empty in Cpp2IL, no factory/ctor bytes exist locally, and no caller is visible, so no entry claim is made at all."
  },
  "unknowns": [
    {"id": "U1", "unknown": "Identity of the 124 unnamed call sites (33 distinct targets), in particular the managed-range targets 0x24cf89c, 0x25c1828, 0x29bb8d0, 0x29bb8d4, 0x29c0b1c, 0x29c0b20, 0x2b2b114, 0x2b531ec, 0x2b543f0, 0x2b5aab0, 0x2c5438c, 0x2c54c0c, 0x2ca41f8, 0x2cf044c, 0x2cf12b4, 0x2fc0e34, 0x2fc0e64, 0x2fda800, 0x30d7e38 — whether any of them is game code beyond the StoreManager/Item calls already identified (the 0x29bb8d0/0x29bb8d4 and 0x29c0b1c/0x29c0b20 pairs, 4 bytes apart, look like related accessors of one game type).",
     "evidence": "Census calls list (verified against the independent capstone sweep: all 131 BL sites confirmed): 124 sites have metadata_targets []. The named StoreManager/Item calls prove that at least some callees in this window are game store code; the unnamed managed-range targets cannot be excluded from being game code either.",
     "what_would_resolve_it": "metadata_methods.jsonl (SHA 7d6a73ce…) mapping these vaddrs to methods, or read-only disassembly of the targets in il2cpp_in/libil2cpp.so at file_offset vaddr-0x4000."},
    {"id": "U2", "unknown": "Who drives this machine: the caller of the public static CacheStoreDataItems, and what awaits its returned Task.",
     "evidence": "No caller of CacheStoreDataItems is visible in RTAStoreTester.cs (Cpp2IL bodies are empty). The sibling StartTestAsync (lines 271-272) is a plausible QA-side caller by name and flow, but the call is not visible. No StartCoroutine mention exists in the owner file (grep: 0).",
     "what_would_resolve_it": "A native cross-reference search for callers of the CacheStoreDataItems wrapper, or source-level call-site evidence; then confirmation the caller is QA-only."},
    {"id": "U3", "unknown": "Whether the live-store dependence (StoreManager.GetStoreData, Item.IsRequireRealMoneyPurchase, StoreData closure, cached indexes) makes this machine a required dependency of the reimplementation — i.e. whether reimplementing the store needs this caching step — or whether the cached data is only a QA fixture that the reimplementation can drop.",
     "evidence": "Named calls at 0x2226cf8 (Game.Store.StoreManager.GetStoreData) and 0x2226ff0 (Item.IsRequireRealMoneyPurchase); closure field storeData StoreData (line 57); field <_cachedIndexes>5__2 HashSet<Int32> (line 144). The machine's whole function is to snapshot live store data for the tests.",
     "what_would_resolve_it": "The T024/T025 reconciliation and the parent scope decision on QA machines that snapshot live game state; a semantic contract of what the cached store data is used for (StartTestAsync filtering) would be needed to judge substitutability."},
    {"id": "U4", "unknown": "Dependencies T022, T023, T024, T025 — all four are state pending in the queue (rev 2210); none was examined in this run. The final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.",
     "evidence": "Queue record (tasks_main.json rev 2210, SHA c1c36dfa…): this child lists T022, T023, T024, T025 as dependencies; attempts [], review null. Parent acceptance lists T024 and T025 as blockers.",
     "what_would_resolve_it": "Reconciliation/acceptance of T022-T025 under the parent T026 plan, then a re-check of this record against what they establish (especially the method mapping U1 and any scheduler semantics)."},
    {"id": "U5", "unknown": "Dispatch and content of the 6 not-reachable regions (91 words): whether they are switch/jump-table data, handler code blocks, or data; how they are entered; and the full exception edges (exception_edges_recovered false, complete_body_proven false).",
     "evidence": "Census: unknown_control [], exception_edges_recovered false, complete_body_proven false. Capstone sweep: no br/blr in the window; the regions do not decode as a uniform branch table (scattered/nonsense targets as b-instructions, including negative addresses; the regions contain mov instructions). Taken edges enter the regions at 0x2227188, 0x2227198, 0x2227388, 0x2227454 and 0x2227474, so at least some of the words are code — but which words, and via what dispatch, is not established.",
     "what_would_resolve_it": "The .rodata-table method used for child 020013fe (locate the dispatch instruction and its table in il2cpp_in/libil2cpp.so) once a dispatch instruction for these regions is identified, plus the exception-handling metadata."},
    {"id": "U6", "unknown": "Entry/factory/ctor — how the state machine struct is created and what initial state it starts in; the async builder setup before MoveNext runs.",
     "evidence": "Start function body empty in Cpp2IL (lines 262-263); no factory/ctor/wrapper bytes exist locally; the MoveNext prologue reads the state field at [x19] offset 0x0 and branches on it (state 0 -> 0x2226dbc), but the initial-state value is not measured.",
     "what_would_resolve_it": "The start-function wrapper bytes (factory/builder setup) and the ctor window, once recoverable."},
    {"id": "U7", "unknown": "QA boundary/timing — whether this machine ever runs in the shipped game, on what trigger, and what happens on stop/host destruction; whether the RTA store tests are reachable in the shipped build or only in a QA build; whether the cached store data is ever read by game code.",
     "evidence": "Owner class is a public static class in namespace PWC.QA.RTA (QA/RTA tooling); the machine is an async Task state machine, not a Unity coroutine; CacheStoreDataItems() is a public static entry point, so in principle any caller could drive it; no runtime observation exists in this run.",
     "what_would_resolve_it": "Build/panel reachability evidence for the RTA tests plus runtime observation; out of scope for this static child."},
    {"id": "U8", "unknown": "Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.",
     "evidence": "Parent T026 scope: 449 children; this verdict covers 02001401 only.",
     "what_would_resolve_it": "Per-child verdicts/contracts for the remaining children plus the discovery round for events/closures (parent T026 scope, not this child)."}
  ],
  "evidence_provenance": [
    {"file": "batch-23/02001401/census_02001401.json", "sha256": census_sha, "bytes": 142308,
     "note": "Flow census downloaded from main in this run; SHA matches the spec (27065dcc…). Status bounded_flow_only, 668 reachable instructions, inspection window 0x2226994-0x2227570, 3036 bytes. Spec 'bytes' 3036 is the inspection-window byte count, not the JSON file size (142308)."},
    {"file": "batch-23/02001401/census_02001401.bin", "sha256": bin_sha, "bytes": 3036,
     "note": "Raw window downloaded from main in this run; SHA matches inspection.sha256. Independently disassembled with capstone 5.0.7: 759 linear instructions, 0 gaps; census call list agrees exactly with the sweep (131 BL sites)."},
    {"file": "batch-23/02001401/RTAStoreTester.cs", "sha256": cs_sha, "bytes": 10211,
     "note": "Owner .cs downloaded from main in this run (same file as for siblings 020013f8/020013f9/020013fe; SHA identical). Class <CacheStoreDataItems>d__10 lines 139-152; start function lines 262-263; closure <>c__DisplayClass10_0 lines 55-65; no StartCoroutine in the file."},
    {"file": "batch-20-24/tasks_main.json", "sha256": "c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd",
     "note": "Queue copy, rev 2210, main HEAD 5b583264. Child record: state pending, dependencies T022/T023/T024/T025, 0 attempts, lease null, review null, scope.reason 'Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.' Read-only in this run."},
    {"file": "batch-20-24/specs_batch-23.json",
     "note": "Child spec: id, title, acceptance, allowed_paths, evidence pointers (flow census SHA 27065dcc…, owner .cs path), external_inputs_missing, batch 23. Spec values re-derived and re-checked against main in this run; one divergence found (see divergences)."}
  ],
  "external_inputs_absent": [
    {"path": "out/recon/il2cpp/libil2cpp.so", "sha256": "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728",
     "status": "404 on main at this path (confirmed in this run, child 1 of this batch) — BUT the file IS present at il2cpp_in/libil2cpp.so (HTTP 200 confirmed in this run; commit d59ef7f3 per BASE_NOTE). NOT downloaded in this run and NOT depended on for this child (no in-window dispatch instruction points at a table). See divergences."},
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
     "spec_says": "bytes 3036",
     "found": "3036 is the inspection-window byte count (inspection.bytes), not the JSON file size (142308 bytes on disk). No contradiction once the field meaning is fixed; recorded to prevent a false mismatch."}
  ],
  "review_gate": {
    "required": "Independent review before done (child acceptance + parent acceptance).",
    "status": "NOT YET DONE in this run — this record is a worker verdict (partial) awaiting independent review; it does not close the child.",
    "mechanical_gate": "All cited addresses are real instructions confirmed by the capstone sweep (759 linear, 0 gaps) or census reachable addresses; all cited .cs lines are declarations (no [DebuggerHidden]/blank lines cited as declarations except where explicitly noted as the attribute line); strict edge count: fallthrough 643, taken 94, RET 1 (RET never counted as taken); census method/inspection metadata copied verbatim from the downloaded file by script; no hex hand-written in prose — every hex value in this file comes from the census JSON, the capstone output, or the .cs file."
  },
  "claim": {
    "claimed_locally": "2026-12-12",
    "github_modified": False,
    "queue_modified": False,
    "scope": "local-only verdict record; no GitHub write, no queue modification, no clone, no repo code executed",
    "worker": "batch-23-child-5-of-5"
  },
  "queue_modified": False,
  "semantic_completion": False,
  "scope": "PARTIAL EXCLUSION-REVIEW RECORD ONLY. This file reviews the recorded QA/automation exclusion for T026/STATE_MACHINE/02001401 against a bounded MoveNext measurement (3036 bytes, 668 reachable instructions) and the owner .cs, documents the central checks that close and those that do not, and records the explicit unknowns with what would resolve them. It is NOT a lifecycle contract: no states, transitions, effects or behaviors of MoveNext are certified, because the window is bounded (complete_body_proven false, exception edges not recovered) and 124 of 131 call sites are unidentified."
}

with open(f"{D}/result.json", "w") as f:
    json.dump(result, f, indent=1, ensure_ascii=False)
print("wrote result.json")
print("named calls:", len(named), "unnamed:", len(unnamed), "distinct unnamed:", distinct_unnamed)
