#!/usr/bin/env python3
"""Pinned static analysis of LevelManager.OnBeforeSceneLoadStage2."""
import hashlib
import json
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parents[6]
sys.path.insert(0, str(ROOT / "tools"))
import recon_navigation as nav
import recon_t025_generics as registration
from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN

TASK = ROOT / "out/recon/tasks/T025/HANDLER/0000849b"
START = 0x2313E64
TOKEN = "0x0600849c"
OWNER = "PWC.Level.LevelManager"
NATIVE_SHA = "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728"
META_SHA = "1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6"
INPUTS = {
    "reports/recon/scene_subscribers.json": "e1654deafc615dfeed02e1d047d0f154f06e0a58a1a1b1c0c104cb78fbb3d38e",
    "out/recon/tasks/T025/METHOD/8e708ca7d06e0b52/stage_candidate_analysis.json": "efe164be13ed7519a95b9fcef309e6a4bdeb9687fbf49bda0954a41c929d7088",
    "out/recon/il2cpp/metadata_methods.jsonl": "7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb",
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def validate_local_effect(words, field):
    require(words == [0x52800028, 0x3900E808, 0xD65F03C0], "instruction sequence mismatch")
    require(field["token"] == "0x400aad7" and field["field_type"] == "System.Boolean"
            and field["instance_offset"] == 0x3A, "backing field identity/type/offset mismatch")
    return True


def analyze():
    binary = (ROOT / "out/recon/il2cpp/libil2cpp.so").read_bytes()
    metadata_bytes = (ROOT / "out/recon/il2cpp/global-metadata.dat").read_bytes()
    require(sha(binary) == NATIVE_SHA, "native hash mismatch")
    require(sha(metadata_bytes) == META_SHA, "metadata hash mismatch")
    for relative, expected in INPUTS.items():
        require(sha((ROOT / relative).read_bytes()) == expected, f"input hash mismatch: {relative}")

    elf, meta = nav.Elf(binary), nav.Metadata(metadata_bytes)
    nav.verify_pair(binary, metadata_bytes)
    methods_path = ROOT / "out/recon/il2cpp/metadata_methods.jsonl"
    rows = [json.loads(line) for line in methods_path.read_text().splitlines()]
    selected = [r for r in rows if r.get("token") == TOKEN and r.get("declaring_type") == OWNER
                and r.get("name") == "OnBeforeSceneLoadStage2"]
    require(len(selected) == 1 and int(selected[0]["vaddr"], 16) == START
            and selected[0]["parameter_count"] == 0, "MethodDef identity mismatch")
    ordered_starts = sorted((int(r["vaddr"], 16), r) for r in rows if r.get("vaddr"))
    stop = next(address for address, _ in ordered_starts if address > START)
    next_row = next(row for address, row in ordered_starts if address == stop)
    require(stop - START == 12, "unexpected metadata inspection-window size")
    raw = binary[elf.offset(START, stop - START):elf.offset(START, stop - START) + stop - START]
    md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
    decoded = [{"address": hex(ins.address), "word": hex(int.from_bytes(ins.bytes, "little")),
                "mnemonic": ins.mnemonic, "operands": ins.op_str}
               for ins in md.disasm(raw, START)]
    words = [int(i["word"], 16) for i in decoded]

    # Join the store's object offset to a raw FieldDef and registered native
    # fieldOffsets entry; Cpp2IL names are used only as corroborating labels.
    registration_data = registration.verify(elf, meta)
    type_rows = meta.tables["types"]
    level_types = [t for t in meta.types if t["namespace"] == "PWC.Level" and t["name"] == "LevelManager"]
    require(len(level_types) == 1, "LevelManager TypeDef mismatch")
    type_index = level_types[0]["index"]
    type_raw = struct.unpack_from("<16I8H2I", metadata_bytes,
                                  type_rows["offset"] + type_index * type_rows["stride"])
    field_start, field_size = struct.unpack_from("<II", metadata_bytes, 96)
    require(type_raw[18] <= 0xFFFF and field_size % 12 == 0, "FieldDef table bounds invalid")
    fields = []
    for local in range(type_raw[18]):
        index = type_raw[8] + local
        require(index < field_size // 12, "FieldDef index outside metadata")
        field = struct.unpack_from("<3I", metadata_bytes, field_start + index * 12)
        name = meta.string(field[0])
        if name == "<IsAboutToLoadScene>k__BackingField":
            offsets = registration_data["tables"]["field_offsets"]
            offsets_base = int(offsets["vaddr"], 16)
            per_type = elf.pointer(offsets_base + 8 * type_index)
            offset = struct.unpack_from("<i", elf.data, elf.offset(per_type + 4 * local, 4))[0]
            type_ptr = elf.pointer(int(registration_data["tables"]["types"]["vaddr"], 16) + 8 * field[1])
            type_data, type_bits = struct.unpack_from("<QI", elf.data, elf.offset(type_ptr, 12))
            fields.append({"name": name, "token": hex(field[2]), "field_type_index": field[1],
                           "field_type": meta.types[type_data]["namespace"] + "." + meta.types[type_data]["name"],
                           "instance_offset": offset, "native_offset_array": hex(per_type),
                           "native_field_offsets_table_sha256": offsets["sha256"],
                           "type_attributes": hex(type_bits)})
    require(len(fields) == 1, "backing field missing or ambiguous")
    validate_local_effect(words, fields[0])
    require((decoded[1]["word"], decoded[1]["operands"]) == ("0x3900e808", "w8, [x0, #0x3a]"),
            "store does not target the joined bool field")

    window = {"start": hex(START), "exclusive_stop": hex(stop), "bytes": len(raw),
              "sha256": sha(raw), "stop_method": {k: next_row.get(k) for k in
                  ("image", "declaring_type", "name", "token", "vaddr")},
              "limit": "Next MethodDef bounds this inspection slice only; complete/noncontiguous body and exception regions are not proven."}
    contract = {
        "schema_version": 1,
        "task_id": "T025/HANDLER/0000849b",
        "classification": "STATIC_candidate_not_runtime_observed",
        "native_sha256": sha(binary), "metadata_sha256": sha(metadata_bytes),
        "method": {**selected[0], "window": window, "reachable_normal_instructions_in_window": decoded},
        "field_write": {**fields[0], "value_written": True,
                         "basis": "MOV W8,#1 followed by STRB W8,[X0,#0x3a]; raw FieldDef and native fieldOffsets join identify the backing Boolean."},
        "candidate_contract": ["On normal entry, store Boolean true into this.<IsAboutToLoadScene>k__BackingField at instance offset 0x3a, then return."],
        "observable_local_effects": [{"kind": "instance_field_write", "field_token": fields[0]["token"],
                                       "offset": "0x3a", "value": True, "instruction": "0x2313e68"}],
        "direct_calls": [], "indirect_calls": [],
        "cfg": {"edges": [{"from": "0x2313e64", "to": "0x2313e68", "kind": "fallthrough"},
                           {"from": "0x2313e68", "to": "0x2313e6c", "kind": "fallthrough"},
                           {"from": "0x2313e6c", "to": None, "kind": "return"}],
                "assumptions": ["Normal return only; managed/runtime exception and callback scheduling behavior are outside this local CFG."]},
        "unknowns": [
            "The metadata-bounded 12-byte slice is not proof of complete/noncontiguous body or exception-region extents.",
            "The flag's readers, reset path, lifetime and downstream behavior are not recovered by this handler-only task.",
            "Static registration does not observe runtime subscription, callback order, invocation or execution of the store.",
        ],
        "game_executed": False, "runtime_observed": False, "semantic_certification": False,
    }
    control = {"method": contract["method"], "cfg": contract["cfg"],
               "body_extent_proven": False, "exception_regions_recovered": False,
               "field_write": contract["field_write"]}
    result = {"task_id": contract["task_id"], "status": "partial", "semantic_completion": False,
              "method_body_fully_bounded": False, "contract": "out/recon/tasks/T025/HANDLER/0000849b/method-contract.json",
              "control_flow": "out/recon/tasks/T025/HANDLER/0000849b/control-flow.json",
              "unknowns": "out/recon/tasks/T025/HANDLER/0000849b/unknowns.jsonl",
              "summary": "Callback stores true to the Boolean IsAboutToLoadScene backing field at +0x3a and returns; no direct or indirect calls occur in the inspected 12-byte candidate window.",
              "verification": {"pinned_inputs": "passed", "method_identity": "passed",
                               "raw_fielddef_and_native_offset_join": "passed",
                               "normal_local_instruction_sequence": "passed",
                               "runtime_or_device": False},
              "next_action": "Review the field read/reset lifecycle and certify complete body/exception coverage; keep this child partial until independent review."}
    TASK.mkdir(parents=True, exist_ok=True)
    (TASK / "method-contract.json").write_text(json.dumps(contract, ensure_ascii=False, indent=2) + "\n")
    (TASK / "control-flow.json").write_text(json.dumps(control, ensure_ascii=False, indent=2) + "\n")
    (TASK / "unknowns.jsonl").write_text("".join(json.dumps({"question": q}, ensure_ascii=False) + "\n" for q in contract["unknowns"]))
    (TASK / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"task": contract["task_id"], "window": window,
                      "field": contract["field_write"], "instructions": decoded}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    analyze()
