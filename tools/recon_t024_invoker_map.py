#!/usr/bin/env python3
"""T024/GENERICS/invokers-rgctx rebuilt with its missing deliverable in the
repository (#187).

The record was reopened because `invoker_map.jsonl`, one row per method
definition with its invoker, was never versioned. This rebuilds it from the
pinned libil2cpp.so and global-metadata.dat:

- the 96 Il2CppCodeGenModule structs of CodeRegistration.codeGenModules, each
  joined by name to its metadata image;
- for module method i, `mdi = first method of the image + i`, the native
  pointer `methodPointers[i]` and the invoker `invokerIndices[i]` ->
  `CodeRegistration.invokerPointers[idx]`.

It checks the counts the record gives (96 modules, 120,743 rows, 16,451
invokers with none null or outside an executable segment, 8,264 used by
modules, 9,128 by generic specs, 4 by neither, 241/75,682 in the spec-vs-module
cross-check) and that `methodPointers[i]` equals the address in the pinned
`metadata_methods.jsonl`. Writes `invoker_map.jsonl`, `result_rebuild_187.json`
and `notes_rebuild_187.md`; the record's earlier files stay. The queue is not
changed.
"""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import struct
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t024_generics_identity as gi  # noqa: E402
import recon_t024_il2cpp_tables as tt  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = base.ROOT
OUT = "out/recon/tasks/T024/GENERICS/invokers-rgctx"
METHODS = "out/recon/il2cpp/metadata_methods.jsonl"
IMAGE_SIZE = 40
MODULES = 96
EXPECTED = {"modules_total": 96, "invoker_map_rows": 120743, "invoker_pointers_total": 16451,
            "invoker_pointers_non_executable_or_null": 0, "invoker_used_by_modules_distinct": 8264,
            "invoker_used_by_generic_specs_distinct": 9128, "invoker_used_by_neither": 4,
            "invoker_used_only_by_generic_specs": 8183, "invoker_used_only_by_modules": 7319,
            "crosscheck_spec_invoker_matches_module_invoker": 241,
            "crosscheck_spec_invoker_differs_from_module_invoker": 75682}
UNUSED = [914, 2264, 6830, 8090]
EMPTY_MODULES = ["UnityEngine.dll", "UnityEngine.GridModule.dll", "UnityEngine.SpriteShapeModule.dll",
                 "UnityEngine.TilemapModule.dll"]


def c_string(binary, addr):
    out = b""
    while True:
        chunk = binary.read(addr + len(out), 64)
        end = chunk.find(b"\0")
        if end >= 0:
            return (out + chunk[:end]).decode("utf-8", errors="replace")
        out += chunk


def executable(binary, addr):
    return any(exe and vaddr <= addr < vaddr + size for vaddr, _, size, exe in binary.segs)


def image_ranges(md):
    """image name -> (first method definition index, method count), checking
    that the image's types tile one contiguous method range."""
    off, size = md.tables["images"]
    out = {}
    for k in range(size // IMAGE_SIZE):
        name_index, _, type_start, type_count = struct.unpack_from("<iiii", md.data, off + IMAGE_SIZE * k)
        spans = []
        for t in range(type_start, type_start + type_count):
            row = md.typedef(t)
            if row["method_count"]:
                spans.append((row["method_start"], row["method_count"]))
        spans.sort()
        first = spans[0][0] if spans else None
        total, cursor, tiled = 0, first, True
        for start, count in spans:
            tiled &= start == cursor
            cursor = start + count
            total += count
        out[md.string(name_index)] = {"first": first, "count": total, "tiled": tiled}
    return out


def method_vaddrs(root):
    out = {}
    with open(root / METHODS, encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if r.get("vaddr"):
                out[r["method_definition_index"]] = int(r["vaddr"], 16)
    return out


def build(root):
    for p, h in base.PINNED.items():
        if base.sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    md = tt.Metadata(root / gi.METADATA)
    names = md.type_names()
    binary = base.Binary(root / base.SO)
    reg = tt.Registration(binary, gi.REGISTRATION_COUNTS)
    rel = reg.rel
    code = gi.find_code_registration(binary, rel)
    at = code["genericMethodPointersCount_at"]
    invoker_count = struct.unpack("<Q", binary.read(at + 24, 8))[0]
    module_count = struct.unpack("<Q", binary.read(at + 104, 8))[0]
    modules_ptr = rel.get(at + 112)
    invokers = [rel.get(code["invokerPointers"] + 8 * k, 0) for k in range(invoker_count)]
    images = image_ranges(md)
    vaddrs = method_vaddrs(root)

    rows, module_rows, counts = [], [], collections.Counter()
    module_invoker = {}
    for slot in range(module_count):
        module = rel.get(modules_ptr + 8 * slot)
        name = c_string(binary, rel.get(module))
        n = struct.unpack("<I", binary.read(module + 8, 4))[0]
        pointers = rel.get(module + 16)
        indices_ptr = rel.get(module + 40)
        image = images.get(name)
        indices = np.frombuffer(binary.read(indices_ptr, 4 * n), dtype="<i4") if n else np.zeros(0, "<i4")
        module_rows.append({"slot": slot, "image": name, "methods": n, "image_methods": image and image["count"],
                            "image_tiled": image and image["tiled"]})
        counts["modules_total"] += 1
        counts["modules_matching_image_method_count"] += bool(image and image["count"] == n and image["tiled"])
        counts["modules_without_methods"] += n == 0
        for i in range(n):
            mdi = image["first"] + i
            m = md.method(mdi)
            ptr = rel.get(pointers + 8 * i, 0) if pointers else 0
            idx = int(indices[i])
            inv = invokers[idx] if 0 <= idx < len(invokers) else None
            want = vaddrs.get(mdi)
            counts["method_pointer_null"] += ptr == 0
            if want is not None:
                counts["method_pointer_checked"] += 1
                counts["method_pointer_matches_metadata_methods"] += ptr == want
            counts["invoker_index_out_of_range"] += inv is None
            module_invoker[mdi] = idx
            rows.append({"method_definition_index": mdi, "module": name, "module_method": i,
                         "declaring_type": names[m["declaring_type"]], "method": m["name"],
                         "token": f"{m['token'] & 0xffffffff:#010x}", "method_pointer": hex(ptr) if ptr else None,
                         "invoker_index": idx, "invoker_pointer": hex(inv) if inv else None})
    counts["invoker_map_rows"] = len(rows)
    counts["invoker_pointers_total"] = len(invokers)
    counts["invoker_pointers_non_executable_or_null"] = sum(1 for p in invokers if not p or not executable(binary, p))

    table = reg.metadata["genericMethodTable"]
    gmf = np.frombuffer(binary.read(table["pointer"], 16 * table["count"]), dtype="<i4").reshape(-1, 4)
    specs = reg.method_specs()
    by_modules = set(module_invoker.values())
    by_specs = {int(x) for x in gmf[:, 2]}
    used = by_modules | by_specs
    counts["invoker_used_by_modules_distinct"] = len(by_modules)
    counts["invoker_used_by_generic_specs_distinct"] = len(by_specs)
    neither = sorted(set(range(len(invokers))) - used)
    counts["invoker_used_by_neither"] = len(neither)
    counts["invoker_used_only_by_generic_specs"] = len(by_specs - by_modules)
    counts["invoker_used_only_by_modules"] = len(by_modules - by_specs)
    for spec, _, invoker, _ in gmf.tolist():
        same = module_invoker.get(int(specs[spec][0])) == invoker
        counts["crosscheck_spec_invoker_" + ("matches" if same else "differs_from") + "_module_invoker"] += 1
    empty = sorted(r["image"] for r in module_rows if r["methods"] == 0)
    checks = {"counts_equal_record": {k: [counts.get(k, 0), v] for k, v in EXPECTED.items()},
              "counts_all_equal": all(counts.get(k, 0) == v for k, v in EXPECTED.items()),
              "unused_invokers": [neither, UNUSED, neither == UNUSED],
              "modules_without_methods": [empty, EMPTY_MODULES, empty == sorted(EMPTY_MODULES)],
              "all_modules_match_image": counts["modules_matching_image_method_count"] == module_count,
              "all_method_pointers_match": counts["method_pointer_checked"]
              == counts["method_pointer_matches_metadata_methods"]}
    return rows, dict(counts), checks, code, modules_ptr


def notes(r):
    k, c = r["checks"], r["counts"]
    lines = ["# T024/GENERICS/invokers-rgctx: reconstrução com o mapa de invokers versionado (#187)", "",
             "O registro voltou para pendente porque `invoker_map.jsonl`, uma linha por método com o seu "
             "invoker, nunca foi versionado. Esta reconstrução gera o arquivo a partir do `libil2cpp.so` e do "
             "`global-metadata.dat` fixados (`tools/recon_t024_invoker_map.py`). `modules.jsonl`, "
             "`rgctx_map.jsonl`, `rgctx_ranges.jsonl` e `invoker_usage.json` do registro não mudam.", "",
             "## Contagens", "", "| Contagem | Agora | Registro |", "|---|---:|---:|"]
    for key, (now, rec) in k["counts_equal_record"].items():
        lines.append(f"| {key} | {now} | {rec} |")
    lines += ["", f"Todas iguais: **{'sim' if k['counts_all_equal'] else 'não'}**.", "",
              f"- Invokers sem uso: {k['unused_invokers'][0]} (registro {k['unused_invokers'][1]}).",
              f"- Módulos sem métodos: {', '.join(k['modules_without_methods'][0])}.",
              f"- Módulos cujo número de métodos bate com a imagem e cujos tipos formam um intervalo contínuo: "
              f"{c['modules_matching_image_method_count']} de {c['modules_total']}.",
              f"- `methodPointers[i]` igual ao endereço de `metadata_methods.jsonl`: "
              f"{c['method_pointer_matches_metadata_methods']} de {c['method_pointer_checked']} conferidos; "
              f"ponteiros nulos {c['method_pointer_null']}.", "",
              "## Como", "",
              f"- CodeRegistration achado pelas contagens (genericMethodPointersCount em {r['registration']['code']}); "
              f"codeGenModules em {r['registration']['modules']}.",
              "- Il2CppCodeGenModule: nome em +0, methodPointerCount em +8, methodPointers em +16, "
              "invokerIndices em +40.",
              "- Linha i do módulo → `mdi = primeiro método da imagem + i`; invoker = "
              "`invokerPointers[invokerIndices[i]]`.",
              "- A comparação spec × módulo usa o invoker da linha da tabela de genéricos contra o invoker do "
              "método de definição no módulo: diferir é o esperado, porque o invoker segue a assinatura "
              "instanciada.", "",
              "## Limites", "",
              "Evidência STATIC, `game_executed=false`. A tarefa segue `pending` até revisão independente.", ""]
    return "\n".join(lines)


def files(root):
    rows, counts, checks, code, modules_ptr = build(root)
    out = root / OUT
    text = "".join(json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n" for r in rows)
    result = {"schema_version": 1, "task": "T024/GENERICS/invokers-rgctx", "rebuild": "#187 (deliverable versioned)",
              "counts": counts, "checks": checks,
              "registration": {"code": hex(code["genericMethodPointersCount_at"]), "modules": hex(modules_ptr)},
              "deliverables": {"invoker_map.jsonl": {"rows": len(rows),
                                                     "sha256": hashlib.sha256(text.encode()).hexdigest()}},
              "inputs": {p: gi.sha256(root / p) for p in (base.SO, gi.METADATA, METHODS)},
              "evidence": "STATIC", "game_executed": False, "queue_modified": False,
              "verdict_proposed": "evidence_for_review"}
    return {out / "invoker_map.jsonl": text,
            out / "result_rebuild_187.json": json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
            out / "notes_rebuild_187.md": notes(result)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    out = files(args.root)
    if args.check:
        stale = [str(p) for p, t in out.items() if not p.is_file() or p.read_text(encoding="utf-8") != t]
        print("\n".join(stale), file=sys.stderr)
        return 1 if stale else 0
    for p, t in out.items():
        p.write_text(t, encoding="utf-8")
    result = json.loads(out[args.root / OUT / "result_rebuild_187.json"])
    print(json.dumps({"counts_all_equal": result["checks"]["counts_all_equal"], "checks": result["checks"],
                      "counts": result["counts"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
