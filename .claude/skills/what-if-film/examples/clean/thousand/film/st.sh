# st.sh s04 [shots..] : a picture of every shot, four at a time
n=$1;shift;[ $# = 0 ] && rm -f ../film/out/$n/q*.jpg;python3 $n.py list 2>&1 | grep -v -i fontc | tail -3
for a in 0 1 2 3;do OMP_NUM_THREADS=1 timeout 56 python3 $n.py still $a 4 $* 2>&1 | grep -v -i fontc | tail -5 & done;wait
python3 -c "
import cv2,glob,numpy as np
F=sorted(glob.glob('../film/out/$n/q*.jpg'));S='$*'.split();F=[f for f in F if not S or str(int(f[-6:-4])) in S];I=[];c=6 if len(F)>12 else 3;w=400 if c==6 else 640
for q in F:
    m=cv2.resize(cv2.imread(q),(w,w*9//16),interpolation=cv2.INTER_AREA);[cv2.putText(m,q[-6:-4],(6,22),0,.65,k,z) for k,z in(((0,0,0),4),((255,255,255),2))];I.append(m)
while len(I)%c:I.append(I[0]*0)
cv2.imwrite('z.jpg',np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,90])"
