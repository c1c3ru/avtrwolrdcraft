"""Validate the statically recovered OnStepContact subscriber evidence."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[6]
sys.path.insert(0, str(ROOT / "tools"))
import recon_navigation as nav
EXPECTED = {
    "PWC.Level.LevelAnimal.add_OnStepContact": {
        "Game.Level.ContextualAnimation.LevelCASnowSurfaceCatHandler.OnAddedToTarget",
        "Game.Level.ContextualAnimation.LevelCASnowSurfaceDogHandler.OnAddedToTarget",
        "Game.Level.ContextualAnimation.LevelCASnowSurfaceHorseHandler.OnAddedToTarget",
    },
    "PWC.Level.LevelAnimal.remove_OnStepContact": {
        "Game.Level.ContextualAnimation.LevelCASnowSurfaceCatHandler.OnRemovedFromTarget",
        "Game.Level.ContextualAnimation.LevelCASnowSurfaceDogHandler.OnRemovedFromTarget",
        "Game.Level.ContextualAnimation.LevelCASnowSurfaceHorseHandler.OnRemovedFromTarget",
    },
    "PWC.Level.LevelCharacterAnimator.add_OnStepContact": {
        "Game.Level.ContextualAnimation.LevelCASnowSurfaceCharacterHandler.OnAddedToTarget",
    },
    "PWC.Level.LevelCharacterAnimator.remove_OnStepContact": {
        "Game.Level.ContextualAnimation.LevelCASnowSurfaceCharacterHandler.OnRemovedFromTarget",
    },
    "PWC.Level.LevelToddler.add_OnStepContact": {
        "Game.Level.ContextualAnimation.LevelCASnowSurfaceToddlerHandler.OnAddedToTarget",
    },
    "PWC.Level.LevelToddler.remove_OnStepContact": {
        "Game.Level.ContextualAnimation.LevelCASnowSurfaceToddlerHandler.OnRemovedFromTarget",
    },
}
HANDLERS = {
    "LevelCASnowSurfaceCatHandler": ("LevelAnimal.add_OnStepContact", "LevelAnimal.remove_OnStepContact", 0x41c1098, 0x41c10a0, 0x1f3b648, 0x1f3b674, 0x1f3b608, 0x1f3b630, 0x1f3b7ac),
    "LevelCASnowSurfaceDogHandler": ("LevelAnimal.add_OnStepContact", "LevelAnimal.remove_OnStepContact", 0x41c69a8, 0x41c69b0, 0x2020c60, 0x2020c8c, 0x2020c20, 0x2020c48, 0x2020dc4),
    "LevelCASnowSurfaceHorseHandler": ("LevelAnimal.add_OnStepContact", "LevelAnimal.remove_OnStepContact", 0x41c6af0, 0x41c6af8, 0x2027934, 0x2027960, 0x20278f4, 0x202791c, 0x2027a98),
    "LevelCASnowSurfaceCharacterHandler": ("LevelCharacterAnimator.add_OnStepContact", "LevelCharacterAnimator.remove_OnStepContact", 0x41c58c0, 0x41c58c8, 0x1ff4864, 0x1ff4894, 0x1ff4820, 0x1ff4848, 0x1ff49d4),
    "LevelCASnowSurfaceToddlerHandler": ("LevelToddler.add_OnStepContact", "LevelToddler.remove_OnStepContact", 0x41c73e0, 0x41c73e8, 0x2043194, 0x20431c0, 0x2043154, 0x204317c, 0x20432f8),
}


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def got_at(lines: list[str], site: int) -> int | None:
    index = next((i for i, line in enumerate(lines) if line.startswith(f"{site:x} ")), None)
    if index is None:
        return None
    load = re.search(r"ldr\s+(x\d+), \[(x\d+)(?:, #(0x[0-9a-f]+))?\]", lines[index])
    if not load or load.group(1) != load.group(2):
        return None
    reg = load.group(2)
    page = None
    for line in reversed(lines[:index]):
        adrp = re.search(rf"adrp\s+{reg}, #(0x[0-9a-f]+)", line)
        if adrp:
            page = int(adrp.group(1), 16)
            break
    return page + int(load.group(3) or "0", 16) if page is not None else None


def main() -> None:
    manifest = json.loads((HERE / "manifest.json").read_text())
    failures = []
    for item in manifest:
        relpath = item["source"] if "source" in item else item["path"]
        path = ROOT / relpath
        if not path.is_file() or sha(path) != item["sha256"]:
            failures.append(f"source hash: {path}")
    callers = json.loads((HERE / "callers.json").read_text())
    for accessor, expected in EXPECTED.items():
        actual = set(callers[accessor]["callers"])
        if actual != expected:
            failures.append(f"direct callers: {accessor}: {sorted(actual)}")
    binary = nav.Elf((ROOT / "out/recon/il2cpp/libil2cpp.so").read_bytes())
    rows = [json.loads(line) for line in (ROOT / "out/recon/il2cpp/assembly_csharp_methods.jsonl").open()]
    by_index = {row["method_definition_index"]: row for row in rows}
    joins = []
    for handler, values in HANDLERS.items():
        add_accessor, remove_accessor, contact_got, pickup_got, contact_site, contact_add, pickup_site, pickup_add, remove_site = values
        for suffix, accessor in (("OnAddedToTarget", add_accessor), ("OnRemovedFromTarget", remove_accessor)):
            path = HERE / f"{handler}.{suffix}.asm.txt"
            text = path.read_text()
            if f"-> {accessor}" not in text:
                failures.append(f"accessor reference absent: {path}: {accessor}")
        try:
            contact_usage = nav.metadata_usage(binary, contact_got)
            pickup_usage = nav.metadata_usage(binary, pickup_got)
            contact = by_index[contact_usage["index"]]
            pickup = by_index[pickup_usage["index"]]
            if (contact_usage["kind"] != 3 or contact["name"] != "OnContact"
                    or contact["declaring_type"].endswith(handler) is False):
                failures.append(f"OnStepContact method usage mismatch: {handler}")
            if (pickup_usage["kind"] != 3 or pickup["name"] != "OnPickup"
                    or pickup["declaring_type"].endswith(handler) is False):
                failures.append(f"OnBeginDrag method usage mismatch: {handler}")
            added = (HERE / f"{handler}.OnAddedToTarget.asm.txt").read_text()
            added_lines = added.splitlines()
            for site, expected_got in ((contact_site, contact_got), (pickup_site, pickup_got)):
                if got_at(added_lines, site) != expected_got:
                    failures.append(f"metadata usage anchor mismatch: {handler} {site:#x} {expected_got:#x}")
            if f"{contact_add:x}" not in added or f"{pickup_add:x}" not in added:
                failures.append(f"event registration site absent: {handler}")
            removed = (HERE / f"{handler}.OnRemovedFromTarget.asm.txt").read_text()
            if f"{remove_site:x}" not in removed:
                failures.append(f"event removal site absent: {handler}")
            joins.append({"handler": contact["declaring_type"],
                          "target_event": "OnStepContact", "target_method": contact,
                          "target_metadata_usage": contact_usage,
                          "target_usage_site": hex(contact_site), "target_registration_site": hex(contact_add),
                          "drag_event": "OnBeginDragAction", "drag_method": pickup,
                          "drag_metadata_usage": pickup_usage,
                          "drag_usage_site": hex(pickup_site), "drag_registration_site": hex(pickup_add),
                          "target_removal_site": hex(remove_site)})
        except (ValueError, KeyError, IndexError) as exc:
            failures.append(f"metadata usage decode failed: {handler}: {exc}")
    if failures:
        raise SystemExit("FAIL: " + "; ".join(failures))
    result = {"schema_version": 1, "native_sha256": hashlib.sha256((ROOT / "out/recon/il2cpp/libil2cpp.so").read_bytes()).hexdigest(),
              "metadata_sha256": hashlib.sha256((ROOT / "out/recon/il2cpp/global-metadata.dat").read_bytes()).hexdigest(),
              "joins": joins,
              "limits": ["Static metadata usage and direct branches identify delegate targets, not runtime invocation counts/order.",
                         "Caller scan covers direct BL/B sites; indirect/reflection/runtime registrations are outside this claim."]}
    (HERE / "step-callback-joins.json").write_text(json.dumps(result, indent=2) + "\n")
    print("PASS: source hashes valid; 5 OnStepContact -> OnContact and OnBeginDragAction -> OnPickup delegate joins verified")


if __name__ == "__main__":
    main()
