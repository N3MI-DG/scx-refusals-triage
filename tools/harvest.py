#!/usr/bin/env python3
"""Run SolidCraft recipes and designs on a solidcraft-cli and keep one .sc per refused fillet or chamfer.

usage: harvest.py CLI SOLIDCRAFT_CHECKOUT OUT_DIR WORK_DIR [--jobs N] [--timeout S] [--only TEXT] [--source recipes|fixtures] [--shard I/N]
"""
import argparse, concurrent.futures as cf, glob, hashlib, json, os, re, shutil, subprocess, zipfile

BLENDS = {"solid.fillet": "fillet", "solid.chamfer": "chamfer"}
ap = argparse.ArgumentParser()
for a in ("cli", "src", "out", "work"): ap.add_argument(a)
ap.add_argument("--jobs", type=int, default=3)
ap.add_argument("--timeout", type=int, default=300)
ap.add_argument("--only", default="")
ap.add_argument("--source", default="")
ap.add_argument("--shard", default="0/1")
A = ap.parse_args()
for a in ("cli", "src", "out", "work"): setattr(A, a, os.path.abspath(getattr(A, a)))

def cli(*args, cwd=None):
    try:
        r = subprocess.run([A.cli, *args], cwd=cwd, capture_output=True, text=True, errors="replace", timeout=A.timeout)
        return r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        return "timeout", "", ""

def expand(d):
    j = json.load(open(os.path.join(d, "recipe.json")))
    pre = expand(os.path.normpath(os.path.join(d, j["base"]))) if j.get("base") else []
    return pre + j["commands"]

def txt(v):  # an expression field is a string in the design
    return v if isinstance(v, str) else json.dumps(v)

def feature(cmd, p, fid, name):
    """The feature solid.fillet / solid.chamfer would add (engine cmd/features.rs)."""
    f = {"id": fid, "name": p.get("name") or name, "suppressed": False, "type": BLENDS[cmd], "edges": p["edges"]}
    if "body" in p: f["body"] = p["body"]
    if p.get("tangent_chain") is False: f["tangent_chain"] = False
    known = {"edges", "name", "body", "tangent_chain"}
    if cmd == "solid.chamfer":
        f["distance"] = txt(p["distance"]); f["measure"] = "exact"
        for k in ("distance2", "angle"):
            if p.get(k) is not None: f[k] = txt(p[k])
        if p.get("flip"): f["flip"] = True
        if p.get("corner") == "chamfer": f["corner"] = "chamfer"
        known |= {"distance", "distance2", "angle", "flip", "corner"}
    else:
        f["radius"] = txt(p["radius"]); f["overflow"] = p.get("overflow", "keep_edges"); f["turn"] = p.get("turn", "auto")
        t = (p.get("type") or "constant").lower()
        if t in ("curvature", "g2"): f["style"] = {"type": "curvature"}
        elif t in ("chord", "chord_length"): f["style"] = {"type": "chord"}
        elif t == "variable":
            f["style"] = {"type": "variable", "radius2": txt(p["radius2"]), "start": p["start"],
                          "mid": [[a, txt(b)] for a, b in p.get("mid", [])], "smooth": bool(p.get("smooth"))}
        elif t not in ("constant", "rolling_ball"): raise ValueError(f"fillet type {t}")
        if p.get("fit") in ("reduce", "taper"): f["fit"] = p["fit"]
        c = (p.get("corner") or "auto").lower()
        if c not in ("auto", "rolling"): f["corner"] = c
        if p.get("setbacks"): f["setbacks"] = [{"vertex": s["vertex"], "distance": txt(s["distance"])} for s in p["setbacks"]]
        known |= {"radius", "overflow", "turn", "type", "radius2", "start", "mid", "smooth", "fit", "corner", "setbacks"}
    if set(p) - known: raise ValueError(f"unmapped {sorted(set(p) - known)}")
    return f

def read_sc(path):
    """(document, {feature id: its state in the model cache}, build info)"""
    with zipfile.ZipFile(path) as z:
        doc = json.loads(z.read("document.json"))
        m = json.loads(z.read("cache/model.json")) if "cache/model.json" in z.namelist() else {}
    return doc, {f["id"]: f for f in m.get("model", {}).get("features", [])}, {k: m.get(k) for k in ("app", "build", "kernel")}

def refused(doc, state):
    return [(i, f, state[f["id"]]) for i, f in enumerate(doc["features"])
            if f["type"] in ("fillet", "chamfer") and state.get(f["id"], {}).get("errored")]

def strip(src, dst, keep=None):
    """src as a design with no saved model, so opening it computes every feature; keep: that many features."""
    if not zipfile.is_zipfile(src):
        doc = json.load(open(src))
        if keep is not None: doc["features"] = doc["features"][:keep]
        json.dump(doc, open(dst, "w")); return
    with zipfile.ZipFile(src) as z, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as o:
        for n in z.namelist():
            if n.startswith("cache/"): continue
            b = z.read(n)
            if n == "document.json" and keep is not None:
                doc = json.loads(b); doc["features"] = doc["features"][:keep]; b = json.dumps(doc).encode()
            o.writestr(n, b)

def tail(s): return s.strip()[-600:]

def confirm(case, path, i, w):
    """Compute the finished file again from nothing: the refusal has to come back."""
    a, b = os.path.join(w, f"again-in-{i}.sc"), os.path.join(w, f"again-{i}.sc")
    strip(path, a)
    rc, _, err = cli("run", "--in", a, "--save", b, "--allow-errors", "--quiet", cwd=w)
    if rc != 0 or not os.path.exists(b): return None, f"rerun failed: {rc} {tail(err)}"
    doc, st, _ = read_sc(b)
    hit = [s for _, f, s in refused(doc, st) if f["id"] == i]
    return (hit[0]["error"] if hit else None), None

def record(case, source, path, f, s, info, w, **more):
    again, why = confirm(case, path, f["id"], w)
    doc, st, _ = read_sc(path)
    others = [doc["features"][k]["name"] for k, g in enumerate(doc["features"]) if st.get(g["id"], {}).get("errored") and g["id"] != f["id"]]
    return dict(case=case, source=source, status="refused", kind=f["type"], feature=f["name"], feature_id=f["id"], error=s["error"],
                code=s.get("error_code"), confirmed=again == s["error"], again=again, again_note=why, other_failures=others,
                spec={k: v for k, v in f.items() if k not in ("edge_refs", "suppressed", "param_names")}, path=path, info=info, **more)

def recipe(d):
    """Every refusal of a recipe: a refused blend is left out and the rest run on, until nothing more is refused."""
    out, skip = [], []
    while len(skip) < 12:
        rows, at = attempt(d, skip)
        if skip and rows[0]["status"] != "refused":   # what became of the steps after the last refusal
            out[-1]["rest_of_recipe"] = rows[0]["status"] + (": " + rows[0]["error"][:200] if rows[0].get("error") else "")
            break
        for r in rows: r["left_out_before"] = len(skip)
        out += rows
        if at is None: break
        skip.append(at)
    return out

def attempt(d, skip):
    r = one(d, skip)
    return r if isinstance(r, tuple) else (r, None)

def one(d, skip):
    case = os.path.relpath(d, os.path.join(A.src, "tests/kernel-cases"))
    w = os.path.join(A.work, "recipes", case.replace("/", "__") + (f"__{len(skip) + 1}" if skip else "")); shutil.rmtree(w, ignore_errors=True); os.makedirs(w)
    exp = json.load(open(os.path.join(d, "expected.json")))
    more = dict(what=exp.get("what"), expected=exp.get("outcome") or "solid", issues=exp.get("sources"))
    cmds = expand(d); order = [i for i in range(len(cmds)) if i not in skip]; cmds = [cmds[i] for i in order]
    # Files a recipe names are relative to its folder: run from a copy so none is written in the checkout.
    for n in os.listdir(d):
        if os.path.isfile(os.path.join(d, n)): shutil.copy(os.path.join(d, n), w)
    cmds = json.loads(json.dumps(cmds).replace("$OUT", w))
    json.dump({"commands": cmds}, open(os.path.join(w, "full.json"), "w"))
    full = os.path.join(w, "full.sc")
    rc, _, err = cli("run", "full.json", "--save", full, "--allow-errors", "--results", "--quiet", "--json-out", "res.json", cwd=w)
    if rc == "timeout": return [dict(case=case, source="recipe", status="timeout", **more)]
    res = json.load(open(os.path.join(w, "res.json"))) if os.path.exists(os.path.join(w, "res.json")) else {}
    e = res.get("error") if isinstance(res, dict) else None
    if not e:
        if not os.path.exists(full): return [dict(case=case, source="recipe", status="crash", error=f"{rc} {tail(err)}", **more)]
        doc, st, info = read_sc(full)
        hits = refused(doc, st)
        if not hits: return [dict(case=case, source="recipe", status="built", **more)]
        return each(case, "recipe", full, hits, w, via="feature failed on recompute", **more)
    n = e["step"] if isinstance(e["step"], int) else None
    if e["command"] not in BLENDS: return [dict(case=case, source="recipe", status="other step failed", error=e["error"], command=e["command"], **more)]
    k = len(res.get("results", []))   # the steps before the refused one
    if cmds[k]["command"] != e["command"]: return [dict(case=case, source="recipe", status="harvest error", error=f"step {n} is not {k}", **more)]
    json.dump({"commands": cmds[:k]}, open(os.path.join(w, "base.json"), "w"))
    rc, _, err = cli("run", "base.json", "--save", "base.sc", "--allow-errors", "--quiet", cwd=w)
    if rc != 0: return [dict(case=case, source="recipe", status="harvest error", error=f"base: {rc} {tail(err)}", **more)]
    doc, _, _ = read_sc(os.path.join(w, "base.sc"))
    try: f = feature(e["command"], cmds[k]["params"], doc["next_id"], "Fillet1" if e["command"] == "solid.fillet" else "Chamfer1")
    except (ValueError, KeyError) as x: return [dict(case=case, source="recipe", status="harvest error", error=repr(x), step_error=e["error"], **more)]
    names = {g["name"] for g in doc["features"]}
    while f["name"] in names: f["name"] = re.sub(r"\d+$", lambda m: str(int(m[0]) + 1), f["name"]) if f["name"][-1].isdigit() else f["name"] + " 2"
    json.dump({"commands": [{"command": "timeline.add", "params": {"feature": f}}]}, open(os.path.join(w, "add.json"), "w"))
    rc, _, err = cli("run", "add.json", "--in", "base.sc", "--save", slug(case + (f"-{len(skip) + 1}" if skip else ""), "", None), "--allow-errors", "--quiet", cwd=w)
    if rc != 0: return [dict(case=case, source="recipe", status="harvest error", error=f"add: {rc} {tail(err)}", step_error=e["error"], **more)]
    p = os.path.join(w, slug(case + (f"-{len(skip) + 1}" if skip else ""), "", None)); doc, st, info = read_sc(p)
    hits = [(g, s) for _, g, s in refused(doc, st) if g["id"] == f["id"]]
    if not hits: return [dict(case=case, source="recipe", status="refused as a command only", error=e["error"], **more)], order[k]
    return [record(case, "recipe", p, *hits[0], info, w, via="command refused", step_error=e["error"], **more)], order[k]

def slug(case, kind, fid=None):
    s = re.sub(r"[^A-Za-z0-9.]+", "-", case).strip("-")
    return s + (f"-{kind}{fid}" if fid else "") + ".sc"

def each(case, source, whole, hits, w, **more):
    """One file per refusal of a computed design, ending at the refused feature."""
    out = []
    for i, f, s in hits:
        cut, p = os.path.join(w, f"cut-{f['id']}.sc"), os.path.join(w, slug(case, f["type"], f["id"] if len(hits) > 1 else None))
        strip(whole, cut, i + 1)
        rc, _, err = cli("run", "--in", cut, "--save", p, "--allow-errors", "--quiet", cwd=w)
        d2 = read_sc(p) if rc == 0 else None
        h = [(g, t) for _, g, t in refused(d2[0], d2[1]) if g["id"] == f["id"]] if d2 else []
        if h: out.append(record(case, source, p, *h[0], d2[2], w, whole_error=s["error"], **more))
        else: out.append(dict(case=case, source=source, status="lost when cut short", feature=f["name"], error=s["error"], note=f"{rc} {tail(err)}", **more))
    return out

def fixture(src):
    case = os.path.splitext(os.path.basename(src))[0]
    w = os.path.join(A.work, "fixtures", case); shutil.rmtree(w, ignore_errors=True); os.makedirs(w)
    more = dict(origin=os.path.relpath(src, A.src))
    strip(src, os.path.join(w, "in.sc"))
    rc, _, err = cli("run", "--in", "in.sc", "--save", "all.sc", "--allow-errors", "--quiet", cwd=w)
    if rc == "timeout": return [dict(case=case, source="fixture", status="timeout", **more)]
    if rc != 0: return [dict(case=case, source="fixture", status="crash", error=f"{rc} {tail(err)}", **more)]
    doc, st, _ = read_sc(os.path.join(w, "all.sc"))
    hits = refused(doc, st)
    if not hits: return [dict(case=case, source="fixture", status="built", **more)]
    return each(case, "fixture", os.path.join(w, "all.sc"), hits, w, via="saved design", **more)

def has_blend(p):
    try: doc = json.loads(zipfile.ZipFile(p).read("document.json")) if zipfile.is_zipfile(p) else json.load(open(p))
    except Exception: return False
    return any(f.get("type") in ("fillet", "chamfer") for f in doc.get("features", []))

jobs = []
if A.source in ("", "recipes"):
    for f in sorted(glob.glob(os.path.join(A.src, "tests/kernel-cases/**/recipe.json"), recursive=True)):
        if any(c["command"] in BLENDS for c in json.load(open(f))["commands"]): jobs.append((recipe, os.path.dirname(f)))
if A.source in ("", "fixtures"):
    jobs += [(fixture, f) for f in sorted(glob.glob(os.path.join(A.src, "crates/engine/src/tests/fixtures/*.sc"))) if has_blend(f)]
jobs = [j for j in jobs if A.only in j[1]]
I, N = map(int, A.shard.split("/")); jobs = jobs[I::N]
os.makedirs(A.out, exist_ok=True)

def safe(j):
    try: return j[0](j[1])
    except Exception as x: return [dict(case=os.path.basename(j[1]), source=j[0].__name__, status="harvest error", error=repr(x))]

rows = []
with cf.ThreadPoolExecutor(A.jobs) as ex:
    for n, r in enumerate(ex.map(safe, jobs), 1):
        rows += r
        for x in r: print(f"[{n}/{len(jobs)}] {x['case']}: {x['status']}" + ("" if x.get("confirmed", True) else " (NOT CONFIRMED)"), flush=True)
json.dump(rows, open(os.path.join(A.work, f"rows-{I}of{N}.json"), "w"), indent=1)
