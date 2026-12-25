import json,subprocess,sys,os
cli,G,sh=sys.argv[1:4]; i,n=map(int,sh.split('/')); R=json.load(open(G+'/index.json')); T=[(r['file'],r['error']) for r in R]+[(f,None) for r in R for f in r['neighbours'].values()]
bad=0; T=T[i::n]
for f,e in T:
    p=subprocess.run([cli,'eval',os.path.join(G,f),'--quiet'],capture_output=True,text=True)
    ok=(p.returncode==0) if e is None else (p.returncode!=0 and e[:60] in p.stderr)
    if not ok: bad+=1; print('BAD',f,p.returncode,p.stderr[-200:])
print(f'shard {i}: {len(T)-bad}/{len(T)} right')
