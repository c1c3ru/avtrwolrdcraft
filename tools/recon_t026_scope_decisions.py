#!/usr/bin/env python3
"""Record of the T026 scope decisions the user made on 2026-12-22 (#187).

Five machines, two questions:

1. The three `decision_needed` machines of the scope review (PR #288).
   Two of them had no direct caller because the game starts them by name,
   `MonoBehaviour.StartCoroutine(string, object)`. This tool re-derives that
   from the bytes: the string literal in global-metadata.dat, the encoded
   metadata-usage slot that holds it, the GOT entry pointing at the slot, the
   `adrp`/`ldr` of that GOT entry inside the starting method and the call to
   StartCoroutine a few instructions later.
2. The two QA autoplay machines that batch 27 kept partial because they
   subscribe a handler to game events (`directionality_no_game_to_qa_subscription`).

Writes reports/recon/t026_scope_decisions_187.json and, in each machine's
folder, scope_decision_187.md (no earlier file changes). The queue is not
changed: the decision is recorded for the step that applies it.
"""
import argparse
import json
from pathlib import Path
import struct
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recon_eh_tables as eh  # noqa: E402
import recon_t026_exclusion_review as base  # noqa: E402

ROOT = base.ROOT
METADATA = "out/recon/il2cpp/global-metadata.dat"
SUMMARY = "reports/recon/t026_scope_decisions_187.json"
OUT_MD = "scope_decision_187.md"
START_COROUTINE = "UnityEngine.CoreModule.dll|UnityEngine.MonoBehaviour.StartCoroutine"
STRING_LITERAL_USAGE = 5  # kIl2CppMetadataUsageStringLiteral

ASKS = {
    "decision_needed": {"message_id": "cmsg_01DtHoJQYQqBitKase6Z82dbYQJzmMb3HHPbh9KoSk7HNq",
                        "sent_at": "2026-12-22T00:12:00Z", "answer": "Aceitar a proposta"},
    "qa_subscription": {"message_id": "cmsg_01DtHoJQYQqBitKase6Z82db1ykZy4D5mXt7ui6M63L5sA",
                        "sent_at": "2026-12-22T00:33:16Z", "answer": "Aceitar a exclusão"},
}

DECISIONS = [
    {"token": "020000cd", "question": "decision_needed", "decision": "required",
     "started_by_name": {"literal": "FollowCoroutine",
                         "starter": "LevelLockPositionItemHandler.OnBeginDragAction"},
     "why": "o jogo inicia a máquina pelo nome quando um item é arrastado; o dono tem instâncias nos assets"},
    {"token": "02000536", "question": "decision_needed", "decision": "required",
     "started_by_name": {"literal": "FinalizeInitCoroutine", "starter": "StarsPass.StarsPassViewManager.Init"},
     "why": "o Init termina iniciando a máquina pelo nome; o dono tem instância nos assets"},
    {"token": "02000067", "question": "decision_needed", "decision": "excluded",
     "why": "testador da biblioteca LeanTween, sem instância nos assets e sem chamador fora dele mesmo"},
    {"token": "020013aa", "question": "qa_subscription", "decision": "excluded",
     "why": "a inscrição em evento do jogo é feita pelo próprio robô de QA e só existe enquanto ele roda"},
    {"token": "020013ca", "question": "qa_subscription", "decision": "excluded",
     "why": "a inscrição em evento do jogo é feita pelo próprio robô de QA e só existe enquanto ele roda"},
]


def literal_index(meta, text):
    """Index of the string literal `text` in global-metadata.dat."""
    lit_off, lit_size, data_off, data_size = struct.unpack_from("<4I", meta, 8)
    table = np.frombuffer(meta[lit_off:lit_off + lit_size], dtype="<u4").reshape(-1, 2)
    raw = text.encode()
    hits = [int(i) for i in np.nonzero(table[:, 0] == len(raw))[0]
            if meta[data_off + int(table[i, 1]):data_off + int(table[i, 1]) + len(raw)] == raw]
    return hits


def usage_slot(binary, encoded):
    """Address of the 8-byte data word holding the encoded usage token."""
    out = []
    for vaddr, off, size, exe in binary.segs:
        if exe:
            continue
        words = np.frombuffer(binary.data[off:off + size - size % 8], dtype="<u8")
        out += [vaddr + 8 * int(h) for h in np.nonzero(words == encoded)[0]]
    return out


def start_by_name_evidence(binary, index, reader, meta, literal, starter, window=24):
    from capstone import CS_ARCH_ARM64, CS_MODE_ARM, Cs

    lits = literal_index(meta, literal)
    out = {"literal": literal, "literal_indexes": lits, "starter": starter}
    if len(lits) != 1:
        return {**out, "proven": False, "reason": "literal não é único"}
    encoded = (STRING_LITERAL_USAGE << 29) | (lits[0] << 1) | 1
    slots = usage_slot(binary, encoded)
    gots = sorted(o for o, a in reader.relative().items() if a in slots)
    fn = next((va for va, ms in index.by_vaddr.items()
               for m in ms if m["image"] == base.GAME_IMAGE and f"{m['declaring_type']}.{m['name']}" == starter), None)
    out.update({"usage_token": hex(encoded), "usage_slots": [hex(s) for s in slots], "got_entries": [hex(g) for g in gots],
                "starter_vaddr": hex(fn) if fn else None})
    if not (slots and gots and fn):
        return {**out, "proven": False, "reason": "cadeia literal→slot→GOT→método incompleta"}
    md = Cs(CS_ARCH_ARM64, CS_MODE_ARM)
    md.detail = True
    stop = index.next_start(fn)
    insns = list(md.disasm(binary.read(fn, stop - fn), fn))
    pages, loads = {}, []
    for k, i in enumerate(insns):
        if i.mnemonic == "adrp":
            pages[i.operands[0].reg] = i.operands[1].imm
        elif (i.mnemonic == "ldr" and len(i.operands) == 2 and i.operands[1].type == 3
              and i.operands[1].mem.base in pages
              and pages[i.operands[1].mem.base] + i.operands[1].mem.disp in gots):
            loads.append(k)
    calls = []
    for k in loads:
        for i in insns[k:k + window]:
            if i.mnemonic in ("bl", "b") and i.operands[0].type == 2:
                names = index.names(i.operands[0].imm)
                if START_COROUTINE in names:
                    calls.append({"load": hex(insns[k].address), "call": hex(i.address), "kind": i.mnemonic})
                    break
    return {**out, "got_loads": [hex(insns[k].address) for k in loads], "start_coroutine_calls": calls,
            "proven": bool(calls)}


def build(root):
    for p, h in base.PINNED.items():
        if base.sha256(root / p) != h:
            raise SystemExit(f"{p}: hash differs from the pinned pair")
    shard = {t["id"].rsplit("/", 1)[1]: t for t in json.loads((root / base.SHARD).read_text(encoding="utf-8"))["tasks"]
             if t["id"] != "T026"}
    coverage = json.loads((root / "reports/recon/dump_coverage.json").read_text(encoding="utf-8"))["classes"]
    batch27 = {r["task"].rsplit("/", 1)[1]: r for r in
               json.loads((root / "reports/recon/t026_batch27_exclusion_review.json").read_text(encoding="utf-8"))["rows"]}
    scope = {r["task"].rsplit("/", 1)[1]: r for r in
             json.loads((root / "reports/recon/t026_scope_review_187.json").read_text(encoding="utf-8"))["rows"]}
    binary = base.Binary(root / base.SO)
    index = base.Index(root)
    reader = eh.EhReader(binary)
    meta = (root / METADATA).read_bytes()
    rows = []
    for d in DECISIONS:
        task = shard[d["token"]]
        owner = task["scope"]["owner"]
        row = {"task": task["id"], "machine": task["scope"]["machine"], "owner": owner,
               "queue_state": task["state"], "queue_disposition": task["scope"].get("disposition"),
               "question": d["question"], "decision": d["decision"], "why": d["why"],
               "user_answer": ASKS[d["question"]],
               "owner_instances_in_assets": (coverage.get(owner) or {}).get("declared", {}).get("ok", 0)}
        if d["token"] in scope:
            row["scope_review_proposal"] = scope[d["token"]].get("proposal")
        if d["token"] in batch27:
            row["batch27"] = {"recommendation": batch27[d["token"]]["recommendation"],
                              "blocking": batch27[d["token"]]["blocking"]}
        if "started_by_name" in d:
            row["started_by_name"] = start_by_name_evidence(binary, index, reader, meta,
                                                            d["started_by_name"]["literal"],
                                                            d["started_by_name"]["starter"])
        rows.append(row)
    return {"issue": 187, "decided_on": "2026-12-22", "queue_modified": False,
            "meaning": "decisão de escopo da pessoa responsável, registrada com a evidência; a fila não muda aqui",
            "rows": rows}


def md(row):
    word = {"required": "entra no escopo", "excluded": "fica fora do escopo"}[row["decision"]]
    lines = [f"# {row['task']}: decisão de escopo (#187)", "",
             f"- Máquina `{row['machine']}` de `{row['owner']}`.",
             f"- **Decisão: {word}** ({row['decision']}). Motivo: {row['why']}.",
             (f"- Resposta da pessoa: \"{row['user_answer']['answer']}\" em {row['user_answer']['sent_at']} "
              f"(mensagem `{row['user_answer']['message_id']}`)."),
             f"- Instâncias do dono nos assets: {row['owner_instances_in_assets']}."]
    if "scope_review_proposal" in row:
        lines.append(f"- Proposta da revisão de escopo (PR #288): `{row['scope_review_proposal']}`.")
    if "batch27" in row:
        lines.append(f"- Lote 27: `{row['batch27']['recommendation']}`, bloqueio "
                     + ", ".join(f"`{b}`" for b in row["batch27"]["blocking"]) + ".")
    ev = row.get("started_by_name")
    if ev:
        lines += ["", "## Iniciada pelo nome", ""]
        if ev["proven"]:
            call = ev["start_coroutine_calls"][0]
            lines.append(f"`{ev['starter']}` carrega o literal `\"{ev['literal']}\"` (índice {ev['literal_indexes'][0]}, "
                         f"token {ev['usage_token']}, slot {ev['usage_slots'][0]}, GOT {ev['got_entries'][0]}) em "
                         f"{call['load']} e chama `MonoBehaviour.StartCoroutine(string, object)` em {call['call']}.")
        else:
            lines.append(f"Não provado: {ev.get('reason')}.")
    lines += ["", (f"A fila segue com `{row['queue_state']}` / `{row['queue_disposition']}`: esta decisão é "
                   "registrada aqui para o passo que a aplicar."), ""]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    report = build(args.root)
    files = {args.root / SUMMARY: json.dumps(report, ensure_ascii=False, indent=1, sort_keys=True) + "\n"}
    for row in report["rows"]:
        files[args.root / "out/recon/tasks" / row["task"] / OUT_MD] = md(row)
    if args.check:
        stale = [str(p) for p, t in files.items() if not p.is_file() or p.read_text(encoding="utf-8") != t]
        print("\n".join(stale), file=sys.stderr)
        return 1 if stale else 0
    for p, t in files.items():
        p.write_text(t, encoding="utf-8")
    for row in report["rows"]:
        ev = row.get("started_by_name")
        print(row["task"][-8:], row["decision"], row["owner_instances_in_assets"],
              (ev["proven"], ev.get("start_coroutine_calls")) if ev else "")
    return 0


if __name__ == "__main__":
    sys.exit(main())
