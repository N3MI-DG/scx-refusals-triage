"""rsweep.py OUT.json HARVEST_WORK [--part I/N] [--only TEXT] [--rounds K] [--budget S]: every fillet and chamfer of SolidCraft's own recipes and
saved designs over 0.1 to 3 times its size, in one process per batch of sizes; steps where the outcome changes are halved. Prints the gaps."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True; import gov
import sys, os, re, json, glob, time, zipfile, itertools, subprocess, collections, hashlib; sys.dont_write_bytecode = True
CLI = os.path.expanduser("~/git/solidcraft/target/release/solidcraft-cli")
arg = lambda n, d: type(d)(sys.argv[sys.argv.index(n) + 1]) if n in sys.argv else d
W = f"/tmp/claude-1000/s/713523965336/scratchpad/gaps/rs/w{os.getpid()}"
def doc_of(p):
    with zipfile.ZipFile(p) as z: return json.loads(z.read("document.json"))
def cut(src, dst, keep):   # the design up to that feature, with no saved model, so everything is computed
    with zipfile.ZipFile(src) as z, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as o:
        for n in z.namelist():
            if n.startswith("cache/"): continue
            b = z.read(n)
            if n == "document.json": d = json.loads(b); d["features"] = d["features"][:keep]; b = json.dumps(d).encode()
            o.writestr(n, b)
def call(src, cmds, cap):
    json.dump({"commands": cmds}, open(W + "/c.json", "w")); res = W + "/c.res.json"
    if os.path.exists(res): os.remove(res)
    try: r = gov.run([CLI, "run", W + "/c.json", "--in", src, "--allow-errors", "--results", "--quiet", "--json-out", res], capture_output=True, text=True, errors="replace", timeout=cap, cwd=W)
    except subprocess.TimeoutExpired: return "timeout", None
    if not os.path.exists(res): return "crash " + r.stderr[-200:], None
    R = json.load(open(res)); return (None, R) if isinstance(R, list) else (R["error"]["error"], R["results"])
CAP = arg("--cap", 45)
def sizes(src, fid, key, xs, t_end, cap=CAP):
    """{size: outcome}; the size is made a parameter and swept in a copy; a batch that runs out of time is split until the slow size stands alone"""
    if not xs: return {}
    left = t_end - time.time()
    if left < 3: return {x: dict(ok=None, kind="budget", error=None) for x in xs}
    c = [{"command": "parameters.add", "params": {"name": "gap_size", "expression": f"{VAL!r} mm", "unit": "mm"}}, {"command": "timeline.edit", "params": {"feature": fid, "set": {key: "gap_size"}}},
         {"command": "inspect.parameter_sweep", "params": {"parameter": "gap_size", "values": [f"{x!r} mm" for x in xs]}}]
    bad, R = call(src, c, min(cap, left))
    if not bad:
        v = R[2].get("values") or R[2].get("results") or R[2].get("rows") or sys.exit(json.dumps(R[2])[:600]); assert len(v) == len(xs), (len(v), len(xs)); out = {}
        for x, q in zip(xs, v):
            mine = [f["error"] for f in q.get("failed", []) if f["feature"] == fid]; other = [f["error"] for f in q.get("failed", []) if f["feature"] != fid]
            out[x] = dict(ok=True, kind=None, error=None) if q["ok"] else dict(ok=False, kind="refused", error=mine[0]) if mine else dict(ok=None, kind="other", error=(other or [q.get("error")])[0])
        return out
    if bad != "timeout" or len(xs) == 1: return {x: dict(ok=None, kind=bad.split()[0], error=bad) for x in xs}
    h = len(xs) // 2; return sizes(src, fid, key, xs[:h], t_end, cap) | sizes(src, fid, key, xs[h:], t_end, cap)
def why(r): return "ok" if r["ok"] else r["kind"] + ":" + ((re.findall(r"\(([a-z]+_[a-z_]+)\)", r["error"] or "") or [(r["error"] or "")[:34]])[0])
def nice(x): return float(f"{x:.3g}")
def gaps(res):
    xs = [x for x in sorted(res) if res[x]["ok"] is not None]
    for ok, g in itertools.groupby(xs, key=lambda x: res[x]["ok"]):
        g = list(g); i, j = xs.index(g[0]), xs.index(g[-1])
        if not ok and i and j < len(xs) - 1: yield xs[i - 1], g, xs[j + 1]
def main():
    global VAL
    os.makedirs(W, exist_ok=True); work = sys.argv[2]; I, N = map(int, arg("--part", "0/1").split("/")); only, rounds, budget = arg("--only", ""), arg("--rounds", 5), arg("--budget", 120)
    again = {(r["case"], r["feature"]) for f in arg("--again", "").split(",") if f for r in json.load(open(f)) if any(p["kind"] in ("budget", "timeout") for _, p in r["points"])}; print(len(again), "blends to do again") if again else None
    files = sorted(glob.glob(work + "/recipes/*/full.sc") + glob.glob(work + "/fixtures/*/all.sc")); files = [f for f in files if only in f][I::N]; out, n = [], collections.Counter(); T = time.time()
    for f in files:
        d = doc_of(f); base = W + "/base.sc"
        for i, ft in enumerate(d["features"]):
            if ft["type"] not in ("fillet", "chamfer") or ft.get("suppressed") or again and (os.path.basename(os.path.dirname(f)), ft["id"]) not in again: continue
            key = "radius" if ft["type"] == "fillet" else "distance"; t0 = time.time(); n["blends"] += 1; cut(f, base, i + 1)
            bad, R = call(base, [{"command": "timeline.inspect", "params": {"feature": ft["id"]}}, {"command": "parameters.list", "params": {}}], 60)
            row = dict(file=f, case=os.path.basename(os.path.dirname(f)), feature=ft["id"], index=i, name=ft["name"], kind=ft["type"], key=key, points=[]); out.append(row)
            if bad: row["note"] = bad[:200]; n["not opened"] += 1; continue
            ex = str(ft.get(key)); m = re.fullmatch(r"\s*([0-9.]+(?:e-?\d+)?)\s*(mm)?\s*", ex); v = float(m[1]) if m else None
            if v is None:   # an expression: its value is the feature's own input parameter's
                ps = R[1] if isinstance(R[1], list) else R[1].get("parameters", []); inp = [q["param"] for q in R[0].get("inputs", []) if q["expression"] == ex]
                v = next((q.get("value_mm") or q.get("value") for q in ps if q.get("name") in inp), None)
            if not isinstance(v, (int, float)) or v <= 0: row["note"] = f"size not read: {ex}"; n["size not read"] += 1; continue
            VAL = v; row["value"] = v; end = t0 + budget
            for k in (1, .5, 2, .1, 1.1, .02):   # the size the sweep starts from has to build
                VAL = nice(v * k); bad, _ = call(base, [{"command": "parameters.add", "params": {"name": "gap_size", "expression": f"{VAL!r} mm", "unit": "mm"}}, {"command": "timeline.edit", "params": {"feature": ft["id"], "set": {key: "gap_size"}}}], 60)
                if not bad: break
            else: row["note"] = "no size to start from: " + bad[:160]; n["no size to start from"] += 1; continue
            row["start"] = VAL; res = sizes(base, ft["id"], key, sorted({nice(v * k / 10) for k in range(1, 31)}), end)
            for _ in range(rounds):
                xs = [x for x in sorted(res) if res[x]["ok"] is not None]
                mid = [round((a + b) / 2, 7) for a, b in itertools.pairwise(xs) if why(res[a]) != why(res[b]) and b - a > 2e-3 * v]
                if not (mid := [x for x in mid if x not in res]): break
                res |= sizes(base, ft["id"], key, mid, end)
            row["points"] = [[x, res[x]] for x in sorted(res)]; row["seconds"] = round(time.time() - t0, 1); n["points"] += len(res)
            for r in res.values(): n["ok" if r["ok"] else "unknown " + str(r["kind"]) if r["ok"] is None else "refused"] += 1
            for lo, g, hi in gaps(res): n["gaps"] += 1; print("GAP", row["case"], ft["name"], key, f"(drawn {v:g})", f"{lo} | {g[0]}..{g[-1]} | {hi}", dict(collections.Counter(why(res[x]) for x in g)), flush=True)
        json.dump(out, open(sys.argv[1], "w"))
    print(f"{len(files)} designs, {time.time() - T:.0f} s", dict(n)); import shutil; shutil.rmtree(W)
    print("slowest", sorted(((r.get("seconds", 0), r["case"], r["name"]) for r in out), reverse=True)[:4]); print("notes", [(r["case"], r["name"], r["note"]) for r in out if r.get("note")][:12])
if __name__ == "__main__": main()
