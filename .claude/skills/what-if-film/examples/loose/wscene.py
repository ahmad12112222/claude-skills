import sys;SH_=sys.argv[1];SCL=sys.argv[2];AC=sys.argv[3] if len(sys.argv)>3 else '1';sys.argv=['x','/tmp/x',SCL,'1']
from fight import *
import worlds_legend;from world import WCam,World
import legends2;from legends2 import Kasa,Jizo
from legsheet import LP,GR
from legscene_ import L,ink_
CM=dict(lane=((-.25,-3.6,.72),(.05,8,2.55),21,-3),washroom=((.35,-3.6,1.0),(-.15,10,1.75),20,4),station=((-.6,-4.2,1.75),(1.3,12,3.3),20,-3),lost=((.1,-4.2,.95),(.2,10,3.0),19,3),valley=((.1,-4.6,.75),(.3,12,4.3),18,-3),faces=((.25,-5.2,1.15),(0,9,3.3),19,2))
def cast(n):
    if n=='lane':return [ink_(.0,1.1,'shock',turn=-6),L('tall',1.15,4.2,turn=-10,bend=18),L('slit',-1.35,4.6,turn=12,sd=(.45,-.35,.80)),Kasa(x=1.75,y=1.9,turn=-16,k=1.05,f=-.4),L('longneck',-1.9,8.6,turn=14)]
    if n=='washroom':return [L('toilet',.45,2.2,turn=-8,lx=-.30,rx=.30,lz=.44,rz=.44,hr=-16),ink_(-1.05,1.0,'worry' if 0 else 'shock',turn=-150)]
    if n=='station':return [ink_(-.55,.9,'sus',turn=-24,z=.55),L('crawler',2.6,2.3,.50,k=1.15,turn=-30)]
    if n=='lost':return [ink_(-.55,.7,'calm',turn=18),Kasa(x=1.05,y=1.9,turn=-20,k=1.35,f=-.3)]
    if n=='valley':return [ink_(-.1,.6,'shock',turn=170),L('bones',.9,30,k=10.4,turn=-4,lx=-.75,rx=.75,lz=.30,rz=.30)]
    if n=='faces':return [L('mayor0',.35,2.0,k=1.2,turn=-6),ink_(-1.15,-.6,'shock',turn=150,k=1.0)]
P_=dict(lane=(.62,1.0),washroom=(0,.6),station=(.0,.7),lost=0,valley=0,faces=0)
if __name__=='__main__':
    import time;t0=time.time();e,t,l,r=CM[SH_];f=WCam('W_'+SH_,cast(SH_) if AC=='1' else [],lambda q:(np.array(e,float),np.array(t,float),l,r),post=lambda im,q,s:vig(hot(im),.45),hk=0,rim=.2,shadow=.42 if SH_ in('lane','washroom','faces') else .3 if SH_=='lost' else 0.);im=grade(f.frame(.2));cv2.imwrite(f'lg/w_{SH_}.jpg',(im[...,::-1]*255).clip(0,255).astype(np.uint8),[1,96]);print('ok',f.S.n,round(time.time()-t0,1))
