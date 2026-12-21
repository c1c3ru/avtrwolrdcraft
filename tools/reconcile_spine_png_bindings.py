#!/usr/bin/env python3
"""T018 binary PNG dimensions, specialized templates and original material candidates."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
import struct
import subprocess
import sys
import zlib

from reconcile_client_media import RESOURCES, SPINE, git
from reconcile_spine_atlas_pages import ROOT, page_names, read_blobs

BASE = RESOURCES + "AvatarSpine/"
BLANK = "145a07dbcb5cf07a4a8560492854177f3d6ce292"
LINKS = "out/recon/tasks/T032/spine-links.json"
FAMILIES = (
    ("Baby_Spine", "Kinds/Baby", "manifest"), ("Toddler_Spine", "Kinds/Toddler", "manifest"),
    ("Pet_Cat_Spine", "Pets/Cat", "pet"), ("Pet_Dog_Spine", "Pets/Dog", "pet"),
    ("Pet_Horse_Spine", "Pets/Horse", "pet"),
)


def digest(obj):
    return sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def png_size(prefix):
    if len(prefix) < 33 or prefix[:16] != b"\x89PNG\r\n\x1a\n\0\0\0\rIHDR":
        raise ValueError("not a complete PNG IHDR")
    if zlib.crc32(prefix[12:29]) != struct.unpack(">I", prefix[29:33])[0]:
        raise ValueError("IHDR CRC mismatch")
    w, h = struct.unpack(">II", prefix[16:24])
    if not (0 < w < 2**31 and 0 < h < 2**31):
        raise ValueError("invalid IHDR dimensions")
    return [w, h]


def declared(raw):
    names = page_names(raw)
    blocks = re.split(r"\r?\n[ \t]*\r?\n(?:[ \t]*\r?\n)*", raw.decode("utf-8-sig").strip())
    for name, block in zip(names, blocks):
        yield name, list(map(int, block.splitlines()[1].strip().split(":", 1)[1].split(",")))


def tree(repo, commit, *roots):
    result = {}
    for row in git(repo, "ls-tree", "-rz", commit, "--", *roots).split(b"\0"):
        if row:
            meta, path = row.split(b"\t", 1)
            _, kind, oid = meta.split()
            if kind == b"blob":
                result[path.decode()] = oid.decode()
    return result


def prefixes(repo, oids):
    result = {}
    with subprocess.Popen(["git", "-C", str(repo), "cat-file", "--batch"],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as p:
        try:
            for oid in sorted(set(oids)):
                p.stdin.write((oid + "\n").encode()); p.stdin.flush()
                h = p.stdout.readline().split()
                if len(h) != 3 or h[0].decode() != oid or h[1] != b"blob":
                    raise ValueError(f"unavailable PNG blob {oid}")
                n = int(h[2]); prefix = p.stdout.read(min(n, 64))
                if len(prefix) != min(n, 64):
                    raise ValueError("truncated blob")
                result[oid] = prefix; n -= len(prefix)
                while n:
                    chunk = p.stdout.read(min(n, 1024*1024))
                    if not chunk:
                        raise ValueError("truncated blob")
                    n -= len(chunk)
                if p.stdout.read(1) != b"\n":
                    raise ValueError("invalid blob terminator")
        except BaseException:
            p.terminate()
            raise
        finally:
            p.stdin.close()
        if p.wait():
            raise ValueError("cat-file failed")
    return result


def pieces(obj):
    if isinstance(obj, dict):
        if "template" in obj or "file" in obj:
            if not (isinstance(obj.get("template"), str) and isinstance(obj.get("file"), str)):
                raise ValueError("invalid catalog piece")
            yield obj
        for v in obj.values():
            yield from pieces(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from pieces(v)


def catalog_candidates(catalog, pages, paths):
    found = defaultdict(set)
    bad = []
    entries = 0
    for p in pieces(catalog):
        entries += 1
        template, file = p["template"], p["file"]
        page = template.removeprefix("Templates/")
        path = BASE + "Clothing/" + PurePosixPath(file).name
        if not template.startswith("Templates/") or page not in pages:
            bad.append({"kind":"outside_atlas", "page":page})
        elif not file.lower().endswith(".png") or path not in paths:
            bad.append({"kind":"missing_resource", "path":path})
        elif paths[path] == BLANK:
            bad.append({"kind":"same_blank_blob", "path":path})
        else:
            found[page].add(path)
    return found, bad, entries


def material_index(link_doc):
    result = defaultdict(set)
    for key, row in link_doc["info"].items():
        file, kind, pid = key.split("|", 2)
        if kind != "mat" or not isinstance(row, dict):
            continue
        tex = row.get("mainTex")
        if isinstance(tex, dict) and tex.get("fileID") == 0 and isinstance(tex.get("name"), str):
            result[(file, tex["name"])].add(tex["pathID"])
    return result


def source_candidates(materials, source_file, page):
    return sorted(materials.get((source_file, page), set()))


def atlas_file(row):
    # Use only an explicit exporter provenance note. Multiple conflicting notes
    # are unknown, and names from other files are never silently promoted.
    files={m.group(1) for note in row.get("notes", [])
           if (m:=re.fullmatch(r"atlas resolved in external file (.+)", note))}
    if len(files)>1:
        raise ValueError("conflicting external atlas notes")
    if files:
        return next(iter(files)), "explicit_external_atlas_note"
    return row["sourceFile"], "skeleton_source_file_candidate"


def build(repo, ref):
    commit = git(repo, "rev-parse", "--verify", ref+"^{commit}").decode().strip()
    paths = tree(repo, commit, ROOT, BASE)
    def read(path):
        return git(repo, "show", f"{commit}:{path}")
    idx_raw, link_raw = read(RESOURCES+SPINE), read(LINKS)
    index = json.loads(idx_raw)["skeletons"]
    links = material_index(json.loads(link_raw))
    atlases = read_blobs(repo, commit, sorted(p for p in paths if p.startswith(ROOT) and p.endswith(".atlas.txt")))
    pngs = {p:oid for p,oid in paths.items() if p.startswith(ROOT) and p.lower().endswith(".png")}
    heads = prefixes(repo,pngs.values())
    count = Counter(); mismatches=[]; bad=[]; by_folder=defaultdict(dict)
    for row in index:
        if not row["renderable"]:
            continue
        folder = row["folder"]
        raw = atlases[ROOT+folder+"/"+folder+".atlas.txt"]
        source, basis = atlas_file(row)
        for name, expected in declared(raw):
            count["pages"] += 1
            path = ROOT+folder+"/"+name
            oid = pngs.get(path)
            if oid is None:
                bad.append({"path":path,"reason":"missing PNG"});continue
            try:
                actual=png_size(heads[oid])
            except ValueError as exc:
                bad.append({"path":path,"reason":str(exc)});continue
            count["readable_ihdr"] += 1
            if actual==expected:
                count["matches"]+=1;continue
            count["mismatches"]+=1
            classification="transparent_known_blob" if oid==BLANK and actual==[1,1] else "other"
            count[classification]+=1
            info={"folder":folder,"page":name[:-4],"declared":expected,"actual":actual,"oid":oid,
                  "skeleton_source_file":row["sourceFile"],"source_file":source,"source_file_basis":basis,
                  "source_texture_pathids":source_candidates(links,source,name[:-4]),
                  "classification":classification}
            mismatches.append(info); by_folder[folder][name[:-4]]=info
    families=[]; all_pages={}
    for generic,special,catfile in FAMILIES:
        orig=ROOT+generic+"/"+generic
        alt=BASE+special+"/Spine"
        a,b=read(orig+".atlas.txt"),read(alt+".atlas.txt")
        s,t=read(orig+".skel.bytes"),read(alt+".skel.bytes")
        raw=read(BASE+special+"/"+catfile+".json")
        candidates,errors,n=catalog_candidates(json.loads(raw),{p[:-4] for p in page_names(b)},paths)
        ident=a==b and s==t
        blank={page for page,row in by_folder[generic].items() if row["classification"]=="transparent_known_blob"}
        covered=blank&candidates.keys() if ident else set()
        all_pages[generic]=set(candidates)
        families.append({"generic":generic,"specialized":special,"identical_atlas_and_skeleton":ident,
            "generic_atlas_sha256":sha256(a).hexdigest(),"special_atlas_sha256":sha256(b).hexdigest(),
            "generic_skeleton_sha256":sha256(s).hexdigest(),"special_skeleton_sha256":sha256(t).hexdigest(),
            "catalog_sha256":sha256(raw).hexdigest(),"transparent_pages":len(blank),"with_catalog_candidate":len(covered),
            "catalog_entries":n,"findings":errors,"without_candidate":sorted(blank-covered),
            "samples":[{"page":p,"resource":sorted(candidates[p])[0]} for p in sorted(covered)[:3]]})
    residual=[]
    for row in families:
        g=row["generic"]
        for page in row["without_candidate"]:
            item=by_folder[g][page]
            residual.append({"folder":g,"page":page,"source_file":item["source_file"],"source_file_basis":item["source_file_basis"],
                "source_texture_pathids":item["source_texture_pathids"],
                "other_family_exact_template_names":sorted(k for k,v in all_pages.items() if k!=g and page in v)})
    other=[m for m in mismatches if m["classification"]=="other"]
    def cardinality(rows):
        return dict(Counter("unique" if len(r["source_texture_pathids"])==1 else
                            "ambiguous" if r["source_texture_pathids"] else "absent" for r in rows))
    return {"schema_version":1,"base":commit,"scope":"static_png_and_catalog_provenance_candidates",
            "index_sha256":sha256(idx_raw).hexdigest(),"spine_links_sha256":sha256(link_raw).hexdigest(),
            "counts":dict(count),"png_findings":bad,"mismatch_sha256":digest(mismatches),
            "families":families,"uncovered_pages":residual,"uncovered_source_candidates":cardinality(residual),
            "other_dimension_source_candidates":cardinality(other),
            "other_dimension_findings":other}, mismatches


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",type=Path,default=Path("."))
    p.add_argument("--ref",default="HEAD")
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--details",type=Path)
    p.add_argument("--check",action="store_true")
    a=p.parse_args(argv)
    try:
        report, details=build(a.repo,a.ref)
        outputs=[(a.output,report)]
        if a.details:
            if a.details.resolve()==a.output.resolve():
                raise ValueError("separate output paths required")
            outputs.append((a.details,details))
        for path,data in outputs:
            payload=json.dumps(data,indent=2,sort_keys=True,ensure_ascii=False)+"\n"
            if a.check:
                if path.read_text(encoding="utf-8")!=payload:
                    raise ValueError("stale report")
            else:
                path.write_text(payload,encoding="utf-8")
    except (ValueError,KeyError,TypeError,OSError,subprocess.CalledProcessError) as exc:
        print(f"T018: {exc}",file=sys.stderr);return 1
    return 0


if __name__=="__main__":
    sys.exit(main())
