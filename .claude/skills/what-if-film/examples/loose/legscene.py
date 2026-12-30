import sys;SH_=sys.argv[1];SCL=sys.argv[2];sys.argv=['x','/tmp/x',SCL,'1']
from fight import *
import legends2;from legends2 import Kasa
from legsheet import LP,GR
C=lambda k:(lambda t:(np.array(k[1],float),np.array(k[2],float),k[3],k[4]))
def L(n,x,y,z=0.,k=1.,t=.5,gr=None,f=((0,'calm'),),**o):
    p={k_:np.array(v_,float) if isinstance(v_,tuple) else v_ for k_,v_ in dict(LP[n],**o).items()};p['z']=p.get('z',0)+z;zz=p['z'];return Actor(n,[(0,p)],f,((0,*(gr or GR.get(n,('relax','relax')))),),lively=.3,seed=3,k=k,air=lambda q,t:dict(q,x=x,y=y,z=zz*k))
def moon(px,py,r):
    def f(im,t,s):
        e=s.cam(t)[0];mk=s.S.draw(s.M,(2.1,0,0),0.,np.array(e,float))[1];d=cv2.GaussianBlur((mk[...,2]>.93).astype(np.float32),(0,0),.8)[...,None]
        def g(c):
            for q,a in((1.9,.10),(1.5,.14),(1.2,.22)):c.drawPath(ell(px,py,r*q,r*q),fillp('C8D8FF',a))
            c.drawPath(ell(px,py,r,r),fillp('F2F6FF'));[c.drawPath(ell(px+u*r,py+v*r,q*r,q*r*.9),fillp('C2D0F4')) for u,v,q in((-.42,-.3,.2),(.3,.32,.25),(.5,-.35,.12),(-.2,.55,.12),(.02,-.1,.08))]
        return im*(1-d)+over(im,g)*d
    return f
def night(im,k=1.):   # moonlit blue, reds stay hot
    l=im.mean(-1,keepdims=True);r=np.clip((im[...,:1]-im[...,2:])*2.,0,1);b=im*np.array([.62,.74,1.16]);return im*(1-(1-r*.75)*k*.62)+b*(1-r*.75)*k*.62
if SH_=='gang':
    ink=inky([(0,D(turn=4,lx=-.32,rx=.32,law=-12,raw=12,hp=4))],[(0,'smirk')],((0,'relax','fist'),),stage=1,seed=2,k=1.05,air=P(.05,1.2))
    A_=[ink,L('slit',-.98,2.1,turn=14,sd=(-.35,-.35,.85)),L('toilet',.95,1.7,turn=-10),L('crawler',-1.75,1.5,turn=22,hp=-50),L('kappa',3.15,2.7,turn=-20),L('doll',1.85,1.0,turn=-14),L('redcloak',-2.05,3.5,turn=8),L('tall',1.15,4.0,turn=-6),L('longneck',2.05,3.7,turn=-8,hr=-14),L('spider',5.3,4.9,turn=-24),L('eyes',-5.0,3.9,turn=20),Kasa(x=-3.2,y=2.5,turn=14,k=1.25,f=.3)]
    g=L('bones',.2,46,k=12.5,turn=2,bend=8,lx=-.62,rx=.62,lz=.30,rz=.34,hp=16)
    f=Cam('n_cfwd',A_,C((0,(-.1,-3.6,.62),(.05,6,2.15),21.5,-2)),pre=moon(955,190,215),post=lambda im,t,s:vig(night(hot(im),.8),.5),back=[g],occ=38,hk=0,rim=.2)
if SH_=='alley':
    ink=inky([(0,D(turn=-8,hr=-6,hp=-4,lx=-.20,rx=.20,ly=-.24,ry=-.24,lz=.40,rz=.40,shr=.05))],[(0,'shock')],((0,'open','open'),),stage=1,seed=2,k=1.05,air=P(-.05,.4))
    A_=[ink,L('tall',.74,1.55,turn=-18,bend=42,hp=2,hr=10,lx=-.44,ly=-.86,lz=-.18,rx=.46,ry=-.5,rz=.10),L('slit',-.86,1.25,turn=24,bend=14,hp=6,hr=-16,rx=.34,ry=-.30,rz=.20,sd=(-.42,-.3,.86),cut=15)]
    f=Cam('n_cfwd',A_,C((0,(-.05,-2.0,1.02),(.02,2,1.62),25.5,3)),post=lambda im,t,s:vig(night(hot(im),.9),.75),blur=3.,hk=0,rim=.22)
if SH_=='mayor':
    m=L('mayor0',0.02,.6,turn=-6,hp=8,rx=.44,ry=-.34,rz=.46,fz=-10,fy=8,lx=-.30,lz=.06)
    f=Cam('n_cback',[m],C((0,(.30,-1.05,1.10),(.10,2,1.62),28,-5)),post=lambda im,t,s:vig(night(hot(im),.75)*np.array([1.08,.88,.96]),.8),blur=3.4,hk=0,rim=.24)
im=grade(f.frame(.2));cv2.imwrite(f'lg/s_{SH_}.jpg',(im[...,::-1]*255).clip(0,255).astype(np.uint8),[1,96]);print('ok')
