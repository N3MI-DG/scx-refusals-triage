#!/usr/bin/env python3
"""Gather harvest.py's results into the library: one .sc per refusal, index.csv, index.json, not-refused.csv.

usage: assemble.py WORK_DIR LIBRARY_DIR     (LIBRARY_DIR must not hold anything this script did not write)
"""
import collections, csv, glob, hashlib, json, os, re, shutil, sys, zipfile
work, lib = map(os.path.abspath, sys.argv[1:3])
rows = [r for f in sorted(glob.glob(os.path.join(work, "rows-*.json"))) for r in json.load(open(f))]

def label(r):
    """By the words SolidCraft gives each kind of scx refusal (crates/kernel/src/scx/ops/blend), then by the saved class."""
    e, c = r["error"], (r.get("code") or {}).get("class")
    if e.startswith("unported") or "unsupported:" in e or "is built for a constant-radius fillet" in e or c == "port_failure": return "unsupported"
    if c == "defect" or e.startswith("scx refuses the"): return "defect"
    if e.startswith(("too large:", "refused:", "invalid input:")) or c == "refusal": return "geometry"
    return "unlabelled"

def fits(e):
    for p in (r"the largest \S+(?: \S+)? that fits is ([\d.]+) mm", r"builds at a \S+(?: \S+)? of ([\d.]+) mm", r"largest that fits is ([\d.]+) times"):
        m = re.search(p, e)
        if m: return m[1] + (" x sizes given" if "times" in p else " mm")
    return ""

def setback(e):
    m = re.search(r"setback (must be more than|of at least) ([\d.]+) mm", e)
    return f"{'over' if m[1].startswith('must') else 'at least'} {m[2]} mm" if m else ""

def same(path):   # the design without what only names it
    with zipfile.ZipFile(path) as z:
        d = json.loads(z.read("document.json"))
        blobs = sorted((n, z.getinfo(n).CRC) for n in z.namelist() if n.startswith("blobs/"))
    d.pop("name", None)
    return hashlib.sha256(json.dumps([d, blobs], sort_keys=True).encode()).hexdigest()

keep, rest, seen = [], [], {}
for r in rows:
    if r["status"] != "refused": rest.append(r); continue
    # A pick that finds no edge is refused before the kernel is asked: not a refused blend.
    if "no longer exists as it was picked" in r["error"]:
        r["status"] = "bad pick, kernel not asked"; rest.append(r); continue
    if not r["confirmed"]: r["status"] = "refusal did not come back the same"; rest.append(r); continue
    h = same(r["path"])
    if h in seen: seen[h]["also"].append(r["case"]); r["status"] = f"same design as {seen[h]['case']}"; rest.append(r); continue
    r["also"] = []; seen[h] = r; keep.append(r)

mark = os.path.join(lib, "index.json")
if os.path.isdir(lib) and os.listdir(lib) and not os.path.exists(mark): sys.exit(f"{lib} holds files this script did not write")
if os.path.exists(mark):
    for r in json.load(open(mark)): 
        p = os.path.join(lib, r["file"])
        if os.path.exists(p): os.remove(p)
os.makedirs(lib, exist_ok=True)
out = []
for r in sorted(keep, key=lambda r: (label(r), r["case"], r["feature_id"])):
    f = os.path.join(label(r), os.path.basename(r["path"])); dst = os.path.join(lib, f)
    assert f not in {o["file"] for o in out}, f
    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copyfile(r["path"], dst)
    sp, c = r["spec"], r["code"] or {}
    out.append(dict(file=f, label=label(r), kind=r["kind"], feature=r["feature"], size=sp.get("radius") or sp.get("distance"),
        size2=sp.get("distance2") or sp.get("angle") or (sp.get("style") or {}).get("radius2") or "", edges=len(sp["edges"]), largest_that_fits=fits(r["error"]), setback_needed=setback(r["error"]),
        error=r["error"], scx_row=c.get("row") or "", scx_operation=c.get("operation") or "", scx_class=c.get("class") or "", scx_kind=c.get("kind", ""),
        expected=r.get("expected") or "", should_build="yes" if r.get("expected") == "solid" else "", source=r["source"], case=r["case"], also=r["also"], what=r.get("what") or "", issues=r.get("issues") or [],
        other_failures=r["other_failures"], refused_blends_left_out_before=r.get("left_out_before", 0), rest_of_recipe=r.get("rest_of_recipe", ""), spec=sp, build=r["info"]))
json.dump(out, open(mark, "w"), indent=1)
cols = [k for k in out[0] if k not in ("spec", "build")] if out else ["file"]
with open(os.path.join(lib, "index.csv"), "w", newline="") as g:
    w = csv.DictWriter(g, cols, extrasaction="ignore"); w.writeheader()
    for o in out: w.writerow({k: "; ".join(v) if isinstance(v, list) else v for k, v in o.items()})
with open(os.path.join(lib, "not-in-library.csv"), "w", newline="") as g:
    w = csv.writer(g); w.writerow(["source", "case", "status", "detail"])
    for r in rest: w.writerow([r["source"], r["case"], r["status"], (r.get("error") or r.get("note") or "")[:400]])
n = collections.Counter(o["label"] for o in out)
open(os.path.join(lib, "README.md"), "w").write(f"""# Fillets and chamfers scx refuses

{len(out)} SolidCraft designs, one per refused fillet or chamfer. The refused feature is the last in the timeline, kept as a failed feature.

Kernel build: SolidCraft `{out[0]["build"]["build"].split("/")[0][:10]}`, scx `5b4f230ebd` (release scx-prototype-g1236-c89d3e60fb).
Open the files with that build. Another build may recompute them with another kernel or a newer scx, and may not refuse them.

| Folder | Files | Meaning |
|---|---|---|
| `geometry/` | {n["geometry"]} | scx says the size, pick or setback cannot work on this shape |
| `unsupported/` | {n["unsupported"]} | not implemented yet, in scx or in how SolidCraft uses it |
| `defect/` | {n["defect"]} | scx failed on its own terms: a bug, not a refusal it chose |

- `index.csv`, `index.json`: size, message, scx operation and row, source case. `should_build` is yes where the source test expects a solid.
  The folder is scx's own claim: a `geometry` file with `should_build` yes is one its test disagrees with.
- `not-in-library.csv`: every other case tried, and why it is not here.
- `tools/`: `harvest.py` runs the cases on a solidcraft-cli, `assemble.py` writes this folder.

Sources: SolidCraft's kernel test recipes and saved test designs that hold a fillet or chamfer.
""")
print("library", len(out), dict(collections.Counter((o["label"], o["kind"]) for o in out)))
print("expected outcome of the recipes kept", dict(collections.Counter(o["expected"] for o in out)))
print("left out", dict(collections.Counter(re.sub(r"^same design as.*", "same design", r["status"]) for r in rest)))
