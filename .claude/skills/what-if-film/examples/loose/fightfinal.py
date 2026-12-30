import re,os,subprocess,sys
from punchstat import st
import numpy as np
f=open('fight.py').read();DU=eval(re.search(r'DU=(dict\(.*?\))',f).group(1));O_=re.search(r"^ORDER='(.*?)'",f,re.M).group(1).split();L=[];m=[];cuts=[]
for k in O_:
    cuts.append(len(L))
    for i in range(round(DU[k]*30)):p=os.path.abspath(f'ff2/{k}_{i:03d}.jpg');m+=[p]*(not os.path.exists(p));L.append(p)
print(len(L),'missing',len(m),m[:3])
if m:sys.exit(1)
open('fl.txt','w').write('\n'.join(f"file '{p}'\nduration {1/30:.6f}" for p in L));O='/home/user/videos/inky_vs_goliath.mp4'
subprocess.run(f'ffmpeg -v error -y -r 30 -f concat -safe 0 -i fl.txt -i fight.wav -vf "fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -af loudnorm=I=-15:TP=-1.5 -ar 44100 -movflags +faststart -shortest {O}',shell=True)
D,K=st(O);print('frames',len(K),'dark',sum(k<25 for k in K),'still',int((D<.15).sum()),'median',round(float(np.median(D)),2),'mean',round(float(D.mean()),2));print('cuts',cuts,'\nspikes off cuts',[i+1 for i,d in enumerate(D) if d>45 and i+1 not in cuts])
