# Triage of the refused fillets and chamfers

426 refused files: the 41 library designs and the 385 sizes refused between two sizes that build. Each one has its own entry with the exact message, the cause and the reasons for the verdict. The three designs in `silent/` are not refusals and are not covered.

## Verdicts

| Verdict | Meaning | Library | Between working sizes | All |
|---|---|---|---|---|
| Genuine | The request cannot be built as asked, so refusing is right. | 19 | 1 | 20 |
| Wrong refusal | The part can exist. scx says it cannot, names a false limit, or fails on an internal error. | 4 | 193 | 197 |
| Not built yet | The part can exist, and scx says that it cannot build it ("unported", "not intersected yet"). | 18 | 190 | 208 |
| Unclear | The evidence points both ways. | 0 | 1 | 1 |

How sure each verdict is:

- **Proven**: the same solid builds in another orientation, there is an exact formula or a documented true volume, or the limit follows directly from the dimensions.
- **Strong**: an independent calculation or CAD kernel agrees, the volume runs smoothly through the refused range, or a tiny size change makes it build.
- **Likely**: only indirect evidence, such as working sizes on both sides or what the maintainers' tests expect.

| Verdict | Proven | Strong | Likely |
|---|---|---|---|
| Genuine | 11 | 7 | 2 |
| Wrong refusal | 93 | 90 | 14 |
| Not built yet | 63 | 118 | 27 |

## The genuine refusals

- [round-both-pieces-0.69.0.sc](triage/library.md#round-both-pieces-0690sc): a round wider than the gap beside it
- [fillets-1668-fillet-outer-top-edge-of-thin-wall-r7-past-inside-corner.sc](triage/library.md#fillets-1668-fillet-outer-top-edge-of-thin-wall-r7-past-inside-cornersc): round larger than the wall or face allows
- [fillets-2852-fillet-outer-round-r30-past-inner-round-refused.sc](triage/library.md#fillets-2852-fillet-outer-round-r30-past-inner-round-refusedsc): round larger than the wall or face allows
- [fillets-2893-chamfer-distance-and-angle-past-the-wall-refused.sc](triage/library.md#fillets-2893-chamfer-distance-and-angle-past-the-wall-refusedsc): impossible chamfer input
- [fillets-2893-chamfer-two-distances-past-the-top-refused.sc](triage/library.md#fillets-2893-chamfer-two-distances-past-the-top-refusedsc): impossible chamfer input
- [fillets-477-fillet-cube-corner-rounds-as-wide-as-faces-refused.sc](triage/library.md#fillets-477-fillet-cube-corner-rounds-as-wide-as-faces-refusedsc): round larger than the wall or face allows
- [fillets-896-fillet-smooth-seam-refused.sc](triage/library.md#fillets-896-fillet-smooth-seam-refusedsc): smooth edge picked
- [fillets-9-fillet-corner-setback-1-5-not-past-r2-curvature.sc](triage/library.md#fillets-9-fillet-corner-setback-1-5-not-past-r2-curvaturesc): setback too short
- [fillets-9-fillet-corner-setback-1-5-not-past-r2-rolling.sc](triage/library.md#fillets-9-fillet-corner-setback-1-5-not-past-r2-rollingsc): setback too short
- [fillets-9-fillet-corner-setback-2-not-past-r2-curvature.sc](triage/library.md#fillets-9-fillet-corner-setback-2-not-past-r2-curvaturesc): setback too short
- [fillets-9-fillet-corner-setback-2-not-past-r2-rolling.sc](triage/library.md#fillets-9-fillet-corner-setback-2-not-past-r2-rollingsc): setback too short
- [fillets-every-box-corner-three-edges-r3-curvature-setback-3-5.sc](triage/library.md#fillets-every-box-corner-three-edges-r3-curvature-setback-3-5sc): setback too short
- [fillets-every-box-corner-three-edges-r3-curvature-setback-3-refused.sc](triage/library.md#fillets-every-box-corner-three-edges-r3-curvature-setback-3-refusedsc): setback too short
- [fillets-every-fillet-after-fillet-curvature-front-then-side-r3.sc](triage/library.md#fillets-every-fillet-after-fillet-curvature-front-then-side-r3sc): round larger than the curve it follows
- [fillets-every-fillet-after-fillet-curvature-front-then-side-r3-partial-chain.sc](triage/library.md#fillets-every-fillet-after-fillet-curvature-front-then-side-r3-partial-chainsc): edge continues smoothly into one that is not picked
- [ladder-07-fillets-016-corner-three-sequential-r5-r3-r7.sc](triage/library.md#ladder-07-fillets-016-corner-three-sequential-r5-r3-r7sc): smooth edge picked
- [ladder-07-fillets-018-corner-three-sequential-r5-r3-r2.sc](triage/library.md#ladder-07-fillets-018-corner-three-sequential-r5-r3-r2sc): smooth edge picked
- [ladder-07-fillets-020-corner-three-sequential-r5-r3-r7-partial-chain.sc](triage/library.md#ladder-07-fillets-020-corner-three-sequential-r5-r3-r7-partial-chainsc): round larger than the curve it follows
- [fillets-1207-fillet-bar-top-edge-after-boss-arc-round-partial-chain.sc](triage/library.md#fillets-1207-fillet-bar-top-edge-after-boss-arc-round-partial-chainsc): edge continues smoothly into one that is not picked
- [round-both-pieces-0.69.0-Rd-1.3.sc](triage/solidcraft-designs.md#round-both-pieces-0690-rd-13sc): a round wider than the gap beside it

## Root causes

| Root cause | What goes wrong | Files | Verdicts |
|---|---|---|---|
| A corner patch of the ball is used up | Three unequal blends must meet where a small patch has vanished. scx only closes equal ones. | 64 | 41 wrong refusal, 23 not built yet |
| Hole rim or side edges running onto earlier blends | The blend's end meets very short or nearly tangent edges left by earlier blends. | 58 | 16 wrong refusal, 42 not built yet |
| The post's seam runs under the blend | A blend crosses the line where a round post's surface closes on itself, and scx does not split or move that line correctly. | 54 | 47 wrong refusal, 7 not built yet |
| The post's seam ends beside a corner | The seam splits off a tiny piece of edge next to a corner, and scx mistakes the seam point for a corner of its own. | 38 | 14 wrong refusal, 24 not built yet |
| Wrong meeting point at the corner of the flat top | Two contact lines meet twice and scx takes the far meeting. | 21 | 21 wrong refusal |
| Exact coincidences on the disc | Round, bite and thickness equal each other (or differ by microns), and scx's case rules leave a hole there. | 18 | 8 wrong refusal, 10 not built yet |
| The ball's seam runs through a corner blend | As with the post: the seam lies under the corner blend. | 16 | 16 wrong refusal |
| Neighbouring blends must trim each other | Two blends run almost along each other and the trim line is not found. | 15 | 2 wrong refusal, 13 not built yet |
| Contact line along an inner line of a free-form wall | A proof fails at a patch boundary of a NURBS surface. | 15 | 15 not built yet |
| The cut comes down to the base's rim | The blend must run over a round rim onto the base, which is not built. | 13 | 1 wrong refusal, 12 not built yet |
| Smooth (G2) rounds and patches at corners | The mitre or patch between free-form surfaces is not proven or does not converge. | 12 | 12 not built yet |
| Rounds of one loop must trim each other | Two rounds run almost along each other and the trim line is not found. | 10 | 1 wrong refusal, 9 not built yet |
| A sliver of flat top that the blend should swallow | scx tries to fit the blend onto a face a few hundredths of a mm wide. | 8 | 5 wrong refusal, 3 not built yet |
| An outside and an inside edge leaving in one direction | Their rounds' contact lines cross before the corner; not built. | 7 | 7 not built yet |
| Setback too short | A real limit of the corner patch. | 6 | 6 genuine |
| Corner fill that takes only flat faces and straight edges | A missing feature. | 5 | 5 not built yet |
| A pin or hole in the way of a round | scx handles "before it" and "past it", but not all states between. | 5 | 2 wrong refusal, 3 not built yet |
| Overflow at a corner or curved edge | The round must run over a curved edge or a face of about its own width. | 5 | 1 wrong refusal, 4 not built yet |
| Rim blend rolling onto an earlier round | Continuing onto the next smooth face is not built. | 4 | 2 wrong refusal, 2 not built yet |
| Overlapping rounds between two working sizes | Rounds over half the box's width overlap. scx allows it at 3 and 4 mm but not between. | 4 | 4 wrong refusal |
| Round larger than the wall or face allows | A real size limit. | 3 | 3 genuine |
| Smooth edge picked | Nothing to round. | 3 | 3 genuine |
| A false fold at a near-cusp | The ball's path wobbles and scx reads it as a fold. | 3 | 3 wrong refusal |
| Overflow over a curved edge | The overflow step exists only for straight edges. | 3 | 3 not built yet |
| Two rounds touch along their mitre | Near tangency: the line between two rounds cannot be proven. | 3 | 3 not built yet |
| A round wider than the gap beside it | The round cannot stop at the end of the picked piece. | 2 | 2 genuine |
| Impossible chamfer input | A real input error. | 2 | 2 genuine |
| Automatic setback too short at a tip | The message asks for a setting that is not accepted. | 2 | 2 wrong refusal |
| Round larger than the curve it follows | A real limit of curvature. | 2 | 2 genuine |
| Edge continues smoothly into one that is not picked | The round cannot stop there. | 2 | 2 genuine |
| A flat ring of zero width | scx keeps a face it should drop. | 2 | 2 not built yet |
| Option not combined yet | No geometry involved. | 2 | 2 not built yet |
| The finished draft misses a tolerance | scx builds the blend, then rejects it for a tiny inaccuracy. | 2 | 2 wrong refusal |
| End cut without a formula | A free-form round cut by an end face needs an intersection that is not connected yet. | 2 | 2 not built yet |
| A false size limit from the bite | scx stops because the round passes over the whole bite, although larger rounds work. | 2 | 2 wrong refusal |
| Hole touching the bottom face | A numerical failure at single sizes, reported as a false size limit. | 2 | 2 wrong refusal |
| Chamfer foot touching the bottom circle | Known bug PF5548: a tangential touch where scx needs a crossing. | 2 | 1 wrong refusal, 1 not built yet |
| Edge ending at a sphere's pole | A point with many coordinates is read as a gap. | 1 | 1 wrong refusal |
| Round at the foot of a tilted boss | The end passes a short side edge. | 1 | 1 wrong refusal |
| Round ending on two others | Only one kind of end crossing is built. | 1 | 1 not built yet |
| Chamfer foot passing onto the next face | The foot crosses onto the left face; documented as not built. | 1 | 1 not built yet |
| Rounds as wide as the part | The two rounds use up the flat between them. | 1 | 1 unclear |
| Two end points coincide at one cutter size | A short closing edge finds neither contact line at one exact proportion. | 1 | 1 wrong refusal |
| Ball path folding along a spline | A local fold is seen in the path of the ball. | 1 | 1 wrong refusal |
| End cut nearly tangent | The cut at the round's end is nearly tangent to it. | 1 | 1 not built yet |
| Mitre of two chamfers on the groove | Near tangency, reported as a false size limit. | 1 | 1 not built yet |

## Points to know

- **Do not trust "the largest that fits is N".** In 28 files a larger size than N builds.
- **"Too large" is often not about size.** When scx cannot build a blend it tries smaller sizes and reports the first one that works as the limit.
- **Two results that build look wrong.** `gaps/fillet-pin-on-low-step-0.69.0-Fillet1-0.3.sc` set to exactly 0.5 mm builds with a volume 0.096 mm³ too small and no warning. `round-both-pieces-0.69.0` at about 1.76 mm and above rounds both pieces of an edge although only one was picked.
- **Many files share a cause.** The post's seam alone is behind 92 files, in two forms: a blend that crosses it, and a seam that ends beside a corner.

## Limits of this triage

- The causes come from scx's error codes, its source comments and documents, and measurements on the refused bodies. I did not step through the kernel in a debugger, so the exact failing line of code is not identified.
- For the sizes between two working ones, a working neighbour on each side is itself the main reason to doubt the refusal. It is strong evidence, not proof, unless the entry says so.
- OpenCascade results count only where its body is valid and its volume agrees within 2%. It does not detect every self-crossing body.
- For overlapping blends I used scx's own rule (they cut each other in a sharp line). A CAD system with a stricter rule would call some of these refusals fair.

## All entries

- [The 41 library designs](triage/library.md) (41)
- [SolidCraft's own designs, sizes between two that build](triage/solidcraft-designs.md) (27)
- [Angled corner block](triage/angled_corner_block.md) (60)
- [Cube cut to a ball](triage/box_sphere_cap.md) (79)
- [Loft from a concave square to a circle](triage/concave_square_loft.md) (23)
- [Disc with a bite in its rim](triage/disc_rim_overflow.md) (20)
- [Hole rim over an earlier round](triage/hole_rim_over_round.md) (7)
- [Post cut across by a cylinder](triage/post_cross_cut_seam.md) (93)
- [Cone cut by a slanted plane](triage/slanted_cut.md) (45)
- [Box standing out of a ball](triage/sphere_box.md) (30)
- [Groove around a trimmed cube](triage/torus_groove_rim.md) (1)
- [triage.csv](triage.csv): one line per file, for sorting and filtering

Written by `tools/triage/triage.py` from the measurements in `tools/triage/evidence/`, for SolidCraft c89d3e60fb with scx 5b4f230ebd.
