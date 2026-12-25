"""triage.py EVIDENCE_DIR: writes ../../TRIAGE.md, ../../triage/*.md and ../../triage.csv from causes.py, library.py and the measured evidence."""
import sys, os, json, re, csv, collections
sys.dont_write_bytecode=True; EV=os.path.abspath(sys.argv[1]); HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE)); sys.path[:0]=[HERE,EV]; os.chdir(EV)
import join; from causes import cause, fits, n; from library import LIB
VN={'genuine':'Genuine','wrong':'Wrong refusal','not built':'Not built yet','unclear':'Unclear'}
RT={'P1':('The post\'s seam runs under the blend','A blend crosses the line where a round post\'s surface closes on itself, and scx does not split or move that line correctly.'),
'P2':('The post\'s seam ends beside a corner','The seam splits off a tiny piece of edge next to a corner, and scx mistakes the seam point for a corner of its own.'),
'P3':('Two end points coincide at one cutter size','A short closing edge finds neither contact line at one exact proportion.'),
'S1':('The ball\'s seam runs through a corner blend','As with the post: the seam lies under the corner blend.'),
'S2':('Overlapping rounds between two working sizes','Rounds over half the box\'s width overlap. scx allows it at 3 and 4 mm but not between.'),
'S3':('Rounds of one loop must trim each other','Two rounds run almost along each other and the trim line is not found.'),
'D1':('Exact coincidences on the disc','Round, bite and thickness equal each other (or differ by microns), and scx\'s case rules leave a hole there.'),
'D2':('A false size limit from the bite','scx stops because the round passes over the whole bite, although larger rounds work.'),
'T1':('Wrong meeting point at the corner of the flat top','Two contact lines meet twice and scx takes the far meeting.'),
'T2':('The cut comes down to the base\'s rim','The blend must run over a round rim onto the base, which is not built.'),
'T3':('A sliver of flat top that the blend should swallow','scx tries to fit the blend onto a face a few hundredths of a mm wide.'),
'T4':('Two rounds touch along their mitre','Near tangency: the line between two rounds cannot be proven.'),
'B1':('A corner patch of the ball is used up','Three unequal blends must meet where a small patch has vanished. scx only closes equal ones.'),
'B2':('Neighbouring blends must trim each other','Two blends run almost along each other and the trim line is not found.'),
'A1':('Hole rim or side edges running onto earlier blends','The blend\'s end meets very short or nearly tangent edges left by earlier blends.'),
'A2':('The finished draft misses a tolerance','scx builds the blend, then rejects it for a tiny inaccuracy.'),
'L1':('Contact line along an inner line of a free-form wall','A proof fails at a patch boundary of a NURBS surface.'),
'L2':('A false fold at a near-cusp','The ball\'s path wobbles and scx reads it as a fold.'),
'L3':('Overflow over a curved edge','The overflow step exists only for straight edges.'),
'L4':('End cut without a formula','A free-form round cut by an end face needs an intersection that is not connected yet.'),
'H1':('Rim blend rolling onto an earlier round','Continuing onto the next smooth face is not built.'),
'H2':('Chamfer foot passing onto the next face','The foot crosses onto the left face; documented as not built.'),
'H3':('Chamfer foot touching the bottom circle','Known bug PF5548: a tangential touch where scx needs a crossing.'),
'G1':('Mitre of two chamfers on the groove','Near tangency, reported as a false size limit.'),
'C1':('A pin or hole in the way of a round','scx handles "before it" and "past it", but not all states between.'),
'C2':('Smooth (G2) rounds and patches at corners','The mitre or patch between free-form surfaces is not proven or does not converge.'),
'C3':('Overflow at a corner or curved edge','The round must run over a curved edge or a face of about its own width.'),
'C4':('Rounds as wide as the part','The two rounds use up the flat between them.'),
'C5':('Ball path folding along a spline','A local fold is seen in the path of the ball.'),
'C6':('End cut nearly tangent','The cut at the round\'s end is nearly tangent to it.'),
'C7':('A round wider than the gap beside it','The round cannot stop at the end of the picked piece.'),
'C8':('Hole touching the bottom face','A numerical failure at single sizes, reported as a false size limit.'),
'C9':('An outside and an inside edge leaving in one direction','Their rounds\' contact lines cross before the corner; not built.'),
'L-pole':('Edge ending at a sphere\'s pole','A point with many coordinates is read as a gap.'),'L-wall':('Round larger than the wall or face allows','A real size limit.'),'L-input':('Impossible chamfer input','A real input error.'),'L-smooth':('Smooth edge picked','Nothing to round.'),'L-setback':('Setback too short','A real limit of the corner patch.'),'L-curv':('Round larger than the curve it follows','A real limit of curvature.'),'L-chain':('Edge continues smoothly into one that is not picked','The round cannot stop there.'),
'L-apex':('Automatic setback too short at a tip','The message asks for a setting that is not accepted.'),'L-tilt':('Round at the foot of a tilted boss','The end passes a short side edge.'),'L-ring':('A flat ring of zero width','scx keeps a face it should drop.'),'L-fill':('Corner fill that takes only flat faces and straight edges','A missing feature.'),'L-option':('Option not combined yet','No geometry involved.'),'L-pocket':('Round ending on two others','Only one kind of end crossing is built.')}
def msgq(er,verdict,contra):
    if verdict=='genuine': return 'accurate'
    if contra: return 'misleading: larger sizes than it names do build'
    if er.startswith('too large') and re.search('unported',er): return "misleading headline ('too large'); the text in brackets, 'not built', is the real reason"
    if er.startswith('too large'): return "misleading: the size is not what stops it" if fits(er) else "misleading: 'too large' with no reason or limit given"
    if re.search('unported|not intersected yet',er): return 'honest: it says scx cannot build this'
    if er.startswith('invalid input'): return "misleading: 'invalid input', but the input is fine"
    if er.startswith('refused:'): return 'wrong: it says the blend is impossible'
    if 'the check refuses' in er: return 'technical: scx built a faulty body and its checker caught it'
    return 'technical: an internal failure, with no reason a user can act on'
def gap(g):
    f=g['file']; e=join.ev(f); pk=join.P.get(f); e['picks']=pk; er=g['error']; c=cause(g,e); fa=e['facts']; ev=[]; lvl=1
    lo,hi=g['works_below'],g['works_above']; name=g['swept']; own=g['refused_feature_size']==name or g['refused_feature_size']=='gap_size'
    ev.append(f"scx builds the same design at {name} = {n(lo)} and at {n(hi)}; it refuses from {n(g['first_refused'])} to {n(g['last_refused'])}.")
    t=join.T.get(f)
    if f in('sphere-box-fillet-0.25-all-30.0-blend-loop.sc','sphere-box-fillet-0.25-both-30.0-blend-loop.sc'): ev.append("The same solid builds with the box at 10°, 45° and 90° instead of 30°, each time with the same volume. The solid itself is the same at every angle, so the refusal cannot be right."); lvl=3
    elif t and t['n']:
        k=t['n']; at=f"for example {n(round(t['example'],3))}"; vol=f"always with volume {t['vmin']:.4f} mm³"
        ev.append({'seam':f"The same solid builds when the cut is turned to another angle about the post ({at}°; {k} working angle{'s' if k>1 else ''} found), {vol}. Only the post's seam lies elsewhere on it, so the refusal cannot be right.",
          'angle':f"The same solid builds when the box is turned to another angle on the ball ({at}°; {k} working angle{'s' if k>1 else ''} found), {vol}. Only the ball's seam lies elsewhere on it, so the refusal cannot be right.",
          'start':f"The same solid builds when the square is drawn starting from another side ({at.replace('example','example side')}), {vol}. So the refusal cannot be right."}[t['free']]); lvl=3
    if f in join.DT: ev.append(f"Exact volume by formula: {join.DT[f]:.4f} mm³ (the rounded disc minus the bite). The same formula matches scx's working sizes on both sides to about 0.005 mm³."); lvl=3
    b=join.BT.get(f)
    if b: ev.append(f"I integrated the intended solid numerically: {b['at']:.2f} mm³ at the refused size. The same calculation matches scx at the two working sizes to {max(abs(b['scx_below']-b['below']),abs(b['scx_above']-b['above'])):.2f} mm³ (the blends remove {b['bare']-b['at']:.1f} mm³)."); lvl=max(lvl,2)
    same=pk and len(set(pk))==1
    chamrim=g['case']=='angled_corner_block' and g['kind']=='chamfer' and g['refused_feature_size']=='hole_size'
    if fa.get('rel') is not None and fa.get('v_predicted') and not fa.get('constant') and g['swept'] not in('seam','angle'):
        q=fa['rel']
        if q<=.002: ev.append(f"The volumes of the working sizes on both sides lie on one smooth curve (misfit {100*q:.2g}% of the change across it), so the shape passes smoothly through the refused range."); lvl=max(lvl,2)
        elif lvl<2: ev.append(f"The volumes on both sides do not join up smoothly (misfit {100*q:.2g}%), because the shape changes in between. That makes this argument weaker here.")
    if re.search(r'loft-side-(0\.8|2\.2|2\.7)-off',f): ev.append('Drawing the square from any of its four sides gives the same refusal, so the starting side is not the trigger here.')
    o=e['occ']; x=e['occrel']
    if x is not None and abs(x)<=.02: ev.append(f"OpenCascade, an independent CAD kernel, builds it: {o['volume']:.4f} mm³ against {fa['v_predicted']:.4f} mm³ expected."); lvl=max(lvl,2)
    elif x is not None and abs(x)<1 and not any('OpenCascade' in s for s in c['ev']): ev.append(f"OpenCascade also builds a valid body, but its volume differs by {abs(100*x):.0f}% of the material removed, so I only count it as weak support.")
    if chamrim: ev.append("scx's volumes for chamfers on this rim are known to be wrong even where they build (scx docs: chamfer-open-chain-one-offset). So I judged only whether the chamfer can exist, not its volume.")
    S=e['sizes']; near=[k[5:] for k,r in S.items() if k.startswith('size*') and r.get('ok') and abs(float(k[5:])-1)<.002]; big=[float(k[5:]) for k,r in S.items() if k.startswith('size*') and r.get('ok') and float(k[5:])>1.05]
    if near: ev.append(f"Changing the refused feature's size by only {' or '.join(sorted({('%+.4g%%'%(100*(float(k)-1))) for k in near}))} makes it build. A real limit does not behave like that."); lvl=max(lvl,2)
    if big: ev.append(f"On the very same body, larger sizes build ({', '.join('%g'%k for k in sorted(big))} times the refused size).")
    contra=bool(fits(er)) and (bool(big) or (own and hi>fits(er)))
    if contra: ev.append(f"The message says {n(fits(er))} mm is the largest that fits. That is wrong: "+(f"{n(hi)} mm builds." if own else "larger sizes build on this very body."))
    v=c.get('verdict') or ('not built' if re.search('unported|not intersected yet|unsupported',er) else 'wrong')
    conf=c.get('conf') or ['','Likely','Strong','Proven'][lvl]
    cv={'Unclear':0,'Likely':1,'Strong':2,'Proven':3}
    if v!='unclear' and c.get('conf') and not c.get('verdict') and lvl>cv[conf]: conf=['','Likely','Strong','Proven'][lvl]
    own_ev=c['ev']
    mq=msgq(er,v,contra) if c['root']!='C7' else 'poor wording: it should say the round runs into an edge that is not picked'
    if c['root']=='C4': mq='it gives no limit; naming 7 mm (half the width) would help'
    return dict(file='gaps/'+f,group=g['case'] if g['case'] in RCASE else 'solidcraft-designs',verdict=v,confidence=conf,root=c['root'],message=er,design=c['design'],cause=c['cause'],evidence=own_ev+ev,quality=mq,code=g['scx_operation'],works_below=lo,refused_at=g['refused_at'],works_above=hi,swept=name)
RCASE={'post_cross_cut_seam':'Post cut across by a cylinder','angled_corner_block':'Angled corner block','box_sphere_cap':'Cube cut to a ball','slanted_cut':'Cone cut by a slanted plane','sphere_box':'Box standing out of a ball','concave_square_loft':'Loft from a concave square to a circle','disc_rim_overflow':'Disc with a bite in its rim','hole_rim_over_round':'Hole rim over an earlier round','torus_groove_rim':'Groove around a trimmed cube'}
rows=[]
for a in join.A:
    k=os.path.basename(a['file'])[:-3]; v,conf,root,d,c,evs,q=LIB[k]
    rows.append(dict(file=a['file'],group='library',verdict=v,confidence=conf,root=root,message=a['error'],design=d,cause=c,evidence=evs,quality=q,code=a.get('scx_operation',''),works_below='',refused_at=a['size'],works_above='',swept=''))
rows+=[gap(g) for g in join.G]
for r in rows:
    for k in('design','cause'): r[k]=re.sub(r'\b([Aa]) (?=8(?:\.\d+)? mm|8\.|11(?:\.\d+)? mm|18(?:\.\d+)? mm)',r'\1n ',r[k])
json.dump(rows,open('rows.json','w'),indent=1)
if __name__=='__main__':
    C=collections.Counter; print(C(r['verdict'] for r in rows),C(r['confidence'] for r in rows)); print(C((r['verdict'],r['confidence']) for r in rows)); print(sorted({r['root'] for r in rows}-set(RT)))
    for k,x in sorted(C((r['root'],r['verdict'],r['confidence']) for r in rows).items()): print(k,x)
    print(C(r['quality'] for r in rows if r['group']!='library'))

# ------------------------------------------------------------------ writing
A2={'library':'The 41 library designs','solidcraft-designs':"SolidCraft's own designs, sizes between two that build",**RCASE}
def slug(f): return re.sub(r'[^a-z0-9 -]','',os.path.basename(f).lower()).replace(' ','-')
def entry(r):
    L=[f"### {os.path.basename(r['file'])}",'',f"**{VN[r['verdict']]}**"+(f" ({r['confidence'].lower()})" if r['verdict']!='unclear' else '')+f" · file `{r['file']}`",'',r['design'],'','**Message**','','```text',r['message'].strip(),'```','',f"**What caused it.** {r['cause']}",'','**Why this verdict**','']+[f'- {x}' for x in r['evidence']]+['',f"**The message itself:** {r['quality']}.",'']
    return '\n'.join(L)
C=collections.Counter; os.makedirs(ROOT+'/triage',exist_ok=True); order=['library','solidcraft-designs']+sorted(RCASE)
vo=['genuine','wrong','not built','unclear']
for gname in order:
    R=[r for r in rows if r['group']==gname]; c=C(r['verdict'] for r in R); rc=C(r['root'] for r in R)
    L=[f"# {A2[gname]}",'',f"{len(R)} refused files: "+', '.join(f"{c[v]} {VN[v].lower()}" for v in vo if c[v])+'. What the verdicts mean is explained in [TRIAGE.md](../TRIAGE.md).','','| Root cause | Files |','|---|---|']+[f"| {RT[k][0]}: {RT[k][1]} | {m} |" for k,m in rc.most_common()]+['']
    for k,_ in rc.most_common():
        L+=[f"## {RT[k][0]}",'']
        for r in R:
            if r['root']==k: L.append(entry(r))
    open(f'{ROOT}/triage/{gname}.md','w').write('\n'.join(L))
with open(ROOT+'/triage.csv','w',newline='') as h:
    w=csv.writer(h); w.writerow(['file','verdict','confidence','root_cause','scx_operation','swept','works_below','refused_at','works_above','message_quality','message','cause','details'])
    for r in rows: w.writerow([r['file'],VN[r['verdict']],r['confidence'],RT[r['root']][0],r['code'],r['swept'],r['works_below'],r['refused_at'],r['works_above'],r['quality'],r['message'],r['cause'],f"triage/{r['group']}.md#{slug(r['file'])}"])
tot=C(r['verdict'] for r in rows); lib=C(r['verdict'] for r in rows if r['group']=='library'); gp=C(r['verdict'] for r in rows if r['group']!='library'); cf=C((r['verdict'],r['confidence']) for r in rows)
fl=[r for r in rows if r['quality'].startswith('misleading: larger')]
M=['# Triage of the refused fillets and chamfers','',f"{len(rows)} refused files: the 41 library designs and the 385 sizes refused between two sizes that build. Each one has its own entry with the exact message, the cause and the reasons for the verdict. The three designs in `silent/` are not refusals and are not covered.",'','## Verdicts','','| Verdict | Meaning | Library | Between working sizes | All |','|---|---|---|---|---|',
 f"| Genuine | The request cannot be built as asked, so refusing is right. | {lib['genuine']} | {gp['genuine']} | {tot['genuine']} |",
 f"| Wrong refusal | The part can exist. scx says it cannot, names a false limit, or fails on an internal error. | {lib['wrong']} | {gp['wrong']} | {tot['wrong']} |",
 f"| Not built yet | The part can exist, and scx says that it cannot build it (\"unported\", \"not intersected yet\"). | {lib['not built']} | {gp['not built']} | {tot['not built']} |",
 f"| Unclear | The evidence points both ways. | {lib['unclear']} | {gp['unclear']} | {tot['unclear']} |",'',
 'How sure each verdict is:','','- **Proven**: the same solid builds in another orientation, there is an exact formula or a documented true volume, or the limit follows directly from the dimensions.','- **Strong**: an independent calculation or CAD kernel agrees, the volume runs smoothly through the refused range, or a tiny size change makes it build.',"- **Likely**: only indirect evidence, such as working sizes on both sides or what the maintainers' tests expect.",'','| Verdict | Proven | Strong | Likely |','|---|---|---|---|']+[f"| {VN[v]} | {cf[(v,'Proven')]} | {cf[(v,'Strong')]} | {cf[(v,'Likely')]} |" for v in vo[:3]]+['',
 '## The genuine refusals','']+[f"- [{os.path.basename(r['file'])}](triage/{r['group']}.md#{slug(r['file'])}): {RT[r['root']][0].lower()}" for r in rows if r['verdict']=='genuine']+['',
 '## Root causes','','| Root cause | What goes wrong | Files | Verdicts |','|---|---|---|---|']
for k,m in C(r['root'] for r in rows).most_common():
    c=C(r['verdict'] for r in rows if r['root']==k); M.append(f"| {RT[k][0]} | {RT[k][1]} | {m} | {', '.join(f'{c[v]} {VN[v].lower()}' for v in vo if c[v])} |")
M+=['','## Points to know','',
 f"- **Do not trust \"the largest that fits is N\".** In {len(fl)} files a larger size than N builds.",
 "- **\"Too large\" is often not about size.** When scx cannot build a blend it tries smaller sizes and reports the first one that works as the limit.",
 "- **Two results that build look wrong.** `gaps/fillet-pin-on-low-step-0.69.0-Fillet1-0.3.sc` set to exactly 0.5 mm builds with a volume 0.096 mm³ too small and no warning. `round-both-pieces-0.69.0` at about 1.76 mm and above rounds both pieces of an edge although only one was picked.",
 "- **Many files share a cause.** The post's seam alone is behind 92 files, in two forms: a blend that crosses it, and a seam that ends beside a corner.",'',
 '## Limits of this triage','',
 "- The causes come from scx's error codes, its source comments and documents, and measurements on the refused bodies. I did not step through the kernel in a debugger, so the exact failing line of code is not identified.",
 "- For the sizes between two working ones, a working neighbour on each side is itself the main reason to doubt the refusal. It is strong evidence, not proof, unless the entry says so.",
 "- OpenCascade results count only where its body is valid and its volume agrees within 2%. It does not detect every self-crossing body.",
 "- For overlapping blends I used scx's own rule (they cut each other in a sharp line). A CAD system with a stricter rule would call some of these refusals fair.",'',
 '## All entries','']+[f"- [{A2[k]}](triage/{k}.md) ({sum(r['group']==k for r in rows)})" for k in order]+['- [triage.csv](triage.csv): one line per file, for sorting and filtering','','Written by `tools/triage/triage.py` from the measurements in `tools/triage/evidence/`, for SolidCraft c89d3e60fb with scx 5b4f230ebd.','']
open(ROOT+'/TRIAGE.md','w').write('\n'.join(M))
