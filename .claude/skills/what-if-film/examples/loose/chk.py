import subprocess,numpy as np,json
f='/home/user/videos/inky_loose_test.mp4';w,h=192,108
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'scale={w}:{h}','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,h,w).astype(float)
d=np.abs(np.diff(a,axis=0));m=d.mean((1,2));print('frames',len(a),'dark',int((a.mean((1,2))<12).sum()),'median change',round(float(np.median(m)),2),'still%',round(100*float((m<.15).mean()),1),'moving area%',round(100*float(np.median((d>12).mean((1,2)))),1),'cuts>25',[round(i/30,2) for i in np.where(m>25)[0]])
