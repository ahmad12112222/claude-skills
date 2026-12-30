import cv2,numpy as np,sys
sys.argv=['x','fx','.3','1']
from chase import *
from gl3 import *
a=Actor('mayor',[(0,D(turn=-14,ht=6,hr=4,hp=-3,lx=-.24,rx=.24,ly=-.05,ry=-.05))],[(0,sys.argv[4] if len(sys.argv)>4 else 'laugh')],((0,'relax','relax'),),seed=3,lively=0)
g=GL(800,1120,1.5);fg=a.at(.4);hd=np.asarray(a.B.at['head'][1]);im=g.draw([fg],(hd[0],hd[1]-1.9,hd[2]+.02),(hd[0],hd[1],hd[2]-.035),118,L=(-.62,-.70,.55));cv2.imwrite('tex/mayorface.png',np.dstack([im[...,:3][...,::-1],im[...,3]]).astype(np.uint8));al=im[...,3:]/255.;cv2.imwrite('za.png',np.uint8((im[...,:3]+(1-al)*np.array([217,221,230]))[...,::-1])[::2,::2])
