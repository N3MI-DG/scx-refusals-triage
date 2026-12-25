import json,math,glob
def quad(f,a,b,n=2000):
    h=(b-a)/n; return h*sum(f(a+(i+.5)*h) for i in range(n))
# sphere_box vertical rounds: each upright corner loses what lies outside its own ball; blends that meet, meet in a line
def sb(w,d,r,n=900):
    H=0.0; dx=w/2/n; m=int(n*d/w); dy=d/2/m
    for i in range(n):
        x=(i+.5)*dx
        for j in range(m):
            y=(j+.5)*dy; out=False
            for sx in (-1,1):
                for sy in (-1,1):
                    u=w/2+sx*x; v=d/2+sy*y    # distance in from that corner's two sides
                    if u<r and v<r and (r-u)**2+(r-v)**2>r*r: out=True
            if out: H+=4*dx*dy*(13-math.sqrt(100-x*x-y*y))
    return 4266.0757-H
for r in (2.5,3.0,3.5,4.0): print('box 6x4 r',r,'union of the four rounds gives %.2f'%sb(6,4,r))
P={}
for f in glob.glob('../gaps/f-s*.json')+glob.glob('../gaps/d-s*.json'):
    for l in json.load(open(f)):
        if l['case']=='sphere_box' and l['size']=='fillet' and l['fixed'].get('w')==6.0 and l['fixed'].get('d')==4.0 and l['fixed'].get('edges','vertical')=='vertical':
            for x,r in l['points']:
                if r['ok']: P[x]=(round(r['volume'],2),r['faces'])
print({x:P[x] for x in sorted(P) if x in(2.5,3.0) or x>3})
# disc: rounded disc less the bite, r<=h : section integral; the round's depth at radius rho
def disc(R,h,b,r):
    def top(rho):
        if r<=h: c=R-r; return h if rho<=c else h-r+math.sqrt(max(0,r*r-(rho-c)**2))
        c=R-math.sqrt(r*r-(r-h)**2); return h if rho<=c else h-r+math.sqrt(max(0,r*r-(rho-c)**2))
    full=2*math.pi*quad(lambda q:q*top(q),0,R,40000)
    def bite(q):   # half angle of the bite's circle (centre at R) at radius q
        k=(q*q+R*R-b*b)/(2*q*R); return 2*math.acos(min(1,max(-1,k)))
    return full-quad(lambda q:q*bite(q)*top(q),R-b,R,40000)
G=json.load(open('../../../gaps/index.json')); F=json.load(open('facts.json')); T={}
for g in G:
    if g['case']=='disc_rim_overflow':
        p={'h':20.0,'b':10.0,'r':22.0,**g['fixed'],g['swept']:g['refused_at']}; lo=disc(50,p['h'],*( (g['works_below'],p['r']) if g['swept']=='b' else (p['b'],g['works_below'])))
        T[g['file']]=disc(50,p['h'],p['b'],p['r']); print(g['file'][18:60],'truth at refused %.4f'%T[g['file']],'| working size below: closed form %.4f, scx %.4f'%(lo,F[g['file']]['v_below']))
json.dump(T,open('disc_truth.json','w'))
for g in G:
    if g['case']=='disc_rim_overflow':
        p={'h':20.0,'b':10.0,'r':22.0,**g['fixed']}; p[g['swept']]=g['works_above']; print(g['file'][18:60],'above',g['works_above'],'closed %.4f scx %.4f'%(disc(50,p['h'],p['b'],p['r']),F[g['file']]['v_above']))
