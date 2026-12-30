import re,os,subprocess,cv2,numpy as np,sys
DU=eval(re.search(r'DU=(dict\(.*?\))',open('punchfilm.py').read()).group(1));L=[];m=[];cuts=[]
for k in 'p1 p2 p3 p4 p5 p6 p7 p8 p9 pa'.split():
    cuts.append(len(L))
    for i in range(round(DU[k]*30)):p=os.path.abspath(f'pf/{k}_{i:03d}.jpg');m+=[p]*(not os.path.exists(p));L.append(p)
print(len(L),'missing',len(m));open('pl.txt','w').write('\n'.join(f"file '{p}'\nduration {1/30:.6f}" for p in L));O='/home/user/videos/inky_punch_test.mp4'
if m:sys.exit(m[:3])
subprocess.run(f'ffmpeg -v error -y -r 30 -f concat -safe 0 -i pl.txt -i punch.wav -vf "fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 17 -c:a aac -b:a 192k -af loudnorm=I=-16:TP=-1.5 -ar 44100 -movflags +faststart -shortest {O}',shell=True)
def st(f):
    c=cv2.VideoCapture(f);p=None;D=[];K=[]
    while 1:
        o,x=c.read()
        if not o:break
        s=cv2.resize(x,(192,108),interpolation=cv2.INTER_AREA).astype(float)
        if p is not None:D.append(np.abs(s-p).mean())
        K.append(s.mean());p=s
    return np.array(D),K
D,K=st(O);R,_=st('/home/user/videos/inky_side_characters.mp4');print('frames',len(K),'dark',sum(k<25 for k in K),'still',(D<.15).sum(),'median',round(np.median(D),2),'mean',round(D.mean(),2),'| side-character clip median',round(np.median(R),2),'mean',round(R.mean(),2));print('cuts at',cuts,'spikes',[i+1 for i,d in enumerate(D) if d>28])
