from capgeo import state
def events(p,var,lo,at,hi):
    """What changes between the working size below, the refused one and the working one above: [(text, value)]"""
    def f(v):
        q=dict(p); q[var]=v; t,e=state(q); o={}
        for k,(D,used,ex) in t.items(): o[('patch',k)]=used
        for k,(d1,d2,h2,r1,r2) in e.items():
            o[('cut',k)]=h2
            if h2>0: o[('edge',k)]=max(r1,r2)
        return o
    memo={}; f0=f
    def f(v):
        if v not in memo: memo[v]=f0(v)
        return memo[v]
    def flip(key,a,b):
        A=f(a).get(key,None); B=f(b).get(key,None)
        if A is None or B is None:   # patch or edge exists on one side only: find where it appears
            if A is None and B is None: return None
            for _ in range(50):
                m=(a+b)/2; M=f(m).get(key,None)
                if (M is None)==(A is None): a=m
                else: b=m
            return ('exists' if A is None else 'vanishes',(a+b)/2)
        if (A>0)==(B>0): return None
        for _ in range(50):
            m=(a+b)/2; M=f(m).get(key,1)
            if (M>0)==(A>0): a=m
            else: b=m
        return ('used' if A>0 else 'back',(a+b)/2)
    out=[]
    for a,b in((lo,at),(at,hi)):
        keys=set(f(a))|set(f(b))
        for k in sorted(keys):
            r=None; m0=a
            for i in range(1,41):   # walk, so that a change that is undone later on is seen as well
                m1=a+(b-a)*i/40; r=flip(k,m0,m1); m0=m1
                if r: break
            if r: out.append(('to_refused' if a==lo else 'to_works',k[0],k[1],r[0],round(r[1],4)))
    return out
if __name__=='__main__':
    from join import *
    for g in G:
        if g['case']!='box_sphere_cap': continue
        p=dict(R=15.0,x=0.0,y=0.0,z=0.0,s=1.0,blend='round'); p.update(g['fixed'])
        print(g['file'][15:62],g['works_below'],g['refused_at'],g['works_above'],'|',g['scx_operation'])
        E=events(p,g['swept'],g['works_below'],g['refused_at'],g['works_above']); import collections; c=collections.defaultdict(list)
        for w,t,k,h,v in E: c[(w,t,h,v)].append(k)
        for k,v in c.items(): print('     ',*k,v)
