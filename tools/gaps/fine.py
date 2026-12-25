"""fine.py OUT.json CASE[,CASE] [--jobs N] [--rounds K]: sweep each line over round sizes, halve the steps where the outcome changes, print the gaps."""
import sys, json, itertools, re, time, collections, concurrent.futures as cf; sys.dont_write_bytecode = True
from rebuild import run, CASES
def grid(lo, hi, st): return [round(lo + st * i, 6) for i in range(int(round((hi - lo) / st)) + 1)]
P = lambda **k: [dict(zip(k, v)) for v in itertools.product(*k.values())]
LINES = []
def add(c, cfgs, s, g): LINES.extend((c, q, s, g) for q in cfgs)
FC = ["fillet", "chamfer"]
ang = [q for q in P(corner=FC, cut=FC, side=["none"] + FC, hole=["none"] + FC)]
add("angled_corner_block", ang, "corner_size", grid(.5, 20, .5)); add("angled_corner_block", ang, "cut_size", grid(.5, 20, .5))
add("angled_corner_block", [q for q in ang if q["side"] != "none"], "side_size", grid(.2, 5, .2)); add("angled_corner_block", [q for q in ang if q["hole"] != "none"], "hole_size", grid(.2, 5, .2))
# a corner chamfered 15 is cut back past the hole, which then has no rim: 10 there, as the lab's own sweeps have it
LINES = [(c, {**q, "corner_size": 10.0} if q["corner"] == "chamfer" and s != "corner_size" and (q["side"], q["hole"]) != ("none", "none") else q, s, g) for c, q, s, g in LINES]
if "--chamfered" in sys.argv: LINES = [l for l in LINES if l[1]["corner"] == "chamfer"]
add("hole_rim_over_round", P(second=["chamfer", "round"], hx=[8., 10., 12., 20.], R=[4., 6., 8., 10.]), "d", grid(.5, 20, .5))
add("hole_rim_over_round", P(second=["chamfer", "round"], hx=[8., 10., 20.], d=[1., 2., 4., 9.]), "R", grid(4, 10, .25))
add("sphere_box", P(blend=["round", "chamfer"], w=[6., 10.], d=[4., 6., 10.]), "fillet", grid(.1, 4, .1))
add("torus_box_corner", P(edges=["uprights", "curves", "corner"], half=[15., 16., 17.]), "r", grid(.1, 1.5, .1))
add("torus_groove_rim", P(blend=["round", "chamfer"], rims=["both", "flat_faces"], rc=[10.5, 11., 12., 13.]), "s", grid(.1, 1.5, .1))
add("crossed_bores", P(blend=["round", "chamfer"], rb=[3., 4., 5., 5.5, 5.9, 6.], lean=[60., 90.]), "r", grid(.1, 1.5, .1))
add("slanted_cut", P(blend=["round", "chamfer"], h=[8., 12., 18., 20., 21., 21.5, 22., 22.5, 23., 24., 25.]), "r", grid(.1, 5, .1)); add("slanted_cut", P(blend=["round", "chamfer"], r=[.5, 1., 2.]), "h", grid(7, 30, .5))
if "--new" in sys.argv:
    LINES = []
    add("box_sphere_cap", P(blend=["round", "chamfer"], R=[11., 13., 15.], x=[0., 2., 6.], y=[0., 3.], z=[0., 4.]), "s", grid(.1, 2.5, .1))
    add("disc_rim_overflow", P(h=[5., 10., 20.], b=[2., 10., 20.], at=[-8.34, 90.]), "r", grid(1, 40, 1))
    add("sphere_box", P(edges=["junction"], w=[2., 8., 14.], d=[2., 8.], rise=[.5, 4.], angle=[0., 30.]) + P(edges=["junction"], w=[18.], d=[1., 3.], rise=[.5, 4.], angle=[0., 45., 90.]), "fillet", grid(.1, 4, .1))
    add("sphere_box", P(edges=["vertical", "both", "all"], angle=[0., 30., 45., 329.03624346792645]) + P(edges=["both", "all"], w=[6., 10., 12.], d=[6., 10.], rise=[5.], sink=[2.]), "fillet", grid(.1, 4, .1))
    add("slanted_cut", P(blend=["round", "chamfer"], h=[26., 27., 28., 29.]), "r", grid(.1, 8, .1))
if "--dims" in sys.argv:
    LINES = []
    B2 = ["round", "chamfer"]
    add("post_cross_cut_seam", P(blend=B2, r=[.5, 1., 2., 3.]), "seam", grid(0, 357, 3)); add("post_cross_cut_seam", P(blend=B2, r=[1., 2.], off=[6., 10., 12.]), "rc", grid(6, 14, .25)); add("post_cross_cut_seam", P(blend=B2, r=[1., 2.], rc=[8., 10., 12.]), "off", grid(4, 14, .25))
    add("post_cross_cut_seam", P(blend=B2, rc=[8., 10., 12.], off=[6., 10., 12.]) + P(blend=B2, seam=[30., 90., 120., 180., 270.]), "r", grid(.1, 3, .1))
    add("box_sphere_cap", P(blend=B2, s=[.5, 1., 1.5]), "R", grid(10.5, 17, .25)); add("box_sphere_cap", P(blend=B2, s=[.5, 1., 1.5], R=[11., 13., 15.], y=[0., 3.]), "x", grid(0, 9.5, .5))
    add("disc_rim_overflow", P(r=[2., 5., 10., 16., 20., 25.], h=[10., 20.]), "b", grid(1, 20, 1)); add("disc_rim_overflow", P(r=[2., 5., 10., 16., 20., 25.], b=[2., 10.]), "h", grid(5, 40, 1))
    for _e in ("junction", "vertical", "both"):
        add("sphere_box", P(edges=[_e], fillet=[.5, 1.5]), "angle", grid(0, 90, 3)); add("sphere_box", P(edges=[_e], fillet=[.5, 1.5], d=[1., 4.]), "w", grid(1, 18, .5)); add("sphere_box", P(edges=[_e], fillet=[.5, 1.5]), "rise", grid(.2, 10, .4)); add("sphere_box", P(edges=[_e], fillet=[.5, 1.5]), "sink", grid(.2, 5, .2))
    add("slanted_cut", P(blend=B2, r=[.5, 1., 2.], h=[12., 22., 23.]), "t", grid(0, 1, .05)); add("slanted_cut", P(blend=B2, r=[.5, 1., 2.], h=[12., 22., 23.]), "angle", grid(5, 35, 1))
if "--loft" in sys.argv:
    LINES = []
    add("concave_square_loft", P(split=["on", "off"], start=[0., 1.], sag=[1., 2., 3.]) + P(split=["off"], start=[2., 3.], sag=[2.]), "side", grid(.2, 3, .2))
    add("concave_square_loft", P(split=["on", "off"], sag=[2., 3., 4.]), "bot", grid(.2, 2, .2)); add("concave_square_loft", P(split=["on", "off"], sag=[2., 3., 4.]), "top", grid(.2, 2, .2))
if "--loft4" in sys.argv: LINES = [("concave_square_loft", dict(split="on", sag=4.), s, grid(.2, 2, .2)) for s in ("bot", "top")]
if "--loft5" in sys.argv: LINES = [("concave_square_loft", dict(split=a, start=b, sag=g), "side", grid(.01, .2, .01)) for a, b in (("off", 0.), ("off", 1.), ("on", 0.)) for g in (3.5, 4.)]
if "--boxes" in sys.argv: LINES = [("two_rotated_boxes", dict(blend=b), "s", grid(.05, 2, .05)) for b in ("round", "chamfer")]
if "--ring" in sys.argv:   # seams as the lab has them, less the 35.13 degrees of SolidCraft's own
    LINES = []; _s = [round(x - 35.13, 2) for x in [83, 84, 85, 86, 87, 88, 90, 91, 93, 95, 97, 99, 100, 101, 102, 104, 256, 259, 260, 262, 265, 268, 270, 272, 274, 276, 277]]
    add("post_cross_cut_seam", P(wall=["ring"], blend=["round", "chamfer"], seam=_s), "r", grid(.1, 3, .1)); add("post_cross_cut_seam", P(wall=["ring"], blend=["round", "chamfer"], r=[.5, 1.4, 2., 2.8]), "seam", grid(40, 72, 1) + grid(215, 247, 1))
    add("post_cross_cut_seam", P(blend=["round"], off=[6.], rc=[10., 12.], seam=[0., 324.87]), "r", grid(.05, 3, .05))
if "--ring2" in sys.argv: LINES = [("post_cross_cut_seam", dict(wall="ring", blend="chamfer", r=2.8), "seam", grid(40, 247, 1))]
if "--part" in sys.argv: _i, _n = map(int, sys.argv[sys.argv.index("--part") + 1].split("/")); LINES = [l for l in LINES if l[0] in sys.argv[2].split(",")][_i::_n]
def tag(r): return "ok" if r["ok"] else r["kind"] + ":" + "".join(re.findall(r"\(([a-z]+_[a-z_]+)\)", r["error"] or "")[:1] or [(r["error"] or "")[:30]])
if __name__ == "__main__":
    out, cases = sys.argv[1], sys.argv[2].split(","); arg = lambda n, d: int(sys.argv[sys.argv.index(n) + 1]) if n in sys.argv else d
    L = [l for l in LINES if l[0] in cases]; T = time.time(); res = [dict() for _ in L]
    import os, threading; part = out + ".part"; memo = {}; lk = threading.Lock()   # every answer is written at once, so a stopped sweep carries on
    if os.path.exists(part):
        for l in open(part):
            try: k, r = json.loads(l); memo[k] = r
            except ValueError: pass
    pf = open(part, "a")
    def kept(c, p):
        k = json.dumps([c, p], sort_keys=True)
        if k not in memo:
            r = run(c, p, int(os.environ.get("CAP", 60))); memo[k] = r
            with lk: pf.write(json.dumps([k, r]) + "\n"); pf.flush()
        return memo[k]
    with cf.ThreadPoolExecutor(arg("--jobs", 8)) as ex:
        def go(todo):
            for (i, x), r in zip(todo, ex.map(lambda t: kept(L[t[0]][0], {**L[t[0]][1], L[t[0]][2]: t[1]}), todo)): res[i][x] = r
        go([(i, x) for i, l in enumerate(L) for x in l[3]])
        for _ in range(arg("--rounds", 4)):
            go([(i, round((a + b) / 2, 6)) for i in range(len(L)) for a, b in itertools.pairwise(sorted(res[i])) if tag(res[i][a]) != tag(res[i][b]) and b - a > 2e-3])
    json.dump([dict(case=l[0], fixed=l[1], size=l[2], points=[[x, r[x]] for x in sorted(r)]) for l, r in zip(L, res)], open(out, "w"))
    n = 0; tot = collections.Counter(tag(p) if not p["ok"] else "ok" for r in res for p in r.values())
    for l, r in zip(L, res):
        xs = [x for x in sorted(r) if r[x]["ok"] is not None]
        for good, g in itertools.groupby(xs, key=lambda x: r[x]["ok"]):
            g = list(g); i, j = xs.index(g[0]), xs.index(g[-1])
            if not good and i > 0 and j < len(xs) - 1: n += 1; print("GAP", l[0], l[2], f"{xs[i-1]} | {g[0]}..{g[-1]} | {xs[j+1]}", dict(collections.Counter(tag(r[x]) for x in g)), l[1])
    print(f"{len(L)} lines, {sum(map(len, res))} points, {n} gaps, {time.time() - T:.0f} s", dict(tot))
