import json, hashlib

CID="0200141b"
census=json.load(open(f"{CID}/{CID}.json"))
CS_SHA=hashlib.sha256(open(f"{CID}/RTATasksUtils.cs","rb").read()).hexdigest()
BIN_SHA=hashlib.sha256(open(f"{CID}/{CID}.bin","rb").read()).hexdigest()
ASM_SHA=hashlib.sha256(open(f"{CID}/{CID}.asm.txt","rb").read()).hexdigest()
CENSUS_SHA=hashlib.sha256(open(f"{CID}/{CID}.json","rb").read()).hexdigest()
assert CENSUS_SHA=="3cea3e39a0df42bfbbcbe5f041feda46b774e3dadd0985c0cb2f66ee7b348aeb"
assert BIN_SHA==census["inspection"]["sha256"]

DELTA=0x4000
def file_offset(vaddr_hex):
    return hex(int(vaddr_hex,16)-DELTA)

ROLE={
 "0x1b886e8": "IL2CPP runtime helper, lazy class-init guard shape (pilot pattern; exact internals unknown)",
 "0x1b88694": "IL2CPP runtime helper, write-barrier shape (pilot pattern; exact internals unknown)",
 "0x1b88970": "IL2CPP runtime helper, allocation shape (pilot pattern; exact internals unknown)",
 "0x1b88980": "IL2CPP runtime helper, null/failure path shape (pilot pattern; exact semantics unknown)",
 "0x1b8885c": "IL2CPP runtime helper, exception-path shape (exact semantics unknown)",
 "0x1b886fc": "Jump-table entry (first word is an unconditional B); dispatch target not resolved to a named helper",
 "0x1b88dac": "Jump-table entry (first word is an unconditional B); dispatch target not resolved to a named helper",
 "0x3f939e0": "GOT trampoline resolved by .rela.plt to __cxa_begin_catch (C++ ABI exception helper, libc++abi); not game code",
 "0x3f939f0": "GOT trampoline resolved by .rela.plt to __cxa_end_catch (C++ ABI exception helper, libc++abi); not game code",
 "0x3f93aa0": "GOT trampoline resolved by .rela.plt to __cxa_allocate_exception (C++ ABI exception helper, libc++abi); not game code",
 "0x3f93ab0": "GOT trampoline resolved by .rela.plt to __cxa_throw (C++ ABI exception helper, libc++abi); not game code",
 "0x1914dc0": "UNIDENTIFIED. Bytes at file offset 0x1910dc0 in libil2cpp.so (SHA b63661fa...) do not disassemble as AArch64; target lies inside the high-entropy prefix 0x1914d6c..0x1922000 of the RX segment. Identity and behavior unknown.",
 "0x1c4d150": "UNIDENTIFIED. Decodes as a real function entry (paciasp + standard prologue) in libil2cpp.so; no name in census metadata, sibling censuses or .dynsym.",
 "0x23e299c": "UNIDENTIFIED. Decodes as a real function entry (sub sp,#0xa0 prologue) in libil2cpp.so; call sites are the suspend points that store an awaiter at +0x50; twin prologue with 0x23e3838. Shape-consistent with awaiter machinery, NOT proven.",
 "0x23e3838": "UNIDENTIFIED. Decodes as a real function entry (sub sp,#0xa0 prologue, identical shape to 0x23e299c) in libil2cpp.so; call site is the suspend point that stores an awaiter at +0x58. Shape-consistent with awaiter machinery, NOT proven.",
 "0x2fda800": "UNIDENTIFIED. Decodes as a real function entry in libil2cpp.so; called with an awaiter address before IsCompleted checks. Shape-consistent with awaiter machinery, NOT proven.",
 "0x2fc0e34": "UNIDENTIFIED. Decodes as a real function entry in libil2cpp.so; called on an awaiter address with a boolean test after (tbz). Shape-consistent with an IsCompleted check, NOT proven.",
 "0x2fc0e64": "UNIDENTIFIED. Decodes as a real function entry in libil2cpp.so; called on an awaiter address, result kept in w20 and used for the completion decision. Shape-consistent with a GetResult, NOT proven.",
 "0x3077750": "UNIDENTIFIED. Decodes as a real function entry in libil2cpp.so; called once at the completion-shape site after a state=-2 store. Twin prologue with 0x3077980. Shape-consistent with builder completion, NOT proven.",
 "0x3077980": "UNIDENTIFIED. Decodes as a real function entry in libil2cpp.so; called once in the shared handler region after a state=-2 store. Twin prologue with 0x3077750. Shape-consistent with builder completion, NOT proven.",
}
calls=[]
for e in census["flow"]["calls"]:
    tgt=e["target"]
    mt=e.get("metadata_targets") or []
    calls.append({
        "site": e["site"], "kind": e["kind"], "target": tgt,
        "file_offset": mt[0]["file_offset"] if mt else file_offset(tgt),
        "file_offset_source": "census metadata_targets verbatim" if mt else "derived: vaddr - 0x4000, delta pinned by this census's own 7 metadata_targets",
        "metadata_targets": mt,
        "note": ROLE.get(tgt, "UNIDENTIFIED")
    })
calls.sort(key=lambda x: int(x["site"],16))

result={
 "task": "T026/STATE_MACHINE/0200141b",
 "title": "Reconcile lifecycle PWC.QA.RTA.RTATasksUtils::<WaitUntilAsync>d__1",
 "schema_version": 2,
 "scope": "EXCLUSION VERDICT ONLY. This file reviews the recorded scope exclusion for T026/STATE_MACHINE/0200141b against the flow census, an independent capstone disassembly of the verified MoveNext .bin, the owner .cs and read-only checks of libil2cpp.so. It is NOT a lifecycle contract: no states, transitions, effects or behaviors of MoveNext are certified, because the proof that no required dependency hides behind the exclusion did not close. The child stays pending.",
 "classification": "PARTIAL_exclusion_reviewed_hidden_dependency_NOT_PROVEN",
 "disposition": "excluded_reimplementation_scope_only",
 "verdict": {"recommendation": "partial", "reason": "Hidden-dependency check did not close: 13 distinct BL targets (18 call sites) have no metadata identity in this census or in the two sibling censuses re-checked, and one of them (0x1914dc0) points into a region of libil2cpp.so that does not disassemble as AArch64 code. The exclusion reason itself matches the owner namespace and the documented QA/RTA exclusion, but that does not prove no required dependency is hidden. The child stays pending."},
 "scope_exclusion_reviewed": {
  "exclusion_as_recorded": "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies. (Queue scope.reason; census scope_disposition excluded_reimplementation_scope_only agrees.)",
  "hidden_dependency_proof": "NOT PROVEN",
  "evidence": "Checks (a)-(c) did not close; check (d) closed. (a) Callees: 7 call sites are metadata-identified (3 mscorlib, 2 QA RTA siblings) and 5 more resolve to C++ ABI exception helpers (__cxa_begin_catch/__cxa_end_catch/__cxa_allocate_exception/__cxa_throw via .rela.plt) — none of those is game code; but 13 distinct targets (18 sites) are unidentified, including 0x1914dc0 whose bytes do not decode as code. (b) No caller of WaitUntilAsync is visible in the owner .cs; the file contains only RTATasksUtils, no StartCoroutine (Task-based, expected), and no evidence of what drives the machine. (c) The machine holds caller-supplied delegates (predicate Func<Boolean>, predicateAsync Func<Task`1<Boolean>>); their concrete targets are unresolved, so shared types/callbacks with game code cannot be excluded. (d) The recorded reason matches: owner namespace PWC.QA.RTA, and docs/RECON_COROUTINES.md line 28 documents that QA/automation (PWC.QA.*, RTA*) stays excluded from reimplementation.",
  "checks": {
   "a_callees_reach_game_code": "NOT CLOSED — 13 distinct unidentified BL targets (18 sites); one target (0x1914dc0) in a statically undecodable region.",
   "b_driven_by_game_code_or_QA_harness_only": "NOT CLOSED — no caller visible in the owner .cs; no drive evidence in this run.",
   "c_types_fields_shared_with_game_systems": "NOT CLOSED — caller-supplied predicate/predicateAsync delegates unresolved.",
   "d_recorded_reason_matches_bytes_and_cs": "CLOSED — owner PWC.QA.RTA; RECON_COROUTINES.md line 28 documents the PWC.QA.*/RTA* exclusion; queue reason agrees."
  }
 },
 "identity": {"kind": "async_metadata_interface", "machine": "<WaitUntilAsync>d__1", "owner": "PWC.QA.RTA.RTATasksUtils", "title": "Reconcile lifecycle PWC.QA.RTA.RTATasksUtils::<WaitUntilAsync>d__1", "type_definition_index": 5145, "type_token": "0x0200141b"},
 "base": {"dependencies": ["T022","T023","T024","T025"], "main_head": "5b583264", "queue_revision": 2210, "state_in_queue": "pending",
          "queue_counts": {"done": 667, "ready": 11, "pending": 209, "blocked": 20, "rejected": 1, "total": 908},
          "tasks_json_sha256": "c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd"},
 "flow_census": {
  "file": "out/recon/t026-flow-census/0200141b.json", "sha256": CENSUS_SHA, "bytes_on_disk": 62445,
  "status": "bounded_flow_only", "scope_disposition": "excluded_reimplementation_scope_only",
  "semantic_completion": False, "can_accept_machine": False,
  "method": census["method"],
  "inspection": census["inspection"],
  "reachable_instructions": census["flow"]["reachable_instruction_count"],
  "instruction_edges": {"total": 306, "fallthrough": 271, "taken": 34, "RET": 1},
  "calls_in_census": 58, "unknown_control": [], "complete_body_proven": False, "exception_edges_recovered": False,
  "assumptions": census["flow"]["assumptions"]
 },
 "disassembly_crosscheck": {
  "tool": "capstone 5.0.7 (python, pip-installed system tool — not repo code)",
  "bin_file": "out/recon/t026-flow-census/0200141b.bin", "bin_sha256": BIN_SHA, "bin_bytes": 1212,
  "bin_sha_matches_inspection": True, "bin_len_matches_inspection_bytes": True,
  "window": "0x2235bdc..0x2236098 (1212 bytes, next metadata start, capped=false)",
  "disassembled_instructions": 303, "reachable_addresses_match_census": "283/283",
  "calls_match_census": "58/58", "taken_edges_match_census": "34/34",
  "edge_counts": "271 fallthrough + 34 taken + 1 RET = 306; RET is named separately and never counted as taken",
  "ret_instructions": ["0x2235f74"],
  "extra_disassembled_not_in_census_reachable": {
   "count": 20,
   "addresses": ["0x2235d5c","0x2235d60","0x2235f90","0x2235f94","0x2235f98","0x2235f9c","0x2235fa0","0x2235fa4","0x2235fa8","0x2235fac","0x2235fb0","0x2235fb4","0x2235fb8","0x2235fbc","0x2235fc0","0x2235fc4","0x2235fc8","0x2235fcc","0x2235fd0","0x2235fd4"],
   "all_are": "b #0x2235fd8",
   "note": "Unreachable per the census: each follows an unconditional branch or sits past the RET, and no census edge targets them. Their shared target 0x2235fd8 IS reachable. No claim is made about why the compiler emitted them."
  },
  "asm_file": "0200141b.asm.txt (local supporting evidence, capstone output from the verified .bin)",
  "asm_sha256": ASM_SHA
 },
 "methods": {
  "move": {"declaring_type": "<WaitUntilAsync>d__1", "file_offset": file_offset("0x2235bdc"), "file_offset_source": "derived: vaddr 0x2235bdc - 0x4000; delta pinned by this census's own 7 metadata_targets (all 0x4000)", "image": "Assembly-CSharp.dll", "method_definition_index": 29111, "name": "MoveNext", "parameter_count": 0, "token": "0x060071b8", "vaddr": "0x2235bdc", "window": "0x2235bdc..0x2236098", "bytes": 1212, "disassembled_in_this_run": True, "complete_body_proven": False}
 },
 "methods_not_measured": "No .bin or window exists in this run for .ctor, Dispose, get_Current, Reset or SetStateMachine of <WaitUntilAsync>d__1, and no factory/start-function window was disassembled. Nothing is claimed about them.",
 "calls": calls,
 "file_offset_derivation": {
  "delta": "0x4000",
  "pinned_by": "7 metadata_targets in THIS child's own census (Object..ctor, <WaitUntilAsync>g__CheckPredicates|0 x2, SafeDelayAsync, Task.GetAwaiter, TaskAwaiter.get_IsCompleted, TaskAwaiter.GetResult); every one gives vaddr - file_offset = 0x4000. No global delta was copied.",
  "applied_to": "methods.move and every calls[] entry; entries whose file_offset comes from census metadata_targets are marked verbatim, the rest derived."
 },
 "flow_observed": {
  "note": "Shape only, from the disassembly and the census edges. This is NOT a semantic lifecycle contract: no state meaning, yield, completion, error or timing claim is certified.",
  "entry": "Standard prologue (sub sp,#0x40, register saves) at 0x2235bdc; lazy class-init guard: flag byte load at 0x2235bf0, tbnz to 0x2235c64, else 8x BL 0x1b886e8 then flag set at 0x2235c60.",
  "dispatch": "State word loaded from [x19] at 0x2235c70; cbz w8 -> 0x2235cc0 (state 0); cmp #1, b.eq -> 0x2235ca8 (state 1); cmp #2, b.ne -> 0x2235cd8 (any other state, including the initial-entry path); fall-through is state 2 (0x2235c90). States 0, 1 and 2 are visible as dispatch targets; what each state means semantically is NOT claimed.",
  "state_0": "0x2235cc0: restores the awaiter stored at +0x50, clears it, stores state -1, branches to 0x2235d8c.",
  "state_1": "0x2235ca8: restores the awaiter stored at +0x58, clears it, stores state -1, branches to 0x2235dc8.",
  "state_2": "0x2235c90: restores the awaiter stored at +0x50, clears it, stores state -1, branches to 0x2235e28.",
  "other_states_entry": "0x2235cd8: allocates a <>c__DisplayClass1_0 (BL 0x1b88970, Object..ctor 0x339a46c), stores it at +0x38 with a write barrier, copies predicate (+0x20) and predicateAsync (+0x28) into it, computes step = (float)checkIntervalMilliseconds / 1000.0f (literal 0x447a0000 at 0x2235d30) into +0x48 and timer 0.0f into +0x44, then branches to 0x2235de0.",
  "predicate_evaluation": "0x2235d64: calls <WaitUntilAsync>g__CheckPredicates|0 (0x2235314) on the display class at +0x38; null display or null result go to BL 0x1b88980; then the 0x2fda800 / 0x2fc0e34 awaiter sequence; tbz -> 0x2235e88 (suspend, state 0, awaiter stored at +0x50, BL 0x23e299c, shared epilogue).",
  "delay_path": "0x2235d9c: loads checkIntervalMilliseconds (+0x30), converts to float, BL SafeDelayAsync (0x2234fbc); then Task.GetAwaiter (0x33cbf2c), TaskAwaiter.get_IsCompleted (0x3283b04); tbz -> 0x2235ed0 (suspend, state 1, awaiter stored at +0x58, BL 0x23e3838, shared epilogue). If already complete: 0x2235dc8 GetResult (0x3283bd0), timer += step (fadd at 0x2235dd8, stored +0x44), timeout compare fcmp timer vs timeout (+0x40) at 0x2235df8; b.mi -> 0x2235d64.",
  "timeout_path": "0x2235de0: if timer is not below timeout, calls CheckPredicates again (0x2235e04), then the 0x2fda800 / 0x2fc0e34 sequence; tbz -> 0x2235f1c (suspend, state 2, awaiter stored at +0x50, BL 0x23e299c, shared epilogue); else 0x2235e28 GetResult (0x2fc0e64).",
  "completion_shape": "0x2235e28/0x2235e3c/0x2235e40: GetResult value kept in w20; state -2 stored; display class at +0x38 cleared with a write barrier; BL 0x3077750; branch to the shared epilogue at 0x2235f64 (register restore + single RET at 0x2235f74). The name and semantics of 0x3077750 are NOT established — only its position after the state=-2 store is recorded.",
  "shared_handler": "0x2235fd8: reached from the reachable b stubs and from fallthrough paths; cmp w1,#1; b.ne -> 0x223608c (exception-shape path: BL 0x1c4d150 then BL 0x1914dc0, both unidentified); w1==1 path calls 0x3f939e0 (__cxa_begin_catch), 0x1b886fc, 0x1b88dac, 0x3f939f0 (__cxa_end_catch), stores state -2, clears +0x38, BL 0x3077980, then b 0x2235f64. The 0x2236064 branch calls 0x3f93aa0 (__cxa_allocate_exception) and 0x3f93ab0 (__cxa_throw).",
  "direction": "Flow runs entry -> dispatch -> predicate evaluation -> delay/timeout loop -> completion-shape or suspend epilogue; suspend points store an awaiter and return through the single shared epilogue (0x2235f64..0x2235f74)."
 },
 "owner_cs": {
  "file": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATasksUtils.cs", "sha256": CS_SHA, "bytes": 2681,
  "namespace": "PWC.QA.RTA (line 1)", "class": "public static class RTATasksUtils (line 3)",
  "machine_struct": "private struct <WaitUntilAsync>d__1 : IAsyncStateMachine (lines 51-70)",
  "machine_fields": [
   {"name": "<>1__state", "type": "int", "line": 53, "offset_display": "0x0"},
   {"name": "<>t__builder", "type": "AsyncTaskMethodBuilder<Boolean>", "line": 54, "offset_display": "0x8"},
   {"name": "predicate", "type": "Func<Boolean>", "line": 55, "offset_display": "0x20"},
   {"name": "predicateAsync", "type": "Func<Task`1<Boolean>>", "line": 56, "offset_display": "0x28"},
   {"name": "checkIntervalMilliseconds", "type": "int", "line": 57, "offset_display": "0x30"},
   {"name": "<>8__1", "type": "<>c__DisplayClass1_0", "line": 58, "offset_display": "0x38"},
   {"name": "timeout", "type": "float", "line": 59, "offset_display": "0x40"},
   {"name": "<timer>5__2", "type": "float", "line": 60, "offset_display": "0x44"},
   {"name": "<step>5__3", "type": "float", "line": 61, "offset_display": "0x48"},
   {"name": "<>u__1", "type": "TaskAwaiter<Boolean>", "line": 62, "offset_display": "0x50"},
   {"name": "<>u__2", "type": "TaskAwaiter", "line": 63, "offset_display": "0x58"}
  ],
  "machine_methods_shown_empty": [
   {"line": 65, "name": "MoveNext()"},
   {"line": 68, "name": "SetStateMachine(IAsyncStateMachine) [DebuggerHidden]"}
  ],
  "field_offset_caveat": "Offsets are Cpp2IL display values only; they were not verified against metadata (global-metadata.dat absent). No field-offset claim is made beyond the display.",
  "sibling_structs_in_file": {
   "display_class": "<>c__DisplayClass1_0 lines 6-30; predicate Func<Boolean> line 22; predicateAsync Func<Task`1<Boolean>> line 23; <WaitUntilAsync>g__CheckPredicates|0() lines 27-29 with [AsyncStateMachine(typeof(<<WaitUntilAsync>g__CheckPredicates|0>d))]; inner struct <<WaitUntilAsync>g__CheckPredicates|0>d lines 8-19 (MoveNext line 15, SetStateMachine [DebuggerHidden] lines 17-18)",
   "safe_delay": "<SafeDelayAsync>d__0 lines 33-48 (MoveNext line 43, SetStateMachine [DebuggerHidden] lines 45-46)"
  },
  "start_function": {"attribute": "[AsyncStateMachine(typeof(<WaitUntilAsync>d__1))]", "line": 76, "name": "WaitUntilAsync(float timeout, Func<Boolean> predicate = null, Func<Task`1<Boolean>> predicateAsync = null, int checkIntervalMilliseconds = 10) — public static, returns Task<Boolean>", "body": "empty in Cpp2IL output"},
  "start_function_note": "The start function alone does NOT certify the coroutine — and this machine is Task-based, not a Unity coroutine: no StartCoroutine/StopCoroutine mention exists anywhere in the file (grep: 0 matches), so nothing in this file shows how, or whether, the machine is ever driven.",
  "callers_visible": "None in this file: it contains only RTATasksUtils and its nested machines.",
  "what_it_does_not_show": "No MoveNext behavior beyond the empty stub, no state values, no yield order, no completion/error/cancel behavior, no Dispose/Current/Reset bodies, no evidence that any code in the game ever runs this machine."
 },
 "libil2cpp_readonly_checks": {
  "file": "il2cpp_in/libil2cpp.so", "sha256": "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728", "bytes": 74680624, "status": "200 on main (read-only; downloaded, inspected, then removed from the work area)",
  "elf_segments": "RX segment vaddr 0x1914d6c..0x3f95d80, file offset 0x1910d6c, delta 0x4000 (program headers read from the file).",
  "prologue_check": "12 of the 13 unidentified targets decode as AArch64 function entries or GOT trampolines at vaddr-0x4000; 0x1914dc0 does not (see below).",
  "undecodable_region": "Bytes at 0x1914dc0 (file offset 0x1910dc0, 64 bytes starting b32213e27aa841577323def377f273f88453594bc0444d663b3df47b7402412d019cfc5b035973f3a4712189ceb3efcc7051352ff2c0a71316261980d9fb96b4) do not disassemble as AArch64. The whole prefix 0x1914d6c..0x1922000 of the RX segment yields 0-4 instructions per 256 bytes, while 0x1922000 onward yields 64/64. No claim is made about what the region is; only that the call target is statically undecodable.",
  "rela_plt_resolved": [
   {"trampoline": "0x3f939e0", "got_slot": "0x422fa08", "symbol": "__cxa_begin_catch", "symbol_value": "0x1c35150"},
   {"trampoline": "0x3f939f0", "got_slot": "0x422fa10", "symbol": "__cxa_end_catch", "symbol_value": "0x1c351ec"},
   {"trampoline": "0x3f93aa0", "got_slot": "0x422fa68", "symbol": "__cxa_allocate_exception", "symbol_value": "0x1c34f5c"},
   {"trampoline": "0x3f93ab0", "got_slot": "0x422fa70", "symbol": "__cxa_throw", "symbol_value": "0x1c35018"}
  ],
  "rela_plt_note": "All four GOT slots statically contain 0x3f939a0 (the lazy resolver); the symbol names come from .rela.plt (R_AARCH64_JUMP_SLOT, type 1026) in the same file. No .dynsym entry matches any of the 13 unidentified targets (2465 entries checked).",
  "jump_table_entries": "0x1b886fc first word is b #0x1bc8270; 0x1b88dac first word is b #0x1bc3df0. They are dispatch entries, not function entries; their ultimate targets were not resolved."
 },
 "divergences": [
  {"id": "D1", "correction": "The spec's external_inputs_missing says libil2cpp.so is '404 on main' at out/recon/il2cpp/libil2cpp.so. That path IS 404, but the file is present on main at il2cpp_in/libil2cpp.so (commit d59ef7f3, 200, 74,680,624 bytes, SHA b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728, verified by download in this run). The spec's path is outdated; the absence claim for the old path is correct.", "evidence": "raw.githubusercontent GET il2cpp_in/libil2cpp.so 200; GET out/recon/il2cpp/libil2cpp.so 404."},
  {"id": "D2", "correction": "docs/AVATAR_WORLD_MASTER_PLAN.md downloaded from main has SHA de0a67c31a9ccd41954990d8d438d69e49244ec7654374be706a2748a634f9ff (57,766 bytes), not the queue input_ref SHA 7c2bd4dbb3a3e29c12e347cfd66e232996a25ae36303de2e33d29d8cfd70611f. The file changed on main after the queue snapshot (or main drifted past HEAD 5b583264). It is context only and was not relied on for any verdict claim.", "evidence": "Downloaded file SHA vs tasks_main.json input_refs."},
  {"id": "D3", "note": "Not a divergence: the .bin disassembles to 303 instructions while the census lists 283 reachable. The 20 extra instructions are all unreachable 'b #0x2235fd8' stubs with no incoming census edge (see disassembly_crosscheck). Reachable sets match exactly (283/283)."}
 ],
 "unknowns": [
  {"evidence": "Census calls: 13 distinct BL targets (18 sites) carry empty metadata_targets; the same addresses carry empty metadata_targets in the sibling censuses 02001419 (SHA ce261b91...) and 0200141a (SHA 49c9c919...).", "id": "U1", "unknown": "Identities of the 13 unidentified BL targets (0x1914dc0, 0x1c4d150, 0x23e299c, 0x23e3838, 0x2fda800, 0x2fc0e34, 0x2fc0e64, 0x3077750, 0x3077980 and the 4 __cxa trampolines now resolved by .rela.plt — the last 4 are resolved, the other 9 are not). Only their call positions and prologue shapes are measured; no name, no behavior, no proof they are not game code.", "what_would_resolve_it": "metadata_methods.jsonl + global-metadata.dat (both 404 on main, user PC/Drive only) mapping those vaddrs to MethodDefs, or a decompiler/index run against libil2cpp.so with the metadata."},
  {"evidence": "BL 0x1914dc0 at site 0x2236094 (last instruction of the shared handler region); bytes at file offset 0x1910dc0 do not disassemble as AArch64; RX prefix 0x1914d6c..0x1922000 yields 0-4 instructions per 256 bytes vs 64/64 from 0x1922000.", "id": "U2", "unknown": "What the call to 0x1914dc0 does — its target bytes are statically undecodable, so neither its behavior nor its classification (game code or not) can be established statically.", "what_would_resolve_it": "Runtime observation of the original code path, or recovery of the region's decoding (if it is packed/encrypted code, the unpacking step). Out of scope for this static child."},
  {"evidence": "Owner .cs contains only RTATasksUtils; 0 StartCoroutine matches; WaitUntilAsync body empty in Cpp2IL; no caller of WaitUntilAsync visible in any file consulted in this run.", "id": "U3", "unknown": "Entry/drive — who calls WaitUntilAsync, with which predicates, on what timing, and whether anything in the game (as opposed to the QA/RTA harness) ever drives this machine. The start function alone does not certify it.", "what_would_resolve_it": "Call-site resolution for WaitUntilAsync across the codebase plus runtime observation; out of scope for this static child."},
  {"evidence": "Machine fields predicate (Func<Boolean>, line 55) and predicateAsync (Func<Task`1<Boolean>>, line 56) are caller-supplied; MoveNext invokes them only through the CheckPredicates display class and delegate dispatch shapes.", "id": "U4", "unknown": "Callback targets, side effects, exceptions and reentrancy of the caller-supplied predicates. Whether a predicate reads game state or triggers game behavior is unmodeled.", "what_would_resolve_it": "Resolve the concrete delegates passed at the WaitUntilAsync call sites (U3) and observe their targets."},
  {"evidence": "Census: complete_body_proven=false, exception_edges_recovered=false; inspection window ends at the next metadata start (0x2236098), an inspection bound, not body-extent proof.", "id": "U5", "unknown": "Full exception regions and complete method bodies for MoveNext; exception behavior on the predicate/delay/awaiter paths beyond the measured __cxa calls.", "what_would_resolve_it": "Exception tables / non-contiguous body regions from global-metadata.dat + libil2cpp.so (metadata absent locally)."},
  {"evidence": "0x1b886e8 (lazy init), 0x1b88694 (write barrier), 0x1b88970 (allocation), 0x1b88980 (null/failure), 0x1b8885c (exception path), 0x1b886fc / 0x1b88dac (jump-table entries) are called from MoveNext; all lie outside the managed MethodDef range; only call sites and return-normal assumption are measured.", "id": "U6", "unknown": "IL2CPP runtime helper internals — exact semantics of the 7 helper addresses, including whether any can throw, return abnormally, or touch game state.", "what_would_resolve_it": "A non-managed runtime/codegen address index, or a narrow-range disassembly of libil2cpp.so at those addresses with the metadata."},
  {"evidence": "No .bin or window in this run for .ctor, Dispose, get_Current, Reset or SetStateMachine of <WaitUntilAsync>d__1; no factory/start-function window disassembled.", "id": "U7", "unknown": "Internal structure of the .ctor, Dispose, Current getters, Reset and SetStateMachine beyond the empty Cpp2IL stubs; whether Dispose cancels or clears anything.", "what_would_resolve_it": "Narrow-range disassembly of libil2cpp.so at the sibling method vaddrs (requires metadata_methods.jsonl to locate them)."},
  {"evidence": "Queue record (tasks_main.json rev 2210): this child lists T022, T023, T024, T025 as dependencies; no T022–T025 record was examined in this run. Parent acceptance lists T024 and T025 as blockers.", "id": "U8", "unknown": "Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut. The exclusion review is likewise incomplete: it documents the recorded exclusion and the checks that closed, it does not prove the exclusion hides nothing.", "what_would_resolve_it": "Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish (especially the unidentified callees U1/U2 and any scheduler semantics)."},
  {"evidence": "t026_acceptance.json equivalent context (parent T026): 449 children, 458 events, 1147 closure candidates (from the reconciliation record); this record covers exactly one machine.", "id": "U9", "unknown": "Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.", "what_would_resolve_it": "Per-child verdicts for the remaining 448 machines plus the discovery round for events/closures (parent T026 scope, not this child)."}
 ],
 "acceptance_gate_assessment": {
  "assessment": "NOT MET — and not claimable from the evidence in this run. The parent acceptance requires entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. This record measures MoveNext's bytes and flow shape only; it does not certify any lifecycle behavior, and the exclusion review itself is incomplete (hidden_dependency_proof NOT PROVEN). The documented acceptance for this child is VERDICT ONLY: the exclusion as recorded, the checks that closed, the checks that did not, and the explicit unknowns. This record is NOT a lifecycle contract and does NOT certify the machine.",
  "documented_acceptance": "exclusion verdict only (recorded exclusion + checks + unknowns); child stays pending",
  "parent_acceptance": "For required lifecycle certification: entry and all states/yields, completion/error/cancel/Dispose/Current/Reset, memory/callback/dependency effects and temporal boundaries explained with pinned bytes and independent review. For an excluded candidate, review only the existing scope exclusion and prove no required dependency is hidden; do not fabricate a semantic lifecycle contract.",
  "start_function_note": "The start function alone does NOT certify the coroutine. WaitUntilAsync() (lines 76-77) carries the [AsyncStateMachine] attribute in Cpp2IL, but its body is empty, no factory/ctor/wrapper bytes were disassembled in this run, and no StartCoroutine call exists anywhere in the owner file — the machine is Task-based, and no drive evidence exists at all."
 },
 "evidence_provenance": [
  {"bytes": 62445, "file": "out/recon/t026-flow-census/0200141b.json", "note": "Flow census: status bounded_flow_only, 283 reachable instructions, 1212-byte MoveNext window, 58 calls, 306 edges. SHA re-verified in this run.", "sha256": CENSUS_SHA},
  {"bytes": 1212, "file": "out/recon/t026-flow-census/0200141b.bin", "note": "MoveNext window 0x2235bdc..0x2236098; disassembled in this run with capstone 5.0.7; SHA matches inspection.sha256.", "sha256": BIN_SHA},
  {"bytes": 2681, "file": "out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATasksUtils.cs", "note": "Owner .cs: namespace PWC.QA.RTA; RTATasksUtils; <WaitUntilAsync>d__1 lines 51-70; WaitUntilAsync() lines 76-77; 0 StartCoroutine matches. SHA re-verified in this run.", "sha256": CS_SHA},
  {"bytes": 8909, "file": "docs/RECON_COROUTINES.md", "note": "Line 28 documents the QA/automation exclusion (PWC.QA.*, RTA* excluded from reimplementation). SHA matches the queue input_ref (763bf4e8...).", "sha256": "763bf4e8a7c53206938917675756795b13e5d321fd659909ab63fbeee5253653"},
  {"bytes": 57766, "file": "docs/AVATAR_WORLD_MASTER_PLAN.md", "note": "Context only; grep found no WaitUntilAsync/RTATasksUtils mention. Downloaded SHA de0a67c3... differs from the queue input_ref SHA 7c2bd4db... (see D2).", "sha256": "de0a67c31a9ccd41954990d8d438d69e49244ec7654374be706a2748a634f9ff"},
  {"bytes": 33460, "file": "out/recon/t026-flow-census/02001419.json", "note": "Sibling census (CheckPredicates machine): same unidentified BL targets with empty metadata_targets; cross-check only, not this child's evidence.", "sha256": "ce261b9135b050f65e57c25f995d067ccd0323fed9127abdf31280d798e95e4b"},
  {"bytes": 60216, "file": "out/recon/t026-flow-census/0200141a.json", "note": "Sibling census (SafeDelayAsync machine): same unidentified BL targets with empty metadata_targets; cross-check only.", "sha256": "49c9c91982ea7ca72be287e29a665ba75ecdbe9a8d667a338225b6aefcebc283"},
  {"bytes": 74680624, "file": "il2cpp_in/libil2cpp.so", "note": "Read-only checks in this run: ELF program headers (RX segment delta 0x4000), prologue bytes at the 13 unidentified targets, .rela.plt resolution of the 4 __cxa trampolines, .dynsym value scan (2465 entries, 0 hits). Downloaded, inspected, then removed from the work area; SHA matches the pinned value.", "sha256": "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728"},
  {"file": "batch-20-24/tasks_main.json (queue rev 2210)", "note": "Child record: state pending, dependencies T022/T023/T024/T025, 0 attempts, lease=null, review=null, scope.reason 'Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.' Read-only in this run.", "sha256": "c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd"},
  {"file": "batch-20-24/specs_batch-24.json", "note": "Child spec: id, title, acceptance, allowed_paths (out/recon/tasks/T026/STATE_MACHINE/0200141b/**), outputs (result.json), evidence pointers (flow census SHA + owner .cs path), external_inputs_missing (3 il2cpp files; libil2cpp.so path outdated — see D1), batch=24."},
  {"file": "batch-20-24/BASE_NOTE.md", "note": "Base note: main HEAD 5b583264, tasks.json rev 2210, PR #204 still open; libil2cpp.so now in repo at il2cpp_in/."},
  {"file": "pilot-results/020013cf/result.json + notes.md + claim.json; pilot-results/02000278/result.json + notes.md", "note": "FORMAT MODEL ONLY: verdict/exclusion-review structure (020013cf) and disassembly cross-check structure (02000278). No content copied."}
 ],
 "external_inputs_absent": [
  {"path": "out/recon/il2cpp/global-metadata.dat", "sha256": "1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6", "status": "404 on main — user PC/Drive only; NOT present locally; NOT depended on"},
  {"path": "out/recon/il2cpp/metadata_methods.jsonl", "sha256": "7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb", "status": "404 on main — user PC/Drive only; NOT present locally; NOT depended on"},
  {"path": "out/recon/tasks/T032/coroutines.jsonl", "sha256": "cd2f04fb27ca363c6543cba4867b63eb77d5c19df405cce37f2718d9eb4e2601", "status": "Listed as an input_ref of this child in the queue; NOT consulted in this run; NOT depended on"},
  {"path": "reports/recon/loading_fade_contract.json", "sha256": "7101aaff91c018fae1f576e7745b22f3c611c53f2e9d25d90a0beba8b785cf0b", "status": "Listed as an input_ref of this child in the queue; NOT consulted in this run; NOT depended on"}
 ],
 "external_inputs_present_correction": {"path": "il2cpp_in/libil2cpp.so", "sha256": "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728", "status": "200 on main — PRESENT (see D1); used read-only in this run. The spec's path out/recon/il2cpp/libil2cpp.so is 404."},
 "review_gate": {"note": "No independent review exists for this record. The queue record for this child has attempts=[], review=null. This record is the worker output awaiting independent review; it does not close the child.", "required": "Independent review before done (child acceptance + parent acceptance).", "status": "NOT YET DONE in this run — this record is a partial exclusion verdict awaiting independent review; the child stays pending."},
 "claim": {"claimed_locally": "2026-12-12", "github_modified": False, "queue_modified": False, "scope": "local-only exclusion verdict; no GitHub write, no queue modification, no clone, no repo code executed", "worker": "batch-24-child-1-of-5"},
 "queue_modified": False
}
import os
os.makedirs("/home/hatch/workspace/avtrwolrdcraft-t026/batch-20-24/batch-24/0200141b", exist_ok=True)
json.dump(result, open("/home/hatch/workspace/avtrwolrdcraft-t026/batch-20-24/batch-24/0200141b/result.json","w"), indent=1, ensure_ascii=False)
print("written result.json, calls:", len(calls))
# verify json loads and gate checks
r=json.load(open("/home/hatch/workspace/avtrwolrdcraft-t026/batch-20-24/batch-24/0200141b/result.json"))
print("verdict:", r["verdict"], "proof:", r["scope_exclusion_reviewed"]["hidden_dependency_proof"])
print("calls:", len(r["calls"]), "unknowns:", len(r["unknowns"]))
