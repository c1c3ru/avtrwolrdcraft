#!/usr/bin/env python3
"""Compare Spine atlas page sizes with the PNG IHDR dimensions (T018).

Reads only the PNG signature and the first chunk (IHDR, CRC checked) of each
page referenced by a renderable atlas. Pixels are never decoded, so this does
not prove UVs, colour, transparency, runtime loading or visual parity.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
import zlib

from reconcile_client_media import RESOURCES, SPINE, git, safe_resource
from reconcile_spine_atlas_pages import ROOT, page_names, read_blobs

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
LFS_POINTER = b"version https://git-lfs.github.com/spec/"
BLOCK_SPLIT = r"\r?\n[ \t]*\r?\n(?:[ \t]*\r?\n)*"


def page_sizes(raw):
    """Return [(page, width, height)] using the same fail-closed header check."""
    names = page_names(raw)
    blocks = re.split(BLOCK_SPLIT, raw.decode("utf-8-sig").strip())
    result = []
    for name, block in zip(names, blocks):
        width, height = (int(v.strip()) for v in block.splitlines()[1].split(":", 1)[1].split(","))
        result.append((name, width, height))
    return result


def ihdr(raw):
    """Return (width, height, bit_depth, colour_type) or raise ValueError."""
    if raw.startswith(LFS_POINTER):
        raise ValueError("git-lfs pointer, not PNG bytes")
    if not raw.startswith(PNG_SIGNATURE):
        raise ValueError("missing PNG signature")
    if len(raw) < 33:
        raise ValueError("truncated before IHDR end")
    length, kind = struct.unpack(">I4s", raw[8:16])
    if kind != b"IHDR" or length != 13:
        raise ValueError(f"first chunk is not a 13-byte IHDR: {kind!r}/{length}")
    data = raw[16:29]
    (crc,) = struct.unpack(">I", raw[29:33])
    if zlib.crc32(kind + data) != crc:
        raise ValueError("IHDR CRC mismatch")
    width, height, depth, colour = struct.unpack(">IIBB", data[:10])
    if width == 0 or height == 0:
        raise ValueError("zero IHDR dimension")
    return width, height, depth, colour


def is_pot(n):
    return n > 0 and n & (n - 1) == 0


def pot_bracket(n):
    """The power-of-two values directly at or around n (floor and ceil)."""
    low = 1 << (n.bit_length() - 1)
    return {low} if low == n else {low, low << 1}


def classify(declared, png):
    """Describe how the PNG size relates to the declared page size.

    Labels describe arithmetic only; they do not say which tool resized the
    texture or whether the runtime renders it correctly.
    """
    (dw, dh), (pw, ph) = declared, png
    if (pw, ph) == (dw, dh):
        return "exact"
    if (pw, ph) == (1, 1):
        return "one_by_one"
    if is_pot(pw) and is_pot(ph):
        if pw in pot_bracket(dw) and ph in pot_bracket(dh):
            return "power_of_two_bracket"
        return "power_of_two_other"
    return "other"


CLASSES = ("exact", "one_by_one", "power_of_two_bracket", "power_of_two_other", "other")


def audit(index, atlases, pngs):
    counts = Counter()
    mismatches, unreadable, unparsed = [], [], []
    formats = Counter()
    classes = Counter()
    one_by_one_folders = Counter()
    atlas_hashes, png_hashes = {}, {}
    for row in index["skeletons"]:
        if not row["renderable"]:
            continue
        counts["renderable_atlas_rows"] += 1
        folder = row["folder"]
        if not safe_resource(folder) or "/" in folder or "\n" in folder or "\r" in folder:
            raise ValueError(f"invalid folder: {folder!r}")
        parent = ROOT + folder + "/"
        atlas = parent + folder + ".atlas.txt"
        if atlas not in atlases:
            unparsed.append({"folder": folder, "reason": "missing atlas"})
            continue
        atlas_hashes[atlas] = sha256(atlases[atlas]).hexdigest()
        try:
            pages = page_sizes(atlases[atlas])
        except (ValueError, IndexError) as exc:
            unparsed.append({"folder": folder, "reason": str(exc)})
            continue
        counts["parsed_atlas_rows"] += 1
        for name, width, height in pages:
            counts["page_declarations"] += 1
            path = parent + name
            info = {"folder": folder, "page": name, "declared": [width, height]}
            if path not in pngs:
                counts["missing_png"] += 1
                unreadable.append({**info, "reason": "missing PNG blob"})
                continue
            raw = pngs[path]
            png_hashes[path] = sha256(raw).hexdigest()
            try:
                real_w, real_h, depth, colour = ihdr(raw)
            except ValueError as exc:
                counts["unreadable_png"] += 1
                unreadable.append({**info, "reason": str(exc)})
                continue
            formats[f"bit_depth_{depth}_colour_type_{colour}"] += 1
            kind = classify((width, height), (real_w, real_h))
            classes[kind] += 1
            if kind == "exact":
                counts["dimension_match"] += 1
            else:
                counts["dimension_mismatch"] += 1
                if kind == "one_by_one":
                    one_by_one_folders[folder] += 1
                else:
                    mismatches.append({**info, "png": [real_w, real_h], "class": kind})
    keys = ("renderable_atlas_rows", "parsed_atlas_rows", "page_declarations",
            "dimension_match", "dimension_mismatch", "unreadable_png", "missing_png")
    return {
        "counts": {key: counts[key] for key in keys},
        "classes": {key: classes[key] for key in CLASSES},
        "one_by_one_pages_by_folder": dict(sorted(one_by_one_folders.items())),
        "ihdr_formats": dict(sorted(formats.items())),
        "atlas_blobs_sha256_manifest": sha256(
            json.dumps(atlas_hashes, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
        "png_blobs_sha256_manifest": sha256(
            json.dumps(png_hashes, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
        "mismatches": mismatches,
        "unreadable": unreadable,
        "unparsed": unparsed,
    }


def build(repo, ref):
    commit = git(repo, "rev-parse", "--verify", ref + "^{commit}").decode().strip()
    files = [p for p in git(repo, "ls-tree", "-rz", "--name-only", commit, "--", ROOT)
             .decode().split("\0") if p]
    raw = git(repo, "show", f"{commit}:{RESOURCES}{SPINE}")
    atlases = read_blobs(repo, commit, sorted(p for p in files if p.endswith(".atlas.txt")))
    pngs = read_blobs(repo, commit, sorted(p for p in files if p.lower().endswith(".png")))
    return {
        "schema_version": 1, "scope": "static_png_ihdr_vs_declared_atlas_page_size",
        "index_sha256": sha256(raw).hexdigest(), **audit(json.loads(raw), atlases, pngs)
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
                raise ValueError("T018 PNG dimension report is stale")
        else:
            args.output.write_text(report, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"T018 PNG dimensions: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
