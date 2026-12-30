import json,subprocess,numpy as np
SR=44100
def wav(k):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/{k}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def phrases(k,mn=.26,th=-40):
    a=wav(k);h=441;n=len(a)//h;r=20*np.log10(np.sqrt((a[:n*h].reshape(n,h)**2).mean(1))+1e-6);r-=np.percentile(r,95);on=r>th+10
    P=[];i=0
    while i<n:
        if not on[i]:i+=1;continue
        j=i;q=0
        while j<n and q<mn*100:q=0 if on[j] else q+1;j+=1
        e=j-q;P.append([i/100-.09,e/100+.13]);i=j
    W=json.load(open(f'vo/{k}.json'));out=[]
    for s,e in P:
        if e-s<.28:continue
        out.append([k,max(0,round(s,2)),round(min(e,len(a)/SR),2),' '.join(w for w,a_,b_ in W if s<=(a_+b_)/2<e)])
    return out
if __name__=='__main__':
    A={k:phrases(k) for k in'g1 g2 g3 g4 g5 g6 g7 g8 crane pip inky'.split()};json.dump(A,open('phr.json','w'))
    for k in A:
        print(k,round(sum(e-s for _,s,e,_ in A[k]),1))
        for i,(_,s,e,t) in enumerate(A[k]):print(f'  {i} {s}-{e} ({e-s:.1f}) {t}')
