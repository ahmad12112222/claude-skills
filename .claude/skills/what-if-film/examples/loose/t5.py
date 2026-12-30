import sys;from gl3 import *;from actor import *
import cv2
G=GL(1920,1080,1.5);N='crane quill pip nan tobi bex rocco lena'.split()
def sheet(names,f,cols,w,h,lens=112,d=1.75,turn=-16):
    I=[]
    g=GL(w,h,1.5)
    for n in names:
        for e in f:
            a=Actor(n,[(0,D(turn=turn))],[(0,e)],lively=0,seed=3);fg=a.at(0.);hd=a.B.at['head'][1];im=g.draw([fg],(hd[0],hd[1]-d,hd[2]+.12),(hd[0],hd[1],hd[2]+.095),lens,L=(-.62,-.70,.55));al=im[...,3:]/255.;I.append((im[...,:3]+(1-al)*np.array([150,162,205]))[...,::-1])
    return np.vstack([np.hstack(I[i:i+cols]) for i in range(0,len(I),cols)])
if __name__=='__main__':cv2.imwrite('z.png',np.uint8(sheet(sys.argv[2].split(','),sys.argv[3].split(','),int(sys.argv[1]),640,640)))
