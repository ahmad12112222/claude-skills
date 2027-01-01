"""Tall covers for the Shorts.   cov9.py lava|sneeze|doors|fly|home"""
import sys,os;K9=sys.argv[1];sys.argv=['x','x'];exec(open(f'{K9}2.py').read().split("\nif __name__=='__main__'")[0])
S_=dict(drift=0.,orbit=0.,nopunch=1,hh=0.)
def bigs(c,L,rot=-3):   # every outline first, so no line of words covers another
    for ps in(0,1):
        for s_,x,y,z,col in L:
            f=skia.Font(LIL,z);f.setSkewX(-.08);w=f.measureText(s_);q=min(1.,960/w);c.save();c.translate(x,y);c.rotate(rot);c.scale(q,q)
            if not ps:
                for dy in(.07,0):p=Pt('140836',1,z*.30);p.setStrokeJoin(skia.Paint.kRound_Join);c.drawString(s_,-w/2,z*dy,f,p)
            else:c.drawString(s_,-w/2,0,f,Pt(col))
            c.restore()
if K9=='lava':
    def d(c,t,x):
        x.prop((.18,1.0,LV-.25),lambda c:monster(c,.9,2.30,1.,(0,.5),(.85,.85),1.08));brd(x,c,(-.02,3.55,0),.4,turn=.05,bob=-.16,lid=1.,eye=1.2,brow=1.5,mouth=(1.,1.3,-.4),lh=(-.34,.72),rh=(.34,.72),lk='open',rk='open',tilt=-7,sweat=((-.8,.3),(.8,.45)));embers(c,1.2,60)
    shot('cv',2.,P_('J'),lambda t:Cam((.10,6.25,.62),(.03,2.2,1.34),25,-9),d,**S_);T9=[("THE FLOOR",540,350,178,'FFFFFF'),("IS LAVA",540,560,240,'FFE14A')]
if K9=='sneeze':
    def d(c,t,x):
        X,Y,k,_=x.at((1.1,3.0,LVb));c.save();c.translate(X,Y);c.scale(1,.30);c.drawCircle(0,0,1.0*k,Pt('140A40',.55,0,.05*k));c.restore();nan_(x,NP,t);bag(c,nan,(-.19,.36),nan.k*.9);x.prop((1.02,2.95,2.16),lambda c:piano(c,-10))
        x.put(ink,(.02,2.35,LVb),1.2,turn=.25,lid=.95,eye=1.25,brow=1.6,mouth=(.9,1.2,-.5),look=(.5,-.5),lh=(-.31,.74),rh=(.33,.78),lk='open',rk='open',tilt=-5,sweat=((-.8,.3),(.8,.45)));nose(c,.3,1.);motes(c,x)
    shot('cv',2.,'s2/sA+s2/sU',lambda t:Cam((.38,-.75,.62),(.56,3.0,1.98),25,4),d,**S_,sat=.8,tint=(.92,1.,1.14),bg='6FA2CC');T9=[("DON'T",330,360,190,'FFFFFF'),("SNEEZE!",540,565,225,'FFE14A')]
if K9=='doors':
    def d(c,t,x):
        maw(c,540,1110,590,1.02,.3);lines(c,t,540,900,40,900,'FFFFFF',.5);ink.rt=0.;ink.draw(c,540,1850,880,turn=.05,lid=1.,eye=1.2,brow=1.5,mouth='wob',sweat=((-.8,.35),(.82,.5)),**wob_(.1))
    shot('cv',2.,P_('dH'),lambda t:Cam((0,-.9,1.1),(0,1.9,1.05),22,4),d,**S_);T9=[("NOT THE",540,335,150,'FFFFFF'),("TOILET!",540,530,225,'FFE14A')]
if K9=='fly':
    _q=open('fly2.py').read();_q=_q[_q.index('def z2(c,t,x):'):_q.index("shot('z2'")];assert _q.count(',20,1000,t')==1;exec(_q.replace(',20,1000,t',',170,800,t').replace('1330,1650','1290,1560').replace('540,1030,330','540,1010,300'))
    def d(c,t,x):z2(c,.9,x)
    shot('cv',2.,None,lambda t:Cam((0,-3,1),(0,0,1),25,0),d,**S_);T9=[]
if K9=='home':
    def d(c,t,x):
        duke.stand(c,*(lambda A_:(A_[0],A_[1],1.0*A_[2]))(x.at((6.55,6.15,7.02))),run=.3,t=.4,lid=1.,ang=14,mouth=.7,tongue=1);g=gait(.62,1,1,age='kid');g.update(turn=.25,lid=1.,eye=1.2,brow=1.5,mouth=(1.,1.3,-.3),shadow=0,tilt=-6);x.put(inkB,(8.35,5.75,6.98),1.2,**g);worn(c,inkB,.4,('veil','medal','pants'));cup(c,inkB,g['rh'],.4);lines(c,t,600,1050,40,760,'FFFFFF',.5)
    shot('cv',2.,P4('sQ'),lambda t:Cam((11.7,4.45,7.35),(7.6,5.95,7.95),25,-6),d,**S_);T9=[("60 SECONDS",540,500,170,'FFE14A'),("BEFORE MUM!",540,670,140,'FFFFFF')]
live.SH=SH;live.VO=VO;start(VO,'cv');live.NOW[:]=[1.,0.];live.PREV.clear();live.CNT.clear();r=live._one0(len(SH)-1,1.,0)
if K9=='lava':s=cv2.resize(r,(270,480),interpolation=cv2.INTER_AREA);h=np.clip(s-np.float32([150,150,178]),0,255);h=cv2.GaussianBlur(h,(0,0),12);r=r+cv2.resize(h,(W,H))*.5
r=np.clip(r,0,255);m=r.mean(2,keepdims=True);r=np.clip((m+(r-m)*1.14-128)*1.05+131,0,255).astype(np.uint8)
Sf=skia.Surface(W,H);c=Sf.getCanvas();c.clear(0)
if K9=='home':clock(c,4,5.)
bigs(c,T9)
m=Sf.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);A=m[...,3:]/255;o=(m[...,:3]*A+r*(1-A)).clip(0,255).astype(np.uint8);os.makedirs('/home/user/videos/shorts/covers',exist_ok=True);cv2.imwrite(f'/home/user/videos/shorts/covers/short_cover_{K9}.jpg',o,[1,94]);cv2.imwrite(f'cv_{K9}.jpg',cv2.resize(o,(432,768),interpolation=cv2.INTER_AREA))
