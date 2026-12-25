# Post cut across by a cylinder

93 refused files: 62 wrong refusal, 31 not built yet. What the verdicts mean is explained in [TRIAGE.md](../TRIAGE.md).

| Root cause | Files |
|---|---|
| The post's seam runs under the blend: A blend crosses the line where a round post's surface closes on itself, and scx does not split or move that line correctly. | 54 |
| The post's seam ends beside a corner: The seam splits off a tiny piece of edge next to a corner, and scx mistakes the seam point for a corner of its own. | 38 |
| Two end points coincide at one cutter size: A short closing edge finds neither contact line at one exact proportion. | 1 |

## The post's seam runs under the blend

### post-cross-cut-seam-r-0.7-ring-chamfer-55.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-0.7-ring-chamfer-55.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.7 mm chamfer. The cut is turned 55.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.17868193160238, y: 5.7540561226176425, z: 18.350218753610243 }, depth: Bracket { lower: 0.44235084939790503, upper: 1.6497812463897976 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931578446, y: 5.754056122603947, z: 11.64978124634057 }, depth: Bracket { lower: 0.4530676433798385, upper: 8.350218753658831 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.350), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.44 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 0.16875 and at 1.31875; it refuses from 0.175 to 1.3125.
- The same solid builds when the cut is turned to another angle about the post (for example 54.87°; 19 working angles found), always with volume 4294.0458 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0014% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 14% of the material removed, so I only count it as weak support.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-0.9-ring-chamfer-232.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-0.9-ring-chamfer-232.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.9 mm chamfer. The cut is turned 232.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931606373, y: 5.754056122620402, z: 11.485598318275231 }, depth: Bracket { lower: 0.46884131686437835, upper: 8.514401681724403 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931606462, y: 5.754056122620511, z: 18.514401681726255 }, depth: Bracket { lower: 0.4593086504725754, upper: 1.4855983182737529 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 11.486), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.47 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 0.3375 and at 1.45; it refuses from 0.34375 to 1.44375.
- The same solid builds when the cut is turned to another angle about the post (for example 236.87°; 17 working angles found), always with volume 4284.0840 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.011% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 12% of the material removed, so I only count it as weak support.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-1-ring-chamfer-57.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-1-ring-chamfer-57.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1 mm chamfer. The cut is turned 57.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931584528, y: 5.754056122605094, z: 18.371067386036973 }, depth: Bracket { lower: 0.44631096634439554, upper: 1.6289326139630458 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931589036, y: 5.7540561226097084, z: 11.628932613983991 }, depth: Bracket { lower: 0.456851423222942, upper: 8.371067386015588 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.371), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.45 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 0.49375 and at 1.58125; it refuses from 0.5 to 1.575.
- The same solid builds when the cut is turned to another angle about the post (for example 54.87°; 17 working angles found), always with volume 4278.1123 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0011% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 12% of the material removed, so I only count it as weak support.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-1.3-ring-chamfer-229.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-1.3-ring-chamfer-229.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.3 mm chamfer. The cut is turned 229.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931582295, y: 5.754056122603355, z: 11.544051688175589 }, depth: Bracket { lower: 0.4668213588794569, upper: 8.455948311824363 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.17868193161125, y: 5.754056122623865, z: 18.45594831174801 }, depth: Bracket { lower: 0.4567846989479895, upper: 1.5440516882520126 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 11.544), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.47 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 0.8 and at 1.825; it refuses from 0.80625 to 1.81875.
- The same solid builds when the cut is turned to another angle about the post (for example 224.87°; 15 working angles found), always with volume 4256.0778 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.01% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 10% of the material removed, so I only count it as weak support.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-1.3-ring-chamfer-59.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-1.3-ring-chamfer-59.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.3 mm chamfer. The cut is turned 59.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931609862, y: 5.754056122622922, z: 18.4577914133708 }, depth: Bracket { lower: 0.4569561543511752, upper: 1.5422085866292232 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931580481, y: 5.75405612260251, z: 11.542208586552803 }, depth: Bracket { lower: 0.46698307673462847, upper: 8.457791413447147 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.458), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.46 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 0.8 and at 1.825; it refuses from 0.80625 to 1.81875.
- The same solid builds when the cut is turned to another angle about the post (for example 63.87°; 15 working angles found), always with volume 4256.0778 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.01% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 10% of the material removed, so I only count it as weak support.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-1.6-ring-chamfer-61.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-1.6-ring-chamfer-61.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.6 mm chamfer. The cut is turned 61.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931609018, y: 5.7540561226223215, z: 18.61168434689044 }, depth: Bracket { lower: 0.5720676505990525, upper: 1.3883156531095409 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931614417, y: 5.754056122626155, z: 11.388315653122898 }, depth: Bracket { lower: 0.4819494091872619, upper: 8.611684346876634 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.612), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.57 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 1.08125 and at 2.05625; it refuses from 1.0875 to 2.05.
- The same solid builds when the cut is turned to another angle about the post (for example 57.87°; 12 working angles found), always with volume 4227.5163 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00086% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 7% of the material removed, so I only count it as weak support.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-1.7-ring-chamfer-226.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-1.7-ring-chamfer-226.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.7 mm chamfer. The cut is turned 226.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931617746, y: 5.754056122628343, z: 11.472017697882464 }, depth: Bracket { lower: 0.47653472280842946, upper: 8.52798230211697 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931617412, y: 5.754056122628209, z: 18.52798230211907 }, depth: Bracket { lower: 0.46682538728924994, upper: 1.4720176978809234 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 11.472), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.48 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 1.21875 and at 2.16875; it refuses from 1.225 to 2.1625.
- The same solid builds when the cut is turned to another angle about the post (for example 220.87°; 10 working angles found), always with volume 4216.4511 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0019% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 6% of the material removed, so I only count it as weak support.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-1.4-ring-round-59.87-blend-seam-crossed.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-r-1.4-ring-round-59.87-blend-seam-crossed.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm round. The cut is turned 59.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_seam_crossed): the round's trim crosses a cylinder's seam with no vertex there, at (8.17868202396796, 5.754056187600819, 11.203462763361053)
```

**What caused it.** The round's contact line on the post's wall crosses the seam at (8.179, 5.754, 11.203), which is 35.13° round the post. A face cannot run across its surface's seam without a corner point there, and at that place the face has none. scx normally avoids this by turning the seam out of the way first, but the four slots cut the seam into pieces that are held by their own edges, so it cannot be turned.

**Why this verdict**

- scx builds the same design at r = 1.28125 and at 2.975; it refuses from 1.2875 to 2.96875.
- The same solid builds when the cut is turned to another angle about the post (for example 64.25°; 73 working angles found), always with volume 4271.0282 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0016% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-r-1.5-ring-round-61.87-blend-seam-crossed.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-r-1.5-ring-round-61.87-blend-seam-crossed.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.5 mm round. The cut is turned 61.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_seam_crossed): the round's trim crosses a cylinder's seam with no vertex there, at (8.178682227899804, 5.7540563310756845, 11.764956868681786)
```

**What caused it.** The round's contact line on the post's wall crosses the seam at (8.179, 5.754, 11.765), which is 35.13° round the post. A face cannot run across its surface's seam without a corner point there, and at that place the face has none. scx normally avoids this by turning the seam out of the way first, but the four slots cut the seam into pieces that are held by their own edges, so it cannot be turned.

**Why this verdict**

- scx builds the same design at r = 1.28125 and at 2.975; it refuses from 1.2875 to 2.96875.
- The same solid builds when the cut is turned to another angle about the post (for example 65.87°; 13 working angles found), always with volume 4265.6977 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0016% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4265.7204 mm³ against 4265.8050 mm³ expected.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-r-1.6-ring-round-55.87-body-ody.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-1.6-ring-round-55.87-body-ody.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.6 mm round. The cut is turned 55.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 7.575303216185562, y: 6.527999784226961, z: 18.774230629829596 }, depth: Bracket { lower: 0.5179203297773805, upper: 1.225769370170412 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 7.575303216195269, y: 6.52799978423562, z: 11.225769370197604 }, depth: Bracket { lower: 0.6644392655822107, upper: 8.774230629802224 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the round, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (7.575, 6.528, 18.774), which is 40.75° round the post, close to the seam (5.6° away). The round's contact line passes over that line, but the line was left at its full length (they overlap by 0.52 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 1.28125 and at 2.975; it refuses from 1.2875 to 2.96875.
- The same solid builds when the cut is turned to another angle about the post (for example 54.87°; 13 working angles found), always with volume 4260.0322 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0016% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4259.7555 mm³ against 4260.2147 mm³ expected.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-2.1-ring-round-57.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-2.1-ring-round-57.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.1 mm round. The cut is turned 57.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The round's contact line crosses the post's seam at 35.13°, and the seam's line has to be cut back to where the round now begins. The slots break the seam into pieces, and the piece scx tries to shorten does not reach the end of the contact line, so the trim fails.

**Why this verdict**

- scx builds the same design at r = 1.28125 and at 2.975; it refuses from 1.2875 to 2.96875.
- The same solid builds when the cut is turned to another angle about the post (for example 54.87°; 10 working angles found), always with volume 4226.5375 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0016% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4225.9554 mm³ against 4226.9990 mm³ expected.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-r-2.1-ring-round-55.87-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-2.1-ring-round-55.87-blend-trim.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.1 mm round. The cut is turned 55.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The round's contact line crosses the post's seam at 35.13°, and the seam's line has to be cut back to where the round now begins. The slots break the seam into pieces, and the piece scx tries to shorten does not reach the end of the contact line, so the trim fails.

**Why this verdict**

- scx builds the same design at r = 1.28125 and at 2.975; it refuses from 1.2875 to 2.96875.
- The same solid builds when the cut is turned to another angle about the post (for example 54.87°; 10 working angles found), always with volume 4226.5375 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0016% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4225.9693 mm³ against 4226.9990 mm³ expected.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-r-2.2-ring-round-59.87-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-2.2-ring-round-59.87-blend-trim.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.2 mm round. The cut is turned 59.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The round's contact line crosses the post's seam at 35.13°, and the seam's line has to be cut back to where the round now begins. The slots break the seam into pieces, and the piece scx tries to shorten does not reach the end of the contact line, so the trim fails.

**Why this verdict**

- scx builds the same design at r = 1.28125 and at 2.975; it refuses from 1.2875 to 2.96875.
- The same solid builds when the cut is turned to another angle about the post (for example 54.87°; 10 working angles found), always with volume 4218.7572 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0016% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4218.1013 mm³ against 4219.2177 mm³ expected.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-r-2.3-ring-round-61.87-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-2.3-ring-round-61.87-blend-trim.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.3 mm round. The cut is turned 61.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The round's contact line crosses the post's seam at 35.13°, and the seam's line has to be cut back to where the round now begins. The slots break the seam into pieces, and the piece scx tries to shorten does not reach the end of the contact line, so the trim fails.

**Why this verdict**

- scx builds the same design at r = 1.28125 and at 2.975; it refuses from 1.2875 to 2.96875.
- The same solid builds when the cut is turned to another angle about the post (for example 66.87°; 10 working angles found), always with volume 4210.5931 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0016% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4209.8610 mm³ against 4211.0287 mm³ expected.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-r-1.7-ring-round-63.87-blend-seam-crossed.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-r-1.7-ring-round-63.87-blend-seam-crossed.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.7 mm round. The cut is turned 63.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_seam_crossed): the round's trim crosses a cylinder's seam with no vertex there, at (8.178682076196917, 5.7540562243461455, 11.959876951369225)
```

**What caused it.** The round's contact line on the post's wall crosses the seam at (8.179, 5.754, 11.960), which is 35.13° round the post. A face cannot run across its surface's seam without a corner point there, and at that place the face has none. scx normally avoids this by turning the seam out of the way first, but the four slots cut the seam into pieces that are held by their own edges, so it cannot be turned.

**Why this verdict**

- scx builds the same design at r = 1.35 and at 2.975; it refuses from 1.35625 to 2.96875.
- The same solid builds when the cut is turned to another angle about the post (for example 66.87°; 12 working angles found), always with volume 4254.0290 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.012% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4254.0912 mm³ against 4254.2504 mm³ expected.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-r-1.8-ring-chamfer-63.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-1.8-ring-chamfer-63.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.8 mm chamfer. The cut is turned 63.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931582492, y: 5.754056122603652, z: 18.456227993529126 }, depth: Bracket { lower: 0.46152621293205826, upper: 1.5437720064708895 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931609706, y: 5.754056122622769, z: 11.543772006544565 }, depth: Bracket { lower: 0.4717266618953526, upper: 8.456227993454986 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.456), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.46 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 1.35 and at 2.275; it refuses from 1.35625 to 2.26875.
- The same solid builds when the cut is turned to another angle about the post (for example 68.87°; 9 working angles found), always with volume 4204.5729 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.009% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 6% of the material removed, so I only count it as weak support.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-2.5-ring-round-63.87-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-2.5-ring-round-63.87-blend-trim.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.5 mm round. The cut is turned 63.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The round's contact line crosses the post's seam at 35.13°, and the seam's line has to be cut back to where the round now begins. The slots break the seam into pieces, and the piece scx tries to shorten does not reach the end of the contact line, so the trim fails.

**Why this verdict**

- scx builds the same design at r = 1.35 and at 2.975; it refuses from 1.35625 to 2.96875.
- The same solid builds when the cut is turned to another angle about the post (for example 66.87°; 10 working angles found), always with volume 4193.0574 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.012% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4192.1487 mm³ against 4193.2427 mm³ expected.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-r-1.8-ring-round-64.87-blend-seam-crossed.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-r-1.8-ring-round-64.87-blend-seam-crossed.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.8 mm round. The cut is turned 64.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_seam_crossed): the round's trim crosses a cylinder's seam with no vertex there, at (8.1786820742483, 5.754056222975212, 12.043571879374337)
```

**What caused it.** The round's contact line on the post's wall crosses the seam at (8.179, 5.754, 12.044), which is 35.13° round the post. A face cannot run across its surface's seam without a corner point there, and at that place the face has none. scx normally avoids this by turning the seam out of the way first, but the four slots cut the seam into pieces that are held by their own edges, so it cannot be turned.

**Why this verdict**

- scx builds the same design at r = 1.475 and at 2.975; it refuses from 1.48125 to 2.96875.
- The same solid builds when the cut is turned to another angle about the post (for example 66.87°; 12 working angles found), always with volume 4247.6839 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0063% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4247.7655 mm³ against 4247.8619 mm³ expected.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-r-1.9-ring-chamfer-64.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-1.9-ring-chamfer-64.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.9 mm chamfer. The cut is turned 64.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.17868193160626, y: 5.754056122620373, z: 18.392171740261553 }, depth: Bracket { lower: 0.4566911193185081, upper: 1.6078282597384803 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931579693, y: 5.754056122601897, z: 11.60782825966401 }, depth: Bracket { lower: 0.46733141441861603, upper: 8.392171740335966 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.392), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.46 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 1.475 and at 2.38125; it refuses from 1.48125 to 2.375.
- The same solid builds when the cut is turned to another angle about the post (for example 68.87°; 10 working angles found), always with volume 4191.8535 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0039% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 5% of the material removed, so I only count it as weak support.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-1.9-ring-chamfer-224.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-1.9-ring-chamfer-224.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.9 mm chamfer. The cut is turned 224.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931580211, y: 5.754056122601932, z: 11.609661660154725 }, depth: Bracket { lower: 0.467165434985542, upper: 8.390338339845266 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931609887, y: 5.75405612262292, z: 18.390338339761033 }, depth: Bracket { lower: 0.45651554735575384, upper: 1.6096616602389997 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 11.610), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.47 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 1.475 and at 2.38125; it refuses from 1.48125 to 2.375.
- The same solid builds when the cut is turned to another angle about the post (for example 220.87°; 10 working angles found), always with volume 4191.8535 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0039% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 5% of the material removed, so I only count it as weak support.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-2.5-ring-round-64.87-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-2.5-ring-round-64.87-blend-trim.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.5 mm round. The cut is turned 64.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The round's contact line crosses the post's seam at 35.13°, and the seam's line has to be cut back to where the round now begins. The slots break the seam into pieces, and the piece scx tries to shorten does not reach the end of the contact line, so the trim fails.

**Why this verdict**

- scx builds the same design at r = 1.475 and at 2.975; it refuses from 1.48125 to 2.96875.
- The same solid builds when the cut is turned to another angle about the post (for example 66.87°; 10 working angles found), always with volume 4193.0574 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0063% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4192.1466 mm³ against 4193.2901 mm³ expected.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-r-1.8-ring-chamfer-55.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-1.8-ring-chamfer-55.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.8 mm chamfer. The cut is turned 55.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 7.57530321619081, y: 6.527999784231413, z: 19.407984556601484 }, depth: Bracket { lower: 0.273277683400865, upper: 0.5920154433984525 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 7.57530321621722, y: 6.5279997842543125, z: 10.592015443458251 }, depth: Bracket { lower: 0.7974198020095032, upper: 9.407984556541642 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (7.575, 6.528, 19.408), which is 40.75° round the post, close to the seam (5.6° away). The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.27 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 1.5125 and at 2.0125; it refuses from 1.51875 to 2.00625.
- The same solid builds when the cut is turned to another angle about the post (for example 54.87°; 9 working angles found), always with volume 4204.5729 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0019% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-1.9-ring-round-65.87-blend-seam-crossed.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-r-1.9-ring-round-65.87-blend-seam-crossed.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.9 mm round. The cut is turned 65.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_seam_crossed): the round's trim crosses a cylinder's seam with no vertex there, at (8.178682251663016, 5.754056347794129, 12.116169401021867)
```

**What caused it.** The round's contact line on the post's wall crosses the seam at (8.179, 5.754, 12.116), which is 35.13° round the post. A face cannot run across its surface's seam without a corner point there, and at that place the face has none. scx normally avoids this by turning the seam out of the way first, but the four slots cut the seam into pieces that are held by their own edges, so it cannot be turned.

**Why this verdict**

- scx builds the same design at r = 1.6 and at 2.975; it refuses from 1.60625 to 2.96875.
- The same solid builds when the cut is turned to another angle about the post (for example 66.87°; 12 working angles found), always with volume 4240.9917 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.01% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4241.1299 mm³ against 4241.0967 mm³ expected.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-r-2-ring-chamfer-65.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-2-ring-chamfer-65.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm chamfer. The cut is turned 65.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(28), b: EdgeId(98), witness: Point3 { x: 8.17868193158163, y: 5.754056122603047, z: 18.338656814185697 }, depth: Bracket { lower: 0.45270712666733826, upper: 1.6613431858143184 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(28), b: EdgeId(98), witness: Point3 { x: 8.178681931624467, y: 5.7540561226331715, z: 11.661343185940101 }, depth: Bracket { lower: 0.46373520218854636, upper: 8.338656814059135 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.339), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.45 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 1.6 and at 2.48125; it refuses from 1.60625 to 2.475.
- The same solid builds when the cut is turned to another angle about the post (for example 69.375°; 69 working angles found), always with volume 4178.2620 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0098% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 4% of the material removed, so I only count it as weak support.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-2-ring-chamfer-223.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-2-ring-chamfer-223.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm chamfer. The cut is turned 223.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931623466, y: 5.7540561226325, z: 11.66319632805909 }, depth: Bracket { lower: 0.4635592170782964, upper: 8.336803671940165 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931620488, y: 5.754056122630388, z: 18.336803671950765 }, depth: Bracket { lower: 0.45252208771224284, upper: 1.663196328049293 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 11.663), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.46 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 1.6 and at 2.48125; it refuses from 1.60625 to 2.475.
- The same solid builds when the cut is turned to another angle about the post (for example 220.375°; 69 working angles found), always with volume 4178.2620 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0098% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade also builds a valid body, but its volume differs by 4% of the material removed, so I only count it as weak support.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-2.6-ring-round-65.87-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-2.6-ring-round-65.87-blend-trim.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.6 mm round. The cut is turned 65.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The round's contact line crosses the post's seam at 35.13°, and the seam's line has to be cut back to where the round now begins. The slots break the seam into pieces, and the piece scx tries to shorten does not reach the end of the contact line, so the trim fails.

**Why this verdict**

- scx builds the same design at r = 1.6 and at 2.975; it refuses from 1.60625 to 2.96875.
- The same solid builds when the cut is turned to another angle about the post (for example 66.87°; 10 working angles found), always with volume 4183.6521 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.01% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4182.6529 mm³ against 4183.6297 mm³ expected.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-r-2.2-ring-chamfer-66.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-2.2-ring-chamfer-66.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.2 mm chamfer. The cut is turned 66.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(24), b: EdgeId(94), witness: Point3 { x: 8.178681931615447, y: 5.754056122626848, z: 18.712396522363257 }, depth: Bracket { lower: 0.5496130706577264, upper: 1.2876034776366767 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(24), b: EdgeId(94), witness: Point3 { x: 8.178681931606487, y: 5.754056122620624, z: 11.287603477615068 }, depth: Bracket { lower: 0.6735165268201421, upper: 8.71239652238457 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.712), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.55 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 1.71875 and at 2.58125; it refuses from 1.725 to 2.575.
- The same solid builds when the cut is turned to another angle about the post (for example 61.87°; 11 working angles found), always with volume 4148.3225 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0011% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4145.5061 mm³ against 4148.4224 mm³ expected.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-1.9-ring-chamfer-57.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-1.9-ring-chamfer-57.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.9 mm chamfer. The cut is turned 57.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 7.886492199148874, y: 6.148434011473246, z: 19.953459515049932 }, depth: Bracket { lower: 0.023049651458383075, upper: 0.046540484950099915 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 7.886492199126601, y: 6.148434011452726, z: 10.046540484893912 }, depth: Bracket { lower: 0.8607517470106204, upper: 9.046540484893907 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (7.886, 6.148, 19.953), which is 37.94° round the post, close to the seam (2.8° away). The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.02 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 1.8625 and at 1.91875; it refuses from 1.86875 to 1.9125.
- The same solid builds when the cut is turned to another angle about the post (for example 59.87°; 10 working angles found), always with volume 4191.8535 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.00018% of the change across it), so the shape passes smoothly through the refused range.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-2.4-ring-chamfer-68.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-2.4-ring-chamfer-68.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.4 mm chamfer. The cut is turned 68.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(24), b: EdgeId(94), witness: Point3 { x: 8.17868193160226, y: 5.754056122617555, z: 18.68962922130953 }, depth: Bracket { lower: 0.5636496185948804, upper: 1.3103707786904344 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(24), b: EdgeId(94), witness: Point3 { x: 8.178681931581462, y: 5.7540561226030995, z: 11.310370778639882 }, depth: Bracket { lower: 0.6789175593936304, upper: 8.689629221360072 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.690), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.56 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 1.94375 and at 2.775; it refuses from 1.95 to 2.76875.
- The same solid builds when the cut is turned to another angle about the post (for example 64.87°; 14 working angles found), always with volume 4114.4375 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0093% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4115.1061 mm³ against 4114.5387 mm³ expected.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-r-2.4-ring-chamfer-220.87.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-r-2.4-ring-chamfer-220.87.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.4 mm chamfer. The cut is turned 220.87° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.17868193158118, y: 5.754056122602515, z: 11.311987956377099 }, depth: Bracket { lower: 0.6787034517417384, upper: 8.688012043622855 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931598511, y: 5.7540561226149345, z: 18.688012043580564 }, depth: Bracket { lower: 0.5642276184221399, upper: 1.3119879564194052 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 11.312), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.68 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at r = 1.94375 and at 2.775; it refuses from 1.95 to 2.76875.
- The same solid builds when the cut is turned to another angle about the post (for example 224.87°; 14 working angles found), always with volume 4114.4375 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 0.0093% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 4115.1063 mm³ against 4114.5387 mm³ expected.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-57-chamfer-0.5.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-57-chamfer-0.5.sc`

A post of radius 10 and height 20 with a plain wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm chamfer. The cut is turned 57° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.178681814998846, y: 5.754056288331608, z: 16.7522321900372 }, depth: Bracket { lower: 0.11765212097259634, upper: 3.247767820819379 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.178681342070451, y: 5.754056960546646, z: 13.247777264696214 }, depth: Bracket { lower: 0.1185519380498669, upper: 6.752222489993101 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 16.752), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.12 mm or more). scx turns the seam out of the way for a round on this plain post, but not for a chamfer.

**Why this verdict**

- scx builds the same design at seam = 54.75 and at 57.9375; it refuses from 54.9375 to 57.75.
- The same solid builds when the cut is turned to another angle about the post (for example 57.938°; 126 working angles found), always with volume 4372.0120 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-57-chamfer-1.0.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-57-chamfer-1.0.sc`

A post of radius 10 and height 20 with a plain wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1 mm chamfer. The cut is turned 57° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.17868193158389, y: 5.754056122604627, z: 18.76887357888775 }, depth: Bracket { lower: 0.5135080012189229, upper: 1.2311264211122548 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.17868193158045, y: 5.7540561226025195, z: 11.231126421104216 }, depth: Bracket { lower: 0.6434375325097251, upper: 8.76887357889573 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.769), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.51 mm or more). scx turns the seam out of the way for a round on this plain post, but not for a chamfer.

**Why this verdict**

- scx builds the same design at seam = 54.75 and at 61.3125; it refuses from 54.9375 to 61.125.
- The same solid builds when the cut is turned to another angle about the post (for example 54.75°; 123 working angles found), always with volume 4348.6895 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-55-ring-round-1.4-body-ody.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-55-ring-round-1.4-body-ody.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm round. The cut is turned 55° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 7.575303216186409, y: 6.527999784227751, z: 18.460548877864532 }, depth: Bracket { lower: 0.45878012540089363, upper: 1.539451122135483 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 7.575303216211246, y: 6.527999784249326, z: 11.539451122208078 }, depth: Bracket { lower: 0.4685945406833667, upper: 8.460548877791439 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the round, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (7.575, 6.528, 18.461), which is 40.75° round the post, close to the seam (5.6° away). The round's contact line passes over that line, but the line was left at its full length (they overlap by 0.46 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at seam = 54.8125 and at 64.25; it refuses from 54.875 to 64.1875.
- The same solid builds when the cut is turned to another angle about the post (for example 54.87°; 73 working angles found), always with volume 4271.0282 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-55-ring-chamfer-1.4.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-55-ring-chamfer-1.4.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm chamfer. The cut is turned 55° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 7.575303216186407, y: 6.527999784227754, z: 18.46054887786448 }, depth: Bracket { lower: 0.45804264590081006, upper: 1.5394511221355398 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 7.575303216211311, y: 6.527999784249251, z: 11.53945112220749 }, depth: Bracket { lower: 0.46805261193939224, upper: 8.460548877792084 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (7.575, 6.528, 18.461), which is 40.75° round the post, close to the seam (5.6° away). The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.46 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at seam = 54.8125 and at 55.25; it refuses from 54.875 to 55.1875.
- The same solid builds when the cut is turned to another angle about the post (for example 54.87°; 75 working angles found), always with volume 4247.3074 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-56-ring-chamfer-0.5.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-56-ring-chamfer-0.5.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm chamfer. The cut is turned 56° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931582258, y: 5.754056122603676, z: 17.54451040454478 }, depth: Bracket { lower: 0.24222110529479243, upper: 2.4554895954552816 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681926338122, y: 5.754056130105708, z: 12.455489667341796 }, depth: Bracket { lower: 0.24215799383559122, upper: 7.544510330462703 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 17.545), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.24 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at seam = 54.8125 and at 57.9375; it refuses from 54.875 to 57.875.
- The same solid builds when the cut is turned to another angle about the post (for example 54.87°; 92 working angles found), always with volume 4301.4348 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-57-ring-round-1.4-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-57-ring-round-1.4-blend-trim.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm round. The cut is turned 57° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The round's contact line crosses the post's seam at 35.13°, and the seam's line has to be cut back to where the round now begins. The slots break the seam into pieces, and the piece scx tries to shorten does not reach the end of the contact line, so the trim fails.

**Why this verdict**

- scx builds the same design at seam = 54.8125 and at 64.25; it refuses from 54.875 to 64.1875.
- The same solid builds when the cut is turned to another angle about the post (for example 54.87°; 73 working angles found), always with volume 4271.0282 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-seam-60-ring-round-2.0-blend-trim.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-60-ring-round-2.0-blend-trim.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm round. The cut is turned 60° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The round's contact line crosses the post's seam at 35.13°, and the seam's line has to be cut back to where the round now begins. The slots break the seam into pieces, and the piece scx tries to shorten does not reach the end of the contact line, so the trim fails.

**Why this verdict**

- scx builds the same design at seam = 54.8125 and at 66.375; it refuses from 54.875 to 66.3125.
- The same solid builds when the cut is turned to another angle about the post (for example 54.87°; 67 working angles found), always with volume 4233.9457 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-seam-61-ring-round-2.8.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-61-ring-round-2.8.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.8 mm round. The cut is turned 61° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_trim): the edge at the vertex cannot be trimmed back to a rail's end
```

**What caused it.** The round's contact line crosses the post's seam at 35.13°, and the seam's line has to be cut back to where the round now begins. The slots break the seam into pieces, and the piece scx tries to shorten does not reach the end of the contact line, so the trim fails.

**Why this verdict**

- scx builds the same design at seam = 54.8125 and at 66.375; it refuses from 54.875 to 66.3125.
- The same solid builds when the cut is turned to another angle about the post (for example 66.375°; 64 working angles found), always with volume 4163.4635 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-seam-62-ring-round-1.4-blend-seam-crossed.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-62-ring-round-1.4-blend-seam-crossed.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm round. The cut is turned 62° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_seam_crossed): the round's trim crosses a cylinder's seam with no vertex there, at (8.17868196908627, 5.754056148989179, 12.265369597994713)
```

**What caused it.** The round's contact line on the post's wall crosses the seam at (8.179, 5.754, 12.265), which is 35.13° round the post. A face cannot run across its surface's seam without a corner point there, and at that place the face has none. scx normally avoids this by turning the seam out of the way first, but the four slots cut the seam into pieces that are held by their own edges, so it cannot be turned.

**Why this verdict**

- scx builds the same design at seam = 54.8125 and at 64.25; it refuses from 54.875 to 64.1875.
- The same solid builds when the cut is turned to another angle about the post (for example 64.25°; 73 working angles found), always with volume 4271.0282 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-65-ring-round-2.0-blend-seam-crossed.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-65-ring-round-2.0-blend-seam-crossed.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm round. The cut is turned 65° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_seam_crossed): the round's trim crosses a cylinder's seam with no vertex there, at (8.178682204028519, 5.754056314281202, 11.27371829461572)
```

**What caused it.** The round's contact line on the post's wall crosses the seam at (8.179, 5.754, 11.274), which is 35.13° round the post. A face cannot run across its surface's seam without a corner point there, and at that place the face has none. scx normally avoids this by turning the seam out of the way first, but the four slots cut the seam into pieces that are held by their own edges, so it cannot be turned.

**Why this verdict**

- scx builds the same design at seam = 54.8125 and at 66.375; it refuses from 54.875 to 66.3125.
- The same solid builds when the cut is turned to another angle about the post (for example 66.375°; 67 working angles found), always with volume 4233.9457 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-56-ring-chamfer-2.0.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-56-ring-chamfer-2.0.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm chamfer. The cut is turned 56° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 7.57530321619928, y: 6.527999784241767, z: 19.92956623026394 }, depth: Bracket { lower: 0.034887180314093665, upper: 0.07043376973621211 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 7.575303216213921, y: 6.527999784251515, z: 10.070433769754997 }, depth: Bracket { lower: 0.8627854141591669, upper: 9.070433769754862 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (7.575, 6.528, 19.930), which is 40.75° round the post, close to the seam (5.6° away). The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.03 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at seam = 55.75 and at 56.3125; it refuses from 55.8125 to 56.25.
- The same solid builds when the cut is turned to another angle about the post (for example 55.75°; 69 working angles found), always with volume 4178.2620 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-60-ring-chamfer-1.4.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-60-ring-chamfer-1.4.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm chamfer. The cut is turned 60° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931592983, y: 5.754056122611046, z: 18.741050601715777 }, depth: Bracket { lower: 0.525553270313077, upper: 1.2589493982842095 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.17868193161205, y: 5.754056122624471, z: 11.258949398336446 }, depth: Bracket { lower: 0.6471936950541575, upper: 8.741050601663181 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.741), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.53 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at seam = 56.5 and at 64.25; it refuses from 56.5625 to 64.1875.
- The same solid builds when the cut is turned to another angle about the post (for example 56.5°; 75 working angles found), always with volume 4247.3074 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-66-chamfer-2.0.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-66-chamfer-2.0.sc`

A post of radius 10 and height 20 with a plain wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm chamfer. The cut is turned 66° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.17868193158173, y: 5.75405612260312, z: 18.276530780153717 }, depth: Bracket { lower: 0.44632655208464783, upper: 1.7234692198463024 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.17868193162468, y: 5.75405612263424, z: 11.72346921998089 }, depth: Bracket { lower: 0.4576439115431463, upper: 8.276530780018119 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.277), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.45 mm or more). scx turns the seam out of the way for a round on this plain post, but not for a chamfer.

**Why this verdict**

- scx builds the same design at seam = 61.3125 and at 69.375; it refuses from 61.5 to 69.1875.
- The same solid builds when the cut is turned to another angle about the post (for example 69.375°; 126 working angles found), always with volume 4248.8391 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-65-ring-chamfer-2.0.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-65-ring-chamfer-2.0.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm chamfer. The cut is turned 65° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931586427, y: 5.754056122606407, z: 18.72628204184185 }, depth: Bracket { lower: 0.5398731763988537, upper: 1.2737179581581488 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(4), b: EdgeId(94), witness: Point3 { x: 8.178681931607688, y: 5.754056122621451, z: 11.273717958211321 }, depth: Bracket { lower: 0.6670784142336752, upper: 8.726282041788316 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.726), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.54 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at seam = 61.375 and at 69.375; it refuses from 61.4375 to 69.3125.
- The same solid builds when the cut is turned to another angle about the post (for example 61.375°; 69 working angles found), always with volume 4178.2620 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-73-ring-chamfer-2.8.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-73-ring-chamfer-2.8.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.8 mm chamfer. The cut is turned 73° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(24), b: EdgeId(94), witness: Point3 { x: 8.178681931581036, y: 5.754056122602652, z: 18.743931768934395 }, depth: Bracket { lower: 0.5590684062284141, upper: 1.25606823106562 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(24), b: EdgeId(94), witness: Point3 { x: 8.1786819315823, y: 5.7540561226036075, z: 11.256068231069388 }, depth: Bracket { lower: 0.7201450545984035, upper: 8.74393176893057 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.744), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.56 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at seam = 69.1875 and at 77.8125; it refuses from 69.25 to 77.75.
- The same solid builds when the cut is turned to another angle about the post (for example 69.188°; 215 working angles found), always with volume 4033.1969 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-75-chamfer-3.0.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-75-chamfer-3.0.sc`

A post of radius 10 and height 20 with a plain wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 3 mm chamfer. The cut is turned 75° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.178681931582542, y: 5.754056122603733, z: 18.875669685171076 }, depth: Bracket { lower: 0.5173944215517952, upper: 1.1243303148289356 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.178681931580273, y: 5.754056122602252, z: 11.124330314823448 }, depth: Bracket { lower: 0.7656265577535656, upper: 8.875669685176524 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 18.876), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.52 mm or more). scx turns the seam out of the way for a round on this plain post, but not for a chamfer.

**Why this verdict**

- scx builds the same design at seam = 71.4375 and at 80.25; it refuses from 71.625 to 80.0625.
- The same solid builds when the cut is turned to another angle about the post (for example 71.438°; 123 working angles found), always with volume 4055.3568 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-213-chamfer-3.0.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-213-chamfer-3.0.sc`

A post of radius 10 and height 20 with a plain wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 3 mm chamfer. The cut is turned 213° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.178681931583428, y: 5.754056122604199, z: 11.830613817395218 }, depth: Bracket { lower: 0.4681610148451111, upper: 8.169386182604693 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.178681931580542, y: 5.754056122602248, z: 18.16938618261536 }, depth: Bracket { lower: 0.45623923038854153, upper: 1.830613817384664 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 11.831), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.47 mm or more). scx turns the seam out of the way for a round on this plain post, but not for a chamfer.

**Why this verdict**

- scx builds the same design at seam = 209.438 and at 218.438; it refuses from 209.625 to 218.25.
- The same solid builds when the cut is turned to another angle about the post (for example 209.438°; 123 working angles found), always with volume 4055.3568 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-216-ring-chamfer-2.8.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-216-ring-chamfer-2.8.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.8 mm chamfer. The cut is turned 216° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931582458, y: 5.754056122603478, z: 11.559224689785236 }, depth: Bracket { lower: 0.4868557353150087, upper: 8.440775310214699 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931580932, y: 5.754056122602547, z: 18.440775310219763 }, depth: Bracket { lower: 0.6581800286486548, upper: 1.5592246897802522 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 11.559), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.49 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at seam = 211.938 and at 220.562; it refuses from 212 to 220.5.
- The same solid builds when the cut is turned to another angle about the post (for example 211.938°; 215 working angles found), always with volume 4033.1969 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-225-chamfer-2.0.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-225-chamfer-2.0.sc`

A post of radius 10 and height 20 with a plain wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm chamfer. The cut is turned 225° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.178681931619476, y: 5.754056122629681, z: 11.167602437502218 }, depth: Bracket { lower: 0.6946069639519936, upper: 8.832397562497341 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.178681931616993, y: 5.754056122627927, z: 18.83239756250425 }, depth: Bracket { lower: 0.5017788885333574, upper: 1.1676024374956355 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 11.168), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.69 mm or more). scx turns the seam out of the way for a round on this plain post, but not for a chamfer.

**Why this verdict**

- scx builds the same design at seam = 220.312 and at 228.375; it refuses from 220.5 to 228.188.
- The same solid builds when the cut is turned to another angle about the post (for example 228.375°; 126 working angles found), always with volume 4248.8391 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-224-ring-chamfer-2.0.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-224-ring-chamfer-2.0.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm chamfer. The cut is turned 224° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931621867, y: 5.754056122631296, z: 11.602236914844573 }, depth: Bracket { lower: 0.4691715011432491, upper: 8.397763085154724 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931621526, y: 5.7540561226311135, z: 18.397763085157727 }, depth: Bracket { lower: 0.4584476683053397, upper: 1.6022369148423092 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 11.602), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.47 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at seam = 220.375 and at 228.375; it refuses from 220.438 to 228.312.
- The same solid builds when the cut is turned to another angle about the post (for example 220.375°; 69 working angles found), always with volume 4178.2620 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-229-ring-chamfer-1.4.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-229-ring-chamfer-1.4.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm chamfer. The cut is turned 229° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.17868193160636, y: 5.7540561226202795, z: 11.595690468738164 }, depth: Bracket { lower: 0.46301317539520376, upper: 8.404309531261404 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931580218, y: 5.754056122602039, z: 18.40430953133341 }, depth: Bracket { lower: 0.4527142670643719, upper: 1.5956904686666047 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 11.596), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.46 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at seam = 225.5 and at 233.25; it refuses from 225.562 to 233.188.
- The same solid builds when the cut is turned to another angle about the post (for example 225.5°; 75 working angles found), always with volume 4247.3074 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-231-chamfer-1.0.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-231-chamfer-1.0.sc`

A post of radius 10 and height 20 with a plain wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1 mm chamfer. The cut is turned 231° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.17868193171494, y: 5.754056122471352, z: 12.088678717149875 }, depth: Bracket { lower: 0.3993242778153232, upper: 7.9113212828052255 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.178681931605542, y: 5.754056122619831, z: 17.91132128411162 }, depth: Bracket { lower: 0.3885920079187293, upper: 2.0886787158885105 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 12.089), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.40 mm or more). scx turns the seam out of the way for a round on this plain post, but not for a chamfer.

**Why this verdict**

- scx builds the same design at seam = 228.375 and at 234.938; it refuses from 228.562 to 234.75.
- The same solid builds when the cut is turned to another angle about the post (for example 228.375°; 123 working angles found), always with volume 4348.6895 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-234-chamfer-0.5.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-234-chamfer-0.5.sc`

A post of radius 10 and height 20 with a plain wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm chamfer. The cut is turned 234° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.1786819328437, y: 5.754056120856745, z: 12.291182901660804 }, depth: Bracket { lower: 0.35999036634366405, upper: 7.708817097821889 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(0), b: EdgeId(10), witness: Point3 { x: 8.17868193157983, y: 5.754056122601671, z: 17.708817114263674 }, depth: Bracket { lower: 0.3497141474177348, upper: 2.291182885736356 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 12.291), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.36 mm or more). scx turns the seam out of the way for a round on this plain post, but not for a chamfer.

**Why this verdict**

- scx builds the same design at seam = 231.75 and at 234.938; it refuses from 231.938 to 234.75.
- The same solid builds when the cut is turned to another angle about the post (for example 234.938°; 126 working angles found), always with volume 4372.0120 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

### post-cross-cut-seam-seam-233-ring-chamfer-0.5.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-233-ring-chamfer-0.5.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm chamfer. The cut is turned 233° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
body `Body1`: the operation failed: check: the check refuses the result: LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178682089053073, y: 5.754055898779542, z: 13.013257936387426 }, depth: Bracket { lower: 0.19180027980351572, upper: 6.986741998059353 }, allowed: Length(2.0000000000000005e-5) }
LoopsCross: LoopsCross { face: FaceId(0), a: EdgeId(44), b: EdgeId(94), witness: Point3 { x: 8.178681931624755, y: 5.7540561225943865, z: 16.9867448257148 }, depth: Bracket { lower: 0.19195576135040557, upper: 3.0132551742911766 }, allowed: Length(2.0000000000000005e-5) }
```

**What caused it.** scx built the chamfer, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at (8.179, 5.754, 13.013), which is 35.13° round the post, exactly on the post's seam. The chamfer's contact line passes over that line, but the line was left at its full length (they overlap by 0.19 mm or more). The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.

**Why this verdict**

- scx builds the same design at seam = 231.812 and at 234.875; it refuses from 231.875 to 234.812.
- The same solid builds when the cut is turned to another angle about the post (for example 231.812°; 92 working angles found), always with volume 4301.4348 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: scx built a faulty body and its checker caught it.

## The post's seam ends beside a corner

### post-cross-cut-seam-seam-47.5-ring-round-0.5-blend-via-setback.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-47.5-ring-round-0.5-blend-via-setback.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm round. The cut is turned 47.5° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 0.5 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then hands the corner to the general corner fill, which only accepts rounds between two flat faces along a straight line. Here one side is the round post, so the fill declines.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 49.3125; it refuses from 47.1875 to 49.25.
- The same solid builds when the cut is turned to another angle about the post (for example 47.125°; 94 working angles found), always with volume 4303.7660 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-47.75-ring-chamfer-0.5-blend-corner.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-47.75-ring-chamfer-0.5-blend-corner.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm chamfer. The cut is turned 47.75° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_corner): the corner at the vertex is a turn of two rounds); the largest distance that fits is 0.2148 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 0.5 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then finds no corner builder that fits the arrangement, because the arrangement is only an artefact of the seam.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 48.5; it refuses from 47.5625 to 48.4375.
- The same solid builds when the cut is turned to another angle about the post (for example 47.125°; 92 working angles found), always with volume 4301.4348 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### post-cross-cut-seam-seam-48-ring-round-2.0-blend-via-setback.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-48-ring-round-2.0-blend-via-setback.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm round. The cut is turned 48° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 2 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then hands the corner to the general corner fill, which only accepts rounds between two flat faces along a straight line. Here one side is the round post, so the fill declines.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 53.0625; it refuses from 47.1875 to 53.
- The same solid builds when the cut is turned to another angle about the post (for example 47.125°; 67 working angles found), always with volume 4233.9457 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-48-ring-chamfer-0.5-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-48-ring-chamfer-0.5-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm chamfer. The cut is turned 48° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (8.260917042039761, 5.63535709822697, 20) does not close: two rail ends are 0.6948830693409784 mm apart); the largest distance that fits is 0.3095 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 0.5 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (8.261, 5.635, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 0.695 mm apart.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 48.5; it refuses from 47.5625 to 48.4375.
- The same solid builds when the cut is turned to another angle about the post (for example 48.5°; 92 working angles found), always with volume 4301.4348 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading: the size is not what stops it.

### post-cross-cut-seam-seam-48-ring-round-1.4-blend-via-setback.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-48-ring-round-1.4-blend-via-setback.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm round. The cut is turned 48° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 1.4 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then hands the corner to the general corner fill, which only accepts rounds between two flat faces along a straight line. Here one side is the round post, so the fill declines.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 51.9375; it refuses from 47.1875 to 51.875.
- The same solid builds when the cut is turned to another angle about the post (for example 47.125°; 73 working angles found), always with volume 4271.0282 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-48-ring-round-0.5-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-48-ring-round-0.5-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm round. The cut is turned 48° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (8.260917042039761, 5.63535709822697, 20) does not close: two rail ends are 0.2947471004479478 mm apart
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 0.5 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (8.261, 5.635, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 0.295 mm apart.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 49.3125; it refuses from 47.1875 to 49.25.
- The same solid builds when the cut is turned to another angle about the post (for example 47.125°; 94 working angles found), always with volume 4303.7660 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-seam-48.5-ring-chamfer-1.4-blend-corner.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-48.5-ring-chamfer-1.4-blend-corner.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm chamfer. The cut is turned 48.5° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_corner): the corner at the vertex is a turn of two rounds); the largest distance that fits is 0.502 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 1.4 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then finds no corner builder that fits the arrangement, because the arrangement is only an artefact of the seam.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 50.6875; it refuses from 48.1875 to 50.625.
- The same solid builds when the cut is turned to another angle about the post (for example 47.125°; 75 working angles found), always with volume 4247.3074 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### post-cross-cut-seam-seam-49-ring-round-0.5-blend-mitre.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-49-ring-round-0.5-blend-mitre.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm round. The cut is turned 49° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a tangential contact at (8.02858416170838, 5.961698006359118, 19.930260484293605) is not traced
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 0.5 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then has to intersect the rounds on the two sides of the seam point, which are pieces of one smooth surface. They touch along a line instead of crossing, so the search near (8.029, 5.962, 19.930) can neither rule out nor follow a crossing.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 49.3125; it refuses from 47.1875 to 49.25.
- The same solid builds when the cut is turned to another angle about the post (for example 49.312°; 94 working angles found), always with volume 4303.7660 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-49-ring-chamfer-2.0-blend-corner.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-49-ring-chamfer-2.0-blend-corner.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm chamfer. The cut is turned 49° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_corner): the corner at the vertex is a turn of two rounds); the largest distance that fits is 0.7 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 2 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then finds no corner builder that fits the arrangement, because the arrangement is only an artefact of the seam.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 51.875; it refuses from 48.5 to 51.8125.
- The same solid builds when the cut is turned to another angle about the post (for example 47.125°; 69 working angles found), always with volume 4178.2620 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### post-cross-cut-seam-seam-49-ring-round-1.4-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-49-ring-round-1.4-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm round. The cut is turned 49° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (8.358009406859093, 5.490325924283086, 20) does not close: two rail ends are 0.5325804873198624 mm apart
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 1.4 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (8.358, 5.490, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 0.533 mm apart.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 51.9375; it refuses from 47.1875 to 51.875.
- The same solid builds when the cut is turned to another angle about the post (for example 47.125°; 73 working angles found), always with volume 4271.0282 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-seam-49-ring-round-2.8-blend-via-setback.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-49-ring-round-2.8-blend-via-setback.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.8 mm round. The cut is turned 49° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 2.8 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then hands the corner to the general corner fill, which only accepts rounds between two flat faces along a straight line. Here one side is the round post, so the fill declines.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 54.0625; it refuses from 47.1875 to 54.
- The same solid builds when the cut is turned to another angle about the post (for example 47.125°; 64 working angles found), always with volume 4163.4635 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-49.5-ring-round-2.0-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-49.5-ring-round-2.0-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm round. The cut is turned 49.5° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (8.405602683547151, 5.417180403710487, 20) does not close: two rail ends are 0.48771147148271127 mm apart
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 2 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (8.406, 5.417, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 0.488 mm apart.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 53.0625; it refuses from 47.1875 to 53.
- The same solid builds when the cut is turned to another angle about the post (for example 47.125°; 67 working angles found), always with volume 4233.9457 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-seam-50-ring-chamfer-1.4-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-50-ring-chamfer-1.4-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm chamfer. The cut is turned 50° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (8.452555841047243, 5.34362234387668, 20) does not close: two rail ends are 1.9611339050550691 mm apart); the largest distance that fits is 1.118 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 1.4 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (8.453, 5.344, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 1.961 mm apart.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 50.6875; it refuses from 48.1875 to 50.625.
- The same solid builds when the cut is turned to another angle about the post (for example 50.688°; 75 working angles found), always with volume 4247.3074 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading: the size is not what stops it.

### post-cross-cut-seam-seam-50-ring-chamfer-2.8-blend-corner.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-50-ring-chamfer-2.8-blend-corner.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.8 mm chamfer. The cut is turned 50° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_corner): the corner at the vertex is a turn of two rounds); the largest distance that fits is 1.118 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 2.8 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then finds no corner builder that fits the arrangement, because the arrangement is only an artefact of the seam.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 53.1875; it refuses from 48.9375 to 53.125.
- The same solid builds when the cut is turned to another angle about the post (for example 47.125°; 215 working angles found), always with volume 4033.1969 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### post-cross-cut-seam-seam-51-ring-round-2.0-blend-mitre.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-51-ring-round-2.0-blend-mitre.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm round. The cut is turned 51° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a tangential contact at (6.9849958810862045, 7.156104682908103, 19.947926354657024) is not traced
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 2 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then has to intersect the rounds on the two sides of the seam point, which are pieces of one smooth surface. They touch along a line instead of crossing, so the search near (6.985, 7.156, 19.948) can neither rule out nor follow a crossing.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 53.0625; it refuses from 47.1875 to 53.
- The same solid builds when the cut is turned to another angle about the post (for example 53.062°; 67 working angles found), always with volume 4233.9457 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-51-ring-chamfer-2.0-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-51-ring-chamfer-2.0-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm chamfer. The cut is turned 51° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (8.54452754484447, 5.195291044339498, 20) does not close: two rail ends are 2.823346312006127 mm apart); the largest distance that fits is 1.573 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 2 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (8.545, 5.195, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 2.823 mm apart.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 51.875; it refuses from 48.5 to 51.8125.
- The same solid builds when the cut is turned to another angle about the post (for example 51.87°; 69 working angles found), always with volume 4178.2620 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading: the size is not what stops it.

### post-cross-cut-seam-seam-51-ring-round-1.4-blend-mitre.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-51-ring-round-1.4-blend-mitre.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm round. The cut is turned 51° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a tangential contact at (7.55743518919844, 6.548678220823183, 19.913888177264276) is not traced
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 1.4 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then has to intersect the rounds on the two sides of the seam point, which are pieces of one smooth surface. They touch along a line instead of crossing, so the search near (7.557, 6.549, 19.914) can neither rule out nor follow a crossing.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 51.9375; it refuses from 47.1875 to 51.875.
- The same solid builds when the cut is turned to another angle about the post (for example 51.938°; 73 working angles found), always with volume 4271.0282 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-52-ring-round-2.8-blend-mitre.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-52-ring-round-2.8-blend-mitre.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.8 mm round. The cut is turned 52° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a tangential contact at (6.108517759746117, 7.917449849134916, 19.996921496049033) is not traced
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 2.8 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then has to intersect the rounds on the two sides of the seam point, which are pieces of one smooth surface. They touch along a line instead of crossing, so the search near (6.109, 7.917, 19.997) can neither rule out nor follow a crossing.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 54.0625; it refuses from 47.1875 to 54.
- The same solid builds when the cut is turned to another angle about the post (for example 54.062°; 64 working angles found), always with volume 4163.4635 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-52-ring-chamfer-2.8-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-52-ring-chamfer-2.8-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.8 mm chamfer. The cut is turned 52° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (8.633896502778832, 5.045377208822302, 20) does not close: two rail ends are 4.008879123972746 mm apart); the largest distance that fits is 2.085 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 2.8 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (8.634, 5.045, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 4.009 mm apart.

**Why this verdict**

- scx builds the same design at seam = 47.125 and at 53.1875; it refuses from 48.9375 to 53.125.
- The same solid builds when the cut is turned to another angle about the post (for example 53.188°; 215 working angles found), always with volume 4033.1969 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading: the size is not what stops it.

### post-cross-cut-seam-seam-238-ring-round-2.8-blend-mitre.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-238-ring-round-2.8-blend-mitre.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.8 mm round. The cut is turned 238° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a tangential contact at (9.52920535917079, 3.0322016311820024, 19.996921501020513) is not traced
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 2.8 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then has to intersect the rounds on the two sides of the seam point, which are pieces of one smooth surface. They touch along a line instead of crossing, so the search near (9.529, 3.032, 19.997) can neither rule out nor follow a crossing.

**Why this verdict**

- scx builds the same design at seam = 235.688 and at 242.625; it refuses from 235.75 to 242.562.
- The same solid builds when the cut is turned to another angle about the post (for example 235.688°; 64 working angles found), always with volume 4163.4635 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-241-ring-round-2.8-blend-via-setback.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-241-ring-round-2.8-blend-via-setback.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.8 mm round. The cut is turned 241° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 2.8 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then hands the corner to the general corner fill, which only accepts rounds between two flat faces along a straight line. Here one side is the round post, so the fill declines.

**Why this verdict**

- scx builds the same design at seam = 235.688 and at 242.625; it refuses from 235.75 to 242.562.
- The same solid builds when the cut is turned to another angle about the post (for example 242.625°; 64 working angles found), always with volume 4163.4635 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-238-ring-chamfer-2.8-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-238-ring-chamfer-2.8-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.8 mm chamfer. The cut is turned 238° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (7.694070251551124, 6.387588196197062, 20) does not close: two rail ends are 4.008879157473096 mm apart); the largest distance that fits is 1.947 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 2.8 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (7.694, 6.388, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 4.009 mm apart.

**Why this verdict**

- scx builds the same design at seam = 236.562 and at 242.625; it refuses from 236.625 to 240.938.
- The same solid builds when the cut is turned to another angle about the post (for example 236.562°; 215 working angles found), always with volume 4033.1969 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading: the size is not what stops it.

### post-cross-cut-seam-seam-240-ring-chamfer-2.8-blend-corner.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-240-ring-chamfer-2.8-blend-corner.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2.8 mm chamfer. The cut is turned 240° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_corner): the corner at the vertex is a turn of two rounds); the largest distance that fits is 1.008 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 2.8 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then finds no corner builder that fits the arrangement, because the arrangement is only an artefact of the seam.

**Why this verdict**

- scx builds the same design at seam = 236.562 and at 242.625; it refuses from 236.625 to 240.938.
- The same solid builds when the cut is turned to another angle about the post (for example 242.625°; 215 working angles found), always with volume 4033.1969 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### post-cross-cut-seam-seam-238-ring-round-2.0-blend-mitre.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-238-ring-round-2.0-blend-mitre.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm round. The cut is turned 238° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a tangential contact at (9.04032215335184, 4.27464372284237, 19.94792632633237) is not traced
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 2 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then has to intersect the rounds on the two sides of the seam point, which are pieces of one smooth surface. They touch along a line instead of crossing, so the search near (9.040, 4.275, 19.948) can neither rule out nor follow a crossing.

**Why this verdict**

- scx builds the same design at seam = 236.688 and at 242.625; it refuses from 236.75 to 242.562.
- The same solid builds when the cut is turned to another angle about the post (for example 236.688°; 67 working angles found), always with volume 4233.9457 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-240.25-ring-round-2.0-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-240.25-ring-round-2.0-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm round. The cut is turned 240.25° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (7.938913937953345, 6.08059581667538, 20) does not close: two rail ends are 0.4877114715589929 mm apart
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 2 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (7.939, 6.081, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 0.488 mm apart.

**Why this verdict**

- scx builds the same design at seam = 236.688 and at 242.625; it refuses from 236.75 to 242.562.
- The same solid builds when the cut is turned to another angle about the post (for example 242.625°; 67 working angles found), always with volume 4233.9457 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-seam-241-ring-round-2.0-blend-via-setback.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-241-ring-round-2.0-blend-via-setback.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm round. The cut is turned 241° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 2 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then hands the corner to the general corner fill, which only accepts rounds between two flat faces along a straight line. Here one side is the round post, so the fill declines.

**Why this verdict**

- scx builds the same design at seam = 236.688 and at 242.625; it refuses from 236.75 to 242.562.
- The same solid builds when the cut is turned to another angle about the post (for example 242.625°; 67 working angles found), always with volume 4233.9457 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-239-ring-round-1.4-blend-mitre.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-239-ring-round-1.4-blend-mitre.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm round. The cut is turned 239° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a tangential contact at (8.738539298826591, 4.8618856713718035, 19.913888279236065) is not traced
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 1.4 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then has to intersect the rounds on the two sides of the seam point, which are pieces of one smooth surface. They touch along a line instead of crossing, so the search near (8.739, 4.862, 19.914) can neither rule out nor follow a crossing.

**Why this verdict**

- scx builds the same design at seam = 237.812 and at 242.625; it refuses from 237.875 to 242.562.
- The same solid builds when the cut is turned to another angle about the post (for example 237.812°; 73 working angles found), always with volume 4271.0282 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-240.75-ring-round-1.4-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-240.75-ring-round-1.4-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm round. The cut is turned 240.75° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (7.99167418368226, 6.011085071920585, 20) does not close: two rail ends are 0.5325804878769431 mm apart
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 1.4 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (7.992, 6.011, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 0.533 mm apart.

**Why this verdict**

- scx builds the same design at seam = 237.812 and at 242.625; it refuses from 237.875 to 242.562.
- The same solid builds when the cut is turned to another angle about the post (for example 242.625°; 73 working angles found), always with volume 4271.0282 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-seam-242-ring-round-1.4-blend-via-setback.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-242-ring-round-1.4-blend-via-setback.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm round. The cut is turned 242° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 1.4 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then hands the corner to the general corner fill, which only accepts rounds between two flat faces along a straight line. Here one side is the round post, so the fill declines.

**Why this verdict**

- scx builds the same design at seam = 237.812 and at 242.625; it refuses from 237.875 to 242.562.
- The same solid builds when the cut is turned to another angle about the post (for example 242.625°; 73 working angles found), always with volume 4271.0282 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-239-ring-chamfer-2.0-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-239-ring-chamfer-2.0-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm chamfer. The cut is turned 239° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (7.804377192738771, 6.252335294388724, 20) does not close: two rail ends are 2.8233463073885723 mm apart); the largest distance that fits is 1.452 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 2 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (7.804, 6.252, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 2.823 mm apart.

**Why this verdict**

- scx builds the same design at seam = 237.875 and at 242.625; it refuses from 237.938 to 241.25.
- The same solid builds when the cut is turned to another angle about the post (for example 237.875°; 69 working angles found), always with volume 4178.2620 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading: the size is not what stops it.

### post-cross-cut-seam-seam-241-ring-chamfer-2.0-blend-corner.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-241-ring-chamfer-2.0-blend-corner.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 2 mm chamfer. The cut is turned 241° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_corner): the corner at the vertex is a turn of two rounds); the largest distance that fits is 0.598 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 2 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then finds no corner builder that fits the arrangement, because the arrangement is only an artefact of the seam.

**Why this verdict**

- scx builds the same design at seam = 237.875 and at 242.625; it refuses from 237.938 to 241.25.
- The same solid builds when the cut is turned to another angle about the post (for example 242.625°; 69 working angles found), always with volume 4178.2620 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### post-cross-cut-seam-seam-240-ring-chamfer-1.4-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-240-ring-chamfer-1.4-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm chamfer. The cut is turned 240° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (7.912306845030815, 6.115177870681976, 20) does not close: two rail ends are 1.9611338949941162 mm apart); the largest distance that fits is 1.008 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 1.4 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (7.912, 6.115, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 1.961 mm apart.

**Why this verdict**

- scx builds the same design at seam = 239.062 and at 242.625; it refuses from 239.125 to 241.688.
- The same solid builds when the cut is turned to another angle about the post (for example 239.062°; 75 working angles found), always with volume 4247.3074 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading: the size is not what stops it.

### post-cross-cut-seam-seam-241-ring-chamfer-1.4-blend-corner.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-241-ring-chamfer-1.4-blend-corner.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 1.4 mm chamfer. The cut is turned 241° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_corner): the corner at the vertex is a turn of two rounds); the largest distance that fits is 0.598 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 1.4 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then finds no corner builder that fits the arrangement, because the arrangement is only an artefact of the seam.

**Why this verdict**

- scx builds the same design at seam = 239.062 and at 242.625; it refuses from 239.125 to 241.688.
- The same solid builds when the cut is turned to another angle about the post (for example 242.625°; 75 working angles found), always with volume 4247.3074 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

### post-cross-cut-seam-seam-241-ring-round-0.5-blend-mitre.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-241-ring-round-0.5-blend-mitre.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm round. The cut is turned 241° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_mitre): the mitre of two nets at the vertex is not traced: a tangential contact at (8.348101123617253, 5.505380495610336, 19.930260477344888) is not traced
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 0.5 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then has to intersect the rounds on the two sides of the seam point, which are pieces of one smooth surface. They touch along a line instead of crossing, so the search near (8.348, 5.505, 19.930) can neither rule out nor follow a crossing.

**Why this verdict**

- scx builds the same design at seam = 240.438 and at 242.625; it refuses from 240.5 to 242.562.
- The same solid builds when the cut is turned to another angle about the post (for example 240.438°; 94 working angles found), always with volume 4303.7660 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-241.75-ring-round-0.5-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-241.75-ring-round-0.5-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm round. The cut is turned 241.75° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
scx refuses the fillet (blend_corner_solve): the corner at the vertex (8.095364912799793, 5.870695608580812, 20) does not close: two rail ends are 0.29474709996228193 mm apart
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 0.5 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (8.095, 5.871, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 0.295 mm apart.

**Why this verdict**

- scx builds the same design at seam = 240.438 and at 242.625; it refuses from 240.5 to 242.562.
- The same solid builds when the cut is turned to another angle about the post (for example 242.625°; 94 working angles found), always with volume 4303.7660 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** technical: an internal failure, with no reason a user can act on.

### post-cross-cut-seam-seam-242-ring-round-0.5-blend-via-setback.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-242-ring-round-0.5-blend-via-setback.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm round. The cut is turned 242° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
unported (scx ScxRefuses): scx refuses the fillet (blend_via_setback): the corner at the vertex is a mitre turn, for the vertex blend: a round is not between two planes along a line, a hole the fill does not take yet
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the round picks 4 edges here against 3 where it builds. The 0.5 mm round is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then hands the corner to the general corner fill, which only accepts rounds between two flat faces along a straight line. Here one side is the round post, so the fill declines.

**Why this verdict**

- scx builds the same design at seam = 240.438 and at 242.625; it refuses from 240.5 to 242.562.
- The same solid builds when the cut is turned to another angle about the post (for example 242.625°; 94 working angles found), always with volume 4303.7660 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** honest: it says scx cannot build this.

### post-cross-cut-seam-seam-241.5-ring-chamfer-0.5-blend-corner-solve.sc

**Wrong refusal** (proven) · file `gaps/post-cross-cut-seam-seam-241.5-ring-chamfer-0.5-blend-corner-solve.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm chamfer. The cut is turned 241.5° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (scx refuses the chamfer (blend_corner_solve): the corner at the vertex (8.069672190103589, 5.905962304677265, 20) does not close: two rail ends are 0.6948830705517515 mm apart); the largest distance that fits is 0.403 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 0.5 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then tries to close the corner at (8.070, 5.906, 20.000) from the wrong pieces, and the two contact lines it expects to meet end 0.695 mm apart.

**Why this verdict**

- scx builds the same design at seam = 241.25 and at 242.625; it refuses from 241.312 to 242.25.
- The same solid builds when the cut is turned to another angle about the post (for example 241.25°; 92 working angles found), always with volume 4301.4348 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading: the size is not what stops it.

### post-cross-cut-seam-seam-242-ring-chamfer-0.5-blend-corner.sc

**Not built yet** (proven) · file `gaps/post-cross-cut-seam-seam-242-ring-chamfer-0.5-blend-corner.sc`

A post of radius 10 and height 20 with four shallow slots in its wall, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a 0.5 mm chamfer. The cut is turned 242° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°.

**Message**

```text
too large: the chamfer is larger than the faces beside its edges allow (unported (scx ScxRefuses): scx refuses the chamfer (blend_corner): the corner at the vertex is a turn of two rounds); the largest distance that fits is 0.2125 mm
```

**What caused it.** At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the chamfer picks 4 edges here against 3 where it builds. The 0.5 mm chamfer is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. It then finds no corner builder that fits the arrangement, because the arrangement is only an artefact of the seam.

**Why this verdict**

- scx builds the same design at seam = 241.25 and at 242.625; it refuses from 241.312 to 242.25.
- The same solid builds when the cut is turned to another angle about the post (for example 242.625°; 92 working angles found), always with volume 4301.4348 mm³. Only the post's seam lies elsewhere on it, so the refusal cannot be right.

**The message itself:** misleading headline ('too large'); the text in brackets, 'not built', is the real reason.

## Two end points coincide at one cutter size

### post-cross-cut-seam-rc-10.5-round-2.0-6.0.sc

**Wrong refusal** (strong) · file `gaps/post-cross-cut-seam-rc-10.5-round-2.0-6.0.sc`

A post of radius 10 cut across by a cylinder of radius 10.5 whose axis is 6 from the post's axis; the cut's edges get a 2 mm round.

**Message**

```text
scx refuses the fillet (blend_rib): a rib at the vertex ends at no rail's end
```

**What caused it.** Where the round ends at the cut's corner, scx adds a short cross-section edge (a 'rib') to close the end, and that rib must finish on the end of one of the round's two contact lines. In a band only about 0.03 mm wide around a cutter radius of 10.5 it matches the rib to neither end. Nothing about the part changes there: at 10.484 and 10.516 the same 6 faces are built. It is also not the post's seam, because the refusal is the same with the seam turned to 0, 90 and 180 degrees. The likely cause is two end points falling within a tolerance of each other at this one proportion.

**Why this verdict**

- The refusal is the same at three other seam positions, so the seam is ruled out.
- scx builds the same design at rc = 10.4844 and at 10.5156; it refuses from 10.5 to 10.5.
- The volumes of the working sizes on both sides lie on one smooth curve (misfit 3e-05% of the change across it), so the shape passes smoothly through the refused range.
- OpenCascade, an independent CAD kernel, builds it: 2843.3446 mm³ against 2844.3888 mm³ expected.
- Changing the refused feature's size by only +0.1% or -0.1% makes it build. A real limit does not behave like that.
- On the very same body, larger sizes build (1.1, 1.25 times the refused size).

**The message itself:** technical: an internal failure, with no reason a user can act on.
