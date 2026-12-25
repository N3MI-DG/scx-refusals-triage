# Angled corner block

60 refused files: 18 wrong refusal, 42 not built yet. What the verdicts mean is explained in [TRIAGE.md](../TRIAGE.md).

| Root cause | Files |
|---|---|
| Hole rim or side edges running onto earlier blends: The blend's end meets very short or nearly tangent edges left by earlier blends. | 58 |
| The finished draft misses a tolerance: scx builds the blend, then rejects it for a tiny inaccuracy. | 2 |

## Hole rim or side edges running onto earlier blends

### angled-corner-block-corner-size-9.25-chamfer-fillet-none-fillet-blend-unrolled.sc

**Not built yet** (likely) · file `gaps/angled-corner-block-corner-size-9.25-chamfer-fillet-none-fillet-blend-unrolled.sc`

A 50 x 50 x 30 block: one upright corner chamfered 9.25 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line (failing edge: pick #1/3 at (8.995, 0.294, 11.957))
```

**What caused it.** The picked chain contains a piece only 0.186 mm long, much shorter than the 1 mm round. The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round).

**Why this verdict**

- scx builds the same design at corner_size = 9 and at 9.6875; it refuses from 9.03125 to 9.65625.
- The volumes on both sides do not join up smoothly (misfit 1.8%), because the shape changes in between. That makes this argument weaker here.
- OpenCascade also builds a valid body, but its volume differs by 16% of the material removed, so I only count it as weak support.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-corner-size-9.25-chamfer-fillet-none-chamfer-blend-unrolled.sc

**Not built yet** (likely) · file `gaps/angled-corner-block-corner-size-9.25-chamfer-fillet-none-chamfer-blend-unrolled.sc`

A 50 x 50 x 30 block: one upright corner chamfered 9.25 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1 mm chamfer on the hole's upper rim.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the edge is not a line); the largest distance that fits is 0.258 mm
```

**What caused it.** The picked chain contains a piece only 0.186 mm long, much shorter than the 1 mm chamfer. The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round).

**Why this verdict**

- scx builds the same design at corner_size = 9 and at 11.5; it refuses from 9.03125 to 11.4688.
- The volumes on both sides do not join up smoothly (misfit 1.1%), because the shape changes in between. That makes this argument weaker here.
- OpenCascade also builds a valid body, but its volume differs by 9% of the material removed, so I only count it as weak support.
- scx's volumes for chamfers on this rim are known to be wrong even where they build (scx docs: chamfer-open-chain-one-offset). So I judged only whether the chamfer can exist, not its volume.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### angled-corner-block-corner-size-9.5-chamfer-fillet-none-fillet-blend-via-setback.sc

**Not built yet** (likely) · file `gaps/angled-corner-block-corner-size-9.5-chamfer-fillet-none-fillet-blend-via-setback.sc`

A 50 x 50 x 30 block: one upright corner chamfered 9.5 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a chain ending on the faces across the vertex, for the vertex blend: the end face does not cut both rails, a hole the fill does not take yet
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.188 mm long, so the 1 mm round has almost no room to finish on it. The chain ends on a corner where the end face cuts only one of the two contact lines. scx passes this to the general corner fill, which does not take such a hole yet.

**Why this verdict**

- scx builds the same design at corner_size = 9 and at 9.6875; it refuses from 9.03125 to 9.65625.
- The volumes on both sides do not join up smoothly (misfit 1.8%), because the shape changes in between. That makes this argument weaker here.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-corner-size-9.5-chamfer-chamfer-none-chamfer.sc

**Not built yet** (likely) · file `gaps/angled-corner-block-corner-size-9.5-chamfer-chamfer-none-chamfer.sc`

A 50 x 50 x 30 block: one upright corner chamfered 9.5 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 15 mm, and an 18 mm hole down the corner. Refused: the 1 mm chamfer on the hole's upper rim.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the edge is not a line); the largest distance that fits is 0.347 mm
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.728 mm long, so the 1 mm chamfer has almost no room to finish on it. The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round).

**Why this verdict**

- scx builds the same design at corner_size = 9 and at 10.3125; it refuses from 9.03125 to 10.2812.
- The volumes on both sides do not join up smoothly (misfit 2.7%), because the shape changes in between. That makes this argument weaker here.
- OpenCascade also builds a valid body, but its volume differs by 46% of the material removed, so I only count it as weak support.
- scx's volumes for chamfers on this rim are known to be wrong even where they build (scx docs: chamfer-open-chain-one-offset). So I judged only whether the chamfer can exist, not its volume.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### angled-corner-block-corner-size-9.5-chamfer-chamfer-chamfer-chamfer.sc

**Wrong refusal** (likely) · file `gaps/angled-corner-block-corner-size-9.5-chamfer-chamfer-chamfer-chamfer.sc`

A 50 x 50 x 30 block: one upright corner chamfered 9.5 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 15 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm chamfer on the hole's upper rim.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow: it runs past the side edge of the face it ends on (chain 0's faces: the rail along the edge runs past the end of its side edge on the end face, onto the faces beyond: a size below 6.936157702953096e-1 mm fits); only a distance below 0.693616 mm can end there; the largest distance that fits is 0.693 mm
```

**What caused it.** At its ends the chamfer runs onto the block's earlier blends, and the shortest edge it meets there is 3.27 mm long. The contact line runs past the end of its side edge onto the faces beyond, and scx gives the length at which that starts as the limit.

**Why this verdict**

- scx builds the same design at corner_size = 9 and at 10.2812; it refuses from 9.03125 to 10.25.
- The volumes on both sides do not join up smoothly (misfit 36%), because the shape changes in between. That makes this argument weaker here.
- OpenCascade also builds a valid body, but its volume differs by 76% of the material removed, so I only count it as weak support.
- scx's volumes for chamfers on this rim are known to be wrong even where they build (scx docs: chamfer-open-chain-one-offset). So I judged only whether the chamfer can exist, not its volume.

**The message itself:** misleading: the size is not what stops it.

### angled-corner-block-corner-size-9.5-chamfer-fillet-none-chamfer-blend-via-setback.sc

**Not built yet** (likely) · file `gaps/angled-corner-block-corner-size-9.5-chamfer-fillet-none-chamfer-blend-via-setback.sc`

A 50 x 50 x 30 block: one upright corner chamfered 9.5 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1 mm chamfer on the hole's upper rim.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_via_setback): the corner at the vertex is a chain ending on the faces across the vertex, for the vertex blend: the end face does not cut both rails, a hole the fill does not take yet); the largest distance that fits is 0.172 mm
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.188 mm long, so the 1 mm chamfer has almost no room to finish on it. The chain ends on a corner where the end face cuts only one of the two contact lines. scx passes this to the general corner fill, which does not take such a hole yet.

**Why this verdict**

- scx builds the same design at corner_size = 9 and at 11.5; it refuses from 9.03125 to 11.4688.
- The volumes on both sides do not join up smoothly (misfit 1.1%), because the shape changes in between. That makes this argument weaker here.
- scx's volumes for chamfers on this rim are known to be wrong even where they build (scx docs: chamfer-open-chain-one-offset). So I judged only whether the chamfer can exist, not its volume.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### angled-corner-block-corner-size-9.5-chamfer-fillet-chamfer-fillet-geom-crossing.sc

**Not built yet** (likely) · file `gaps/angled-corner-block-corner-size-9.5-chamfer-fillet-chamfer-fillet-geom-crossing.sc`

A 50 x 50 x 30 block: one upright corner chamfered 9.5 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_crossing): chain 0's faces: the end faces' shared edge does not cross the round along the edge at one point
```

**What caused it.** At its ends the round runs onto the block's earlier blends, and the shortest edge it meets there is 3.19 mm long. The end of the blend lies across two faces whose shared edge should cut the blend's end once. The edge is nearly tangent to the blend, so it cuts it twice or not at all, and scx only builds the single crossing.

**Why this verdict**

- scx builds the same design at corner_size = 9 and at 9.75; it refuses from 9.03125 to 9.71875.
- The volumes on both sides do not join up smoothly (misfit 13%), because the shape changes in between. That makes this argument weaker here.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-corner-size-9.71875-chamfer-fillet-chamfer-fillet-geom-rib-needs-general.sc

**Not built yet** (likely) · file `gaps/angled-corner-block-corner-size-9.71875-chamfer-fillet-chamfer-fillet-geom-rib-needs-general.sc`

A 50 x 50 x 30 block: one upright corner chamfered 9.71875 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_rib_needs_general): chain 0's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector
```

**What caused it.** At its ends the round runs onto the block's earlier blends, and the shortest edge it meets there is 3.48 mm long. The blend's end has to be cut off by a curved face. scx knows formulas for simple cases (a plane, a matching cylinder). This cut has none, and the general intersection for it is not connected yet.

**Why this verdict**

- scx builds the same design at corner_size = 9 and at 9.75; it refuses from 9.03125 to 9.71875.
- The volumes on both sides do not join up smoothly (misfit 13%), because the shape changes in between. That makes this argument weaker here.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-corner-size-9.25-chamfer-fillet-fillet-fillet.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-corner-size-9.25-chamfer-fillet-fillet-fillet.sc`

A 50 x 50 x 30 block: one upright corner chamfered 9.25 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 2 mm round on the two edges where the hole breaks out through the sides.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 1's crease trim: the Boolean does not finish: operand 0: e71: NURBS geometry is not intersected yet (after a foot: operand 1: f5: no sample decides a span near the boundary) (failing edge: pick #2/2 at (0.254, 8.996, 5.937))
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.186 mm long, so the 2 mm round has almost no room to finish on it. The blends from both sides must be trimmed against each other. One of them is a free-form surface, and the search for the trim line lost its way.

**Why this verdict**

- scx builds the same design at corner_size = 9.21875 and at 9.28125; it refuses from 9.25 to 9.25.
- Changing the refused feature's size by only -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-corner-size-9.5-chamfer-fillet-fillet-fillet-too-large.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-corner-size-9.5-chamfer-fillet-fillet-fillet-too-large.sc`

A 50 x 50 x 30 block: one upright corner chamfered 9.5 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow; the largest radius that fits is 0.029788 mm (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At the end of the chain, the edge it runs into is only 1.443 mm long, so the 1 mm round has little room to finish on it. scx finds no way to end the blend there. It then searches smaller sizes and names 0.029788 mm, simply the first size that no longer reaches the trouble spot.

**Why this verdict**

- scx builds the same design at corner_size = 9.375 and at 10.0625; it refuses from 9.40625 to 10.0312.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.043% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: the size is not what stops it.

### angled-corner-block-corner-size-9.75-chamfer-fillet-fillet-fillet-trace-not-smooth.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-corner-size-9.75-chamfer-fillet-fillet-fillet-trace-not-smooth.sc`

A 50 x 50 x 30 block: one upright corner chamfered 9.75 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
refused: the fillet cannot be built on the faces beside its edge: the chain turns at the vertex (trace_not_smooth) (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At the end of the chain, the edge it runs into is only 1.727 mm long, so the 1 mm round has little room to finish on it. scx takes the picked edges as one smooth chain, but follows it to a point where the direction jumps. The jump comes from the short piece or from the earlier blend's edge there, where the two edges meet almost, but not quite, smoothly.

**Why this verdict**

- scx builds the same design at corner_size = 9.375 and at 10.0625; it refuses from 9.40625 to 10.0312.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.043% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 5% of the material removed, so I only count it as weak support.

**The message itself:** wrong: it says the blend is impossible.

### angled-corner-block-corner-size-10-fillet-fillet-fillet-none.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-corner-size-10-fillet-fillet-fillet-none.sc`

A 50 x 50 x 30 block: one upright corner rounded 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 2 mm round on the two edges where the hole breaks out through the sides.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 0: e65: NURBS geometry is not intersected yet (imprint: operand 0: f29: the imprint's walk lost its way) (failing edge: pick #1/2 at (0.050, 9.000, 5.722))
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.661 mm long, so the 2 mm round has almost no room to finish on it. The blends from both sides must be trimmed against each other. One of them is a free-form surface, and the search for the trim line lost its way.

**Why this verdict**

- scx builds the same design at corner_size = 9.71875 and at 10.7812; it refuses from 9.75 to 10.75.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0079% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.1% or -0.001% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-corner-size-10.8125-fillet-fillet-fillet-none.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-corner-size-10.8125-fillet-fillet-fillet-none.sc`

A 50 x 50 x 30 block: one upright corner rounded 10.8125 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 2 mm round on the two edges where the hole breaks out through the sides.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the blend comes level with a flat face its walls end at, and whether it runs past the face is not decided (failing edge: pick #1/2 at (0.153, 8.999, 5.831))
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.420 mm long, so the 2 mm round has almost no room to finish on it. The blend comes exactly level with the flat face where its walls end. scx cannot decide whether it stops there or runs past, and does not guess.

**Why this verdict**

- scx builds the same design at corner_size = 10.7812 and at 10.8438; it refuses from 10.8125 to 10.8125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.038% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.1, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-corner-size-11-fillet-chamfer-fillet-fillet.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-corner-size-11-fillet-chamfer-fillet-fillet.sc`

A 50 x 50 x 30 block: one upright corner rounded 11 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 15 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
scx refuses the fillet (blend_rib): a rib at the vertex ends at no rail's end (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At its ends the round runs onto the block's earlier blends, and the shortest edge it meets there is 3.40 mm long. The short edge that closes the blend's end finishes on neither contact line.

**Why this verdict**

- scx builds the same design at corner_size = 10.8125 and at 11.1562; it refuses from 10.8438 to 11.125.
- The volumes on both sides do not join up smoothly (misfit 1%), because the shape changes in between. That makes this argument weaker here.
- OpenCascade, an independent CAD kernel, builds it: 69901.1703 mm³ against 69901.1605 mm³ expected.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### angled-corner-block-corner-size-11.5-fillet-fillet-none-chamfer-trace-not-smooth.sc

**Wrong refusal** (likely) · file `gaps/angled-corner-block-corner-size-11.5-fillet-fillet-none-chamfer-trace-not-smooth.sc`

A 50 x 50 x 30 block: one upright corner rounded 11.5 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1 mm chamfer on the hole's upper rim.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (refused: the chamfer cannot be built on the faces beside its edge: the chain turns at the vertex (trace_not_smooth)); the largest distance that fits is 0.655 mm
```

**What caused it.** The picked chain contains a piece only 0.134 mm long, much shorter than the 1 mm chamfer. scx takes the picked edges as one smooth chain, but follows it to a point where the direction jumps. The jump comes from the short piece or from the earlier blend's edge there, where the two edges meet almost, but not quite, smoothly.

**Why this verdict**

- scx builds the same design at corner_size = 11.2812 and at 11.7812; it refuses from 11.3125 to 11.75.
- The volumes on both sides do not join up smoothly (misfit 15%), because the shape changes in between. That makes this argument weaker here.
- OpenCascade also builds a valid body, but its volume differs by 61% of the material removed, so I only count it as weak support.
- scx's volumes for chamfers on this rim are known to be wrong even where they build (scx docs: chamfer-open-chain-one-offset). So I judged only whether the chamfer can exist, not its volume.

**The message itself:** misleading: the size is not what stops it.

### angled-corner-block-corner-size-11.75-fillet-fillet-none-chamfer-blend-unrolled.sc

**Not built yet** (likely) · file `gaps/angled-corner-block-corner-size-11.75-fillet-fillet-none-chamfer-blend-unrolled.sc`

A 50 x 50 x 30 block: one upright corner rounded 11.75 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1 mm chamfer on the hole's upper rim.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the edge is not a line); the largest distance that fits is 0.187 mm
```

**What caused it.** The picked chain contains a piece only 0.013 mm long, much shorter than the 1 mm chamfer. The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round).

**Why this verdict**

- scx builds the same design at corner_size = 11.2812 and at 11.7812; it refuses from 11.3125 to 11.75.
- The volumes on both sides do not join up smoothly (misfit 15%), because the shape changes in between. That makes this argument weaker here.
- OpenCascade also builds a valid body, but its volume differs by 76% of the material removed, so I only count it as weak support.
- scx's volumes for chamfers on this rim are known to be wrong even where they build (scx docs: chamfer-open-chain-one-offset). So I judged only whether the chamfer can exist, not its volume.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### angled-corner-block-corner-size-11.5-fillet-fillet-none-fillet-trace-not-smooth.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-corner-size-11.5-fillet-fillet-none-fillet-trace-not-smooth.sc`

A 50 x 50 x 30 block: one upright corner rounded 11.5 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
refused: the fillet cannot be built on the faces beside its edge: the chain turns at the vertex (trace_not_smooth) (failing edge: pick #1/3 at (8.995, 0.305, 11.981))
```

**What caused it.** The picked chain contains a piece only 0.134 mm long, much shorter than the 1 mm round. scx takes the picked edges as one smooth chain, but follows it to a point where the direction jumps. The jump comes from the short piece or from the earlier blend's edge there, where the two edges meet almost, but not quite, smoothly.

**Why this verdict**

- scx builds the same design at corner_size = 11.4688 and at 11.7812; it refuses from 11.5 to 11.75.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00024% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 71452.9123 mm³ against 71452.9122 mm³ expected.

**The message itself:** wrong: it says the blend is impossible.

### angled-corner-block-corner-size-11.75-fillet-fillet-none-fillet-too-large.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-corner-size-11.75-fillet-fillet-none-fillet-too-large.sc`

A 50 x 50 x 30 block: one upright corner rounded 11.75 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow; the largest radius that fits is 0.251465 mm
```

**What caused it.** The picked chain contains a piece only 0.013 mm long, much shorter than the 1 mm round. scx finds no way to end the blend there. It then searches smaller sizes and names 0.251465 mm, simply the first size that no longer reaches the trouble spot.

**Why this verdict**

- scx builds the same design at corner_size = 11.4688 and at 11.7812; it refuses from 11.5 to 11.75.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00024% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 71451.2226 mm³ against 71451.2225 mm³ expected.

**The message itself:** misleading: the size is not what stops it.

### angled-corner-block-corner-size-14.5-fillet-fillet-none-fillet-geom-crossing.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-corner-size-14.5-fillet-fillet-none-fillet-geom-crossing.sc`

A 50 x 50 x 30 block: one upright corner rounded 14.5 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_crossing): chain 0's faces: the end faces' shared edge does not cross the round along the edge at one point
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.651 mm long, so the 1 mm round has almost no room to finish on it. The end of the blend lies across two faces whose shared edge should cut the blend's end once. The edge is nearly tangent to the blend, so it cuts it twice or not at all, and scx only builds the single crossing.

**Why this verdict**

- scx builds the same design at corner_size = 14.3125 and at 14.5938; it refuses from 14.3438 to 14.5625.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0004% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 71407.2316 mm³ against 71407.2317 mm³ expected.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-corner-size-14.5625-fillet-fillet-none-fillet-geom-rib-needs-general.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-corner-size-14.5625-fillet-fillet-none-fillet-geom-rib-needs-general.sc`

A 50 x 50 x 30 block: one upright corner rounded 14.5625 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_rib_needs_general): chain 0's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.669 mm long, so the 1 mm round has almost no room to finish on it. The blend's end has to be cut off by a curved face. scx knows formulas for simple cases (a plane, a matching cylinder). This cut has none, and the general intersection for it is not connected yet.

**Why this verdict**

- scx builds the same design at corner_size = 14.3125 and at 14.5938; it refuses from 14.3438 to 14.5625.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0004% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-corner-size-18-fillet-fillet-none-chamfer-too-large.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-corner-size-18-fillet-fillet-none-chamfer-too-large.sc`

A 50 x 50 x 30 block: one upright corner rounded 18 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1 mm chamfer on the hole's upper rim.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow; the largest distance that fits is 0.723 mm
```

**What caused it.** At its ends the chamfer runs onto the block's earlier blends, and the shortest edge it meets there is 2.05 mm long. scx gives no specific reason. It only says that the chamfer is too large and that 0.723 mm fits. The step that fails is therefore not known for certain. The most likely trigger is the end of the chain, where neighbouring files of this shape fail too.

**Why this verdict**

- scx builds the same design at corner_size = 17.8125 and at 19.4062; it refuses from 17.8438 to 19.375.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.008% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 70% of the material removed, so I only count it as weak support.
- scx's volumes for chamfers on this rim are known to be wrong even where they build (scx docs: chamfer-open-chain-one-offset). So I judged only whether the chamfer can exist, not its volume.
- On the very same body, larger sizes build (1.1, 1.25, 1.5 times the refused size).
- The message says 0.723 mm is the largest that fits. That is wrong: larger sizes build on this very body.

**The message itself:** misleading: larger sizes than it names do build.

### angled-corner-block-cut-size-4-fillet-chamfer-chamfer-chamfer.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-4-fillet-chamfer-chamfer-chamfer.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 4 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm chamfer on the hole's upper rim.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the edge is not a line); the largest distance that fits is 0.005 mm
```

**What caused it.** The picked chain contains a piece only 0.021 mm long, much shorter than the 1 mm chamfer. The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round).

**Why this verdict**

- scx builds the same design at cut_size = 2.09375 and at 6.34375; it refuses from 2.125 to 6.3125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.004% of the change across it), so the shape passes smoothly through the refused range.
- scx's volumes for chamfers on this rim are known to be wrong even where they build (scx docs: chamfer-open-chain-one-offset). So I judged only whether the chamfer can exist, not its volume.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### angled-corner-block-cut-size-5-fillet-chamfer-none-chamfer.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-5-fillet-chamfer-none-chamfer.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 5 mm, and an 18 mm hole down the corner. Refused: the 1 mm chamfer on the hole's upper rim.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the edge is not a line); the largest distance that fits is 0.305 mm
```

**What caused it.** At its ends the chamfer runs onto the block's earlier blends, and the shortest edge it meets there is 6.67 mm long. The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round).

**Why this verdict**

- scx builds the same design at cut_size = 2.9375 and at 7.1875; it refuses from 2.96875 to 7.15625.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.014% of the change across it), so the shape passes smoothly through the refused range.
- scx's volumes for chamfers on this rim are known to be wrong even where they build (scx docs: chamfer-open-chain-one-offset). So I judged only whether the chamfer can exist, not its volume.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### angled-corner-block-cut-size-4.5-fillet-chamfer-chamfer-fillet.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-4.5-fillet-chamfer-chamfer-fillet.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 4.5 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.449 mm long, so the 1 mm round has almost no room to finish on it. The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round).

**Why this verdict**

- scx builds the same design at cut_size = 4 and at 4.5625; it refuses from 4.03125 to 4.53125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0054% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 12% of the material removed, so I only count it as weak support.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-4.25-chamfer-chamfer-chamfer-fillet-10.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-4.25-chamfer-chamfer-chamfer-fillet-10.0-blend-unrolled.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 4.25 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.009 mm long, so the 1 mm round has almost no room to finish on it. The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round).

**Why this verdict**

- scx builds the same design at cut_size = 4.21875 and at 5.34375; it refuses from 4.25 to 5.3125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0037% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 66% of the material removed, so I only count it as weak support.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-5-chamfer-chamfer-chamfer-fillet-10.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-cut-size-5-chamfer-chamfer-chamfer-fillet-10.0-too-large.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 5 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow: it runs past the side edge of the face it ends on (chain 0's faces: the rail along the edge runs past the end of its side edge on the end face, onto the faces beyond: a size below 6.756925820782271e-1 mm fits); only a radius below 0.675693 mm can end there; the largest radius that fits is 0.675016 mm
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.821 mm long, so the 1 mm round has almost no room to finish on it. The contact line runs past the end of that short edge onto the faces beyond. scx only ends a round inside the side edge, so it gives the edge's length (0.675016 mm) as the limit.

**Why this verdict**

- scx builds the same design at cut_size = 4.21875 and at 5.34375; it refuses from 4.25 to 5.3125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0037% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 29% of the material removed, so I only count it as weak support.

**The message itself:** misleading: the size is not what stops it.

### angled-corner-block-cut-size-5.5-fillet-chamfer-fillet-fillet.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-5.5-fillet-chamfer-fillet-fillet.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 5.5 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.629 mm long, so the 1 mm round has almost no room to finish on it. The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round).

**Why this verdict**

- scx builds the same design at cut_size = 5 and at 5.59375; it refuses from 5.03125 to 5.5625.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.12% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 57% of the material removed, so I only count it as weak support.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-6-chamfer-chamfer-fillet-fillet-10.0.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-6-chamfer-chamfer-fillet-fillet-10.0.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 6 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.604 mm long, so the 1 mm round has almost no room to finish on it. The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round).

**Why this verdict**

- scx builds the same design at cut_size = 5.5625 and at 6.21875; it refuses from 5.59375 to 6.1875.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.02% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 42% of the material removed, so I only count it as weak support.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-6-fillet-chamfer-none-fillet.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-6-fillet-chamfer-none-fillet.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 6 mm, and an 18 mm hole down the corner. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.124 mm long, so the 1 mm round has almost no room to finish on it. The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round).

**Why this verdict**

- scx builds the same design at cut_size = 5.875 and at 6.25; it refuses from 5.90625 to 6.21875.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.026% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-6-fillet-chamfer-chamfer-fillet.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-6-fillet-chamfer-chamfer-fillet.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 6 mm, and an 18 mm hole down the corner. Refused: the 2 mm chamfer on the two edges where the hole breaks out through the sides.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: a rail leaves its face partway along the edge); the largest distance that fits is 0.533 mm
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.124 mm long, so the 2 mm chamfer has almost no room to finish on it. The contact line leaves its face partway along the edge, and scx only handles a contact line that leaves at an end.

**Why this verdict**

- scx builds the same design at cut_size = 5.875 and at 6.0625; it refuses from 5.90625 to 6.03125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 3.1e-11% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).
- The message says 0.533 mm is the largest that fits. That is wrong: larger sizes build on this very body.

**The message itself:** misleading: larger sizes than it names do build.

### angled-corner-block-cut-size-6.5-chamfer-chamfer-none-fillet-10.0.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-6.5-chamfer-chamfer-none-fillet-10.0.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 6.5 mm, and an 18 mm hole down the corner. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.366 mm long, so the 1 mm round has almost no room to finish on it. The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round).

**Why this verdict**

- scx builds the same design at cut_size = 6.09375 and at 6.625; it refuses from 6.125 to 6.59375.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.015% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 24% of the material removed, so I only count it as weak support.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-7.5-chamfer-chamfer-fillet-fillet-10.0.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-7.5-chamfer-chamfer-fillet-fillet-10.0.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 7.5 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At the end of the chain, the edge it runs into is only 1.435 mm long, so the 1 mm round has little room to finish on it. The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round).

**Why this verdict**

- scx builds the same design at cut_size = 7.46875 and at 7.875; it refuses from 7.5 to 7.84375.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0024% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 71219.4739 mm³ against 71219.4762 mm³ expected.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-9.5-fillet-fillet-chamfer-fillet-too-large.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-cut-size-9.5-fillet-fillet-chamfer-fillet-too-large.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes rounded 9.5 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.317 mm long, so the 1 mm round has almost no room to finish on it. scx gives no specific reason. It only says that the round is too large. The step that fails is therefore not known for certain. The most likely trigger is the end of the chain, where neighbouring files of this shape fail too.

**Why this verdict**

- scx builds the same design at cut_size = 8.9375 and at 11.7812; it refuses from 9 to 11.75.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 9.1e-05% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 71387.7405 mm³ against 71387.7401 mm³ expected.

**The message itself:** misleading: 'too large' with no reason or limit given.

### angled-corner-block-cut-size-10.5-fillet-fillet-chamfer-fillet-trace-roll-on.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-10.5-fillet-fillet-chamfer-fillet-trace-roll-on.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes rounded 10.5 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_roll_on): a chain of ask 0: the rail along the edge crosses the boundary edge and rolls on onto the face: the roll-on piece is not built
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.890 mm long, so the 1 mm round has almost no room to finish on it. The contact line crosses the edge of an earlier blend and should continue on the next face. scx says openly that this 'rolling on' is not built for this pair of faces.

**Why this verdict**

- scx builds the same design at cut_size = 8.9375 and at 11.7812; it refuses from 9 to 11.75.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 9.1e-05% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 71381.8314 mm³ against 71381.8304 mm³ expected.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-11-fillet-fillet-chamfer-fillet-geom-crossing.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-11-fillet-fillet-chamfer-fillet-geom-crossing.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes rounded 11 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_crossing): chain 0's faces: the end faces' shared edge does not cross the round along the edge at one point
```

**What caused it.** At the end of the chain, the edge it runs into is only 1.168 mm long, so the 1 mm round has little room to finish on it. The end of the blend lies across two faces whose shared edge should cut the blend's end once. The edge is nearly tangent to the blend, so it cuts it twice or not at all, and scx only builds the single crossing.

**Why this verdict**

- scx builds the same design at cut_size = 8.9375 and at 11.7812; it refuses from 9 to 11.75.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 9.1e-05% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-11.75-fillet-fillet-chamfer-fillet-geom-rib-needs-general.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-11.75-fillet-fillet-chamfer-fillet-geom-rib-needs-general.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes rounded 11.75 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_rib_needs_general): chain 0's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector
```

**What caused it.** At the end of the chain, the edge it runs into is only 1.576 mm long, so the 1 mm round has little room to finish on it. The blend's end has to be cut off by a curved face. scx knows formulas for simple cases (a plane, a matching cylinder). This cut has none, and the general intersection for it is not connected yet.

**Why this verdict**

- scx builds the same design at cut_size = 8.9375 and at 11.7812; it refuses from 9 to 11.75.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 9.1e-05% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-9.5-chamfer-fillet-chamfer-fillet-10.0-geom-end-plane.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-9.5-chamfer-fillet-chamfer-fillet-10.0-geom-end-plane.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 9.5 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_end_plane): chain 0's faces: the plane of the squarer end face does not close the round along the edge: a rail does not reach it on its face, or a face is in its way
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.011 mm long, so the 1 mm round has almost no room to finish on it. scx tries to close the end with the plane of the squarer of the two end faces, but one contact line does not reach that plane on its own face.

**Why this verdict**

- scx builds the same design at cut_size = 9.46875 and at 14.4375; it refuses from 9.5 to 14.4062.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.097% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 23% of the material removed, so I only count it as weak support.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-10-chamfer-fillet-chamfer-fillet-10.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-cut-size-10-chamfer-fillet-chamfer-fillet-10.0-too-large.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 10 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.390 mm long, so the 1 mm round has almost no room to finish on it. scx gives no specific reason. It only says that the round is too large. The step that fails is therefore not known for certain. The most likely trigger is the end of the chain, where neighbouring files of this shape fail too.

**Why this verdict**

- scx builds the same design at cut_size = 9.46875 and at 14.4375; it refuses from 9.5 to 14.4062.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.097% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: 'too large' with no reason or limit given.

### angled-corner-block-cut-size-11-chamfer-fillet-chamfer-fillet-10.0-trace-roll-on.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-11-chamfer-fillet-chamfer-fillet-10.0-trace-roll-on.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 11 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_roll_on): a chain of ask 0: the rail along the edge crosses the boundary edge and rolls on onto the face: the roll-on piece is not built
```

**What caused it.** At the end of the chain, the edge it runs into is only 1.123 mm long, so the 1 mm round has little room to finish on it. The contact line crosses the edge of an earlier blend and should continue on the next face. scx says openly that this 'rolling on' is not built for this pair of faces.

**Why this verdict**

- scx builds the same design at cut_size = 9.46875 and at 14.4375; it refuses from 9.5 to 14.4062.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.097% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-11.25-chamfer-fillet-chamfer-fillet-10.0-blend-crease.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-11.25-chamfer-fillet-chamfer-fillet-10.0-blend-crease.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 11.25 mm, and an 18 mm hole down the corner. Refused: the 2 mm chamfer on the two edges where the hole breaks out through the sides.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 0: e65: NURBS geometry is not intersected yet (imprint: operand 0: f29: the imprint's walk lost its way)); the largest distance that fits is 1.998 mm
```

**What caused it.** At the end of the chain, the edge it runs into is only 1.503 mm long, so the 2 mm chamfer has almost no room to finish on it. The blends from both sides must be trimmed against each other. One of them is a free-form surface, and the search for the trim line lost its way.

**Why this verdict**

- scx builds the same design at cut_size = 9.46875 and at 14.4375; it refuses from 9.5 to 14.4062.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.097% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).
- The message says 1.998 mm is the largest that fits. That is wrong: larger sizes build on this very body.

**The message itself:** misleading: larger sizes than it names do build.

### angled-corner-block-cut-size-13-chamfer-fillet-chamfer-fillet-10.0-geom-crossing.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-13-chamfer-fillet-chamfer-fillet-10.0-geom-crossing.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 13 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_crossing): chain 0's faces: the end faces' shared edge does not cross the round along the edge at one point
```

**What caused it.** At its ends the round runs onto the block's earlier blends, and the shortest edge it meets there is 2.52 mm long. The end of the blend lies across two faces whose shared edge should cut the blend's end once. The edge is nearly tangent to the blend, so it cuts it twice or not at all, and scx only builds the single crossing.

**Why this verdict**

- scx builds the same design at cut_size = 9.46875 and at 14.4375; it refuses from 9.5 to 14.4062.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.097% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-14.375-chamfer-fillet-chamfer-fillet-10.0-geom-rib-needs-general.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-14.375-chamfer-fillet-chamfer-fillet-10.0-geom-rib-needs-general.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 14.375 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_rib_needs_general): chain 0's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector
```

**What caused it.** At its ends the round runs onto the block's earlier blends, and the shortest edge it meets there is 3.45 mm long. The blend's end has to be cut off by a curved face. scx knows formulas for simple cases (a plane, a matching cylinder). This cut has none, and the general intersection for it is not connected yet.

**Why this verdict**

- scx builds the same design at cut_size = 9.46875 and at 14.4375; it refuses from 9.5 to 14.4062.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.097% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-10.7188-fillet-chamfer-fillet-fillet-geom-rib-trace.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-10.7188-fillet-chamfer-fillet-fillet-geom-rib-trace.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 10.7188 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_rib_trace): chain 0's faces: the round along the edge has no traced cut by the end face: a region of size 0.00001 at (15.000007670371232, 0.00000015541291562020827, 15.580385319866956) is neither proved apart nor loop-free (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At its ends the round runs onto the block's earlier blends, and the shortest edge it meets there is 2.22 mm long. The blend's end has to be cut off by a curved face. scx tries to follow the cut numerically, but near (15.000, 0, 15.580) the two surfaces are almost tangent and it cannot decide how the line runs in a spot 0.01 µm across.

**Why this verdict**

- scx builds the same design at cut_size = 10.6875 and at 11.0625; it refuses from 10.7188 to 11.0312.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00019% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 3% of the material removed, so I only count it as weak support.
- Changing the refused feature's size by only -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-11-fillet-chamfer-fillet-fillet-geom-crossing.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-11-fillet-chamfer-fillet-fillet-geom-crossing.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 11 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_crossing): chain 0's faces: the end faces' shared edge does not cross the round along the edge at one point (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At its ends the round runs onto the block's earlier blends, and the shortest edge it meets there is 2.22 mm long. The end of the blend lies across two faces whose shared edge should cut the blend's end once. The edge is nearly tangent to the blend, so it cuts it twice or not at all, and scx only builds the single crossing.

**Why this verdict**

- scx builds the same design at cut_size = 10.6875 and at 11.0625; it refuses from 10.7188 to 11.0312.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00019% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-13-fillet-fillet-fillet-fillet.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-cut-size-13-fillet-fillet-fillet-fillet.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes rounded 13 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
refused: the fillet cannot be built on the faces beside its edge: the chain turns at the vertex (trace_not_smooth) (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At the end of the chain, the edge it runs into is only 1.427 mm long, so the 1 mm round has little room to finish on it. scx takes the picked edges as one smooth chain, but follows it to a point where the direction jumps. The jump comes from the short piece or from the earlier blend's edge there, where the two edges meet almost, but not quite, smoothly.

**Why this verdict**

- scx builds the same design at cut_size = 12.3438 and at 13.7188; it refuses from 12.375 to 13.6875.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00018% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 6% of the material removed, so I only count it as weak support.

**The message itself:** wrong: it says the blend is impossible.

### angled-corner-block-cut-size-12.5-chamfer-fillet-fillet-fillet-10.0.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-cut-size-12.5-chamfer-fillet-fillet-fillet-10.0.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 12.5 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** The picked chain contains a piece only 0.032 mm long, much shorter than the 1 mm round. scx gives no specific reason. It only says that the round is too large. The step that fails is therefore not known for certain. The very short piece is the most likely trigger.

**Why this verdict**

- scx builds the same design at cut_size = 12.4688 and at 12.7188; it refuses from 12.5 to 12.6875.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 1.3e-05% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: 'too large' with no reason or limit given.

### angled-corner-block-cut-size-14.5-chamfer-fillet-fillet-fillet-10.0.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-cut-size-14.5-chamfer-fillet-fillet-fillet-10.0.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 14.5 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
refused: the fillet cannot be built on the faces beside its edge: the chain turns at the vertex (trace_not_smooth) (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At the end of the chain, the edge it runs into is only 1.679 mm long, so the 1 mm round has little room to finish on it. scx takes the picked edges as one smooth chain, but follows it to a point where the direction jumps. The jump comes from the short piece or from the earlier blend's edge there, where the two edges meet almost, but not quite, smoothly.

**Why this verdict**

- scx builds the same design at cut_size = 13.7188 and at 15.1562; it refuses from 13.75 to 15.125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 1.3e-05% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** wrong: it says the blend is impossible.

### angled-corner-block-cut-size-14.5-fillet-fillet-none-fillet-geom-crossing.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-14.5-fillet-fillet-none-fillet-geom-crossing.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes rounded 14.5 mm, and an 18 mm hole down the corner. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_crossing): chain 0's faces: the end faces' shared edge does not cross the round along the edge at one point
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.583 mm long, so the 1 mm round has almost no room to finish on it. The end of the blend lies across two faces whose shared edge should cut the blend's end once. The edge is nearly tangent to the blend, so it cuts it twice or not at all, and scx only builds the single crossing.

**Why this verdict**

- scx builds the same design at cut_size = 14.4688 and at 14.7188; it refuses from 14.5 to 14.6875.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0001% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-14.6875-fillet-fillet-none-fillet-geom-rib-needs-general.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-14.6875-fillet-fillet-none-fillet-geom-rib-needs-general.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes rounded 14.6875 mm, and an 18 mm hole down the corner. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_rib_needs_general): chain 0's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.666 mm long, so the 1 mm round has almost no room to finish on it. The blend's end has to be cut off by a curved face. scx knows formulas for simple cases (a plane, a matching cylinder). This cut has none, and the general intersection for it is not connected yet.

**Why this verdict**

- scx builds the same design at cut_size = 14.4688 and at 14.7188; it refuses from 14.5 to 14.6875.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0001% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 71396.0494 mm³ against 71396.0494 mm³ expected.
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-16-chamfer-fillet-none-fillet-10.0-geom-crossing.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-16-chamfer-fillet-none-fillet-10.0-geom-crossing.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 16 mm, and an 18 mm hole down the corner. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_crossing): chain 0's faces: the end faces' shared edge does not cross the round along the edge at one point
```

**What caused it.** At the end of the chain, the edge it runs into is only 1.307 mm long, so the 1 mm round has little room to finish on it. The end of the blend lies across two faces whose shared edge should cut the blend's end once. The edge is nearly tangent to the blend, so it cuts it twice or not at all, and scx only builds the single crossing.

**Why this verdict**

- scx builds the same design at cut_size = 15.5625 and at 16.0625; it refuses from 15.5938 to 16.0312.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00052% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.25, 1.5 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-16.0312-chamfer-fillet-none-fillet-10.0-geom-rib-needs-general.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-cut-size-16.0312-chamfer-fillet-none-fillet-10.0-geom-rib-needs-general.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 16.0312 mm, and an 18 mm hole down the corner. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_rib_needs_general): chain 0's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector
```

**What caused it.** At the end of the chain, the edge it runs into is only 1.323 mm long, so the 1 mm round has little room to finish on it. The blend's end has to be cut off by a curved face. scx knows formulas for simple cases (a plane, a matching cylinder). This cut has none, and the general intersection for it is not connected yet.

**Why this verdict**

- scx builds the same design at cut_size = 15.5625 and at 16.0625; it refuses from 15.5938 to 16.0312.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00052% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.25, 1.5 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-cut-size-16-chamfer-fillet-fillet-fillet-10.0.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-cut-size-16-chamfer-fillet-fillet-fillet-10.0.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 16 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 2 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
refused: the fillet cannot be built on the faces beside its edge: the chain turns at the vertex (trace_not_smooth) (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At its ends the round runs onto the block's earlier blends, and the shortest edge it meets there is 2.06 mm long. scx takes the picked edges as one smooth chain, but follows it to a point where the direction jumps. The jump comes from the short piece or from the earlier blend's edge there, where the two edges meet almost, but not quite, smoothly.

**Why this verdict**

- scx builds the same design at cut_size = 15.6875 and at 16.3125; it refuses from 15.7188 to 16.2812.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 7.7e-05% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 71433.7331 mm³ against 71433.7395 mm³ expected.

**The message itself:** wrong: it says the blend is impossible.

### angled-corner-block-hole-size-0.575-chamfer-fillet-none-fillet-10.0-geom-rib-needs-general.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-hole-size-0.575-chamfer-fillet-none-fillet-10.0-geom-rib-needs-general.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 0.575 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_rib_needs_general): chain 0's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.766 mm long, so the 0.575 mm round has little room to finish on it. The blend's end has to be cut off by a curved face. scx knows formulas for simple cases (a plane, a matching cylinder). This cut has none, and the general intersection for it is not connected yet.

**Why this verdict**

- scx builds the same design at hole_size = 0.5625 and at 0.7; it refuses from 0.575 to 0.6875.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.007% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-hole-size-0.6-chamfer-fillet-none-fillet-10.0-geom-crossing.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-hole-size-0.6-chamfer-fillet-none-fillet-10.0-geom-crossing.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 0.6 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_crossing): chain 0's faces: the end faces' shared edge does not cross the round along the edge at one point
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.766 mm long, so the 0.6 mm round has little room to finish on it. The end of the blend lies across two faces whose shared edge should cut the blend's end once. The edge is nearly tangent to the blend, so it cuts it twice or not at all, and scx only builds the single crossing.

**Why this verdict**

- scx builds the same design at hole_size = 0.5625 and at 0.7; it refuses from 0.575 to 0.6875.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.007% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-hole-size-1.2-fillet-fillet-none-fillet-geom-rib-needs-general.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-hole-size-1.2-fillet-fillet-none-fillet-geom-rib-needs-general.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1.2 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_rib_needs_general): chain 0's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.805 mm long, so the 1.2 mm round has almost no room to finish on it. The blend's end has to be cut off by a curved face. scx knows formulas for simple cases (a plane, a matching cylinder). This cut has none, and the general intersection for it is not connected yet.

**Why this verdict**

- scx builds the same design at hole_size = 1.1875 and at 1.4; it refuses from 1.2 to 1.3875.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0052% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-hole-size-1.3-fillet-fillet-none-fillet-geom-crossing.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-hole-size-1.3-fillet-fillet-none-fillet-geom-crossing.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1.3 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_crossing): chain 0's faces: the end faces' shared edge does not cross the round along the edge at one point
```

**What caused it.** At the end of the chain, the edge it runs into is only 0.805 mm long, so the 1.3 mm round has almost no room to finish on it. The end of the blend lies across two faces whose shared edge should cut the blend's end once. The edge is nearly tangent to the blend, so it cuts it twice or not at all, and scx only builds the single crossing.

**Why this verdict**

- scx builds the same design at hole_size = 1.1875 and at 1.4; it refuses from 1.2 to 1.3875.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0052% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 71392.5167 mm³ against 71392.5168 mm³ expected.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-side-size-1.4-fillet-fillet-fillet-fillet.sc

**Not built yet** (strong) · file `gaps/angled-corner-block-side-size-1.4-fillet-fillet-fillet-fillet.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 1.4 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_overflow): a rail leaves its face early: the leaves of a run are not certified: no boundary edge of the face is certified where the rail along the edge leaves it (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At the end of the chain, the edge it runs into is only 1.984 mm long, so the 1 mm round has little room to finish on it. The contact line leaves its face early, and scx cannot find with certainty which boundary edge it crosses there.

**Why this verdict**

- scx builds the same design at side_size = 1.3625 and at 1.4125; it refuses from 1.375 to 1.4.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 3.8e-05% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### angled-corner-block-side-size-4.6-chamfer-fillet-fillet-fillet-10.0.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-side-size-4.6-chamfer-fillet-fillet-fillet-10.0.sc`

A 50 x 50 x 30 block: one upright corner chamfered 10 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are rounded 4.6 mm. Refused: the 1 mm round on the hole's upper rim.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow; the largest radius that fits is 0.386991 mm (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** At its ends the round runs onto the block's earlier blends, and the shortest edge it meets there is 2.92 mm long. scx finds no way to end the blend there. It then searches smaller sizes and names 0.386991 mm, simply the first size that no longer reaches the trouble spot.

**Why this verdict**

- scx builds the same design at side_size = 4.1125 and at 4.925; it refuses from 4.125 to 4.9125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00027% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: the size is not what stops it.

## The finished draft misses a tolerance

### angled-corner-block-corner-size-18.5-fillet-fillet-none-chamfer-blend-finish.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-corner-size-18.5-fillet-fillet-none-chamfer-blend-finish.sc`

A 50 x 50 x 30 block: one upright corner rounded 18.5 mm, that corner cut back by two leaning planes, the edge between the planes rounded 15 mm, and an 18 mm hole down the corner. Refused: the 1 mm chamfer on the hole's upper rim.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_finish): the blended draft is not a body: face f31's forward use of edge e67 leaves the surface's domain at 0.41073289836894755); the largest distance that fits is 0.816 mm
```

**What caused it.** At its ends the chamfer runs onto the block's earlier blends, and the shortest edge it meets there is 2.32 mm long. scx builds the whole blend, but one of its edges leaves the area on which the surface is defined, so its own check rejects the draft.

**Why this verdict**

- scx builds the same design at corner_size = 17.8125 and at 19.4062; it refuses from 17.8438 to 19.375.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.008% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 68% of the material removed, so I only count it as weak support.
- scx's volumes for chamfers on this rim are known to be wrong even where they build (scx docs: chamfer-open-chain-one-offset). So I judged only whether the chamfer can exist, not its volume.
- On the very same body, larger sizes build (1.5 times the refused size).
- The message says 0.816 mm is the largest that fits. That is wrong: larger sizes build on this very body.

**The message itself:** misleading: larger sizes than it names do build.

### angled-corner-block-hole-size-4.6-fillet-chamfer-chamfer-fillet.sc

**Wrong refusal** (strong) · file `gaps/angled-corner-block-hole-size-4.6-fillet-chamfer-chamfer-fillet.sc`

A 50 x 50 x 30 block: one upright corner rounded 15 mm, that corner cut back by two leaning planes, the edge between the planes chamfered 15 mm, and an 18 mm hole down the corner. The edges where the hole breaks out at the sides are chamfered 2 mm. Refused: the 4.6 mm round on the hole's upper rim.

**Message**

```text
scx refuses the fillet (blend_finish): the blended draft is not a body: edge e75 ends 0.000021400307600699725 mm from vertex v52, more than 0.00002 mm
```

**What caused it.** At the end of the chain, the edge it runs into is only 3.556 mm long, so the 4.6 mm round has almost no room to finish on it. scx builds the whole blend, but one edge ends 0.0000214 mm from its corner point and the limit is 0.00002 mm. It misses its own tolerance by 0.0000014 mm. The shape is there; the result was just not computed accurately enough.

**Why this verdict**

- scx builds the same design at hole_size = 4.5875 and at 4.6125; it refuses from 4.6 to 4.6.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 1.3e-08% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 69852.2260 mm³ against 69852.2026 mm³ expected.
- Changing the refused feature's size by only +0.1% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** technical: an internal failure, with no reason a user can act on.
