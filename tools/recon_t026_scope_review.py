#!/usr/bin/env python3
"""Gather scope evidence for the T026 machines with `unresolved_scope_pending` (#187).

These 21 children were left pending in batches 25/26 because the method index
was missing ("resolve ownership/reachability/dependencies before closure").
For each one this tool records, from the bytes and the shipped asset counts:

- ownership: the owner type, and how many MonoBehaviour instances of it the
  shipped assets hold (reports/recon/dump_coverage.json, `declared.ok`);
- reachability: the method that creates the machine, whether it is a Unity
  message the engine calls by itself (Start, Awake, ...), and its direct
  callers found by a B/BL scan of the binary, followed up to three levels;
- dependencies: every call of the MoveNext window (linear sweep), classified as
  in tools/recon_t026_exclusion_review.py (game, QA, other managed, native
  runtime, imports, unbound indirect).

From that it proposes a scope for each machine. The proposal is evidence for a
person to decide on: it does not change the queue and it does not certify any
lifecycle. Outputs go next to the batch 25/26 files of each child, as
scope_review_187.json and scope_review_187.md, plus a summary in
reports/recon/t026_scope_review_187.json.
"""
import argparse
import collections
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = base.ROOT
COVERAGE = "reports/recon/dump_coverage.json"
SUMMARY = "reports/recon/t026_scope_review_187.json"
OUT_JSON = "scope_review_187.json"
OUT_MD = "scope_review_187.md"
UNITY_MESSAGES = {"Start", "Awake", "OnEnable", "OnDisable", "Update", "LateUpdate", "FixedUpdate",
                  "OnDestroy", "OnApplicationPause", "OnApplicationFocus", "OnMouseDown", "OnMouseUp"}
THIRD_PARTY_OWNERS = {"iTween", "LeanTester", "Reporter"}


def instances(coverage, owner):
    row = coverage["classes"].get(owner)
    if not row:
        return 0
    return int(row.get("declared", {}).get("ok", 0))


def callers_up(index, callers_of, starts, depth=3):
    """Direct callers of `starts`, then their callers, up to `depth` levels."""
    levels, frontier, seen = [], set(starts), set(starts)
    for _ in range(depth):
        level = {}
        for va in frontier:
            for site in callers_of.get(va, []):
                fn = index.containing(site)
                if fn is None or fn in seen:
                    continue
                level[fn] = index.names(fn)
        if not level:
            break
        levels.append(sorted({n.split("|", 1)[1] for names in level.values() for n in names} or
                             {hex(fn) for fn in level}))
        seen |= set(level)
        frontier = set(level)
    return levels


def caller_owner(name):
    """Top-level type of a caller name like 'NS.Type+<M>d__3.MoveNext'."""
    return name.rsplit(".", 1)[0].split("+", 1)[0]


def propose(owner, creator, inst, direct_callers, deps, levels=(), coverage=None):
    short = owner.rsplit(".", 1)[-1]
    message = creator in UNITY_MESSAGES
    used_by = sorted({caller_owner(n) for level in levels for n in level
                      if coverage and instances(coverage, caller_owner(n)) > 0
                      and caller_owner(n).rsplit(".", 1)[-1] not in THIRD_PARTY_OWNERS
                      and not caller_owner(n).startswith("PWC.QA.")})
    if inst == 0 and used_by and short not in THIRD_PARTY_OWNERS:
        return ("required_candidate", "o dono não tem instância própria, mas é chamado (até 3 níveis) por "
                "tipo(s) com instância nos assets: " + ", ".join(used_by))
    if short in THIRD_PARTY_OWNERS:
        if inst == 0 and not direct_callers:
            return ("exclusion_candidate", "biblioteca de terceiros/depuração sem instância nos assets e sem "
                    "chamador direto no binário")
        return ("decision_needed", "biblioteca de terceiros/depuração, mas com instância nos assets ou chamador "
                "direto; decidir se o cliente reimplementado precisa dela")
    if inst > 0 and (message or direct_callers):
        return ("required_candidate", f"{inst} instância(s) nos assets e a máquina é iniciada "
                + ("por mensagem Unity chamada pelo motor" if message else "por código com chamador direto"))
    if inst == 0 and not direct_callers and not message:
        return ("exclusion_candidate", "nenhuma instância nos assets e nenhum chamador direto; possível código "
                "sem uso")
    if inst == 0 and message:
        return ("exclusion_candidate", "o dono não tem instância nos assets, então a mensagem Unity que inicia "
                "a máquina não roda a partir dos assets publicados (pode ser adicionado em tempo de execução)")
    return ("decision_needed", "evidência mista: " + ("chamadores diretos sem instância nos assets"
                                                      if direct_callers else "instâncias sem gatilho achado"))


def review(root, task, index, binary, callers_of, coverage):
    token = task["id"].rsplit("/", 1)[1]
    census = json.loads((root / base.CENSUS / f"{token}.json").read_text(encoding="utf-8"))
    insp = census["inspection"]
    start, stop = int(insp["start"], 16), int(insp["exclusive_stop"], 16)
    swept, branches = base.sweep(binary, start, stop)
    calls = [base.classify_call(c, index, binary) for c in swept]
    by_class = collections.Counter(c["class"] for c in calls)
    owner = task["scope"]["owner"]
    owner_vas, creator = base.owner_method(index, owner, task["scope"]["machine"])
    levels = callers_up(index, callers_of, owner_vas)
    direct = levels[0] if levels else []
    inst = instances(coverage, owner)
    game_callees = sorted({c["names"][0].split("|", 1)[1] for c in calls if c["class"] in ("named_game", "named_qa")})
    proposal, why = propose(owner, creator, inst, direct, by_class, levels, coverage)
    return {
        "schema_version": 1,
        "task": task["id"],
        "machine": task["scope"]["machine"],
        "owner": owner,
        "recorded_disposition": task["scope"]["disposition"],
        "ownership": {"asset_instances_of_owner": inst, "source": COVERAGE},
        "reachability": {"creator_method": f"{owner}.{creator}", "creator_vaddrs": [hex(v) for v in owner_vas],
                         "creator_is_unity_message": creator in UNITY_MESSAGES,
                         "callers_by_level": levels},
        "dependencies": {"calls_by_class": dict(sorted(by_class.items())), "game_and_qa_callees": game_callees,
                         "unbound_indirect_sites": [c["site"] for c in calls if c["class"] == "unbound_indirect"],
                         "window": [insp["start"], insp["exclusive_stop"]],
                         "window_sha256_matches_census": base.hashlib.sha256(
                             binary.read(start, stop - start)).hexdigest() == insp["sha256"],
                         "indirect_branches_br": branches},
        "proposal": {"scope": proposal, "reason": why,
                     "meaning": "proposta para decisão humana; não altera a fila nem certifica ciclo de vida"},
        "limits": ["contagem de instâncias vem do dump de MonoBehaviours dos assets; objetos criados em tempo de "
                   "execução (AddComponent, Instantiate de prefab carregado por nome) não aparecem nela",
                   "chamadores são só chamadas diretas B/BL; chamadas por delegate, reflexão, mensagem Unity ou "
                   "SendMessage não aparecem",
                   "game_executed=false"],
        "queue_modified": False,
    }


def md(r):
    reach = r["reachability"]
    lines = [f"# {r['task']}: evidência de escopo (#187)", "",
             f"- Máquina `{r['machine']}` de `{r['owner']}`; disposição registrada `{r['recorded_disposition']}`.",
             f"- Instâncias do dono nos assets publicados: {r['ownership']['asset_instances_of_owner']}.",
             f"- Método que cria a máquina: `{reach['creator_method']}`"
             + (" (mensagem Unity, chamada pelo motor)." if reach["creator_is_unity_message"] else "."),
             f"- Chamadores diretos por nível: {json.dumps(reach['callers_by_level'], ensure_ascii=False)}.",
             f"- Chamadas do MoveNext por classe: {r['dependencies']['calls_by_class']}.",
             f"- Chamados do jogo/QA: {', '.join(r['dependencies']['game_and_qa_callees']) or 'nenhum'}.",
             "", f"**Proposta: {r['proposal']['scope']}.** {r['proposal']['reason']}. {r['proposal']['meaning']}.",
             "", "Limites: " + "; ".join(r["limits"]) + ".", ""]
    return "\n".join(lines)


def build(root):
    for p, h in base.PINNED.items():
        if base.sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    tasks = [t for t in json.loads((root / base.SHARD).read_text(encoding="utf-8"))["tasks"]
             if t["id"] != "T026" and t["state"] == "pending"
             and t["scope"].get("disposition") == "unresolved_scope_pending"]
    index = base.Index(root)
    binary = base.Binary(root / base.SO)
    callers_of = binary.bl_targets()
    coverage = json.loads((root / COVERAGE).read_text(encoding="utf-8"))
    results = [review(root, t, index, binary, callers_of, coverage) for t in sorted(tasks, key=lambda t: t["id"])]
    summary = {"issue": 187, "children": len(results), "queue_modified": False,
               "proposals": dict(collections.Counter(r["proposal"]["scope"] for r in results)),
               "rows": [{"task": r["task"], "owner": r["owner"], "machine": r["machine"],
                         "instances": r["ownership"]["asset_instances_of_owner"],
                         "creator_is_unity_message": r["reachability"]["creator_is_unity_message"],
                         "direct_callers": r["reachability"]["callers_by_level"][0]
                         if r["reachability"]["callers_by_level"] else [],
                         "proposal": r["proposal"]["scope"], "reason": r["proposal"]["reason"]} for r in results]}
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
    print(json.dumps(summary["proposals"], ensure_ascii=False))
    for row in summary["rows"]:
        print(row["task"].rsplit("/", 1)[1], row["owner"], row["machine"], row["instances"],
              row["creator_is_unity_message"], row["direct_callers"][:3], row["proposal"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
