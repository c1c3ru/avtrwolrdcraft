#!/usr/bin/env python3
"""Generate only the scene onPhone IDs; appearance is not a contacts source."""
import json
from pathlib import Path
from audit_interior_catalog_completeness import CATALOG, parse_catalog

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "out/recon/interior_npcs.json"
OUTPUT = ROOT / "client/AvatarWorldClient/Assets/Resources/Interiors/phone_contacts.json"
# ScenePhoneContacts.ids is int[] in C#; reject non-representable IDs before export.
MAX_CONTACT_ID = 2**31 - 1


def build(source, catalog_keys):
    missing = set(catalog_keys) - source.keys()
    if missing:
        raise ValueError(f"Missing scene source: {sorted(missing)}")
    scenes = []
    for key in sorted(catalog_keys):
        ids, seen = [], set()
        for avatar in source[key]["avatars"]:
            id_, on_phone = avatar.get("id"), avatar.get("onPhone")
            if type(id_) is not int or not 1 <= id_ <= MAX_CONTACT_ID or type(on_phone) is not bool:
                raise ValueError(f"Invalid ID/onPhone in {key}")
            if on_phone and id_ not in seen:
                seen.add(id_)
                ids.append(id_)
        scenes.append({"key": key, "ids": ids})
    return {"scenes": scenes}


if __name__ == "__main__":
    data = build(json.loads(SOURCE.read_text()), {k for k, _, _ in parse_catalog(CATALOG.read_text())})
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
