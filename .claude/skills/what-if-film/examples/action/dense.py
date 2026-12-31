import cv2,numpy as np,sys,os
o,st=sys.argv[1],int(sys.argv[2]);I=[]
for n in sys.argv[3:]:
    for i in range(0,70,st):
        f=f'ob/{n}_{i:03d}.jpg'
        if not os.path.exists(f):continue
        m=cv2.resize(cv2.imread(f),(480,270),interpolation=cv2.INTER_AREA);cv2.putText(m,f'{n} {i}',(6,20),0,.6,(0,0,0),4);cv2.putText(m,f'{n} {i}',(6,20),0,.6,(255,255,255),1);I.append(m)
while len(I)%5:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[i:i+5]) for i in range(0,len(I),5)]))
