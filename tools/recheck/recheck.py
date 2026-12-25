#!/usr/bin/env python3
"""Run every triaged file again on a solidcraft-cli and record the result as runs/<build>/.

usage: recheck.py CLI [--repo DIR] [--work DIR] [--jobs N]

For each file in triage.csv and silent/: the saved model is removed and the design computed from nothing.
A file whose refused feature now builds is checked further: one closed body, the proving crossing check
(diagnostics.validation with prove), and its volume against the sizes that built before (gaps only).
Every size gaps/index.json records as building is run too, so a size that stops building shows up.
Writes runs/<build>/run.json, files.csv, neighbours.csv and known.json; then run report.py.
"""
import argparse, concurrent.futures as cf, csv, datetime, hashlib, json, os, subprocess, tempfile, zipfile

ap = argparse.ArgumentParser()
ap.add_argument("cli")
ap.add_argument("--repo", default=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")))
ap.add_argument("--work", default=os.path.join(tempfile.gettempdir(), "scx-recheck"))
ap.add_argument("--jobs", type=int, default=6)
ap.add_argument("--timeout", type=int, default=600)
ap.add_argument("--neighbours-only", metavar="RUN", help="run only the working sizes again, into runs/RUN/neighbours.csv")
A = ap.parse_args()
A.cli, A.repo, A.work = (os.path.abspath(p) for p in (A.cli, A.repo, A.work))
os.makedirs(A.work, exist_ok=True)
VAL = os.path.join(A.work, "validate.json")
json.dump({"commands": [{"command": "diagnostics.validation", "params": {"prove": True}}]}, open(VAL, "w"))
GAPS = {"gaps/" + g["file"]: g for g in json.load(open(os.path.join(A.repo, "gaps", "index.json")))}


def cli(args, cwd=None, timeout=None):
    try:
        r = subprocess.run([A.cli, *args], cwd=cwd, capture_output=True, text=True, errors="replace", timeout=timeout or A.timeout)
        return r.returncode, r.stderr
    except subprocess.TimeoutExpired:
        return "timeout", ""


def read_sc(path):
    with zipfile.ZipFile(path) as z:
        doc = json.loads(z.read("document.json"))
        m = json.loads(z.read("cache/model.json")) if "cache/model.json" in z.namelist() else {}
    return doc, {f["id"]: f for f in m.get("model", {}).get("features", [])}, m


def strip(src, dst):
    with zipfile.ZipFile(src) as z, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as o:
        for n in z.namelist():
            if not n.startswith("cache/"):
                o.writestr(n, z.read(n))


def evaluate(path, cwd, params=()):
    out = os.path.join(cwd, "ev-" + hashlib.md5((path + repr(params)).encode()).hexdigest()[:10] + ".json")
    if os.path.exists(out): os.remove(out)
    args = ["eval", path, "--json-out", out, "--allow-errors", "--quiet"]
    for p in params: args += ["--param", p]
    rc, err = cli(args, cwd)
    if rc == "timeout": return dict(state="timeout")
    if not os.path.exists(out): return dict(state="crash", note=err.strip()[-200:])
    d = json.load(open(out))
    bad = [(f["name"], f["error"]) for f in d.get("timeline", []) if f.get("error")]
    b = d.get("bodies", [])
    return dict(state="refused" if bad else "builds", errors=bad, volume=d.get("total", {}).get("volume_mm3"),
                faces=d.get("total", {}).get("faces"), bodies=len(b), closed=all(x.get("closed") for x in b),
                params={q["name"] for q in d.get("params", [])})


def crossing(path, cwd):
    out = os.path.join(cwd, "val.json")
    if os.path.exists(out): os.remove(out)
    rc, err = cli(["run", VAL, "--in", path, "--results", "--quiet", "--allow-errors", "--json-out", out], cwd, 300)
    if rc == "timeout": return "timeout"
    if not os.path.exists(out): return "crash"
    R = json.load(open(out))
    if isinstance(R, dict) and R.get("error"):
        return "undecided" if "could not be decided" in R["error"]["error"] else "error"
    r = (R if isinstance(R, list) else R["results"])[-1]
    return "crosses" if r.get("crossings") else "clear"


def size_param(g, params):
    return g["swept"] if g["swept"] in params else ("gap_size" if "gap_size" in params else None)


def one(rel):
    src = os.path.join(A.repo, rel)
    w = os.path.join(A.work, rel.replace("/", "__")[:-3]); os.makedirs(w, exist_ok=True)
    old_doc, old_st, _ = read_sc(src)
    blends = [f["id"] for f in old_doc["features"] if f["type"] in ("fillet", "chamfer")]
    errored = [i for i in blends if old_st.get(i, {}).get("errored")]
    target = errored[-1] if errored else (blends or [None])[-1]
    strip(src, os.path.join(w, "in.sc"))
    row = dict(file=rel, feature=next((f["name"] for f in old_doc["features"] if f["id"] == target), ""))
    rc, err = cli(["run", "--in", "in.sc", "--save", "out.sc", "--allow-errors", "--quiet"], w)
    if rc == "timeout" or not os.path.exists(os.path.join(w, "out.sc")):
        row.update(status="timeout" if rc == "timeout" else "crash", message=err.strip()[-300:])
        return row
    doc, st, m = read_sc(os.path.join(w, "out.sc"))
    s = st.get(target, {})
    row.update(status="refused" if s.get("errored") else "builds", message=s.get("error") or "",
               build=m.get("build", ""), app=m.get("app", ""))
    if row["status"] == "builds":
        e = evaluate("out.sc", w)
        row.update(volume=e.get("volume"), closed=e.get("closed"), bodies=e.get("bodies"), crossing=crossing("out.sc", w))
        g = GAPS.get(rel)
        if g:
            name = size_param(g, e.get("params", set()))
            for side in ("below", "above"):
                size, nb = g.get("works_" + side), (g.get("neighbours") or {}).get(side)
                n = evaluate(os.path.join(A.repo, "gaps", nb), w) if nb else \
                    evaluate("in.sc", w, [f"{name}={size} mm"]) if name and size is not None else {}
                row[side + "_volume"] = n.get("volume") if n.get("state") == "builds" else None
            lo, hi = row.get("below_volume"), row.get("above_volume")
            if lo is not None and hi is not None and row["volume"] is not None:
                row["volume_between"] = min(lo, hi) - 1e-3 <= row["volume"] <= max(lo, hi) + 1e-3
    return row


def neighbour(job):
    rel, side, size = job
    g = GAPS[rel]; nb = (g.get("neighbours") or {}).get(side)
    w = os.path.join(A.work, "nb", rel.replace("/", "__")[:-3], side); os.makedirs(w, exist_ok=True)
    if nb:
        r, via = evaluate(os.path.join(A.repo, "gaps", nb), w), "works/" + os.path.basename(nb)
    else:
        strip(os.path.join(A.repo, rel), os.path.join(w, "in.sc"))
        name = size_param(g, evaluate("in.sc", w).get("params", set()))
        r, via = (evaluate("in.sc", w, [f"{name}={size} mm"]), f"{name}={size} mm") if name else (dict(state="no size parameter"), "")
    return dict(file=rel, side=side, size=size, via=via, status=r["state"], volume=r.get("volume"),
                message=r["errors"][0][1] if r.get("errors") else r.get("note", ""))


def known(w):
    """The two results the first triage found wrong although they build."""
    out = {}
    p = os.path.join(A.repo, "gaps", "fillet-pin-on-low-step-0.69.0-Fillet1-0.3.sc"); strip(p, os.path.join(w, "pin.sc"))
    e = evaluate("pin.sc", w, ["gap_size=0.5 mm"])
    out["pin-on-low-step at 0.5 mm"] = dict(status=e["state"], volume=e.get("volume"), true_volume=4020.0391,
                                            wrong=e["state"] == "builds" and abs((e.get("volume") or 0) - 4020.0391) > 1e-3)
    p = os.path.join(A.repo, "gaps", "round-both-pieces-0.69.0-Rd-1.3.sc"); strip(p, os.path.join(w, "rb.sc"))
    e = evaluate("rb.sc", w, ["gap_size=1.7609375 mm"])
    out["round-both-pieces at 1.7609 mm"] = dict(status=e["state"], volume=e.get("volume"), faces=e.get("faces"),
                                                 wrong_body_volume=35924.75037,
                                                 wrong=e["state"] == "builds" and abs((e.get("volume") or 0) - 35924.75037) < 1e-2)
    return out


if A.neighbours_only:
    files = []
else:
    files = [r["file"] for r in csv.DictReader(open(os.path.join(A.repo, "triage.csv"), encoding="utf-8"))]
    files += ["silent/" + n for n in sorted(os.listdir(os.path.join(A.repo, "silent"))) if n.endswith(".sc")]
rows = []
with cf.ThreadPoolExecutor(A.jobs) as ex:
    for n, r in enumerate(ex.map(one, files), 1):
        rows.append(r); print(f"[{n}/{len(files)}] {r['status']:8} {r['file']}", flush=True)
nbjobs = [(rel, side, g["works_" + side]) for rel, g in GAPS.items() for side in ("below", "above") if g.get("works_" + side) is not None]
nbs = []
with cf.ThreadPoolExecutor(A.jobs) as ex:
    for n, r in enumerate(ex.map(neighbour, nbjobs), 1):
        nbs.append(r)
        if r["status"] != "builds": print(f"[neighbour {n}/{len(nbjobs)}] {r['status']} {r['file']} {r['side']} {r['size']}", flush=True)
if A.neighbours_only:
    d = os.path.join(A.repo, "runs", A.neighbours_only)
    with open(os.path.join(d, "neighbours.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, ["file", "side", "size", "via", "status", "volume", "message"]); w.writeheader()
        w.writerows(sorted(nbs, key=lambda r: (r["file"], r["side"])))
    raise SystemExit(f"wrote {d}/neighbours.csv")
kn = known(A.work)

build = next((r["build"] for r in rows if r.get("build")), "unknown")
app = next((r["app"] for r in rows if r.get("app")), "")
d = os.path.join(A.repo, "runs", build.split("/")[0][:10]); os.makedirs(d, exist_ok=True)
json.dump(dict(build=build, app=app, cli=os.path.basename(os.path.dirname(A.cli)), recorded=datetime.datetime.now().isoformat(timespec="minutes")),
          open(os.path.join(d, "run.json"), "w"), indent=1)
cols = ["file", "feature", "status", "message", "volume", "closed", "bodies", "crossing", "below_volume", "above_volume", "volume_between"]
with open(os.path.join(d, "files.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, cols, extrasaction="ignore"); w.writeheader(); w.writerows(sorted(rows, key=lambda r: r["file"]))
with open(os.path.join(d, "neighbours.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, ["file", "side", "size", "via", "status", "volume", "message"]); w.writeheader()
    w.writerows(sorted(nbs, key=lambda r: (r["file"], r["side"])))
json.dump(kn, open(os.path.join(d, "known.json"), "w"), indent=1)
print("wrote", d)
