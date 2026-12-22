#!/usr/bin/env python3
"""Re-measure the 9 T025 scene-load callbacks that are `ready` (#187).

Each of these handlers already has a contract from earlier sessions (commit
94b5ce65b and later llvm-objdump / direct-byte readings), but none has had its
claims checked against the bytes by a second reading. For each one this tool,
from the pinned libil2cpp.so only:

- takes the body from the .eh_frame FDE of the method (start, end, LSDA), not
  from the next metadata method, and checks the bytes of that range;
- lists every direct call (`bl`) and tail call (`b` out of the body) with the
  method index name;
- lists the instance-field offsets read and written through `this` (x0 at
  entry and the registers copied from it);
- walks every path (recon_t026_movenext_paths with exception edges and
  bounded switches) and records the ends;
- compares with the contract: every call target and every `this` field offset
  the bytes show must appear in the contract text, and every code address the
  contract names inside the body must be an instruction there.

Writes rereview_187.json/.md in each handler folder and
reports/recon/t025_handler_rereview_187.json. This is a re-measurement for
the independent review, not that review; the queue is not changed.
"""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_eh_tables as eh  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402
import recon_t026_movenext_paths as mp  # noqa: E402

ROOT = base.ROOT
SHARD = "reports/recon/tasks/T025.json"
SUMMARY = "reports/recon/t025_handler_rereview_187.json"
OUT_JSON = "rereview_187.json"
OUT_MD = "rereview_187.md"
CONTRACT = "method-contract.json"
HEX = re.compile(r"0x[0-9a-fA-F]+")
OFFSET_WORD = re.compile(r"(?:offset|deslocamento|\+)\s*(0x[0-9a-fA-F]+)", re.I)
THIS_REGS0 = {0}


def ready_handlers(root):
    tasks = json.loads((root / SHARD).read_text(encoding="utf-8"))["tasks"]
    return [t for t in tasks if t["id"].startswith("T025/HANDLER/") and t["state"] == "ready"]


def vaddr_of(task):
    return int(task["scope"]["method_identity"]["vaddr"], 16)


def name_of(index, va):
    names = index.names(va)
    return names[0].split("|", 1)[1] if names else None


def this_fields(insns):
    """Offsets read and written through `this`: x0 at entry and registers
    copied from it by `mov`, until a register is written by anything else.
    A linear reading of the body: good for listing, not for proving a path."""
    alias, reads, writes = set(THIS_REGS0), collections.Counter(), collections.Counter()
    for pc in sorted(insns):
        i = insns[pc]
        ops = i.operands
        if i.mnemonic in ("ldr", "ldrb", "ldrh", "ldrsw", "ldur", "ldp", "str", "strb", "strh", "stur", "stp") \
                and ops[-1].type == mp.A.ARM64_OP_MEM and mp.Machine.reg_index(ops[-1].mem.base) in alias \
                and ops[-1].mem.index == 0:
            (writes if i.mnemonic.startswith("st") else reads)[ops[-1].mem.disp] += 1
        if i.mnemonic == "mov" and len(ops) == 2 and ops[1].type == mp.A.ARM64_OP_REG \
                and mp.Machine.reg_index(ops[1].reg) in alias:
            alias.add(mp.Machine.reg_index(ops[0].reg))
            continue
        if i.mnemonic in ("bl", "blr"):
            alias &= set(range(19, 29))  # caller-saved registers do not survive a call
            continue
        if ops and ops[0].type == mp.A.ARM64_OP_REG and not i.mnemonic.startswith(("st", "cmp", "cmn", "tst", "cb", "tb")) \
                and not (i.mnemonic.startswith("b") and len(i.mnemonic) <= 4):
            alias.discard(mp.Machine.reg_index(ops[0].reg))
            if i.mnemonic == "ldp" and len(ops) == 3:
                alias.discard(mp.Machine.reg_index(ops[1].reg))
    return dict(reads), dict(writes)


_SECTIONS = {}
_PLT = {}


def index_section(index, va):
    return _SECTIONS["binary"].section_of(va)


def plt_name(va):
    name = _PLT.get(va)
    return f"import:{name}" if name else None


def calls_of(index, insns, lo, hi):
    out = []
    for pc in sorted(insns):
        i = insns[pc]
        if i.mnemonic == "bl" or (i.mnemonic == "b" and not i.cc and not lo <= i.operands[0].imm < hi):
            target = i.operands[0].imm
            section = index_section(index, target)
            name = name_of(index, target) or plt_name(target)
            out.append({"site": hex(pc), "target": hex(target), "kind": "call" if i.mnemonic == "bl" else "tail",
                        "name": name, "section": section,
                        "role": "managed" if section == "il2cpp" else "import" if section == ".plt"
                        else "runtime_helper"})
        elif i.mnemonic in ("blr", "br"):
            out.append({"site": hex(pc), "kind": "indirect_" + i.mnemonic, "register": i.op_str})
    return out


def contract_text(folder):
    """Every text file of the handler's earlier package except this tool's
    outputs: the claims to compare against."""
    parts = []
    for p in sorted(folder.iterdir()):
        if p.is_file() and p.suffix in (".json", ".jsonl", ".md") and not p.name.startswith("rereview_"):
            parts.append(p.read_text(encoding="utf-8", errors="replace"))
    return "\n".join(parts)


def claimed_call_pairs(folder):
    """(site, target) pairs the earlier package states, from any JSON object
    with both keys as hex strings."""
    pairs = set()

    def walk(x):
        if isinstance(x, dict):
            site, target = x.get("site") or x.get("call_site"), x.get("target")
            if isinstance(site, str) and isinstance(target, str) and HEX.fullmatch(site) and HEX.fullmatch(target):
                pairs.add((int(site, 16), int(target, 16)))
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    for p in sorted(folder.glob("*.json")):
        if not p.name.startswith("rereview_"):
            try:
                walk(json.loads(p.read_text(encoding="utf-8")))
            except json.JSONDecodeError:
                continue
    return pairs


def review(root, task, index, binary, reader, plt):
    va = vaddr_of(task)
    folder = root / "out/recon/tasks" / task["id"]
    fn = reader.function(va)
    lo, hi = (fn[0], fn[1]) if fn else (va, index.next_start(va))
    meta_stop = index.next_start(va)
    m = mp.Machine(binary, index, lo, hi, None, None)
    insns = m.insns
    calls = calls_of(index, insns, lo, hi)
    reads, writes = this_fields(insns)
    fn_lsda, sites = reader.call_sites(va)
    for s in sites:
        s["selector"] = eh.managed_selector(s["actions"])
    states, _, seen = mp.analyze(binary, index, lo, hi, None, None, seeds=(0,), eh_sites=sites,
                                 max_paths=4096, plt=plt, eh_once="run", merge_loops=True, switches=True)
    run = states["0"]
    text = contract_text(folder)
    text_hex = {int(h, 16) for h in HEX.findall(text)}
    text_lower = text.lower()
    # only managed targets are claims the contract must make: IL2CPP runtime
    # helpers in .text (metadata init, class init, write barrier, null throw)
    # and imports are described by role, if at all
    named_calls = [c for c in calls if c.get("target") and c["role"] == "managed"]
    missing_calls = [c for c in named_calls
                     if int(c["target"], 16) not in text_hex
                     and not (c["name"] and c["name"].rsplit(".", 1)[-1].lower() in text_lower)]
    field_offsets = sorted(set(reads) | set(writes))
    claimed_offsets = {int(h, 16) for h in OFFSET_WORD.findall(text)}
    missing_fields = [hex(o) for o in field_offsets if o not in claimed_offsets and o not in text_hex]
    in_body = sorted(h for h in text_hex if lo <= h < hi)
    not_insn = [hex(h) for h in in_body if h not in insns]
    window_sha = None
    contract_path = folder / CONTRACT
    if contract_path.is_file():
        bw = json.loads(contract_path.read_text(encoding="utf-8")).get("bounded_window") or {}
        if bw.get("sha256") and bw.get("start") == hex(lo) and bw.get("exclusive_stop") == hex(hi):
            window_sha = bw["sha256"] == hashlib.sha256(binary.read(lo, hi - lo)).hexdigest()
    byte_pairs = {(int(c["site"], 16), int(c["target"], 16)) for c in calls if c.get("target")}
    claimed = claimed_call_pairs(folder)
    claimed_in_body = {pair for pair in claimed if lo <= pair[0] < hi}
    claimed_wrong = sorted(f"{hex(a)}→{hex(b)}" for a, b in claimed_in_body - byte_pairs)
    landing = sorted({s["landing_pad"] for s in sites if s["landing_pad"]})
    unseen = sorted(a for a in insns if a not in seen)
    checks = {
        "fde_found": fn is not None,
        "body_equals_metadata_window": (lo, hi) == (va, meta_stop),
        "calls_not_in_contract": missing_calls,
        "this_offsets_not_in_contract": missing_fields,
        "contract_addresses_in_body_not_instructions": not_insn,
        "contract_window_sha256_equal": window_sha,
        "contract_call_pairs_checked": len(claimed_in_body),
        "contract_call_pairs_not_in_bytes": claimed_wrong,
        "instructions_not_reached": len(unseen),
        "paths_truncated": run["truncated"],
    }
    consistent = not (missing_calls or missing_fields or not_insn or claimed_wrong or run["truncated"]
                      or window_sha is False)
    return {
        "schema_version": 1,
        "task": task["id"],
        "method": f"{task['scope']['method_identity']['declaring_type']}.{task['scope']['method_identity']['name']}",
        "token": task["scope"]["method_identity"]["token"],
        "body": {"fde": [hex(lo), hex(hi)] if fn else None, "metadata_window": [hex(va), hex(meta_stop)],
                 "bytes": hi - lo, "sha256": hashlib.sha256(binary.read(lo, hi - lo)).hexdigest(),
                 "lsda": hex(fn_lsda[2]) if fn_lsda and fn_lsda[2] else None},
        "exception_table": {"call_sites": len(sites), "protected": sum(1 for s in sites if s["landing_pad"]),
                            "landing_pads": [hex(x) for x in landing],
                            "landing_pads_reached": [hex(x) for x in landing if x in seen]},
        "calls": calls,
        "this_fields": {"read": {hex(k): v for k, v in sorted(reads.items())},
                        "written": {hex(k): v for k, v in sorted(writes.items())}},
        "paths": {"outcomes": [{k: o[k] for k in ("end", "returns", "calls", "paths", "max_open_conditions")
                                if k in o} for o in run["outcomes"]],
                  "walked": run["paths"], "merged": run.get("merged_paths", 0), "truncated": run["truncated"],
                  "executed_instructions": len(seen), "instructions": len(insns)},
        "checks": checks,
        "consistent_with_contract": consistent,
        "verdict_proposed": "evidence_for_independent_review",
        "meaning": "re-medição dos bytes para a revisão independente; não é a revisão independente",
        "evidence": "STATIC", "game_executed": False, "queue_modified": False,
    }


def md(r):
    c = r["checks"]
    lines = [f"# {r['task']}: re-medição nos bytes (#187)", "",
             f"- Método: `{r['method']}` ({r['token']}).",
             (f"- Corpo pela FDE: {r['body']['fde'][0]}–{r['body']['fde'][1]} ({r['body']['bytes']} bytes); "
              f"janela do metadata {r['body']['metadata_window'][0]}–{r['body']['metadata_window'][1]} "
              f"({'igual' if c['body_equals_metadata_window'] else 'diferente'})." if r["body"]["fde"]
              else "- Sem FDE: corpo pela janela do metadata."),
             (f"- Tabela de exceções: {r['exception_table']['call_sites']} trechos, "
              f"{r['exception_table']['protected']} protegidos, landing pads "
              f"{', '.join(r['exception_table']['landing_pads']) or 'nenhum'}."), "",
             "## Chamadas", "", "| Local | Tipo | Alvo | Papel | Nome |", "|---|---|---|---|---|"]
    roles = {"managed": "gerenciado", "import": "importação", "runtime_helper": "ajudante do runtime"}
    for k in r["calls"]:
        lines.append(f"| {k['site']} | {k['kind']} | {k.get('target', k.get('register', ''))} | "
                     f"{roles.get(k.get('role'), '—')} | {k.get('name') or '—'} |")
    f = r["this_fields"]
    lines += ["", "## Campos de `this`", "",
              f"- Lidos: {', '.join(f'{k} ({v}×)' for k, v in f['read'].items()) or 'nenhum'}.",
              f"- Gravados: {', '.join(f'{k} ({v}×)' for k, v in f['written'].items()) or 'nenhum'}.", "",
              "## Caminhos", "",
              (f"{r['paths']['walked']} caminhos, {r['paths']['merged']} juntados, "
               f"{r['paths']['executed_instructions']} de {r['paths']['instructions']} instruções executadas"
               f"{', truncado' if r['paths']['truncated'] else ''}."), ""]
    ends = collections.Counter(o["end"] for o in r["paths"]["outcomes"])
    lines.append("Fins: " + ", ".join(f"{k} {v}" for k, v in sorted(ends.items())) + ".")
    lines += ["", "## Comparação com o registro", "",
              f"- Chamadas que os bytes mostram e o registro não cita: "
              f"{', '.join(f'{k['site']} → {k.get('name') or k['target']}' for k in c['calls_not_in_contract']) or 'nenhuma'}.",
              f"- Deslocamentos de `this` que o registro não cita: {', '.join(c['this_offsets_not_in_contract']) or 'nenhum'}.",
              ("" if c["contract_window_sha256_equal"] is None else
               f"- SHA-256 da janela do registro: {'igual' if c['contract_window_sha256_equal'] else 'diferente'} "
               "aos bytes do corpo.\n") +
              f"- Pares local→alvo de chamada que o registro afirma: {c['contract_call_pairs_checked']} conferidos, "
              f"{len(c['contract_call_pairs_not_in_bytes'])} sem a chamada nos bytes"
              f"{(' (' + ', '.join(c['contract_call_pairs_not_in_bytes']) + ')') if c['contract_call_pairs_not_in_bytes'] else ''}.",
              f"- Endereços do registro dentro do corpo que não são instrução: "
              f"{', '.join(c['contract_addresses_in_body_not_instructions']) or 'nenhum'}.", "",
              f"**{'Consistente' if r['consistent_with_contract'] else 'Divergente'} com o registro.** "
              f"{r['meaning'].capitalize()}. A tarefa segue `ready` na fila.", ""]
    return "\n".join(lines)


def build(root):
    for p, h in base.PINNED.items():
        if base.sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    index = base.Index(root)
    binary = base.Binary(root / base.SO)
    reader = eh.EhReader(binary)
    plt = eh.plt_names(binary)
    _SECTIONS["binary"] = binary
    _PLT.clear()
    _PLT.update(plt)
    results = [review(root, t, index, binary, reader, plt) for t in sorted(ready_handlers(root), key=lambda t: t["id"])]
    summary = {"issue": 187, "handlers": len(results), "queue_modified": False,
               "consistent": sum(r["consistent_with_contract"] for r in results),
               "rows": [{"task": r["task"], "method": r["method"], "body": r["body"]["fde"],
                         "body_equals_metadata_window": r["checks"]["body_equals_metadata_window"],
                         "calls": len(r["calls"]), "landing_pads": len(r["exception_table"]["landing_pads"]),
                         "paths": r["paths"]["walked"], "truncated": r["paths"]["truncated"],
                         "calls_not_in_contract": len(r["checks"]["calls_not_in_contract"]),
                         "contract_call_pairs_checked": r["checks"]["contract_call_pairs_checked"],
                         "contract_call_pairs_not_in_bytes": len(r["checks"]["contract_call_pairs_not_in_bytes"]),
                         "this_offsets_not_in_contract": r["checks"]["this_offsets_not_in_contract"],
                         "consistent_with_contract": r["consistent_with_contract"]} for r in results]}
    return results, summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    results, summary = build(args.root)
    files = {}
    for r in results:
        folder = args.root / "out/recon/tasks" / r["task"]
        files[folder / OUT_JSON] = json.dumps(r, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
        files[folder / OUT_MD] = md(r)
    files[args.root / SUMMARY] = json.dumps(summary, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    if args.check:
        stale = [str(p) for p, t in files.items() if not p.is_file() or p.read_text(encoding="utf-8") != t]
        print("\n".join(stale), file=sys.stderr)
        return 1 if stale else 0
    for p, t in files.items():
        p.write_text(t, encoding="utf-8")
    for row in summary["rows"]:
        print(json.dumps(row, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
