#!/usr/bin/env python3
"""Fecha o bookkeeping mecânico de uma tarefa `T015/SCENE/<build_index>-<hash>` já analisada.

Automatiza só a parte repetitiva e sem julgamento do fechamento de cena (a mesma feita à mão
pra T015/SCENE/169): copiar/crosschecar o `scene-contract.json` base do T042, agregar
`objects.jsonl` em contagens/breakdown, computar hashes e aplicar a transição de estado em
`reports/recon/tasks.json` (lease -> ready, attempt com checkpoint/note/evidence_refs).

NÃO decide classificação, NÃO lê código C# decompilado e NÃO escreve a narrativa de
`result.json`/`unknowns.jsonl` -- isso continua exigindo análise por cena (o critério de aceite
da própria tarefa proíbe join por nome/índice sozinho). Por isso o script exige que
`result.json` e `unknowns.jsonl` já existam no diretório da cena, escritos à mão, e falha se os
campos `counts`/`classification_breakdown` de `result.json` não baterem exatamente com o que foi
agregado de `objects.jsonl` -- detectando erro de transcrição em vez de confiar nele.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import sys
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_objects_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def compute_object_stats(objects: list[dict]) -> dict:
    roots = 0
    component_instances = 0
    unity_component_type_counts: collections.Counter[str] = collections.Counter()
    script_qualified_types: collections.Counter[str] = collections.Counter()
    classification_breakdown: collections.Counter[str] = collections.Counter()
    missing_classification: list[int] = []

    for obj in objects:
        if not obj.get("transform", {}).get("parent_transform_path_id"):
            roots += 1
        components = obj.get("components", [])
        component_instances += len(components)
        for component in components:
            unity_component_type_counts[component.get("unity_type")] += 1
            if component.get("unity_type") == "MonoBehaviour" and component.get("qualified_type"):
                script_qualified_types[component["qualified_type"]] += 1
        category = obj.get("classification", {}).get("category")
        if category is None:
            missing_classification.append(obj.get("game_object_path_id"))
        else:
            classification_breakdown[category] += 1

    return {
        "game_object_count": len(objects),
        "root_game_object_count": roots,
        "component_instance_count": component_instances,
        "unity_component_type_counts": dict(unity_component_type_counts),
        "script_type_count": len(script_qualified_types),
        "classification_breakdown": dict(classification_breakdown),
        "missing_classification": missing_classification,
    }


def base_contract_path(build_index: int) -> Path:
    return ROOT / f"out/recon/tasks/T042/scene-contracts/level{build_index}/scene-contract.json"


def crosscheck_against_base_contract(stats: dict, base_contract: dict) -> list[str]:
    mismatches = []
    for key in ("game_object_count", "root_game_object_count", "unity_component_type_counts"):
        if stats[key] != base_contract.get(key):
            mismatches.append(f"{key}: objects.jsonl={stats[key]!r} vs T042 base={base_contract.get(key)!r}")
    return mismatches


def crosscheck_against_result_json(stats: dict, result: dict) -> list[str]:
    mismatches = []
    counts = result.get("counts", {})
    for key in ("game_object_count", "root_game_object_count", "component_instance_count", "script_type_count"):
        if counts.get(key) != stats[key]:
            mismatches.append(f"result.json counts.{key}={counts.get(key)!r} vs agregado={stats[key]!r}")
    if result.get("classification_breakdown") != stats["classification_breakdown"]:
        mismatches.append(
            f"result.json classification_breakdown={result.get('classification_breakdown')!r} "
            f"vs agregado={stats['classification_breakdown']!r}"
        )
    return mismatches


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def find_task_by_build_index(tasks: list[dict], build_index: int) -> dict:
    matches = [t for t in tasks if t.get("scope", {}).get("build_index") == build_index]
    if not matches:
        raise LookupError(f"nenhuma tarefa com scope.build_index={build_index}")
    if len(matches) > 1:
        raise LookupError(f"mais de uma tarefa com scope.build_index={build_index}: "
                           f"{[t['id'] for t in matches]}")
    return matches[0]


def close_scene_task(task: dict, *, owner: str, note: str, result_sha256: str,
                      result_path: str, now: float, force: bool = False) -> None:
    if task["state"] in ("ready", "done") and not force:
        raise ValueError(f"tarefa {task['id']} já está em estado '{task['state']}'; "
                          "use force=True pra sobrescrever")
    attempts = task.get("attempts") or []
    reuse_last = bool(attempts) and attempts[-1].get("owner") == owner
    if reuse_last:
        attempt = dict(attempts[-1])
    else:
        # Dono mudou (ex.: lease abandonada reclamada por outro ator): registra uma tentativa
        # nova em vez de reescrever a tentativa antiga com dados de quem nunca a fez.
        attempt = {"id": uuid.uuid4().hex, "owner": owner, "started_at": now, "lease_id": None}
    attempt.update({
        "checkpoint_at": now,
        "state": "ready",
        "note": note,
        "evidence_refs": [{"path": result_path, "sha256": result_sha256}],
    })
    task["attempts"] = (attempts[:-1] + [attempt]) if reuse_last else (attempts + [attempt])
    task["state"] = "ready"
    task["lease"] = None
    task["review"] = None
    task["owner"] = owner


def queue_state_counts(tasks: list[dict]) -> collections.Counter:
    return collections.Counter(t["state"] for t in tasks)


def write_tasks_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def close_scene(*, scene_dir: Path, build_index: int, owner: str, note: str,
                 tasks_json_path: Path, force: bool = False) -> dict:
    scene_dir = scene_dir.resolve()
    objects_path = scene_dir / "objects.jsonl"
    result_path = scene_dir / "result.json"
    unknowns_path = scene_dir / "unknowns.jsonl"
    contract_path = scene_dir / "scene-contract.json"

    for required in (objects_path, result_path, unknowns_path):
        if not required.exists():
            raise FileNotFoundError(
                f"{required} não existe -- a narrativa (result.json/unknowns.jsonl) precisa ser "
                "escrita à mão antes de rodar este fechamento mecânico."
            )

    objects = load_objects_jsonl(objects_path)
    stats = compute_object_stats(objects)
    if stats["missing_classification"]:
        raise ValueError(f"objetos sem classification em {objects_path}: "
                          f"{stats['missing_classification']}")

    base_path = base_contract_path(build_index)
    if not base_path.exists():
        raise FileNotFoundError(f"contrato base do T042 não encontrado: {base_path}")
    base_contract = json.loads(base_path.read_text())
    contract_mismatches = crosscheck_against_base_contract(stats, base_contract)
    if contract_mismatches:
        raise ValueError("objects.jsonl não bate com o contrato base T042:\n  " +
                          "\n  ".join(contract_mismatches))

    if not contract_path.exists() or force:
        contract_path.write_text(base_path.read_text())

    result = json.loads(result_path.read_text())
    result_mismatches = crosscheck_against_result_json(stats, result)
    if result_mismatches:
        raise ValueError("result.json não bate com objects.jsonl agregado:\n  " +
                          "\n  ".join(result_mismatches))

    for line in unknowns_path.read_text().splitlines():
        if line.strip():
            json.loads(line)  # valida JSONL; levanta se malformado

    result_sha256 = sha256_of(result_path)

    tasks_data = json.loads(tasks_json_path.read_text())
    task = find_task_by_build_index(tasks_data["tasks"], build_index)
    relative_result_path = str(result_path.relative_to(ROOT))
    close_scene_task(task, owner=owner, note=note, result_sha256=result_sha256,
                      result_path=relative_result_path, now=time.time(), force=force)
    write_tasks_json(tasks_json_path, tasks_data)

    return {
        "task_id": task["id"],
        "stats": stats,
        "result_sha256": result_sha256,
        "queue_counts": dict(queue_state_counts(tasks_data["tasks"])),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene-dir", required=True, type=Path,
                         help="ex.: out/recon/tasks/T015/SCENE/170-<hash>")
    parser.add_argument("--build-index", required=True, type=int)
    parser.add_argument("--owner", required=True, help="ex.: claude-t015-scene-170")
    parser.add_argument("--note", required=True, help="resumo em pt-br pro attempt/LOOP_STATE.md")
    parser.add_argument("--tasks-json", default=ROOT / "reports/recon/tasks.json", type=Path)
    parser.add_argument("--force", action="store_true",
                         help="sobrescreve scene-contract.json e permite reabrir tarefa ready/done")
    args = parser.parse_args(argv)

    try:
        outcome = close_scene(scene_dir=args.scene_dir, build_index=args.build_index,
                               owner=args.owner, note=args.note,
                               tasks_json_path=args.tasks_json, force=args.force)
    except (FileNotFoundError, ValueError, LookupError) as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        return 1

    print(f"{outcome['task_id']} -> ready (result.json sha256={outcome['result_sha256']})")
    print(f"stats: {outcome['stats']['game_object_count']} GOs, "
          f"{outcome['stats']['root_game_object_count']} roots, "
          f"{outcome['stats']['component_instance_count']} componentes, "
          f"{outcome['stats']['script_type_count']} scripts distintos")
    print(f"fila: {outcome['queue_counts']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
