#!/usr/bin/env python3
"""Grava na fila formal (tools/recon_queue.py) os vereditos de uma revisao independente feita por OUTRO agente.

Entrada: um verdicts.json com [{task_id, verdict: accept|reject, reasons: [...], not_verified: [...]}]. O revisor tem de ser diferente de quem escreveu as evidencias
(a fila recusa: "independent reviewer required"). `accept` leva a tarefa a `done`; `reject` a `rejected`. So aplica a tarefas hoje em `review`; as demais sao puladas e listadas.

uso: tools/venv/bin/python tools/recon_apply_review.py --verdicts out/recon/review_2026-11-30/verdicts.json --actor agente-revisor-independente --report out/recon/review_2026-11-30/REPORT.md [--dry-run]
"""
import argparse, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from recon_queue import Queue  # noqa: E402


def note(v, report):
    reasons = "; ".join(r.strip().replace("\n", " ")[:260] for r in v["reasons"][:3])
    nv = ("; nao verificado: " + "; ".join(x[:120] for x in v.get("not_verified", [])[:3])) if v.get("not_verified") else ""
    return f"Revisao independente (agente de contexto novo, nao autor da evidencia). {reasons}{nv}. Relatorio: {report}"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--verdicts", type=Path, required=True)
    ap.add_argument("--actor", required=True)
    ap.add_argument("--report", default="")
    ap.add_argument("--queue", type=Path, default=HERE.parent / "reports/recon/tasks.json")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    verdicts = json.loads(a.verdicts.read_text())
    q = Queue(a.queue)
    state = {t["id"]: t["state"] for t in json.loads(a.queue.read_text())["tasks"]}
    done = skipped = 0
    for v in verdicts:
        tid = v["task_id"]
        if state.get(tid) != "review":
            print("pulado (estado %s): %s" % (state.get(tid), tid))
            skipped += 1
            continue
        if a.dry_run:
            print("[dry-run]", v["verdict"], tid)
            continue
        q.review(tid, a.actor, v["verdict"] == "accept", note(v, a.report))
        done += 1
    print("aplicados: %d | pulados: %d" % (done, skipped))


if __name__ == "__main__":
    main()
