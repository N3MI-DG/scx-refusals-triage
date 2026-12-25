"""solo.py OUT.json SWEEP.json...: the blends of a recipe sweep that still have open sizes, one process a size, then the steps halved where the outcome changes."""
import sys, os, json, itertools, threading, concurrent.futures as cf; sys.dont_write_bytecode = True
av = sys.argv[1:]; sys.argv = ["x", "none", "none"]
import gov, subprocess
src = open("rsweep.py").read(); ns = {}
from rsweep import why, gaps, cut, CLI
out, files = av[0], av[1:]; W = os.path.abspath("one"); lk = threading.Lock(); memo = {}
if os.path.exists(out + ".part"):
    for l in open(out + ".part"): k, r = json.loads(l); memo[k] = r
def ask(r, x):
    k = f"{r['case']}|{r['feature']}|{x!r}"
    if k in memo: return memo[k]
    t = f"{W}/{abs(hash(k))}-{os.getpid()}"; json.dump({"commands": [{"command": "timeline.edit", "params": {"feature": r["feature"], "set": {r["key"]: x}}}]}, open(t + ".json", "w"))
    try:
        c = gov.run([CLI, "run", t + ".json", "--in", r["cut"], "--results", "--quiet", "--allow-errors", "--json-out", t + ".res"], capture_output=True, text=True, errors="replace", timeout=900)
        R = json.load(open(t + ".res")) if os.path.exists(t + ".res") else None
        if R is None: q = dict(ok=None, kind="crash", error=c.stderr[-300:])
        elif isinstance(R, dict) and R.get("error"): q = dict(ok=False, kind="refused", error=R["error"]["error"])
        else: q = dict(ok=True, kind="ok", error=None) if c.returncode == 0 else dict(ok=None, kind="crash", error=c.stderr[-300:])
    except subprocess.TimeoutExpired: q = dict(ok=None, kind="timeout", error="timeout")
    for e in (".json", ".res"):
        if os.path.exists(t + e): os.remove(t + e)
    with lk: memo[k] = q; open(out + ".part", "a").write(json.dumps([k, q]) + "\n")
    return q
L = [r for f in files for r in json.load(open(f)) if any(q["ok"] is None for _, q in r["points"])]
for i, r in enumerate(L): r["cut"] = f"{W}/cut{i}-{os.getpid()}.sc"; cut(r["file"], r["cut"], r["index"] + 1)
tag = lambda q: "ok" if q["ok"] else "?" if q["ok"] is None else why(q)
if os.environ.get("TEST"):
    for r in L:
        if not r["case"].startswith(("ski", "ladder__07-fillets__012")): continue
        for want in (True, False):
            for x, q in [p for p in r["points"] if p[1]["ok"] is want][:4]:
                a = ask(r, x); print(r["case"][:24], x, "sweep", want, "alone", a["ok"], "same text", a["error"] == q["error"], (a["error"] or "")[:90])
    sys.exit()
P = [{x: q for x, q in r["points"] if q["ok"] is not None} for r in L]
with cf.ThreadPoolExecutor(4) as ex:
    def go(todo):
        for (i, x), q in zip(todo, ex.map(lambda t: ask(L[t[0]], t[1]), todo)): P[i][x] = q
    go([(i, x) for i, r in enumerate(L) for x, q in r["points"] if q["ok"] is None])
    for _ in range(4):
        go([(i, round((a + b) / 2, 6)) for i in range(len(L)) for a, b in itertools.pairwise(sorted(P[i])) if tag(P[i][a]) != tag(P[i][b]) and b - a > max(2e-3, 1e-3 * b)])
json.dump([dict(r, points=[[x, p[x]] for x in sorted(p)]) for r, p in zip(L, P)], open(out, "w"))
for r, p in zip(L, P):
    print(r["case"], r["name"], "".join({True: ".", False: "x", None: "?"}[p[x]["ok"]] for x in sorted(p)))
    for lo, g, hi in gaps(p): print("  GAP", lo, "|", f"{g[0]}..{g[-1]}", "|", hi, {why(p[x]) for x in g})
