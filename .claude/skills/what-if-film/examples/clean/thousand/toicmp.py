"""Ours against TOI, in numbers.   toicmp.py ours.mp4 [toi start]"""
import sys,subprocess,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
W,H=320,180
def rd(f,a,d):x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(d),'-i',f,'-vf',f'fps=25,scale={W}:{H}:flags=area','-pix_fmt','bgr24','-f','rawvideo','-'],capture_output=True).stdout,np.uint8);return x.reshape(-1,H,W,3)
def stat(F):
    g=F.astype(np.float32).mean(3);d=np.abs(np.diff(g,axis=0)).mean((1,2));h=[];
    for f in F[::1]:q=cv2.calcHist([f],[0,1,2],None,[6,6,6],[0,256]*3).ravel();h.append(q/q.sum())
    h=np.array(h);c=np.abs(np.diff(h,axis=0)).sum(1)/2;cut=(d>9)&(c>.28);k=[i for i in np.where(cut)[0] if not cut[max(0,i-4):i].any()];n=~cut;dd=d[n];hsv=np.array([cv2.cvtColor(f,cv2.COLOR_BGR2HSV) for f in F[::10]]).astype(np.float32);v=hsv[...,2].reshape(len(hsv),-1);lap=np.mean([cv2.Laplacian(f.mean(2).astype(np.float32),cv2.CV_32F).std() for f in F[::10]])
    return dict(shot=round(len(F)/25/(len(k)+1),2),moving=round(float((dd>.35).mean()),2),move_mid=round(float(np.median(dd)),2),move_big=round(float(np.percentile(dd,90)),2),colour=round(float(hsv[...,1].mean()/255),2),light=round(float(v.mean()/255),2),darks=round(float((v<70).mean()),2),brights=round(float((v>225).mean()),2),crisp=round(float(lap),1))
if __name__=='__main__':
    J=[('OURS',sys.argv[1],0,40),('TOI 0:00','../ma/v.mp4',0,38),('TOI 1:00','../ma/v.mp4',60,38),('TOI 4:00','../ma/v.mp4',240,38)]
    with T(4) as p:R=list(p.map(lambda j:(j[0],stat(rd(*j[1:]))),J))
    k=list(R[0][1]);print('%-10s'%'',' '.join('%9s'%q for q in k))
    for n,s in R:print('%-10s'%n,' '.join('%9s'%s[q] for q in k))
