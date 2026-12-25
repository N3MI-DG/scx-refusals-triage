# The 41 library designs

41 refused files: 19 genuine, 4 wrong refusal, 18 not built yet. What the verdicts mean is explained in [TRIAGE.md](../TRIAGE.md).

| Root cause | Files |
|---|---|
| Setback too short: A real limit of the corner patch. | 6 |
| Corner fill that takes only flat faces and straight edges: A missing feature. | 5 |
| Smooth (G2) rounds and patches at corners: The mitre or patch between free-form surfaces is not proven or does not converge. | 4 |
| An outside and an inside edge leaving in one direction: Their rounds' contact lines cross before the corner; not built. | 4 |
| Round larger than the wall or face allows: A real size limit. | 3 |
| Smooth edge picked: Nothing to round. | 3 |
| Impossible chamfer input: A real input error. | 2 |
| Automatic setback too short at a tip: The message asks for a setting that is not accepted. | 2 |
| Round larger than the curve it follows: A real limit of curvature. | 2 |
| Edge continues smoothly into one that is not picked: The round cannot stop there. | 2 |
| A flat ring of zero width: scx keeps a face it should drop. | 2 |
| Option not combined yet: No geometry involved. | 2 |
| Edge ending at a sphere's pole: A point with many coordinates is read as a gap. | 1 |
| A round wider than the gap beside it: The round cannot stop at the end of the picked piece. | 1 |
| Round at the foot of a tilted boss: The end passes a short side edge. | 1 |
| Round ending on two others: Only one kind of end crossing is built. | 1 |

## Setback too short

### fillets-9-fillet-corner-setback-1-5-not-past-r2-curvature.sc

**Genuine** (proven) · file `geometry/fillets-9-fillet-corner-setback-1-5-not-past-r2-curvature.sc`

A box corner with three 2 mm rounds, a smooth (G2) corner and a setback of 1.5 mm.

**Message**

```text
invalid input: the setback must be more than 2 mm at the corner (60.000, 40.000, 20.000): the rounds' contact lines meet 2 mm from it along its edges, and the corner's patch starts past that
```

**What caused it.** Three 2 mm rounds meet at the box corner and SolidCraft fills the corner with a patch that starts at the 'setback' distance from it. The rounds' contact lines meet exactly 2 mm from the corner, so a patch must start further out than that. A setback of 1.5 mm asks for a patch that starts where the rounds are still overlapping. No such patch exists, and the message gives the exact limit.

**Why this verdict**

- Each edge alone builds, and rounds of 0.5 and 1 mm build with the same setback.
- SolidCraft's test expects the refusal.

**The message itself:** accurate.

### fillets-9-fillet-corner-setback-1-5-not-past-r2-rolling.sc

**Genuine** (proven) · file `geometry/fillets-9-fillet-corner-setback-1-5-not-past-r2-rolling.sc`

A box corner with three 2 mm rounds, a rolling-ball corner and a setback of 1.5 mm.

**Message**

```text
invalid input: the setback must be more than 2 mm at the corner (60.000, 40.000, 20.000): the rounds' contact lines meet 2 mm from it along its edges, and the corner's patch starts past that
```

**What caused it.** Three 2 mm rounds meet at the box corner and SolidCraft fills the corner with a patch that starts at the 'setback' distance from it. The rounds' contact lines meet exactly 2 mm from the corner, so a patch must start further out than that. A setback of 1.5 mm asks for a patch that starts where the rounds are still overlapping. No such patch exists, and the message gives the exact limit.

**Why this verdict**

- Each edge alone builds, and rounds of 0.5 and 1 mm build with the same setback.
- SolidCraft's test expects the refusal.

**The message itself:** accurate.

### fillets-9-fillet-corner-setback-2-not-past-r2-curvature.sc

**Genuine** (proven) · file `geometry/fillets-9-fillet-corner-setback-2-not-past-r2-curvature.sc`

A box corner with three 2 mm rounds, a smooth (G2) corner and a setback of 2 mm.

**Message**

```text
invalid input: the setback must be more than 2 mm at the corner (60.000, 40.000, 20.000): the rounds' contact lines meet 2 mm from it along its edges, and the corner's patch starts past that
```

**What caused it.** Three 2 mm rounds meet at the box corner and SolidCraft fills the corner with a patch that starts at the 'setback' distance from it. The rounds' contact lines meet exactly 2 mm from the corner, so a patch must start further out than that. A setback of exactly 2 mm asks for a patch that starts where the rounds are still overlapping. No such patch exists, and the message gives the exact limit.

**Why this verdict**

- Each edge alone builds.
- SolidCraft's test expects the refusal.

**The message itself:** accurate.

### fillets-9-fillet-corner-setback-2-not-past-r2-rolling.sc

**Genuine** (proven) · file `geometry/fillets-9-fillet-corner-setback-2-not-past-r2-rolling.sc`

A box corner with three 2 mm rounds, a rolling-ball corner and a setback of 2 mm.

**Message**

```text
invalid input: the setback must be more than 2 mm at the corner (60.000, 40.000, 20.000): the rounds' contact lines meet 2 mm from it along its edges, and the corner's patch starts past that
```

**What caused it.** Three 2 mm rounds meet at the box corner and SolidCraft fills the corner with a patch that starts at the 'setback' distance from it. The rounds' contact lines meet exactly 2 mm from the corner, so a patch must start further out than that. A setback of exactly 2 mm asks for a patch that starts where the rounds are still overlapping. No such patch exists, and the message gives the exact limit.

**Why this verdict**

- Rounds of 0.5, 1 and 1.5 mm build with the same setback.
- SolidCraft's test expects the refusal.

**The message itself:** accurate.

### fillets-every-box-corner-three-edges-r3-curvature-setback-3-5.sc

**Genuine** (strong) · file `geometry/fillets-every-box-corner-three-edges-r3-curvature-setback-3-5.sc`

A box corner with three 3 mm rounds, a smooth (G2) corner and a setback of 3.5 mm.

**Message**

```text
invalid input: the setback at (40.000, 30.000, 20.000) of the fillet with open setback corners is too short for its corner's fill: the fill needs a setback of at least 3.5595 mm
```

**What caused it.** The setback is past the 3 mm where the rounds meet, but the smooth patch also needs room to bend without folding. scx works out that it needs 3.5595 mm.

**Why this verdict**

- SolidCraft's test expects the refusal.
- The same setback works with rounds up to 2.7 mm. A patch at 3.5 mm may exist in theory, but this one could not be proven free of folds.

**The message itself:** accurate and useful.

### fillets-every-box-corner-three-edges-r3-curvature-setback-3-refused.sc

**Genuine** (proven) · file `geometry/fillets-every-box-corner-three-edges-r3-curvature-setback-3-refused.sc`

A box corner with three 3 mm rounds, a smooth (G2) corner and a setback of 3 mm.

**Message**

```text
invalid input: the setback must be more than 3 mm at the corner (40.000, 30.000, 20.000): the rounds' contact lines meet 3 mm from it along its edges, and the corner's patch starts past that
```

**What caused it.** The rounds' contact lines meet exactly 3 mm from the corner. A patch that starts at 3 mm has nothing to start from.

**Why this verdict**

- SolidCraft's test expects the refusal.
- Rounds up to 2.25 mm build with this setback.

**The message itself:** accurate.

## Corner fill that takes only flat faces and straight edges

### drafted-tray-chamfer-round-0.69.0.sc

**Not built yet** (proven) · file `unsupported/drafted-tray-chamfer-round-0.69.0.sc`

A 100 x 70 tray with sides tapered 5°, 10 mm rounds on its uprights and a 3 mm chamfer around the bottom. The upper edge of the chamfer gets a 1 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At each tray corner a straight edge runs into an arc, and because of the taper the two meet with a slight kink. That corner needs a fill. The general corner fill only takes rounds between two flat faces along a straight line, and the arc's round lies on cones.

**Why this verdict**

- SolidCraft's test expects 69,230.8489 mm³ and 26 faces. OpenCascade builds exactly that volume (69,230.8490 mm³).
- It is refused at every size from 0.25 to 2 mm, so this is a missing feature.

**The message itself:** honest.

### fillets-cov-fillet-g2-corner-beside-a-cylinder.sc

**Not built yet** (strong) · file `unsupported/fillets-cov-fillet-g2-corner-beside-a-cylinder.sc`

The corner of a half cylinder's top, where an arc, a straight edge and an upright edge meet. All three get 2 mm G2 rounds.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet with open setback corners (blend_via_setback): the corner at the vertex is a ball corner of equal rounds, for the vertex blend: a round's section is not a circle, a hole the fill does not take yet
```

**What caused it.** The corner patch only accepts rounds with a circular cross-section. G2 rounds have a different one, and one of these also runs along an arc.

**Why this verdict**

- It is refused at every size from 0.5 to 4 mm, so it is a missing feature, not a size limit.
- SolidCraft's test expects a solid. OpenCascade builds this corner with ordinary rounds.

**The message itself:** honest.

### reduced-tunnel-round-0.7-offset-top-0.69.0.sc

**Not built yet** (likely) · file `unsupported/reduced-tunnel-round-0.7-offset-top-0.69.0.sc`

A small block with a slanted tunnel. The rim of the tunnel gets a 0.7 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet (failing edge: pick #1/3 at (-0.052, 0.000, 0.600))
```

**What caused it.** The rim runs up the tunnel's side and over its slanted arch. Where the side meets the arch the rim turns by a tiny angle, and the end wall is turned 3 degrees, so a thin sliver lies there. The two rounds need a filled corner. The general corner fill only takes rounds between two flat faces along a straight line, and the arch is curved.

**Why this verdict**

- It is refused at every size from 0.175 to 1.05 mm and for each edge on its own, so it is a missing feature, not a size limit.
- The same rim at 0.3 mm is expected to build by SolidCraft's test. For 0.7 mm the saved file had fallen back to a much smaller size, so whether the full 0.7 mm fits is not known.

**The message itself:** honest.

### reduced-tunnel-round-offset-top-0.69.0.sc

**Not built yet** (strong) · file `unsupported/reduced-tunnel-round-offset-top-0.69.0.sc`

A small block with a slanted tunnel. The rim of the tunnel gets a 0.3 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet (failing edge: pick #1/3 at (-0.052, 0.000, 0.600))
```

**What caused it.** The rim runs up the tunnel's side and over its slanted arch. Where the side meets the arch the rim turns by a tiny angle, and the end wall is turned 3 degrees, so a thin sliver lies there. The two rounds need a filled corner. The general corner fill only takes rounds between two flat faces along a straight line, and the arch is curved.

**Why this verdict**

- SolidCraft's own test expects the 0.3 mm round to build (about 0.118 mm³ removed, 11 faces).
- It is refused at every size tried from a quarter to double, and for each edge on its own. So this is a missing feature, not a size limit.

**The message itself:** honest.

### tunnel-rim-round-0.69.0.sc

**Not built yet** (strong) · file `unsupported/tunnel-rim-round-0.69.0.sc`

A small block with a slanted tunnel. The rim of the tunnel gets a 0.3 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet (failing edge: pick #1/3 at (-0.052, 0.000, 0.600))
```

**What caused it.** The rim runs up the tunnel's side and over its slanted arch. Where the side meets the arch the rim turns by a tiny angle, and the end wall is turned 3 degrees, so a thin sliver lies there. The two rounds need a filled corner. The general corner fill only takes rounds between two flat faces along a straight line, and the arch is curved.

**Why this verdict**

- SolidCraft's own test expects the 0.3 mm round to build (about 0.118 mm³ removed, 11 faces).
- It is refused at every size tried from a quarter to double, and for each edge on its own. So this is a missing feature, not a size limit.

**The message itself:** honest.

## Smooth (G2) rounds and patches at corners

### curvature-rounds-arc-and-chord-135-0.69.0.sc

**Not built yet** (strong) · file `unsupported/curvature-rounds-arc-and-chord-135-0.69.0.sc`

A bar whose outline has an arc and a chord at 135°. The top rim gets a 1 mm G2 round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the G2 fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a region of size 0.00000997496338328574 at (-7.07106781163523, 7.071067812421337, 18.99707438390542) is neither proved apart nor loop-free
```

**What caused it.** Where the arc meets the chord the two rounds are cut against each other along a mitre line. These rounds are free-form surfaces and leave the top almost tangentially, so near the start of that line they lie practically on top of each other. In a spot 0.01 µm across scx cannot prove how they cross.

**Why this verdict**

- SolidCraft's test expects the design to rebuild to the solid that was saved.
- Other sizes build (0.925 and 1.35 mm), and OpenCascade agrees with those volumes to about 0.1%.

**The message itself:** honest, but very technical.

### curvature-rounds-arc-and-chord-90-0.69.0.sc

**Not built yet** (strong) · file `unsupported/curvature-rounds-arc-and-chord-90-0.69.0.sc`

A bar whose outline has an arc and a chord at 90°. The top rim gets a 0.5 mm G2 round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the G2 fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a region of size 0.000007502697865646724 at (0.0000000000000032146643388342577, 10, 19.499936226410682) is neither proved apart nor loop-free
```

**What caused it.** The same mitre problem as at 135°: near the start of the line the two rounds lie practically on top of each other, and in a spot 0.0075 µm across scx cannot prove how they cross.

**Why this verdict**

- A size 0.1% larger builds, as do 0.125 and 0.625 mm. Each edge alone builds as well.
- SolidCraft's test expects a solid.

**The message itself:** honest, but very technical.

### curvature-rounds-arc-and-chord-refused-0.69.0.sc

**Not built yet** (strong) · file `unsupported/curvature-rounds-arc-and-chord-refused-0.69.0.sc`

The 135° bar with a 2 mm G2 round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the G2 fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a region of size 0.000009985675088586277 at (-7.071067811794122, 7.071067812037736, 17.996330641148656) is neither proved apart nor loop-free
```

**What caused it.** The same mitre problem as at 1 mm: near the start of the line the two rounds lie practically on top of each other, and in a spot 0.01 µm across scx cannot prove how they cross.

**Why this verdict**

- Each edge alone builds at 2 mm, and 0.5 mm builds on both.
- SolidCraft's test expects a solid, although an earlier release refused it (hence the file's name).

**The message itself:** honest, but very technical.

### fillets-cov-fillet-g2-mixed-corner.sc

**Not built yet** (strong) · file `unsupported/fillets-cov-fillet-g2-mixed-corner.sc`

The corner of a step where one inside edge and two outside edges meet. All three get 2 mm G2 rounds.

**Message**

```text
invalid input: cannot patch the loop: a hole of 9 edges: patch: unsupported: patch_match_short
```

**What caused it.** With one inside and two outside rounds the corner leaves a hole with 9 sides that has to be filled smoothly. The patch solver does not reach the accuracy it needs ('patch_match_short') for a hole of this shape.

**Why this verdict**

- Each of the three edges alone builds. All three together are refused at every size from 0.5 to 4 mm.
- SolidCraft's test expects a solid.

**The message itself:** poor wording: 'invalid input' blames the user, but the input is fine.

## An outside and an inside edge leaving in one direction

### fillets-report-fillet-concave-arc-and-front-top-edge-together-r5-solver-residues.sc

**Not built yet** (likely) · file `unsupported/fillets-report-fillet-concave-arc-and-front-top-edge-together-r5-solver-residues.sc`

Part of a test peg reported by a user: an inside arc and the front top edge get 5 mm rounds together.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_rails_cross): the blends of two edges leave the vertex along one tangent, one convex and one concave: their rails cross before the corner, which is not built (research 80, BL35j) (failing edge: pick #2/2 at (21.070, 0.058, 10.000))
```

**What caused it.** An outside edge and an inside edge leave the corner in the same direction (they are tangent there). The outside round removes material and the inside round adds it, so their contact lines cross each other before they reach the corner. scx's own documents list this arrangement as not built.

**Why this verdict**

- SolidCraft's test expects a solid and lists sizes above 4 mm as a known limit.
- OpenCascade's results at this corner are invalid, so I have no independent proof at this size.

**The message itself:** honest.

### fillets-report-fillet-concave-arc-and-front-top-edge-together-r7-solver-residues.sc

**Not built yet** (likely) · file `unsupported/fillets-report-fillet-concave-arc-and-front-top-edge-together-r7-solver-residues.sc`

The same test peg with 7 mm rounds.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_rails_cross): the blends of two edges leave the vertex along one tangent, one convex and one concave: their rails cross before the corner, which is not built (research 80, BL35j) (failing edge: pick #2/2 at (21.070, 0.058, 10.000))
```

**What caused it.** An outside edge and an inside edge leave the corner in the same direction (they are tangent there). The outside round removes material and the inside round adds it, so their contact lines cross each other before they reach the corner. scx's own documents list this arrangement as not built.

**Why this verdict**

- SolidCraft's test expects a solid and lists sizes above 4 mm as a known limit.
- OpenCascade's results at this corner are mostly invalid, so I have no independent proof at this size.

**The message itself:** honest.

### fillets-report-peg-front-and-concave-rounds-together-r5.sc

**Not built yet** (likely) · file `unsupported/fillets-report-peg-front-and-concave-rounds-together-r5.sc`

The whole test peg: its front top edge and the inside arc where the top meets the cylinder, rounded 5 mm together.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_rails_cross): the blends of two edges leave the vertex along one tangent, one convex and one concave: their rails cross before the corner, which is not built (research 80, BL35j) (failing edge: pick #1/2 at (20.000, 0.000, 10.000))
```

**What caused it.** An outside edge and an inside edge leave the corner in the same direction (they are tangent there). The outside round removes material and the inside round adds it, so their contact lines cross each other before they reach the corner. scx's own documents list this arrangement as not built.

**Why this verdict**

- 1.25, 2.5 and 3.75 mm build; 4.5 mm and more are refused.
- SolidCraft's test expects a solid and lists sizes above 4 mm as a known limit.

**The message itself:** honest.

### ski-holder-slot-rounds-refused-0.69.0.sc

**Not built yet** (strong) · file `unsupported/ski-holder-slot-rounds-refused-0.69.0.sc`

A slotted plate imported from STEP (585 faces). Every edge of the top face gets a 0.1 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_rails_cross): the blends of two edges leave the vertex along one tangent, one convex and one concave: their rails cross before the corner, which is not built (research 80, BL35j); rolling one round over the other was tried first: the round ending on two end faces at the vertex is not built: chain 0's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector
```

**What caused it.** An outside edge and an inside edge leave the corner in the same direction (they are tangent there). The outside round removes material and the inside round adds it, so their contact lines cross each other before they reach the corner. scx's own documents list this arrangement as not built. The slots produce this at several corners, where a face narrows to nothing between the two edges.

**Why this verdict**

- 0.025 and 0.05 mm build. SolidCraft's test expects 279971.766 mm³ at 0.1 mm.

**The message itself:** honest.

## Round larger than the wall or face allows

### fillets-1668-fillet-outer-top-edge-of-thin-wall-r7-past-inside-corner.sc

**Genuine** (proven) · file `geometry/fillets-1668-fillet-outer-top-edge-of-thin-wall-r7-past-inside-corner.sc`

An open box with 2 mm walls. One outer top edge gets a 7 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow, at (0.000, 29.899, 40.000): the blend would break through a wall into the hollow behind it and open the part (the blend face of an edge breaks through the wall behind it); it builds at a radius of 6.818427 mm
```

**What caused it.** The round of the outer edge comes nearer to the sharp inside corner as it grows. For a 2 mm wall it reaches it at 2√2/(√2−1) = 6.828 mm. At 7 mm it would cut a slit into the hollow.

**Why this verdict**

- The limit follows from the wall thickness alone. scx names 6.818 mm, just under it.
- SolidCraft's test expects the refusal.
- OpenCascade does build 7 mm, but its body really is cut open along the wall. That confirms the refusal.

**The message itself:** accurate.

### fillets-2852-fillet-outer-round-r30-past-inner-round-refused.sc

**Genuine** (strong) · file `geometry/fillets-2852-fillet-outer-round-r30-past-inner-round-refused.sc`

A U-shaped shell 60 x 20 x 50 with 3 mm walls and 15 mm rounds inside. Its outside edges get 30 mm rounds.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow, at (16.829, 10.000, 46.954): the blend would break through a wall into the hollow behind it and open the part (the blend face of an edge breaks through the wall behind it); it builds at a radius of 25.232641 mm
```

**What caused it.** The outside rounds have a much larger radius than the inside ones, so near the corner they cut through the 3 mm wall into the hollow. The top plate would be cut off from the walls.

**Why this verdict**

- SolidCraft's test expects the refusal.
- scx names 25.23 mm as the limit. It builds 22.5 mm and refuses 27 mm.

**The message itself:** accurate.

### fillets-477-fillet-cube-corner-rounds-as-wide-as-faces-refused.sc

**Genuine** (strong) · file `geometry/fillets-477-fillet-cube-corner-rounds-as-wide-as-faces-refused.sc`

A 20 mm cube. Three edges at one corner get 20 mm rounds.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow; the largest radius that fits is 19.99 mm
```

**What caused it.** The rounds are exactly as wide as the faces, so at 20 mm the flat faces shrink to nothing.

**Why this verdict**

- SolidCraft's test expects the refusal. scx names 19.99 mm as the largest size.
- The exact 20 mm body (part of a ball) could be described, but as a limiting case with faces of zero width. OpenCascade fails there too.

**The message itself:** accurate.

## Smooth edge picked

### fillets-896-fillet-smooth-seam-refused.sc

**Genuine** (proven) · file `geometry/fillets-896-fillet-smooth-seam-refused.sc`

A block with a rounded edge. The line where that round runs into the flat top is picked for a 1 mm round.

**Message**

```text
invalid input: the edge at (20.000, 3.000, 20.000) is smooth: its faces meet tangentially, so there is nothing to round
```

**What caused it.** The two faces already meet smoothly along that line, so there is no corner to round.

**Why this verdict**

- SolidCraft's test expects the refusal, and OpenCascade finds nothing to round either.

**The message itself:** accurate.

### ladder-07-fillets-016-corner-three-sequential-r5-r3-r7.sc

**Genuine** (proven) · file `geometry/ladder-07-fillets-016-corner-three-sequential-r5-r3-r7.sc`

A box corner with a 5 mm and a 3 mm round on its two top edges. The upright edge under them is then picked for 7 mm.

**Message**

```text
invalid input: the edge at (57.000, 40.000, 7.500) is smooth: its faces meet tangentially, so there is nothing to round
```

**What caused it.** The 3 mm round ran on along its tangent chain and has already rounded the upright edge. What was picked is the smooth line at the side of that round, and a smooth line has no corner to round.

**Why this verdict**

- It is refused at every size tried from 1.75 to 14 mm.
- SolidCraft's test expects the refusal.

**The message itself:** accurate.

### ladder-07-fillets-018-corner-three-sequential-r5-r3-r2.sc

**Genuine** (proven) · file `geometry/ladder-07-fillets-018-corner-three-sequential-r5-r3-r2.sc`

A box corner with a 5 mm and a 3 mm round on its two top edges. The upright edge under them is then picked for 2 mm.

**Message**

```text
invalid input: the edge at (57.000, 40.000, 7.500) is smooth: its faces meet tangentially, so there is nothing to round
```

**What caused it.** The 3 mm round ran on along its tangent chain and has already rounded the upright edge. What was picked is the smooth line at the side of that round, and a smooth line has no corner to round.

**Why this verdict**

- It is refused at every size tried from 0.5 to 4 mm.
- SolidCraft's test expects the refusal.

**The message itself:** accurate.

## Impossible chamfer input

### fillets-2893-chamfer-distance-and-angle-past-the-wall-refused.sc

**Genuine** (proven) · file `geometry/fillets-2893-chamfer-distance-and-angle-past-the-wall-refused.sc`

A cylinder of radius 10. Its top rim gets a chamfer of 2 mm across the top at 90.573°.

**Message**

```text
refused: the chamfer cannot be built on the faces beside its edge: at the edge: the chamfer's angle 1.580797063408824 at the edge is not below 1.5707963267948966, pi less the wedge (trace_size)
```

**What caused it.** A chamfer that starts on the top face and is steeper than 90° never meets the cylinder's wall. It runs outwards, away from the part. No chamfer exists at this angle.

**Why this verdict**

- The wedge between top and wall is 90°, so the angle must be below 90°. The message states the same rule in radians (1.5808 against 1.5708).

**The message itself:** accurate, but in radians.

### fillets-2893-chamfer-two-distances-past-the-top-refused.sc

**Genuine** (proven) · file `geometry/fillets-2893-chamfer-two-distances-past-the-top-refused.sc`

A cylinder of radius 10. Its top rim gets a chamfer of 12 mm across the top and 3 mm down the wall.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (a chain of ask 0: the face curves tighter than the offset 12 off it at the edge: an offset below 10 fits); the largest that fits is 0.833 times the distances given
```

**What caused it.** The top face is only 10 mm from rim to centre, so 12 mm across it goes past the centre.

**Why this verdict**

- The limit is the radius, 10 mm, and the message says so (0.833 x 12 = 10).

**The message itself:** accurate.

## Automatic setback too short at a tip

### fillets-cov-fillet-g2-five-edge-apex-corner.sc

**Wrong refusal** (strong) · file `geometry/fillets-cov-fillet-g2-five-edge-apex-corner.sc`

A five-sided pyramid whose slant edges get 2 mm G2 rounds that meet at the tip. No setback was given.

**Message**

```text
invalid input: the setback must be more than 3.5056 mm at the corner (0.000, 0.000, 30.000): the rounds' contact lines meet 3.5056 mm from it along its edges, and the corner's patch starts past that
```

**What caused it.** Five smooth rounds meet at a sharp tip and the corner patch has to start more than 3.5056 mm down the edges. Nobody set a setback, so SolidCraft used one of its own that is too short, and then asks the user for a longer one. But a setback cannot be set for this kind of round at all: SolidCraft refuses the setting. So the user cannot act on the message.

**Why this verdict**

- SolidCraft's own test expects a solid here.
- With an ordinary 2 mm round instead of the G2 round scx builds this corner (9464.9795 mm³), so there is room.
- I tried setbacks of 3.6, 4, 5 and 7 mm: each is rejected with 'corner setbacks are built for a constant-radius fillet only'.

**The message itself:** misleading: it asks for a setting SolidCraft does not accept here.

### fillets-cov-fillet-g2-four-edge-apex-corner.sc

**Wrong refusal** (strong) · file `geometry/fillets-cov-fillet-g2-four-edge-apex-corner.sc`

A four-sided pyramid whose slant edges get 2 mm G2 rounds that meet at the tip. No setback was given.

**Message**

```text
invalid input: the setback must be more than 3.9027 mm at the corner (0.000, 0.000, 30.000): the rounds' contact lines meet 3.9027 mm from it along its edges, and the corner's patch starts past that
```

**What caused it.** The same as the five-sided pyramid. The corner patch has to start more than 3.9027 mm down the edges, SolidCraft's automatic setback is shorter, and a setback cannot be set for this kind of round. The user cannot act on the message.

**Why this verdict**

- SolidCraft's own test expects a solid here.
- With an ordinary 2 mm round instead of the G2 round scx builds this corner (7920.4917 mm³), so there is room.
- I tried setbacks of 4, 5 and 7 mm: each is rejected with 'corner setbacks are built for a constant-radius fillet only'.

**The message itself:** misleading: it asks for a setting SolidCraft does not accept here.

## Round larger than the curve it follows

### fillets-every-fillet-after-fillet-curvature-front-then-side-r3.sc

**Genuine** (strong) · file `geometry/fillets-every-fillet-after-fillet-curvature-front-then-side-r3.sc`

A box with a 3 mm G2 round on its top front edge. The top side edge then gets the same round, and its tangent chain runs on around the end of the first round.

**Message**

```text
too large: the G2 fillet is larger than the faces beside its edges allow (a chain of ask 0: the face curves tighter than the offset 3 off it at the edge: an offset below 1.810776425962875 fits); the largest radius that fits is 1.810776 mm (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** The second round has to follow the curved end of the first one. That curve is tighter than 3 mm: its tightest place has a radius of 1.81 mm, and a 3 mm round on its inside would fold over itself.

**Why this verdict**

- SolidCraft's test expects the refusal, and the message names the same 1.8108 mm limit.
- OpenCascade does build an ordinary round here. It differs from the G2 round that was asked for, so it does not contradict the limit.

**The message itself:** accurate.

### ladder-07-fillets-020-corner-three-sequential-r5-r3-r7-partial-chain.sc

**Genuine** (strong) · file `geometry/ladder-07-fillets-020-corner-three-sequential-r5-r3-r7-partial-chain.sc`

A box corner with a 5 mm and a 3 mm round on its two top edges (the 3 mm on its edge alone). The upright edge gets a 7 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow (a chain of ask 0: the face curves tighter than the offset 7 off it at the edge; no size shown to build is named: the geometry limits the radius to 5 mm, and a smaller size may still fail) (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At its top, the 7 mm round has to follow the end curve of the 5 mm round. A 7 mm ball does not fit inside a 5 mm curve.

**Why this verdict**

- The message names 5 mm as the geometric limit. SolidCraft's test says 'the r7 cannot exist'.
- OpenCascade fails at 7 mm too.

**The message itself:** accurate.

## Edge continues smoothly into one that is not picked

### fillets-every-fillet-after-fillet-curvature-front-then-side-r3-partial-chain.sc

**Genuine** (likely) · file `geometry/fillets-every-fillet-after-fillet-curvature-front-then-side-r3-partial-chain.sc`

The same box, but the second 3 mm G2 round is asked for on the side edge alone, with the tangent chain off.

**Message**

```text
refused: the G2 fillet cannot be built on the faces beside its edge: the rail along the edge rolls on across the boundary edge where the edge continues tangentially into the next edge, which is not asked (trace_continues_tangentially) (a picked edge continues tangentially into the edge at (40.000, 0.906, 19.094), which is not blended with it, and the blend cannot end there: with tangent propagation on, tangent_chain: true, its tangent chain is blended as one)
```

**What caused it.** The picked edge runs smoothly into the next one, which is not picked. At 3 mm the round's contact line reaches past the end of the picked edge, so the round would need the next edge as well.

**Why this verdict**

- 2.99997 mm builds and 3 mm is refused: 3 mm is exactly the size of the first round, so the limit is real and lies right here.
- SolidCraft's test accepts either a solid or this refusal.

**The message itself:** accurate.

### fillets-1207-fillet-bar-top-edge-after-boss-arc-round-partial-chain.sc

**Genuine** (likely) · file `unsupported/fillets-1207-fillet-bar-top-edge-after-boss-arc-round-partial-chain.sc`

A bar with a round boss whose foot is rounded 2 mm. The bar's top edge, which runs smoothly into that round, gets 2 mm with the tangent chain off.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_stalled): a chain of ask 0: along the edge the march stalls at t = 0.12449899597994676: its step has shrunk to 0.0000000000001495814203679951 and the leg takes too many spans (a picked edge continues tangentially into the edge at (14.260, -15.000, 10.483), which is not blended with it, and the blend cannot end there: with tangent propagation on, tangent_chain: true, its tangent chain is blended as one)
```

**What caused it.** The picked edge continues smoothly into the earlier round, but that part is not picked. The round has to stop in the middle of a smooth line, just where the strip beside it narrows to nothing. scx follows it into this dead end and its steps shrink to zero.

**Why this verdict**

- SolidCraft's test accepts a refusal here, but wants it to say 'continues tangentially'.
- OpenCascade builds a body only because it always rounds the whole tangent chain, which is not what was asked.

**The message itself:** poor wording: 'the march stalls' hides the real reason, that the edge continues into one that is not picked.

## A flat ring of zero width

### fillets-29970-cone-rim-bore-d24-4-foot-then-top.sc

**Not built yet** (strong) · file `unsupported/fillets-29970-cone-rim-bore-d24-4-foot-then-top.sc`

A cone with a 24.4 mm bore. The top rim gets a 3 mm round after the foot was rounded.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_ring): the face is left a ring of no width between two closed edges
```

**What caused it.** The 3 mm round ends exactly on the bore's rim (radius 12.2). The flat ring between them has zero width. scx keeps the ring and refuses, instead of dropping it and joining the round to the bore directly.

**Why this verdict**

- 1.5 mm builds in OpenCascade, but it fails at 3 mm too: this is a well-known hard case.
- SolidCraft's test expects a solid.

**The message itself:** honest.

### fillets-29970-cone-rim-bore-d24-4-top-then-foot.sc

**Not built yet** (proven) · file `unsupported/fillets-29970-cone-rim-bore-d24-4-top-then-foot.sc`

A cone with a 24.4 mm bore, rounded 3 mm at the top rim first and then at the foot.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_ring): the face is left a ring of no width between two closed edges
```

**What caused it.** The 3 mm round ends exactly on the bore's rim (radius 12.2). The flat ring between them has zero width. scx keeps the ring and refuses, instead of dropping it and joining the round to the bore directly.

**Why this verdict**

- The solid has an exact volume, 48156.636758 mm³ in SolidCraft's test, which expects it to build.

**The message itself:** honest.

## Option not combined yet

### fillets-9-fillet-corner-curvature-with-reduce-fit.sc

**Not built yet** (strong) · file `unsupported/fillets-9-fillet-corner-curvature-with-reduce-fit.sc`

A box corner with three 2 mm rounds and a smooth (G2) corner, with the fit option set to 'reduce'.

**Message**

```text
a G2 corner is built for a constant-radius fillet (type: constant, fit: exact) only
```

**What caused it.** No geometry is involved. SolidCraft offers the smooth corner only together with the 'exact' fit. The size fits as it is, so 'reduce' would have had nothing to do.

**Why this verdict**

- I switched the fit to 'exact' in this file and it builds (47897.9678 mm³). SolidCraft's test expects a solid here.

**The message itself:** honest and useful.

### fillets-9-fillet-corner-curvature-with-taper-fit.sc

**Not built yet** (strong) · file `unsupported/fillets-9-fillet-corner-curvature-with-taper-fit.sc`

A box corner with three 2 mm rounds and a smooth (G2) corner, with the fit option set to 'taper'.

**Message**

```text
a G2 corner is built for a constant-radius fillet (type: constant, fit: exact) only
```

**What caused it.** No geometry is involved. SolidCraft offers the smooth corner only together with the 'exact' fit. The size fits as it is, so 'taper' would have had nothing to do.

**Why this verdict**

- I switched the fit to 'exact' in this file and it builds (47897.9678 mm³). SolidCraft's test expects a solid here.

**The message itself:** honest and useful.

## Edge ending at a sphere's pole

### pole-corner-round-0.69.0.sc

**Wrong refusal** (proven) · file `defect/pole-corner-round-0.69.0.sc`

A sphere of radius 50 joined with a 20 x 20 x 75 box, one upright edge of which leaves the sphere exactly at its pole. The three edges there get 4 mm rounds.

**Message**

```text
scx refuses the fillet (blend_finish): the blended draft is not a body: loop 0 of face f1 is open in uv after use 4: 0.9999999999993117 apart, more than 0.0000004111845058621918 (failing edge: pick #1/3 at (8.000, 0.000, 49.356))
```

**What caused it.** At a sphere's pole all lines of longitude run together, so one point has infinitely many (u, v) coordinates. One new edge ends there, and scx gives its two ends different longitudes. The outline looks open by 1.0 in surface coordinates although both ends are the same point in space, and scx rejects its own result.

**Why this verdict**

- SolidCraft's own test for this file expects it to rebuild to 534750.251572 mm³.
- The same corner placed on the sphere's equator builds with the same volume. Only the position of the pole differs.
- It is refused at all eight sizes tried from 1 to 8 mm, so size plays no part.

**The message itself:** internal error, no reason a user can act on.

## A round wider than the gap beside it

### round-both-pieces-0.69.0.sc

**Genuine** (strong) · file `defect/round-both-pieces-0.69.0.sc`

A 60 x 30 x 20 block with a slanted bore (radius 0.602) that breaks through the middle of a top edge and splits it in two. One piece is picked for a 1.304 mm round, tangent chain off.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The bore's opening is about 1.2 mm wide and the round is wider. It cannot stop at the end of the picked piece and would run across the opening into the other piece, which was not picked.

**Why this verdict**

- SolidCraft's test says: 'This build refuses the round, since it cannot stop at the end of the picked piece'.
- Sizes up to 0.98 mm build on the picked piece alone. From about 1.8 mm it builds again, but the volume shows that both pieces were rounded (1.956 mm removes 48.6 mm³, the amount for 59 mm of edge; the picked piece is 29.4 mm long). Those larger results are the doubtful ones.

**The message itself:** poor wording: it should say the round runs into an edge that is not picked.

## Round at the foot of a tilted boss

### fillets-cov-junction-boss-tilt-20-root-round.sc

**Wrong refusal** (likely) · file `geometry/fillets-cov-junction-boss-tilt-20-root-round.sc`

A cylinder of radius 6, tilted 20°, joined into a plate. The edge at its root gets a 1.5 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow: it runs past the side edge of the face it ends on (chain 0's faces: the rail along the edge passes over its side edge on the end face, an edge of the other convexity, and the round would run on past that face: a radius below 2.625141740004185e-1 mm fits); only a radius below 0.262514 mm can end there; the largest radius that fits is 0.262251 mm
```

**What caused it.** The tilted boss meets the plate in an ellipse. On the side towards which it leans, the round's end passes over the short side edge of the face it ends on. scx only ends a round inside that edge and gives the size at which it reaches it (0.262 mm) as the largest that fits.

**Why this verdict**

- SolidCraft's own test expects one valid body with a smooth round at 1.5 mm.
- I could not confirm it independently: OpenCascade fails here as well, at 1.5, 0.75 and 0.15 mm.

**The message itself:** doubtful: 0.262 mm is scx's own limit, not the part's.

## Round ending on two others

### pocket-corners-refused-0.69.0.sc

**Not built yet** (proven) · file `unsupported/pocket-corners-refused-0.69.0.sc`

A block with a 10 mm deep pocket whose rim is rounded 2 mm. The pocket's four upright corners then get 2 mm.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_end_faces): the round ending on two end faces at the vertex is not built: chain 0's faces: the end faces' shared edge does not cross the round along the edge at one point (a picked edge continues tangentially into the edge at (7.414, 7.414, 19.414), which is not blended with it, and the blend cannot end there: with tangent propagation on, tangent_chain: true, its tangent chain is blended as one)
```

**What caused it.** Each upright round ends at the top on the two rim rounds. The edge those two share runs straight into the new round instead of crossing it at one point. scx builds only the case with one clean crossing.

**Why this verdict**

- Each corner of radius 2 and height 8 gains (1−π/4)·2²·8 = 6.867 mm³, which is what SolidCraft's test expects.
- OpenCascade builds a valid body.

**The message itself:** honest.
