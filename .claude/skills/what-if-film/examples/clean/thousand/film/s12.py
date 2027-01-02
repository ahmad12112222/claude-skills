from places import *
from places import _i
R=Reel('s12','dusk');UT=dict(tint=(.84,.80,.96));U=lambda k,b=0:s4(k,b,1.22)
wall_=[((K4,k),None) for k in()]
til=lambda *K,x=-.55,key='UC',say=None,**k:WSIT(K4,key,TI,x,1.29,*K,say=say,**{**dict(z=.58),**k})
ink=lambda *K,x=960,y=1560,h=1290,**k:A(IB,x,y,h,*K,**k)
TC=lambda cam_,*K,say=None,b=0,pre=None,post=None,**k:ST(U('UC',b),cam_,pre,til(*K,say=say,**k),post,**UT)
BKH=dict(lh=(-.10,.435),rh=(.10,.435),lk='grip',rk='grip');BKF=lambda band=0,k_=.62,r=-4:(lambda t,d:(lambda c,P:(lambda o:(book(c,o.x(),o.y(),k_*P.k/1000,r=r,band=band),P.hand(V(-.125,.418),(.5,.85),'grip',1,1.),P.hand(V(.125,.418),(-.5,.85),'grip',-1,1.)))(P.P(V(0,.47)))))
# 1
R.beat('s12_01',(ST(U('UW'),(1.03,1.12,960,540),til(dict(hy=-30,by=-10,g='hold'),(.6,dict(hy=-50)),key='UW',x=-.3,mouth='flat'),A(IB,0,0,1.28,dict(hy=30,by=50,pitch=-.08),(.55,dict(pitch=0.,hy=60)),w=(K4,'UW',-3.4,-1.6),mv=(1.5,0),walk=11,mouth='flat',shadow=.3),**UT),('feet',0)),ST(U('UC',1.),(1.10,1.2,960,500),til(dict(hy=-20,lid=.8,**BKH),(.5,dict(hy=-44,lid=.9)),mouth='flat',fx=BKF()),**UT),w=[.6,.4])
R.beat('s12_02',TC((1.3,1.38,1110,430),dict(hy=-44,lid=.8,**BKH),(.4,dict(hy=-30,brow=.5)),say='s12_02',sm=0.,fx=BKF()),lead=.2,tail=.25)
R.beat('s12_03',(ST(U('UG'),(1.04,1.2,960,560),**UT),('tone',0)),ST(U('UC',3.),(1.34,1.42,760,470),ink(dict(hy=40,lid=1.,brow=1.1,g='side'),(.5,dict(hy=10,lid=.7,brow=.3)),x=760,mouth='flat'),**UT),w=[.55,.45])
R.beat('s12_04',ST(U('UC',3.),(1.4,1.46,760,470),ink(dict(hy=44,lid=.9,brow=.9,g='shrug'),x=760,say='s12_04',sm=.1),**UT))
def prn(c,t,d):c.translate(960,560);fl(c,rr(-330,-120,330,160,30),'D8DCE8',11);fl(c,P_([(-230,-120),(-200,-330),(200,-330),(230,-120)]),'FFFBF0',9);fl(c,rr(-250,60,250,110,10),'5A6078',8);y=80+min(170,t*190);fl(c,rr(-200,90,200,y+60,4),'FFFBF0',8);chalk(c,'INKU',0,0,92,'5A3AA0',1);chalk(c,'printers that print',0,52,34,'5A6078',1);c.drawCircle(280,-70,14,skia.Paint(AntiAlias=True,Color=C('5AC06A')))
R.beat('s12_05',TC((1.34,1.4,1110,430),dict(hy=-40,lid=.8,brow=.1,**BKH),(.5,dict(hy=-20,tilt=-5.)),say='s12_05',sm=0.,fx=BKF()),(ST(U('UC',9.),(1.1,1.2,960,540),PR(prn),free=1,**UT),('printer',0)),w=[.58,.42])
R.beat('s12_06',TC((1.6,1.75,1110,680),dict(hy=-6,pitch=-.10,lid=.6,look=(0,-.8),**BKH),mouth='flat',fx=BKF(0,.72)),tail=.3)
R.beat('s12_07',TC((1.5,1.62,1110,410),dict(hy=-20,pitch=-.04,lid=.7,**BKH),(.35,dict(hy=-44,lid=.9,pitch=0.,brow=.2)),say='s12_07',sm=0.,fx=BKF()),(lambda t,i,d:thA.A6(min(1.1,t),int(min(1.1,t)*FPS),1.15),('catch',.4)),w=[.62,.38],lead=.25,tail=.25)
R.beat('s12_08',(ST(U('UC',3.5),(1.5,1.62,760,460),ink(dict(hy=36,lid=1.,brow=1.1,g='fists'),(.5,dict(hy=0,look=(-.6,.1))),x=760,mouth='flat'),**UT),('heart',0)),tail=.45)
PLG=lambda t,i,d:ST(s4('LK',2.5),(1.3,1.38,960,480),A(I,960,1560,1300,dict(hy=0,lid='happy',brow=1.4,g='cheeks'),mouth='sad'),A(KIDS[3],330,1520,1180,dict(hy=44,brow=1.),mouth='dot'),PR(lambda c,t,d:(tear(c,t,858,492,.8),tear(c,t+.5,1064,492,.8),deskf(c))),old=.2)(t,i,d)
HRS=lambda t,i,d:ST(U('UC',9.),(1.0,1.06,960,540),PR(lambda c,t,d:[(c.save(),c.translate(330+420*j,560),c.scale(.62,.62),im_(c,a,0,0,520,(-4,3,-3,4)[j],12),c.restore()) for j,a in enumerate((old_pic('med'),sepia(cv2.imread('../th/boy.png').astype(np.float32),.25),old_pic('horse'),sepia(cv2.imread('../th/boy.png').astype(np.float32),.9))) if t>.14*j]),free=1,**UT)(t,i,d)
R.beat('s12_09',TC((1.4,1.46,1110,430),dict(hy=-44,lid=.85,brow=.5,**BKH),(.5,dict(hy=-26)),say='s12_09',sm=0.,fx=BKF()),(HRS,('snaps',0)),PLG,TC((1.6,1.7,1110,400),dict(hy=-40,lid=.95,brow=1.,**BKH),(.5,dict(tilt=5.)),say='s12_09',sm=0.,fx=BKF()),w=[.20,.28,.24,.28],tail=.3)
R.beat('s12_10',ST(U('UC',4.),(1.3,1.4,760,520),ink(dict(hy=50,lid=.9,rh=(.05,.62),rk='grip',lh=(-.12,.42)),(.5,dict(hy=70,look=(.4,0))),x=760,mouth='flat'),**UT),(ST(U('UW',.5),(1.4,1.9,1560,520),**UT),('creakl',.1)),(ST(U('UC',5.),(1.6,1.8,960,900),PR(lambda c,t,d:[(fl(c,smp([(700+q*330,900),(760+q*330,820),(900+q*330,810),(960+q*330,880),(1010+q*330,950),(990+q*330,1000),(690+q*330,1000)],1,.9),'E2303E' if q==0 else 'F4F0FA',12),fl(c,rr(684+q*330,985,1016+q*330,1016,12),'FFFFFF',9),fl(c,rr(730+q*330,500,900+q*330,830,10),'2E2450',11)) for q in(0,1)]),**UT),('scuff',.5)),w=[.34,.33,.33],tail=.15)
R.beat('s12_11',TC((1.5,1.66,1110,410),dict(hy=-40,lid=1.,brow=1.1,**BKH),(.45,dict(hy=-20,pitch=-.06,look=(0,-.5))),(.8,dict(hy=-42,pitch=0.,look=(0,0))),say='s12_11',sm=-.1,fx=BKF()),lead=.25,tail=.35)
R.beat('s12_12',(TC((1.3,1.4,1110,560),dict(hy=0,pitch=-.10,lid=.7,**BKH),(.5,dict(hy=-10)),mouth='flat',fx=lambda t,d:BKF(1 if t>.55*d else 0,.70)(t,d)),('thudl',.15),('snapb',.55)),tail=.3)
R.beat('s12_13',TC((1.34,1.44,1110,430),dict(hy=-20,lid=.9,**BKH),(.3,dict(hy=-40,brow=.6)),say='s12_13',sm=0.,fx=BKF(1)),TC((1.1,1.2,1000,500),dict(hy=-40,lid=.9,lh=(-.20,.44),lk='flat',la=190,rh=(.08,.46),rk='grip'),(.4,dict(hy=-20,look=(0,.3))),say='s12_13',sm=.1),w=[.55,.45],lead=.25,tail=.4)
R.beat('s12_14',ST(U('UC',3.5),(1.5,1.66,760,460),ink(dict(hy=36,lid=1.,brow=1.3,g='side'),(.25,dict(hy=0)),(.5,dict(tilt=6.,lid=.6)),(.75,dict(tilt=-4.,lid=1.)),x=760,mouth='wob'),**UT),tail=.5)
# 15-16 the wall, from behind
def both(s,t,i,d):
    for P,x,K in((TI,-.10,[dict(hy=180-14,by=180),(.5,dict(hy=180+30),.5)]),(IB,-1.05,[dict(hy=180+10,by=180),(.7,dict(hy=180-20),.5)])):X,Y,q=proj(x,-.05,.58,**K4['UP']);A(P,X,Y,1.28*q,*K,g='side')(s,t,i,d)
WL=hull(K4,'UP',(-3.57,0,.53),(5.4,.26,.535)).tolist()
R.beat('s12_15',ST(U('UC'),(1.06,1.10,960,540),til(dict(hy=-10,lid=.8,g='desk'),(.5,dict(hy=0)),x=-.35,mouth='flat'),WSIT(K4,'UC',IB,-1.45,1.28,dict(hy=20,lid=.8,g='desk'),(.5,dict(hy=0,look=(0,.2))),mouth='flat',z=.58),**UT),(ST(U('UP'),(1.02,1.10,960,560),both,FR(WL),**UT),('birds',0)),w=[.5,.5],lead=.2,tail=1.0)
def dusk(t,i,d):
    u=t/d;m=ST(U('UP'),(1.10,1.04,960,560),both,FR(WL),tint=(.84,.80,.96))(t,i,d);return m*(1-.48*u)*np.float32([1+.35*u,1-.02*u,1-.16*u])
R.beat('s12_16',(dusk,('soft',0)),tail=1.5)
if __name__=='__main__':R.main()
