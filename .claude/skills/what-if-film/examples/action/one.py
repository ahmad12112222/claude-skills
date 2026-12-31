import sys
from opening import *
n,k=sys.argv[4],int(sys.argv[5]);f=SH[n](DU[n]);[z.at(i/30) for z in f.acts for i in range(k)];im=f.frame(k/30);cv2.imwrite(sys.argv[6],(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8))
