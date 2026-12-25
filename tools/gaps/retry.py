"""retry.py LAB CASES_DIR CACHE.json: the points that ran out of time or memory, one at a time with more of both."""
import os,sys,json,re; os.environ['CAP_MB']='4500'; sys.dont_write_bytecode=True
import gov,subprocess,time; gov.FREE_MB=2600
lab,cases,f=sys.argv[1:]; c=json.load(open(f)); todo=[k for k,v in c.items() if v['kind'] in('error','timeout')]
for k in todo:
    case,p=k.split('|'); t=time.time()
    try: r=gov.run([lab,'run',f'{cases}/{case}.rhai',*[x for x in p.split(',') if x],'--mode','sample'],capture_output=True,text=True,errors='replace',timeout=900)
    except subprocess.TimeoutExpired: print(k,'timeout',flush=True); continue
    m=re.search(r'"outcome":"(\w+)"',r.stdout); v=re.search(r'"volume":([\d.e+-]+)',r.stdout); print(k,m and m[1],v and v[1],r.stderr[-120:].strip() if not m else '',round(time.time()-t),'s',flush=True)
