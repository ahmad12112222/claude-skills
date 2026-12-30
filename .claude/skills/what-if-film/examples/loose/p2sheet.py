import cv2,numpy as np,sys,glob
o,C,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);D=sys.argv[4];I=[]
for n in sys.argv[5:]:
    for f in sorted(glob.glob(f'{D}/{n}_*.jpg')):
        a=cv2.resize(cv2.imread(f),(w,w*9//16),interpolation=cv2.INTER_AREA);t=f"{n} {int(f[-7:-4])/30:.1f}";cv2.putText(a,t,(8,26),0,.75,(0,0,0),5);cv2.putText(a,t,(8,26),0,.75,(255,255,255),2);I.append(a)
while len(I)%C:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[i:i+C]) for i in range(0,len(I),C)]))
