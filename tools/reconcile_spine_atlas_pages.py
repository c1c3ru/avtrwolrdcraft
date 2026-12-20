#!/usr/bin/env python3
"""Audit PNG page declarations in the tracked T018 Spine atlas text corpus."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

from reconcile_client_media import RESOURCES, SPINE, git, safe_resource

ROOT = RESOURCES + "Spine/"


def page_names(raw):
    """Parse blank-separated page blocks of the observed atlas format.

    Fail closed for an unrecognized header; do not treat region names as pages.
    This is not a general Spine parser or an animation loader.
    """
    text = raw.decode("utf-8-sig").strip()
    if not text:
        raise ValueError("empty atlas")
    pages = []
    for block in re.split(r"\r?\n[ \t]*\r?\n(?:[ \t]*\r?\n)*", text):
        lines = block.splitlines()
        name = lines[0].strip()
        if (not safe_resource(name) or "/" in name
                or not name.lower().endswith(".png")
                or len(lines) < 2
                or not re.fullmatch(r"size:\s*[1-9][0-9]*\s*,\s*[1-9][0-9]*", lines[1].strip())):
            raise ValueError(f"unrecognized page header: {name!r}")
        pages.append(name)
    return pages


def audit(index, atlases, files):
    rows = index["skeletons"]
    findings = defaultdict(list)
    png_by_folder = defaultdict(set)
    for p in files:
        if p.startswith(ROOT) and p.lower().endswith(".png"):
            parent, name = p.rsplit("/", 1)
            png_by_folder[parent].add(name)
    declared = matched = parsed = 0
    digest_rows = {}
    for row in rows:
        if not row["renderable"]:
            continue
        folder = row["folder"]
        if not safe_resource(folder) or "/" in folder or "\n" in folder or "\r" in folder:
            raise ValueError(f"invalid folder: {folder!r}")
        parent = ROOT + folder
        atlas = parent + "/" + folder + ".atlas.txt"
        if atlas not in atlases:
            findings["missing_atlas"].append(folder)
            continue
        raw = atlases[atlas]
        digest_rows[atlas] = sha256(raw).hexdigest()
        try:
            names = page_names(raw)
        except ValueError as exc:
            findings["unparsed_atlas"].append({"folder": folder, "reason": str(exc)})
            continue
        parsed += 1
        declared += len(names)
        count = Counter(names)
        png = png_by_folder[parent]
        matched += sum(n in png for n in names)
        if len(names) != row["pages"]:
            findings["index_count_mismatch"].append(
                {"folder": folder, "index": row["pages"], "atlas": len(names)})
        for name, n in sorted(count.items()):
            if n > 1:
                findings["duplicate_page"].append({"folder": folder, "page": name, "count": n})
            if name not in png:
                findings["missing_page"].append(
                    {"folder": folder, "page": name,
                     "case_candidates": sorted(p for p in png if p.casefold() == name.casefold())})
        for name in sorted(png - count.keys()):
            findings["unreferenced_png"].append({"folder": folder, "page": name})
    return {
        "renderable_rows": sum(bool(r["renderable"]) for r in rows),
        "parsed_atlas_rows": parsed,
        "index_renderable_pages": sum(r["pages"] for r in rows if r["renderable"]),
        "atlas_page_declarations": declared,
        "exact_png_path_matches": matched,
        "atlas_blobs_sha256_manifest": sha256(
            json.dumps(digest_rows, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
        "findings": dict(findings),
    }


def read_blobs(repo, commit, paths):
    # Batch read Git blobs from one pinned tree, independent of worktree changes.
    data = subprocess.check_output(
        ["git", "-C", str(repo), "cat-file", "--batch"],
        input="".join(f"{commit}:{p}\n" for p in paths).encode())
    stream = BytesIO(data)
    result = {}
    for path in paths:
        header = stream.readline().split()
        if len(header) != 3 or header[1] != b"blob":
            raise ValueError(f"expected blob for {path}")
        n = int(header[2])
        raw = stream.read(n)
        if len(raw) != n or stream.read(1) != b"\n":
            raise ValueError(f"truncated blob for {path}")
        result[path] = raw
    if stream.read(1):
        raise ValueError("unexpected trailing batch output")
    return result


def build(repo, ref):
    commit = git(repo, "rev-parse", "--verify", ref + "^{commit}").decode().strip()
    files = set(git(repo, "ls-tree", "-rz", "--name-only", commit, "--", ROOT).decode().split("\0"))
    index_raw = git(repo, "show", f"{commit}:{RESOURCES}{SPINE}")
    atlases = read_blobs(repo, commit, sorted(p for p in files if p.endswith(".atlas.txt")))
    return {
        "schema_version": 1,
        "scope": "static_client_spine_atlas_page_paths_only",
        "index_sha256": sha256(index_raw).hexdigest(),
        **audit(json.loads(index_raw), atlases, files),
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
                raise ValueError("T018 atlas page report is stale")
        else:
            args.output.write_text(report, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"T018 atlas: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
