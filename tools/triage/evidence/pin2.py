import sys; src=open('closed.py').read().split('J=[')[0]; exec(src)
f='fillet-pin-on-low-step-0.69.0-Fillet1-0.3.sc'
def want(r):   # with the pin's column kept
    d=lambda u:min(.2,r-math.sqrt(max(0,r*r-min(u,r)**2)))   # u measured from where the round leaves the top
    base=4020.48-10*I(d,0,r); a,b=max(0,r-.9),max(0,r-.5); return base+(.4*I(d,a,b) if b>a else 0)
X=[.21,.25,.35,.4,.45,.49,.499,.5,.501,.51,.55,.6,1.0]
with cf.ThreadPoolExecutor(5) as ex: R=list(ex.map(lambda x:sc(f,x),X))
for x,r in zip(X,R): print(x,'exact %.5f'%want(x),*r)
