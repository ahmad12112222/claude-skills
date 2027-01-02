import sys,subprocess,json,numpy as np,cv2
n=sys.argv[1];D=f'../film/out/{n}';T=json.load(open(D+'/tl.json'));w,h=320,180
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+'/v.mp4','-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout,np.uint8).reshape(-1,h,w,3);f=a.astype(np.int16);d=np.abs(f[1:]-f[:-1]).mean((1,2,3));cuts={round(t*25) for t,_,_ in T['shots']};still=d<.25;run=0;R=[]
for i,s in enumerate(still):
    run=run+1 if s else 0
    if run==12:R.append(round((i-11)/25,1))
lum=a.mean((1,2,3));print(n,'moving',round(100*float((d>=.6).mean())),'%  freezes at',R,' dark',[round(i/25,1) for i in np.where(lum<14)[0][::15]],' mean light',round(float(lum.mean())),' sat',round(float(np.mean([cv2.cvtColor(q,cv2.COLOR_BGR2HSV)[...,1].mean() for q in a[::50]]))))
# a jump inside a shot that is not a cut
J=[(round((i+1)/25,2),round(float(d[i]))) for i in range(1,len(d)-1) if (i+1) not in cuts and d[i]>26 and d[i]>3*max(d[i-1],d[i+1],3)];print('  jumps',J[:12])
