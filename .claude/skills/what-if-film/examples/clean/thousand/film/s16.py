from places import *
from places import _i,_x,_y
R=Reel('s16','quiet');HB_=s3('HB',2.2);HA_=HAO(1.5);E_=dict(tint=EV_);PO_,PK_=[(lambda k:(lambda b=0:eve(s4(k,b),.96,(.90,.95,1.03))))(k) for k in('PO','PK')]
ink=lambda *K,x=960,y=1560,h=1290,P=I,**k:A(P,x,y,h,*K,**k);bel=lambda *K,x=960,y=1500,h=1300,**k:A(BEL,x,y,h,*K,**k);ti=lambda *K,x=960,y=1540,h=1290,**k:A(TI,x,y,h,*K,**k)
R.beat('s16_01',ST(HB_,(1.5,1.54,960,460),ink(dict(hy=20,lid='happy',g='side'),(.45,dict(hy=10,lid=.8,brow=.6)),(.8,dict(lid=.6,pitch=.04)),mouth=lambda t:'smile' if t<1. else 'flat')),ST(HA_,(1.10,1.02,960,560),*[A(Th(**o),x,y,h,dict(hy=h_,g=g_,lid=.95,brow=.6),mouth='flat') for o,x,y,h,h_,g_ in((GRW[1],330,1190,900,30,'clasp'),(CLS[6],560,1210,700,24,'side'),(GRW[0],1600,1190,930,-30,'fold'),(CLS[10],1390,1210,700,-24,'clasp'))],A(I,0,0,1.28,dict(hy=180,by=180,g='side'),w=(K3,'HA',-.15,2.2),mv=(0,1.7),walk=6,mouth='flat'),refl=.15),w=[.48,.52],lead=.2)
HL=hb('L');HI=hb('I',1.5);HG_=hb('G',1.5)
def SUIT(t,d):
    k=ez(min(1,max(0,(t-.62*d)/.25)));h=(.215-.025*k,.285+.080*k)
    def g(c,P):o=P.P(V(*h));up=t>.62*d;suitcase(c,o.x()+4 if up else 889,o.y()+212 if up else 1100,.9,2.5*math.sin(t*5)*k);P.hand(V(*h),(0,1),'grip',-1,1.) if t>.34*d else None
    return g
R.beat('s16_02',ST(HL,(1.06,1.14,960,560),A(I,700,1130,860,dict(hy=44,by=30,pitch=.05,rh=(.12,.42)),(.28,dict(lean=9,pitch=.12,rh=(.215,.285),rk='grip')),(.62,dict(lean=-3,pitch=.02,rh=(.190,.365)),.25),mouth='flat',shadow=.3,fx=SUIT),**E_),ST(HG_,(1.34,1.42,1160,450),GE(960,865,820,dict(neck=.95,lid=.5,look=(-.7,0),brow=.6),(.5,dict(look=(.2,.3),lid=.35))),**E_),ST(HI,(1.4,1.5,960,480),ink(dict(hy=-20,lid=.7,brow=.7,g='side'),(.5,dict(hy=-60,by=-30,pitch=.05)),P=IB,mouth='flat'),**E_),w=[.42,.26,.32])
R.beat('s16_03',(ST(PK_(1.),(1.2,1.3,960,500),ink(dict(hy=10,lid=.7,pitch=.05,g='side'),(.5,dict(pitch=-.02,lid=1.,brow=1.1)),P=IB,x=900,y=1430,h=1130,mouth=lambda t:'flat' if t<1.5 else 'dot')),('door',0)),(ST(PO_(),(1.05,1.14,960,540),A(BEL,0,0,1.62,dict(hy=-8,lid=.8,g='clasp',brow=.5),w=(K4,'PO',.0,1.05),mouth='smile',shadow=.3),PR(lambda c,t,d:(lambda X,Y,q:schair(c,X,Y,.0016*q,0))(*proj(.78,.95,0,**K4['PO'])))),('soft',0)),w=[.5,.5],tail=.3)
R.beat('s16_04',ST(PO_(2.5),(1.3,1.38,960,500),bel(dict(hy=-10,lid=.75,brow=.9,g='clasp'),(.45,dict(tilt=5.,hy=0)),say='s16_04',sm=.2)),lead=.25,tail=.35)
MEM=[lambda:(s4('VW',1.),dict(top='blazer',topc='3A3A6A',legc='2A2440')),lambda:(s4('OW',1.),dict(top='jumper',topc='6A5A4A',legc='4A3A30')),lambda:(s4('LB',1.5),dict(top='jumper',topc='5A7A6A',legc='3A3040'))]
def sorry(t,i,d):
    j=min(2,int(t/d*3));q=('sry',j)
    if q not in _i:b,o=MEM[j]();_i[q]=(eve(b,.8,(.9,.95,1.05)),Th(**dict(INKU,**o)))
    b,P=_i[q];u=t-j*d/3;return ST(b,(1.3-.06*j,1.38-.06*j,960,500),A(P,960,1520,1230,dict(hy=(-30,20,0)[j],lid=.7,brow=1.,g='side',pitch=.03),mouth='sad'),old=.45,tint=(.82,.9,1.))(u,int(u*FPS),d/3)
R.beat('s16_05',(ST(PK_(2.5),(1.4,1.5,960,470),ink(dict(hy=6,lid=.9,brow=1.,g='side'),(.5,dict(lid=.8)),P=IB,mouth=lambda t:'dot' if t<1.1 else 'wob')),('soft',0)),(sorry,('echo',0)),ST(PK_(2.5),(1.6,1.75,960,450),ink(dict(hy=6,lid=.7,brow=1.3,g='side'),(.6,dict(lid=.35,pitch=.04)),P=IB,mouth='wob'),PR(lambda c,t,d:(tear(c,t*.7,1052,472,.8),tear(c,t*.7+.4,868,472,.8)))),w=[.28,.40,.32],lead=.2,tail=.3)
def hug(t,i,d):   # and that is that
    b=PO_(2.);z=1.16+.06*ez(t/d);im,M=cam(b,z,960,520);s=Scn(im,M,DAY);sw=6*math.sin(t*1.6);A(BEL,960+sw,1330,1180,dict(hy=-14,tilt=-12.,pitch=.10,lid=0.,nob=1,brow=1.,lh=(-.16,.56),rh=(-.10,.50)),mouth='smile')(s,t,i,d);A(IB if 0 else I,820+sw,1340,960,dict(hy=150,by=170,tilt=12.,g='side'),mouth='flat')(s,t,i,d)
    def arms(c):
        pat=8*max(0,math.sin(t*7))
        for P0,(hx,hy),f in(((1148+sw,610),(850+sw,850-pat),1),((770+sw,800),(800+sw,1060),-1)):
            if f<0:continue
            z_=smp([P0,(1150+sw,740),(1060+sw,850),(hx+60,hy+10)],0)
            for cc,w in((LN_,112),('62A6CC',84)):c.drawPath(z_,skia.Paint(AntiAlias=True,Color=C(cc),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
            fl(c,smp([(hx+64,hy-40),(hx+10,hy-58),(hx-62,hy-44),(hx-84,hy-16),(hx-64,hy+6),(hx-84,hy+26),(hx-44,hy+44),(hx+20,hy+50),(hx+66,hy+40)],1),'F6EEF8',9);[c.drawLine(hx-76,hy-18+24*j,hx-26,hy-16+22*j,skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=6,StrokeCap=skia.Paint.kRound_Cap)) for j in(0,1)]
    s.prop(arms);return s.done()
R.beat('s16_06',(hug,('warm',0)),lead=.7,tail=1.0)
R.beat('s16_07',ST(PO_(1.),(1.24,1.32,1060,620),A(BEL,0,0,1.62,dict(hy=24,lid=.8,rh=(.17,.44),rk='open',ra=160),w=(K4,'PO',-.1,1.05),mouth='smile',shadow=.3),PR(lambda c,t,d:(lambda X,Y,q:schair(c,X,Y,.0016*q,0))(*proj(.78,.95,0,**K4['PO'])))),(ST(PO_(8.),(1.0,1.25,(960,970),(620,430)),PR(lambda c,t,d:schair(c,960,1180,1.45,0)),free=0),('scratch',.2)),w=[.42,.58],lead=.2,tail=.45)
R.beat('s16_08',ST(PO_(2.5),(1.4,1.48,960,490),bel(dict(hy=-10,lid=.8,brow=.8,g='hips'),(.4,dict(lid='happy',tilt=5.)),say='s16_08',sm=.4)),lead=.1,tail=.8)
# the field
R.bed('field2');ON=lambda k,b=0:s4(k,b)
R.beat('s16_09',(ST(eve(s4('UP',3.,1.2),.80,(.95,.92,1.0)),(1.04,1.1,960,560),PR(train),A(IB,760,1210,900,dict(hy=150,by=170,g='side'),(.55,dict(hy=70,by=70),.3),mouth='flat',shadow=.3)),('train',0)),lead=.3,tail=.7)
R.beat('s16_10',(ST(ON('ONW'),(1.02,1.12,960,540),A(I,0,0,1.28,dict(hy=52,by=60,g='side'),w=(K4,'ONW',-3.0,-.9),mv=(1.3,.3),walk=7,mouth='flat',shadow=.35)),('birds',0)),(ST(ON('ONH'),(1.06,1.34,960,(560,620))),('tone',.1)),w=[.56,.44],tail=.3)
def inhole(*K,mo='flat',hands=1,x=520,y=1240,h=940,**k):
    def f(s,t,i,d):A(I,x,y,h,*K,mouth=mo,g='side',**k)(s,t,i,d);s.prop(lambda c:knees(c,x,y-360,1.0))
    return f
HTI=(.60,.54,.58);OUTN=s4('ONI',0)
R.beat('s16_11',(ST(holein(OUTN),(1.03,1.10,960,560),inhole(dict(hy=20,lid=.6,pitch=.02),(.55,dict(pitch=.24,hy=8,lid=.1,nob=1),.4)),tint=HTI),('soft',0)),ST(holein(OUTN),(1.5,1.62,(900,620),(560,700)),inhole(dict(hy=6,pitch=.24,lid=.05,nob=1)),tint=HTI),w=[.55,.45],tail=.6)
def feet_(t,i,d):   # mustard coat, brown boots, going past
    im,M=cam(OUTN,1.,960,540);s=Scn(im,M,DAY);A(TI,520+760*min(1,t/(.7*d)),1010,1500,dict(hy=50,by=60,g='side'),walk=8 if t<.7*d else 0,mouth='flat',shadow=.3)(s,t,i,d);m=holef(s.done(),3.);return ST(m,(1.08,1.12,960,560),inhole(dict(hy=6,pitch=.22,lid=.05),(.3,dict(pitch=.05,hy=30,lid=1.,brow=1.),.2),(.7,dict(hy=40))),tint=HTI)(t,i,d)
R.beat('s16_12',(feet_,('steps',0)),lead=.3,tail=.5)
UPB=holein(OUTN);FACE=(.94,.96,1.)
def peep(z0,z1,say=None,*K,y=900,**k):return upside(UPB,(z0,z1,780,620),A(TI,740,1290+0*y,1050,*(K or (dict(hy=-16,lid=1.,brow=.8,g='side'),)),say=say,fx=lambda t,d:leaves,**k),tint=FACE)
def drop(t,i,d):   # she comes down into it
    u=ez(min(1,max(0,t/d-.30)/.18));f=upside(UPB,(1.05,1.10,780,620),A(TI,740,1290+900*(1-u),1050,dict(hy=-16,lid=1.,brow=.9,g='side'),mouth='flat',fx=lambda t,d:leaves),tint=FACE)(t,i,d)
    return ST(f,(1.,1.,960,540),inhole(dict(hy=36,lid=.9,brow=.6),(.36,dict(hy=44,lid=1.,brow=1.4,lean=-4),.12),mo='dot'),tint=HTI)(t,i,d)
R.beat('s16_13',(drop,('rustle',.28)),(peep(1.3,1.42),('rustle',0)),w=[.62,.38],lead=.3,tail=.3)
R.beat('s16_14',(peep(1.44,1.5,'s16_14',dict(hy=-10,lid=.8,brow=.6,g='side'),(.5,dict(lid='happy')),sm=.5),('soft',0)),lead=.35,tail=.9)
def tick(t,i,d):   # very deep down
    u=t/d;m=np.full((H,W,3),(40,16,24),np.float32);z=1.+.10*u;S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.translate(960,540);c.scale(z,z);O=lambda r:(lambda q:(q.addCircle(0,0,r),q)[1])(skia.Path());on=max(0,min(1,(u-.80)/.05));L=1. if on else .35
    c.drawCircle(0,0,520,skia.Paint(AntiAlias=True,Color=C('E0A52E',.10+.35*on),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,120)));fl(c,O(350),'8A6420' if not on else 'D89A2A',13);fl(c,O(305),'8A84A0' if not on else 'FBF2DC',9);P=lambda w:skia.Paint(AntiAlias=True,Color=C(LN_),StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap);[c.drawLine((245 if j%3==0 else 264)*math.sin(j*math.pi/6),-(245 if j%3==0 else 264)*math.cos(j*math.pi/6),288*math.sin(j*math.pi/6),-288*math.cos(j*math.pi/6),P(16 if j%3==0 else 9)) for j in range(12)]
    a=-.52;c.drawLine(0,0,150*math.sin(a),-150*math.cos(a),P(26));tr=3*math.sin(t*26)*(.3<u<.8);b=-.105*(1-on)+.05*math.exp(-12*max(0,t-.82*d))*math.sin(60*max(0,t-.82*d))*(on>0)+math.radians(tr*.3);c.drawLine(0,0,228*math.sin(b),-228*math.cos(b),P(17));c.drawCircle(0,0,19,skia.Paint(AntiAlias=True,Color=C('D8343E')))
    if not on:[c.drawPath(smp([(x0,y0),(x0*.6+x1*.4,y0*.6+y1*.4+34),(x1,y1)],0),skia.Paint(AntiAlias=True,Color=C('FFFFFF',.35),Style=skia.Paint.kStroke_Style,StrokeWidth=4)) for x0,y0,x1,y1 in((-300,-120,-120,-290),(-320,-20,-60,-330),(250,210,320,40))]
    l=lay(S);al=l[...,3:]/255;return (m*(1-al)+l[...,:3])*(.72+.28*L)
R.beat('s16_15',(ST(holein(OUTN),(1.5,1.9,(700,560),(560,600)),inhole(dict(hy=30,pitch=-.05,lid=.8,brow=1.),(.5,dict(lid='happy')),mo='smile'),PR(lambda c,t,d:tear(c,t*.6,552,436,.6)),tint=HTI),('heart',0)),(tick,('tickb',.81)),w=[.36,.64],lead=.2,tail=1.3)
if __name__=='__main__':R.main()
