"""remit.py OUT_DIR SHARD SWEEP.json...: one .sc per gap and reason found by rsweep.py: the design up to the refused blend, its size the parameter gap_size."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True; import gov
import sys, os, json, re, shutil; sys.dont_write_bytecode = True
import rsweep; from rsweep import gaps, why, cut, CLI
import subprocess, zipfile
out, (I, N), files = sys.argv[1], map(int, sys.argv[2].split("/")), sys.argv[3:]; out = os.path.abspath(out); W = f"{out}/.w{I}"; os.makedirs(W, exist_ok=True)
def cli(*a): return gov.run([CLI, *a], capture_output=True, text=True, errors="replace", timeout=300, cwd=W)
def state(p):
    with zipfile.ZipFile(p) as z: m = json.loads(z.read("cache/model.json")); return json.loads(z.read("document.json")), {f["id"]: f for f in m["model"]["features"]}, m.get("build")
def bare(src, dst): cut(src, dst, None)
todo = []
for f in files:
    for r in json.load(open(f)):
        res = {x: q for x, q in r["points"]}
        for lo, g, hi in gaps(res):
            seen = {}
            for x in g: seen.setdefault(why(res[x]), []).append(x)
            for t, v in seen.items(): todo.append((r, res, lo, g, hi, t, list(seen), min(v, key=lambda x: (len(repr(x)), abs(x - (v[0] + v[-1]) / 2)))))
def one(t):
    r, res, lo, g, hi, reason, reasons, x = t; err = res[x]["error"]
    row = dict(case=r["case"], size=r["key"], fixed=dict(design=r["case"], feature=r["name"], drawn=r["value"]), below=lo, first=g[0], last=g[-1], above=hi, reason=reason, reasons=reasons, value=x, error=err)
    cut(r["file"], W + "/cut.sc", r["index"] + 1); st = r["start"]
    json.dump({"commands": [{"command": "parameters.add", "params": {"name": "gap_size", "expression": f"{st!r} mm", "unit": "mm"}}, {"command": "timeline.edit", "params": {"feature": r["feature"], "set": {r["key"]: "gap_size"}}}]}, open(W + "/p.json", "w"))
    c = cli("run", "p.json", "--in", "cut.sc", "--save", "works.sc", "--allow-errors", "--quiet")
    if c.returncode: return dict(row, status="base failed", note=c.stderr[-300:])
    bare(W + "/works.sc", W + "/bare.sc")
    def at(v, q):   # computed from nothing at that size
        c = cli("run", "--in", "bare.sc", "--param", f"gap_size={v!r} mm", "--save", q, "--allow-errors", "--quiet"); return state(W + "/" + q) if c.returncode == 0 else (None, {}, c.stderr[-200:])
    name = re.sub(r"[^A-Za-z0-9.]+", "-", f"{r['case']}-{r['name']}-{x:g}") + ("" if len(reasons) == 1 else "-" + re.sub(r"[^a-z]+", "-", reason.split(":")[1])[:24].strip("-")) + ".sc"
    d, s, b = at(x, "r.sc")
    if not s: return dict(row, status="save failed", note=b)
    me = s[r["feature"]]
    if not me.get("errored"): return dict(row, status="builds in the file")
    flip = {}
    for side, v in (("below", lo), ("above", hi)):
        q = at(v, "flip.sc")[1]; flip[side] = bool(q) and not any(z.get("errored") for z in q.values()) or next((z["error"][:160] for z in q.values() if z.get("errored")), "not saved")
    shutil.move(W + "/r.sc", f"{out}/{name}")
    return dict(row, status="refused", file=name, kind=r["kind"], refused_size="gap_size", edges=len(d["features"][r["index"]].get("edges", [])), code=me.get("error_code"), same_error=me["error"] == err, file_error=me["error"], flip=flip,
                other_failures=[q["name"] for q in d["features"] if s[q["id"]].get("errored") and q["id"] != r["feature"]], build=b)
rows = [one(t) for t in todo[I::N]]; json.dump(rows, open(f"{out}/rows-{I}.json", "w"), indent=1); shutil.rmtree(W)
for r in rows: print(r["case"][:60], r["fixed"]["feature"], r["below"], "<", r["value"], "<", r["above"], r["status"], r.get("flip"), r.get("same_error"), r.get("other_failures"), r.get("note", ""))
