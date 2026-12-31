"""WHAT IF YOUR GRANDMA WAS SECRETLY TRAINING YOU TO BE A SAMURAI: one picture for every minute.  nana.py OUT SCALE 1 m m m"""
from outfits import *
import folk,ronin
from folk import _v
from opening import SIT
folk.PEOPLE['ume']=_v('gran',b=D(H=.31,Lt=.19,Ls=.18),q=D(gl=None,old=3,iris='2A2030',brow='B8B2CC',rosy=.5),hair='bun',hr=('E4E0EE','9C96B8'),top=('2F6B6A','173A42'),c=D(c3='FFF6E0',c4='E8A93C'),tr=('4A4468','262244'),shoe=[('E8A93C','9A6222'),('F6F2FF','A8A0CC')])
Hn=lambda s,g=-.2:(s,g)   # drawn wood and cloth: hatching, no broken stone
WD1,WD2,WD3,PLS,PAP,IN1,TEA,NOD,EGG,YOL,ONI,GRS,LEA,LE2,PNK,IRN,PORC=[Hn(q) for q in('8A5634','6B3F2A','B98048','EAD3A8','FBF0D8','3E4676','3F7A6E','F6CF74','F7E8D0','F5A623','D99A58','7E9A54','E2702E','C2402E','E99AAE','4A4560','F6F1F4')]
LGT,LG2,INKC=('FFD98A',3.),('FFB04A',3.),('1A1426',-.1)
def lathe(b,c,pr,col,n=12,g=None,ri=.0,sq=1.):   # profile [(r,z)...] turned on a wheel
    g=b.new() if g is None else g
    for i,((r0,z0),(r1,z1)) in enumerate(zip(pr,pr[1:])):b.ring(c,n,max(r0,.002),max(r1,.002),z0,z1,col[i%len(col)] if isinstance(col,list) else col,g,ri=ri,sq=sq)
    return b
def bowl(b,c,s=1.,full=1,col=IN1):
    lathe(b,c,[(.045*s,0),(.05*s,.012*s),(.105*s,.045*s),(.135*s,.105*s)],[col,PORC,col],14,ri=.0)
    if full:
        lathe(b,(c[0],c[1],c[2]+.098*s),[(.124*s,0),(.110*s,.018*s),(.03*s,.030*s)],NOD,14)
        b.box((c[0]+.045*s,c[1]-.03*s,c[2]+.125*s),(.030*s,.022*s,.006*s),PNK,yaw=20);b.box((c[0]-.05*s,c[1]+.01*s,c[2]+.125*s),(.024*s,.030*s,.007*s),GRS,yaw=-30)
def rod(b,p,q,r,col,n=6):   # any straight stick
    p,q=A(*p),A(*q);d=nrm(q-p);x=nrm(np.cross(d,A(.1,.2,1)));y=np.cross(d,x);g=b.new()
    for k in range(n):
        a0,a1=2*PI*k/n,2*PI*(k+1)/n;c=lambda P,a:P+(x*math.cos(a)+y*math.sin(a))*r;b.add([[p,c(p,a0),c(p,a1),p,q,c(q,a0),c(q,a1),q]],col,g)
def ladle(b,p,q,k=1.):rod(b,p,q,.011*k,WD3);d=nrm(A(*q)-A(*p));e=A(*q)+d*.03*k;lathe(b,(e[0],e[1],e[2]-.05*k),[(.02*k,0),(.055*k,.02*k),(.065*k,.06*k)],WD2,10)
def lantern(b,c,s=1.,col=LG2):b.box((c[0],c[1],c[2]+.19*s),(.06*s,.06*s,.02*s),INKC);lathe(b,c,[(.07*s,-.17*s),(.13*s,-.10*s),(.15*s,0),(.13*s,.10*s),(.07*s,.17*s)],col,12);b.box((c[0],c[1],c[2]-.18*s),(.06*s,.06*s,.02*s),INKC)
def stool(b,c,h=.44,r=.17):lathe(b,c,[(r,h-.05),(r,h)],WD3,12);[rod(b,(c[0]+x*r*.7,c[1]+y*r*.7,c[2]+h-.05),(c[0]+x*r,c[1]+y*r,c[2]),.018,WD1) for x in(-1,1) for y in(-1,1)]
def onion(b,c,s=1.,col=ONI):lathe(b,c,[(.03*s,0),(.075*s,.03*s),(.088*s,.07*s),(.07*s,.115*s),(.015*s,.15*s),(.010*s,.19*s)],col,10)
def egg(b,c,s=1.):lathe(b,c,[(.012*s,-.045*s),(.032*s,-.025*s),(.036*s,0),(.028*s,.030*s),(.008*s,.052*s)],EGG,10)
def splat(b,c,s,seed,ax='y'):   # an egg that did not get caught, on a wall facing -y
    r=np.random.default_rng(seed);n=11
    for col,k,o in((EGG,1.,0),(YOL,.45,-.012)):
        R=[s*k*r.uniform(.6,1.25) for _ in range(n)];g=b.new()
        for i in range(n):a0,a1=2*PI*i/n,2*PI*(i+1)/n;f=lambda a,q,y:(c[0]+math.cos(a)*q,c[1]+y,c[2]+math.sin(a)*q);b.add([[f(0,0,o),f(a0,R[i],o),f(a1,R[(i+1)%n],o),f(0,0,o),f(0,0,o-.01),f(a0,R[i],o-.01),f(a1,R[(i+1)%n],o-.01),f(0,0,o-.01)]],(col[0],-.1),g)
# ------------------------------------------------------------------ places
def place(n,sky,cloud,sun,shade,light,fog,floor,fig=((1.08,1.,.92),(.62,.52,.72)),stars=0.,moon=None):
    def f(w):w.sky=sky;w.cloud=cloud;w.stars=stars;w.sun=sun;w.shade,w.light=shade,light;w.fog=fog;w.fig=fig;w.box=(0,0,9);w.lup=sun;w.moon=moon;quad(('',floor[0],floor[1],0),[(-300,-300,0),(300,-300,0),(300,300,0),(-300,300,0)])
    WD[n]=f;STAT[n]=lambda:[]
place('nshop',('F7C274','E08A4A','6A3A4A'),('F2B070',.5),(-.42,-.72,.56),(.44,.33,.46),(1.12,1.0,.86),(20,90,.4,'E8A060'),('7A4A34',-.2))
place('nyard',('FFE7B8','F2B26A','8A6A9A'),('FFF2D8',.9),(-.62,-.50,.60),(.46,.40,.62),(1.12,1.03,.90),(18,90,.6,'F0C890'),('C9B27A',-.2))
place('nstep',('FFF0D0','E9C9B0','7E86B8'),('FFFFFF',.8),(-.70,-.30,.52),(.42,.42,.70),(1.12,1.04,.94),(9,60,.86,'F0DCC8'),('9A9AA8',-.2))
place('nfall',('FFD08A','E2703A','5A2A4E'),('F09A58',.9),(-.70,-.42,.44),(.40,.30,.52),(1.13,.98,.80),(16,80,.6,'E08850'),('A86A44',-.2))
place('nsnow',('F4F2FF','B8BCE6','5A5C9A'),('FFFFFF',.9),(-.42,-.72,.56),(.40,.36,.60),(1.10,1.02,.94),(14,70,.6,'D8DAF4'),('7A4A34',-.2))
place('nsch',('E8F2FF','A8C8F0','5A78C0'),('FFFFFF',.8),(-.45,-.66,.62),(.50,.46,.68),(1.12,1.06,.96),(24,110,.4,'D8E4F4'),('D9A866',-.2))
place('ncell',('20162E','1A1228','0E0A18'),('2A1E3A',.3),(-.3,-.7,.6),(.20,.15,.27),(.42,.33,.42),(20,80,.2,'1A1228'),('3A2836',-.2),fig=((.96,.86,.80),(.42,.34,.52)))
place('nfest',('F7A046','B8401E','1A0E2A'),('E27A36',.9),(-.80,-.50,.30),(.27,.20,.42),(1.13,.97,.78),(26,130,.72,'C05A2A'),('5A4048',-.2),fig=((1.10,.99,.86),(.60,.47,.66)))
place('nnite',('3A3A7A','1E1E52','0A0A24'),('4A4A90',.8),(.40,-.45,.60),(.26,.25,.50),(.78,.80,1.06),(24,140,.6,'2A2A66'),('1C1A3A',-.2),fig=((.92,.92,1.08),(.50,.48,.80)),stars=1.,moon=((.25,1,.36),.15,'BFD4FF'))
def shop(b,door=0,counter=1,shelves=1,lamps=((-2.2,.2,2.35),(0.1,.5,2.5),(2.3,.2,2.35)),win='F9B45E'):
    b.box((0,3.2,3.),(7.2,.10,3.),PLS);b.box((6.1,0,3.),(.10,3.2,3.),PLS);[b.box((x,2.2,3.95),(.09,1.1,.10),WD1) for x in(-4.6,-2.75,-.9,.9,2.6,4.4)]
    for i in range(27):b.box((-5+.4*i,3.07,.45),(.185,.03,.45),WD1 if i%2 else WD2)
    for x in(-5,-2.75,2.6,5.0):b.box((x,3.04,3.),(.10,.07,3.),WD2)
    b.box((0,3.02,3.42),(7.2,.09,.11),WD2);b.box((0,3.03,.95),(6,.06,.04),WD3)
    for i in range(24):b.box((-5+.44*i,0,.005),(.212,3.2,.012),WD1 if i%3 else ('7A4A30',-.2))
    b.box((-3.85,3.08,2.0),(.78,.03,.62),(win,1.));[b.box((-3.85+x,3.03,2.0),(.03,.03,.66),WD2) for x in(-.78,-.26,.26,.78)];[b.box((-3.85,3.03,2.0+z),(.80,.03,.03),WD2) for z in(-.64,0,.64)]
    if door:b.box((3.75,3.09,1.2),(.72,.02,1.2),('F9B45E',1.));b.box((3.75,3.02,2.45),(.86,.07,.07),WD2);[b.box((3.75+f*.80,3.02,1.2),(.07,.07,1.25),WD2) for f in(-1,1)]
    else:
        for i in range(4):b.box((3.2+.37*i,2.99,1.98),(.175,.012,.42),IN1,shx=.01*(i%2));
        b.box((3.75,2.99,2.42),(.80,.03,.03),WD3);b.box((3.75,3.09,1.1),(.72,.02,1.1),('3A2432',-.1))
    if shelves:
        r=np.random.default_rng(4)
        for z in(1.55,2.05,2.55):
            b.box((-.1,2.92,z),(2.3,.17,.025),WD3);x=-2.2
            while x<2.05:
                k=r.integers(0,4);s=r.uniform(.8,1.1)
                if k==0:[bowl(b,(x+.13,2.9,z+.03+.045*j),s,0,IN1 if j%2 else TEA) for j in range(int(r.integers(2,5)))];x+=.31
                elif k==1:lathe(b,(x+.10,2.9,z+.025),[(.07,0),(.09,.05),(.09,.20),(.06,.25),(.065,.29)],[TEA,IRN,WD3][int(r.integers(3))],10);x+=.25
                elif k==2:lathe(b,(x+.08,2.9,z+.025),[(.055,0),(.06,.15),(.03,.21),(.03,.27)],[IN1,PNK,PLS][int(r.integers(3))],10);x+=.19
                else:b.box((x+.14,2.9,z+.13),(.12,.10,.10),WD1);x+=.32
    for i in range(6):   # the menu, in paper strips
        x=1.05+.22*i if 0 else -2.45+.24*i;b.box((x,2.98,2.98),(.085,.006,.20),PAP);[b.box((x+(j%2)*.01,2.97,3.10-.075*j),(.045,.004,.016),INKC,yaw=0) for j in range(4)]
    if counter:
        b.box((-.2,1.55,.46),(2.7,.34,.46),WD1);[b.box((-2.75+.51*i,1.20,.46),(.235,.02,.40),WD2) for i in range(11)];b.box((-.2,1.45,.95),(2.85,.46,.04),WD3)
    for p in lamps:lantern(b,p,1.5);rod(b,(p[0],p[1],p[2]+.28),(p[0],p[1],3.6),.008,INKC)
    return b
LAMPS=[(-2.2,.2,2.2,4.2,'A8683A'),(.1,.5,2.3,4.4,'A8683A'),(2.3,.2,2.2,4.2,'A8683A')]
def pot(b,c,s=1.):lathe(b,c,[(.20*s,0),(.24*s,.04*s),(.24*s,.30*s),(.26*s,.32*s)],IRN,14);lathe(b,(c[0],c[1],c[2]+.29*s),[(.225*s,0),(.20*s,.02*s)],NOD,14)
def house(b,x,y,w,h,col,yaw=0,lit=1,seed=0,d=1.6):   # one house of the lane
    r=np.random.default_rng(seed);b.box((x,y+d,h/2),(w,d,h/2),col,yaw=yaw)
    for f in(-1,1):b.box((x+f*w*.97,y-.02,h/2),(.07,.05,h/2),WD2)
    for z in(h*.42,h*.94):b.box((x,y-.03,z),(w,.05,.06),WD2)
    b.box((x-w*.35,y-.02,h*.19),(w*.24,.04,h*.19),WD1);b.box((x+w*.38,y-.02,h*.24),(w*.34,.03,h*.11),('FFCE7A',1.) if lit else ('5A4A6A',-.1));[b.box((x+w*.38+q*w*.17,y-.06,h*.24),(.02,.02,h*.11),WD2) for q in(-1,0,1)]
    for q in(-.45,.45):
        b.box((x+q*w,y-.02,h*.68),(w*.26,.03,h*.12),('FFCE7A',1.) if lit and r.random()<.7 else ('5A4A6A',-.1));b.box((x+q*w,y-.06,h*.68),(.02,.02,h*.12),WD2);b.box((x+q*w,y-.07,h*.555),(w*.28,.05,.03),WD3)
    b.box((x,y-.25,h*.46),(w*1.04,.34,.05),IRN,shy=.12,tap=.95);b.ring((x,y+d,0),4,(w+.42)*1.41,w*.55,h,h+w*.62,IRN,a0=PI/4,ri=.4,up=.22,sub=4,sq=(d+.42)/(w+.42))
def lane(b,y=4.2,seed=1,lit=1,x0=-9.,x1=9.,cols=(PLS,('D9A48A',-.2),('B7C2C8',-.2),('E3C07A',-.2))):
    r=np.random.default_rng(seed);x=x0;i=0
    while x<x1:w=r.uniform(1.25,1.75);house(b,x+w,y+r.uniform(0,.3),w,r.uniform(3.6,5.0),cols[i%len(cols)],lit=lit,seed=seed*20+i);x+=2*w+.12;i+=1
    for i in range(60):b.box((r.uniform(-9,9),r.uniform(-4,y-.4),.005),(r.uniform(.25,.5),r.uniform(.18,.34),.014),[('A8937C',-.2),('B8A48C',-.2),('9A8878',-.2)][i%3],yaw=r.uniform(-8,8))
def string(b,a,c,n,sag=.6,s=1.):   # a line of lanterns
    P=[A(*a)*(1-u)+A(*c)*u-A(0,0,sag*4*u*(1-u)) for u in np.linspace(0,1,n+2)];[rod(b,p,q,.008,INKC,4) for p,q in zip(P,P[1:])];[lantern(b,tuple(p-A(0,0,.24*s)),s,LGT if i%2 else LG2) for i,p in enumerate(P[1:-1])]
# ------------------------------------------------------------------ people
def W3(q,**k):return dict(D(turn=0),**k)
def nana(x,y,turn=0,K=None,f='calm',G=('relax','fist'),z=0.,seed=5,**k):
    a=Hunter('ume',[(0,D(turn=turn,**dict(dict(lx=-.20,rx=.20,ly=-.04,ry=-.04,lz=.02,rz=.02),**(K or {}))))],[(0,f)],((0,*G),),seed=seed,air=lambda p,t:dict(p,x=x,y=y,z=z),lively=.12,**k);a.XY=(x,y,z,turn);return a
def pal(n,x,y,turn=0,K=None,f='calm',G=('relax','relax'),z=0.,seed=1):
    return Hunter(n,[(0,D(turn=turn,**dict(dict(lx=-.24,rx=.24,ly=-.03,ry=-.03,lz=.0,rz=.0),**(K or {}))))],[(0,f)],((0,*G),),seed=seed,air=lambda p,t:dict(p,x=x,y=y,z=z),lively=.12)
def handof(a,h):   # where somebody's fist is, in the world
    F=a.at(.4);p=np.asarray(a.B.at['hands'][h][0],float);return p
def inku(age,p,turn,K,f='bored',fit=8,G=('fist','fist'),up=(0,0,1),head=None,band=1,z=None,fw=None):
    k={4:.60,5:.64,6:.68,7:.72,8:.76,9:.80,10:.86}.get(age,age);g=math.radians(turn);hz=.93*k if z is None else z
    a=Free([(0,D(CALM_,**K) if 0 else dict(CALM_,**K))],[(0,f)],lambda t:(A(p[0],p[1],p[2]+hz),aim(A(math.cos(g),math.sin(g),0) if fw is None else fw,up)),G_=((0,*G),),seed=2,k=k,scarf=False,lively=.05);a.p0=A(p[0],p[1],p[2]+hz);at0=a.at
    def at(tt):F=[dict(q) for q in at0(tt)];return dress(fit,a,F)[0] if fit else F
    a.at=at;return a
SHOTS={}
def m(n):
    def d(f):SHOTS[n]=f;return f
    return d
def shoot(place_,acts,b,c,lights=(),pre=None,post=None,box=(0,0,8)):
    M=(b.done() if isinstance(b,Blk) else b).mesh();f=cam2(list(acts),lambda t:[M],lambda t:c,box,wn='W_'+place_,hk=0.,lights=(lambda t:list(lights)) if lights else None,pre=pre,post=post);t=.4;[a.at(t) for a in acts];return (grade(f.frame(t))[...,::-1]*255).astype(np.uint8)
def dust(L):d=Dust2(L);return lambda im,t,s:d.draw(im,t,s)
from restyle2 import Dust2
def steam(p,n=5,s=.10,seed=1):return (A(*p),n,-1.0,s,(.08,.08,.05),(.05,.1,.7),.8,2.4,seed,1.)
def tears(s,a,k=1.):pass
@m(0)
def m0():   # one hour old
    b=shop(Blk());pot(b,(-1.9,1.5,.99));lathe(b,(.05,1.32,.99),[(.10,0),(.12,.02),(.30,.12),(.37,.25)],[IN1,PORC,IN1],18,ri=.80);a=inku(.40,(.05,1.32,1.02),-90,dict(SIT,lx=-.10,rx=.10,ly=-.10,ry=-.10,lz=1.20,rz=1.20,lap=60,rap=60,ht=0,hp=-6),'calm',0,('open','open'),z=.93*.40-.02)
    a.at(.4);h=(a.hand['l']+a.hand['r'])/2;bowl(b,(h[0],h[1],h[2]+.035),1.15);[b.box((h[0]+x,h[1]-.1,h[2]+z),(.012,.012,.05),NOD,yaw=20) for x,z in((.24,.12),(-.2,.05))]
    n=nana(1.12,1.98,-30,D(lx=-.34,ly=-.34,lz=.42,rx=.36,ry=-.30,rz=.50,hp=6,bend=-4),'shock',('open','open'),z=.52);e=pal('kit',-1.15,2.1,24.0,D(lx=-.3,rx=.3,ly=-.3,ry=-.3,lz=.4,rz=.4),'shock',('open','open'));[stool(b,(x,.55,0)) for x in(-1.7,-.6,1.6)]
    return shoot('nshop',[a,n,e],b,((-.45,-1.75,1.40),(.18,1.5,1.42),30,-3),LAMPS)
@m(1)
def m1():   # four: one bowl, the length of the shop
    b=shop(Blk());a=inku(4,(-.35,-.2,0),-72,D(lx=-.13,rx=.13,ly=-.40,ry=-.40,lz=.34,rz=.34,lap=30,rap=30,hp=10,**D(lay=-.22,ray=.18,raz=.05)),'calm',8,('open','open'));a.at(.4);h=(a.hand['l']+a.hand['r'])/2;bowl(b,(h[0],h[1],h[2]+.02),1.05)
    n=nana(1.55,.95,-52,D(hz=-.0,lx=-.16,ly=-.26,lz=.06,rx=.24,ry=-.30,rz=.42,hp=-6),'proud',('relax','fist'));p=handof(n,'r');ladle(b,p-A(0,0,.10),p+A(-.04,-.05,.42));[stool(b,(x,.62,0)) for x in(-2.2,-1.1,.55,2.5)]
    r=np.random.default_rng(1)
    for i in range(7):x,y=2.6-.42*i,-.9+.1*math.sin(i*2.);lathe(b,(x,y,.015),[(.10+.05*r.random(),0),(.08,.006)],('F2B84A',-.1),12)
    return shoot('nshop',[a,n],b,((-1.7,-3.5,.62),(.35,.6,.92),30,-3),LAMPS)
@m(2)
def m2():   # five: eggs
    b=Blk();b.box((0,3.4,1.5),(6.,.12,1.5),PLS);[b.box((-5.6+.8*i,3.26,1.5),(.05,.04,1.5),WD2) for i in range(15)];b.box((0,3.24,3.02),(6.1,.4,.07),IRN);r=np.random.default_rng(6)
    for i in range(30):splat(b,(r.uniform(-3.4,2.0),3.20,r.uniform(.35,2.6)),r.uniform(.10,.19),i)
    a=inku(5,(-1.15,.6,0),-28,D(lx=-.42,rx=.36,ly=-.14,ry=-.34,lz=.44,rz=.52,lean=14,hz=-.05,lax=-.22,rax=.20,hp=-4),'bored',8,('open','open'));a.at(.4);egg(b,a.hand['r']+A(.03,-.05,.06),1.5);splat(b,tuple(a.head+A(-.10,-.225,.155)),.060,77)
    n=nana(2.0,-.5,-64,D(lx=-.30,ly=-.12,lz=.10,rx=.30,ry=.16,rz=.66,tw=-30,bend=4,lax=-.12,lay=-.18,rax=.12,ray=.16),'laugh',('relax','fist'));lathe(b,(2.55,-.35,0),[(.20,0),(.26,.10),(.28,.24)],WD3,12);[egg(b,(2.55+x,-.35+y,.27+z),1.5) for x,y,z in((0,0,.05),(.1,.05,0),(-.1,.04,0),(.02,-.1,0),(-.08,-.08,.02))]
    for q,z in((.35,1.18),(.95,1.28),(-.35,.86)):egg(b,(q,.05+.1*q,z),1.7)
    [lathe(b,(x,y,0),[(.10,0),(.04,.10)],GRS,6) for x,y in((-3,2.6),(3.4,2.4),(-2.2,2.9),(2.9,2.8),(.6,2.9))]
    return shoot('nyard',[a,n],b,((-.30,-3.7,.85),(.46,.8,.98),29,3))
@m(3)
def m3():   # six: onions
    b=shop(Blk());r=np.random.default_rng(2);a=inku(6,(-.15,1.98,.30),-90,D(lx=-.17,rx=.20,ly=-.40,ry=-.34,lz=.10,rz=.28,hp=12,ht=6),'cry' if 'cry' in FACES_ else 'worry',8,('fist','fist'));b.box((-.15,1.98,.15),(.4,.24,.15),WD3);a.at(.4);h=a.hand['r'];b.box((h[0]-.10,h[1]-.05,h[2]-.03),(.15,.008,.05),('E8E6F0',-.1),yaw=8);b.box((-.2,1.34,1.005),(.38,.20,.018),WD3);[onion(b,(-.42+.09*i,1.30+.03*(i%2),1.02),.55) for i in range(3)]
    for z,n,R in((0,34,.85),(.13,24,.62),(.26,14,.42),(.39,7,.24),(.52,2,.08)):
        for i in range(n):
            q=R*math.sqrt(r.random());t=r.uniform(0,6.28);onion(b,(1.55+q*math.cos(t),1.42+.36*q*math.sin(t),.99+z),1.05)
    for i in range(26):onion(b,(-2.35+r.uniform(-.7,.5),1.4+r.uniform(-.25,.25),.99+.13*r.integers(0,3)),1.)
    n=nana(-1.25,2.0,38,D(lx=-.16,ly=-.30,lz=.34,rx=.20,ry=-.1,rz=.0,hp=-4,hz=.12),'smirk',('fist','relax'),z=.42)
    return shoot('nshop',[a,n],b,((-.05,-1.10,1.78),(.12,1.6,1.24),30,3),LAMPS)
@m(4)
def m4():   # seven: deliveries.  the customer lives at the top
    b=Blk();N_=70
    for i in range(N_):b.box((0,1+.42*i,.09+.20*i),(1.9,.24,.10+.0*i),('B9B4BE',-.2) if i%3 else ('A8A2B0',-.2));
    for f in(-1,1):
        for i in range(0,N_,1):b.box((f*2.15,1+.42*i,.22+.20*i),(.22,.22,.22),('8E8898',-.2))
        for i in range(2,N_,7):x=f*2.25;y=1+.42*i;z=.4+.20*i;b.box((x,y,z+.35),(.10,.10,.35),('9A94A4',-.2));b.box((x,y,z+.80),(.15,.15,.12),LGT);b.ring((x,y,0),4,.36,.06,z+.92,z+1.12,('8E8898',-.2),a0=PI/4,ri=.2)
        r=np.random.default_rng(3+f)
        for i in range(70):x=f*r.uniform(3.0,9);y=r.uniform(1.5,30);z=.476*(y-1);h=r.uniform(4,9);rod(b,(x,y,z-1),(x+r.uniform(-.2,.2),y,z+h),.07,('6E9A5A',-.2) if i%2 else ('5A8450',-.2),6);[b.box((x+r.uniform(-.5,.5),y-.1,z+h*q),(.42,.10,.10),GRS,yaw=r.uniform(-40,40)) for q in(.7,.85,1.)]
    for y,z in((1+.42*24,.2*24),(1+.42*52,.2*52)):[lathe(b,(f*1.75,y,z),[(.17,0),(.15,3.4)],('C2402E',-.2),10) for f in(-1,1)];b.box((0,y,z+2.75),(1.95,.11,.13),('C2402E',-.2));b.box((0,y,z+3.45),(2.45,.17,.15),('C2402E',-.2),tap=1.06);b.box((0,y,z+3.63),(2.6,.20,.07),INKC,tap=1.05)
    a=inku(7,(-.25,1+.42*5,.20*5.4),86,D(lx=-.30,rx=.30,ly=-.30,ry=-.34,lz=.62,rz=.62,lay=-.34,laz=.30,ray=.26,raz=-.06,bend=14,hp=-14),'bored',8,('open','open'));a.at(.4);h=(a.hand['l']+a.hand['r'])/2
    for i in range(6):b.box((h[0]+.03*math.sin(i*2.2),h[1],h[2]+.09+.185*i),(.21,.17,.085),WD3 if i%2 else WD1,yaw=6*math.sin(i*1.7));b.box((h[0]+.03*math.sin(i*2.2),h[1],h[2]+.175+.185*i),(.22,.18,.014),WD2,yaw=6*math.sin(i*1.7))
    n=nana(1.28,1+.42*11,-22,D(lx=-.2,ly=-.30,lz=.30,rx=.36,ry=-.24,rz=.56),'laugh',('fist','open'),z=.20*11+.19)
    return shoot('nstep',[a,n],b,((-1.25,-.55,1.05),(.42,5.4,3.35),25,4),box=(0,5,14))
@m(5)
def m5():   # eight: leaves
    b=Blk();lane_=0;b.box((0,5.4,1.1),(8,.15,1.1),PLS);b.box((0,5.35,2.25),(8.2,.45,.08),IRN,shy=.1);r=np.random.default_rng(5)
    for x,y,s in((-2.7,3.6,1.),(3.3,4.3,1.15)):
        P=[(x,y,0),(x+.15*s,y,1.2*s),(x-.05,y,2.2*s),(x+.3*s,y,3.3*s)];[rod(b,p,q,(.20-.045*i)*s,WD2,8) for i,(p,q) in enumerate(zip(P,P[1:]))]
        for i in range(85):t=r.uniform(0,6.28);q=1.6*s*math.sqrt(r.random());b.box((x+.2+q*math.cos(t),y+.6*q*math.sin(t),3.2*s+.75*s*math.sin(t*1.7)+r.uniform(-.4,.5)),(.23*s,.17*s,.12*s),[LEA,LE2,YOL][i%3],yaw=r.uniform(0,180),tap=.6)
    a=inku(8,(.0,.6,0),-70,D(lx=-.08,rx=.34,ly=-.42,ry=-.36,lz=.46,rz=.12,tw=34,lean=-8,hz=-.06,lax=-.22,rax=.24,lay=.10,ray=-.16,hp=2,ht=-20),'bored',8,('fist','fist'));a.at(.4);L_,R_=a.hand['l'],a.hand['r'];d=nrm(R_-L_);rod(b,L_-d*.30,R_+d*.62,.020,WD3);e=R_+d*.60
    for i in range(16):t=i/15-.5;u=nrm(np.cross(d,A(0,1,.3)));rod(b,e+u*t*.10,e+d*.42+u*t*.42,.012,('D9B36C',-.2),4)
    for i in range(150):   # everything he sweeps, going round him like a cut
        t=i/150*2*PI*1.55-1.2;R=.95+.42*(i/150)+r.normal()*.10;z=.30+1.55*(i/150)+r.normal()*.12;b.box((R*math.cos(t)*1.25,.6+R*math.sin(t)*.8,z),(.055,.008,.045),[(q[0],-.1) for q in(LEA,LE2,YOL)][i%3],yaw=r.uniform(-50,50),shx=r.uniform(-.05,.05),tap=.5)
    for i in range(170):b.box((r.uniform(-4,4),r.uniform(-2,5),.012),(.055,.038,.004),[LEA,LE2,YOL][i%3],yaw=r.uniform(0,180))
    b.box((-2.35,2.1,.36),(.62,.24,.04),WD3);[b.box((-2.35+q*.5,2.1,.17),(.05,.2,.17),WD2) for q in(-1,1)];n=nana(-2.35,1.95,24,dict(D(hz=-.10,lx=-.12,ly=-.32,lz=.08,rx=.14,ry=-.32,rz=.08,hp=6)),'proud',('fist','fist'));p=handof(n,'r');lathe(b,(p[0]-.08,p[1]-.05,p[2]),[(.035,0),(.045,.09)],TEA,10)
    return shoot('nfall',[a,n],b,((.55,-3.9,.60),(-.25,1.0,1.15),29,-4))
@m(6)
def m6():   # nine: the jar is on the top shelf
    b=shop(Blk(),counter=0,win='E8ECFF');x=.35;z=0
    for i in range(4):stool(b,(x+.05*(-1)**i,2.25-.02*i,z),.40,.19-.012*i);z+=.40
    a=inku(9,(x,2.22,z),84,D(lx=-.62,rx=.12,ly=.02,ry=-.26,lz=.30,rz=1.06,rax=.04,ray=.03,lax=-.30,lay=.20,laz=.34,lap=-40,lean=-9,hp=-16),'bored',8,('open','open'));a.at(.4);h=a.hand['r'];lathe(b,(h[0]+.10,2.86,2.575),[(.09,0),(.12,.06),(.12,.26),(.085,.33),(.095,.37)],('E2364C',-.2),12)
    n=nana(-1.25,1.2,140,D(lx=-.16,ly=-.26,lz=.18,rx=.26,ry=-.36,rz=.46,hp=-26),'smirk',('fist','fist'));lathe(b,(-2.3,1.5,0),[(.22,0),(.27,.25),(.27,.75),(.22,1.0)],WD1,14);e=nana(1.9,1.5,0) if 0 else None
    return shoot('nsnow',[a,n],b,((-1.3,-2.9,.55),(.05,2.2,1.72),27,4),[(-2.2,.2,2.2,3.6,'FFB468'),(2.3,.2,2.2,3.6,'FFB468')])
def gym(b):
    b.box((0,5.2,2.4),(8,.12,2.4),('E9DCC4',-.2));b.box((0,5.05,.6),(8,.05,.6),('5A8ABF',-.2));[b.box((-7+2.*i,5.06,3.3),(.72,.05,.62),('DCEBFF',1.)) for i in range(8)];[b.box((-7+2.*i+q,5.0,3.3),(.03,.04,.64),PAP) for i in range(8) for q in(-.72,0,.72)]
    for i in range(40):b.box((-7.8+.4*i,0,.004),(.19,5.2,.012),('D9A866',-.2) if i%2 else ('C99656',-.2))
    b.box((0,1.0,.012),(8,.04,.010),PAP);b.box((-3.,2.5,.012),(.04,2.6,.010),('E2553C',-.1));b.box((3.6,4.95,2.6),(.75,.05,.5),PAP);b.box((3.6,4.8,2.35),(.28,.22,.02),('E2553C',-.2))
def ballm(b,c,r,col):lathe(b,c,[(r*math.sin(t),-r*math.cos(t)) for t in np.linspace(.08,PI-.08,9)],col,12)
@m(7)
def m7():   # ten: nobody can hit him
    b=Blk();gym(b);a=inku(10,(0,.9,0),-96,D(lx=-.10,rx=.24,ly=-.34,ry=-.02,lz=.50,rz=.02,lean=-20,bend=-6,lax=-.10,rax=.24,hr=8,ht=-6),'bored',0,('fist','fist'));R_=[(i,c) for i,c in((1,('F3EEE6','A99FBE')),)];at0=a.at
    def at(t):F=at0(t);[F[i].update(cols=('3E4676','1C1F42')) for i in(2,3,11,17)];return F
    a.at=at;a.at(.4);h=a.hand['l'];lathe(b,(h[0]+.02,h[1]-.06,h[2]-.02),[(.075,0),(.07,.06),(.02,.13)],PAP,3);b.box((h[0]+.02,h[1]-.10,h[2]+.01),(.03,.02,.03),INKC)
    C=[('E2553C',-.2),('F2B430',-.2),('4A8ACF',-.2),('58A868',-.2)]
    for i,(x,y,z) in enumerate(((.62,.5,1.42),(-.58,.4,.92),(.75,.2,.72),(-.85,.7,1.50),(1.35,.0,1.15),(-1.5,.2,1.2))):ballm(b,(x,y,z),.125,C[i%4])
    P=[pal('omari',-2.0,2.3,62.0,D(rx=.34,ry=-.30,rz=.60,lx=-.3,lz=.3,tw=20),'angry',('fist','open')),pal('pip',1.9,2.2,-58.0,D(lx=-.32,ly=-.30,lz=.60,tw=-20),'angry',('open','fist')),pal('nico',2.85,2.9,-48.0,D(lx=-.3,rx=.3,lz=.62,rz=.62,ly=-.1,ry=-.1),'shock',('open','open')),pal('lulu',-3.0,2.9,46.0,D(lx=-.18,rx=.18,ly=-.34,ry=-.34,lz=.42,rz=.42),'shock',('open','open')),pal('jay',.95,3.7,-16.0,D(rx=.3,ry=.1,rz=.7),'angry',('relax','open')),pal('priya',-1.0,3.8,14.0,None,'worry')]
    return shoot('nsch',[a]+P,b,((.25,-3.0,.70),(0,1.4,1.16),27,-4))
@m(8)
def m8():   # the lunch trolley tips over
    b=Blk();gym(b);a=inku(10,(-.1,.5,0),-90,D(lx=-.52,rx=.52,ly=-.10,ry=-.10,lz=.42,rz=.42,lap=70,rap=70,rax=.10,ray=-.10,raz=.44,lax=-.06,hp=-4),'bored',0,('open','open'));at0=a.at
    def at(t):F=at0(t);[F[i].update(cols=('3E4676','1C1F42')) for i in(2,3,11,17)];return F
    a.at=at;a.at(.4)
    for h,n in((a.hand['l'],5),(a.hand['r'],4)):[bowl(b,(h[0]+.012*math.sin(i*2),h[1],h[2]+.04+.115*i),1.05,1 if i==n-1 else 0,IN1 if i%2 else TEA) for i in range(n)]
    hd=a.head;[bowl(b,(hd[0]-.02,hd[1],hd[2]+.225+.105*i),1.05,1 if i==2 else 0,TEA if i%2 else IN1) for i in range(3)]
    b.box((2.0,.7,.55),(.55,.30,.03),('C8C6D4',-.2),shx=.0);b.box((2.0,.7,.95),(.55,.30,.03),('C8C6D4',-.2));[rod(b,(2.0+x*.52,.7+y*.27,.06),(2.0+x*.52+.10,.7+y*.27,1.2),.018,IRN) for x in(-1,1) for y in(-1,1)]
    P=[pal('chef' if 0 else 'lena',2.6,1.5,-40,D(lx=-.34,rx=.34,ly=-.2,ry=-.2,lz=.55,rz=.55),'shock',('open','open')),pal('wren',-1.75,1.5,40,D(lx=-.16,ly=-.36,lz=.36,rx=.2),'sus' if 'sus' in HF_ else 'stern'),pal('omari',-2.75,2.4,46,D(lx=-.2,rx=.2,ly=-.3,ry=-.3,lz=.5,rz=.5),'shock',('open','open')),pal('pip',1.25,2.5,-18,D(lx=-.2,rx=.2,ly=-.3,ry=-.3,lz=.5,rz=.5),'shock',('open','open')),pal('jay',-.95,3.0,14,None,'shock')]
    return shoot('nsch',[a]+P,b,((-.55,-2.7,.85),(.10,.9,1.16),28,3))
def chalk(L):   # facts, drawn in the air
    def f(im,t,s):
        yy=np.mgrid[:H,:W][0][...,None]/H;k=.62*np.clip(1.25-yy*1.5,0,1)*(1-s.a);im=im*(1-k)+np.array([.10,.07,.20])*k   # the world goes quiet behind the drawing
        def g(c):
            for q in L:
                P=[P2(s,p) for p in q]
                if any(z is None for z in P):continue
                J_=[z[0]+np.random.default_rng(int(abs(z[0][0])*7)).normal(size=2)*1.2 for z in P];[c.drawPath(taper([z+V(0,3)*(w>9) for z in J_],[w*.7]+[w]*(len(P)-2)+[w*.7]),fillp(cl,.96)) for w,cl in((15,'241436'),(8.5,'FFFDF4'))]
        return over(im,g)
    return f
def ckt(o,L,k=1.):return [[(o[0]+x*k,o[1],o[2]+z*k) for x,z in q] for q in L]
CIR=lambda r,x=0,z=0,sq=1.:[(x+r*math.cos(a),z+r*sq*math.sin(a)) for a in np.linspace(0,2*PI*1.02,22)]
@m(9)
def m9():   # Wren works it out
    b=Blk();lane(b,4.4,3);a=inku(10,(.75,.3,0),-104,D(lx=-.12,rx=.22,ly=-.34,ry=-.03,lz=.40,rz=.02,ht=-16,hr=-7),'bored',8,('fist','relax'));a.at(.4);h=a.hand['l'];bowl(b,(h[0]+.03,h[1]-.06,h[2]-.02),.85);w=pal('wren',-.62,.25,32.0,D(lx=-.10,ly=-.36,lz=.30,rx=.40,ry=-.26,rz=.52,hp=-4),'shout' if 'shout' in HF_ else 'shock',('fist','point' if 0 else 'fist'));p=handof(w,'l');b.box((p[0]+.02,p[1]-.05,p[2]+.06),(.10,.02,.13),('F2C04A',-.2),yaw=24)
    ar=lambda x:[[(x,0),(x+.34,0)],[(x+.24,.08),(x+.35,0),(x+.24,-.08)]];sw=[[(-.18,-.18),(.20,.20)],[(-.15,-.05),(-.04,-.16)],[(.20,.20),(.21,.13)]]
    C=ckt((-1.62,1.2,2.18),[CIR(.10,0,0,1.3)]+ar(.24),1.35)+ckt((-.72,1.2,2.18),[[(-.15,.16),(.15,.16),(.13,-.05),(0,-.18),(-.13,-.05),(-.15,.16)]],1.35)+ckt((.48,1.2,2.18),[[(-.02,.22),(-.02,-.06)],[(-.12,-.06),(.08,-.06),(.13,-.24),(-.17,-.24),(-.12,-.06)]]+ar(.27),1.35)+ckt((1.42,1.2,2.18),sw,1.4)
    return shoot('nyard',[a,w],b,((-.10,-3.6,.98),(.02,.8,1.34),27,-3),post=chalk(C))
@m(10)
def m10():   # "Nana.  Are you a samurai?"   "Retired."
    b=shop(Blk());n=nana(.15,.35,4,D(lx=-.18,ly=-.02,lz=.02,rx=.36,ry=-.32,rz=.40,tw=-14,hp=2),'proud',('relax','fist'));p=handof(n,'r');rod(b,p-A(.05,0,.05),p+A(.34,-.06,.24),.010,WD3,5);r=np.random.default_rng(8)
    for i in range(9):   # what was one onion
        t=2*PI*i/9+.2;R=.72+.10*(i%2);x,z=.15+R*math.cos(t)*1.15,1.35+R*math.sin(t)*.72;g=b.new();a0=r.uniform(0,6);n_=5
        for k in range(n_):a1,a2=a0+PI/2*k/n_,a0+PI/2*(k+1)/n_;q=.10;f=lambda a,y:(x+math.cos(a)*q,-.05+y,z+math.sin(a)*q);b.add([[(x,-.05,z),f(a1,0),f(a2,0),(x,-.05,z),(x,.06,z),f(a1,.11),f(a2,.11),(x,.06,z)]],ONI if k%2 else PNK,g)
    a=inku(10,(-1.35,.75,0),-48,D(lx=-.22,rx=.22,hp=-2,ht=10),'calm',8);w=pal('wren',1.75,.85,-38.0,D(lx=-.30,rx=.30,ly=-.30,ry=-.30,lz=.56,rz=.56,bend=-8),'shock',('open','open'));[stool(b,(x,.95,0)) for x in(-2.6,2.7)]
    return shoot('nshop',[n,a,w],b,((-.35,-3.1,.86),(.1,.7,1.18),28,3),LAMPS)
@m(11)
def m11():   # under the rice barrel
    b=Blk();b.box((0,3.6,1.9),(5.2,.12,1.9),('8A6458',-.2))
    for i in range(13):b.box((-4.8+.8*i,3.45,1.9),(.06,.05,1.9),('3A2432',-.2))
    for z in(.62,1.28,1.94,2.60):
        b.box((0,3.36,z+.36),(4.9,.09,.022),WD2)
        for i in range(17):
            x=-4.4+.55*i
            if abs(x-.0)<.8 and z<2.0:continue
            ladle(b,(x,3.24,z+.34),(x,3.24,z-.02),.85)
    b.box((0,3.0,.42),(.95,.34,.42),WD1);b.box((0,2.95,.87),(1.05,.40,.03),('8A1F40',-.2));[b.box((q*.42,2.95,1.02),(.05,.10,.13),WD2) for q in(-1,1)]
    for i in range(12):x0,x1=-.95+.155*i,-.95+.155*(i+1);c=lambda x:1.19+.07*(1-(x/.95)**2)*-1+.03;b.add([[(x0,2.90,c(x0)-.028),(x1,2.90,c(x1)-.028),(x1,2.96,c(x1)-.028),(x0,2.96,c(x0)-.028),(x0,2.90,c(x0)+.028),(x1,2.90,c(x1)+.028),(x1,2.96,c(x1)+.028),(x0,2.96,c(x0)+.028)]],INKC if i<9 else (('B99A63',-.2) if i==9 else IN1),900.)
    for q in(-1,1):lathe(b,(q*1.35,2.85,0),[(.10,0),(.05,.06),(.04,.95),(.10,1.0)],WD2,10);lantern(b,(q*1.35,2.85,1.22),1.1)
    lathe(b,(-3.2,2.0,0),[(.26,0),(.32,.3),(.32,.75),(.27,1.0)],WD1,14);[rod(b,(3.5+f*.26,1.9,0),(3.5+f*.26,2.6,3.7),.035,WD3) for f in(-1,1)];[rod(b,(3.24,1.9+.07*i*2.6,.35+.35*i),(3.76,1.9+.07*i*2.6,.35+.35*i),.025,WD3) for i in range(10)]
    n=nana(-.95,1.55,-166,D(lx=-.44,ly=-.22,lz=.46,rx=.18),'proud',('open','relax'));a=inku(10,(.15,.95,0),92,D(hp=-10,ht=6),'calm',8);w=pal('wren',1.05,1.05,170,D(lx=-.2,rx=.2,ly=-.3,ry=-.3,lz=.45,rz=.45,hp=-8),'shock',('open','open'))
    return shoot('ncell',[n,a,w],b,((-.75,-2.7,.85),(.05,2.4,1.45),27,-3),[(-1.35,2.4,1.4,5.2,'FFB060'),(1.35,2.4,1.4,5.2,'FFB060'),(0,.6,2.8,5.6,'E09A6A'),(0,2.2,2.6,3.4,'FFB060')])
@m(12)
def m12():   # the test
    b=Blk();lane(b,4.6,5);n=nana(.05,.05,6,D(lx=-.22,ly=.06,lz=.06,rx=.16,ry=-.46,rz=.50,hp=-2,tw=-12),'smirk',('fist','fist'));p=handof(n,'r');ladle(b,p+A(.0,.10,-.06),p+A(-.10,-.66,.12),1.25);a=inku(10,(-1.25,1.0,0),-46,D(lx=-.24,rx=.24,ly=-.18,ry=-.2,lz=.16,rz=.16,hz=-.05,lax=-.2,rax=.2),'bored',2);w=pal('wren',1.25,1.25,-26.0,D(lx=-.16,ly=-.36,lz=.34,rx=.2),'worry')
    return shoot('nyard',[n,a,w],b,((-.22,-2.0,.84),(.02,.6,1.08),24,4))
@m(13)
def m13():   # he has until sunset
    b=Blk();lane(b,4.4,7);b.box((.55,.75,.40),(.80,.24,.04),WD3);[b.box((.55+q*.62,.75,.19),(.05,.2,.19),WD2) for q in(-1,1)]
    n=nana(.62,.58,-10,D(hz=-.10,lx=-.14,ly=-.34,lz=-.02,rx=.34,ry=-.12,rz=.70,lean=-14,hp=8),'calm',('fist','fist'));p=handof(n,'r');ladle(b,p-A(0,0,.10),p+A(.10,-.02,.44));q=handof(n,'l');b.box((q[0]+.12,q[1]-.06,q[2]+.06),(.26,.012,.18),PAP,yaw=14);[b.box((q[0]+.12,q[1]-.08,q[2]+.18-.05*i),(.20,.006,.008),INKC,yaw=14) for i in range(6)]
    a=inku(10,(-.52,.10,1.16),-10,D(DIVE,lx=-.30,ly=-.60,lz=.44,rx=.24,ry=-.64,rz=.46,lap=20,rap=20,hp=-50),'bored',2,('open','open'),z=0.,fw=nrm(A(.30,-.05,-.95)),up=nrm(A(.95,-.12,.28)))
    w=pal('wren',-2.35,1.7,34.0,D(lx=-.16,rx=.16,ly=-.30,ry=-.30,lz=.56,rz=.56),'worry',('open','open'));lathe(b,(2.55,1.6,0),[(.30,0),(.36,.3),(.36,.75),(.30,1.0)],WD1,14);lathe(b,(3.3,1.9,0),[(.30,0),(.36,.3),(.36,.75),(.30,1.0)],WD1,14)
    return shoot('nfall',[n,a,w],b,((-.35,-3.3,.80),(.05,.7,1.12),28,-3))
def dragon(b,o,s=1.,cut=None):   # the festival float: a paper dragon as big as a house, on six wheels
    o=A(*o);RD,RD2,GD,TE,EYE=('B4472F',-.2),('8E3330',-.2),('E8B24A',-.2),PAP,('FFE08A',3.);S=[]
    def bx(c,h,col,**k):S.append((A(*c),A(*h),col,k))
    bx((0,1.6,.75),(1.7,2.6,.30),WD1);bx((0,1.6,1.08),(1.85,2.75,.05),WD3)
    bx((0,-.35,2.45),(1.02,.85,.74),RD,tap=.86);bx((0,-1.45,2.20),(.74,.62,.36),RD2,tap=.88);bx((0,-1.55,1.38),(.66,.66,.13),RD2);bx((0,-1.15,1.72),(.60,.50,.24),INKC);bx((0,-2.0,2.50),(.56,.18,.16),GD,tap=.8);bx((0,-1.35,1.16),(.30,.44,.16),TE,tap=1.3)
    bx((0,1.3,2.2),(.95,.7,.70),RD);bx((0,2.5,2.35),(.85,.7,.62),RD2);bx((0,3.7,2.6),(.70,.6,.50),RD)
    for i in range(11):a=PI*(-.12+1.24*i/10);bx((1.18*math.cos(a),.42,2.45+1.02*math.sin(a)),(.27,.30,.27),GD if i%2 else ('F6D98A',-.2),yaw=0,shx=.34*math.cos(a),tap=.35)
    for f in(-1,1):
        bx((f*.52,-1.16,2.92),(.27,.16,.24),TE);bx((f*.47,-1.32,2.90),(.12,.05,.15),INKC);bx((f*.52,-1.36,2.95),(.04,.03,.05),EYE);bx((f*.58,-1.16,3.24),(.40,.26,.10),GD,yaw=f*-16,shx=f*.10);bx((f*.26,-2.20,2.46),(.10,.05,.07),INKC);bx((f*.55,-.35,3.60),(.12,.13,.48),TE,shx=f*.34,tap=.55);bx((f*1.02,-.28,4.25),(.09,.09,.32),TE,shx=f*-.10,tap=.2)
        [bx((f*(.10+.17*i),-2.08,1.76),(.06,.05,.14 if i else .10),TE,tap=.2) for i in range(4)];[bx((f*(.12+.17*i),-2.16,1.58),(.05,.05,.10),TE,tap=.3) for i in range(4)]
        for k in range(6):bx((f*(.80+.20*k),-1.85-.03*k,2.25+.13*k*math.sin(k*.7)),(.12,.035,.035),GD)
        for y in(-.5,1.6,3.6):S.append(('w',A(f*1.85,y,.55),None,None))
    for i in range(5):bx((0,1.0+.72*i,3.15-.02*i),(.09,.26,.34),GD,tap=.25)
    for c,h,col,k in S:
        if isinstance(c,str):
            g=b.new();R=.55
            for q in range(14):a0,a1=2*PI*q/14,2*PI*(q+1)/14;f=lambda a,r,x:o+A(h[0]+x,h[1]+r*math.cos(a),h[2]+r*math.sin(a))*1.*s;b.add([[f(a0,.05,-.10),f(a0,R,-.10),f(a1,R,-.10),f(a1,.05,-.10),f(a0,.05,.10),f(a0,R,.10),f(a1,R,.10),f(a1,.05,.10)]],WD3 if q%2 else WD2,g)
            continue
        if cut is None:b.box(tuple(o+c*s),tuple(h*s),col,**k)
        else:   # one clean cut down the middle: each half slides away
            for f in(-1,1):
                lo,hi=(c[0]-h[0],min(0,c[0]+h[0])) if f<0 else (max(0,c[0]-h[0]),c[0]+h[0])
                if hi-lo<.02:continue
                b.box(tuple(o+A((lo+hi)/2+f*cut[0],c[1],c[2]-cut[1])*s),tuple(A((hi-lo)/2,h[1],h[2])*s),col,**dict(k,yaw=k.get('yaw',0)+f*cut[2]))
def hill(b,seed=9,g=.22):   # a street running uphill, away from us
    r=np.random.default_rng(seed)
    for f in(-1,1):
        y=-1.
        for i in range(9):
            w=1.5+.3*r.random();h=r.uniform(3.4,4.6);z=g*max(0,y);x=f*(4.6+.2*r.random());b.box((x+f*1.2,y+w,z+h/2-.6),(1.3,w*.97,h/2+.6),[PLS,('D9A48A',-.2),('C8A878',-.2)][int(r.integers(3))]);b.box((x+f*1.0,y+w,z+h+.12),(1.75,w*1.08,.12),IRN,tap=.92);b.box((x+f*1.2,y+w,z+h+.55),(1.2,w,.34),IRN,tap=.4)
            for q in(.28,.72):b.box((x-f*.12,y+2*w*q,z+h*.72),(.03,w*.24,.34),('FFCE7A',1.) if r.random()<.75 else ('5A4A6A',-.1));b.box((x-f*.16,y+2*w*q,z+h*.72),(.02,.02,.34),WD2)
            b.box((x-f*.12,y+w,z+h*.26),(.03,w*.62,.52),('FFCE7A',1.));[b.box((x-f*.17,y+w+q*w*.4,z+h*.26),(.02,.03,.54),WD2) for q in(-1.5,-.5,.5,1.5)];b.box((x-f*.45,y+w,z+h*.47),(.45,w*.95,.05),[('B4472F',-.2),IN1,('E8B24A',-.2)][i%3]);y+=2*w
    for i in range(44):y=-3+.62*i;b.box((0,y,g*max(0,y)+.0),(4.9,.29,.03),('8A7078',-.2) if i%2 else ('7A626C',-.2))
def fest(b,Y=(1.5,6.5,11.5,16.5),u=3.3):hill(b);[string(b,(-4.2,y,u+.22*y),(4.2,y+.6,u+.22*y),7,.5,1.15) for y in Y]
@m(14)
def m14():   # the dragon gets loose
    b=Blk();fest(b,(9.5,14.5,19.),3.9);dragon(b,(0,6.6,1.25),1.12)
    P=[pal(n,x,y,tn,D(lx=-.42,rx=.42,ly=-.12,ry=-.12,lz=.62,rz=.62,bend=12,hp=-6,lay=-.36,laz=.10,ray=.34,raz=.16,rap=-40),f,('open','open'),z=.22*max(0,y),seed=i) for i,(n,x,y,tn,f) in enumerate((('chef',-1.55,.9,-8,'shock'),('kit',1.35,1.3,10,'shout'),('pip',.25,-.1,4,'shock'),('nurse',-2.7,2.6,-12,'shock'),('omari',2.75,2.7,12,'shout'),('nan',-.45,3.0,-4,'shock')))]
    return shoot('nfest',P,b,((-.55,-3.7,.62),(.05,3.0,2.10),25,-5),pre=dust([(A(x,5.3,1.2),8,-.6,.75,(.8,.6,.2),(f*2.,-2.,1.2),.6,2.4,i,2.) for i,(x,f) in enumerate(((-2.2,-1),(2.2,1)))]),box=(0,5,12))
@m(15)
def m15():   # so he runs at it
    b=Blk();fest(b,(10.5,15.5),3.9);dragon(b,(.75,7.2,1.42),1.12);a=inku(1.02,(-.45,.55,.16),62,D(RUN,lx=-.34,ly=.36,lz=-.10,rx=.34,ry=-.40,rz=.16,lax=-.10,lay=-.42,laz=.34,lap=-20,rax=.10,ray=.40,raz=.20,rap=-60,bend=20,hp=-20,ht=40),'bored',2);[lathe(b,(x,y,.22*max(0,y)),[(.24,0),(.29,.25),(.29,.62),(.24,.85)],WD1,12) for x,y in((-2.6,1.6),(2.9,2.4))]
    w=pal('wren',2.25,.6,-150,D(lx=-.2,rx=.2,ly=-.3,ry=-.3,lz=.5,rz=.5),'shock',('open','open'),z=.08)
    return shoot('nfest',[a,w],b,((-1.55,-2.35,.50),(.42,2.6,1.95),23,5),pre=dust([(A(x,6.3,1.4),8,-.6,.7,(.8,.6,.2),(f*2.,-2.,1.2),.6,2.4,i,2.) for i,(x,f) in enumerate(((-1.8,-1),(2.6,1)))]),box=(0,5,12))
@m(16)
def m16():   # lanterns fall like eggs
    b=Blk();fest(b);a=inku(1.02,(-.1,.6,1.05),-84,D(lx=-.56,rx=.50,ly=-.10,ry=-.20,lz=.62,rz=.40,lean=10,lax=-.34,lay=-.06,laz=.28,rax=.30,ray=.12,raz=.12,lap=-30,rap=-20,ht=-10,hp=-4),'bored',2,('open','open'));a.at(.4)
    for h,n in((a.hand['l'],3),(a.hand['r'],2)):[lantern(b,(h[0],h[1],h[2]+.24+.37*i),1.05,LGT if i%2 else LG2) for i in range(n)]
    r=np.random.default_rng(4);[lantern(b,(x,y,z),1.1,LGT if i%2 else LG2) for i,(x,y,z) in enumerate(((-1.55,.9,2.9),(1.45,1.3,2.55),(1.9,.5,1.35),(-2.1,1.8,1.7),(.85,1.7,3.3)))]
    P=[pal('nico',-1.55,-.1,44.0,D(lx=-.34,rx=.34,lz=.66,rz=.66,ly=-.1,ry=-.1,hp=-14),'laugh',('open','open')),pal('pip',1.5,.0,-40.0,D(lx=-.2,rx=.2,ly=-.3,ry=-.3,lz=.5,rz=.5,hp=-12),'shock',('open','open'))];lathe(b,(-.1,.6,0),[(.26,0),(.32,.3),(.32,.75),(.27,1.0)],WD1,14)
    return shoot('nfest',[a]+P,b,((-.5,-3.7,.80),(.0,.8,1.72),26,3),[(-.6,.3,2.4,3.4,'FFB04A'),(.6,.3,2.2,3.4,'FFB04A')],box=(0,3,10))
@m(17)
def m17():   # onions taught him this: shut your eyes and listen for the rope
    b=Blk();fest(b);a=inku(1.02,(-.25,.3,0),-66,D(lx=-.30,rx=.30,ly=-.34,ry=-.30,lz=.34,rz=.24,tw=-16,ht=-12,hp=8),'closed' if 1 else 'calm',2);P=[A(3.2,-.6,.3),A(1.6,-.25,1.02),A(.55,-.05,1.22),A(-.9,.6,2.0),A(-3.2,2.0,3.4)];Q=spl(P,8)
    for i,(p,q) in enumerate(zip(Q,Q[1:])):rod(b,p,q,.045,WD3 if i%2 else ('8E6238',-.2),7)
    return shoot('nfest',[a],b,((-.95,-1.75,1.32),(-.02,.35,1.42),30,-4),pre=dust([(A(x,y,z),7,-1.2,.75,(.7,.5,.4),(.6,0,.5),.8,3.6,i,1.2) for i,(x,y,z) in enumerate(((-1.9,2.2,.9),(1.7,2.0,1.1),(.2,3.0,1.6),(-.9,2.6,2.0),(2.3,1.2,.3)))]),box=(0,3,10))
@m(18)
def m18():   # Last Resort, out for the first time in forty years
    b=Blk();fest(b,(9.5,14.5,19.),3.9);dragon(b,(0,4.9,.95),1.12,cut=(1.05,.10,12));n=nana(0,.9,184,D(lx=-.44,ly=-.20,lz=.06,rx=-.20,ry=-.36,rz=.04,hz=-.06,lax=-.2,rax=.2,bend=10,tw=6),'stern',('fist','fist'),z=.2);h=(handof(n,'l')+handof(n,'r'))/2;rod(b,h+A(-.26,-.03,.02),h+A(-.02,.07,-.06),.022,IN1);b.box(tuple(h+A(0,.08,-.06)),(.018,.05,.07),('B99A63',-.2));b.add([[h+A(-.04,.06,-.10),h+A(-.02,.10,-.10),h+A(1.28,.42,-.42),h+A(1.27,.40,-.42),h+A(-.04,.06,-.02),h+A(-.02,.10,-.02),h+A(1.36,.42,-.36),h+A(1.35,.40,-.36)]],('F7F2FF',2.))
    a=inku(1.02,(-1.2,-.35,0),58,D(lx=-.3,rx=.3,ly=-.1,ry=-.1,lz=.1,rz=.1,hz=-.03),'calm',2);r=np.random.default_rng(2)
    for i in range(46):t=r.uniform(-1,1);b.box((t*2.6,2.5+r.uniform(0,2.5),1.2+3.4*r.random()),(r.uniform(.03,.10),r.uniform(.02,.07),.012),[('E8B24A',-.2),PAP,('B4472F',-.2)][i%3],yaw=r.uniform(0,180),shx=.03)
    return shoot('nfest',[n,a],b,((.70,-2.75,.52),(-.08,2.6,1.95),24,3),pre=dust([(A(f*3.1,3.6,.6),7,-.5,.7,(.7,.9,.3),(f*3.,-1.5,1.6),.6,2.6,i,2.) for i,f in enumerate((-1,1))]),box=(0,4,11))
@m(19)
def m19():   # the roof, two bowls, the moon
    b=Blk()
    for i in range(16):
        for j in range(30):z=1.9-.235*i;y=.9-.42*i;b.box((-7.2+.49*j+.12*(i%2),y,z),(.235,.25,.035),('4A4470',-.2) if (i+j)%3 else ('3E3A62',-.2),shy=.0)
    b.box((0,1.05,2.0),(7.6,.16,.13),('5A5480',-.2));r=np.random.default_rng(12)
    for i in range(46):x=r.uniform(-26,26);y=r.uniform(9,40);h=r.uniform(1.2,4.2)-2.2;w=r.uniform(1.2,2.2);b.box((x,y,h/2-3),(w,w,h/2+3),('2E2C56',-.2));b.box((x,y,h+.3),(w*1.25,w*1.25,.32),('24224A',-.2),tap=.35);[b.box((x+q*w*.45,y-w-.03,h-.7),(.16,.03,.20),('FFCE7A',1.)) for q in(-1,0,1) if r.random()<.6]
    a=inku(1.02,(-.62,.86,2.02),-74,D(SIT,hz=-.44,bend=10,hp=-4,ht=-26,lx=-.12,rx=.14,ly=-.34,ry=-.34,lz=-.10,rz=-.10,lap=0,rap=0,lax=-.10,rax=.12,lay=-.46,ray=-.46,laz=-.0,raz=-.0),'smile' if 0 else 'calm',2,z=.52);a.at(.4);h=(a.hand['l']+a.hand['r'])/2;bowl(b,(h[0],h[1]-.05,h[2]+.02),.95)
    n=nana(.42,.62,-20,D(hz=-.10,lx=-.10,ly=-.34,lz=.06,rx=.12,ry=-.34,rz=.06,lay=-.30,ray=-.30,hp=-4,ht=-14),'smile',('fist','fist'),z=1.72);p=(handof(n,'l')+handof(n,'r'))/2;bowl(b,(p[0],p[1]-.05,p[2]+.02),.85,1,TEA)
    return shoot('nnite',[a,n],b,((-.10,-2.05,2.55),(-.06,1.2,2.86),25,0),[(-.1,-.6,3.1,2.6,'6A78C8')],box=(0,0,7))
@m(20)
def m20():   # not one drop.   and then the door slides open
    b=shop(Blk(),door=1,lamps=((-2.2,.2,2.35),(.6,.6,2.5)));R_=Ronin();H_=A(4.22,1.70,1.02);d=nrm(A(.10,.02,1.));ronin.stand(R_,(3.62,1.95,0),-34,blade(H_,d),head=(12,0,-6),body=(12,0,0),ra=(tuple(H_),(1,.3,-.6),ronin.grip2(-d,(0,1,.01))),lua=(4,14,0),lfa=(-20,0,0));SW=R_.meshes()
    b.box((.55,.25,.40),(.52,.36,.035),WD3);[rod(b,(.55+x*.44,.25+y*.28,.38),(.55+x*.47,.25+y*.30,0),.03,WD1) for x in(-1,1) for y in(-1,1)];bowl(b,(.55,.20,.435),1.5);a=inku(1.02,(-.25,.45,0),20,D(lx=-.24,rx=.26,ly=-.30,ry=-.34,lz=.02,rz=.06,hp=-6),'calm',8);n=nana(1.55,.85,126,D(lx=-.2,rx=.2,ly=-.1,ry=-.1,hp=-16),'shock',('relax','relax'))
    b.done();M=b.mesh();f=cam2([a,n],lambda t:[M]+SW,lambda t:((-1.15,-2.35,.72),(1.75,1.35,1.42),25,-4),(0,0,8),wn='W_nshop',hk=0.,lights=lambda t:LAMPS[:2]+[(3.0,1.2,1.9,2.8,'FFC070')]);t=.4;[q.at(t) for q in(a,n)];return (grade(f.frame(t))[...,::-1]*255).astype(np.uint8)
import rig;FACES_=rig.FACES;import people as _pp;HF_=_pp.HFACES
if __name__=='__main__':
    import traceback
    for k in map(int,sys.argv[4:]):
        try:cv2.imwrite(f'{OUT}/m{k:02d}.jpg',SHOTS[k](),[1,95])
        except Exception:print('ERR',k,traceback.format_exc()[-900:],flush=True)
