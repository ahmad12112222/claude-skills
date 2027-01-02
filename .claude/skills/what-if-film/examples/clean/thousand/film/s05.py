from places import *
from places import _i
R=Reel('s05','warm');YB,YW,YK=(lambda b=0:s4('YB',b)),(lambda b=0:s4('YW',b)),(lambda b=0:s4('YK',b))
BL_=YB(2.);BX=(1.18,1.26,960,520)
til=lambda *K,x=960,**k:A(TI,x,1540,1280,*K,**k);ozz=lambda *K,x=1480,**k:A(OZP,x,1560,1300,*K,**k);ink=lambda *K,x=440,**k:A(I,x,1560,1270,*K,**k)
BK=lambda x,y,k,band=1,r=-5:(lambda t,d:(lambda c,P:(book(c,P.P(V(0,.50)).x()+x,P.P(V(0,.50)).y()+y,k*P.k/1280,r=r,band=band),P.hand(V(-.120,.475),(.5,.85),'grip',1,1.05),P.hand(V(.120,.475),(-.5,.85),'grip',-1,1.05))))
HB2=dict(lh=(-.120,.475),rh=(.120,.475),lk='grip',rk='grip')
w3=(K4,'YW');SEAT=[A(I,0,0,1.28,dict(hy=40,g='fists',lid=.9),w=(K4,'YW',-3.0,7.95)),A(TI,0,0,1.28,dict(hy=-6,g='hold'),w=(K4,'YW',-2.42,7.95)),A(OZP,0,0,1.30,dict(hy=-40,g='fists'),w=(K4,'YW',-1.84,7.95))]
RUN=[A(Th(**CLS[j]),0,0,1.3,dict(hy=s_*40,by=s_*50),mouth=(.5,1.,.4),w=(K4,'YW',x,y),mv=(s_*2.1,0),walk=s_*11,shadow=.3) for j,x,y,s_ in((11,3.6,6.3,-1),(6,4.4,6.7,-1),(7,.2,9.6,1),(3,5.4,8.8,-1))]
# 1
R.beat('s05_01',(ST(YW(),(1.04,1.14,900,560),*RUN[2:],*SEAT,*RUN[:2]),('kids',0)),ST(BL_,BX,ink(dict(hy=42,lid=.9,g='clasp')),til(dict(hy=-8,**HB2),(.3,dict(hy=14,tilt=4.)),fx=BK(0,0,.92)),ozz(dict(hy=-44,g='clasp',lid=.9),(.5,dict(tilt=-5.,brow=.8)))),w=[.42,.58])
INS=lambda g,z=(1.,1.1),b=8.:ST(YB(b),(1.2,1.24,960,560),PR(lambda c,t,d:(c.translate(960,540),c.scale(z[0]+(z[1]-z[0])*ez(t/d),z[0]+(z[1]-z[0])*ez(t/d)),c.rotate(1.2*math.sin(t*1.7)),c.translate(-960,-540),g(c,t,d))),free=1)
# 2
R.beat('s05_02',(INS(lambda c,t,d:(big(c,(300,1700),(560,960),190,'E0A526',70,'grip',2.5,1,10),big(c,(1620,1700),(1370,960),190,'E0A526',110,'grip',2.5,-1,10),book(c,970,560,1.72,r=-3,band=1)),(1.,1.14)),('thudl',.02)),ST(BL_,(1.5,1.62,440,470),ink(dict(hy=40,lid=1.,g='fists',look=(.3,-.5)),(.35,dict(hy=10,look=(0,0),brow=1.3),.1),mouth='wob'),til(dict(hy=-10,g='hold'))),w=[.66,.34])
# 3
MED=old_pic('med');BOYP_=sepia(cv2.imread('../th/boy.png').astype(np.float32),.25)
def pg(L,R_=None,flip=0):return lambda c,t,d:(spread(c,t),[im_(c,a,x,y,w,r) for a,x,y,w,r in L],[cap_(c,s,x,y,z) for s,x,y,z in (R_ or [])])
R.beat('s05_03',ST(BL_,(1.3,1.36,960,480),ink(dict(hy=42,lid=.9,g='fists')),til(dict(hy=6,brow=.5,g='hold'),(.5,dict(hy=-20,tilt=4.)),say='s05_03')),(INS(pg([(MED,540,540,470,-3)],[('1403',540,900,54)]),(1.05,1.16)),('page',0)),(INS(pg([(MED,540,540,470,-3),(BOYP_,1380,520,450,2)],[('1403',540,900,54),('1642',1380,880,54)]),(1.10,1.26)),('snap',0)),(INS(lambda c,t,d:(spread(c,t),im_(c,photo(),960,500,1000,-2),cap_(c,'1890',960,960,64)),(1.02,1.12)),('snap',0)),w=[.28,.26,.22,.24])
# 4
HORSE=old_pic('horse');R.beat('s05_04',(INS(pg([(HORSE,540,540,500,-4)],[('on a horse',540,930,46)]),(1.02,1.1)),('page',0)),(ST(BL_,(1.55,1.62,440,470),ink(dict(hy=38,lid=1.,g='fists',look=(.3,-.6)),(.4,dict(brow=1.3,tilt=-5.)),mouth='dot'),til(dict(hy=-4,g='hold'))),('pop',.1)),(INS(pg([(HORSE,540,540,500,-4),(BOYP_,1380,520,470,3)],[('on a horse',540,930,46),('in a ruff',1380,900,46)]),(1.16,1.26)),('snap',0)),w=[.40,.24,.36])
# 5
R.beat('s05_05',(INS(lambda c,t,d:(c.translate(1140,560),c.scale(1+.75*ez(t/d),1+.75*ez(t/d)),c.translate(-1140,-560),spread(c,t),im_(c,photo(),960,560,1160,-2))),('tone',.1)))
# 6
def grid(c,t,d):
    for j in range(11):
        if t<.11*j:continue
        u=over(min(1,(t-.11*j)/.16));x,y=250+360*(j%5)+(180 if j>=10 else 0)+(0 if j<10 else 540),210+330*(j//5);c.save();c.translate(x,y);c.scale(u,u);im_(c,photo(),0,0,300,(-5,3,-2,6,-4,2,5,-3,4,-6,2)[j],10);c.restore()
R.beat('s05_06',ST(BL_,(1.28,1.34,960,490),ink(dict(hy=40,g='fists')),til(dict(hy=20,brow=.6,g='up'),(.5,dict(hy=-8,g='hold')),say='s05_06',sm=.2)),(INS(grid,(1.,1.06)),('snaps',0)),w=[.4,.6])
# 7
SNZ=lambda P,bg,tint,ol,x=960:ST(bg,(1.14,1.20,960,520),A(KIDS[2],x-420,1420,1120,dict(hy=0,g='clasp'),mouth='flat',shadow=.3),A(P,x,1420,1130,dict(hy=0,lid=.9,g='clasp',pitch=.05),(.25,dict(pitch=.20,lid=.4,tilt=-6.)),(.58,dict(pitch=-.16,lean=20,lid=0.,tilt=0.),.07),mouth=None,rest='flat',shadow=.3,nob=1),A(KIDS[0],x+420,1420,1110,dict(hy=0,g='clasp'),(.62,dict(hy=-40,brow=1.)),mouth='flat',shadow=.3),PR(lambda c,t,d:[c.drawLine(x+70*math.cos(a),690+70*math.sin(a),x+(170+300*(t/d-.58))*math.cos(a),690+(170+300*(t/d-.58))*math.sin(a),skia.Paint(AntiAlias=True,Color=C('FFFFFF',.85),StrokeWidth=12,StrokeCap=skia.Paint.kRound_Cap)) for a in np.linspace(0,6.28,11)] if t>.58*d else 0),old=ol,tint=tint)
def flash_(f):
    def g(t,i,d):m=f(t,i,d);u=max(0,1-abs(t-.64*d)/.10);return m+255*u
    return g
R.beat('s05_07',(flash_(SNZ(Th(**dict(INKU,top='jumper',topc='6A5A4A')),s4('YW',1.),(.8,.92,1.),.95)),('achoo',.55)),(flash_(SNZ(Th(**dict(INKU,top='blazer',topc='3A5A4A',tie='D8A83A')),s3('HA',1.5),(.9,.96,1.),.45)),('achoo',.55)),ST(BL_,(1.5,1.58,440,470),ink(dict(hy=4,lid=.5,brow=.1,g='fists'),(.5,dict(tilt=6.,hy=-10)),mouth='flat')),w=[.36,.32,.32])
# 8-10
R.beat('s05_08',ST(BL_,(1.36,1.44,1400,480),til(dict(hy=34,g='hold',lid=.9)),ozz(dict(hy=-20,g='chin',look=(0,.8)),(.5,dict(hy=-38,g='shrug',brow=.8)),say='s05_08'),),)
R.beat('s05_09',ST(BL_,(1.40,1.46,980,470),til(dict(hy=36,lid=.5,brow=.2,g='hold'),(.5,dict(lid=.9,brow=1.2,tilt=-4.)),say='s05_09',sm=0.),ozz(dict(hy=-44,g='clasp'))))
R.beat('s05_10',ST(BL_,(1.5,1.56,1450,480),ozz(dict(hy=-30,lid=.8,g='chin',look=(0,.7)),(.3,dict(hy=-10,brow=1.,lid=1.)),say='s05_10',sm=.3)),lead=.30)
# 11-13
R.beat('s05_11',ST(YB(3.),(1.30,1.38,960,490),til(dict(hy=-26,lid=.8,g='hold',look=(-.2,-.5)),(.35,dict(hy=10,lid=1.)),say='s05_11',fx=BK(0,20,.8,0))),ST(YB(3.),(1.5,1.66,960,450),til(dict(hy=-30,lid=.9,g='hold'),(.5,dict(hy=-44,brow=.5)),say='s05_11'),ink(dict(hy=44,g='fists',lid=1.))),w=[.5,.5])
R.beat('s05_12',ST(YB(3.),(1.5,1.56,500,470),ink(dict(hy=36,lid=.9,brow=.6,g='fists'),say='s05_12',sm=0.)),lead=.12,tail=.16)
R.beat('s05_13',(ST(YB(4.),(1.55,1.75,960,440),til(dict(hy=-34,lid=.75,brow=.9,g='hold'),(.35,dict(hy=-10,look=(0,-.4))),say='s05_13',sm=0.,rest='flat')),('soft',0)),lead=.25,tail=.45)
# 14
R.beat('s05_14',ST(YB(3.),(1.45,1.58,470,500),ink(dict(hy=34,lid=1.,brow=.8,g='fists'),(.25,dict(hy=8,pitch=-.16,look=(0,-1.),lid=.55)),mouth='sad')),tail=.55)
# 15
R.beat('s05_15',ST(YB(2.),(1.10,1.16,960,540),ink(dict(hy=20,g='fists',lid=.9),(.6,dict(hy=44))),til(dict(hy=6,lid='happy',g='hold'),(.5,dict(lid=1.))),ozz(dict(hy=-16,lid='happy',g='yay')),),(ST(YB(3.),(1.34,1.6,900,470),ink(dict(hy=40,lid=1.,brow=1.,g='fists'),(.5,dict(hy=0,lid=.5,brow=.1)),x=520),til(dict(hy=-46,lid=.6,brow=-.1,g='hold'),(.55,dict(lid=.75)),x=1230,mouth='smirk')),('sting',.45)),w=[.52,.48],tail=.25)
# 16-19
R.beat('s05_16',ST(BL_,(1.30,1.36,1380,490),ozz(dict(hy=-24,g='point'),(.3,dict(hy=10,g='up')),say='s05_16'),til(dict(hy=36,lid=.6,g='hold'))),ST(BL_,(1.5,1.62,1450,460),ozz(dict(hy=-14,g='gasp',brow=1.2),(.5,dict(hy=-34,tilt=6.)),say='s05_16')))
R.beat('s05_17',ST(BL_,(1.5,1.54,450,470),ink(dict(hy=42,lid=.7,brow=.1,g='fold'),say='s05_17',sm=0.)))
R.beat('s05_18',ST(BL_,(1.5,1.56,1450,470),ozz(dict(hy=-42,lid=1.,brow=1.1,g='fists'),(.4,dict(lean=-10)),say='s05_18')))
R.beat('s05_19',ST(BL_,(1.55,1.70,450,460),ink(dict(hy=20,lid=.8,look=(0,.8),g='chin'),(.45,dict(hy=36,lid=.9)),say='s05_19',sm=.2)),lead=.35,tail=.55)
if __name__=='__main__':R.main()
