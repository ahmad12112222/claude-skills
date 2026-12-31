"""WHAT IF YOUR DAD WAS SECRETLY TRAINING YOU TO BE A NINJA.  one picture a minute.  dad21.py OUT SCALE 1 m m m"""
import inkworld as _iw
_iw.DF_=_iw.DF_.replace('li=vec3(.97,.80,.58),l2_=vec3(.86,.62,.43),mi=vec3(.60,.37,.31),da=vec3(.27,.17,.28)','li=vec3(.99,.96,.95),l2_=vec3(.86,.84,.93),mi=vec3(.60,.58,.78),da=vec3(.36,.33,.56)')
from nana import *
from folk import _v
import hunters
import nana as NN
folk.PEOPLE['dad']=_v('cabbie',hair='curls',hr=('3A3048','1C1628'),b=D(H=.53,Lt=.44,Ls=.42,belly=.03),top=('A8875C','664A3C'),tr=('5A5468','2E2A40'),shoe=[('6A4A34','3A2622'),('2A2040','151024')])
folk.PEOPLE['mum']=_v('mara',hair='pony',hr=('5A2E4A','2E1430'),chest='cardi',top=('B0587E','6A2E54'),c=D(c3='F6E9D2',c4='F0A63C'),tr=('3E4676','1C1F42'),shoe=[('8A4A4A','4A2434'),('2A2040','151024')])
folk.PEOPLE['teach']=_v('lena')
import simple;simple.install()
import city3 as _c3
live._CF=live._CF.replace("bool bl=glow<=0.","bool bl=false&&glow<=0.")   # this film is clean: no hatching, no cracks
_c3.EF=_c3.EF.replace("-.5)*5.2+","-.5)*.9+").replace("-.5)*2.4;","-.5)*.0;").replace("float W=w*(.55+1.9*pow(vn(fp*.017+bo*9.),1.4)+.5*(vn(fp*.21)-.5));","float W=w*1.55;").replace("e2*=smoothstep(.20,.34,vn(fp*vec2(.060,.045)+bo*5.));","e2*=.92;");hunters.HAT.pop('suit',None)
_pal0=pal
def pal(n,x,y,turn=0,K=None,f='calm',G=('relax','relax'),z=0.,seed=1):return _pal0(n,x,y,turn,simple.poses(n,K) if n in simple.W else K,f,G,z,seed)
import people as _pq;_pq.HFACES['closed_']=dict(lid=1.,mc=.4)
S2={}
def m(n):
    def d(f):S2[n]=f;return f
    return d
SNO,SN2,WAL,WA2,SOF,SO2,TIE,BUB,CAR,ROA=[Hn(q) for q in('F2F2FB','D8DAF0','9CB0B4','7E949C','D9A23C','A8742C','E2263C','DCEBF4','5A8ABF','8A8494')]
place('dhome',('C8D8F0','9AB0DC','5A6AA8'),('FFFFFF',.6),(-.42,-.72,.56),(.46,.38,.54),(1.12,1.02,.90),(20,90,.4,'C8C0D8'),('8A5E40',-.2))
place('dday',('E4F0FF','9CC4F0','4A78C4'),('FFFFFF',.95),(-.58,-.55,.60),(.46,.44,.70),(1.12,1.06,.94),(20,100,.55,'D4E2F4'),('8FA86A',-.2))
place('drain',('B8C0D8','7C88AC','4A5480'),('D8DCEC',.95),(-.42,-.66,.62),(.44,.44,.66),(.98,.98,1.04),(14,70,.65,'A8B0CC'),('7A7E94',-.2))
place('dsnow',('FFD2A0','E88A6A','4A3470'),('FFE4C4',.95),(-.70,-.52,.42),(.42,.38,.70),(1.14,1.02,.90),(26,130,.66,'E8AFA0'),('E6E8F6',-.2),fig=((1.08,.99,.90),(.60,.52,.78)))
def dad(x,y,turn=0,K=None,f='calm',G=('relax','relax'),z=0.,tie=1):
    a=pal('dad',x,y,turn,K,f,G,z,7);a.tz=(x,y,z,turn);return a
def tie_(b,a,k=1.):   # his red tie, worked out from where his neck and hips are
    F=a.at(.4);n=np.asarray(a.B.at['neck'],float);h=np.asarray(a.B.at['head'][1],float);t=math.radians(a.tz[3]);f=A(math.sin(t),-math.cos(t),0);r=A(math.cos(t),math.sin(t),0);d=nrm(n-A(0,0,1.)*0+A(0,0,0)-n+A(0,0,-1.));p=n+f*.112+A(0,0,-.055);g=b.new()
    def q(w0,w1,z0,z1,o0,o1):b.add([[p-r*w0+A(0,0,z0)+f*o0,p+r*w0+A(0,0,z0)+f*o0,p+r*w0+A(0,0,z0)+f*(o0-.012),p-r*w0+A(0,0,z0)+f*(o0-.012),p-r*w1+A(0,0,z1)+f*o1,p+r*w1+A(0,0,z1)+f*o1,p+r*w1+A(0,0,z1)+f*(o1-.012),p-r*w1+A(0,0,z1)+f*(o1-.012)]],(TIE[0],-.1),g)
    q(.018,.023,-.030,.0,.020,.0);q(.030,.014,-.21,-.030,.040,.020);q(.002,.030,-.245,-.21,.040,.040)
def mumm(x,y,turn=0,K=None,f='calm',G=('relax','relax')):return pal('mum',x,y,turn,K,f,G,0.,9)
def boy_(age,p,turn,K,f='bored',G=('fist','fist'),fit=0,**k):return inku(age,p,turn,K,f,fit,G,**k)
SITD=D(hz=-.40)
def sofa(b,x,y,s=1.,w=1.05):   # round arms, fat cushions, buttons
    c,c2=flat('5C78C8'),flat('7E98E0');b.box((x,y+.34,.62),(w,.15,.36),c,tap=.96);b.box((x,y,.22),(w,.44,.15),c);[b.box((x+q*w*.5,y-.05,.43),(w*.47,.38,.085),c2,tap=.96) for q in(-1,1)];[b.box((x+q*w*.5,y+.16,.74),(w*.45,.08,.20),c2,tap=.94) for q in(-1,1)]
    for q in(-1,1):b.box((x+q*(w+.13),y,.36),(.14,.47,.26),c);prism(b,arc(x+q*(w+.13),.62,.185,0,2*PI*(1-1/22),22),y-.50,y+.45,c);[lathe(b,(x+q*w*.95,y+e*.32,0),[(.035,0),(.05,.08)],flat('8A5A3E'),8) for e in(-1,1)]
def frame(b,x,z,w,h,col,y=3.07):b.box((x,y,z),(w,.02,h),WD3);b.box((x,y-.02,z),(w*.84,.012,h*.80),col)
def lampst(b,x,y,h=1.72,on=1):lathe(b,(x,y,0),[(.20,0),(.03,.05),(.025,h-.30)],WD2,10);lathe(b,(x,y,h-.32),[(.27,0),(.15,.34)],('FFD98A',2.) if on else PAP,12)
def lounge(b,wall=None,tv=1,win=1,hall=0):   # the front room: warm, tidy, a bit old-fashioned
    b.box((0,3.2,3.),(7.2,.10,3.),flat('F7C9A0'));b.box((6.1,0,3.),(.10,3.2,3.),flat('F7C9A0'));b.box((0,3.07,.50),(7.2,.05,.50),flat('F6EFE4'));b.box((0,3.02,1.02),(7.2,.05,.045),flat('FFFFFF'));b.box((0,3.02,.08),(7.2,.05,.08),flat('FFFFFF'));b.box((5.98,0,.50),(.05,3.2,.50),flat('F6EFE4'))
    b.box((0,0,.004),(7.2,3.2,.010),flat('C98A5A'));[b.box((0,-2.6+.75*i,.012),(7.2,.008,.004),flat('A86C44')) for i in range(8)]
    if win:
        prism(b,[(-3.1+.95,1.20)]+arc(-3.1,1.95,.95)+[(-3.1-.95,1.20)],2.98,3.10,flat('FFFFFF'));prism(b,[(-3.1+.85,1.28)]+arc(-3.1,1.95,.85)+[(-3.1-.85,1.28)],2.95,3.10,('CFE9FA',.55));b.box((-3.1,2.93,2.02),(.025,.015,.78),flat('FFFFFF'));b.box((-3.1,2.93,1.95),(.85,.015,.025),flat('FFFFFF'));b.box((-3.1,2.88,1.16),(1.08,.16,.05),flat('FFFFFF'));rod(b,(-4.45,2.86,3.0),(-1.75,2.86,3.0),.030,flat('B9764A'),8)
        for q in(-1,1):[lathe(b,(-3.1+q*(1.02+.13*k),2.86,.30),[(.085,0),(.075,2.68)],flat('4FA3A0'),12) for k in range(3)]
    for x,z,k,c,e in((-.95,2.10,'sq','F2C14E',.24),(-.30,2.38,'ro','F0708A',.18),(.30,2.02,'ar','6FB6E0',.22),(.98,2.30,'sq','7AC09A',.17)):
        F_=lambda q:(arc(x,z,e+q,0,2*PI*(1-1/26),26) if k=='ro' else [(x+e+q,z-e*1.2-q)]+arc(x,z+e*.2,e+q)+[(x-e-q,z-e*1.2-q)] if k=='ar' else [(x-e-q,z-e*1.2-q),(x+e+q,z-e*1.2-q),(x+e+q,z+e*1.2+q),(x-e-q,z+e*1.2+q)]);prism(b,F_(.045),3.03,3.12,flat('FFFFFF'));prism(b,F_(0),3.0,3.10,flat(c))
    if tv:b.box((3.35,2.75,.30),(.80,.28,.26),flat('8A5A3E'));[b.box((3.35+q*.40,2.46,.30),(.36,.015,.18),flat('B9764A')) for q in(-1,1)];b.box((3.35,2.75,1.02),(.64,.12,.42),flat('E8604C'));b.box((3.35,2.62,1.05),(.52,.015,.32),('BFE4FF',1.3))
    lathe(b,(4.75,2.5,0),[(.20,0),(.28,.42),(.30,.44)],flat('FFFFFF'),20)
    for i in range(9):a=i*2.4;q=.32+.06*(i%3);rod(b,(4.75,2.5,.4),(4.75+q*math.cos(a),2.5+.6*q*math.sin(a),1.0+.09*i),.035,flat('4A9A5A'),6);lathe(b,(4.75+q*math.cos(a),2.5+.6*q*math.sin(a),.92+.09*i),[(.03,0),(.13,.12),(.10,.28),(.01,.40)],flat('5AB06A' if i%2 else '7CC07A'),10,sq=.5)
    for R,c in((2.05,'4FA3A0'),(1.80,'F6EFE4'),(1.58,'E8806A')):lathe(b,(.0,.9,.012),[(R,0),(R,.006+.004*(2.1-R)*4),(.01,.007+.004*(2.1-R)*4)],flat(c),56,sq=.60)
    return b
HL=[(-2.6,1.9,1.9,2.6,'8A6A4A')]
def bubble(b,x0,x1,y0,y1,s=.13):   # bubble wrap, a whole hallway of it
    b.box(((x0+x1)/2,(y0+y1)/2,.022),((x1-x0)/2,(y1-y0)/2,.012),BUB);g=b.new();j=0;y=y0+s/2
    while y<y1:
        x=x0+s/2+(j%2)*s/2
        while x<x1:b.ring((x,y,0),6,s*.40,s*.16,.032,.075,('F4FAFF',-.2),ri=.0);x+=s
        y+=s*.88;j+=1
def prism(b,P,y0,y1,col,g=None):   # any rounded or pointed shape, cut out and given depth
    g=b.new() if g is None else g;P=[tuple(p) for p in P];cx=sum(p[0] for p in P)/len(P);cz=sum(p[1] for p in P)/len(P);n=len(P)
    b.add([[(cx,y0,cz),(P[i][0],y0,P[i][1]),(P[(i+1)%n][0],y0,P[(i+1)%n][1]),(cx,y0,cz),(cx,y1,cz),(P[i][0],y1,P[i][1]),(P[(i+1)%n][0],y1,P[(i+1)%n][1]),(cx,y1,cz)] for i in range(n)],col,g)
arc=lambda x,z,r,a0=0.,a1=PI,n=14,k=1.:[(x+r*math.cos(a),z+r*k*math.sin(a)) for a in np.linspace(a0,a1,n)]
flat=lambda c:(c,-.1)
GL,GLN=('CFE6F6',.35),('FFD27A',1.)
def win(b,x,y,z,w,h,kind='sq',fr=None,lit=0,bars=1,box=None):   # one window: a frame, a pane, a bar
    fr=fr or flat('FFFFFF');g=GLN if lit else GL
    if kind=='sq':A1=[(x-w,z-h),(x+w,z-h),(x+w,z+h),(x-w,z+h)];f=lambda q:[(x-w-q,z-h-q),(x+w+q,z-h-q),(x+w+q,z+h+q),(x-w-q,z+h+q)]
    elif kind=='ro':f=lambda q:arc(x,z,w+q,0,2*PI*(1-1/26),26)
    else:f=lambda q:[(x+w+q,z-h-q)]+arc(x,z+h-w,w+q)+[(x-w-q,z-h-q)]
    prism(b,f(.07),y-.07,y+.02,fr);prism(b,f(0),y-.09,y,g)
    if bars and kind!='sq':b.box((x,y-.10,z),(.022,.012,h if kind=='ar' else w),fr)
    if bars and kind=='sq':b.box((x,y-.10,z),(.022,.012,h),fr);b.box((x,y-.10,z),(w,.012,.022),fr) if bars>1 else None
    if kind=='ro' and bars:b.box((x,y-.10,z),(w,.012,.022),fr)
    if box:b.box((x,y-.20,z-h-.13),(w+.08,.13,.08),flat('A8643E'));[lathe(b,(x+q*(w+.0),y-.20,z-h-.06),[(.05,0),(.095,.06),(.07,.13),(.01,.16)],flat(box if k%2 else '5AA060'),8) for k,q in enumerate((-.85,-.42,0,.42,.85))]
def door(b,x,y,w,h,col,ar=0,step=1):
    f=lambda q:([(x+w+q,0)]+arc(x,h-w,w+q)+[(x-w-q,0)]) if ar else [(x-w-q,0),(x+w+q,0),(x+w+q,h+q),(x-w-q,h+q)]
    prism(b,f(.07),y-.07,y+.02,flat('FFFFFF'));prism(b,f(0),y-.10,y,flat(col));prism(b,arc(x+w*.62,h*.48,.032,0,5.8,10),y-.14,y-.09,flat('F2C14E'));prism(b,arc(x,h*.74,w*.42,0,5.9,16),y-.12,y-.09,GL)
    if step:b.box((x,y-.24,.05),(w+.16,.20,.05),flat('D9D2DA'))
def bush(b,x,y,r=.3,c='5AA060'):[lathe(b,(x+dx*r,y+dy*r,0),[(q*math.sin(a),q*.95*(1-math.cos(a))) for a in np.linspace(.3,PI-.05,9)],flat(c),14) for dx,dy,q in((-.7,.1,r*.75),(.65,.15,r*.7),(0,-.1,r))]
def tree(b,x,y,h=2.6,r=.8,c='6DB36A',fr=None):
    rod(b,(x,y,0),(x,y,h-r*.4),.085,flat('8A5A3E'),8);[lathe(b,(x+dx*r,y+dy*r,h+dz*r-q),[(q*math.sin(a),q*(1-math.cos(a))) for a in np.linspace(.04,PI-.04,26)],flat(c),40) for dx,dy,dz,q in((0,0,.35,r),(-.62,.05,-.12,r*.68),(.62,.0,-.05,r*.72))]
    if fr:[lathe(b,(x+dx*r,y-r*.95+abs(dx)*.3,h+dz*r),[(.05*math.sin(a),.05*(1-math.cos(a))) for a in np.linspace(.1,3.0,6)],flat(fr),8) for dx,dz in((-.3,.5),(.35,.2),(-.6,-.1),(.05,-.15),(.6,.45))]
def home(b,k,x,y,snow=0,lit=0):   # eight houses, no two alike.  returns half its width
    R=lambda c:flat('F4F4FC') if snow else flat(c);F=y
    if k==0:   # tall and thin, coral, with a pointed hat
        w=1.05;prism(b,[(x-w,0),(x+w,0),(x+w,4.3),(x,5.9),(x-w,4.3)],F,F+2.6,flat('F2917A'));[b.add([[(x+q*(w+.22),F-.25,4.02),(x,F-.25,5.90),(x,F+2.7,5.90),(x+q*(w+.22),F+2.7,4.02),(x+q*(w+.22),F-.25,4.20),(x,F-.25,6.12),(x,F+2.7,6.12),(x+q*(w+.22),F+2.7,4.20)]],R('6B3F5E')) for q in(-1,1)]
        door(b,x-.42,F,.34,1.75,'2F6FA8',1);win(b,x+.50,F,1.15,.27,.42,'ar',lit=lit);[win(b,x+q*.46,F,3.05,.27,.42,'ar',lit=lit,box='F2C14E' if not snow else None) for q in(-1,1)];win(b,x,F,4.55,.27,.27,'ro',lit=lit)
    if k==1:   # low cream cottage under a big round thatch
        w=1.75;b.box((x,F+1.3,1.05),(w,1.3,1.05),flat('FBEFD6'));prism(b,arc(x,1.95,w+.30,0,PI,20,.86),F-.35,F+2.8,R('E0A94E'));prism(b,arc(x,1.95,.62,0,PI,14,1.),F-.55,F+.4,flat('FBEFD6'));win(b,x,F-.56,2.20,.24,.24,'ro',lit=lit)
        door(b,x,F,.38,1.62,'4A9A6A',1);[win(b,x+q*1.10,F,1.10,.33,.36,'sq',lit=lit,box='F0708A' if not snow else None) for q in(-1,1)];b.box((x+1.15,F+1.7,3.55),(.20,.20,.55),flat('C86A50'));b.box((x+1.15,F+1.7,4.12),(.26,.26,.06),R('8A4A3E'))
    if k==2:   # teal house with a round tower
        w=1.65;b.box((x+.45,F+1.4,1.75),(1.20,1.4,1.75),flat('63B3AE'));b.add([[(x-.85,F-.2,3.45),(x+1.85,F-.2,3.45),(x+1.85,F+2.9,3.45),(x-.85,F+2.9,3.45),(x-.45,F+1.2,4.75),(x+1.45,F+1.2,4.75),(x+1.45,F+1.5,4.75),(x-.45,F+1.5,4.75)]],R('3A5A78'))
        lathe(b,(x-.85,F+.55,0),[(.80,0),(.80,4.3)],flat('F6E7C8'),28);lathe(b,(x-.85,F+.55,4.3),[(1.02,0),(.02,1.75)],R('3A5A78'),28);lathe(b,(x-.85,F+.55,6.0),[(.06,0),(.09,.10),(.02,.22)],flat('F2C14E'),10);[win(b,x-.85,F-.27,z,.23,.36,'ar',lit=lit) for z in(1.35,3.15)];door(b,x+.10,F,.36,1.72,'E8604C');win(b,x+1.05,F,1.20,.36,.42,'sq',lit=lit);[win(b,x+.10+q*.95,F,2.75,.30,.34,'sq',lit=lit) for q in(0,1)]
    if k==3:   # flat roofed, white and mint, with a garden on top
        w=1.80;b.box((x,F+1.3,1.35),(w,1.3,1.35),flat('F4F6F2'));b.box((x-.15,F+1.15,2.80),(w+.25,1.6,.11),flat('4E5A72'));b.box((x+.55,F+1.5,3.75),(1.10,1.1,.86),flat('9ED8C0'));b.box((x+.55,F+1.4,4.68),(1.28,1.35,.09),R('4E5A72'));win(b,x+.55,F+.40,3.70,.72,.42,'sq',lit=lit)
        win(b,x+.62,F,1.35,.82,.70,'sq',lit=lit,fr=flat('4E5A72'));door(b,x-1.05,F,.36,1.80,'F2B840');[lathe(b,(x-1.55+.36*i,F+.1,2.90),[(q*math.sin(a),q*(1-math.cos(a))) for a in np.linspace(.3,3.0,8)],R('5AA060'),12) for i,q in enumerate((.24,.19,.26))]
    if k==4:   # mustard barn house, plum roof with a bend in it
        w=1.60;prism(b,[(x-w,0),(x+w,0),(x+w,2.55),(x+w*.66,4.05),(x,4.75),(x-w*.66,4.05),(x-w,2.55)],F,F+2.6,flat('F2BE52'));Z=[(w+.20,2.32),(w*.70,4.16),(0,4.98)]
        for q in(-1,1):[b.add([[(x+q*a[0],F-.25,a[1]),(x+q*c[0],F-.25,c[1]),(x+q*c[0],F+2.7,c[1]),(x+q*a[0],F+2.7,a[1]),(x+q*a[0],F-.25,a[1]+.17),(x+q*c[0],F-.25,c[1]+.17),(x+q*c[0],F+2.7,c[1]+.17),(x+q*a[0],F+2.7,a[1]+.17)]],R('8A3E6A')) for a,c in zip(Z,Z[1:])]
        door(b,x,F,.40,1.72,'8A3E6A');[win(b,x+q*1.02,F,1.15,.30,.44,'sq',lit=lit) for q in(-1,1)];[win(b,x+q*.52,F,3.05,.30,.38,'ar',lit=lit) for q in(-1,1)]
    if k==5:   # a tent of a house, all roof and glass
        w=1.70;prism(b,[(x-w*.90,0),(x+w*.90,0),(x,4.75)],F+.05,F+2.4,flat('F7E3C6'));[b.add([[(x+q*(w+.15),F-.35,0),(x,F-.35,4.92),(x,F+2.6,4.92),(x+q*(w+.15),F+2.6,0),(x+q*(w+.34),F-.35,.0),(x,F-.35,5.26),(x,F+2.6,5.26),(x+q*(w+.34),F+2.6,.0)]],R('34568A')) for q in(-1,1)]
        prism(b,[(x-.62,2.35),(x+.62,2.35),(x,3.95)],F-.03,F+.06,flat('FFFFFF'));prism(b,[(x-.50,2.42),(x+.50,2.42),(x,3.72)],F-.06,F+.05,GLN if lit else GL);b.box((x,F-.18,2.12),(.98,.24,.07),flat('B9764A'));[rod(b,(x-.92+.23*i,F-.38,2.18),(x-.92+.23*i,F-.38,2.55),.022,flat('FFFFFF'),5) for i in range(9)];b.box((x,F-.38,2.57),(.98,.03,.03),flat('FFFFFF'));door(b,x+.38,F+.05,.34,1.62,'E8604C');win(b,x-.52,F+.05,1.05,.40,.52,'sq',lit=lit)
    if k==6:   # two boxes, one put down not quite straight on the other
        w=1.55;b.box((x,F+1.3,1.25),(w-.15,1.3,1.25),flat('F6F0EA'));b.box((x-.22,F+1.05,3.45),(w,1.4,1.0),flat('EE9BB4'));b.box((x-.22,F+1.05,4.52),(w+.14,1.55,.09),R('7A4A78'));win(b,x-.85,F-.35,3.45,.40,.40,'ro',lit=lit);win(b,x+.45,F-.35,3.42,.52,.44,'sq',lit=lit,box='F2C14E' if not snow else None)
        door(b,x+.70,F,.36,1.72,'5A6AC0');win(b,x-.45,F,1.25,.58,.50,'sq',lit=lit);rod(b,(x-1.62,F-.25,0),(x-1.62,F-.25,2.45),.05,flat('FFFFFF'),8)
    if k==7:   # sky blue with one great round top
        w=1.42;prism(b,[(x-w,0),(x+w,0)]+arc(x,3.0,w,0,PI,20),F,F+2.6,flat('8CC4EA'));P=arc(x,3.0,w+.16,0,PI,20);Q=arc(x,3.0,w-.01,0,PI,20);g=b.new();b.add([[(Q[i][0],F-.22,Q[i][1]),(P[i][0],F-.22,P[i][1]),(P[i+1][0],F-.22,P[i+1][1]),(Q[i+1][0],F-.22,Q[i+1][1]),(Q[i][0],F+2.7,Q[i][1]),(P[i][0],F+2.7,P[i][1]),(P[i+1][0],F+2.7,P[i+1][1]),(Q[i+1][0],F+2.7,Q[i+1][1])] for i in range(19)],R('E8604C'),g)
        door(b,x-.62,F,.36,1.70,'F6B83C',1);win(b,x+.55,F,1.15,.42,.46,'sq',lit=lit);win(b,x,F,3.05,.58,.70,'ar',lit=lit,box='F0708A' if not snow else None)
    return w
def street(b,y=4.4,seed=1,snow=0,cols=None,x0=-9,x1=9,lit=0,road=1,order=None):
    O=order or [(seed*3+i*3)%8 for i in range(12)];x=x0;i=0;W_=(1.27,2.05,1.95,2.05,1.80,2.04,1.80,1.58)
    while x<x1:
        k=O[i%len(O)];home(b,k,x+W_[k],y,snow,lit);x+=2*W_[k]+.55
        if i%2:tree(b,x-.28,y-.35,2.1+.3*(i%3),.62,'F4F4FC' if snow else ('6DB36A','8CC46A','5AA878')[i%3],None if snow else ('F0708A' if i%4==1 else None))
        else:bush(b,x-.28,y-.30,.34,'F4F4FC' if snow else '6DB36A')
        i+=1
    if road:b.box((0,y-1.05,.03),(12,1.0,.05),flat('E6DED8'));b.box((0,y-2.12,.04),(12,.08,.08),flat('FFFFFF'));b.box((0,y-5.3,.004),(12,3.1,.010),flat('8E8CA6'));[b.box((-9+2.2*i,y-4.4,.016),(.55,.06,.006),flat('F6F0E4')) for i in range(9)]
def snowt(b,mount=1):   # the square, the bell, and far too much snow above it
    street(b,7.0,2,1,lit=1,road=0,x0=-13.4,x1=-3.0,order=[3,7,1,0]);street(b,7.0,4,1,lit=1,road=0,x0=2.0,x1=10.,order=[4,2,5,6])
    X,Y=.0,8.2;b.box((X,Y,2.6),(1.15,1.15,2.6),('B8AEB8',-.2));b.box((X,Y,5.3),(1.35,1.35,.14),SNO);[b.box((X+p*.95,Y+q*.95,6.1),(.16,.16,.75),('B8AEB8',-.2)) for p in(-1,1) for q in(-1,1)];b.box((X,Y,6.95),(1.3,1.3,.14),('B8AEB8',-.2));b.ring((X,Y,0),4,2.1,.05,7.08,9.0,SNO,a0=PI/4,ri=.1)
    lathe(b,(X,Y-.2,5.62),[(.52,0),(.44,.12),(.36,.62),(.16,.86),(.06,.96)],('E8B24A',-.2),14);rod(b,(X,Y-.2,5.85),(X,Y-.2,5.50),.07,INKC);b.ring((X,Y-1.18,3.9),4,.0,.0,0,.01,PAP)
    g=b.new();[b.add([[(X,Y-1.18,3.9),(X+.62*math.cos(a),Y-1.18,3.9+.62*math.sin(a)),(X+.62*math.cos(a+.45),Y-1.18,3.9+.62*math.sin(a+.45)),(X,Y-1.18,3.9),(X,Y-1.14,3.9),(X+.62*math.cos(a),Y-1.14,3.9+.62*math.sin(a)),(X+.62*math.cos(a+.45),Y-1.14,3.9+.62*math.sin(a+.45)),(X,Y-1.14,3.9)]],PAP,g) for a in np.arange(0,6.28,.449)];rod(b,(X,Y-1.2,3.9),(X+.03,Y-1.2,3.42),.035,INKC);rod(b,(X,Y-1.2,3.9),(X-.05,Y-1.2,4.42),.025,INKC)
    if mount:
        r=np.random.default_rng(6)
        for i in range(17):   # one long lip of snow, leaning out over the roofs
            x=-13+1.65*i;h=10.6+1.5*math.sin(i*.9)+r.uniform(-.4,.4);y=14.5+r.uniform(-.4,.4);b.add([[(x-.95,y,-1),(x+.95,y,-1),(x+.95,y+9,-1),(x-.95,y+9,-1),(x-.95,y-1.2,h*.72),(x+.95,y-1.2,h*.72),(x+.95,y+9,h*.9),(x-.95,y+9,h*.9)]],('A8A6C6',-.2) if i%2 else ('9896BA',-.2));b.add([[(x-1.0,y-3.4,h*.74),(x+1.0,y-3.4,h*.74),(x+1.0,y+9,h*.86),(x-1.0,y+9,h*.86),(x-1.0,y-2.6,h),(x+1.0,y-2.6,h+r.uniform(-.2,.2)),(x+1.0,y+9,h+2.6),(x-1.0,y+9,h+2.6)]],SNO)
def sheet_snow(b,r_,n=60,x=5.,y0=-3.,y1=6.):   # soft drifts, not broken plates
    r=np.random.default_rng(r_);b.box((0,2,-.03),(40,40,.045),flat('F1F2FC'))
    for i in range(9):R=r.uniform(.8,1.9);lathe(b,(r.uniform(-x,x),r.uniform(1.6,y1),-.02),[(R*math.cos(a),R*.13*math.sin(a)) for a in np.linspace(0,PI/2-.02,7)],flat('F8F8FF'),36,sq=.5)
def snowman(b,x,y,s=1.,tie=0,f=(0,-1)):
    for z,R in((.36,.44),(.98,.32),(1.46,.23)):lathe(b,(x,y,z*s),[(R*s*math.sin(t),-R*s*.92*math.cos(t)) for t in np.linspace(.06,PI-.06,18)],('F2F2FB',-.1),36)
    [b.box((x+q*.085*s,y-.205*s,1.52*s),(.022*s,.03*s,.026*s),INKC) for q in(-1,1)];rod(b,(x,y-.20*s,1.45*s),(x+.03,y-.44*s,1.42*s),.028*s,('F08A2E',-.2));[b.box((x+.055*s*q,y-.205*s,(1.355-.012*abs(q)*-1)*s),(.014*s,.02*s,.012*s),INKC) for q in(-2,-1,0,1,2)];[rod(b,(x+q*.28*s,y,1.05*s),(x+q*.72*s,y-.08,1.32*s),.018*s,WD2) for q in(-1,1)]
    if tie:g=b.new();[b.add([[(x-w0*s,y-o0*s,z0*s),(x+w0*s,y-o0*s,z0*s),(x+w0*s,y-(o0-.02)*s,z0*s),(x-w0*s,y-(o0-.02)*s,z0*s),(x-w1*s,y-o1*s,z1*s),(x+w1*s,y-o1*s,z1*s),(x+w1*s,y-(o1-.02)*s,z1*s),(x-w1*s,y-(o1-.02)*s,z1*s)]],(TIE[0],-.1),g) for w0,w1,z0,z1,o0,o1 in((.035,.045,1.18,1.24,.28,.26),(.062,.030,.86,1.18,.36,.30),(.004,.062,.78,.86,.38,.36))]
def dogp(b,x,y,s=1.,hat=0,sleep=1,c=('9A6A44',-.2),c2=('6A4430',-.2),turn=1):   # Duke, the loudest dog in the street
    q=turn;u=0 if sleep else .20*s;e_=lambda cx,cy,cz,rx,ry,rz,col:lathe(b,(cx,cy,cz),[(rx*math.sin(t),-rz*math.cos(t)) for t in np.linspace(.05,PI-.05,24)],flat(col[0]),32,sq=ry/rx)
    e_(x,y,.21*s,.44*s,.25*s,.21*s,c);e_(x-q*.28*s,y-.02,.20*s,.24*s,.26*s,.20*s,c);hx,hz=x+q*.52*s,.27*s+u
    if u:e_(x+q*.36*s,y,.36*s,.17*s,.17*s,.20*s,c)
    e_(hx,y-.06,hz,.20*s,.185*s,.18*s,c);e_(hx+q*.17*s,y-.07,hz-.05*s,.125*s,.115*s,.085*s,PAP);e_(hx+q*.275*s,y-.08,hz-.005,.040*s,.050*s,.035*s,INKC);[e_(hx-q*.07*s,y-.06+e*.175*s,hz-.03*s,.075*s,.045*s,.135*s,c2) for e in(-1,1)]
    b.box((hx+q*.075*s,y-.235*s,hz+.045*s),(.036*s,.012,.007) if sleep else (.018*s,.014,.030*s),INKC);[e_(x+q*e*s,y-.23*s,.055*s,.13*s,.065*s,.055*s,c2) for e in(.34,-.22)];rod(b,(x-q*.44*s,y,.20*s),(x-q*.70*s,y-.12,.12*s),.040*s,c2)
    if hat:lathe(b,(hx,y-.06,hz+.155*s),[(.095*s,0),(.006,.27*s)],[PNK],10);ballm(b,(hx,y-.06,hz+.44*s),.035*s,YOL)
    return
    b.box((x,y,.20*s),(.42*s,.22*s,.17*s),c,tap=.86);b.box((x+q*.50*s,y-.05,.20*s+(0 if sleep else .22*s)),(.18*s,.17*s,.15*s),c,tap=.9);b.box((x+q*.70*s,y-.06,.15*s+(0 if sleep else .22*s)),(.10*s,.10*s,.08*s),PAP);b.box((x+q*.80*s,y-.06,.20*s+(0 if sleep else .22*s)),(.025*s,.05*s,.03*s),INKC);[b.box((x+q*.44*s,y-.05+e*.17*s,.24*s+(0 if sleep else .22*s)),(.09*s,.03*s,.13*s),c2) for e in(-1,1)];b.box((x+q*.60*s,y-.225*s,.24*s+(0 if sleep else .22*s)),(.045*s,.01,.008 if sleep else .03*s),INKC);[b.box((x+q*e*s,y-.18*s,.05*s),(.13*s,.06*s,.05*s),c2) for e in(.30,-.28)];rod(b,(x-q*.40*s,y,.22*s),(x-q*.66*s,y-.10,.10*s),.045*s,c2)
    if hat:lathe(b,(x+q*.48*s,y-.05,.36*s+(0 if sleep else .22*s)),[(.095*s,0),(.006,.27*s)],[PNK],10);ballm(b,(x+q*.48*s,y-.05,.65*s),.035*s,YOL)
def shoot2(pl,acts,b,c,**k):return shoot(pl,acts,b,c,**k)
# ================================================================== the film
@m(0)
def d0():   # a whole room of people, and nobody has noticed the lamp
    b=lounge(Blk());sofa(b,-1.9,2.4);b.box((.25,.75,.42),(.44,.30,.035),PAP);[rod(b,(.25+x*.38,.75+y*.24,.42),(.25+x*.42,.75+y*.26,0),.022,PAP) for x in(-1,1) for y in(-1,1)];[b.box((.25+x,.75+y,.60),(w,h,.16),('F4F0F8',-.2)) for x,y,w,h in((0,-.29,.44,.02),(0,.29,.44,.02),(-.43,0,.02,.30),(.43,0,.02,.30))];b.box((.25,.75,.52),(.40,.26,.06),TEA)
    a=boy_(.52,(.25,.78,.58),-52,dict(SIT,lx=-.34,rx=.34,ly=-.10,ry=-.10,lz=.34,rz=.34,ht=0,hp=-14,lay=-.10,ray=-.10,laz=.10,raz=.10),'calm',('open','open'),z=.93*.52-.14);d=dad(2.0,1.95,-20,D(lx=-.07,rx=.07,ly=.0,ry=.0,lz=-.02,rz=-.02),'calm',('relax','relax'));h=np.asarray((d.at(.4),d.B.at['head'][1])[1],float);lathe(b,(h[0],h[1]-.02,h[2]+.17),[(.33,-.10),(.18,.30)],('FFD98A',2.),14);tie_(b,d)
    P=[mumm(-.34,1.75,14,D(lx=-.16,rx=.18,ly=-.34,ry=-.34,lz=.34,rz=.34),'laugh',('open','open')),pal('nan',1.15,1.75,-14,D(lx=-.14,rx=.14,ly=-.36,ry=-.36,lz=.30,rz=.30,hp=10),'smile'),pal('biglen',-2.0,1.5,30,D(rx=.2,ry=-.34,rz=.30),'laugh'),pal('pip',-.72,.30,48,D(hp=10),'smile')]
    return shoot2('dhome',[a,d]+P,b,((-.10,-2.7,1.28),(.30,1.1,1.02),27,-3),lights=[(2.0,1.4,1.9,2.4,'C08A4A')])
@m(1)
def d1():   # four: take the remote out of his hand
    b=lounge(Blk());sofa(b,.35,1.75,1.,1.15);d=dad(.45,1.55,-14,D(SITD,lx=-.24,ly=-.20,lz=.12,rx=.34,ry=-.34,rz=.34,hp=22,hr=12,lean=6),'tired' if 'tired' in HF_ else 'calm',('relax','fist'));p=handof(d,'r');b.box((p[0]-.02,p[1]-.10,p[2]+.02),(.028,.10,.014),INKC,yaw=8);[b.box((p[0]-.03+.018*(i%2),p[1]-.14+.03*i,p[2]+.037),(.006,.007,.003),[TIE,YOL,TEA][i%3]) for i in range(5)];tie_(b,d)
    a=boy_(4,(-.72,.35,0),24,D(lx=-.24,rx=.12,ly=.10,ry=-.42,lz=.30,rz=.34,bend=16,lean=6,rax=.12,ray=.02,raz=.26,rap=30,hp=-10),'calm',('open','open'));r=np.random.default_rng(3)
    for i in range(46):x,y=r.uniform(-2.4,1.0),r.uniform(-1.4,1.1);b.box((x,y,.055),(.065,.040,.034),[TIE,YOL,TEA,CAR][i%4],yaw=r.uniform(0,180))
    return shoot2('dhome',[a,d],b,((-1.25,-2.6,.62),(.05,1.0,.84),27,-3),lights=HL)
@m(2)
def d2():   # five: a party hat on Duke
    b=Blk();street(b,5.2,3,road=0,order=[4,1,0,2,7,3],x0=-7.6);[b.box((-3+.42*i,2.2,.42),(.12,.03,.42),PAP) for i in range(16) if not 5<i<9];[b.box((-1.9 if q<0 else 2.4,2.24,z),(1.25 if q<0 else 1.2,.02,.05),PAP) for q in(-1,1) for z in(.25,.60)];b.box((1.35,1.35,.50),(.55,.50,.50),('C2402E',-.2));b.ring((1.35,1.35,0),4,1.0,.05,1.0,1.55,IRN,a0=PI/4,ri=.1);b.box((1.35,.84,.42),(.26,.02,.36),INKC)
    dogp(b,.42,.40,1.15,0,1,turn=-1);a=boy_(5,(-.72,1.02,0),-22,D(lx=-.20,rx=.10,ly=-.34,ry=-.42,lz=.02,rz=.14,bend=30,hz=-.10,lax=-.14,rax=.18,rap=10,hp=4),'calm',('fist','open'));a.at(.4);h=a.hand['r'];lathe(b,(h[0]+.05,h[1]-.02,h[2]-.05),[(.10,0),(.006,.29)],[PNK],10);ballm(b,(h[0]+.05,h[1]-.02,h[2]+.26),.038,YOL)
    d=dad(-2.25,1.45,30,D(lx=-.16,rx=.16,ly=-.36,ry=-.36,lz=.32,rz=.32),'smile',('fist','fist'));p=(handof(d,'l')+handof(d,'r'))/2;b.box((p[0]+.03,p[1]-.08,p[2]+.06),(.26,.012,.20),PAP,yaw=30);[b.box((p[0]+.04,p[1]-.095,p[2]+.18-.05*i),(.20,.004,.008),INKC,yaw=30) for i in range(6)];tie_(b,d)
    r=np.random.default_rng(4);[(rod(b,(x,y,0),(x,y,.13),.010,flat('5AA060'),5),lathe(b,(x,y,.11),[(.02,0),(.055,.03),(.045,.06),(.01,.075)],flat(['FFFFFF','F2C14E','F0708A'][i%3]),10)) for i,(x,y) in enumerate((r.uniform(-4,4),r.uniform(-1.0,2.9)) for _ in range(26))]
    return shoot2('dday',[a,d],b,((-.30,-2.7,.62),(-.12,.9,.74),27,-3))
@m(3)
def d3():   # six: bubble wrap
    b=lounge(Blk(),tv=0);b.box((3.6,2.7,.42),(.5,.3,.42),WD1);bubble(b,-2.7,2.7,-1.25,1.55);b.box((-2.2,2.45,.35),(.55,.40,.35),('C99A64',-.2));b.box((-1.35,2.6,.25),(.35,.30,.25),('B98048',-.2));lathe(b,(-3.0,1.9,0),[(.34,0),(.34,1.05)],BUB,16);lathe(b,(1.95,2.5,0),[(.30,0),(.30,.95)],BUB,16)
    a=boy_(6,(.12,.05,.06),-60,D(lx=-.56,rx=.54,ly=-.08,ry=-.12,lz=.36,rz=.40,lax=-.10,rax=.10,ray=-.20,raz=.42,lap=-40,lean=6,hp=10,ht=-4),'worry',('open','fist'));a.at(.4);h=a.hand['r'];[rod(b,h+A(q*.03,0,-.05),h+A(-q*.05,-.02,.19),.010,('C8C6D4',-.2)) for q in(-1,1)];[lathe(b,tuple(h+A(q*.04,0,-.10)),[(.032,0),(.032,.018)],TIE,8) for q in(-1,1)]
    d=dad(-1.75,1.70,24,D(lx=-.18,rx=.18,ly=-.38,ry=-.38,lz=.18,rz=.18,hp=-6),'calm',('open','open'));b.box((-1.62,1.30,.98),(.26,.18,.14),('C99A64',-.2),yaw=16);tie_(b,d)
    return shoot2('dhome',[a,d],b,((.55,-3.0,.62),(-.15,.7,.88),27,4),lights=HL)
@m(4)
def d4():   # seven: washing day.  the drawer is upstairs
    b=Blk();b.box((0,5.0,2.7),(3.75,1.1,2.7),flat('F7DFA8'));b.box((0,5.0,.22),(3.80,1.16,.22),flat('B8AEB8'));b.box((0,3.88,2.86),(3.78,.05,.06),flat('FFFFFF'));[b.add([[(-4.1,3.5+y0,5.3+z0),(4.1,3.5+y0,5.3+z0),(4.1,3.5+y1,5.3+z1),(-4.1,3.5+y1,5.3+z1),(-4.1,3.5+y0,5.5+z0),(4.1,3.5+y0,5.5+z0),(4.1,3.5+y1,5.5+z1),(-4.1,3.5+y1,5.5+z1)]],flat('D8604C')) for y0,z0,y1,z1 in((0,0,1.6,1.5),(3.0,0,1.5,1.5))];b.box((-2.4,4.8,6.6),(.30,.30,.80),flat('C86A50'))
    [win(b,x,3.88,z,.55,.68,'ar' if z<3 else 'sq',box='F0708A' if z>3 else None) for x,z in((-2.35,1.45),(2.35,1.45),(-2.35,4.15))];prism(b,[(1.55-.78,4.15-.84),(1.55+.78,4.15-.84),(1.55+.78,4.15+.84),(1.55-.78,4.15+.84)],3.80,3.90,flat('FFFFFF'));prism(b,[(1.55-.66,4.15-.72),(1.55+.66,4.15-.72),(1.55+.66,4.15+.72),(1.55-.66,4.15+.72)],3.76,3.90,flat('3A2C48'));door(b,0,3.88,.44,1.95,'4A9A8A',1);bush(b,-3.6,3.3,.45);tree(b,4.9,4.2,3.1,1.0,'8CC46A','F0708A')
    b.box((.86,3.45,4.15),(.05,.35,.70),PAP);b.box((1.55,3.74,3.70),(.55,.04,.22),WD3);b.box((1.55,3.68,3.72),(.06,.03,.03),YOL);
    for x in(-3.6,3.3):rod(b,(x,1.75,0),(x,1.75,2.3),.045,PAP);b.box((x,1.75,2.3),(.05,.5,.04),PAP)
    P=[A(-3.6,1.75,2.25),A(-.2,1.75,2.0),A(3.3,1.75,2.25)];Q=spl(P,8);[rod(b,p,q,.008,INKC,4) for p,q in zip(Q,Q[1:])];C=[PNK,CAR,YOL,PAP,TEA]
    for i in range(9):x=-3.1+.36*i;z=2.05+.02*abs(x);b.box((x,1.75,z-.15),(.055,.02,.14),C[i%5]);b.box((x+.05,1.75,z-.30),(.10,.02,.05),C[i%5])
    b.box((2.35,1.75,1.72),(.55,.015,.38),PAP);a=boy_(7,(-.55,.15,0),62,D(lx=-.44,rx=.34,ly=-.34,ry=.05,lz=.46,rz=.62,tw=-26,bend=-8,hp=-24,lax=-.16,rax=.18,lay=-.16,ray=.14),'bored',('open','open'));a.at(.4);Q=path3([(0,*(a.hand['r']+A(.05,.1,.1))),(.5,.55,1.8,3.75),(1.,1.5,3.5,4.12)]);[ballm(b,tuple(Q(t)),.088,C[i%5]) for i,t in enumerate((.12,.42,.70,.93))]
    d=dad(1.55,.75,-24,D(lx=-.18,rx=.18,ly=-.36,ry=-.36,lz=.08,rz=.08,hp=-20),'proud',('open','open'));b.box((1.42,.42,.88),(.34,.24,.13),WD3,yaw=-14);[ballm(b,(1.42+x,.42+y,1.05),.085,C[i%5]) for i,(x,y) in enumerate(((-.2,0),(0,.08),(.2,0),(0,-.1),(-.1,.1),(.12,-.06)))];tie_(b,d)
    return shoot2('dday',[a,d],b,((-1.45,-3.2,.55),(.35,1.6,2.00),23,4))
@m(5)
def d5():   # eight: hide and seek, in a clothes shop
    b=Blk();b.box((0,3.3,3.),(7,.10,3.),('D8C4D8',-.2));b.box((0,3.2,.1),(7,.05,.1),PAP);[b.box((-5+.62*i,0,.006),(.30,3.3,.012),PAP if i%2 else ('D8D0DC',-.2)) for i in range(17)]
    for i,x in enumerate((-3.6,3.1)):
        rod(b,(x-1.0,2.2,1.45),(x+1.0,2.2,1.45),.022,IRN);[rod(b,(x+q,2.2,0),(x+q,2.2,1.45),.022,IRN) for q in(-1.,1.)];[b.box((x-.85+.155*j,2.2,1.06),(.05,.20,.34),[TEA,YOL,PNK,CAR,IN1,TIE][(j+i)%6],tap=.7) for j in range(12)]
    b.box((.0,1.55,.12),(1.75,.55,.12),PAP);b.box((0,3.15,2.55),(1.15,.03,.26),('C2402E',-.2));[b.box((-.8+.23*i,3.1,2.55),(.07,.01,.13),PAP) for i in range(8)]
    def mann(x,y,c1,c2,arm):   # a shop dummy
        lathe(b,(x,y,.24),[(.10,0),(.09,.45),(.12,.80)],flat(c2[0]),24);lathe(b,(x,y,1.02),[(.14,0),(.17,.18),(.20,.44),(.07,.54),(.05,.62)],flat(c1[0]),24);lathe(b,(x,y,1.80),[(.155*math.sin(a),-.17*math.cos(a)) for a in np.linspace(.05,PI-.05,20)],flat('F2E6DA'),32);[rod(b,(x+q*.18,y,1.42),(x+q*(.30+.1*arm*(q>0)),y-.10,1.15+.35*arm*(q>0)),.045,c1) for q in(-1,1)]
    mann(-1.15,1.55,YOL,IN1,0);mann(1.15,1.55,TEA,WD2,1)
    a=boy_(1.0,(.0,1.5,.24),-82,D(lx=-.44,rx=.40,ly=-.05,ry=-.16,lz=.10,rz=.52,lap=-50,rap=-10,ht=-24,hp=-4),'bored',('open','open'),fit=7);a.at(.4);h=a.hand['l'];rod(b,h+A(0,0,-.02),h+A(-.01,-.02,-.16),.004,INKC,4);b.box(tuple(h+A(-.01,-.03,-.24)),(.075,.008,.09),PAP);[b.box(tuple(h+A(-.01,-.042,-.22-.035*i)),(.05,.003,.009),TIE if i==0 else INKC) for i in range(3)]
    d=dad(1.75,.35,120,D(lx=-.2,rx=.34,ly=-.05,ry=-.30,lz=.0,rz=.62,hp=-4),'worry',('relax','open'));L=pal('lena',-1.55,.62,28,D(lx=-.14,ly=-.34,lz=.22,rx=.34,ry=-.40,rz=.34),'calm',('fist','fist'));return shoot2('drain',[a,d,L],b,((-.35,-2.9,.92),(.08,1.1,1.16),26,-3))
def car(b,x,y,c=CAR,s=1.,gap=1):
    b.box((x,y,.52*s),(1.45*s,.62*s,.26*s),c,tap=.97);b.box((x+.05*s,y,1.02*s),(.86*s,.56*s,.27*s),c,tap=.80);b.box((x+.05*s,y-.50*s,.99*s),(.74*s,.03,.20*s),('2A3050',-.1),tap=.84);b.box((x+.05*s,y-.54*s,.99*s),(.028,.02,.21*s),c);b.box((x-.86*s,y,.98*s),(.03,.46*s,.18*s),('BFD8F0',-.2),shx=.10);b.box((x+1.44*s,y-.35*s,.58*s),(.03,.12,.07),('FFE9B0',2.));b.box((x-1.44*s,y-.35*s,.58*s),(.03,.12,.07),TIE);b.box((x+.05*s,y-.63*s,.42*s),(1.40*s,.02,.03),PAP);b.box((x+.35*s,y-.64*s,.62*s),(.09,.02,.02),PAP)
    for q in(-.88,.88):
        g=b.new();R=.27*s
        for col,rr,o in((INKC,R,0.),(PAP,R*.5,-.02)):
            for k in range(12):a0,a1=2*PI*k/12,2*PI*(k+1)/12;f=lambda a,r_,yy:(x+q*s+r_*math.cos(a),yy,.27*s+r_*math.sin(a));y0=y-.66*s+o;b.add([[f(0,0,y0),f(a0,rr,y0),f(a1,rr,y0),f(0,0,y0),f(0,0,y0+.16),f(a0,rr,y0+.16),f(a1,rr,y0+.16),f(0,0,y0+.16)]],col,g)
@m(6)
def d6():   # nine: he has locked the keys in the car again
    b=Blk();street(b,5.0,6,order=[7,4,6,1,2,0],x0=-7.4);car(b,.25,1.15,CAR,1.25);a=boy_(9,(.42,.36,1.20),88,dict(DIVE,lx=-.10,rx=.10,ly=-.30,ry=-.30,lz=.50,rz=.50,lax=-.10,rax=.12,lay=.10,ray=.02,laz=.10,raz=.02,hp=-30),'bored',('open','open'),z=0.,fw=nrm(A(.06,-.25,-.97)),up=nrm(A(.05,.96,-.22)));d=dad(-1.95,.55,34,D(lx=-.18,rx=.30,ly=-.06,ry=-.30,lz=.0,rz=.30,hp=2),'calm',('fist','open'));tie_(b,d);p=handof(d,'l');b.box((p[0],p[1]-.02,p[2]-.16),(.16,.05,.13),WD1);rod(b,(3.5,2.7,0),(3.5,2.7,2.6),.05,IRN);lantern(b,(3.5,2.7,2.75),1.2,('FFF4D0',1.5))
    dogp(b,2.6,.6,.95,1,0,turn=-1);return shoot2('dday',[a,d],b,((-.70,-3.2,.72),(-.05,.8,.98),25,-4))
def klass(b):
    b.box((0,4.4,2.4),(8,.12,2.4),('E9DCC4',-.2));b.box((0,4.26,1.75),(1.9,.03,.72),WD2);b.box((0,4.22,1.75),(1.8,.02,.64),('3E6A54',-.2));r=np.random.default_rng(3);[b.box((-1.3+.30*i,4.19,2.05-.28*j),(.10,.004,.014),PAP) for i in range(7) for j in range(3) if r.random()<.75];[b.box((q*3.6,4.27,2.1),(.95,.03,.85),('DCEBFF',1.)) for q in(-1,1)];[b.box((q*3.6+x,4.22,2.1),(.03,.02,.87),PAP) for q in(-1,1) for x in(-.94,0,.94)]
    for i in range(34):b.box((-6.6+.4*i,0,.004),(.19,4.4,.012),('D9A866',-.2) if i%2 else ('C99656',-.2))
def desk(b,x,y,h=.62):
    b.box((x,y+.44,.36),(.19,.17,.025),flat('E8604C'));b.box((x,y+.62,.66),(.18,.02,.13),flat('E8604C'));[rod(b,(x+p*.15,y+.44+q*.13,.35),(x+p*.17,y+.44+q*.15,0),.016,IRN) for p in(-1,1) for q in(-1,1)]
    b.box((x,y,h),(.42,.26,.025),WD3);[rod(b,(x+p*.37,y+q*.2,h),(x+p*.39,y+q*.22,0),.02,IRN) for p in(-1,1) for q in(-1,1)]
@m(7)
def d7():   # ten: absent
    b=Blk();klass(b);S=D(hz=-.28);a=boy_(10,(-.05,.85,0),-88,D(hz=-.24,rx=.12,ry=-.06,rz=1.22,rap=88,lx=-.18,ly=-.34,lz=.10,ht=4),'bored',('open','open') if 0 else ('relax','open'));desk(b,-.05,.42)
    T=pal('teach',1.55,.35,-46,D(lx=-.18,ly=-.36,lz=.34,rx=.20,ry=-.38,rz=.36,hp=8),'stern',('fist','fist'));p=handof(T,'l');b.box((p[0]-.02,p[1]-.05,p[2]+.05),(.17,.10,.012),WD3,yaw=-40);b.box((p[0]-.02,p[1]-.05,p[2]+.066),(.15,.085,.004),PAP,yaw=-40)
    P=[]
    for i,(n,x,y,f) in enumerate((('omari',-1.35,1.25,'sus' if 'sus' in HF_ else 'worry'),('wren',-2.35,2.2,'stern'),('nico',1.25,2.05,'laugh'),('pip',-.75,2.45,'smile'),('priya',2.4,2.5,'calm'),('jay',.35,3.1,'smirk'))):P.append(pal(n,x,y+.25,8*(-1)**i,D(S,lx=-.18,rx=.18,ly=-.32,ry=-.32,lz=.02,rz=.02),f));desk(b,x,y-.16)
    return shoot2('nsch',[a,T]+P,b,((-.55,-2.6,1.02),(.12,1.0,.98),27,-3))
@m(8)
def d8():   # the school photo, sixth try
    b=Blk();b.box((0,5.0,2.6),(9,.12,2.6),flat('F6C68A'));b.box((0,4.86,.35),(9,.05,.35),flat('D8806A'));b.box((0,4.84,4.05),(9,.08,.09),flat('FFFFFF'));[win(b,x,4.88,2.35,.62,.95,'ar') for x in(-5.4,-3.5,3.5,5.4)];[b.box((x,4.80,2.0),(.16,.10,2.0),flat('FFFFFF')) for x in(-1.6,1.6)];b.box((0,4.80,1.1),(.95,.06,1.1),TEA);b.box((0,1.95,.16),(2.9,.24,.16),WD3);b.box((0,2.75,.32),(2.9,.24,.32),WD3);b.box((0,.4,.006),(7,3.,.010),('B0A8B4',-.2))
    H_=pal('vane' if 0 else 'magnus',.0,1.05,0,D(lx=-.12,rx=.12,ly=-.2,ry=-.2,lz=-.02,rz=-.02),'smile');R_=[]
    for i,(n,x,y,z,f) in enumerate((('omari',-1.15,1.95,.32,'smile'),('pip',-.62,1.95,.32,'laugh'),('wren',1.05,1.95,.32,'sus' if 'sus' in HF_ else 'stern'),('nico',1.85,1.95,.32,'laugh'),('jay',-.95,2.75,.64,'smile'),('priya',-1.75,2.75,.64,'smile'),('lulu',1.7,2.75,.64,'smile'),('kit',2.45,2.75,.64,'smirk'),('sven',-2.55,2.75,.64,'smile'))):R_.append(pal(n,x,y,0,None,f,z=z))
    a=boy_(1.0,(.0,2.30,.66),-90,D(lx=-.24,rx=.09,ly=.0,ry=-.40,lz=.02,rz=.36,rap=80,hr=-8),'smirk' if 'smirk' in FACES_ else 'calm',('fist','open'));rod(b,(-1.15,-1.05,0),(-1.05,-.95,.95),.02,IRN);rod(b,(-.85,-1.05,0),(-1.0,-.95,.95),.02,IRN);rod(b,(-1.0,-.7,0),(-1.02,-.92,.95),.02,IRN);b.box((-1.02,-.92,1.05),(.14,.10,.10),INKC);b.box((-1.02,-.80,1.05),(.06,.05,.06),IRN)
    return shoot2('dday',[H_,a]+R_,b,((-.35,-3.2,1.02),(.05,1.7,1.32),29,-2))
@m(9)
def d9():   # Omari comes round on Saturday, and starts counting things
    b=lounge(Blk(),tv=0);bubble(b,-2.6,1.2,-1.1,1.0);sofa(b,2.2,2.3);dogp(b,-2.5,1.75,.9,1,1);a=boy_(10,(.95,.35,.05),-128,D(lx=-.22,rx=.20,ly=-.30,ry=-.02,lz=.22,rz=.0,ht=-10,hr=6),'bored',('fist','relax'),fit=7);w=pal('omari',-.70,.15,26,D(lx=-.30,rx=.42,ly=-.30,ry=-.24,lz=.52,rz=.60,hp=-4),'shock',('open','open'),.05)
    ar=lambda x:[[(x,0),(x+.34,0)],[(x+.24,.08),(x+.35,0),(x+.24,-.08)]];foot=[[(-.10,.16),(-.10,-.10),(.16,-.10),(.13,-.02),(.0,.02),(-.02,.16)]];star=[[(.17*math.cos(PI/2+k*PI/4)*(1 if k%2==0 else .32),.17*math.sin(PI/2+k*PI/4)*(1 if k%2==0 else .32)) for k in range(9)]];mask=[CIR(.17),[(-.165,.05),(.165,.05)],[(-.165,-.05),(.165,-.05)],[(-.09,0),(-.04,0)],[(.04,0),(.09,0)],[(.16,.0),(.28,.07)],[(.16,-.01),(.27,-.06)]]
    C=ckt((-1.55,1.2,2.14),foot+ar(.24),1.35)+ckt((-.62,1.2,2.14),star,1.35)+ckt((.20,1.2,2.14),[[(-.13,-.1),(.13,-.1),(0,.22),(-.13,-.1)]]+ar(.22),1.35)+ckt((1.20,1.2,2.16),mask,1.5)
    return shoot2('dhome',[a,w],b,((-.10,-3.4,.98),(.02,.8,1.42),29,-3),post=chalk(C),lights=HL)
@m(10)
def d10():   # "Dad.  Are you a ninja?"   "Part time."
    b=lounge(Blk());sofa(b,-1.9,2.35);d=dad(.55,1.55,-10,D(rx=.44,ry=-.16,rz=.34,hp=2),'proud' if 'proud' in HF_ else 'calm',('relax','fist'));p=handof(d,'r');lathe(b,(p[0]+.10,p[1]-.02,p[2]-.02),[(.29,0),(.16,.32)],('FFD98A',1.6),14);tie_(b,d);a=boy_(10,(-.75,.55,0),42,D(lx=-.24,rx=.22,hp=-10),'calm',('fist','fist'),fit=7);w=pal('omari',1.75,.55,-140 if 0 else -44,D(lx=-.40,rx=.40,ly=-.10,ry=-.10,lz=.62,rz=.62,bend=-12,hp=-8),'shock',('open','open'));return shoot2('dhome',[d,a,w],b,((-.10,-2.85,.90),(.35,1.0,1.18),27,3),lights=[(.6,1.0,1.7,2.6,'C08A4A')])
@m(11)
def d11():   # behind the fridge
    b=Blk();b.box((0,3.6,1.9),(5.4,.12,1.9),('8A6458',-.2));r=np.random.default_rng(9)
    for z in(.55,1.12,1.69,2.26,2.83):
        b.box((0,3.30,z),(4.9,.20,.025),WD2);x=-4.7
        while x<4.6:   # everything he ever put back where it belonged, and one label for each
            k=int(r.integers(0,6));c=[TIE,YOL,TEA,CAR,PNK,IN1][int(r.integers(6))]
            if k==0:b.box((x+.14,3.25,z+.15),(.12,.10,.12),c)
            elif k==1:lathe(b,(x+.12,3.25,z+.025),[(.05,0),(.09,.10),(.05,.20),(.08,.27)],('E8B24A',-.2),10)
            elif k==2:ballm(b,(x+.13,3.25,z+.14),.11,c)
            elif k==3:rod(b,(x+.06,3.25,z+.04),(x+.20,3.25,z+.42),.022,WD3);b.box((x+.20,3.25,z+.40),(.06,.03,.05),c)
            elif k==4:b.box((x+.14,3.25,z+.19),(.13,.03,.16),WD3);b.box((x+.14,3.21,z+.19),(.10,.01,.13),c)
            else:lathe(b,(x+.12,3.25,z+.025),[(.10,0),(.10,.12),(.12,.13),(.02,.24)],c,10)
            b.box((x+.13,3.08,z-.045),(.075,.008,.045),PAP);x+=.36
    b.box((-3.3,1.8,.95),(.55,.42,.95),PAP);b.box((-2.74,1.42,.95),(.03,.42,.93),SN2);b.box((-2.70,1.12,1.0),(.02,.02,.24),IRN);b.box((.9,2.2,.40),(.75,.34,.04),WD3);[rod(b,(.9+q*.65,2.2+e*.26,.4),(.9+q*.68,2.2+e*.28,0),.03,WD1) for q in(-1,1) for e in(-1,1)];lantern(b,(.9,2.2,.62),.9);rod(b,(0,1.6,3.0),(0,1.6,3.8),.01,INKC);lathe(b,(0,1.6,2.75),[(.30,0),(.05,.22)],IRN,12);ballm(b,(0,1.6,2.72),.09,LGT)
    d=dad(-1.15,1.45,196,D(lx=-.50,ly=-.20,lz=.52,rx=.18),'calm',('open','relax'));a=boy_(10,(.0,.85,0),94,D(hp=-10,ht=8),'calm',('fist','fist'),fit=7);w=pal('omari',.98,1.0,190,D(lx=-.30,rx=.30,ly=-.2,ry=-.2,lz=.56,rz=.56,hp=-8),'shock',('open','open'))
    return shoot2('ncell',[d,a,w],b,((-.55,-2.7,.92),(.0,2.3,1.42),27,-3),lights=[(0,1.4,2.6,4.6,'FFC070'),(.9,1.8,.9,3.4,'FFB060'),(-2.4,1.2,2.2,3.4,'D8A070'),(2.6,1.4,2.2,3.6,'D8A070')])
@m(12)
def d12():   # the test
    b=Blk();street(b,5.0,9,order=[2,5,7,3,0],x0=-6.6);d=dad(.02,.35,2,D(lx=-.20,rx=.10,ly=-.04,ry=-.36,lz=.0,rz=.12,hp=4),'smirk',('relax','fist'));tie_(b,d,1.);a=boy_(1.02,(-1.12,.62,0),-34,D(lx=-.26,rx=.26,ly=-.16,ry=-.18,lz=.14,rz=.14,hz=-.05,lax=-.2,rax=.2,hp=-8),'bored',('fist','fist'),fit=7);w=pal('omari',1.15,.85,-24,D(lx=-.16,ly=-.36,lz=.30,rx=.2),'worry')
    return shoot2('dday',[d,a,w],b,((-.18,-1.95,1.02),(.02,.7,1.34),25,4))
@m(13)
def d13():   # find me before the bell
    b=Blk();street(b,5.8,11,order=[0,6,1,5,4,2],x0=-8.);b.box((.0,1.0,.42),(1.05,.24,.04),WD3);b.box((.0,1.26,.72),(1.05,.04,.16),WD3);[b.box((q*.85,1.05,.20),(.05,.22,.20),IRN) for q in(-1,1)]
    s=pal('suit',.38,.82,-20,D(hz=-.40,lx=-.36,rx=.36,ly=-.10,ry=-.10,lz=.56,rz=.56,hp=6,bend=-6),'shock',('open','open'));s.tz=(.38,.82,0,-20);a=boy_(1.02,(-.62,.42,0),18,D(lx=-.26,rx=.12,ly=-.06,ry=-.52,lz=.04,rz=.36,bend=10,rax=.18,ray=-.10,lax=-.18),'bored',('fist','fist'),fit=7);a.at(.4);h=a.hand['r'];s.at(.4);n=np.asarray(s.B.at['neck'],float);[rod(b,p,q,.030,YOL,6) for p,q in zip([n+A(.0,-.14,-.10),(n+h)/2+A(0,-.10,-.02)],[(n+h)/2+A(0,-.10,-.02),h])]
    w=pal('omari',-2.15,1.7,150,D(lx=-.20,rx=.38,ly=-.2,ry=-.34,lz=.2,rz=.46),'calm',('relax','open'));b.box((-2.6,2.2,.62),(.32,.32,.62),TIE);b.box((-2.6,2.2,1.28),(.36,.36,.05),TIE);b.box((-2.6,1.87,.98),(.18,.01,.03),INKC);P=[pal('kit',2.35,2.2,-30,None,'laugh'),pal('nan',3.1,2.6,-34,None,'smile')]
    for x,y in((1.6,.1),(2.0,.4),(-1.5,-.3)):b.box((x,y,.10),(.09,.05,.06),SN2);b.box((x+.09,y,.18),(.035,.03,.035),IRN)
    return shoot2('dday',[a,s,w]+P,b,((-.35,-3.0,.80),(-.02,.9,1.02),27,-3))
@m(14)
def d14():   # nobody breathe
    b=Blk();snowt(b);sheet_snow(b,3);b.box((.35,3.4,.16),(.42,.22,.03),TIE);[rod(b,(.35-.5,3.4+q*.17,.05),(.35+.5,3.4+q*.17,.05),.02,WD2) for q in(-1,1)];K=pal('pip',.35,3.4,0,D(hz=-.42,lx=-.14,rx=.14,ly=-.24,ry=-.24,lz=.10,rz=.10,hp=18,hr=10,lay=-.34,ray=-.34),'closed_',z=.16)
    P=[pal(n,x,y,tn,D(lx=-.13,rx=.13,ly=-.36,ry=-.36,lz=.60,rz=.60,hp=-8),'worry' if i%2 else 'shock',('open','open')) for i,(n,x,y,tn) in enumerate((('nan',-1.55,.15,160),('chef',-.75,-.25,172),('omari',.85,-.15,190),('nurse',1.75,.25,200),('biglen',-2.45,.7,150)))]
    return shoot2('dsnow',[K]+P,b,((-.15,-3.4,.95),(.12,4.0,3.10),22,-3),box=(0,5,13))
@m(15)
def d15():   # it is only bubble wrap
    b=Blk();snowt(b);sheet_snow(b,5,90);a=boy_(1.02,(-.25,.55,.02),-92,D(lx=-.58,rx=.56,ly=-.10,ry=-.12,lz=.30,rz=.34,lax=-.09,rax=.12,ray=-.24,raz=.36,lap=-40,rap=-40,lean=5,hp=12),'bored',('open','open'),fit=7);r=np.random.default_rng(2)
    for i in range(7):y=1.2+.62*i;x=-.25+.13*(-1)**i+.05*i;b.box((x,y,.05),(.07,.13,.012),('A8AEDC',-.1))
    P=[pal(n,x,y,tn,D(lx=-.13,rx=.13,ly=-.36,ry=-.36,lz=.60,rz=.60),'worry',('open','open')) for n,x,y,tn in(('nan',-1.65,5.9,8),('omari',.9,5.7,-6),('chef',-.75,6.1,4),('nurse',1.75,6.1,-12))]
    return shoot2('dsnow',[a]+P,b,((-.85,-3.0,.42),(-.05,2.6,1.75),24,4),box=(0,4,13))
@m(16)
def d16():   # one minute to six, and the bell
    b=Blk();snowt(b);sheet_snow(b,7);K=boy_(1.02,(-.75,.55,.0),74,D(lx=-.42,rx=.38,ly=-.42,ry=.12,lz=.50,rz=.70,tw=-30,bend=-14,hp=-34,lax=-.22,rax=.22,lay=-.20,ray=.20),'bored',('open','open'),fit=7);K.at(.4);h=K.hand['r'];Q=path3([(0,*h),(.5,-.35,3.6,4.9),(1.,.0,7.6,5.75)]);[ballm(b,tuple(Q(t)),.15,c) for t,c in((.30,TIE),(.62,TIE),(.86,TIE))] if 0 else ballm(b,tuple(Q(.40)),.13,TIE)
    P=pal('pip',.62,1.05,0,D(hz=-.42,lx=-.14,rx=.14,ly=-.24,ry=-.24,lz=.10,rz=.10,hp=20,hr=12,lay=-.34,ray=-.34),'closed_',z=.16);b.box((.62,1.05,.16),(.42,.22,.03),TIE)
    def arc(im,t,s):return over(im,lambda c:[c.drawPath(taper([P2(s,Q(u))[0] for u in np.linspace(.40,.985,9)][i*3:i*3+3],[2,5,2]),fillp('FFFDF4',.9)) for i in range(3)])
    return shoot2('dsnow',[K,P],b,((-1.15,-2.6,.42),(-.02,4.2,3.35),21,5),post=arc,box=(0,4,13))
@m(17)
def d17():   # the snowman is breathing
    b=Blk();snowt(b);sheet_snow(b,9);snowman(b,.72,.75,1.12,1);a=boy_(1.02,(-.18,.55,0),-40,D(lx=-.30,rx=.24,ly=.20,ry=-.06,lz=.05,rz=.02,lap=20,rap=20,ht=26,hp=-2,lax=-.14,rax=.14),'calm',('fist','relax'),fit=7);KX,KY=-1.32,.72;b.box((KX,KY,.17),(.46,.24,.03),TIE);[rod(b,(KX-.52,KY+q*.18,.05),(KX+.52,KY+q*.18,.05),.022,WD2) for q in(-1,1)];[rod(b,(KX+e*.34,KY+q*.18,.05),(KX+e*.34,KY+q*.18,.17),.018,WD2) for q in(-1,1) for e in(-1,1)];P=pal('pip',KX,KY,36,D(hz=-.42,lx=-.14,rx=.14,ly=-.24,ry=-.24,lz=.10,rz=.10,hp=24,hr=12,lay=-.34,ray=-.34),'closed_',z=.16);a.at(.4);h=a.hand['l'];rod(b,h,(KX+.50,KY,.17),.014,WD3);dogp(b,2.15,1.35,1.0,1,1,turn=-1)
    return shoot2('dsnow',[a,P],b,((-.25,-2.8,.95),(-.12,1.2,1.12),28,-3),pre=dust([(A(.80,.32,1.52),4,-.35,.10,(.05,.05,.03),(.25,-.25,.25),.7,1.6,3,1.4)]),box=(0,3,11))
@m(18)
def d18():   # the loudest thing he has ever done
    b=Blk();snowt(b,0);sheet_snow(b,11);r=np.random.default_rng(5);car(b,.75,2.1,CAR,1.15);[b.box((.75+x,2.1,1.52),(.60,.40,.05),SNO) for x in(0,)];d=dad(.80,2.05,-8,D(lx=-.62,rx=.62,ly=-.10,ry=-.10,lz=.86,rz=.86,bend=-10,hp=-16),'shout',('open','open'),z=1.52);tie_(b,d)
    for i in range(80):x=r.uniform(4.2,11);y=r.uniform(4,13);z=max(.2,(y-2)*.62*r.uniform(.3,1.)+1.2);b.box((x,y,z),tuple(r.uniform(.25,.95,3)),SNO if i%3 else SN2,yaw=r.uniform(0,180),tap=r.uniform(.5,.95),shx=r.uniform(-.2,.2))
    a=boy_(1.02,(-1.15,.55,0),34,D(lx=-.34,rx=.34,ly=.10,ry=-.20,lz=.06,rz=.20,lap=20,rap=20,hp=-14),'calm',('open','open'),fit=7);KX,KY=-2.05,.62;b.box((KX,KY,.17),(.46,.24,.03),TIE);[rod(b,(KX-.52,KY+q*.18,.05),(KX+.52,KY+q*.18,.05),.022,WD2) for q in(-1,1)];[rod(b,(KX+e*.34,KY+q*.18,.05),(KX+e*.34,KY+q*.18,.17),.018,WD2) for q in(-1,1) for e in(-1,1)];P=pal('pip',KX,KY,40,D(hz=-.42,lx=-.14,rx=.14,ly=-.24,ry=-.24,lz=.10,rz=.10,hp=-8,lay=-.34,ray=-.34),'shock',z=.16);a.at(.4);h=a.hand['l'];rod(b,h,(KX+.50,KY,.17),.014,WD3);Q=[pal(n,x,y,tn,D(lx=-.3,rx=.3,ly=-.2,ry=-.2,lz=.56,rz=.56,hp=-10),'shock',('open','open')) for n,x,y,tn in(('nan',-3.0,3.6,40),('omari',-2.2,4.2,34),('chef',-3.9,4.4,40))]
    return shoot2('dsnow',[d,a,P]+Q,b,((-1.35,-3.0,.55),(.30,2.6,1.85),26,-4),pre=dust([(A(6.2,5.2,1.6),20,-.8,1.7,(2.4,2.2,1.2),(-2.,-2.5,1.6),.7,3.2,5,1.8),(A(8.5,8.5,3.6),14,-.8,2.2,(2.2,2.,1.4),(-2.,-2.,1.),.8,3.4,6,1.8)]),box=(0,4,13))
@m(19)
def d19():   # the roof
    b=Blk()
    for i in range(16):
        for j in range(30):z=1.9-.235*i;y=.9-.42*i;b.box((-7.2+.49*j+.12*(i%2),y,z),(.235,.25,.035),('6A4A5E',-.2) if (i+j)%3 else ('5C3E54',-.2))
    b.box((0,1.05,2.0),(7.6,.16,.13),('7A5468',-.2));b.box((2.3,1.1,2.4),(.42,.42,1.15),('8A5A5A',-.2));b.box((2.3,1.1,3.55),(.50,.50,.08),SNO);r=np.random.default_rng(12)
    for i in range(46):x=r.uniform(-26,26);y=r.uniform(9,40);h=r.uniform(1.2,4.2)-2.2;w=r.uniform(1.2,2.2);b.box((x,y,h/2-3),(w,w,h/2+3),('2E2C56',-.2));b.box((x,y,h+.3),(w*1.25,w*1.25,.32),('C8CCEC',-.2),tap=.35);[b.box((x+q*w*.45,y-w-.03,h-.7),(.16,.03,.20),('FFCE7A',1.)) for q in(-1,0,1) if r.random()<.6]
    a=boy_(1.02,(-.62,.86,2.02),-62,dict(SIT,hz=-.44,bend=10,hp=-4,ht=-30,lx=-.12,rx=.14,ly=-.34,ry=-.34,lz=-.10,rz=-.10,lap=0,rap=0,lax=-.10,rax=.12,lay=-.46,ray=-.46,laz=-.0,raz=-.0),'calm',('fist','fist'),fit=7,z=.52);d=dad(.48,.72,-24,D(hz=-.40,lx=-.16,ly=-.28,lz=.20,rx=.18,ry=-.30,rz=.30,lay=-.34,ray=-.34,hp=-6,ht=-10),'smile',('fist','fist'),z=1.80);p=handof(d,'r');lathe(b,(p[0],p[1]-.05,p[2]-.02),[(.05,0),(.055,.11)],TEA,10);tie_(b,d)
    return shoot('nnite',[a,d],b,((-.10,-2.35,2.62),(.0,1.2,2.98),25,0),[(-.1,-.6,3.1,2.8,'6A78C8')],box=(0,0,7))
@m(20)
def d20():   # you did not hear me.   neither of you heard her
    b=lounge(Blk());bubble(b,-3.0,3.0,-1.3,.70);sofa(b,1.35,1.95,1.,1.15);d=dad(1.45,1.75,-24,D(SITD,lx=-.34,ly=-.16,lz=.62,rx=.34,ry=-.20,rz=.66,hp=-4),'shock',('open','open'));tie_(b,d);a=boy_(1.02,(.05,1.15,.03),-122,D(lx=-.34,rx=.34,ly=-.16,ry=-.16,lz=.30,rz=.30,ht=16,hp=2),'shock' if 'shock' in FACES_ else 'calm',('open','open'),fit=7);w=mumm(-1.42,-.12,24,D(lx=-.24,ly=.0,lz=-.04,rx=.20,ry=-.36,rz=.52,hp=-2),'smirk',('fist','fist'));p=handof(w,'r');b.box((p[0]+.01,p[1]-.05,p[2]+.09),(.028,.014,.10),INKC);[b.box((p[0]+.0+.018*(i%2),p[1]-.068,p[2]+.05+.025*i),(.006,.003,.007),[TIE,YOL,TEA][i%3]) for i in range(5)];q=handof(w,'l');b.box((q[0]-.02,q[1],q[2]-.22),(.17,.10,.18),('C99A64',-.2));[lathe(b,(q[0]-.08+.1*i,q[1],q[2]-.05),[(.02,0),(.015,.22)],GRS,5) for i in range(2)]
    return shoot2('dhome',[a,d,w],b,((-.75,-3.4,.85),(.05,.8,1.10),27,-3),lights=HL)
import rig;FACES_=rig.FACES;HF_=NN.HF_
if __name__=='__main__':
    import traceback
    for k in map(int,sys.argv[4:]):
        try:cv2.imwrite(f'{OUT}/m{k:02d}.jpg',S2[k](),[1,95])
        except Exception:print('ERR',k,traceback.format_exc()[-900:],flush=True)
