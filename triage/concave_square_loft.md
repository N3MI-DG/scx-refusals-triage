# Loft from a concave square to a circle

23 refused files: 3 wrong refusal, 20 not built yet. What the verdicts mean is explained in [TRIAGE.md](../TRIAGE.md).

| Root cause | Files |
|---|---|
| Contact line along an inner line of a free-form wall: A proof fails at a patch boundary of a NURBS surface. | 15 |
| A false fold at a near-cusp: The ball's path wobbles and scx reads it as a fold. | 3 |
| Overflow over a curved edge: The overflow step exists only for straight edges. | 3 |
| End cut without a formula: A free-form round cut by an end face needs an intersection that is not connected yet. | 2 |

## Contact line along an inner line of a free-form wall

### concave-square-loft-side-0.09375-off-1.0-4.0-trace-rail.sc

**Not built yet** (strong) · file `gaps/concave-square-loft-side-0.09375-off-1.0-4.0-trace-rail.sc`

A loft from a square with concave sides (4 mm deep, each side in one piece, drawn starting from side 1) to a circle. Its four corner edges get a 0.09375 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.00513896527261652, -0.005138846063326969]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0051 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 0.0925 and at 0.1325; it refuses from 0.09375 to 0.13125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0059% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 21131.8024 mm³ against 21131.8071 mm³ expected.
- Changing the refused feature's size by only -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-0.09375-off-0.0-4.0-trace-rail.sc

**Not built yet** (strong) · file `gaps/concave-square-loft-side-0.09375-off-0.0-4.0-trace-rail.sc`

A loft from a square with concave sides (4 mm deep, each side in one piece, drawn starting from side 0) to a circle. Its four corner edges get a 0.09375 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.005138965264033099, -0.005138846054743548]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0051 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 0.0925 and at 0.1325; it refuses from 0.09375 to 0.13125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0059% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 21131.8024 mm³ against 21131.8071 mm³ expected.
- Changing the refused feature's size by only -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-0.15-on-0.0-3.5.sc

**Not built yet** (strong) · file `gaps/concave-square-loft-side-0.15-on-0.0-3.5.sc`

A loft from a square with concave sides (3.5 mm deep, each side in two pieces, drawn starting from side 0) to a circle. Its four corner edges get a 0.15 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.020403814161267568, -0.020403694951978017]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0204 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 0.14875 and at 0.15125; it refuses from 0.15 to 0.15.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 1.7e-05% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4806.1468 mm³ against 4806.1507 mm³ expected.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-0.16-off-0.0-3.5.sc

**Not built yet** (proven) · file `gaps/concave-square-loft-side-0.16-off-0.0-3.5.sc`

A loft from a square with concave sides (3.5 mm deep, each side in one piece, drawn starting from side 0) to a circle. Its four corner edges get a 0.16 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.021207972175925, -0.021207852966635448]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0212 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 0.15875 and at 0.16125; it refuses from 0.16 to 0.16.
- The same solid builds when the square is drawn starting from another side (for example side 1), always with volume 6358.2602 mm³. So the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00017% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 6358.2583 mm³ against 6358.2602 mm³ expected.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-0.17-on-0.0-3.5.sc

**Not built yet** (strong) · file `gaps/concave-square-loft-side-0.17-on-0.0-3.5.sc`

A loft from a square with concave sides (3.5 mm deep, each side in two pieces, drawn starting from side 0) to a circle. Its four corner edges get a 0.17 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.022528362431189813, -0.022528243221900262]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0225 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 0.16875 and at 0.17375; it refuses from 0.17 to 0.1725.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 1.5e-05% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4804.7050 mm³ against 4804.7114 mm³ expected.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-0.8-off-0.0-3.0.sc

**Not built yet** (strong) · file `gaps/concave-square-loft-side-0.8-off-0.0-3.0.sc`

A loft from a square with concave sides (3 mm deep, each side in one piece, drawn starting from side 0) to a circle. Its four corner edges get a 0.8 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.07366627682708743, -0.07366615761779788]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0737 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 0.475 and at 1.1875; it refuses from 0.4875 to 1.175.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.037% of the change across it), so the shape passes smoothly through the refused range.
- Drawing the square from any of its four sides gives the same refusal, so the starting side is not the trigger here.
- OpenCascade, an independent CAD kernel, builds it: 5375.5122 mm³ against 5375.8621 mm³ expected.
- Changing the refused feature's size by only +0.001% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-0.8-off-1.0-3.0.sc

**Not built yet** (strong) · file `gaps/concave-square-loft-side-0.8-off-1.0-3.0.sc`

A loft from a square with concave sides (3 mm deep, each side in one piece, drawn starting from side 1) to a circle. Its four corner edges get a 0.8 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.07366627681091603, -0.07366615760162648]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0737 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 0.475 and at 1.1875; it refuses from 0.4875 to 1.175.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.017% of the change across it), so the shape passes smoothly through the refused range.
- Drawing the square from any of its four sides gives the same refusal, so the starting side is not the trigger here.
- OpenCascade, an independent CAD kernel, builds it: 5375.5122 mm³ against 5375.6067 mm³ expected.
- Changing the refused feature's size by only +0.001% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-1.4-off-1.0-2.0.sc

**Not built yet** (proven) · file `gaps/concave-square-loft-side-1.4-off-1.0-2.0.sc`

A loft from a square with concave sides (2 mm deep, each side in one piece, drawn starting from side 1) to a circle. Its four corner edges get a 1.4 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.0366562082004101, -0.03665608899112055]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0367 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 1.3875 and at 1.4625; it refuses from 1.4 to 1.45.
- The same solid builds when the square is drawn starting from another side (for example side 0), always with volume 5220.1910 mm³. So the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 7.1e-05% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 5219.9322 mm³ against 5220.1910 mm³ expected.
- Changing the refused feature's size by only +0.001% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-1.4-off-2.0-2.0.sc

**Not built yet** (proven) · file `gaps/concave-square-loft-side-1.4-off-2.0-2.0.sc`

A loft from a square with concave sides (2 mm deep, each side in one piece, drawn starting from side 2) to a circle. Its four corner edges get a 1.4 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.03665620824795582, -0.03665608903866627]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0367 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 1.3875 and at 1.4625; it refuses from 1.4 to 1.45.
- The same solid builds when the square is drawn starting from another side (for example side 0), always with volume 5220.1910 mm³. So the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 7.1e-05% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 5219.9322 mm³ against 5220.1910 mm³ expected.
- Changing the refused feature's size by only +0.001% or -0.001% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-1.4-off-3.0-2.0.sc

**Not built yet** (proven) · file `gaps/concave-square-loft-side-1.4-off-3.0-2.0.sc`

A loft from a square with concave sides (2 mm deep, each side in one piece, drawn starting from side 3) to a circle. Its four corner edges get a 1.4 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.03665620816990672, -0.03665608896061717]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0367 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 1.3875 and at 1.4625; it refuses from 1.4 to 1.45.
- The same solid builds when the square is drawn starting from another side (for example side 0), always with volume 5220.1910 mm³. So the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 7.1e-05% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 5219.9322 mm³ against 5220.1910 mm³ expected.
- Changing the refused feature's size by only +0.001% or -0.001% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-1.8-off-3.0-2.0.sc

**Not built yet** (proven) · file `gaps/concave-square-loft-side-1.8-off-3.0-2.0.sc`

A loft from a square with concave sides (2 mm deep, each side in one piece, drawn starting from side 3) to a circle. Its four corner edges get a 1.8 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.049251828105155285, -0.049251708895865734]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0493 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 1.65 and at 1.9375; it refuses from 1.6625 to 1.925.
- The same solid builds when the square is drawn starting from another side (for example side 1), always with volume 5187.3250 mm³. So the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00031% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 5186.7183 mm³ against 5187.3256 mm³ expected.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-2-off-2.0-2.0.sc

**Not built yet** (proven) · file `gaps/concave-square-loft-side-2-off-2.0-2.0.sc`

A loft from a square with concave sides (2 mm deep, each side in one piece, drawn starting from side 2) to a circle. Its four corner edges get a 2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.056294947854285404, -0.056294828644995853]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0563 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 1.775 and at 2.35; it refuses from 1.7875 to 2.3375.
- The same solid builds when the square is drawn starting from another side (for example side 3), always with volume 5168.7811 mm³. So the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00073% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 5167.9199 mm³ against 5168.7850 mm³ expected.
- Changing the refused feature's size by only +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-2-off-1.0-2.0.sc

**Not built yet** (proven) · file `gaps/concave-square-loft-side-2-off-1.0-2.0.sc`

A loft from a square with concave sides (2 mm deep, each side in one piece, drawn starting from side 1) to a circle. Its four corner edges get a 2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.056294947867875596, -0.056294828658586045]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0563 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 1.8375 and at 2.35; it refuses from 1.85 to 2.3375.
- The same solid builds when the square is drawn starting from another side (for example side 0), always with volume 5168.7811 mm³. So the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00047% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 5167.9199 mm³ against 5168.7836 mm³ expected.
- Changing the refused feature's size by only +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-2.2-off-0.0-2.0.sc

**Not built yet** (strong) · file `gaps/concave-square-loft-side-2.2-off-0.0-2.0.sc`

A loft from a square with concave sides (2 mm deep, each side in one piece, drawn starting from side 0) to a circle. Its four corner edges get a 2.2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.06401829241908594, -0.06401817320979639]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0640 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 2.0625 and at 2.35; it refuses from 2.075 to 2.3375.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00039% of the change across it), so the shape passes smoothly through the refused range.
- Drawing the square from any of its four sides gives the same refusal, so the starting side is not the trigger here.
- OpenCascade, an independent CAD kernel, builds it: 5147.7552 mm³ against 5148.9338 mm³ expected.
- Changing the refused feature's size by only +0.001% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-2.2-off-3.0-2.0.sc

**Not built yet** (strong) · file `gaps/concave-square-loft-side-2.2-off-3.0-2.0.sc`

A loft from a square with concave sides (2 mm deep, each side in one piece, drawn starting from side 3) to a circle. Its four corner edges get a 2.2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [-0.06401829236495751, -0.06401817315566796]: a NURBS support's knot line is crossed
```

**What caused it.** The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle (at t = -0.0640 along the edge). scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line.

**Why this verdict**

- scx builds the same design at side = 2.0875 and at 2.35; it refuses from 2.1 to 2.3375.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 9.9e-05% of the change across it), so the shape passes smoothly through the refused range.
- Drawing the square from any of its four sides gives the same refusal, so the starting side is not the trigger here.
- OpenCascade, an independent CAD kernel, builds it: 5147.7552 mm³ against 5148.9335 mm³ expected.
- Changing the refused feature's size by only +0.001% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

## A false fold at a near-cusp

### concave-square-loft-side-0.05-on-0.0-4.0-trace-folds.sc

**Wrong refusal** (strong) · file `gaps/concave-square-loft-side-0.05-on-0.0-4.0-trace-folds.sc`

A loft from a square with concave sides (4 mm deep, each side in two pieces, drawn starting from side 0) to a circle. Its four corner edges get a 0.05 mm round.

**Message**

```text
refused: the fillet cannot be built on the faces beside its edge: along the edge the stations' planes fold at t = 0.332356286406485: the ball's centre runs back along its path (trace_folds) (failing edge: pick #1/4 at (-27.853, -27.853, 9.974))
```

**What caused it.** At 4 mm sag the corner of the loft is almost a cusp and swells far outside the square (the trouble spot is at 27.85, 27.85, 9.97, for a square that reaches 10). scx follows the centre of the rolling ball and sees it move backwards for a moment, which would mean that the round folds over itself. A real fold gets worse as the ball grows, yet larger rounds build here. So this is a wobble in the computed path at a near-cusp, not a real fold.

**Why this verdict**

- scx builds the same design at side = 0.0425 and at 0.0625; it refuses from 0.04375 to 0.06125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0027% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** wrong: it says the blend is impossible.

### concave-square-loft-side-0.1-off-0.0-4.0-trace-folds.sc

**Wrong refusal** (strong) · file `gaps/concave-square-loft-side-0.1-off-0.0-4.0-trace-folds.sc`

A loft from a square with concave sides (4 mm deep, each side in one piece, drawn starting from side 0) to a circle. Its four corner edges get a 0.1 mm round.

**Message**

```text
refused: the fillet cannot be built on the faces beside its edge: along the edge the stations' planes fold at t = 0.3231665458786166: the ball's centre runs back along its path (trace_folds) (failing edge: pick #1/4 at (-27.853, -27.853, 9.974))
```

**What caused it.** At 4 mm sag the corner of the loft is almost a cusp and swells far outside the square (the trouble spot is at 27.85, 27.85, 9.97, for a square that reaches 10). scx follows the centre of the rolling ball and sees it move backwards for a moment, which would mean that the round folds over itself. A real fold gets worse as the ball grows, yet larger rounds build here. So this is a wobble in the computed path at a near-cusp, not a real fold.

**Why this verdict**

- scx builds the same design at side = 0.0925 and at 0.1325; it refuses from 0.09375 to 0.13125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0059% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** wrong: it says the blend is impossible.

### concave-square-loft-side-0.1-off-1.0-4.0-trace-folds.sc

**Wrong refusal** (strong) · file `gaps/concave-square-loft-side-0.1-off-1.0-4.0-trace-folds.sc`

A loft from a square with concave sides (4 mm deep, each side in one piece, drawn starting from side 1) to a circle. Its four corner edges get a 0.1 mm round.

**Message**

```text
refused: the fillet cannot be built on the faces beside its edge: along the edge the stations' planes fold at t = 0.3231663394030072: the ball's centre runs back along its path (trace_folds) (failing edge: pick #1/4 at (27.853, -27.853, 9.974))
```

**What caused it.** At 4 mm sag the corner of the loft is almost a cusp and swells far outside the square (the trouble spot is at 27.85, 27.85, 9.97, for a square that reaches 10). scx follows the centre of the rolling ball and sees it move backwards for a moment, which would mean that the round folds over itself. A real fold gets worse as the ball grows, yet larger rounds build here. So this is a wobble in the computed path at a near-cusp, not a real fold.

**Why this verdict**

- scx builds the same design at side = 0.0925 and at 0.1325; it refuses from 0.09375 to 0.13125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0059% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** wrong: it says the blend is impossible.

## Overflow over a curved edge

### concave-square-loft-side-0.06-on-0.0-4.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/concave-square-loft-side-0.06-on-0.0-4.0-blend-unrolled.sc`

A loft from a square with concave sides (4 mm deep, each side in two pieces, drawn starting from side 0) to a circle. Its four corner edges get a 0.06 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line
```

**What caused it.** Near the top circle, or at the swollen corner, the strip of wall beside the edge gets narrower than the round, so the round has to run over the next edge. scx has this overflow step only for straight edges, and here the edge is a curve.

**Why this verdict**

- scx builds the same design at side = 0.0425 and at 0.0625; it refuses from 0.04375 to 0.06125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0027% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-0.12-off-1.0-4.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/concave-square-loft-side-0.12-off-1.0-4.0-blend-unrolled.sc`

A loft from a square with concave sides (4 mm deep, each side in one piece, drawn starting from side 1) to a circle. Its four corner edges get a 0.12 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line
```

**What caused it.** Near the top circle, or at the swollen corner, the strip of wall beside the edge gets narrower than the round, so the round has to run over the next edge. scx has this overflow step only for straight edges, and here the edge is a curve.

**Why this verdict**

- scx builds the same design at side = 0.0925 and at 0.1325; it refuses from 0.09375 to 0.13125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0059% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-0.12-off-0.0-4.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/concave-square-loft-side-0.12-off-0.0-4.0-blend-unrolled.sc`

A loft from a square with concave sides (4 mm deep, each side in one piece, drawn starting from side 0) to a circle. Its four corner edges get a 0.12 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the edge is not a line
```

**What caused it.** Near the top circle, or at the swollen corner, the strip of wall beside the edge gets narrower than the round, so the round has to run over the next edge. scx has this overflow step only for straight edges, and here the edge is a curve.

**Why this verdict**

- scx builds the same design at side = 0.0925 and at 0.1325; it refuses from 0.09375 to 0.13125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0059% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

## End cut without a formula

### concave-square-loft-side-2.7-off-0.0-1.0.sc

**Not built yet** (strong) · file `gaps/concave-square-loft-side-2.7-off-0.0-1.0.sc`

A loft from a square with concave sides (1 mm deep, each side in one piece, drawn starting from side 0) to a circle. Its four corner edges get a 2.7 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_rib_needs_general): chain 0's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector (failing edge: pick #1/4 at (-8.373, -8.373, 11.066))
```

**What caused it.** At its end the round has to be cut off by the loft's flat end face. The round here is a free-form surface, so there is no formula for the cut, and the general intersection for it is not connected yet.

**Why this verdict**

- scx builds the same design at side = 2.625 and at 2.825; it refuses from 2.6375 to 2.8125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0004% of the change across it), so the shape passes smoothly through the refused range.
- Drawing the square from any of its four sides gives the same refusal, so the starting side is not the trigger here.
- OpenCascade, an independent CAD kernel, builds it: 5457.5580 mm³ against 5458.2370 mm³ expected.

**The message itself:** honest: it says scx cannot build this.

### concave-square-loft-side-2.7-off-1.0-1.0.sc

**Not built yet** (strong) · file `gaps/concave-square-loft-side-2.7-off-1.0-1.0.sc`

A loft from a square with concave sides (1 mm deep, each side in one piece, drawn starting from side 1) to a circle. Its four corner edges get a 2.7 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (geom_rib_needs_general): chain 0's faces: the round along the edge has no closed-form cut by the end face: row BL7n's intersector (failing edge: pick #1/4 at (8.373, -8.373, 11.066))
```

**What caused it.** At its end the round has to be cut off by the loft's flat end face. The round here is a free-form surface, so there is no formula for the cut, and the general intersection for it is not connected yet.

**Why this verdict**

- scx builds the same design at side = 2.625 and at 2.825; it refuses from 2.6375 to 2.8125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0004% of the change across it), so the shape passes smoothly through the refused range.
- Drawing the square from any of its four sides gives the same refusal, so the starting side is not the trigger here.
- OpenCascade, an independent CAD kernel, builds it: 5457.5580 mm³ against 5458.2370 mm³ expected.

**The message itself:** honest: it says scx cannot build this.
