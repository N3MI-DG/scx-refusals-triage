#!/usr/bin/env python3
"""Rewrite the part of README.md between its report markers from the two latest runs in runs/.

usage: report.py [--repo DIR] [--current BUILD] [--previous BUILD]

BUILD is a folder name in runs/. By default the latest run (run.json "recorded") and the one before it.
"""
import argparse, collections, csv, json, os, re

ap = argparse.ArgumentParser()
ap.add_argument("--repo", default=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")))
ap.add_argument("--current")
ap.add_argument("--previous")
A = ap.parse_args()
RUNS = os.path.join(A.repo, "runs")
START, END = "<!-- report:start -->", "<!-- report:end -->"
VERDICTS = ("Genuine", "Wrong refusal", "Not built yet", "Unclear")


def load(name):
    d = os.path.join(RUNS, name)
    info = json.load(open(os.path.join(d, "run.json")))
    files = {r["file"]: r for r in csv.DictReader(open(os.path.join(d, "files.csv"), encoding="utf-8"))}
    nbs = {(r["file"], r["side"]): r for r in csv.DictReader(open(os.path.join(d, "neighbours.csv"), encoding="utf-8"))}
    known = json.load(open(os.path.join(d, "known.json")))
    return dict(name=name, info=info, files=files, nbs=nbs, known=known)


runs = sorted(os.listdir(RUNS), key=lambda n: json.load(open(os.path.join(RUNS, n, "run.json"))).get("recorded", ""))
cur = load(A.current or runs[-1])
prev = load(A.previous) if A.previous else (load(runs[runs.index(cur["name"]) - 1]) if runs.index(cur["name"]) > 0 else None)
T = {r["file"]: r for r in csv.DictReader(open(os.path.join(A.repo, "triage.csv"), encoding="utf-8"))}
shape = lambda f: T[f]["details"].split("#")[0].replace("triage/", "").replace(".md", "")


def checked(r):
    """'builds' alone when every check passed, else what failed."""
    if r["status"] != "builds": return r["status"]
    bad = []
    if r.get("closed") not in ("True", True): bad.append("not closed")
    if r.get("bodies") not in ("1", 1): bad.append(f"{r.get('bodies')} bodies")
    if r.get("crossing") not in ("clear", ""): bad.append(f"crossing check: {r.get('crossing')}")
    if r.get("volume_between") == "False": bad.append("volume outside its neighbours'")
    return "builds" + (" (" + ", ".join(bad) + ")" if bad else "")


def short(m, n=160):
    m = re.sub(r"\s+", " ", m or "").replace("|", "/")
    return m if len(m) <= n else m[:n - 1] + "…"


def build_label(run): return f"`{run['name']}` ({run['info'].get('app', '')}, {run['info'].get('cli', '')})"


L = []
F = cur["files"]
st = lambda f: F[f]["status"] if f in F else "missing"
L.append(f"## Current state\n\nBuild {build_label(cur)}, run {cur['info'].get('recorded', '')}. "
         f"Every file was computed again from nothing, with its saved model removed.\n")
c = collections.Counter((T[f]["verdict"], st(f)) for f in T)
L.append("| Verdict | Files | Now build | Still refused |\n|---|---|---|---|")
for v in VERDICTS:
    b, n = c[(v, "builds")], sum(c[(v, s)] for s in ("refused", "timeout", "crash", "missing"))
    L.append(f"| {v} | {b + n} | {b} | {n} |")
nb = sum(1 for f in T if st(f) == "builds")
L.append(f"| **All** | **{len(T)}** | **{nb}** | **{len(T) - nb}** |\n")
fails = [f for f in T if st(f) == "builds" and checked(F[f]) != "builds"]
L.append(f"A file that builds is checked: one closed body, the proving crossing check clear, and for a gap its volume between "
         f"those of the two sizes that built before. {nb - len(fails)} of {nb} pass" + (f"; {len(fails)} do not (below)." if fails else ".") + "\n")
out = [f for f in T if st(f) != "builds" and T[f]["verdict"] in ("Wrong refusal", "Not built yet")]
L.append(f"**Outstanding: {len(out)} files**: {sum(T[f]['verdict'] == 'Wrong refusal' for f in out)} wrong refusals and "
         f"{sum(T[f]['verdict'] == 'Not built yet' for f in out)} not built yet.\n")

L.append("### Outstanding by root cause\n\nGenuine refusals are left out.\n\n| Root cause | Still refused | Wrong refusal | Not built yet | Now build |\n|---|---|---|---|---|")
rc = collections.defaultdict(collections.Counter)
for f, t in T.items():
    if t["verdict"] == "Genuine": continue
    s = "builds" if st(f) == "builds" else "refused"; rc[t["root_cause"]][s] += 1
    if s == "refused": rc[t["root_cause"]][t["verdict"]] += 1
for k, v in sorted(rc.items(), key=lambda kv: (-kv[1]["refused"], -kv[1]["builds"], kv[0])):
    L.append(f"| {k} | {v['refused']} | {v['Wrong refusal']} | {v['Not built yet']} | {v['builds']} |")

L.append("\n### By shape\n\n| Entries | Files | Now build | Still refused |\n|---|---|---|---|")
g = collections.defaultdict(collections.Counter)
for f in T: g[shape(f)]["builds" if st(f) == "builds" else "refused"] += 1
for k, v in g.items(): L.append(f"| [{k}](triage/{k}.md) | {v['builds'] + v['refused']} | {v['builds']} | {v['refused']} |")

N = cur["nbs"]; bad_nb = [r for r in N.values() if r["status"] != "builds"]
L.append(f"\n### Sizes that built in the first triage\n\n{len(N) - len(bad_nb)} of the {len(N)} sizes `gaps/index.json` records as building still build.")
if bad_nb:
    L[-1] += " These do not:\n\n| Gap | Side | Size | Run as | Now |\n|---|---|---|---|---|"
    for r in sorted(bad_nb, key=lambda r: (r["file"], r["side"])):
        L.append(f"| `{r['file'].split('/')[-1]}` | {r['side']} | {r['size']} | `{r['via'].split('/')[-1]}` | {r['status']}: {short(r['message'], 140)} |")
L.append("\n### Wrong results with no warning\n")
for f in sorted(x for x in F if x.startswith("silent/")):
    L.append(f"- `{f}`: {checked(F[f])}" + (", still wrong" if F[f].get("crossing") == "crosses" else ""))
for k, v in cur["known"].items():
    vol = f"{v['volume']:.4f} mm³" if isinstance(v.get("volume"), (int, float)) else v.get("status")
    L.append(f"- {k}: {v['status']}, {vol}" + (", still wrong" if v.get("wrong") else ", no longer the wrong result"))
for f in fails: L.append(f"- `{f}`: {checked(F[f])}")

if prev:
    P = prev["files"]; pst = lambda f: P[f]["status"] if f in P else "missing"
    L.append(f"\n## Differences from the previous run\n\n{build_label(prev)} → {build_label(cur)}.\n")
    changed = [f for f in T if pst(f) != st(f)]
    msg = [f for f in T if pst(f) == st(f) == "refused" and P[f]["message"] != F[f]["message"]]
    loc = lambda m: re.sub(r" \(failing edge: pick #\d+/\d+ at \([^)]*\)\)", "", m or "")
    only_loc = [f for f in msg if loc(P[f]["message"]) == loc(F[f]["message"])]
    PN = prev["nbs"]; nbch = [k for k in N if PN.get(k, {}).get("status") != N[k]["status"]]
    up, down = sum(st(f) == "builds" for f in changed), sum(st(f) != "builds" for f in changed)
    sil = [f for f in F if f.startswith("silent/") and (P.get(f, {}).get("crossing") != F[f].get("crossing") or pst(f) != st(f))]
    L.append("| Change | Count |\n|---|---|")
    L.append(f"| Refused before, builds now | {up} |\n| Built before, refused now | {down} |")
    L.append(f"| Still refused, message changed | {len(msg)} ({len(only_loc)} only gained a failing-edge location) |")
    L.append(f"| Working gap neighbours that changed | {len(nbch)} |\n| Silent designs that changed | {len(sil)} |")
    kch = [k for k in cur["known"] if prev["known"].get(k, {}).get("wrong") != cur["known"][k].get("wrong")]
    L.append(f"| Known wrong results that changed | {len(kch)} |\n")
    if changed:
        L.append("### By root cause\n\n| Root cause | Verdict | Now build | Refused now |\n|---|---|---|---|")
        by = collections.Counter((T[f]["root_cause"], T[f]["verdict"], st(f) == "builds") for f in changed)
        keys = sorted({(a, b) for a, b, _ in by}, key=lambda k: (-(by[(k[0], k[1], True)] + by[(k[0], k[1], False)]), k))
        for a, b in keys: L.append(f"| {a} | {b} | {by[(a, b, True)]} | {by[(a, b, False)]} |")
        L.append(f"\n<details><summary>Every file whose outcome changed ({len(changed)})</summary>\n\n| File | Verdict | Root cause | Before | Now |\n|---|---|---|---|---|")
        for f in sorted(changed):
            L.append(f"| [{f.split('/')[-1]}]({f}) | {T[f]['verdict']} | {T[f]['root_cause']} | {pst(f)} | {checked(F[f])} |")
        L.append("\n</details>\n")
    if nbch:
        L.append(f"### Working gap neighbours that changed\n\n| Gap | Side | Size | Before | Now |\n|---|---|---|---|---|")
        for k in sorted(nbch):
            L.append(f"| `{k[0].split('/')[-1]}` | {k[1]} | {N[k]['size']} | {PN.get(k, {}).get('status', 'not run')} | {N[k]['status']}: {short(N[k]['message'], 120)} |")
        L.append("")
    moved = [f for f in msg if f not in only_loc]
    if moved:
        L.append(f"<details><summary>Still refused with a new message ({len(moved)}, not counting {len(only_loc)} that only gained a location)</summary>\n\n| File | Before | Now |\n|---|---|---|")
        for f in sorted(moved):
            L.append(f"| [{f.split('/')[-1]}]({f}) | {short(P[f]['message'])} | {short(F[f]['message'])} |")
        L.append("\n</details>\n")
else:
    L.append("\n## Differences from the previous run\n\nThis is the first run.\n")

p = os.path.join(A.repo, "README.md")
text = open(p, encoding="utf-8").read()
if START not in text or END not in text: raise SystemExit(f"README.md has no {START} … {END}")
a, b = text.index(START) + len(START), text.index(END)
open(p, "w", encoding="utf-8", newline="\n").write(text[:a] + "\n" + "\n".join(L).rstrip() + "\n" + text[b:])
print(f"README.md: {cur['name']} against {prev['name'] if prev else 'nothing'}")
