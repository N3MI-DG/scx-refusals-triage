"""variants.py OUT.json I/N : every refused file, its refused feature edited a little at a time."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import gov, json, glob, zipfile, subprocess, concurrent.futures as cf, threading, hashlib, time
L=os.path.expanduser("~/Documents/scx-refusals"); CLI=os.path.expanduser("~/git/solidcraft/target/release/solidcraft-cli")
out=os.path.abspath(sys.argv[1]); I,N=map(int,sys.argv[2].split("/"))
fs=[r["file"] for r in json.load(open(L+"/index.json"))]+["gaps/"+r["file"] for r in json.load(open(L+"/gaps/index.json"))]
fs=sorted(fs,key=lambda f:hashlib.md5(f.encode()).hexdigest())[I::N]
memo=json.load(open(out)) if os.path.exists(out) else {}; lk=threading.Lock(); W=out+".d"; os.makedirs(W,exist_ok=True)
SZ=("radius","distance","distance2","width","size","radius2","distance_b")
def feat(f):
    d=json.loads(zipfile.ZipFile(f"{L}/{f}").read("document.json")); return d["features"][-1]|{"_f":"/"+os.path.basename(f)}
def variants(q):
    v={}; s={k:q[k] for k in SZ if k in q and q[k] not in (None,"")}
    for e in (-1e-5,1e-5,-1e-3,1e-3): v[f"size*{1+e:.5f}"]={k:f"({x})*{1+e!r}" for k,x in s.items()}
    if q["type"]=="fillet": v["overflow=roll_past" if q.get("overflow")=="keep_edges" else "overflow=keep_edges"]={"overflow":"roll_past" if q.get("overflow")=="keep_edges" else "keep_edges"}
    tc=q.get("tangent_chain",True); v[f"tangent_chain={'off' if tc else 'on'}"]={"tangent_chain":not tc}
    n=len(q.get("edges") or [])
    if n>1:
        for i in range(min(n,4)):
            v[f"pick {i+1} of {n} alone"]={k:[q[k][i]] for k in ("edges","edge_names","edge_refs") if isinstance(q.get(k),list) and len(q[k])==n}
    if '/post-cross-cut-seam-seam' in q['_f']: v={k:x for k,x in v.items() if '1.00001' in k or '0.99999' in k}   # the same solid builds at other seams: that settles these
    return v
def one(j):
    f,name,q,st=j; key=f+"|"+name
    if key in memo and memo[key]["ok"] is not None: return
    h=W+"/"+hashlib.md5(key.encode()).hexdigest()[:12]; t0=time.time()
    json.dump({"commands":[{"command":"timeline.edit","params":{"feature":q["id"],"set":st}},{"command":"inspect.measure","params":{}}]},open(h+".json","w"))
    try:
        c=gov.run([CLI,"run",h+".json","--in",f"{L}/{f}","--allow-errors","--results","--quiet","--json-out",h+".r"],capture_output=True,text=True,errors="replace",timeout=60)
        R=json.load(open(h+".r")) if os.path.exists(h+".r") else None
        if R is None: r=dict(ok=None,error="crash "+c.stderr[-200:])
        elif isinstance(R,dict) and R.get("error"): r=dict(ok=False,error=R["error"]["error"],step=R["error"]["step"])
        else:
            R=R if isinstance(R,list) else R["results"]; b=R[-1]["bodies"]
            r=dict(ok=bool(b) and all(x.get("closed") for x in b),volume=sum(x.get("volume_mm3") or 0 for x in b),faces=[x.get("faces") for x in b])
    except subprocess.TimeoutExpired: r=dict(ok=None,error="timeout")
    for x in (".json",".r"):
        if os.path.exists(h+x): os.remove(h+x)
    r["s"]=round(time.time()-t0,1)
    with lk: memo[key]=r
J=[(f,n,q,s) for f in fs for q in [feat(f)] for n,s in variants(q).items()]
with cf.ThreadPoolExecutor(int(os.environ.get("JOBS",2))) as ex:
    for k,_ in enumerate(ex.map(one,J)):
        if k%40==0:
            with lk: json.dump(memo,open(out,"w"))
json.dump(memo,open(out,"w")); print(len(J),"variants",sum(1 for r in memo.values() if r["ok"]),"build",sum(1 for r in memo.values() if r["ok"] is None),"unanswered")
