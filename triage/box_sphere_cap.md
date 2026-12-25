# Cube cut to a ball

79 refused files: 43 wrong refusal, 36 not built yet. What the verdicts mean is explained in [TRIAGE.md](../TRIAGE.md).

| Root cause | Files |
|---|---|
| A corner patch of the ball is used up: Three unequal blends must meet where a small patch has vanished. scx only closes equal ones. | 64 |
| Neighbouring blends must trim each other: Two blends run almost along each other and the trim line is not found. | 15 |

## A corner patch of the ball is used up

### box-sphere-cap-s-0.5-chamfer-15.0-0.0-0.0-4.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-s-0.5-chamfer-15.0-0.0-0.0-4.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0, 0, 4). The arcs where the ball cuts the cube's faces get a 0.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (-9.433981132056605, 10, 10.000000000000002) does not close: two rail ends are 0.17970591585759724 mm apart); the largest distance that fits is 0.2712 mm
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x-y+z, -x+y+z, -x-y+z. The three chamfers around such a patch eat into it from all sides. The patch is used up at the size 0.2712, and scx works up to 0.26875: the refusals start exactly there. From then on the three chamfers must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (-9.434, 10.000, 10.000), although that corner has been eaten away, and the two contact lines end 0.18 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the size 1.1803, and scx builds again at 1.18125.
- By calculation the corner patch disappears at the size 0.2712; scx's last working value is 0.26875.
- scx builds the same design at s = 0.26875 and at 1.18125; it refuses from 0.275 to 1.175.
- I integrated the intended solid numerically: 7323.89 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.06 mm³ (the blends remove 11.9 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0027% of the change across it), so the shape passes smoothly through the refused range.
- The message says 0.2712 mm is the largest that fits. That is wrong: 1.18125 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

### box-sphere-cap-s-1-chamfer-15.0-0.0-0.0-4.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-s-1-chamfer-15.0-0.0-0.0-4.0-blend-unrolled.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0, 0, 4). The arcs where the ball cuts the cube's faces get a 1 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the rounds at the vertex are not mirror images in their mitre); the largest distance that fits is 0.271 mm
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x-y+z, -x+y+z, -x-y+z. The three chamfers around such a patch eat into it from all sides. The patch is used up at the size 0.2712, and scx works up to 0.26875: the refusals start exactly there. From then on the three chamfers must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. Its rule for blends that meet over a used-up edge only takes two that are mirror images of each other, and it says so.

**Why this verdict**

- By calculation the next change of shape is at the size 1.1803, and scx builds again at 1.18125.
- By calculation the corner patch disappears at the size 0.2712; scx's last working value is 0.26875.
- scx builds the same design at s = 0.26875 and at 1.18125; it refuses from 0.275 to 1.175.
- I integrated the intended solid numerically: 7287.35 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.06 mm³ (the blends remove 48.4 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0027% of the change across it), so the shape passes smoothly through the refused range.
- The message says 0.271 mm is the largest that fits. That is wrong: 1.18125 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

### box-sphere-cap-s-0.7-chamfer-13.0-0.0-3.0-4.0.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-s-0.7-chamfer-13.0-0.0-3.0-4.0.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (0, 3, 4). The arcs where the ball cuts the cube's faces get a 0.7 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (-10, 8.744562646538029, 10) does not close: two rail ends are 0.6368285952413195 mm apart); the largest distance that fits is 0.4594 mm
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, -x+y+z. The three chamfers around such a patch eat into it from all sides. The patch is used up at the size 0.4595, and scx works up to 0.45625: the refusals start exactly there. From then on the three chamfers must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (-10.000, 8.745, 10.000), although that corner has been eaten away, and the two contact lines end 0.637 mm apart.

**Why this verdict**

- By calculation the corner patch disappears at the size 0.4595; scx's last working value is 0.45625.
- scx builds the same design at s = 0.45625 and at 0.95625; it refuses from 0.4625 to 0.95.
- I integrated the intended solid numerically: 5783.45 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 21.3 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0057% of the change across it), so the shape passes smoothly through the refused range.
- The message says 0.4594 mm is the largest that fits. That is wrong: 0.95625 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

### box-sphere-cap-s-0.7-round-15.0-0.0-0.0-4.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-s-0.7-round-15.0-0.0-0.0-4.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0, 0, 4). The arcs where the ball cuts the cube's faces get a 0.7 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-10, 9.433981132056605, 10.000000000000002) does not close: two rail ends are 0.2532786373016853 mm apart
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x-y+z, -x+y+z, -x-y+z. The three rounds around such a patch eat into it from all sides. The patch is used up at the size 0.5251, and scx works up to 0.525: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (-10.000, 9.434, 10.000), although that corner has been eaten away, and the two contact lines end 0.253 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the size 2.5, and scx builds again at 2.5.
- By calculation the corner patch disappears at the size 0.5251; scx's last working value is 0.525.
- scx builds the same design at s = 0.525 and at 2.5; it refuses from 0.53125 to 2.49375.
- I integrated the intended solid numerically: 7334.15 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.08 mm³ (the blends remove 1.6 mm³).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### box-sphere-cap-s-1.1-round-15.0-0.0-0.0-4.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-s-1.1-round-15.0-0.0-0.0-4.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0, 0, 4). The arcs where the ball cuts the cube's faces get a 1.1 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x-y+z, -x+y+z, -x-y+z. The three rounds around such a patch eat into it from all sides. The patch is used up at the size 0.5251, and scx works up to 0.525: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'.

**Why this verdict**

- By calculation the next change of shape is at the size 2.5, and scx builds again at 2.5.
- By calculation the corner patch disappears at the size 0.5251; scx's last working value is 0.525.
- scx builds the same design at s = 0.525 and at 2.5; it refuses from 0.53125 to 2.49375.
- I integrated the intended solid numerically: 7331.66 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.08 mm³ (the blends remove 4.1 mm³).

**The message itself:** misleading: 'too large' with no reason or limit given.

### box-sphere-cap-s-1.5-round-15.0-0.0-0.0-4.0-geom-empty.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-s-1.5-round-15.0-0.0-0.0-4.0-geom-empty.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0, 0, 4). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
refused: the fillet cannot be built on the faces beside its edge: chain 1's faces: the rails along the edge span nothing (geom_empty) (failing edge: pick #1/18 at (-9.721, 9.721, 10.000))
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x-y+z, -x+y+z, -x-y+z. The three rounds around such a patch eat into it from all sides. The patch is used up at the size 0.5251, and scx works up to 0.525: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. At this size one arc's own two contact lines have crossed, so its strip has no length left. scx reports that as an impossible blend instead of dropping the arc and letting its neighbours meet.

**Why this verdict**

- By calculation the next change of shape is at the size 2.5, and scx builds again at 2.5.
- By calculation the corner patch disappears at the size 0.5251; scx's last working value is 0.525.
- scx builds the same design at s = 0.525 and at 2.5; it refuses from 0.53125 to 2.49375.
- I integrated the intended solid numerically: 7327.88 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.08 mm³ (the blends remove 7.9 mm³).

**The message itself:** wrong: it says the blend is impossible.

### box-sphere-cap-s-2-round-15.0-0.0-0.0-4.0-blend-via-setback.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-s-2-round-15.0-0.0-0.0-4.0-blend-via-setback.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0, 0, 4). The arcs where the ball cuts the cube's faces get a 2 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x-y+z, -x+y+z, -x-y+z. The three rounds around such a patch eat into it from all sides. The patch is used up at the size 0.5251, and scx works up to 0.525: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It passes the corner to the general corner fill, which only takes rounds between two flat faces along a straight line. Here every blend lies between a flat face and the ball.

**Why this verdict**

- By calculation the next change of shape is at the size 2.5, and scx builds again at 2.5.
- By calculation the corner patch disappears at the size 0.5251; scx's last working value is 0.525.
- scx builds the same design at s = 0.525 and at 2.5; it refuses from 0.53125 to 2.49375.
- I integrated the intended solid numerically: 7321.09 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.08 mm³ (the blends remove 14.7 mm³).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-s-0.9-chamfer-15.0-0.0-3.0-0.0.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-s-0.9-chamfer-15.0-0.0-3.0-0.0.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0, 3, 0). The arcs where the ball cuts the cube's faces get a 0.9 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (-10.000000000000002, 8.000000000000002, 10) does not close: two rail ends are 0.8968356153268561 mm apart); the largest distance that fits is 0.5755 mm
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, -x+y+z, -x+y-z. The three chamfers around such a patch eat into it from all sides. The patch is used up at the size 0.5755, and scx works up to 0.575: the refusals start exactly there. From then on the three chamfers must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (-10.000, 8.000, 10.000), although that corner has been eaten away, and the two contact lines end 0.897 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the size 1.1803, and scx builds again at 1.18125.
- By calculation the corner patch disappears at the size 0.5755; scx's last working value is 0.575.
- scx builds the same design at s = 0.575 and at 1.18125; it refuses from 0.58125 to 1.175.
- I integrated the intended solid numerically: 7552.64 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.04 mm³ (the blends remove 47.4 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.008% of the change across it), so the shape passes smoothly through the refused range.
- The message says 0.5755 mm is the largest that fits. That is wrong: 1.18125 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

### box-sphere-cap-s-1-round-13.0-0.0-3.0-4.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-s-1-round-13.0-0.0-3.0-4.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (0, 3, 4). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-10, 8.744562646538029, 10) does not close: two rail ends are 0.18232746780656664 mm apart
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, -x+y+z. The three rounds around such a patch eat into it from all sides. The patch is used up at the size 0.8769, and scx works up to 0.875: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (-10.000, 8.745, 10.000), although that corner has been eaten away, and the two contact lines end 0.182 mm apart.

**Why this verdict**

- By calculation the corner patch disappears at the size 0.8769; scx's last working value is 0.875.
- scx builds the same design at s = 0.875 and at 1.84375; it refuses from 0.88125 to 1.8375.
- I integrated the intended solid numerically: 5800.51 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 4.2 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0035% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### box-sphere-cap-s-1.4-round-13.0-0.0-3.0-4.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-s-1.4-round-13.0-0.0-3.0-4.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (0, 3, 4). The arcs where the ball cuts the cube's faces get a 1.4 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, -x+y+z. The three rounds around such a patch eat into it from all sides. The patch is used up at the size 0.8769, and scx works up to 0.875: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'.

**Why this verdict**

- By calculation the corner patch disappears at the size 0.8769; scx's last working value is 0.875.
- scx builds the same design at s = 0.875 and at 1.84375; it refuses from 0.88125 to 1.8375.
- I integrated the intended solid numerically: 5796.14 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 8.6 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0035% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: 'too large' with no reason or limit given.

### box-sphere-cap-s-1.8-round-13.0-0.0-3.0-4.0-blend-crease.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-s-1.8-round-13.0-0.0-3.0-4.0-blend-crease.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (0, 3, 4). The arcs where the ball cuts the cube's faces get a 1.8 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 6's crease trim: the Boolean does not finish: operand 0 f63 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.00000963760485461762 at (-9.517886317236307, 9.035731633333134, -2.4791807885805417) is neither proved apart nor loop-free
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, -x+y+z. The three rounds around such a patch eat into it from all sides. The patch is used up at the size 0.8769, and scx works up to 0.875: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It does try to trim the blends against each other, but near (-9.518, 9.036, -2.479) they run almost along each other and it cannot decide how they cross.

**Why this verdict**

- By calculation the corner patch disappears at the size 0.8769; scx's last working value is 0.875.
- scx builds the same design at s = 0.875 and at 1.84375; it refuses from 0.88125 to 1.8375.
- I integrated the intended solid numerically: 5789.93 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 14.8 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0035% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-s-1.4-round-15.0-0.0-3.0-0.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-s-1.4-round-15.0-0.0-3.0-0.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0, 3, 0). The arcs where the ball cuts the cube's faces get a 1.4 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-10.000000000000002, 8.000000000000002, 10) does not close: two rail ends are 0.4674709510265836 mm apart
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, -x+y+z, -x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the size 1.101, and scx works up to 1.1: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (-10.000, 8.000, 10.000), although that corner has been eaten away, and the two contact lines end 0.467 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the size 2.5, and scx builds again at 2.5.
- By calculation the corner patch disappears at the size 1.101; scx's last working value is 1.1.
- scx builds the same design at s = 1.1 and at 2.5; it refuses from 1.10625 to 2.49375.
- I integrated the intended solid numerically: 7591.81 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.04 mm³ (the blends remove 8.2 mm³).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### box-sphere-cap-s-2-round-15.0-0.0-3.0-0.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-s-2-round-15.0-0.0-3.0-0.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0, 3, 0). The arcs where the ball cuts the cube's faces get a 2 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, -x+y+z, -x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the size 1.101, and scx works up to 1.1: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'.

**Why this verdict**

- By calculation the next change of shape is at the size 2.5, and scx builds again at 2.5.
- By calculation the corner patch disappears at the size 1.101; scx's last working value is 1.1.
- scx builds the same design at s = 1.1 and at 2.5; it refuses from 1.10625 to 2.49375.
- I integrated the intended solid numerically: 7582.61 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.04 mm³ (the blends remove 17.4 mm³).

**The message itself:** misleading: 'too large' with no reason or limit given.

### box-sphere-cap-s-2.4875-round-15.0-0.0-3.0-0.0-blend-via-setback.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-s-2.4875-round-15.0-0.0-3.0-0.0-blend-via-setback.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0, 3, 0). The arcs where the ball cuts the cube's faces get a 2.4875 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, -x+y+z, -x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the size 1.101, and scx works up to 1.1: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It passes the corner to the general corner fill, which only takes rounds between two flat faces along a straight line. Here every blend lies between a flat face and the ball.

**Why this verdict**

- By calculation the next change of shape is at the size 2.5, and scx builds again at 2.5.
- By calculation the corner patch disappears at the size 1.101; scx's last working value is 1.1.
- scx builds the same design at s = 1.1 and at 2.5; it refuses from 1.10625 to 2.49375.
- I integrated the intended solid numerically: 7572.09 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.04 mm³ (the blends remove 27.9 mm³).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-0.25-round-1.0-15.0-3.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-0.25-round-1.0-15.0-3.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0.25, 3, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (8.967797887081348, 10.000000000000002, 10) does not close: two rail ends are 0.23783357934373114 mm apart
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 0.1118, and scx works up to 0.09375: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (8.968, 10.000, 10.000), although that corner has been eaten away, and the two contact lines end 0.238 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 0.798, and scx builds again at 0.90625.
- By calculation the corner patch disappears at the ball offset 0.1118; scx's last working value is 0.09375.
- scx builds the same design at x = 0.09375 and at 0.90625; it refuses from 0.125 to 0.875.
- I integrated the intended solid numerically: 7594.22 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 4.1 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.023% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### box-sphere-cap-x-0.5-round-1.0-15.0-3.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-0.5-round-1.0-15.0-3.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0.5, 3, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 0.1118, and scx works up to 0.09375: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 0.798, and scx builds again at 0.90625.
- By calculation the corner patch disappears at the ball offset 0.1118; scx's last working value is 0.09375.
- scx builds the same design at x = 0.09375 and at 0.90625; it refuses from 0.125 to 0.875.
- I integrated the intended solid numerically: 7589.20 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 4.1 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.023% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.5 times the refused size).

**The message itself:** misleading: 'too large' with no reason or limit given.

### box-sphere-cap-x-0.75-round-1.0-15.0-3.0-blend-crease.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-0.75-round-1.0-15.0-3.0-blend-crease.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0.75, 3, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 7's crease trim: the Boolean does not finish: operand 0 f74 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.000007210424379344715 at (-9.696484146144373, 7.783981909687691, 9.642846363400851) is neither proved apart nor loop-free
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 0.1118, and scx works up to 0.09375: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It does try to trim the blends against each other, but near (-9.696, 7.784, 9.643) they run almost along each other and it cannot decide how they cross.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 0.798, and scx builds again at 0.90625.
- By calculation the corner patch disappears at the ball offset 0.1118; scx's last working value is 0.09375.
- scx builds the same design at x = 0.09375 and at 0.90625; it refuses from 0.125 to 0.875.
- I integrated the intended solid numerically: 7580.76 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 4.2 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.023% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.1, 1.25, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-0.5-chamfer-0.5-15.0-3.0.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-0.5-chamfer-0.5-15.0-3.0.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (0.5, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (10.000000000000002, 8.894913061275798, 10) does not close: two rail ends are 0.03527338516942347 mm apart); the largest distance that fits is 0.3418 mm
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three chamfers around such a patch eat into it from all sides. The patch is used up at the ball offset 0.1586, and scx works up to 0.15625: the refusals start exactly there. From then on the three chamfers must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (10.000, 8.895, 10.000), although that corner has been eaten away, and the two contact lines end 0.035 mm apart.

**Why this verdict**

- By calculation the corner patch disappears at the ball offset 0.1586; scx's last working value is 0.15625.
- scx builds the same design at x = 0.15625 and at 0.6875; it refuses from 0.1875 to 0.65625.
- I integrated the intended solid numerically: 7578.54 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.03 mm³ (the blends remove 14.8 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.018% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.5, 2 times the refused size).
- The message says 0.3418 mm is the largest that fits. That is wrong: larger sizes build on this very body.

**The message itself:** misleading: larger sizes than it names do build.

### box-sphere-cap-x-1.5-round-1.0-15.0-3.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-1.5-round-1.0-15.0-3.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (1.5, 3, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow; the largest radius that fits is 0.58392 mm
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the rounds beside it have parted. In between, rounds of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'. The 0.58392 mm it offers instead is only the size at which the blends no longer reach each other.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 3.78125.
- scx builds the same design at x = 1.25 and at 3.8125; it refuses from 1.3125 to 3.78125.
- I integrated the intended solid numerically: 7532.50 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 4.6 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0029% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: the size is not what stops it.

### box-sphere-cap-x-1.75-round-1.5-15.0-3.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-1.75-round-1.5-15.0-3.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (1.75, 3, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow; the largest radius that fits is 1.049123 mm
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the rounds beside it have parted. In between, rounds of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'. The 1.04912 mm it offers instead is only the size at which the blends no longer reach each other.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 4.84375.
- scx builds the same design at x = 1.25 and at 4.875; it refuses from 1.3125 to 4.84375.
- I integrated the intended solid numerically: 7501.70 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 10.9 mm³).

**The message itself:** misleading: the size is not what stops it.

### box-sphere-cap-x-2-chamfer-0.5-15.0-3.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-2-chamfer-0.5-15.0-3.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (2, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow: the blends of two edges overlap on a face they share (the blends of two edges overlap on the face they share: their rails cross at (9.572681702582928, -9.743380811427205, 2.2936297273785753) mm); the largest distance that fits is 0.3016 mm
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the chamfers beside it have parted. In between, chamfers of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It notices that the contact lines of two arcs cross on the face they share, at (9.573, -9.743, 2.294), and calls the size too large instead of cutting both blends off at that point.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 3.6875.
- scx builds the same design at x = 1.25 and at 3.71875; it refuses from 1.3125 to 3.6875.
- I integrated the intended solid numerically: 7467.17 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 16.4 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.005% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: the size is not what stops it.

### box-sphere-cap-x-2.5-chamfer-0.5-15.0-3.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-2.5-chamfer-0.5-15.0-3.0-blend-unrolled.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (2.5, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the rounds at the vertex are not mirror images in their mitre); the largest distance that fits is 0.0096 mm
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the chamfers beside it have parted. In between, chamfers of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. Its rule for blends that meet over a used-up edge only takes two that are mirror images of each other, and it says so.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 3.6875.
- scx builds the same design at x = 1.25 and at 3.71875; it refuses from 1.3125 to 3.6875.
- I integrated the intended solid numerically: 7395.69 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 15.9 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.005% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### box-sphere-cap-x-2.5-chamfer-1.0-15.0-3.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-2.5-chamfer-1.0-15.0-3.0-blend-unrolled.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (2.5, 3, 0). The arcs where the ball cuts the cube's faces get a 1 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the rounds at the vertex are not mirror images in their mitre); the largest distance that fits is 0.009 mm
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the chamfers beside it have parted. In between, chamfers of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. Its rule for blends that meet over a used-up edge only takes two that are mirror images of each other, and it says so.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 4.59375.
- scx builds the same design at x = 1.25 and at 4.625; it refuses from 1.3125 to 4.59375.
- I integrated the intended solid numerically: 7347.49 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 64.1 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.18% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### box-sphere-cap-x-2.5-round-1.0-15.0-3.0-blend-via-setback.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-2.5-round-1.0-15.0-3.0-blend-via-setback.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (2.5, 3, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the rounds beside it have parted. In between, rounds of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It passes the corner to the general corner fill, which only takes rounds between two flat faces along a straight line. Here every blend lies between a flat face and the ball.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 3.78125.
- scx builds the same design at x = 1.25 and at 3.8125; it refuses from 1.3125 to 3.78125.
- I integrated the intended solid numerically: 7406.89 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 4.7 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0029% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-2.5-round-1.5-15.0-3.0-blend-via-setback.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-2.5-round-1.5-15.0-3.0-blend-via-setback.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (2.5, 3, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the rounds beside it have parted. In between, rounds of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It passes the corner to the general corner fill, which only takes rounds between two flat faces along a straight line. Here every blend lies between a flat face and the ball.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 4.84375.
- scx builds the same design at x = 1.25 and at 4.875; it refuses from 1.3125 to 4.84375.
- I integrated the intended solid numerically: 7400.57 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 11.1 mm³).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-2.75-round-1.0-15.0-3.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-2.75-round-1.0-15.0-3.0-blend-unrolled.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (2.75, 3, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the rounds at the vertex are not mirror images in their mitre
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the rounds beside it have parted. In between, rounds of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. Its rule for blends that meet over a used-up edge only takes two that are mirror images of each other, and it says so.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 3.78125.
- scx builds the same design at x = 1.25 and at 3.8125; it refuses from 1.3125 to 3.78125.
- I integrated the intended solid numerically: 7363.72 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 4.7 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0029% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-3-round-1.0-15.0-3.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-3-round-1.0-15.0-3.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (3, 3, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-10.000000000000002, 10, -2.64575131106459) does not close: two rail ends are 7.397807984165182 mm apart
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the rounds beside it have parted. In between, rounds of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (-10.000, 10.000, -2.646), although that corner has been eaten away, and the two contact lines end 7.398 mm apart.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 3.78125.
- scx builds the same design at x = 1.25 and at 3.8125; it refuses from 1.3125 to 3.78125.
- I integrated the intended solid numerically: 7315.64 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 4.8 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0029% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### box-sphere-cap-x-3-round-1.5-15.0-3.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-3-round-1.5-15.0-3.0-blend-unrolled.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (3, 3, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the rounds at the vertex are not mirror images in their mitre (failing edge: pick #2/8 at (-8.465, 10.000, -6.676))
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the rounds beside it have parted. In between, rounds of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. Its rule for blends that meet over a used-up edge only takes two that are mirror images of each other, and it says so.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 4.84375.
- scx builds the same design at x = 1.25 and at 4.875; it refuses from 1.3125 to 4.84375.
- I integrated the intended solid numerically: 7309.17 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 11.2 mm³).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-3-chamfer-1.0-15.0-3.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-3-chamfer-1.0-15.0-3.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (3, 3, 0). The arcs where the ball cuts the cube's faces get a 1 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (-10.000000000000002, 10, -2.64575131106459) does not close: two rail ends are 1.1770311699413474 mm apart); the largest distance that fits is 0.266 mm
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the chamfers beside it have parted. In between, chamfers of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (-10.000, 10.000, -2.646), although that corner has been eaten away, and the two contact lines end 1.177 mm apart.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 4.59375.
- scx builds the same design at x = 1.25 and at 4.625; it refuses from 1.3125 to 4.59375.
- I integrated the intended solid numerically: 7257.87 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 62.5 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.18% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: the size is not what stops it.

### box-sphere-cap-x-3-chamfer-0.5-15.0-3.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-3-chamfer-0.5-15.0-3.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (3, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (-10.000000000000002, 10, -2.64575131106459) does not close: two rail ends are 0.7095140866887528 mm apart); the largest distance that fits is 0.2664 mm
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the chamfers beside it have parted. In between, chamfers of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (-10.000, 10.000, -2.646), although that corner has been eaten away, and the two contact lines end 0.71 mm apart.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 3.6875.
- scx builds the same design at x = 1.25 and at 3.71875; it refuses from 1.3125 to 3.6875.
- I integrated the intended solid numerically: 7304.98 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 15.4 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.005% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: the size is not what stops it.

### box-sphere-cap-x-3.5-chamfer-1.5-15.0-3.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-3.5-chamfer-1.5-15.0-3.0-blend-unrolled.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (3.5, 3, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the rounds at the vertex are not mirror images in their mitre); the largest distance that fits is 0.258 mm
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the chamfers beside it have parted. In between, chamfers of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. Its rule for blends that meet over a used-up edge only takes two that are mirror images of each other, and it says so.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 6.15625.
- scx builds the same design at x = 1.25 and at 6.1875; it refuses from 1.3125 to 6.15625.
- I integrated the intended solid numerically: 7071.70 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 136.8 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.15% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### box-sphere-cap-x-4.5-round-1.5-15.0-3.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-4.5-round-1.5-15.0-3.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (4.5, 3, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (10.000000000000002, -10, 5.0744457825461105) does not close: two rail ends are 12.468760596668304 mm apart
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the rounds beside it have parted. In between, rounds of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (10.000, -10.000, 5.074), although that corner has been eaten away, and the two contact lines end 12.469 mm apart.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 4.84375.
- scx builds the same design at x = 1.25 and at 4.875; it refuses from 1.3125 to 4.84375.
- I integrated the intended solid numerically: 6904.86 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 10.8 mm³).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### box-sphere-cap-x-4.5-chamfer-1.5-15.0-3.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-4.5-chamfer-1.5-15.0-3.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (4.5, 3, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (10.000000000000002, -10, 5.0744457825461105) does not close: two rail ends are 2.1363808562987345 mm apart); the largest distance that fits is 0.955 mm
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. The refusals start there. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the chamfers beside it have parted. In between, chamfers of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (10.000, -10.000, 5.074), although that corner has been eaten away, and the two contact lines end 2.136 mm apart.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 1.3125 to 6.15625.
- scx builds the same design at x = 1.25 and at 6.1875; it refuses from 1.3125 to 6.15625.
- I integrated the intended solid numerically: 6796.32 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 119.4 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.15% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: the size is not what stops it.

### box-sphere-cap-x-2.25-round-0.5-15.0-3.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-2.25-round-0.5-15.0-3.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (2.25, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow; the largest radius that fits is 0.364835 mm
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. scx copes with that up to 2.125, then stops. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the rounds beside it have parted. In between, rounds of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'. The 0.364835 mm it offers instead is only the size at which the blends no longer reach each other.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 2.15625 to 3.4375.
- scx builds the same design at x = 2.125 and at 3.46875; it refuses from 2.15625 to 3.4375.
- I integrated the intended solid numerically: 7448.83 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 1.1 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.034% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: the size is not what stops it.

### box-sphere-cap-x-2.5-round-0.5-15.0-3.0-blend-via-setback.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-2.5-round-0.5-15.0-3.0-blend-via-setback.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (2.5, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. scx copes with that up to 2.125, then stops. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the rounds beside it have parted. In between, rounds of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It passes the corner to the general corner fill, which only takes rounds between two flat faces along a straight line. Here every blend lies between a flat face and the ball.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 2.15625 to 3.4375.
- scx builds the same design at x = 2.125 and at 3.46875; it refuses from 2.15625 to 3.4375.
- I integrated the intended solid numerically: 7410.49 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 1.1 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.034% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-2.5625-round-0.5-15.0-3.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-2.5625-round-0.5-15.0-3.0-blend-unrolled.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (2.5625, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_unrolled): the overflow is not built: the rounds at the vertex are not mirror images in their mitre (failing edge: pick #5/8 at (-4.921, -10.000, 0.000))
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. scx copes with that up to 2.125, then stops. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the rounds beside it have parted. In between, rounds of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. Its rule for blends that meet over a used-up edge only takes two that are mirror images of each other, and it says so.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 2.15625 to 3.4375.
- scx builds the same design at x = 2.125 and at 3.46875; it refuses from 2.15625 to 3.4375.
- I integrated the intended solid numerically: 7400.14 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 1.1 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.034% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-3-round-0.5-15.0-3.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-3-round-0.5-15.0-3.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (3, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (-10.000000000000002, 10, -2.64575131106459) does not close: two rail ends are 5.011842122856962 mm apart
```

**What caused it.** At the ball offset 1.2822 the cube corners +x+y+z, +x+y-z come to lie inside the ball, and the arcs that remain run on past them. scx copes with that up to 2.125, then stops. The refusals last until a little after the cube edge -x+y has been cut away entirely (at 3.2665) and the rounds beside it have parted. In between, rounds of different heights share corners at that edge. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (-10.000, 10.000, -2.646), although that corner has been eaten away, and the two contact lines end 5.012 mm apart.

**Why this verdict**

- By calculation the shape changes at 1.2822 and 3.2665; the refused range is 2.15625 to 3.4375.
- scx builds the same design at x = 2.125 and at 3.46875; it refuses from 2.15625 to 3.4375.
- I integrated the intended solid numerically: 7319.29 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 1.1 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.034% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### box-sphere-cap-x-2.5-round-1.5-15.0-0.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-2.5-round-1.5-15.0-0.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (2.5, 0, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (10.000000000000002, -8.291561975888499, 10) does not close: two rail ends are 0.17927231184301315 mm apart
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 2.3559, and scx works up to 2.34375: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (10.000, -8.292, 10.000), although that corner has been eaten away, and the two contact lines end 0.179 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 2.3559; scx's last working value is 2.34375.
- scx builds the same design at x = 2.34375 and at 5; it refuses from 2.375 to 4.96875.
- I integrated the intended solid numerically: 7689.37 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.38 mm³ (the blends remove 10.4 mm³).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### box-sphere-cap-x-3.5-round-1.5-15.0-0.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-3.5-round-1.5-15.0-0.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (3.5, 0, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 2.3559, and scx works up to 2.34375: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 2.3559; scx's last working value is 2.34375.
- scx builds the same design at x = 2.34375 and at 5; it refuses from 2.375 to 4.96875.
- I integrated the intended solid numerically: 7470.17 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.38 mm³ (the blends remove 8.6 mm³).
- On the very same body, larger sizes build (2 times the refused size).

**The message itself:** misleading: 'too large' with no reason or limit given.

### box-sphere-cap-x-4-round-1.5-15.0-0.0-geom-empty.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-4-round-1.5-15.0-0.0-geom-empty.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (4, 0, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
refused: the fillet cannot be built on the faces beside its edge: chain 10's faces: the rails along the edge span nothing (geom_empty)
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 2.3559, and scx works up to 2.34375: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. At this size one arc's own two contact lines have crossed, so its strip has no length left. scx reports that as an impossible blend instead of dropping the arc and letting its neighbours meet.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 2.3559; scx's last working value is 2.34375.
- scx builds the same design at x = 2.34375 and at 5; it refuses from 2.375 to 4.96875.
- I integrated the intended solid numerically: 7327.83 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.38 mm³ (the blends remove 7.9 mm³).
- On the very same body, larger sizes build (2 times the refused size).

**The message itself:** wrong: it says the blend is impossible.

### box-sphere-cap-x-4.5-round-1.5-15.0-0.0-blend-via-setback.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-4.5-round-1.5-15.0-0.0-blend-via-setback.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (4.5, 0, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet (failing edge: pick #2/17 at (9.752, -9.870, 10.000))
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 2.3559, and scx works up to 2.34375: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It passes the corner to the general corner fill, which only takes rounds between two flat faces along a straight line. Here every blend lies between a flat face and the ball.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 2.3559; scx's last working value is 2.34375.
- scx builds the same design at x = 2.34375 and at 5; it refuses from 2.375 to 4.96875.
- I integrated the intended solid numerically: 7162.95 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.38 mm³ (the blends remove 7.3 mm³).
- On the very same body, larger sizes build (2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-3-chamfer-1.0-15.0-0.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-3-chamfer-1.0-15.0-0.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (3, 0, 0). The arcs where the ball cuts the cube's faces get a 1 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (8, -10.000000000000002, 10) does not close: two rail ends are 0.4149368728084864 mm apart); the largest distance that fits is 0.575 mm
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three chamfers around such a patch eat into it from all sides. The patch is used up at the ball offset 1.7639. scx still copes with that up to 2.40625, then stops. From then on the three chamfers must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (8.000, -10.000, 10.000), although that corner has been eaten away, and the two contact lines end 0.415 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 1.7639; scx's last working value is 2.40625.
- scx builds the same design at x = 2.40625 and at 5; it refuses from 2.4375 to 4.96875.
- I integrated the intended solid numerically: 7541.44 mm³ at the refused size. The same calculation matches scx at the two working sizes to 1.61 mm³ (the blends remove 58.6 mm³).
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).
- The message says 0.575 mm is the largest that fits. That is wrong: larger sizes build on this very body.

**The message itself:** misleading: larger sizes than it names do build.

### box-sphere-cap-x-4-chamfer-1.0-15.0-0.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-4-chamfer-1.0-15.0-0.0-blend-unrolled.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (4, 0, 0). The arcs where the ball cuts the cube's faces get a 1 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the rounds at the vertex are not mirror images in their mitre); the largest distance that fits is 0.271 mm
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three chamfers around such a patch eat into it from all sides. The patch is used up at the ball offset 1.7639. scx still copes with that up to 2.40625, then stops. From then on the three chamfers must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. Its rule for blends that meet over a used-up edge only takes two that are mirror images of each other, and it says so.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 1.7639; scx's last working value is 2.40625.
- scx builds the same design at x = 2.40625 and at 5; it refuses from 2.4375 to 4.96875.
- I integrated the intended solid numerically: 7287.32 mm³ at the refused size. The same calculation matches scx at the two working sizes to 1.61 mm³ (the blends remove 48.4 mm³).
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).
- The message says 0.271 mm is the largest that fits. That is wrong: larger sizes build on this very body.

**The message itself:** misleading: larger sizes than it names do build.

### box-sphere-cap-x-4.96875-chamfer-1.0-15.0-0.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-4.96875-chamfer-1.0-15.0-0.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (4.96875, 0, 0). The arcs where the ball cuts the cube's faces get a 1 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow; the largest distance that fits is 0.007 mm
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three chamfers around such a patch eat into it from all sides. The patch is used up at the ball offset 1.7639. scx still copes with that up to 2.40625, then stops. From then on the three chamfers must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'. The 0.007 mm it offers instead is only the size at which the blends no longer reach each other.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 1.7639; scx's last working value is 2.40625.
- scx builds the same design at x = 2.40625 and at 5; it refuses from 2.4375 to 4.96875.
- I integrated the intended solid numerically: 6955.04 mm³ at the refused size. The same calculation matches scx at the two working sizes to 1.61 mm³ (the blends remove 39.4 mm³).

**The message itself:** misleading: the size is not what stops it.

### box-sphere-cap-x-3.03125-round-1.5-13.0-3.0-body-ody.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-3.03125-round-1.5-13.0-3.0-body-ody.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (3.03125, 3, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: EdgesOverlap: EdgesOverlap { face: FaceId(11), a: EdgeId(16), b: EdgeId(61), ends: [Point3 { x: 10.0, y: 10.0, z: 7.303620595098099 }, Point3 { x: 10.0, y: 10.0, z: 7.3100289628359185 }], length: Bracket { lower: 0.006408367737819265, upper: 0.006408367737819265 }, gap: Bracket { lower: 0.0, upper: 7.168549512215357e-6 }, allowed: Length(1e-5) }
EdgesOverlap: EdgesOverlap { face: FaceId(11), a: EdgeId(16), b: EdgeId(63), ends: [Point3 { x: 10.0, y: 10.0, z: -7.3100289628359185 }, Point3 { x: 10.0, y: 10.0, z: -7.303620595098108 }], length: Bracket { lower: 0.006408367737810383, upper: 0.006408367737810383 }, gap: Bracket { lower: 0.0, upper: 7.168549512215357e-6 }, allowed: Length(1e-5) }
EdgesOverlap: EdgesOverlap { face: FaceId(22), a: EdgeId(60), b: EdgeId(61), ends: [Point3 { x: 10.0, y: 9.99999283145053, z: 7.303620595098099 }, Point3 { x: 9.999992846737802, y: 9.99999999999196, z: 7.310028946880075 }], length: Bracket { lower: 0.006408362403807303, upper: 0.006408394243965022 }, gap: Bracket { lower: 7.153262144399258e-6, upper: 9.954114103681813e-6 }, allowed: Length(1e-5) }
EdgesOverlap: EdgesOverlap { face: FaceId(23), a: EdgeId(62), b: EdgeId(63), ends: [Point3 { x: 10.0, y: 9.99999283145053, z: -7.30362059509811 }, Point3 { x: 9.999992846737802, y: 9.99999999999196, z: -7.310028946880076 }], length: Bracket { lower: 0.006408362403797531, upper: 0.006408394243953596 }, gap: Bracket { lower: 7.1532621497283285e-6, upper: 9.954114110551484e-6 }, allowed: Length(1e-5) }
```

**What caused it.** At the ball offset 3 the cube corners -x+y+z, -x+y-z come to lie inside the ball, and the arcs that remain run on past them. scx copes with that up to 3, then stops. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It does build a body, but its own checker finds two edges of one face lying on top of each other for 0.0064 mm along the cube's edge at x = 10, y = 10. The used-up patch was left in as a sliver.

**Why this verdict**

- scx builds the same design at x = 3 and at 5.53125; it refuses from 3.03125 to 5.5.
- I integrated the intended solid numerically: 6112.91 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.23 mm³ (the blends remove 9.9 mm³).
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).

**The message itself:** technical: scx built a faulty body and its checker caught it.

### box-sphere-cap-x-3.5-round-1.5-13.0-3.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-3.5-round-1.5-13.0-3.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (3.5, 3, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (7.97213595499958, 10, 10) does not close: two rail ends are 0.5418415798391593 mm apart
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 3.0456, and scx works up to 3: the refusals start exactly there. From then on the three rounds must meet each other directly. This lasts until the ball offset 5.5279, where the cube's corner itself comes to lie inside the ball and there is no patch any more. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (7.972, 10.000, 10.000), although that corner has been eaten away, and the two contact lines end 0.542 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5.5279, and scx builds again at 5.53125.
- By calculation the corner patch disappears at the ball offset 3.0456; scx's last working value is 3.
- scx builds the same design at x = 3 and at 5.53125; it refuses from 3.03125 to 5.5.
- I integrated the intended solid numerically: 5960.96 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.23 mm³ (the blends remove 9.9 mm³).
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### box-sphere-cap-x-4-round-1.5-13.0-3.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-4-round-1.5-13.0-3.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (4, 3, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 3.0456, and scx works up to 3: the refusals start exactly there. From then on the three rounds must meet each other directly. This lasts until the ball offset 5.5279, where the cube's corner itself comes to lie inside the ball and there is no patch any more. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5.5279, and scx builds again at 5.53125.
- By calculation the corner patch disappears at the ball offset 3.0456; scx's last working value is 3.
- scx builds the same design at x = 3 and at 5.53125; it refuses from 3.03125 to 5.5.
- I integrated the intended solid numerically: 5794.77 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.23 mm³ (the blends remove 10.0 mm³).
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).

**The message itself:** misleading: 'too large' with no reason or limit given.

### box-sphere-cap-x-5-round-1.5-13.0-3.0-blend-via-setback.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-5-round-1.5-13.0-3.0-blend-via-setback.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (5, 3, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 3.0456, and scx works up to 3: the refusals start exactly there. From then on the three rounds must meet each other directly. This lasts until the ball offset 5.5279, where the cube's corner itself comes to lie inside the ball and there is no patch any more. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It passes the corner to the general corner fill, which only takes rounds between two flat faces along a straight line. Here every blend lies between a flat face and the ball.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5.5279, and scx builds again at 5.53125.
- By calculation the corner patch disappears at the ball offset 3.0456; scx's last working value is 3.
- scx builds the same design at x = 3 and at 5.53125; it refuses from 3.03125 to 5.5.
- I integrated the intended solid numerically: 5452.02 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.23 mm³ (the blends remove 10.3 mm³).
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-3.5-round-1.0-15.0-0.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-3.5-round-1.0-15.0-0.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (3.5, 0, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (10.000000000000002, -9.096702699330127, 10) does not close: two rail ends are 0.3877667832373916 mm apart
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 3.169, and scx works up to 3.15625: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (10.000, -9.097, 10.000), although that corner has been eaten away, and the two contact lines end 0.388 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 3.169; scx's last working value is 3.15625.
- scx builds the same design at x = 3.15625 and at 5; it refuses from 3.1875 to 4.96875.
- I integrated the intended solid numerically: 7475.07 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.08 mm³ (the blends remove 3.7 mm³).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### box-sphere-cap-x-4-round-1.0-15.0-0.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-4-round-1.0-15.0-0.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (4, 0, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 3.169, and scx works up to 3.15625: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 3.169; scx's last working value is 3.15625.
- scx builds the same design at x = 3.15625 and at 5; it refuses from 3.1875 to 4.96875.
- I integrated the intended solid numerically: 7332.35 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.08 mm³ (the blends remove 3.4 mm³).

**The message itself:** misleading: 'too large' with no reason or limit given.

### box-sphere-cap-x-4.5-round-1.0-15.0-0.0-blend-via-setback.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-4.5-round-1.0-15.0-0.0-blend-via-setback.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (4.5, 0, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet (failing edge: pick #2/17 at (9.752, -9.870, 10.000))
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 3.169, and scx works up to 3.15625: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It passes the corner to the general corner fill, which only takes rounds between two flat faces along a straight line. Here every blend lies between a flat face and the ball.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 3.169; scx's last working value is 3.15625.
- scx builds the same design at x = 3.15625 and at 5; it refuses from 3.1875 to 4.96875.
- I integrated the intended solid numerically: 7167.18 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.08 mm³ (the blends remove 3.1 mm³).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-4-chamfer-0.5-15.0-0.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-4-chamfer-0.5-15.0-0.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (4, 0, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (9, -10.000000000000002, 10) does not close: two rail ends are 0.2793729647246802 mm apart); the largest distance that fits is 0.2712 mm
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three chamfers around such a patch eat into it from all sides. The patch is used up at the ball offset 3.2381, and scx works up to 3.21875: the refusals start exactly there. From then on the three chamfers must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (9.000, -10.000, 10.000), although that corner has been eaten away, and the two contact lines end 0.279 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 3.2381; scx's last working value is 3.21875.
- scx builds the same design at x = 3.21875 and at 5; it refuses from 3.25 to 4.96875.
- I integrated the intended solid numerically: 7323.85 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.17 mm³ (the blends remove 11.9 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.18% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: the size is not what stops it.

### box-sphere-cap-x-4.5-chamfer-0.5-15.0-0.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-4.5-chamfer-0.5-15.0-0.0-blend-unrolled.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (4.5, 0, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the rounds at the vertex are not mirror images in their mitre); the largest distance that fits is 0.1315 mm
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three chamfers around such a patch eat into it from all sides. The patch is used up at the ball offset 3.2381, and scx works up to 3.21875: the refusals start exactly there. From then on the three chamfers must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. Its rule for blends that meet over a used-up edge only takes two that are mirror images of each other, and it says so.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 3.2381; scx's last working value is 3.21875.
- scx builds the same design at x = 3.21875 and at 5; it refuses from 3.25 to 4.96875.
- I integrated the intended solid numerically: 7159.67 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.17 mm³ (the blends remove 10.6 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.18% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### box-sphere-cap-x-4-round-1.0-13.0-3.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-4-round-1.0-13.0-3.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (4, 3, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (8.47213595499958, 10, 10) does not close: two rail ends are 0.2066242517184791 mm apart
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 3.8038, and scx works up to 3.78125: the refusals start exactly there. From then on the three rounds must meet each other directly. This lasts until the ball offset 5.5279, where the cube's corner itself comes to lie inside the ball and there is no patch any more. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (8.472, 10.000, 10.000), although that corner has been eaten away, and the two contact lines end 0.207 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5.5279, and scx builds again at 5.53125.
- By calculation the corner patch disappears at the ball offset 3.8038; scx's last working value is 3.78125.
- scx builds the same design at x = 3.78125 and at 5.53125; it refuses from 3.8125 to 5.5.
- I integrated the intended solid numerically: 5800.51 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.05 mm³ (the blends remove 4.2 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0037% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### box-sphere-cap-x-4.5-round-1.0-13.0-3.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-4.5-round-1.0-13.0-3.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (4.5, 3, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 3.8038, and scx works up to 3.78125: the refusals start exactly there. From then on the three rounds must meet each other directly. This lasts until the ball offset 5.5279, where the cube's corner itself comes to lie inside the ball and there is no patch any more. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5.5279, and scx builds again at 5.53125.
- By calculation the corner patch disappears at the ball offset 3.8038; scx's last working value is 3.78125.
- scx builds the same design at x = 3.78125 and at 5.53125; it refuses from 3.8125 to 5.5.
- I integrated the intended solid numerically: 5630.78 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.05 mm³ (the blends remove 4.3 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0037% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (2 times the refused size).

**The message itself:** misleading: 'too large' with no reason or limit given.

### box-sphere-cap-x-5-round-1.0-13.0-3.0-blend-via-setback.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-5-round-1.0-13.0-3.0-blend-via-setback.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (5, 3, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 3.8038, and scx works up to 3.78125: the refusals start exactly there. From then on the three rounds must meet each other directly. This lasts until the ball offset 5.5279, where the cube's corner itself comes to lie inside the ball and there is no patch any more. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It passes the corner to the general corner fill, which only takes rounds between two flat faces along a straight line. Here every blend lies between a flat face and the ball.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5.5279, and scx builds again at 5.53125.
- By calculation the corner patch disappears at the ball offset 3.8038; scx's last working value is 3.78125.
- scx builds the same design at x = 3.78125 and at 5.53125; it refuses from 3.8125 to 5.5.
- I integrated the intended solid numerically: 5458.00 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.05 mm³ (the blends remove 4.3 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0037% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-4.5-chamfer-0.5-13.0-3.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-4.5-chamfer-0.5-13.0-3.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (4.5, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (10, 9.224949798994366, 10) does not close: two rail ends are 0.11061828126936635 mm apart); the largest distance that fits is 0.2991 mm
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three chamfers around such a patch eat into it from all sides. The patch is used up at the ball offset 3.8785, and scx works up to 3.875: the refusals start exactly there. From then on the three chamfers must meet each other directly. This lasts until the ball offset 5.5279, where the cube's corner itself comes to lie inside the ball and there is no patch any more. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (10.000, 9.225, 10.000), although that corner has been eaten away, and the two contact lines end 0.111 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5.5279, and scx builds again at 5.53125.
- By calculation the corner patch disappears at the ball offset 3.8785; scx's last working value is 3.875.
- scx builds the same design at x = 3.875 and at 5.53125; it refuses from 3.90625 to 5.5.
- I integrated the intended solid numerically: 5624.66 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.09 mm³ (the blends remove 10.4 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0048% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (2 times the refused size).
- The message says 0.2991 mm is the largest that fits. That is wrong: larger sizes build on this very body.

**The message itself:** misleading: larger sizes than it names do build.

### box-sphere-cap-x-5-chamfer-0.5-13.0-3.0-blend-unrolled.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-5-chamfer-0.5-13.0-3.0-blend-unrolled.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (5, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_unrolled): the overflow is not built: the rounds at the vertex are not mirror images in their mitre); the largest distance that fits is 0.1485 mm
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three chamfers around such a patch eat into it from all sides. The patch is used up at the ball offset 3.8785, and scx works up to 3.875: the refusals start exactly there. From then on the three chamfers must meet each other directly. This lasts until the ball offset 5.5279, where the cube's corner itself comes to lie inside the ball and there is no patch any more. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. Its rule for blends that meet over a used-up edge only takes two that are mirror images of each other, and it says so.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5.5279, and scx builds again at 5.53125.
- By calculation the corner patch disappears at the ball offset 3.8785; scx's last working value is 3.875.
- scx builds the same design at x = 3.875 and at 5.53125; it refuses from 3.90625 to 5.5.
- I integrated the intended solid numerically: 5452.31 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.09 mm³ (the blends remove 10.0 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0048% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (2 times the refused size).
- The message says 0.1485 mm is the largest that fits. That is wrong: larger sizes build on this very body.

**The message itself:** misleading: larger sizes than it names do build.

### box-sphere-cap-x-4.25-round-0.5-15.0-0.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-4.25-round-0.5-15.0-0.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (4.25, 0, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (10, -9.588404455382555, 10) does not close: two rail ends are 0.22746669151575089 mm apart
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 4.0456, and scx works up to 4.03125: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (10.000, -9.588, 10.000), although that corner has been eaten away, and the two contact lines end 0.227 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 4.0456; scx's last working value is 4.03125.
- scx builds the same design at x = 4.03125 and at 5; it refuses from 4.0625 to 4.96875.
- I integrated the intended solid numerically: 7255.05 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 0.8 mm³).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### box-sphere-cap-x-4.5-round-0.5-15.0-0.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-4.5-round-0.5-15.0-0.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (4.5, 0, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 4.0456, and scx works up to 4.03125: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 4.0456; scx's last working value is 4.03125.
- scx builds the same design at x = 4.03125 and at 5; it refuses from 4.0625 to 4.96875.
- I integrated the intended solid numerically: 7169.54 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 0.7 mm³).

**The message itself:** misleading: 'too large' with no reason or limit given.

### box-sphere-cap-x-4.75-round-0.5-15.0-0.0-blend-via-setback.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-4.75-round-0.5-15.0-0.0-blend-via-setback.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (4.75, 0, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet (failing edge: pick #2/17 at (9.875, -9.936, 10.000))
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z, +x-y+z, +x-y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 4.0456, and scx works up to 4.03125: the refusals start exactly there. From then on the three rounds must meet each other directly. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It passes the corner to the general corner fill, which only takes rounds between two flat faces along a straight line. Here every blend lies between a flat face and the ball.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5, and scx builds again at 5.
- By calculation the corner patch disappears at the ball offset 4.0456; scx's last working value is 4.03125.
- scx builds the same design at x = 4.03125 and at 5; it refuses from 4.0625 to 4.96875.
- I integrated the intended solid numerically: 7078.33 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 0.7 mm³).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-4.75-round-0.5-13.0-3.0-blend-corner-solve.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-4.75-round-0.5-13.0-3.0-blend-corner-solve.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (4.75, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (9.22213595499958, 10, 10) does not close: two rail ends are 0.11073699081034222 mm apart
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 4.6266, and scx works up to 4.625: the refusals start exactly there. From then on the three rounds must meet each other directly. This lasts until the ball offset 5.5279, where the cube's corner itself comes to lie inside the ball and there is no patch any more. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It still uses its formula for a normal corner at (9.222, 10.000, 10.000), although that corner has been eaten away, and the two contact lines end 0.111 mm apart.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5.5279, and scx builds again at 5.53125.
- By calculation the corner patch disappears at the ball offset 4.6266; scx's last working value is 4.625.
- scx builds the same design at x = 4.625 and at 5.53125; it refuses from 4.65625 to 5.5.
- I integrated the intended solid numerically: 5548.01 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.00 mm³ (the blends remove 1.0 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0021% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### box-sphere-cap-x-5-round-0.5-13.0-3.0-too-large.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-5-round-0.5-13.0-3.0-too-large.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (5, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 4.6266, and scx works up to 4.625: the refusals start exactly there. From then on the three rounds must meet each other directly. This lasts until the ball offset 5.5279, where the cube's corner itself comes to lie inside the ball and there is no patch any more. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It finds no way to close the corner and falls back on 'too large'.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5.5279, and scx builds again at 5.53125.
- By calculation the corner patch disappears at the ball offset 4.6266; scx's last working value is 4.625.
- scx builds the same design at x = 4.625 and at 5.53125; it refuses from 4.65625 to 5.5.
- I integrated the intended solid numerically: 5461.31 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.00 mm³ (the blends remove 1.0 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0021% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** misleading: 'too large' with no reason or limit given.

### box-sphere-cap-x-5.5-round-0.5-13.0-3.0-blend-via-setback.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-5.5-round-0.5-13.0-3.0-blend-via-setback.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (5.5, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet (failing edge: pick #2/10 at (9.986, 9.991, 10.000))
```

**What caused it.** The ball leaves a small three-cornered patch of its surface at the cube's corners +x+y+z, +x+y-z. The three rounds around such a patch eat into it from all sides. The patch is used up at the ball offset 4.6266, and scx works up to 4.625: the refusals start exactly there. From then on the three rounds must meet each other directly. This lasts until the ball offset 5.5279, where the cube's corner itself comes to lie inside the ball and there is no patch any more. The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. It passes the corner to the general corner fill, which only takes rounds between two flat faces along a straight line. Here every blend lies between a flat face and the ball.

**Why this verdict**

- By calculation the next change of shape is at the ball offset 5.5279, and scx builds again at 5.53125.
- By calculation the corner patch disappears at the ball offset 4.6266; scx's last working value is 4.625.
- scx builds the same design at x = 4.625 and at 5.53125; it refuses from 4.65625 to 5.5.
- I integrated the intended solid numerically: 5286.03 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.00 mm³ (the blends remove 1.1 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0021% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

## Neighbouring blends must trim each other

### box-sphere-cap-R-13.75-round-1.0.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-R-13.75-round-1.0.sc`

A 20 mm cube intersected with a ball of radius 13.75 centred at (0, 0, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 1's crease trim: the Boolean does not finish: operand 0 f23 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.00001 at (-0.8103321290369486, 9.72400665897647, 9.687155792276238) is neither proved apart nor loop-free
```

**What caused it.** The ball is just too small to reach the cube's edges (they are 14.142 mm from its centre), so the six rings on neighbouring faces come within a hair of each other and their rounds cross in long, shallow lines. Near (-0.810, 9.724, 9.687) the two surfaces run almost along each other. In a spot 0.010 µm across scx cannot decide how they cross, so it stops.

**Why this verdict**

- scx builds the same design at R = 13.7188 and at 14; it refuses from 13.7344 to 13.9844.
- I integrated the intended solid numerically: 7568.45 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 7.4 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.029% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.5 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-R-14-round-0.5.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-R-14-round-0.5.sc`

A 20 mm cube intersected with a ball of radius 14 centred at (0, 0, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 1's crease trim: the Boolean does not finish: operand 0 f23 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.000007015981024371953 at (-1.37139801086387, 9.851944102277985, 9.851825437251819) is neither proved apart nor loop-free
```

**What caused it.** The ball is just too small to reach the cube's edges (they are 14.142 mm from its centre), so the six rings on neighbouring faces come within a hair of each other and their rounds cross in long, shallow lines. Near (-1.371, 9.852, 9.852) the two surfaces run almost along each other. In a spot 0.007 µm across scx cannot decide how they cross, so it stops.

**Why this verdict**

- scx builds the same design at R = 13.9219 and at 14.125; it refuses from 13.9375 to 14.1094.
- I integrated the intended solid numerically: 7671.89 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 2.0 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.053% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.25, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-R-14.25-round-1.0.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-R-14.25-round-1.0.sc`

A 20 mm cube intersected with a ball of radius 14.25 centred at (0, 0, 0). The arcs where the ball cuts the cube's faces get a 1 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 4's crease trim: the Boolean does not finish: operand 0 f53 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.000007678594879934053 at (-3.9605309796634742, 9.679328108692275, 9.679220090204405) is neither proved apart nor loop-free
```

**What caused it.** The ball only just reaches past the cube's edges (14.142 mm from its centre), so the cube edges between the arcs are very short and the blends use them up. Blends of neighbouring faces then have to be trimmed against each other. Near (-3.961, 9.679, 9.679) the two surfaces run almost along each other. In a spot 0.008 µm across scx cannot decide how they cross, so it stops.

**Why this verdict**

- scx builds the same design at R = 14.1875 and at 14.3906; it refuses from 14.2031 to 14.375.
- I integrated the intended solid numerically: 7744.67 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.03 mm³ (the blends remove 7.1 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.015% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-s-0.5-round-11.0-6.0-3.0-0.0.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-s-0.5-round-11.0-6.0-3.0-0.0.sc`

A 20 mm cube intersected with a ball of radius 11 centred at (6, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 5's crease trim: the Boolean does not finish: operand 0 f56 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.00000563823001992203 at (9.666658006591625, 0.0837060921627018, -9.952429283107968) is neither proved apart nor loop-free
```

**What caused it.** The rounds of two neighbouring faces reach each other here and have to be trimmed against each other. Near (9.667, 0.084, -9.952) the two surfaces run almost along each other. In a spot 0.006 µm across scx cannot decide how they cross, so it stops.

**Why this verdict**

- scx builds the same design at s = 0.475 and at 0.50625; it refuses from 0.48125 to 0.5.
- I integrated the intended solid numerically: 3759.94 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 1.2 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0012% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-s-0.5-round-11.0-6.0-0.0-4.0.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-s-0.5-round-11.0-6.0-0.0-4.0.sc`

A 20 mm cube intersected with a ball of radius 11 centred at (6, 0, 4). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 3's crease trim: the Boolean does not finish: operand 0: e43: NURBS geometry is not intersected yet (after a foot: operand 0: e18: a lying piece ends at no merged point)
```

**What caused it.** The rounds of two neighbouring faces reach each other here and have to be trimmed against each other. The trim line was found in pieces, but one piece ends at a point scx could not match with its neighbour. That is a loose end in its own bookkeeping.

**Why this verdict**

- scx builds the same design at s = 0.49375 and at 0.50625; it refuses from 0.5 to 0.5.
- I integrated the intended solid numerically: 3567.81 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.00 mm³ (the blends remove 1.3 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 3.8e-05% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-s-0.7-round-13.0-2.0-0.0-4.0.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-s-0.7-round-13.0-2.0-0.0-4.0.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (2, 0, 4). The arcs where the ball cuts the cube's faces get a 0.7 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 3's crease trim: the Boolean does not finish: operand 0: e70: NURBS geometry is not intersected yet (after a foot: operand 0: e22: a lying piece ends at no merged point)
```

**What caused it.** The rounds of two neighbouring faces reach each other here and have to be trimmed against each other. The trim line was found in pieces, but one piece ends at a point scx could not match with its neighbour. That is a loose end in its own bookkeeping.

**Why this verdict**

- scx builds the same design at s = 0.66875 and at 0.7125; it refuses from 0.675 to 0.70625.
- I integrated the intended solid numerically: 6053.84 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.00 mm³ (the blends remove 2.2 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 2.2e-05% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-s-1.5-chamfer-13.0-6.0-0.0-0.0.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-s-1.5-chamfer-13.0-6.0-0.0-0.0.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (6, 0, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (refused: the chamfer cannot be built on the faces beside its edge: chain 3's crease trim: the Boolean does not finish: operand 0: f33 lies within the resolution of the other operand's f2 across it: a wall thinner than the resolution (blend_crease)); the largest distance that fits is 1.499 mm
```

**What caused it.** The chamfers of two neighbouring faces reach each other here and have to be trimmed against each other. At this size one of the trimming faces falls within scx's tolerance of a face of the other blend. scx reads that as a wall too thin to exist and stops.

**Why this verdict**

- scx builds the same design at s = 1.4875 and at 1.5125; it refuses from 1.49375 to 1.50625.
- I integrated the intended solid numerically: 5371.28 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.03 mm³ (the blends remove 120.6 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00033% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.
- The message says 1.499 mm is the largest that fits. That is wrong: 1.5125 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

### box-sphere-cap-s-1.6-round-11.0-2.0-3.0-0.0.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-s-1.6-round-11.0-2.0-3.0-0.0.sc`

A 20 mm cube intersected with a ball of radius 11 centred at (2, 3, 0). The arcs where the ball cuts the cube's faces get a 1.6 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 2's crease trim: the Boolean does not finish: operand 0 f25 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.000005223795601416725 at (9.489401705799452, 9.319112886334256, -4.997766941484841) is neither proved apart nor loop-free
```

**What caused it.** The rounds of two neighbouring faces reach each other here and have to be trimmed against each other. Near (9.489, 9.319, -4.998) the two surfaces run almost along each other. In a spot 0.005 µm across scx cannot decide how they cross, so it stops.

**Why this verdict**

- scx builds the same design at s = 1.4875 and at 1.6375; it refuses from 1.49375 to 1.63125.
- I integrated the intended solid numerically: 4732.60 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 7.4 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00021% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-s-1.6-round-11.0-2.0-3.0-4.0.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-s-1.6-round-11.0-2.0-3.0-4.0.sc`

A 20 mm cube intersected with a ball of radius 11 centred at (2, 3, 4). The arcs where the ball cuts the cube's faces get a 1.6 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 4's crease trim: the Boolean does not finish: operand 0 f47 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.000009909378320127615 at (9.489416928623793, 9.319131089558532, -0.9977211115460816) is neither proved apart nor loop-free
```

**What caused it.** The rounds of two neighbouring faces reach each other here and have to be trimmed against each other. Near (9.489, 9.319, -0.998) the two surfaces run almost along each other. In a spot 0.010 µm across scx cannot decide how they cross, so it stops.

**Why this verdict**

- scx builds the same design at s = 1.4875 and at 1.6375; it refuses from 1.49375 to 1.63125.
- I integrated the intended solid numerically: 4089.25 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.00 mm³ (the blends remove 9.8 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00024% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-s-1.6-round-15.0-2.0-0.0-0.0.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-s-1.6-round-15.0-2.0-0.0-0.0.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (2, 0, 0). The arcs where the ball cuts the cube's faces get a 1.6 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 7's crease trim: the Boolean does not finish: operand 0: e83: NURBS geometry is not intersected yet (after a foot: operand 1: f1: a component took two answers)
```

**What caused it.** The rounds of two neighbouring faces reach each other here and have to be trimmed against each other. The trim line was found in pieces, but one piece ends at a point scx could not match with its neighbour. That is a loose end in its own bookkeeping.

**Why this verdict**

- scx builds the same design at s = 1.51875 and at 1.6625; it refuses from 1.525 to 1.65625.
- I integrated the intended solid numerically: 7765.47 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 13.1 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00027% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-1-round-1.5-15.0-0.0.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-1-round-1.5-15.0-0.0.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (1, 0, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 8's crease trim: the Boolean does not finish: operand 0 f103 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.000007666846705944863 at (-9.555629505284848, 9.44440717287183, 4.937798983620814) is neither proved apart nor loop-free
```

**What caused it.** Here the rounds have used up the short pieces of cube edge between two arcs (from the ball offset 0.5692), so the blends of neighbouring faces have to be trimmed against each other. Near (-9.556, 9.444, 4.938) the two surfaces run almost along each other. In a spot 0.008 µm across scx cannot decide how they cross, so it stops.

**Why this verdict**

- scx builds the same design at x = 0.46875 and at 1.09375; it refuses from 0.5 to 1.0625.
- I integrated the intended solid numerically: 7861.93 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.02 mm³ (the blends remove 12.0 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0046% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-1-round-1.5-15.0-3.0.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-1-round-1.5-15.0-3.0.sc`

A 20 mm cube intersected with a ball of radius 15 centred at (1, 3, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 14's crease trim: the Boolean does not finish: operand 0 f105 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.000005138925642356185 at (-9.555627528338096, 7.937810924249594, -9.444403139795778) is neither proved apart nor loop-free
```

**What caused it.** The rounds of two neighbouring faces reach each other here and have to be trimmed against each other. Near (-9.556, 7.938, -9.444) the two surfaces run almost along each other. In a spot 0.005 µm across scx cannot decide how they cross, so it stops.

**Why this verdict**

- scx builds the same design at x = 0.625 and at 1.25; it refuses from 0.65625 to 1.21875.
- I integrated the intended solid numerically: 7562.84 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 10.2 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.11% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-1.5-round-0.5-11.0-3.0.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-1.5-round-0.5-11.0-3.0.sc`

A 20 mm cube intersected with a ball of radius 11 centred at (1.5, 3, 0). The arcs where the ball cuts the cube's faces get a 0.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 2's crease trim: the Boolean does not finish: operand 0: e36: NURBS geometry is not intersected yet (after a foot: operand 0: e13: a lying piece ends at no merged point)
```

**What caused it.** The rounds of two neighbouring faces reach each other here and have to be trimmed against each other. The trim line was found in pieces, but one piece ends at a point scx could not match with its neighbour. That is a loose end in its own bookkeeping.

**Why this verdict**

- scx builds the same design at x = 1.46875 and at 1.53125; it refuses from 1.5 to 1.5.
- I integrated the intended solid numerically: 4822.11 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 0.6 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00056% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-2-round-1.5-11.0-3.0.sc

**Not built yet** (strong) · file `gaps/box-sphere-cap-x-2-round-1.5-11.0-3.0.sc`

A 20 mm cube intersected with a ball of radius 11 centred at (2, 3, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm round.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 2's crease trim: the Boolean does not finish: operand 0 f25 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.000005247816567965913 at (9.526308132839095, 9.368384403120078, -4.878356893765741) is neither proved apart nor loop-free
```

**What caused it.** The rounds of two neighbouring faces reach each other here and have to be trimmed against each other. Near (9.526, 9.368, -4.878) the two surfaces run almost along each other. In a spot 0.005 µm across scx cannot decide how they cross, so it stops.

**Why this verdict**

- scx builds the same design at x = 1.78125 and at 2.09375; it refuses from 1.8125 to 2.0625.
- I integrated the intended solid numerically: 4733.58 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 6.5 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0004% of the change across it), so the shape passes smoothly through the refused range.
- On the very same body, larger sizes build (1.1, 1.25, 1.5 times the refused size).

**The message itself:** honest: it says scx cannot build this.

### box-sphere-cap-x-5.5-chamfer-1.5-13.0-0.0.sc

**Wrong refusal** (strong) · file `gaps/box-sphere-cap-x-5.5-chamfer-1.5-13.0-0.0.sc`

A 20 mm cube intersected with a ball of radius 13 centred at (5.5, 0, 0). The arcs where the ball cuts the cube's faces get a 1.5 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (refused: the chamfer cannot be built on the faces beside its edge: chain 3's crease trim: the Boolean does not finish: operand 0: f33 lies within the resolution of the other operand's f2 across it: a wall thinner than the resolution (blend_crease)); the largest distance that fits is 1.499 mm
```

**What caused it.** The chamfers of two neighbouring faces reach each other here and have to be trimmed against each other. At this size one of the trimming faces falls within scx's tolerance of a face of the other blend. scx reads that as a wall too thin to exist and stops.

**Why this verdict**

- scx builds the same design at x = 5.46875 and at 6.03125; it refuses from 5.5 to 6.
- I integrated the intended solid numerically: 5558.83 mm³ at the refused size. The same calculation matches scx at the two working sizes to 0.01 mm³ (the blends remove 125.8 mm³).
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 9.1e-05% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).
- The message says 1.499 mm is the largest that fits. That is wrong: larger sizes build on this very body.

**The message itself:** misleading: larger sizes than it names do build.
