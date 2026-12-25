import json,glob,os,re,collections,math
import warnings; warnings.filterwarnings("ignore")
L=os.path.expanduser("~/Documents/scx-refusals"); G=json.load(open(L+"/gaps/index.json")); S="../gaps/"
lines=collections.defaultdict(dict)
for f in glob.glob(S+"f-*.json")+glob.glob(S+"d-*.json"):
    for l in json.load(open(f)):
        for x,r in l["points"]:
            if r["ok"] is None: continue
            lines[(l["case"],l["size"],json.dumps(l["fixed"],sort_keys=True))][x]=dict(ok=r["ok"],v=r.get("volume"),n=r.get("faces"),e=r.get("error"))
def fit(X,Y,deg,x0,h):   # least squares, no numpy
    A=[[((x-x0)/h)**k for k in range(deg+1)] for x in X]; n=deg+1
    M=[[sum(a[i]*a[j] for a in A) for j in range(n)]+[sum(a[i]*y for a,y in zip(A,Y))] for i in range(n)]
    for i in range(n):
        p=max(range(i,n),key=lambda r:abs(M[r][i])); M[i],M[p]=M[p],M[i]
        for r in range(n):
            if r!=i and M[i][i]: c=M[r][i]/M[i][i]; M[r]=[u-c*w for u,w in zip(M[r],M[i])]
    c=[M[i][n]/M[i][i] for i in range(n)]; return lambda x: sum(ck*((x-x0)/h)**k for k,ck in enumerate(c))
out={}
for g in G:
    k=(g["case"],g["swept"],json.dumps(g["fixed"],sort_keys=True)); P=lines.get(k); d=dict(line=bool(P))
    if P:
        lo,hi,x0=g["works_below"],g["works_above"],g["refused_at"]
        A=sorted(x for x in P if P[x]["ok"] and x<=lo)[-4:]; B=sorted(x for x in P if P[x]["ok"] and x>=hi)[:4]
        d.update(n_below=len(A),n_above=len(B),v_below=P[lo]["v"] if lo in P else None,v_above=P[hi]["v"] if hi in P else None,f_below=P[lo]["n"] if lo in P else None,f_above=P[hi]["n"] if hi in P else None,refused_points=sum(1 for x in P if lo<x<hi and not P[x]["ok"]),other_gaps=0)
        if len(A)>=2 and len(B)>=2 and None not in [P[x]["v"] for x in A+B]:
            X=A+B; Y=[P[x]["v"] for x in X]; h=max(X)-min(X); deg=min(3,len(X)-2); q=fit(X,Y,deg,x0,h); res=max(abs(q(x)-y) for x,y in zip(X,Y)); sp=max(Y)-min(Y)
            d.update(v_predicted=q(x0),residual=res,span=sp,rel=res/sp if sp>1e-9 else 0.0, constant=sp<1e-4)
    out[g["file"]]=d
json.dump(out,open("facts.json","w"),indent=1)
print(sum(d["line"] for d in out.values()),"of",len(out),"with sweep line")
c=collections.Counter()
for g in G:
    d=out[g["file"]]; same=d.get("f_below")==d.get("f_above"); r=d.get("rel"); c[(g["case"] if d["line"] else "SC",g["swept"], "const" if d.get("constant") else "none" if r is None else "<.1%" if r<1e-3 else "<1%" if r<1e-2 else ">1%", "same faces" if same else "faces change")]+=1
for k,v in sorted(c.items()): print(v,k)
