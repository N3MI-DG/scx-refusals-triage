# SolidCraft's own designs, sizes between two that build

27 refused files: 1 genuine, 6 wrong refusal, 19 not built yet, 1 unclear. What the verdicts mean is explained in [TRIAGE.md](../TRIAGE.md).

| Root cause | Files |
|---|---|
| Smooth (G2) rounds and patches at corners: The mitre or patch between free-form surfaces is not proven or does not converge. | 8 |
| A pin or hole in the way of a round: scx handles "before it" and "past it", but not all states between. | 5 |
| Overflow at a corner or curved edge: The round must run over a curved edge or a face of about its own width. | 5 |
| An outside and an inside edge leaving in one direction: Their rounds' contact lines cross before the corner; not built. | 3 |
| Hole touching the bottom face: A numerical failure at single sizes, reported as a false size limit. | 2 |
| Rounds as wide as the part: The two rounds use up the flat between them. | 1 |
| A round wider than the gap beside it: The round cannot stop at the end of the picked piece. | 1 |
| Ball path folding along a spline: A local fold is seen in the path of the ball. | 1 |
| End cut nearly tangent: The cut at the round's end is nearly tangent to it. | 1 |

## Smooth (G2) rounds and patches at corners

### curvature-rounds-arc-and-chord-135-0.69.0-Rim-1.1.sc

**Not built yet** (strong) · file `gaps/curvature-rounds-arc-and-chord-135-0.69.0-Rim-1.1.sc`

A bar whose outline has an arc and a straight chord. The top rim (one arc edge and one straight edge) gets a 1.1 mm curvature-continuous (G2) round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the G2 fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a region of size 0.000008236192904576 at (-7.071067811800681, 7.0710678120219015, 18.897712091560763) is neither proved apart nor loop-free
```

**What caused it.** Where the arc meets the chord, the two rounds are cut against each other along a mitre line. Curvature-continuous rounds are free-form surfaces that leave the top almost tangentially, so near the start of that line, at (-7.071, 7.071, 18.898), they lie practically on top of each other. In a spot 0.008 µm across scx cannot prove whether they cross once or not at all.

**Why this verdict**

- SolidCraft's own test expects this design to rebuild to the same solid as an earlier release saved.
- scx builds the same design at radius = 0.925 and at 1.35; it refuses from 0.928125 to 1.34688.

**The message itself:** honest: it says scx cannot build this.

### curvature-rounds-arc-and-chord-135-0.69.0-Rim-1.5.sc

**Not built yet** (strong) · file `gaps/curvature-rounds-arc-and-chord-135-0.69.0-Rim-1.5.sc`

A bar whose outline has an arc and a straight chord. The top rim (one arc edge and one straight edge) gets a 1.5 mm curvature-continuous (G2) round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the G2 fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a region of size 0.000007676812901813435 at (-7.071067811770255, 7.071067812095356, 18.496821164036824) is neither proved apart nor loop-free
```

**What caused it.** Where the arc meets the chord, the two rounds are cut against each other along a mitre line. Curvature-continuous rounds are free-form surfaces that leave the top almost tangentially, so near the start of that line, at (-7.071, 7.071, 18.497), they lie practically on top of each other. In a spot 0.008 µm across scx cannot prove whether they cross once or not at all.

**Why this verdict**

- SolidCraft's own test expects this design to rebuild to the same solid as an earlier release saved.
- scx builds the same design at radius = 1.4 and at 1.65; it refuses from 1.40312 to 1.64688.

**The message itself:** honest: it says scx cannot build this.

### curvature-rounds-arc-and-chord-135-0.69.0-Rim-1.8.sc

**Not built yet** (strong) · file `gaps/curvature-rounds-arc-and-chord-135-0.69.0-Rim-1.8.sc`

A bar whose outline has an arc and a straight chord. The top rim (one arc edge and one straight edge) gets a 1.8 mm curvature-continuous (G2) round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the G2 fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a region of size 0.000009806656406929903 at (-7.071067811742077, 7.071067812163385, 18.1961112776751) is neither proved apart nor loop-free
```

**What caused it.** Where the arc meets the chord, the two rounds are cut against each other along a mitre line. Curvature-continuous rounds are free-form surfaces that leave the top almost tangentially, so near the start of that line, at (-7.071, 7.071, 18.196), they lie practically on top of each other. In a spot 0.010 µm across scx cannot prove whether they cross once or not at all.

**Why this verdict**

- SolidCraft's own test expects this design to rebuild to the same solid as an earlier release saved.
- scx builds the same design at radius = 1.725 and at 1.85; it refuses from 1.72812 to 1.84688.

**The message itself:** honest: it says scx cannot build this.

### curvature-rounds-arc-and-chord-90-0.69.0-Rim-0.2.sc

**Not built yet** (strong) · file `gaps/curvature-rounds-arc-and-chord-90-0.69.0-Rim-0.2.sc`

A bar whose outline has an arc and a straight chord. The top rim (one arc edge and one straight edge) gets a 0.2 mm curvature-continuous (G2) round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the G2 fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a region of size 0.000008002855249600316 at (0.0000000000000031604639799799765, 10, 19.799960986949472) is neither proved apart nor loop-free
```

**What caused it.** Where the arc meets the chord, the two rounds are cut against each other along a mitre line. Curvature-continuous rounds are free-form surfaces that leave the top almost tangentially, so near the start of that line, at (0, 10.000, 19.800), they lie practically on top of each other. In a spot 0.008 µm across scx cannot prove whether they cross once or not at all.

**Why this verdict**

- SolidCraft's own test expects this design to rebuild to the same solid as an earlier release saved.
- scx builds the same design at radius = 0.192188 and at 0.275; it refuses from 0.19375 to 0.273438.
- Changing the refused feature's size by only +0.001% or -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.5 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### curvature-rounds-arc-and-chord-90-0.69.0-Rim-0.6.sc

**Not built yet** (strong) · file `gaps/curvature-rounds-arc-and-chord-90-0.69.0-Rim-0.6.sc`

A bar whose outline has an arc and a straight chord. The top rim (one arc edge and one straight edge) gets a 0.6 mm curvature-continuous (G2) round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the G2 fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a region of size 0.000009003237256166585 at (0.000000000000005034479734991913, 9.999999999999998, 19.399923471692823) is neither proved apart nor loop-free
```

**What caused it.** Where the arc meets the chord, the two rounds are cut against each other along a mitre line. Curvature-continuous rounds are free-form surfaces that leave the top almost tangentially, so near the start of that line, at (0, 10.000, 19.400), they lie practically on top of each other. In a spot 0.009 µm across scx cannot prove whether they cross once or not at all.

**Why this verdict**

- SolidCraft's own test expects this design to rebuild to the same solid as an earlier release saved.
- scx builds the same design at radius = 0.3 and at 0.898438; it refuses from 0.301563 to 0.896875.
- On the very same body, larger sizes build (1.1, 1.5 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### curvature-rounds-arc-and-chord-90-0.69.0-Rim-1.1.sc

**Not built yet** (strong) · file `gaps/curvature-rounds-arc-and-chord-90-0.69.0-Rim-1.1.sc`

A bar whose outline has an arc and a straight chord. The top rim (one arc edge and one straight edge) gets a 1.1 mm curvature-continuous (G2) round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the G2 fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a region of size 0.00000825289683703545 at (0.0000000000000025644541093234253, 10, 18.8998803295583) is neither proved apart nor loop-free
```

**What caused it.** Where the arc meets the chord, the two rounds are cut against each other along a mitre line. Curvature-continuous rounds are free-form surfaces that leave the top almost tangentially, so near the start of that line, at (0, 10.000, 18.900), they lie practically on top of each other. In a spot 0.008 µm across scx cannot prove whether they cross once or not at all.

**Why this verdict**

- SolidCraft's own test expects this design to rebuild to the same solid as an earlier release saved.
- scx builds the same design at radius = 0.9 and at 1.375; it refuses from 0.901563 to 1.37344.
- On the very same body, larger sizes build (1.25 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### curvature-rounds-arc-and-chord-refused-0.69.0-Rim-1.2.sc

**Not built yet** (strong) · file `gaps/curvature-rounds-arc-and-chord-refused-0.69.0-Rim-1.2.sc`

A bar whose outline has an arc and a straight chord. The top rim (one arc edge and one straight edge) gets a 1.2 mm curvature-continuous (G2) round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the G2 fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a region of size 0.000008984802075673315 at (-7.071067811792736, 7.071067812041086, 18.797486130652835) is neither proved apart nor loop-free
```

**What caused it.** Where the arc meets the chord, the two rounds are cut against each other along a mitre line. Curvature-continuous rounds are free-form surfaces that leave the top almost tangentially, so near the start of that line, at (-7.071, 7.071, 18.797), they lie practically on top of each other. In a spot 0.009 µm across scx cannot prove whether they cross once or not at all.

**Why this verdict**

- SolidCraft's own test expects this design to rebuild to the same solid as an earlier release saved.
- scx builds the same design at radius = 0.925 and at 1.35; it refuses from 0.93125 to 1.34375.

**The message itself:** honest: it says scx cannot build this.

### g2-setback-corner-0.69.0-Fillet1-1.2.sc

**Not built yet** (strong) · file `gaps/g2-setback-corner-0.69.0-Fillet1-1.2.sc`

A 20 mm cube with three edges at one corner rounded 1.2 mm and the corner filled by a smooth (G2) patch set back 7 mm.

**Message**

```text
invalid input: cannot patch the loop: a hole of 9 edges: patch: unsupported: patch_match_short
```

**What caused it.** The corner patch has to fill a hole with 9 sides. The solver that makes the patch match its neighbours stops short of its accuracy target at this size ('patch_match_short'). It is a numerical convergence failure. The hole is the same kind at every size.

**Why this verdict**

- It builds at 0.8, 1.0, 1.1, 1.15, 1.43, 1.55 and 1.7 mm, always with 10 faces, and the volume falls smoothly.
- scx builds the same design at radius = 1.1625 and at 1.425; it refuses from 1.175 to 1.4125.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** misleading: 'invalid input', but the input is fine.

## A pin or hole in the way of a round

### chord-and-g2-rounds-lost-pin-and-hole-0.69.0-Chord-round-1.41.sc

**Wrong refusal** (strong) · file `gaps/chord-and-g2-rounds-lost-pin-and-hole-0.69.0-Chord-round-1.41.sc`

A stepped block with a thin pin (radius 0.5) standing on the step, 0.5 mm from the foot of the wall. The inside edge at the foot gets a round of 1.41 mm chord width.

**Message**

```text
too large: the chord fillet is larger than the faces beside its edges allow; the largest chord width that fits is 0.697107 mm
```

**What caused it.** The round grows across the step until it reaches the pin at a chord width of about 0.707 mm. Past that it should close around the pin. scx only knows two states: the round stops before the pin, or it covers the pin's foot completely (from about 2.13 mm). While the pin's circle is partly covered it says 'too large' and names 0.697 mm.

**Why this verdict**

- The part of the pin that is covered at 1.41 mm is an ordinary union of two solids, so nothing about the shape is impossible.
- scx builds the same design at radius = 0.707 and at 2.13094; it refuses from 0.718031 to 2.12.
- On the very same body, larger sizes build (2 times the refused size).
- The message says 0.697107 mm is the largest that fits. That is wrong: 2.13094 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

### chord-and-g2-rounds-lost-pin-and-hole-0.69.0-G2-round-1.53125.sc

**Not built yet** (strong) · file `gaps/chord-and-g2-rounds-lost-pin-and-hole-0.69.0-G2-round-1.53125.sc`

The same stepped block with a drilled hole (radius 0.5) in the step instead of a pin. The inside edge at the foot gets a 1.53 mm curvature-continuous (G2) round.

**Message**

```text
the blend runs off the flat face beside its edge, and building it with that face carried on failed joining the added material to the body: scx boolean: operand 1: e47: NURBS geometry is not intersected yet (after a foot: operand 0: e27: a piece the imprint needs is missing)
```

**What caused it.** The round runs over the hole's mouth. scx then builds it another way: it extends the step's face, makes the round and adds that material to the body. In that last union, one short piece of the line where the round meets the hole was not found, so the union failed.

**Why this verdict**

- At 1.48 and 1.55 mm the same steps work and the volumes lie on one smooth curve (9006.18 and 9007.07 mm³).
- scx builds the same design at radius = 1.48438 and at 1.54688; it refuses from 1.51562 to 1.53125.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### fillet-pin-on-low-step-0.69.0-Fillet1-0.3.sc

**Wrong refusal** (proven) · file `gaps/fillet-pin-on-low-step-0.69.0-Fillet1-0.3.sc`

A step 0.2 mm high with a square pin standing 0.5 to 0.9 mm from its edge. The step's top edge gets a 0.3 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow; the largest radius that fits is 0.2 mm
```

**What caused it.** The round is larger than the step is high, so it has to roll over the foot of the step onto the face below. scx builds that from 0.5 mm up, when the round has reached the pin. Between 0.2 and 0.5 mm it says 'too large' and names the step's height as the limit.

**Why this verdict**

- Exact volume at 0.3 mm: 4020.2925 mm³. The same formula matches scx's results at 0.2, 0.501, 0.51, 0.55, 0.6 and 1.0 mm to 5 decimals.
- Found on the way: at 0.5 mm exactly scx does build, but the volume is wrong (4019.9435 instead of 4020.0391 mm³). The round ends exactly on the pin's face there. No error or warning is shown.
- scx builds the same design at radius = 0.2 and at 0.5; it refuses from 0.203125 to 0.496875.
- On the very same body, larger sizes build (2 times the refused size).
- The message says 0.2 mm is the largest that fits. That is wrong: 0.5 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

### fillets-324-fillet-over-hole-cut-by-overlong-cylinder-Fillet1-9.2.sc

**Not built yet** (proven) · file `gaps/fillets-324-fillet-over-hole-cut-by-overlong-cylinder-Fillet1-9.2.sc`

A 40 x 20 x 10 block with a 6 mm hole near one long edge. That edge gets a 9.2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_consumed): the blend takes a part of the face that holds one of its 2 loops
```

**What caused it.** The round covers the hole's mouth completely (the hole reaches 8.5 mm from the edge), while a strip of the flat top is still left behind it. scx would have to move the hole's opening from the flat top onto the round. It says that it does not do this when the opening is a separate loop inside the face. From 10 mm, when the whole flat is gone, it works again.

**Why this verdict**

- Exact volume at 9.2 mm: 7017.3247 mm³. The same formula matches scx at 8, 8.5, 10.0125 and 11 mm to 0.0001 mm³.
- scx builds the same design at radius = 8.5 and at 10.0125; it refuses from 8.5125 to 10.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### fillets-324-fillet-over-hole-overlap-Fillet1-9.2.sc

**Not built yet** (proven) · file `gaps/fillets-324-fillet-over-hole-overlap-Fillet1-9.2.sc`

A 40 x 20 x 10 block with a 6 mm hole near one long edge. That edge gets a 9.2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_consumed): the blend takes a part of the face that holds one of its 2 loops
```

**What caused it.** The round covers the hole's mouth completely (the hole reaches 8.5 mm from the edge), while a strip of the flat top is still left behind it. scx would have to move the hole's opening from the flat top onto the round. It says that it does not do this when the opening is a separate loop inside the face. From 10 mm, when the whole flat is gone, it works again.

**Why this verdict**

- Exact volume at 9.2 mm: 7017.3247 mm³. The same formula matches scx at 8, 8.5, 10.0125 and 11 mm to 0.0001 mm³.
- scx builds the same design at radius = 8.5 and at 10.0125; it refuses from 8.5125 to 10.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

## Overflow at a corner or curved edge

### cut-corner-consume-reduce-0.67.1-Corner-round-0.3.sc

**Not built yet** (strong) · file `gaps/cut-corner-consume-reduce-0.67.1-Corner-round-0.3.sc`

A 20 mm cube with one upright edge chamfered 0.2 mm, then five edges at that corner rounded 0.3 mm with 'reduce to fit' switched on.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the corner at the vertex is no turn of two rounds or end face
```

**What caused it.** At 0.3 mm the round is wider than the 0.2 mm chamfer face, but not yet wide enough (0.341 mm) to swallow it. scx has no corner builder for this in-between state and says so. With 'reduce to fit' on, SolidCraft should then fall back to a smaller size, as it does at 0.34375 mm, but here it passes the refusal on.

**Why this verdict**

- 0.2 mm and 0.34375 mm both give the identical body (7999.22397 mm³), so at 0.34375 mm the fallback works. At 0.3 mm it is not tried or not accepted.
- OpenCascade builds the full 0.3 mm (7998.7548 mm³).
- scx builds the same design at radius = 0.2 and at 0.34375; it refuses from 0.203125 to 0.340625.
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### cut-corner-consume-reduce-0.69.0-Corner-round-0.3.sc

**Not built yet** (strong) · file `gaps/cut-corner-consume-reduce-0.69.0-Corner-round-0.3.sc`

A 20 mm cube with one upright edge chamfered 0.2 mm, then five edges at that corner rounded 0.3 mm with 'reduce to fit' switched on.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the corner at the vertex is no turn of two rounds or end face
```

**What caused it.** At 0.3 mm the round is wider than the 0.2 mm chamfer face, but not yet wide enough (0.341 mm) to swallow it. scx has no corner builder for this in-between state and says so. With 'reduce to fit' on, SolidCraft should then fall back to a smaller size, as it does at 0.34375 mm, but here it passes the refusal on.

**Why this verdict**

- 0.2 mm and 0.34375 mm both give the identical body (7999.22397 mm³), so at 0.34375 mm the fallback works. At 0.3 mm it is not tried or not accepted.
- OpenCascade builds the full 0.3 mm (7998.7548 mm³).
- scx builds the same design at radius = 0.2 and at 0.34375; it refuses from 0.203125 to 0.340625.
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### fillets-1207-fillet-bar-top-edge-after-boss-arc-round-Fillet2-4.4-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/fillets-1207-fillet-bar-top-edge-after-boss-arc-round-Fillet2-4.4-blend-unrolled.sc`

A bar with a round boss (radius 20). The arc at the boss's foot is rounded 2 mm, then the bar's top edge, which runs into that round, gets a 4.4 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** The bar's edge continues into the earlier round and along the boss, so the new round has to roll over that curved strip, which is only 2.9 mm wide. Its contact line runs over the strip's curved edge, and scx has the overflow step only for straight edges.

**Why this verdict**

- From 2.4 to 6.1 mm scx's volumes lie on one smooth curve, always with 10 faces, and OpenCascade's result at the refused size is within 0.6% of that curve.
- scx builds the same design at radius = 3.33125 and at 5.51875; it refuses from 3.3375 to 5.5125.
- On the very same body, larger sizes build (1.5 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### fillets-1207-fillet-bar-top-edge-after-boss-arc-round-Fillet2-4.8-blend-into-material.sc

**Wrong refusal** (strong) · file `gaps/fillets-1207-fillet-bar-top-edge-after-boss-arc-round-Fillet2-4.8-blend-into-material.sc`

A bar with a round boss (radius 20). The arc at the boss's foot is rounded 2 mm, then the bar's top edge, which runs into that round, gets a 4.8 mm round.

**Message**

```text
refused: the fillet cannot be built on the faces beside its edge: a round's rail leaves its face into the body's material, beyond a wall (blend_into_material) (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** The bar's edge continues into the earlier round and along the boss, so the new round has to roll over that curved strip, which is only 2.9 mm wide. Its contact line runs off the strip into the boss. scx reads that as 'into the material beyond a wall' and calls the blend impossible, but the round simply ends against the boss.

**Why this verdict**

- From 2.4 to 6.1 mm scx's volumes lie on one smooth curve, always with 10 faces, and OpenCascade's result at the refused size is within 0.6% of that curve.
- scx builds the same design at radius = 3.33125 and at 5.51875; it refuses from 3.3375 to 5.5125.
- On the very same body, larger sizes build (1.25, 1.5 times the refused size).

**The message itself:** wrong: it says the blend is impossible.

### ladder-07-fillets-021-corner-three-sequential-r5-r3-r2-partial-chain-Fillet3-2.2.sc

**Not built yet** (strong) · file `gaps/ladder-07-fillets-021-corner-three-sequential-r5-r3-r2-partial-chain-Fillet3-2.2.sc`

A box corner rounded in three steps: 5 mm on one top edge, 3 mm on the other, then 2.2 mm on the upright edge.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** The third round ends on the end faces of the first two. At 2.2 mm its contact line reaches the curved edge between them and has to run over it. scx has this overflow step only for straight edges.

**Why this verdict**

- scx builds the same design at radius = 2.1375 and at 2.275; it refuses from 2.14375 to 2.26875.
- On the very same body, larger sizes build (1.1, 1.25 times the refused size).

**The message itself:** honest: it says scx cannot build this.

## An outside and an inside edge leaving in one direction

### ski-holder-slot-rounds-refused-0.69.0-Slot-rounds-0.04.sc

**Not built yet** (strong) · file `gaps/ski-holder-slot-rounds-refused-0.69.0-Slot-rounds-0.04.sc`

A slotted plate imported from STEP (585 faces). Every edge of the top face gets a 0.04 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_rails_cross): the blends of two edges leave the vertex along one tangent, one convex and one concave: their rails cross before the corner, which is not built (research 80, BL35j); rolling one round over the other was tried first: the round ending on two end faces at the vertex is not built: chain 0's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector
```

**What caused it.** At several places along the slots an outside edge and an inside edge leave the same corner in the same direction, with the face between them narrowing to nothing. The outside round takes material away and the inside round adds it, so their contact lines cross before they reach the corner. scx's own documents list this arrangement as not built.

**Why this verdict**

- SolidCraft's test for this design expects a solid (279971.766 mm³ at 0.1 mm).
- The working sizes on both sides remove volume on one smooth curve.
- scx builds the same design at radius = 0.03875 and at 0.0425; it refuses from 0.04 to 0.04125.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### ski-holder-slot-rounds-refused-0.69.0-Slot-rounds-0.07.sc

**Not built yet** (strong) · file `gaps/ski-holder-slot-rounds-refused-0.69.0-Slot-rounds-0.07.sc`

A slotted plate imported from STEP (585 faces). Every edge of the top face gets a 0.07 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_rails_cross): the blends of two edges leave the vertex along one tangent, one convex and one concave: their rails cross before the corner, which is not built (research 80, BL35j); rolling one round over the other was tried first: the round ending on two end faces at the vertex is not built: chain 2's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector
```

**What caused it.** At several places along the slots an outside edge and an inside edge leave the same corner in the same direction, with the face between them narrowing to nothing. The outside round takes material away and the inside round adds it, so their contact lines cross before they reach the corner. scx's own documents list this arrangement as not built.

**Why this verdict**

- SolidCraft's test for this design expects a solid (279971.766 mm³ at 0.1 mm).
- The working sizes on both sides remove volume on one smooth curve.
- scx builds the same design at radius = 0.06375 and at 0.07875; it refuses from 0.065 to 0.0775.
- Changing the refused feature's size by only +0.001% or +0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### ski-holder-slot-rounds-refused-0.69.0-Slot-rounds-0.1.sc

**Not built yet** (strong) · file `gaps/ski-holder-slot-rounds-refused-0.69.0-Slot-rounds-0.1.sc`

A slotted plate imported from STEP (585 faces). Every edge of the top face gets a 0.1 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_rails_cross): the blends of two edges leave the vertex along one tangent, one convex and one concave: their rails cross before the corner, which is not built (research 80, BL35j); rolling one round over the other was tried first: the round ending on two end faces at the vertex is not built: chain 0's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector
```

**What caused it.** At several places along the slots an outside edge and an inside edge leave the same corner in the same direction, with the face between them narrowing to nothing. The outside round takes material away and the inside round adds it, so their contact lines cross before they reach the corner. scx's own documents list this arrangement as not built.

**Why this verdict**

- SolidCraft's test for this design expects a solid (279971.766 mm³ at 0.1 mm).
- The working sizes on both sides remove volume on one smooth curve.
- scx builds the same design at radius = 0.08125 and at 0.15625; it refuses from 0.0825 to 0.155.

**The message itself:** honest: it says scx cannot build this.

## Hole touching the bottom face

### fillets-1390-chamfer-hole-rim-touching-bottom-Chamfer1-6.9.sc

**Wrong refusal** (proven) · file `gaps/fillets-1390-chamfer-hole-rim-touching-bottom-Chamfer1-6.9.sc`

A 20 mm cube with a 10 mm hole that just touches the cube's bottom face. The hole's rim gets a 6.9 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow; the largest distance that fits is 6.293 mm
```

**What caused it.** The hole touches the bottom exactly, so the chamfer cone runs out through the bottom, and at this size also through the sides. scx builds that at many sizes. At 6.9 mm it fails without giving a reason, falls back to 'too large' and names 6.293 mm. This is a numerical failure, because a size 0.001% larger already builds.

**Why this verdict**

- Exact volume at 6.9 mm: 5635.3290 mm³. The same formula matches scx's working sizes to 0.004 mm³, and OpenCascade's body at 6.9 mm to 0.004 mm³.
- scx builds the same design at distance = 6.85313 and at 7.17188; it refuses from 6.8625 to 7.1625.
- Changing the refused feature's size by only +0.001% or -0.001% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).
- The message says 6.293 mm is the largest that fits. That is wrong: 7.17188 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

### fillets-1390-chamfer-hole-rim-touching-bottom-Chamfer1-8.4.sc

**Wrong refusal** (proven) · file `gaps/fillets-1390-chamfer-hole-rim-touching-bottom-Chamfer1-8.4.sc`

A 20 mm cube with a 10 mm hole that just touches the cube's bottom face. The hole's rim gets an 8.4 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow; the largest distance that fits is 7.733 mm
```

**What caused it.** The hole touches the bottom exactly, so the chamfer cone runs out through the bottom, and at this size also through the sides. scx builds that at many sizes. At 8.4 mm it fails without giving a reason, falls back to 'too large' and names 7.733 mm. This is a numerical failure, because a size 0.001% larger already builds.

**Why this verdict**

- Exact volume at 8.4 mm: 5268.2088 mm³. The same formula matches scx's working sizes to 0.004 mm³, and OpenCascade's body at 8.4 mm to 0.004 mm³.
- scx builds the same design at distance = 8.04375 and at 8.48438; it refuses from 8.05312 to 8.475.
- Changing the refused feature's size by only +0.001% or -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).
- The message says 7.733 mm is the largest that fits. That is wrong: 8.48438 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

## Rounds as wide as the part

### narrow-shoulder-rounds-refused-0.69.0-Fillet1-8.8.sc

**Unclear** · file `gaps/narrow-shoulder-rounds-refused-0.69.0-Fillet1-8.8.sc`

A rail 120 mm long with a 14 x 16 mm section, an arched shoulder and four holes. Its long edges get an 8.8 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow
```

**What caused it.** The rail is 14 mm wide and both long edges of that face are rounded, so at 7 mm the two rounds meet in the middle and the flat is used up. The refusals start at exactly 7.0 mm. That is the natural limit of this part, and most CAD systems stop there. What does not fit is that scx builds 10.475 and 10.5 mm again and refuses 11 mm: for overlapping rounds it cuts them against each other in some cases and not in others.

**Why this verdict**

- 6.9875 mm builds and 7.0 mm is refused; 2 x 7 = 14 mm is the rail's width.
- 10.475 mm builds with 18 faces instead of 26. I did not verify that this large result is what a user would want.
- scx builds the same design at radius = 6.9875 and at 10.475; it refuses from 7 to 10.4625.

**The message itself:** it gives no limit; naming 7 mm (half the width) would help.

## A round wider than the gap beside it

### round-both-pieces-0.69.0-Rd-1.3.sc

**Genuine** (strong) · file `gaps/round-both-pieces-0.69.0-Rd-1.3.sc`

A 60 x 30 x 20 block with a thin slanted bore (radius 0.602) that breaks through the middle of a top edge and splits it in two. One of the two pieces is picked for a 1.3 mm round, with the tangent chain off.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The bore's opening is about 1.2 mm wide. The round is wider than that, so it cannot stop at the end of the picked piece: it would run across the opening into the other piece, which was not picked. SolidCraft's own test expects exactly this refusal. Only the wording is poor: it talks about trimming an edge at a corner instead of saying that the round runs into an edge that is not picked.

**Why this verdict**

- SolidCraft's test for this file says: 'This build refuses the round, since it cannot stop at the end of the picked piece'.
- The larger sizes that 'work' are suspicious: at 1.8 mm scx removes 41.1 mm³, the amount for both pieces (about 59 mm of edge), though only one 29.4 mm piece was picked.
- scx builds the same design at radius = 1.01222 and at 1.76094; it refuses from 1.01619 to 1.75687.
- On the very same body, larger sizes build (1.5, 2 times the refused size).

**The message itself:** poor wording: it should say the round runs into an edge that is not picked.

## Ball path folding along a spline

### t4812-spline-cut-sliver-rim-round-Fillet4-1.2.sc

**Wrong refusal** (likely) · file `gaps/t4812-spline-cut-sliver-rim-round-Fillet4-1.2.sc`

A real customer part (ticket T-4812): a plate with a spline-shaped cut that leaves a thin sliver, whose rim is rounded 1.2 mm.

**Message**

```text
refused: the fillet cannot be built on the faces beside its edge: along the edge the stations' planes fold at t = 21.79343704767932: the ball's centre runs back along its path (trace_folds) (failing edge: pick #1/4 at (-28.022, 53.197, 14.843))
```

**What caused it.** The rim follows a spline and runs along a thin sliver. scx follows the centre of the rolling ball and near (-28.02, 53.20, 14.84) sees it move backwards, which would mean a fold. A real fold gets worse with a larger ball, but 1.3625 mm builds, so the fold is most likely a local wobble of the computed path. The number of faces changes from 8 to 10 across the gap, so a real change of shape also happens somewhere in this range.

**Why this verdict**

- scx builds the same design at radius = 1.01875 and at 1.3625; it refuses from 1.025 to 1.35625.
- On the very same body, larger sizes build (1.25, 1.5 times the refused size).

**The message itself:** wrong: it says the blend is impossible.

## End cut nearly tangent

### thickened-loft-rim-round-0.69.0-Fillet1-0.2.sc

**Not built yet** (strong) · file `gaps/thickened-loft-rim-round-0.69.0-Fillet1-0.2.sc`

A 3.2 mm thick lofted shell with a 0.2 mm round on one long rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_rib_trace): chain 0's faces: the round along the edge has no traced cut by the end face: a region of size 0.000009774421748431905 at (52.5053252752406, 60.22939075173059, 1.2854177174273613) is neither proved apart nor loop-free (reading the picks: edge `F5:face:0|F6:blend(F5:face:0~3)` was found by geometry, not exact history; check it)
```

**What caused it.** The round ends on the narrow end wall of the shell, and the end has to be cut off by a curved face. Near (52.51, 60.23, 1.29) the round and that face are almost tangent, so scx cannot decide how the cut runs in a tiny spot. The gap is only 0.0025 mm wide.

**Why this verdict**

- From 0.18 to 0.22 mm the volume falls smoothly (49792.477 to 49792.053 mm³); only the spot around 0.2 mm is refused.
- scx builds the same design at radius = 0.19875 and at 0.20125; it refuses from 0.2 to 0.2.

**The message itself:** honest: it says scx cannot build this.
