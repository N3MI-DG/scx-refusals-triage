#!/usr/bin/env python3
"""Sweep each lab case's blend sizes over their range and find failing values between working ones.
usage: sweep.py LAB_BINARY CASES_DIR CACHE.json [--n 17] [--jobs 12] [--deadline S] [--cap S] [--only CASE,..] [--refine ROUNDS]
Points already in CACHE are not run again."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True; import gov
import argparse, concurrent.futures as cf, glob, json, os, subprocess, threading, time
SIZE = {"box_sphere_cap": ["s"], "concave_square_loft": ["side", "top", "bot"], "crossed_bores": ["r"], "cylinder_out_of_nowhere": ["fillet1_r", "fillet2_r"],
 "disc_rim_overflow": ["r"], "groove_tip_in_sphere": ["s"], "hole_tangent_wall": ["s"], "post_cross_cut_seam": ["r"], "six_edge_vertex": ["r"], "slit_in_block": ["s"],
 "sphere_box": ["fillet"], "spikes": ["size"], "tapered_stadium": ["size"], "torus_box_corner": ["r"], "two_cylinders": ["size"], "two_rotated_boxes": ["s"], "wedge_dimple_notch": ["r"],
 "boss_over_edge": ["r"], "cone_flat_rim": ["s"], "flat_disc_corner": ["r", "s"], "ramp_pinched_round": ["r"], "slanted_cut": ["r"], "spindles": ["r"], "step_edge_pocket": ["r"],
 "three_cylinders": ["r_pole", "r_corner"], "twisted_star_sweeps": ["r"], "variable_fillets": ["r0", "r_mid", "r1"]}
KIND = ["blend", "second"]           # the parameter that picks a round or a chamfer
ap = argparse.ArgumentParser()
for a in ("lab", "cases", "cache"): ap.add_argument(a)
ap.add_argument("--n", type=int, default=17); ap.add_argument("--jobs", type=int, default=12); ap.add_argument("--deadline", type=float, default=1e9)
ap.add_argument("--cap", type=float, default=15); ap.add_argument("--only", default=""); ap.add_argument("--refine", type=int, default=0)
A = ap.parse_args(); T0 = time.time(); lock = threading.Lock(); SAVED = time.time()
cache = json.load(open(A.cache)) if os.path.exists(A.cache) else {}
for v in cache.values():   # built and closed: "differs" is only a count the script did not expect
    if v["kind"] == "bad body" and v["name"] in ("clean", "differs"): v.update(ok=True, kind=None)
def params(c): return json.loads(gov.run([A.lab, "params", f"{A.cases}/{c}.rhai"], capture_output=True, text=True).stdout)
def key(c, p): return c + "|" + ",".join(f"{k}={p[k]}" for k in sorted(p))
def run(c, p):
    k = key(c, p)
    if k in cache or time.time() - T0 > A.deadline: return
    try:
        r = gov.run([A.lab, "run", f"{A.cases}/{c}.rhai", *[f"{a}={b}" for a, b in p.items()], "--mode", "sample"], capture_output=True, text=True, timeout=A.cap)
        try:
            m = json.loads(r.stdout)["modes"][0]; nm = m.get("not_made")
            bad = nm is None and m["outcome"] not in ("clean", "warned", "differs"); v = dict(ok=None if bad or (nm or {}).get("name") == "lab_no_edges" else nm is None, kind="bad body" if bad else (nm or {}).get("kind"), name=(nm or {}).get("name") or m["outcome"], node=(nm or {}).get("node"),
                     volume=m.get("volume"), faces=m.get("faces"), findings=m["findings"][:2])
        except Exception: v = dict(ok=None, kind="error", name=(r.stderr or r.stdout).strip()[-200:])
    except subprocess.TimeoutExpired: v = dict(ok=None, kind="timeout", name="timeout")
    global SAVED
    with lock:
        cache[k] = v
        if time.time() - SAVED > 30: SAVED = time.time(); json.dump(cache, open(A.cache + ".tmp", "w")); os.replace(A.cache + ".tmp", A.cache)
def lines():
    """(case, fixed values, swept parameter, lo, hi)"""
    out = {}
    for c, sizes in SIZE.items():
        if A.only and c not in A.only.split(","): continue
        if not os.path.exists(f"{A.cases}/{c}.rhai"): continue
        d = params(c); P = {p["name"]: p for p in d["params"]}
        for g in d["gates"]:
            g = dict(x.split("=") for x in g.split(",") if x)
            opts = [{}]
            for k in KIND:
                if k in P: opts = [{k: o} for o in P[k]["options"] if o != "none"]
            if c == "angled_corner_block": opts = [{}, {"corner": "chamfer"}, {"cut": "chamfer"}]
            for o in opts:
                for s in sizes:
                    f = {**g, **o}; f.pop(s, None); f.pop("nurbs", None)
                    out[key(c, f) + "|" + s] = (c, f, s, float(P[s]["min"]), float(P[s]["max"]))
    return list(out.values())
def fmt(x): return repr(round(x, 6))
def pts(l): 
    c, f, s, lo, hi = l; pre = {k: v for k, v in f.items()}; r = []
    for k, v in cache.items():
        cc, ps = k.split("|"); q = dict(x.split("=") for x in ps.split(",") if x)
        if cc == c and s in q and {a: b for a, b in q.items() if a != s} == pre: r.append((float(q[s]), v))
    return sorted(r, key=lambda t: t[0])
def gaps(r):
    """runs of failing values with a working value on both sides"""
    out, i = [], 0; r = [t for t in r if t[1]["ok"] is not None]
    while i < len(r):
        if r[i][1]["ok"]: i += 1; continue
        j = i
        while j < len(r) and not r[j][1]["ok"]: j += 1
        if i > 0 and j < len(r): out.append((r[i - 1][0], [t for t in r[i:j]], r[j][0]))
        i = j
    return out
if __name__ == "__main__":
    L = lines(); grid = lambda lo, hi: [x for st in [min((q for q in (.01, .02, .025, .05, .1, .2, .25, .5, 1., 2., 5.) if (hi - lo) / q <= A.n), default=(hi - lo) / A.n)] for x in [lo] + [round(k * st, 6) for k in range(int(lo / st) + 1, int(hi / st + 1e-9) + 1)] if lo <= x <= hi]
    todo = [(c, {**f, s: fmt(x)}) for c, f, s, lo, hi in L for x in grid(lo, hi)]
    if "--count" in os.environ.get("SWEEP", ""): print(len(L), "lines", len(todo), "points"); raise SystemExit
    with cf.ThreadPoolExecutor(A.jobs) as ex: list(ex.map(lambda t: run(*t), todo))
    for _ in range(A.refine):   # halve every step where the outcome changes
        more = []
        for l in L:
            r = pts(l)
            for a, b in zip(r, r[1:]):
                if (a[1]["ok"], a[1]["name"] if not a[1]["ok"] else "") != (b[1]["ok"], b[1]["name"] if not b[1]["ok"] else "") and None not in (a[1]["ok"], b[1]["ok"]) and b[0] - a[0] > 1e-4: more.append((l[0], {**l[1], l[2]: fmt((a[0] + b[0]) / 2)}))
        with cf.ThreadPoolExecutor(A.jobs) as ex: list(ex.map(lambda t: run(*t), more))
    json.dump(cache, open(A.cache, "w"))
    left = sum(key(c, p) not in cache for c, p in todo); print(f"{len(L)} lines, {len(cache)} points kept, {left} not reached, {time.time() - T0:.0f} s")
    n = 0
    for l in L:
        for lo, bad, hi in gaps(pts(l)):
            n += 1; print(f"GAP {l[0]} {l[2]}: works {lo}, fails {bad[0][0]}..{bad[-1][0]} ({', '.join(sorted({str(b[1]['kind']) + ':' + b[1]['name'][:60] for b in bad}))}), works {hi} | {','.join(f'{a}={b}' for a, b in l[1].items())}")
    print(n, "gaps;", sum(v["kind"] == "timeout" for v in cache.values()), "timeouts;", sum(v["kind"] == "error" for v in cache.values()), "errors")
