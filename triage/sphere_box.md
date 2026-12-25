# Box standing out of a ball

30 refused files: 21 wrong refusal, 9 not built yet. What the verdicts mean is explained in [TRIAGE.md](../TRIAGE.md).

| Root cause | Files |
|---|---|
| The ball's seam runs through a corner blend: As with the post: the seam lies under the corner blend. | 16 |
| Rounds of one loop must trim each other: Two rounds run almost along each other and the trim line is not found. | 10 |
| Overlapping rounds between two working sizes: Rounds over half the box's width overlap. scx allows it at 3 and 4 mm but not between. | 4 |

## The ball's seam runs through a corner blend

### sphere-box-angle-7.5-both-1.5-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-angle-7.5-both-1.5-blend-trim.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 7.5° about the upright axis. A 1.5 mm round goes on the box's four upright edges and the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 1.5 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. One edge there has to be cut back to the end of a round's contact line, but it is on the other side of the seam and does not reach it.

**Why this verdict**

- scx builds the same design at angle = 6.1875 and at 9.5625; it refuses from 6.375 to 9.375.
- The same solid builds when the box is turned to another angle on the ball (for example 6.188°; 36 working angles found), always with volume 4263.2995 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- On the very same body, larger sizes build (1.1, 1.25 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-angle-9-both-1.5-blend-loop.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-angle-9-both-1.5-blend-loop.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 9° about the upright axis. A 1.5 mm round goes on the box's four upright edges and the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_loop): a loop of the face does not close
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 1.5 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. The outline of one new face, assembled from the pieces on both sides of the seam, then does not close.

**Why this verdict**

- scx builds the same design at angle = 6.1875 and at 9.5625; it refuses from 6.375 to 9.375.
- The same solid builds when the box is turned to another angle on the ball (for example 9.562°; 36 working angles found), always with volume 4263.2995 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- On the very same body, larger sizes build (1.1, 1.25 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-angle-24-both-0.5-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-angle-24-both-0.5-blend-trim.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 24° about the upright axis. A 0.5 mm round goes on the box's four upright edges and the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 0.5 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. One edge there has to be cut back to the end of a round's contact line, but it is on the other side of the seam and does not reach it.

**Why this verdict**

- scx builds the same design at angle = 23.0625 and at 26.625; it refuses from 23.25 to 26.4375.
- The same solid builds when the box is turned to another angle on the ball (for example 23.062°; 39 working angles found), always with volume 4265.8376 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- On the very same body, larger sizes build (1.5, 2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-angle-26.25-both-0.5-blend-loop.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-angle-26.25-both-0.5-blend-loop.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 26.25° about the upright axis. A 0.5 mm round goes on the box's four upright edges and the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_loop): a loop of the face does not close
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 0.5 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. The outline of one new face, assembled from the pieces on both sides of the seam, then does not close.

**Why this verdict**

- scx builds the same design at angle = 23.0625 and at 26.625; it refuses from 23.25 to 26.4375.
- The same solid builds when the box is turned to another angle on the ball (for example 26.625°; 39 working angles found), always with volume 4265.8376 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-angle-39-both-0.5-blend-loop.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-angle-39-both-0.5-blend-loop.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 39° about the upright axis. A 0.5 mm round goes on the box's four upright edges and the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_loop): a loop of the face does not close
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 0.5 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. The outline of one new face, assembled from the pieces on both sides of the seam, then does not close.

**Why this verdict**

- scx builds the same design at angle = 38.625 and at 45.1875; it refuses from 38.8125 to 45.
- The same solid builds when the box is turned to another angle on the ball (for example 38.625°; 39 working angles found), always with volume 4265.8376 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- On the very same body, larger sizes build (1.1, 1.25, 1.5, 2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-angle-42-both-0.5-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-angle-42-both-0.5-blend-trim.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 42° about the upright axis. A 0.5 mm round goes on the box's four upright edges and the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 0.5 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. One edge there has to be cut back to the end of a round's contact line, but it is on the other side of the seam and does not reach it.

**Why this verdict**

- scx builds the same design at angle = 38.625 and at 45.1875; it refuses from 38.8125 to 45.
- The same solid builds when the box is turned to another angle on the ball (for example 45.188°; 39 working angles found), always with volume 4265.8376 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- On the very same body, larger sizes build (2 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-angle-54-both-1.5-blend-loop.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-angle-54-both-1.5-blend-loop.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 54° about the upright axis. A 1.5 mm round goes on the box's four upright edges and the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_loop): a loop of the face does not close
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 1.5 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. The outline of one new face, assembled from the pieces on both sides of the seam, then does not close.

**Why this verdict**

- scx builds the same design at angle = 53.0625 and at 66.9375; it refuses from 53.25 to 66.75.
- The same solid builds when the box is turned to another angle on the ball (for example 53.062°; 36 working angles found), always with volume 4263.2995 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- On the very same body, larger sizes build (1.1, 1.25 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-angle-60-both-1.5-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-angle-60-both-1.5-blend-trim.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 60° about the upright axis. A 1.5 mm round goes on the box's four upright edges and the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 1.5 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. One edge there has to be cut back to the end of a round's contact line, but it is on the other side of the seam and does not reach it.

**Why this verdict**

- scx builds the same design at angle = 53.0625 and at 66.9375; it refuses from 53.25 to 66.75.
- The same solid builds when the box is turned to another angle on the ball (for example 53.062°; 36 working angles found), always with volume 4263.2995 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- On the very same body, larger sizes build (1.25 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-fillet-0.2-both-30.0-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-fillet-0.2-both-30.0-blend-trim.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 30° about the upright axis. A 0.2 mm round goes on the box's four upright edges and the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 0.2 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. One edge there has to be cut back to the end of a round's contact line, but it is on the other side of the seam and does not reach it.

**Why this verdict**

- scx builds the same design at fillet = 0.16875 and at 0.26875; it refuses from 0.175 to 0.2625.
- The same solid builds when the box is turned to another angle on the ball (for example 45°; 3 working angles found), always with volume 4266.0425 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0038% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-fillet-0.2-all-30.0-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-fillet-0.2-all-30.0-blend-trim.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 30° about the upright axis. A 0.2 mm round goes on every edge of the box, including the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 0.2 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. One edge there has to be cut back to the end of a round's contact line, but it is on the other side of the seam and does not reach it.

**Why this verdict**

- scx builds the same design at fillet = 0.16875 and at 0.26875; it refuses from 0.175 to 0.2625.
- The same solid builds when the box is turned to another angle on the ball (for example 45°; 3 working angles found), always with volume 4265.8762 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00072% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-fillet-0.25-all-30.0-blend-loop.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-fillet-0.25-all-30.0-blend-loop.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 30° about the upright axis. A 0.25 mm round goes on every edge of the box, including the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_loop): a loop of the face does not close
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 0.25 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. The outline of one new face, assembled from the pieces on both sides of the seam, then does not close.

**Why this verdict**

- scx builds the same design at fillet = 0.16875 and at 0.26875; it refuses from 0.175 to 0.2625.
- The same solid builds with the box at 10°, 45° and 90° instead of 30°, each time with the same volume. The solid itself is the same at every angle, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00072% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-fillet-0.25-both-30.0-blend-loop.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-fillet-0.25-both-30.0-blend-loop.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 30° about the upright axis. A 0.25 mm round goes on the box's four upright edges and the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_loop): a loop of the face does not close
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 0.25 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. The outline of one new face, assembled from the pieces on both sides of the seam, then does not close.

**Why this verdict**

- scx builds the same design at fillet = 0.16875 and at 0.26875; it refuses from 0.175 to 0.2625.
- The same solid builds with the box at 10°, 45° and 90° instead of 30°, each time with the same volume. The solid itself is the same at every angle, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0038% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-fillet-0.7-both-45.0-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-fillet-0.7-both-45.0-blend-trim.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 45° about the upright axis. A 0.7 mm round goes on the box's four upright edges and the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 0.7 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. One edge there has to be cut back to the end of a round's contact line, but it is on the other side of the seam and does not reach it.

**Why this verdict**

- scx builds the same design at fillet = 0.49375 and at 1; it refuses from 0.5 to 0.99375.
- The same solid builds when the box is turned to another angle on the ball (for example 30°; 3 working angles found), always with volume 4265.5741 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.013% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-fillet-0.7-all-45.0-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-fillet-0.7-all-45.0-blend-trim.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 45° about the upright axis. A 0.7 mm round goes on every edge of the box, including the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 0.7 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. One edge there has to be cut back to the end of a round's contact line, but it is on the other side of the seam and does not reach it.

**Why this verdict**

- scx builds the same design at fillet = 0.49375 and at 1; it refuses from 0.5 to 0.99375.
- The same solid builds when the box is turned to another angle on the ball (for example 30°; 3 working angles found), always with volume 4263.7007 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0035% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-fillet-0.9-all-45.0-blend-loop.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-fillet-0.9-all-45.0-blend-loop.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 45° about the upright axis. A 0.9 mm round goes on every edge of the box, including the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_loop): a loop of the face does not close
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 0.9 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. The outline of one new face, assembled from the pieces on both sides of the seam, then does not close.

**Why this verdict**

- scx builds the same design at fillet = 0.49375 and at 1; it refuses from 0.5 to 0.99375.
- The same solid builds when the box is turned to another angle on the ball (for example 30°; 3 working angles found), always with volume 4262.2071 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0035% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-fillet-0.9-both-45.0-blend-loop.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-fillet-0.9-both-45.0-blend-loop.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 45° about the upright axis. A 0.9 mm round goes on the box's four upright edges and the loop where it meets the ball.

**Message**

```text
scx refuses the fillet (blend_loop): a loop of the face does not close
```

**What caused it.** The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The 0.9 mm rounds at that corner cover the spot, so the seam cuts through the corner blend. The outline of one new face, assembled from the pieces on both sides of the seam, then does not close.

**Why this verdict**

- scx builds the same design at fillet = 0.49375 and at 1; it refuses from 0.5 to 0.99375.
- The same solid builds when the box is turned to another angle on the ball (for example 30°; 3 working angles found), always with volume 4265.1955 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.013% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: an internal failure, with no reason a user can act on.

## Rounds of one loop must trim each other

### sphere-box-fillet-0.8-junction-18.0-1.0-0.5-0.0.sc

**Not built yet** (proven) · file `gaps/sphere-box-fillet-0.8-junction-18.0-1.0-0.5-0.0.sc`

A 18 x 1 box standing out of the top of a ball of radius 10, turned 0° about the upright axis. A 0.8 mm round goes on the edge loop where the box meets the ball.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 0 f1 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.000008215440995940071 at (-9.07407139164367, 1.2037026758589466, 4.026453557102659) is neither proved apart nor loop-free
```

**What caused it.** The box is long and thin and stands only 0.5 mm above the ball, so the rounds at neighbouring corners of the loop reach each other and must be trimmed against one another. Near (-9.074, 1.204, 4.026) two ring-shaped (torus) faces of the rounds run almost along each other. In a spot 0.008 µm across, scx could not decide whether they touch, cross or stay apart. It refuses instead of guessing.

**Why this verdict**

- scx builds the same design at fillet = 0.55 and at 0.9875; it refuses from 0.55625 to 0.98125.
- The same solid builds when the box is turned to another angle on the ball (for example 45°; 1 working angle found), always with volume 4231.5059 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0094% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### sphere-box-fillet-0.8-junction-18.0-1.0-0.5-90.0.sc

**Not built yet** (proven) · file `gaps/sphere-box-fillet-0.8-junction-18.0-1.0-0.5-90.0.sc`

A 18 x 1 box standing out of the top of a ball of radius 10, turned 90° about the upright axis. A 0.8 mm round goes on the edge loop where the box meets the ball.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 0 f1 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.000008215440995940071 at (-1.203702675858947, -9.07407139164367, 4.026453557102659) is neither proved apart nor loop-free
```

**What caused it.** The box is long and thin and stands only 0.5 mm above the ball, so the rounds at neighbouring corners of the loop reach each other and must be trimmed against one another. Near (-1.204, -9.074, 4.026) two ring-shaped (torus) faces of the rounds run almost along each other. In a spot 0.008 µm across, scx could not decide whether they touch, cross or stay apart. It refuses instead of guessing.

**Why this verdict**

- scx builds the same design at fillet = 0.55 and at 0.9875; it refuses from 0.55625 to 0.98125.
- The same solid builds when the box is turned to another angle on the ball (for example 45°; 1 working angle found), always with volume 4231.5059 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0081% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### sphere-box-fillet-0.7-junction-14.0-2.0-0.5-30.0.sc

**Wrong refusal** (proven) · file `gaps/sphere-box-fillet-0.7-junction-14.0-2.0-0.5-30.0.sc`

A 14 x 2 box standing out of the top of a ball of radius 10, turned 30° about the upright axis. A 0.7 mm round goes on the edge loop where the box meets the ball.

**Message**

```text
scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: a section of f1 and f1 ends at no merged point
```

**What caused it.** The box is long and thin and stands only 0.5 mm above the ball, so the rounds at neighbouring corners of the loop reach each other and must be trimmed against one another. scx intersected the two rounds but one of the intersection curves stopped at a point it could not match with any other curve end. This is a loose end in its own bookkeeping, not a limit of the shape.

**Why this verdict**

- scx builds the same design at fillet = 0.63125 and at 0.70625; it refuses from 0.6375 to 0.7.
- The same solid builds when the box is turned to another angle on the ball (for example 0°; 1 working angle found), always with volume 4230.6341 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.002% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% or -0.1% makes it build. A real limit does not behave like that.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### sphere-box-fillet-0.8-junction-18.0-3.0-0.5-0.0.sc

**Not built yet** (proven) · file `gaps/sphere-box-fillet-0.8-junction-18.0-3.0-0.5-0.0.sc`

A 18 x 3 box standing out of the top of a ball of radius 10, turned 0° about the upright axis. A 0.8 mm round goes on the edge loop where the box meets the ball.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 0 f5 (sphere) and operand 1 f5 (sphere) meet in no closed form yet: a region of size 0.00001 at (8.999999999999982, 1.5284354952003194, 4.082142199508989) is neither proved apart nor loop-free
```

**What caused it.** The box is long and thin and stands only 0.5 mm above the ball, so the rounds at neighbouring corners of the loop reach each other and must be trimmed against one another. Near (9.000, 1.528, 4.082) two ball-shaped faces of the rounds run almost along each other. In a spot 0.010 µm across, scx could not decide whether they touch, cross or stay apart. It refuses instead of guessing.

**Why this verdict**

- scx builds the same design at fillet = 0.73125 and at 0.9625; it refuses from 0.7375 to 0.95625.
- The same solid builds when the box is turned to another angle on the ball (for example 45°; 1 working angle found), always with volume 4308.5735 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0015% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### sphere-box-fillet-0.9-junction-18.0-3.0-0.5-90.0.sc

**Not built yet** (proven) · file `gaps/sphere-box-fillet-0.9-junction-18.0-3.0-0.5-90.0.sc`

A 18 x 3 box standing out of the top of a ball of radius 10, turned 90° about the upright axis. A 0.9 mm round goes on the edge loop where the box meets the ball.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 0 f5 (sphere) and operand 1 f5 (sphere) meet in no closed form yet: a region of size 0.00001 at (-1.5318428723465882, 8.999999999999982, 4.080864787571538) is neither proved apart nor loop-free
```

**What caused it.** The box is long and thin and stands only 0.5 mm above the ball, so the rounds at neighbouring corners of the loop reach each other and must be trimmed against one another. Near (-1.532, 9.000, 4.081) two ball-shaped faces of the rounds run almost along each other. In a spot 0.010 µm across, scx could not decide whether they touch, cross or stay apart. It refuses instead of guessing.

**Why this verdict**

- scx builds the same design at fillet = 0.73125 and at 0.98125; it refuses from 0.7375 to 0.975.
- The same solid builds when the box is turned to another angle on the ball (for example 45°; 1 working angle found), always with volume 4309.5334 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0015% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### sphere-box-fillet-1.2-junction-18.0-1.0-0.5-0.0.sc

**Not built yet** (proven) · file `gaps/sphere-box-fillet-1.2-junction-18.0-1.0-0.5-0.0.sc`

A 18 x 1 box standing out of the top of a ball of radius 10, turned 0° about the upright axis. A 1.2 mm round goes on the edge loop where the box meets the ball.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 1: e24: NURBS geometry is not intersected yet (curve search)
```

**What caused it.** The box is long and thin and stands only 0.5 mm above the ball, so the rounds at neighbouring corners of the loop reach each other and must be trimmed against one another. One of the pieces is a free-form surface, and the search for where it crosses its neighbour did not find every piece of the trim line.

**Why this verdict**

- scx builds the same design at fillet = 1.19375 and at 1.20625; it refuses from 1.2 to 1.2.
- The same solid builds when the box is turned to another angle on the ball (for example 45°; 2 working angles found), always with volume 4236.7900 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 1.1e-05% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or -0.001% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### sphere-box-fillet-2.1-junction-18.0-1.0-0.5-90.0.sc

**Not built yet** (proven) · file `gaps/sphere-box-fillet-2.1-junction-18.0-1.0-0.5-90.0.sc`

A 18 x 1 box standing out of the top of a ball of radius 10, turned 90° about the upright axis. A 2.1 mm round goes on the edge loop where the box meets the ball.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 0 f1 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.000005682453332322979 at (-2.1487689664554264, -9.17355354668862, 3.350926327872533) is neither proved apart nor loop-free
```

**What caused it.** The box is long and thin and stands only 0.5 mm above the ball, so the rounds at neighbouring corners of the loop reach each other and must be trimmed against one another. Near (-2.149, -9.174, 3.351) two ring-shaped (torus) faces of the rounds run almost along each other. In a spot 0.006 µm across, scx could not decide whether they touch, cross or stay apart. It refuses instead of guessing.

**Why this verdict**

- scx builds the same design at fillet = 2 and at 2.19375; it refuses from 2.00625 to 2.1875.
- The same solid builds when the box is turned to another angle on the ball (for example 45°; 1 working angle found), always with volume 4252.7771 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0011% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### sphere-box-fillet-2.1-junction-18.0-1.0-0.5-0.0.sc

**Not built yet** (proven) · file `gaps/sphere-box-fillet-2.1-junction-18.0-1.0-0.5-0.0.sc`

A 18 x 1 box standing out of the top of a ball of radius 10, turned 0° about the upright axis. A 2.1 mm round goes on the edge loop where the box meets the ball.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 0 f1 (torus) and operand 1 f1 (torus) meet in no closed form yet: a region of size 0.000005682453332322979 at (-9.17355354668862, 2.148768966455422, 3.3509263278725365) is neither proved apart nor loop-free
```

**What caused it.** The box is long and thin and stands only 0.5 mm above the ball, so the rounds at neighbouring corners of the loop reach each other and must be trimmed against one another. Near (-9.174, 2.149, 3.351) two ring-shaped (torus) faces of the rounds run almost along each other. In a spot 0.006 µm across, scx could not decide whether they touch, cross or stay apart. It refuses instead of guessing.

**Why this verdict**

- scx builds the same design at fillet = 2 and at 2.19375; it refuses from 2.00625 to 2.1875.
- The same solid builds when the box is turned to another angle on the ball (for example 45°; 1 working angle found), always with volume 4252.7771 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0011% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### sphere-box-fillet-2.2-junction-14.0-8.0-0.5-0.0.sc

**Not built yet** (proven) · file `gaps/sphere-box-fillet-2.2-junction-14.0-8.0-0.5-0.0.sc`

A 14 x 8 box standing out of the top of a ball of radius 10, turned 0° about the upright axis. A 2.2 mm round goes on the edge loop where the box meets the ball.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 1: e57: NURBS geometry is not intersected yet (after a foot: operand 0: e5: a piece the imprint needs is missing)
```

**What caused it.** The box is long and thin and stands only 0.5 mm above the ball, so the rounds at neighbouring corners of the loop reach each other and must be trimmed against one another. One of the pieces is a free-form surface, and the search for where it crosses its neighbour did not find every piece of the trim line.

**Why this verdict**

- scx builds the same design at fillet = 2.19375 and at 2.20625; it refuses from 2.2 to 2.2.
- The same solid builds when the box is turned to another angle on the ball (for example 30°; 1 working angle found), always with volume 4389.4661 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 1.6e-05% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only -0.1% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

### sphere-box-fillet-2.4-junction-14.0-8.0-0.5-30.0.sc

**Not built yet** (proven) · file `gaps/sphere-box-fillet-2.4-junction-14.0-8.0-0.5-30.0.sc`

A 14 x 8 box standing out of the top of a ball of radius 10, turned 30° about the upright axis. A 2.4 mm round goes on the edge loop where the box meets the ball.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_crease): chain 0's crease trim: the Boolean does not finish: operand 1: e24: NURBS geometry is not intersected yet (curve search)
```

**What caused it.** The box is long and thin and stands only 0.5 mm above the ball, so the rounds at neighbouring corners of the loop reach each other and must be trimmed against one another. One of the pieces is a free-form surface, and the search for where it crosses its neighbour did not find every piece of the trim line.

**Why this verdict**

- scx builds the same design at fillet = 2.39375 and at 2.40625; it refuses from 2.4 to 2.4.
- The same solid builds when the box is turned to another angle on the ball (for example 0°; 1 working angle found), always with volume 4391.2790 mm³. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 3.3e-07% of the change across it), so the shape passes smoothly through the refused range.
- Changing the refused feature's size by only +0.001% or +0.1% or -0.001% makes it build. A real limit does not behave like that.

**The message itself:** honest: it says scx cannot build this.

## Overlapping rounds between two working sizes

### sphere-box-fillet-3.5-round-6.0-4.0.sc

**Wrong refusal** (strong) · file `gaps/sphere-box-fillet-3.5-round-6.0-4.0.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 0° about the upright axis. A 3.5 mm round goes on the box's four upright edges.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow; the largest radius that fits is 3 mm
```

**What caused it.** The box is only 4 mm wide, so rounds of more than 2 mm on its upright edges overlap. scx allows this: the overlapping rounds meet in a sharp upright line. That works at 2.5, 3 and 4 mm. Between 3 mm (half of the box's 6 mm side) and 4 mm the arrangement of the rounds changes again, and there scx stops and calls 3 mm the largest size that fits. That claim is false, because it builds 4 mm itself.

**Why this verdict**

- The volume by scx's own rule (four rounds cutting each other) is 4247.77, 4240.59 and 4225.43 mm³ at 2.5, 3 and 4 mm, exactly what scx builds. At 3.5 mm the same rule gives 4232.98 mm³.
- Caution: many CAD systems would refuse everything over half the box's width (2 mm). By that stricter rule 3.5 mm is a fair refusal, but then so are 3 and 4 mm.
- scx builds the same design at fillet = 3 and at 4; it refuses from 3.00625 to 3.99375.
- The message says 3 mm is the largest that fits. That is wrong: 4 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

### sphere-box-fillet-3.5-vertical-45.0.sc

**Wrong refusal** (strong) · file `gaps/sphere-box-fillet-3.5-vertical-45.0.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 45° about the upright axis. A 3.5 mm round goes on the box's four upright edges.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow; the largest radius that fits is 3 mm
```

**What caused it.** The box is only 4 mm wide, so rounds of more than 2 mm on its upright edges overlap. scx allows this: the overlapping rounds meet in a sharp upright line. That works at 2.5, 3 and 4 mm. Between 3 mm (half of the box's 6 mm side) and 4 mm the arrangement of the rounds changes again, and there scx stops and calls 3 mm the largest size that fits. That claim is false, because it builds 4 mm itself.

**Why this verdict**

- The volume by scx's own rule (four rounds cutting each other) is 4247.77, 4240.59 and 4225.43 mm³ at 2.5, 3 and 4 mm, exactly what scx builds. At 3.5 mm the same rule gives 4232.98 mm³.
- Caution: many CAD systems would refuse everything over half the box's width (2 mm). By that stricter rule 3.5 mm is a fair refusal, but then so are 3 and 4 mm.
- scx builds the same design at fillet = 3 and at 4; it refuses from 3.00625 to 3.99375.
- The message says 3 mm is the largest that fits. That is wrong: 4 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

### sphere-box-fillet-3.5-vertical-329.03624346792645.sc

**Wrong refusal** (strong) · file `gaps/sphere-box-fillet-3.5-vertical-329.03624346792645.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 329.036° about the upright axis. A 3.5 mm round goes on the box's four upright edges.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow; the largest radius that fits is 3 mm
```

**What caused it.** The box is only 4 mm wide, so rounds of more than 2 mm on its upright edges overlap. scx allows this: the overlapping rounds meet in a sharp upright line. That works at 2.5, 3 and 4 mm. Between 3 mm (half of the box's 6 mm side) and 4 mm the arrangement of the rounds changes again, and there scx stops and calls 3 mm the largest size that fits. That claim is false, because it builds 4 mm itself.

**Why this verdict**

- The volume by scx's own rule (four rounds cutting each other) is 4247.77, 4240.59 and 4225.43 mm³ at 2.5, 3 and 4 mm, exactly what scx builds. At 3.5 mm the same rule gives 4232.98 mm³.
- Caution: many CAD systems would refuse everything over half the box's width (2 mm). By that stricter rule 3.5 mm is a fair refusal, but then so are 3 and 4 mm.
- scx builds the same design at fillet = 3 and at 4; it refuses from 3.00625 to 3.99375.
- The message says 3 mm is the largest that fits. That is wrong: 4 mm builds.

**The message itself:** misleading: larger sizes than it names do build.

### sphere-box-fillet-3.5-vertical-30.0.sc

**Wrong refusal** (strong) · file `gaps/sphere-box-fillet-3.5-vertical-30.0.sc`

A 6 x 4 box standing out of the top of a ball of radius 10, turned 30° about the upright axis. A 3.5 mm round goes on the box's four upright edges.

**Message**

```text
too large: the fillet is larger than the faces beside its edges allow; the largest radius that fits is 3 mm
```

**What caused it.** The box is only 4 mm wide, so rounds of more than 2 mm on its upright edges overlap. scx allows this: the overlapping rounds meet in a sharp upright line. That works at 2.5, 3 and 4 mm. Between 3 mm (half of the box's 6 mm side) and 4 mm the arrangement of the rounds changes again, and there scx stops and calls 3 mm the largest size that fits. That claim is false, because it builds 4 mm itself.

**Why this verdict**

- The volume by scx's own rule (four rounds cutting each other) is 4247.77, 4240.59 and 4225.43 mm³ at 2.5, 3 and 4 mm, exactly what scx builds. At 3.5 mm the same rule gives 4232.98 mm³.
- Caution: many CAD systems would refuse everything over half the box's width (2 mm). By that stricter rule 3.5 mm is a fair refusal, but then so are 3 and 4 mm.
- scx builds the same design at fillet = 3 and at 4; it refuses from 3.00625 to 3.99375.
- The message says 3 mm is the largest that fits. That is wrong: 4 mm builds.

**The message itself:** misleading: larger sizes than it names do build.
