"""Every line of the film, straight from the script: key, who, words.  s04_01 is scene four, line one."""
import re,json
L=[];sc=0;n=0
for l in open('/home/user/videos/thousand/script.md'):
    l=l.strip();m=re.match(r'## (\d+)\.',l)
    if m:sc=int(m[1]);n=0;continue
    if sc<4:continue
    w=t=None
    m=re.match(r'\*\*(.+?):\*\*\s*(.+)',l)
    if m:w,t=m[1].split(' (')[0],m[2]
    elif l.startswith('N: '):w,t='N',l[3:]
    if not t:continue
    t=re.sub(r'\*','',t).strip();n+=1;L.append((f's{sc:02d}_{n:02d}',{'Mr Finch':'F','Lady Crane':'C','Mrs Bell':'B','Photographer':'P','Secretary':'S'}.get(w,w[0]),t))
if __name__=='__main__':
    json.dump(L,open('film/lines.json','w'),indent=0);import collections;print(len(L),sum(len(q[2]) for q in L),collections.Counter(q[1] for q in L));print(collections.Counter(q[0][:3] for q in L))
