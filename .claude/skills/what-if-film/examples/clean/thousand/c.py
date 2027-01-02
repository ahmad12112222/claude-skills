import json,re,sys,subprocess,os;sys.path.insert(0,'nv');from vm import *
from concurrent.futures import ThreadPoolExecutor as T, ProcessPoolExecutor as P
V={}
for l in open('/root/.claude/projects/-home-user/8406c42e-cd8f-546c-9685-441b296405cd.jsonl'):
    if 'preview_url' not in l:continue
    d=json.loads(l);c=d.get('message',{}).get('content')
    if not isinstance(c,list):continue
    for b in c:
        if b.get('type')!='tool_result':continue
        t=b['content'] if isinstance(b['content'],str) else ''.join(x.get('text','') for x in b['content'])
        try:
            for v in json.loads(t)['voices']:
                if v.get('preview_url') and v.get('labels',{}).get('gender','male') in('male','Male','man'):V[v['voice_id']]=v
        except Exception:pass
def g(v):
    f=f"nv/p/{v['voice_id']}.mp3"
    if not os.path.exists(f):subprocess.run(['curl','-s','-m','20','-o',f,v['preview_url']])
    return v
def m(v):
    try:x=load(f"nv/p/{v['voice_id']}.mp3");return v,measure(x[:SR*14]),len(x)/SR
    except Exception as e:return v,None,0
if __name__=='__main__':
    with T(12) as p:L=list(p.map(g,V.values()))
    with P(4) as p:R=list(p.map(m,L))
    T0=dict(pitch=212,wobble_st=3.7,loud_sd=2.6,bright=640)
    def s(q):return 1.0*abs(12*np.log2(q['pitch']/T0['pitch']))+1.2*abs(q['wobble_st']-3.7)+.6*abs(q['loud_sd']-2.6)+abs(q['bright']-640)/200
    R=[(s(q),v,q) for v,q,d in R if q];R.sort(key=lambda x:x[0]);print(len(R))
    for a,v,q in R[:26]:print(round(a,1),v['voice_id'],v['name'][:38],'|',v['labels'].get('accent',v['labels'].get('Accent')),'|',q['pitch'],q['p10'],q['p90'],q['wobble_st'],q['loud_sd'],q['bright'])
    json.dump([(a,v['voice_id'],v['name'],{k:float(z) for k,z in q.items()}) for a,v,q in R],open('nv/rank.json','w'))
