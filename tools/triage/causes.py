"""Cause texts for the 385 gap files. cause(g, e) -> dict(root, cause, extra evidence, verdict override, confidence override)."""
import re, math
from capev import events
n=lambda v: ('%.6g'%v) if isinstance(v,(int,float)) else str(v)
W={'round':'round','fillet':'round','chamfer':'chamfer'}
def fits(e):
    m=re.search(r'largest \w+(?: \w+)? that fits is ([\d.]+)',e); return float(m.group(1)) if m else None
class L_(list):
    def __getitem__(s,i): return list.__getitem__(s,i) if len(s) else (0.0,0.0,0.0)   # the texts for other codes are formatted too
def pts(e): return L_([tuple(float(x) for x in m) for m in re.findall(r'\(([-\d.e]+), ([-\d.e]+), ([-\d.e]+)\)',e)])
def P(t): return '(%s)'%', '.join('%.3f'%x if abs(x)>5e-4 else '0' for x in t)
def apart(e):
    m=re.search(r'are ([\d.e-]+) mm apart',e); return float(m.group(1)) if m else None
def region(e):
    m=re.search(r'region of size ([\d.e-]+)',e); return float(m.group(1)) if m else None

# ---------------------------------------------------------------- post cut across
def post(g,e):
    f=g['fixed']; er=g['error']; op=g['scx_operation']; p=dict(blend='round',wall='plain',r=2.0,rc=10.0,off=10.0); p.update(f); p[g['swept']]=g['refused_at']; b=W[p['blend']]
    wall='four shallow slots in its wall' if p['wall']=='ring' else 'a plain wall'
    if g['swept']=='rc':
        return dict(design=f"A post of radius 10 cut across by a cylinder of radius {n(p['rc'])} whose axis is {n(p['off'])} from the post's axis; the cut's edges get a {n(p['r'])} mm round.",
          root='P3',cause="Where the round ends at the cut's corner, scx adds a short cross-section edge (a 'rib') to close the end, and that rib must finish on the end of one of the round's two contact lines. In a band only about 0.03 mm wide around a cutter radius of 10.5 it matches the rib to neither end. Nothing about the part changes there: at 10.484 and 10.516 the same 6 faces are built. It is also not the post's seam, because the refusal is the same with the seam turned to 0, 90 and 180 degrees. The likely cause is two end points falling within a tolerance of each other at this one proportion.",
          ev=["The refusal is the same at three other seam positions, so the seam is ruled out."])
    d=f"A post of radius 10 and height 20 with {wall}, cut across by a cylinder of radius 10. The cut's edges (one curve on the wall, one straight edge across the top) get a {n(p['r'])} mm {b}. The cut is turned {n(p['seam'])}° about the post, while the post's own seam (the line where the cylinder's surface closes on itself) stays at 35.13°."
    m=re.search(r'x: ([-\d.]+), y: ([-\d.]+), z: ([-\d.]+)',er); s=p['seam']
    if op in('blend_corner','blend_corner_solve','blend_mitre','blend_via_setback'):
        c=f"At this angle the post's seam runs into the cut's edge just beside one of its two corners and splits off a very short piece of that edge: the {b} picks {e['picks'][1]} edges here against {min(e['picks'])} where it builds. The {n(p['r'])} mm {b} is wider than that short piece, so the corner's real shape lies on both sides of the seam. scx treats the piece as an edge of its own and the seam point as a corner of its own. "
        c+={'blend_corner':"It then finds no corner builder that fits the arrangement, because the arrangement is only an artefact of the seam.",
            'blend_corner_solve':f"It then tries to close the corner at {P(pts(er)[0])} from the wrong pieces, and the two contact lines it expects to meet end {n(round(apart(er) or 0,3))} mm apart.",
            'blend_mitre':f"It then has to intersect the {b}s on the two sides of the seam point, which are pieces of one smooth surface. They touch along a line instead of crossing, so the search near {P(pts(er)[-1]) if pts(er) else 'the seam'} can neither rule out nor follow a crossing.",
            'blend_via_setback':"It then hands the corner to the general corner fill, which only accepts rounds between two flat faces along a straight line. Here one side is the round post, so the fill declines."}[op]
        return dict(design=d,root='P2',cause=c,ev=[])
    if op=='blend_seam_crossed':
        c=f"The {b}'s contact line on the post's wall crosses the seam at {P(pts(er)[0])}, which is 35.13° round the post. A face cannot run across its surface's seam without a corner point there, and at that place the face has none. scx normally avoids this by turning the seam out of the way first, but the four slots cut the seam into pieces that are held by their own edges, so it cannot be turned."
    elif op=='blend_trim':
        c=f"The {b}'s contact line crosses the post's seam at 35.13°, and the seam's line has to be cut back to where the {b} now begins. The slots break the seam into pieces, and the piece scx tries to shorten does not reach the end of the contact line, so the trim fails."
    else:
        a=math.degrees(math.atan2(float(m.group(2)),float(m.group(1)))) if m else 35.13
        dep=re.search(r'depth: Bracket \{ lower: ([\d.]+)',er)
        c=f"scx built the {b}, then its own checker rejected the result: on the post's wall the new outline crosses an existing line of that face. The crossing is at ({float(m.group(1)):.3f}, {float(m.group(2)):.3f}, {float(m.group(3)):.3f}), which is {a:.2f}° round the post"
        c+=", exactly on the post's seam. " if abs(a-35.13)<.05 else f", close to the seam ({abs(a-35.13):.1f}° away). "
        c+=(f"The {b}'s contact line passes over that line, but the line was left at its full length (they overlap by {float(dep.group(1)):.2f} mm or more). " if dep else '')
        c+=("scx turns the seam out of the way for a round on this plain post, but not for a chamfer." if p['wall']!='ring' else "The four slots hold the seam in place, so scx cannot turn it out of the way as it does on a plain post.")
    return dict(design=d,root='P1',cause=c,ev=[])

# ---------------------------------------------------------------- ball and box
def sphere(g,e):
    p=dict(w=6.0,d=4.0,rise=3.0,angle=0.0,fillet=1.0,edges='vertical'); p.update(g['fixed']); p[g['swept']]=g['refused_at']; er=g['error']; op=g['scx_operation']; w,dd=p['w'],p['d']; r=p['fillet']
    pick={'junction':"the edge loop where the box meets the ball",'vertical':"the box's four upright edges",'both':"the box's four upright edges and the loop where it meets the ball",'all':"every edge of the box, including the loop where it meets the ball"}.get(p['edges'],p['edges'])
    d=f"A {n(w)} x {n(dd)} box standing out of the top of a ball of radius 10, turned {n(p['angle'])}° about the upright axis. A {n(r)} mm round goes on {pick}."
    if 'fillet-3.5' in g['file']:
        return dict(design=d,root='S2',cause=f"The box is only {n(dd)} mm wide, so rounds of more than {n(dd/2)} mm on its upright edges overlap. scx allows this: the overlapping rounds meet in a sharp upright line. That works at 2.5, 3 and 4 mm. Between 3 mm (half of the box's {n(w)} mm side) and 4 mm the arrangement of the rounds changes again, and there scx stops and calls 3 mm the largest size that fits. That claim is false, because it builds 4 mm itself.",
          ev=["The volume by scx's own rule (four rounds cutting each other) is 4247.77, 4240.59 and 4225.43 mm³ at 2.5, 3 and 4 mm, exactly what scx builds. At 3.5 mm the same rule gives 4232.98 mm³.","Caution: many CAD systems would refuse everything over half the box's width (2 mm). By that stricter rule 3.5 mm is a fair refusal, but then so are 3 and 4 mm."],conf='Strong',verdict='wrong')
    if op=='blend_crease':
        rg=region(er); at=pts(er)
        c=f"The box is long and thin and stands only {n(p['rise'])} mm above the ball, so the rounds at neighbouring corners of the loop reach each other and must be trimmed against one another. "
        if 'merged point' in er: c+="scx intersected the two rounds but one of the intersection curves stopped at a point it could not match with any other curve end. This is a loose end in its own bookkeeping, not a limit of the shape."
        elif rg and at:
            k='two ring-shaped (torus) faces' if '(torus)' in er else 'two ball-shaped faces'
            c+=f"Near {P(at[-1])} {k} of the rounds run almost along each other. In a spot {rg*1000:.3f} µm across, scx could not decide whether they touch, cross or stay apart. It refuses instead of guessing."
        else: c+="One of the pieces is a free-form surface, and the search for where it crosses its neighbour did not find every piece of the trim line."
        return dict(design=d,root='S3',cause=c,ev=[])
    c=f"The ball's seam (the line where its surface closes on itself) meets the box near a corner of the loop. The {n(r)} mm rounds at that corner cover the spot, so the seam cuts through the corner blend. "
    c+="The outline of one new face, assembled from the pieces on both sides of the seam, then does not close." if op=='blend_loop' else "One edge there has to be cut back to the end of a round's contact line, but it is on the other side of the seam and does not reach it."
    return dict(design=d,root='S1',cause=c,ev=[])

# ---------------------------------------------------------------- disc with a bite
def discf(g,e):
    p=dict(h=20.0,b=10.0,at=-8.34,r=22.0); p.update(g['fixed']); p[g['swept']]=g['refused_at']; r,b,h=p['r'],p['b'],p['h']; op=g['scx_operation']; er=g['error']
    d=f"A disc of radius 50 and thickness {n(h)} with a round bite of radius {n(b)} cut through its rim (at {n(p['at'])}°). The top rim gets a {n(r)} mm round."
    if op=='geom_passes_over_end_face': return dict(design=d,root='D2',cause=f"The round is much larger than the bite (18 mm against 2 mm), so where the rim stops at the bite, the round's end passes over the whole curved face of the bite. scx takes that as proof that the round cannot end there and names 1.99 mm, just under the bite's radius, as the largest size. The end cut exists all the same: the bite goes straight down, so it simply cuts through the finished round.",ev=[])
    if abs(r-b)<1e-9 and r<20: c=f"The round's radius equals the bite's radius exactly ({n(r)} mm). At that size the end of the round's contact line lands exactly on a special point of the bite's face, and scx's rules for 'before' and 'after' that point both fail. "
    elif r==20 and h==20 and b==20: c="Three sizes coincide: the round, the bite and the thickness are all 20 mm. The round reaches the bottom rim at the same moment as it reaches the special point of the bite. "
    elif r==20 and h==20: c=f"The round's radius equals the disc's thickness exactly (20 mm), so the side wall is used up just as the round reaches the bottom rim and nothing is left between them. The bite of {n(b)} mm cuts through that zero-width place. "
    else: c=f"The round ({n(r)} mm) is just over the disc's thickness (20 mm). The side wall is gone and the round has to end on the bottom rim. That rule works from 20.02 mm up, but {n(round(r-20,4))} mm past the thickness the remaining wall is too thin for scx to treat as either there or gone. "
    c+={'blend_finish':"The finished face then fails scx's own consistency test ("+('it covers one place twice where the surface closes on itself' if 'twice' in er else 'an edge lies 0.0000144 mm off its line, over the limit of 0.00001 mm')+").",
        'blend_loop':"The outline of one face then does not close.",'blend_rib':"The short edge that closes the round's end then finishes on neither contact line.",
        'blend_past_face':"The edge it wants to shorten does not reach the round's end cut.",'blend_trim':"The edge at the corner cannot be shortened to the end of the contact line.",
        'blend_unrolled':"It asks for its overflow step onto a flat face, but the next face is the curved bite, which that step does not take."}.get(op,'')
    return dict(design=d,root='D1',cause=c,ev=[])

# ---------------------------------------------------------------- slanted cut
def slant(g,e):
    p=dict(kind='cone',h=12.0,t=.3,angle=20.0,r=.5,blend='round'); p.update(g['fixed']); p[g['swept']]=g['refused_at']; er=g['error']; op=g['scx_operation']; b=W[p['blend']]; r=p['r']
    k=math.tan(math.radians(p['angle'])); R=20-25*k; y=(p['h']-25)/p['t'] if p['t'] else -99; depth=R+y; low=p['h']-p['t']*(20-k*p['h'])/(1-k*p['t'])
    d=f"A cone (radius 20 at the base, 25 high, narrowing by {n(p['angle'])}°) cut by a slanted plane {n(p['h'])} mm up its axis that falls {n(p['t'])} mm per mm. The edges the cut leaves get a {n(r)} mm {b}."
    if g['file'].startswith('slanted-cut-t-0.5') or 't-0.6' in g['file']:
        if low>1e-6: c=f"The slanted cut's lowest point is only {low:.3f} mm above the base. There the wall is just a sliver, thinner than the {n(r)} mm {b}, so the {b} runs off the wall, over the base's rim and onto the base. The {b} would have to be cut off by the base. scx says openly that this kind of overflow is not built, because the rim it runs over is a circle, not a straight line."
        elif low>-1e-6: c="The slanted cut touches the base's rim exactly, in one point. The cone's wall has zero width there and three edges meet in a point where nothing is left between them. scx has no corner builder for that arrangement. A hair higher or lower it is an ordinary shape."
        else: c=f"The cut now runs just through the base ({abs(low):.2f} mm past touching it), so the wall's edge and the base's edge meet at two very sharp corners. scx's formula for such a corner does not close at {P(pts(er)[0])}, and it reports the {b} as too large with a limit of {n(fits(er))} mm."
        return dict(design=d,root='T2',cause=c,ev=[],verdict=None)
    if 0<depth<.2:
        L=2*math.sqrt(max(0,R*R-y*y)); c=f"The plane leaves a tiny piece of the cone's flat top standing: a sliver {depth:.3f} mm deep and {L:.2f} mm long. The {n(r)} mm {b} is far wider than that, so it should swallow the sliver completely. scx keeps it as a face and looks for room on it. "
        c+=("It reports the size as too large"+(f" and names {n(fits(er))} mm as the limit" if fits(er) else '')+", which is misleading: larger flats and no flat at all both work." if op=='' else "It then asks for an overflow step past a straight edge, but the edge beyond the sliver is part of a curve.")
        return dict(design=d,root='T3',cause=c,ev=[])
    if op=='blend_corner_solve':
        ch=2*math.sqrt(max(0,R*R-y*y)) if abs(y)<R else 0; a=apart(er)
        c=f"Part of the cone's flat top is left, so the {b} turns a corner at {P(pts(er)[0])}, where the straight crease of the flat top meets the curved edge on the wall. scx looks for the point where the two contact lines meet and gets two points {a:.1f} mm apart. The whole crease is {ch:.1f} mm long, so this is no near miss: scx has paired this corner with a point far across the shape. The contact lines are curves that meet twice, and most likely it took the wrong meeting."
        return dict(design=d,root='T1',cause=c,ev=[])
    c=f"The {b}s of the crease and of the wall's edge meet almost edge to edge near {P(pts(er)[-1])}. They touch there instead of crossing cleanly, and in a spot {(region(er) or 1e-5)*1000:.3f} µm across scx cannot decide how the line between them runs."
    return dict(design=d,root='T4',cause=c,ev=[])

# ---------------------------------------------------------------- cube and ball
def cap(g,e):
    p=dict(R=15.0,x=0.0,y=0.0,z=0.0,s=1.0,blend='round'); p.update(g['fixed']); q=dict(p); q[g['swept']]=g['refused_at']; er=g['error']; op=g['scx_operation']; b=W[p['blend']]; v=g['swept']; s=q['s']
    d=f"A 20 mm cube intersected with a ball of radius {n(q['R'])} centred at ({n(q['x'])}, {n(q['y'])}, {n(q['z'])}). The arcs where the ball cuts the cube's faces get a {n(s)} mm {b}."
    E=events(p,v,g['works_below'],g['refused_at'],g['works_above']); used=[x for x in E if x[0]=='to_refused' and x[1]=='patch' and x[3]=='used']; gone=[x for x in E if x[0]=='to_refused' and x[1]=='patch' and x[3]=='vanishes']; back=[x for x in E if x[0]=='to_works']; ed=[x for x in E if x[0]=='to_refused' and x[1]=='edge' and x[3]=='used']; ev=[]
    un={'R':'the ball radius','x':'the ball offset','s':'the size'}[v]
    late=False
    if not used and not gone and op!='blend_crease' and v=='x':   # the change lies below the last working value: scx copes with it for a while
        E0=events(p,v,g['works_below']-1.2,g['refused_at'],g['works_above']); late=True
        used=[x for x in E0 if x[0]=='to_refused' and x[1]=='patch' and x[3]=='used']; gone=[x for x in E0 if x[0]=='to_refused' and x[1]=='patch' and x[3]=='vanishes']; back=[x for x in E0 if x[0]=='to_works']; E=E0
    if op=='blend_crease' and not used:
        rg=region(er); at=pts(er); c=''
        if v=='R' and q['R']<14.1421: c=f"The ball is just too small to reach the cube's edges (they are 14.142 mm from its centre), so the six rings on neighbouring faces come within a hair of each other and their {b}s cross in long, shallow lines. "
        elif v=='R': c="The ball only just reaches past the cube's edges (14.142 mm from its centre), so the cube edges between the arcs are very short and the blends use them up. Blends of neighbouring faces then have to be trimmed against each other. "
        elif ed: c=f"Here the {b}s have used up the short pieces of cube edge between two arcs (from {un} {n(ed[0][4])}), so the blends of neighbouring faces have to be trimmed against each other. "
        else: c=f"The {b}s of two neighbouring faces reach each other here and have to be trimmed against each other. "
        if 'thinner than the resolution' in er: c+="At this size one of the trimming faces falls within scx's tolerance of a face of the other blend. scx reads that as a wall too thin to exist and stops."
        elif 'merged point' in er or 'two answers' in er or 'missing' in er: c+="The trim line was found in pieces, but one piece ends at a point scx could not match with its neighbour. That is a loose end in its own bookkeeping."
        elif rg and at: c+=f"Near {P(at[-1])} the two surfaces run almost along each other. In a spot {rg*1000:.3f} µm across scx cannot decide how they cross, so it stops."
        else: c+="One of the pieces is a free-form surface and the search for the trim line did not finish."
        return dict(design=d,root='B2',cause=c,ev=ev)
    if used:
        ks=[x[2] for x in used]; c=f"The ball leaves a small three-cornered patch of its surface at the cube's corner{'s' if len(ks)>1 else ''} {', '.join(ks)}. The three {b}s around such a patch eat into it from all sides. The patch is used up at {un} {n(used[0][4])}"+(f". scx still copes with that up to {n(g['works_below'])}, then stops. " if late else f", and scx works up to {n(g['works_below'])}: the refusals start exactly there. ")+f"From then on the three {b}s must meet each other directly. "
        z=[x for x in back if x[3] in('used','vanishes')]
        if z and z[0][3]=='vanishes' and z[0][1]=='patch': c+=f"This lasts until {un} {n(z[0][4])}, where the cube's corner itself comes to lie inside the ball and there is no patch any more. "
        if z: ev.append(f"By calculation the next change of shape is at {un} {n(z[0][4])}, and scx builds again at {n(g['works_above'])}.")
        ev.append(f"By calculation the corner patch disappears at {un} {n(used[0][4])}; scx's last working value is {n(g['works_below'])}.")
    elif gone:
        c=f"At {un} {n(gone[0][4])} the cube corners {', '.join(x[2] for x in gone)} come to lie inside the ball, and the arcs that remain run on past them. {'scx copes with that up to '+n(g['works_below'])+', then stops. ' if late else 'The refusals start there. '}"
        z=[x for x in back+E if x[1]=='cut' and x[3]=='used']
        if z: c+=f"The refusals last until a little after the cube edge {z[0][2]} has been cut away entirely (at {n(z[0][4])}) and the {b}s beside it have parted. In between, {b}s of different heights share corners at that edge. "; ev.append(f"By calculation the shape changes at {n(gone[0][4])} and {n(z[0][4])}; the refused range is {n(g['first_refused'])} to {n(g['last_refused'])}.")
    else: c=f"The ball is off centre, so the arcs on neighbouring cube faces have different radii and their {b}s arrive at the shared cube edge at different heights. "
    c+="The ball sits at different distances from those faces, so the blends are unequal, and that is the case scx cannot close. "
    a=apart(er); at=pts(er)
    if op=='blend_corner_solve': c+=f"It still uses its formula for a normal corner at {P(at[0])}, although that corner has been eaten away, and the two contact lines end {n(round(a,3))} mm apart."
    elif op=='blend_unrolled': c+="Its rule for blends that meet over a used-up edge only takes two that are mirror images of each other, and it says so."
    elif op=='blend_via_setback': c+="It passes the corner to the general corner fill, which only takes rounds between two flat faces along a straight line. Here every blend lies between a flat face and the ball."
    elif op=='geom_empty': c+="At this size one arc's own two contact lines have crossed, so its strip has no length left. scx reports that as an impossible blend instead of dropping the arc and letting its neighbours meet."
    elif op=='blend_crease': c+=f"It does try to trim the blends against each other, but near {P(at[-1]) if at else 'the corner'} they run almost along each other and it cannot decide how they cross."
    elif 'EdgesOverlap' in er: c+="It does build a body, but its own checker finds two edges of one face lying on top of each other for 0.0064 mm along the cube's edge at x = 10, y = 10. The used-up patch was left in as a sliver."
    elif 'overlap on a face' in er: c+=f"It notices that the contact lines of two arcs cross on the face they share, at {P(at[0])}, and calls the size too large instead of cutting both blends off at that point."
    else: c+="It finds no way to close the corner and falls back on 'too large'."+(f" The {n(fits(er))} mm it offers instead is only the size at which the blends no longer reach each other." if fits(er) else '')
    return dict(design=d,root='B1',cause=c,ev=ev)

# ---------------------------------------------------------------- corner block
def block(g,e):
    p=dict(corner_size=15.0,cut_size=15.0,side_size=2.0,hole_size=1.0); p.update(g['fixed']); p[g['swept']]=g['refused_at']; er=g['error']; op=g['scx_operation']; own=g['refused_feature_size']; b=W[g['kind']]; s=p[own] if own in p else None
    if own==g['swept']: s=g['refused_at']
    s=s if s is not None else {'hole_size':1.0,'side_size':2.0}[own]; r=e['room']; pk=r.get('picks',[]); adj=[a[0] for a in r.get('adjacent',[])]; small=[x[0] for x in pk if x[0]<s]
    t=lambda k,z: 'left sharp' if p[k]=='none' else f"{'rounded' if W[p[k]]=='round' else 'chamfered'} {n(p[z])} mm"
    d=f"A 50 x 50 x 30 block: one upright corner {t('corner','corner_size')}, that corner cut back by two leaning planes, the edge between the planes {t('cut','cut_size')}, and an 18 mm hole down the corner. "
    d+=(f"The edges where the hole breaks out at the sides are {t('side','side_size')}. " if p['side']!='none' and own=='hole_size' else '')
    d+=f"Refused: the {n(s)} mm {b} on "+("the hole's upper rim." if own=='hole_size' else "the two edges where the hole breaks out through the sides.")
    where="the hole's upper rim" if own=='hole_size' else "the edges where the hole breaks out"
    geo=''
    if small: geo=f"The picked chain contains a piece only {min(small):.3f} mm long, much shorter than the {n(s)} mm {b}. "
    elif adj and adj[0]<2*s: geo=f"At the end of the chain, the edge it runs into is only {adj[0]:.3f} mm long, so the {n(s)} mm {b} has "+('almost no' if adj[0]<s else 'little')+" room to finish on it. "
    elif adj: geo=f"At its ends the {b} runs onto the block's earlier blends, and the shortest edge it meets there is {adj[0]:.2f} mm long. "
    T={'blend_unrolled':("The blend therefore has to run over that edge onto the next face. scx has this overflow step only for straight edges, and the edge here is a curve (a hole edge or the edge of an earlier round)." if 'not a line' in er else
        "The blend comes exactly level with the flat face where its walls end. scx cannot decide whether it stops there or runs past, and does not guess." if 'level with' in er else
        "The contact line leaves its face partway along the edge, and scx only handles a contact line that leaves at an end."),
     'geom_crossing':"The end of the blend lies across two faces whose shared edge should cut the blend's end once. The edge is nearly tangent to the blend, so it cuts it twice or not at all, and scx only builds the single crossing.",
     'geom_rib_needs_general':"The blend's end has to be cut off by a curved face. scx knows formulas for simple cases (a plane, a matching cylinder). This cut has none, and the general intersection for it is not connected yet.",
     'geom_rib_trace':f"The blend's end has to be cut off by a curved face. scx tries to follow the cut numerically, but near {P(pts(er)[-1]) if pts(er) else 'the end'} the two surfaces are almost tangent and it cannot decide how the line runs in a spot 0.01 µm across.",
     'trace_not_smooth':"scx takes the picked edges as one smooth chain, but follows it to a point where the direction jumps. The jump comes from the short piece or from the earlier blend's edge there, where the two edges meet almost, but not quite, smoothly.",
     'trace_roll_on':"The contact line crosses the edge of an earlier blend and should continue on the next face. scx says openly that this 'rolling on' is not built for this pair of faces.",
     'blend_crease':"The blends from both sides must be trimmed against each other. One of them is a free-form surface, and the search for the trim line lost its way.",
     'blend_via_setback':"The chain ends on a corner where the end face cuts only one of the two contact lines. scx passes this to the general corner fill, which does not take such a hole yet.",
     'blend_too_large':f"scx finds no way to end the blend there. It then searches smaller sizes and names {n(fits(er))} mm, simply the first size that no longer reaches the trouble spot.",
     'blend_rib':"The short edge that closes the blend's end finishes on neither contact line.",
     'blend_overflow':"The contact line leaves its face early, and scx cannot find with certainty which boundary edge it crosses there.",
     'geom_end_plane':"scx tries to close the end with the plane of the squarer of the two end faces, but one contact line does not reach that plane on its own face.",
     'geom_past_side_edge':f"The contact line runs past the end of that short edge onto the faces beyond. scx only ends a {b} inside the side edge, so it gives the edge's length ({n(fits(er))} mm) as the limit."}
    if op=='blend_finish':
        c=("scx builds the whole blend, but one edge ends 0.0000214 mm from its corner point and the limit is 0.00002 mm. It misses its own tolerance by 0.0000014 mm. The shape is there; the result was just not computed accurately enough." if 'e75' in er else "scx builds the whole blend, but one of its edges leaves the area on which the surface is defined, so its own check rejects the draft.")
        return dict(design=d,root='A2',cause=geo+c,ev=[])
    if not op:
        m=re.search(r'\b(geom_\w+|blend_\w+)',er)
        c="The contact line runs past the end of its side edge onto the faces beyond, and scx gives the length at which that starts as the limit." if 'runs past the end of its side edge' in er else f"scx gives no specific reason. It only says that the {b} is too large"+(f" and that {n(fits(er))} mm fits." if fits(er) else ".")+(" The step that fails is therefore not known for certain. "+("The very short piece is the most likely trigger." if small else "The most likely trigger is the end of the chain, where neighbouring files of this shape fail too."))
    else: c=T.get(op,'')
    return dict(design=d,root='A1',cause=(geo+c).strip(),ev=[],where=where)

# ---------------------------------------------------------------- loft
def loft(g,e):
    f=g['fixed']; op=g['scx_operation']; s=g['refused_at']; er=g['error']
    d=f"A loft from a square with concave sides ({n(f['sag'])} mm deep, {'each side in two pieces' if f['split']=='on' else 'each side in one piece'}, drawn starting from side {n(f['start'])}) to a circle. Its four corner edges get a {n(s)} mm round."
    if op=='trace_rail':
        m=re.search(r't in \[([-\d.e]+), ([-\d.e]+)\]',er); c=f"The loft's walls are free-form (NURBS) surfaces made of patches joined along inner lines ('knot lines'). The round's contact line runs almost along such a line and crosses it at a very flat angle"+(f" (at t = {float(m.group(1)):.4f} along the edge)" if m else '')+". scx has to prove each stretch of the contact line, and the proof needs both ends of the stretch on the same patch. At this size the crossing falls inside a stretch that is too short to split again, so the proof fails. The surface itself is smooth across that line."; root='L1'
    elif op=='trace_folds':
        c="At 4 mm sag the corner of the loft is almost a cusp and swells far outside the square (the trouble spot is at 27.85, 27.85, 9.97, for a square that reaches 10). scx follows the centre of the rolling ball and sees it move backwards for a moment, which would mean that the round folds over itself. A real fold gets worse as the ball grows, yet larger rounds build here. So this is a wobble in the computed path at a near-cusp, not a real fold."; root='L2'
    elif op=='blend_unrolled':
        c="Near the top circle, or at the swollen corner, the strip of wall beside the edge gets narrower than the round, so the round has to run over the next edge. scx has this overflow step only for straight edges, and here the edge is a curve."; root='L3'
    else:
        c="At its end the round has to be cut off by the loft's flat end face. The round here is a free-form surface, so there is no formula for the cut, and the general intersection for it is not connected yet."; root='L4'
    return dict(design=d,root=root,cause=c,ev=[])

# ---------------------------------------------------------------- hole rim over a round
def hole(g,e):
    p=dict(R=10.0,d=8.0,hx=10.0,second='chamfer'); p.update(g['fixed']); p[g['swept']]=g['refused_at']; R,dd=p['R'],p['d']; op=g['scx_operation']; b=W[p['second']]; er=g['error']
    d=f"A 50 x 50 x 10 block whose top-left edge is rounded {n(R)} mm, with a 10 mm hole centred {n(p['hx'])} mm in from the left. The hole's rim gets a {n(dd)} mm {b}."
    if R in(4.5,5.0):
        c=(f"The hole's edge is 5 mm from the left face and the {b} reaches 1 mm further, to 4 mm. The earlier round ends at {n(R)} mm, so the {b}'s contact line crosses from the flat top onto that round and back again. "
           +("The two crossing points lie so close together that scx gets a stretch with the same start and end value and stops." if R==4.5 else "Here the round's edge line is also exactly tangent to the hole's edge (both at 5 mm), so the rim only touches the round in one point and scx finds no clear place where the contact line leaves the top face.")+" Continuing a blend onto the next smooth face ('rolling on') is not built yet.")
        o=e['occ']; ev=[f"OpenCascade builds a valid body at the refused size (volume {o['volume']:.4f} mm³, {o['faces']} faces)."] if o.get('valid') else []
        return dict(design=d,root='H1',cause=c,ev=ev,conf='Strong' if ev else None)
    if R==9.5: return dict(design=d,root='H2',cause="The chamfer's foot runs down the earlier round, passes its lower end and goes on onto the left face. The case's own notes give this as valid but 'not yet built where the foot crosses onto the left face'. The 8.866 mm in the message is simply the last size whose foot stays on the round.",ev=["The maintainers' notes for this shape describe the expected solid and say this case is not built yet."],conf='Strong')
    return dict(design=d,root='H3',cause=("At exactly 10 mm the chamfer's foot on the hole's wall reaches the block's bottom and touches the hole's bottom circle in one point, tangentially. scx needs a clean crossing there and finds only a touch." if dd==10 else "The chamfer's foot on the hole's wall comes within 0.03 mm of the block's bottom, so it runs almost along the hole's bottom circle. scx builds the chamfer, but the face comes out folded over at that end and two of its edges stop moving forward, so its own checker rejects the body.")+(" The 9.97 mm in the message is just the last size before the touch." if dd==10 else ''),
        ev=["The maintainers list this as a known bug (row PF5548): 'every d up to 10.472 is expected to build', with a true volume of 20749.4388 mm³ at 10 mm."],conf='Proven')
def torus(g,e):
    return dict(design="A 20 mm cube trimmed to a cylinder of radius 10.5, with a round groove around its waist. Both rims of the groove get a 1.4 mm chamfer.",root='G1',cause="Each rim is a chain of arcs on the flat faces and on the cylinder. Where two arcs meet, their chamfers must be cut against each other. Near (-2.04, 9.01, 4.17) the two chamfer faces are almost tangent, so in a tiny spot scx cannot decide how the line between them runs. It then calls the size too large and names 1.378 mm as the largest that fits, which is false: it builds 1.45 mm itself.",ev=["OpenCascade also builds the 1.4 mm chamfer. Its volume differs by 10% of the material removed, because the two kernels measure this chamfer differently, so it only shows that the body exists."])

SC={
'chord-and-g2-rounds-lost-pin-and-hole-0.69.0-Chord-round-1.41.sc':dict(root='C1',design="A stepped block with a thin pin (radius 0.5) standing on the step, 0.5 mm from the foot of the wall. The inside edge at the foot gets a round of 1.41 mm chord width.",cause="The round grows across the step until it reaches the pin at a chord width of about 0.707 mm. Past that it should close around the pin. scx only knows two states: the round stops before the pin, or it covers the pin's foot completely (from about 2.13 mm). While the pin's circle is partly covered it says 'too large' and names 0.697 mm.",conf='Strong',ev=["The part of the pin that is covered at 1.41 mm is an ordinary union of two solids, so nothing about the shape is impossible."]),
'chord-and-g2-rounds-lost-pin-and-hole-0.69.0-G2-round-1.53125.sc':dict(root='C1',design="The same stepped block with a drilled hole (radius 0.5) in the step instead of a pin. The inside edge at the foot gets a 1.53 mm curvature-continuous (G2) round.",cause="The round runs over the hole's mouth. scx then builds it another way: it extends the step's face, makes the round and adds that material to the body. In that last union, one short piece of the line where the round meets the hole was not found, so the union failed.",conf='Strong',ev=["At 1.48 and 1.55 mm the same steps work and the volumes lie on one smooth curve (9006.18 and 9007.07 mm³)."]),
'g2-setback-corner-0.69.0-Fillet1-1.2.sc':dict(root='C2',design="A 20 mm cube with three edges at one corner rounded 1.2 mm and the corner filled by a smooth (G2) patch set back 7 mm.",cause="The corner patch has to fill a hole with 9 sides. The solver that makes the patch match its neighbours stops short of its accuracy target at this size ('patch_match_short'). It is a numerical convergence failure. The hole is the same kind at every size.",conf='Strong',ev=["It builds at 0.8, 1.0, 1.1, 1.15, 1.43, 1.55 and 1.7 mm, always with 10 faces, and the volume falls smoothly."]),
'ladder-07-fillets-021-corner-three-sequential-r5-r3-r2-partial-chain-Fillet3-2.2.sc':dict(root='C3',design="A box corner rounded in three steps: 5 mm on one top edge, 3 mm on the other, then 2.2 mm on the upright edge.",cause="The third round ends on the end faces of the first two. At 2.2 mm its contact line reaches the curved edge between them and has to run over it. scx has this overflow step only for straight edges.",conf='Strong'),
'narrow-shoulder-rounds-refused-0.69.0-Fillet1-8.8.sc':dict(root='C4',design="A rail 120 mm long with a 14 x 16 mm section, an arched shoulder and four holes. Its long edges get an 8.8 mm round.",cause="The rail is 14 mm wide and both long edges of that face are rounded, so at 7 mm the two rounds meet in the middle and the flat is used up. The refusals start at exactly 7.0 mm. That is the natural limit of this part, and most CAD systems stop there. What does not fit is that scx builds 10.475 and 10.5 mm again and refuses 11 mm: for overlapping rounds it cuts them against each other in some cases and not in others.",verdict='unclear',conf='Unclear',ev=["6.9875 mm builds and 7.0 mm is refused; 2 x 7 = 14 mm is the rail's width.","10.475 mm builds with 18 faces instead of 26. I did not verify that this large result is what a user would want."]),
't4812-spline-cut-sliver-rim-round-Fillet4-1.2.sc':dict(root='C5',design="A real customer part (ticket T-4812): a plate with a spline-shaped cut that leaves a thin sliver, whose rim is rounded 1.2 mm.",cause="The rim follows a spline and runs along a thin sliver. scx follows the centre of the rolling ball and near (-28.02, 53.20, 14.84) sees it move backwards, which would mean a fold. A real fold gets worse with a larger ball, but 1.3625 mm builds, so the fold is most likely a local wobble of the computed path. The number of faces changes from 8 to 10 across the gap, so a real change of shape also happens somewhere in this range.",conf='Likely'),
'thickened-loft-rim-round-0.69.0-Fillet1-0.2.sc':dict(root='C6',design="A 3.2 mm thick lofted shell with a 0.2 mm round on one long rim.",cause="The round ends on the narrow end wall of the shell, and the end has to be cut off by a curved face. Near (52.51, 60.23, 1.29) the round and that face are almost tangent, so scx cannot decide how the cut runs in a tiny spot. The gap is only 0.0025 mm wide.",conf='Strong',ev=["From 0.18 to 0.22 mm the volume falls smoothly (49792.477 to 49792.053 mm³); only the spot around 0.2 mm is refused."]),
'round-both-pieces-0.69.0-Rd-1.3.sc':dict(root='C7',design="A 60 x 30 x 20 block with a thin slanted bore (radius 0.602) that breaks through the middle of a top edge and splits it in two. One of the two pieces is picked for a 1.3 mm round, with the tangent chain off.",cause="The bore's opening is about 1.2 mm wide. The round is wider than that, so it cannot stop at the end of the picked piece: it would run across the opening into the other piece, which was not picked. SolidCraft's own test expects exactly this refusal. Only the wording is poor: it talks about trimming an edge at a corner instead of saying that the round runs into an edge that is not picked.",verdict='genuine',conf='Strong',ev=["SolidCraft's test for this file says: 'This build refuses the round, since it cannot stop at the end of the picked piece'.","The larger sizes that 'work' are suspicious: at 1.8 mm scx removes 41.1 mm³, the amount for both pieces (about 59 mm of edge), though only one 29.4 mm piece was picked."]),
}
def sc(g,e):
    f=g['file']; a=n(g['refused_at'])
    if f in SC: return dict(dict(ev=[]),**SC[f])
    if f.startswith('curvature-rounds'):
        k=pts(g['error'])[-1]; return dict(root='C2',design=f"A bar whose outline has an arc and a straight chord. The top rim (one arc edge and one straight edge) gets a {a} mm curvature-continuous (G2) round.",cause=f"Where the arc meets the chord, the two rounds are cut against each other along a mitre line. Curvature-continuous rounds are free-form surfaces that leave the top almost tangentially, so near the start of that line, at {P(k)}, they lie practically on top of each other. In a spot {region(g['error'])*1000:.3f} µm across scx cannot prove whether they cross once or not at all.",conf='Strong',ev=["SolidCraft's own test expects this design to rebuild to the same solid as an earlier release saved."])
    if f.startswith('cut-corner'): return dict(root='C3',design="A 20 mm cube with one upright edge chamfered 0.2 mm, then five edges at that corner rounded 0.3 mm with 'reduce to fit' switched on.",cause="At 0.3 mm the round is wider than the 0.2 mm chamfer face, but not yet wide enough (0.341 mm) to swallow it. scx has no corner builder for this in-between state and says so. With 'reduce to fit' on, SolidCraft should then fall back to a smaller size, as it does at 0.34375 mm, but here it passes the refusal on.",conf='Strong',ev=["0.2 mm and 0.34375 mm both give the identical body (7999.22397 mm³), so at 0.34375 mm the fallback works. At 0.3 mm it is not tried or not accepted.","OpenCascade builds the full 0.3 mm (7998.7548 mm³)."])
    if f.startswith('fillet-pin'): return dict(root='C1',design="A step 0.2 mm high with a square pin standing 0.5 to 0.9 mm from its edge. The step's top edge gets a 0.3 mm round.",cause="The round is larger than the step is high, so it has to roll over the foot of the step onto the face below. scx builds that from 0.5 mm up, when the round has reached the pin. Between 0.2 and 0.5 mm it says 'too large' and names the step's height as the limit.",conf='Proven',ev=["Exact volume at 0.3 mm: 4020.2925 mm³. The same formula matches scx's results at 0.2, 0.501, 0.51, 0.55, 0.6 and 1.0 mm to 5 decimals.","Found on the way: at 0.5 mm exactly scx does build, but the volume is wrong (4019.9435 instead of 4020.0391 mm³). The round ends exactly on the pin's face there. No error or warning is shown."])
    if f.startswith('fillets-1207'): return dict(root='C3',design=f"A bar with a round boss (radius 20). The arc at the boss's foot is rounded 2 mm, then the bar's top edge, which runs into that round, gets a {a} mm round.",cause="The bar's edge continues into the earlier round and along the boss, so the new round has to roll over that curved strip, which is only 2.9 mm wide. "+("Its contact line runs over the strip's curved edge, and scx has the overflow step only for straight edges." if '4.4' in f else "Its contact line runs off the strip into the boss. scx reads that as 'into the material beyond a wall' and calls the blend impossible, but the round simply ends against the boss."),conf='Strong',ev=["From 2.4 to 6.1 mm scx's volumes lie on one smooth curve, always with 10 faces, and OpenCascade's result at the refused size is within 0.6% of that curve."])
    if f.startswith('fillets-1390'):
        t={'6.9':('5635.3290',"The rim touches the bottom face"),'8.4':('5268.2088','')}[a]
        return dict(root='C8',design=f"A 20 mm cube with a 10 mm hole that just touches the cube's bottom face. The hole's rim gets a {a} mm chamfer.",cause=f"The hole touches the bottom exactly, so the chamfer cone runs out through the bottom, and at this size also through the sides. scx builds that at many sizes. At {a} mm it fails without giving a reason, falls back to 'too large' and names {n(fits(g['error']))} mm. This is a numerical failure, because a size 0.001% larger already builds.",conf='Proven',ev=[f"Exact volume at {a} mm: {t[0]} mm³. The same formula matches scx's working sizes to 0.004 mm³, and OpenCascade's body at {a} mm to 0.004 mm³."])
    if f.startswith('fillets-324'): return dict(root='C1',design="A 40 x 20 x 10 block with a 6 mm hole near one long edge. That edge gets a 9.2 mm round.",cause="The round covers the hole's mouth completely (the hole reaches 8.5 mm from the edge), while a strip of the flat top is still left behind it. scx would have to move the hole's opening from the flat top onto the round. It says that it does not do this when the opening is a separate loop inside the face. From 10 mm, when the whole flat is gone, it works again.",conf='Proven',ev=["Exact volume at 9.2 mm: 7017.3247 mm³. The same formula matches scx at 8, 8.5, 10.0125 and 11 mm to 0.0001 mm³."])
    if f.startswith('ski-holder'): return dict(root='C9',design=f"A slotted plate imported from STEP (585 faces). Every edge of the top face gets a {a} mm round.",cause="At several places along the slots an outside edge and an inside edge leave the same corner in the same direction, with the face between them narrowing to nothing. The outside round takes material away and the inside round adds it, so their contact lines cross before they reach the corner. scx's own documents list this arrangement as not built.",conf='Strong',ev=["SolidCraft's test for this design expects a solid (279971.766 mm³ at 0.1 mm).","The working sizes on both sides remove volume on one smooth curve."])
CASES={'post_cross_cut_seam':post,'sphere_box':sphere,'disc_rim_overflow':discf,'slanted_cut':slant,'box_sphere_cap':cap,'angled_corner_block':block,'concave_square_loft':loft,'hole_rim_over_round':hole,'torus_groove_rim':torus}
def cause(g,e): return CASES.get(g['case'],sc)(g,e)
