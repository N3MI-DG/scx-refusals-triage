"""True volume of the cube-and-ball body with its arcs blended: star-shaped about the ball's centre, so V = 1/3 int rho^3 dw, each face's blend a surface of revolution about its own axis, blends that meet cut each other."""
import numpy as np, json, os, math
G=[g for g in json.load(open(os.path.expanduser('~/Documents/scx-refusals/gaps/index.json'))) if g['case']=='box_sphere_cap']; F=json.load(open('facts.json'))
import sys; N=int(os.environ.get('N','300')); ct=(np.arange(2*N)+.5)/N-1; ph=(np.arange(3*N)+.5)*2*math.pi/(3*N); st=np.sqrt(1-ct*ct); W=(1/N)*(2*math.pi/(3*N))
D=[st[:,None]*np.cos(ph)[None,:],st[:,None]*np.sin(ph)[None,:],np.repeat(ct[:,None],3*N,1)]
def vol(R,x,y,z,s,blend):
    rho=np.full(D[0].shape,float(R)); c=(x,y,z)
    for k in range(3):
        for sg in(1,-1):
            d=10-sg*c[k]
            if d>=R: continue
            h=sg*D[k]; p=np.sqrt(np.clip(1-h*h,0,None)); rho=np.where(h>1e-12,np.minimum(rho,d/np.maximum(h,1e-12)),rho)
            if not s: continue
            if blend=='round':
                a=(R-s)**2-(d-s)**2
                if a<=0: continue
                C=(math.sqrt(a),d-s); A=(C[0],d); B=(C[0]*R/(R-s),C[1]*R/(R-s))
            else:
                e=math.sqrt(R*R-d*d); A=(e-s,d); t=math.atan2(e,d)+s/R; B=(R*math.sin(t),R*math.cos(t))
            a1,a2=math.atan2(*A),math.atan2(*B); m=np.arctan2(p,h); m=(m>a1)&(m<a2)
            if blend=='round':
                b=p*C[0]+h*C[1]; q=b+np.sqrt(np.clip(b*b-(C[0]**2+C[1]**2-s*s),0,None))
            else:
                n=(B[1]-A[1],A[0]-B[0]); k0=n[0]*A[0]+n[1]*A[1]; q=k0/np.where(np.abs(n[0]*p+n[1]*h)<1e-9,1e-9,n[0]*p+n[1]*h)
            rho=np.where(m,np.minimum(rho,q),rho)
    return float((rho**3).sum()*W/3)
if __name__=='__main__':
    I0=sys.argv[1].startswith('0/') and print('R15 round 1: %.4f (known 7895.8874)  R14.2 round 1.5: %.4f (known 7720.7324)  R15 chamfer 2: %.4f (known 7652.1543)'%(vol(15,0,0,0,1,'round'),vol(14.2,0,0,0,1.5,'round'),vol(15,0,0,0,2,'chamfer')))
    T={}; I,M=map(int,sys.argv[1].split('/'))
    for g in G[I::M]:
        p=dict(R=15.0,x=0.0,y=0.0,z=0.0,s=1.0,blend='round'); p.update(g['fixed']); r=[]
        for v in(g['works_below'],g['refused_at'],g['works_above'],None):
            q=dict(p); 
            if v is not None: q[g['swept']]=v
            else: q[g['swept']]=g['refused_at']; q['s']=0
            r.append(vol(**q))
        f=F[g['file']]; T[g['file']]=dict(below=r[0],at=r[1],above=r[2],bare=r[3],scx_below=f['v_below'],scx_above=f['v_above']); print(g['file'][15:75],'refused solid %.3f'%r[1],'| below %.3f scx %.3f d %.4f | above %.3f scx %.3f d %.4f'%(r[0],f['v_below'],f['v_below']-r[0],r[2],f['v_above'],f['v_above']-r[2]))
    json.dump(T,open(f'ball_truth_{I}.json','w'),indent=1)
