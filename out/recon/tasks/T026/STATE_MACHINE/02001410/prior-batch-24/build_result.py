#!/usr/bin/env python3
"""Build result.json for T026/STATE_MACHINE/02001410 (batch 24, verdict worker).
Copies flow-census data verbatim from census_02001410.json; all other values
were measured in this run (see notes.md). No GitHub write, no queue modification.
"""
import json, hashlib, os

D = "/home/hatch/workspace/avtrwolrdcraft-t026/batch-20-24/batch-24/02001410"
census = json.load(open(os.path.join(D, "census_02001410.json")))

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

DELTA = 0x4000  # proven by ELF program headers of il2cpp_in/libil2cpp.so
# executable LOAD: off 0x1910d6c vaddr 0x1914d6c (delta 0x4000); verified again by
# byte-equality: repo .so at file offset 0x222ea00 == census .bin (1712 bytes).

def file_offset(vaddr_hex):
    return "0x%x" % (int(vaddr_hex, 16) - DELTA)

calls_out = []
for c in census["flow"]["calls"]:
    entry = {
        "site": c["site"],
        "kind": c["kind"],
        "target": c["target"],
        "target_file_offset": file_offset(c["target"]),
        "metadata_targets": c.get("metadata_targets", []),
        "exceptions": c.get("exceptions"),
        "returns": c.get("returns"),
    }
    calls_out.append(entry)

# Unnamed-target probes (64-byte range reads at file_offset = vaddr - 0x4000 in
# il2cpp_in/libil2cpp.so, disassembled with capstone 5.0.7). Characterisation
# is shape-only; no name is claimed for any unnamed target.
probes = [
    {"target": "0x1914dc0", "file_offset": "0x1910dc0", "sites": 1,
     "shape": "non_code_bytes",
     "first_bytes": "b32213e27aa841577323def377f273f88453594bc0444d663b3df47b7402412d",
     "note": "64 bytes at this file offset do not disassemble as ARM64 (0 valid instructions); .text+0x54, inside .text section (addr 0x1914d6c size 0x33c4a4). First 16 KiB of .text sampled the same way: 0-3 spurious decodes per 256 bytes, entropy about 7.6 bits/byte. Purpose of this call target unknown (U3)."},
    {"target": "0x1b88694", "file_offset": "0x1b84694", "sites": 3,
     "shape": "bare_branch_thunk",
     "first_instructions": ["b #0x1b7edbc"],
     "note": "First instruction is an unconditional branch to another address; thunk shape, not a method body."},
    {"target": "0x1b886e8", "file_offset": "0x1b846e8", "sites": 16,
     "shape": "tiny_wrapper",
     "first_instructions": ["str x30, [sp, #-0x10]!", "bl #0x1bc8270", "dmb ish", "ldr x30, [sp], #0x10", "ret"],
     "note": "5-instruction wrapper around 0x1bc8270 with a memory barrier; runtime-helper shape. Called with adrp+ldr pointer loads (class/method initialisation pattern). Name not pinned."},
    {"target": "0x1b886fc", "file_offset": "0x1b846fc", "sites": 3,
     "shape": "bare_branch_thunk",
     "first_instructions": ["b #0x1bc8270"],
     "note": "Tail branch to the same 0x1bc8270 as 0x1b886e8 wraps."},
    {"target": "0x1b8885c", "file_offset": "0x1b8485c", "sites": 16,
     "shape": "branch_thunk_table",
     "first_instructions": ["b #0x1bbd2d8", "b #0x1bd88ec", "b #0x1bd8618", "b #0x1bd8b3c", "b #0x1bd8b44"],
     "note": "Five consecutive unconditional branches: a thunk table, not a method body. Real code resumes at 0x1b88870 (stp prologue) after the table."},
    {"target": "0x1b88980", "file_offset": "0x1b84980", "sites": 6,
     "shape": "small_runtime_function",
     "first_instructions": ["str x30, [sp, #-0x10]!", "bl #0x1b48f78", "str x30, [sp, #-0x10]!", "bl #0x1b48fc4"],
     "note": "Real small function in the 0x1b48xxx/0x1b4axxx runtime region; identity not pinned."},
    {"target": "0x1b88dac", "file_offset": "0x1b84dac", "sites": 1,
     "shape": "bare_branch_thunk",
     "first_instructions": ["b #0x1bc3df0"],
     "note": "Tail branch; thunk shape."},
    {"target": "0x1c4d150", "file_offset": "0x1c49150", "sites": 1,
     "shape": "real_function_prologue_unpinned",
     "first_instructions": ["paciasp", "stp x29, x30, [sp, #-0x20]!", "stp x28, x19, [sp, #0x10]"],
     "note": "Real function prologue; declaring type/name not pinned (metadata_methods.jsonl absent)."},
    {"target": "0x23e2dc4", "file_offset": "0x23e2dc4", "sites": 1,
     "shape": "real_function_prologue_unpinned",
     "first_instructions": ["sub sp, sp, #0x80", "str x30, [sp, #0x40]", "stp x24, x23, [sp, #0x50]"],
     "note": "Real function prologue; identity not pinned."},
    {"target": "0x23e3408", "file_offset": "0x23df408", "sites": 2,
     "shape": "real_function_prologue_unpinned",
     "first_instructions": ["sub sp, sp, #0x80", "str x30, [sp, #0x40]", "stp x24, x23, [sp, #0x50]"],
     "note": "Real function prologue; identity not pinned. Same prologue shape as 0x23e2dc4."},
    {"target": "0x25256dc", "file_offset": "0x25216dc", "sites": 3,
     "shape": "real_function_prologue_unpinned",
     "first_instructions": ["str x30, [sp, #-0x50]!", "stp x26, x25, [sp, #0x10]", "stp x24, x23, [sp, #0x20]"],
     "note": "Real function prologue; identity not pinned."},
    {"target": "0x2fc1134", "file_offset": "0x2fc1134", "sites": 1,
     "shape": "real_function_prologue_unpinned",
     "first_instructions": ["str x30, [sp, #-0x10]!", "ldr x0, [x0]", "cbz x0, #0x2fc114c"],
     "note": "Real function prologue; identity not pinned."},
    {"target": "0x2fc1164", "file_offset": "0x2fc1164", "sites": 1,
     "shape": "real_function_prologue_unpinned",
     "first_instructions": ["str x30, [sp, #-0x20]!", "stp x20, x19, [sp, #0x10]", "mov x20, x0"],
     "note": "Real function prologue; identity not pinned."},
    {"target": "0x2fdf860", "file_offset": "0x2fdf860", "sites": 1,
     "shape": "real_function_prologue_unpinned",
     "first_instructions": ["str x30, [sp, #-0x10]!", "mov x1, x0", "str x0, [sp, #8]"],
     "note": "Real function prologue; identity not pinned."},
    {"target": "0x3077750", "file_offset": "0x3073750", "sites": 1,
     "shape": "real_function_prologue_unpinned",
     "first_instructions": ["str x30, [sp, #-0x30]!", "stp x22, x21, [sp, #0x10]", "stp x20, x19, [sp, #0x20]"],
     "note": "Real function prologue; identity not pinned."},
    {"target": "0x3077980", "file_offset": "0x3073980", "sites": 1,
     "shape": "real_function_prologue_unpinned",
     "first_instructions": ["str x30, [sp, #-0x30]!", "stp x22, x21, [sp, #0x10]", "stp x20, x19, [sp, #0x20]"],
     "note": "Real function prologue; identity not pinned. Same prologue shape as 0x3077750."},
    {"target": "0x3f939e0", "file_offset": "0x3f8f9e0", "sites": 1,
     "shape": "plt_got_stub",
     "first_instructions": ["adrp x16, #0x422f000", "ldr x17, [x16, #0xa08]", "add x16, x16, #0xa08"],
     "note": "Inside .plt section (addr 0x3f939a0 size 0x23e0); GOT-indirect import stub, not a method body."},
    {"target": "0x3f939f0", "file_offset": "0x3f8f9f0", "sites": 2,
     "shape": "plt_got_stub",
     "first_instructions": ["adrp x16, #0x422f000", "ldr x17, [x16, #0xa10]", "add x16, x16, #0xa10"],
     "note": "Inside .plt section; GOT-indirect import stub."},
    {"target": "0x3f93aa0", "file_offset": "0x3f8f6a0", "sites": 1,
     "shape": "plt_got_stub",
     "first_instructions": ["adrp x16, #0x422f000", "ldr x17, [x16, #0xa68]", "add x16, x16, #0xa68"],
     "note": "Inside .plt section; GOT-indirect import stub."},
    {"target": "0x3f93ab0", "file_offset": "0x3f8f6b0", "sites": 1,
     "shape": "plt_got_stub",
     "first_instructions": ["adrp x16, #0x422f000", "ldr x17, [x16, #0xa70]", "add x16, x16, #0xa70"],
     "note": "Inside .plt section; GOT-indirect import stub."},
]
# file_offset values are computed programmatically below (never hand-written).
for p in probes:
    p["file_offset"] = file_offset(p["target"])
# sanity: the two hand-checked cases from the ELF section headers
assert file_offset("0x2232a00") == "0x222ea00"
assert file_offset("0x3f939e0") == "0x3f8f9e0"  # .plt off 0x3f8f9a0 + 0x40

result = {
  "schema_version": 3,
  "task": "T026/STATE_MACHINE/02001410",
  "identity": {
    "kind": "async_metadata_interface",
    "machine": "<TryClickAsync>d__2",
    "owner": "PWC.QA.RTA.RTAInput",
    "title": "Reconcile lifecycle PWC.QA.RTA.RTAInput::<TryClickAsync>d__2",
    "type_definition_index": 5134,
    "type_token": "0x02001410"
  },
  "base": {
    "main_head": "5b583264",
    "queue_revision": 2210,
    "state_in_queue": "pending",
    "dependencies": ["T022", "T023", "T024", "T025"],
    "queue_counts": {"done": 667, "ready": 11, "pending": 209, "blocked": 20, "rejected": 1, "total": 908},
    "tasks_json_sha256": "c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd",
    "pr_204_batch3": "open, not merged at base verification"
  },
  "disposition": "excluded_reimplementation_scope_only",
  "classification": "VERDICT_EXCLUSION_REVIEW_partial_hidden_dependency_not_proven",
  "verdict": {
    "recommendation": "partial",
    "reason": "The recorded QA/automation exclusion is consistent with the owner namespace (PWC.QA.RTA) and with every named callee (QA-internal, UnityEngine, mscorlib), and no named callee reaches game code. But 63 of 78 call sites (20 distinct targets) have no metadata identity because metadata_methods.jsonl is absent from the repo, and 9 of those targets are real function prologues whose declaring type cannot be pinned, so the callee set cannot be proven game-free. No caller of TryClickAsync is visible in the owner file either, so the trigger check does not close. The child stays pending, documented."
  },
  "scope_exclusion_reviewed": {
    "exclusion_as_recorded": "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies. (Queue scope.reason, tasks_main.json rev 2210; census scope_disposition excluded_reimplementation_scope_only agrees.)",
    "hidden_dependency_proof": "NOT PROVEN",
    "evidence": "Named callees (15 sites, 8 distinct): PWC.QA.RTA.RTAInput GetComponentPosition_Internal and PrepareInteractionAsync_Internal, PWC.QA.RTA.RTATasksUtils SafeDelayAsync, UnityEngine.Component get_gameObject, UnityEngine.Object op_Inequality, System.Threading.Tasks.Task GetAwaiter, System.Runtime.CompilerServices.TaskAwaiter GetResult and get_IsCompleted - none outside QA/UnityEngine/mscorlib. Unnamed callees (63 sites, 20 distinct targets): 50 sites are thunks, GOT stubs or tiny runtime wrappers by shape (see unnamed_target_probes), 12 sites are real function prologues with unpinned identity, 1 site (0x1914dc0) points at non-code bytes. Shape is not a name: without metadata_methods.jsonl the 12 prologue sites cannot be proven not to be game code. No caller of the public static TryClickAsync is visible in RTAInput.cs, so the trigger check is open too. The exclusion is therefore documented as consistent, not verified as hiding nothing."
  },
  "flow_census": {
    "file": "out/recon/t026-flow-census/02001410.json",
    "sha256": sha(os.path.join(D, "census_02001410.json")),
    "bytes": 88131,
    "status": census["status"],
    "scope_disposition": census["scope_disposition"],
    "semantic_completion": census["semantic_completion"],
    "can_accept_machine": census["can_accept_machine"],
    "method": census["method"],
    "inspection": census["inspection"],
    "flow": {
      "reachable_instruction_count": census["flow"]["reachable_instruction_count"],
      "reachable_addresses_count": len(census["flow"]["reachable_addresses"]),
      "instruction_edges": len(census["flow"]["instruction_edges"]),
      "edge_kinds": {"fallthrough": 384, "taken": 45, "RET": 1},
      "calls": len(census["flow"]["calls"]),
      "unknown_control": census["flow"]["unknown_control"],
      "complete_body_proven": census["flow"]["complete_body_proven"],
      "exception_edges_recovered": census["flow"]["exception_edges_recovered"],
      "assumptions": census["flow"]["assumptions"]
    },
    "note": "Census copied verbatim from the downloaded file (SHA verified against the spec before use). Inspection bytes 1712 is the window size, not the JSON file size (88131 bytes)."
  },
  "methods": {
    "move": {
      "name": "MoveNext",
      "vaddr": "0x2232a00",
      "file_offset": "0x222ea00",
      "file_offset_delta": "0x4000",
      "file_offset_basis": "Executable LOAD segment of il2cpp_in/libil2cpp.so: file offset 0x1910d6c, vaddr 0x1914d6c (delta 0x4000), confirmed by ELF program headers read from the repo copy; and by byte-equality: the repo .so at file offset 0x222ea00 equals the census .bin (1712 bytes, SHA 2703d7d0...). All 15 census metadata_targets also show vaddr - file_offset = 0x4000 (checked programmatically, 0 mismatches).",
      "window": {"start": "0x2232a00", "exclusive_stop": "0x22330b0", "bytes": 1712, "capped": False, "complete_body_proven": False, "next_metadata_start": "0x22330b0"}
    }
  },
  "disassembly": {
    "tool": "capstone 5.0.7 (independent linear disassembly of the verified .bin)",
    "bin_file": "out/recon/t026-flow-census/02001410.bin",
    "bin_sha256": sha(os.path.join(D, "census_02001410.bin")),
    "bin_bytes": 1712,
    "instructions_linear": 428,
    "reachable_per_census": 394,
    "difference_explained": "428 - 394 = 34: one contiguous block 0x2232f78-0x2232ffc of 34 'b #0x2233000' instructions, not in the census reachable set. No branch target (capstone scan of all b/b.cond/cbz/cbnz/tbz/tbnz, and no census taken edge) lands inside the block, and there is no indirect branch (br) anywhere in the window, so the block has no in-window entry and is recorded as unreachable, not interpreted as state dispatch. It is not counted as flow.",
    "calls_bl": 78,
    "calls_blr": 0,
    "calls_match_census": True,
    "ret_count": 1,
    "ret_sites": ["0x2232d08"],
    "ret_note": "RET is named separately and never counted as taken (census edge kinds: fallthrough 384, taken 45, RET 1).",
    "prologue": "sub sp, sp, #0x50; stp x30/x25, x24/x23, x22/x21, x20/x19; adrp x20 + ldrb w8 (static-init guard) + tbnz w8, #0, #0x2232ac8; then 13 adrp+ldr+bl #0x1b886e8 initialisation calls.",
    "state_field_access": "x19 holds 'this' (mov x19, x0 at 0x2232a1c). <>1__state is [x19] (offset 0x0): ldr w8, [x19] at 0x2232ad0; str w9, [x19] at 0x2232afc / 0x2232b20 / 0x2232b38. [x19, #0x20] is the component field, [x19, #0x28] and [x19, #0x30] are the two awaiter fields - matching the Cpp2IL field offsets (0x0/0x20/0x28/0x30).",
    "epilogue_tail": "0x22330a4 mov x0, x20; 0x22330a8 bl #0x1c4d150; 0x22330ac bl #0x1914dc0 (last instruction in window; window ends at exclusive_stop 0x22330b0, so no RET is in-window on this path).",
    "no_indirect_branch": True
  },
  "calls": calls_out,
  "calls_summary": {
    "total_sites": 78,
    "distinct_targets": 28,
    "named_sites": 15,
    "named_distinct": 8,
    "unnamed_sites": 63,
    "unnamed_distinct": 20,
    "named": [
      {"declaring_type": "PWC.QA.RTA.RTAInput", "name": "GetComponentPosition_Internal", "target": "0x223210c", "sites": 1},
      {"declaring_type": "PWC.QA.RTA.RTAInput", "name": "PrepareInteractionAsync_Internal", "target": "0x223228c", "sites": 1},
      {"declaring_type": "PWC.QA.RTA.RTATasksUtils", "name": "SafeDelayAsync", "target": "0x2234fbc", "sites": 2},
      {"declaring_type": "UnityEngine.Component", "name": "get_gameObject", "target": "0x3cc84e4", "sites": 3},
      {"declaring_type": "UnityEngine.Object", "name": "op_Inequality", "target": "0x3ccab90", "sites": 2},
      {"declaring_type": "System.Threading.Tasks.Task", "name": "GetAwaiter", "target": "0x33cbf2c", "sites": 2},
      {"declaring_type": "System.Runtime.CompilerServices.TaskAwaiter", "name": "GetResult", "target": "0x3283bd0", "sites": 2},
      {"declaring_type": "System.Runtime.CompilerServices.TaskAwaiter", "name": "get_IsCompleted", "target": "0x3283b04", "sites": 2}
    ],
    "unnamed_shape_breakdown": {
      "thunks_got_stubs_wrappers_sites": 50,
      "real_prologue_unpinned_sites": 12,
      "non_code_target_sites": 1
    }
  },
  "unnamed_target_probes": probes,
  "unnamed_target_probe_method": "HTTP Range reads (206) of 64 bytes at file_offset = vaddr - 0x4000 from il2cpp_in/libil2cpp.so on main, disassembled with capstone 5.0.7. Probe files kept as probe_<target>.bin in this directory. The 0x4000 delta is proven by the executable LOAD segment (file offset 0x1910d6c, vaddr 0x1914d6c) and by the .so/.bin byte-equality check at MoveNext's offset. Shape characterisation is not identification: no name is claimed for any unnamed target.",
  "owner_cs": {
    "file": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAInput.cs",
    "sha256": sha(os.path.join(D, "RTAInput.cs")),
    "bytes": 2576,
    "lines": 76,
    "namespace": "PWC.QA.RTA",
    "class_declaration": "public static class RTAInput",
    "class_line": 3,
    "machine_struct": "private struct <TryClickAsync>d__2 : IAsyncStateMachine",
    "machine_lines": "23-36",
    "fields": [
      {"name": "<>1__state", "type": "int", "offset": "0x0", "line": 25},
      {"name": "<>t__builder", "type": "AsyncTaskMethodBuilder<Boolean>", "offset": "0x8", "line": 26},
      {"name": "component", "type": "Component", "offset": "0x20", "line": 27},
      {"name": "<>u__1", "type": "TaskAwaiter<PointerEventData>", "offset": "0x28", "line": 28},
      {"name": "<>u__2", "type": "TaskAwaiter", "offset": "0x30", "line": 29}
    ],
    "methods_shown_empty": [
      {"name": "MoveNext()", "line": 32},
      {"name": "SetStateMachine(IAsyncStateMachine stateMachine)", "line": 35, "attribute": "[DebuggerHidden]"}
    ],
    "start_function": {
      "attribute": "[AsyncStateMachine(typeof(<TryClickAsync>d__2))]",
      "attribute_line": 69,
      "signature": "public static Task<Boolean> TryClickAsync(Component component)",
      "signature_line": 70,
      "body": "empty in Cpp2IL output",
      "note": "The start function alone does NOT certify the coroutine. This machine is Task-based async (AsyncTaskMethodBuilder<Boolean>), not an IEnumerator coroutine; no StartCoroutine call exists anywhere in the file (grep: 0 matches)."
    },
    "types_referenced": ["Component", "PointerEventData", "Vector2", "Camera", "Task<Boolean>", "Task<PointerEventData>"],
    "types_note": "All referenced types are UnityEngine or System.Threading.Tasks types, or QA-internal (RTAInput itself, RTATasksUtils via the named call). No game-namespace type appears in this file.",
    "other_members_in_file": [
      {"name": "GetCamera_Internal()", "line": 62},
      {"name": "GetComponentPosition_Internal(Component component)", "line": 64},
      {"name": "PrepareInteractionAsync_Internal(Vector2 worldPos, bool forceMoveCamera = false)", "line": 67, "machine": "<PrepareInteractionAsync_Internal>d__5", "machine_lines": "6-20"},
      {"name": "TrySwipeAsync(Component component, float swipeXDelta)", "line": 73, "machine": "<TrySwipeAsync>d__3", "machine_lines": "39-55"}
    ],
    "static_fields": [
      {"name": "POST_CLICK_DELAY_MS", "type": "int", "line": 57},
      {"name": "GAME_CAMERA_TWEEN_DURATION", "type": "float", "line": 58}
    ],
    "callers_of_tryclickasync_visible_in_file": "none",
    "startcoroutine_mentions": 0,
    "what_it_does_not_show": "No MoveNext behaviour (Cpp2IL bodies are empty), no state values, no yield order, no completion/error/cancel behaviour, no caller of TryClickAsync, no evidence of what drives the Task or when it completes."
  },
  "acceptance_gate_assessment": {
    "parent_acceptance": "For required lifecycle certification: entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. For an excluded candidate, review only the existing scope exclusion and prove no required dependency is hidden; do not fabricate a semantic lifecycle contract.",
    "assessment": "NOT MET - and not claimable from the evidence in this run. The parent lifecycle acceptance is not met (complete_body_proven false, exception edges not recovered, state/yield/field semantics not recovered per the census assumptions; no lifecycle contract is fabricated). The exclusion review is also not closed: the recorded exclusion is consistent with the owner namespace and the named callees, but hidden_dependency_proof is NOT PROVEN because 63 of 78 call sites are unnamed and no caller evidence exists. Documented acceptance for this child: exclusion review record + measured flow + explicit unknowns only.",
    "documented_acceptance": "exclusion review record + measured flow + unknowns (partial verdict; stays pending)"
  },
  "evidence_provenance": [
    {"file": "out/recon/t026-flow-census/02001410.json", "sha256": sha(os.path.join(D, "census_02001410.json")), "bytes": 88131, "note": "Flow census downloaded from main (raw.githubusercontent.com); SHA verified against the spec (6fdd6735...) before use. Method, inspection window, flow counts, calls and assumptions copied verbatim."},
    {"file": "out/recon/t026-flow-census/02001410.bin", "sha256": sha(os.path.join(D, "census_02001410.bin")), "bytes": 1712, "note": "Inspection window bytes downloaded from main; SHA verified against inspection.sha256 (2703d7d0...) before disassembly. Independently disassembled with capstone 5.0.7."},
    {"file": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAInput.cs", "sha256": sha(os.path.join(D, "RTAInput.cs")), "bytes": 2576, "note": "Owner .cs downloaded from main; class, struct, fields, methods and start function read with line numbers."},
    {"file": "batch-20-24/tasks_main.json", "sha256": "c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd", "note": "Queue base copy (rev 2210): child state pending, dependencies T022/T023/T024/T025, attempts [], review null, scope.reason as recorded. Read-only; not modified."},
    {"file": "batch-20-24/specs_batch-24.json", "sha256": "7a2cc57d5e59db1e957a665e0345799a8904bd7d38ae33076c94ea69b50479db", "note": "Child spec: id, title, acceptance, evidence pointers (flow census SHA + owner .cs path), external_inputs_missing. The spec's flow-census SHA matched the downloaded file."},
    {"file": "il2cpp_in/libil2cpp.so (range reads only)", "sha256": "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728 (pinned in spec/BASE_NOTE; full-file SHA NOT re-verified in this run)", "note": "Range reads (HTTP 206) at file_offset = vaddr - 0x4000 for the 20 unnamed call targets (probe_<target>.bin, 64 bytes each), ELF header + program headers (so_header.bin) and section headers (so_shdrs.bin, so_shstr.bin). Byte-equality verified at MoveNext offset: repo .so bytes at file offset 0x222ea00 equal the census .bin (1712 bytes)."},
    {"file": "batch-20-24/batch-24/02001422/census_02001422.json, batch-20/020000dc/census.json, batch-23/020013f6/census_020013f6.json", "note": "Sibling workers' downloaded census files (other children, same shared work dir). Checked only for whether any names the shared unnamed targets 0x1b886e8/0x1b8885c/0x1b88980/0x3f939e0: none does (their named-target sets do not include them). No content copied from them."}
  ],
  "external_inputs_absent": [
    {"path": "out/recon/il2cpp/global-metadata.dat", "sha256": "1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6", "status": "404 on main (HEAD probe in this run); not present; not depended on"},
    {"path": "out/recon/il2cpp/metadata_methods.jsonl", "sha256": "7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb", "status": "404 on main (HEAD probe in this run); not present; not depended on - its absence is the direct cause of U1/U2"},
    {"path": "out/recon/il2cpp/libil2cpp.so", "sha256": "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728", "status": "404 on main at this path (HEAD probe in this run); the file exists at il2cpp_in/libil2cpp.so instead (see divergences)"}
  ],
  "divergences": [
    {"what": "Spec (and queue input_refs) list out/recon/il2cpp/libil2cpp.so as 404 on main, 'user PC/Drive only'. That path is indeed 404, but libil2cpp.so IS in the repo at il2cpp_in/libil2cpp.so (commit d59ef7f3, HEAD probe 200 in this run; SHA pinned b63661fa... in spec/BASE_NOTE, not re-verified by full download). The spec's '404 on main' is outdated for the file, correct only for the old path.",
     "effect": "Range reads from il2cpp_in/libil2cpp.so were used read-only to characterise unnamed call targets and to prove the 0x4000 file_offset delta (program headers + byte-equality at MoveNext offset). No file was modified and no claim depends on the old path."},
    {"what": "Independent capstone disassembly yields 428 instructions vs the census reachable count 394. Difference is exactly the 34-instruction unreachable block 0x2232f78-0x2232ffc (all 'b #0x2233000', no in-window entry). Not a census error; the census reachable set correctly excludes it.",
     "effect": "None on the verdict; recorded so a reviewer is not surprised by the 428 vs 394 counts."}
  ],
  "unknowns": [
    {"id": "U1", "evidence": "Census flow.calls: 78 sites, 15 with metadata_targets, 63 without (20 distinct targets). metadata_methods.jsonl is 404 on main (HEAD probe in this run).", "unknown": "Identity (declaring type, name, token) of 63 call sites / 20 distinct targets. The callee set therefore cannot be proven free of game code.", "what_would_resolve_it": "metadata_methods.jsonl (SHA 7d6a73ce...) + global-metadata.dat (SHA 1ea14cf5...) naming every BL target, or an equivalent metadata/codegen index."},
    {"id": "U2", "evidence": "Range-read probes: 9 unnamed targets are real function prologues (0x1c4d150, 0x23e2dc4, 0x23e3408, 0x25256dc, 0x2fc1134, 0x2fc1164, 0x2fdf860, 0x3077750, 0x3077980), 12 sites total. First instructions recorded in unnamed_target_probes; no name is pinned for any of them.", "unknown": "Whether any of those 9 real functions is Assembly-CSharp game code (vs UnityEngine/mscorlib/runtime). Shape alone cannot rule game code out.", "what_would_resolve_it": "Resolution of U1; with names, a namespace check per target."},
    {"id": "U3", "evidence": "Final BL in the window (0x22330ac) targets 0x1914dc0. Range read at file offset 0x1910dc0: 64 bytes (b32213e2...) disassemble to 0 valid ARM64 instructions; the .text section start (addr 0x1914d6c, size 0x33c4a4) samples at 0-3 spurious decodes per 256 bytes over its first 16 KiB, entropy about 7.6 bits/byte. The repo .so is otherwise proven to be the census binary (MoveNext bytes byte-identical).", "unknown": "What the epilogue's final call (0x1914dc0) does, and why its bytes are not ARM64 code in the verified .so. It may be a data address, a veneer, or a region whose purpose is not recoverable from the repo copy.", "what_would_resolve_it": "A symbolled/metadata-backed identification of 0x1914dc0, or the original binary's section map for .text start; out of scope for this static verdict."},
    {"id": "U4", "evidence": "RTAInput.cs (76 lines, SHA 839d6d18...): TryClickAsync is public static Task<Boolean> (lines 69-70); no caller of TryClickAsync appears in the file; no StartCoroutine/StopCoroutine mention (grep 0). The machine is Task-based async, not an IEnumerator coroutine.", "unknown": "What triggers this machine: which QA harness (or game code) calls TryClickAsync, on what timing, and what happens on stop/host destruction. A public static entry point is callable from anywhere in principle.", "what_would_resolve_it": "Call-site resolution for TryClickAsync across the repo (needs a whole-repo index; not available from the per-child evidence) plus runtime observation; out of scope for this static child."},
    {"id": "U5", "evidence": "Queue record (tasks_main.json rev 2210): dependencies T022, T023, T024, T025; attempts [], review null. Parent acceptance lists T024 and T025 as blockers.", "unknown": "Dependency unknowns T022, T023, T024, T025 - the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. In particular T024 (pending, not reconciled) and T025 (partial) may establish helper/scheduler semantics this review cannot assume.", "what_would_resolve_it": "Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish."},
    {"id": "U6", "evidence": "Census: status bounded_flow_only, complete_body_proven false, exception_edges_recovered false; assumptions: 'All calls may return for this local graph; nonreturning/throwing callees are not classified', 'A next-metadata-start/capped range is an inspection bound, not body extent proof', 'State dispatch/yield/field semantics have not been recovered by this graph extraction.' Window ends at 0x22330b0 (next_metadata_start) with no RET on the final path in-window.", "unknown": "All lifecycle semantics: entry states, yield points, completion/error/cancel paths, exception edges, and the body beyond the inspection window. No lifecycle contract is fabricated from this record.", "what_would_resolve_it": "A complete-body proof (full MoveNext extent + sibling windows: ctor, SetStateMachine, builder completion) plus exception-edge recovery; depends on U1/U5."},
    {"id": "U7", "evidence": "Capstone: 34-instruction block 0x2232f78-0x2232ffc, every instruction 'b #0x2233000'; no branch target lands inside it (capstone scan + census taken edges); no indirect branch (br) in the window; census reachable set excludes it; unknown_control is empty.", "unknown": "Why the compiler emitted this dead branch block (34 identical-target branches) and whether it is a remnant of state dispatch, a switch table, or padding. It has no in-window entry, so it affects no measured flow, but its purpose is unproven.", "what_would_resolve_it": "A full-body disassembly with the surrounding methods' layout, or compiler-output knowledge for this IL2CPP build; not needed for the verdict."},
    {"id": "U8", "evidence": "This record covers exactly one of 449 T026 children; the census/queue context mentions 458 events and 1147 closure candidates as a separate discovery round.", "unknown": "Global async/event/coroutine coverage - nothing in this record claims anything about the other 448 T026 children, the 458 events or the 1147 closure candidates.", "what_would_resolve_it": "Per-child verdicts for the remaining children plus the discovery round for events/closures (parent T026 scope, not this child)."}
  ],
  "review_gate": {
    "required": "Independent review before done (child acceptance + parent acceptance).",
    "status": "NOT YET DONE in this run - this record is a partial exclusion-review verdict awaiting independent review; it does not close the child.",
    "note": "Mechanical gate applied in this run: every cited address is a real instruction in the capstone disassembly or a census reachable address; every cited .cs line is a declaration (no [DebuggerHidden]/blank line cited as evidence except where explicitly noted as the SetStateMachine stub); RET (1 site, 0x2232d08) counted separately from taken (45); census metadata copied verbatim from the downloaded JSON, never re-typed; no hex written by hand in the prose (addresses in notes.md are copied from tool output)."
  },
  "claim": {
    "claimed_locally": "2026-12-12",
    "github_modified": False,
    "queue_modified": False,
    "scope": "local-only exclusion-review verdict (partial); no GitHub write, no queue modification, no clone, no repo code executed",
    "worker": "batch-24-verdict-child-1-of-5"
  },
  "semantic_completion": False,
  "transitions": None,
  "scope": "EXCLUSION-REVIEW VERDICT ONLY (partial). This file reviews the recorded QA/automation exclusion for T026/STATE_MACHINE/02001410 against measured bytes (census + independent disassembly + owner .cs + read-only .so range probes). It does NOT certify the machine's lifecycle, states, transitions or effects, and it does NOT prove the exclusion hides no required dependency."
}

with open(os.path.join(D, "result.json"), "w") as f:
    json.dump(result, f, indent=1, ensure_ascii=False)
print("wrote result.json")
json.load(open(os.path.join(D, "result.json")))
print("valid JSON; calls:", len(result["calls"]), "probes:", len(result["unnamed_target_probes"]))
