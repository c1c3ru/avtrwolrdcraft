#!/usr/bin/env python3
"""T022/UNKNOWN/NATIVE-NONMETA: native functions outside the metadata (#187).

An inventory of the native functions of the 5 ELFs of the arm64 split, from
the pinned bytes only:

- every function range of the .eh_frame unwind table (start, end);
- every defined FUNC symbol of .dynsym and .symtab (name, start, size);
- every DT_INIT / DT_FINI entry and every .init_array / .fini_array entry
  (a start with no claimed size unless the unwind table gives one).

For libil2cpp.so the functions that start a MethodDef (the join of the
canonical methods.jsonl) are left out: they are the metadata's. The other
functions keep the registration tables that start there, if any.

The executable bytes that no function, .plt or zero padding explains are
listed as `unknown` records, each with its reason. lib_burst_generated.so gets
an explicit verdict on how its functions relate to C# (by symbol name only;
no MethodDef mapping is claimed). classes.dex is recorded as a boundary, a
separate Java/Kotlin universe, and is not mapped.
"""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import re
import struct
import sys
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_eh_tables as eh  # noqa: E402
import recon_t022_exec_intervals as ei  # noqa: E402
import recon_t024_generics_identity as gi  # noqa: E402
import recon_t024_il2cpp_tables as tt  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = base.ROOT
OUT = "out/recon/tasks/T022/UNKNOWN/NATIVE-NONMETA"
SPLIT = "assets/split_config.arm64_v8a.apk"
BASE_APK = "assets/base.apk"
ELFS = {
    "lib/arm64-v8a/libil2cpp.so": (74680624, "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728"),
    "lib/arm64-v8a/lib_burst_generated.so": (444528, "7429c5c8a1812ae392f4dbc2d971c1d044771646dbec334ff437272437f04e6a"),
    "lib/arm64-v8a/libunity.so": (19335584, "747a0c0a5e7342b04b27a56dbf1eae5395da24bff785dcabdfac15a8a9971ecc"),
    "lib/arm64-v8a/libpairipcore.so": (608896, "fdd1d4e1a34392b95cd65ed11629002fcc7fabd0f8c0b0ec9757e7b340b487c6"),
    "lib/arm64-v8a/libmain.so": (6728, "08908f5de738150bde1103ad7045549480be4a4cc0a06ea31a400fe6306fe6d3"),
}
DEX = ("classes.dex", 1996756, "59899a42820a7febbe0c9c3d16eb58df724042b9949cc4f20c313330504372ea")
EXPECTED = {"elfs": 5, "elf_bytes_total": 95076360, "classes_dex_bytes": 1996756}
CODE_SECTIONS = {".text", "il2cpp", "__lcxx_override"}
DT = {12: "dt_init", 13: "dt_fini"}
ARRAYS = {".init_array": "init_array", ".fini_array": "fini_array", ".preinit_array": "preinit_array"}
STT_FUNC, STT_GNU_IFUNC = 2, 10


class Elf(base.Binary):
    """base.Binary over bytes already in memory."""

    def __init__(self, data):  # noqa: D107 - same layout as base.Binary
        self.data = d = data
        phoff = struct.unpack_from("<Q", d, 0x20)[0]
        self.segs = []
        for i in range(struct.unpack_from("<H", d, 0x38)[0]):
            p_type, flags, off, vaddr, _, filesz, _, _ = struct.unpack_from("<IIQQQQQQ", d, phoff + i * 56)
            if p_type == 1:
                self.segs.append((vaddr, off, filesz, bool(flags & 1)))
        shoff = struct.unpack_from("<Q", d, 0x28)[0]
        shentsize, shnum, shstrndx = struct.unpack_from("<HHH", d, 0x3A)
        secs = [struct.unpack_from("<IIQQQQIIQQ", d, shoff + k * shentsize) for k in range(shnum)]
        names = secs[shstrndx][4]
        self.sections = {}
        for s in secs:
            name = d[names + s[0]:d.index(b"\0", names + s[0])].decode()
            self.sections[name] = (s[3], s[3] + s[5])

    def offset(self, va):
        for vaddr, off, size, _ in self.segs:
            if vaddr <= va < vaddr + size:
                return off + va - vaddr
        return None


def symbols(elf):
    """(table, name, value, size, type) of every defined function symbol."""
    secs = eh.section_offsets(elf)
    out = []
    for table, strings in ((".dynsym", ".dynstr"), (".symtab", ".strtab")):
        if table not in secs or strings not in secs:
            continue
        off, size = secs[table]
        str_off, _ = secs[strings]
        for k in range(size // 24):
            name, info, _, shndx, value, sz = struct.unpack_from("<IBBHQQ", elf.data, off + 24 * k)
            kind = info & 0xF
            if kind in (STT_FUNC, STT_GNU_IFUNC) and shndx and value:
                text = elf.data[str_off + name:elf.data.index(b"\0", str_off + name)].decode(errors="replace")
                out.append((table.lstrip("."), text, value, sz, kind))
    return out


def imports(elf):
    """Number of undefined FUNC symbols in .dynsym (imports)."""
    off, size = eh.section_offsets(elf)[".dynsym"]
    n = 0
    for k in range(size // 24):
        _, info, _, shndx, _, _ = struct.unpack_from("<IBBHQQ", elf.data, off + 24 * k)
        n += (info & 0xF) == STT_FUNC and shndx == 0
    return n


def init_entries(elf):
    """(source, start) for DT_INIT/DT_FINI and the init/fini arrays."""
    out = []
    lo, hi = elf.sections[".dynamic"]
    for a in range(lo, hi, 16):
        tag, value = struct.unpack("<qQ", elf.read(a, 16))
        if tag in DT and value:
            out.append((DT[tag], value))
    rel = None
    for name, source in ARRAYS.items():
        if name not in elf.sections:
            continue
        rel = rel if rel is not None else eh.EhReader(elf).relative()
        lo, hi = elf.sections[name]
        for a in range(lo, hi, 8):
            value = rel.get(a) or struct.unpack("<Q", elf.read(a, 8))[0]
            if value and value != 0xFFFFFFFFFFFFFFFF:
                out.append((source, value))
    return out


def il2cpp_roles(root, elf):
    reg = tt.Registration(elf, gi.REGISTRATION_COUNTS)
    code = gi.find_code_registration(elf, reg.rel)
    return ei.role_starts(root, elf, reg, reg.rel, code)


def section_at(elf, va):
    for name, (lo, hi) in elf.sections.items():
        if lo and lo <= va < hi:
            return name, hi
    return None, None


def inventory(root, path, elf):
    """Function rows and unexplained-byte rows of one ELF."""
    reader = eh.EhReader(elf)
    fdes = ei.fde_table(reader, elf) if ".eh_frame_hdr" in elf.sections else []
    funcs = collections.defaultdict(lambda: {"sources": set(), "names": set(), "sizes": set()})
    for start, end in fdes:
        f = funcs[start]
        f["sources"].add("fde")
        f["fde_end"] = end
    for table, name, value, size, kind in symbols(elf):
        f = funcs[value]
        f["sources"].add(table)
        f["names"].add(name)
        if size:
            f["sizes"].add(size)
        if kind == STT_GNU_IFUNC:
            f["sources"].add("ifunc")
    for source, value in init_entries(elf):
        funcs[value]["sources"].add(source)
    roles = il2cpp_roles(root, elf) if path.endswith("libil2cpp.so") else {}
    method_starts = {a for a, r in roles.items() if "method" in r}
    exported = {v for t, _, v, _, _ in symbols(elf) if t == "dynsym"}
    rows, skipped = [], 0
    for start in sorted(funcs):
        f = funcs[start]
        if start in method_starts:
            skipped += 1
            continue
        if "fde_end" in f:
            size, size_source = f["fde_end"] - start, "fde"
        elif len(f["sizes"]) == 1:
            size, size_source = next(iter(f["sizes"])), "symbol"
        else:
            size, size_source = None, "not_determinable"
        section, _ = section_at(elf, start)
        row = {"elf": path.split("/")[-1], "start": hex(start), "file_offset": hex(elf.offset(start))
               if elf.offset(start) is not None else None, "section": section, "size": size,
               "size_source": size_source, "sources": sorted(f["sources"]), "kind": "function"}
        if f["names"]:
            row["names"] = sorted(f["names"])
        if f["sizes"] and size_source == "fde" and f["sizes"] != {size}:
            row["symbol_sizes"] = sorted(f["sizes"])
        if start in exported:
            row["exported"] = True
        if roles.get(start):
            row["starts"] = roles[start]
        rows.append(row)
    rows += unexplained(path, elf, funcs, method_starts)
    return rows, skipped, len(fdes)


def unexplained(path, elf, funcs, method_starts):
    """Executable bytes outside functions, .plt and zero padding."""
    covered = []
    for start, f in funcs.items():
        if "fde_end" in f:
            covered.append((start, f["fde_end"]))
        elif len(f["sizes"]) == 1:
            covered.append((start, start + next(iter(f["sizes"]))))
    if ".plt" in elf.sections:
        covered.append(elf.sections[".plt"])
    covered.sort()
    sizeless = {a: sorted(f["sources"]) for a, f in funcs.items()
                if "fde_end" not in f and len(f["sizes"]) != 1}
    out = []
    for vaddr, off, size, exe in elf.segs:
        if not exe:
            continue
        cursor = vaddr
        pieces = [(a, b) for a, b in covered if b > vaddr and a < vaddr + size]
        for a, b in pieces + [(vaddr + size, vaddr + size)]:
            if a > cursor:
                out += gap_rows(path, elf, cursor, a, sizeless, (vaddr, off))
            cursor = max(cursor, b)
    return out


def header_end(elf):
    """End of the ELF header and program headers in the file."""
    phoff = struct.unpack_from("<Q", elf.data, 0x20)[0]
    return phoff + struct.unpack_from("<H", elf.data, 0x38)[0] * 56


def gap_rows(path, elf, lo, hi, sizeless, load):
    """Split a gap at section edges; leading and trailing zeros are padding."""
    rows = []
    a = lo
    while a < hi:
        section, end = section_at(elf, a)
        b = min(hi, end) if section else min([hi] + [s for s, _ in elf.sections.values() if a < s < hi])
        data = elf.read(a, b - a)
        nz = [i for i, x in enumerate(data) if x]
        if nz:
            first, last = a + nz[0] // 4 * 4, a + (nz[-1] // 4 + 1) * 4
            last = min(last, b)
            non_code = (section and section not in CODE_SECTIONS) or (
                section is None and load[1] == 0 and elf.offset(a) < header_end(elf))
            if a in sizeless or non_code:
                first = a
            if non_code:
                last = b
            body = elf.read(first, last - first)
            row = {"elf": path.split("/")[-1], "start": hex(first), "file_offset": hex(elf.offset(first)),
                   "section": section, "size": last - first, "non_zero_bytes": sum(1 for x in body if x)}
            inside = sorted(x for x in sizeless if first <= x < last)
            if section and section not in CODE_SECTIONS:
                row.update(kind="section_data", reason=f"seção {section} dentro do LOAD executável (não é código)")
            elif section is None and load[1] == 0 and elf.offset(first) < header_end(elf):
                row.update(kind="elf_headers", reason="cabeçalho ELF e cabeçalhos de programa no LOAD executável")
            elif first in sizeless:
                row.update(kind="unknown", reason=f"começa numa entrada {'/'.join(sizeless[first])} sem entrada na "
                           "tabela de unwind; extensão não determinável")
            else:
                row.update(kind="unknown", reason="bytes de código sem entrada na tabela de unwind nem símbolo")
            if inside:
                row["sizeless_starts_inside"] = len(inside)
            if row["kind"] == "unknown":
                row.update(ei.code_shape(first, body))
            rows.append(row)
        a = b
    return rows


BURST_SIGNATURE = re.compile(r"^(?P<type>.+?), (?P<asm>[^,]+), Version=.*\.(?P<method>[^.(]+)\(.*\) -> .* from (?P<from>[^,]+), Version=")
HEX32 = re.compile(r"^[0-9a-f]{32}$")


def burst_verdict(rows):
    named = collections.Counter()
    kinds = collections.Counter()
    for r in rows:
        if r["elf"] != "lib_burst_generated.so" or r["kind"] != "function":
            continue
        names = r.get("names", [])
        if any(BURST_SIGNATURE.match(n) for n in names):
            kinds["csharp_signature"] += 1
            for n in names:
                m = BURST_SIGNATURE.match(n)
                if m:
                    named[m.group("from")] += 1
                    break
        elif any(HEX32.match(n) for n in names):
            kinds["hash_named"] += 1
        elif any(n.startswith("burst.") for n in names):
            kinds["burst_runtime"] += 1
        elif names:
            kinds["other_named"] += 1
        else:
            kinds["unnamed"] += 1
    return {
        "functions_by_name_kind": dict(sorted(kinds.items())),
        "csharp_signature_by_assembly": dict(sorted(named.items())),
        "verdict": "name_only",
        "verdict_text": "Funções Burst ligadas ao C# só pelo nome do símbolo: os nomes com assinatura trazem tipo, "
                        "método e assembly do C#. Nenhuma ligação a MethodDef é afirmada; as funções com nome em hash "
                        "e as auxiliares do runtime Burst não têm ligação de nome.",
    }


def load(root):
    split = zipfile.ZipFile(root / SPLIT)
    elfs = {}
    for path, (size, digest) in ELFS.items():
        if path.endswith("libil2cpp.so"):
            data = (root / base.SO).read_bytes()
        else:
            data = split.read(path)
        if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
            raise SystemExit(f"{path}: size or hash differs from the proposal")
        elfs[path] = data
    dex = zipfile.ZipFile(root / BASE_APK).read(DEX[0])
    if len(dex) != DEX[1] or hashlib.sha256(dex).hexdigest() != DEX[2]:
        raise SystemExit("classes.dex: size or hash differs from the proposal")
    return elfs


def build(root):
    for p, h in base.PINNED.items():
        if base.sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    rows, per_elf = [], {}
    for path, data in load(root).items():
        elf = Elf(data)
        elf_rows, skipped, fde_count = inventory(root, path, elf)
        funcs = [r for r in elf_rows if r["kind"] == "function"]
        unknown = [r for r in elf_rows if r["kind"] == "unknown"]
        explained = [r for r in elf_rows if r["kind"] in ("section_data", "elf_headers")]
        exe = sum(s for _, _, s, x in elf.segs if x)
        per_elf[path.split("/")[-1]] = {
            "bytes": len(data), "sha256": ELFS[path][1], "rx_bytes": exe, "fde_ranges": fde_count,
            "functions_listed": len(funcs), "functions_with_size": sum(1 for r in funcs if r["size"] is not None),
            "functions_named": sum(1 for r in funcs if r.get("names")),
            "exported_functions": sum(1 for r in funcs if r.get("exported")), "imported_functions": imports(elf),
            "metadata_method_starts_left_out": skipped,
            "unknown_records": len(unknown), "unknown_bytes": sum(r["size"] for r in unknown),
            "unknown_code_bytes": sum(r["size"] for r in unknown if r["section"] in CODE_SECTIONS),
            "non_code_records": len(explained), "non_code_bytes": sum(r["size"] for r in explained),
        }
        rows += elf_rows
    return rows, per_elf


def summarize(rows, per_elf):
    counts = {"elfs": len(per_elf), "elf_bytes_total": sum(e["bytes"] for e in per_elf.values()),
              "classes_dex_bytes": DEX[1]}
    il = per_elf["libil2cpp.so"]
    checks = {"counts_equal_proposal": {k: [counts[k], v] for k, v in EXPECTED.items()},
              "counts_all_equal": all(counts[k] == v for k, v in EXPECTED.items()),
              "rows_reconciled_per_elf": all(
                  e["functions_listed"] + e["unknown_records"] + e["non_code_records"] == sum(1 for r in rows if r["elf"] == name)
                  for name, e in per_elf.items()),
              "libil2cpp_methoddef_starts_left_out": il["metadata_method_starts_left_out"],
              "every_function_has_start_and_offset": all(r["file_offset"] for r in rows if r["kind"] == "function"),
              "every_unknown_has_reason": all(r.get("reason") for r in rows if r["kind"] != "function")}
    return counts, checks


LABELS = {"functions_listed": "funções listadas", "functions_with_size": "com tamanho",
          "functions_named": "com nome", "exported_functions": "exportadas", "imported_functions": "importações",
          "unknown_records": "registros unknown", "unknown_bytes": "bytes unknown",
          "non_code_bytes": "bytes não-código no LOAD R-X"}


def notes(result):
    c, k, b = result["counts"], result["checks"], result["burst"]
    lines = ["# T022/UNKNOWN/NATIVE-NONMETA: funções nativas fora do metadata (#187)", "",
             "Inventário das funções nativas dos 5 ELFs do split arm64, só a partir dos bytes fixados "
             "(`tools/recon_t022_native_nonmeta.py`). No libil2cpp.so ficam de fora as funções que começam um "
             "MethodDef.", "",
             "## Contagens da proposta", "", "| Contagem | Agora | Proposta |", "|---|---:|---:|"]
    for key, (now, want) in k["counts_equal_proposal"].items():
        lines.append(f"| {key} | {now} | {want} |")
    lines += ["", "## Por ELF", "",
              "| ELF | " + " | ".join(LABELS.values()) + " |", "|---|" + "---:|" * len(LABELS)]
    for name, e in result["per_elf"].items():
        lines.append(f"| {name} | " + " | ".join(str(e[key]) for key in LABELS) + " |")
    lines += ["", f"No libil2cpp.so, {k['libil2cpp_methoddef_starts_left_out']} inícios de MethodDef ficaram de fora.",
              "", "## lib_burst_generated.so e o C#", "", b["verdict_text"], ""]
    for kind, n in b["functions_by_name_kind"].items():
        lines.append(f"- `{kind}`: {n}")
    lines += ["", "## classes.dex", "",
              f"Registrado só como fronteira: universo Java/Kotlin separado, {DEX[1]} bytes, sha256 `{DEX[2][:16]}…`, "
              "não mapeado.", "", "## Limites", "",
              "Não certifica mapeamento nativa→MethodDef, semântica de nenhuma função nem que o universo nativo está "
              "completo: só que o inventariado está listado. Evidência STATIC, `game_executed=false`. A tarefa segue "
              "`pending` até a revisão independente.", ""]
    return "\n".join(lines)


def files(root):
    rows, per_elf = build(root)
    counts, checks = summarize(rows, per_elf)
    burst = burst_verdict(rows)
    text = "".join(json.dumps(r, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n" for r in rows)
    result = {"schema_version": 1, "task": "T022/UNKNOWN/NATIVE-NONMETA", "counts": counts, "per_elf": per_elf,
              "burst": burst, "checks": checks,
              "classes_dex": {"path": f"{BASE_APK}!{DEX[0]}", "bytes": DEX[1], "sha256": DEX[2],
                              "role": "boundary", "universe": "java_kotlin", "mapped": False},
              "deliverables": {"native_functions.jsonl": {"rows": len(rows),
                                                          "sha256": hashlib.sha256(text.encode()).hexdigest()}},
              "inputs": {**{p: base.sha256(root / p) for p in base.PINNED}, ei.METHODS: base.sha256(root / ei.METHODS),
                         **{p: v[1] for p, v in ELFS.items()}},
              "evidence": "STATIC", "game_executed": False, "queue_modified": False,
              "verdict_proposed": "evidence_for_review"}
    out = root / OUT
    return {out / "native_functions.jsonl": text,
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
    print(json.dumps({k: r[k] for k in ("counts", "per_elf", "burst", "checks")}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
