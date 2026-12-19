#!/usr/bin/env python3
"""Verify the editorial review partitions one exact AFC pt/en comparison report."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

COMPARISON = Path("reports/recon/t019_afc_pt_comparison.json")
TRIAGE = Path("reports/recon/t019_afc_pt_editorial_triage.json")
CATEGORIES = {"keep", "editorial_context", "translation_candidate"}


def verify(report_bytes, triage):
    if triage["comparison_sha256"] != sha256(report_bytes).hexdigest():
        raise ValueError("triage refers to a different pt/en report")
    report = json.loads(report_bytes)
    source = report["identical_text_keys"]
    if not source or len(set(source)) != len(source):
        raise ValueError("invalid set of identical text keys")
    if set(triage["groups"]) != CATEGORIES:
        raise ValueError("incorrect triage categories")
    groups = triage["groups"]
    listed = Counter(k for items in groups.values() for k in items)
    if listed != Counter(source):
        raise ValueError("each identical key must be classified exactly once")
    proposals = triage["proposed_pt"]
    if set(proposals) != set(groups["translation_candidate"]) or any(
        not isinstance(text, str) or not text.strip() for text in proposals.values()
    ):
        raise ValueError("translation candidates must have one nonblank proposed label each")
    for key, literals in triage.get("required_literals", {}).items():
        if key not in proposals or any(not literal or proposals[key].count(literal) != 1
                                       for literal in literals):
            raise ValueError(f"required literal not preserved exactly once: {key}")
    return {name: len(items) for name, items in groups.items()}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--comparison", type=Path, default=COMPARISON)
    p.add_argument("--triage", type=Path, default=TRIAGE)
    args = p.parse_args()
    try:
        counts = verify(args.comparison.read_bytes(), json.loads(args.triage.read_bytes()))
        print(json.dumps(counts, sort_keys=True))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        p.exit(1, f"T019: {exc}\n")


if __name__ == "__main__":
    main()
