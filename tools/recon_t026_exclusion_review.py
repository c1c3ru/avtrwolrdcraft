#!/usr/bin/env python3
"""Review the recorded scope exclusion of T026 QA/automation state machines (#187).

For each pending `T026/STATE_MACHINE/*` child with disposition
`excluded_reimplementation_scope_only` this tool applies the bounded
directionality standard fixed in reports/recon/adjudication_verdict_standard.md
(P1-P6) to the measured bytes, and writes, inside the child's own folder:

- exclusion_review_batch27.json: every call site of the measured MoveNext window classified,
  the P1-P6 checks, explicit unknowns and a recommendation;
- exclusion_review_batch27.md: the same in prose.

Call sites come from a linear sweep of the whole measured MoveNext window (the
flow census stops at jump-table BRs and misses state bodies). Unnamed callees
outside the game code range get a one-level probe of the body up to the next known method start; a BLR there is
recorded as an open unknown about callee internals (U6), not as a failure, as in
the batch 20-24 standard. P3 fails only on a BLR inside the machine's own window.
Targets in the native `.text` section (libil2cpp runtime) and `.plt` (imports)
are non-game by address range: every managed method lives in the `il2cpp`
section.

Inputs: the flow census (out/recon/t026-flow-census/<token>.json/.bin), the
method index out/recon/il2cpp/metadata_methods.jsonl (bootstrapped by
tools/recon_il2cpp.py; SHA-256 7d6a73ce...), out/recon/method-extents.jsonl and
libil2cpp.so (SHA-256 b63661fa...).

What "accept_exclusion_record" means here, as in batches 20-24: a documented
review of the recorded exclusion, not a verification of it, and never a
lifecycle contract. The parent T026 acceptance is not claimed. The queue is not
written: these children depend on T022-T025, which are pending, and `done`
needs an independent review.
"""
import argparse
import bisect
import collections
import hashlib
import json
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
SHARD = "reports/recon/tasks/T026.json"
CENSUS = "out/recon/t026-flow-census"
METHODS = "out/recon/il2cpp/metadata_methods.jsonl"
EXTENTS = "out/recon/method-extents.jsonl"
GAME_METHODS = "out/recon/il2cpp/assembly_csharp_methods.jsonl"
NESTED_NAMES = "out/recon/tasks/T024/VTABLE/census/type_name_corrections.jsonl"
SO = "out/recon/il2cpp/libil2cpp.so"
PINNED = {SO: "b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728",
          METHODS: "7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb"}
GAME_IMAGE = "Assembly-CSharp.dll"
QA_PREFIX = "PWC.QA."
SUBSCRIBE_PREFIXES = ("add_",)
BATCH = "t026-batch-27-exclusion"
SUMMARY = "reports/recon/t026_batch27_exclusion_review.json"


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

    def section_of(self, va):
        for name, (lo, hi) in self.sections.items():
            if lo <= va < hi and lo:
                return name
        return None

    def read(self, va, n):
        for vaddr, off, size, _ in self.segs:
            if vaddr <= va and va + n <= vaddr + size:
                return self.data[off + va - vaddr: off + va - vaddr + n]
        raise ValueError(f"unmapped {va:#x}")

    def bl_targets(self):
        """{target: [sites]} for every B/BL in executable segments."""
        import numpy as np
        out = collections.defaultdict(list)
        for vaddr, off, size, exe in self.segs:
            if not exe:
                continue
            a = np.frombuffer(self.data[off:off + size - size % 4], dtype="<u4").astype(np.int64)
            idx = np.nonzero(((a >> 26) == 0b100101) | ((a >> 26) == 0b000101))[0]
            imm = a[idx] & 0x3FFFFFF
            imm = np.where(imm & 0x2000000, imm - (1 << 26), imm)
            for site, tgt in zip((vaddr + 4 * idx).tolist(), (vaddr + 4 * idx + imm * 4).tolist()):
                out[tgt].append(site)
        return out


class Index:
    def __init__(self, root):
        nested = {r["type_index"]: r["type_corrected"] for r in jsonl(root / NESTED_NAMES)}
        type_of = {m["method_definition_index"]: m["declaring_type_index"] for m in jsonl(root / GAME_METHODS)}
        self.by_vaddr = collections.defaultdict(list)
        for m in jsonl(root / METHODS):
            if m.get("vaddr"):
                if m["image"] == GAME_IMAGE:
                    # nested types: full declaring chain from the T024 corrected names
                    m = dict(m, declaring_type=nested.get(type_of.get(m["method_definition_index"]),
                                                          m["declaring_type"]))
                self.by_vaddr[int(m["vaddr"], 16)].append(m)
        game = [a for a, ms in self.by_vaddr.items() if any(m["image"] == GAME_IMAGE for m in ms)]
        ext = {int(e["vaddr"], 16): e["bytes"] for e in jsonl(root / EXTENTS)}
        self.game_lo = min(game)
        self.game_hi = max(a + ext.get(a, 4) for a in game)
        self.starts = sorted(self.by_vaddr)

    def names(self, va):
        return [f"{m['image']}|{m['declaring_type']}.{m['name']}" for m in self.by_vaddr.get(va, [])]

    def next_start(self, va):
        i = bisect.bisect_right(self.starts, va)
        return self.starts[i] if i < len(self.starts) else None

    def containing(self, va):
        i = bisect.bisect_right(self.starts, va) - 1
        return self.starts[i] if i >= 0 else None


RET = 0xD65F03C0


def branch_target(va, word):
    imm = word & 0x3FFFFFF
    if imm & 0x2000000:
        imm -= 1 << 26
    return va + imm * 4


def sweep(binary, start, stop):
    """Every call in [start, stop) by linear sweep, so state bodies reached only
    through a jump-table BR are inventoried too (the flow census misses them)."""
    calls, br = [], []
    for i, word in enumerate(struct.unpack(f"<{(stop - start) // 4}I", binary.read(start, stop - start))):
        va = start + 4 * i
        if word >> 26 == 0b100101:
            calls.append({"site": hex(va), "kind": "BL", "target": hex(branch_target(va, word))})
        elif word >> 26 == 0b000101 and not start <= branch_target(va, word) < stop:
            calls.append({"site": hex(va), "kind": "B", "target": hex(branch_target(va, word))})
        elif word & 0xFFFFFC1F == 0xD63F0000:
            calls.append({"site": hex(va), "kind": "BLR", "target": None})
        elif word & 0xFFFFFC1F == 0xD61F0000:
            br.append(hex(va))
    return calls, br


def has_indirect_call(binary, va, stop=None, limit=4096):
    """One-level probe of the function at va: True if a BLR occurs before the
    function ends (first RET, or `stop` = next known function start), False if
    none does, None if neither bound is reached within `limit` instructions."""
    end = min(stop, va + 4 * limit) if stop else va + 4 * limit
    try:
        words = struct.unpack(f"<{(end - va) // 4}I", binary.read(va, end - va))
    except ValueError:
        return None
    for w in words:
        if w & 0xFFFFFC1F == 0xD63F0000:
            return True
        if w == RET and not stop:
            return False
    return False if stop else None


def classify_call(call, index, binary):
    if call["kind"] == "BLR" or not isinstance(call.get("target"), str):
        return {"site": call["site"], "kind": call["kind"], "class": "unbound_indirect",
                "note": "registrador sem alvo resolvido no census"}
    va = int(call["target"], 16)
    names = index.names(va)
    row = {"site": call["site"], "kind": call["kind"], "target": call["target"]}
    if names:
        game = [n for n in names if n.startswith(GAME_IMAGE + "|")]
        row["names"] = names
        if not game:
            row["class"] = "named_non_game"
        else:
            member = game[0].split("|", 1)[1]
            row["class"] = "named_qa" if member.startswith(QA_PREFIX) else "named_game"
            if member.rsplit(".", 1)[1].startswith(SUBSCRIBE_PREFIXES):
                row["subscription"] = True
        return row
    section = binary.section_of(va)
    row["section"] = section
    if index.game_lo <= va < index.game_hi:
        start = index.containing(va)
        row["class"] = "unnamed_in_game_range"
        row["containing_method_start"] = hex(start) if start is not None else None
        row["containing_method"] = index.names(start) if start is not None else []
    elif section == ".plt":
        row["class"] = "plt_import"
    elif section == ".text":
        # native libil2cpp/runtime code: managed code of every image lives in the `il2cpp` section
        probe = has_indirect_call(binary, va)
        row["class"] = "native_runtime"
        if probe is not False:
            row["one_level_probe"] = "BLR antes do primeiro RET" if probe else "fim do corpo não achado"
    else:
        probe = has_indirect_call(binary, va, stop=index.next_start(va))
        row["one_level_probe"] = {True: "BLR no corpo", False: "sem BLR no corpo",
                                  None: "fim do corpo não achado"}[probe]
        row["class"] = ("unnamed_outside_game_range" if probe is False
                        else "unnamed_outside_game_range_indirect_or_unbounded")
    return row


def owner_method(index, owner, machine):
    """vaddrs of the owner methods named like the machine (<Name>d__N -> Name)."""
    name = machine[1:].split(">", 1)[0] if machine.startswith("<") else machine
    hits = []
    for va, ms in index.by_vaddr.items():
        for m in ms:
            if m["image"] == GAME_IMAGE and m["declaring_type"].split("+", 1)[0] == owner and m["name"] == name:
                hits.append(va)
    return sorted(set(hits)), name


def review_child(root, task, index, binary, callers_of):
    token = task["id"].rsplit("/", 1)[1]
    census_path = root / CENSUS / f"{token}.json"
    census = json.loads(census_path.read_text(encoding="utf-8"))
    insp = census["inspection"]
    start, stop = int(insp["start"], 16), int(insp["exclusive_stop"], 16)
    window = binary.read(start, stop - start)
    window_ok = hashlib.sha256(window).hexdigest() == insp["sha256"]
    raw_ok = sha256(root / insp["raw_path"]) == insp["sha256"]
    swept, branches = sweep(binary, start, stop)
    calls = [classify_call(c, index, binary) for c in swept]
    by_class = collections.Counter(c["class"] for c in calls)
    game_callees = sorted({c["names"][0].split("|", 1)[1] for c in calls if c["class"] == "named_game"})
    subscriptions = sorted({n.split("|", 1)[1] for c in calls if c.get("subscription") for n in c["names"]})
    owner = task["scope"]["owner"]
    owner_vas, owner_name = owner_method(index, owner, task["scope"]["machine"])
    callers = []
    for va in owner_vas:
        for site in callers_of.get(va, []):
            start_va = index.containing(site)
            callers.append({"site": hex(site), "caller": index.names(start_va) if start_va is not None else []})
    caller_names = sorted({n.split("|", 1)[1] for c in callers for n in c["caller"]})
    game_callers = [n for n in caller_names if not n.startswith(QA_PREFIX)]
    unknowns = []
    checks = {
        "P1_named_callees_classified": {
            "pass": True,
            "detail": {"named_non_game": by_class["named_non_game"], "named_qa": by_class["named_qa"],
                       "named_game_qa_to_game": len(game_callees)}},
        "P2_unnamed_targets_non_game": {
            "pass": by_class["unnamed_in_game_range"] == 0,
            "detail": {"managed_outside_game_range": by_class["unnamed_outside_game_range"]
                       + by_class["unnamed_outside_game_range_indirect_or_unbounded"],
                       "native_runtime": by_class["native_runtime"], "plt_import": by_class["plt_import"],
                       "inside_game_range": by_class["unnamed_in_game_range"]}},
        "P3_no_unbound_indirect_call": {
            "pass": not by_class["unbound_indirect"],
            "detail": {"blr_in_window": by_class["unbound_indirect"],
                       "callee_with_indirect_call_or_unbounded": sorted(
                           {c["target"] for c in calls
                            if c["class"] == "unnamed_outside_game_range_indirect_or_unbounded"})}},
        "P4_trigger_confined_to_qa": {
            "pass": not game_callers,
            "detail": {"owner_method": f"{owner}.{owner_name}", "owner_vaddrs": [hex(v) for v in owner_vas],
                       "direct_callers": caller_names}},
        "P5_window_inventory": {
            "pass": window_ok and raw_ok and not insp["capped"],
            "detail": {"window": [insp["start"], insp["exclusive_stop"]], "bytes": insp["bytes"],
                       "sha256_matches_so": window_ok, "sha256_matches_raw": raw_ok, "capped": insp["capped"],
                       "method": "varredura linear de toda a janela",
                       "call_sites_swept": len(calls), "call_sites_in_flow_census": len(census["flow"]["calls"]),
                       "indirect_branches_br": branches}},
        "P6_no_fabricated_lifecycle": {"pass": True, "detail": "nenhum estado, yield ou conclusão é afirmado"},
        "directionality_no_game_to_qa_subscription": {"pass": not subscriptions, "detail": subscriptions},
    }
    if by_class["unnamed_in_game_range"]:
        unknowns.append({"id": "U1", "unknown": "alvos sem nome dentro da faixa de código do Assembly-CSharp",
                         "sites": [c["site"] for c in calls if c["class"] == "unnamed_in_game_range"]})
    if by_class["unbound_indirect"]:
        unknowns.append({"id": "U2", "unknown": "chamadas indiretas (BLR) sem alvo resolvido",
                         "sites": [c["site"] for c in calls if c["class"] == "unbound_indirect"]})
    if by_class["unnamed_outside_game_range_indirect_or_unbounded"]:
        unknowns.append({"id": "U6", "unknown": "funções gerenciadas sem nome, fora do código do jogo, que fazem "
                         "chamada indireta no próprio corpo (internos do chamado, tolerados pelo padrão como U4 dos "
                         "lotes 20-24); o alvo final dessas chamadas não foi seguido", "targets": checks["P3_no_unbound_indirect_call"]["detail"][
                             "callee_with_indirect_call_or_unbounded"]})
    native_indirect = sorted({c["target"] for c in calls if c["class"] == "native_runtime" and "one_level_probe" in c})
    if native_indirect:
        unknowns.append({"id": "U8", "unknown": "funções nativas do runtime (seção .text) chamadas pela máquina "
                         "fazem chamada indireta; são infraestrutura do IL2CPP, não código do jogo, mas o alvo "
                         "final não foi seguido", "targets": native_indirect})
    if by_class["unnamed_outside_game_range"] or by_class["unnamed_outside_game_range_indirect_or_unbounded"]:
        unknowns.append({"id": "U9", "unknown": "alvos gerenciados sem nome fora da faixa do Assembly-CSharp são "
                         "classificados como não-jogo pela faixa de endereço; instâncias de genéricos definidos no "
                         "jogo poderiam, em tese, estar fora dessa faixa e não foram descartadas"})
    if branches:
        unknowns.append({"id": "U7", "unknown": "desvios indiretos BR na janela (tabelas de salto dos estados); a "
                         "varredura linear cobre o código da janela, mas não prova que nenhum BR sai dela",
                         "sites": branches})
    if not callers:
        unknowns.append({"id": "U3", "unknown": "nenhuma chamada direta ao método dono foi achada nos bytes "
                         "(pode ser chamado por delegate, reflexão ou ser código morto)"})
    if subscriptions:
        unknowns.append({"id": "U4", "unknown": "a máquina inscreve um handler em evento de código do jogo; o "
                         "jogo passa a chamar código de QA em tempo de execução (mesma questão aberta do 020013ca)",
                         "subscriptions": subscriptions})
    unknowns.append({"id": "U5", "unknown": "a janela medida vai até o próximo método da metadata; corpo "
                     "completo e caminhos de exceção não provados (complete_body_proven=false)"})
    blocking = [k for k, v in checks.items() if not v["pass"]]
    verdict = "accept_exclusion_record" if not blocking else "partial"
    return {
        "schema_version": 1,
        "batch": BATCH,
        "task": task["id"],
        "title": task["title"],
        "identity": {"owner": owner, "machine": task["scope"]["machine"], "kind": task["scope"]["kind"],
                     "type_token": task["scope"]["type_token"],
                     "type_definition_index": task["scope"]["type_definition_index"]},
        "disposition": task["scope"]["disposition"],
        "exclusion_as_recorded": task["scope"]["reason"],
        "method": {k: census["method"].get(k) for k in ("name", "vaddr", "method_definition_index", "token")},
        "checks": checks,
        "calls_by_class": dict(sorted(by_class.items())),
        "game_callees_qa_to_game": game_callees,
        "calls": calls,
        "unknowns": unknowns,
        "verdict": {"recommendation": verdict, "blocking_checks": blocking,
                    "meaning": "registro documentado da exclusão, não verificação dela; nenhum contrato de "
                               "ciclo de vida; aceite do pai T026 não afirmado"},
        "semantic_completion": False,
        "game_executed": False,
        "queue_modified": False,
        "review_gate": "aguarda revisão independente; a fila não permite claim (T022-T025 pendentes)",
        "inputs": {"census": {"path": f"{CENSUS}/{token}.json", "sha256": sha256(census_path)},
                   **{p: {"sha256": sha256(root / p)} for p in PINNED}},
    }


def notes(r):
    c = r["checks"]
    lines = [f"# {r['task']} — revisão da exclusão ({BATCH})", "",
             f"- Máquina: `{r['identity']['machine']}` de `{r['identity']['owner']}` "
             f"({r['identity']['kind']}, token {r['identity']['type_token']}).",
             f"- Exclusão registrada: {r['exclusion_as_recorded']}",
             f"- MoveNext em {r['method']['vaddr']}; janela medida {c['P5_window_inventory']['detail']['window']} "
             f"({c['P5_window_inventory']['detail']['bytes']} bytes, SHA-256 conferido no .so: "
             f"{c['P5_window_inventory']['detail']['sha256_matches_so']}).",
             f"- Chamadas por classe: {r['calls_by_class']}.",
             "", "## Critérios P1–P6", ""]
    for k, v in c.items():
        lines.append(f"- {k}: {'passa' if v['pass'] else 'não passa'} — {json.dumps(v['detail'], ensure_ascii=False)}")
    if r["game_callees_qa_to_game"]:
        lines += ["", "## Chamadas da máquina para código do jogo (QA → jogo)", ""]
        lines += [f"- `{n}`" for n in r["game_callees_qa_to_game"]]
    lines += ["", "## Desconhecidos", ""]
    lines += [f"- {u['id']}: {u['unknown']}" for u in r["unknowns"]]
    lines += ["", "## Recomendação", "",
              f"**{r['verdict']['recommendation']}**"
              + (f" (bloqueiam: {', '.join(r['verdict']['blocking_checks'])})" if r["verdict"]["blocking_checks"] else "")
              + f". {r['verdict']['meaning']}.",
              "", "A tarefa segue `pending` na fila e aguarda revisão independente.", ""]
    return "\n".join(lines)


def build(root):
    for p, h in PINNED.items():
        if sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    tasks = [t for t in json.loads((root / SHARD).read_text(encoding="utf-8"))["tasks"]
             if t["id"] != "T026" and t["state"] == "pending"
             and t["scope"].get("disposition") == "excluded_reimplementation_scope_only"]
    index = Index(root)
    binary = Binary(root / SO)
    callers_of = binary.bl_targets()
    results = [review_child(root, t, index, binary, callers_of) for t in sorted(tasks, key=lambda t: t["id"])]
    summary = {
        "batch": BATCH, "issue": 187, "children": len(results),
        "recommendations": dict(collections.Counter(r["verdict"]["recommendation"] for r in results)),
        "blocking_checks": dict(collections.Counter(b for r in results for b in r["verdict"]["blocking_checks"])),
        "game_code_range": [hex(index.game_lo), hex(index.game_hi)],
        "queue_modified": False,
        "rows": [{"task": r["task"], "owner": r["identity"]["owner"], "machine": r["identity"]["machine"],
                  "recommendation": r["verdict"]["recommendation"], "blocking": r["verdict"]["blocking_checks"],
                  "calls": sum(r["calls_by_class"].values())} for r in results],
    }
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
        files[folder / "exclusion_review_batch27.json"] = json.dumps(r, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
        files[folder / "exclusion_review_batch27.md"] = notes(r)
    files[args.root / SUMMARY] = json.dumps(summary, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    if args.check:
        stale = [str(p) for p, t in files.items() if not p.is_file() or p.read_text(encoding="utf-8") != t]
        print("\n".join(stale), file=sys.stderr)
        return 1 if stale else 0
    for p, t in files.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t, encoding="utf-8")
    print(json.dumps({k: summary[k] for k in ("children", "recommendations", "blocking_checks", "game_code_range")},
                     ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
