#!/usr/bin/env python3
"""Describe unresolved persistent button calls without assigning a runtime handler."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path

from reconcile_button_calls import SOURCE, classify

TOOLTIPS = "out/mb/Game.Store.StoreTooltipButton.jsonl.gz"
BASELINE = "reports/recon/t016_button_calls.json"


def pointer(value):
    if (not isinstance(value, dict) or type(value.get("m_FileID")) is not int
            or type(value.get("m_PathID")) is not int):
        return None
    return {"file_id": value["m_FileID"], "path_id": str(value["m_PathID"])}


def index(rows):
    result = {}
    for row in rows:
        key = row["_file"], str(row["_path_id"])
        if key in result:
            raise ValueError(f"duplicate file-local identity: {key}")
        result[key] = row
    return result


def describe(exceptions, buttons, tooltips):
    rows = []
    for entry in exceptions:
        if entry["classification"] != "unresolved_declaration":
            continue
        file, button_id = entry["file"], entry["path_id"]
        button = buttons[file, button_id]
        call = button["m_OnClick"]["m_PersistentCalls"]["m_Calls"][entry["call_index"]]
        if classify(call) != entry["classification"]:
            raise ValueError("button classification differs from T016")
        fields = call if isinstance(call, dict) else {}
        method = fields.get("m_MethodName")
        target = pointer(fields.get("m_Target"))
        game_object = pointer(button.get("m_GameObject"))
        state = fields.get("m_CallState")
        reasons = []
        if target is None:
            reasons.append("invalid_target")
        elif target["path_id"] == "0":
            reasons.append("null_target")
        if not isinstance(method, str) or not method.strip():
            reasons.append("missing_method")
        if type(state) is not int or state not in (0, 1, 2):
            reasons.append("invalid_call_state")
        evidence = None
        if target and target["file_id"] == 0 and target["path_id"] != "0":
            tooltip = tooltips.get((file, target["path_id"]))
            if tooltip:
                owner = pointer(tooltip.get("m_GameObject"))
                evidence = {
                    "kind": "tooltip_component_in_dump",
                    "owner": owner,
                    "same_game_object": owner == game_object and owner is not None
                    and owner["file_id"] == 0 and owner["path_id"] != "0",
                    "bubble": pointer(tooltip.get("_bubble")),
                }
            elif target == game_object:
                evidence = {"kind": "button_own_game_object_reference"}
        rows.append({
            **entry, "reasons": reasons, "method": method, "target": target,
            "button_game_object": game_object, "call_state": state,
            "recorded_target_type": fields.get("m_TargetAssemblyTypeName"),
            "target_evidence": evidence,
        })
    return rows


def read_dump(raw):
    return index(json.loads(line) for line in gzip.decompress(raw).splitlines() if line.strip())


def build(buttons, tooltips, baseline):
    source, tooltip_data, report = (p.read_bytes() for p in (buttons, tooltips, baseline))
    snapshot = json.loads(report)
    source_hash = sha256(source).hexdigest()
    if snapshot["source_sha256"] != source_hash:
        raise ValueError("Button dump does not match T016")
    rows = describe(snapshot["call_exceptions"], read_dump(source), read_dump(tooltip_data))
    if len(rows) != snapshot["calls_by_status"].get("unresolved_declaration", 0):
        raise ValueError("exception count differs from T016")
    return {
        "schema_version": 1,
        "scope": "static_dump_unresolved_persistent_calls_only",
        "input_sha256": {SOURCE: source_hash, TOOLTIPS: sha256(tooltip_data).hexdigest(),
                         BASELINE: sha256(report).hexdigest()},
        "rows": rows,
        "by_reason": dict(Counter(reason for row in rows for reason in row["reasons"])),
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--buttons", type=Path, default=Path(SOURCE))
    p.add_argument("--tooltips", type=Path, default=Path(TOOLTIPS))
    p.add_argument("--baseline", type=Path, default=Path(BASELINE))
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    try:
        output = json.dumps(build(args.buttons, args.tooltips, args.baseline),
                            indent=2, sort_keys=True, ensure_ascii=False) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != output:
                raise ValueError("T016 exception report is stale")
        else:
            args.output.write_text(output, encoding="utf-8")
    except (OSError, ValueError, TypeError, KeyError, IndexError, EOFError) as exc:
        p.exit(1, f"T016: {exc}\n")


if __name__ == "__main__":
    main()
