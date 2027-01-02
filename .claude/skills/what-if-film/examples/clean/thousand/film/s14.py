from places import *
from places import _i
R=Reel('s14','tension');YW,YB,YK=[(lambda k:(lambda b=0:s4(k,b)))(k) for k in('YW','YB','YK')]
lc=lambda *K,x=960,y=1560,h=1400,**k:A(LC,x,y,h,*K,**k);ink=lambda *K,x=960,y=1560,h=1290,**k:A(I,x,y,h,*K,**k);bel=lambda *K,x=960,y=1520,h=1320,**k:A(BEL,x,y,h,*K,fx=boxfx,**{**BOXH,**k})
ALL=[(GRW[(i*3+j)%7] if (i+j)%2 else CLS[(i*5+j)%12],-4.0+1.0*i+.3*(j%2),5.2+1.15*j) for j in range(3) for i in range(9)]
back=lambda j,a,X:dict(hy=180+18*math.sin(j*2.1)+3*math.sin(a+j),by=180,g=('side','fold','clasp','side','hips')[j%5])
cB=CR2('Y14b','YW',lambda:s4('YW'),ALL,back,DAY,shadow=.3)
cF=CR2('Y14f','YK',lambda:s4('YK'),[(GRW[(i*2+j)%7] if (i+j)%2 else CLS[(i*7+j)%12],-3.6+1.15*i,6.2-1.3*j) for j in range(3) for i in range(6)],lambda j,a,X:watch(j,a,X,960,1),DAY,shadow=.3)
R.beat('s14_01',ST(YW(8.),(1.1,1.2,960,540),PR(lambda c,t,d:clockf(c,2 if t<.5*d else 3,58+2*ez(min(1,t/(.5*d))) if t<.5*d else 0)),free=1),(ST(cB,(1.02,1.12,960,540),lambda s,t,i,d:None),('murmur',0)),w=[.34,.66])
R.beat('s14_02',ST(YW(2.),(1.2,1.26,960,480),lc(dict(hy=-20,lid=.7,g='hips'),(.3,dict(hy=20)),(.6,dict(hy=0,lid='happy',g='clasp')),say='s14_02',sm=.4)),(ST(YW(4.),(1.3,1.4,960,500),lc(dict(hy=-6,lid=.7,rh=(.20,.62),rk='open',ra=170,lh=(-.12,.43)),(.5,dict(tilt=-5.,brow=.5)),mouth='smirk')),('ting',.3)),w=[.66,.34])
R.beat('s14_03',(ST(YK(3.),(1.16,1.2,(780,1160),520),*[A(Th(**o),x,y,h,dict(hy=h_,lid=.9,brow=1.,g=g_),(.5+.06*j,dict(hy=-h_*.6,lid=.7)),mouth=('dot','flat','sad')[j%3]) for j,(o,x,y,h,h_,g_) in enumerate(((GRW[1],560,1330,1080,20,'clasp'),(GRW[4],1420,1330,1120,-24,'fold'),(CLS[6],200,1500,1080,30,'side'),(GRW[2],980,1480,1230,-16,'chin'),(CLS[1],1700,1500,1080,-34,'clasp')))]),('wind',0)),lead=.25,tail=.5)
R.beat('s14_04',ST(YK(2.),(1.16,1.24,960,520),bel(dict(hy=-24,lid=.8),(.5,dict(hy=10,lid=.6,brow=.9)),mouth='sad')),ST(YK(4.),(1.5,1.66,960,760),bel(dict(hy=0,lid=.6),mouth='flat')),ST(YK(2.5),(1.3,1.36,960,470),ink(dict(hy=40,lid=.9,brow=.8,g='pock'),(.5,dict(hy=20,lid=.7)),mouth='flat',fx=lambda t,d:pocket)),w=[.38,.32,.30],tail=.3)
R.beat('s14_05',(ST(YK(3.),(1.5,1.56,960,460),ink(dict(hy=0,pitch=.03,lid=.9,brow=.3,g='pock'),say='s14_05',sm=0.,fx=lambda t,d:pocket)),('tone',0)),lead=.4,tail=.35)
def turn_(s,t,i,d):
    for j,(o,x,y) in enumerate(sorted([(CLS[1],-2.6,4.6),(GRW[1],-1.7,3.9),(CLS[8],-.6,4.7),(GRW[4],.6,4.1),(CLS[6],1.5,4.8),(GRW[0],2.5,4.0),(GRW[2],-3.3,5.6),(CLS[11],.1,5.7),(GRW[5],3.3,5.5)],key=lambda q:-q[2])):A(Th(**o),0,0,{'man':1.70,'woman':1.62}.get(o.get('age'),1.30),dict(hy=180,by=180),(.10+.035*((j*4)%9),dict(hy=8*math.sin(j*3),by=10*math.sin(j),brow=1.,lid=1.),.16),w=(K4,'YW',x,y),mouth='dot',g='side',shadow=.3)(s,t,i,d)
R.beat('s14_06',(ST(YW(),(1.08,1.14,960,560),turn_),('swish',.12),('swish',.3)),tail=.35)
R.beat('s14_07',ST(YW(2.5),(1.4,1.5,960,460),lc(dict(hy=10,lid=1.,brow=.9,g='hips'),(.5,dict(tilt=-7.,lid=.7)),say='s14_07')))
R.beat('s14_08',ST(YK(2.5),(1.3,1.36,960,470),ink(dict(hy=-10,lid=.9,brow=.4,g='pock'),(.4,dict(hy=14)),say='s14_08',sm=0.,fx=lambda t,d:pocket)),ST(YK(2.),(1.2,1.26,960,490),A(TI,620,1520,1290,dict(hy=36,lid=1.,brow=.9,g='hold'),(.5,dict(hy=44,lid=.7)),mouth='dot'),A(OZP,1310,1520,1300,dict(hy=-36,lid=1.,brow=1.2,g='clasp'),mouth='dot')),w=[.62,.38])
R.beat('s14_09',ST(YW(2.5),(1.5,1.6,960,450),lc(dict(hy=-10,lid=.6,brow=-.1,g='fold'),(.45,dict(hy=14,lean=5,lid=.8)),say='s14_09',sm=.3)),tail=.3)
OLDM=[('thA','A13',1.)]
def run(t,i,d):   # every town he ever left
    L=(lambda:night(s4('VW',1.),.7,(1.1,.9,.8)),lambda:old_(s4('OW',1.),.5),lambda:night(s4('UP',1.,1.3),.6),lambda:old_(s3('HA',1.5),.6));j=min(3,int(t/d*4));u=t-j*d/4;q=('r14',j)
    if q not in _i:_i[q]=L[j]()
    P=Th(**dict(INKU,top=('blazer','jumper','hoodie','jumper')[j],topc=('3A3A6A','6A5A4A','3A4A5A','5A7A6A')[j],legc='3A3040'));return ST(_i[q],(1.06,1.12,960,560),A(P,520+j*60,1180,820,dict(hy=62,by=70,lean=10),mv=(900*1.3,0),walk=13,mouth='flat',shadow=.3),tint=(.85,.9,.98),old=.25)(u,int(u*FPS),d/4)
R.beat('s14_10',(ST(YK(4.),(1.6,1.9,960,450),ink(dict(hy=0,lid=.9,brow=.9,g='pock'),(.6,dict(lid=.5,pitch=.06)),mouth='flat',fx=lambda t,d:pocket)),('heart',0)),(run,('feet',0)),w=[.44,.56],lead=.3,tail=.2)
R.beat('s14_11',ST(YK(3.),(1.34,1.4,960,480),ink(dict(hy=-40,lid=.7,look=(-.7,0),g='pock'),(.45,dict(hy=40,look=(.7,0),brow=.8)),mouth='wob',fx=lambda t,d:pocket)))
R.beat('s14_12',ST(YK(2.5),(1.4,1.46,960,470),A(OZP,960,1540,1320,dict(hy=-10,lid=.9,brow=1.2,g='clasp'),(.5,dict(tilt=5.)),mouth='sad')),ST(YK(2.5),(1.4,1.46,960,470),A(TI,960,1540,1300,dict(hy=10,lid=.9,brow=.7,g='hold'),(.5,dict(pitch=.05)),mouth='flat')),ST(YK(2.5),(1.3,1.44,960,540),bel(dict(hy=0,lid=.8,brow=1.),(.5,dict(lid='happy',tilt=4.)),mouth='smile')),w=[.28,.28,.44],tail=.35)
R.bed('walk')
def pull(t,d):
    u=ez(min(1,max(0,t/d-.25)/.5));return lambda c,P:(pocket(c,P) if u<.3 else None)
R.beat('s14_13',(ST(YK(4.),(1.5,1.9,(960,1060),(820,700)),ink(dict(hy=10,g='pock',pitch=.06,lid=.7),(.3,dict(rh=(.17,.60),rk='open',ra=86),.4),mouth='flat',fx=pull)),('cloth',.3)),lead=.3,tail=.5)
# seventeen seconds, and nobody talks
def part_(s,t,i,d):   # they step out of the way
    L=sorted([(CLS[1],-1.05,5.0),(GRW[1],-1.25,6.4),(CLS[8],-1.0,7.8),(GRW[3],-1.9,5.6),(CLS[10],-2.2,7.0),(GRW[4],.95,5.3),(CLS[6],1.1,6.7),(GRW[0],1.0,8.1),(CLS[2],1.9,5.9),(GRW[5],2.3,7.3)],key=lambda q:-q[2]);u=ez(min(1,t/(.6*d)));yi=4.2+2.2*t/d;done=0
    for j,(o,x,y) in enumerate(L):
        if not done and y<yi:A(IB if 0 else I,0,0,1.28,dict(hy=180,by=180,g='side'),w=(K4,'YW',0,yi),walk=6,mouth='flat',shadow=.35)(s,t,i,d);done=1
        q=-1 if x<0 else 1;A(Th(**o),0,0,{'man':1.70,'woman':1.62}.get(o.get('age'),1.30),dict(hy=-q*50,by=-q*30,lid=1.,brow=.8,g=('side','clasp','fists')[j%3]),w=(K4,'YW',x+q*(.55*u-.35),y),mouth='dot' if j%2 else 'flat',shadow=.3)(s,t,i,d)
    if not done:A(I,0,0,1.28,dict(hy=180,by=180,g='side'),w=(K4,'YW',0,yi),walk=6,mouth='flat',shadow=.35)(s,t,i,d)
def shoes(c,t,d):
    for q in(0,1):
        a=math.sin(t*6+q*math.pi);lift=max(0,math.cos(t*6+q*math.pi))*70;x=560+q*330+a*120;c.save();c.translate(x,-lift);fl(c,rr(46,420,226,850,12),'2E2450',11);fl(c,smp([(0,900),(60,820),(200,810),(260,880),(310,950),(290,1000),(-10,1000)],1,.9),'E2303E' if q==0 else 'F4F0FA',12);fl(c,rr(-16,985,316,1018,12),'FFFFFF',9);c.restore()
STN=lambda b=0:s3('HS',b)
def fit(t,i,d):   # his hand goes home
    u=t/d;k=ez(min(1,u/.42));s0=ST(s3('HH'),(1.06,1.18,960,540),PR(lambda c,t,d:(c.save(),c.drawOval(skia.Rect(960-330,560-380,960+330,560+380),skia.Paint(AntiAlias=True,Color=C('1A0A2A',.30*k),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,60))),c.restore(),big(c,(1500+300*(1-k),1700),(980+160*(1-k),760+700*(1-k)),300,'C8283E',0,'none',2.2,-1,13) if 0 else 0,fl(c,P_([(880+200*(1-k),700+900*(1-k)),(1080+200*(1-k),700+900*(1-k)),(1420+200*(1-k),1900),(1010+200*(1-k),1900)]),'D9203E',13),fl(c,rr(0,0,1,1,1),'FFFFFF',1),bent(c,960+200*(1-k),614+900*(1-k),243*(1+.10*(1-k)),-0-9*(1-k),1,lw=13))))
    return s0(t,i,d)
R.beat(None,(ST(YK(3.),(1.5,1.6,960,460),ink(dict(hy=0,lid=.8,brow=.3,g='side'),(.4,dict(hy=40,by=30),.3),(.75,dict(by=60)),mouth='flat')),('wind',0)),(ST(YW(),(1.10,1.2,960,580),part_),('gravel',0)),(ST(YW(5.),(1.1,1.16,960,620),PR(shoes)),('gravel',0)),ST(YB(1.5),(1.24,1.32,960,500),A(OZP,620,1480,1230,dict(hy=-50,lid=1.,brow=1.,g='clasp'),(.8,dict(hy=40)),mouth='dot'),A(TI,1300,1480,1200,dict(hy=-50,lid=1.,brow=.7,g='hold'),(.8,dict(hy=36)),mouth='dot')),ST(YW(3.),(1.44,1.56,960,460),lc(dict(hy=-44,lid=.7,g='fold'),(.9,dict(hy=36,lid=.95,brow=.3)),mouth='flat')),
    (ST(s3('HA'),(1.06,1.14,900,560),A(I,0,0,1.28,dict(hy=-20,by=-20,g='side',lid=.8),w=(K3,'HA',-.1,3.6),mv=(-.25,-.95),walk=6,mouth='flat'),refl=.16),('steps',0)),ST(STN(),(1.05,1.25,960,(560,520)),A(I,1130,1400,880,dict(hy=196,by=190,g='side'),mouth='flat')),ST(s3('HB',4.),(1.4,1.54,960,560),ink(dict(hy=16,pitch=.10,lid=.6,g='side'),mouth='flat'),PR(lambda c,t,d:(lambda k:(fl(c,P_([(1210,1180),(1390,1180),(1330,900-220*k),(1200,900-220*k)]),'D9203E',12),bent(c,1268,800-220*k,120,4,1)))(ez(min(1,t/(.5*d)))))),
    (fit,('thudl',.44)),ST(s3('HB',4.),(1.6,1.86,960,450),ink(dict(hy=-24,pitch=.03,lid=.9,brow=.6,g='side'),(.5,dict(lid=.02,nob=1)),(.8,dict(lid=1.,brow=1.)),mouth='flat')),w=[1.5,2.4,1.5,1.5,1.3,1.9,1.9,1.7,2.3,1.4],dur=17.4)
def opening(s,t,i,d):stone_open(s,t,max(0,82*ez(min(1,max(0,t/d-.14)/.72))+.01))
DST=PR(lambda c,t,d:[c.drawCircle(700+ (j*137)%560,300+((j*91+t*90)%620),3+j%4,skia.Paint(AntiAlias=True,Color=C('FFE8C0',.5))) for j in range(26)])
R.beat('s14_14',(ST(STN(),(1.10,1.12,800,560),opening,shake=shk(.0,5,20,2)),('clunk',0),('creakl',.12)),(ST(lambda i:HSO(),(1.25,1.7,(900,760),(560,560)),DST),('chordb',0)),w=[.60,.40],lead=.9,tail=1.0)
if __name__=='__main__':R.main()
