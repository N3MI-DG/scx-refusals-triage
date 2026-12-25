"""cross.py CLI OUT.json I/N FILE.sc...: SolidCraft's on-request check for faces that cross, on each saved design. Needs gov.py."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import gov, json, subprocess, time, hashlib, concurrent.futures as cf, threading
cli, out, (I, N), files = sys.argv[1], os.path.abspath(sys.argv[2]), map(int, sys.argv[3].split("/")), sys.argv[4:]
S = out + ".cmd.json"; json.dump({"commands": [{"command": "diagnostics.validation", "params": {"prove": True}}]}, open(S, "w")); memo = {}; lk = threading.Lock()
if os.path.exists(out): memo = json.load(open(out))
def one(f):
    n = os.path.basename(f)
    if n in memo and memo[n]["state"] not in ("timeout", "crash"): return
    t = out + hashlib.md5(n.encode()).hexdigest()[:8]; t0 = time.time()
    try:
        c = gov.run([cli, "run", S, "--in", f, "--results", "--quiet", "--allow-errors", "--json-out", t], capture_output=True, text=True, errors="replace", timeout=int(os.environ.get("CAP", 120)))
        R = json.load(open(t)) if os.path.exists(t) else None
        if R is None: q = dict(state="crash", note=c.stderr[-300:])
        elif isinstance(R, dict) and R.get("error"): e = R["error"]["error"]; q = dict(state="undecided" if "could not be decided" in e else "error", note=e[:300])
        else: r = (R if isinstance(R, list) else R["results"])[-1]; q = dict(state="crosses" if r["crossings"] else "clear", crossings=r["crossings"], proved=r["proved"])
    except subprocess.TimeoutExpired: q = dict(state="timeout")
    if os.path.exists(t): os.remove(t)
    q["seconds"] = round(time.time() - t0, 1)
    with lk: memo[n] = q; json.dump(memo, open(out, "w"), indent=1)
with cf.ThreadPoolExecutor(int(os.environ.get("JOBS", 2))) as ex: list(ex.map(one, files[I::N]))
import collections; print(len(memo), dict(collections.Counter(q["state"] for q in memo.values())))
