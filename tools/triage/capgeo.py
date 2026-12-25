import math,itertools
def state(p):
    R,s=p['R'],p['s']; c=(p['x'],p['y'],p['z']); rd=p['blend']=='round'
    d={(k,g):10-g*c[k] for k in range(3) for g in(1,-1)}; nm=lambda f:('-' if f[1]<0 else '+')+'xyz'[f[0]]
    def hp(D): return (D-s)*R/(R-s) if rd else R*math.cos(math.acos(min(1,max(-1,D/R)))+s/R)
    def rail(D): 
        v=(R-s)**2-(D-s)**2 if rd else None
        return (math.sqrt(v) if v>0 else -1) if rd else math.sqrt(max(0,R*R-D*D))-s
    tri={};edge={}
    for g in itertools.product((1,-1),repeat=3):
        D=[d[(k,g[k])] for k in range(3)]
        if sum(x*x for x in D)>R*R and all(x<R for x in D):
            tri[''.join(nm((k,g[k])) for k in range(3))]=(D, sum(hp(x)**2 for x in D)-R*R, sum(x*x for x in D)-R*R)
    for a,b in itertools.combinations(range(3),2):
        for ga in(1,-1):
            for gb in(1,-1):
                D1,D2=d[(a,ga)],d[(b,gb)]
                if D1<R and D2<R:
                    h2=R*R-D1*D1-D2*D2; r1=rail(D1)**2-D2**2 if rail(D1)>0 else -1; r2=rail(D2)**2-D1**2 if rail(D2)>0 else -1
                    edge[nm((a,ga))+nm((b,gb))]=(D1,D2,h2,r1,r2)
    return tri,edge
def sig(p):
    t,e=state(p); return ({k for k,v in t.items() if v[1]<=0},{k for k,v in e.items() if v[2]>0 and v[3]<=0 and v[4]<=0},{k for k,v in e.items() if v[2]>0 and (v[3]<=0)!=(v[4]<=0)},{k for k,v in e.items() if v[2]<=0})
if __name__=='__main__':
    from join import *
    for g in G:
        if g['case']!='box_sphere_cap': continue
        p=dict(R=15.0,x=0.0,y=0.0,z=0.0,s=1.0,blend='round'); p.update(g['fixed']); o=[]
        for v in(g['works_below'],g['refused_at'],g['works_above']):
            q=dict(p); q[g['swept']]=v; o.append(sig(q)); 
        print(g['file'][15:60],g['works_below'],g['refused_at'],g['works_above'])
        for n,x in zip(('below','at','above'),o): print('    ',n,'triangles gone',sorted(x[0]),'| edges used',sorted(x[1]),'| one side',sorted(x[2]),'| cut away',len(x[3]))
