#!/usr/bin/env python3
"""Measure visual parity against repeated original captures; never approve a scenario."""
from __future__ import annotations

import argparse
import hashlib
import io
import itertools
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image


def rectangle(value, width, height):
    if not isinstance(value, list) or len(value) != 4 or any(type(v) is not int for v in value):
        raise ValueError("rectangles require [left, top, right, bottom] integer coordinates")
    x0, y0, x1, y1 = value
    if not (0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height):
        raise ValueError(f"rectangle {value} is outside the capture")
    return np.s_[y0:y1, x0:x1]


def required_text(obj, key):
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"missing or invalid {key}")
    return value


def read_capture(capture, directory):
    context = {key: required_text(capture, key) for key in ("device", "state", "build")}
    path = required_text(capture, "image")
    with (directory / path).open("rb") as source:
        # Identify the opened file, not just its pathname (hardlinks are aliases).
        stat = os.fstat(source.fileno())
        file_identity = (stat.st_dev, stat.st_ino)
        data = source.read()
    with Image.open(io.BytesIO(data)) as im:
        if im.format != "PNG" or im.mode != "RGB":
            raise ValueError(f"{path}: expected an RGB PNG capture")
        pixels = np.asarray(im, dtype=np.float64) / 255.0
    context.update(image=path, sha256=hashlib.sha256(data).hexdigest())
    return context, pixels, file_identity


def required_hex(obj, key, length):
    value = required_text(obj, key)
    if re.fullmatch(rf"[0-9a-fA-F]{{{length}}}", value) is None:
        raise ValueError(f"{key} must be {length} hexadecimal characters")
    return value.lower()


def verify_provenance(manifest, originals, client, directory):
    """Verify file digests and consistency of declared capture metadata."""
    capture_specs = [*manifest["originals"], manifest["client"]]
    captures = [entry for entry, _, _ in [*originals, client]]
    for spec, entry in zip(capture_specs, captures):
        if required_hex(spec, "image_sha256", 64) != entry["sha256"]:
            raise ValueError(f"{entry['image']}: image_sha256 mismatch")
        entry.update(
            session_id=required_text(spec, "session_id").strip(),
            display_profile=required_text(spec, "display_profile"),
            apk_sha256=required_hex(spec, "apk_sha256", 64),
        )
    if len({entry["session_id"] for entry in captures}) != len(captures):
        raise ValueError("captures must declare distinct session_id values")
    if len({entry["display_profile"] for entry in captures}) != 1:
        raise ValueError("captures must use the same display_profile")
    if len({entry["apk_sha256"] for entry in captures[:-1]}) != 1:
        raise ValueError("calibration captures must use the same original APK digest")
    client_spec = manifest["client"]
    client_info = captures[-1]
    client_info["source_commit"] = required_hex(client_spec, "source_commit", 40)
    apk = required_text(client_spec, "apk")
    digest = hashlib.sha256()
    with (directory / apk).open("rb") as archive:
        for chunk in iter(lambda: archive.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != client_info["apk_sha256"]:
        raise ValueError("client APK digest mismatch")
    if client_info["apk_sha256"] == captures[0]["apk_sha256"]:
        raise ValueError("client APK digest must differ from original")
    client_info["apk"] = apk


def luma(rgb):
    return rgb @ np.array([0.299, 0.587, 0.114])


def masked_ssim(a, b, include):
    """Pixel-weighted mean of population SSIM scores over aligned 8×8 luma tiles."""
    total = 0.0
    count = 0
    for y in range(0, a.shape[0], 8):
        for x in range(0, a.shape[1], 8):
            tile = np.s_[y:y + 8, x:x + 8]
            keep = include[tile]
            p, q = a[tile][keep], b[tile][keep]
            if not p.size:
                continue
            mp, mq = p.mean(), q.mean()
            dp, dq = p - mp, q - mq
            c1, c2 = 0.01 ** 2, 0.03 ** 2
            score = ((2 * mp * mq + c1) * (2 * np.mean(dp * dq) + c2)
                     / ((mp * mp + mq * mq + c1) * (np.mean(dp * dp + dq * dq) + c2)))
            total += float(score) * p.size
            count += p.size
    return max(-1.0, min(1.0, total / count))


def perceptual_hash(gray, include):
    """63 low-frequency DCT bits (DC excluded), masked pixels set to neutral gray."""
    resized = Image.fromarray(np.where(include, gray, 0.5).astype(np.float32)).resize(
        (32, 32), Image.Resampling.LANCZOS
    )
    basis = np.cos(np.pi * np.arange(8)[:, None] * (np.arange(32) + 0.5) / 32)
    coefficients = (basis @ np.asarray(resized) @ basis.T).ravel()[1:]
    return coefficients > np.median(coefficients) + 1e-10


def measure(left, right, regions, included):
    scores = {}
    for name, roi in regions.items():
        keep = included[roi]
        if not keep.any():
            raise ValueError(f"region {name} is fully masked")
        a, b = left[roi], right[roi]
        diff = np.abs(a - b)[keep]
        ga, gb = luma(a), luma(b)
        scores[name] = {
            "included_pixels": int(keep.sum()),
            "ssim_luma": masked_ssim(ga, gb, keep),
            "changed_pixel_fraction": float(np.any(diff > 0, axis=1).mean()),
            "rgb_mean_absolute_error": float(diff.mean()),
            "phash_hamming": int(np.count_nonzero(perceptual_hash(ga, keep) != perceptual_hash(gb, keep))),
        }
    return scores


def compare(manifest, directory, *, require_provenance=False):
    version = manifest.get("schema_version", 1)
    if type(version) is not int or version not in (1, 2):
        raise ValueError("unsupported manifest schema_version")
    if require_provenance and version != 2:
        raise ValueError("--require-provenance requires manifest schema_version 2")
    scenario = required_text(manifest, "scenario")
    originals = [read_capture(entry, directory) for entry in manifest["originals"]]
    if len(originals) < 2 or len({entry[2] for entry in originals}) != len(originals):
        raise ValueError("at least two separately recorded original captures are required")
    client = read_capture(manifest["client"], directory)
    reference, reference_pixels, _ = originals[0]
    if client[2] in {entry[2] for entry in originals}:
        raise ValueError("client and original captures must be recorded separately")
    for entry, pixels, _ in [*originals, client]:
        if pixels.shape != reference_pixels.shape or any(
            entry[k] != reference[k] for k in ("device", "state")
        ):
            raise ValueError("captures must use the same resolution, device and scenario state")
    if any(entry["build"] != reference["build"] for entry, _, _ in originals):
        raise ValueError("calibration captures must use the same original build")
    if version == 2:
        verify_provenance(manifest, originals, client, directory)
    height, width = reference_pixels.shape[:2]
    masks = manifest.get("masks", [])
    included = np.ones((height, width), dtype=bool)
    for mask in masks:
        required_text(mask, "reason")
        included[rectangle(mask["rect"], width, height)] = False
    declared_regions = manifest.get("regions", {})
    if "full" in declared_regions:
        raise ValueError("region name 'full' is reserved")
    regions = {"full": np.s_[:, :], **{
        name: rectangle(rect, width, height) for name, rect in declared_regions.items()
    }}

    def pair(left, right):
        return {"left": left[0]["image"], "right": right[0]["image"],
                "regions": measure(left[1], right[1], regions, included)}

    calibration = [pair(a, b) for a, b in itertools.combinations(originals, 2)]
    comparison = [pair(original, client) for original in originals]
    return {
        "schema_version": version, "scenario": scenario, "width": width, "height": height,
        "originals": [entry for entry, _, _ in originals], "client": client[0],
        "masks": masks, "regions": declared_regions,
        "original_vs_original": calibration, "original_vs_client": comparison,
        "observed_noise": {name: {
            "lowest_ssim_luma": min(row["regions"][name]["ssim_luma"] for row in calibration),
            "highest_changed_pixel_fraction": max(row["regions"][name]["changed_pixel_fraction"] for row in calibration),
            "highest_rgb_mean_absolute_error": max(row["regions"][name]["rgb_mean_absolute_error"] for row in calibration),
            "highest_phash_hamming": max(row["regions"][name]["phash_hamming"] for row in calibration),
        } for name in regions},
        "status": "measurement_only",
    }


def publish_report(path, payload):
    """Expose only a complete report, without replacing any existing name."""
    staged = None
    try:
        # The staging file is on the destination filesystem. Flush it before
        # the no-replacement hard link, including late buffered write errors.
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=".parity-report-", suffix=".tmp",
                                         delete=False) as output:
            staged = Path(output.name)
            output.write(payload)
            output.flush()
            os.fsync(output.fileno())
        os.link(staged, path)
    finally:
        if staged is not None:
            try:
                staged.unlink(missing_ok=True)
            except OSError as exc:
                # A cleanup failure must not mask the original error, or
                # turn a successfully published complete report into failure.
                print(f"warning: could not remove report staging file {staged}: {exc}", file=sys.stderr)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--out", required=True, type=Path, help="new report file; never overwrites")
    parser.add_argument("--require-provenance", action="store_true",
                        help="reject legacy manifests without capture provenance")
    args = parser.parse_args(argv)
    try:
        raw_manifest = args.manifest.read_bytes()
        report = compare(json.loads(raw_manifest), args.manifest.parent,
                         require_provenance=args.require_provenance)
        report["manifest_sha256"] = hashlib.sha256(raw_manifest).hexdigest()
        payload = json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
        publish_report(args.out, payload)
    except FileExistsError:
        parser.exit(2, f"visual comparison not produced: output already exists: {args.out}\n")
    except (KeyError, OSError, ValueError, TypeError, AttributeError) as exc:
        parser.exit(2, f"visual comparison not produced: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
