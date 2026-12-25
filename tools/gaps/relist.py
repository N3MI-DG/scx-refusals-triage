"""relist.py CACHE.json...: the gaps in the lab sweeps, an invalid body counted as refused, which is what SolidCraft makes of it"""
import json,sys,itertools,collections
sys.argv,av=['x','lab','cases2','none.json'],sys.argv[1:]
src=open('sweep3.py').read(); ns={}; i=src.index('SIZE'); exec(src[i:src.index('KIND')],ns); SIZE=ns['SIZE']
seen=set()
for f in av:
    try: c=json.load(open(f))
    except FileNotFoundError: continue
    lines=collections.defaultdict(dict)
    for k,v in c.items():
        case,p=k.split('|'); p=dict(x.split('=') for x in p.split(',') if x)
        if v['kind']=='bad body': v=dict(v,ok=False if v['name']=='invalid' else True if v['name'] in('clean','differs') else None,kind='invalid')
        for s in SIZE.get(case,[]):
            if s in p: lines[case,s,tuple(sorted((a,b) for a,b in p.items() if a!=s))][float(p[s])]=v
    n=0
    for (case,s,fx),pts in lines.items():
        xs=[x for x in sorted(pts) if pts[x]['ok'] is not None]
        for ok,g in itertools.groupby(xs,key=lambda x:pts[x]['ok']):
            g=list(g); a,b=xs.index(g[0]),xs.index(g[-1])
            if ok or not a or b==len(xs)-1 or not any(pts[x]['kind']=='invalid' for x in g): continue
            t=(case,s,fx,g[0])
            if t in seen: continue
            seen.add(t); n+=1; print('GAP',f,case,s,xs[a-1],'|',f'{g[0]}..{g[-1]}','|',xs[b+1],dict(collections.Counter(str(pts[x]['name'])[:24] for x in g)),dict(fx))
    print(f,len(c),'points,',n,'gaps with an invalid body;',sum(v['kind']=='bad body' and v['name']=='invalid' for v in c.values()),'invalid in all')
