import cv2,numpy as np,glob,sys
o,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=[]
for n in sys.argv[4:]:F+=sorted(glob.glob(f'{o}/{n}_*.jpg'))
I=[cv2.resize(cv2.imread(f),(w,w*9//16),interpolation=cv2.INTER_AREA) for f in F];[cv2.putText(q,f.split('/')[-1][:-4],(6,18),0,.5,(255,255,255),1) for q,f in zip(I,F)]
while len(I)%cols:I.append(I[0]*0)
cv2.imwrite('z.png',np.vstack([np.hstack(I[i:i+cols]) for i in range(0,len(I),cols)]))
