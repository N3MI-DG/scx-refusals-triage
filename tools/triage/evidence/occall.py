"""occall.py OUT I/N: STEP of the body before each refused feature, then the same blend in OpenCascade."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import gov, json, zipfile, subprocess, hashlib, re
L=os.path.expanduser("~/Documents/scx-refusals"); CLI=os.path.expanduser("~/git/solidcraft/target/release/solidcraft-cli"); PY=os.path.expanduser("~/.cache/refusal-triage/venv/bin/python")
out=os.path.abspath(sys.argv[1]); I,N=map(int,sys.argv[2].split("/")); G=json.load(open(L+"/gaps/index.json")); X=json.load(open(L+"/index.json"))
J=[("gaps/"+g["file"],g) for g in G if g["swept"]!="seam"]+[(x["file"],None) for x in X]; J=sorted(J,key=lambda j:hashlib.md5(j[0].encode()).hexdigest())[I::N]
memo=json.load(open(out)) if os.path.exists(out) else {}
def num(q,P):
    e=str(q.get("radius") or q.get("distance") or q.get("width") or ""); e=e.replace("mm","").strip()
    for _ in range(4):
        if e in P: e=P[e].replace("mm","").strip()
    try: return float(e)
    except ValueError: return None
for f,g in J:
    if f in memo: continue
    d=json.loads(zipfile.ZipFile(f"{L}/{f}").read("document.json")); q=d["features"][-1]; P={p["name"]:p["expr"] for p in d["params"]}
    z=num(q,P); h="step/"+hashlib.md5(f.encode()).hexdigest()[:12]; r=dict(size=z,plain=q["type"] in("fillet","chamfer") and not any(q.get(k) for k in("distance2","angle","variable","continuity","setback","corners","width")),keys=[k for k in q if k not in("edge_names","edge_refs","edges","id","name")]); memo[f]=r
    try:
        c=gov.run([CLI,"run","--in",f"{L}/{f}","--allow-errors","--quiet","--out",h+".step"],capture_output=True,text=True,errors="replace",timeout=60)
        if not os.path.exists(h+".step") or z is None: r["note"]="no step: "+c.stderr[-150:]; continue
        json.dump(dict(step=h+".step",edges=q["edges"],kind=q["type"],sizes=[z,z*.5,z*.1]),open(h+".json","w"))
        try: t=gov.run([PY,"occ.py",h+".json"],capture_output=True,text=True,errors="replace",timeout=60).stdout
        except subprocess.TimeoutExpired as e: t=(e.stdout or b"").decode() if isinstance(e.stdout,bytes) else (e.stdout or ""); r["note"]="occ timeout"
        ls=[]
        for x in t.splitlines():
            try: ls.append(json.loads(x))
            except ValueError: pass
        r["base"]=ls[0] if ls else None; r["runs"]=ls[1:]
    except subprocess.TimeoutExpired: r["note"]="export timeout"
    json.dump(memo,open(out,"w"))
json.dump(memo,open(out,"w")); print(len(memo),"done")
