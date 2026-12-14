#!/usr/bin/env python3
"""Local, locked reconstruction task queue (sharded layout, schema v2).

Does not execute agents or analysis tools.

Layout (spec SDD `queue-sharding-spec.md` v1.2):
- `reports/recon/tasks/_index.json` — revisão global, contagens,
  histórico rolante (200) e entradas dos fragmentos.
- `reports/recon/tasks/<PARENT>.json` — um fragmento por pai
  (registro-pai + filhos), autocontido.
- A visão mesclada (índice + fragmentos, ordem canônica D-6) é a
  única forma que os comandos consomem; a equivalência com o arquivo
  único antigo é por registro (§9.2), nunca byte-identidade do
  arquivo inteiro.
- Se `reports/recon/tasks.json` (arquivo único legado) existir no
  checkout, a ferramenta recusa-se a operar (§11).

Interface da spec (§11): `load_index`, `load_shard`, `load_merged`,
`write_shard`, `write_index`, `verify_index`. Os demais comandos
(`configure`, `claim`, `checkpoint`, `review`, `recover`, `pause`,
`relocate`, `import_children`, `status`, `prepare`, `init`) preservam
o comportamento da ferramenta de arquivo único (v1), operando sobre
a visão mesclada; só a persistência muda (fragmento(s) tocado(s) +
índice, em vez do arquivo único).

Serialização canônica (§4.3): JSON minificado, separadores
`(',', ':')`, `ensure_ascii=False`, UTF-8, sem nova linha final.
"""
import argparse
from collections import Counter
from contextlib import contextmanager
import copy
from datetime import datetime
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import re
import tempfile
import time
import uuid

STATES = {"pending", "ready", "leased", "running", "evidence_ready", "review", "done",
          "failed_retryable", "blocked_external", "needs_input", "stale", "rejected"}
CLAIMABLE = {"pending", "ready", "failed_retryable", "rejected", "stale"}
ACTIVE = {"leased", "running"}
# Estados contabilizados em `counts` (índice e fragmentos, spec §5/§6).
# Tarefas em outros estados (leased, running, ...) contam só em `total`.
COUNT_KEYS = ("done", "ready", "pending", "blocked_external", "rejected")
HISTORY_LIMIT = 200
MAX_ESCAPED_BYTES = 5_000_000  # teto por arquivo, INV-6 (§9.3)
LEGACY_FILENAME = "tasks.json"
INDEX_FILENAME = "_index.json"
_SHARD_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")


class QueueError(ValueError):
    pass


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def digest_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def relative_path(value):
    p = Path(value)
    if not value or p.is_absolute() or ".." in p.parts:
        raise QueueError("paths must be nonempty and relative without '..'")
    return value


def aware_timestamp(value):
    if not isinstance(value, str):
        raise QueueError("pause time must be an ISO timestamp with timezone")
    instant = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if instant.tzinfo is None or instant.utcoffset() is None:
        raise QueueError("pause time requires an explicit timezone")
    return instant.timestamp()


def canonical_bytes(data):
    """Serialização canônica (§4.3): minificado, UTF-8, sem nova linha."""
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")


def escaped_size(text):
    """Tamanho escapado conservador (§9.3): len(json.dumps(text)) - 2."""
    if isinstance(text, bytes):
        text = text.decode("utf-8")
    return len(json.dumps(text)) - 2


def shard_key(task_id):
    """Chave de fragmentação (D-1): primeiro segmento do id."""
    if not isinstance(task_id, str) or not task_id:
        raise QueueError("task id required")
    return task_id.split("/")[0]


def parent_of_shard(shard_id):
    """Pai de um fragmento (ou parte): 'T026-a' -> 'T026'; 'T026' -> 'T026'."""
    if not isinstance(shard_id, str) or not _SHARD_ID_RE.match(shard_id):
        raise QueueError("invalid shard id: " + repr(shard_id))
    return shard_id.split("-", 1)[0]


def count_tasks(tasks):
    """Contagens de um conjunto de registros (mesmas chaves do §5)."""
    counts = Counter(t["state"] for t in tasks if t.get("state") in COUNT_KEYS)
    return {key: counts.get(key, 0) for key in COUNT_KEYS} | {"total": len(tasks)}


def validate_task_records(tasks):
    """Validação por registro, sem checagem de grafos.

    Usada para fragmentos isolados: dependências podem apontar para
    tarefas de outros fragmentos e só se resolvem na visão mesclada.
    """
    if not isinstance(tasks, list) or not tasks:
        raise QueueError("nonempty tasks array required")
    ids = set()
    for task in tasks:
        if not isinstance(task, dict) or not isinstance(task.get("id"), str) or not task["id"]:
            raise QueueError("task id required")
        if task["id"] in ids:
            raise QueueError("duplicate task id")
        ids.add(task["id"])
        if task.get("state") not in STATES or not isinstance(task.get("dependencies"), list):
            raise QueueError("invalid task state/dependencies")
        if not isinstance(task.get("acceptance"), str) or not task["acceptance"].strip():
            raise QueueError("explicit acceptance required")
        for key in ("input_refs", "evidence_refs", "allowed_paths", "resource_locks", "attempts"):
            if not isinstance(task.get(key), list):
                raise QueueError(f"list required: {key}")
        for path in task["allowed_paths"]:
            if not isinstance(path, str):
                raise QueueError("allowed path must be a string")
            relative_path(path)
        if any(not isinstance(r, str) or not r.strip() for r in task["resource_locks"]):
            raise QueueError("resource names must be nonempty strings")
        if any(not isinstance(a, dict) or not isinstance(a.get("owner"), str) or not a["owner"]
               for a in task["attempts"]):
            raise QueueError("attempt owner required")
        for ref in task["input_refs"] + task["evidence_refs"]:
            if not isinstance(ref, dict) or not isinstance(ref.get("path"), str):
                raise QueueError("invalid evidence/input reference")
            relative_path(ref["path"])
            sha = ref.get("sha256")
            if not isinstance(sha, str) or len(sha) != 64 or any(c not in "0123456789abcdef" for c in sha):
                raise QueueError("reference SHA256 required")
        if task["state"] in ACTIVE:
            lease = task.get("lease")
            if not isinstance(lease, dict) or not lease.get("id") or not task.get("owner"):
                raise QueueError("active task requires owner/lease")
            for field in ("expires_at", "heartbeat_at", "ttl"):
                if not isinstance(lease.get(field), (int, float)) or not math.isfinite(lease[field]):
                    raise QueueError("lease times must be finite numbers")
        elif task.get("lease") is not None:
            raise QueueError("inactive task must not retain a lease")
        if task["state"] in {"review", "done"} and not task["evidence_refs"]:
            # NOTA (decisão D-R1, ver DECISIONS.md): a v1 exigia também
            # `owner` aqui, mas a fila viva real tem 352 registros `done`
            # com `owner: null` — os lotes construídos via API do GitHub
            # nunca passam pelo `claim()` da ferramenta, que é o único
            # lugar que preenche `owner`. A propriedade de segurança
            # que se mantém é a revisão independente (abaixo), que vale
            # para os 928 registros da base rev 2289. `owner` continua
            # sendo preenchido pelo fluxo `claim` da ferramenta.
            raise QueueError(f"{task['id']}: submitted/completed tasks require evidence")
        if task["state"] == "done":
            review = task.get("review")
            authors = {a["owner"] for a in task["attempts"]} | {task.get("owner")}
            if not isinstance(review, dict) or review.get("verdict") != "accept" or not review.get("note"):
                raise QueueError("done requires recorded acceptance")
            if not review.get("reviewer") or review["reviewer"] in authors:
                raise QueueError("done requires independent reviewer")
    return ids


def validate_task_list(tasks):
    """Validação por registro + grafos (herdada verbatim da v1).

    Só vale para a visão mesclada (ou a semente): dependências e pais
    resolvem-se no conjunto completo de tarefas.
    """
    ids = validate_task_records(tasks)
    by_id = {t["id"]: t for t in tasks}
    visiting, visited = set(), set()

    def visit(task_id):
        if task_id in visiting:
            raise QueueError("dependency cycle")
        if task_id in visited:
            return
        visiting.add(task_id)
        for dep in by_id[task_id]["dependencies"]:
            if not isinstance(dep, str) or dep not in ids:
                raise QueueError("unknown dependency")
            visit(dep)
        visiting.remove(task_id)
        visited.add(task_id)

    for task_id in ids:
        visit(task_id)
    for task in tasks:
        ancestors = set()
        parent = task.get("parent_id")
        while parent is not None:
            if parent not in ids:
                raise QueueError("unknown parent")
            if parent == task["id"] or parent in ancestors:
                raise QueueError("parent cycle")
            ancestors.add(parent)
            parent = by_id[parent].get("parent_id")
        if ancestors.intersection(task["dependencies"]):
            raise QueueError("child must not depend on parent/ancestor completion")
        if task["state"] == "done" and any(t.get("parent_id") == task["id"] and t["state"] != "done" for t in tasks):
            raise QueueError("done parent has unfinished children")
    # Parent closure is an implicit dependency on every discovered child.
    # Include those edges to reject deadlocks hidden by separate parent/dependency graphs.
    closure_visiting, closure_visited = set(), set()
    children = {}
    for task in tasks:
        children.setdefault(task.get("parent_id"), []).append(task["id"])

    def visit_closure(task_id):
        if task_id in closure_visiting:
            raise QueueError("dependency/parent closure cycle")
        if task_id in closure_visited:
            return
        closure_visiting.add(task_id)
        for dep in by_id[task_id]["dependencies"] + children.get(task_id, []):
            visit_closure(dep)
        closure_visiting.remove(task_id)
        closure_visited.add(task_id)

    for task_id in ids:
        visit_closure(task_id)


def _validate_history(history):
    if not isinstance(history, list) or len(history) > HISTORY_LIMIT:
        raise QueueError("history must be a list of at most 200 entries")
    for entry in history:
        if (not isinstance(entry, dict) or not isinstance(entry.get("revision"), int)
                or not isinstance(entry.get("action"), str) or not entry.get("action")
                or not isinstance(entry.get("actor"), str)):
            raise QueueError("invalid history entry")


def _validate_control(data):
    if "control" in data:
        control = data["control"]
        if not isinstance(control, dict) or not control.get("note") or not control.get("actor"):
            raise QueueError("invalid queue scheduling control")
        if aware_timestamp(control.get("not_before")) != control.get("not_before_epoch"):
            raise QueueError("queue scheduling timestamp mismatch")


def validate(data):
    """Valida a visão mesclada (schema 2, layout sharded-v1)."""
    if not isinstance(data, dict) or data.get("schema_version") != 2:
        raise QueueError("unsupported queue schema")
    if data.get("layout") != "sharded-v1" or data.get("kind") != "local_live_queue":
        raise QueueError("not a sharded live queue")
    if not isinstance(data.get("revision"), int):
        raise QueueError("queue revision required")
    validate_task_list(data.get("tasks"))
    _validate_history(data.get("history", []))
    _validate_control(data)
    counts = data.get("counts")
    if not isinstance(counts, dict) or counts != count_tasks(data["tasks"]):
        raise QueueError("queue counts do not match task states")
    return data


def validate_seed(data):
    """Valida a semente de planejamento (schema 1, formato da v1)."""
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise QueueError("unsupported queue/seed schema")
    validate_task_list(data.get("tasks"))
    return data


def validate_index(index):
    """Valida o índice contra o esquema do §5."""
    if not isinstance(index, dict):
        raise QueueError("index must be an object")
    if index.get("schema_version") != 2 or index.get("layout") != "sharded-v1":
        raise QueueError("unsupported index schema")
    if index.get("kind") != "local_live_queue":
        raise QueueError("index kind must be local_live_queue")
    for field in ("source_doc", "source_doc_sha256", "target", "milestones",
                  "initial_state_policy", "expansion_required", "root", "seed_sha256"):
        if field not in index:
            raise QueueError("index missing field: " + field)
    if not isinstance(index.get("revision"), int):
        raise QueueError("index revision required")
    if not isinstance(index.get("counts"), dict):
        raise QueueError("index counts required")
    _validate_history(index.get("history", []))
    _validate_control(index)
    shards = index.get("shards")
    if not isinstance(shards, dict) or not shards:
        raise QueueError("index requires a nonempty shards map")
    for shard_id, entry in shards.items():
        parent_of_shard(shard_id)
        if not isinstance(entry, dict):
            raise QueueError("invalid shard entry: " + shard_id)
        for field in ("path", "sha256", "tasks", "revision_first", "revision_last"):
            if field not in entry:
                raise QueueError(f"shard entry {shard_id} missing field: {field}")
        if shard_id != parent_of_shard(shard_id) and entry.get("parent") != parent_of_shard(shard_id):
            raise QueueError(f"shard entry {shard_id} missing parent field")
        if entry["path"] != "reports/recon/tasks/" + shard_id + ".json":
            raise QueueError("shard entry path mismatch: " + shard_id)
        if (not isinstance(entry["sha256"], str) or len(entry["sha256"]) != 64
                or not isinstance(entry["tasks"], int)
                or not isinstance(entry["revision_first"], int)
                or not isinstance(entry["revision_last"], int)):
            raise QueueError("invalid shard entry values: " + shard_id)
    supersedes = index.get("supersedes")
    if "supersedes" not in index:
        # D-9: a chave é obrigatória (§5); o valor pode ser null (D-R6, init).
        raise QueueError("index missing field: supersedes")
    if supersedes is not None:
        if not isinstance(supersedes, dict):
            raise QueueError("invalid supersedes anchor")
        for field in ("path", "revision", "bytes", "sha256", "removed_at_revision"):
            if field not in supersedes:
                raise QueueError("supersedes missing field: " + field)
    return index


def validate_shard(shard, shard_id):
    """Valida um fragmento contra o esquema do §6."""
    if not isinstance(shard, dict):
        raise QueueError("shard must be an object")
    if shard.get("schema_version") != 2 or shard.get("layout") != "sharded-v1":
        raise QueueError("unsupported shard schema")
    if shard.get("kind") != "local_live_queue":
        raise QueueError("shard kind must be local_live_queue")
    parent = parent_of_shard(shard_id)
    if shard.get("shard_id") != shard_id or shard.get("parent_id") != parent:
        raise QueueError("shard id/parent mismatch: " + shard_id)
    if (not isinstance(shard.get("revision_first"), int)
            or not isinstance(shard.get("revision_last"), int)):
        raise QueueError("shard revisions required: " + shard_id)
    tasks = shard.get("tasks")
    if not isinstance(tasks, list) or not tasks:
        raise QueueError("nonempty tasks array required: " + shard_id)
    if shard.get("counts") != count_tasks(tasks):
        raise QueueError("shard counts do not match task states: " + shard_id)
    # INV-2 (R-2/R-3): fragmento inteiro ou parte `a` começa com o
    # registro-pai (único); demais partes não o contêm.
    parents = [t for t in tasks if t.get("parent_id") is None]
    if shard_id == parent or shard_id == parent + "-a":
        if (len(parents) != 1 or tasks[0].get("parent_id") is not None
                or tasks[0].get("id") != parent):
            raise QueueError(f"shard {shard_id} must start with the parent record")
    elif parents:
        raise QueueError(f"parent record must be in part a of shard {parent}")
    for task in tasks:
        task_id = task.get("id", "")
        if shard_key(task_id) != parent:
            raise QueueError(f"task {task_id} does not belong to shard {shard_id}")
        # V-3 (D-1): o pai declarado pertence a este fragmento. O cheque é
        # por fragmento, não por igualdade literal: `parent_id` pode ser
        # um filho (netos, ex.: "A/SCENE/one/DETAIL/two" tem parent_id
        # "A/SCENE/one"), desde que o fragmento do pai seja este.
        # Na fila real não há `parent_id` com "/" (medido: 0/928 na
        # rev 2289), então aqui o cheque coincide com a igualdade literal
        # da spec; a formulação por fragmento preserva o modelo da v1.
        parent_id = task.get("parent_id")
        if parent_id is not None and shard_key(parent_id) != parent:
            raise QueueError(
                f"task {task_id}: parent_id {parent_id} belongs to another shard")
        # R-1: o pai declarado é o pai do fragmento ou um ancestral do id.
        # Sem isso, um filho re-apontado para um irmão passava (a v1 era
        # igualmente cega; o cheque de ancestralidade fecha o caso sem
        # quebrar netos).
        if (parent_id is not None and parent_id != parent
                and not task_id.startswith(parent_id + "/")):
            raise QueueError(
                f"task {task_id}: parent_id {parent_id} is not an ancestor")
    return shard

def atomic_write(path, data):
    """Escrita atômica na forma canônica (§4.3), com fsync."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = canonical_bytes(data)
    fd, temp_name = tempfile.mkstemp(prefix="." + path.name + ".", dir=path.parent)
    temp = Path(temp_name)
    try:
        with os.fdopen(fd, "wb") as target:
            target.write(raw)
            target.flush()
            os.fsync(target.fileno())
        os.replace(temp, path)
        dir_fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    finally:
        temp.unlink(missing_ok=True)


def _legacy_path(index_path):
    """Caminho do arquivo único legado, vizinho ao diretório de fragmentos."""
    return Path(index_path).resolve().parent.parent / LEGACY_FILENAME


def _refuse_legacy(index_path):
    legacy = _legacy_path(index_path)
    if legacy.exists():
        raise QueueError(
            "legacy single-file queue present at " + str(legacy)
            + "; the sharded layout (queue-sharding-spec.md §4.1) refuses to operate")


def load_index(index_path):
    """Lê `reports/recon/tasks/_index.json`, valida o esquema do §5."""
    index_path = Path(index_path)
    _refuse_legacy(index_path)
    try:
        index = json.loads(index_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise QueueError("cannot read index: " + str(error)) from error
    return validate_index(index)


def load_shard(tasks_dir, shard_id):
    """Lê um fragmento (ou parte), valida o esquema do §6 e os ids."""
    # O-3: recusa com o legado presente, como as demais funções §11.
    _refuse_legacy(Path(tasks_dir) / INDEX_FILENAME)
    parent_of_shard(shard_id)
    path = Path(tasks_dir) / (shard_id + ".json")
    try:
        shard = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise QueueError("cannot read shard " + shard_id + ": " + str(error)) from error
    if not isinstance(shard, dict) or not shard.get("tasks"):
        raise QueueError("nonempty tasks array required: " + shard_id)
    validate_task_records(shard["tasks"])
    return validate_shard(shard, shard_id)


def load_merged(index_path):
    """Índice + todos os fragmentos, na ordem canônica D-6 (§9.1).

    `merged.tasks` = [pais, em ordem de fragmento] + [filhos do
    fragmento 1, na ordem do fragmento] + [filhos do fragmento 2] ...
    Não valida a visão mesclada (nem `counts`, nem grafos): a validação
    é papel de `Queue.load()` (`load_merged` + `validate`) e de
    `verify_index()`. Os comandos usam `Queue.load()`, não esta função
    diretamente.
    """
    index_path = Path(index_path)
    index = load_index(index_path)
    tasks_dir = index_path.parent
    parents, children = [], []
    for shard_id in sorted(index["shards"]):
        shard = load_shard(tasks_dir, shard_id)
        for task in shard["tasks"]:
            if task.get("parent_id") is None:
                parents.append(task)
            else:
                children.append(task)
    merged = {"schema_version": 2, "kind": index["kind"], "layout": index["layout"],
              "source_doc": index["source_doc"], "source_doc_sha256": index["source_doc_sha256"],
              "target": index["target"], "milestones": index["milestones"],
              "initial_state_policy": index["initial_state_policy"],
              "expansion_required": index["expansion_required"],
              "tasks": parents + children, "root": index["root"],
              "revision": index["revision"], "seed_sha256": index["seed_sha256"],
              "counts": index["counts"], "history": index["history"]}
    if "control" in index:
        merged["control"] = index["control"]
    return merged


def write_shard(tasks_dir, shard_id, shard, *, revision=None):
    """Serializa um fragmento na forma canônica (§4.3).

    Recalcula `counts` a partir das tarefas; se `revision` for dado,
    atualiza `revision_last` (a revisão de criação, `revision_first`,
    nunca muda). Devolve o SHA-256 do conteúdo escrito, para o índice
    (a spec §11 diz `-> None` e ao mesmo tempo "devolve o SHA-256";
    resolve-se devolvendo o digest, que o índice precisa).
    """
    parent_of_shard(shard_id)
    shard = copy.deepcopy(shard)
    _refuse_legacy(Path(tasks_dir) / INDEX_FILENAME)
    if revision is not None:
        shard["revision_last"] = revision
    shard["counts"] = count_tasks(shard["tasks"])
    validate_shard(shard, shard_id)
    path = Path(tasks_dir) / (shard_id + ".json")
    atomic_write(path, shard)
    return digest_bytes(canonical_bytes(shard))


def write_index(index_path, index):
    """Serializa o índice na forma canônica (§4.3).

    Recalcula `counts` a partir dos fragmentos em disco — nunca confia
    em contagem passada por argumento. As entradas de `shards` (sha,
    nº de tarefas, `revision_last`) são responsabilidade de quem chama
    (normalmente `save_merged`, que acabou de escrever os fragmentos).
    """
    index_path = Path(index_path)
    _refuse_legacy(index_path)
    index = copy.deepcopy(index)
    tasks_dir = index_path.parent
    total = Counter()
    total_tasks = 0
    for shard_id in index["shards"]:
        shard = load_shard(tasks_dir, shard_id)
        shard_counts = count_tasks(shard["tasks"])
        total.update({key: shard_counts[key] for key in COUNT_KEYS})
        total_tasks += len(shard["tasks"])
    counts = {key: total.get(key, 0) for key in COUNT_KEYS}
    counts["total"] = total_tasks
    index["counts"] = counts
    validate_index(index)
    atomic_write(index_path, index)


def verify_index(index_path):
    """Executa V-2, V-3, V-4 e V-7 localmente, antes de qualquer push.

    Devolve a lista de divergências (vazia = PASS). Não levanta
    exceção por divergência de conteúdo: cada problema vira uma
    string na lista. Erro de leitura do índice (arquivo ausente ou
    JSON inválido) levanta QueueError, porque nada pode ser verificado.
    """
    index_path = Path(index_path)
    _refuse_legacy(index_path)
    divergences = []
    try:
        raw_index = index_path.read_bytes()
        index = json.loads(raw_index)
    except (OSError, ValueError) as error:
        raise QueueError("cannot read index: " + str(error)) from error
    try:
        validate_index(index)
    except QueueError as error:
        divergences.append("index schema: " + str(error))
        return divergences
    tasks_dir = index_path.parent
    if escaped_size(raw_index) >= MAX_ESCAPED_BYTES:
        divergences.append(f"index escaped size {escaped_size(raw_index)} >= {MAX_ESCAPED_BYTES}")
    seen = {}
    total = Counter()
    shard_failed = False
    parent_refs = []
    for shard_id in sorted(index["shards"]):
        entry = index["shards"][shard_id]
        path = tasks_dir / (shard_id + ".json")
        if not path.is_file():
            divergences.append(f"shard file missing: {shard_id}")
            shard_failed = True
            continue
        raw = path.read_bytes()
        if escaped_size(raw) >= MAX_ESCAPED_BYTES:
            divergences.append(f"shard {shard_id} escaped size {escaped_size(raw)} >= {MAX_ESCAPED_BYTES}")
        if digest_bytes(raw) != entry["sha256"]:
            divergences.append(f"shard {shard_id}: sha256 mismatch with index")
        try:
            shard = json.loads(raw)
        except ValueError as error:
            divergences.append(f"shard {shard_id}: invalid JSON: {error}")
            shard_failed = True
            continue
        try:
            validate_shard(shard, shard_id)
            validate_task_records(shard["tasks"])
        except QueueError as error:
            divergences.append(f"shard {shard_id}: {error}")
            shard_failed = True
            continue
        if len(shard["tasks"]) != entry["tasks"]:
            divergences.append(
                f"shard {shard_id}: index says {entry['tasks']} tasks, file has {len(shard['tasks'])}")
        if shard["revision_first"] != entry["revision_first"] or shard["revision_last"] != entry["revision_last"]:
            divergences.append(f"shard {shard_id}: revision range mismatch with index")
        for task in shard["tasks"]:
            task_id = task.get("id")
            if task_id in seen:
                divergences.append(f"duplicate task id {task_id} in shards {seen[task_id]} and {shard_id}")
            seen[task_id] = shard_id
            if task.get("parent_id") is not None and parent_of_shard(shard_id) != shard_key(task_id):
                divergences.append(f"task {task_id} does not belong to shard {shard_id}")
            # V-3 explícito (D-1): o pai declarado pertence a este fragmento.
            # Cheque por fragmento, não por igualdade literal (ver validate_shard).
            parent_id = task.get("parent_id")
            if parent_id is not None and shard_key(parent_id) != parent_of_shard(shard_id):
                divergences.append(
                    f"task {task_id}: parent_id {parent_id} belongs to another shard")
            elif (parent_id is not None and parent_id != parent_of_shard(shard_id)
                    and not task_id.startswith(parent_id + "/")):
                # R-1: pai declarado não é o pai do fragmento nem um ancestral do id.
                divergences.append(
                    f"task {task_id}: parent_id {parent_id} is not an ancestor")
            if parent_id is not None:
                parent_refs.append((task_id, parent_id, shard_id))
        # V-4: recontagem a partir da lista de tarefas, nunca do `counts` declarado.
        shard_recount = count_tasks(shard["tasks"])
        if shard.get("counts") != shard_recount:
            divergences.append(
                f"shard {shard_id}: counts {shard.get('counts')} != recount {shard_recount}")
        total.update({key: shard_recount[key] for key in COUNT_KEYS})
    # D-4: arquivos órfãos no diretório (fragmento em disco sem entrada no índice).
    listed = {shard_id + ".json" for shard_id in index["shards"]}
    for path in sorted(tasks_dir.glob("*.json")):
        if path.name == INDEX_FILENAME or path.name in listed:
            continue
        divergences.append(f"orphan shard file not listed in index: {path.name}")
    # P-1: todo `parent_id` existe como registro na visão mesclada, ou é
    # o pai do fragmento (registro que vive na parte `a`). Sem isso, um
    # ancestral intermediário inexistente passava aqui (só `Queue.load()`
    # barrava, via "unknown parent").
    for task_id, parent_id, shard_id in parent_refs:
        parent = parent_of_shard(shard_id)
        # Q-1: isentar `parent_id == pai` só quando a casa do pai
        # (fragmento inteiro ou parte `a`) está listada no índice — se a
        # parte `a` foi apagada do disco e do índice, o pai não existe.
        home_listed = parent in index["shards"] or (parent + "-a") in index["shards"]
        if parent_id not in seen and (parent_id != parent or not home_listed):
            divergences.append(
                f"task {task_id}: parent_id {parent_id} does not exist")
    per_state = {key: total.get(key, 0) for key in COUNT_KEYS}
    per_state["total"] = len(seen)
    # O-2: se algum fragmento falhou, a recontagem está incompleta e a
    # comparação de `counts` do índice seria enganosa — as divergências
    # do fragmento já explicam o problema.
    if not shard_failed and index.get("counts") != per_state:
        divergences.append(
            f"index counts {index.get('counts')} != recount {per_state}")
    return divergences


def _part_map(index_path):
    """Mapa id de tarefa -> shard_id, a partir dos fragmentos em disco."""
    index = load_index(index_path)
    tasks_dir = Path(index_path).parent
    part_of = {}
    shards = {}
    for shard_id in index["shards"]:
        shard = load_shard(tasks_dir, shard_id)
        shards[shard_id] = shard
        for task in shard["tasks"]:
            part_of[task["id"]] = shard_id
    return index, shards, part_of


def save_merged(index_path, data, *, revision=None):
    """Persiste uma visão mesclada: fragmentos tocados + índice.

    Uso de manutenção/teste e passo final de toda mutação: divide as
    tarefas por fragmento de origem (tarefa nova vai para a última
    parte do pai), escreve só os fragmentos cujo conteúdo mudou e
    atualiza as entradas correspondentes no índice. `revision`, quando
    dado, atualiza `revision_last` dos fragmentos tocados. Não avança
    a revisão global nem o histórico — quem chama decide isso.
    """
    index_path = Path(index_path)
    validate(data)
    index, shards, part_of = _part_map(index_path)
    tasks_dir = index_path.parent
    grouped = {shard_id: [] for shard_id in index["shards"]}
    for task in data["tasks"]:
        shard_id = part_of.get(task["id"])
        if shard_id is None:
            parent = shard_key(task["id"])
            parts = sorted(s for s in index["shards"] if parent_of_shard(s) == parent)
            if not parts:
                raise QueueError("no shard for parent: " + parent)
            shard_id = parts[-1]
        grouped[shard_id].append(task)
    for shard_id, tasks in grouped.items():
        old = shards[shard_id]
        new_shard = copy.deepcopy(old)
        new_shard["tasks"] = tasks
        new_shard["counts"] = count_tasks(tasks)
        if canonical_bytes(new_shard) != canonical_bytes(old):
            sha = write_shard(tasks_dir, shard_id, new_shard,
                              revision=revision if revision is not None else None)
            index["shards"][shard_id].update(
                {"sha256": sha, "tasks": len(tasks),
                 "revision_last": revision if revision is not None else old["revision_last"]})
    index["revision"] = data["revision"]
    index["history"] = data["history"]
    index["root"] = data["root"]
    if "control" in data:
        index["control"] = data["control"]
    elif "control" in index:
        del index["control"]
    write_index(index_path, index)

class Queue:
    """Fila viva sobre o layout fragmentado.

    `path` é o caminho do índice (`reports/recon/tasks/_index.json`).
    Todos os comandos operam sobre a visão mesclada (`load_merged`) e
    persistem só os fragmentos tocados + o índice (`save_merged`).
    """

    def __init__(self, path, clock=time.time):
        self.path = Path(path).resolve()
        self.tasks_dir = self.path.parent
        self.clock = clock

    @contextmanager
    def locked(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.with_suffix(self.path.suffix + ".lock").open("a+") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(lock, fcntl.LOCK_UN)

    def load_index(self):
        return load_index(self.path)

    def load_shard(self, shard_id):
        return load_shard(self.tasks_dir, shard_id)

    def load_merged(self):
        return load_merged(self.path)

    def verify_index(self):
        return verify_index(self.path)

    def load(self):
        data = self.load_merged()
        if data.get("kind") != "local_live_queue" or not Path(data.get("root", "")).is_absolute():
            raise QueueError("not an initialized live queue")
        return validate(data)

    def _record(self, data, action, task_id, actor, extra=None):
        """Acrescenta uma entrada ao histórico e mantém a janela de 200 (§7.2)."""
        entry = {"revision": data["revision"], "action": action,
                 "task": task_id, "actor": actor, "at": self.clock()}
        if extra:
            entry.update(extra)
        data["history"].append(entry)
        del data["history"][:-HISTORY_LIMIT]
        return entry

    def _persist(self, data):
        save_merged(self.path, data, revision=data["revision"])

    def init(self, seed, root):
        with self.locked():
            _refuse_legacy(self.path)
            if self.path.exists():
                raise QueueError("queue already exists; refusing overwrite")
            seed = Path(seed).resolve()
            data = validate_seed(json.loads(seed.read_text()))
            if data.get("kind") != "planning_seed_not_live_execution_state":
                raise QueueError("explicit planning seed required")
            if any(t["state"] != "pending" or t.get("lease") for t in data["tasks"]):
                raise QueueError("seed tasks must all be pending without leases")
            root = Path(root).resolve()
            source = root / relative_path(data["source_doc"])
            if digest(source) != data.get("source_doc_sha256"):
                raise QueueError("seed source document hash mismatch")
            # Divide a semente em fragmentos por pai (D-1/D-2), ordem da semente.
            grouped = {}
            for task in data["tasks"]:
                grouped.setdefault(shard_key(task["id"]), []).append(task)
            index = {"schema_version": 2, "kind": "local_live_queue", "layout": "sharded-v1",
                     "source_doc": data["source_doc"], "source_doc_sha256": data["source_doc_sha256"],
                     "target": data.get("target", ""), "milestones": data.get("milestones", []),
                     "initial_state_policy": data.get("initial_state_policy", ""),
                     "expansion_required": data.get("expansion_required", True),
                     "root": str(root), "seed_sha256": digest(seed),
                     "revision": 0, "counts": count_tasks(data["tasks"]),
                     "history": [], "shards": {}, "supersedes": None}
            self.tasks_dir.mkdir(parents=True, exist_ok=True)
            for shard_id in sorted(grouped):
                # INV-2: registro-pai primeiro no fragmento, seja qual for
                # a ordem da semente (ordem estável nos demais registros).
                tasks = sorted(grouped[shard_id], key=lambda t: t.get("parent_id") is not None)
                shard = {"schema_version": 2, "kind": "local_live_queue", "layout": "sharded-v1",
                         "parent_id": shard_id, "shard_id": shard_id,
                         "revision_first": 0, "revision_last": 0,
                         "counts": count_tasks(tasks), "tasks": tasks}
                sha = write_shard(self.tasks_dir, shard_id, shard)
                index["shards"][shard_id] = {
                    "path": "reports/recon/tasks/" + shard_id + ".json", "sha256": sha,
                    "tasks": len(tasks), "revision_first": 0, "revision_last": 0}
            atomic_write(self.path, index)
            return {"tasks": len(data["tasks"]), "shards": len(grouped),
                    "queue": str(self.path)}

    def task(self, data, task_id):
        for task in data["tasks"]:
            if task["id"] == task_id:
                return task
        raise QueueError("unknown task id")

    def file_ref(self, data, value):
        relative_path(value)
        root = Path(data["root"])
        path = (root / value).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            raise QueueError("reference must resolve to a regular file within queue root")
        return {"path": value, "sha256": digest(path)}

    def relocate(self, root, actor, note):
        """Move a quiescent queue, preserving approvals only after revalidation."""
        if not actor.strip() or not note.strip():
            raise QueueError("relocation requires actor and rationale")
        with self.locked():
            data = self.load()
            if any(t.get("lease") for t in data["tasks"]):
                raise QueueError("relocation refuses outstanding leases; recover idle workers first")
            previous = data["root"]
            destination = Path(root).resolve()
            if not destination.is_dir():
                raise QueueError("relocation root must be a directory")
            data["root"] = str(destination)
            refs = [{"path": data["source_doc"], "sha256": data["source_doc_sha256"]}]
            for task in data["tasks"]:
                if task["state"] in {"done", "review"}:
                    refs.extend(task["input_refs"] + task["evidence_refs"])
            unique = {(r["path"], r["sha256"]): r for r in refs}
            self.check_refs(data, list(unique.values()))
            data["revision"] += 1
            self._record(data, "relocate", "queue", actor,
                         {"note": note, "previous_root": previous, "root": str(destination),
                          "verified_refs": len(unique)})
            data["counts"] = count_tasks(data["tasks"])
            validate(data)
            self._persist(data)
            return {"root": str(destination), "previous_root": previous,
                    "verified_refs": len(unique), "revision": data["revision"]}

    def check_refs(self, data, refs):
        for ref in refs:
            if self.file_ref(data, ref["path"])["sha256"] != ref["sha256"]:
                raise QueueError("stale reference: " + ref["path"])

    def pause_info(self, data):
        control = data.get("control")
        return {**control, "active": self.clock() < control["not_before_epoch"]} if control else None

    def pause(self, until, note, actor="coordinator"):
        timestamp = aware_timestamp(until)
        if timestamp <= self.clock() or not note.strip() or not actor.strip():
            raise QueueError("pause requires a future timestamp, actor and rationale")
        with self.locked():
            data = self.load()
            data["control"] = {"not_before": until, "not_before_epoch": timestamp,
                               "note": note, "actor": actor}
            validate(data)
            data["revision"] += 1
            self._record(data, "pause", "queue", actor, {"control": data["control"]})
            data["counts"] = count_tasks(data["tasks"])
            self._persist(data)
            return self.pause_info(data)

    def import_children(self, manifest, actor, note):
        if not actor.strip() or not note.strip():
            raise QueueError("child import requires actor and rationale")
        manifest = Path(manifest).resolve()
        raw = manifest.read_bytes()
        incoming = json.loads(raw)
        if (not isinstance(incoming, dict) or incoming.get("schema_version") != 1
                or incoming.get("kind") != "child_planning_specs"
                or not isinstance(incoming.get("tasks"), list) or not incoming["tasks"]):
            raise QueueError("nonempty child_planning_specs manifest required")
        if len(incoming["tasks"]) > 1000:
            raise QueueError("child import is bounded to 1000 tasks per manifest")
        children = copy.deepcopy(incoming["tasks"])
        with self.locked():
            data = self.load()
            existing = {t["id"]: t for t in data["tasks"]}
            for child in children:
                if not isinstance(child, dict):
                    raise QueueError("child task must be an object")
                parent = existing.get(child.get("parent_id"))
                if not parent:
                    raise QueueError("child parent must already exist in live queue")
                if parent["state"] in ACTIVE | {"review", "evidence_ready", "done"} or parent.get("lease"):
                    raise QueueError("parent must be idle and incomplete before scope expansion")
                if child.get("state") != "pending" or any(child.get(k) for k in ("owner", "lease", "review", "attempts", "evidence_refs")):
                    raise QueueError("new children must be pending without execution or review history")
                for field in ("input_refs", "allowed_paths", "outputs"):
                    if not isinstance(child.get(field), list) or not child[field]:
                        raise QueueError("child requires nonempty exact " + field)
                if not isinstance(child.get("role"), str) or not child["role"].strip():
                    raise QueueError("child role required")
                for output in child["outputs"]:
                    if not isinstance(output, str):
                        raise QueueError("child output path must be a string")
                    relative_path(output)
                child["planning_seed"] = False
            data["tasks"].extend(children)
            data["counts"] = count_tasks(data["tasks"])
            validate(data)
            # Hash each contained resolved input once for this locked import only.
            # No stat-based digest is persisted or reused between operations.
            root = Path(data["root"])
            verified_inputs = {}
            requested_paths = {}

            def fingerprint(path):
                st = path.stat()
                return (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)

            for child in children:
                for ref in child["input_refs"]:
                    path = (root / relative_path(ref["path"])).resolve()
                    if not path.is_relative_to(root) or not path.is_file():
                        raise QueueError("reference must resolve to a regular file within queue root")
                    requested_paths[ref["path"]] = path
                    prior = verified_inputs.get(path)
                    if prior is not None:
                        if prior["sha256"] != ref["sha256"]:
                            raise QueueError("conflicting expected SHA256 for one input: " + ref["path"])
                        continue
                    before = fingerprint(path)
                    actual = digest(path)
                    if fingerprint(path) != before:
                        raise QueueError("input changed while hashing: " + ref["path"])
                    if actual != ref["sha256"]:
                        raise QueueError("stale reference: " + ref["path"])
                    verified_inputs[path] = {"sha256": actual, "fingerprint": before}
            # A later input read must not conceal an earlier input changing.
            for relative, resolved in requested_paths.items():
                if ((root / relative).resolve() != resolved
                        or fingerprint(resolved) != verified_inputs[resolved]["fingerprint"]):
                    raise QueueError("input changed during import: " + relative)
            data["revision"] += 1
            entry_extra = {"note": note, "manifest_path": str(manifest),
                           "manifest_sha256": hashlib.sha256(raw).hexdigest(),
                           "unique_input_files_hashed": len(verified_inputs),
                           "child_ids": [c["id"] for c in children]}
            entry = self._record(data, "import_children", "queue", actor, entry_extra)
            self._persist(data)
            return entry

    def blockers(self, data, task):
        states = {t["id"]: t["state"] for t in data["tasks"]}
        return [dep for dep in task["dependencies"] if states[dep] != "done"]

    def check_dependency_evidence(self, data, task, *, include_children=False):
        by_id = {item["id"]: item for item in data["tasks"]}
        children = {}
        for item in data["tasks"]:
            if item.get("parent_id") is not None:
                children.setdefault(item["parent_id"], []).append(item["id"])

        pending = list(task["dependencies"])
        if include_children:
            pending.extend(children.get(task["id"], []))
        visited = set()
        verified_refs = set()
        while pending:
            current = pending.pop()
            if current in visited:
                continue
            visited.add(current)
            related = by_id[current]
            if related["state"] != "done":
                raise QueueError("dependency chain no longer done: " + current)
            for ref in related["input_refs"] + related["evidence_refs"]:
                identity = (ref["path"], ref["sha256"])
                if identity not in verified_refs:
                    self.check_refs(data, [ref])
                    verified_refs.add(identity)
            pending.extend(related["dependencies"])
            # Aceitar uma tarefa-pai depende implicitamente dos filhos descobertos.
            pending.extend(children.get(current, []))

    def owned(self, task, owner, lease_id):
        if task.get("owner") != owner or not task.get("lease") or task["lease"]["id"] != lease_id:
            raise QueueError("owner/lease token mismatch")
        if task["lease"]["expires_at"] <= self.clock():
            raise QueueError("lease expired; explicit idle recovery required")

    def mutate(self, action, task_id, actor, operation):
        if not actor or not actor.strip():
            raise QueueError("actor required")
        with self.locked():
            data = self.load()
            task = self.task(data, task_id)
            result = operation(data, task)
            data["counts"] = count_tasks(data["tasks"])
            validate(data)
            data["revision"] += 1
            self._record(data, action, task_id, actor)
            self._persist(data)
            return copy.deepcopy(result if result is not None else task)

    def configure(self, task_id, actor, inputs, paths=None, resources=None):
        def operation(data, task):
            if task["state"] not in CLAIMABLE | {"blocked_external", "needs_input"} or task.get("lease"):
                raise QueueError("task cannot be configured while active or done")
            if not inputs:
                raise QueueError("at least one exact input required")
            task["input_refs"] = [self.file_ref(data, p) for p in inputs]
            if paths is not None:
                task["allowed_paths"] = [relative_path(p) for p in paths]
            if not task["allowed_paths"]:
                raise QueueError("allowed paths required")
            if resources is not None:
                if any(not isinstance(r, str) or not r.strip() for r in resources):
                    raise QueueError("resource names must be nonempty strings")
                task["resource_locks"] = sorted(set(resources))
            task["planning_seed"] = False
            task["state"] = "pending"
        return self.mutate("configure", task_id, actor, operation)

    def claim(self, task_id, owner, ttl=600):
        if not 1 <= ttl <= 86400:
            raise QueueError("lease seconds must be 1..86400")
        def operation(data, task):
            if (pause := self.pause_info(data)) and pause["active"]:
                raise QueueError("queue paused until " + pause["not_before"])
            if task["state"] not in CLAIMABLE or task.get("lease"):
                raise QueueError("task not claimable; expired leases must be recovered explicitly")
            if task.get("planning_seed", True) or not task["input_refs"]:
                raise QueueError("configure exact inputs and scope before claim")
            if self.blockers(data, task):
                raise QueueError("dependencies not done")
            self.check_dependency_evidence(data, task)
            self.check_refs(data, task["input_refs"])
            resources = set(task["resource_locks"])
            for other in data["tasks"]:
                if other.get("lease") and resources.intersection(other["resource_locks"]):
                    raise QueueError("exclusive resource held by " + other["id"])
            now = self.clock()
            task.update(state="leased", owner=owner, review=None, evidence_refs=[],
                        lease={"id": uuid.uuid4().hex, "expires_at": now + ttl,
                               "heartbeat_at": now, "ttl": ttl})
            task["attempts"].append({"id": uuid.uuid4().hex, "owner": owner,
                                     "started_at": now, "lease_id": task["lease"]["id"]})
        return self.mutate("claim", task_id, owner, operation)

    def heartbeat(self, task_id, owner, lease_id, start=False):
        def operation(data, task):
            self.owned(task, owner, lease_id)
            if task["state"] not in {"leased", "running"}:
                raise QueueError("heartbeat/start only for leased or running task")
            now = self.clock()
            task["lease"].update(heartbeat_at=now, expires_at=now + task["lease"]["ttl"])
            if start:
                task["state"] = "running"
        return self.mutate("start" if start else "heartbeat", task_id, owner, operation)

    def checkpoint(self, task_id, owner, lease_id, state, note, evidence):
        if state not in {"running", "ready", "evidence_ready", "failed_retryable", "blocked_external", "needs_input"}:
            raise QueueError("invalid checkpoint state")
        if not note.strip():
            raise QueueError("checkpoint note/next action required")
        def operation(data, task):
            self.owned(task, owner, lease_id)
            if task["state"] not in {"leased", "running"}:
                raise QueueError("checkpoint only from leased/running")
            self.check_refs(data, task["input_refs"])
            refs = [self.file_ref(data, p) for p in evidence]
            if state == "evidence_ready" and not refs:
                raise QueueError("evidence_ready requires output references")
            if state == "evidence_ready":
                expected = set(task.get("outputs", []))
                supplied = {r["path"] for r in refs}
                if expected and not expected.issubset(supplied):
                    raise QueueError("evidence_ready requires every declared output, including the full report")
                report = task.get("outputs", [])[-1] if task.get("outputs") else None
                if report and not Path(data["root"], report).is_file():
                    raise QueueError("full report missing")
            task.update(state=state, evidence_refs=refs, next_action=note)
            task["attempts"][-1].update(checkpoint_at=self.clock(), state=state, note=note,
                                        evidence_refs=copy.deepcopy(refs))
            if state != "running":
                task["lease"] = None
                if state == "evidence_ready":
                    task["state"] = "review"
        return self.mutate("checkpoint", task_id, owner, operation)

    def review(self, task_id, reviewer, accept, note):
        if not note.strip():
            raise QueueError("review rationale required")
        def operation(data, task):
            if task["state"] != "review" or task.get("lease"):
                raise QueueError("task not awaiting review")
            authors = {a["owner"] for a in task["attempts"]}
            if reviewer in authors or reviewer == task.get("owner"):
                raise QueueError("independent reviewer required")
            if accept and self.blockers(data, task):
                raise QueueError("dependencies no longer satisfied")
            if accept and any(t.get("parent_id") == task_id and t["state"] != "done" for t in data["tasks"]):
                raise QueueError("parent still has unfinished discovered children")
            if accept:
                self.check_dependency_evidence(data, task, include_children=True)
                self.check_refs(data, task["input_refs"] + task["evidence_refs"])
            if not task["evidence_refs"]:
                raise QueueError("review requires evidence")
            task["review"] = {"reviewer": reviewer, "verdict": "accept" if accept else "reject",
                              "note": note, "at": self.clock(),
                              "evidence_refs": copy.deepcopy(task["evidence_refs"])}
            task["state"] = "done" if accept else "rejected"
            task["next_action"] = note
        return self.mutate("review", task_id, reviewer, operation)

    def recover(self, task_id, actor, note, confirm_idle=False):
        if not confirm_idle or not note.strip():
            raise QueueError("recovery requires explicit idle attestation and rationale")
        def operation(data, task):
            lease = task.get("lease")
            if not lease or lease["expires_at"] > self.clock():
                raise QueueError("only expired leases can be recovered")
            task["attempts"][-1].update(recovered_at=self.clock(), recovery_note=note,
                                        recovery_actor=actor)
            task.update(state="stale", lease=None, next_action=note)
        return self.mutate("recover", task_id, actor, operation)

    def status(self, ready=False):
        with self.locked():
            data = self.load()
            if ready:
                if (pause := self.pause_info(data)) and pause["active"]:
                    return []
                return [{"id": t["id"], "role": t.get("role"), "configured": not t.get("planning_seed", True)}
                        for t in data["tasks"] if t["state"] in CLAIMABLE and not self.blockers(data, t)]
            return {"revision": data["revision"], "counts": dict(Counter(t["state"] for t in data["tasks"])),
                    "pause": self.pause_info(data),
                    "expired_leases": [t["id"] for t in data["tasks"]
                                       if t.get("lease") and t["lease"]["expires_at"] <= self.clock()]}

    def prepare(self, task_id):
        """Token-efficient mandatory task brief; validate refs before exposing scope."""
        with self.locked():
            data = self.load()
            task = self.task(data, task_id)
            blockers = self.blockers(data, task)
            refs = task["input_refs"] + task["evidence_refs"]
            checked = []
            for ref in refs:
                actual = self.file_ref(data, ref["path"])
                if actual["sha256"] != ref["sha256"]:
                    raise QueueError("stale reference: " + ref["path"])
                checked.append({"path": ref["path"], "sha256": actual["sha256"]})
            deps = []
            for dep in task["dependencies"]:
                parent = self.task(data, dep)
                deps.append({"id": dep, "state": parent["state"],
                             "summary": parent.get("next_action", "")})
            return {"id": task_id, "state": task["state"], "title": task["title"],
                    "objective": task.get("input_and_steps", ""),
                    "acceptance": task["acceptance"], "blockers": blockers,
                    "dependencies": deps, "verified_inputs": checked,
                    "outputs": task["outputs"], "next_action": task.get("next_action", ""),
                    "full_report_path": task["outputs"][-1] if task["outputs"] else None,
                    "summary_only": True}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--queue", type=Path, default=Path("reports/recon/tasks/_index.json"))
    commands = p.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init")
    init.add_argument("--seed", type=Path, required=True)
    init.add_argument("--root", type=Path, default=Path.cwd())
    commands.add_parser("status")
    commands.add_parser("ready")
    commands.add_parser("verify")
    prepare = commands.add_parser("prepare", help="mandatory hash-checked compact task brief")
    prepare.add_argument("task")
    relocate = commands.add_parser("relocate")
    relocate.add_argument("--root", type=Path, required=True)
    relocate.add_argument("--actor", required=True)
    relocate.add_argument("--note", required=True)
    pause = commands.add_parser("pause")
    pause.add_argument("--until", required=True)
    pause.add_argument("--note", required=True)
    pause.add_argument("--actor", default="coordinator")
    children = commands.add_parser("import-children")
    children.add_argument("--manifest", type=Path, required=True)
    children.add_argument("--actor", required=True)
    children.add_argument("--note", required=True)
    for command in ("configure", "claim", "start", "heartbeat", "checkpoint", "review", "recover"):
        sub = commands.add_parser(command)
        sub.add_argument("task")
        sub.add_argument("--actor", required=True)
        if command == "configure":
            sub.add_argument("--input", action="append", required=True)
            sub.add_argument("--allowed-path", action="append")
            sub.add_argument("--resource", action="append")
        if command == "claim":
            sub.add_argument("--seconds", type=int, default=600)
        if command in ("start", "heartbeat", "checkpoint"):
            sub.add_argument("--lease-id", required=True)
        if command in ("checkpoint", "review", "recover"):
            sub.add_argument("--note", required=True)
        if command == "checkpoint":
            sub.add_argument("--state", required=True)
            sub.add_argument("--evidence", action="append", default=[])
        if command == "review":
            sub.add_argument("--verdict", choices=("accept", "reject"), required=True)
        if command == "recover":
            sub.add_argument("--confirm-idle", action="store_true")
    a = p.parse_args(argv)
    q = Queue(a.queue)
    try:
        if a.command == "init":
            result = q.init(a.seed, a.root)
        elif a.command == "verify":
            result = {"divergences": q.verify_index()}
        elif a.command in ("ready", "status"):
            result = q.status(ready=a.command == "ready")
        elif a.command == "prepare":
            result = q.prepare(a.task)
        elif a.command == "pause":
            result = q.pause(a.until, a.note, a.actor)
        elif a.command == "relocate":
            result = q.relocate(a.root, a.actor, a.note)
        elif a.command == "import-children":
            result = q.import_children(a.manifest, a.actor, a.note)
        elif a.command == "configure":
            result = q.configure(a.task, a.actor, a.input, a.allowed_path, a.resource)
        elif a.command == "claim":
            result = q.claim(a.task, a.actor, a.seconds)
        elif a.command in ("start", "heartbeat"):
            result = q.heartbeat(a.task, a.actor, a.lease_id, start=a.command == "start")
        elif a.command == "checkpoint":
            result = q.checkpoint(a.task, a.actor, a.lease_id, a.state, a.note, a.evidence)
        elif a.command == "review":
            result = q.review(a.task, a.actor, a.verdict == "accept", a.note)
        else:
            result = q.recover(a.task, a.actor, a.note, a.confirm_idle)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 2 if a.command == "verify" and result["divergences"] else 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
