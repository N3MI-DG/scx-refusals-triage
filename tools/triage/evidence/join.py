import json,os,glob,re,math
L=os.path.expanduser('~/Documents/scx-refusals/')
def md(p):
    o={}
    for f in sorted(glob.glob(p)):
        x=json.load(open(f)); o.update(x if isinstance(x,dict) else dict(x))
    return o
G=json.load(open(L+'gaps/index.json')); A=json.load(open(L+'index.json')); F=md('facts.json'); P=md('picks.json'); T=md('twins.json'); R=md('room_?.json'); O=md('o/?.json'); BT=md('ball_truth_?.json'); DT=md('disc_truth.json')
S={}
for d in 'vs':
    for k,r in md(d+'/?.json').items():
        a,b=k.rsplit('|',1); S.setdefault(a,{})[b]=r
def ev(f):
    e=S.get(f) or S.get('gaps/'+f) or {}; o=O.get(f) or O.get('gaps/'+f) or {}; fa=F.get(f,{}); r=R.get(f) or R.get('gaps/'+f) or {}
    run=(o.get('runs')or[{}])[0]; b=(o.get('base')or{}).get('base_volume'); vp=fa.get('v_predicted')
    occ=(run['volume']-vp)/abs(b-vp) if run.get('valid') and vp and b and abs(b-vp)>1e-9 else None
    return dict(sizes=e,occ=run,base=b,occrel=occ,facts=fa,room=r)
if __name__=='__main__':
    import sys
    for g in G:
        if g['case'] not in sys.argv[1:]: continue
        e=ev(g['file']); fa=e['facts']; f=g['file']
        ok=' '.join(k.replace('size*','').rstrip('0') for k,x in e['sizes'].items() if x.get('ok')); nt=len(e['sizes'])
        er=g['error']; m=re.search(r'\(blend_[a-z_]+\)|\(geom_\w+\)|\(trace_\w+\)',er); w=re.search(r'(?:witness: Point3 \{ x: (\S+), y: (\S+), z)|\(([-\d.e]+), ([-\d.e]+), ([-\d.e]+)\)',er)
        ap=re.search(r'are ([\d.e-]+) mm apart',er); fits=re.search(r'largest \w+(?: \w+)? that fits is ([\d.]+)',er)
        ang=''
        if w and w.group(1): ang='ang %.2f'%math.degrees(math.atan2(float(w.group(2)),float(w.group(1))))
        elif w: ang='at '+','.join('%.2f'%float(w.group(i)) for i in(3,4,5))
        print(f[:88],'|',g['works_below'],g['refused_at'],g['works_above'],'| r',g['refused_feature_size'],'|',m.group(0) if m else er[:30],ang,'apart '+ap.group(1)[:6] if ap else '','fits '+fits.group(1) if fits else '','| pk',P.get(f),'fc',fa.get('f_below'),fa.get('f_above'),'rel',('%.1g'%fa['rel']) if fa.get('rel') is not None else '-','occ',e['occ'].get('valid'),('%.2f%%'%(100*e['occrel'])) if e['occrel'] is not None else '','| ok:',ok,'/',nt,'| room',[a[0] for a in e['room'].get('room',[])][:1])
