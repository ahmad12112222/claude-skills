for g in $2;do (timeout 100 python3 wscene.py $g $1 >lg/w$g.txt 2>&1)& done; wait; for g in $2;do grep -v -i fontconf lg/w$g.txt | tail -2 | cut -c1-300;done
python3 - $2 <<'P'
import cv2,numpy as np,sys,os
cv2.imwrite('z.png',np.vstack([cv2.resize(cv2.imread(f'lg/w_{n}.jpg'),(1280,720),interpolation=cv2.INTER_AREA) if os.path.exists(f'lg/w_{n}.jpg') else np.zeros((720,1280,3),np.uint8) for n in sys.argv[1:]]))
P
