# Sizes scx refuses between two sizes it builds

385 refused designs covering 259 gaps: 233 in 9 of the case lab's shapes, rebuilt as SolidCraft features, and 26 in 18 of SolidCraft's own recipes and saved designs. A gap with several reasons has one file per reason. Labels: 189 unsupported, 118 defect, 78 geometry.

- Every blend size is a user parameter. Set it to `works_below` or `works_above` (index.csv) and the design builds; between them it is refused. In the lab shapes the parameter is named as in `swept`; in SolidCraft's own designs it is `gap_size`.
  That works in 201 of the 385 files. In the rest the swept dimension is not a parameter, or a size change adds or removes an edge the blend picks, so the working neighbour is a file of its own in `works/`.
- The swept size is not always the refused feature's own: `refused_feature_size` names that.
- `works_below`, `first_refused`, `last_refused` and `works_above` are sizes that were run. The true limits lie between them. Gaps narrower than the sweep's step can be missed.
- Several gaps can be one cause seen in neighbouring setups: compare `scx_operation` and `fixed`.
- `reasons_in_gap` lists what was seen in the gap; `scx_operation` is this file's own reason.
- In `concave_square_loft`, `start` is the side of the square drawn first. It is the same solid for every `start`, yet the refused sizes change with it.
- In `post_cross_cut_seam`, `seam` is how far the cut is turned about the post. SolidCraft puts a cylinder's seam at 35.13 degrees, so the lab's own `seam` is this value plus 35.13.
- Files with `wall: ring` in `fixed` are the same post with four shallow slots in its wall, as in the lab.
- "Builds" means SolidCraft accepted the result. Its check after each feature does not look for faces that cross each other, so both working sizes of every file were also run through its on-request check (`crossing-check.csv`). No crossing faces were found. Seven sizes came back undecided: `box_sphere_cap` at 1.1 and 1.6625 mm (the lab's normal check finds no fault in either) and the ski holder at 0.03875, 0.0425, 0.06375, 0.07875 and 0.08125 mm (it is clear without the rounds). `../silent/` has designs that fail the check.
- One working size is wrong: `fillet-pin-on-low-step-0.69.0-Fillet1-0.3.sc` at exactly 0.5 mm builds, but with 4019.9435 mm³ instead of 4020.0391.
- `../TRIAGE.md` explains each refusal and says whether it is genuine.
- `../tools/gaps/`: the scripts. Their paths are this machine's.

Gaps by lab shape: post_cross_cut_seam 62, angled_corner_block 38, box_sphere_cap 38, slanted_cut 36, sphere_box 22, concave_square_loft 18, disc_rim_overflow 14, hole_rim_over_round 4, torus_groove_rim 1.
Gaps by SolidCraft design: chord-and-g2-rounds-lost-pin-and-hole-0.69.0 2, curvature-rounds-arc-and-chord-135-0.69.0 3, curvature-rounds-arc-and-chord-90-0.69.0 3, curvature-rounds-arc-and-chord-refused-0.69.0 1, cut-corner-consume-reduce-0.67.1 1, cut-corner-consume-reduce-0.69.0 1, fillet-pin-on-low-step-0.69.0 1, fillets__1207-fillet-bar-top-edge-after-boss-arc-round 1, fillets__1390-chamfer-hole-rim-touching-bottom 2, fillets__324-fillet-over-hole-cut-by-overlong-cylinder 1, fillets__324-fillet-over-hole-overlap 1, g2-setback-corner-0.69.0 1, ladder__07-fillets__021-corner-three-sequential-r5-r3-r2-partial-chain 1, narrow-shoulder-rounds-refused-0.69.0 1, round-both-pieces-0.69.0 1, ski-holder-slot-rounds-refused-0.69.0 3, t4812-spline-cut-sliver-rim-round 1, thickened-loft-rim-round-0.69.0 1.
