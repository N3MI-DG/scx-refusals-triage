"""emit.py OUT_DIR SHARD FINE.json...: one .sc per gap and reason, at the roundest refused size, with the size as a user parameter."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True; import gov
import sys, os, json, re, itertools, shutil, zipfile, subprocess; sys.dont_write_bytecode = True
from rebuild import CLI, CASES
from fine import tag
out, (I, N), files = sys.argv[1], map(int, sys.argv[2].split("/")), sys.argv[3:]
os.makedirs(out, exist_ok=True); W = out + f"/.w{I}"; os.makedirs(W, exist_ok=True)
def cli(*a): return gov.run([CLI, *a], capture_output=True, text=True, errors="replace", timeout=120, cwd=W)
def state(p):
    with zipfile.ZipFile(p) as z: return json.loads(z.read("document.json")), {f["id"]: f for f in json.loads(z.read("cache/model.json"))["model"]["features"]}, json.loads(z.read("cache/model.json")).get("build")
def gaps():
    for f in files:
        for l in json.load(open(f)):
            pts = [(x, r) for x, r in l["points"] if r["ok"] is not None]
            runs = [(k, list(g)) for k, g in itertools.groupby(pts, key=lambda t: t[1]["ok"])]
            for n, (ok, g) in enumerate(runs):
                if ok or n in (0, len(runs) - 1): continue
                lo, hi = runs[n - 1][1][-1][0], runs[n + 1][1][0][0]; seen = {}
                for x, r in g: seen.setdefault(tag(r), []).append((x, r))
                for t, v in seen.items():
                    x, r = min(v, key=lambda q: (len(repr(q[0])), abs(q[0] - (v[0][0] + v[-1][0]) / 2)))
                    yield dict(case=l["case"], size=l["size"], fixed=l["fixed"], below=lo, above=hi, first=g[0][0], last=g[-1][0], reason=t, reasons=list(seen), value=x, r=r)
def one(g):
    r, b = g["r"], g["r"].get("blend"); full = {**CASES[g["case"]][1], **g["fixed"]}
    row = {k: g[k] for k in ("case", "size", "fixed", "below", "first", "last", "above", "reason", "reasons", "value")}; row["error"] = r["error"]
    if r["kind"] != "refused" or not b: return dict(row, status="not a refused blend: " + r["kind"])
    fx = "-".join(str(v) for v in g["fixed"].values()); name = re.sub(r"[^A-Za-z0-9.]+", "-", f"{g['case']}-{g['size']}-{g['value']:g}-{fx}") + ("" if len(g["reasons"]) == 1 else "-" + re.sub(r"[^a-z]+", "-", g["reason"].split(":")[1])[:24].strip("-")) + ".sc"
    pre = r["before"] + [{"command": "parameters.add", "params": {"name": b["size"], "expression": f"{b['value']!r} mm", "unit": "mm"}}]
    swept_is_param = g["size"] in [c["params"].get("name") for c in pre if c["command"] == "parameters.add"]
    json.dump({"commands": pre}, open(W + "/base.json", "w")); c = cli("run", "base.json", "--save", "base.sc", "--quiet")
    if c.returncode: return dict(row, status="base failed", note=c.stderr[-300:])
    f = {"id": state(W + "/base.sc")[0]["next_id"], "name": "Refused " + b["kind"], "suppressed": False, "type": b["kind"], "edges": b["edges"]}
    f |= {"radius": b["size"], "overflow": "keep_edges", "turn": "auto"} if b["kind"] == "fillet" else {"distance": b["size"], "measure": "exact"}
    json.dump({"commands": [{"command": "timeline.add", "params": {"feature": f}}]}, open(W + "/add.json", "w"))
    p = f"{W}/{name}"; c = cli("run", "add.json", "--in", "base.sc", "--save", p, "--allow-errors", "--quiet")
    if c.returncode: return dict(row, status="add failed", note=c.stderr[-300:])
    d, st, build = state(p); s = st[f["id"]]
    if not s.get("errored"): return dict(row, status="builds in the file")
    others = [q["name"] for q in d["features"] if st[q["id"]].get("errored") and q["id"] != f["id"]]
    flip = {}
    for side in ("below", "above"):
        if not swept_is_param: flip[side] = "the swept dimension is not a parameter of this file"; continue
        # in the file itself, the size alone turned to its working neighbours
        q = W + "/flip.sc"; c = cli("run", "--in", p, "--param", f"{g['size']}={g[side]!r} mm", "--save", q, "--allow-errors", "--quiet")
        t = state(q)[1] if c.returncode == 0 else {}
        flip[side] = bool(t) and not any(x.get("errored") for x in t.values()) or next((x["error"][:160] for x in t.values() if x.get("errored")), c.stderr[-160:])
    shutil.move(p, f"{out}/{name}")
    return dict(row, status="refused", file=name, kind=b["kind"], refused_size=b["size"], edges=len(b["edges"]), code=s.get("error_code"), same_error=s["error"] == r["error"], file_error=s["error"], flip=flip, other_failures=others, build=build)
rows = [one(g) for g in list(gaps())[I::N]]
json.dump(rows, open(f"{out}/rows-{I}.json", "w"), indent=1); shutil.rmtree(W)
for r in rows: print(r["case"], r["size"], r["below"], "<", r["value"], "<", r["above"], r["status"], r.get("flip"), r.get("same_error"), r.get("other_failures"), r["fixed"])
