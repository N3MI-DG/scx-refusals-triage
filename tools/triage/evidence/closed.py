import json,math,os,subprocess,concurrent.futures as cf,gov
L=os.path.expanduser('~/Documents/scx-refusals/gaps/'); CLI=os.path.expanduser('~/git/solidcraft/target/release/solidcraft-cli'); q=1-math.pi/4
def sc(f,x):
    t=f"cl-{abs(hash((f,x)))}.json"; c=gov.run([CLI,'run','--in',L+f,'--json-out',t,'--quiet','--allow-errors','--param',f'gap_size={x!r} mm','--save',t+'.sc'],capture_output=True,text=True,timeout=50)
    R=json.load(open(t)); import zipfile; e=json.loads(zipfile.ZipFile(t+'.sc').read('cache/model.json'))['model']['features'][-1]; os.remove(t); os.remove(t+'.sc')
    return ('refused' if e.get('errored') else 'built'),[round(b['volume_mm3'] or 0,5) for b in R['bodies']],(e.get('error') or e.get('warning') or '')[:150]
def I(f,a,b,n=4000): h=(b-a)/n; return h*sum(f(a+(i+.5)*h) for i in range(n))
def pin(r):   # test's rule: round drops 1-sqrt, floor of the step at 0.2
    h=.2; u0=r if r<=h else math.sqrt(r*r-(r-h)**2); return 4020.48-10*(I(lambda u:r-math.sqrt(r*r-u*u),0,u0)+(r-u0)*h if r>h else q*r*r)
def pinkeep(r): h=.2; c=math.sqrt(r*r-(r-h)**2); return 4020.48-10*I(lambda u:r-math.sqrt(r*r-u*u),0,c)
def hole324(r):  # vertical hole r3 centred 5.5 in from the rounded edge, block 40x20x10
    drop=lambda y: 0 if y>=r else (10-min(10,(r-math.sqrt(max(0,r*r-(r-y)**2)))) if False else min(10,r-math.sqrt(max(0,r*r-(r-y)**2))))
    solid=8000-40*I(drop,0,min(r,20),20000); return solid-I(lambda y:2*math.sqrt(max(0,9-(y-5.5)**2))*(10-drop(y)),2.5,8.5,20000)
def ch1390(d):
    def area(R):   # disc R about (10,5) inside the 20x20 square
        return I(lambda x:max(0,min(20,5+math.sqrt(max(0,R*R-(x-10)**2)))-max(0,5-math.sqrt(max(0,R*R-(x-10)**2)))),max(0,10-R),min(20,10+R),2000)
    return 8000-math.pi*25*20-I(lambda t:area(5+d-t)-math.pi*25,0,d,400)
def both(r): return None
J=[('fillet-pin-on-low-step-0.69.0-Fillet1-0.3.sc',x,(pin(x),pinkeep(x) if x>.2 else None)) for x in(.2,.3,.5,.6,.8,1.0)]+[('fillets-324-fillet-over-hole-overlap-Fillet1-9.2.sc',x,(hole324(x),)) for x in(8.0,8.5,9.2,9.9,10.0,10.0125,11.0)]+[('fillets-1390-chamfer-hole-rim-touching-bottom-Chamfer1-6.9.sc',x,(ch1390(x),)) for x in(3.0,6.2,6.853125,6.9,7.171875,8.04375,8.4,8.484375)]+[('round-both-pieces-0.69.0-Rd-1.3.sc',x,(None,)) for x in(.5,1.0,1.3,1.8,2.5)]
with cf.ThreadPoolExecutor(4) as ex: R=list(ex.map(lambda j:sc(j[0],j[1]),J))
for j,r in zip(J,R): print(j[0][:44],j[1],'exact',[v and round(v,4) for v in j[2]],'scx',*r)
