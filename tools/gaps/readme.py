import json,sys,os,collections; L=sys.argv[1]; R=json.load(open(L+'/gaps/index.json'))
n=len(R); g=len({(r["case"],r["swept"],r["works_below"],r["works_above"],json.dumps(r["fixed"])) for r in R}); y=sum(r["size_change_shows_it"]=="yes" for r in R); lab=collections.defaultdict(set); own=collections.defaultdict(set)
for r in R: (own if "design" in r["fixed"] else lab)[r["case"]].add((r["swept"],r["works_below"],r["works_above"],json.dumps(r["fixed"])))
nl=sum(map(len,lab.values())); no=sum(map(len,own.values())); lb=collections.Counter(r["label"] for r in R)
open(L+'/gaps/README.md','w').write(f"""# Sizes scx refuses between two sizes it builds

{n} refused designs covering {g} gaps: {nl} in {len(lab)} of the case lab's shapes, rebuilt as SolidCraft features, and {no} in {len(own)} of SolidCraft's own recipes and saved designs. A gap with several reasons has one file per reason. Labels: {", ".join(f"{v} {k}" for k,v in lb.most_common())}.

- Every blend size is a user parameter. Set it to `works_below` or `works_above` (index.csv) and the design builds; between them it is refused. In the lab shapes the parameter is named as in `swept`; in SolidCraft's own designs it is `gap_size`.
  That works in {y} of the {n} files. In the rest the swept dimension is not a parameter, or a size change adds or removes an edge the blend picks, so the working neighbour is a file of its own in `works/`.
- The swept size is not always the refused feature's own: `refused_feature_size` names that.
- `works_below`, `first_refused`, `last_refused` and `works_above` are sizes that were run. The true limits lie between them. Gaps narrower than the sweep's step can be missed.
- Several gaps can be one cause seen in neighbouring setups: compare `scx_operation` and `fixed`.
- `reasons_in_gap` lists what was seen in the gap; `scx_operation` is this file's own reason.
- In `concave_square_loft`, `start` is the side of the square drawn first. It is the same solid for every `start`, yet the refused sizes change with it.
- In `post_cross_cut_seam`, `seam` is how far the cut is turned about the post. SolidCraft puts a cylinder's seam at 35.13 degrees, so the lab's own `seam` is this value plus 35.13.
- Files with `wall: ring` in `fixed` are the same post with four shallow slots in its wall, as in the lab.
- "Builds" means SolidCraft accepted the result. Its check after each feature does not look for faces that cross each other, so both working sizes of every file were also run through its on-request check (`crossing-check.csv`). No crossing faces were found. Seven sizes came back undecided: `box_sphere_cap` at 1.1 and 1.6625 mm (the lab's normal check finds no fault in either) and the ski holder at 0.03875, 0.0425, 0.06375, 0.07875 and 0.08125 mm (it is clear without the rounds). `../silent/` has designs that fail the check.
- `../tools/gaps/`: the scripts. Their paths are this machine's.

Gaps by lab shape: {", ".join(f"{k} {len(v)}" for k,v in sorted(lab.items(),key=lambda t:-len(t[1])))}.
Gaps by SolidCraft design: {", ".join(f"{k} {len(v)}" for k,v in sorted(own.items()))}.
""")
