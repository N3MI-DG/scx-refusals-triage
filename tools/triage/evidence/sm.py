import sys; exec(open('closed.py').read().split('J=[')[0])
I,N=map(int,sys.argv[1].split('/'))
D={'fillets-1207-fillet-bar-top-edge-after-boss-arc-round-Fillet2-4.4-blend-unrolled.sc':[2.4,2.8,3.1,3.3,5.55,5.8,6.1],
'ladder-07-fillets-021-corner-three-sequential-r5-r3-r2-partial-chain-Fillet3-2.2.sc':[1.7,1.9,2.05,2.13,2.28,2.4,2.6],
'g2-setback-corner-0.69.0-Fillet1-1.2.sc':[.8,1.0,1.1,1.15,1.43,1.55,1.7],
'thickened-loft-rim-round-0.69.0-Fillet1-0.2.sc':[.18,.19,.198,.202,.21,.22],
'narrow-shoulder-rounds-refused-0.69.0-Fillet1-8.8.sc':[6.0,6.5,6.95,7.5,7.95,8.05,10.5,11.0],
'chord-and-g2-rounds-lost-pin-and-hole-0.69.0-G2-round-1.53125.sc':[1.3,1.4,1.48,1.55,1.65],
'chord-and-g2-rounds-lost-pin-and-hole-0.69.0-Chord-round-1.41.sc':[.5,.69,.705,2.15,2.4,2.8],
'fillet-pin-on-low-step-0.69.0-Fillet1-0.3.sc':[.499999,.5,.500001,.50001,.5001]}
J=[(f,x) for f,X in D.items() for x in X][I::N]
def go(j):
    try: return sc(*j)
    except Exception as e: return (type(e).__name__,)
import concurrent.futures as cf
with cf.ThreadPoolExecutor(2) as ex:
    for j,r in zip(J,ex.map(go,J)): print(j[0][:44],j[1],*r,flush=True)
