"""Join the drawings.  Between places the camera whips sideways, so a cut to somewhere new reads as the chase moving on."""
import re,os,subprocess,sys,cv2,numpy as np
from punchstat import st
f=open('chase.py').read();DU=eval(re.search(r'DU=(dict\(.*?\))',f).group(1));O_=re.search(r"^ORDER='(.*?)'",f,re.M).group(1).split();L=[];m=[];cuts=[];S0={}
for k in O_:
    cuts.append(len(L));S0[k]=len(L)
    for i in range(round(DU[k]*30)):p=os.path.abspath(f'ch/{k}_{i:03d}.jpg');m+=[p]*(not os.path.exists(p));L.append(p)
print(len(L),'missing',len(m),m[:3])
if m:sys.exit(1)
os.makedirs('wp',exist_ok=True)
def whip(p,dx,w):   # slide sideways with a long smear, edges mirrored so nothing black shows
    im=cv2.imread(p);H,W=im.shape[:2];x=np.concatenate([im[:,::-1],im,im[:,::-1]],1);x=cv2.blur(x,(max(1,int(w)),1));a=W+int(dx);o=f'wp/{os.path.basename(p)}';cv2.imwrite(o,x[:,a:a+W],[1,96]);return o
for k in('m4','m5','m6','m7','m8'):
    s=S0[k]
    for j,(dx,w) in enumerate(((60,70),(260,260),(720,620))):L[s-3+j]=os.path.abspath(whip(L[s-3+j],dx,w))
    for j,(dx,w) in enumerate(((-620,560),(-200,220),(-45,60))):L[s+j]=os.path.abspath(whip(L[s+j],dx,w))
open('cl.txt','w').write('\n'.join(f"file '{p}'\nduration {1/30:.6f}" for p in L));O='/home/user/videos/first_rescue_test.mp4'
subprocess.run(f'ffmpeg -v error -y -r 30 -f concat -safe 0 -i cl.txt -i chase.wav -vf "fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 22 -maxrate 14M -bufsize 24M -c:a aac -b:a 192k -af loudnorm=I=-15:TP=-1.5 -ar 44100 -movflags +faststart -shortest {O}',shell=True)
D,K=st(O);print('frames',len(K),'very dark',sum(k<8 for k in K),'still',int((D<.12).sum()),'median',round(float(np.median(D)),2),'mean',round(float(D.mean()),2));print('cuts',cuts,'\nspikes off cuts',[i+1 for i,d in enumerate(D) if d>45 and i+1 not in cuts]);print(os.path.getsize(O)//10**6,'MB')
