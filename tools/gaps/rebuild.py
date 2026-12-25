#!/usr/bin/env python3
"""Lab cases rebuilt as SolidCraft features, run on a solidcraft-cli.
A case is a list of steps: a command list, or (kind, size parameter, edge picker) for a blend whose edges are picked from the body before it."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True; import gov
import hashlib, json, math, os, subprocess, zipfile
CLI = os.path.expanduser("~/git/solidcraft/target/release/solidcraft-cli")
WORK = "/tmp/claude-1000/s/713523965336/scratchpad/gaps/steps"; os.makedirs(WORK, exist_ok=True)
near = lambda a, b, t=1e-4: abs(a - b) < t
def rad(p, c): return math.hypot(p[0] - c[0], p[1] - c[1])
def upright(e): return near(e["start"][0], e["end"][0]) and near(e["start"][1], e["end"][1]) and near(e["mid"][0], e["start"][0]) and near(e["mid"][1], e["start"][1])
def ends(e): return (e["start"], e["mid"], e["end"])
def on_cyl(e, c, r): return all(near(rad(p, c), r) for p in ends(e))
def rim(c, r, floor): return lambda E: [e for e in E if on_cyl(e, c, r) and not upright(e) and max(p[2] for p in ends(e)) > floor + 1e-3]
def at(p): return lambda E: [{"mid": p}]
BL = {"fillet": "fillet", "round": "fillet", "chamfer": "chamfer"}

def angled(p):
    ang, H = p.get("cut_angle", 24.094842552110705), 30.0
    c = (25 + 6 * math.sqrt(3)) / 4; lean = math.tan(math.radians(ang)); q = c - (H + 1) * lean * math.sqrt(10) / 4; F = 300.0
    k = lean * math.sqrt(10) / 4   # the planes' shared edge: x = y = c - (H - z) k
    cutedge = lambda E: [e for e in E if all(near(q[0], q[1], 1e-3) and near(q[0], c - (H - q[2]) * k, 1e-3) for q in ends(e))]
    h = p["hole_pos"]; r = p["hole_d"] / 2
    s = [[("solid.box", dict(length=50, width=50, height=31))]]
    if p["corner"] != "none": s.append((p["corner"], "corner_size", at([0, 0, 15])))
    s.append([("sketch.create", dict(plane=dict(origin=[0, 0, -1], x_dir=[1, 0, 0], y_dir=[0, 1, 0]))),
              ("sketch.line", dict(points=[[q, q], [q + 3 * F, q - F], [q + 3 * F, q + 3 * F], [q - F, q + 3 * F]], closed=True, infer=False)), ("sketch.finish", {}),
              ("solid.extrude", dict(distance=31, taper=f"-{ang!r} deg", operation="intersect"))])
    if p["cut"] != "none": s.append((p["cut"], "cut_size", cutedge))
    s.append([("solid.cylinder", dict(base=[h, h, -1], radius=r, height=32, operation="cut"))])
    if p["side"] != "none": s.append((p["side"], "side_size", lambda E: [e for e in E if upright(e) and on_cyl(e, (h, h), r) and "|" in e["name"]]))
    if p["hole"] != "none": s.append((p["hole"], "hole_size", rim((h, h), r, 0)))
    return s
def hole_rim(p):
    s = [[("solid.box", dict(length=50, width=50, height=10)), ("solid.cylinder", dict(base=[p["hx"], 25, -1], radius=5, height=12, operation="cut"))], ("round", "R", at([0, 10, 10]))]
    if p["second"] != "none": s.append((p["second"], "d", rim((p["hx"], 25), 5, 0)))
    return s
def sphere_box(p):
    w, d, ang = p["w"], p["d"], p["angle"]; hd = math.hypot(w, d) / 2; b = math.sqrt(100 - hd * hd) - p["sink"]; top = 10 + p["rise"]
    c, sn = (math.cos(math.radians(ang)), math.sin(math.radians(ang))) if ang else (1.0, 0.0)
    loc = lambda q: (q[0] * c + q[1] * sn, -q[0] * sn + q[1] * c); cor = [[x * c - y * sn, x * sn + y * c] for x, y in ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2))]
    box = [("solid.box", dict(length=w, width=d, height=top - b, corner=[-w / 2, -d / 2, b], operation="join"))] if not ang else [("sketch.create", dict(plane=dict(origin=[0, 0, b], x_dir=[1, 0, 0], y_dir=[0, 1, 0]))),
        ("sketch.line", dict(points=cor, closed=True, infer=False)), ("sketch.finish", {}), ("solid.extrude", dict(distance=top - b, operation="join"))]
    up = lambda e: upright(e) and near(abs(loc(e["mid"])[0]), w / 2) and near(abs(loc(e["mid"])[1]), d / 2)
    side = lambda q: near(abs(loc(q)[0]), w / 2) and abs(loc(q)[1]) < d / 2 + 1e-4 or near(abs(loc(q)[1]), d / 2) and abs(loc(q)[0]) < w / 2 + 1e-4
    ju = lambda e: "|" in e["name"] and all(near(math.hypot(*q), 10) and side(q) for q in ends(e))
    cap = lambda e: all(near(q[2], top) for q in ends(e))
    pick = dict(vertical=up, junction=ju, both=lambda e: up(e) or ju(e), all=lambda e: up(e) or ju(e) or cap(e))[p["edges"]]
    return [[("solid.sphere", dict(radius=10))] + box, (p["blend"], "fillet", lambda E: [e for e in E if pick(e)])]
def box_ball(p):
    o = (p["x"], p["y"], p["z"]); R = p["R"]
    arc = lambda e: "|" in e["name"] and all(near(math.dist(q, o), R) for q in ends(e)) and any(all(near(q[k], v) for q in ends(e)) for k in (0, 1, 2) for v in (-10, 10))
    return [[("solid.box", dict(length=20, width=20, height=20, corner=[-10, -10, -10])), ("solid.sphere", dict(radius=R, center=list(o), operation="intersect"))], (p["blend"], "s", lambda E: [e for e in E if arc(e)])]
def disc_rim(p):
    t = math.radians(p["at"]); R, h, b = p["R"], p["h"], p["b"]
    s = [("solid.cylinder", dict(radius=R, height=h))] + ([("solid.cylinder", dict(base=[R * math.cos(t), R * math.sin(t), -1], radius=b, height=h + 2, operation="cut"))] if b else [])
    return [s, ("round", "r", lambda E: [e for e in E if on_cyl(e, (0, 0), R) and all(near(q[2], h) for q in ends(e))])]
def on_torus(e, R, r): return all(near(math.hypot(math.hypot(q[0], q[1]) - R, q[2]), r) for q in ends(e))
def torus_box(p):
    h = p["half"]; up = lambda E: [e for e in E if upright(e) and near(abs(e["mid"][0]), h) and near(abs(e["mid"][1]), h)]
    cu = lambda E: [e for e in E if on_torus(e, 20, 5) and "|" in e["name"] and all(near(max(abs(q[0]), abs(q[1])), h) for q in ends(e))]
    pick = dict(uprights=up, curves=cu, corner=lambda E: up(E) + cu(E))[p["edges"]]
    return [[("solid.torus", dict(major=20, minor=5)), ("solid.box", dict(length=2 * h, width=2 * h, height=20, corner=[-h, -h, -10], operation="cut"))], ("round", "r", pick)]
def torus_groove(p):
    rc = p["rc"]; flat = lambda e: any(all(near(abs(q[k]), 10) for q in ends(e)) for k in (0, 1))
    pick = lambda E: [e for e in E if on_torus(e, 12, 5) and "|" in e["name"] and (flat(e) or p["rims"] == "both" and on_cyl(e, (0, 0), rc))]
    return [[("solid.box", dict(length=20, width=20, height=20, corner=[-10, -10, -10])), ("solid.cylinder", dict(base=[0, 0, -11], radius=rc, height=22, operation="intersect")),
             ("solid.torus", dict(major=12, minor=5, operation="cut"))], (p["blend"], "s", pick)]
def bores(p):
    t = math.radians(p["lean"]); D = (0, math.sin(t), math.cos(t)); rb = p["rb"]
    def off(q): k = q[1] * D[1] + q[2] * D[2]; return math.sqrt(max(0, q[0] ** 2 + q[1] ** 2 + q[2] ** 2 - k * k))
    return [[("solid.box", dict(length=20, width=20, height=20, corner=[-10, -10, -10])), ("solid.cylinder", dict(base=[0, 0, -11], radius=6, height=22, operation="cut")),
             ("solid.cylinder", dict(base=[-20 * x for x in D], axis=list(D), radius=rb, height=40, operation="cut"))],
            (p["blend"], "r", lambda E: [e for e in E if on_cyl(e, (0, 0), 6) and all(near(off(q), rb, 1e-3) for q in ends(e)) and "|" in e["name"]])]
def slanted(p):
    h, t = p["h"], p["t"]; n = math.hypot(t, 1); k = math.tan(math.radians(p["angle"]))
    post = ("solid.cone", dict(radius=20, top_radius=20 - 25 * k, height=25)) if p["kind"] == "cone" else ("solid.cylinder", dict(radius=10, height=40))
    return [[post, ("sketch.create", dict(plane=dict(origin=[0, 0, h], x_dir=[1, 0, 0], y_dir=[0, 1 / n, -t / n]))), ("sketch.line", dict(points=[[-60, -60], [60, -60], [60, 60], [-60, 60]], closed=True, infer=False)),
             ("sketch.finish", {}), ("solid.extrude", dict(distance=60, operation="cut"))],
            (p["blend"], "r", lambda E: [e for e in E if all(near(q[2], h - t * q[1], 1e-3) for q in ends(e))])]
def post_cut(p):   # the lab turns the post's seam by `seam`; here the cut is turned the other way about the fixed post: the same solid, turned
    t = math.radians(-p["seam"]); c, s = math.cos(t), math.sin(t); D = (-s, c); o = (p["off"], -15); o = (o[0] * c - o[1] * s, o[0] * s + o[1] * c); rc = p["rc"]
    def off(q): x, y = q[0] - o[0], q[1] - o[1]; return math.hypot(x * D[1] - y * D[0], q[2] - 15)
    ring = []
    for k in range(4 if p.get("wall") == "ring" else 0):   # the lab's four slots in the wall, 90 degrees apart, turned with the cut
        u = math.radians(56 + 90 * k) + t; x, y = math.cos(u), math.sin(u); at_ = lambda d, w: [d * x - w * y, d * y + w * x]
        ring += [("sketch.create", dict(plane=dict(origin=[0, 0, 0.4 if k % 2 == 0 else 1.4], x_dir=[1, 0, 0], y_dir=[0, 1, 0]))), ("sketch.line", dict(points=[at_(7.01, -12), at_(17.01, -12), at_(17.01, 12), at_(7.01, 12)], closed=True, infer=False)),
                 ("sketch.finish", {}), ("solid.extrude", dict(distance=0.6, operation="cut"))]
    return [[("solid.cylinder", dict(radius=10, height=20))] + ring + [("solid.cylinder", dict(base=[*o, 15], axis=[*D, 0], radius=rc, height=30, operation="cut"))],
            (p["blend"], "r", lambda E: [e for e in E if "|" in e["name"] and all(near(off(q), rc, 1e-3) for q in ends(e))])]
def loft4(p):   # the lab's concave_square_loft; `start` is the side drawn first
    H, g, n = 10.0, p["sag"], int(p["start"]); P = [(-H, -H), (H, -H), (H, H), (-H, H)]; D = [(0, -1), (1, 0), (0, 1), (-1, 0)]; arcs = []
    R = (H * H + g * g) / (2 * g); q = R - math.sqrt(R * R - H * H / 4)   # the side's radius, and its arc's rise over half the half-side
    for k in range(4):
        i = (k + n) % 4; a, b, d = P[i], P[(i + 1) % 4], D[i]; m = (d[0] * (H - g), d[1] * (H - g)); t = lambda u: (((b if u > 0 else a)[0] + 0 * u) / 2 * abs(d[1]) + d[0] * (H - g + q), ((b if u > 0 else a)[1]) / 2 * abs(d[0]) + d[1] * (H - g + q))
        arcs += [(a, t(-1), m), (m, t(1), b)] if p["split"] == "on" else [(a, m, b)]
    base = [("sketch.create", dict(plane="xy", name="A"))] + [("sketch.arc.three_point", dict(start=list(a), through=list(m), end=list(b))) for a, m, b in arcs] + [("sketch.finish", {}),
        ("sketch.create", dict(plane=dict(origin=[0, 0, 20], x_dir=[1, 0, 0], y_dir=[0, 1, 0]), name="B")), ("sketch.circle.center", dict(center=[0, 0], radius=5)), ("sketch.finish", {}),
        ("solid.loft", dict(sections=[dict(sketch="A"), dict(sketch="B")], leave=[dict(angle=15), dict(angle=30)]))]
    corner = lambda q: near(abs(q[0]), H, 1e-6) and near(abs(q[1]), H, 1e-6) and near(q[2], 0)
    seam = lambda E: [e for e in E if (corner(e["start"]) and near(e["end"][2], 20)) or (corner(e["end"]) and near(e["start"][2], 20))]
    flat = lambda z: lambda E: [e for e in E if all(near(q[2], z) for q in ends(e))]
    return [base] + [("round", k, f) for k, f in (("side", seam), ("top", flat(20)), ("bot", flat(0))) if p[k] > 0]
def two_boxes(p):   # the lab's two_rotated_boxes at off 0
    r = math.sqrt(.5)
    c = [("solid.box", dict(length=20, width=20, height=20, corner=[0, 0, 0])), ("sketch.create", dict(plane=dict(origin=[10 - 10 * (1 - r), 10 - 10 * (1 + r), 10], x_dir=[.5, .5, -r], y_dir=[-r, r, 0]))),
         ("sketch.line", dict(points=[[0, 0], [20, 0], [20, 20], [0, 20]], closed=True, infer=False)), ("sketch.finish", {}), ("solid.extrude", dict(distance=20, operation="join"))]
    return [c, (p["blend"], "s", lambda E: E)]
A0 = dict(corner="fillet", corner_size=15.0, cut="fillet", cut_size=15.0, side="none", side_size=2.0, hole="none", hole_size=1.0, hole_d=18.0, hole_pos=0.0)
CASES = {"two_rotated_boxes": (two_boxes, dict(s=1.0, blend="round")), "concave_square_loft": (loft4, dict(sag=2.0, split="on", start=0.0, side=0.0, top=0.0, bot=0.0)), "post_cross_cut_seam": (post_cut, dict(seam=0.0, rc=10.0, off=10.0, r=2.0, blend="round")), "box_sphere_cap": (box_ball, dict(R=15.0, x=0.0, y=0.0, z=0.0, s=1.0, blend="round")), "disc_rim_overflow": (disc_rim, dict(R=50.0, h=20.0, b=10.0, at=-8.34, r=22.0)),
 "slanted_cut": (slanted, dict(kind="cone", h=12.0, t=0.3, angle=20.0, r=0.5, blend="round")), "angled_corner_block": (angled, A0), "hole_rim_over_round": (hole_rim, dict(R=10.0, hx=10.0, d=8.0, second="chamfer")),
 "sphere_box": (sphere_box, dict(w=6.0, d=4.0, rise=3.0, sink=1.0, blend="round", fillet=1.0, angle=0.0, edges="vertical")), "torus_box_corner": (torus_box, dict(half=16.0, r=1.0, edges="uprights")),
 "torus_groove_rim": (torus_groove, dict(rc=11.0, s=1.0, rims="both", blend="round")), "crossed_bores": (bores, dict(rb=5.5, lean=90.0, r=1.0, blend="round"))}

import threading
_done, _locks, _g = {}, {}, threading.Lock()
def cli(script, prev, out, cap):
    j = out[:-3] + ".json"; json.dump({"commands": script}, open(j, "w")); res = out[:-3] + ".res.json"
    a = [CLI, "run", j, "--allow-errors", "--results", "--quiet", "--json-out", res]
    try: r = gov.run(a, capture_output=True, text=True, errors="replace", timeout=cap)
    except subprocess.TimeoutExpired: return None, "timeout"
    if not os.path.exists(res): return None, f"crash {r.returncode}: {r.stderr[-300:]}"
    R = json.load(open(res)); return R, None
def step(key, cmds, prev, cap, last):
    """One step's result, run once however many points share it; the file is kept only where a later step opens it."""
    with _g: lock = _locks.setdefault(key, threading.Lock())
    with lock:
        if key not in _done:
            out = f"{WORK}/{key}.sc"; R, bad = cli(prev + cmds + [{"command": "inspect.measure", "params": {}}] + ([] if last else [{"command": "model.edges", "params": {"body": "Body1"}}]), None, out, cap)
            for x in (".json", ".res.json"):
                if os.path.exists(out[:-3] + x): os.remove(out[:-3] + x)
            if R is not None and not (isinstance(R, dict) and R.get("error")):
                R = R if isinstance(R, list) else R["results"]; R = dict(m=R[-1], E=[]) if last else dict(m=R[-2], E=R[-1]["edges"])
            _done[key] = (R, bad, out)
        return _done[key]
def run(case, p, cap=60):
    """dict(ok, step, error, kind, volume, blend, cmds): what became of the case at these values"""
    f, d = CASES[case]; p = {**d, **p}; steps = f(p); prev, h, E, all_ = None, hashlib.sha256(case.encode()), [], []
    for i, s in enumerate(steps):
        if isinstance(s, list): cmds, blend = [{"command": a, "params": b} for a, b in s], None
        else:
            picks = [e["mid"] for e in s[2](E)]
            if not picks: return dict(ok=None, step=i, kind="no edges", error="no edge to pick", p=p)
            kind = BL[s[0]]; blend = dict(kind=kind, size=s[1], value=p[s[1]], edges=picks)
            cmds = [{"command": "parameters.add", "params": {"name": s[1], "expression": f"{p[s[1]]!r} mm", "unit": "mm"}},
                    {"command": "solid." + kind, "params": {"edges": picks, ("radius" if kind == "fillet" else "distance"): s[1]}}]
        h.update(json.dumps(cmds, sort_keys=True).encode()); R, bad, out = step(h.hexdigest()[:24] + str(i == len(steps) - 1), cmds, all_, cap, i == len(steps) - 1)
        if bad: return dict(ok=None if bad == "timeout" or "memory" in bad else False, step=i, kind=bad.split()[0], error=bad, p=p)
        if R.get("error"):
            e = R["error"]
            assert blend or not e["error"].startswith("invalid parameters"), e["error"]
            if e["error"].startswith("invalid parameters"): return dict(ok=None, step=i, kind="bad pick", error=e["error"], p=p)
            return dict(ok=False, step=i, kind="refused" if blend and e["command"].startswith("solid.") else "other", error=e["error"], blend=blend, before=all_, p=p)
        E, m = R["E"], R["m"]; all_ = all_ + cmds
        b = m["bodies"]
        if not (len(b) == 1 and b[0].get("closed") and b[0].get("volume_mm3")): return dict(ok=False, step=i, kind="bad body", error=json.dumps(m)[:300], p=p)
    return dict(ok=True, step=None, kind=None, error=None, cmds=all_, volume=b[0]["volume_mm3"], faces=b[0].get("faces"), p=p)
