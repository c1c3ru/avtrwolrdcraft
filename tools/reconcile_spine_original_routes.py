#!/usr/bin/env python3
"""Join T018 mismatches to historical serialized skeleton/atlas/material/Texture2D routes."""
import argparse
from collections import Counter, defaultdict
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

from reconcile_client_media import RESOURCES, SPINE, git
from reconcile_spine_png_bindings import LINKS


def safe(name):
    return re.sub(r"[^\w.\-]+", "_", name)


def skeleton_names(skeletons, instances):
    # Reproduce exact documented exporter order, not a new name heuristic.
    use=Counter(row["skeletonDataAsset"]["m_PathID"] for row in instances)
    groups=defaultdict(list)
    for row in skeletons:
        groups[re.sub(r"_SkeletonData$", "", row["m_Name"])].append(row)
    names={}
    for name,rows in groups.items():
        rows.sort(key=lambda r:(-use[r["_path_id"]],r["_file"],r["_path_id"]))
        for i,row in enumerate(rows):
            full=name if i==0 else f"{name}__{safe(row['_file'])}_{row['_path_id']}"
            folder=safe(full)
            if folder in names:
                raise ValueError(f"exporter folder collision: {folder}")
            names[folder]=(row,use[row["_path_id"]])
    return names


def target_file(file, ref, info):
    index=ref["m_FileID"]
    if index==0:
        return file
    externals=info.get(f"{file}|externals|0",[])
    if type(index) is not int or not (0<index<=len(externals)):
        raise ValueError("unresolved external pointer")
    return externals[index-1]


def page_routes(skeleton, page, atlases, info):
    results=[]; unknown=[]
    source=skeleton["_file"]
    for ref in skeleton["atlasAssets"]:
        try:
            file=target_file(source,ref,info)
            atlas=atlases[(file,ref["m_PathID"])]
        except (KeyError,ValueError) as exc:
            unknown.append(str(exc));continue
        for mat in atlas["materials"]:
            try:
                mf=target_file(file,mat,info)
                data=info[f"{mf}|mat|{mat['m_PathID']}"]["mainTex"]
                if not isinstance(data,dict):
                    raise ValueError("missing mainTex")
                if data["name"]!=page:
                    continue
                tf=target_file(mf,{"m_FileID":data["fileID"]},info)
                results.append({"atlas_file":file,"atlas_pathid":ref["m_PathID"],
                                "material_file":mf,"material_pathid":mat["m_PathID"],
                                "texture_file":tf,"texture_pathid":data["pathID"]})
            except (KeyError,ValueError,TypeError) as exc:
                unknown.append(str(exc))
    unique={(r["texture_file"],r["texture_pathid"]) for r in results}
    # Any unresolved pointer means the route is incomplete, even if one known
    # material matched. Keep observed candidates separate from certification.
    status=("incomplete" if unknown else "unique" if len(unique)==1 else
            "ambiguous" if unique else "missing")
    return status,results,unknown


def audit(report,index,skeletons,atlases,instances,info):
    names=skeleton_names(skeletons,instances)
    atlas_map={(r["_file"],r["_path_id"]):r for r in atlases}
    by_folder={r["folder"]:r for r in index}
    groups={"other_dimension":report["other_dimension_findings"],
            "transparent_without_catalog_candidate":report["uncovered_pages"]}
    result={}
    for group,rows in groups.items():
        statuses=Counter(); findings=[]
        for src in rows:
            folder,page=src["folder"],src["page"]
            record=by_folder[folder]
            pair=names.get(folder)
            if pair is None or pair[0]["_file"]!=record["sourceFile"] or pair[1]!=record["sceneInstances"]:
                status, routes, unknown="incomplete",[],["exporter identity or instance count mismatch"]
                skel_id=None
            else:
                skel=pair[0];skel_id=skel["_path_id"]
                status,routes,unknown=page_routes(skel,page,atlas_map,info)
            statuses[status]+=1
            findings.append({"folder":folder,"page":page,"skeleton_file":record["sourceFile"],
                             "skeleton_pathid":skel_id,"status":status,"routes":routes,"unknown":unknown})
        result[group]={"rows":len(rows),"status_counts":dict(statuses),"findings":findings}
    return result


def build(repo,ref,previous_path):
    commit=git(repo,"rev-parse","--verify",ref+"^{commit}").decode().strip()
    previous=previous_path.read_bytes(); report=json.loads(previous)
    if report["base"]!=commit:
        raise ValueError("PNG bindings report base differs")
    def read(p):return git(repo,"show",f"{commit}:{p}")
    file_hashes={}
    def load(name):
        raw=read(name);file_hashes[name]=sha256(raw).hexdigest();return raw
    def rows(name):
        return [json.loads(line) for line in gzip.decompress(load("out/mb/Spine.Unity."+name+".jsonl.gz")).splitlines()]
    index=json.loads(load(RESOURCES+SPINE))["skeletons"]
    info=json.loads(load(LINKS))["info"]
    result=audit(report,index,rows("SkeletonDataAsset"),rows("SpineAtlasAsset"),
                 rows("SkeletonAnimation")+rows("SkeletonGraphic"),info)
    return {"schema_version":1,"base":commit,"scope":"historical_serialized_route_join_only",
            "previous_report_sha256":sha256(previous).hexdigest(),"input_sha256":file_hashes,"groups":result}


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",type=Path,default=Path("."))
    p.add_argument("--ref",default="HEAD")
    p.add_argument("--previous",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--check",action="store_true")
    a=p.parse_args(argv)
    try:
        data=json.dumps(build(a.repo,a.ref,a.previous),indent=2,sort_keys=True,ensure_ascii=False)+"\n"
        if a.check:
            if a.output.read_text(encoding="utf-8")!=data:raise ValueError("stale report")
        else:a.output.write_text(data,encoding="utf-8")
    except (KeyError,TypeError,ValueError,OSError,subprocess.CalledProcessError) as exc:
        print(f"T018 original routes: {exc}",file=sys.stderr);return 1
    return 0


if __name__=="__main__":sys.exit(main())
