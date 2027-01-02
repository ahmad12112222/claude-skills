from places import *
R=Reel('s04','lesson');KN=lambda c:(chalk(c,'KNIGHTS',90,120,92),cknight(c,420,620,1.5,1),chalk(c,'never washed',760,330,92,'F6D46A'),chalk(c,'(smelly)',860,450,74,'A8E87A'),cl(c,[(740,365),(1330,352)],8,'F6D46A'))
GO_=lambda c:(chalk(c,'1403',80,130,110,'F6D46A'),chalk(c,'SIR GODFREY',470,120,84),chalk(c,'the BEAST',1180,120,84,'F7A8B4'),cknight(c,560,620,1.35),cbeast(c,1330,640,1.35),chalk(c,'ALONE!',800,420,72,'FFFFFF'))
bB=board('LB','kn',KN);bG=lambda b=0:board('LB','go',GO_,b);bW=board('LW','kn',KN)
SIT={0:(RU,dict(hy=20,lid=.7,g='desk')),1:(TI,dict(hy=4,pitch=-.1,g='desk')),2:(KIDS[0],dict(hy=-10,lid=.8,g='chin')),3:(KIDS[1],dict(hy=8,g='desk')),4:(I,dict(hy=0,lid=.8,g='desk')),5:(OZP,dict(hy=-8,lid=.9,g='chin')),6:(KIDS[3],dict(hy=14,lid=.6,g='desk')),7:(KIDS[5],dict(hy=-4,g='desk')),8:(KIDS[8],dict(hy=-20,g='chin'))}
BK_={j:(P,dict(hy=180+(8 if j%2 else -6),by=180,g='desk')) for j,(P,_) in SIT.items()}
fin=lambda *K,say=None,x=560,y=1190,h=960,**k:A(FI,x,y,h,*K,say=say,**k)
inkD=lambda *K,**k:A(I,960,1560,1300,*K,**k);DK_=PR(lambda c,t,d:deskf(c))
old_f=lambda b=1.5:s4('OW',b)
# 1
R.beat('s04_01',(ST(bW,(1.02,1.14,960,540),*CLASS('LW',BK_),A(FI,*proj(-1.5,3.15,0,**K4['LW'])[:2],1.72*proj(-1.5,3.15,0,**K4['LW'])[2],dict(hy=30,by=10,g='point'),(.5,dict(hy=-20,g='hips')))),('chalk',.1)),tail=.20)
# 2
R.beat('s04_02',(ST(bB,(1.04,1.12,900,520),fin(dict(hy=24,by=8,g='point'),(.35,dict(hy=-4,brow=.9,g='up')),(.72,dict(tilt=5.,lid='happy',hy=6)),say='s04_02',x=1330)),('tap',.1)))
TUB=lambda c,t,d:(steam_(c,t),[fl(c,(lambda z:(z.addCircle(960+a*1.15+6*math.sin(t*3+a),770+b,r),z)[1])(skia.Path()),'FFFFFF',5) for a,b,r in((-210,0,46),(-130,-14,60),(-40,4,52),(60,-10,62),(150,0,50),(225,8,40))],fl(c,smp([(650,770),(700,1080),(1220,1080),(1270,770),(960,820)],1),'A8683A',10),[c.drawLine(700+90*j,815,725+80*j,1085,skia.Paint(AntiAlias=True,Color=C('7A4626'),StrokeWidth=6)) for j in range(1,6)],c.drawRect(skia.Rect(664,880,1256,916),skia.Paint(Color=C('6A7088'))))
def steam_(c,t):[c.drawCircle(700+110*j+20*math.sin(t*2+j),640-((t*70+j*55)%230),20,skia.Paint(AntiAlias=True,Color=C('FFFFFF',.35),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8))) for j in range(6)]
BARE=Th(**dict(INKU,top='tee',topc='F6EEF8',cuffc='F6EEF8',legc='5A4A3A'))
# 3
R.beat('s04_03',ST(s4('LK',3.),(1.16,1.24,960,500),inkD(dict(hy=6,brow=-.2,lid=.55,g='desk'),(.5,dict(brow=.9,lid=1.,tilt=-4.))),DK_),
 (ST(old_f(),(1.10,1.20,960,560),A(KIDS[2],330,1240,900,dict(hy=40,lid='happy',g='yay'),mouth='grin',shadow=.3),A(KIDS[9],1600,1240,900,dict(hy=-40,g='yay'),(.5,dict(lid='happy')),mouth=(.8,1.,.4),shadow=.3),A(BARE,960,1190,880,dict(hy=0,lid='happy',mouth='smile',rh=(.20,.80),rk='grip',tilt=4.),(.5,dict(tilt=-6.)),sway=.15),PR(TUB),old=.45,tint=(.80,.92,1.)),('splash',.05),('cheer',.3)),
 ST(old_f(2.),(1.5,1.62,960,430),A(BARE,960,1190,880,dict(hy=8,lid=.6,brow=.1,mouth='smirk',rh=(.19,.72),rk='grip')),PR(TUB),old=.45,tint=(.80,.92,1.)),w=[.30,.40,.30])
# 4
R.beat('s04_04',ST(bB,(1.10,1.16,980,540),fin(dict(hy=-10,g='hips'),(.45,dict(hy=10,lean=16,hx=.03,g='chest',lid='happy')),say='s04_04',x=1240),),w=[1])
# 5
R.beat('s04_05',ST(s4('LK',3.),(1.26,1.36,960,480),inkD(dict(hy=0,lid=.7,look=(0,.2)),(.35,dict(hy=-10,lid=.35)),(.7,dict(hy=8,lid=.15)),g='desk'),DK_),
 ST(old_f(),(1.16,1.22,960,560),A(Th(**dict(CLS[2],bag=None,top='jumper',topc='8A6A4A')),620,1290,1020,dict(hy=40,lid=.8),(.55,dict(hy=8,brow=.9)),mouth='dot',shadow=.3),A(Th(**dict(CLS[3],glasses=None,check=None,topc='7A7A4A')),1330,1290,1060,dict(hy=-40,lid=.8),(.6,dict(hy=-6,brow=.9)),mouth='dot',shadow=.3),old=.45,tint=(.80,.92,1.)))
# 6
def bite(t,d):
    h=.60*d
    def f(c,P):
        o=P.P(V(.05,.665));k=P.k/1100
        if t<h:pencil(c,o.x()-10,o.y()-30,k*1.05,-6)
        else:pencil(c,o.x()+56*k,o.y()-30,k*1.05,8,1);e=t-h;pencil(c,o.x()-150*k-240*e,o.y()-60+1100*e*e-260*e,k*1.0,160+500*e,1)
        P.hand(V(.095,.625),(-.5,.85),'grip',-1,1.)
    return f
R.beat('s04_06',(ST(s4('LK',3.),(1.34,1.52,960,470),inkD(dict(hy=4,lid=.5,brow=-.2,rh=(.095,.625),rk='grip',lh=(-.06,.47)),(.58,dict(tilt=-4.,lid=1.,brow=1.2),.08),mouth='grin',fx=bite),DK_,shake=shk(.60,8)),('snap',.60)))
# 7
R.beat('s04_07',ST(bG(),(1.05,1.10,960,520),fin(dict(hy=20,g='point'),(.5,dict(hy=-10,g='up',brow=.9)),say='s04_07',x=230,y=1230,h=1020)),
 (pframe('godfrey','SIR GODFREY CRANE','1403',1.1,1.25),('chord',.02)),
 (ST(bG(2.5),(1.22,1.44,960,470),A(FI,960,1640,1500,dict(hy=6,g='fists',lid=1.,brow=.9),(.72,dict(hy=0,lid=.6,tilt=-4.,brow=.2),.1),say='s04_07')),('boom',.74)),w=[.42,.22,.36])
# 8
R.beat('s04_08',ST(s4('LK',2.),(1.10,1.16,960,540),A(KIDS[4],380,1480,1160,dict(hy=36,lid=.4,g='chin'),mouth='flat',blur=1.5),A(KIDS[9],1620,1480,1120,dict(hy=-40,lid=.3,g='chin'),mouth='flat',blur=1.5),A(RU,980,1330,1180,dict(hy=10,by=0,g='hips',lid=.6),(.25,dict(hy=-14,g='chest')),(.6,dict(hy=12,brow=.5)),say='s04_08',sm=.3)),
 ST(s4('LK',2.5),(1.3,1.42,980,430),A(RU,980,1500,1400,dict(hy=-6,lid='happy',g='chest'),(.45,dict(hy=10,lid=.55)),say='s04_08',sm=.4)))
# 9
CLK=lambda c,t,d:(c.translate(960,540),fl(c,(lambda z:(z.addCircle(0,0,400),z)[1])(skia.Path()),'7A2E3A',14),fl(c,(lambda z:(z.addCircle(0,0,346),z)[1])(skia.Path()),'FBF6E8',8),[c.drawLine(300*math.sin(a),-300*math.cos(a),330*math.sin(a),-330*math.cos(a),skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=12)) for a in np.linspace(0,2*math.pi,12,endpoint=False)],[c.drawLine(0,0,L*math.sin(a),-L*math.cos(a),skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)) for L,a,w in((180,-1.+1.1*t,26),(270,t*9,18))],c.drawCircle(0,0,22,skia.Paint(AntiAlias=True,Color=C('D8343E'))))
R.beat('s04_09',(ST(s4('LB',9.),(1.3,1.36,960,540),PR(CLK),free=1),('ticks',.0)),ST(s4('LK'),(1.08,1.16,900,560),*CLASS('LK',{**{j:(P,dict(k,lid=0.,nob=1,tilt=14. if j%2 else -12.,pitch=-.12)) for j,(P,k) in SIT.items() if j!=0},4:(I,dict(hy=0,lid=.4,g='chin'))}),A(RU,*proj(-1.9,1.9,0,**K4['LK'])[:2],1.34*proj(-1.9,1.9,0,**K4['LK'])[2],dict(hy=10,g='chest'),mouth=(.6,1.,.3),sway=.1)),w=[.4,.6])
# 10
R.beat('s04_10',ST(s4('LK',2.),(1.08,1.14,1000,540),A(RU,640,1500,1300,dict(hy=14,g='hips',lid=.7),(.4,dict(hy=-10)),say='s04_10')),
 ST(s4('LK',2.5),(1.16,1.24,960,520),A(I,520,1560,1240,dict(hy=44,by=14,lid=.8,g='desk'),(.5,dict(look=(.3,.2),brow=.4)),mouth='flat'),A(RU,1290,1480,1300,dict(hy=-50,by=-30,lean=-12,g='hips',lid=.6),(.6,dict(lean=-18,brow=.7)),say='s04_10',sm=.2),PR(lambda c,t,d:deskf(c,-60,1080,930))),w=[.58,.42])
# 11
HILL=lambda t:np.clip((t-.0)/1.,0,1)
R.beat('s04_11',ST(s4('LN'),(1.0,1.10,960,520),A(I,420,1640,1250,dict(hy=70,by=60,lid=.9,g='desk'),mouth='flat',blur=.6)),ST(s4('OF',1.2),(1.10,1.16,960,540),A(Th(**dict(INKU,top='jumper',topc='8A6A4A',cuffc='6A4A2E',legc='5A4A3A',shoe=('6A4A2E',)*2)),760,1120,800,dict(hy=50,by=30,lid='happy',lh=(-.05,.40),rh=(.07,.40),sit=1),mouth='smile',shadow=.3,sway=.1),old=.45,tint=(.80,.92,1.)),
 (ST(s4('LN'),(1.55,2.0,1040,500)),('horn',.15)),w=[.30,.36,.34])
# 12
R.beat('s04_12',ST(s4('LK',3.),(1.30,1.36,960,480),inkD(dict(hy=46,lid=.85),(.15,dict(hy=10,lid=.7)),g='desk',say='s04_12',sm=.2),DK_),lead=.14,tail=.22)
# 13
R.beat('s04_13',ST(bG(),(1.10,1.18,1020,520),fin(dict(hy=-14,g='chin',lid=.7),(.5,dict(hy=12,g='shrug',brow=.8)),say='s04_13',x=1050,y=1300,h=1080)))
# 14
R.beat('s04_14',ST(s4('LK',2.5),(1.18,1.30,960,480),A(RU,960,1480,1320,dict(hy=-16,brow=-.5,ang=10,lid=.8,g='point'),(.45,dict(hy=10,g='hips')),(.75,dict(g='chest',lid='happy')),say='s04_14',sm=0.)),w=[1])
# 15
NB=night(s4('OH',1.),.42)
TORCH=lambda x,y:(lambda c,t,d:(fl(c,rr(x-11,y-30,x+11,y+170,6),'7A4A2A',6),[fl(c,smp([(x-34*k,y-20),(x-40*k+8*math.sin(t*11),y-80*k),(x+6*math.sin(t*15),y-160*k-10*math.sin(t*13)),(x+40*k+8*math.sin(t*9),y-76*k),(x+34*k,y-20)],1),q,6 if k==1 else 0) for k,q in((1.,'F28A2E'),(.62,'F8D24A'))]))
R.beat('s04_15',ST(NB,(1.06,1.14,960,560),GL(1330,420,520,(40,120,235),.75),A(Th(**dict(INKU,top='jumper',topc='6A4A3A',cuffc='4A3428',legc='3A2E34')),1230,1330,1060,dict(hy=-30,by=-8,lid=1.,brow=.9,rh=(.19,.70),rk='grip',lh=(-.12,.42)),(.6,dict(hy=-44,lid=.6,brow=.1)),mouth='flat',fx=lambda t,d:(lambda c,P:(TORCH(P.P(V(.19,.74)).x(),P.P(V(.19,.74)).y()-90)(c,t,d),P.hand(V(.19,.70),(0,1),'grip',-1,1.)))),PR(lambda c,t,d:barrel(c,560,1010,1.5,1 if t<.55*d or 1 else None,math.sin(t*2.2),1. if (t*1.1)%2>.15 else 0.)),tint=NT),
 (ST(NB,(1.7,2.0,560,760),GL(1100,420,520,(40,120,235),.6),PR(lambda c,t,d:barrel(c,560+5*math.sin(t*46),1010,1.5,1,.8*math.sin(t*5),1.)),tint=NT),('growl',.1)),w=[.55,.45])
# 16-18
R.beat('s04_16',ST(s4('LK',3.),(1.26,1.34,960,480),inkD(dict(hy=14,lid=.8,brow=.2),(.3,dict(tilt=6.,hy=6)),g='desk',say='s04_16',sm=.2),DK_),lead=.16)
R.beat('s04_17',ST(bG(2.5),(1.30,1.38,960,440),A(FI,960,1600,1420,dict(hy=-20,lid=.9,g='clasp'),(.2,dict(hy=6,brow=1.1,tilt=-6.)),say='s04_17',sm=0.)))
R.beat('s04_18',ST(s4('LK',3.),(1.36,1.42,960,470),inkD(dict(hy=6,lid=1.,brow=1.1,g='desk'),(.25,dict(hy=-16,look=(-.5,.3),lid=.7)),say='s04_18',sm=.2),DK_),tail=.30)
# 19
TBK=lambda *K,**k:A(TI,1040,1500,1300,*K,**k)
R.beat('s04_19',(ST(s4('LB',3.),(1.20,1.26,960,520),TBK(dict(hy=172,by=180,g='desk')),PR(lambda c,t,d:deskf(c,420,1700,920))),('scratch',0)),ST(s4('LB',3.5),(1.5,1.62,1040,520),TBK(dict(hy=168,by=180,g='desk',tilt=4.)),),
 (ST(s4('LB',3.5),(1.30,1.50,1040,470),TBK(dict(hy=168,by=176,g='desk'),(.12,dict(hy=60,by=120),1.1),(.72,dict(hy=10,by=60),.5),mouth='flat',nob=1)),('creakl',.1)),w=[.34,.24,.42],tail=.30)
# 20
R.beat('s04_20',ST(s4('LB',4.),(1.56,1.86,1040,440),A(TI,1040,1500,1300,dict(hy=4,by=30,lid=.72,brow=-.1,g='desk'),(.5,dict(tilt=-4.,lid=.9)),say='s04_20',sm=0.)),(ST(s4('LK',3.5),(1.45,1.75,960,450),inkD(dict(hy=0,lid=1.,brow=1.3,g='desk'),(.5,dict(look=(.6,0)),.1),mouth='wob',sweat=((.66,.34),)),DK_),('heart',.1)),w=[.62,.38],tail=.75)
if __name__=='__main__':R.main()
