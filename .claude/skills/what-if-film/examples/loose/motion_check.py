import cv2,numpy as np,glob,subprocess
st=dict(c5=9.0,c6=11.2,cd=26.63,co=54.73,d7=73.93,d8=76.33,df=95.33)
def fl(F):   # how far things move between frames (flow), and how suddenly that changes
    M=[]
    for a,b in zip(F[:-1],F[1:]):q=cv2.calcOpticalFlowFarneback(a,b,None,.5,3,15,3,5,1.1,0);M.append(np.percentile(np.hypot(q[...,0],q[...,1]),97))
    return np.array(M)
def go(q):
    n,s=q
    f=sorted(glob.glob(f'mv3/{n}_*.jpg'));F=[cv2.resize(cv2.imread(p,0),(320,180)) for p in f];r=subprocess.run(['ffmpeg','-v','error','-ss',str(s+.02),'-i','../rv3/v.mp4','-frames:v',str(len(F)),'-vf','scale=320:180,format=gray','-f','rawvideo','-'],capture_output=True).stdout;O=[np.frombuffer(r,np.uint8)[i*57600:(i+1)*57600].reshape(180,320) for i in range(len(r)//57600)]
    a,b=fl(F),fl(O);w=lambda m:(round(float(m.mean()),2),'still',round(float((m<.25).mean()*100)),'% max',round(float(m.max()),1),'jolt',round(float(np.abs(np.diff(m)).mean()/max(.1,m.mean())),2));return ' '.join(map(str,(n,len(F),'NEW',*w(a),'| OLD',*w(b),'| biggest jumps new',[(int(i),round(float(a[i]),1)) for i in np.argsort(-a)[:3]])))
from concurrent.futures import ProcessPoolExecutor as P
cv2.setNumThreads(1)
with P(4) as p:print('\n'.join(p.map(go,list(st.items()))))
