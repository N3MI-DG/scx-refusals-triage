# Groove around a trimmed cube

1 refused files: 1 not built yet. What the verdicts mean is explained in [TRIAGE.md](../TRIAGE.md).

| Root cause | Files |
|---|---|
| Mitre of two chamfers on the groove: Near tangency, reported as a false size limit. | 1 |

## Mitre of two chamfers on the groove

### torus-groove-rim-s-1.4-chamfer-both-10.5.sc

**Not built yet** (strong) · file `gaps/torus-groove-rim-s-1.4-chamfer-both-10.5.sc`

A 20 mm cube trimmed to a cylinder of radius 10.5, with a round groove around its waist. Both rims of the groove get a 1.4 mm chamfer.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_mitre): the mitre of two nets at the vertex is not traced: a tangential contact at (-2.0379419800569174, 9.012748909346406, 4.169409267009767) is not traced); the largest distance that fits is 1.378 mm
```

**What caused it.** Each rim is a chain of arcs on the flat faces and on the cylinder. Where two arcs meet, their chamfers must be cut against each other. Near (-2.04, 9.01, 4.17) the two chamfer faces are almost tangent, so in a tiny spot scx cannot decide how the line between them runs. It then calls the size too large and names 1.378 mm as the largest that fits, which is false: it builds 1.45 mm itself.

**Why this verdict**

- OpenCascade also builds the 1.4 mm chamfer. Its volume differs by 10% of the material removed, because the two kernels measure this chamfer differently, so it only shows that the body exists.
- scx builds the same design at s = 1.375 and at 1.45; it refuses from 1.38125 to 1.44375.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00031% of the change across it), so the shape passes smoothly through the refused range.
- The message says 1.378 mm is the largest that fits. That is wrong: 1.45 mm builds.

**The message itself:** misleading: larger sizes than it names do build.
