from places import *
from places import _i,_hg
R=Reel('s10','play');ST_=dict(tint=(.84,.93,1.02));TT,TM,TA,TL_,TF=[(lambda k:(lambda b=0,g=1.45:s4(k,b,g)))(k) for k in('TT','TM','TA','TL','TF')]
rup=lambda *K,x=960,y=1330,h=1000,sw=None,**k:A(RU,x,y,h,*K,fx=lambda t,d:(lambda c,P:card(c,P,sw(t,d) if sw else None,t)),**k)
ozb=lambda *K,x=960,y=1330,h=1020,**k:A(OZP,x,y,h,*K,fx=lambda t,d:(lambda c,P:(tail_(c,P,t),beasth(c,P,t))),**k)
CAS=lambda x=1130,y=905,k=.80,r=0:PR(lambda c,t,d:castle(c,x,y,k,r(t,d) if callable(r) else r));BAR=lambda x=1560,y=950,k=1.0,**g:PR(lambda c,t,d:barrel(c,x,y,k,**{a:(b(t,d) if callable(b) else b) for a,b in {**dict(eyes=1,look=-.6),**g}.items()}))
def poster(c,t,d):c.translate(960,540);c.rotate(-2);fl(c,rr(-420,-500,420,500,12),'F2C24A',11);chalk(c,'HOBBLETON SCHOOL',0,-420,48,'3A1E5A',1);chalk(c,'THE BRAVE',0,-320,92,'D8343E',1);chalk(c,'SIR GODFREY',0,-220,106,'3A1E5A',1);c.save();c.scale(.36,.36);_cast(c) if 0 else None;c.restore();c.save();c.translate(0,330);c.scale(.48,.48);from_=__import__('places')._cast;from_(c);c.restore();chalk(c,'again',0,430,70,'D8343E',1)
# 1-2
R.beat('s10_01',ST(s3('HA'),(1.08,1.16,960,560),*[A(Th(**CLS[j]),0,0,1.3,dict(hy=h_),w=(K3,'HA',x,y),walk=1.6,mouth='smile',mv=(0,-.8)) for j,x,y,h_ in((2,-.9,2.4,-10),(7,.8,1.6,20),(4,.2,3.4,0))],refl=.15),(ST(s3('HW',8.),(1.2,1.3,960,560),PR(poster),free=1),('thudl',.0)),w=[.34,.66])
RS=lambda age_,x,h:A(Th(**dict(RUP,age=age_)),x,1230,h,dict(hy=0,g='hips',lid=.6),mouth='smirk',fx=lambda t,d:(lambda c,P:card(c,P,None,t)),shadow=.3)
R.beat('s10_02',ST(TM(),(1.06,1.12,960,540),rup(dict(hy=20,g='hips',lid=.6),(.4,dict(hy=-14,g='chest')),x=960,y=1180,h=900,mouth='smirk'),**ST_),(ST(TM(2.),(1.10,1.14,960,560),RS('small',430,560),RS('small',820,680),RS('kid',1420,860),**ST_),('pops',0)),w=[.45,.55])
# 3
R.beat('s10_03',ST(TM(2.),(1.12,1.18,960,520),A(OZP,960,1440,1120,dict(hy=10,lid='happy',g='hold'),mouth=(.6,1.,.5),fx=lambda t,d:(lambda c,P:(lambda o:(c.save(),c.translate(o.x(),o.y()+10),(lambda Q:(setattr(Q,'dummy',1)))(type('Q',(),{})()),c.restore()))(P.P(V(0,.5))))) if 0 else A(OZP,960,1440,1120,dict(hy=6,lid='happy',g='hips'),mouth=(.6,1.,.5),fx=lambda t,d:(lambda c,P:tail_(c,P,t))),**ST_),(ST(TM(3.),(1.5,1.75,960,470),ozb(dict(hy=0,g='clasp'),(.5,dict(tilt=-6.)),x=960,y=1440,h=1180),**ST_),('moo',.35)),w=[.36,.64])
# 4
LAD=lambda *K,say=None,x=1330,y=1190,h=900,**k:A(TI,x,y,h,*K,say=say,**k)
R.beat('s10_04',ST(TL_(),(1.06,1.12,1000,540),LAD(dict(hy=-40,by=-20,rh=(.02,.60),rk='grip',lh=(-.18,.62),lk='grip',lid=.9),(.5,dict(hy=-10,lid='happy')),x=1210,y=1180,h=860,mouth='smile'),GL(700,470,420,(90,190,240),.45),**ST_),ST(s4('LK',2.),(1.14,1.22,960,520),A(KIDS[1],380,1480,1180,dict(hy=10,rh=(.17,.98),rk='open',ra=90,lid=1.),mouth='grin'),A(KIDS[5],1560,1480,1160,dict(hy=-10,rh=(.17,.98),rk='open',ra=90),mouth='grin'),A(I,960,1560,1240,dict(hy=0,lid=.6,g='desk'),(.45,dict(hy=30,lid=1.,brow=1.2)),(.62,dict(hy=-30)),(.8,dict(hy=0,rh=(.16,.80),rk='open',ra=90)),mouth='dot'),DK_:=PR(lambda c,t,d:deskf(c))),w=[.42,.58])
# 5-7
R.beat('s10_05',(ST(TM(1.5),(1.2,1.34,960,600),BAR(960,1000,1.7,look=0,lid=lambda t,d:.55 if t>.4*d else 1.),**ST_),('thudl',.02)),lead=.25,tail=.35)
R.beat('s10_06',ST(s4('LK',3.),(1.3,1.36,960,480),A(I,960,1560,1300,dict(hy=30,lid=1.,brow=1.2,g='desk'),say='s10_06',sm=0.),DK_))
R.beat('s10_07',ST(s4('LB',2.5),(1.2,1.26,960,480),A(FI,960,1500,1250,dict(hy=-20,g='shrug',lid=.8),(.5,dict(hy=10,g='hips')),say='s10_07')))
# 8 friday night
AUD=[(GRW[(i*3+j)%7] if (i+j)%3 else CLS[(i*5+j)%12],q*(.62+.60*i)+.1*(j%2),-.35-1.0*j) for j in range(6) for i in range(7) for q in(-1,1)];AUD=[a for k,a in enumerate(AUD) if k%7!=3];STG=[(-9,1.,.92),(9,1.,.92)]
cA1=CR2('A1','TA',TA,AUD,watch,(.80,.72,.74),.42,front=STG);cA2=CR2('A2','TA',TA,AUD,lambda j,a,X:watch(j,a,X,960,1),(.78,.70,.72),.42,front=STG);cA3=CR2('A3','TA',TA,AUD,clap,(.88,.84,.86),.10,front=STG)
R.bed('play2');R.beat('s10_08',(ST(cA1,(1.42,1.54,960,560),tint=(.9,.85,.9)),('murmur',0)),ST(TT(),(1.02,1.10,960,520),PR(lambda c,t,d:(castle(c,1080,705,.27),barrel(c,1245,712,.34,1,-.4))),**ST_),(ST(TM(2.),(1.3,1.5,960,600),BAR(960,1010,1.7,look=lambda t,d:math.sin(t*3),lid=1.),**ST_),('gulp',.6)),w=[.34,.30,.36],tail=.2)
# 9
R.beat('s10_09',ST(TM(),(1.05,1.12,960,540),CAS(1250,820,.72),BAR(1640,905,.85),rup(dict(hy=-10,g='hips',lid=.7),(.3,dict(hy=12,lh=(-.20,.66),lk='open',la=120)),x=700,y=1120,h=880,say='s10_09',sw=lambda t,d:((.20,.70),16,-1)),**ST_),ST(TM(2.5),(1.35,1.45,960,470),rup(dict(hy=-4,lid='happy',brow=.9),(.5,dict(hy=14,lid=.8)),x=960,y=1460,h=1220,say='s10_09',sm=.3,sw=lambda t,d:((.20,.70),16+10*math.sin(t*4),-1)),**ST_),w=[.5,.5])
# 10-11
def blund(s,t,i,d):x=1700-900*min(1,t/(.62*d));b=1 if t>.62*d else 0;ozb(dict(hy=-20,by=-30,lh=(-.20,.62),lk='open',rh=(-.12,.66),rk='open',lean=-5 if not b else 14,tilt=0. if not b else 16*math.exp(-(t-.62*d)*4)),x=x+(40*ring(t-.62*d,16,4) if b else 0),y=1140,h=900,walk=-11 if not b else 0)(s,t,i,d)
R.beat('s10_10',(ST(TM(),(1.05,1.1,960,540),CAS(1250,820,.72),blund,shake=shk(.62,10),**ST_),('bonk',.62)),tail=.15)
R.beat('s10_11',ST(TM(3.),(1.5,1.62,960,480),ozb(dict(hy=0,g='clasp',tilt=-5.),(.4,dict(g='shrug',tilt=5.)),x=960,y=1460,h=1200),**ST_),lead=.3,tail=.45)
# 12-13
R.beat('s10_12',ST(TM(1.5),(1.10,1.16,900,540),CAS(1280,820,.72),rup(dict(hy=30,lid='happy'),(.5,dict(hy=-20)),x=760,y=1180,h=920,mouth='grin',sw=lambda t,d:((.14+.08*math.sin(t*9),.64+.06*math.cos(t*9)),70+50*math.sin(t*9),-1)),**ST_),(ST(TM(3.),(1.5,1.66,960,600),BAR(960,1030,1.7,look=-.5,lid=lambda t,d:.5),**ST_),('creakl',.1)),w=[.56,.44])
R.beat('s10_13',(ST(TM(3.),(1.7,2.0,960,560),BAR(960,1030,1.7,look=lambda t,d:-.5+(1. if t>.4*d else 0),lid=lambda t,d:.35 if t>.75*d else .8),**ST_),('beat',.6)),tail=.35)
# 14
def trip(s,t,i,d):u=t/d;f=ez(min(1,max(0,u-.28)/.25));ozb(dict(hy=30,by=20,lean=62*f,lh=(.10,.60) if u<.28 else (.24,.84),rh=(.20,.66) if u<.28 else (.30,.86),lk='open',rk='grip',tilt=10*f),x=900+230*min(1,u/.3)+110*f,y=1130-30*f,h=880,walk=11 if u<.28 else 0)(s,t,i,d)
RP=lambda c,t,d,a=0:(c.drawLine(1650,-20,1660-20*a,520,skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=22)),c.drawLine(1650,-20,1660-20*a,520,skia.Paint(AntiAlias=True,Color=C('E8C88A'),StrokeWidth=12)))
R.beat('s10_14',(ST(TM(),(1.05,1.12,1060,540),CAS(1030,820,.78,lambda t,d:0 if t<.75*d else 1.6*math.sin((t-.75*d)*30)),PR(lambda c,t,d:RP(c,t,d,0 if t<.5*d else 4)),trip,shake=shk(.52,8),**ST_),('trip',.28),('grab',.52)),(ST(TM(5.),(1.15,1.3,960,540),PR(lambda c,t,d:(c.drawLine(300,1180,1010,500,skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=52)),c.drawLine(300,1180,1010,500,skia.Paint(AntiAlias=True,Color=C('E8C88A'),StrokeWidth=34)),c.drawLine(1010,500,1620,-60,skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=52)),c.drawLine(1010,500,1620,-60,skia.Paint(AntiAlias=True,Color=C('E8C88A'),StrokeWidth=34)),fl(c,rr(820,400,1200,600,22),'C8D0E0',12),chalk(c,'CASTLE',1010,530,86,'3A1E5A',1),c.save(),c.translate(1010,500),c.rotate(20*math.sin(t*22)*min(1,t)),c.restore())),free=1,shake=shk(0,12,60,2),**ST_),('creakl',0)),w=[.62,.38])
# 15-16
R.beat('s10_15',(ST(TT(),(1.10,1.24,1000,480),PR(lambda c,t,d:castle(c,1040,705,.30,3*math.sin(t*5)*min(1,t))),**ST_),('creakl',0)),tail=.2)
R.beat('s10_16',(ST(TM(),(1.06,1.10,960,520),PR(lambda c,t,d:(c.save(),castle(c,1060,880,.95,-3-20*(t/d)**2),c.restore())),rup(dict(hy=-20,lid=.7,g='hips'),(.5,dict(hy=40,pitch=.14,look=(.2,.8),brow=1.3,lid=1.)),x=520,y=1160,h=820,mouth='dot',sw=lambda t,d:((.16,.50),150,-1)),**ST_),('creakl',0)),(ST(TM(3.),(1.45,1.75,960,460),rup(dict(hy=10,pitch=.16,look=(.1,.9),lid=1.,brow=1.5,eye=.8,g='fists'),x=960,y=1470,h=1200,mouth='wob'),PR(lambda c,t,d:c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Color=C('1A0A3A',.55*t/d)))),**ST_),('rumble',0)),w=[.55,.45],tail=.1)
# 17-18 dark
def dark(t,i,d):   # a switch. then nothing. then something very quick
    if t<.30*d:return ST(TL_(),(1.1,1.2,1000,540),LAD(dict(hy=-30,lid=1.,brow=1.,rh=(.16,.66),rk='grip',lh=(-.10,.50)),x=1210,y=1180,h=860,mouth='dot'),**ST_)(t,i,d)
    u=(t-.30*d)/(.70*d);m=np.full((H,W,3),(20,6,10),np.float32);s=Scn(m,None,(.30,.18,.16));x=1750-1150*ez(min(1,max(0,u-.25)/.35))
    if u<.75:s.prop(lambda c:(barrel(c,x,960,1.3,1,-.9,1.,legs=.9*math.sin(t*34) if .22<u<.62 else 0),[c.drawLine(x+190+60*j,620+70*j,x+560+60*j,620+70*j,skia.Paint(AntiAlias=True,Color=C('FFFFFF',.5),StrokeWidth=9)) for j in range(5)] if .25<u<.6 else 0))
    return s.done()
R.beat('s10_17',(dark,('switch',.30),('dash',.48)),tail=.05)
def gong(t,i,d):
    u=t/d;m=np.full((H,W,3),(20,6,10),np.float32);S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.translate(960,540);r=90+900*ez(u);[c.drawLine(r*.45*math.cos(a),r*.45*math.sin(a),r*math.cos(a),r*math.sin(a),skia.Paint(AntiAlias=True,Color=C('FFF2B0',1-u),StrokeWidth=30*(1-u)+4,StrokeCap=skia.Paint.kRound_Cap)) for a in np.linspace(0,2*math.pi,18,endpoint=False)];F=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),220*(1+.10*ring(t,24,5)));q=F.measureText('DONG');c.drawString('DONG',-q/2,76,F,skia.Paint(AntiAlias=True,Color=C('FFFFFF',min(1,2.2*(1-u)))));l=lay(S);a=l[...,3:]/255;m=m*(1-a)+l[...,:3];k=max(0,1-t/.08);return m+235*k
R.beat('s10_18',(gong,('dong',.02)),lead=.35,tail=.5)
# 19-21
HLF=PR(lambda c,t,d:castle(c,960,770,.74,0,1.))
def sitr(*K,**k):return rup(*K,**{**dict(x=930,y=1180,h=860),**k})
R.beat('s10_19',(flash0:=(lambda f:(lambda t,i,d:f(t,i,d)*min(1,t/.12)+255*max(0,.25-t)*1.2))(ST(TM(),(1.04,1.10,960,560),HLF,sitr(dict(hy=0,lid=1.,brow=1.3,g='fists'),(.5,dict(hy=-20,look=(-.4,0))),mouth='dot'),**ST_)),('switch',0)),ST(TM(2.),(1.4,1.5,940,560),HLF,sitr(dict(hy=-30,pitch=-.08,lid=1.,lh=(-.10,.52),rh=(.10,.52),lk='flat',rk='flat'),(.45,dict(hy=24)),mouth='wob'),**ST_),w=[.62,.38],tail=.2)
R.beat('s10_20',(ST(TM(),(1.10,1.5,(960,1250),(560,640)),HLF,sitr(dict(hy=36,lid=1.,brow=1.2,g='fists'),mouth='dot'),BAR(1290,960,.92,look=-.7,lid=lambda t,d:1. if t<.7*d else 0.),**ST_),('tone',.4)),tail=.35)
R.beat('s10_21',ST(TM(2.5),(1.5,1.6,960,480),rup(dict(hy=-30,lid=1.,brow=1.2,g='fists'),(.5,dict(hy=34)),x=960,y=1460,h=1200,say='s10_21',sm=-.1),**ST_),lead=.2)
# 22-23
R.beat('s10_22',(ST(cA3,(1.42,1.56,960,560),tint=(1,1,1)),('applause',0)),ST(TM(),(1.06,1.12,960,540),HLF,sitr(dict(hy=0,lid=1.,brow=1.),(.4,dict(hy=-20)),mouth='dot',g='fists'),BAR(1290,960,.92,look=-.7),PR(lambda c,t,d:[(c.save(),c.translate(120+230*j+60*math.sin(j*2),((t*520+j*210)%1300)-100),c.rotate(t*160+j*50),fl(c,smp([(-20,0),(0,-26),(20,0),(0,14)],1),('F0587A','F6D04A','FFFFFF')[j%3],5),c.restore()) for j in range(8)]),**ST_),w=[.5,.5])
R.beat('s10_23',(ST(night(s4('OH',1.),.42),(1.06,1.12,960,560),GL(1330,420,520,(40,120,235),.75),A(PT,1230,1330,1060,dict(hy=-30,lid=.8,rh=(.10,.45)),mouth='flat'),PR(lambda c,t,d:barrel(c,560,1010,1.5,1,.5)),tint=NT,old=.3),('soft',0)),ST(TM(1.5),(1.3,1.4,1240,620),BAR(1290,960,.92,look=lambda t,d:math.sin(t*1.5),lid=.8),PR(lambda c,t,d:castle(c,960,770,.74,0,1.)),BAR(1290,960,.92,look=lambda t,d:math.sin(t*1.5),lid=.8),**ST_),w=[.5,.5])
# 24-26
R.beat('s10_24',ST(TM(2.),(1.34,1.46,1100,560),HLF,sitr(dict(hy=10,lid=1.,g='fists'),(.3,dict(hy=44,brow=.6,lid=.8)),mouth='flat'),BAR(1400,980,1.0,look=-.9,lid=.9),**ST_),(ST(TM(3.),(1.9,2.2,1400,800),BAR(1400,980,1.0,look=lambda t,d:-.9 if t<.5*d else .6,lid=.9),**ST_),('beat',.5)),w=[.6,.4],tail=.15)
R.beat('s10_25',ST(TL_(1.),(1.20,1.3,1100,480),LAD(dict(hy=-44,by=-20,lid=.8,pitch=-.08,look=(-.3,-.6),rh=(.02,.60),rk='grip',lh=(-.18,.62),lk='grip'),x=1210,y=1180,h=860,mouth='flat'),GL(700,470,420,(90,190,240),.45),**ST_),(ST(TL_(7.),(1.2,1.3,960,540),PR(lambda c,t,d:(fl(c,rr(820,260,1100,820,30),'5A6078',12),fl(c,rr(890,360,1030,720,16),'3A3E54',9),(lambda y:fl(c,rr(900,y,1020,y+170,14),'E84A4A' if t>.45*d else '5AC06A',9))(540 if t>.45*d else 370),chalk(c,'LIGHTS',960,330,48,'FFFFFF',1),big(c,(1900,1500),(1120,640 if t>.45*d else 480),150,'E0A526',150,'point',2.3,-1,10))),free=1,**ST_),('switch',.45)),w=[.55,.45],tail=.2)
R.beat('s10_26',(ST(TL_(3.),(1.5,1.9,1210,420),LAD(dict(hy=-34,lid=.7,brow=-.1,look=(-.2,-.3),g='hold'),(.5,dict(lid=.55)),x=1210,y=1180,h=860,mouth='flat'),**ST_),('tone',0)),(ST(TM(1.5),(1.10,1.16,1000,540),PR(lambda c,t,d:castle(c,1060,880,.95,-1.5)),rup(dict(hy=20,lid=.7,g='hips'),x=520,y=1160,h=820,mouth='smirk'),PR(lambda c,t,d:barrel(c,1640-260*ez(max(0,t-.2*d)/.5),950,1.0,1,-.9,1.,legs=.7*math.sin(t*26) if .2*d<t<.2*d+.5 else 0)),old=.4,tint=(.8,.9,1.)),('dash',.2)),w=[.6,.4],tail=1.0)
if __name__=='__main__':R.main()
