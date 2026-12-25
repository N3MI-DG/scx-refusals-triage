"""final.py LIBRARY GAP_DIR...: add the gap files to LIBRARY/gaps, with their working neighbours where the file's own size change cannot show them."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True; import gov
import sys, os, json, glob, re, shutil, hashlib, zipfile, csv, collections, subprocess, concurrent.futures as cf; sys.dont_write_bytecode = True
from rebuild import run, CLI
lib, dirs = sys.argv[1], sys.argv[2:]; G = lib + "/gaps"
if os.path.isdir(G):
    old = {os.path.join(G, x) for r in json.load(open(G + "/index.json")) for x in [r["file"], *r["neighbours"].values()]}
    for f in old: os.path.exists(f) and os.remove(f)
os.makedirs(G + "/works", exist_ok=True)
def label(e, code):
    if "unported" in e or "not built" in e or "is not intersected yet" in e: return "unsupported"
    if (code or {}).get("class") == "defect" or e.startswith("scx refuses the") or "the check refuses the result" in e: return "defect"
    return "geometry" if e.startswith(("too large:", "refused:", "invalid input:")) else "unlabelled"
def same(p):
    d = json.loads(zipfile.ZipFile(p).read("document.json")); d.pop("name", None); return hashlib.sha256(json.dumps(d, sort_keys=True).encode()).hexdigest()
bare = lambda e: re.sub(r" \(failing edge: .*?\)\)?$| \(failing edge: [^()]*(\([^()]*\))?[^()]*\)", "", e or "")   # the edge named is a note, not the reason
rows = [dict(r, dir=d) for d in dirs for f in sorted(glob.glob(d + "/rows-*.json")) for r in json.load(open(f))]
bad = [r for r in rows if r["status"] != "refused" or not (r["same_error"] or bare(r["file_error"]).startswith(bare(r["error"]))) or r["other_failures"]]; good = [r for r in rows if r not in bad]
seen, keep = {}, []
for r in good:
    h = same(f"{r['dir']}/{r['file']}")
    if h in seen: seen[h]["also"].append(r["fixed"]); continue
    r["also"] = []; seen[h] = r; keep.append(r)
def neighbours(r):
    out = {}
    for side in ("below", "above"):
        if r["flip"][side] is True: continue
        n = f"works/{r['file'][:-3]}-{side}-{r[side]:g}.sc"
        if os.path.exists(f"gaps-before2/{n}"): shutil.copyfile(f"gaps-before2/{n}", f"{G}/{n}"); out[side] = n; continue   # written by an earlier build of the library
        q = run(r["case"], {**r["fixed"], r["size"]: r[side]}); assert q["ok"], (r["file"], side, q["error"])
        n = f"works/{r['file'][:-3]}-{side}-{r[side]:g}.sc"; j = f"/tmp/claude-1000/s/713523965336/scratchpad/gaps/steps/n-{hashlib.md5(n.encode()).hexdigest()}.json"
        json.dump({"commands": q["cmds"]}, open(j, "w")); c = gov.run([CLI, "run", j, "--save", f"{G}/{n}", "--quiet"], capture_output=True, text=True); os.remove(j)
        assert c.returncode == 0, c.stderr[-300:]
        out[side] = n
    return out
with cf.ThreadPoolExecutor(6) as ex: N = list(ex.map(neighbours, keep))
idx = []
for r, n in zip(keep, N):
    shutil.copyfile(f"{r['dir']}/{r['file']}", f"{G}/{r['file']}"); c = r["code"] or {}
    idx.append(dict(file=r["file"], case=r["case"], kind=r["kind"], swept=r["size"], refused_at=r["value"], works_below=r["below"], first_refused=r["first"], last_refused=r["last"], works_above=r["above"],
        label=label(r["error"], c), refused_feature_size=r["refused_size"], size_change_shows_it="yes" if not n else "no: " + " and ".join(n), neighbours=n, scx_operation=c.get("operation") or (re.findall(r"\(([a-z]+_[a-z_]+)\)", r["error"]) or [""])[0],
        reasons_in_gap=r["reasons"], error=r["error"], fixed=r["fixed"], also=r["also"]))
idx.sort(key=lambda r: (r["case"], r["swept"], r["works_below"], r["refused_at"]))
json.dump(idx, open(G + "/index.json", "w"), indent=1)
with open(G + "/index.csv", "w", newline="") as g:
    w = csv.DictWriter(g, list(idx[0])); w.writeheader()
    for r in idx: w.writerow({k: json.dumps(v) if isinstance(v, (dict, list)) else v for k, v in r.items()})
print(len(rows), "rows,", len(idx), "files,", len(good) - len(keep), "duplicates,", sum(map(len, N)), "neighbour files"); print("gaps", len({(r["case"], r["swept"], r["works_below"], r["works_above"], json.dumps(r["fixed"])) for r in idx}))
for r in bad: print("LEFT OUT", r["case"], r["size"], r["value"], r["status"], r.get("other_failures"), (r["error"] or "")[:100])
print(collections.Counter(r["label"] for r in idx), collections.Counter((r["case"], r["kind"]) for r in idx), collections.Counter(r["scx_operation"] for r in idx))
