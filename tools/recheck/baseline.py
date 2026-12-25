#!/usr/bin/env python3
"""Write runs/c89d3e60fb/ from the first triage's own records, so report.py can compare later runs with it.

usage: baseline.py [--repo DIR]

Every triaged file was refused (triage.csv; the message is the one the file saved), every size gaps/index.json lists as building built,
the silent designs built with crossing faces (silent/index.csv), and the two known wrong results
were measured in gaps/README.md and tools/triage/evidence.
"""
import argparse, csv, json, os, zipfile

ap = argparse.ArgumentParser()
ap.add_argument("--repo", default=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")))
A = ap.parse_args()
d = os.path.join(A.repo, "runs", "c89d3e60fb"); os.makedirs(d, exist_ok=True)
json.dump(dict(build="c89d3e60fbb13c3b14aa022ebbf3b6d4b8a6802c/x86_64-linux", app="0.69.0",
               cli="scx-prototype-g1236-c89d3e60fb", recorded="2026-12-25T09:16", note="the first triage"),
          open(os.path.join(d, "run.json"), "w"), indent=1)


def saved_error(rel):
    """The message of the refused feature as the file itself saved it: the last failed fillet or chamfer."""
    with zipfile.ZipFile(os.path.join(A.repo, rel)) as z:
        doc, m = json.loads(z.read("document.json")), json.loads(z.read("cache/model.json"))
    st = {f["id"]: f for f in m["model"]["features"]}
    bad = [st[f["id"]] for f in doc["features"] if f["type"] in ("fillet", "chamfer") and st.get(f["id"], {}).get("errored")]
    return bad[-1]["error"]


rows = [dict(file=r["file"], status="refused", message=saved_error(r["file"]))
        for r in csv.DictReader(open(os.path.join(A.repo, "triage.csv"), encoding="utf-8"))]
for r in csv.DictReader(open(os.path.join(A.repo, "silent", "index.csv"), encoding="utf-8")):
    rows.append(dict(file="silent/" + r["file"], status="builds", volume=r["volume_mm3"], closed=True, bodies=1, crossing="crosses"))
cols = ["file", "feature", "status", "message", "volume", "closed", "bodies", "crossing", "below_volume", "above_volume", "volume_between"]
with open(os.path.join(d, "files.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, cols); w.writeheader(); w.writerows(sorted(rows, key=lambda r: r["file"]))
nbs = []
for g in json.load(open(os.path.join(A.repo, "gaps", "index.json"))):
    for side in ("below", "above"):
        if g.get("works_" + side) is not None:
            nb = (g.get("neighbours") or {}).get(side)
            nbs.append(dict(file="gaps/" + g["file"], side=side, size=g["works_" + side], via=nb or "", status="builds"))
with open(os.path.join(d, "neighbours.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, ["file", "side", "size", "via", "status", "volume", "message"]); w.writeheader()
    w.writerows(sorted(nbs, key=lambda r: (r["file"], r["side"])))
json.dump({"pin-on-low-step at 0.5 mm": dict(status="builds", volume=4019.9435, true_volume=4020.0391, wrong=True),
           "round-both-pieces at 1.7609 mm": dict(status="builds", volume=35924.75037, faces=8, wrong_body_volume=35924.75037, wrong=True)},
          open(os.path.join(d, "known.json"), "w"), indent=1)
print("wrote", d)
