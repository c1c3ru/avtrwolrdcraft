#!/usr/bin/env python3
"""Independent re-review of the 10 T023/T024 records accepted without evidence (#187).

Ten `done` records of the T023 and T024 waves were written with
`evidence_refs: []`, so `recon_queue.py` refuses to load the queue, and no
review file quotes the hash of the files that are in the repository today.
This tool re-checks each record against versioned files and the
libil2cpp.so bytes, then writes `out/recon/tasks/<id>/hash-review-187.json`
with the SHA-256 of every file it relied on and a verdict:

- accept: the deliverables the acceptance names are versioned and the checks
  below pass. The quoted hashes are the evidence to restore in the queue.
- not_accepted: a deliverable the acceptance names is not in the repository,
  so there is nothing to quote. The record's claims are left as they are.

It never edits the queue. It needs `out/recon/il2cpp/libil2cpp.so`
(bootstrapped by tools/recon_il2cpp.py, SHA-256 b63661fa...).
"""
import argparse
import collections
import hashlib
import json
import os
from pathlib import Path
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
SO = "out/recon/il2cpp/libil2cpp.so"
SO_SHA = "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728"
DIFFABLE = "out/cpp2il/DiffableCs"
METHODS = "out/recon/il2cpp/assembly_csharp_methods.jsonl"
EXTENTS = "out/recon/method-extents.jsonl"
EVENTS_INV = "out/recon/t026-inventory/events.jsonl"
REVIEWER = "hash-review-187 (re-revisão independente, #187)"
OUT_NAME = "hash-review-187.json"
TASKS = "out/recon/tasks/"

MISSING = {
    "T023/FIELD_OFFSETS/dictionary": ["field_offsets.jsonl"],
    "T024/VTABLE/census": ["vtable_census.jsonl", "vtable_slots.jsonl"],
    "T024/GENERICS/instantiation-identity": ["generic_method_functions.jsonl",
                                             "method_specs_identity.jsonl"],
    "T024/GENERICS/invokers-rgctx": ["invoker_map.jsonl"],
}
ACCEPT_ORDER = ["T023/TYPES/value-reference", "T023/STRINGS/layout",
                "T024/DELEGATES/indirect-call-census", "T024/EVENTS/scene-subscribers",
                "T024/EVENTS/declarations", "T024/REFLECTION/call-sites"]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


class Binary:
    def __init__(self, path):
        self.data = Path(path).read_bytes()
        d = self.data
        self.segs = []
        phoff = struct.unpack_from("<Q", d, 0x20)[0]
        for i in range(struct.unpack_from("<H", d, 0x38)[0]):
            p_type, flags, off, vaddr, _, filesz, _, _ = struct.unpack_from("<IIQQQQQQ", d, phoff + i * 56)
            if p_type == 1 and flags & 1:
                self.segs.append((vaddr, off, filesz))

    def off(self, va):
        for vaddr, off, size in self.segs:
            if vaddr <= va < vaddr + size:
                return va - vaddr + off
        raise ValueError(f"not executable: {va:#x}")

    def word(self, va):
        return struct.unpack_from("<I", self.data, self.off(va))[0]

    def branch_target(self, va):
        """Target of B or BL at va, else None."""
        w = self.word(va)
        if (w >> 26) not in (0b100101, 0b000101):
            return None
        imm = w & 0x3FFFFFF
        if imm & 0x2000000:
            imm -= 1 << 26
        return va + imm * 4

    def disasm(self, va, n=1):
        from capstone import Cs, CS_ARCH_ARM64, CS_MODE_ARM
        md = Cs(CS_ARCH_ARM64, CS_MODE_ARM)
        o = self.off(va)
        return [f"{i.address:#x}: {i.mnemonic} {i.op_str}".strip()
                for i in md.disasm(self.data[o:o + 4 * n], va)]

    def words(self):
        import numpy as np
        for vaddr, off, size in self.segs:
            yield vaddr, np.frombuffer(self.data[off:off + size - size % 4], dtype="<u4")


def check(name, ok, detail):
    return {"check": name, "result": "PASS" if ok else "FAIL", "detail": detail}


def review_value_reference(root, _bin):
    rx = re.compile(r"^\s*(?:\[[^\]]*\]\s*)*(?:(?:public|private|internal|protected|static|sealed|abstract"
                    r"|readonly|unsafe|partial|new|ref)\s+)*(class|struct|enum|interface)\s+[\w<>`$,.\s|]+")
    kinds = collections.Counter()
    for dirpath, _, files in os.walk(root / DIFFABLE):
        for f in files:
            if f.endswith(".cs"):
                with open(os.path.join(dirpath, f), encoding="utf-8", errors="replace") as fh:
                    for line in fh:
                        m = rx.match(line)
                        if m and not line.lstrip().startswith("//"):
                            kinds[m.group(1)] += 1
    r = json.loads((root / TASKS / "T023/TYPES/value-reference/result.json").read_text(encoding="utf-8"))
    claimed = r["classification"]["declarations_by_kind"]
    rec = r["reconciliation"]
    return [
        check("declarações por tipo recontadas no DiffableCs", dict(kinds) == claimed,
              {"medido": dict(kinds), "declarado": claimed}),
        check("soma igual aos 16.859 typeDefs", sum(kinds.values()) == 16859 == rec["typedefs_total"],
              sum(kinds.values())),
        check("os 4 unknowns estão listados por inteiro",
              rec["typedefs_unknown"] == r["unknown_typedefs_total"] == len(r["unknown_typedefs_sample"]) == 4,
              [u["type_definition_index"] for u in r["unknown_typedefs_sample"]]),
    ], ["A lista por tipo não está versionada; a classificação é re-derivável pela regra do result.json "
        "(declaração struct/enum = valor, class/interface = referência) e a recontagem bate."]


def review_strings(root, binary):
    cs = (root / DIFFABLE / "mscorlib/System/String.cs").read_text(encoding="utf-8").splitlines()
    want = {"0x31e68b0": "ldr w0, [x0, #0x10]", "0x31db020": "ldrsw x8, [x0, #0x10]",
            "0x31db044": "ldrh w0, [x8, #0x14]", "0x31dffe0": "ldr w8, [x0, #0x10]"}
    got = {a: binary.disasm(int(a, 16))[0].split(": ", 1)[1] for a in want}
    return [
        check("String.cs:23-24 declaram _stringLength 0x10 e _firstChar 0x14",
              "_stringLength; //Field offset: 0x10" in cs[22] and "_firstChar; //Field offset: 0x14" in cs[23],
              [cs[22].strip(), cs[23].strip()]),
        check("instruções citadas lidas nos bytes", got == want, got),
    ], ["Depende de T023/FIELD_OFFSETS/dictionary, que não foi aceito nesta revisão; o contrato de "
        "String foi conferido direto no .cs e nos bytes, sem usar o dicionário."]


def review_indirect(root, binary):
    import numpy as np
    base = TASKS + "T024/DELEGATES/indirect-call-census/"
    rows = jsonl(root / base / "indirect_call_census.jsonl")
    gen = jsonl(root / base / "generalized_scan.jsonl")
    mismatch = [r["site"] for r in rows if binary.disasm(int(r["site"], 16), 4) != r["disassembly"]]
    o = binary.off(int(rows[0]["site"], 16))
    sig = np.frombuffer(binary.data[o:o + 16], dtype="<u4")
    hits = set()
    for vaddr, a in binary.words():
        m = (a[:-3] == sig[0]) & (a[1:-2] == sig[1]) & (a[2:-1] == sig[2]) & (a[3:] == sig[3])
        hits |= {vaddr + 4 * int(i) for i in np.nonzero(m)[0]}
    return [
        check("467 linhas, disassembly de cada sítio igual ao registrado", len(rows) == 467 and not mismatch,
              {"linhas": len(rows), "divergentes": mismatch[:5]}),
        check("varredura própria do padrão ldr/ldr/ldr/blr acha exatamente os mesmos 467 sítios",
              hits == {int(r["site"], 16) for r in rows}, len(hits)),
        check("3 sítios LoadScene e 505 na varredura generalizada (467 exatos)",
              sum(r["is_loadscene_site"] for r in rows) == 3 and len(gen) == 505
              and sum(g["in_exact_scan"] for g in gen) == 467, None),
    ], []


def _events(root):
    return jsonl(root / TASKS / "T024/EVENTS/declarations/events_resolved.jsonl")


def review_declarations(root, _binary):
    ev = _events(root)
    inv = jsonl(root / EVENTS_INV)
    meth = {m["method_definition_index"]: m for m in jsonl(root / METHODS)}
    ext = {int(e["vaddr"], 16) for e in jsonl(root / EXTENTS)}
    res = collections.Counter(f"{k}:{a['resolution']}" for e in ev for k, a in e["accessors"].items())
    resolved = [a for e in ev for a in e["accessors"].values() if a["resolution"] == "resolved"]
    names_ok = sum(1 for a in resolved if meth.get(a["method"]["method_definition_index"], {}).get("token")
                   == a["method"]["token"] and meth[a["method"]["method_definition_index"]]["name"] == a["method"]["name"])
    in_ext = sum(1 for a in resolved if int(a["vaddr"], 16) in ext)
    inv_tokens = sorted(e["token"] for e in inv)
    return [
        check("458 eventos, um por declaração do inventário (mesmos tokens)",
              len(ev) == len(inv) == 458 and sorted(e["token"] for e in ev) == inv_tokens, len(ev)),
        check("acessores resolvidos: nome e token conferem com a metadata do Assembly-CSharp",
              names_ok == len(resolved), {"resolvidos": len(resolved), "conferem": names_ok,
                                          "por_status": dict(res)}),
        check("endereço de cada acessor resolvido é início de método conhecido", in_ext == len(resolved), in_ext),
    ], ["9 eventos ficam com add/remove unknown (ponteiro nulo), registrados como tal."]


def review_scene(root, binary):
    rows = jsonl(root / TASKS / "T024/EVENTS/scene-subscribers/scene_subscribers.jsonl")
    ev = _events(root)
    acc = collections.defaultdict(set)
    for e in ev:
        for a in e["accessors"].values():
            if a["resolution"] == "resolved":
                acc[a["method"]["name"]].add(int(a["vaddr"], 16))
    out = collections.Counter()
    for r in rows:
        k = r["kind"]
        site = r.get("branch") or r.get("site") or r.get("removal_site")
        if k in ("proven_edge_reverification", "candidate"):
            t = binary.branch_target(int(site, 16))
            if r["add_method"] == "add_activeSceneChanged":
                out[(k, "B/BL para add_activeSceneChanged (UnityEngine, fora do inventário)", t is not None)] += 1
            else:
                out[(k, "B/BL para o add do evento", t in acc[r["add_method"]])] += 1
        elif k == "stage_removal_reverification":
            out[(k, "B/BL para o remove do evento",
                 binary.branch_target(int(site, 16)) in acc[r["remove_method"]])] += 1
        elif k == "activeSceneChanged_removal_site":
            out[(k, "B/BL para remove_activeSceneChanged 0x3cdc120",
                 binary.branch_target(int(site, 16)) == 0x3CDC120)] += 1
    kinds = collections.Counter(r["kind"] for r in rows)
    checks = [check(f"{k}: {what}", ok, n) for (k, what, ok), n in sorted(out.items())]
    checks.append(check("contagens do result.json", kinds == {"candidate": 9, "activeSceneChanged_removal_site": 6,
                                                               "proven_edge_reverification": 5,
                                                               "stage_removal_reverification": 4,
                                                               "stage2_order_signal": 2}, dict(kinds)))
    return checks, ["Ordem dos 2 assinantes do Stage2 segue runtime_only, como o próprio registro diz."]


def review_reflection(root, binary):
    import numpy as np
    base = TASKS + "T024/REFLECTION/call-sites/"
    rows = jsonl(root / base / "reflection_call_sites.jsonl")
    apis = jsonl(root / base / "reflection_apis.jsonl")
    api_v = np.array(sorted({int(a["vaddr"], 16) for a in apis if a.get("vaddr")}), dtype=np.int64)
    bad = [r["site"] for r in rows if binary.branch_target(int(r["site"], 16)) != int(r["api_vaddr"], 16)]
    sites = set()
    for vaddr, a in binary.words():
        a = a.astype(np.int64)
        idx = np.nonzero(((a >> 26) == 0b100101) | ((a >> 26) == 0b000101))[0]
        imm = a[idx] & 0x3FFFFFF
        imm = np.where(imm & 0x2000000, imm - (1 << 26), imm)
        keep = np.isin(vaddr + 4 * idx + imm * 4, api_v)
        sites |= {int(vaddr + 4 * i) for i in idx[keep]}
    r = json.loads((root / base / "result.json").read_text(encoding="utf-8"))
    claimed = r["counts"]
    row_unknown = sum(1 for x in rows if x["target"] == "unknown")
    return [
        check("cada sítio é B/BL para a API registrada", not bad, {"linhas": len(rows), "divergentes": bad[:5]}),
        check("varredura própria de B/BL para as 72 APIs com endereço acha os mesmos sítios",
              sites == {int(x["site"], 16) for x in rows}, len(sites)),
        check("total igual ao result.json", len(rows) == claimed["call_sites_total"], len(rows)),
    ], [f"O result.json diz {claimed['target_resolved']} alvo resolvido e {claimed['target_partial']} parciais "
        f"(Onda B), mas as linhas versionadas trazem {row_unknown} de {len(rows)} como unknown. Esta revisão "
        "certifica o censo dos sítios; as resoluções da Onda B não estão versionadas e não ficam certificadas.",
        f"A soma de call_sites em reflection_apis.jsonl é {sum(a['call_sites'] for a in apis)}, "
        f"não {len(rows)}; diferença registrada, não ajustada."]


REVIEWS = {
    "T023/TYPES/value-reference": review_value_reference,
    "T023/STRINGS/layout": review_strings,
    "T024/DELEGATES/indirect-call-census": review_indirect,
    "T024/EVENTS/scene-subscribers": review_scene,
    "T024/EVENTS/declarations": review_declarations,
    "T024/REFLECTION/call-sites": review_reflection,
}
INPUTS = [SO, METHODS, EXTENTS, EVENTS_INV]


def folder_files(root, task_id):
    folder = root / TASKS / task_id
    return sorted(p for p in folder.iterdir() if p.is_file() and p.name != OUT_NAME)


def build(root, binary):
    results = {}
    for task_id in ACCEPT_ORDER + sorted(MISSING):
        files = folder_files(root, task_id)
        evidence = [{"path": str(p.relative_to(root)), "sha256": sha256(p)} for p in files]
        if task_id in MISSING:
            missing = [n for n in MISSING[task_id] if not (root / TASKS / task_id / n).exists()]
            results[task_id] = {"task": task_id, "reviewer": REVIEWER, "verdict": "not_accepted",
                                "reason": "entregável exigido pela acceptance não está versionado",
                                "missing_deliverables": missing, "files_present": evidence,
                                "checks": [], "notes": []}
            continue
        checks, notes = REVIEWS[task_id](root, binary)
        ok = all(c["result"] == "PASS" for c in checks)
        results[task_id] = {"task": task_id, "reviewer": REVIEWER, "verdict": "accept" if ok else "reject",
                            "evidence_refs": evidence, "checks": checks, "notes": notes}
    inputs = [{"path": p, "sha256": sha256(root / p)} for p in INPUTS]
    for r in results.values():
        r["inputs"] = inputs
        r["game_executed"] = False
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    if sha256(args.root / SO) != SO_SHA:
        print("libil2cpp.so ausente ou com hash diferente", file=sys.stderr)
        return 2
    results = build(args.root, Binary(args.root / SO))
    for task_id, r in results.items():
        path = args.root / TASKS / task_id / OUT_NAME
        path.write_text(json.dumps(r, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        print(f"{r['verdict']:13} {task_id}")
    return 0 if all(r["verdict"] in ("accept", "not_accepted") for r in results.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
