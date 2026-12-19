#!/usr/bin/env python3
"""Host-only width probe with the original label font and serialized rectangles."""
import argparse
from collections import Counter, defaultdict
import gzip
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path

from PIL import ImageFont, __version__ as pillow_version
import UnityPy
from UnityPy.enums import ClassIDType

from reconcile_afc_locale_tables import RESOURCE_SHA256, RESOURCE_SIZE, locale_table
from reconcile_apk_members import digest
from verify_afc_pt_editorial_triage import COMPARISON, TRIAGE, verify

DUMPS = {
    "afc": "out/mb/PazuCore.PazuCoreAddressables.AFC.AFCLocalizedText.jsonl.gz",
    "text": "out/mb/UnityEngine.UI.Text.jsonl.gz",
}
KEY = "percentOff"
SAMPLES = (10, 50, 100)
COMPACT = "###%\nDESC."


def render_samples(template):
    if template.count("###%") != 1 or not template.startswith("###%\n") or template.count("\n") != 1:
        raise ValueError("expected one leading percentage token and exactly two lines")
    return {str(n): template.replace("###", str(n), 1).splitlines() for n in SAMPLES}


def local_owner(row):
    p = row["m_GameObject"]
    if p["m_FileID"] != 0 or not p["m_PathID"]:
        raise ValueError("unexpected external or null GameObject")
    return row["_file"], p["m_PathID"]


def measure(original, candidate, compact, font, widths):
    results = {}
    for label, template in (("original", original), ("proposed", candidate), ("compact", compact)):
        samples = {key: [round(font.getlength(line), 2) for line in lines]
                   for key, lines in render_samples(template).items()}
        max_width = max(width for sample in samples.values() for width in sample)
        results[label] = {"sample_widths": samples, "max_width": max_width,
                          "serialized_rects_exceeded": (sum(count for width, count in widths.items() if max_width > width)
                                                        if widths else None)}
    return results


def width_from_serialized_anchors(objects, path_id, seen=frozenset()):
    if path_id in seen:
        raise ValueError("cycle in RectTransform ancestry")
    reader = objects.get(path_id)
    if reader is None or reader.type != ClassIDType.RectTransform:
        return None
    rect = reader.read()
    fraction = rect.m_AnchorMax.x - rect.m_AnchorMin.x
    delta = rect.m_SizeDelta.x
    if fraction == 0:
        width = delta
    else:
        parent = rect.m_Father
        if parent is None or parent.m_FileID != 0 or not parent.m_PathID:
            return None
        parent_width = width_from_serialized_anchors(objects, parent.m_PathID, seen | {path_id})
        if parent_width is None:
            return None
        width = delta + fraction * parent_width
    return float(width) if width > 0 else None


def read_layout(parsed, owner):
    game_object = parsed.objects[owner]
    if game_object.type != ClassIDType.GameObject:
        raise ValueError("label owner is not a GameObject")
    rect_ids = []
    for pair in game_object.read().m_Component:
        ptr = pair.component if hasattr(pair, "component") else pair[1]
        reader = parsed.objects.get(ptr.m_PathID) if ptr.m_FileID == 0 else None
        if reader is not None and reader.type == ClassIDType.RectTransform:
            rect_ids.append(ptr.m_PathID)
    if len(rect_ids) != 1:
        raise ValueError("label does not have a unique local RectTransform")
    return width_from_serialized_anchors(parsed.objects, rect_ids[0])


def read_dump(root, name, hashes):
    path = DUMPS[name]
    raw = (root / path).read_bytes()
    hashes[path] = sha256(raw).hexdigest()
    return (json.loads(line) for line in gzip.decompress(raw).splitlines() if line.strip())


def build(root, resources):
    raw_report = (root / COMPARISON).read_bytes()
    report = json.loads(raw_report)
    triage_data = (root / TRIAGE).read_bytes()
    triage = json.loads(triage_data)
    verify(raw_report, triage)
    proposed = triage["proposed_pt"][KEY]
    with resources.open("rb") as f:
        if f.seek(0, 2) != RESOURCE_SIZE:
            raise ValueError("resources.assets size differs from T017")
        f.seek(0)
        if digest(f)[1] != RESOURCE_SHA256:
            raise ValueError("resources.assets hash differs from T017")
    env = UnityPy.load(str(resources))
    parsed, = env.files.values()
    pt = report["locales"]["pt"]
    asset = parsed.objects[int(pt["path_id"])].read()
    data = asset.m_Script.encode("utf-8", "surrogateescape")
    if sha256(data).hexdigest() != pt["table_sha256"]:
        raise ValueError("pt table differs from T019")
    original = locale_table("pt", data)[KEY]
    hashes = {}
    wanted = [local_owner(row) for row in read_dump(root, "afc", hashes) if row.get("_key") == KEY]
    if not wanted or len(set(wanted)) != len(wanted) or any(path != "resources.assets" for path, _ in wanted):
        raise ValueError("discount label origin differs")
    wanted_set = set(wanted)
    text_by_owner = defaultdict(list)
    for row in read_dump(root, "text", hashes):
        pointer = row.get("m_GameObject") or {}
        if pointer.get("m_FileID") != 0 or not pointer.get("m_PathID"):
            continue
        owner = local_owner(row)
        if owner in wanted_set:
            text_by_owner[owner].append(row)
    font_settings = []
    stored_templates = Counter()
    widths = Counter()
    variable_width = 0
    for owner in wanted:
        text, = text_by_owner[owner]
        font_settings.append(text["m_FontData"])
        stored_templates[text["m_Text"]] += 1
        width = read_layout(parsed, owner[1])
        if width is None:
            variable_width += 1
        else:
            widths[width] += 1
    settings = font_settings[0]
    if any(s != settings for s in font_settings) or settings["m_Font"]["m_FileID"] != 0:
        raise ValueError("labels do not share one local font and setting set")
    font_id = settings["m_Font"]["m_PathID"]
    font_reader = parsed.objects[font_id]
    if font_reader.type != ClassIDType.Font:
        raise ValueError("label font target is not Font")
    font_data = bytes(font_reader.read().m_FontData)
    font = ImageFont.truetype(BytesIO(font_data), settings["m_FontSize"])
    return {
        "schema_version": 1, "scope": "host_only_freetype_width_probe_not_unity_rendering",
        "resources_sha256": RESOURCE_SHA256, "triage_sha256": sha256(triage_data).hexdigest(),
        "dump_sha256": hashes, "instances": len(wanted), "pillow_version": pillow_version,
        "serialized_widths": dict(sorted(widths.items())), "unresolved_serialized_widths": variable_width,
        "font_id": str(font_id), "font_name": font.getname(), "font_sha256": sha256(font_data).hexdigest(),
        "size": settings["m_FontSize"], "best_fit": settings["m_BestFit"],
        "horizontal_overflow": settings["m_HorizontalOverflow"],
        "stored_template_counts": dict(stored_templates),
        "results": measure(original, proposed, COMPACT, font, widths),
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path("."))
    p.add_argument("--resources", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    try:
        text = json.dumps(build(args.root, args.resources), indent=2, sort_keys=True) + "\n"
        if args.check:
            if args.output.read_text(encoding="utf-8") != text:
                raise ValueError("discount width probe is stale")
        else:
            args.output.write_text(text, encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, EOFError) as exc:
        p.exit(1, f"T019: {exc}\n")


if __name__ == "__main__":
    main()
