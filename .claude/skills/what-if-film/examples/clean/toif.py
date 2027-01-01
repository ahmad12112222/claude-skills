"""Frames in the clean look.   toif.py g1 g2 .."""
import sys;AR=sys.argv[1:];sys.argv=['x'];from toi import *;import cv2,os
from mumtest import proj,act,ez,kf,over,lay,shift,cam,blink
import toi as TO
W,H=1920,1080;CA=dict(e=(3.3,-5.4,1.62),g=(-.9,3.2,1.12),ln=27);CB=dict(e=(-3.4,-5.0,1.35),g=(1.9,3.5,1.20),ln=29)
_i={}
def plate(f,blur=0,gain=1.,sat=1.05):
    k=(f,blur,gain,sat)
    if k not in _i:m=cv2.imread(f);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255;g=m.mean(2,keepdims=True);m=np.clip((g+(m-g)*sat)*gain,0,1)*255;_i[k]=cv2.GaussianBlur(m,(0,0),blur) if blur else m
    return _i[k].copy()
class Scene:   # people standing in a painting: far ones first, each with a shadow lying on the ground, all in the colour of the hour
    def __init__(s,bg,M=None,tint=(1,1,1),sun=(-.95,.20),shc=(.50,.48,.40)):s.im=bg;s.M=M if M is not None else np.float32([[1,0,0],[0,1,0]]);s.t=np.float32(tint);s.sun=sun;s.shc=np.float32(shc)
    def canvas(s):S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.concat(skia.Matrix.MakeAll(*[float(q) for q in s.M[0]],*[float(q) for q in s.M[1]],0,0,1));return S,c
    def over(s,S,tint=None,blur=0):
        m=lay(S);m=cv2.GaussianBlur(m,(0,0),blur) if blur else m;a=m[...,3:]/255;s.im=s.im*(1-a)+m[...,:3]*(s.t if tint is None else np.float32(tint))
    def put(s,P,x,y,Hp,fx=None,shadow=.42,blur=0,tint=None,**p):
        if shadow:
            S,c=s.canvas();kx,ky=s.sun;c.concat(skia.Matrix.MakeAll(1,-kx,kx*y,0,ky,y-ky*y,0,0,1));P.draw(c,x,y,Hp,shadow=0,**p);a=cv2.GaussianBlur(lay(S)[...,3]/255,(0,0),max(1.5,Hp*.006))[...,None]*shadow;s.im=s.im*(1-a*(1-s.shc))
            S,c=s.canvas();c.drawOval(skia.Rect(x-.17*Hp,y-.022*Hp,x+.17*Hp,y+.028*Hp),skia.Paint(Color=C('20104A',.42),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,.012*Hp)));s.over(S,1)
        S,c=s.canvas();P.draw(c,x,y,Hp,shadow=0,**p);(fx(c,P) if fx else 0);s.over(S,tint,blur)
    def world(s,P,x,y,Hm,cm,**p):X,Y,k=proj(x,y,0,**cm);s.put(P,X,Y,Hm*k,**p)
    def done(s,con=1.03):
        x=np.clip(s.im/255,0,1);b=cv2.resize(x,(W//8,H//8),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(np.clip(b-.75,0,1),(0,0),8);x=np.clip(x+cv2.resize(b,(W,H))*.25,0,1);return ((x-.5)*con+.5).clip(0,1)*255
CLP=dict(lh=(-.045,.50),rh=(.045,.52),lk='relax',rk='relax')
def crowd(s,cm,spots,mood='happy',seed=2,**k):
    r=np.random.default_rng(seed);L=[]
    for i,(x,y) in enumerate(spots):L.append(((x-cm['e'][0])**2+(y-cm['e'][1])**2,i,x,y))
    for _,i,x,y in sorted(L,reverse=True):
        o=CRW[(i*5+seed)%len(CRW)];P=Toi(**o);tx=proj(x,y,0,**cm)[0];sg=1 if tx<960 else -1;j=r.random();p=dict(CLP) if j<.6 else dict(lh=(-.03,.66),rh=(.06,.50),lk='fist') if j<.8 else dict(lh=(-.17,.42),rh=(.17,.42));kid=o.get('age')=='kid'
        if kid:p={q:((v[0],v[1]-.06) if isinstance(v,tuple) else v) for q,v in p.items()}
        q=dict(happy=dict(lid='happy',mouth=(.9,1.1,.5) if i%2 else 'smile'),worry=dict(lid=1.,mouth='dot' if i%2 else 'wob',brow=.9,look=(.3*sg,.7)),calm=dict(lid=1.,mouth='smile' if i%2 else 'flat',look=(.5*sg,0)))[mood];s.world(P,x,y,1.28 if kid else r.uniform(1.62,1.80),cm,turn=(.25+.25*r.random())*sg,tilt=r.uniform(-5,5),**p,**q,**k)
from mumframes_tools import *
INKU=TO.INKU
WARM=(.945,.970,1.0)
def g1():   # the shove, from behind somebody's shoulder
    im,M=cam(plate('../bld/ft/A.png',.8),1.10,930,570);s=Scene(im,M,WARM)
    crowd(s,CA,[(-3.1,2.3),(-2.9,1.2),(-2.7,.2),(-3.0,3.6),(-2.4,4.6),(-1.6,5.6),(-.7,6.4),(.3,7.0),(1.3,7.2),(-2.0,3.0),(-1.5,4.1),(2.4,6.6),(-2.2,-.9)],'calm',3)
    s.put(Toi(**TIFT),1190,1085,900,turn=-.45,lean=-9,tilt=-5,mouth='grin',lid=.66,ang=7,look=(-.7,0),lh=(-.215,.62),lk='fist',le=1,rh=(.20,.50),rk='grip',fx=lambda c,P:spoon(c,*[a+b for a,b in zip(handpt(P,(.20,.50)),(0,0))],1.0,-12))
    s.put(Toi(**MUMT),790,1070,900,turn=.15,lean=-15,tilt=-9,mouth=(.8,.9,-.2),brow=1.,look=(.5,.5),lh=(-.30,.66),lk='open',le=-1,rh=(.10,.52),rk='grip',rft=(.10,.05),fx=lambda c,P:spoon(c,*handpt(P,(.10,.52)),1.0,6,0))
    S,c=s.canvas();c.save();c.translate(985,420);c.rotate(24);z=skia.Path();z.addOval(skia.Rect(-20,-27,20,27));pp(c,z,'F4E6CC',4.5);c.restore();s.over(S)
    s.put(Toi(**CRW[3]),150,1560,1500,back=1,turn=.3,shadow=0,tilt=4,lh=(-.17,.42),rh=(.19,.44));return s.done()
def g2():   # the smile
    im,M=cam(plate('../bld/ft/K.png',0),1.05,960,540);s=Scene(im,M,WARM)
    s.put(Toi(**CRW[8]),1690,1180,860,turn=-.35,shadow=0,mouth='dot',brow=.9,look=(-.7,0),blur=2.,**CLP);s.put(Toi(**CRW[2]),1480,1170,900,turn=-.3,shadow=0,mouth='flat',brow=.6,look=(-.7,0),blur=2.,**CLP)
    s.put(Toi(**MUMT),760,1790,1560,turn=.18,tilt=-3,mouth='smile',lid=.60,ang=7,look=(.3,0),shadow=0,lh=(-.04,.53),rh=(.05,.55));return s.done()
def g3():   # posy hears it
    im,M=cam(plate('../bld/ft/B.png',1.4),1.55,1180,560);s=Scene(im,M,WARM)
    crowd(s,CB,[(3.0,3.4),(3.9,4.2),(4.8,3.2),(2.1,5.2),(1.0,6.1)],'calm',5)
    s.put(Toi(**INKU),1010,1180,860,turn=.35,tilt=-4,mouth='dot',brow=1.,look=(.6,0),lh=(-.05,.46),rh=(.05,.44));s.put(Toi(**POST),1420,1190,840,turn=-.30,tilt=6,mouth=(.7,.9,0),brow=.7,look=(-.5,1.),pitch=.07,lh=(-.05,.44),rh=(.10,.72),rk='point',ra=75);return s.done()
def g4():   # the kitchen
    f='../bld/c1/L.png';im,M=cam(plate(f,0,1.10,1.0),1.10,980,545);s=Scene(im,M,(.84,.93,1.0))
    s.put(Toi(**MUMT),1190,1560,1380,turn=-.35,lean=-8,tilt=-8,shadow=0,mouth=(.7,1.,.5),lid=.7,look=(-.8,-.2),rh=(.06,.52),lh=(-.30,.62));P=Toi(**INKU);s.put(P,760,1690,1290,turn=-.05,tilt=-4,shadow=0,mouth='wob',brow=1.,look=(.5,.2),lh=(-.05,.46),rh=(.05,.44),sweat=((-.70,.42),),fx=lambda c,q:q.hand(V(-.118,.640),(-.5,-.86),'relax',1,1.15));return s.done()
if __name__=='__main__':
    for n in AR:cv2.imwrite(f'mt/T_{n}.jpg',globals()[n]().clip(0,255).astype(np.uint8),[1,95])
