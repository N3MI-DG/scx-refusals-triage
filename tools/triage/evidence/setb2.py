import json,os,subprocess,zipfile,gov,concurrent.futures as cf
L=os.path.expanduser('~/Documents/scx-refusals/'); CLI=os.path.expanduser('~/git/solidcraft/target/release/solidcraft-cli')
J=[]
for f,vals in(('geometry/fillets-cov-fillet-g2-five-edge-apex-corner.sc',('3.6','4','5','7')),('geometry/fillets-cov-fillet-g2-four-edge-apex-corner.sc',('4','5','7'))):
    for v in vals: J.append((f,{"setbacks":[{"distance":v,"vertex":[0,0,30]}]},'setback '+v))
    J.append((f,{"style":{"type":"constant"}},'plain arc'))
for f in('reduce','taper'): J.append((f'unsupported/fillets-9-fillet-corner-curvature-with-{f}-fit.sc',{"fit":"exact"},'fit exact')); J.append((f'unsupported/fillets-9-fillet-corner-curvature-with-{f}-fit.sc',{"corner":None},'plain corner, same fit'))
def go(j):
    f,st,n=j; d=json.loads(zipfile.ZipFile(L+f).read('document.json')); q=d['features'][-1]; h=f'sb-{abs(hash(str(j)))}'
    json.dump({"commands":[{"command":"timeline.edit","params":{"feature":q["id"],"set":st}},{"command":"inspect.measure","params":{}}]},open(h+'.json','w'))
    c=gov.run([CLI,'run',h+'.json','--in',L+f,'--allow-errors','--results','--quiet','--json-out',h+'.r'],capture_output=True,text=True,errors='replace',timeout=55)
    r=open(h+'.r').read() if os.path.exists(h+'.r') else ''; R=json.loads(r) if r else {}
    for x in(h+'.json',h+'.r'):
        if os.path.exists(x): os.remove(x)
    return f[-45:],n,json.dumps(R)[-420:],(c.stderr or '')[:260]
with cf.ThreadPoolExecutor(3) as ex:
    for r in ex.map(go,J): print(*r)
