"""Joins the drawings with the sound.  join.py OUT.mp4"""
import os,subprocess,sys,json,cv2,numpy as np
F=json.load(open('film.json'));L=[];S0={};m=[]
for s in F['shots']:
    S0[s['name']]=len(L)
    for i in range(s['frames']):q=os.path.abspath(f"ch/{s['name']}_{i:03d}.jpg");m+=[os.path.basename(q)]*(not os.path.exists(q));L.append(q)
if m:print(len(m),'frames are missing, for example',m[:5],'- run the render step again');sys.exit(1)
os.makedirs('wp',exist_ok=True)
def whip(p,dx,w):
    im=cv2.imread(p);H,W=im.shape[:2];x=np.concatenate([im[:,::-1],im,im[:,::-1]],1);x=cv2.blur(x,(max(1,int(w)),1));a=W+int(dx);o=os.path.abspath(f'wp/{os.path.basename(p)}');cv2.imwrite(o,x[:,a:a+W],[1,96]);return o
for k in F['whip']:
    s=S0[k]
    for j,(dx,w) in enumerate(((60,70),(260,260),(720,620))):L[s-3+j]=whip(L[s-3+j],dx,w)
    for j,(dx,w) in enumerate(((-620,560),(-200,220),(-45,60))):L[s+j]=whip(L[s+j],dx,w)
open('list.txt','w').write('\n'.join(f"file '{p}'\nduration {1/30:.6f}" for p in L));O=sys.argv[1]
r=subprocess.run(['ffmpeg','-v','error','-y','-r','30','-f','concat','-safe','0','-i','list.txt','-i',F['sound'],'-vf','fps=30,format=yuv420p','-c:v','libx264','-preset','medium','-crf',str(F.get('crf',19)),'-maxrate','14M','-bufsize','28M','-c:a','aac','-b:a','192k','-af','loudnorm=I=-15:TP=-1.5','-ar','44100','-movflags','+faststart','-shortest',O])
if r.returncode:sys.exit(1)
print('saved',O,f'{len(L)/30:.1f} seconds, {os.path.getsize(O)/1e6:.0f} MB')
