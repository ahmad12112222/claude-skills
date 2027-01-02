from places import *
from places import _i
R=Reel('s06','montage')
FR_=lambda c:(chalk(c,'Où est la bibliothèque?',930,300,120,'F6F4EC',1),chalk(c,'la baguette   le fromage',930,470,80,'F6D46A',1),cl(c,[(330,345),(1530,335)],9,'F7A8B4'))
MA=lambda c:(chalk(c,'4 + 7 =',930,430,240,'F6F4EC',1),chalk(c,'12  15  9  3',930,620,70,'A8D8F0',1));SC=lambda c:(chalk(c,'BONES',90,140,120,'F6D46A'),cknight(c,1300,640,1.6),chalk(c,'206 of them',90,320,90),chalk(c,'(count yours)',90,450,70,'A8E87A'))
ink=lambda *K,x=960,**k:A(I,x,1560,1300,*K,**k);DK_=PR(lambda c,t,d:deskf(c))
# 1
R.beat('s06_01',ST(s3('HA'),(1.05,1.16,960,560),A(Th(**CLS[1]),0,0,1.3,dict(hy=-30,by=-20,g='wave'),w=(K3,'HA',-1.1,1.9),mouth='smile'),A(Th(**CLS[5]),0,0,1.3,dict(hy=-10),w=(K3,'HA',1.2,2.6),walk=1.7,mouth='smile'),A(IB,0,0,1.28,dict(hy=8,lid=.8,rh=(.17,.66),rk='open',ra=80),(.5,dict(hy=-28,lid='happy')),w=(K3,'HA',.1,-1.0),mv=(.1,-1.4),walk=1.8,mouth='smile'),refl=.16))
# 2
R.beat('s06_02',ST(board('LB','fr',FR_),(1.06,1.12,900,540),A(FRT,1330,1230,960,dict(hy=-30,g='clasp',lid=.8),(.5,dict(brow=1.,lid=1.)),mouth='smile',fx=lambda t,d:beret),A(I,420,1420,1080,dict(hy=40,by=20,g='up',lid=.8),mouth=(.5,1.,.3))),
 ST(board('LB','fr',FR_,2.),(1.45,1.56,1100,440),A(FRT,1100,1500,1300,dict(hy=-14,lid=1.,brow=1.3,g='cheeks'),(.5,dict(tilt=-8.,lid='happy')),mouth='wob',fx=lambda t,d:beret),PR(lambda c,t,d:(tear(c,t,1000,432,.8),tear(c,t+.5,1180,432,.8)))),
 ST(s4('LK',3.),(1.35,1.45,960,470),ink(dict(hy=10,lid=.7,g='desk'),(.4,dict(hy=-14,look=(-.6,0),brow=.9,lid=1.)),mouth='wob'),DK_),w=[.34,.38,.28])
# 3
F_=field();R.beat('s06_03',(ST(F_,(1.05,1.10,960,560),A(PET,1560,1260,1060,dict(hy=-44,by=-20,g='hips',lid=.7),mouth='flat',shadow=.35),A(I,760,1260,1000,dict(hy=40,by=30,rh=(-.10,.74),rk='grip',lh=(.16,.62),lk='point',la=10,lean=-10),(.52,dict(rh=(.24,.72),lean=16,hy=54),.09),mouth='grin',shadow=.35),PR(lambda c,t,d:javelin(c,680,490,.95,-16) if t<.55*d else javelin(c,900+(t-.55*d)*6200,430-(t-.55*d)*1900,.95,-17))),('whoosh',.55)),
 ST(F_,(1.4,1.48,1200,460),A(PET,1380,1420,1240,dict(hy=-50,g='hips'),(.2,dict(hy=40,brow=1.4,look=(.5,.9),g='side'),.3),mouth='dot'),A(I,880,1440,1180,dict(hy=54,lid=.6,brow=.1,g='hips'),(.5,dict(hy=10,lid=.9,brow=.9)),mouth='smile')),
 (ST(plate(f'{BL}ho/viking.png',6.,1.08) if 0 else s4('OF',0),(1.05,1.14,960,560),PR(lambda c,t,d:(javelin(c,1010,600 if t>.10 else -400+10000*t,1.1,78+5*ring(max(0,t-.10),30,6)),sheep(c,620,980,1.5,1,t),sheep(c,1400,1010,1.7,-1,t+1),fl(c,rr(216,560,236,960,4),'7A4A2A',7),fl(c,rr(90,520,470,660,12),'2F8A5A',9),chalk(c,'WALES',282,618,84,'FFFFFF',1)))),('thunk',.10)),w=[.36,.30,.34])
# 4
def fing(t,d):
    u=t/d;n=1 if u<.22 else 2 if u<.42 else 3 if u<.60 else 0
    return n
def romans(c,t,d):
    n=fing(t,d)
    if n:hand_up(c,960,640,n,150)
    else:
        hand_up(c,1120,700,2,150,-1,10);hand_up(c,700,690,1,150,1,-4);chalk(c,'IV',930,250,150,'F6D46A',1)
R.beat('s06_04',ST(board('LB','ma',MA),(1.05,1.10,920,540),A(FI,1480,1230,980,dict(hy=-20,by=-8,g='point'),mouth='smile'),A(KIDS[3],330,1460,1060,dict(hy=150,by=160),mouth='flat'),A(I,820,1480,1080,dict(hy=176,by=180,lh=(-.16,.62),lk='open',la=95,lfront=1),mouth='flat')),(ST(s4('LK',7.),(1.3,1.36,960,500),PR(romans),free=1),('ticks',0)),ST(s4('LK',3.),(1.28,1.38,960,480),ink(dict(hy=8,lh=(-.05,.70),rh=(.05,.70),lk='point',rk='point',la=55,ra=125,lid=.9),(.4,dict(hy=-16,brow=1.2,look=(-.5,0))),mouth='dot'),PR(lambda c,t,d:deskf(c,-60,1980,930)),A(KIDS[1],300,1560,1200,dict(hy=50,lid=.9,brow=1.),mouth='dot'),A(KIDS[8],1640,1560,1200,dict(hy=-50,brow=1.),mouth='dot')),w=[.30,.42,.28])
# 5-6
VI=lambda t,d:(lambda c,P:violin(c,P,t))
R.beat('s06_05',ST(s4('LK',2.),(1.10,1.18,960,520),A(FRT,1560,1480,1260,dict(hy=-44,g='offer'),mouth='smile') if 0 else A(SEC,1560,1480,1260,dict(hy=-44,lh=(-.20,.60),lk='flat',la=170),mouth='smile'),ink(dict(hy=40,g='fists',lid=.9),(.5,dict(hy=4,lid=.5,brow=-.2)),x=820,mouth='flat')),(ST(s4('LK',3.),(1.34,1.44,960,500),ink(dict(hy=-14,lid=.5,tilt=-8.,lh=(.10,.72),lk='grip',rh=(.16,.52),rk='grip'),(.5,dict(lid=.0)),mouth='flat',fx=VI)),('violin',0)),w=[.48,.52])
R.beat('s06_06',ST(s4('LK',2.),(1.12,1.20,960,540),ink(dict(hy=-10,lid=0.,nob=1,tilt=-8.,lh=(.10,.72),lk='grip',rh=(.16,.52),rk='grip'),(.5,dict(tilt=4.)),mouth='flat',fx=VI,x=960),A(KIDS[0],330,1520,1180,dict(hy=40,g='cheeks',lid='happy',brow=1.3),mouth='sad'),A(KIDS[4],1620,1520,1220,dict(hy=-44,lid='happy',brow=1.3),mouth='wob'),PR(lambda c,t,d:(tear(c,t,320,560,.8),tear(c,t+.4,430,560,.8),tear(c,t+.7,1560,530,.8),notes(c,t,1180,620)))),
 ST(s3('HB',2.),(1.14,1.24,960,520),A(CAR,900,1500,1260,dict(hy=20,lid=.6,brow=1.1,rh=(.115,.74),rk='fist',rtop=1,re=-1,lh=(-.14,.45),lk='grip'),(.4,dict(hy=-14,lid='happy')),mouth=(.5,1.,-.1)),PR(lambda c,t,d:(tear(c,t,962,448,.7),fl(c,rr(676,250,700,1100,6),'E8B03A',8),fl(c,rr(1150,232,1660,372,54),'FFFFFF',9),fl(c,P_([(1196,352),(1262,362),(1120,430)]),'FFFFFF',9),c.drawRect(skia.Rect(1186,330,1290,361),skia.Paint(Color=C('FFFFFF'))),cap_(c,'Hello, Keith?',1405,326,66,'3A1E5A')))),w=[.56,.44])
# 7
SKH=lambda t,d:(lambda c,P:(lambda o:skull(c,o.x(),o.y()-70*P.k/1300,.95*P.k/1300,-6))(P.P(V(.02,.56))))
R.beat('s06_07',ST(board('LB','sc',SC),(1.06,1.12,960,540),A(SEC,1400,1240,1000,dict(hy=-30,g='hips'),mouth='smile'),A(KIDS[3],1000,1420,1060,dict(hy=-60,by=-40,lh=(-.18,.56),lk='flat',la=170),mouth='smile',fx=lambda t,d:(lambda c,P:(lambda o:skull(c,o.x()-50,o.y()-40,.55,-4))(P.P(V(-.18,.58))))),A(I,560,1440,1080,dict(hy=50,by=30,g='fists'),mouth='flat')),
 ST(s4('LK',3.),(1.34,1.44,960,500),ink(dict(hy=4,g='hold',lid=1.,brow=.9,look=(0,-.6)),(.45,dict(lid='happy',tilt=7.)),mouth=(.5,1.,.5),fx=SKH)),
 ST(s4('LK',2.5),(1.2,1.28,960,500),A(KIDS[3],420,1520,1200,dict(hy=46,brow=1.3),mouth='dot'),ink(dict(hy=4,g='hold',lid='happy'),(.35,dict(hy=40,lid=1.,brow=1.1)),(.65,dict(hy=-40)),mouth='smile',fx=SKH),A(SEC,1520,1500,1290,dict(hy=-46,g='cheeks',brow=1.3),mouth='dot')),w=[.34,.36,.30])
# 8
def taters(n):return lambda c,t,d:(c.translate(960,620),c.scale(1.0+.05*ring(t,20,7),1.0),trayd(c,0,120,3.2,'3E8AC0',3,0),[potato(c,-170+92*(j%4)-20*(j//4),40-70*(j//4),.72) for j in range(n)])
R.beat('s06_08',ST(s3('CS'),(1.10,1.2,960,560),A(BEL,*proj(.02,3.8,0,**K3['CS'])[:2],1.64*proj(.02,3.8,0,**K3['CS'])[2],dict(hy=-6,lid=.7,g='hold'),(.5,dict(hy=8,lid='happy')),mouth='smile',fx=lambda t,d:apron('Mrs Bell')),FR(CF),A(I,1420,1640,1180,dict(hy=-150,by=-150),mouth='flat',blur=1.5)),*[(ST(s3('CT',9.),(1.3,1.34,960,540),PR(taters(n)),free=1),('plop',0)) for n in(2,3,5)],ST(s3('CT',3.),(1.36,1.44,960,480),A(I,960,1560,1300,dict(hy=10,pitch=-.08,look=(0,-.8)),(.5,dict(hy=30,look=(.3,.3),brow=1.)),mouth='flat')),w=[.36,.12,.12,.13,.27])
# 9-12 home
LI=['the sea','that Caesar was "moody"','when milk came in','"I miss horses"','who shot Harold','the bus. the SEA.','"ye"','"ye" again','dinosaurs (?)','the sea, AGAIN']
GB=hb('G',1.5);gx,gy=1060,860
R.beat('s06_09',ST(GB,(1.06,1.14,980,560),GE(gx,gy,820,dict(neck=1.,lid=.5,look=(-.6,-.5)),(.5,dict(ang=6)),arm=lambda t,d:(-150,-96)),PR(lambda c,t,d:(plist(c,640,640,.92,t,LI,-3),)),A(I,330,1640,1200,dict(hy=50,g='fists',lid=.9),mouth='flat'),tint=EV_),tail=.15)
R.beat('s06_10',ST(GB,(1.35,1.50,1220,430),GE(gx,gy,820,dict(neck=1.05,lid=.5,look=(-.7,0)),(.4,dict(ang=-6,brow=.5)),say='s06_10'),tint=EV_),ST(hb('I',2.),(1.2,1.26,960,500),A(I,960,1560,1320,dict(hy=40,lid=1.,brow=.8,g='fists'),(.5,dict(hy=14,look=(-.5,.2))),mouth='wob'),tint=EV_),w=[.66,.34])
R.beat('s06_11',ST(hb('I',2.),(1.30,1.36,960,480),A(I,960,1560,1340,dict(hy=34,lid=.9,g='shrug',brow=.6),say='s06_11',sm=.2),tint=EV_))
R.beat('s06_12',ST(GB,(1.5,1.66,1230,420),GE(gx,gy,820,dict(neck=1.08,lid=.42,look=(-.8,0)),(.4,dict(ang=5,neck=1.16)),say='s06_12'),tint=EV_),tail=.35)
# 13
R.bed('corridor');HW_=s3('HW',2.)
R.beat('s06_13',ST(s3('HB',2.),(1.12,1.20,960,520),A(OZP,960,1540,1330,dict(hy=-10,g='chin',look=(0,.9),lid=.8),(.4,dict(hy=14,tilt=6.)),(.75,dict(lid=1.,brow=1.4,g='up',hy=0,tilt=0.),.1),mouth='flat')),tail=.2)
# 14-15
R.beat('s06_14',ST(HW_,(1.2,1.34,960,500),A(OZP,1300,1540,1330,dict(hy=-50,by=-30,lid=.8,brow=-.1,lean=-10,g='fold'),say='s06_14',sm=0.),A(I,560,1560,1290,dict(hy=40,lid=.9,g='fists'),(.5,dict(hy=52,lid=1.,brow=1.3),.1),mouth='dot')),lead=.15)
WQ=[(1,-1.1,1.3),(5,-.3,1.9),(8,1.0,1.5),(2,1.5,2.6),(0,-1.2,3.2),(4,.35,3.4),(11,1.2,4.4),(3,-.5,5.2)];cQ=crowd_('Q6',lambda:s3('HA'),K3['HA'],WQ,lambda j,a,tx:toward(j,a,tx,900,0),tint=DAY,refl=.16)
R.beat('s06_15',(ST(lambda i:cQ(i//2),(1.18,1.26,930,600),A(I,620,1500,1100,dict(hy=40,by=30,lid=1.,brow=1.2,g='fists'),mouth='dot',sweat=((-.60,.36),)),A(OZP,1180,1500,1140,dict(hy=-46,by=-30,lid=.7,g='fold'),mouth='flat')),('hush',0)),tail=.35)
# 16
R.beat('s06_16',ST(HW_,(1.3,1.36,1250,480),A(OZP,1290,1540,1330,dict(hy=-40,lid=.8,g='up'),(.35,dict(hy=-20,tilt=-5.)),(.7,dict(hy=-44,lean=-8,g='point')) if 0 else (.7,dict(hy=-44,lean=-8)),say='s06_16')),ST(HW_,(1.45,1.60,570,470),A(I,570,1560,1290,dict(hy=40,lid=1.,brow=1.3,g='fists'),(.4,dict(hy=10,look=(-.6,0))),(.75,dict(hy=46)),mouth='wob',sweat=((-.60,.30),(.1,.5)))),w=[.58,.42])
R.beat('s06_17',ST(HW_,(1.55,1.60,570,460),A(I,570,1560,1290,dict(hy=44,lid=.9,brow=1.2,g='shrug'),say='s06_17',sm=-.2)))
R.beat('s06_18',(ST(HW_,(1.5,1.95,1290,430),A(OZP,1290,1540,1330,dict(hy=-30,lid=1.,brow=-.3,ang=8,lean=-6,g='pointl'),say='s06_18',sm=0.),shake=shk(.45,6)),('sting',.45)),lead=.25,tail=.30)
# 19-21
R.beat('s06_19',(ST(HW_,(1.5,1.56,570,460),A(I,570,1560,1290,dict(hy=40,lid=1.,brow=1.3,g='fists'),(.28,dict(lid='happy',brow=.9,hy=10,tilt=6.)),mouth='dot')),('pop',.3)),ST(s4('OW',2.),(1.2,1.26,960,540),A(Th(**dict(INKU,top='jumper',topc='8A6A4A',cuffc='6A4A2E',legc='5A4A3A')),960,1330,1060,dict(hy=0,lid='happy',g='yay'),mouth='smile',shadow=.3),old=.5,tint=(.80,.92,1.)),w=[.62,.38])
R.beat('s06_20',ST(HW_,(1.45,1.52,570,470),A(I,570,1560,1290,dict(hy=44,lid=.8,g='clasp',brow=1.),(.5,dict(tilt=5.)),say='s06_20',sm=.3)),lead=.25)
R.beat('s06_21',(ST(HW_,(1.14,1.24,960,520),A(I,560,1560,1290,dict(hy=44,lid=.9,g='fists'),(.5,dict(look=(.4,-.7),brow=1.)),mouth='smile'),A(OZP,1300,1540,1330,dict(hy=-44,by=-20,lid='happy',lh=(-.215,.56),lk='flat',la=172,rh=(.08,.45)),say='s06_21',sm=.5,fx=lambda t,d:(lambda c,P:(lambda o:tomato(c,o.x()-16,o.y()-88,.82))(P.P(V(-.235,.56)))))),('pop',.1)),tail=.65)
if __name__=='__main__':R.main()
