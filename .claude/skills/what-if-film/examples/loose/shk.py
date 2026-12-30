import subprocess,numpy as np,cv2,sys,timing as TM
def rd(f,ss=0,d=100):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',f,'-vf','fps=30,scale=480:270','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,270,480).astype(np.float32)
win=cv2.createHanningWindow((480,270),cv2.CV_32F)
def sh(a):return np.array([cv2.phaseCorrelate(x,y,win)[0] for x,y in zip(a,a[1:])])*4
a=rd('/home/user/videos/inky_loose_test.mp4')
for n in sorted(TM.DUR,key=lambda k:TM.START[k]):
    i=round(TM.START[n]*30);s=sh(a[i:i+round(TM.DUR[n]*30)]);j=np.linalg.norm(np.diff(s,axis=0),axis=1);print(n,'speed',round(float(np.median(np.linalg.norm(s,axis=1))),1),'jitter',round(float(np.median(j)),1))
for v in('v1','v2'):
    s=sh(rd(f'../new/{v}.mp4',60,25));j=np.linalg.norm(np.diff(s,axis=0),axis=1);print(v,'speed',round(float(np.median(np.linalg.norm(s,axis=1))),1),'jitter',round(float(np.median(j)),1),'p75',round(float(np.percentile(j,75)),1))
