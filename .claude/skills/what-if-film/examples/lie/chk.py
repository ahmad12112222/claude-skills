import cv2,numpy as np,timeline as T,sys
c=cv2.VideoCapture(sys.argv[1]);N=[n for n in T.DUR for _ in range(round(T.DUR[n]*30))];p=None;i=0;fz=0;st=[];cuts={round(T.START[n]*30) for n in T.DUR}
D=[]
while 1:
    ok,f=c.read()
    if not ok:break
    g=cv2.resize(f,(160,90),interpolation=cv2.INTER_AREA).astype(np.float32)
    if g.mean()<14 and i<13780:print('DARK',N[i],i,round(float(g.mean()),1))
    d=float(np.abs(g-p).mean()) if p is not None else 0
    fz=fz+1 if d<.02 else 0
    if fz==20:print('STILL',N[i],round(i/30,1))
    D.append(d);p=g;i+=1
print('frames',i,len(N))
for k in range(2,i-2):   # a single odd picture: big change in and straight back out, not at a cut
    if k in cuts or k+1 in cuts:continue
    if D[k]>14 and D[k+1]>14:print('FLASH?',N[k],round(k/30,2),round(D[k],1),round(D[k+1],1))
    elif D[k]>30:print('JUMP?',N[k],round(k/30,2),round(D[k],1))
