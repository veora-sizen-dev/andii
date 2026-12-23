#!/usr/bin/env python3
"""Read-only ZIP inventory; never imports or executes archive contents."""
from __future__ import annotations
import argparse,hashlib,json,re,zipfile
from pathlib import Path
MANIFESTS={"manifest.json","package.json","SKILL.json","plugin.json","pyproject.toml","libs.versions.toml","build.gradle.kts","settings.gradle.kts"}
def inspect(path:Path)->dict:
 r={"archive":path.name,"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"bytes":path.stat().st_size}
 try:
  with zipfile.ZipFile(path) as z:
   bad=z.testzip(); infos=z.infolist(); names=[i.filename for i in infos if not i.is_dir()]
   r.update({"zip_test":"PASS" if bad is None else f"FAIL:{bad}","files":len(names),"uncompressed_bytes":sum(i.file_size for i in infos),"skills":sum(n.endswith("/SKILL.md") or n=="SKILL.md" for n in names),"manifests":sum(Path(n).name in MANIFESTS for n in names),"licenses":sum(bool(re.search(r"(^|/)(LICENSE|NOTICE|COPYING)(\.|$)",n,re.I)) for n in names),"top_level":sorted({n.split("/")[0] for n in names})[:20]})
 except (zipfile.BadZipFile,OSError) as e: r["zip_test"]=f"FAIL:{type(e).__name__}"
 return r
def main():
 p=argparse.ArgumentParser(); p.add_argument("workspace",type=Path); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
 records=[inspect(x) for x in sorted(a.workspace.iterdir()) if x.is_file()]
 summary={"archives":len(records),"zip_pass":sum(x.get("zip_test")=="PASS" for x in records),"zip_fail":sum(x.get("zip_test")!="PASS" for x in records),"files":sum(x.get("files",0) for x in records),"skills":sum(x.get("skills",0) for x in records),"manifests":sum(x.get("manifests",0) for x in records),"licenses":sum(x.get("licenses",0) for x in records)}
 a.output.mkdir(parents=True,exist_ok=True); (a.output/"workspace-inventory.json").write_text(json.dumps(records,indent=2)+"\n"); (a.output/"workspace-summary.json").write_text(json.dumps(summary,indent=2)+"\n"); print(json.dumps(summary,indent=2))
if __name__=="__main__": main()
