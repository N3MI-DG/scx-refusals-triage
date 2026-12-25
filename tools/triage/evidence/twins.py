import json,glob,os,collections
G=json.load(open(os.path.expanduser('~/Documents/scx-refusals/gaps/index.json'))); FREE={'post_cross_cut_seam':'seam','sphere_box':'angle','concave_square_loft':'start','disc_rim_overflow':'at'}
D={'post_cross_cut_seam':dict(seam=0.0,rc=10.0,off=10.0,r=2.0,blend='round',wall='plain'),'sphere_box':dict(w=6.0,d=4.0,rise=3.0,sink=1.0,blend='round',fillet=1.0,angle=0.0,edges='vertical'),'concave_square_loft':dict(sag=2.0,split='on',start=0.0,side=0.0,top=0.0,bot=0.0),'disc_rim_overflow':dict(R=50.0,h=20.0,b=10.0,at=-8.34,r=22.0)}
ix=collections.defaultdict(dict)
for f in glob.glob('../gaps/f-*.json')+glob.glob('../gaps/d-*.json'):
    for l in json.load(open(f)):
        c=l['case']
        if c not in FREE: continue
        for x,r in l['points']:
            if r['ok']: p={**D[c],**l['fixed'],l['size']:x}; a=p.pop(FREE[c]); ix[(c,json.dumps(p,sort_keys=True))][a]=r['volume']
o={}
for g in G:
    c=g['case']
    if c in FREE:
        p={**D[c],**g['fixed'],g['swept']:g['refused_at']}; a=p.pop(FREE[c]); m=ix.get((c,json.dumps(p,sort_keys=True)),{}); m={k:v for k,v in m.items() if k!=a}
        o[g['file']]=dict(free=FREE[c],at=a,n=len(m),example=min(m,key=lambda k:abs(k-a)) if m else None,vmin=min(m.values()) if m else None,vmax=max(m.values()) if m else None)
json.dump(o,open('twins.json','w'),indent=1)
c=collections.Counter((next(g['case'] for g in G if g['file']==f),g2['n']>0) for f,g2 in o.items()); print(c)
for f,t in o.items():
    if not t['n']: print('no twin',f)
print('largest spread',max((t['vmax']-t['vmin'],f) for f,t in o.items() if t['n']))
