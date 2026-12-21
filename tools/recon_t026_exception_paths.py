#!/usr/bin/env python3
"""Exception regions of the 5 async T026 machines that batch 04 left blocked
on them (#187).

Batch 04 stopped these five (`02001024`, `02001025`, `02001031`, `02001032`,
`02001033`) at the same question: which protected region of the MoveNext goes
to which landing pad, and whether a throw in the body reaches `SetException`.
That data is the function's exception table (`.eh_frame` FDE -> LSDA in
`.gcc_except_table`), which the pinned libil2cpp.so holds.

For each machine this:

1. reads the call-site table of the MoveNext (tools/recon_eh_tables.py):
   every protected range, its landing pad and its catch clauses by C++ type;
2. walks the MoveNext again (tools/recon_t026_movenext_paths.py) with an
   exception edge at every call inside a protected range: the callee may
   throw, so the path also goes to that range's landing pad with x1 = the
   selector the personality gives a managed exception (IL2CPP wraps every
   managed exception in `Il2CppExceptionWrapper`);
3. groups the paths by the first landing pad they took, so each landing pad
   shows where an exception caught there ends: `SetException` (fault),
   a noreturn call (propagate), or elsewhere.

Writes `exception_paths_187.json/.md` next to the earlier files of each
machine (none of them is changed) and reports/recon/t026_exception_paths_187.json.
The queue is not changed. This is evidence for review, not a certified
lifecycle: what the callees throw, and the result of the runtime type check
in each landing pad, stay open conditions.
"""
import argparse
import collections
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_eh_tables as eh  # noqa: E402
import recon_t026_conditional_paths as cp  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402
import recon_t026_movenext_paths as mp  # noqa: E402

ROOT = base.ROOT
TOKENS = ("02001024", "02001025", "02001031", "02001032", "02001033")
SUMMARY = "reports/recon/t026_exception_paths_187.json"
OUT_JSON = "exception_paths_187.json"
OUT_MD = "exception_paths_187.md"
MAX_PATHS = 32768


def classify(path):
    """As classify_async, plus two classes for paths that took an exception
    edge: fault = reached SetException; propagate = ended in a call that does
    not return without reaching SetException (rethrow, resume, terminate)."""
    if path["exceptions"]:
        if any(c.endswith(".SetException") for c in path["calls"]):
            return "fault"
        if path["end"] == "noreturn_call":
            return "propagate"
    return cp.classify_async(path)


def by_landing_pad(paths):
    """First landing pad of each exception path -> class counts and the
    calls that throw into it."""
    out = collections.defaultdict(lambda: {"kinds": collections.Counter(), "from_calls": set()})
    for p in paths:
        if p["exceptions"]:
            call, lp = p["exceptions"][0]
            out[lp]["kinds"][classify(p)] += 1
            out[lp]["from_calls"].add(call)
    return {lp: {"kinds": dict(v["kinds"]), "from_calls": sorted(v["from_calls"])}
            for lp, v in sorted(out.items())}


def handler_of(machine, lp, limit=16):
    """The shared handler a landing pad leads to. IL2CPP emits small stubs per
    landing pad (`b handler`, or a few moves, an `__cxa_end_catch` and a `b`);
    follow moves, calls and unconditional branches until the first compare or
    conditional branch (the selector dispatch), and return the start of the
    straight run that holds it (the last branch target, or the landing pad)."""
    entry, pc = lp, lp
    for _ in range(limit):
        i = machine.insns.get(pc)
        if i is None:
            return entry
        if i.mnemonic == "b" and not i.cc:
            target = i.operands[0].imm
            if not machine.start <= target < machine.stop:
                return entry
            entry = pc = target
            continue
        if i.mnemonic in ("mov", "movz", "bl"):
            pc += 4
            continue
        return entry
    return entry


def prior(root, task, move):
    path = root / "out/recon/tasks" / task["id"] / "prior-batch-04/result.json"
    if not path.is_file():
        return None
    r = json.loads(path.read_text(encoding="utf-8"))
    pc = r.get("pending_candidate") or {}
    return {"move_vaddr_equal": r.get("methods", {}).get("move", {}).get("vaddr") == hex(move["vaddr"]),
            "blocking_unknown": pc.get("blocking_unknown"),
            "blocking_topic": cp.prior_topic(pc.get("reason"))}


def review(root, task, index, binary, reader, plt, offsets):
    tok = task["id"].rsplit("/", 1)[1]
    scope = task["scope"]
    type_name = f"{scope['owner']}+{scope['machine']}"
    state_off = offsets[type_name]["<>1__state"][0]
    move = next(m for m in cp.machine_methods(index, type_name) if m["name"] == "MoveNext")
    fn, sites = reader.call_sites(move["vaddr"])
    stop = index.next_start(move["vaddr"]) or move["vaddr"] + 4
    for s in sites:
        s["selector"] = eh.managed_selector(s["actions"])
    machine = mp.Machine(binary, index, move["vaddr"], stop, state_off, None, sites, MAX_PATHS, plt)
    states, todo, all_paths = {}, {-2, -1, 0}, []
    while todo:
        s = min(todo)
        todo.discard(s)
        paths, truncated = machine.run(s)
        all_paths += paths
        states[s] = {"outcomes": mp.summarize(paths, classify), "paths": len(paths), "truncated": truncated}
        todo |= {p["state_after"] for p in paths if isinstance(p["state_after"], int)} - set(states)
    other = max(states) + 1
    paths, truncated = machine.run(other)
    states[other] = {"outcomes": mp.summarize(paths, classify), "paths": len(paths), "truncated": truncated,
                     "probe": "other"}
    landing = sorted({s["landing_pad"] for s in sites if s["landing_pad"]})
    lp_rows = by_landing_pad(all_paths)
    handler = {lp: handler_of(machine, lp) for lp in landing}
    managed = {s["landing_pad"] for s in sites if s["landing_pad"]
               and any(a["kind"] == "catch" and "Il2CppExceptionWrapper" in (a["type"] or "") for a in s["actions"])}
    for lp, row in lp_rows.items():
        row["catches_managed"] = int(lp, 16) in managed
        row["handler"] = hex(handler[int(lp, 16)])
        row["fault_reachable"] = bool(row["kinds"].get("fault") or row["kinds"].get("end_unnamed"))
    census = json.loads((root / base.CENSUS / f"{tok}.json").read_text(encoding="utf-8"))
    reach = {int(a, 16) for a in census["flow"]["reachable_addresses"]}
    seen = machine.seen
    kinds = collections.Counter(o["kind"] for row in states.values() for o in row["outcomes"])
    types = sorted({a["type"] for s in sites for a in s["actions"] if a["kind"] == "catch"}, key=str)
    reached_lp = [hex(lp) for lp in landing if lp in seen]
    unknowns = [
        {"id": "E1", "unknown": "se cada chamada de fato lança: toda chamada dentro de um trecho protegido ganha a "
                               "aresta de exceção, sem olhar o método chamado"},
        {"id": "E2", "unknown": "resultado da checagem de tipo em tempo de execução no tratador (os dois lados são "
                               "seguidos); exceção C++ que não seja Il2CppExceptionWrapper não é modelada"},
        {"id": "E3", "unknown": "a aresta de exceção é tomada uma vez por tratador em cada caminho"},
    ]
    if any(row["truncated"] for row in states.values()):
        unknowns.append({"id": "E4", "unknown": "limite de caminhos atingido",
                         "states": [str(k) for k, row in states.items() if row["truncated"]]})
    if len(reached_lp) < len(landing):
        unknowns.append({"id": "E5", "unknown": "tratadores que nenhum caminho alcançou",
                         "landing_pads": [hex(lp) for lp in landing if lp not in seen]})
    return {
        "schema_version": 1,
        "task": task["id"],
        "machine": scope["machine"],
        "owner": scope["owner"],
        "type": type_name,
        "movenext": {"vaddr": hex(move["vaddr"]), "token": move["token"], "window": [hex(move["vaddr"]), hex(stop)]},
        "fde_range": [hex(fn[0]), hex(fn[1])],
        "fde_equals_window": [fn[0], fn[1]] == [move["vaddr"], stop],
        "call_sites": [{"start": hex(s["start"]), "end": hex(s["end"]),
                        "landing_pad": hex(s["landing_pad"]) if s["landing_pad"] else None,
                        "actions": s["actions"], "managed_selector": s["selector"] if s["landing_pad"] else None,
                        "handler": hex(handler[s["landing_pad"]]) if s["landing_pad"] else None}
                       for s in sites],
        "catch_types": types,
        "landing_pads": [hex(lp) for lp in landing],
        "handlers": sorted({hex(h) for h in handler.values()}),
        "landing_pads_reached": reached_lp,
        "by_landing_pad": lp_rows,
        "managed_landing_pads": len(managed),
        "managed_landing_pads_reaching_fault": sum(1 for v in lp_rows.values()
                                                   if v["catches_managed"] and v["fault_reachable"]),
        "other_landing_pads": {lp: [a["kind"] + (f":{a['type']}" if a.get("type") else "")
                                    for a in next(x["actions"] for x in sites if x["landing_pad"] == int(lp, 16))]
                               for lp, v in lp_rows.items() if not v["catches_managed"]},
        "prior_batch_04": prior(root, task, move),
        "states": {str(k): states[k] for k in sorted(states)},
        "movenext_kinds": dict(kinds),
        "census": {"reachable": len(reach), "walked": len(seen), "census_reachable_walked": len(reach & seen),
                   "walked_not_in_census": len(seen - reach)},
        "unknowns": unknowns,
        "verdict_proposed": "evidence_for_review",
        "meaning": "mapa trecho→tratador lido da tabela de exceções e caminhos com as arestas de exceção; não "
                   "certifica ciclo de vida nem o aceite do pai T026",
        "semantic_completion": False,
        "game_executed": False,
        "queue_modified": False,
        "inputs": {p: base.sha256(ROOT / p) for p in (base.SO, base.METHODS, mp.DICTIONARY)},
    }


def md(r):
    protected = [s for s in r["call_sites"] if s["landing_pad"]]
    lines = [f"# {r['task']}: regiões de exceção (#187)", "",
             f"- Máquina async `{r['machine']}` de `{r['owner']}`; `MoveNext` em {r['movenext']['vaddr']}.",
             (f"- FDE {r['fde_range'][0]}–{r['fde_range'][1]} "
              f"({'igual' if r['fde_equals_window'] else 'diferente'} à janela do método)."),
             (f"- {len(r['call_sites'])} entradas na tabela de chamadas, {len(protected)} protegidas, "
              f"{len(r['landing_pads'])} tratadores; tipos capturados: "
              + ", ".join(f"`{t}`" for t in r["catch_types"]) + "."),
             (f"- {r['managed_landing_pads_reaching_fault']} de {r['managed_landing_pads']} landing pads que "
              "capturam exceção gerenciada (`Il2CppExceptionWrapper`) chegam "
              + ("a `SetException`" if r["movenext_kinds"].get("fault") else
                 "ao fim com estado -2 pela chamada do builder genérico, sem nome no índice (não dá para "
                 "separar `SetException` de `SetResult`)")
              + " em algum caminho. "
              "Os outros: " + "; ".join(f"{lp} ({', '.join(a)})" for lp, a in r["other_landing_pads"].items())
              + " (a limpeza e o `catch (...)` que protegem o próprio tratador)."), "",
             "## Trecho protegido → tratador", "",
             "| Trecho | Landing pad | Tratador comum | Ações | Seletor gerenciado |", "|---|---|---|---|---:|"]
    for s in protected:
        acts = ", ".join(a["kind"] + (f" `{a['type']}`" if a.get("type") else "") for a in s["actions"])
        lines.append(f"| {s['start']}–{s['end']} | {s['landing_pad']} | {s['handler']} | {acts} | "
                     f"{s['managed_selector']} |")
    lines += ["", "## Onde termina a exceção recebida por cada landing pad", "",
              ("Contagem de caminhos pelo primeiro landing pad tomado. `fault` = chega a `SetException`; "
               "`propagate` = termina numa chamada sem retorno (relançar com `__cxa_throw`, retomar o "
               "desenrolar, terminar), o que inclui o lado falso da checagem de tipo e exceções lançadas "
               "dentro do próprio tratador."), "",
              "| Landing pad | Tratador comum | Desfechos (caminhos) | Chega a SetException | Chamadas que lançam |",
              "|---|---|---|---|---:|"]
    for lp, row in r["by_landing_pad"].items():
        kinds = ", ".join(f"{k} {v}" for k, v in sorted(row["kinds"].items()))
        lines.append(f"| {lp} | {row['handler']} | {kinds} | {'sim' if row['fault_reachable'] else 'não'} | "
                     f"{len(row['from_calls'])} |")
    unreached = [lp for lp in r["landing_pads"] if lp not in r["landing_pads_reached"]]
    if unreached:
        lines.append(f"\nTratadores não alcançados: {', '.join(unreached)}.")
    lines += ["", "## MoveNext por estado de partida", "",
              "| Estado | Desfecho | Via exceção | Fim | Estado depois | Caminhos |", "|---|---|---|---|---|---:|"]
    for s in sorted(r["states"], key=int):
        row = r["states"][s]
        for o in row["outcomes"]:
            lines.append(f"| {s}{' (outro)' if row.get('probe') else ''} | {o['kind']} | "
                         f"{'sim' if o.get('via_exception') else 'não'} | {o['end']} | "
                         f"{cp.fmt_state(o['state_after'])} | {o['paths']} |")
    c = r["census"]
    pb = r["prior_batch_04"]
    lines += ["", "## Conferência", ""]
    if pb:
        lines.append(f"- Lote 04: `MoveNext` no mesmo endereço ({'sim' if pb['move_vaddr_equal'] else 'não'}); "
                     f"o desconhecido bloqueante era {pb['blocking_unknown']} ({pb['blocking_topic']}), "
                     "que a tabela acima responde para o mapa trecho→tratador.")
    lines += [
              (f"- Censo: alcança {c['reachable']} instruções; a caminhada executou {c['walked']} "
               f"({c['census_reachable_walked']} do censo, {c['walked_not_in_census']} fora dele, nos tratadores)."),
              "", "## Desconhecidos", ""]
    for u in r["unknowns"]:
        extra = {k: v for k, v in u.items() if k not in ("id", "unknown")}
        lines.append(f"- {u['id']}: {u['unknown']}" + (f" ({json.dumps(extra, ensure_ascii=False)})" if extra else ""))
    lines += ["", f"**{r['verdict_proposed']}**: {r['meaning']}. A tarefa segue `pending` na fila.", ""]
    return "\n".join(lines)


def build(root):
    for p, h in base.PINNED.items():
        if base.sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    tasks = {t["id"].rsplit("/", 1)[1]: t for t in json.loads((root / base.SHARD).read_text(encoding="utf-8"))["tasks"]
             if t["id"] != "T026"}
    chosen = [tasks[t] for t in TOKENS]
    index = base.Index(root)
    binary = base.Binary(root / base.SO)
    reader = eh.EhReader(binary)
    plt = eh.plt_names(binary)
    offsets = mp.field_offsets(root, [f"{t['scope']['owner']}+{t['scope']['machine']}" for t in chosen])
    results = [review(root, t, index, binary, reader, plt, offsets) for t in chosen]
    summary = {"issue": 187, "children": len(results), "queue_modified": False,
               "rows": [{"task": r["task"], "type": r["type"], "fde_equals_window": r["fde_equals_window"],
                         "protected_ranges": sum(1 for s in r["call_sites"] if s["landing_pad"]),
                         "landing_pads": len(r["landing_pads"]), "landing_pads_reached": len(r["landing_pads_reached"]),
                         "handlers": r["handlers"],
                         "managed_landing_pads": r["managed_landing_pads"],
                         "managed_landing_pads_reaching_fault": r["managed_landing_pads_reaching_fault"],
                         "fault_call_named": bool(r["movenext_kinds"].get("fault")),
                         "other_landing_pads": r["other_landing_pads"],
                         "prior_blocking": (r["prior_batch_04"] or {}).get("blocking_unknown"),
                         "catch_types": r["catch_types"], "movenext_kinds": r["movenext_kinds"],
                         "unknowns": [u["id"] for u in r["unknowns"]]} for r in results]}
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
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t, encoding="utf-8")
    for row in summary["rows"]:
        print(row["task"].rsplit("/", 1)[1], row["fde_equals_window"], row["protected_ranges"], row["landing_pads"],
              row["landing_pads_reached"], row["movenext_kinds"], row["unknowns"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
