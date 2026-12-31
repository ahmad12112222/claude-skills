import subprocess,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
from plan import *
U=[];[U.append(n) for k in CL for n in CL[k] if n not in U]
def g(n):
    a,b=AT[n];o=[]
    for f in(a+3,(a+b)//2,b-4):
        x=subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',f'{f/30-.004:.4f}','-i','v.mp4','-frames:v','1','-vf','scale=300:169','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout;m=np.frombuffer(x,np.uint8)[:300*169*3].reshape(169,300,3).copy()
        for i in range(1,10):cv2.line(m,(i*30,160),(i*30,168),(0,255,255) if i!=5 else (0,0,255),1 if i!=5 else 2)
        o.append(m)
    cv2.putText(o[0],n,(5,24),0,.8,(0,0,0),5);cv2.putText(o[0],n,(5,24),0,.8,(255,255,255),2);r=np.hstack(o);r[:,-3:]=255;return r
with T(4) as p:R=list(p.map(g,U))
while len(R)%22:R.append(np.zeros_like(R[0]))
for i in range(0,len(R),22):cv2.imwrite(f's{i//22}.png',np.vstack([np.hstack(R[j:j+2]) for j in range(i,i+22,2)]))
print(len(U))
