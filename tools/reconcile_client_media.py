#!/usr/bin/env python3
"""Check tracked Unity Resources against the audio and Spine indexes (T018)."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys

ASSETS = "client/AvatarWorldClient/Assets"
RESOURCES = ASSETS + "/Resources/"
AUDIO = "Sound/sound-registry.json"
SPINE = "Spine/spine-index.json"
AUDIO_EXTENSIONS = (".ogg", ".flac", ".wav", ".mp3", ".aif", ".aiff")
VIDEO_EXTENSIONS = {".mp4", ".m4v", ".mov", ".webm", ".avi", ".mpg", ".mpeg", ".ogv", ".asf", ".wmv", ".vp8"}


def safe_resource(value):
    return (isinstance(value, str) and value and not value.startswith("/")
            and "\\" not in value and all(p not in ("", ".", "..") for p in value.split("/")))


def audit(audio, spine, files):
    audio_rows = audio["entries"]
    spine_rows = spine["skeletons"]
    scoped = {p[len(RESOURCES):] for p in files if p.startswith(RESOURCES)}
    png_counts = Counter(str(PurePosixPath(p).parent) for p in scoped if p.lower().endswith(".png"))
    issues = defaultdict(list)
    for i, row in enumerate(audio_rows):
        path = row["resourcePath"]
        if not safe_resource(path):
            issues["invalid_path"].append(i)
            continue
        candidates = [path + suffix for suffix in AUDIO_EXTENSIONS if path + suffix in scoped]
        if len(candidates) != 1:
            issues["audio_missing" if not candidates else "audio_ambiguous"].append(path)
    for i, row in enumerate(spine_rows):
        folder = row["folder"]
        if not safe_resource(folder) or "/" in folder:
            issues["invalid_spine_folder"].append(i)
            continue
        root = "Spine/" + folder
        if f"{root}/{folder}.skel.bytes" not in scoped:
            issues["spine_missing_skeleton"].append(folder)
        if row["renderable"]:
            if f"{root}/{folder}.atlas.txt" not in scoped:
                issues["spine_missing_atlas"].append(folder)
            actual = png_counts[root]
            if actual != row["pages"]:
                issues["spine_png_count_differs"].append(
                    {"folder": folder, "declared": row["pages"], "tracked_png": actual})
    return {
        "audio_rows": len(audio_rows),
        "spine_rows": len(spine_rows),
        "spine_renderable_rows": sum(bool(row["renderable"]) for row in spine_rows),
        "spine_declared_pages": sum(row["pages"] for row in spine_rows),
        "video_paths_by_extension": sorted(p for p in files
                                          if PurePosixPath(p).suffix.lower() in VIDEO_EXTENSIONS),
        "findings": dict(issues),
    }


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def build(root, ref):
    commit = git(root, "rev-parse", "--verify", ref + "^{commit}").decode().strip()
    files = git(root, "ls-tree", "-rz", "--name-only", commit, "--", ASSETS).decode().split("\0")
    blobs = {p: git(root, "show", f"{commit}:{RESOURCES}{p}") for p in (AUDIO, SPINE)}
    return {
        "schema_version": 1, "scope": "static_client_media_paths_only",
        "index_sha256": {p: sha256(raw).hexdigest() for p, raw in blobs.items()},
        **audit(json.loads(blobs[AUDIO]), json.loads(blobs[SPINE]), files),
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
                raise ValueError("T018 media report is stale")
        else:
            args.output.write_text(report, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"T018: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
