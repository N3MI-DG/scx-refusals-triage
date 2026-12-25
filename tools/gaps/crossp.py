"""crossp.py CLI LIBRARY OUT.json I/N: the crossing-face check at every working size of gaps/ that has no file in works/: the refused file opened with its size changed. A feature that fails, fails the run."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import gov, json, subprocess, time, threading, collections, concurrent.futures as cf
cli, lib, out, (I, N) = sys.argv[1], sys.argv[2], os.path.abspath(sys.argv[3]), map(int, sys.argv[4].split("/"))
S = out + ".cmd.json"; json.dump({"commands": [{"command": "diagnostics.validation", "params": {"prove": True}}]}, open(S, "w")); T = {}
for r in json.load(open(lib + "/gaps/index.json")):
    for side in ("below", "above"):
        if side in r["neighbours"]: continue
        x = r["works_" + side]; T.setdefault(json.dumps([r["case"], r["fixed"], r["swept"], x], sort_keys=True), (r["file"], "gap_size" if "design" in r["fixed"] else r["swept"], x, side))   # files that differ only in the reason share their working sizes
if os.environ.get("ONLY"): T = {k: v for k, v in [json.loads(os.environ["ONLY"])]}
if N == 0: print(len(T), "sizes in", len({v[0] for v in T.values()}), "files"); sys.exit()
memo = json.load(open(out)) if os.path.exists(out) else {}; lk = threading.Lock()
def one(t):
    k, (f, name, x, side) = t
    if k in memo and memo[k]["state"] not in ("timeout", "crash"): return
    tmp = f"{out}.{threading.get_ident()}"; t0 = time.time()
    try:
        c = gov.run([cli, "run", S, "--in", f"{lib}/gaps/{f}", "--param", f"{name}={x!r} mm", "--results", "--quiet", "--json-out", tmp], capture_output=True, text=True, errors="replace", timeout=int(os.environ.get("CAP", 150)))
        R = json.load(open(tmp)) if os.path.exists(tmp) else None; e = R["error"]["error"] if isinstance(R, dict) and R.get("error") else ""
        if e: q = dict(state="undecided" if "could not be decided" in e else "error", note=e[:300])
        elif c.returncode or R is None: q = dict(state="crash" if "memory" in c.stderr else "did not build", note=c.stderr[-300:])
        else: r = (R if isinstance(R, list) else R["results"])[-1]; q = dict(state="crosses" if r["crossings"] else "clear", crossings=r["crossings"], bodies=r["proved"]["bodies"])
    except subprocess.TimeoutExpired: q = dict(state="timeout")
    if os.path.exists(tmp): os.remove(tmp)
    q |= dict(file=f, parameter=name, size=x, side=side, seconds=round(time.time() - t0, 1))
    with lk: memo[k] = q; json.dump(memo, open(out, "w"), indent=1)
with cf.ThreadPoolExecutor(int(os.environ.get("JOBS", 2))) as ex: list(ex.map(one, list(T.items())[I::N]))
print(len(memo), dict(collections.Counter(q["state"] for q in memo.values())))
