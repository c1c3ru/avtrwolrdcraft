#!/usr/bin/env python3
"""Driver: apply fix_t015_scene_citation_and_classification per task, then checkpoint
the queue for each (claim -> start -> checkpoint state=ready), citing the task's own
output files as evidence. See fix_t015_scene_citation_and_classification.py for the
scope of what is/isn't fixed.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import fix_t015_scene_citation_and_classification as fixer  # noqa: E402
import recon_queue as rq  # noqa: E402

ACTOR = "claude-fix-t015-scene-batch-2026-12"
NOTE_TEMPLATE = (
    "Correcao mecanica em lote (2 camadas seguras, nao a cauda longa de defeitos "
    "unicos por cena -- ver docs/RECON_T015_SCENE_CITATION_FIX.md). Mudancas "
    "aplicadas nesta tarefa: {flags}. Layer 1: disclosure honesto de "
    "git_verifiable para citacoes de caminhos deliberadamente fora do git "
    "(.gitignore: out/navigation-map/, assets/*, out/scene-extract/base/*), sem "
    "alterar o conteudo substantivo da analise; hash da tabela de regras "
    "reconferido/atualizado se estava desatualizado; scene_authors e "
    "building_scenes_cross_check adicionados honestamente quando ausentes. "
    "Layer 2: reclassificacao EventSystem/PersistentDataManager de auxiliary_data "
    "para ui_infrastructure (confirmado por >=56 notas de revisao independentes "
    "concordando no mesmo alvo), com contagens de classification_breakdown* "
    "recalculadas diretamente de objects.jsonl nesta mesma passada. Se a lista de "
    "mudancas estiver vazia, esta tarefa nao se beneficiou de nenhuma das duas "
    "camadas (ja estava correta nesse aspecto, ou nao tinha esses campos)."
)


def main():
    tasks_path = ROOT / "reports/recon/tasks.json"
    tasks_data = json.loads(tasks_path.read_text(encoding="utf-8"))
    targets = [
        t for t in tasks_data["tasks"]
        if t["id"].startswith("T015/SCENE/")
        and t["state"] == "rejected"
        and "navigation-map" in (t.get("review") or {}).get("note", "")
    ]
    print(f"{len(targets)} target tasks", file=sys.stderr)

    building_index = fixer.load_building_index()
    q = rq.Queue(tasks_path)

    results = []
    for t in targets:
        tid = t["id"]
        task_dir = ROOT / "out/recon/tasks" / tid
        try:
            fix_report = fixer.fix_one_task(task_dir, building_index)
        except Exception as exc:  # noqa: BLE001
            results.append({"id": tid, "error": f"fix_failed: {exc!r}"})
            continue

        evidence_paths = sorted(
            str(p.relative_to(ROOT)) for p in task_dir.iterdir() if p.is_file()
        )
        note = NOTE_TEMPLATE.format(flags=", ".join(fix_report["changed_flags"]) or "(nenhuma)")
        try:
            claim = q.claim(tid, ACTOR, ttl=3600)
            lease_id = claim["lease"]["id"]
            q.heartbeat(tid, ACTOR, lease_id, start=True)
            q.checkpoint(tid, ACTOR, lease_id, "ready", note, evidence_paths)
            results.append({"id": tid, "changed_flags": fix_report["changed_flags"]})
        except Exception as exc:  # noqa: BLE001
            results.append({"id": tid, "fix_ok": True, "queue_error": f"{exc!r}"})

    summary = {
        "total": len(targets),
        "ok": sum(1 for r in results if "error" not in r and "queue_error" not in r),
        "fix_errors": [r for r in results if "error" in r],
        "queue_errors": [r for r in results if "queue_error" in r],
        "no_change": [r["id"] for r in results if r.get("changed_flags") == []],
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    (ROOT / "reports/recon/t015_scene_batch_fix_2026-12.json").write_text(
        json.dumps({"results": results, "summary": summary}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
