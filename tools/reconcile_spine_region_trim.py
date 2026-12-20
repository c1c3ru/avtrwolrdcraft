#!/usr/bin/env python3
"""Check explicit trim metadata against the declared original region size."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

from reconcile_client_media import RESOURCES, SPINE, git, safe_resource
from reconcile_spine_atlas_pages import ROOT, read_blobs
from reconcile_spine_region_bounds import fits, numbers, parse


def check_trim(region):
    props = region["trim_properties"]
    if region["layout"] == "bounds":
        if not props:
            return "not_explicit", None
        if set(props) != {"offsets"}:
            raise ValueError("unexpected trim properties for bounds")
        x, y, ow, oh = numbers(props["offsets"], 4)
    else:
        if set(props) != {"orig", "offset"}:
            raise ValueError("missing or conflicting legacy trim properties")
        x, y = numbers(props["offset"], 2)
        ow, oh = numbers(props["orig"], 2)
    _, _, w, h = region["rect"]
    geometry = {"offset": [x, y], "original_size": [ow, oh]}
    return ("inside" if fits(x, y, w, h, ow, oh) else "outside"), geometry


def audit(index, atlases):
    counts = Counter()
    hashes = {}
    outside = []
    unknown = []
    for subject in index["skeletons"]:
        if not subject["renderable"]:
            continue
        counts["renderable_atlas_rows"] += 1
        folder = subject["folder"]
        if not safe_resource(folder) or "/" in folder or "\n" in folder or "\r" in folder:
            raise ValueError(f"invalid folder: {folder!r}")
        path = ROOT + folder + "/" + folder + ".atlas.txt"
        if path not in atlases:
            unknown.append({"folder": folder, "reason": "missing atlas"})
            continue
        raw = atlases[path]
        hashes[path] = sha256(raw).hexdigest()
        try:
            regions = list(parse(raw, include_trim=True))
        except (ValueError, KeyError) as exc:
            unknown.append({"folder": folder, "reason": str(exc)})
            continue
        counts["parsed_atlas_rows"] += 1
        for region in regions:
            counts["regions"] += 1
            info = {"folder": folder, **region}
            try:
                result, geometry = check_trim(region)
            except ValueError as exc:
                counts["invalid_trim"] += 1
                unknown.append({**info, "reason": str(exc)})
                continue
            counts[result] += 1
            if geometry is not None:
                counts["explicit_trim"] += 1
                counts["explicit_" + region["layout"]] += 1
                if region["rotation"] != "false":
                    counts["explicit_rotated"] += 1
                if result == "outside":
                    outside.append({**info, **geometry})
    keys = ("renderable_atlas_rows", "parsed_atlas_rows", "regions", "explicit_trim",
            "explicit_bounds", "explicit_xy_size", "explicit_rotated", "inside", "outside",
            "not_explicit", "invalid_trim")
    return {
        "counts": {key: counts[key] for key in keys},
        "atlas_blobs_sha256_manifest": sha256(
            json.dumps(hashes, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
        "outside": outside, "unknown": unknown,
    }


def build(repo, ref):
    commit = git(repo, "rev-parse", "--verify", ref + "^{commit}").decode().strip()
    files = git(repo, "ls-tree", "-rz", "--name-only", commit, "--", ROOT).decode().split("\0")
    raw = git(repo, "show", f"{commit}:{RESOURCES}{SPINE}")
    atlases = read_blobs(repo, commit, sorted(p for p in files if p.endswith(".atlas.txt")))
    return {
        "schema_version": 1, "scope": "static_explicit_spine_trim_arithmetic",
        "index_sha256": sha256(raw).hexdigest(), **audit(json.loads(raw), atlases)
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    try:
        report = json.dumps(build(args.repo, args.ref), indent=2, sort_keys=True, ensure_ascii=False) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != report:
                raise ValueError("T018 trim report is stale")
        else:
            args.output.write_text(report, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"T018 trim: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
