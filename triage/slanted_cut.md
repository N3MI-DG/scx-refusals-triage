# Cone cut by a slanted plane

45 refused files: 27 wrong refusal, 18 not built yet. What the verdicts mean is explained in [TRIAGE.md](../TRIAGE.md).

| Root cause | Files |
|---|---|
| Wrong meeting point at the corner of the flat top: Two contact lines meet twice and scx takes the far meeting. | 21 |
| The cut comes down to the base's rim: The blend must run over a round rim onto the base, which is not built. | 13 |
| A sliver of flat top that the blend should swallow: scx tries to fit the blend onto a face a few hundredths of a mm wide. | 8 |
| Two rounds touch along their mitre: Near tangency: the line between two rounds cannot be proven. | 3 |

## Wrong meeting point at the corner of the flat top

### slanted-cut-angle-15-round-1.0-22.0.sc

**Wrong refusal** (likely) · file `gaps/slanted-cut-angle-15-round-1.0-22.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 15°) cut by a slanted plane 22 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 1 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-8.770620767464758, -10, 25) does not close: two rail ends are 17.882565692723304 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-8.771, -10.000, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 17.9 mm apart. The whole crease is 17.5 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at angle = 14.6875 and at 15.625; it refuses from 14.75 to 15.5625.
- On the very same body, larger sizes build (1.1, 1.25, 1.5 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-angle-17-round-2.0-22.0.sc

**Wrong refusal** (likely) · file `gaps/slanted-cut-angle-17-round-2.0-22.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 17°) cut by a slanted plane 22 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 2 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-7.258708530591041, -10, 25) does not close: two rail ends are 25.3138226503251 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-7.259, -10.000, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 25.3 mm apart. The whole crease is 14.5 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at angle = 14.8125 and at 18.3125; it refuses from 14.875 to 18.25.
- On the very same body, larger sizes build (1.5, 2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-angle-17-round-2.0-23.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-angle-17-round-2.0-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 17°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 2 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-10.4040571455385, -6.666666666666668, 25) does not close: two rail ends are 23.702567549761195 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-10.404, -6.667, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 23.7 mm apart. The whole crease is 20.8 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at angle = 16.125 and at 17.25; it refuses from 16.1875 to 17.1875.
- Changing the refused feature's size by only +0.001% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-angle-23-round-2.0-23.0.sc

**Wrong refusal** (likely) · file `gaps/slanted-cut-angle-23-round-2.0-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 23°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 2 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-6.610032741489403, -6.666666666666666, 25) does not close: two rail ends are 18.391903511601544 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-6.610, -6.667, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 18.4 mm apart. The whole crease is 13.2 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at angle = 20.0625 and at 25.25; it refuses from 20.125 to 25.1875.
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-h-22.5-round-2.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-h-22.5-round-2.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 22.5 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 2 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-7.02721697645836, -8.333333333333336, 25) does not close: two rail ends are 21.629609150997222 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-7.027, -8.333, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 21.6 mm apart. The whole crease is 14.1 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at h = 22.2188 and at 23; it refuses from 22.25 to 22.9688.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.064% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-r-1-round-22.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-r-1-round-22.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 22 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 1 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-4.338919551993219, -10, 25) does not close: two rail ends are 18.343167561824924 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-4.339, -10.000, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 18.3 mm apart. The whole crease is 8.7 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at r = 0.9125 and at 1.06875; it refuses from 0.91875 to 1.0625.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.02% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-r-1.7-round-22.5.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-r-1.7-round-22.5.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 22.5 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 1.7 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-7.02721697645836, -8.333333333333336, 25) does not close: two rail ends are 17.80945586158141 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-7.027, -8.333, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 17.8 mm apart. The whole crease is 14.1 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at r = 1.21875 and at 2.1; it refuses from 1.225 to 2.09375.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0016% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-r-1.3-round-23.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-r-1.3-round-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 1.3 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-8.624487140359395, -6.666666666666668, 25) does not close: two rail ends are 16.18697484976076 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-8.624, -6.667, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 16.2 mm apart. The whole crease is 17.2 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at r = 1.2875 and at 1.33125; it refuses from 1.29375 to 1.325.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00025% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 18379.5205 mm³ against 18379.5175 mm³ expected.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-r-1.9-round-23.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-r-1.9-round-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 1.9 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-8.624487140359395, -6.666666666666668, 25) does not close: two rail ends are 14.243127290516792 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-8.624, -6.667, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 14.2 mm apart. The whole crease is 17.2 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at r = 1.86875 and at 1.91875; it refuses from 1.875 to 1.9125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 3.8e-05% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-r-2.6-round-22.5-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-r-2.6-round-22.5-blend-corner-solve.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 22.5 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 2.6 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-7.02721697645836, -8.333333333333336, 25) does not close: two rail ends are 25.21720719255968 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-7.027, -8.333, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 25.2 mm apart. The whole crease is 14.1 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at r = 2.13125 and at 3.0375; it refuses from 2.1375 to 3.03125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0097% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-r-2.6-round-23.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-r-2.6-round-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 2.6 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-8.624487140359395, -6.666666666666668, 25) does not close: two rail ends are 21.339243792608098 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-8.624, -6.667, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 21.3 mm apart. The whole crease is 17.2 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at r = 2.175 and at 3.08125; it refuses from 2.18125 to 3.075.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00079% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-r-2.4-round-24.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-r-2.4-round-24.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 24 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 2.4 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-10.378589102934846, -3.333333333333332, 25) does not close: two rail ends are 20.501812113473655 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-10.379, -3.333, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 20.5 mm apart. The whole crease is 20.8 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at r = 2.38125 and at 2.45625; it refuses from 2.3875 to 2.45.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00034% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% makes it build. A real limit does not behave like that.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-r-3.5-round-23.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-r-3.5-round-23.0-blend-corner-solve.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 3.5 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-8.624487140359395, -6.666666666666668, 25) does not close: two rail ends are 23.583393038283745 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-8.624, -6.667, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 23.6 mm apart. The whole crease is 17.2 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at r = 3.1625 and at 3.8125; it refuses from 3.16875 to 3.80625.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 2.9e-05% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-r-3.6-round-24.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-r-3.6-round-24.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 24 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 3.6 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-10.378589102934846, -3.333333333333332, 25) does not close: two rail ends are 20.960482810535588 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-10.379, -3.333, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 21.0 mm apart. The whole crease is 20.8 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at r = 3.58125 and at 3.66875; it refuses from 3.5875 to 3.6625.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 1.3e-05% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-r-3.8-round-24.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-r-3.8-round-24.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 24 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 3.8 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-10.378589102934846, -3.333333333333332, 25) does not close: two rail ends are 21.060554514108436 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-10.379, -3.333, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 21.1 mm apart. The whole crease is 20.8 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at r = 3.74375 and at 3.825; it refuses from 3.75 to 3.81875.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 2.2e-05% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-r-4.1-round-23.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-r-4.1-round-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 4.1 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-8.624487140359395, -6.666666666666668, 25) does not close: two rail ends are 15.588488796593275 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-8.624, -6.667, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 15.6 mm apart. The whole crease is 17.2 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at r = 3.96875 and at 4.2875; it refuses from 3.975 to 4.28125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 3.6e-06% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-r-4.7-round-23.0.sc

**Wrong refusal** (likely) · file `gaps/slanted-cut-r-4.7-round-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 4.7 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-8.624487140359395, -6.666666666666668, 25) does not close: two rail ends are 15.763906251154312 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-8.624, -6.667, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 15.8 mm apart. The whole crease is 17.2 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at r = 4.45625 and at 5; it refuses from 4.4625 to 4.99375.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-t-0.2-round-1.0-23.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-t-0.2-round-1.0-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 23 mm up its axis that falls 0.2 mm per mm. The edges the cut leaves get a 1 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-4.338919551993215, -10, 25) does not close: two rail ends are 22.244225003869822 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-4.339, -10.000, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 22.2 mm apart. The whole crease is 8.7 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at t = 0.196875 and at 0.203125; it refuses from 0.2 to 0.2.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.094% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-t-0.25-round-2.0-23.0.sc

**Wrong refusal** (likely) · file `gaps/slanted-cut-t-0.25-round-2.0-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 23 mm up its axis that falls 0.25 mm per mm. The edges the cut leaves get a 2 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-7.404473166854547, -8, 25) does not close: two rail ends are 21.9773056609276 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-7.404, -8.000, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 22.0 mm apart. The whole crease is 14.8 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at t = 0.2125 and at 0.2875; it refuses from 0.215625 to 0.284375.
- The volumes on both sides do not join up smoothly (misfit 0.75%), because the shape changes in between. That makes this argument weaker here.
- On the very same body, larger sizes build (2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-t-0.35-round-2.0-22.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-t-0.35-round-2.0-22.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 22 mm up its axis that falls 0.35 mm per mm. The edges the cut leaves get a 2 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-6.73474833409289, -8.571428571428575, 25) does not close: two rail ends are 21.407481184704253 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-6.735, -8.571, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 21.4 mm apart. The whole crease is 13.5 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at t = 0.325 and at 0.396875; it refuses from 0.328125 to 0.39375.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.14% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.5, 2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### slanted-cut-t-0.45-round-2.0-22.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-t-0.45-round-2.0-22.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 22 mm up its axis that falls 0.45 mm per mm. The edges the cut leaves get a 2 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-8.624487140359395, -6.666666666666668, 25) does not close: two rail ends are 20.121800821415004 mm apart
```

**What caused it.** Part of the cone's flat top is left, so the round turns a corner at (-8.624, -6.667, 25.000), where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points 20.1 mm apart. The whole crease is 17.2 mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting.

**Why this verdict**

- scx builds the same design at t = 0.434375 and at 0.465625; it refuses from 0.4375 to 0.4625.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00098% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

## The cut comes down to the base's rim

### slanted-cut-t-0.575-round-2.0-12.0-blend-unrolled.sc

**Not built yet** (likely) · file `gaps/slanted-cut-t-0.575-round-2.0-12.0-blend-unrolled.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 12 mm up its axis that falls 0.575 mm per mm. The edges the cut leaves get a 2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: a rail runs off the face of every edge of the chain at (-1.802, 19.919, 0.000) onto the face beyond, and the trim there is not built
```

**What caused it.** The slanted cut's lowest point is only 0.632 mm above the base. There the wall is just a sliver, thinner than the 2 mm round, so the round runs off the wall, over the base's rim and onto the base. The round would have to be cut off by the base. scx says openly that this kind of overflow is not built, because the rim it runs over is a circle, not a straight line.

**Why this verdict**

- scx builds the same design at t = 0.571875 and at 0.603125; it refuses from 0.575 to 0.6.
- The volumes on both sides do not join up smoothly (misfit 3.3%), because the shape changes in between. That makes this argument weaker here.
- OpenCascade also builds a valid body, but its volume differs by 35% of the material removed, so I only count it as weak support.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-t-0.6-round-2.0-12.0-blend-corner.sc

**Not built yet** (likely) · file `gaps/slanted-cut-t-0.6-round-2.0-12.0-blend-corner.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 12 mm up its axis that falls 0.6 mm per mm. The edges the cut leaves get a 2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_corner): the corner at the vertex is a join of two rounds ending on a cliff
```

**What caused it.** The slanted cut touches the base's rim exactly, in one point. The cone's wall has zero width there and three edges meet in a point where nothing is left between them. scx has no corner builder for that arrangement. A hair higher or lower it is an ordinary shape.

**Why this verdict**

- scx builds the same design at t = 0.571875 and at 0.603125; it refuses from 0.575 to 0.6.
- The volumes on both sides do not join up smoothly (misfit 3.3%), because the shape changes in between. That makes this argument weaker here.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-t-0.5875-chamfer-2.0-12.0-blend-unrolled.sc

**Not built yet** (likely) · file `gaps/slanted-cut-t-0.5875-chamfer-2.0-12.0-blend-unrolled.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 12 mm up its axis that falls 0.5875 mm per mm. The edges the cut leaves get a 2 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: a rail runs off the face of every edge of the chain at (-3.754, 19.645, -0.000) onto the face beyond, and the trim there is not built); the largest distance that fits is 1.129 mm
```

**What caused it.** The slanted cut's lowest point is only 0.318 mm above the base. There the wall is just a sliver, thinner than the 2 mm chamfer, so the chamfer runs off the wall, over the base's rim and onto the base. The chamfer would have to be cut off by the base. scx says openly that this kind of overflow is not built, because the rim it runs over is a circle, not a straight line.

**Why this verdict**

- scx builds the same design at t = 0.575 and at 0.603125; it refuses from 0.578125 to 0.6.
- The volumes on both sides do not join up smoothly (misfit 13%), because the shape changes in between. That makes this argument weaker here.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### slanted-cut-t-0.6-chamfer-2.0-12.0-blend-corner.sc

**Not built yet** (likely) · file `gaps/slanted-cut-t-0.6-chamfer-2.0-12.0-blend-corner.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 12 mm up its axis that falls 0.6 mm per mm. The edges the cut leaves get a 2 mm chamfer.

**Message**

```text
unported (scx ScxRefuses): scx refuses the chamfer (blend_corner): the corner at the vertex is a join of two rounds ending on a cliff
```

**What caused it.** The slanted cut touches the base's rim exactly, in one point. The cone's wall has zero width there and three edges meet in a point where nothing is left between them. scx has no corner builder for that arrangement. A hair higher or lower it is an ordinary shape.

**Why this verdict**

- scx builds the same design at t = 0.575 and at 0.603125; it refuses from 0.578125 to 0.6.
- The volumes on both sides do not join up smoothly (misfit 13%), because the shape changes in between. That makes this argument weaker here.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-t-0.5875-round-1.0-12.0-blend-unrolled.sc

**Not built yet** (likely) · file `gaps/slanted-cut-t-0.5875-round-1.0-12.0-blend-unrolled.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 12 mm up its axis that falls 0.5875 mm per mm. The edges the cut leaves get a 1 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: a rail runs off the face of every edge of the chain at (-1.059, 19.972, -0.000) onto the face beyond, and the trim there is not built
```

**What caused it.** The slanted cut's lowest point is only 0.318 mm above the base. There the wall is just a sliver, thinner than the 1 mm round, so the round runs off the wall, over the base's rim and onto the base. The round would have to be cut off by the base. scx says openly that this kind of overflow is not built, because the rim it runs over is a circle, not a straight line.

**Why this verdict**

- scx builds the same design at t = 0.584375 and at 0.603125; it refuses from 0.5875 to 0.6.
- The volumes on both sides do not join up smoothly (misfit 2.3%), because the shape changes in between. That makes this argument weaker here.
- OpenCascade also builds a valid body, but its volume differs by 45% of the material removed, so I only count it as weak support.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-t-0.6-round-1.0-12.0-blend-corner.sc

**Not built yet** (likely) · file `gaps/slanted-cut-t-0.6-round-1.0-12.0-blend-corner.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 12 mm up its axis that falls 0.6 mm per mm. The edges the cut leaves get a 1 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_corner): the corner at the vertex is a join of two rounds ending on a cliff
```

**What caused it.** The slanted cut touches the base's rim exactly, in one point. The cone's wall has zero width there and three edges meet in a point where nothing is left between them. scx has no corner builder for that arrangement. A hair higher or lower it is an ordinary shape.

**Why this verdict**

- scx builds the same design at t = 0.584375 and at 0.603125; it refuses from 0.5875 to 0.6.
- The volumes on both sides do not join up smoothly (misfit 2.3%), because the shape changes in between. That makes this argument weaker here.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-t-0.59375-chamfer-1.0-12.0-blend-unrolled.sc

**Not built yet** (likely) · file `gaps/slanted-cut-t-0.59375-chamfer-1.0-12.0-blend-unrolled.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 12 mm up its axis that falls 0.59375 mm per mm. The edges the cut leaves get a 1 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: a rail runs off the face of every edge of the chain at (-2.548, 19.837, 0.000) onto the face beyond, and the trim there is not built); the largest distance that fits is 0.573 mm
```

**What caused it.** The slanted cut's lowest point is only 0.159 mm above the base. There the wall is just a sliver, thinner than the 1 mm chamfer, so the chamfer runs off the wall, over the base's rim and onto the base. The chamfer would have to be cut off by the base. scx says openly that this kind of overflow is not built, because the rim it runs over is a circle, not a straight line.

**Why this verdict**

- scx builds the same design at t = 0.5875 and at 0.603125; it refuses from 0.590625 to 0.6.
- The volumes on both sides do not join up smoothly (misfit 3.8%), because the shape changes in between. That makes this argument weaker here.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### slanted-cut-t-0.6-chamfer-1.0-12.0-blend-corner.sc

**Not built yet** (likely) · file `gaps/slanted-cut-t-0.6-chamfer-1.0-12.0-blend-corner.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 12 mm up its axis that falls 0.6 mm per mm. The edges the cut leaves get a 1 mm chamfer.

**Message**

```text
unported (scx ScxRefuses): scx refuses the chamfer (blend_corner): the corner at the vertex is a join of two rounds ending on a cliff
```

**What caused it.** The slanted cut touches the base's rim exactly, in one point. The cone's wall has zero width there and three edges meet in a point where nothing is left between them. scx has no corner builder for that arrangement. A hair higher or lower it is an ordinary shape.

**Why this verdict**

- scx builds the same design at t = 0.5875 and at 0.603125; it refuses from 0.590625 to 0.6.
- The volumes on both sides do not join up smoothly (misfit 3.8%), because the shape changes in between. That makes this argument weaker here.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-t-0.59375-round-0.5-12.0-blend-unrolled.sc

**Not built yet** (likely) · file `gaps/slanted-cut-t-0.59375-round-0.5-12.0-blend-unrolled.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 12 mm up its axis that falls 0.59375 mm per mm. The edges the cut leaves get a 0.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: a rail runs off the face of every edge of the chain at (-0.670, 19.989, -0.000) onto the face beyond, and the trim there is not built
```

**What caused it.** The slanted cut's lowest point is only 0.159 mm above the base. There the wall is just a sliver, thinner than the 0.5 mm round, so the round runs off the wall, over the base's rim and onto the base. The round would have to be cut off by the base. scx says openly that this kind of overflow is not built, because the rim it runs over is a circle, not a straight line.

**Why this verdict**

- scx builds the same design at t = 0.590625 and at 0.603125; it refuses from 0.59375 to 0.6.
- The volumes on both sides do not join up smoothly (misfit 0.92%), because the shape changes in between. That makes this argument weaker here.
- OpenCascade also builds a valid body, but its volume differs by 48% of the material removed, so I only count it as weak support.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-t-0.6-round-0.5-12.0-blend-corner.sc

**Not built yet** (likely) · file `gaps/slanted-cut-t-0.6-round-0.5-12.0-blend-corner.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 12 mm up its axis that falls 0.6 mm per mm. The edges the cut leaves get a 0.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_corner): the corner at the vertex is a join of two rounds ending on a cliff
```

**What caused it.** The slanted cut touches the base's rim exactly, in one point. The cone's wall has zero width there and three edges meet in a point where nothing is left between them. scx has no corner builder for that arrangement. A hair higher or lower it is an ordinary shape.

**Why this verdict**

- scx builds the same design at t = 0.590625 and at 0.603125; it refuses from 0.59375 to 0.6.
- The volumes on both sides do not join up smoothly (misfit 0.92%), because the shape changes in between. That makes this argument weaker here.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-t-0.596875-chamfer-0.5-12.0-blend-unrolled.sc

**Not built yet** (likely) · file `gaps/slanted-cut-t-0.596875-chamfer-0.5-12.0-blend-unrolled.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 12 mm up its axis that falls 0.596875 mm per mm. The edges the cut leaves get a 0.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: a rail runs off the face of every edge of the chain at (-1.765, 19.922, -0.000) onto the face beyond, and the trim there is not built); the largest distance that fits is 0.2889 mm
```

**What caused it.** The slanted cut's lowest point is only 0.080 mm above the base. There the wall is just a sliver, thinner than the 0.5 mm chamfer, so the chamfer runs off the wall, over the base's rim and onto the base. The chamfer would have to be cut off by the base. scx says openly that this kind of overflow is not built, because the rim it runs over is a circle, not a straight line.

**Why this verdict**

- scx builds the same design at t = 0.59375 and at 0.603125; it refuses from 0.596875 to 0.6.
- The volumes on both sides do not join up smoothly (misfit 1.5%), because the shape changes in between. That makes this argument weaker here.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### slanted-cut-t-0.6-chamfer-0.5-12.0-blend-corner.sc

**Not built yet** (likely) · file `gaps/slanted-cut-t-0.6-chamfer-0.5-12.0-blend-corner.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 12 mm up its axis that falls 0.6 mm per mm. The edges the cut leaves get a 0.5 mm chamfer.

**Message**

```text
unported (scx ScxRefuses): scx refuses the chamfer (blend_corner): the corner at the vertex is a join of two rounds ending on a cliff
```

**What caused it.** The slanted cut touches the base's rim exactly, in one point. The cone's wall has zero width there and three edges meet in a point where nothing is left between them. scx has no corner builder for that arrangement. A hair higher or lower it is an ordinary shape.

**Why this verdict**

- scx builds the same design at t = 0.59375 and at 0.603125; it refuses from 0.596875 to 0.6.
- The volumes on both sides do not join up smoothly (misfit 1.5%), because the shape changes in between. That makes this argument weaker here.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-t-0.6125-chamfer-2.0-12.0.sc

**Wrong refusal** (likely) · file `gaps/slanted-cut-t-0.6125-chamfer-2.0-12.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 12 mm up its axis that falls 0.6125 mm per mm. The edges the cut leaves get a 2 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (-4.019941959916772, 19.591836734693878, -0.0000000000000008881784197001252) does not close: a rib has no closed-form pcurve: the closed form misses the curve by 0.000005061327769449854 at 4.535443853141766: the curve is near a configuration with an exact pcurve but not in it); the largest distance that fits is 1.986 mm
```

**What caused it.** The cut now runs just through the base (0.32 mm past touching it), so the wall's edge and the base's edge meet at two very sharp corners. scx's formula for such a corner does not close at (-4.020, 19.592, 0), and it reports the chamfer as too large with a limit of 1.986 mm.

**Why this verdict**

- scx builds the same design at t = 0.609375 and at 0.615625; it refuses from 0.6125 to 0.6125.
- The volumes on both sides do not join up smoothly (misfit 17%), because the shape changes in between. That makes this argument weaker here.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).
- The message says 1.986 mm is the largest that fits. That is wrong: larger sizes build on this very body.

**The message itself:** misleading: larger sizes than it names do build.

## A sliver of flat top that the blend should swallow

### slanted-cut-angle-27.875-chamfer-2.0-23.0-too-large.sc

**Wrong refusal** (likely) · file `gaps/slanted-cut-angle-27.875-chamfer-2.0-23.0-too-large.sc`

A cone (radius 20 at the base, 25 high, narrowing by 27.875°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 2 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow; the largest distance that fits is 1.34 mm
```

**What caused it.** The plane leaves a tiny piece of the cone's flat top standing: a sliver 0.110 mm deep and 2.44 mm long. The 2 mm chamfer is far wider than that, so it should swallow the sliver completely. scx keeps it as a face and looks for room on it. It reports the size as too large and names 1.34 mm as the limit, which is misleading: larger flats and no flat at all both work.

**Why this verdict**

- scx builds the same design at angle = 27.8125 and at 28.125; it refuses from 27.875 to 28.0625.

**The message itself:** misleading: the size is not what stops it.

### slanted-cut-angle-28-chamfer-2.0-23.0-blend-unrolled.sc

**Not built yet** (likely) · file `gaps/slanted-cut-angle-28-chamfer-2.0-23.0-blend-unrolled.sc`

A cone (radius 20 at the base, 25 high, narrowing by 28°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 2 mm chamfer.

**Message**

```text
unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the edge is not a line (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** The plane leaves a tiny piece of the cone's flat top standing: a sliver 0.041 mm deep and 1.47 mm long. The 2 mm chamfer is far wider than that, so it should swallow the sliver completely. scx keeps it as a face and looks for room on it. It then asks for an overflow step past a straight edge, but the edge beyond the sliver is part of a curve.

**Why this verdict**

- scx builds the same design at angle = 27.8125 and at 28.125; it refuses from 27.875 to 28.0625.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-angle-28-chamfer-0.5-23.0.sc

**Not built yet** (likely) · file `gaps/slanted-cut-angle-28-chamfer-0.5-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 28°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 0.5 mm chamfer.

**Message**

```text
unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the edge is not a line (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** The plane leaves a tiny piece of the cone's flat top standing: a sliver 0.041 mm deep and 1.47 mm long. The 0.5 mm chamfer is far wider than that, so it should swallow the sliver completely. scx keeps it as a face and looks for room on it. It then asks for an overflow step past a straight edge, but the edge beyond the sliver is part of a curve.

**Why this verdict**

- scx builds the same design at angle = 27.9375 and at 28.125; it refuses from 28 to 28.0625.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-angle-28-round-0.5-23.0.sc

**Wrong refusal** (likely) · file `gaps/slanted-cut-angle-28-round-0.5-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 28°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 0.5 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** The plane leaves a tiny piece of the cone's flat top standing: a sliver 0.041 mm deep and 1.47 mm long. The 0.5 mm round is far wider than that, so it should swallow the sliver completely. scx keeps it as a face and looks for room on it. It reports the size as too large, which is misleading: larger flats and no flat at all both work.

**Why this verdict**

- scx builds the same design at angle = 27.9375 and at 28.125; it refuses from 28 to 28.0625.

**The message itself:** misleading: 'too large' with no reason or limit given.

### slanted-cut-angle-28-round-1.0-23.0.sc

**Wrong refusal** (likely) · file `gaps/slanted-cut-angle-28-round-1.0-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 28°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 1 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** The plane leaves a tiny piece of the cone's flat top standing: a sliver 0.041 mm deep and 1.47 mm long. The 1 mm round is far wider than that, so it should swallow the sliver completely. scx keeps it as a face and looks for room on it. It reports the size as too large, which is misleading: larger flats and no flat at all both work.

**Why this verdict**

- scx builds the same design at angle = 27.9375 and at 28.125; it refuses from 28 to 28.0625.

**The message itself:** misleading: 'too large' with no reason or limit given.

### slanted-cut-angle-28-chamfer-1.0-23.0.sc

**Not built yet** (likely) · file `gaps/slanted-cut-angle-28-chamfer-1.0-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 28°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 1 mm chamfer.

**Message**

```text
unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the edge is not a line (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** The plane leaves a tiny piece of the cone's flat top standing: a sliver 0.041 mm deep and 1.47 mm long. The 1 mm chamfer is far wider than that, so it should swallow the sliver completely. scx keeps it as a face and looks for room on it. It then asks for an overflow step past a straight edge, but the edge beyond the sliver is part of a curve.

**Why this verdict**

- scx builds the same design at angle = 27.9375 and at 28.125; it refuses from 28 to 28.0625.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-angle-28-round-2.0-23.0.sc

**Wrong refusal** (likely) · file `gaps/slanted-cut-angle-28-round-2.0-23.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 28°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 2 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** The plane leaves a tiny piece of the cone's flat top standing: a sliver 0.041 mm deep and 1.47 mm long. The 2 mm round is far wider than that, so it should swallow the sliver completely. scx keeps it as a face and looks for room on it. It reports the size as too large, which is misleading: larger flats and no flat at all both work.

**Why this verdict**

- scx builds the same design at angle = 27.9375 and at 28.125; it refuses from 28 to 28.0625.

**The message itself:** misleading: 'too large' with no reason or limit given.

### slanted-cut-h-21.75-round-1.0.sc

**Wrong refusal** (strong) · file `gaps/slanted-cut-h-21.75-round-1.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 21.75 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 1 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow (tangent propagation blended the picked edges' tangent chain with them; with it off, tangent_chain: false, only the picked edges are blended)
```

**What caused it.** The plane leaves a tiny piece of the cone's flat top standing: a sliver 0.067 mm deep and 2.42 mm long. The 1 mm round is far wider than that, so it should swallow the sliver completely. scx keeps it as a face and looks for room on it. It reports the size as too large, which is misleading: larger flats and no flat at all both work.

**Why this verdict**

- scx builds the same design at h = 21.7188 and at 21.7812; it refuses from 21.75 to 21.75.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 1.8e-12% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: 'too large' with no reason or limit given.

## Two rounds touch along their mitre

### slanted-cut-r-2.9-round-22.5-blend-mitre.sc

**Not built yet** (strong) · file `gaps/slanted-cut-r-2.9-round-22.5-blend-mitre.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 22.5 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 2.9 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a tangential contact at (-2.2316473354718287, -7.925654090447198, 24.877696227221136) is not traced
```

**What caused it.** The rounds of the crease and of the wall's edge meet almost edge to edge near (-2.232, -7.926, 24.878). They touch there instead of crossing cleanly, and in a spot 0.010 µm across scx cannot decide how the line between them runs.

**Why this verdict**

- scx builds the same design at r = 2.13125 and at 3.0375; it refuses from 2.1375 to 3.03125.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0097% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-r-3.6-round-23.0-blend-mitre.sc

**Not built yet** (strong) · file `gaps/slanted-cut-r-3.6-round-23.0-blend-mitre.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 23 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 3.6 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a tangential contact at (-5.1567642027199465, -6.1605820893097185, 24.848174626832026) is not traced
```

**What caused it.** The rounds of the crease and of the wall's edge meet almost edge to edge near (-5.157, -6.161, 24.848). They touch there instead of crossing cleanly, and in a spot 0.010 µm across scx cannot decide how the line between them runs.

**Why this verdict**

- scx builds the same design at r = 3.1625 and at 3.8125; it refuses from 3.16875 to 3.80625.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 2.9e-05% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### slanted-cut-r-4.9-round-27.0.sc

**Not built yet** (strong) · file `gaps/slanted-cut-r-4.9-round-27.0.sc`

A cone (radius 20 at the base, 25 high, narrowing by 20°) cut by a slanted plane 27 mm up its axis that falls 0.3 mm per mm. The edges the cut leaves get a 4.9 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a tangential contact at (-7.600280514706956, 7.355504008053208, 24.793348797579213) is not traced
```

**What caused it.** The rounds of the crease and of the wall's edge meet almost edge to edge near (-7.600, 7.356, 24.793). They touch there instead of crossing cleanly, and in a spot 0.010 µm across scx cannot decide how the line between them runs.

**Why this verdict**

- scx builds the same design at r = 4.7875 and at 5.025; it refuses from 4.79375 to 5.01875.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00051% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 38% of the material removed, so I only count it as weak support.

**The message itself:** honest: it says scx cannot build this.
