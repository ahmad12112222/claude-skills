from places import *
from places import _i
R=Reel('s07','home');HB_,HW_=s3('HB',2.),s3('HW',2.);HI,HG_,HWd,HR,HL=hb('I',1.5),hb('G',1.5),hb('W'),hb('R',1.5),hb('L')
E_=dict(tint=EV_);ink=lambda *K,x=960,y=1560,h=1300,**k:A(I,x,y,h,*K,**k);ozz=lambda *K,x=960,y=1560,h=1330,**k:A(OZP,x,y,h,*K,**k);til=lambda *K,x=960,y=1540,h=1290,**k:A(TI,x,y,h,*K,**k)
THR=[(400,330),(470,290),(560,300),(660,290),(760,330),(800,620),(850,1060),(620,1090),(390,1060),(390,620)]
def drop_(c,t,d,P=THR,a=.25):u=ez(min(1,max(0,t-a*d)/.28));c.save();c.translate(0,-900*(1-u));sheetc(c,P);c.restore()
# 1-3
R.beat('s07_01',ST(HB_,(1.16,1.26,960,520),ozz(dict(hy=-10,lid=.9,g='chin',look=(0,.8)),(.45,dict(hy=10,lid=1.,brow=1.3,g='up')),x=1250,mouth='smile'),ink(dict(hy=44,g='clasp',lid=.8),x=620,mouth='flat')))
R.beat('s07_02',ST(HB_,(1.5,1.62,1260,450),ozz(dict(hy=-34,lid=1.,brow=1.1,g='clasp'),(.5,dict(tilt=6.,lid='happy')),x=1260,say='s07_02',sm=.5)),lead=.15,tail=.25)
R.beat('s07_03',(ST(HB_,(1.3,1.36,700,480),ink(dict(hy=40,g='shrug',lid=1.,brow=1.2),(.5,dict(hy=10,g='pointl')),x=700,mouth=(.6,1.,-.1))),('whip',0)),(ST(HW_,(1.3,1.36,960,480),ink(dict(hy=-30,g='gasp',brow=1.2),(.5,dict(hy=20)),mouth=(.5,1.,.1))),('whip',0)),(ST(s3('HA',1.5),(1.45,1.52,960,520),ink(dict(hy=30,lid=.5,rh=(.03,.74),rk='fist',rtop=1,lh=(-.14,.42)),(.5,dict(lean=-8)),mouth='sad')),('whip',0)),w=[.32,.38,.34])
# 4
R.beat('s07_04',ST(HB_,(1.1,1.2,960,530),ozz(dict(hy=-20,lid='happy',g='yay'),x=1380,mouth=(.7,1.,.5)),til(dict(hy=-14,lid='happy',g='clasp'),x=960,mouth='smile'),ink(dict(hy=30,lid=.9,g='clasp'),(.45,dict(hy=0,lid=.4,brow=.3)),x=540,mouth='flat')),tail=.25)
# 5
def rush(t,d):x=-300+2600*((t/d*1.9)%1);return x
R.beat('s07_05',(ST(HWd,(1.03,1.10,960,560),lambda s,t,i,d:A(I,rush(t,d),1060,760,dict(hy=58,by=58,lh=(.16,.55),rh=(.20,.50),lk='grip',rk='grip',lean=14),mouth='grin',walk=11,shadow=.3)(s,t*2.1,i,d),**E_),('zip',0),('zip',.5)),ST(HI,(1.24,1.32,960,500),ink(dict(hy=-44,lid=1.,brow=1.2,g='hips'),(.35,dict(hy=40)),(.7,dict(hy=0,lid=.8)),mouth='wob'),**E_),w=[.55,.45])
# 6
THR2=[(1150,400),(1230,350),(1330,360),(1420,350),(1500,400),(1530,640),(1580,1000),(1350,1030),(1130,1000),(1130,640)]
R.beat('s07_06',(ST(HI,(1.06,1.10,700,600),PR(lambda c,t,d:drop_(c,t,d)),ink(dict(hy=-50,by=-40,lh=(-.20,.70),lk='grip',rh=(-.14,.66),rk='grip'),(.4,dict(lh=(-.20,.46),rh=(-.14,.44))),x=1180,y=1260,h=980,mouth='flat'),**E_),('whump',.35)),(ST(HI,(1.16,1.22,1000,600),PR(lambda c,t,d:(sheetc(c,THR),drop_(c,t,d,THR2,.2))),ink(dict(hy=-40,g='hips',lid=.6),(.5,dict(hy=10)),x=1750,y=1300,h=1000,mouth='flat'),**E_),('whump',.3)),w=[.5,.5])
# 7
R.beat('s07_07',(ST(HR,(1.14,1.18,900,560),PR(lambda c,t,d:(sword_(c,760,640-420*(1-ez(min(1,t/(.35*d)))),1.15,4),stand(c,760,1010,1.35))),ink(dict(hy=-44,by=-30,lh=(-.20,.62),lk='grip',rh=(.12,.44)),(.45,dict(g='hips',lid=.6)),x=1240,y=1360,h=1080,mouth='flat'),**E_),('sword',.3)),(ST(HR,(1.24,1.30,1000,560),PR(lambda c,t,d:(umbrella(c,800,720-460*(1-ez(min(1,max(0,t-.15*d)/(.3*d)))),1.2,-5),bin_(c,800,1020,1.25))),ink(dict(hy=-44,by=-30,lh=(-.20,.62),lk='grip'),(.5,dict(g='fold',lid=.7)),x=1290,y=1360,h=1080,mouth='flat'),**E_),('clang',.4)),(ST(hb('R',8.),(1.2,1.24,960,540),PR(lambda c,t,d:(umbrella(c,700,700,2.0,14),plaque(c,1220,640,660,260,(('V. R.',1.5),('do not lose',.9)),70,-4))),free=1),('pop',0)),w=[.38,.34,.28])
# 8-10
gx,gy=960,860
R.beat('s07_08',ST(HG_,(1.2,1.28,1060,480),GE(gx,gy,820,dict(neck=.9,lid=.7,look=(-.6,0)),(.4,dict(neck=1.12,brow=.6)),say='s07_08'),**E_))
R.beat('s07_09',ST(HI,(1.3,1.36,960,480),ink(dict(hy=36,lid=.7,g='fists'),(.5,dict(hy=44,g='shrug')),say='s07_09',sm=.2),**E_))
R.beat('s07_10',ST(HG_,(1.45,1.6,1180,430),GE(gx,gy,820,dict(neck=1.1,lid=.8,look=(-.7,0),brow=.7),(.5,dict(look=(0,-1.),lid=.5,ang=12)),say='s07_10'),**E_),tail=.35)
# 11
R.beat('s07_11',(ST(HL,(1.08,1.2,960,560),ink(dict(hy=-20,lid=1.,brow=1.3,g='gasp'),x=760,y=1160,h=860,mouth='dot',shadow=.3),GE(1230,1010,420,dict(neck=1.2,lid=1.,look=(-.5,0))),shake=shk(.1,7),**E_),('doorbell',.05)),tail=.35)
# 12-16
HM=PR(lambda c,t,d:(c.drawOval(skia.Rect(700,960,1230,1030),skia.Paint(Color=C('1A0820',.5),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,18))),helmet(c,960,830,1.0)))
R.beat('s07_12',ST(HWd,(1.06,1.14,960,560),ozz(dict(hy=-40,by=-20,g='yay',lid=1.,brow=1.2),(.5,dict(hy=30,by=10)),x=760,y=1140,h=880,say='s07_12',sm=.5,shadow=.3),til(dict(hy=40,by=20,g='clasp'),x=1150,y=1130,h=850,mouth='smile',shadow=.3),**E_),ST(HI,(1.24,1.32,960,520),ozz(dict(hy=14,lid=1.,brow=1.2,g='point'),(.5,dict(lean=8)),x=560,say='s07_12',sm=.4),PR(lambda c,t,d:(c.translate(430,-30),helmet(c,960,860,1.05))),**E_),w=[.55,.45])
R.beat('s07_13',ST(hb('R',7.),(1.2,1.34,960,620),HM,free=1,**E_),ST(HI,(1.34,1.42,960,480),ink(dict(hy=20,lid=1.,brow=1.2,g='fists'),(.4,dict(hy=-10,look=(-.5,0))),mouth='grin',sweat=((.66,.36),)),**E_),w=[.66,.34])
R.beat('s07_14',ST(HI,(1.4,1.46,960,470),ink(dict(hy=14,lid=.8,g='shrug'),say='s07_14',sm=.4),**E_))
R.beat('s07_15',ST(HR,(1.24,1.30,960,500),til(dict(hy=-4,pitch=-.06,look=(0,-.5),g='hold'),(.6,dict(hy=-20,lid=.8)),say='s07_15',fx=lambda t,d:(lambda c,P:(lambda o:(helmet(c,o.x(),o.y()+10,.66,0,0,1),P.hand(V(-.15,.50),(.6,.8),'grip',1,1.),P.hand(V(.15,.50),(-.6,.8),'grip',-1,1.)))(P.P(V(0,.50))))),**E_),(ST(hb('R',8.),(1.3,1.4,960,560),PR(lambda c,t,d:helmet(c,960,500,2.2,0,0,1)),free=1,**E_),('tone',.1)),w=[.6,.4])
R.beat('s07_16',ST(HI,(1.45,1.52,960,470),ink(dict(hy=40,lid=.9,brow=1.,g='clasp'),(.4,dict(hy=-10,look=(0,.7))),(.7,dict(hy=36,lid=.7)),say='s07_16',sm=.3),**E_),tail=.25)
# 17-19
SIT_=lambda c,t,d:sheetc(c,THR)
R.beat('s07_17',(ST(HI,(1.06,1.12,760,560),PR(SIT_),ozz(dict(hy=20,lh=(-.19,.44),rh=(.19,.44),lk='flat',rk='flat',lid=.9),(.5,dict(look=(0,-.8),pitch=-.06)),x=600,y=1010,h=760,mouth='smile',ph=1.),PR(lambda c,t,d:(fl(c,smp([(400,880),(600,850),(800,880),(850,1080),(620,1110),(380,1080)],1),'F4F0FA',9),)),ink(dict(hy=-46,by=-30,g='gasp',brow=1.2),x=1330,y=1300,h=1000,mouth='wob'),**E_),('whump',.1)))
R.beat('s07_18',ST(HI,(1.5,1.66,620,420),PR(SIT_),ozz(dict(hy=10,lid=.7,g='fold',brow=.5),(.5,dict(lid='happy',tilt=-6.)),x=600,y=1010,h=760,say='s07_18',sm=.5,ph=1.),GL(600,420,360,(60,150,210),.5),**E_))
R.beat('s07_19',ST(HI,(1.5,1.58,1250,520),ink(dict(hy=-40,lid=.6,brow=.1,g='fold'),(.45,dict(hy=0,lid=.45)),x=1260,y=1440,h=1160,mouth='flat'),**E_),tail=.25)
# 20-24
def toast(c,t,d):c.translate(960,560);c.rotate(-4);fl(c,rr(-300,-360,300,380,10),'F2C23A',10);chalk(c,'YOUR NEW',0,-220,84,'3A1E5A',1);chalk(c,'TOASTER',0,-120,104,'3A1E5A',1);fl(c,rr(-130,-20,130,180,34),'C8D0E0',10);[fl(c,rr(q*58-40,-86,q*58+40,20,16),'D89A4A',7) for q in(-1,1)];fl(c,rr(-130,0,130,40,6),'A8B0C4',6);chalk(c,'instructions',0,290,56,'3A1E5A',1)
R.beat('s07_20',ST(HR,(1.06,1.14,1000,520),til(dict(hy=44,by=50,g='chin'),(.5,dict(hy=60,look=(0,.7))),x=800,y=1360,h=1080,mouth='dot'),ink(dict(hy=40,g='fists'),x=330,y=1420,h=1080,mouth='flat'),**E_),(ST(HR,(1.5,1.72,1420,430),**E_),('soft',0)),(ST(hb('R',8.),(1.1,1.18,960,540),PR(toast),free=1,**E_),('ting',.05)),w=[.36,.30,.34])
R.beat('s07_21',ST(HR,(1.3,1.36,1080,480),til(dict(hy=-36,lid=.9,g='hips'),(.5,dict(tilt=5.,brow=.8)),x=1080,say='s07_21'),**E_))
R.beat('s07_22',ST(HI,(1.36,1.42,960,480),ink(dict(hy=36,lid=.8,g='clasp'),(.5,dict(g='shrug')),say='s07_22',sm=.3),**E_))
R.beat('s07_23',ST(HR,(1.5,1.56,1080,460),til(dict(hy=-30,lid=.55,g='fold',brow=.1),say='s07_23',sm=0.,x=1080),**E_))
R.beat('s07_24',ST(HI,(1.5,1.60,960,470),ink(dict(hy=36,lid=1.,brow=1.,g='fists'),(.3,dict(hy=-14,look=(-.5,.5))),(.65,dict(hy=30,lid=.7)),say='s07_24',sm=.2),**E_),lead=.45,tail=.25)
# 25-30
HH=dict(lh=(-.150,.545),rh=(.150,.545),lk='grip',rk='grip')
R.beat('s07_25',(ST(HWd,(1.10,1.16,960,580),ozz(dict(hy=10,**HH),x=960,y=1200,h=960,mouth='smile',fx=HOL(430),shadow=.3),til(dict(hy=-44,g='clasp'),x=1420,y=1180,h=920,mouth='smile',shadow=.3),ink(dict(hy=44,brow=1.3,g='gasp'),x=480,y=1180,h=930,mouth='dot',shadow=.3),**E_),('pop',.1)))
R.beat('s07_26',ST(HI,(1.2,1.34,960,500),ozz(dict(hy=6,lid='happy',**HH),(.5,dict(tilt=8.)),(.8,dict(tilt=-8.)),say='s07_26',sm=.6,fx=HOL(620,0,20,lid=1.,look=(.2,-.3))),**E_))
R.beat('s07_27',(ST(hb('I',5.),(1.3,1.62,1160,440),GE(900,900,1050,dict(neck=.9,lid=1.,look=(0,-.2),brow=.9),(.4,dict(lid=.35,neck=.55,ang=-10,brow=-.2)),(.75,dict(neck=.35,look=(0,-1.)))),PR(lambda c,t,d:(big(c,(200,1700),(560,980),200,'1F8F86',62,'grip',2.6,1,10),big(c,(1650,1700),(1310,980),200,'1F8F86',118,'grip',2.6,-1,10))),**E_),('deflate',.35)),tail=.2)
R.beat('s07_28',ST(HI,(1.3,1.36,1000,490),ozz(dict(hy=-30,lid=1.,brow=.8,**HH),say='s07_28',sm=.4,fx=HOL(620,0,20,lid=.35,neck=.4)),**E_))
R.beat('s07_29',ST(HI,(1.5,1.54,960,470),ink(dict(hy=36,lid=.8,brow=.2,g='fold'),say='s07_29',sm=.2),**E_),lead=.2)
R.beat('s07_30',(ST(HI,(1.34,1.44,960,500),lambda s,t,i,d:ozz(dict(hy=6,lid='happy',**HH),(.42,dict(lid=1.,brow=1.5,tilt=-10.,lean=-8,eye=1.1),.07),mouth='smile' if t<.42*d else (1.1,1.1,-.2),fx=HOL(620,10 if t<.42*d else 60,20,lid=.35,neck=.4 if t<.36*d else 1.15,look=(1.,0),ang=0 if t<.36*d else -14,mouth='flat'))(s,t,i,d),shake=shk(.42,16),**E_),('chomp',.42),('yelp',.44)),tail=.45)
# 31-33 midnight
NW=night(hb('W'),.62,(1.15,.85,.70));R.bed('tender');NE=dict(tint=(.80,.62,.56))
Z_=PR(lambda c,t,d:[cap_(c,'z',1290+60*j+14*math.sin(t*2+j),470-90*j-30*((t*.5)%1),54+18*j,'BFB4F0') for j in range(3)])
SLP=[LIE(OZP,1240,870,640,-78,'3E8AC0'),LIE(TI,500,900,620,76,'E8A83A',hy=-10),PR(lambda c,t,d:bag(c,800,985,.62,0,-6)) ]
R.beat('s07_31',(ST(NW,(1.04,1.14,920,600),SLP[2],SLP[1],SLP[0],Z_,GL(330,470,360,(40,110,190),.55),**NE),('night',0)),tail=.3)
R.beat('s07_32',ST(night(hb('I',1.5),.66,(1.12,.86,.72)),(1.10,1.22,960,520),ink(dict(hy=30,pitch=-.10,lid=.7,look=(.1,-.7),g='clasp'),(.6,dict(hy=10,look=(0,-.6),lid=.8)),x=960,mouth='flat'),GL(840,480,420,(40,110,190),.35),**NE),tail=.25)
ALONE=Th(**dict(INKU,top='blazer',topc='8A2A3A',tie='FFFFFF',legc='F0E8D4'))
R.beat('s07_33',(ST(plate(f'{BL}ho/france.png',.6,1.08),(1.05,1.10,960,560),A(ALONE,960,1010,520,dict(hy=-10,lid=.6,g='clasp'),mouth='flat',shadow=.35),old=.5,tint=(.85,.94,1.)),('soft',0)),ST(plate(f'{BL}ho/viking.png',.6,1.08),(1.5,1.56,620,560),A(PT,560,800,470,dict(hy=20,lid=.6,g='clasp'),mouth='flat',shadow=.3),old=.5,tint=(.85,.94,1.)),island,ST(NW,(1.12,1.30,900,640),*SLP[::-1],A(I,1560,1170,860,dict(hy=-46,by=-30,lid=.8,look=(-.2,-.5),g='clasp'),(.6,dict(lid=.6)),mouth='flat'),GL(330,470,360,(40,110,190),.55),**NE),w=[.15,.12,.19,.54],tail=1.1)
if __name__=='__main__':R.main()
