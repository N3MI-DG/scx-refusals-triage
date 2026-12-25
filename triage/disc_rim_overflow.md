# Disc with a bite in its rim

20 refused files: 10 wrong refusal, 10 not built yet. What the verdicts mean is explained in [TRIAGE.md](../TRIAGE.md).

| Root cause | Files |
|---|---|
| Exact coincidences on the disc: Round, bite and thickness equal each other (or differ by microns), and scx's case rules leave a hole there. | 18 |
| A false size limit from the bite: scx stops because the round passes over the whole bite, although larger rounds work. | 2 |

## Exact coincidences on the disc

### disc-rim-overflow-b-2-2.0-20.0.sc

**Not built yet** (proven) · file `gaps/disc-rim-overflow-b-2-2.0-20.0.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 2 cut through its rim (at -8.34°). The top rim gets a 2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_past_face): the edge does not reach the rib cut past the end face
```

**What caused it.** The round's radius equals the bite's radius exactly (2 mm). At that size the end of the round's contact line lands exactly on a special point of the bite's face, and scx's rules for 'before' and 'after' that point both fail. The edge it wants to shorten does not reach the round's end cut.

**Why this verdict**

- scx builds the same design at b = 1.9375 and at 2.0625; it refuses from 2 to 2.
- Exact volume by formula: 156691.0310 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0001% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### disc-rim-overflow-b-2-2.0-10.0.sc

**Not built yet** (proven) · file `gaps/disc-rim-overflow-b-2-2.0-10.0.sc`

A disc of radius 50 and thickness 10 with a round bite of radius 2 cut through its rim (at -8.34°). The top rim gets a 2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_past_face): the edge does not reach the rib cut past the end face
```

**What caused it.** The round's radius equals the bite's radius exactly (2 mm). At that size the end of the round's contact line lands exactly on a special point of the bite's face, and scx's rules for 'before' and 'after' that point both fail. The edge it wants to shorten does not reach the round's end cut.

**Why this verdict**

- scx builds the same design at b = 1.9375 and at 2.0625; it refuses from 2 to 2.
- Exact volume by formula: 78213.5132 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00021% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### disc-rim-overflow-b-16-16.0-20.0.sc

**Wrong refusal** (proven) · file `gaps/disc-rim-overflow-b-16-16.0-20.0.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 16 cut through its rim (at -8.34°). The top rim gets a 16 mm round.

**Message**

```text
scx refuses the fillet (blend_finish): the blended draft is not a body: face f11 covers a place twice across a period in u
```

**What caused it.** The round's radius equals the bite's radius exactly (16 mm). At that size the end of the round's contact line lands exactly on a special point of the bite's face, and scx's rules for 'before' and 'after' that point both fail. The finished face then fails scx's own consistency test (it covers one place twice where the surface closes on itself).

**Why this verdict**

- scx builds the same design at b = 15.9375 and at 16.0625; it refuses from 16 to 16.
- Exact volume by formula: 135184.3958 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 1.9e-05% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only -0.001% or -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### disc-rim-overflow-b-16.5-20.0-20.0-blend-finish.sc

**Wrong refusal** (proven) · file `gaps/disc-rim-overflow-b-16.5-20.0-20.0-blend-finish.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 16.5 cut through its rim (at -8.34°). The top rim gets a 20 mm round.

**Message**

```text
scx refuses the fillet (blend_finish): the blended draft is not a body: face f11's forward pcurve of edge e17 is 0.0000144491655236081 mm off the edge at 0, more than 0.00001 mm
```

**What caused it.** The round's radius equals the disc's thickness exactly (20 mm), so the side wall is used up just as the round reaches the bottom rim and nothing is left between them. The bite of 16.5 mm cuts through that zero-width place. The finished face then fails scx's own consistency test (an edge lies 0.0000144 mm off its line, over the limit of 0.00001 mm).

**Why this verdict**

- scx builds the same design at b = 16.3125 and at 18.3125; it refuses from 16.375 to 18.25.
- Exact volume by formula: 127096.8056 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00033% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only -0.001% or -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### disc-rim-overflow-b-17-20.0-20.0-blend-loop.sc

**Wrong refusal** (proven) · file `gaps/disc-rim-overflow-b-17-20.0-20.0-blend-loop.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 17 cut through its rim (at -8.34°). The top rim gets a 20 mm round.

**Message**

```text
scx refuses the fillet (blend_loop): a loop of the face does not close
```

**What caused it.** The round's radius equals the disc's thickness exactly (20 mm), so the side wall is used up just as the round reaches the bottom rim and nothing is left between them. The bite of 17 mm cuts through that zero-width place. The outline of one face then does not close.

**Why this verdict**

- scx builds the same design at b = 16.3125 and at 18.3125; it refuses from 16.375 to 18.25.
- Exact volume by formula: 126717.6845 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00033% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only -0.001% or -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### disc-rim-overflow-b-18-20.0-20.0-blend-rib.sc

**Wrong refusal** (proven) · file `gaps/disc-rim-overflow-b-18-20.0-20.0-blend-rib.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 18 cut through its rim (at -8.34°). The top rim gets a 20 mm round.

**Message**

```text
scx refuses the fillet (blend_rib): a rib at the vertex ends at no rail's end
```

**What caused it.** The round's radius equals the disc's thickness exactly (20 mm), so the side wall is used up just as the round reaches the bottom rim and nothing is left between them. The bite of 18 mm cuts through that zero-width place. The short edge that closes the round's end then finishes on neither contact line.

**Why this verdict**

- scx builds the same design at b = 16.3125 and at 18.3125; it refuses from 16.375 to 18.25.
- Exact volume by formula: 125921.1801 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00033% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only -0.001% or -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### disc-rim-overflow-r-2-10.0-2.0-90.0.sc

**Wrong refusal** (proven) · file `gaps/disc-rim-overflow-r-2-10.0-2.0-90.0.sc`

A disc of radius 50 and thickness 10 with a round bite of radius 2 cut through its rim (at 90°). The top rim gets a 2 mm round.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The round's radius equals the bite's radius exactly (2 mm). At that size the end of the round's contact line lands exactly on a special point of the bite's face, and scx's rules for 'before' and 'after' that point both fail. The edge at the corner cannot be shortened to the end of the contact line.

**Why this verdict**

- scx builds the same design at r = 1.99805 and at 2.00195; it refuses from 2 to 2.
- Exact volume by formula: 78213.5132 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 3.9e-08% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### disc-rim-overflow-r-2-20.0-2.0-90.0.sc

**Wrong refusal** (proven) · file `gaps/disc-rim-overflow-r-2-20.0-2.0-90.0.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 2 cut through its rim (at 90°). The top rim gets a 2 mm round.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The round's radius equals the bite's radius exactly (2 mm). At that size the end of the round's contact line lands exactly on a special point of the bite's face, and scx's rules for 'before' and 'after' that point both fail. The edge at the corner cannot be shortened to the end of the contact line.

**Why this verdict**

- scx builds the same design at r = 1.99805 and at 2.00195; it refuses from 2 to 2.
- Exact volume by formula: 156691.0310 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 4e-08% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### disc-rim-overflow-r-2-5.0-2.0-8.34.sc

**Not built yet** (proven) · file `gaps/disc-rim-overflow-r-2-5.0-2.0-8.34.sc`

A disc of radius 50 and thickness 5 with a round bite of radius 2 cut through its rim (at -8.34°). The top rim gets a 2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_past_face): the edge does not reach the rib cut past the end face
```

**What caused it.** The round's radius equals the bite's radius exactly (2 mm). At that size the end of the round's contact line lands exactly on a special point of the bite's face, and scx's rules for 'before' and 'after' that point both fail. The edge it wants to shorten does not reach the round's end cut.

**Why this verdict**

- scx builds the same design at r = 1.99805 and at 2.00195; it refuses from 2 to 2.
- Exact volume by formula: 38974.7543 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 3.9e-08% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### disc-rim-overflow-r-2-20.0-2.0-8.34.sc

**Not built yet** (proven) · file `gaps/disc-rim-overflow-r-2-20.0-2.0-8.34.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 2 cut through its rim (at -8.34°). The top rim gets a 2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_past_face): the edge does not reach the rib cut past the end face
```

**What caused it.** The round's radius equals the bite's radius exactly (2 mm). At that size the end of the round's contact line lands exactly on a special point of the bite's face, and scx's rules for 'before' and 'after' that point both fail. The edge it wants to shorten does not reach the round's end cut.

**Why this verdict**

- scx builds the same design at r = 1.99805 and at 2.00195; it refuses from 2 to 2.
- Exact volume by formula: 156691.0310 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 3.9e-08% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### disc-rim-overflow-r-2-5.0-2.0-90.0.sc

**Wrong refusal** (proven) · file `gaps/disc-rim-overflow-r-2-5.0-2.0-90.0.sc`

A disc of radius 50 and thickness 5 with a round bite of radius 2 cut through its rim (at 90°). The top rim gets a 2 mm round.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The round's radius equals the bite's radius exactly (2 mm). At that size the end of the round's contact line lands exactly on a special point of the bite's face, and scx's rules for 'before' and 'after' that point both fail. The edge at the corner cannot be shortened to the end of the contact line.

**Why this verdict**

- scx builds the same design at r = 1.99805 and at 2.00195; it refuses from 2 to 2.
- Exact volume by formula: 38974.7543 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 3.9e-08% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### disc-rim-overflow-r-2-10.0-2.0-8.34.sc

**Not built yet** (proven) · file `gaps/disc-rim-overflow-r-2-10.0-2.0-8.34.sc`

A disc of radius 50 and thickness 10 with a round bite of radius 2 cut through its rim (at -8.34°). The top rim gets a 2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_past_face): the edge does not reach the rib cut past the end face
```

**What caused it.** The round's radius equals the bite's radius exactly (2 mm). At that size the end of the round's contact line lands exactly on a special point of the bite's face, and scx's rules for 'before' and 'after' that point both fail. The edge it wants to shorten does not reach the round's end cut.

**Why this verdict**

- scx builds the same design at r = 1.99805 and at 2.00195; it refuses from 2 to 2.
- Exact volume by formula: 78213.5132 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 3.9e-08% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### disc-rim-overflow-r-20.0078-20.0-2.0-90.0-blend-unrolled.sc

**Not built yet** (proven) · file `gaps/disc-rim-overflow-r-20.0078-20.0-2.0-90.0-blend-unrolled.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 2 cut through its rim (at 90°). The top rim gets a 20.0078 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the face is not a plane
```

**What caused it.** The round (20.0078 mm) is just over the disc's thickness (20 mm). The side wall is gone and the round has to end on the bottom rim. That rule works from 20.02 mm up, but 0.0078 mm past the thickness the remaining wall is too thin for scx to treat as either there or gone. It asks for its overflow step onto a flat face, but the next face is the curved bite, which that step does not take.

**Why this verdict**

- scx builds the same design at r = 15.9785 and at 20.0215; it refuses from 15.9805 to 20.0195.
- Exact volume by formula: 132469.7742 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00032% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### disc-rim-overflow-r-20.0078-20.0-2.0-8.34-blend-unrolled.sc

**Not built yet** (proven) · file `gaps/disc-rim-overflow-r-20.0078-20.0-2.0-8.34-blend-unrolled.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 2 cut through its rim (at -8.34°). The top rim gets a 20.0078 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the face is not a plane
```

**What caused it.** The round (20.0078 mm) is just over the disc's thickness (20 mm). The side wall is gone and the round has to end on the bottom rim. That rule works from 20.02 mm up, but 0.0078 mm past the thickness the remaining wall is too thin for scx to treat as either there or gone. It asks for its overflow step onto a flat face, but the next face is the curved bite, which that step does not take.

**Why this verdict**

- scx builds the same design at r = 15.9785 and at 20.0215; it refuses from 15.9805 to 20.0195.
- Exact volume by formula: 132469.7742 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00032% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### disc-rim-overflow-r-20-20.0-20.0-90.0-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/disc-rim-overflow-r-20-20.0-20.0-90.0-blend-trim.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 20 cut through its rim (at 90°). The top rim gets a 20 mm round.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** Three sizes coincide: the round, the bite and the thickness are all 20 mm. The round reaches the bottom rim at the same moment as it reaches the special point of the bite. The edge at the corner cannot be shortened to the end of the contact line.

**Why this verdict**

- scx builds the same design at r = 19.998 and at 20.0215; it refuses from 20 to 20.0195.
- Exact volume by formula: 124178.9713 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0022% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### disc-rim-overflow-r-20-20.0-20.0-8.34-blend-past-face.sc

**Not built yet** (proven) · file `gaps/disc-rim-overflow-r-20-20.0-20.0-8.34-blend-past-face.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 20 cut through its rim (at -8.34°). The top rim gets a 20 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_past_face): the edge does not reach the rib cut past the end face
```

**What caused it.** Three sizes coincide: the round, the bite and the thickness are all 20 mm. The round reaches the bottom rim at the same moment as it reaches the special point of the bite. The edge it wants to shorten does not reach the round's end cut.

**Why this verdict**

- scx builds the same design at r = 19.998 and at 20.0215; it refuses from 20 to 20.0195.
- Exact volume by formula: 124178.9713 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0022% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### disc-rim-overflow-r-20.0078-20.0-20.0-8.34-blend-unrolled.sc

**Not built yet** (proven) · file `gaps/disc-rim-overflow-r-20.0078-20.0-20.0-8.34-blend-unrolled.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 20 cut through its rim (at -8.34°). The top rim gets a 20.0078 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the face is not a plane
```

**What caused it.** The round (20.0078 mm) is just over the disc's thickness (20 mm). The side wall is gone and the round has to end on the bottom rim. That rule works from 20.02 mm up, but 0.0078 mm past the thickness the remaining wall is too thin for scx to treat as either there or gone. It asks for its overflow step onto a flat face, but the next face is the curved bite, which that step does not take.

**Why this verdict**

- scx builds the same design at r = 19.998 and at 20.0215; it refuses from 20 to 20.0195.
- Exact volume by formula: 124163.0117 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0022% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.1% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### disc-rim-overflow-r-20.0078-20.0-20.0-90.0-blend-unrolled.sc

**Not built yet** (proven) · file `gaps/disc-rim-overflow-r-20.0078-20.0-20.0-90.0-blend-unrolled.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 20 cut through its rim (at 90°). The top rim gets a 20.0078 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the face is not a plane
```

**What caused it.** The round (20.0078 mm) is just over the disc's thickness (20 mm). The side wall is gone and the round has to end on the bottom rim. That rule works from 20.02 mm up, but 0.0078 mm past the thickness the remaining wall is too thin for scx to treat as either there or gone. It asks for its overflow step onto a flat face, but the next face is the curved bite, which that step does not take.

**Why this verdict**

- scx builds the same design at r = 19.998 and at 20.0215; it refuses from 20 to 20.0195.
- Exact volume by formula: 124163.0117 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0022% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.1% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

## A false size limit from the bite

### disc-rim-overflow-r-18-20.0-2.0-90.0-too-large.sc

**Wrong refusal** (proven) · file `gaps/disc-rim-overflow-r-18-20.0-2.0-90.0-too-large.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 2 cut through its rim (at 90°). The top rim gets an 18 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow: the round passes over the face it ends on (chain 0's faces: the rail along the edge passes over the end face, which falls away under the round: a radius below 1.9899999999939844e0 mm fits); the largest radius that fits is 1.99 mm
```

**What caused it.** The round is much larger than the bite (18 mm against 2 mm), so where the rim stops at the bite, the round's end passes over the whole curved face of the bite. scx takes that as proof that the round cannot end there and names 1.99 mm, just under the bite's radius, as the largest size. The end cut exists all the same: the bite goes straight down, so it simply cuts through the finished round.

**Why this verdict**

- scx builds the same design at r = 15.9785 and at 20.0215; it refuses from 15.9805 to 20.0195.
- Exact volume by formula: 136948.1617 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00032% of the change across it), so the shape passes smoothly through the refused range.
- The message says 1.99 mm is the largest that fits. That is wrong: 20.0215 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

### disc-rim-overflow-r-18-20.0-2.0-8.34-too-large.sc

**Wrong refusal** (proven) · file `gaps/disc-rim-overflow-r-18-20.0-2.0-8.34-too-large.sc`

A disc of radius 50 and thickness 20 with a round bite of radius 2 cut through its rim (at -8.34°). The top rim gets an 18 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow: the round passes over the face it ends on (chain 0's faces: the rail along the edge passes over the end face, which falls away under the round: a radius below 1.9899999999939844e0 mm fits); the largest radius that fits is 1.99 mm
```

**What caused it.** The round is much larger than the bite (18 mm against 2 mm), so where the rim stops at the bite, the round's end passes over the whole curved face of the bite. scx takes that as proof that the round cannot end there and names 1.99 mm, just under the bite's radius, as the largest size. The end cut exists all the same: the bite goes straight down, so it simply cuts through the finished round.

**Why this verdict**

- scx builds the same design at r = 15.9785 and at 20.0215; it refuses from 15.9805 to 20.0195.
- Exact volume by formula: 136948.1617 mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00032% of the change across it), so the shape passes smoothly through the refused range.
- The message says 1.99 mm is the largest that fits. That is wrong: 20.0215 mm builds.

**The message itself:** misleading: larger sizes than it names do build.
