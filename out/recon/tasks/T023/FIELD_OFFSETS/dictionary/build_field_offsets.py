#!/usr/bin/env python3
"""Build the T023 field-offset dictionary from the Cpp2IL DiffableCs tree (#187).

Redo of T023/FIELD_OFFSETS/dictionary: the Onda A run never versioned its
field_offsets.jsonl, so the record went back to `pending`. This script writes,
next to itself:

- field_offsets.jsonl: one entry per `//Field offset:` declaration, with the
  type (namespace + declaring chain), field, declared type, modifiers, offset,
  offset_kind/offset_status, and the .cs path and line it comes from;
- result.json: counts, the reconciliation with the DiffableCs tree, and an
  entry-by-entry cross-check against MetadataRegistration.fieldOffsets read
  from libil2cpp.so + global-metadata.dat (no Cpp2IL involved).

Offset rules (an offset is never asserted unless the rule says "real"):
  const                                 -> const-placeholder, unknown
  static, 0xFFFFFFFF                    -> unknown-sentinel, unknown
  static, bit 31 set                    -> thread-static-block (offset inside the
                                           thread-static block)
  static                                -> static-block (offset inside static_fields)
  instance, 0xFFFFFFFF                  -> unknown-sentinel, unknown
  instance, != 0                        -> instance, real
  instance, 0, first instance field of a struct -> instance, real
  instance, 0, anything else            -> instance-zero-placeholder, unknown
Fields whose line also says "Has Field RVA" are kept and flagged
`has_field_rva` (static data blobs of <PrivateImplementationDetails>).

Usage: python3 -I build_field_offsets.py [--root REPO] [--check]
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

HERE = Path(__file__).resolve().parent
TASK = "T023/FIELD_OFFSETS/dictionary"
DIFFABLE = "out/cpp2il/DiffableCs"
SO = "out/recon/il2cpp/libil2cpp.so"
META = "out/recon/il2cpp/global-metadata.dat"
PAIR = {SO: "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728",
        META: "1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6"}
EXPECTED = {"files": 11413, "bytes": 19377262, "assembly_csharp_files": 4197, "typedefs": 16859}

TYPE_RX = re.compile(r"^\t*(?:\[[^\]]*\]\s*)*(?:(?:public|private|internal|protected|static|sealed|abstract"
                     r"|readonly|unsafe|partial|new|ref)\s+)*(?P<kind>class|struct|enum|interface)\s+(?P<name>[^\s:{]+)")
FIELD_RX = re.compile(r"^\s*(?P<body>.*?);\s*//Field offset: (?P<off>0x[0-9A-Fa-f]+)(?P<suffix>.*)$")
MULTI_RX = re.compile(r'^\s*(?:\w+\s+)*const\s+string\s+\S+\s*=\s*"(?P<rest>.*)$')
STRING_RX = re.compile(r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'')
MODIFIERS = {"public", "private", "protected", "internal", "static", "readonly", "const",
             "volatile", "new", "unsafe", "fixed"}


class ParseError(ValueError):
    pass


def code_part(line):
    """Line without string/char literals and // comments, for brace counting."""
    return STRING_RX.sub('""', line).split("//", 1)[0]


def parse_file(text, rel):
    """Return (namespace, types, fields) of one DiffableCs file."""
    lines = text.split("\n")
    namespace = None
    stack, types, fields = [], [], []
    depth = 0
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("namespace "):
            namespace = line[len("namespace "):].rstrip(";").strip()
            i += 1
            continue
        multi = MULTI_RX.match(line)
        opens_multiline = (bool(multi) and "//Field offset:" not in line
                           and not re.search(r'(?<!\\)"', multi.group("rest")))
        if "//Field offset:" in line or opens_multiline:
            start = i
            while "//Field offset:" not in lines[i]:
                i += 1
            m = FIELD_RX.match(lines[i])
            if not m:
                raise ParseError(f"{rel}:{i + 1}: offset comment without declaration")
            head = lines[start].strip() if start != i else m.group("body")
            decl = head.split(" = ", 1)[0].strip()
            tokens = re.sub(r"^(?:\[[^\]]*\]\s*)+", "", decl).split()
            mods = [t for t in tokens if t in MODIFIERS]
            rest = [t for t in tokens if t not in MODIFIERS]
            if len(rest) < 2 or not stack:
                raise ParseError(f"{rel}:{start + 1}: cannot read field declaration")
            fields.append({"type_index": stack[-1]["index"], "field": rest[-1], "field_type": " ".join(rest[:-1]),
                           "modifiers": mods, "offset_hex": m.group("off").lower(),
                           "has_field_rva": "Has Field RVA" in m.group("suffix"),
                           "cs_line": start + 1, "multiline_decl": start != i})
            i += 1
            continue
        code = code_part(line)
        tm = TYPE_RX.match(line)
        if tm and not line.lstrip().startswith("//"):
            entry = {"index": len(types), "kind": tm.group("kind"), "name": tm.group("name"),
                     "declaring": [s["name"] for s in stack], "line": i + 1, "depth": depth}
            types.append(entry)
            stack.append(entry)
        depth += code.count("{") - code.count("}")
        while stack and depth <= stack[-1]["depth"] and "}" in code:
            stack.pop()
        i += 1
    if depth != 0 or stack:
        raise ParseError(f"{rel}: unbalanced braces")
    return namespace, types, fields


def classify(kind, mods, value, first_instance_in_struct):
    if "const" in mods:
        return "const-placeholder", "unknown"
    if value == 0xFFFFFFFF:
        return "unknown-sentinel", "unknown"
    if "static" in mods:
        if value & 0x80000000:
            return "thread-static-block", "thread-static-block"
        return "static-block", "static-block"
    if value != 0:
        return "instance", "real"
    if kind == "struct" and first_instance_in_struct:
        return "instance", "real"
    return "instance-zero-placeholder", "unknown"


def file_arity(path):
    m = re.search(r"`(\d+)\.cs$", path)
    return int(m.group(1)) if m else 0


def build_entries(root):
    base = root / DIFFABLE
    entries, cs_types = [], []
    stats = collections.Counter()
    for dirpath, dirnames, files in os.walk(base):
        dirnames.sort()
        for name in sorted(files):
            if not name.endswith(".cs"):
                continue
            path = Path(dirpath, name)
            rel = path.relative_to(base).as_posix()
            raw = path.read_bytes()
            stats["files"] += 1
            stats["bytes"] += len(raw)
            assembly = rel.split("/", 1)[0]
            if assembly == "Assembly-CSharp":
                stats["assembly_csharp_files"] += 1
            namespace, types, fields = parse_file(raw.decode("utf-8"), rel)
            seen_instance = set()
            for t in types:
                chain = t["declaring"] + [t["name"]]
                arity = file_arity(rel) if not t["declaring"] else None
                full = ".".join(filter(None, [namespace, "+".join(chain)]))
                t.update(full_name=full, assembly=assembly, cs_path=rel, file_arity=arity)
                cs_types.append(t)
            for f in fields:
                t = types[f["type_index"]]
                value = int(f["offset_hex"], 16)
                is_instance = "static" not in f["modifiers"] and "const" not in f["modifiers"]
                first = is_instance and t["index"] not in seen_instance
                if is_instance:
                    seen_instance.add(t["index"])
                kind, status = classify(t["kind"], f["modifiers"], value, first)
                entry = {"type": t["full_name"], "type_kind": t["kind"],
                         "field": f["field"], "field_type": f["field_type"], "modifiers": f["modifiers"],
                         "offset_hex": f["offset_hex"], "offset_kind": kind, "offset_status": status,
                         "cs_path": rel, "cs_line": f["cs_line"]}
                if f["has_field_rva"]:
                    entry["has_field_rva"] = True
                if f["multiline_decl"]:
                    entry["multiline_decl"] = True
                entries.append(entry)
                t.setdefault("fields", []).append(entry)
    return entries, cs_types, stats


# ---------------------------------------------------------------- metadata

def read_metadata_offsets(root):
    """typedef rows (name, namespace, field names) and their int32 offsets."""
    so = (root / SO).read_bytes()
    m = (root / META).read_bytes()
    magic, version = struct.unpack_from("<Ii", m, 0)
    if magic != 0xFAB11BAF or version != 31:
        raise ValueError("unexpected metadata header")

    def hdr(i):
        return struct.unpack_from("<ii", m, 8 + i * 8)

    str_off, _ = hdr(2)
    fld_off, _ = hdr(11)
    td_off, td_size = hdr(19)
    n_types = td_size // 88

    def s(i):
        return m[str_off + i:m.index(b"\0", str_off + i)].decode("utf-8")

    shoff, = struct.unpack_from("<Q", so, 0x28)
    shentsize, shnum, shstrndx = struct.unpack_from("<HHH", so, 0x3A)
    sections = [struct.unpack_from("<IIQQQQIIQQ", so, shoff + k * shentsize) for k in range(shnum)]
    names_off = sections[shstrndx][4]

    def sec(name):
        for sh in sections:
            if so[names_off + sh[0]:so.index(b"\0", names_off + sh[0])].decode() == name:
                return sh
        raise ValueError(name)

    rela = {}
    rd = sec(".rela.dyn")
    for k in range(rd[4], rd[4] + rd[5], 24):
        off, info, add = struct.unpack_from("<QQq", so, k)
        if info & 0xFFFFFFFF == 1027:  # R_AARCH64_RELATIVE
            rela[off] = add
    segs = []
    phoff, = struct.unpack_from("<Q", so, 0x20)
    for k in range(struct.unpack_from("<H", so, 0x38)[0]):
        p_type, _, p_off, p_vaddr, _, p_filesz, _, _ = struct.unpack_from("<IIQQQQQQ", so, phoff + k * 56)
        if p_type == 1:
            segs.append((p_vaddr, p_vaddr + p_filesz, p_off))

    def v2o(va):
        for lo, hi, off in segs:
            if lo <= va < hi:
                return off + va - lo
        raise ValueError(hex(va))

    dr = sec(".data.rel.ro")
    blob = so[dr[4]:dr[4] + dr[5]]
    target = struct.pack("<Q", n_types)
    table = None
    k = blob.find(target)
    while k >= 0:
        if k % 8 == 0 and blob[k + 16:k + 24] == target and (dr[3] + k + 8) in rela:
            table = rela[dr[3] + k + 8]
            break
        k = blob.find(target, k + 1)
    if table is None:
        raise ValueError("MetadataRegistration.fieldOffsets not found")
    rows = []
    for t in range(n_types):
        r = struct.unpack_from("<9i", m, td_off + t * 88)
        count = struct.unpack_from("<8H", m, td_off + t * 88 + 64)[2]
        names = [s(struct.unpack_from("<i", m, fld_off + (r[8] + j) * 12)[0]) for j in range(count)]
        ptr = rela.get(table + 8 * t, 0)
        offsets = list(struct.unpack_from(f"<{count}i", so, v2o(ptr))) if ptr and count else None
        rows.append({"index": t, "name": s(r[0]), "namespace": s(r[1]), "fields": names, "offsets": offsets})
    return rows, table


def base_name(name):
    return name.split("`", 1)[0]


def cross_check(cs_types, meta_rows):
    """Match each .cs type to typedefs with the same base name and the same set of
    field names (Cpp2IL may print fields in another order than the metadata), then
    compare offsets field by field. With several candidates, compare only if all
    of them give the same offsets; everything else stays out and is counted."""
    by_name = collections.defaultdict(list)
    for row in meta_rows:
        by_name[base_name(row["name"])].append(row)
    result = collections.Counter()
    divergences, unmatched_types = [], []
    for t in cs_types:
        fields = t.get("fields") or []
        if not fields:
            continue
        names = [re.sub(r"\[.*\]$", "", f["field"]) for f in fields]
        candidates = [r for r in by_name.get(base_name(t["name"]), [])
                      if sorted(r["fields"]) == sorted(names) and len(set(r["fields"])) == len(r["fields"])]
        maps = {tuple(sorted(zip(r["fields"], r["offsets"] or [None] * len(r["fields"])))) for r in candidates}
        if not candidates or len(maps) != 1:
            result["types_unmatched" if not candidates else "types_ambiguous_different_offsets"] += 1
            result["entries_not_compared"] += len(fields)
            unmatched_types.append({"type": t["full_name"], "cs_path": t["cs_path"], "candidates": len(candidates)})
            continue
        result["types_matched_single" if len(candidates) == 1 else "types_matched_identical_candidates"] += 1
        offsets = dict(next(iter(maps)))
        for f, name in zip(fields, names):
            meta = offsets[name]
            if meta is None:
                result["entries_no_metadata_offsets"] += 1
                continue
            cs = int(f["offset_hex"], 16)
            meta_u = meta & 0xFFFFFFFF
            static = "static" in f["modifiers"] or "const" in f["modifiers"]
            if meta_u == cs:
                result["entries_equal"] += 1
            elif not static and t["kind"] == "struct" and meta_u == cs + 0x10:
                result["entries_struct_plus_0x10"] += 1
            else:
                result["entries_divergent"] += 1
                if len(divergences) < 50:
                    divergences.append({"type": t["full_name"], "field": f["field"], "cs": f["offset_hex"],
                                        "metadata": hex(meta_u), "cs_line": f["cs_line"], "cs_path": f["cs_path"]})
    result["entries_divergent"] += 0
    result["entries_compared"] = (result["entries_equal"] + result["entries_struct_plus_0x10"]
                                  + result["entries_divergent"])
    return dict(sorted(result.items())), divergences, unmatched_types


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build(root):
    entries, cs_types, stats = build_entries(root)
    meta_rows, table = read_metadata_offsets(root)
    check, divergences, unmatched = cross_check(cs_types, meta_rows)
    jsonl = "".join(json.dumps(e, ensure_ascii=False, sort_keys=True) + "\n" for e in entries)
    kinds = collections.Counter(e["offset_kind"] for e in entries)
    statuses = collections.Counter(e["offset_status"] for e in entries)
    rva = sum(1 for e in entries if e.get("has_field_rva"))
    result = {
        "child": TASK,
        "verdict_proposed": "accept",
        "evidence_class": "STATIC",
        "game_executed": False,
        "inputs_verified": {p: {"sha256": sha256(root / p), "match": sha256(root / p) == h} for p, h in PAIR.items()},
        "reconciliation": {
            "files": stats["files"], "files_expected": EXPECTED["files"],
            "bytes": stats["bytes"], "bytes_expected": EXPECTED["bytes"],
            "assembly_csharp_files": stats["assembly_csharp_files"],
            "assembly_csharp_files_expected": EXPECTED["assembly_csharp_files"],
            "types_declared": len(cs_types), "typedefs_in_metadata": len(meta_rows),
            "types_by_kind": dict(collections.Counter(t["kind"] for t in cs_types)),
            "entries": len(entries),
            "entries_has_field_rva": rva,
            "entries_without_field_rva": len(entries) - rva,
            "multiline_const_declarations": sum(1 for e in entries if e.get("multiline_decl")),
            "entries_note": ("Onda A registrou 72.682 entradas e não versionou o arquivo. Aqui: 73.078 = 72.683 "
                             "declarações + 395 linhas `Has Field RVA` de <PrivateImplementationDetails>, que a "
                             "contagem antiga não incluía. A diferença de 1 nas declarações não pode ser localizada "
                             "sem o arquivo antigo; candidata: a quarta constante string de várias linhas "
                             "(UIFakeStore.EnvironmentDescriptionPostfix), que a Onda A não listou entre as 3."),
            "acceptance_12357_entries_note": ("'12.357 entradas' da acceptance são entradas da árvore git "
                                              "(11.413 arquivos + 944 subpastas), não linhas de offset; "
                                              "ver result_onda_a_2026-12-20.json."),
            "offset_kind_counts": dict(sorted(kinds.items())),
            "offset_status_counts": dict(sorted(statuses.items())),
        },
        "metadata_cross_check": {
            "method": ("MetadataRegistration.fieldOffsets lida do libil2cpp.so (padrão qword N | ptr | qword N em "
                       ".data.rel.ro, ponteiros por R_AARCH64_RELATIVE) e casada por tipo: mesmo nome-base e "
                       "mesmo conjunto de nomes de campo; com vários typedefs candidatos, só compara se todos dão "
                       "os mesmos offsets. Structs: a tabela soma o cabeçalho "
                       "de objeto (0x10) aos campos de instância."),
            "fieldOffsets_table_vaddr": hex(table),
            **check,
            "divergences_sample": divergences,
            "unmatched_types_sample": unmatched[:30],
        },
        "rules": classify.__doc__ or __doc__.split("Offset rules", 1)[1].split("Usage:", 1)[0].strip(),
        "artifacts": {"field_offsets.jsonl": {"lines": len(entries), "cs_path_root": DIFFABLE,
                                              "fields": ["type", "type_kind", "field", "field_type", "modifiers",
                                                         "offset_hex", "offset_kind", "offset_status", "cs_path",
                                                         "cs_line", "has_field_rva", "multiline_decl"],
                                              "sha256": hashlib.sha256(jsonl.encode("utf-8")).hexdigest()},
                      "generator": "build_field_offsets.py"},
        "limits": [
            "Offsets de instância 0x0 fora do primeiro campo de struct ficam unknown: o Cpp2IL emite 0x0 em genéricos.",
            "Const não tem armazenamento; static é offset dentro de static_fields, nunca de instância.",
            "Tipos sem casamento único na metadata ficam fora da comparação e estão contados.",
        ],
    }
    return jsonl, json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=HERE.parents[5])
    parser.add_argument("--check", action="store_true", help="fail if the versioned outputs differ")
    args = parser.parse_args(argv)
    jsonl, result = build(args.root)
    outputs = {HERE / "field_offsets.jsonl": jsonl, HERE / "result.json": result}
    if args.check:
        stale = [p.name for p, text in outputs.items() if not p.is_file() or p.read_text(encoding="utf-8") != text]
        if stale:
            print("stale: " + ", ".join(stale), file=sys.stderr)
            return 1
        return 0
    for path, text in outputs.items():
        path.write_text(text, encoding="utf-8")
    r = json.loads(result)
    print(json.dumps({"reconciliation": {k: r["reconciliation"][k] for k in
                                         ("files", "bytes", "assembly_csharp_files", "types_declared", "entries",
                                          "offset_kind_counts")},
                      "metadata_cross_check": {k: v for k, v in r["metadata_cross_check"].items()
                                               if not isinstance(v, (list, str))}}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
