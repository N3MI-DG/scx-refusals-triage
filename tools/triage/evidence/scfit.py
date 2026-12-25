import json,re,glob,collections
from join import *
sv=json.load(open('scvol.json')); pts=collections.defaultdict(dict)
for f,w,x,b in sv:
    if isinstance(b,list): pts[f][x]=b[-1][1] if 't4812' not in f else b[0][1]
for l in open('/dev/stdin'):
    pass
names={f[:44]:f for f in pts}
for f in glob.glob('w?.txt'):
    for l in open(f):
        m=re.match(r'(\S+) (\S+) built \[(.*?)\]',l)
        if m and m.group(1) in names and 'thick' not in l: pts[names[m.group(1)]][float(m.group(2))]=float(m.group(3).split(',')[-1])
import sys; sys.path.insert(0,'.')
def lag(P,x):
    s=0
    for a in P:
        t=P[a]
        for b in P:
            if b!=a: t*=(x-b)/(a-b)
        s+=t
    return s
out={}
for g in G:
    f=g['file']
    if f in pts and 'gaps/'+f in O and ev(f)['base']:
        e=ev(f); x=g['refused_at']; P=pts[f]; near=dict(sorted(P.items(),key=lambda k:abs(k[0]-x))[:5]); base=e['base']
        if len(near)==2: # removed ~ c r^2 between
            (a,va),(b,vb)=near.items(); ca,cb=(base-va)/a**2,(base-vb)/b**2; p=base-(ca+(cb-ca)*(x-a)/(b-a))*x*x
        else: p=lag(near,x)
        o=e['occ']; out[f]=dict(pred=p,base=base,occ=o.get('volume'),valid=o.get('valid'),n=len(near)); print(f[:80],x,'pred %.4f'%p,'occ',o.get('valid'),o.get('volume'),'base',base,'diff %% %.2f'%(100*(o['volume']-p)/abs(base-p)) if o.get('volume') and base else '')
json.dump(out,open('scfit.json','w'))
