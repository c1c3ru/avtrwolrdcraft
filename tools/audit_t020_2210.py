"""Read-only T020 provenance check against the #187 queue snapshots."""
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

from recon_il2cpp import Metadata

BASE = "0731d02a45526dcc10d94577e92960a3645e97b2"
CURRENT = "5b5832641c022fd22630fbb1402fea758834ce83"


def report(name, commit=CURRENT):
    return json.loads(subprocess.check_output(
        ["git", "show", f"{commit}:reports/recon/{name}.json"]))


def check_hash(data, expected, label):
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch: {label}")


def verify_pair(apks, inputs, directory):
    base = apks[inputs["metadata"]["apk"]]["package"]
    identities = {}
    for kind in ("metadata", "native"):
        ref = inputs[kind]
        apk = Path(ref["apk"])
        record = apks[str(apk)]
        package = record["package"]
        if any(package[k] != base[k] for k in ("name", "versionCode")):
            raise ValueError(f"Package/version mismatch: {apk}")
        check_hash(apk.read_bytes(), record["sha256"], apk)
        with zipfile.ZipFile(apk) as archive:
            member = archive.read(ref["member"])
        check_hash(member, ref["sha256"], ref["member"])
        local = directory / Path(ref["member"]).name
        check_hash(local.read_bytes(), ref["sha256"], local)
        identities[kind] = {k: ref[k] for k in ("apk", "member", "sha256")}
        identities[kind]["apk_sha256"] = record["sha256"]
        if kind == "metadata":
            metadata = member
    return identities, metadata


def children(queue, state):
    return {t["id"]: t for t in queue["tasks"]
            if t["parent_id"] == "T020" and t["state"] == state}


def main():
    queue = report("tasks")
    done = children(queue, "done")
    blocked = children(queue, "blocked_external")
    if len(done) != 106 or len(blocked) != 20 or done != children(report("tasks", BASE), "done"):
        raise ValueError("Unexpected T020 snapshot or changed accepted records")
    apks = {a["path"]: a for a in report("baseline")["apks"]}
    inputs = report("il2cpp_bootstrap")["inputs"]
    pair, raw = verify_pair(apks, inputs, Path("il2cpp_in"))
    metadata = Metadata(raw)
    names = {t["namespace"] + "." + t["name"] for t in metadata.types}
    rows = []
    for key, task in sorted(blocked.items()):
        scope = task["scope"]
        name = scope["class_name"]
        rows.append(dict(task=key, class_name=name, declared_errors=scope["declared_counts"]["err"],
                         failure=scope["failure_cause"], exact_type_present=name in names))
    result = dict(commit=CURRENT, revision=queue["revision"], accepted_unchanged_since=BASE,
                  accepted=len(done), package=apks[inputs["metadata"]["apk"]]["package"],
                  inputs=pair, metadata_version=metadata.version, type_count=len(metadata.types),
                  declared_errors=sum(r["declared_errors"] for r in rows), blocked=rows)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
