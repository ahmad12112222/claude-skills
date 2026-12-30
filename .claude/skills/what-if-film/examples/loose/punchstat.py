import cv2,numpy as np
def st(f):
    c=cv2.VideoCapture(f);p=None;D=[];K=[]
    while 1:
        o,x=c.read()
        if not o:break
        s=cv2.resize(x,(192,108),interpolation=cv2.INTER_AREA).astype(float)
        if p is not None:D.append(np.abs(s-p).mean())
        K.append(s.mean());p=s
    return np.array(D),K
