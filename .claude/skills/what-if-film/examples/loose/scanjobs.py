import json,os,glob
F=json.load(open('../colab/film/loose/film.json'))['shots'];need=[]
for s in F:
    h=len(glob.glob(f"ch/{s['name']}_[0-9][0-9][0-9].jpg"));s['h']=h
    if h<s['frames']:need.append(s)
print('complete',[s['name'] for s in F if s['h']>=s['frames']]);print('need',[(s['name'],s['h'],s['frames']) for s in need])
need.sort(key=lambda s:-s['frames']*s['weight']);L=[[0,[]] for _ in range(8)]
for s in need:
    q=min((x for x in L if not x[1] or x[1][0]==s['script']),key=lambda x:x[0]);q[1].append(s['script']) if not q[1] else 0;q[0]+=s['frames']*s['weight'];q[1].append(s['name'])
open('scan.q','w').write('\n'.join(' '.join([x[1][0],'scan','.45','12']+x[1][1:]) for x in L if x[1])+'\n')
