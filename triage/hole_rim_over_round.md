# Hole rim over an earlier round

7 refused files: 3 wrong refusal, 4 not built yet. What the verdicts mean is explained in [TRIAGE.md](../TRIAGE.md).

| Root cause | Files |
|---|---|
| Rim blend rolling onto an earlier round: Continuing onto the next smooth face is not built. | 4 |
| Chamfer foot touching the bottom circle: Known bug PF5548: a tangential touch where scx needs a crossing. | 2 |
| Chamfer foot passing onto the next face: The foot crosses onto the left face; documented as not built. | 1 |

## Rim blend rolling onto an earlier round

### hole-rim-over-round-R-4.5-round-10.0-1.0-trace-rail.sc

**Not built yet** (strong) · file `gaps/hole-rim-over-round-R-4.5-round-10.0-1.0-trace-rail.sc`

A 50 x 50 x 10 block whose top-left edge is rounded 4.5 mm, with a 10 mm hole centred 10 mm in from the left. The hole's rim gets a 1 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (trace_rail): a chain of ask 0: along the edge: the rails over t in [1.2975332362488086, 1.2975332362488086]: the ends are not increasing and finite
```

**What caused it.** The hole's edge is 5 mm from the left face and the round reaches 1 mm further, to 4 mm. The earlier round ends at 4.5 mm, so the round's contact line crosses from the flat top onto that round and back again. The two crossing points lie so close together that scx gets a stretch with the same start and end value and stops. Continuing a blend onto the next smooth face ('rolling on') is not built yet.

**Why this verdict**

- OpenCascade builds a valid body at the refused size (volume 23990.1983 mm³, 11 faces).
- scx builds the same design at R = 4 and at 5.01562; it refuses from 4.01562 to 5.

**The message itself:** honest: it says scx cannot build this.

### hole-rim-over-round-R-4.5-chamfer-10.0-1.0-trace-rail.sc

**Not built yet** (strong) · file `gaps/hole-rim-over-round-R-4.5-chamfer-10.0-1.0-trace-rail.sc`

A 50 x 50 x 10 block whose top-left edge is rounded 4.5 mm, with a 10 mm hole centred 10 mm in from the left. The hole's rim gets a 1 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (trace_rail): a chain of ask 0: along the edge: the rails over t in [1.2975332362487357, 1.2975332362487357]: the ends are not increasing and finite); the largest distance that fits is 0.5 mm
```

**What caused it.** The hole's edge is 5 mm from the left face and the chamfer reaches 1 mm further, to 4 mm. The earlier round ends at 4.5 mm, so the chamfer's contact line crosses from the flat top onto that round and back again. The two crossing points lie so close together that scx gets a stretch with the same start and end value and stops. Continuing a blend onto the next smooth face ('rolling on') is not built yet.

**Why this verdict**

- OpenCascade builds a valid body at the refused size (volume 23980.5386 mm³, 11 faces).
- scx builds the same design at R = 4 and at 5.01562; it refuses from 4.01562 to 5.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### hole-rim-over-round-R-5-chamfer-10.0-1.0-trace-no-crossing.sc

**Wrong refusal** (strong) · file `gaps/hole-rim-over-round-R-5-chamfer-10.0-1.0-trace-no-crossing.sc`

A 50 x 50 x 10 block whose top-left edge is rounded 5 mm, with a 10 mm hole centred 10 mm in from the left. The hole's rim gets a 1 mm chamfer.

**Message**

```text
refused: the chamfer cannot be built on the faces beside its edge: no boundary edge of the face is certified where the rail along the edge leaves it (trace_no_crossing)
```

**What caused it.** The hole's edge is 5 mm from the left face and the chamfer reaches 1 mm further, to 4 mm. The earlier round ends at 5 mm, so the chamfer's contact line crosses from the flat top onto that round and back again. Here the round's edge line is also exactly tangent to the hole's edge (both at 5 mm), so the rim only touches the round in one point and scx finds no clear place where the contact line leaves the top face. Continuing a blend onto the next smooth face ('rolling on') is not built yet.

**Why this verdict**

- OpenCascade builds a valid body at the refused size (volume 23929.5294 mm³, 11 faces).
- scx builds the same design at R = 4 and at 5.01562; it refuses from 4.01562 to 5.

**The message itself:** wrong: it says the blend is impossible.

### hole-rim-over-round-R-5-round-10.0-1.0-trace-no-crossing.sc

**Wrong refusal** (strong) · file `gaps/hole-rim-over-round-R-5-round-10.0-1.0-trace-no-crossing.sc`

A 50 x 50 x 10 block whose top-left edge is rounded 5 mm, with a 10 mm hole centred 10 mm in from the left. The hole's rim gets a 1 mm round.

**Message**

```text
refused: the fillet cannot be built on the faces beside its edge: no boundary edge of the face is certified where the rail along the edge leaves it (trace_no_crossing) (failing edge: pick #1/2 at (8.491, 29.767, 10.000))
```

**What caused it.** The hole's edge is 5 mm from the left face and the round reaches 1 mm further, to 4 mm. The earlier round ends at 5 mm, so the round's contact line crosses from the flat top onto that round and back again. Here the round's edge line is also exactly tangent to the hole's edge (both at 5 mm), so the rim only touches the round in one point and scx finds no clear place where the contact line leaves the top face. Continuing a blend onto the next smooth face ('rolling on') is not built yet.

**Why this verdict**

- OpenCascade builds a valid body at the refused size (volume 23938.9783 mm³, 11 faces).
- scx builds the same design at R = 4 and at 5.01562; it refuses from 4.01562 to 5.

**The message itself:** wrong: it says the blend is impossible.

## Chamfer foot touching the bottom circle

### hole-rim-over-round-d-9.96875-chamfer-10.0-10.0-body-ody.sc

**Wrong refusal** (proven) · file `gaps/hole-rim-over-round-d-9.96875-chamfer-10.0-10.0-body-ody.sc`

A 50 x 50 x 10 block whose top-left edge is rounded 10 mm, with a 10 mm hole centred 10 mm in from the left. The hole's rim gets a 9.96875 mm chamfer.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: SurfaceFlaw: SurfaceFlaw { face: FaceId(30), flaw: Folds, basis: Sampled { owed: SurfaceHealth } }
CurveShape: CurveShape { edge: EdgeId(34), test: Speed, at: 0.008697791435229795 }
CurveShape: CurveShape { edge: EdgeId(36), test: Speed, at: 15.97752413644168 }
```

**What caused it.** The chamfer's foot on the hole's wall comes within 0.03 mm of the block's bottom, so it runs almost along the hole's bottom circle. scx builds the chamfer, but the face comes out folded over at that end and two of its edges stop moving forward, so its own checker rejects the body.

**Why this verdict**

- The maintainers list this as a known bug (row PF5548): 'every d up to 10.472 is expected to build', with a true volume of 20749.4388 mm³ at 10 mm.
- scx builds the same design at d = 9.9375 and at 10.0312; it refuses from 9.96875 to 10.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0064% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only -0.1% makes it build. A real limit does not behave like that.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### hole-rim-over-round-d-10-chamfer-10.0-10.0-blend-unrolled.sc

**Not built yet** (proven) · file `gaps/hole-rim-over-round-d-10-chamfer-10.0-10.0-blend-unrolled.sc`

A 50 x 50 x 10 block whose top-left edge is rounded 10 mm, with a 10 mm hole centred 10 mm in from the left. The hole's rim gets a 10 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: a rail runs off the face of every edge of the chain at (10.000, 30.000, 0.000) onto the face beyond, and the trim there is not built); the largest distance that fits is 9.97 mm
```

**What caused it.** At exactly 10 mm the chamfer's foot on the hole's wall reaches the block's bottom and touches the hole's bottom circle in one point, tangentially. scx needs a clean crossing there and finds only a touch. The 9.97 mm in the message is just the last size before the touch.

**Why this verdict**

- The maintainers list this as a known bug (row PF5548): 'every d up to 10.472 is expected to build', with a true volume of 20749.4388 mm³ at 10 mm.
- scx builds the same design at d = 9.9375 and at 10.0312; it refuses from 9.96875 to 10.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0064% of the change across it), so the shape passes smoothly through the refused range.
- The message says 9.97 mm is the largest that fits. That is wrong: 10.0312 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

## Chamfer foot passing onto the next face

### hole-rim-over-round-R-9.5-chamfer-10.0-9.0.sc

**Not built yet** (strong) · file `gaps/hole-rim-over-round-R-9.5-chamfer-10.0-9.0.sc`

A 50 x 50 x 10 block whose top-left edge is rounded 9.5 mm, with a 10 mm hole centred 10 mm in from the left. The hole's rim gets a 9 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: a rail runs off the face of every edge of the chain at (5.485, 27.148, -0.000) onto the face beyond, and the trim there is not built); the largest distance that fits is 8.866 mm
```

**What caused it.** The chamfer's foot runs down the earlier round, passes its lower end and goes on onto the left face. The case's own notes give this as valid but 'not yet built where the foot crosses onto the left face'. The 8.866 mm in the message is simply the last size whose foot stays on the round.

**Why this verdict**

- The maintainers' notes for this shape describe the expected solid and say this case is not built yet.
- scx builds the same design at R = 9.15625 and at 10; it refuses from 9.17188 to 9.98438.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.
