# Fillets and chamfers scx refuses

SolidCraft designs whose fillet or chamfer the scx kernel refuses, why each refusal happens, and whether it is genuine. Each new scx build is run against all of them, and the state below is rewritten from the latest run.

The first triage was made on SolidCraft `c89d3e60fb` with scx `5b4f230ebd` (release scx-prototype-g1236-c89d3e60fb). Its verdicts and causes are in [TRIAGE.md](TRIAGE.md); they describe that build and are not rewritten. The counts below say which of those refusals a later build still makes.

<!-- report:start -->
## Current state

Build `35686f1a4f` (0.70.0, solidcraft-scx-prototype-g1236-windows-x64), run 2026-12-25T13:15. Every file was computed again from nothing, with its saved model removed.

| Verdict | Files | Now build | Still refused |
|---|---|---|---|
| Genuine | 20 | 0 | 20 |
| Wrong refusal | 197 | 70 | 127 |
| Not built yet | 208 | 20 | 188 |
| Unclear | 1 | 0 | 1 |
| **All** | **426** | **90** | **336** |

A file that builds is checked: one closed body, the proving crossing check clear, and for a gap its volume between those of the two sizes that built before. 90 of 90 pass.

**Outstanding: 315 files**: 127 wrong refusals and 188 not built yet.

### Outstanding by root cause

Genuine refusals are left out.

| Root cause | Still refused | Wrong refusal | Not built yet | Now build |
|---|---|---|---|---|
| A corner patch of the ball is used up | 63 | 41 | 22 | 1 |
| Hole rim or side edges running onto earlier blends | 57 | 15 | 42 | 1 |
| The post's seam ends beside a corner | 38 | 14 | 24 | 0 |
| Exact coincidences on the disc | 18 | 8 | 10 | 0 |
| The ball's seam runs through a corner blend | 16 | 16 | 0 | 0 |
| Contact line along an inner line of a free-form wall | 15 | 0 | 15 | 0 |
| The cut comes down to the base's rim | 13 | 1 | 12 | 0 |
| Smooth (G2) rounds and patches at corners | 12 | 0 | 12 | 0 |
| Neighbouring blends must trim each other | 8 | 2 | 6 | 7 |
| Rounds of one loop must trim each other | 8 | 1 | 7 | 2 |
| A sliver of flat top that the blend should swallow | 8 | 5 | 3 | 0 |
| An outside and an inside edge leaving in one direction | 7 | 0 | 7 | 0 |
| A pin or hole in the way of a round | 5 | 2 | 3 | 0 |
| Corner fill that takes only flat faces and straight edges | 5 | 0 | 5 | 0 |
| Overflow at a corner or curved edge | 5 | 1 | 4 | 0 |
| Overlapping rounds between two working sizes | 4 | 4 | 0 | 0 |
| Rim blend rolling onto an earlier round | 4 | 2 | 2 | 0 |
| A false fold at a near-cusp | 3 | 3 | 0 | 0 |
| Overflow over a curved edge | 3 | 0 | 3 | 0 |
| A false size limit from the bite | 2 | 2 | 0 | 0 |
| A flat ring of zero width | 2 | 0 | 2 | 0 |
| Automatic setback too short at a tip | 2 | 2 | 0 | 0 |
| Chamfer foot touching the bottom circle | 2 | 1 | 1 | 0 |
| End cut without a formula | 2 | 0 | 2 | 0 |
| Hole touching the bottom face | 2 | 2 | 0 | 0 |
| Option not combined yet | 2 | 0 | 2 | 0 |
| The finished draft misses a tolerance | 1 | 1 | 0 | 1 |
| Ball path folding along a spline | 1 | 1 | 0 | 0 |
| Chamfer foot passing onto the next face | 1 | 0 | 1 | 0 |
| Edge ending at a sphere's pole | 1 | 1 | 0 | 0 |
| End cut nearly tangent | 1 | 0 | 1 | 0 |
| Mitre of two chamfers on the groove | 1 | 0 | 1 | 0 |
| Round at the foot of a tilted boss | 1 | 1 | 0 | 0 |
| Round ending on two others | 1 | 0 | 1 | 0 |
| Rounds as wide as the part | 1 | 0 | 0 | 0 |
| Two end points coincide at one cutter size | 1 | 1 | 0 | 0 |
| The post's seam runs under the blend | 0 | 0 | 0 | 54 |
| Wrong meeting point at the corner of the flat top | 0 | 0 | 0 | 21 |
| Two rounds touch along their mitre | 0 | 0 | 0 | 3 |

### By shape

| Entries | Files | Now build | Still refused |
|---|---|---|---|
| [library](triage/library.md) | 41 | 0 | 41 |
| [angled_corner_block](triage/angled_corner_block.md) | 60 | 2 | 58 |
| [box_sphere_cap](triage/box_sphere_cap.md) | 79 | 8 | 71 |
| [solidcraft-designs](triage/solidcraft-designs.md) | 27 | 0 | 27 |
| [concave_square_loft](triage/concave_square_loft.md) | 23 | 0 | 23 |
| [disc_rim_overflow](triage/disc_rim_overflow.md) | 20 | 0 | 20 |
| [hole_rim_over_round](triage/hole_rim_over_round.md) | 7 | 0 | 7 |
| [post_cross_cut_seam](triage/post_cross_cut_seam.md) | 93 | 54 | 39 |
| [slanted_cut](triage/slanted_cut.md) | 45 | 24 | 21 |
| [sphere_box](triage/sphere_box.md) | 30 | 2 | 28 |
| [torus_groove_rim](triage/torus_groove_rim.md) | 1 | 0 | 1 |

### Sizes that built in the first triage

760 of the 770 sizes `gaps/index.json` records as building still build. These do not:

| Gap | Side | Size | Run as | Now |
|---|---|---|---|---|
| `box-sphere-cap-s-1.6-round-15.0-2.0-0.0-0.0.sc` | above | 1.6625 | `s=1.6625 mm` | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 14's crease trim: the Boolean does not finish: operand 0: e120: NUR… |
| `box-sphere-cap-x-1-round-1.5-15.0-3.0.sc` | above | 1.25 | `box-sphere-cap-x-1-round-1.5-15.0-3.0-above-1.25.sc` | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 11's crease trim: the Boolean does not finish: operand 0 f96 (torus… |
| `box-sphere-cap-x-1.5-round-0.5-11.0-3.0.sc` | above | 1.53125 | `box-sphere-cap-x-1.5-round-0.5-11.0-3.0-above-1.53125.sc` | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 2's crease trim: the Boolean does not finish: operand 0: e41: NURBS… |
| `box-sphere-cap-x-1.75-round-1.5-15.0-3.0-too-large.sc` | below | 1.25 | `box-sphere-cap-x-1.75-round-1.5-15.0-3.0-too-large-below-1.25.sc` | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 11's crease trim: the Boolean does not finish: operand 0 f96 (torus… |
| `box-sphere-cap-x-2.5-round-1.5-15.0-3.0-blend-via-setback.sc` | below | 1.25 | `box-sphere-cap-x-2.5-round-1.5-15.0-3.0-blend-via-setback-below-1.25.sc` | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 11's crease trim: the Boolean does not finish: operand 0 f96 (torus… |
| `box-sphere-cap-x-3-round-1.5-15.0-3.0-blend-unrolled.sc` | below | 1.25 | `box-sphere-cap-x-3-round-1.5-15.0-3.0-blend-unrolled-below-1.25.sc` | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 11's crease trim: the Boolean does not finish: operand 0 f96 (torus… |
| `box-sphere-cap-x-4.5-round-1.5-15.0-3.0-blend-corner-solve.sc` | below | 1.25 | `box-sphere-cap-x-4.5-round-1.5-15.0-3.0-blend-corner-solve-below-1.25.sc` | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 11's crease trim: the Boolean does not finish: operand 0 f96 (torus… |
| `disc-rim-overflow-b-16.5-20.0-20.0-blend-finish.sc` | below | 16.3125 | `disc-rim-overflow-b-16.5-20.0-20.0-blend-finish-below-16.3125.sc` | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_seam_undecided): where the blend's edge crosses the face's seam is not decided, or… |
| `disc-rim-overflow-b-17-20.0-20.0-blend-loop.sc` | below | 16.3125 | `disc-rim-overflow-b-17-20.0-20.0-blend-loop-below-16.3125.sc` | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_seam_undecided): where the blend's edge crosses the face's seam is not decided, or… |
| `disc-rim-overflow-b-18-20.0-20.0-blend-rib.sc` | below | 16.3125 | `disc-rim-overflow-b-18-20.0-20.0-blend-rib-below-16.3125.sc` | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_seam_undecided): where the blend's edge crosses the face's seam is not decided, or… |

### Wrong results with no warning

- `silent/concave-square-loft-bot-0.2-sag-4.sc`: builds (crossing check: crosses), still wrong
- `silent/concave-square-loft-bot-0.4-sag-4.sc`: builds (crossing check: crosses), still wrong
- `silent/concave-square-loft-bot-0.8-sag-4.sc`: builds (crossing check: crosses), still wrong
- pin-on-low-step at 0.5 mm: builds, 4019.9435 mm³, still wrong
- round-both-pieces at 1.7609 mm: builds, 35924.7504 mm³, still wrong

## Differences from the previous run

`c89d3e60fb` (0.69.0, scx-prototype-g1236-c89d3e60fb) → `35686f1a4f` (0.70.0, solidcraft-scx-prototype-g1236-windows-x64).

| Change | Count |
|---|---|
| Refused before, builds now | 90 |
| Built before, refused now | 0 |
| Still refused, message changed | 29 (13 only gained a failing-edge location) |
| Working gap neighbours that changed | 10 |
| Silent designs that changed | 0 |
| Known wrong results that changed | 0 |

### By root cause

| Root cause | Verdict | Now build | Refused now |
|---|---|---|---|
| The post's seam runs under the blend | Wrong refusal | 47 | 0 |
| Wrong meeting point at the corner of the flat top | Wrong refusal | 21 | 0 |
| Neighbouring blends must trim each other | Not built yet | 7 | 0 |
| The post's seam runs under the blend | Not built yet | 7 | 0 |
| Two rounds touch along their mitre | Not built yet | 3 | 0 |
| Rounds of one loop must trim each other | Not built yet | 2 | 0 |
| A corner patch of the ball is used up | Not built yet | 1 | 0 |
| Hole rim or side edges running onto earlier blends | Wrong refusal | 1 | 0 |
| The finished draft misses a tolerance | Wrong refusal | 1 | 0 |

<details><summary>Every file whose outcome changed (90)</summary>

| File | Verdict | Root cause | Before | Now |
|---|---|---|---|---|
| [angled-corner-block-cut-size-12.5-chamfer-fillet-fillet-fillet-10.0.sc](gaps/angled-corner-block-cut-size-12.5-chamfer-fillet-fillet-fillet-10.0.sc) | Wrong refusal | Hole rim or side edges running onto earlier blends | refused | builds |
| [angled-corner-block-hole-size-4.6-fillet-chamfer-chamfer-fillet.sc](gaps/angled-corner-block-hole-size-4.6-fillet-chamfer-chamfer-fillet.sc) | Wrong refusal | The finished draft misses a tolerance | refused | builds |
| [box-sphere-cap-R-14-round-0.5.sc](gaps/box-sphere-cap-R-14-round-0.5.sc) | Not built yet | Neighbouring blends must trim each other | refused | builds |
| [box-sphere-cap-R-14.25-round-1.0.sc](gaps/box-sphere-cap-R-14.25-round-1.0.sc) | Not built yet | Neighbouring blends must trim each other | refused | builds |
| [box-sphere-cap-s-0.5-round-11.0-6.0-0.0-4.0.sc](gaps/box-sphere-cap-s-0.5-round-11.0-6.0-0.0-4.0.sc) | Not built yet | Neighbouring blends must trim each other | refused | builds |
| [box-sphere-cap-s-1.6-round-11.0-2.0-3.0-0.0.sc](gaps/box-sphere-cap-s-1.6-round-11.0-2.0-3.0-0.0.sc) | Not built yet | Neighbouring blends must trim each other | refused | builds |
| [box-sphere-cap-s-1.6-round-11.0-2.0-3.0-4.0.sc](gaps/box-sphere-cap-s-1.6-round-11.0-2.0-3.0-4.0.sc) | Not built yet | Neighbouring blends must trim each other | refused | builds |
| [box-sphere-cap-x-0.75-round-1.0-15.0-3.0-blend-crease.sc](gaps/box-sphere-cap-x-0.75-round-1.0-15.0-3.0-blend-crease.sc) | Not built yet | A corner patch of the ball is used up | refused | builds |
| [box-sphere-cap-x-1-round-1.5-15.0-0.0.sc](gaps/box-sphere-cap-x-1-round-1.5-15.0-0.0.sc) | Not built yet | Neighbouring blends must trim each other | refused | builds |
| [box-sphere-cap-x-1.5-round-0.5-11.0-3.0.sc](gaps/box-sphere-cap-x-1.5-round-0.5-11.0-3.0.sc) | Not built yet | Neighbouring blends must trim each other | refused | builds |
| [post-cross-cut-seam-r-0.7-ring-chamfer-55.87.sc](gaps/post-cross-cut-seam-r-0.7-ring-chamfer-55.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-0.9-ring-chamfer-232.87.sc](gaps/post-cross-cut-seam-r-0.9-ring-chamfer-232.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1-ring-chamfer-57.87.sc](gaps/post-cross-cut-seam-r-1-ring-chamfer-57.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.3-ring-chamfer-229.87.sc](gaps/post-cross-cut-seam-r-1.3-ring-chamfer-229.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.3-ring-chamfer-59.87.sc](gaps/post-cross-cut-seam-r-1.3-ring-chamfer-59.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.4-ring-round-59.87-blend-seam-crossed.sc](gaps/post-cross-cut-seam-r-1.4-ring-round-59.87-blend-seam-crossed.sc) | Not built yet | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.5-ring-round-61.87-blend-seam-crossed.sc](gaps/post-cross-cut-seam-r-1.5-ring-round-61.87-blend-seam-crossed.sc) | Not built yet | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.6-ring-chamfer-61.87.sc](gaps/post-cross-cut-seam-r-1.6-ring-chamfer-61.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.6-ring-round-55.87-body-ody.sc](gaps/post-cross-cut-seam-r-1.6-ring-round-55.87-body-ody.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.7-ring-chamfer-226.87.sc](gaps/post-cross-cut-seam-r-1.7-ring-chamfer-226.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.7-ring-round-63.87-blend-seam-crossed.sc](gaps/post-cross-cut-seam-r-1.7-ring-round-63.87-blend-seam-crossed.sc) | Not built yet | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.8-ring-chamfer-55.87.sc](gaps/post-cross-cut-seam-r-1.8-ring-chamfer-55.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.8-ring-chamfer-63.87.sc](gaps/post-cross-cut-seam-r-1.8-ring-chamfer-63.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.8-ring-round-64.87-blend-seam-crossed.sc](gaps/post-cross-cut-seam-r-1.8-ring-round-64.87-blend-seam-crossed.sc) | Not built yet | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.9-ring-chamfer-224.87.sc](gaps/post-cross-cut-seam-r-1.9-ring-chamfer-224.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.9-ring-chamfer-57.87.sc](gaps/post-cross-cut-seam-r-1.9-ring-chamfer-57.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.9-ring-chamfer-64.87.sc](gaps/post-cross-cut-seam-r-1.9-ring-chamfer-64.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-1.9-ring-round-65.87-blend-seam-crossed.sc](gaps/post-cross-cut-seam-r-1.9-ring-round-65.87-blend-seam-crossed.sc) | Not built yet | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-2-ring-chamfer-223.87.sc](gaps/post-cross-cut-seam-r-2-ring-chamfer-223.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-2-ring-chamfer-65.87.sc](gaps/post-cross-cut-seam-r-2-ring-chamfer-65.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-2.1-ring-round-55.87-blend-trim.sc](gaps/post-cross-cut-seam-r-2.1-ring-round-55.87-blend-trim.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-2.1-ring-round-57.87.sc](gaps/post-cross-cut-seam-r-2.1-ring-round-57.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-2.2-ring-chamfer-66.87.sc](gaps/post-cross-cut-seam-r-2.2-ring-chamfer-66.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-2.2-ring-round-59.87-blend-trim.sc](gaps/post-cross-cut-seam-r-2.2-ring-round-59.87-blend-trim.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-2.3-ring-round-61.87-blend-trim.sc](gaps/post-cross-cut-seam-r-2.3-ring-round-61.87-blend-trim.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-2.4-ring-chamfer-220.87.sc](gaps/post-cross-cut-seam-r-2.4-ring-chamfer-220.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-2.4-ring-chamfer-68.87.sc](gaps/post-cross-cut-seam-r-2.4-ring-chamfer-68.87.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-2.5-ring-round-63.87-blend-trim.sc](gaps/post-cross-cut-seam-r-2.5-ring-round-63.87-blend-trim.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-2.5-ring-round-64.87-blend-trim.sc](gaps/post-cross-cut-seam-r-2.5-ring-round-64.87-blend-trim.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-r-2.6-ring-round-65.87-blend-trim.sc](gaps/post-cross-cut-seam-r-2.6-ring-round-65.87-blend-trim.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-213-chamfer-3.0.sc](gaps/post-cross-cut-seam-seam-213-chamfer-3.0.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-216-ring-chamfer-2.8.sc](gaps/post-cross-cut-seam-seam-216-ring-chamfer-2.8.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-224-ring-chamfer-2.0.sc](gaps/post-cross-cut-seam-seam-224-ring-chamfer-2.0.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-225-chamfer-2.0.sc](gaps/post-cross-cut-seam-seam-225-chamfer-2.0.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-229-ring-chamfer-1.4.sc](gaps/post-cross-cut-seam-seam-229-ring-chamfer-1.4.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-231-chamfer-1.0.sc](gaps/post-cross-cut-seam-seam-231-chamfer-1.0.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-233-ring-chamfer-0.5.sc](gaps/post-cross-cut-seam-seam-233-ring-chamfer-0.5.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-234-chamfer-0.5.sc](gaps/post-cross-cut-seam-seam-234-chamfer-0.5.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-55-ring-chamfer-1.4.sc](gaps/post-cross-cut-seam-seam-55-ring-chamfer-1.4.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-55-ring-round-1.4-body-ody.sc](gaps/post-cross-cut-seam-seam-55-ring-round-1.4-body-ody.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-56-ring-chamfer-0.5.sc](gaps/post-cross-cut-seam-seam-56-ring-chamfer-0.5.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-56-ring-chamfer-2.0.sc](gaps/post-cross-cut-seam-seam-56-ring-chamfer-2.0.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-57-chamfer-0.5.sc](gaps/post-cross-cut-seam-seam-57-chamfer-0.5.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-57-chamfer-1.0.sc](gaps/post-cross-cut-seam-seam-57-chamfer-1.0.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-57-ring-round-1.4-blend-trim.sc](gaps/post-cross-cut-seam-seam-57-ring-round-1.4-blend-trim.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-60-ring-chamfer-1.4.sc](gaps/post-cross-cut-seam-seam-60-ring-chamfer-1.4.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-60-ring-round-2.0-blend-trim.sc](gaps/post-cross-cut-seam-seam-60-ring-round-2.0-blend-trim.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-61-ring-round-2.8.sc](gaps/post-cross-cut-seam-seam-61-ring-round-2.8.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-62-ring-round-1.4-blend-seam-crossed.sc](gaps/post-cross-cut-seam-seam-62-ring-round-1.4-blend-seam-crossed.sc) | Not built yet | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-65-ring-chamfer-2.0.sc](gaps/post-cross-cut-seam-seam-65-ring-chamfer-2.0.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-65-ring-round-2.0-blend-seam-crossed.sc](gaps/post-cross-cut-seam-seam-65-ring-round-2.0-blend-seam-crossed.sc) | Not built yet | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-66-chamfer-2.0.sc](gaps/post-cross-cut-seam-seam-66-chamfer-2.0.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-73-ring-chamfer-2.8.sc](gaps/post-cross-cut-seam-seam-73-ring-chamfer-2.8.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [post-cross-cut-seam-seam-75-chamfer-3.0.sc](gaps/post-cross-cut-seam-seam-75-chamfer-3.0.sc) | Wrong refusal | The post's seam runs under the blend | refused | builds |
| [slanted-cut-angle-15-round-1.0-22.0.sc](gaps/slanted-cut-angle-15-round-1.0-22.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-angle-17-round-2.0-22.0.sc](gaps/slanted-cut-angle-17-round-2.0-22.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-angle-17-round-2.0-23.0.sc](gaps/slanted-cut-angle-17-round-2.0-23.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-angle-23-round-2.0-23.0.sc](gaps/slanted-cut-angle-23-round-2.0-23.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-h-22.5-round-2.0.sc](gaps/slanted-cut-h-22.5-round-2.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-r-1-round-22.0.sc](gaps/slanted-cut-r-1-round-22.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-r-1.3-round-23.0.sc](gaps/slanted-cut-r-1.3-round-23.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-r-1.7-round-22.5.sc](gaps/slanted-cut-r-1.7-round-22.5.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-r-1.9-round-23.0.sc](gaps/slanted-cut-r-1.9-round-23.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-r-2.4-round-24.0.sc](gaps/slanted-cut-r-2.4-round-24.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-r-2.6-round-22.5-blend-corner-solve.sc](gaps/slanted-cut-r-2.6-round-22.5-blend-corner-solve.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-r-2.6-round-23.0.sc](gaps/slanted-cut-r-2.6-round-23.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-r-2.9-round-22.5-blend-mitre.sc](gaps/slanted-cut-r-2.9-round-22.5-blend-mitre.sc) | Not built yet | Two rounds touch along their mitre | refused | builds |
| [slanted-cut-r-3.5-round-23.0-blend-corner-solve.sc](gaps/slanted-cut-r-3.5-round-23.0-blend-corner-solve.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-r-3.6-round-23.0-blend-mitre.sc](gaps/slanted-cut-r-3.6-round-23.0-blend-mitre.sc) | Not built yet | Two rounds touch along their mitre | refused | builds |
| [slanted-cut-r-3.6-round-24.0.sc](gaps/slanted-cut-r-3.6-round-24.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-r-3.8-round-24.0.sc](gaps/slanted-cut-r-3.8-round-24.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-r-4.1-round-23.0.sc](gaps/slanted-cut-r-4.1-round-23.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-r-4.7-round-23.0.sc](gaps/slanted-cut-r-4.7-round-23.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-r-4.9-round-27.0.sc](gaps/slanted-cut-r-4.9-round-27.0.sc) | Not built yet | Two rounds touch along their mitre | refused | builds |
| [slanted-cut-t-0.2-round-1.0-23.0.sc](gaps/slanted-cut-t-0.2-round-1.0-23.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-t-0.25-round-2.0-23.0.sc](gaps/slanted-cut-t-0.25-round-2.0-23.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-t-0.35-round-2.0-22.0.sc](gaps/slanted-cut-t-0.35-round-2.0-22.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [slanted-cut-t-0.45-round-2.0-22.0.sc](gaps/slanted-cut-t-0.45-round-2.0-22.0.sc) | Wrong refusal | Wrong meeting point at the corner of the flat top | refused | builds |
| [sphere-box-fillet-2.1-junction-18.0-1.0-0.5-0.0.sc](gaps/sphere-box-fillet-2.1-junction-18.0-1.0-0.5-0.0.sc) | Not built yet | Rounds of one loop must trim each other | refused | builds |
| [sphere-box-fillet-2.1-junction-18.0-1.0-0.5-90.0.sc](gaps/sphere-box-fillet-2.1-junction-18.0-1.0-0.5-90.0.sc) | Not built yet | Rounds of one loop must trim each other | refused | builds |

</details>

### Working gap neighbours that changed

| Gap | Side | Size | Before | Now |
|---|---|---|---|---|
| `box-sphere-cap-s-1.6-round-15.0-2.0-0.0-0.0.sc` | above | 1.6625 | builds | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 14's crease trim: the Boolean does not finish: … |
| `box-sphere-cap-x-1-round-1.5-15.0-3.0.sc` | above | 1.25 | builds | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 11's crease trim: the Boolean does not finish: … |
| `box-sphere-cap-x-1.5-round-0.5-11.0-3.0.sc` | above | 1.53125 | builds | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 2's crease trim: the Boolean does not finish: o… |
| `box-sphere-cap-x-1.75-round-1.5-15.0-3.0-too-large.sc` | below | 1.25 | builds | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 11's crease trim: the Boolean does not finish: … |
| `box-sphere-cap-x-2.5-round-1.5-15.0-3.0-blend-via-setback.sc` | below | 1.25 | builds | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 11's crease trim: the Boolean does not finish: … |
| `box-sphere-cap-x-3-round-1.5-15.0-3.0-blend-unrolled.sc` | below | 1.25 | builds | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 11's crease trim: the Boolean does not finish: … |
| `box-sphere-cap-x-4.5-round-1.5-15.0-3.0-blend-corner-solve.sc` | below | 1.25 | builds | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 11's crease trim: the Boolean does not finish: … |
| `disc-rim-overflow-b-16.5-20.0-20.0-blend-finish.sc` | below | 16.3125 | builds | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_seam_undecided): where the blend's edge crosses the face's sea… |
| `disc-rim-overflow-b-17-20.0-20.0-blend-loop.sc` | below | 16.3125 | builds | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_seam_undecided): where the blend's edge crosses the face's sea… |
| `disc-rim-overflow-b-18-20.0-20.0-blend-rib.sc` | below | 16.3125 | builds | refused: unported (scx ScxRefuses): scx refuses the fillet (blend_seam_undecided): where the blend's edge crosses the face's sea… |

<details><summary>Still refused with a new message (16, not counting 13 that only gained a location)</summary>

| File | Before | Now |
|---|---|---|
| [pole-corner-round-0.69.0.sc](defect/pole-corner-round-0.69.0.sc) | scx refuses the fillet (blend_finish): the blended draft is not a body: loop 0 of face f1 is open in uv after use 4: 0.9999999999993117 apart, more than 0.0000… | scx refuses the fillet (blend_finish): the blended draft is not a body: loop 0 of face f1 is open in uv after use 4: 0.9999999999993117 apart, more than 0.0000… |
| [angled-corner-block-corner-size-11.5-fillet-fillet-none-chamfer-trace-not-smooth.sc](gaps/angled-corner-block-corner-size-11.5-fillet-fillet-none-chamfer-trace-not-smooth.sc) | too large: the chamfer is larger than the faces beside its edges allow (refused: the chamfer cannot be built on the faces beside its edge: the chain turns at t… | too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is no… |
| [angled-corner-block-corner-size-11.5-fillet-fillet-none-fillet-trace-not-smooth.sc](gaps/angled-corner-block-corner-size-11.5-fillet-fillet-none-fillet-trace-not-smooth.sc) | refused: the fillet cannot be built on the faces beside its edge: the chain turns at the vertex (trace_not_smooth) (failing edge: pick #1/3 at (8.995, 0.305, 1… | unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line (failing edge: pick #1/3 at (8.995, 0.305… |
| [angled-corner-block-corner-size-9.75-chamfer-fillet-fillet-fillet-trace-not-smooth.sc](gaps/angled-corner-block-corner-size-9.75-chamfer-fillet-fillet-fillet-trace-not-smooth.sc) | refused: the fillet cannot be built on the faces beside its edge: the chain turns at the vertex (trace_not_smooth) (tangent propagation blended the picked edge… | unported (scx ScxRefuses): scx refuses the fillet (trace_roll_on): a chain of ask 0: the rail along the edge crosses the boundary edge and rolls on onto the fa… |
| [angled-corner-block-cut-size-10.7188-fillet-chamfer-fillet-fillet-geom-rib-trace.sc](gaps/angled-corner-block-cut-size-10.7188-fillet-chamfer-fillet-fillet-geom-rib-trace.sc) | unported (scx ScxRefuses): scx refuses the fillet (geom_rib_trace): chain 0's faces: the round along the edge has no traced cut by the end face: a region of si… | unported (scx ScxRefuses): scx refuses the fillet (geom_rib_needs_general): chain 0's faces: the round along the edge has no closed-form cut by the end face: r… |
| [angled-corner-block-cut-size-13-fillet-fillet-fillet-fillet.sc](gaps/angled-corner-block-cut-size-13-fillet-fillet-fillet-fillet.sc) | refused: the fillet cannot be built on the faces beside its edge: the chain turns at the vertex (trace_not_smooth) (tangent propagation blended the picked edge… | unported (scx ScxRefuses): scx refuses the fillet (trace_roll_on): a chain of ask 0: the rail along the edge crosses the boundary edge and rolls on onto the fa… |
| [angled-corner-block-cut-size-14.5-chamfer-fillet-fillet-fillet-10.0.sc](gaps/angled-corner-block-cut-size-14.5-chamfer-fillet-fillet-fillet-10.0.sc) | refused: the fillet cannot be built on the faces beside its edge: the chain turns at the vertex (trace_not_smooth) (tangent propagation blended the picked edge… | unported (scx ScxRefuses): scx refuses the fillet (trace_roll_on): a chain of ask 0: the rail along the edge crosses the boundary edge and rolls on onto the fa… |
| [angled-corner-block-cut-size-16-chamfer-fillet-fillet-fillet-10.0.sc](gaps/angled-corner-block-cut-size-16-chamfer-fillet-fillet-fillet-10.0.sc) | refused: the fillet cannot be built on the faces beside its edge: the chain turns at the vertex (trace_not_smooth) (tangent propagation blended the picked edge… | unported (scx ScxRefuses): scx refuses the fillet (trace_roll_on): a chain of ask 0: the rail along the edge crosses the boundary edge and rolls on onto the fa… |
| [box-sphere-cap-R-13.75-round-1.0.sc](gaps/box-sphere-cap-R-13.75-round-1.0.sc) | unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 1's crease trim: the Boolean does not finish: operand 0 f23 (torus) and operand 1 f1 (t… | unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 5's crease trim: the Boolean does not finish: operand 0 f70 (torus) and operand 1 f1 (t… |
| [box-sphere-cap-s-0.5-round-11.0-6.0-3.0-0.0.sc](gaps/box-sphere-cap-s-0.5-round-11.0-6.0-3.0-0.0.sc) | unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 5's crease trim: the Boolean does not finish: operand 0 f56 (torus) and operand 1 f1 (t… | unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 5's crease trim: the Boolean does not finish: operand 0: e90: NURBS geometry is not int… |
| [box-sphere-cap-s-1.6-round-15.0-2.0-0.0-0.0.sc](gaps/box-sphere-cap-s-1.6-round-15.0-2.0-0.0-0.0.sc) | unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 7's crease trim: the Boolean does not finish: operand 0: e83: NURBS geometry is not int… | unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 7's crease trim: the Boolean does not finish: operand 0 f102 (torus) and operand 1 f1 (… |
| [box-sphere-cap-x-1-round-1.5-15.0-3.0.sc](gaps/box-sphere-cap-x-1-round-1.5-15.0-3.0.sc) | unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 14's crease trim: the Boolean does not finish: operand 0 f105 (torus) and operand 1 f1 … | unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 7's crease trim: the Boolean does not finish: operand 0 f70 (torus) and operand 1 f1 (t… |
| [ladder-07-fillets-021-corner-three-sequential-r5-r3-r2-partial-chain-Fillet3-2.2.sc](gaps/ladder-07-fillets-021-corner-three-sequential-r5-r3-r2-partial-chain-Fillet3-2.2.sc) | unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line (tangent propagation blended the picked e… | unported (scx ScxRefuses): scx refuses the fillet (trace_folds): chain 0's faces: along the edge the stations' planes fold at t = 0.569954249660066: the ball's… |
| [slanted-cut-angle-27.875-chamfer-2.0-23.0-too-large.sc](gaps/slanted-cut-angle-27.875-chamfer-2.0-23.0-too-large.sc) | too large: the chamfer is larger than the faces beside its edges allow; the largest distance that fits is 1.34 mm | too large: the chamfer is larger than the faces beside its edges allow; the largest distance that fits is 1.985 mm |
| [sphere-box-fillet-0.8-junction-18.0-1.0-0.5-0.0.sc](gaps/sphere-box-fillet-0.8-junction-18.0-1.0-0.5-0.0.sc) | unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 0 f1 (torus) and operand 1 f1 (to… | unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 0 f5 (sphere) and operand 1 f5 (s… |
| [sphere-box-fillet-0.8-junction-18.0-1.0-0.5-90.0.sc](gaps/sphere-box-fillet-0.8-junction-18.0-1.0-0.5-90.0.sc) | unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 0 f1 (torus) and operand 1 f1 (to… | unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 0 f5 (sphere) and operand 1 f5 (s… |

</details>
<!-- report:end -->

## What is here

| Folder | Files | Meaning |
|---|---|---|
| `geometry/` | 20 | scx says the size, pick or setback cannot work on this shape |
| `unsupported/` | 19 | not implemented yet, in scx or in how SolidCraft uses it |
| `defect/` | 2 | scx failed on its own terms: a bug, not a refusal it chose |
| `gaps/` | 385 | sizes refused between two sizes that build, with an index and a README of their own; `gaps/works/` holds working neighbours that need a file of their own |
| `silent/` | 3 | not refusals: fillets SolidCraft builds without a warning although faces of the solid cross each other |
| `runs/` | | one folder per build tested (below) |
| [`reviews/`](reviews/README.md) | | manual reviews in the app: the 20 genuine refusals, with notes on each |
| `triage/` | | one entry per refused file: the exact message, the cause and the reasons for the verdict |
| `tools/` | | `harvest.py` and `assemble.py` built the library, `gaps/` the gap sweeps, `triage/` the triage, `recheck/` the runs |

The 41 library designs in `geometry/`, `unsupported/` and `defect/` hold one refused fillet or chamfer each, as the last feature in the timeline, kept as a failed feature. The files were saved by `c89d3e60fb`; another build recomputes them with its own kernel and may not refuse them.

- `TRIAGE.md`: why each of the 426 refused files is refused and whether the refusal is genuine; `triage.csv` has one line per file.
- `index.csv`, `index.json`: size, message, scx operation and row, source case. `should_build` is yes where the source test expects a solid.
  The folder is scx's own claim: a `geometry` file with `should_build` yes is one its test disagrees with.
- `not-in-library.csv`: every other case tried, and why it is not here.

Sources: SolidCraft's kernel test recipes and saved test designs that hold a fillet or chamfer.

## Runs

Each `runs/<build>/` folder holds:

- `run.json`: the build, app version, release and when it was run.
- `files.csv`: each triaged file and silent design. `status` is `refused` or `builds`, with the message for a refusal; for a build, its volume, whether it is closed, its body count, the proving crossing check, and for a gap the volumes at the two sizes that built before.
- `neighbours.csv`: each size `gaps/index.json` records as building, and whether it still builds.
- `known.json`: the two results the first triage found wrong although they build.

`runs/c89d3e60fb` is the first triage, written from its own records by `tools/recheck/baseline.py`.

### Testing a new build

```
python tools/recheck/recheck.py path/to/solidcraft-cli.exe --jobs 8
python tools/recheck/report.py
```

`recheck.py` computes every file again from nothing on that CLI (about 15 minutes with 8 jobs) and writes `runs/<build>/`. `report.py` rewrites the section of this README between the report markers, comparing the latest run with the one before it; `--current` and `--previous` pick other runs.
