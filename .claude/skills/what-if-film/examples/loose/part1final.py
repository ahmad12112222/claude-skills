"""Join part one.  The camera whips sideways between places in the chase."""
import re,os,subprocess,sys,cv2,numpy as np
from punchstat import st
p=open('part1.py').read();f=open('chase.py').read();DU=dict(eval(re.search(r'DU=(dict\(.*?\))',f).group(1)),**eval('dict('+re.search(r'DU\.update\((.*?)\);?\n',p).group(1)+')'));O_=re.search(r"^ORDER='(.*?)'",p,re.M).group(1).split()+re.search(r"^ORDER='(.*?)'",f,re.M).group(1).split();L=[];m=[];cuts=[];S0={}
for k in O_:
    cuts.append(len(L));S0[k]=len(L)
    for i in range(round(DU[k]*30)):q=os.path.abspath(f'ch/{k}_{i:03d}.jpg');m+=[q]*(not os.path.exists(q));L.append(q)
print(len(L),'missing',len(m),sorted({os.path.basename(q)[:2] for q in m}))
if m:sys.exit(1)
os.makedirs('wp',exist_ok=True)
def whip(p,dx,w):
    im=cv2.imread(p);H,W=im.shape[:2];x=np.concatenate([im[:,::-1],im,im[:,::-1]],1);x=cv2.blur(x,(max(1,int(w)),1));a=W+int(dx);o=f'wp/{os.path.basename(p)}';cv2.imwrite(o,x[:,a:a+W],[1,96]);return o
for k in('o3','m4','m5','m6','m7','m8'):
    s=S0[k]
    for j,(dx,w) in enumerate(((60,70),(260,260),(720,620))):L[s-3+j]=os.path.abspath(whip(L[s-3+j],dx,w))
    for j,(dx,w) in enumerate(((-620,560),(-200,220),(-45,60))):L[s+j]=os.path.abspath(whip(L[s+j],dx,w))
open('cl1.txt','w').write('\n'.join(f"file '{p}'\nduration {1/30:.6f}" for p in L));O='/home/user/videos/legends_part1.mp4'
subprocess.run(f'ffmpeg -v error -y -r 30 -f concat -safe 0 -i cl1.txt -i part1.wav -vf "fps=30,format=yuv420p" -c:v libx264 -preset fast -crf 22 -maxrate 12M -bufsize 24M -c:a aac -b:a 192k -af loudnorm=I=-15:TP=-1.5 -ar 44100 -movflags +faststart -shortest {O}',shell=True)
D,K=st(O);n2=lambda i:next(k for k in reversed(O_) if S0[k]<=i)+f'_{i-S0[next(k for k in reversed(O_) if S0[k]<=i)]:03d}'
print('frames',len(K),'very dark',[n2(i) for i,k in enumerate(K) if k<8][:20],'still',[n2(i+1) for i,d in enumerate(D) if d<.12][:30],'median',round(float(np.median(D)),2),'mean',round(float(D.mean()),2));print('spikes off cuts',[n2(i+1) for i,d in enumerate(D) if d>45 and i+1 not in cuts]);print(os.path.getsize(O)//10**6,'MB')
