#!/usr/bin/env python3
"""Per-state transition summaries for the 28 T026 machines with
`conditional_dependency_pending` (#187).

For each pending child of that disposition, this runs
tools/recon_t026_movenext_paths.py over every method of the machine type
(MoveNext, Dispose, get_Current, Reset, SetStateMachine, .ctor), each in its
own window (from its address to the next known method start), and writes, next
to the files of earlier batches:

- movenext_paths_187.json: per method and per starting state, the distinct
  outcomes (state stored back, value returned, writes to `<>2__current`,
  calls on the path), with path counts and open conditions;
- movenext_paths_187.md: a readable table of the MoveNext transitions.

A summary goes to reports/recon/t026_conditional_paths_187.json.

This is evidence of the measured cut for an independent reviewer. It does not
certify a lifecycle: exception edges are not modeled, conditions that depend on
data other than the state stay open, callee effects are not followed, and the
factory call site is not measured. The queue is not changed.
"""
import argparse
import collections
import hashlib
import json
import re
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_eh_tables as eh  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402
import recon_t026_movenext_paths as mp  # noqa: E402

ROOT = base.ROOT
SUMMARY = "reports/recon/t026_conditional_paths_187.json"
OUT_JSON = "movenext_paths_187.json"
OUT_MD = "movenext_paths_187.md"
DISPOSITION = "conditional_dependency_pending"
EH_MAX_PATHS = 131072
# Sets this tool can measure: summary file, and whether exception edges are followed.
SETS = {
    "conditional": {"summary": SUMMARY, "exceptions": False},
    "scope_required": {"summary": "reports/recon/t026_scope_required_paths_187.json", "exceptions": True},
}


def machine_methods(index, type_name):
    rows = []
    for va, ms in index.by_vaddr.items():
        for m in ms:
            if m["image"] == base.GAME_IMAGE and m["declaring_type"] == type_name:
                rows.append({"name": m["name"], "vaddr": va, "token": m["token"],
                             "method_definition_index": m["method_definition_index"]})
    return sorted(rows, key=lambda r: r["vaddr"])


AWAIT = ("AwaitUnsafeOnCompleted", "AwaitOnCompleted")


CUT = ("loop_bound", "unresolved_br", "leaves_window")


def classify_enumerator(path):
    """yield = MoveNext returns true; finish = returns false; throw = the path
    ends in a call that does not return; cut = the walk stopped before an end
    (loop bound, unresolved BR, left the window); open = return not decided."""
    if path["end"] in CUT:
        return "cut"
    if path["end"] == "noreturn_call":
        return "throw"
    return {1: "yield", 0: "finish"}.get(path["returns"], "open")


def classify_async(path):
    """For an async MoveNext the return is void: what counts is the builder.
    fault = SetException on the path; complete = SetResult; suspend = a state
    of 0 or more stored and the path returns (await pending); end_unnamed =
    state -2 stored and the path returns, but the builder call is a generic
    instance the method index does not name, so complete and fault are not
    told apart; throw = ends in a call that does not return; cut = as for
    enumerators; open = none of these."""
    calls = path["calls"]
    if path["end"] in CUT:
        return "cut"
    if any(c.endswith(".SetException") for c in calls):
        return "fault"
    if any(c.endswith(".SetResult") for c in calls):
        return "complete"
    if path["end"] == "noreturn_call":
        return "throw"
    if path["end"] == "ret" and isinstance(path["state_after"], int):
        if path["state_after"] >= 0:
            return "suspend"
        if path["state_after"] == -2:
            return "end_unnamed"
    return "open"


def flatten(states):
    """One line per (start state, outcome) for tables and counts."""
    for s, row in states.items():
        for o in row["outcomes"]:
            yield s, o


def prior_topic(reason):
    text = (reason or "").lower()
    if "jump table" in text or "jump-table" in text:
        return "jump_table"
    if "landing" in text or "exception" in text or "protected region" in text:
        return "exception_regions"
    return "other" if text else None


def diffable_fields(root, owner, machine):
    """Field name -> offset of the machine as the DiffableCs dump declares it."""
    path = root / "out/cpp2il/DiffableCs/Assembly-CSharp" / (owner.replace(".", "/") + ".cs")
    if not path.is_file():
        return None, None
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    fields, inside = {}, False
    for line in lines:
        if not inside:
            inside = re.search(r"\b(class|struct) " + re.escape(machine) + r"\b", line) is not None
            continue
        if line.strip() == "}" and line.startswith("\t}"):
            break
        m = re.search(r"\s(\S+); //Field offset: (0x[0-9A-Fa-f]+)", line)
        if m:
            fields[m.group(1)] = hex(int(m.group(2), 16))
    return str(path.relative_to(root)), fields


def cross_check(root, task, binary, move, seen, outcomes, with_eh=False):
    tok = task["id"].rsplit("/", 1)[1]
    scope = task["scope"]
    out = {}
    census_path = root / base.CENSUS / f"{tok}.json"
    if census_path.is_file():
        census = json.loads(census_path.read_text(encoding="utf-8"))
        insp = census["inspection"]
        reach = {int(a, 16) for a in census["flow"]["reachable_addresses"]}
        lo, hi = int(insp["start"], 16), int(insp["exclusive_stop"], 16)
        out["census"] = {
            "window_equal": move.get("window") == [hex(lo), hex(hi)],
            "bytes_sha256_equal": hashlib.sha256(binary.read(lo, hi - lo)).hexdigest() == insp["sha256"],
            "census_reachable": len(reach),
            "walked": len(seen),
            "census_reachable_walked": len(reach & seen),
            "walked_not_in_census": len(seen - reach),
        }
    for prior in sorted((root / "out/recon/tasks" / task["id"]).glob("prior-batch-*/result.json")):
        r = json.loads(prior.read_text(encoding="utf-8"))
        pc = r.get("pending_candidate") or {}
        windows = re.findall(r"(0x[0-9a-f]+)\.\.(0x[0-9a-f]+)", r.get("scope", ""))
        topic = prior_topic(pc.get("reason"))
        unresolved = sum(o["paths"] for _, o in outcomes if o["end"] == "unresolved_br")
        answer = None
        if topic == "jump_table":
            answer = ("the state dispatch is read from the jump table in libil2cpp.so"
                      + ("; a BR indexed by data other than the state stays unresolved (U7)" if unresolved else ""))
        elif topic == "exception_regions":
            answer = ("exception edges read from the binary's exception table" if with_eh
                      else "not answered: exception edges are not modeled here (U1)")
        out[prior.parent.name.replace("-", "_")] = {
            "move_vaddr_equal": r.get("methods", {}).get("move", {}).get("vaddr") == move.get("vaddr"),
            "window_in_scope": list(windows[0]) if windows else None,
            "window_equal": (list(windows[0]) == move.get("window")) if windows else None,
            "blocking_unknown": pc.get("blocking_unknown"),
            "blocking_topic": topic,
            "this_walk": answer,
        }
    path, fields = diffable_fields(root, scope["owner"], scope["machine"])
    if fields is not None:
        out["diffable_cs"] = {"file": path, "fields": fields}
    return out


def classify_with_exceptions(base_classify):
    """Paths that took an exception edge: fault if they reach SetException,
    propagate if they end in a call that does not return (after the
    `finally`), else the base class."""
    def classify(path):
        if path.get("exceptions"):
            if any(c.endswith(".SetException") for c in path["calls"]):
                return "fault"
            if path["end"] == "noreturn_call":
                return "propagate"
        return base_classify(path)
    return classify


def review(root, task, index, binary, offsets, eh_ctx=None):
    """eh_ctx: optional (EhReader, plt names): the MoveNext then also follows
    the exception edges of its call-site table."""
    scope = task["scope"]
    type_name = f"{scope['owner']}+{scope['machine']}"
    fields = offsets.get(type_name, {})
    state_off = fields.get("<>1__state", (None,))[0]
    current_off = fields.get("<>2__current", (None,))[0]
    kind = fields.get("<>1__state", (None, None))[1]
    is_async = kind == "struct"
    classify = classify_async if is_async else classify_enumerator
    if eh_ctx:
        classify = classify_with_exceptions(classify)
    eh_info = None
    methods = sorted(machine_methods(index, type_name), key=lambda m: (m["name"] != "MoveNext", m["vaddr"]))
    analyses, move_seen, move_states = {}, set(), (-2, -1, 0)
    for m in methods:
        stop = index.next_start(m["vaddr"]) or m["vaddr"] + 4
        if state_off is None:
            analyses[m["name"]] = {"error": "campo <>1__state não achado no dicionário T023"}
            continue
        is_move = m["name"] == "MoveNext"
        extra = {}
        if is_move and eh_ctx:
            reader, plt = eh_ctx
            fn, sites = reader.call_sites(m["vaddr"])
            for site in sites:
                site["selector"] = eh.managed_selector(site["actions"])
            extra = {"eh_sites": sites, "max_paths": EH_MAX_PATHS, "plt": plt, "eh_once": "run", "merge_loops": True}
            eh_info = {"fde_range": [hex(fn[0]), hex(fn[1])] if fn else None, "sites": sites}
        states, lexical, seen = mp.analyze(binary, index, m["vaddr"], stop, state_off, current_off,
                                           classify if is_move else None,
                                           seeds=(-2, -1, 0) if is_move else move_states, **extra)
        if is_move:  # the other methods start from every state MoveNext reached, except the probe
            move_states = tuple(int(k) for k, row in states.items() if not row.get("probe"))
        if is_async:
            for row in states.values():
                for o in row["outcomes"]:
                    o["returns"] = "void"
        analyses[m["name"]] = {"vaddr": hex(m["vaddr"]), "window": [hex(m["vaddr"]), hex(stop)],
                               "token": m["token"], "states": states,
                               "lexical_state_immediates_not_reached": lexical,
                               "executed_instructions": len(seen)}
        if m["name"] == "MoveNext":
            move_seen = seen
    move = analyses.get("MoveNext", {}).get("states", {})
    outcomes = list(flatten(move))
    crosscheck = cross_check(root, task, binary, analyses.get("MoveNext", {}), move_seen, outcomes,
                             with_eh=eh_ctx is not None)
    field_hex = {k: hex(v[0]) for k, v in sorted(fields.items(), key=lambda kv: kv[1][0])}
    if "diffable_cs" in crosscheck:
        dc = crosscheck["diffable_cs"]["fields"]
        crosscheck["diffable_cs"]["fields_equal"] = dc == field_hex
        crosscheck["diffable_cs"]["differences"] = {k: [dc.get(k), field_hex.get(k)]
                                                    for k in sorted(set(dc) | set(field_hex))
                                                    if dc.get(k) != field_hex.get(k)}
        del crosscheck["diffable_cs"]["fields"]
    ends = collections.Counter(o["end"] for _, o in outcomes)
    kinds = collections.Counter(o["kind"] for _, o in outcomes)
    lexical = analyses.get("MoveNext", {}).get("lexical_state_immediates_not_reached", [])
    truncated = sorted(s for s, row in move.items() if row["truncated"])
    open_conds = max((o["max_open_conditions"] for _, o in outcomes), default=0)
    u1 = {"id": "U1", "unknown": "arestas de exceção não modeladas; landing pads só aparecem quando alcançados por "
                                "desvio comum"}
    exceptions = None
    if eh_info is not None:
        landing = sorted({x["landing_pad"] for x in eh_info["sites"] if x["landing_pad"]})
        exceptions = {"fde_range": eh_info["fde_range"],
                      "fde_equals_window": eh_info["fde_range"] == analyses.get("MoveNext", {}).get("window"),
                      "protected_ranges": sum(1 for x in eh_info["sites"] if x["landing_pad"]),
                      "landing_pads": [hex(lp) for lp in landing],
                      "landing_pads_reached": [hex(lp) for lp in landing if lp in move_seen]}
        u1 = {"id": "U1", "unknown": "arestas de exceção lidas da tabela do binário, tomadas uma vez por landing pad "
                                    "em cada estado de partida; se cada chamada protegida de fato lança não é "
                                    "provado"}
    unknowns = [
        u1,
        {"id": "U2", "unknown": "condições que dependem de dados além do estado ficam abertas (os dois lados são "
                               "seguidos)", "max_open_conditions_on_a_path": open_conds},
        {"id": "U3", "unknown": "efeitos dos métodos chamados não foram seguidos"},
        {"id": "U4", "unknown": "chamada da fábrica (quem cria e inicia a máquina) não medida neste lote"},
    ]
    if ends.get("loop_bound"):
        unknowns.append({"id": "U5", "unknown": "caminhos cortados pelo limite de laço (laço dentro do MoveNext)",
                         "count": ends["loop_bound"]})
    if truncated:
        unknowns.append({"id": "U6", "unknown": "limite de caminhos atingido; resumo parcial nestes estados",
                         "states": truncated})
    if ends.get("unresolved_br"):
        unknowns.append({"id": "U7", "unknown": "desvio indireto BR sem alvo resolvido",
                         "count": ends["unresolved_br"]})
    if kinds.get("open"):
        unknowns.append({"id": "U9", "unknown": "desfechos sem classe decidida pelos bytes (retorno ou chamada "
                                               "do builder não determinados)", "count": kinds["open"]})
    if kinds.get("end_unnamed"):
        unknowns.append({"id": "U11", "unknown": "fim com estado -2 em que a chamada do builder é instância genérica "
                                                "sem nome no índice; conclusão e falha não foram separadas",
                         "count": kinds["end_unnamed"]})
    census = crosscheck.get("census", {})
    gap = census.get("census_reachable", 0) - census.get("census_reachable_walked", 0)
    if gap:
        unknowns.append({"id": "U12", "unknown": "endereços que o censo alcança e nenhum caminho percorrido executou "
                                                "(atrás de corte de laço ou só por exceção)", "count": gap})
    if lexical:
        unknowns.append({"id": "U10", "unknown": "imediatos gravados no deslocamento do estado que nenhum caminho "
                                                "percorrido grava (podem ser gravações em outro objeto)",
                         "values": lexical})
    if any("BLR (indirect)" in o["calls"] for _, o in outcomes):
        unknowns.append({"id": "U8", "unknown": "chamada indireta BLR no MoveNext (delegate ou despacho virtual)"})
    return {
        "schema_version": 1,
        "task": task["id"],
        "machine": scope["machine"],
        "owner": scope["owner"],
        "machine_kind": scope["kind"],
        "type": type_name,
        "type_kind": kind,
        "disposition": scope["disposition"],
        "fields": field_hex,
        "methods": analyses,
        "movenext_states": sorted(move, key=int),
        "movenext_ends": dict(ends),
        "movenext_kinds": dict(kinds),
        "unknowns": unknowns,
        "cross_check": crosscheck,
        **({"exceptions": exceptions} if exceptions is not None else {}),
        "verdict_proposed": "evidence_for_review",
        "meaning": "corte medido dos bytes para revisão independente; não certifica ciclo de vida nem o aceite "
                   "do pai T026",
        "semantic_completion": False,
        "game_executed": False,
        "queue_modified": False,
        "inputs": {p: base.sha256(ROOT / p) for p in (base.SO, base.METHODS, mp.DICTIONARY)},
    }


def short_name(c):
    """`Ns.Type.Method` -> `Type.Method` (constructors kept as `Type..ctor`)."""
    for ctor in ("..ctor", "..cctor"):
        if c.endswith(ctor):
            return c[:-len(ctor)].rsplit(".", 1)[-1] + ctor
    typ, _, method = c.rpartition(".")
    return (typ.rsplit(".", 1)[-1] + "." + method) if typ else c


def short_calls(calls, limit=4):
    named = [short_name(c) for c in calls if not c.startswith(("native:", "managed:", "import:"))]
    more = len(named) - limit
    return ", ".join(named[:limit]) + (f" (+{more})" if more > 0 else "")


def fmt_state(v):
    return {"unchanged": "inalterado", "unknown": "não constante"}.get(v, str(v))


def method_label(name):
    return re.sub(r"^(?:[A-Za-z0-9_]+\.)+(?=I[A-Z])", "", name)


def other_methods_md(r):
    lines = []
    for name, a in r["methods"].items():
        if name == "MoveNext" or "states" not in a:
            continue
        seen = {json.dumps([(o["end"], o["state_after"], o["returns"], o["calls"]) for o in row["outcomes"]])
                for row in a["states"].values()}
        label = method_label(name)
        if len(seen) == 1:
            row = next(iter(a["states"].values()))
            ends = "; ".join(f"{o['end']}, estado {fmt_state(o['state_after'])}"
                             + (f", chama {short_calls(o['calls'])}" if short_calls(o["calls"]) else "")
                             for o in row["outcomes"])
            lines.append(f"- `{label}`: igual em todos os estados ({ends}).")
        else:
            parts = []
            for s in sorted(a["states"], key=int):
                outs = a["states"][s]["outcomes"]
                parts.append(f"{s} → " + " / ".join(f"estado {fmt_state(o['state_after'])}"
                                                   + (f" ({short_calls(o['calls'], 2)})" if short_calls(o["calls"])
                                                      else "") for o in outs))
            lines.append(f"- `{label}`: depende do estado: " + "; ".join(parts) + ".")
    return lines


def md(r):
    async_ = r["type_kind"] == "struct"
    lines = [f"# {r['task']}: transições medidas (#187)", "",
             (f"- Máquina `{r['machine']}` de `{r['owner']}` ({r['machine_kind']}, "
              f"{'async, struct' if async_ else 'enumerador, classe'})."),
             f"- Campos: {', '.join(f'`{k}` {v}' for k, v in r['fields'].items())}.",
             (f"- Estados de partida do MoveNext: {', '.join(r['movenext_states'])} "
              f"(o último é a sonda \"outro\")."), "",
             "## MoveNext por estado de partida", "",
             "| Estado | Desfecho | Fim | Estado depois | " + ("" if async_ else "Retorno | `<>2__current` | ")
             + "Chamadas nomeadas | Caminhos |",
             "|---|---|---|---|" + ("" if async_ else "---|---|") + "---|---:|"]
    move = r["methods"].get("MoveNext", {}).get("states", {})
    for s in sorted(move, key=int):
        for o in move[s]["outcomes"]:
            cells = [f"{s}{' (outro)' if move[s].get('probe') else ''}", o.get("kind", ""), o["end"],
                     fmt_state(o["state_after"])]
            if not async_:
                cells += [str(o["returns"]), ", ".join(o["current_writes"]) or "—"]
            cells += [short_calls(o["calls"]) or "—", str(o["paths"])]
            lines.append("| " + " | ".join(cells) + " |")
    lines += ["", "## Outros métodos da máquina", ""] + (other_methods_md(r) or ["- nenhum"])
    c = r["cross_check"]
    lines += ["", "## Conferência", ""]
    if "census" in c:
        k = c["census"]
        lines.append(f"- Censo de fluxo: janela {'igual' if k['window_equal'] else 'diferente'}, bytes "
                     f"{'iguais' if k['bytes_sha256_equal'] else 'diferentes'}; o censo alcança "
                     f"{k['census_reachable']} instruções, a caminhada executou {k['walked']} "
                     f"({k['census_reachable_walked']} delas no censo, {k['walked_not_in_census']} fora dele).")
    if "diffable_cs" in c:
        d = c["diffable_cs"]
        lines.append(f"- DiffableCs (`{d['file']}`): campos e deslocamentos "
                     + ("iguais aos do dicionário T023." if d["fields_equal"]
                        else f"diferentes: {json.dumps(d['differences'], ensure_ascii=False)}."))
    for key in sorted(k for k in c if k.startswith("prior_batch_")):
        pb = c[key]
        line = (f"- Lote {key.rsplit('_', 1)[1]} anterior: MoveNext no mesmo endereço "
                f"({'sim' if pb['move_vaddr_equal'] else 'não'})"
                + ("" if pb["window_equal"] is None else f", mesma janela ({'sim' if pb['window_equal'] else 'não'})"))
        if pb["blocking_unknown"]:
            line += f"; desconhecido bloqueante {pb['blocking_unknown']} ({pb['blocking_topic']})"
            if pb["this_walk"]:
                line += f": {pb['this_walk']}"
        lines.append(line + ".")
    if r.get("exceptions"):
        e = r["exceptions"]
        lines.append(f"- Tabela de exceções: FDE {e['fde_range'][0]}–{e['fde_range'][1]} "
                     f"({'igual' if e['fde_equals_window'] else 'diferente'} à janela), "
                     f"{e['protected_ranges']} trechos protegidos, {len(e['landing_pads_reached'])} de "
                     f"{len(e['landing_pads'])} landing pads alcançados.")
    lines += ["", "## Desconhecidos", ""]
    for u in r["unknowns"]:
        extra = {k: v for k, v in u.items() if k not in ("id", "unknown")}
        lines.append(f"- {u['id']}: {u['unknown']}" + (f" ({json.dumps(extra, ensure_ascii=False)})" if extra else ""))
    lines += ["", f"**{r['verdict_proposed']}**: {r['meaning']}. A tarefa segue `pending` na fila.", ""]
    return "\n".join(lines)


def select(root, which):
    """The pending children of one set: `conditional` = the disposition
    conditional_dependency_pending; `scope_required` = the scope review's
    required_candidate (PR #288) plus the machines the 2026-12-22 scope
    decisions put in scope (PR #291)."""
    tasks = [t for t in json.loads((root / base.SHARD).read_text(encoding="utf-8"))["tasks"]
             if t["id"] != "T026" and t["state"] == "pending"]
    if which == "conditional":
        return [t for t in tasks if t["scope"].get("disposition") == DISPOSITION]
    scope = json.loads((root / "reports/recon/t026_scope_review_187.json").read_text(encoding="utf-8"))["rows"]
    decided = json.loads((root / "reports/recon/t026_scope_decisions_187.json").read_text(encoding="utf-8"))["rows"]
    wanted = ({r["task"] for r in scope if r["proposal"] == "required_candidate"}
              | {r["task"] for r in decided if r["decision"] == "required"})
    return [t for t in tasks if t["id"] in wanted]


def prior_of(r):
    keys = sorted(k for k in r["cross_check"] if k.startswith("prior_batch_"))
    return r["cross_check"][keys[-1]] if keys else {}


def build(root, which="conditional"):
    for p, h in base.PINNED.items():
        if base.sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    tasks = select(root, which)
    index = base.Index(root)
    binary = base.Binary(root / base.SO)
    eh_ctx = (eh.EhReader(binary), eh.plt_names(binary)) if SETS[which]["exceptions"] else None
    offsets = mp.field_offsets(root, [f"{t['scope']['owner']}+{t['scope']['machine']}" for t in tasks])
    results = [review(root, t, index, binary, offsets, eh_ctx) for t in sorted(tasks, key=lambda t: t["id"])]
    summary = {"issue": 187, "children": len(results), "queue_modified": False,
               "rows": [{"task": r["task"], "type": r["type"], "kind": r["machine_kind"],
                         "methods": list(r["methods"]), "movenext_states": r["movenext_states"],
                         "movenext_ends": r["movenext_ends"], "movenext_kinds": r["movenext_kinds"],
                         "unknowns": [u["id"] for u in r["unknowns"]],
                         "census_window_and_bytes_equal": r["cross_check"].get("census", {}).get("window_equal") is True
                         and r["cross_check"].get("census", {}).get("bytes_sha256_equal") is True,
                         "diffable_fields_equal": r["cross_check"].get("diffable_cs", {}).get("fields_equal"),
                         "prior_blocking": prior_of(r).get("blocking_unknown"),
                         "prior_blocking_topic": prior_of(r).get("blocking_topic"),
                         **({"landing_pads": len(r["exceptions"]["landing_pads"]),
                             "landing_pads_reached": len(r["exceptions"]["landing_pads_reached"])}
                            if r.get("exceptions") else {})}
                        for r in results]}
    return results, summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--set", choices=sorted(SETS), default="conditional")
    args = parser.parse_args(argv)
    results, summary = build(args.root, args.set)
    files = {}
    for r in results:
        folder = args.root / "out/recon/tasks" / r["task"]
        files[folder / OUT_JSON] = json.dumps(r, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
        files[folder / OUT_MD] = md(r)
    files[args.root / SETS[args.set]["summary"]] = json.dumps(summary, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    if args.check:
        stale = [str(p) for p, t in files.items() if not p.is_file() or p.read_text(encoding="utf-8") != t]
        print("\n".join(stale), file=sys.stderr)
        return 1 if stale else 0
    for p, t in files.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t, encoding="utf-8")
    for row in summary["rows"]:
        print(row["task"].rsplit("/", 1)[1], row["type"].rsplit(".", 1)[-1][:50], row["movenext_states"],
              row["movenext_kinds"], row["unknowns"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
