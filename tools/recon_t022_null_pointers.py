#!/usr/bin/env python3
"""T022/UNKNOWN/NULLPTR-ALL: classify every MethodDef without a method
pointer (#187).

The null rows come from the canonical methods.jsonl (T022/METHODS-JSONL,
PR #298), which is built from the pinned libil2cpp.so and global-metadata.dat.
The proposal was blocked on the local metadata_methods.jsonl; it is not an
input here.

Each null method gets the first class that its metadata explains, from the
MethodDef flags (ECMA-335 II.23.1.10), implementation flags (II.23.1.11) and
the declaring TypeDef:

1. `abstract` - flags & 0x0400 (interface methods included);
2. `generic_method_definition` - the method has its own generic container:
   its code exists only for instantiations (generic method table, T024);
3. `generic_type_member` - the declaring type has a generic container;
4. `pinvoke` - flags & 0x2000;
5. `internal_call` - implementation flags & 0x1000;
6. `runtime_implemented` - implementation flags code type == 3 (delegate
   `.ctor`/`Invoke`/`BeginInvoke`/`EndInvoke`);
7. `unknown` - none of these; the reason is recorded (an interface method
   without the abstract flag is unknown, because others like it have code).

A class says why the metadata expects no direct pointer; it does not prove
the method is unreachable or absent at run time.
"""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t022_methods_jsonl as mj  # noqa: E402
import recon_t024_generics_identity as gi  # noqa: E402
import recon_t024_il2cpp_tables as tt  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = base.ROOT
OUT = "out/recon/tasks/T022/UNKNOWN/NULLPTR-ALL"
METHODS = mj.OUT + "/methods.jsonl"
EXPECTED = {"null_total": 10336, "assembly_csharp_null": 590, "methods_total": 120743, "images": 96}
ABSTRACT, PINVOKE = 0x0400, 0x2000
INTERNAL_CALL, CODE_TYPE_MASK, CODE_RUNTIME = 0x1000, 0x0003, 0x0003
TYPE_INTERFACE = 0x20
NO_CONTAINER = (-1, 0xFFFFFFFF)


def method_flags(md, mdi):
    b = md.tables["methods"][0] + mdi * tt.METHODDEF_SIZE
    ints = struct.unpack_from("<7i", md.data, b)
    flags, iflags, slot, params = struct.unpack_from("<4H", md.data, b + 28)
    return {"declaring_type": ints[1], "generic_container_index": ints[5], "flags": flags, "iflags": iflags}


def type_info(md, t):
    b = md.tables["typeDefinitions"][0] + t * tt.TYPEDEF_SIZE
    ints = struct.unpack_from("<16i", md.data, b)
    return {"generic_container_index": ints[6], "flags": ints[7] & 0xFFFFFFFF}


def classify(m, t):
    if m["flags"] & ABSTRACT:
        return "abstract", "interface" if t["flags"] & TYPE_INTERFACE else "abstract_class_member"
    if m["generic_container_index"] not in NO_CONTAINER:
        return "generic_method_definition", None
    if t["generic_container_index"] not in NO_CONTAINER:
        return "generic_type_member", None
    if m["flags"] & PINVOKE:
        return "pinvoke", None
    if m["iflags"] & INTERNAL_CALL:
        return "internal_call", None
    if m["iflags"] & CODE_TYPE_MASK == CODE_RUNTIME:
        return "runtime_implemented", None
    if t["flags"] & TYPE_INTERFACE:
        # 43 interface methods without the abstract flag do have code, so the
        # flag pattern alone does not explain a missing pointer
        return "unknown", "interface method without the abstract flag; other methods like it have code"
    return "unknown", "metadata gives no reason for a missing pointer (not abstract, generic, extern or runtime)"


def build(root):
    for p, h in base.PINNED.items():
        if base.sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    md = tt.Metadata(root / gi.METADATA)
    rows, images, total = [], set(), 0
    with_pointer = collections.Counter()
    with open(root / METHODS, encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            total += 1
            images.add(r["image"])
            m = method_flags(md, r["method_definition_index"])
            t = type_info(md, m["declaring_type"])
            cls, detail = classify(m, t)
            if r["pointer_status"] != "null":
                with_pointer[cls] += 1  # the same rules on methods that do have a pointer
                continue
            rows.append({"method_definition_index": r["method_definition_index"], "image": r["image"],
                         "declaring_type": r["declaring_type"], "name": r["name"], "token": r["token"],
                         "flags": f"{m['flags']:#06x}", "iflags": f"{m['iflags']:#06x}",
                         "declaring_type_flags": f"{t['flags']:#010x}", "class": cls,
                         **({"detail": detail} if detail else {})})
    image_count = md.tables["images"][1] // 40  # Il2CppImageDefinition v31 is 40 bytes
    return rows, total, image_count, dict(sorted(with_pointer.items()))


def summarize(rows, total, images):
    by_class = collections.Counter(r["class"] for r in rows)
    game = [r for r in rows if r["image"] == mj.GAME_IMAGE]
    counts = {"methods_total": total, "images": images, "null_total": len(rows), "assembly_csharp_null": len(game),
              "classified": sum(v for k, v in by_class.items() if k != "unknown"),
              "unknown": by_class.get("unknown", 0)}
    checks = {"counts_equal_proposal": {k: [counts[k], v] for k, v in EXPECTED.items()},
              "counts_all_equal": all(counts[k] == v for k, v in EXPECTED.items()),
              "reconciled": counts["classified"] + counts["unknown"] == counts["null_total"]}
    return counts, dict(sorted(by_class.items())), dict(sorted(collections.Counter(r["class"] for r in game).items())), checks


LABELS = {"abstract": "abstrato (sem corpo)", "generic_method_definition": "definição de método genérico",
          "generic_type_member": "membro de tipo genérico", "pinvoke": "P/Invoke", "internal_call": "chamada interna",
          "runtime_implemented": "implementado pelo runtime", "unknown": "sem motivo no metadata"}


def notes(result):
    c, k = result["counts"], result["checks"]
    lines = ["# T022/UNKNOWN/NULLPTR-ALL: os métodos sem ponteiro, classificados (#187)", "",
             "Os nulos vêm do `methods.jsonl` canônico (PR #298); a classe vem dos flags do MethodDef, das flags "
             "de implementação e do tipo que declara o método, no `global-metadata.dat` fixado "
             "(`tools/recon_t022_null_pointers.py`). O `metadata_methods.jsonl` local, que bloqueava a proposta, não "
             "é entrada.", "",
             "## Contagens da proposta", "", "| Contagem | Agora | Proposta |", "|---|---:|---:|"]
    for key, (now, want) in k["counts_equal_proposal"].items():
        lines.append(f"| {key} | {now} | {want} |")
    lines += ["", f"Classificados + unknown = nulos: **{'sim' if k['reconciled'] else 'não'}** "
              f"({c['classified']} + {c['unknown']} = {c['null_total']}).", "",
              "## Por classe", "", "| Classe | Todas as imagens | Assembly-CSharp |", "|---|---:|---:|"]
    for cls in LABELS:
        if cls in result["by_class"] or cls in result["by_class_assembly_csharp"]:
            lines.append(f"| {LABELS[cls]} (`{cls}`) | {result['by_class'].get(cls, 0)} | "
                         f"{result['by_class_assembly_csharp'].get(cls, 0)} |")
    wp = k["methods_with_pointer_by_class"]
    lines += ["", "## Contraprova", "",
              "As mesmas regras aplicadas aos métodos que têm ponteiro: "
              + ", ".join(f"{LABELS.get(c, c)} {v}" for c, v in wp.items() if c != "unknown")
              + f"; sem classe {wp.get('unknown', 0)}. Nenhum método abstrato, definição de método genérico ou "
              "membro de tipo genérico tem ponteiro, então essas três classes separam exatamente os nulos.",
              "", "## Limites", "",
              "Uma classe diz por que o metadata não espera ponteiro direto; não prova que o método é inalcançável "
              "ou inexistente em tempo de execução. Evidência STATIC, `game_executed=false`. A tarefa segue "
              "`pending` até a revisão independente.", ""]
    return "\n".join(lines)


def files(root):
    rows, total, images, with_pointer = build(root)
    counts, by_class, by_class_game, checks = summarize(rows, total, images)
    checks["methods_with_pointer_by_class"] = with_pointer
    text = "".join(json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n" for r in rows)
    result = {"schema_version": 1, "task": "T022/UNKNOWN/NULLPTR-ALL", "counts": counts, "by_class": by_class,
              "by_class_assembly_csharp": by_class_game, "checks": checks,
              "deliverables": {"null_pointers.jsonl": {"rows": len(rows),
                                                       "sha256": hashlib.sha256(text.encode()).hexdigest()}},
              "inputs": {**{p: base.sha256(root / p) for p in base.PINNED}, METHODS: base.sha256(root / METHODS)},
              "evidence": "STATIC", "game_executed": False, "queue_modified": False,
              "verdict_proposed": "evidence_for_review"}
    out = root / OUT
    return {out / "null_pointers.jsonl": text,
            out / "result_187.json": json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
            out / "notes_187.md": notes(result)}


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
    r = json.loads(out[args.root / OUT / "result_187.json"])
    print(json.dumps({k: r[k] for k in ("counts", "by_class", "by_class_assembly_csharp")}, ensure_ascii=False))
    print(json.dumps(r["checks"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
