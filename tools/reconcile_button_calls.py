#!/usr/bin/env python3
"""Index serialized Button.onClick declarations, without inferring runtime listeners."""
import argparse
from collections import Counter, defaultdict
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys

SOURCE = "out/mb/UnityEngine.UI.Button.jsonl.gz"


def classify(call):
    if not isinstance(call, dict):
        return "unresolved_declaration"
    target = call.get("m_Target")
    method = call.get("m_MethodName")
    if (not isinstance(target, dict) or type(target.get("m_FileID")) is not int
            or type(target.get("m_PathID")) is not int or not target["m_PathID"]
            or not isinstance(method, str) or not method.strip()):
        return "unresolved_declaration"
    state = call.get("m_CallState")
    if type(state) is not int or state not in (0, 1, 2):
        return "unresolved_declaration"
    return "disabled_declaration" if state == 0 else "named_target_reference"


def inventory(rows):
    seen, callbacks, methods = set(), Counter(), Counter()
    by_file = defaultdict(Counter)
    exceptions = []
    for row in rows:
        identity = (row["_file"], row["_path_id"])
        if (not isinstance(identity[0], str) or not identity[0]
                or type(identity[1]) is not int or not identity[1] or identity in seen):
            raise ValueError(f"invalid or duplicate Button identity: {identity!r}")
        seen.add(identity)
        event = row.get("m_OnClick")
        persistent = event.get("m_PersistentCalls") if isinstance(event, dict) else None
        calls = persistent.get("m_Calls") if isinstance(persistent, dict) else None
        if not isinstance(calls, list):
            status = "unknown_event_shape"
        elif not calls:
            status = "no_persistent_calls"
        else:
            status = "has_persistent_calls"
            for index, call in enumerate(calls):
                category = classify(call)
                callbacks[category] += 1
                if category == "named_target_reference":
                    methods[call["m_MethodName"]] += 1
                else:
                    exceptions.append({"file": identity[0], "path_id": str(identity[1]),
                                       "call_index": index, "classification": category})
        by_file[identity[0]][status] += 1
    totals = Counter()
    for counts in by_file.values():
        totals.update(counts)
    return {
        "button_rows": len(seen), "serialized_files": len(by_file),
        "buttons_by_status": dict(totals), "calls_by_status": dict(callbacks),
        "method_name_occurrences": dict(methods),
        "files": {path: dict(counts) for path, counts in by_file.items()},
        "call_exceptions": sorted(exceptions, key=lambda x: (x["file"], int(x["path_id"]),
                                                             x["call_index"])),
    }


def build(source):
    raw = source.read_bytes()
    result = inventory(json.loads(line) for line in gzip.decompress(raw).splitlines() if line.strip())
    if not result["button_rows"]:
        raise ValueError("empty Button dump")
    return {
        "schema_version": 1, "scope": "static_unity_ui_button_dump_onclick_only",
        "source": SOURCE, "source_sha256": sha256(raw).hexdigest(), **result,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path(SOURCE))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    try:
        text = json.dumps(build(args.source), indent=2, sort_keys=True, ensure_ascii=False) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != text:
                raise ValueError("T016 Button report is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, EOFError) as exc:
        print(f"T016: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
