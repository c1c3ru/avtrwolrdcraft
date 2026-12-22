#!/usr/bin/env python3
"""T024/GENERICS/instantiation-identity rebuilt with its deliverables in the
repository (#187).

The record was reopened because `generic_method_functions.jsonl` and
`method_specs_identity.jsonl`, which the acceptance requires, were never
versioned. This rebuilds both from the pinned libil2cpp.so and
global-metadata.dat:

- `generic_method_functions.jsonl`: every Il2CppGenericMethodFunctionsDefinitions
  entry of MetadataRegistration.genericMethodTable (method spec, methodIndex,
  invokerIndex, adjustorThunkIndex) with the native pointer
  `CodeRegistration.genericMethodPointers[methodIndex]`;
- `method_specs_identity.jsonl`: every Il2CppMethodSpec joined to its method
  definition and its class/method instantiation (arguments decoded from the
  Il2CppType structs), and to a native pointer: its own row (`direct_row`), the
  row of the spec it shares code with under static generic sharing
  (`shared_canonical`: reference types -> System.Object, value types kept by
  typedef and arguments), or `unknown` with the reason.

The counts are checked against the record's (75,923 functions, 97,827 specs,
75,682 direct, 13,691 shared, 8,454 without pointer, 243 null pointers) and
the 5 method-spec joins the record reused. Writes the two files plus
result_rebuild_187.json and notes_rebuild_187.md; the record's earlier files
stay. The queue is not changed.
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
import recon_t024_il2cpp_tables as tt  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = base.ROOT
OUT = "out/recon/tasks/T024/GENERICS/instantiation-identity"
METADATA = "out/recon/il2cpp/global-metadata.dat"
REGISTRATION_COUNTS = {"genericClasses": 13115, "genericInsts": 9494, "genericMethodTable": 75923, "types": 46980,
                       "methodSpecs": 97827, "fieldOffsets": 16859, "typeDefinitionsSizes": 16859}
CODE_REGISTRATION = {"genericMethodPointersCount": 75683, "invokerPointersCount": 16451}
EXPECTED = {"generic_method_functions_total": 75923, "method_specs_total": 97827,
            "method_specs_with_direct_row": 75923, "method_specs_without_direct_row": 21904,
            "method_specs_with_class_inst": 80824, "method_specs_with_method_inst": 18468,
            "method_specs_pointer_direct": 75682, "method_specs_pointer_shared_canonical": 13691,
            "method_specs_pointer_unknown_null_pointer": 243, "method_specs_without_pointer": 8454}
# Counts of the record that this rebuild reports beside its own without
# gating on them (the record's generator is not in the repository).
RECORD_INFO = {"generic_insts_total": 9494, "generic_insts_argc_1": 5834, "generic_insts_argc_2": 3033,
               "generic_insts_argc_3": 262, "generic_insts_argc_4plus": 365, "arg_sharing_reference": 4477,
               "arg_sharing_value": 6694, "arg_sharing_unknown": 3693,
               "pointer_unknown_not_canonicalizable": 7021, "pointer_unknown_no_registered_instance": 1190}
FIELD_JOINS = [(4173, 16360, "<IsMultiplayerGame>k__BackingField", 0x4003fe9, 0),
               (3803, 15270, "_availableSceneNames", 0x4003ba7, 72)]
PROVEN = [(90082, 31746, "0x2b5a3bc"), (90084, 31753, "0x2b5b5a0"), (90086, 31759, "0x2b5aab0"),
          (86334, 15142, "0x28f3898"), (86341, 15252, "0x28f9eec")]

# Il2CppTypeEnum
VOID, STRING, PTR, VALUETYPE, CLASS, VAR, ARRAY, GENERICINST, TYPEDBYREF = 0x01, 0x0E, 0x0F, 0x11, 0x12, 0x13, 0x14, \
    0x15, 0x16
FNPTR, OBJECT, SZARRAY, MVAR = 0x1B, 0x1C, 0x1D, 0x1E
PRIMITIVES = {0x02: "bool", 0x03: "char", 0x04: "sbyte", 0x05: "byte", 0x06: "short", 0x07: "ushort", 0x08: "int",
              0x09: "uint", 0x0A: "long", 0x0B: "ulong", 0x0C: "float", 0x0D: "double", 0x18: "IntPtr",
              0x19: "UIntPtr"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def find_code_registration(binary, rel):
    """CodeRegistration located by genericMethodPointersCount followed, two
    words later, by invokerPointersCount."""
    hits = []
    for vaddr, off, size, exe in binary.segs:
        if exe:
            continue
        words = np.frombuffer(binary.data[off:off + size - size % 8], dtype="<u8")
        for h in np.nonzero(words == CODE_REGISTRATION["genericMethodPointersCount"])[0]:
            h = int(h)
            if h + 4 < len(words) and words[h + 3] == CODE_REGISTRATION["invokerPointersCount"]:
                hits.append(vaddr + 8 * h)
    if len(hits) != 1:
        raise ValueError(f"CodeRegistration not unique: {[hex(h) for h in hits]}")
    at = hits[0]
    return {"genericMethodPointersCount_at": at, "genericMethodPointers": rel.get(at + 8),
            "genericAdjustorThunks": rel.get(at + 16), "invokerPointers": rel.get(at + 32)}


class Types:
    """Il2CppType decoding and the static generic-sharing key."""

    def __init__(self, binary, rel, names, insts):
        self.b, self.rel, self.names, self.insts = binary, rel, names, insts
        self._key, self._name = {}, {}

    def read(self, addr):
        data = self.rel.get(addr)
        raw = struct.unpack("<Q", self.b.read(addr, 8))[0] if data is None else None
        bits = self.b.read(addr + 8, 4)
        code, flags = bits[2], bits[3]
        return {"data_ptr": data, "data_raw": raw, "type": code, "byref": bool(flags & 0x20)}

    def inst_args(self, inst_addr):
        argc = struct.unpack("<I", self.b.read(inst_addr, 4))[0]
        argv = self.rel.get(inst_addr + 8)
        return [self.rel.get(argv + 8 * k) for k in range(argc)] if argv else []

    def key(self, addr):
        """Sharing key: ('ref',) for reference types, a structural key for value
        types and primitives, None when not canonicalizable."""
        if addr in self._key:
            return self._key[addr]
        t = self.read(addr)
        code = t["type"]
        if t["byref"] or code in (VAR, MVAR, PTR, FNPTR, TYPEDBYREF) or code == VOID:
            k = None
        elif code in (STRING, CLASS, OBJECT, SZARRAY, ARRAY):
            k = ("ref",)
        elif code in PRIMITIVES:
            k = ("prim", code)
        elif code == VALUETYPE:
            k = ("val", t["data_raw"])
        elif code == GENERICINST and t["data_ptr"]:
            gclass = t["data_ptr"]
            definition = self.rel.get(gclass)
            class_inst = self.rel.get(gclass + 8)
            if definition is None:
                k = None
            else:
                d = self.read(definition)
                if d["type"] == CLASS:
                    k = ("ref",)
                elif d["type"] == VALUETYPE and class_inst:
                    args = tuple(self.key(a) for a in self.inst_args(class_inst))
                    k = None if any(a is None for a in args) else ("val", d["data_raw"], args)
                else:
                    k = None
        else:
            k = None
        self._key[addr] = k
        return k

    def name(self, addr):
        if addr in self._name:
            return self._name[addr]
        t = self.read(addr)
        code = t["type"]
        if code in PRIMITIVES:
            n = PRIMITIVES[code]
        elif code == STRING:
            n = "string"
        elif code == OBJECT:
            n = "object"
        elif code in (CLASS, VALUETYPE):
            n = self.names[t["data_raw"]] if t["data_raw"] is not None and t["data_raw"] < len(self.names) else "?"
        elif code == VAR:
            n = f"VAR#{t['data_raw']}"
        elif code == MVAR:
            n = f"MVAR#{t['data_raw']}"
        elif code == SZARRAY and t["data_ptr"]:
            n = self.name(t["data_ptr"]) + "[]"
        elif code == GENERICINST and t["data_ptr"]:
            definition = self.rel.get(t["data_ptr"])
            class_inst = self.rel.get(t["data_ptr"] + 8)
            base_name = self.name(definition) if definition else "?"
            args = ", ".join(self.name(a) for a in self.inst_args(class_inst)) if class_inst else "?"
            n = f"{base_name}<{args}>"
        else:
            n = f"type{code:#x}"
        if t["byref"]:
            n += "&"
        self._name[addr] = n
        return n


def build(root):
    for p, h in base.PINNED.items():
        if base.sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    md = tt.Metadata(root / METADATA)
    names = md.type_names()
    binary = base.Binary(root / base.SO)
    reg = tt.Registration(binary, REGISTRATION_COUNTS)
    rel = reg.rel
    code = find_code_registration(binary, rel)
    insts = reg.pointer_array("genericInsts")
    specs = reg.method_specs()
    types = Types(binary, rel, names, insts)
    gm_ptrs_base = code["genericMethodPointers"]

    def method_pointer(method_index):
        return rel.get(gm_ptrs_base + 8 * method_index, 0) if method_index >= 0 else 0

    table = reg.metadata["genericMethodTable"]
    rows = np.frombuffer(binary.read(table["pointer"], 16 * table["count"]), dtype="<i4").reshape(-1, 4)
    functions, direct = [], {}
    for k, (spec, method_index, invoker, adjustor) in enumerate(rows.tolist()):
        ptr = method_pointer(method_index)
        functions.append({"index": k, "method_spec_index": spec, "method_index": method_index,
                          "invoker_index": invoker, "adjustor_thunk_index": adjustor,
                          "method_pointer": hex(ptr) if ptr else None})
        direct.setdefault(spec, ptr)

    def inst_key(i):
        if i < 0:
            return ()
        args = tuple(types.key(a) for a in types.inst_args(insts[i]))
        return None if any(a is None for a in args) else args

    def inst_names(i):
        return [types.name(a) for a in types.inst_args(insts[i])] if i >= 0 else None

    counts = collections.Counter()
    for i in insts:
        argv = types.inst_args(i)
        counts["generic_insts_total"] += 1
        counts["generic_insts_argc_" + (str(len(argv)) if len(argv) < 4 else "4plus")] += 1
        for a in argv:
            k = types.key(a)
            counts["arg_sharing_" + ("unknown" if k is None else "reference" if k == ("ref",) else "value")] += 1

    canonical, conflicts = {}, 0
    spec_keys = []
    for s, (mdi, ci, mi) in enumerate(specs.tolist()):
        ck, mk = inst_key(ci), inst_key(mi)
        key = None if ck is None or mk is None else (mdi, ck, mk)
        spec_keys.append(key)
        if key is not None and s in direct:
            if key in canonical and direct[canonical[key]] != direct[s]:
                conflicts += 1
            canonical.setdefault(key, s)

    method_rows = {}
    identity = []
    for s, (mdi, ci, mi) in enumerate(specs.tolist()):
        if mdi not in method_rows:
            m = md.method(mdi)
            dt = m["declaring_type"]
            method_rows[mdi] = (m["name"], names[dt] if 0 <= dt < md.typedef_count else None)
        name, declaring = method_rows[mdi]
        row = {"index": s, "method_definition_index": mdi, "method": name, "declaring_type": declaring,
               "class_inst_index": ci, "method_inst_index": mi,
               "class_inst_args": inst_names(ci), "method_inst_args": inst_names(mi)}
        counts["method_specs_total"] += 1
        counts["method_specs_with_class_inst"] += ci >= 0
        counts["method_specs_with_method_inst"] += mi >= 0
        if s in direct:
            counts["method_specs_with_direct_row"] += 1
            ptr = direct[s]
            row["pointer_source"] = "direct_row" if ptr else "unknown_null_pointer"
            row["method_pointer"] = hex(ptr) if ptr else None
        else:
            counts["method_specs_without_direct_row"] += 1
            key = spec_keys[s]
            if key is None:
                row["pointer_source"] = "unknown_not_canonicalizable"
                row["method_pointer"] = None
            elif key in canonical:
                c = canonical[key]
                ptr = direct[c]
                row["pointer_source"] = "shared_canonical" if ptr else "unknown_null_pointer"
                row["canonical_spec"] = c
                row["method_pointer"] = hex(ptr) if ptr else None
            else:
                row["pointer_source"] = "unknown_no_registered_instance"
                row["method_pointer"] = None
        counts["pointer_" + row["pointer_source"]] += 1
        identity.append(row)
    counts["generic_method_functions_total"] = len(functions)
    counts["generic_method_functions_distinct_specs"] = len(direct)
    counts["method_specs_pointer_direct"] = counts["pointer_direct_row"]
    counts["method_specs_pointer_shared_canonical"] = counts["pointer_shared_canonical"]
    counts["method_specs_pointer_unknown_null_pointer"] = counts["pointer_unknown_null_pointer"]
    counts["method_specs_without_pointer"] = (counts["pointer_unknown_null_pointer"]
                                              + counts["pointer_unknown_not_canonicalizable"]
                                              + counts["pointer_unknown_no_registered_instance"])
    counts["canonicalization_conflicts"] = conflicts
    proven = []
    for spec, canon, target in PROVEN:
        r = identity[spec]
        proven.append({"spec": spec, "expected_canonical": canon, "expected_target": target,
                       "pointer_source": r["pointer_source"], "canonical_spec": r.get("canonical_spec"),
                       "method_pointer": r["method_pointer"],
                       "match": r["method_pointer"] == target})
    field_joins = []
    offsets = reg.pointer_array("fieldOffsets")
    for td, field, fname, token, offset in FIELD_JOINS:
        b = md.tables["typeDefinitions"][0] + td * tt.TYPEDEF_SIZE
        field_start = struct.unpack_from("<i", md.data, b + 32)[0]
        name_index, _, ftoken = struct.unpack_from("<iiI", md.data, md.tables["fields"][0] + 12 * field)
        local = field - field_start
        got = struct.unpack("<i", binary.read(offsets[td] + 4 * local, 4))[0]
        field_joins.append({"type_definition_index": td, "declaring_type": names[td], "field_index": field,
                            "field_name": md.string(name_index), "token": hex(ftoken), "offset": got,
                            "match": (md.string(name_index), ftoken, got) == (fname, token, offset)})
    proven += field_joins
    checks = {"counts_equal_record": {k: [counts.get(k), v] for k, v in EXPECTED.items()},
              "counts_all_equal": all(counts.get(k) == v for k, v in EXPECTED.items()),
              "record_info": {k: [counts.get(k, 0), v] for k, v in RECORD_INFO.items()},
              "proven_joins": proven, "proven_joins_match": sum(p["match"] for p in proven)}
    return functions, identity, dict(counts), checks, reg, code


def notes(r):
    k = r["checks"]
    lines = ["# T024/GENERICS/instantiation-identity: reconstrução com os entregáveis versionados (#187)", "",
             "O registro voltou para pendente porque `generic_method_functions.jsonl` e "
             "`method_specs_identity.jsonl`, que a aceitação exige, nunca foram versionados. Esta reconstrução "
             "gera os dois a partir do `libil2cpp.so` e do `global-metadata.dat` fixados "
             "(`tools/recon_t024_generics_identity.py`).", "",
             "## Contagens", "", "| Contagem | Agora | Registro |", "|---|---:|---:|"]
    for key, (now, rec) in k["counts_equal_record"].items():
        lines.append(f"| {key} | {now} | {rec} |")
    c = r["counts"]
    lines += ["", f"Todas iguais: **{'sim' if k['counts_all_equal'] else 'não'}**. Sem ponteiro, por motivo: "
              f"argumentos não canonizáveis {c.get('pointer_unknown_not_canonicalizable', 0)}, sem instância "
              f"registrada {c.get('pointer_unknown_no_registered_instance', 0)}, ponteiro nulo "
              f"{c.get('pointer_unknown_null_pointer', 0)}. Conflitos de canonização: "
              f"{c['canonicalization_conflicts']}.", "",
              "## Onde diverge do registro", "",
              "| Contagem | Agora | Registro |", "|---|---:|---:|"]
    for key, (now, rec) in k["record_info"].items():
        lines.append(f"| {key} | {now} | {rec} |")
    lines += ["",
              "Divergência 1, specs: 28 specs que o registro deixou como \"sem instância registrada\" "
              "encontram aqui uma linha canônica com a mesma chave de compartilhamento. O gerador do registro "
              "(`child2_generics_identity.py`) não está no repositório, então não dá para comparar spec por "
              "spec; os 28 não podem ser nomeados. A regra usada aqui está escrita no código: um tipo por "
              "referência vira `('ref',)` mesmo que contenha VAR/MVAR por dentro (por exemplo `T[]` ou "
              "`IList<T>`), porque em tempo de execução ele é sempre referência; o registro pode ter tratado "
              "alguns desses casos de outro jeito.",
              "",
              "Divergência 2, argumentos: 214 argumentos que são tipos por valor genéricos com VAR/MVAR por "
              "dentro ficam aqui como não canonizáveis; o registro os contou como \"valor\". Mais 3 "
              "argumentos contados aqui como referência o registro contou como valor. Isso só muda a "
              "contagem de argumentos, não as 7.021 specs não canonizáveis, que batem.",
              "",
              "## Junções já provadas", "",
              f"{k['proven_joins_match']} de {len(k['proven_joins'])} conferem:", ""]
    for p in k["proven_joins"]:
        if "field_index" in p:
            lines.append(f"- campo {p['declaring_type']}.{p['field_name']} (índice {p['field_index']}, token "
                         f"{p['token']}) no deslocamento {p['offset']}.")
            continue
        lines.append(f"- spec {p['spec']} → canônico {p['canonical_spec']} (esperado {p['expected_canonical']}), "
                     f"ponteiro {p['method_pointer']} (esperado {p['expected_target']}).")
    lines += ["", "## Como", "",
              f"- MetadataRegistration em {r['registration']['metadata']}; CodeRegistration "
              f"(genericMethodPointersCount) em {r['registration']['code']}. Ponteiros pelas relocações "
              "`R_AARCH64_RELATIVE`.",
              "- `Il2CppType` (16 bytes: dado, tipo em +10, `byref` no bit 5 de +11); `Il2CppGenericClass` +0 é "
              "ponteiro para o tipo da definição, +8 a instância de classe.",
              "- Compartilhamento estático: tipo por referência vira `('ref',)`; tipo por valor fica pelo "
              "typedef e pelos argumentos; VAR, MVAR, PTR, FNPTR e byref não são canonizáveis.", "",
              "## Limites", "",
              "Se o compartilhamento em tempo de execução é igual ao estático não é observável aqui "
              "(`T024/generic_sharing_correctness_unknown`). Evidência STATIC, `game_executed=false`. A tarefa "
              "segue `pending` até revisão independente.", ""]
    return "\n".join(lines)


def files(root):
    functions, identity, counts, checks, reg, code = build(root)
    out = root / OUT
    f_text = "".join(json.dumps(r, sort_keys=True, separators=(",", ":")) + "\n" for r in functions)
    i_text = "".join(json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"
                     for r in identity)
    result = {"schema_version": 1, "task": "T024/GENERICS/instantiation-identity",
              "rebuild": "#187 (deliverables versioned)", "counts": counts, "checks": checks,
              "registration": {"metadata": hex(reg.metadata["address"]),
                               "code": hex(code["genericMethodPointersCount_at"])},
              "deliverables": {"generic_method_functions.jsonl": {"rows": len(functions),
                                                                  "sha256": hashlib.sha256(f_text.encode()).hexdigest()},
                               "method_specs_identity.jsonl": {"rows": len(identity),
                                                               "sha256": hashlib.sha256(i_text.encode()).hexdigest()}},
              "inputs": {p: sha256(root / p) for p in (base.SO, METADATA)},
              "evidence": "STATIC", "game_executed": False, "queue_modified": False,
              "verdict_proposed": "evidence_for_review"}
    return {out / "generic_method_functions.jsonl": f_text, out / "method_specs_identity.jsonl": i_text,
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
    print(json.dumps({"counts_all_equal": result["checks"]["counts_all_equal"],
                      "counts": result["checks"]["counts_equal_record"],
                      "proven": result["checks"]["proven_joins_match"], "all": result["counts"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
