#!/usr/bin/env python3
"""Check Spine region arithmetic against declared atlas page sizes (T018)."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

from reconcile_client_media import RESOURCES, SPINE, git, safe_resource
from reconcile_spine_atlas_pages import ROOT, page_names, read_blobs


def numbers(value, count):
    values = [int(s.strip()) for s in value.split(",")]
    if len(values) != count:
        raise ValueError(f"expected {count} coordinates")
    return values


def fits(x, y, w, h, width, height):
    return x >= 0 and y >= 0 and w > 0 and h > 0 and x+w <= width and y+h <= height


def parse(raw, *, include_trim=False):
    names = page_names(raw)
    blocks = re.split(r"\r?\n[ \t]*\r?\n(?:[ \t]*\r?\n)*", raw.decode("utf-8-sig").strip())
    for page, block in zip(names, blocks):
        lines = block.splitlines()
        groups = [(page, {})]
        for line in lines[1:]:
            line = line.strip()
            if ":" not in line:
                groups.append((line, {}))
                continue
            key, value = line.split(":", 1)
            props = groups[-1][1]
            if key in props:
                raise ValueError(f"duplicate property {key!r} in {groups[-1][0]!r}")
            props[key] = value.strip()
        width, height = numbers(groups[0][1]["size"], 2)
        for name, props in groups[1:]:
            if "bounds" in props and not ({"xy", "size"} & props.keys()):
                x, y, w, h = numbers(props["bounds"], 4)
                layout = "bounds"
            elif "bounds" not in props and {"xy", "size"} <= props.keys():
                x, y = numbers(props["xy"], 2)
                w, h = numbers(props["size"], 2)
                layout = "xy_size"
            else:
                raise ValueError(f"missing or conflicting rectangle: {name!r}")
            rotation = props.get("rotate", "false")
            if rotation not in {"false", "true", "90"}:
                raise ValueError(f"unknown rotation: {rotation!r}")
            direct = fits(x, y, w, h, width, height)
            swapped = fits(x, y, h, w, width, height)
            row = {
                "page": page, "region": name, "layout": layout, "rotation": rotation,
                "rect": [x, y, w, h], "page_size": [width, height],
                "direct_fits": direct, "swapped_fits": swapped,
            }
            if include_trim:
                row["trim_properties"] = {key: props[key] for key in ("orig", "offset", "offsets")
                                          if key in props}
            yield row


def audit(index, atlases):
    counts = Counter()
    rotated = []
    outside = []
    unknown = []
    hashes = {}
    for row in index["skeletons"]:
        if not row["renderable"]:
            continue
        counts["renderable_atlas_rows"] += 1
        folder = row["folder"]
        if not safe_resource(folder) or "/" in folder or "\n" in folder or "\r" in folder:
            raise ValueError(f"invalid folder: {folder!r}")
        path = ROOT + folder + "/" + folder + ".atlas.txt"
        if path not in atlases:
            unknown.append({"folder": folder, "reason": "missing atlas"})
            continue
        raw = atlases[path]
        hashes[path] = sha256(raw).hexdigest()
        try:
            regions = list(parse(raw))
        except (ValueError, KeyError) as exc:
            unknown.append({"folder": folder, "reason": str(exc)})
            continue
        counts["parsed_atlas_rows"] += 1
        for region in regions:
            counts["regions"] += 1
            counts[region["layout"] + "_regions"] += 1
            row_info = {"folder": folder, **region}
            if region["rotation"] == "false":
                counts["unrotated_regions"] += 1
                if region["direct_fits"]:
                    counts["unrotated_inside"] += 1
                else:
                    outside.append(row_info)
            else:
                counts["rotated_regions"] += 1
                rotated.append(row_info)
                if region["swapped_fits"]:
                    counts["rotated_swapped_inside"] += 1
                if region["direct_fits"]:
                    counts["rotated_direct_inside"] += 1
                if not (region["direct_fits"] or region["swapped_fits"]):
                    outside.append(row_info)
    keys = ("renderable_atlas_rows", "parsed_atlas_rows", "regions", "bounds_regions", "xy_size_regions",
            "unrotated_regions", "unrotated_inside", "rotated_regions",
            "rotated_swapped_inside", "rotated_direct_inside")
    return {
        "counts": {key: counts[key] for key in keys},
        "atlas_blobs_sha256_manifest": sha256(
            json.dumps(hashes, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
        "rotated": rotated,
        "outside_both_or_unrotated_outside": outside,
        "unparsed": unknown,
    }


def build(repo, ref):
    commit = git(repo, "rev-parse", "--verify", ref + "^{commit}").decode().strip()
    files = git(repo, "ls-tree", "-rz", "--name-only", commit, "--", ROOT).decode().split("\0")
    raw = git(repo, "show", f"{commit}:{RESOURCES}{SPINE}")
    atlases = read_blobs(repo, commit, sorted(p for p in files if p.endswith(".atlas.txt")))
    return {
        "schema_version": 1, "scope": "static_declared_atlas_rectangle_arithmetic",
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
                raise ValueError("T018 region bounds report is stale")
        else:
            args.output.write_text(report, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"T018 bounds: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
