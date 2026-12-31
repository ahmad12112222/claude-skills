"""Part five of the film: fourteen million people, one boy, and everybody he was ever kind to.  Then the sun.   part5.py OUT SCALE STEP shots"""
import part4 as P4
from part4 import *
from part4 import _IK
import part2 as P2
import worlds_part5 as W5
from worlds_part5 import JX,JY,RW
from crowd import Crowd,NM,sprite
from hunters import trolley
from part2 import heldjar,flame,three,hers,tall,ztalk
SH.clear()
DU.clear();DU.update(i1=3.1,i2=1.6,i3=2.2,i4=1.9,i5=2.3,i6=3.5,i7=2.3,i8=2.2,i9=2.5,ia=1.6,ib=1.9,ic=3.0,id=2.5,ie=1.7,ig=3.1,ih=2.4,ii=2.3,ij=2.2,ik=3.0,il=2.2,im=2.4,io=2.5,ip=2.4,iq=1.7,ir=3.0,it=2.1,iu=2.6,iv=2.3,
 j1=3.1,j2=1.8,j3=2.0,j4=4.0,j5=3.0,j6=2.5,j7=2.4,j8=2.4,j9=4.0,ja=2.9,jb=3.6,jc=2.4,jd=3.2)
SETS.clear();SETS.update({k:'kessen' for k in 'i1 i2 i3 i4 i5 i6 i7 i8 i9 ia ib ic id ie ig ih ii'.split()},ij='yamiyo',iq='kagami',**{k:'kagami' for k in 'ik il im io ip ir iv'.split()},it='faces',iu='yamiyo',**{k:'yoake' for k in 'j1 j2 j3 j4 j5 j6 j7 j8 j9 ja jc'.split()},jb='kasaharu',jd='yamiyo')
MUTE.update(kessen=.72,yamiyo=.80,kagami=.85,yoake=1.,kasaharu=1.,faces=1.)
ORDER='i1 i2 i3 i4 i5 i6 i7 i8 i9 ia ib ic id ie ig ih ii ij ik il im io ip iq ir it iu iv j1 j2 j3 j4 j5 j6 j7 j8 j9 ja jb jc jd'.split()
def talk(k,a,b):
    subprocess.run=lambda c,**o:P2._run([q.replace('vo4/','vo9/') if isinstance(q,str) else q for q in c],**o)
    try:return CH.talk(k,a,b)
    finally:subprocess.run=P2._run
COLD=lambda x=0.,y=0.,k=1.:(lambda t:((x-3.5,y-4.5,8.),(x,y,.9),24,18,(.44*k,.48*k,.60*k)))
SPOT=lambda x,y,k=1.,an=13:((x+.3,y-1.2,15.),(x,y,.6),an,34,(1.15*k,1.10*k,.98*k))
cool=lambda im,t,s:vig(hot(im,k=.30),.34)
GOLDK=lambda x=0.,y=0.,k=1.:(lambda t:((x+3.2,y-5.,4.4),(x,y,.9),30,22,(.62*k,.46*k,.34*k)))
warm=lambda im,t,s:vig(hot(im,k=.20),.22)
def pack(seed,r0,ry=None,far=44,cut=None,sp=1.0):   # everybody who fits in the streets, facing the middle.  cut(x,y) leaves room
    g=np.random.default_rng(seed);L=[];y=-far
    while y<far:
        s_=sp*(1. if abs(y)<17 else 1.45);x=-far
        while x<far:
            s2=s_*(1. if abs(x)<17 else 1.45);X,Y=x+g.uniform(-.32,.32)*s2,y+g.uniform(-.32,.32)*s_;x+=s2
            if min(abs(X),abs(Y))>13.8 or math.hypot(X,Y)<r0+g.uniform(0,.5) or(41<Y<47 and abs(X)>12):continue
            if cut and cut(X,Y):continue
            L.append((X,Y,math.degrees(math.atan2(-X,Y)),NM[int(g.integers(len(NM)))],int(g.integers(999))))
        y+=s_
    return L
from part3 import _cl,_bank,_field
def _sk(seed,md,n=13):   # clouds over the city, but never across the moon
    md=np.array(md,float);md/=np.linalg.norm(md);L=[q for q in _bank(seed,430,46,95,n,(-330,330))+_bank(seed+1,520,8,150,8,(-420,420))+_field(seed+2,18,(-220,220),(190,400),(60,170),(50,95),[0,1,2,3,4,7,8,9])+_field(seed+3,8,(-240,240),(260,420),(150,230),(90,140),[10,11,7]) if (lambda d:float(d@md)/np.linalg.norm(d))(np.array([q[0],q[1],q[2]+q[3]*.2]))<.978];return L
_NT=lambda m=0.:_cl((.24,.26,.36),(.44,.48,.66),(.13,.15,.27),(.10,.115,.27),(200,640,(.16,.20,.46),.45),(.03,1,.36),(-.35,.45,.72),_sk(51,(.03,1,.36)),mir=m)
CLD.update(W_kessen=_NT(),W_yamiyo=_NT(),W_kagami=_NT(),W_akari=_NT(),W_yoake=_cl((.62,.44,.24),(.60,.44,.22),(.26,.20,.24),(.44,.27,.36),(260,700,(.98,.66,.52),.42),(.0,160,24),(.62,.52,.44),_sk(61,(0,160,24)),mir=0.),W_sorakagami=_NT(.55))
def nobody_(*a,**k):   # him, with nothing on his face and nothing in his hand
    q=Actor('mayor0',*a,**k);q.b=dict(q.b);q.b.pop('post',None);q.B.b=q.b;return q
IDLE=[D(lx=-.17,rx=.17,ly=-.02,ry=-.02,lz=-.04,rz=-.04,lean=3),D(lx=.06,ly=-.30,lz=.26,rx=-.06,ry=-.33,rz=.21,lean=-3,bend=-3),D(lx=-.17,ly=-.02,lz=-.04,rx=.04,ry=-.30,rz=.52,hp=5),D(lx=-.07,ly=-.28,lz=.03,rx=.07,ry=-.28,rz=.03,bend=3),D(lx=-.31,ly=.04,lz=.05,rx=.17,ry=-.02,rz=-.04,lean=-4),D(lx=-.05,ly=-.30,lz=.20,rx=.05,ry=-.30,rz=.20,shr=.04)]   # loose, folded, thinking, clasped, hip, wringing
def front(n,x,y,turn,K=(),F='stern',seed=0,G_=None,hold=None,**o):   # somebody near enough to have a proper face
    h=HO.get(n,()) if hold is None else hold;q=IDLE[(seed*5+len(n))%6] if n!='sumo' else IDLE[0];g=np.random.default_rng(seed+9);b=g.uniform(.2,.9);J=[]
    while b<4.:   # and they shift about
        J.append((b,D(lean=g.uniform(-5,5),hr=g.uniform(-6,6),tw=g.uniform(-5,5),hz=-.012*g.integers(0,3)),1.5));b+=g.uniform(.5,.9)
    K=sorted(list(K)+[z for z in J if all(abs(z[0]-p[0])>.12 for p in K)],key=lambda z:z[0]);return Hunter(n,[(0,D(q,turn=turn))]+K,F if isinstance(F,list) else [(0,F)],G_ or ((0,'relax','relax'),),seed=600+seed,hold=h,up=o.pop('up',UPS.get(n,{}) if h else {}),air=o.pop('air',P(x,y)),lively=o.pop('lively',1.2),**o)
# ================================================================ THE CROSSING
@shot
def i1(T):   # fourteen million people
    cr=Crowd(pack(1,8.6,cut=lambda x,y:y<0 and abs(x)<2.0));a=kid([(0,D(turn=180,hp=-4,lx=-.2,rx=.2))],[(0,'calm')],((0,'relax','relax'),),seed=601,walk=lambda t:D(ph=t*1.05,step=.28,run=0),air=lambda p,t:dict(p,x=0,y=-8.6+.95*t))
    return SeaCam('W_kessen',[a],C((0,(2.2,-24.5,12.5),(.0,3.,.9),24,-3),(T,(.6,-20.5,9.6),(.0,3.,1.3),24,1)),key=lambda t:SPOT(0,-8.6+.95*t,.9,8),pre=lambda im,t,s:cr.pre(im,t,s,mood=lambda i,t:'a' if i%4 else 'c'),post=cool,seed=601,hk=.5,rim=.40)
@shot
def i2(T):   # every face turns
    cr=Crowd(pack(2,0,cut=lambda x,y:y<9.6));N=[('suit',-2.1,8.2,-78,.20),('nurse',-1.05,7.9,70,.34),('cop',.02,8.3,-60,.12),('chef',1.12,7.9,82,.44),('girl',2.15,8.25,-72,.28)]
    B_=[front(n,x,y,tn,[(t0,D(turn=6*(-1)**i,ht=0,hp=-4,bend=3),2.8)],[(0,'calm'),(t0+.06,['stern','shock','stern','greedy','shock'][i])],seed=i,hold=()) for i,(n,x,y,tn,t0) in enumerate(N)]
    return SeaCam('W_kessen',B_,C((0,(-1.5,4.2,1.50),(-.4,8.,1.46),30,-3),(T,(.3,3.9,1.45),(.1,8.,1.46),32,2)),key=COLD(0,8.,1.2),pre=lambda im,t,s:cr.pre(im,t,s,turnto=lambda i,t:(0,0) if t>.15+.35*((i*7)%10)/10 else (40*(-1)**i,9),mood=lambda i,t:'c' if t<.3 or i%3==0 else 'a'),post=cool,seed=602,hk=.6,rim=.35,blur=1.2,near=6.)
@shot
def i3(T):   # so let them look
    y=lambda t:-6.6+1.2*t;cr=Crowd(pack(3,7.4,cut=lambda x,y:y<0 and abs(x)<2.6));a=kid([(0,D(turn=180,hp=-6,lx=-.20,rx=.20)),(1.1,D(hp=-14,sq=1.02),1.4)],[(0,'calm')],((0,'relax','relax'),(1.1,'fist','fist')),seed=603,walk=lambda t:D(ph=.2+t*1.2,step=.32,run=0),air=lambda p,t:dict(p,x=0,y=y(t)))
    return SeaCam('W_kessen',[a],lambda t:(A(-.95+.3*t,y(t)-2.5,.32+.10*t),A(.10,y(t)+4.5,1.75+.1*t),23,-5+3*t),key=lambda t:SPOT(0,y(t),.8,9),pre=lambda im,t,s:cr.pre(im,t,s,mood=lambda i,t:'a' if i%4 else 'c'),post=cool,seed=603,hk=.8,rim=.40)
@shot
def i4(T):   # he isn't running
    cr=Crowd(pack(4,0,cut=lambda x,y:y>-6.6));a=kid([(0,D(turn=176,hp=6,ht=16,lx=-.18,rx=.18)),(.5,D(ht=-14,hp=0),1.3),(1.15,D(ht=0,hp=-8,sq=1.02),1.6)],[(0,'calm'),(1.15,'smirk')],((0,'relax','relax'),(1.1,'fist','fist')),seed=604,walk=lambda t:D(ph=.1+t*1.1,step=.24 if t<1.1 else 0,run=0),air=lambda p,t:dict(p,x=0,y=-1.3+.8*min(t,1.1)))
    def key(t):q=math.sin(t*5.2);return((1.8*q,4.,2.6),(0,-1.,1.1),18,9,(.62,.64,.66))
    return SeaCam('W_kessen',[a],face_cam(a,(.28,2.35,-.12),.05,29,32,-3,2,T),key=key,pre=lambda im,t,s:cr.pre(im,t,s),post=cool,seed=604,hk=.5,rim=.45,blur=1.5,near=3.4)
@shot
def i5(T):   # and they come closer
    cr=Crowd(pack(5,8.6));a=kid([(0,D(turn=150,lx=-.2,rx=.2)),(.45,D(turn=40,ht=20),1.6),(1.05,D(turn=-70,ht=-16),1.6),(1.7,D(turn=-150,ht=0),1.6)],[(0,'calm')],((0,'fist','fist'),),seed=605,air=P(0,0))
    def mv(i,x,y,tn,t):r=math.hypot(x,y);k=1-(.42*min(1,8.6/r))*S01(t/2.1)-.012*math.sin(t*9+i);return x*k,y*k,tn,0
    return SeaCam('W_kessen',[a],lambda t:(A(6.8*math.sin(-.5+.30*t),-6.8*math.cos(-.5+.30*t),7.2-.7*t),A(0,.2,.7),21+1.5*t,-6+4*t),key=lambda t:SPOT(0,0,.85,9),pre=lambda im,t,s:cr.pre(im,t,s,move=mv,mood=lambda i,t:'a'),post=cool,seed=605,hk=.7,rim=.40)
def mayr(K,seed,F=((0,'smile'),),G_=((0,'open','open'),),**o):return viv(mayor_([(0,D(turn=0,lx=-.18,rx=.18,ly=.02,ry=-.02))]+list(K),list(F),G_,seed=seed,lively=o.pop('lively',.6),k=o.pop('k',1.06),**o))
@shot
def i6(T):   # there he is
    my=lambda t:8.0-5.2*S01(t/2.3);cr=Crowd(pack(6,5.6,cut=lambda x,y:y<0 and abs(x)<3.4))
    def mv(i,x,y,tn,t):
        w=1.15*S01((t+.5)/.7);return(x+math.copysign(max(0,w-abs(x)*.55),x or 1),y,tn,0) if y>0 and abs(x)<2.1 else (x,y,tn,0)
    m=mayr([(.15,D(lx=-.62,rx=.62,ly=-.24,ry=-.24,lz=.42,rz=.42,hp=-6),1.6),(1.6,D(lx=-.70,rx=.70,lz=.62,rz=.62,ht=16),1.3),(2.4,D(ht=-14,lz=.5,rz=.5),1.3)],606,[(0,'smile'),(1.7,'laugh'),(2.8,'smile')],walk=lambda t:D(ph=t*1.35,step=.34*(1-S01((t-1.9)/.4)),run=0),air=lambda p,t:dict(p,x=.35,y=my(t)),talk=[(.35,talk('mayor5',.24,3.28))])
    a=kid([(0,D(turn=180,lx=-.2,rx=.2)),(1.9,D(bend=-5,hp=-10),1.2)],[(0,'stern' if 0 else 'worry')],((0,'fist','fist'),),seed=607,air=P(-.62,0))
    return SeaCam('W_kessen',[m,a],C((0,(.75,-2.9,1.30),(.0,8,1.55),27,-2),(2.2,(.55,-2.5,1.28),(.02,6,1.42),33,1),(T,(.50,-2.4,1.28),(.02,6,1.42),35,1)),key=lambda t:SPOT(.35,my(t),.95,9),pre=lambda im,t,s:cr.pre(im,t,s,move=mv,turnto=lambda i,t:(.35,my(t)),mood=lambda i,t:'a' if i%3 else 'c'),post=cool,seed=606,hk=.4,rim=.36)
@shot
def i7(T):   # who's going to miss him?  He pats him on the head like a dog
    cr=Crowd(pack(7,0,cut=lambda x,y:y<9));kp=A(-.34,1.92,0);u_=lambda t:S01((t-.10)/.40)
    m=mayr([(0,D(bend=12,hp=16,lx=-.20,rx=.24)),(.30,D(bend=26,hp=20,hr=8,ht=8),1.4),(1.45,D(hr=-6,bend=30,hp=24),1.2)],608,[(0,'smile'),(1.4,'smirk')],((0,'relax','relax'),(.2,'open','relax')),air=P(.0,2.72),talk=[(.22,talk('mayor5',4.54,5.80))]);b0=m.air
    def air(p,t):
        p=b0(p,t);w_=kp+A(.02,.06,1.60+.035*abs(math.sin(max(0,t-.45)*7.5))*(t<1.75));q=handto(m,dict(p,x=0.,y=2.72,z=0.),w_)
        for i_,c in enumerate('xyz'):p['l'+c]=p['l'+c]*(1-u_(t))+q[i_]*u_(t)
        return p
    m.air=air;a=kid([(0,D(turn=168,hp=-22,lx=-.18,rx=.18,shr=.05)),(.5,D(hz=-.05,shr=.12,hp=-8),3.),(1.3,D(hp=-20,shr=.06,ht=8),1.4)],[(0,'worry'),(.5,'hurt'),(1.1,'worry')],((0,'fist','fist'),),seed=609,air=P(kp[0],kp[1]),lively=.7)
    return SeaCam('W_kessen',[m,a],C((0,(1.30,.10,1.42),(-.16,2.35,1.40),33,3),(T,(1.08,.32,1.38),(-.15,2.35,1.42),36,-2)),key=lambda t:((2.2,-1.4,2.8),(-.1,2.4,1.4),20,9,(.58,.60,.72)),pre=lambda im,t,s:cr.pre(im,t,s,turnto=lambda i,t:(0,2),mood=lambda i,t:'c'),post=lambda im,t,s:vig(hot(im,k=.3),.48),seed=607,hk=.4,rim=.42,blur=1.5,near=4.)
@shot
def i8(T):   # nobody says anything
    cr=Crowd(pack(8,0,cut=lambda x,y:y<9.8));N=[('cabbie',-3.0,8.0),('nurse',-1.75,7.7),('cop',-.55,8.0),('girl',.65,7.7),('gran',1.75,7.55),('biglen',3.0,8.1)]
    kk=[[(.3,D(hp=26),.9)],[(.5,D(ht=34,hp=12),.9)],[(.7,D(hp=22,ht=-16),.8)],[(.9,D(hp=30,shr=.05),.8)],[(1.0,D(ht=-24,hp=-10),1.4),(1.6,D(ht=20),1.4)],[(.6,D(ht=-30,hp=14),.8)]]
    B_=[front(n,x,y,4*(-1)**i,kk[i],[(0,'calm'),(.4+.12*i,['worry','tired','worry','tired','angry','worry'][i])],seed=10+i,hold=()) for i,(n,x,y) in enumerate(N)]
    return SeaCam('W_kessen',B_,C((0,(-2.8,4.7,1.42),(-2.1,8,1.42),31,-1),(T,(2.0,4.5,1.36),(1.6,8,1.34),31,1)),key=COLD(0,8.,1.1),pre=lambda im,t,s:cr.pre(im,t,s,turnto=lambda i,t:(0,0),mood=lambda i,t:'c'),post=lambda im,t,s:vig(im,.42),seed=608,hk=.25,rim=.32,blur=1.3,near=6.)
DARKS=lambda im,t,s:vig(hot(im,k=.35),.46)
@shot
def i9(T):   # we would
    X=lambda t:.0;Y=lambda t:21.5-2.6*S01((t-.2)/1.8);w=hers([(0,D(turn=0,rx=.34,ry=-.30,rz=.10,lx=-.24,lz=.05,hp=16,hr=-10,bend=6)),(.95,D(hp=-6,hr=10,rx=.42,ry=-.46,rz=.46),1.6)],[(0,'smile')],X,Y,611,zf=lambda t:.25+.75*S01((t-1.0)/.25),walk=lambda t:D(ph=t*.9,step=.26 if t<2.0 else 0,run=0),talk=[(1.15,talk('slit5',.24,.94))])
    return SeaCam('W_kessen',[viv(w)],C((0,(-1.0,13.2,.75),(.1,20.5,1.95),25,4),(1.0,(-.7,14.4,.95),(.05,19.8,2.0),32,1),(T,(-.45,15.4,1.30),(.05,18.9,1.98),41,-2)),key=lambda t:((1.5,15.,.5),(0,20.,1.6),24,9,tuple(q*(.25+.75*S01((t-.7)/.5)) for q in(.95,.70,.72))),pre=lambda im,t,s:im*np.array([.42,.40,.56],np.float32),post=DARKS,seed=609,hk=.4,rim=.55)
@shot
def ia(T):   # and me
    h=.34;TPc=[(.36,.30),(-.35,.42)]
    def pos(t):
        u=min(1,t/h);d=max(0,t-h);hop=lambda t0,w,a:a*max(0,(lambda v:4*v*(1-v))((t-t0)/w)) if t0<t<t0+w else 0
        return D(x=.05,y=19.2,z=6.5*(1-u*u)+hop(.72,.3,.5)+hop(1.12,.26,.3),turn=0+(1-u)*200+8*math.sin(t*9),sq=1+(.4*(1-u) if d==0 else -.34*math.exp(-d*9)*math.cos(d*25)),op=.55+.62*E3_((t-.50)/.14),mo=1.7 if .52<t<1.4 else .3,wag=.2,k=1.2)
    br=Brolly(pos);tp=lambda t:[]
    return SeaCam('W_kessen',[],jolt(C((0,(-.8,15.4,.55),(.05,19.2,.98),29,-5),(T,(-.35,15.9,.62),(.05,19.2,1.02),33,3)),[(h,.10),(1.02,.04)]),props=lambda t:br(t),key=lambda t:((-2.5,14.5,4.),(0,19.2,.7),20,10,(.95,.86,.66)),pre=lambda im,t,s:im*np.array([.50,.48,.62],np.float32),post=lambda im,t,s:DARKS(smoke(im,s,ruin((.05,19.1,.05),h,6,.30,3,.7,.6),t,('CFD6F2','9AA2D2','5E66A0')),t,s),seed=610,hk=.6,rim=.4)
@shot
def ib(T):   # and me.  And he has brought the train
    x=lambda t:30.-29.4*E3_(t/1.0);c=lastman([(0,D(turn=-88,bend=46,hp=-30,lx=-.44,rx=.44,ly=-.56,ry=-.56,lz=.05,rz=.05)),(.95,D(turn=-24,bend=16,hp=-20,hr=8,lx=-.50,rx=.50,ly=-.34,ry=-.34,lz=.12,rz=.12),1.8),(1.4,D(hr=-8,turn=-6),1.4)],[(0,'calm')],612,k=2.9,air=lambda p,t:dict(p,x=x(t)-1.2,y=43.2,z=8.62-.62*2.9+1.25,tw=8*math.sin(t*13)*(t<.95)))
    def pre(im,t,s):h=np.asarray(c.B.at['head'][1]) if c.B.__dict__.get('at') else A(x(t),42,13);d=S01((t-.9)/.4);return spotl(im*np.array([.55,.53,.68],np.float32),s,[(tuple(h+A(-.3,-.8,0)),((h[0]-30)*(1-d)-2.*d,40*(1-d)+12*d,9*(1-d)),3.6)],1.1)
    return SeaCam('W_kessen',[viv(c)],jolt(C((0,(-10.5,23.0,10.6),(8.5,43,10.6),24,5),(.9,(-9.3,25.0,10.4),(3.8,43,10.7),27,0),(T,(-7.6,27.5,10.0),(2.6,43,10.8),31,-2)),[(q,.05) for q in(.25,.5,.75)]+[(.98,.09)]),props=lambda t:stock(x(t),6),key=lambda t:((-6,24,17),(x(t)+3,43,10),26,40,(.66,.60,.62)),pre=pre,post=DARKS,seed=611,hk=.8,rim=.5)
def stock(x,n=5,t=0.):return [dict(q,vivid=1) for i in range(n) for q in place3(coach(),A(x+4.9+CP*i,44.,8.62),rz(90),1.)]   # his train, along the bridge
def lineup(t0=lambda i:-9.,seed=620,slide=2.2,K=None):   # all of them.  t0(i): when each one steps into the light
    N=[]
    def st(x,y,i,s):return lambda p,t:dict(p,x=x+s*slide*(1-E3_((t-t0(i))/.24)),y=y,z=p.get('z',0.)*0+.34*max(0,(lambda v:4*v*(1-v))(min(1,max(0,(t-t0(i))/.24))))-(9 if t<t0(i)-.02 else 0))
    N.append(tall([(max(0,t0(0)),D(lx=-.44,rx=.44,lz=.24,rz=.24),2.)],seed,x=-4.1,y=20.4,air=st(-4.1,20.4,0,-1)));N[-1].K[0]=(0,D(turn=6,bend=8))
    N.append(redb([],-2.75,19.4,seed+1,air=st(-2.75,19.4,1,-1)));N.append(watch_([],-1.45,20.2,seed+2,air=st(-1.45,20.2,2,-1)))
    N.append(hers([(0,D(turn=-4,rx=.34,ry=-.26,rz=.16,lx=-.24,ly=-.30,lz=.30,hr=10,bend=6))],[(0,'smile')],0,0,seed+3,ex=st(.0,18.9,3,1)))
    N.append(dolly([],1.05,18.5,seed+4,air=st(1.05,18.5,4,1)));N.append(three([(0,D(turn=-6))],None,2.05,18.8,seed+5,ex=st(2.05,18.8,5,1)))
    N.append(Actor('spider',[(0,D(turn=-4,bend=12,lx=-.34,rx=.34,ly=-.40,ry=-.40,lz=.26,rz=.26,hp=4))],[(0,'smile')],((0,'claw','claw'),),seed=seed+6,k=KK*.86,lively=.8,air=st(3.75,20.2,6,1)))
    return [viv(a) for a in N]
@shot
def ic(T):   # all of them
    tt=[.10,.42,.74,-1,1.10,1.38,1.72];L=lineup(lambda i:tt[i]);q0=lambda t:D(x=.62,y=17.75,turn=4,op=1.06,sq=1+.05*math.sin(t*12),mo=.5 if t<2.2 else 1.5,k=.95,z=.10*abs(math.sin(t*8)));br=Brolly(q0)
    mh=sunk(Actor('kappa',[(0,D(turn=6,lx=-.5,rx=.5,ly=-.2,ry=-.2,lz=.1,rz=.1,hp=-6))],[(0,'calm')],((0,'claw','claw'),),seed=629,k=1.2,air=lambda p,t:dict(p,x=-1.35,y=17.5,z=-2.2+1.35*E3_((t-2.05)/.2))),-.03)
    ny=Nosy(lambda t:((lambda q:[A(10.6,24.,9.5),A(9.4,22.,8.0),A(7.6+.5*q,19.6,6.2),A(6.1+.8*q,18.1,4.3),A(5.0+q,17.5,2.75+.10*math.sin(t*4))])(4.2*(1-S01((t-1.75)/.85))),-18+8*math.sin(t*2),-10,10*math.sin(t*3)),[(0,'smile')],seed=630,k=2.1)
    f=SeaCam('W_kessen',L+[viv(mh)],jolt(C((0,(-4.0,10.6,1.25),(-3.4,19.6,1.95),26,-3),(.9,(-2.4,10.4,1.15),(-1.6,19.4,1.95),25,0),(1.9,(1.0,9.8,1.15),(1.2,19.4,2.0),24,2),(T,(.2,8.2,1.05),(.25,19.4,2.05),23,0)),[(q+.2,.045) for q in tt if q>0]+[(2.2,.06)]),props=lambda t:br(t)+stock(.6,3)+([dict(q,vivid=1) for q in ny.at(t)] if t>1.75 else []),key=lambda t:((-1.,8.5,6.5),(0,19.3,1.2),30,18,(.92,.84,.80)),pre=lambda im,t,s:im*np.array([.52,.50,.64],np.float32),post=lambda im,t,s:DARKS(smoke(im,s,sum([ruin((x,19.2,.05),q+.2,3,.24,i,.5,.5) for i,(q,x) in enumerate(zip(tt,(-4.1,-2.75,-1.45,0,1.05,2.05,3.75))) if q>0],[]),t,('CFD6F2','9AA2D2','5E66A0')),t,s),seed=612,hk=.6,rim=.5);return f
def above(a,z):   # only what stands higher than the bridge
    f=a.at
    def at(t,dt=1/30):
        o=[]
        for q in f(t,dt):v=q['v'].copy();v[:,2]=np.maximum(v[:,2],z);o.append(dict(q,v=v,lines=[l for l in q['lines'] if np.asarray(l[0])[:,2].min()>z]))
        return o
    a.at=at;return a
@shot
def id(T):   # and somebody stands up behind the city
    L=lineup();w=above(viv(giant([(0,D(hp=30,bend=24)),(1.25,D(hp=8,bend=10,lx=-.58,rx=.58,lz=.12,rz=.12),1.)],641,x=2.,y=78,z=lambda t:-58+31*S01((t-.35)/1.15),k=31.)),13.6)
    m=mayr([(0,D(turn=0)),(.25,D(turn=176,bend=-4,hp=-10),1.6),(1.3,D(hp=-26,bend=-12,lx=-.3,rx=.3),1.2)],642,((0,'smile'),),air=P(-1.5,2.6));cr=Crowd(pack(9,0,cut=lambda x,y:abs(x)<5.6 or y<3 or y>17))
    return SeaCam('W_kessen',L+[w,m],jolt(C((0,(-.2,-2.4,1.30),(.2,19,3.8),23,-2),(1.0,(-.1,-2.9,1.10),(.3,19,6.0),21,0),(T,(.1,-3.8,.80),(.4,19,7.4),18.5,3)),[(.4+.24*i,.06) for i in range(6)]),props=lambda t:stock(.6,3),key=lambda t:((-1.,8.5,7.5),(0,19.3,1.6),30,24,(.80,.74,.76)),pre=lambda im,t,s:cr.pre(im*np.array([.72,.70,.80],np.float32),t,s,turnto=lambda i,t:(0,19) if t>.2 else (0,0),mood=lambda i,t:'c' if t<.8 else 'b'),post=cool,seed=613,hk=.7,rim=.42)
@shot
def ie(T):   # and everybody runs
    cr=Crowd(pack(10,0,cut=lambda x,y:y<6.));N=[('cop',-1.9,6.8),('chef',.4,7.6),('nurse',2.2,7.0),('sumo',-.6,9.2),('cabbie',3.4,9.),('suit',-3.6,8.6),('idol',1.6,10.4),('biglen',-2.4,11.)]
    B_=[chaser(n,x,y,3.4,40+i,turn=6*math.sin(i*2),face=['scared','shout','shock'][i%3]) for i,(n,x,y) in enumerate(N)]
    for h in B_:h.up=dict(l=(-.36,-.14,.80),r=(.36,-.14,.80));h.hold=()
    return SeaCam('W_kessen',B_,C((0,(-.6,-1.6,.55),(.1,8,2.0),25,-6),(T,(.5,-2.6,.65),(.1,7,1.7),23,6)),key=COLD(0,5.,1.2),pre=lambda im,t,s:cr.pre(im,t,s,move=lambda i,x,y,tn,t:(x+.4*math.sin(t*5+i),y-3.2*t*(.8+.4*((i*3)%7)/7),0,.10*abs(math.sin(t*11+i))),mood=lambda i,t:'b' if int(t*6.5+i*.37)%2 else ('c' if i%3 else 'a'),bounce=.14,rock=5.5,lights=0.),post=cool,seed=614,hk=1.2,rim=.32)
@shot
def ig(T):   # look at HIM
    L=[viv(hers([(0,D(turn=0,rx=.34,ry=-.26,rz=.16,lx=-.24,ly=-.30,lz=.30,hr=10))],[(0,'smile')],-2.3,9.6,651)),viv(tall([(0,D(turn=4,bend=8))],652,x=-4.4,y=13.5))];m=mayr([(0,D(turn=-30,lx=-.24,rx=.24)),(1.9,D(turn=-44,bend=-10,hp=-6,lx=-.36,rx=.36,ly=-.3,ry=-.3,lz=.2,rz=.2),2.2)],653,((0,'smile'),(1.95,'smirk')),air=P(2.15,2.9))
    a=kid([(0,D(turn=8,hp=-6,lx=-.36,rx=.36,ly=-.30,ry=-.30,lz=.22,rz=.22)),(.7,D(ht=-20),1.6),(1.72,D(turn=20,ht=36,hp=-4,rx=.30,ry=.10,rz=.0,lx=-.24,ly=.0,lz=-.02),1.4),(1.86,D(turn=34,ht=6,lx=-.22,ly=.10,lz=.0,rx=.74,ry=-.20,rz=.50,bend=8),4.)],[(0,'shout'),(1.0,'angry'),(1.75,'shout'),(2.75,'angry')],((0,'open','open'),(1.75,'fist','point')),seed=650,air=P(0,1.6),talk=[(.18,talk('inky6',.16,1.10)),(1.80,talk('inky6',1.92,2.96))])
    cr=Crowd(pack(12,0,cut=lambda x,y:y<15 or abs(x)<3))
    return SeaCam('W_kessen',L+[m,a],jolt(C((0,(-.55,-1.6,1.05),(-.05,2.,1.12),31,-4),(1.7,(-.35,-1.3,1.05),(-.05,2.,1.14),33,-2),(1.95,(.85,-2.3,1.05),(.95,2.6,1.12),29,3),(T,(.90,-2.0,1.05),(1.0,2.6,1.14),31,4)),[(1.90,.07)]),key=lambda t:((-2.6,-2.5,4.),(.6,2.2,1.),26,14,(.60,.62,.68)),pre=lambda im,t,s:cr.pre(im,t,s,turnto=lambda i,t:(2.1,2.9) if t>2. else (0,8),mood=lambda i,t:'c'),post=cool,seed=615,hk=.7,rim=.42)
def stream(im,s,P_,t,t0,n=26,cl='FFC46A',w=1.):   # light going somewhere
    if t<t0:return im
    Q=[pj(s,p) for p in bez(P_,40)]
    if not all(Q):return im
    def f(c):
        u1=min(1,(t-t0)/.35)
        for i in range(n):
            u=((t-t0)*1.5+i/n)%1
            if u>u1:continue
            j=int(u*38);p,z=Q[j];q=Q[j+1][0];o=V(math.sin(i*2.4+t*9)*12,math.cos(i*3.1+t*8)*12)*(math.sin(u*3.14));r=(4.+3*math.sin(i*1.9))*w*4/max(1.5,z)*1.6;c.drawPath(taper([p+o-(q-p)*2.6,p+o,p+o+(q-p)*1.2],[.5,r,.5]),fillp('FFF2C8'));c.drawCircle(p.x() if callable(getattr(p,'x',None)) else p[0]+o[0],p.y() if callable(getattr(p,'y',None)) else p[1]+o[1],r*2.6,skia.Paint(Color4f=skia.Color4f(1.,.66,.28,.30),AntiAlias=True,BlendMode=skia.BlendMode.kPlus))
    return over(im,f)
@shot
def ih(T):   # the jar
    off=.62;a=kid([(0,D(turn=-8,lx=-.14,ly=-.44,lz=.42,rx=.20,ry=-.12,hp=8,ht=10)),(.40,D(rx=.02,ry=-.42,rz=.36),2.4),(.66,D(rx=.42,ry=-.30,rz=.52,lz=.52,hp=-22,turn=20),2.6)],[(0,'calm'),(.66,'smirk')],((0,'fist','relax'),(.4,'fist','fist'),(.66,'fist','open')),seed=655,air=P(-.55,1.8));J=heldjar(a)
    w=viv(tall([(0,D(turn=-6,bend=20,hp=16)),(.9,D(bend=-8,hp=-22,lx=-.62,rx=.62,lz=.42,rz=.42,sq=1.05),1.),(1.85,D(sq=1.09,hp=-30),1.)],656,x=1.7,y=7.2));cr=Crowd(pack(13,0,cut=lambda x,y:y<9))
    def post(im,t,s):
        p=J.st.get('p')
        if p is None:return cool(im,t,s)
        h=np.asarray(w.B.at['head'][1]);im=flame(im,s,p,.95*(1-S01((t-1.4)/.7)*.7),t)
        im=stream(im,s,[p+A(0,0,.10),p+A(.25,.4,.75),h+A(-.5,-.9,-.35),h+A(0,-.12,.0)],t,off);return vig(hot(im*(1-.42*S01((t-1.1)/1.2)),k=.4),.42)
    return SeaCam('W_kessen',[a,w],C((0,(-1.05,-2.1,1.0),(-.30,2.,1.32),31,3),(.62,(-.95,-1.8,.95),(-.20,2.2,1.45),30,1),(1.3,(-.8,-2.7,.75),(.55,5.,1.95),27,-1),(T,(-.5,-2.0,.75),(.85,6.,2.15),30,-4)),props=lambda t:[J(t)] if a.B.__dict__.get('at') else [],lights=lambda t:[(-.7,1.4,1.2,2.6,'FFB45A'),(1.6,6.4,2.8,3.4*S01((t-off)/.5)+.01,'FFB45A')],key=lambda t:((-2.6,-2.5,4.),(.2,2.6,1.),26,12,(.56,.54,.56)),pre=lambda im,t,s:cr.pre(im,t,s,turnto=lambda i,t:(1,4),mood=lambda i,t:'c'),post=post,seed=616,hk=.5,rim=.45)
@shot
def ii(T):   # every light but one
    cr=Crowd(pack(14,5.8,cut=lambda x,y:y<0 and abs(x)<1.6));m=mayr([(0,D(turn=10)),(.8,D(turn=-60,ht=-30),1.6),(1.4,D(turn=40,ht=30),1.6),(1.9,D(turn=0,ht=0),1.6)],660,((0,'smile'),),air=P(0,1.));fr=lambda t:62-60*S01((t-.10)/1.55);dk=lambda t:S01((t-.2)/1.4)
    def pre(im,t,s):
        im=two('W_yamiyo',lambda d,t:(d-fr(t))/5.+.5)(im,t,s);k=dk(t);return cr.pre(im,t,s,mood=lambda i,t:'c' if t>.7 or i%3==0 else 'a',turnto=lambda i,t:(0,1),tint=(.80-.46*k,.82-.44*k,1.08-.38*k),lights=.5*(1-k))
    return SeaCam('W_kessen',[m],C((0,(-4.2,-20.5,12.5),(0,6,3.2),23,3),(T,(-1.5,-15.5,8.6),(0,4,2.0),23,-1)),key=lambda t:SPOT(0,1.,1.35*(.6+.4*dk(t)),7),pre=pre,post=lambda im,t,s:vig(spotl(im,s,[((.3,-.2,15),(0,1,0),1.9)],.35*dk(t)),.40),seed=617,hk=.4,rim=.40)
@shot
def ij(T):   # she puts her hands on the road
    w=viv(three([(0,D(turn=-14,hz=-.30,bend=16,hp=4,lx=-.22,rx=.22,ly=-.36,ry=-.36,lz=.08,rz=.08)),(.45,D(hz=-.46,bend=46,hp=6,lx=-.24,rx=.24,ly=-.56,ry=-.56,lz=-.56,rz=-.56,lay=.06,ray=.06,rap=-30,lap=-30),2.6),(1.5,D(ht=18,hp=-20),1.2)],None,.05,1.6,661,G_=((0,'open','open'),)));go=.62
    fr=lambda t:1.6+34*max(0,t-go)**1.6
    def pre(im,t,s):return two('W_kagami',lambda d,t:((fr(t)-np.abs(d-3.4)*1.)/1.6+.0)*(t>go))(im,t,s)
    def post(im,t,s):
        im=over(im,lambda c:[wring(c,s,.05,1.0,.3+15*S01((t-go-.16*i)/1.5),['FFFFFF','CFE0FF','9ABCFF','BFD4FF'][i],1-(t-go-.16*i)/1.5) for i in range(4) if t>go+.16*i]+[splash(c,s,(q,1.0,.02),t-go,2.0,10,i,.42) for i,q in enumerate((-.2,.3))]);return vig(im,.42)
    return SeaCam('W_yamiyo',[w],jolt(C((0,(-1.1,-2.3,.60),(.05,1.6,.52),32,3),(go,(-1.0,-2.0,.46),(.05,1.5,.40),34,0),(T,(-1.0,-3.2,.72),(.0,5,1.15),25,-2)),[(go,.05)]),key=lambda t:((-1.8,-3.,5.),(0,1.6,.4),22,12,(.72,.78,.98)),pre=pre,post=post,seed=618,hk=.4,rim=.5)
def wring(c,s,x,y,r,cl,al):   # one ring of water, thinner as it goes
    P_=[pj(s,(x+r*math.cos(a),y+r*math.sin(a),.012)) for a in np.linspace(0,6.283,65)[:-1]]
    if al<=0 or not all(P_) or min(q[1] for q in P_)<.6:P_=[q for q in P_ if q and q[1]>.8];cl_=0
    else:cl_=1
    if al>0 and len(P_)>6:c.drawPath(spline([q[0] for q in P_],bool(cl_)),strk(cl,max(1.5,11*al),.85*al))
def mirrorman(K,seed,x,y,F=((0,'smile'),),G_=((0,'relax','relax'),),**o):   # what you see, and what's there
    a=mayr(K,seed,F,G_,air=P(x,y),**dict(o));b=mayr(K,seed,F,G_,air=P(x,y),**dict(o));z=nobody_(b.K,b.F,b.G,seed=seed,air=P(x,y),lively=b.L if hasattr(b,'L') else .6,k=1.06) if 0 else None
    c=nobody_([(0,D(turn=0,lx=-.18,rx=.18,ly=.02,ry=-.02))]+list(K),[(0,'calm')],G_,seed=seed,air=P(x,y),lively=o.get('lively',.6),k=1.06)
    fa=a.at;fc=c.at;a.at=lambda t,dt=1/30:[dict(q,only='r') for q in fa(t,dt)];c.at=lambda t,dt=1/30:[dict(q,only='m',vivid=1) for q in fc(t,dt)];return [a,c]
@shot
def ik(T):   # mirrors only show what's there.  In, down, and over, until the road is the right way up
    M=mirrorman([(0,D(hp=0)),(1.1,D(hp=16,ht=6),1.),(2.3,D(hp=26,bend=6),.8)],662,.0,3.2,((0,'smile'),(1.9,'worry')));cr=Crowd(pack(15,0,cut=lambda x,y:math.hypot(x,y-3.2)<6.2 or y<4))
    def post(im,t,s):
        u=S01((t-.9)/.8);m=getattr(s,'mk',None)
        if m is not None:m=m[...,:1];im=im*(1+m*(.95*u))+m*u*np.array([.03,.03,.05],np.float32)
        return vig(im,.40)
    return LCam('W_kagami',M,C((0,(-.35,-3.6,1.35),(.0,3.2,1.25),30,0),(.75,(-.25,-2.6,1.25),(.0,3.2,.95),32,0),(1.55,(-.06,-1.4,1.40),(.0,3.2,-1.30),50,120),(2.0,(.0,-1.1,1.40),(.0,3.2,-1.62),66,182),(T,(.0,-.9,1.40),(.0,3.2,-1.66),76,179)),key=lambda t:SPOT(0,3.2,1.3,8),pre=lambda im,t,s:cr.pre((lambda a_,u:a_ if u<=0 else a_+(CLD['W_sorakagami'].pre(im,t,s,pj,over)-a_)*u)(CLD['W_kagami'].pre(im,t,s,pj,over),S01((t-.80)/.55)),t,s,turnto=lambda i,t:(0,3.2),mood=lambda i,t:'c',tint=(.40,.44,.80),lights=0.,mir=.8),post=post,seed=619,hk=.15,rim=.42)
@shot
def il(T):   # they look down.  they look up
    cr=Crowd(pack(16,0,cut=lambda x,y:y<9.6),lights=0.);N=[('cop',-1.7,7.9),('nurse',-.55,7.6),('suit',.6,7.9),('girl',1.7,7.6)];up=[1.05,1.18,.98,1.26]
    B_=[front(n,x,y,3*(-1)**i,[(.05,D(hp=34,bend=8),2.),(up[i],D(hp=-8,bend=-8,shr=.08,lx=-.26,rx=.26,ly=-.3,ry=-.3,lz=.2,rz=.2),3.)],[(0,'worry'),(up[i]+.04,['shock','scared','shock','scared'][i])],seed=20+i,hold=(),lively=1.) for i,(n,x,y) in enumerate(N)]
    return SeaCam('W_kagami',B_,C((0,(-.7,4.2,1.15),(-.1,7.9,1.28),32,-3),(1.0,(-.3,4.1,1.2),(.0,7.9,1.32),33,0),(T,(.0,4.6,1.3),(.0,7.9,1.38),35,2)),key=lambda t:((0,3.6,.35),(0,7.8,1.3),30,9,(.66,.74,1.0)),pre=lambda im,t,s:cr.pre(im,t,s,turnto=lambda i,t:(0,3.2),mood=lambda i,t:'c' if t<1.1+.02*(i%9) else 'b' if i%3==0 else 'c',tint=(.44,.48,.86),lights=0.),post=lambda im,t,s:vig(im,.42),seed=620,hk=.4,rim=.40,blur=1.1,near=5.6)
MASK=[None]
def mask2(im,s,p,ro,k=1.,sq=1.,al=1.,near=None):   # the face, on its own
    if MASK[0] is None:
        q=cv2.cvtColor(cv2.imread('tex/w_mask.webp',-1),cv2.COLOR_BGRA2RGBA).astype(np.float32);q[...,:3]*=q[...,3:]/255;MASK[0]=skia.Image.fromarray(np.clip(q,0,255).astype(np.uint8).copy(order='C'),colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
    a=pj(s,p)
    if a is None:return im
    (q,z)=a;x,y=(q.x(),q.y()) if callable(getattr(q,'x',None)) else (q[0],q[1]);h=.335*k/z*s.l/18*960;I=MASK[0];w=h*I.width()/I.height()
    def f(c):c.save();c.translate(x,y);c.rotate(ro);c.scale(1,sq);c.drawImageRect(I,skia.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),skia.Paint(AntiAlias=True));c.restore()
    o=over(im,f);return im+(o-im)*al
@shot
def im(T):   # one thread
    go=1.12;m=mayr([(0,D(turn=0,hp=4)),(.45,D(ht=16),1.2),(.8,D(ht=-10,hr=4),1.2)],665,((0,'smile'),(.5,'smirk'),(.85,'smile')),air=lambda p,t:dict(p,x=0,y=3.2,z=0 if t<go else -9),lively=.5);b=viv(nobody_([(0,D(turn=0,hp=-6,lx=-.18,rx=.18)),(go+.25,D(hp=16,bend=-8,lx=-.44,rx=.44,ly=-.3,ry=-.3,lz=.5,rz=.5),2.2)],[(0,'calm')],((0,'open','open'),),seed=665,k=1.06,lively=1.2,air=lambda p,t:dict(p,x=0,y=3.2,z=-9 if t<go else 0)))
    cr=Crowd(pack(17,0,cut=lambda x,y:y<9),lights=0.);hd=[None];fc_=[A(0,3.05,1.72)]
    def props(t):   # her scissors come in from the side, and close
        cl=S01((t-.92)/.16);x=.94+1.3*(1-E3_((t-.35)/.3))+1.6*S01((t-1.35)/.25);o=A(x,2.95,1.70);R_=ry(82);return [dict(q,vivid=1) for q in place3(BIGS(1),o,R_@ry(12*(1-cl)+1),.62)+place3(BIGS(-1),o,R_@ry(-12*(1-cl)-1),.62)]
    def post(im,t,s):
        im=vig(im,.44)
        if t<go:
            h=np.asarray(m.B.at['head'][1]);F=np.asarray(m.B.at['head'][0]);fc_[0]=h+F@A(0,-.13,.095)*1.06;a=pj(s,h+F@A(.082,-.07,.065));bb=pj(s,h+F@A(.60,-.10,-.02))
            if a and bb:im=over(im,lambda c:c.drawPath(taper(resamp([a[0],(a[0]+bb[0])*.5+V(0,14*math.sin(t*9)),bb[0]],12),[2.2,2.8,1.6]),fillp('E8304A')))
            return im
        u=t-go
        if hd[0] is None:hd[0]=np.asarray(m.B.at['head'][1])*A(1,1,0)+A(0,-.12,1.62) if 0 else fc_[0]
        p=hd[0]+A(.10*u,-.35*u,-.5*max(0,u-.18)*2-3.6*max(0,u-.18)**2);return mask2(im,s,p,-3+70*max(0,u-.16)+12*math.sin(max(0,u-.10)*9)*min(1,u*4),.70+.10*S01(u/.3),1-.25*min(1,u))
    return SeaCam('W_kagami',[m,b],jolt(C((0,(-.35,1.0,1.60),(.0,3.1,1.70),46,3),(go,(-.15,1.25,1.62),(.0,3.1,1.68),50,-1),(T,(-.10,.6,1.50),(.0,3.1,1.45),40,-3)),[(go,.03)]),props=props,key=lambda t:((-1.6,-.6,2.5),(0,3.2,1.6),20,9,(.80,.78,.84)),pre=lambda im,t,s:cr.pre(im,t,s,turnto=lambda i,t:(0,3.2),mood=lambda i,t:'c',tint=(.40,.44,.80),lights=0.),post=post,seed=621,hk=.35,rim=.45,blur=1.6,near=3.4)
@shot
def io(T):   # it floats
    go=.36;M=mirrorman([(0,D())],667,0,3.6)
    b=viv(nobody_([(0,D(turn=0,lx=-.44,rx=.44,ly=-.3,ry=-.3,lz=.4,rz=.4,hp=30)),(.9,D(bend=20,hp=40,lz=.1,rz=.1),1.2)],[(0,'calm')],((0,'open','open'),),seed=668,k=1.06,air=P(.25,3.9)))
    def post(im,t,s):
        u=max(0,t-go);z=max(.02,1.6-1.6*(t/go)**2) if t<go else .02+.012*math.sin(u*5);im=mask2(im,s,A(.0+.05*u,1.0-.04*u,z),(-60+60*t/go) if t<go else 9*math.sin(u*2.2)*math.exp(-u*.5)-4*u,1.05,1. if t<go else .52+.04*math.sin(u*5))
        im=over(im,lambda c:[wring(c,s,.02,1.0,.22+2.6*S01((t-go-.22*i)/1.4),'DCE8FF',.8-(t-go-.22*i)/1.4) for i in range(6) if t>go+.22*i]+[splash(c,s,(q,1.0,.02),t-go,1.7,10,i,.40) for i,q in enumerate((-.1,.12))]);return vig(im,.44)
    return SeaCam('W_kagami',[b],jolt(C((0,(-.55,-.75,.62),(.02,1.1,.18),34,4),(T,(-.30,-.45,.74),(.03,1.2,.24),36,-3)),[(go,.03)]),key=lambda t:SPOT(.1,2.4,1.2,10),post=post,seed=622,hk=.3,rim=.42,blur=1.4,near=3.2)
@shot
def ip(T):   # he was scared of being seen
    b=viv(nobody_([(0,D(turn=0,hp=20,lx=-.12,rx=.12,ly=-.36,ry=-.36,lz=.62,rz=.62)),(.55,D(turn=-64,lx=-.36,rx=.10,lz=.40),2.),(1.05,D(turn=58,lx=-.10,rx=.36,rz=.40,lz=.62),2.),(1.55,D(turn=10,lx=-.10,rx=.10,lz=.64,rz=.64,bend=26,hp=30,hz=-.10),2.)],[(0,'calm')],((0,'open','open'),),seed=670,k=1.06,air=P(0,3.2),lively=1.5));cr=Crowd(pack(18,5.4,cut=lambda x,y:y<3 and abs(x)<3.4))
    def pre(im,t,s):return cr.pre(im,t,s,turnto=lambda i,t:(0,3.2),mood=lambda i,t:'a',tint=(.62,.66,1.0),lights=.75)
    return SeaCam('W_kagami',[b],lambda t:(A(3.0*math.sin(-.55+.45*t),3.2-3.9*math.cos(-.55+.45*t),1.45-.1*t),A(0,3.2,1.22),29,-4+3*t),key=lambda t:((2.2*math.sin(t*6),-1.5,2.),(0,3.2,1.2),20,10,(.80,.82,.88)),pre=pre,post=lambda im,t,s:vig(im,.40),seed=623,hk=.5,rim=.45)
@shot
def iq(T):   # fourteen million people take one step
    st=(.38,1.0);cr=Crowd(pack(19,0,cut=lambda x,y:y<9.));w=lambda t:sum(.62*S01((t-q+.16)/.20) for q in st);N=[('gran',.0,7.9),('cop',-1.3,8.2),('nurse',1.3,8.2),('chef',-2.6,8.5),('biglen',2.7,8.5),('girl',-3.8,8.9),('suit',3.9,8.9)]
    B_=[front(n,x,y,0,[(.02,D(lx=-.24,rx=.24,ly=-.08,ry=-.08,lz=.0,rz=.0,hp=6,bend=4),3.)],'stern' if n!='gran' else 'angry',seed=30+i,G_=((0,'fist','fist'),),hold=(),walk=lambda t:D(ph=w(t)/1.24+.02,step=.30,run=0),air=lambda p,t,x=x,y=y:dict(p,x=x,y=y-w(t))) for i,(n,x,y) in enumerate(N)]
    return SeaCam('W_kagami',B_,jolt(C((0,(-.5,3.2,.42),(.0,8,1.30),25,-3),(T,(.2,3.0,.46),(.0,8,1.25),26,2)),[(q+.05,.10) for q in st]),key=lambda t:((0,2.,2.6),(0,8.,1.),36,14,(.66,.70,.86)),pre=lambda im,t,s:cr.pre(im,t,s,move=lambda i,x,y,tn,t:(x,y-w(t),0,.10*math.sin(math.pi*min(1,max(0,min(abs(t-q)/.16 if abs(t-q)<.16 else 1 for q in st)*-1+1)))),mood=lambda i,t:'a',tint=(.60,.64,1.),lights=.5,bounce=.0),post=lambda im,t,s:vig(over(im,lambda c:[ringw(c,s,(x,y-w(t)-.1,0),t-q-.05,1.6,'CFE0FF',.5,.02) for q in st for n,x,y in N]),.40),seed=624,hk=.5,rim=.36)
@shot
def ir(T):   # please don't look at me
    k_=lambda t:1.06-.46*S01((t-.4)/2.4);b=nobody_([(0,D(turn=8,bend=26,hp=30,lx=-.10,rx=.10,ly=-.34,ry=-.34,lz=.60,rz=.60,hz=-.08)),(.9,D(turn=-10,hz=-.30,bend=30,shr=.1,lap=0),1.),(1.8,D(hz=-.42,bend=36,hp=36,rx=.34,ry=-.60,rz=.34),1.2)],[(0,'calm')],((0,'open','open'),),seed=672,k=1.06,air=P(0,3.2),lively=1.8);viv(b);fa=b.at
    def at(t,dt=1/30):
        k=k_(t)/1.06;o=A(0,3.2,0);return [dict(q,v=((q['v']-o)*k+o).astype(np.float32),lines=[((l-o)*k+o,n,w) for l,n,w in q['lines']],k=q.get('k',1.)*k) for q in fa(t,dt)]
    b.at=at;cr=Crowd(pack(20,4.4,cut=lambda x,y:y<2 and abs(x)<2.2))
    return SeaCam('W_kagami',[b],C((0,(-1.4,-.6,1.55),(0,3.2,1.05),30,3),(T,(-.7,-2.0,4.3),(0,3.3,.45),27,-3)),key=lambda t:SPOT(0,3.2,1.25,7-1.5*t/T),pre=lambda im,t,s:cr.pre(im,t,s,move=lambda i,x,y,tn,t:(x*(1-.10*S01(t/2.5)),3.2+(y-3.2)*(1-.10*S01(t/2.5)),tn,0),turnto=lambda i,t:(0,3.2),mood=lambda i,t:'a' if i%4 else 'c',tint=(.50,.54,.92),lights=.4),post=lambda im,t,s:vig(im,.46+.2*t/T),seed=625,hk=.4,rim=.45)
# ---- every face he ever took
FC_=[]
def faces_(im,s,L,t,hide=True):   # paper birds with smiles on.  L: (point, size, spin, flap phase, which)
    if not FC_:
        for i in range(24):q=cv2.cvtColor(cv2.imread(f'tex/w_fly{i}.webp',-1),cv2.COLOR_BGRA2RGBA).astype(np.float32);q[...,:3]*=q[...,3:]/255;FC_.append(skia.Image.fromarray(np.clip(q,0,255).astype(np.uint8).copy(order='C'),colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType))
    Q=[]
    for p,h,ro,ph,i in L:
        a=pj(s,p)
        if a and a[1]>.8:Q.append((a[1],a[0],h,ro,ph,i))
    Q.sort(key=lambda q:-q[0])
    def f(c):
        for z,q,h,ro,ph,i in Q:
            x,y=(q.x(),q.y()) if callable(getattr(q,'x',None)) else (q[0],q[1]);H_=h/z*s.l/18*960;w=H_*.77;I=FC_[i%24];fl=.55+.45*math.sin(ph)
            if H_<4 or not(-300<x<2220 and -300<y<1380):continue
            c.save();c.translate(x,y);c.rotate(ro)
            for sd in(-1,1):   # folded down the middle, and flapping
                c.save();c.scale(max(.12,fl),1.);c.skew(0,sd*.42*(1-fl));c.clipRect(skia.Rect.MakeLTRB(-w/2-1 if sd<0 else -.6,-H_/2,.6 if sd<0 else w/2+1,H_/2));c.drawImageRect(I,skia.Rect.MakeLTRB(-w/2,-H_/2,w/2,H_/2),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),skia.Paint(AntiAlias=True,ColorFilter=skia.ColorFilters.Blend(skia.Color(20,10,50,int(70*(1-fl))),skia.BlendMode.kSrcATop) if sd>0 else None));c.restore()
            c.restore()
    return over(im,f)
@shot
def it(T):   # the frames can't hold them
    go=.42;g=np.random.default_rng(7);L=[]
    for i in range(330):a=math.radians(g.uniform(-60,240));z=g.uniform(1.4,12);L.append((A(12.6*math.cos(a),12.6*math.sin(a),z),go+.55*g.random()+.02*(12-z),A(-math.cos(a)*g.uniform(6,11),-math.sin(a)*g.uniform(3,8)-g.uniform(3,9),g.uniform(1.,5.)),g.uniform(-160,160),g.uniform(12,20),g.uniform(0,6),i))
    def post(im,t,s):
        Q=[(p+v*max(0,t-t0)+A(.5*math.sin(t*4+ph),0,0),1.35,sp*max(0,t-t0),ph+w*t,i) for p,t0,v,sp,w,ph,i in L if t>t0];im=faces_(im,s,Q,t)
        return vig(hot(rush(im,t,14,5,.25) if t>go else im,k=.4),.40)
    return LCam('W_faces',[],jolt(C((0,(-1.2,1.0,2.6),(-.4,9,4.6),23,-4),(go,(-1.0,.4,2.6),(-.2,9,4.8),22,-2),(T,(.6,-4.2,2.4),(.0,8,4.6),19,5)),[(go+.09*i,.07) for i in range(10)]),pre=two('W_karappo',lambda d,t:(t-go-.12)/.5*np.ones_like(d)+.25*np.sin(d*3.)),lights=lambda t:[(0,4,6,14,'FFB07A')] if t>go else [],post=post,seed=626,hk=.9,rim=.3)
@shot
def iu(T):   # and everybody gets their own back
    g=np.random.default_rng(11);L=[(g.uniform(-20,20),2+60*g.random()**1.5,g.uniform(-14,4),g.uniform(6,12),g.uniform(-30,30),g.uniform(9,15),g.uniform(0,6),i) for i in range(430)];fr=lambda t:2+75*S01((t-1.15)/1.2)
    def post(im,t,s):
        Q=[(A(x+1.6*math.sin(t*1.8+ph)+x*.12*t,y+1.5*t,z+v*t+.35*math.sin(ph+w*t)),2.1,r+16*math.sin(t*3+ph),ph+w*t,i) for x,y,z,v,r,w,ph,i in L];Q=[q for q in Q if q[0][2]>1.];return vig(hot(faces_(im,s,Q,t),k=.3),.30)
    a=kid([(0,D(turn=180,hp=-30,lx=-.22,rx=.22))],[(0,'wow')],((0,'open','open'),),seed=680,air=P(-.7,-7.2));cr=Crowd(pack(21,0,cut=lambda x,y:y<-3 or abs(x)<1.2))
    return SeaCam('W_yamiyo',[a],C((0,(.6,-11.5,1.5),(.2,20,7.5),22,-3),(T,(-.3,-13.0,1.9),(.0,20,8.4),20,3)),key=lambda t:SPOT(-.7,-7.2,.7,10),pre=lambda im,t,s:cr.pre(two('W_akari',lambda d,t:(fr(t)-d)/6.*(t>1.1))(im,t,s),t,s,turnto=lambda i,t:(0,60),mood=lambda i,t:'c' if i%3 else 'b',tint=(.50+.3*S01(t-1.2),.54+.28*S01(t-1.2),.9+.15*S01(t-1.2)),lights=0.),post=post,seed=627,hk=.6,rim=.5)
@shot
def iv(T):   # and he goes out like a candle
    out=1.18;b=nobody_([(0,D(turn=0,hz=-.40,bend=30,hp=30,lx=-.14,rx=.14,ly=-.34,ry=-.34,lz=.5,rz=.5))],[(0,'calm')],((0,'open','open'),),seed=683,k=1.06,air=P(0,3.2),lively=1.8);viv(b);fa=b.at;k_=lambda t:max(.02,.42*(1-S01(t/1.15))+.05*math.sin(t*31)*(t<1.1))
    def at(t,dt=1/30):
        k=k_(t);o=A(0,3.2,0);f=fa(t,dt);return [dict(q,v=((q['v']-o)*np.array([k,k,k*1.25])+o+(A(0,-9,-9) if t>out else 0)).astype(np.float32),lines=[],k=q.get('k',1.)*k) for q in f]
    b.at=at
    def post(im,t,s):
        im=flame(im,s,A(0,3.15,.62*k_(t)*2.6+.05),.55*k_(t)*2.6*(1+.2*math.sin(t*40)),t) if t<out else im;u=t-out
        if u>0:
            def f(c):   # one thread of smoke
                P_=[pj(s,A(.05*math.sin(q*5+t*4)*q*1.4,3.15,.05+q*min(1.5,u*2.2)))[0] for q in np.linspace(0,1,16)];c.drawPath(taper(P_,[1,5,8,5,.5]),fillp('B8C2E8',.75*max(0,1-u/1.1)))
            im=over(im,f)
        return vig(im*(1-.35*S01((t-out)/.12)),.5)
    return SeaCam('W_kagami',[b],C((0,(-.55,.2,.50),(0,3.2,.42),34,3),(T,(-.25,.9,.42),(0,3.2,.36),40,-1)),lights=lambda t:[(0,3.0,.5,2.2,'FFB45A')] if t<out else [],key=lambda t:SPOT(0,3.2,.9 if t<out else .15,6),post=post,seed=628,hk=.25,rim=.4)
# ================================================================ THE SUN
def mixh(a,b,u):return ''.join('%02X'%int(int(a[i:i+2],16)*(1-u)+int(b[i:i+2],16)*u) for i in(0,2,4))
def gone(a,t0):   # they brighten, and then they're light
    f0=a.at
    def at(t,dt=1/30):
        o=f0(t,dt);u=S01((t-t0+.42)/.42)
        if t>t0:return [dict(q,v=q['v']+np.array([0,0,-60],np.float32),lines=[]) for q in o]
        if u<=0:return o
        r=[]
        for q in o:c=q.get('cols') or q['part'].cols;r.append(dict(q,cols=tuple(mixh(x,'FFF6D2',u) if isinstance(x,str) else x for x in c)) if isinstance(c[0],str) else q)
        return r
    a.at=at;return a
def motes(im,s,L,t,n=46,hh=1.8,w=.4):   # what's left: gold, going up.  L: (x,y,t0,height)
    def f(c):
        for j,(x,y,t0,h) in enumerate(L):
            u=t-t0
            if not 0<=u<1.7:continue
            g=np.random.default_rng(j)
            for i in range(n):
                a,b,z,v,p=g.uniform(-w,w),g.uniform(-w,w)*.6,g.uniform(0,h),g.uniform(.4,1.7),g.uniform(0,6);q=pj(s,A(x+a*(1+.7*u)+.16*math.sin(u*4+p),y+b,z+v*u*(1+.5*u)))
                if not q:continue
                al=max(0,1-u/1.7)*(.6+.4*math.sin(u*18+p));r=(2.2+3.8*g.random())*5/max(1.5,q[1])*s.l/28;P_=q[0];X,Y=(P_.x(),P_.y()) if callable(getattr(P_,'x',None)) else (P_[0],P_[1]);c.drawCircle(X,Y,r*3.2,skia.Paint(Color4f=skia.Color4f(1.,.78,.40,.20*al),AntiAlias=True,BlendMode=skia.BlendMode.kPlus));c.drawCircle(X,Y,r,fillp('FFFBE6',al))
            if u<.16:
                q=pj(s,A(x,y,h*.55))
                if q:P_=q[0];X,Y=(P_.x(),P_.y()) if callable(getattr(P_,'x',None)) else (P_[0],P_[1]);R_=h*q[1]**-1*s.l/18*960*.75;c.drawCircle(X,Y,R_,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial(skia.Point(X,Y),max(1,R_),[skia.Color(255,236,180,int(200*(1-u/.16))),skia.Color(255,236,180,0)])))
    return over(im,f)
def goldtrain(t,t0):   # the coaches go one after another
    r=[]
    for i in range(3):
        u=S01((t-t0-.10*i+.42)/.42)
        if t>t0+.10*i:continue
        for q in place3(coach(),A(.6+4.9+CP*i,44.,8.62),rz(90),1.):r.append(dict(q,cols=tuple(mixh(x,'FFF6D2',u) for x in q['part'].cols),vivid=1) if isinstance(q['part'].cols[0],str) else q)
    return r
@shot
def j1(T):   # they have to go before the sun
    S_=[];P0=[('tall',-3.6,7.2,1.35),('red',-2.3,6.2,1.95),('watch',-3.0,5.0,1.65),('three',2.2,5.4,1.80),('spider',3.7,7.0,1.50)];tg=1.15;L=[viv(tall([(0,D(turn=12,bend=10,hp=10))],701,x=-3.6,y=7.2)),viv(redb([(0,D(turn=14,lx=-.2,rx=.2,lz=.0,rz=.0,ly=-.1,ry=-.1))],-2.3,6.2,702)),viv(watch_([(0,D(turn=20,lx=-.2,rx=.2,lz=.0,rz=.0,ly=-.1,ry=-.1))],-3.0,5.0,703)),viv(three([(0,D(turn=-16))],None,2.2,5.4,704)),viv(Actor('spider',[(0,D(turn=-14,bend=16,lx=-.24,rx=.24,ly=-.40,ry=-.40,lz=.16,rz=.16))],[(0,'smile')],((0,'claw','claw'),),seed=705,k=KK*.86,lively=.7,air=P(3.7,7.0)))]
    L=[gone(a,q[3]) for a,q in zip(L,P0)];K_=[viv(hers([(0,D(turn=6,rx=.22,ry=-.16,rz=-.05,lx=-.2,ly=-.1,lz=.0))],[(0,'smile')],-.95,4.6,706))];br=Brolly(lambda t:D(x=.95,y=4.2,turn=-8,op=1.04,mo=.3,lid=.2,z=.05*abs(math.sin(t*5))))
    w=gone(viv(giant([(0,D(hp=14,bend=8,lx=-.4,rx=.5,rz=.7,ry=-.1)),(.6,D(rx=.62),1.),(1.0,D(rx=.44),1.)],707,x=-13.,y=70,z=-22.,k=26.)),2.45)
    a=kid([(0,D(turn=180,lx=-.2,rx=.2)),(1.3,D(ht=-24),1.),(2.1,D(ht=20),1.)],[(0,'sad')],((0,'relax','relax'),),seed=700,air=P(0,1.2))
    cr=Crowd(pack(30,0,far=42,sp=1.9,cut=lambda x,y:y<13 or abs(x)<1.5),tint=(1.02,.80,.92),lights=0.,sat=.8)
    return SeaCam('W_yoake',L+K_+[w,a],C((0,(.5,-5.0,1.5),(-.1,9,3.7),21,-1),(T,(.0,-3.6,1.35),(.0,9,3.5),22,0)),props=lambda t:br(t)+goldtrain(t,tg),key=GOLDK(0,3.,.8),pre=lambda im,t,s:cr.pre(im,t,s,move=lambda i,x,y,tn,t:(x+(.5*t if x>0 else -.5*t)*(y>20),y+.75*t,180+20*math.sin(i),.03*abs(math.sin(t*8+i))),mood=lambda i,t:'c',far=(26,120,(1.,.75,.68))),post=lambda im,t,s:warm(motes(im,s,[(x,y,t0,2.6 if n in('tall','spider') else 1.7) for n,x,y,t0 in P0]+[(-13,70,2.45,22)]+[(5.5+7.75*i,43.,tg+.10*i,3.) for i in range(3)],t),t,s),seed=701,hk=.3,rim=.55)
@shot
def j2(T):   # good tape
    go=1.32;a=kid([(0,D(turn=62,bend=14,hz=-.10,hp=12,lx=-.12,rx=.20,ly=-.50,ry=-.46,lz=.22,rz=.16)),(1.36,D(bend=6,lz=.1,rz=.1),1.6)],[(0,'smile'),(.6,'laugh'),(1.36,'sad')],((0,'open','open'),),seed=710,air=P(-.42,1.7))
    br=Brolly(lambda t:D(x=.42,y=1.75,turn=-62,op=1.05,lid=0 if not .55<t<.72 else 1.,mo=.9 if t<.5 else .4,sq=1+.05*math.sin(t*13),z=.12*abs(math.sin(t*7))*(t<.6),lean=-6))
    def props(t):
        o=br(t);u=S01((t-go+.42)/.42)
        if t>go:return []
        return [dict(q,cols=tuple(mixh(x,'FFF6D2',u) for x in (q.get('cols') or q['part'].cols))) if u>0 and isinstance((q.get('cols') or q['part'].cols)[0],str) else q for q in o]
    return SeaCam('W_yoake',[a],C((0,(.0,-1.6,.95),(.0,1.8,.98),32,2),(T,(-.1,-1.3,1.0),(-.06,1.8,1.02),35,-1)),props=props,key=GOLDK(0,1.7),post=lambda im,t,s:warm(motes(im,s,[(.42,1.75,go,1.4)],t,60,1.4,.5),t,s),seed=702,hk=.4,rim=.55,blur=1.2,near=4.)
@shot
def j3(T):   # will you come back?
    a=kid([(0,D(turn=170,hp=-10,ht=6,lx=-.18,rx=.18)),(.2,D(hp=-20,ht=-6),1.2),(1.3,D(hp=-14,hr=6),1.)],[(0,'sad'),(.25,'worry'),(1.25,'sad')],((0,'relax','relax'),),seed=711,air=P(0,1.6),talk=[(.30,talk('inky6',4.60,5.50))])
    return SeaCam('W_yoake',[a],face_cam(a,(-.30,2.1,.12),.06,33,38,2,-2,T),key=lambda t:((-3.,5.5,3.),(0,1.6,1.),22,12,(.66,.50,.36)),post=warm,seed=703,hk=.35,rim=.50,blur=1.5,near=3.2)
@shot
def j4(T):   # be out after dark
    go=3.62;tk=talk('slit5',2.38,5.44);w=viv(hers([(0,D(turn=6,rx=.26,ry=-.20,rz=-.05,lx=-.22,ly=-.1,lz=.0,hp=10)),(.35,D(hr=10,hp=4),1.2),(1.8,D(hr=-8,ht=8,hp=8),1.2),(2.75,D(hr=0,ht=0,hp=22,bend=14,rx=.40,ry=-.16,rz=-.06,lx=-.34,ly=-.14,lz=.12),1.6)],[(0,'smile')],0,3.0,712,zf=lambda t:.75+.25*(tk(t-.3) is not None)*1. if t<3.05 else max(.02,1-S01((t-3.05)/.35)),talk=[(.30,tk)]));w=gone(w,go)
    return SeaCam('W_yoake',[w],C((0,(-.50,.55,1.35),(.02,3.0,1.64),36,3),(3.0,(-.25,.85,1.45),(.02,3.0,1.66),43,-1),(T,(-.2,.5,1.4),(.02,3.0,1.60),38,0)),key=lambda t:((-2.5,.2,2.4),(0,3.,1.5),20,9,(.62,.50,.42)),post=lambda im,t,s:warm(motes(im,s,[(0,3.0,go,1.9)],t,70),t,s),seed=704,hk=.3,rim=.55,blur=1.4,near=3.6)
SQ=lambda gx,gy,turn,t,**o:trolley(gx-.44*math.cos(math.radians(turn))*0-.44+.3*math.sin(math.radians(turn)),gy-.34,turn,-t*900,**o)
def granny(K,F,seed,air,walk=None,G_=((0,'fist','fist'),),**o):return Hunter('gran',[(0,D(turn=0,lx=-.16,ly=-.30,lz=.18,rx=.18,ry=-.05,rz=.0))]+list(K),F,G_,seed=seed,hold=(),up={},air=air,walk=walk,lively=o.pop('lively',1.),**o)
@shot
def j5(T):   # and then there's nobody
    gx=lambda t:9.4-1.25*t;a=kid([(0,D(turn=172,hp=14,lx=-.18,rx=.18)),(1.75,D(ht=-44,hp=0),1.8)],[(0,'sad'),(1.75,'sus')],((0,'relax','relax'),),seed=715,air=P(0,0));g=granny([(0,D(turn=-90))],[(0,'stern')],716,lambda p,t:dict(p,x=gx(t),y=1.6,rx=.10),walk=lambda t:D(ph=t*1.9,step=.24,run=0))
    return SeaCam('W_yoake',[a,g],C((0,(1.0,-14.5,6.6),(.6,6,2.9),24,-1),(1.7,(1.2,-11.,4.4),(1.4,5,2.1),27,0),(T,(1.6,-8.6,2.9),(2.4,4,1.5),29,0)),props=lambda t:[trolley(gx(t)-.62,1.42,-90,-t*900,tilt=-3)],key=GOLDK(0,0,.8),post=warm,seed=705,hk=.25,rim=.5)
@shot
def j6(T):   # one billion yen
    gx=lambda t:2.9-1.75*S01(t/.75);g=granny([(0,D(turn=-90)),(.72,D(turn=-34,hp=-24,ht=-10,bend=-4),2.),(1.2,D(rx=.30,ry=-.56,rz=.10,hp=-20),2.)],[(0,'stern'),(1.2,'greedy'),(2.0,'stern')],717,lambda p,t:dict(p,x=gx(t),y=1.9),walk=lambda t:D(ph=t*2.,step=.24*(t<.75),run=0),G_=((0,'fist','fist'),(1.1,'fist','open')),talk=[(.45,talk('gran5',.32,1.94))])
    a=kid([(0,D(turn=-150,hp=4,lx=-.18,rx=.18))],[(0,'sus')],((0,'relax','relax'),),seed=718,air=P(-.35,.75))
    return SeaCam('W_yoake',[g,a],C((0,(-1.55,-2.9,1.02),(.35,2,.98),31,-3),(T,(-1.35,-2.5,1.02),(.38,2,.99),35,2)),props=lambda t:[trolley(gx(t)-.62 if t<.72 else 1.15-.62,1.62,-90,-min(t,.75)*1400,tilt=-3)],key=GOLDK(.6,1.8),post=warm,seed=706,hk=.4,rim=.5,blur=1.1,near=5.)
@shot
def j7(T):   # he hasn't got it
    a=kid([(0,D(turn=40,hp=6,lx=-.20,rx=.20)),(.30,D(lx=-.34,rx=.34,ly=-.10,ry=-.10,lz=-.06,rz=-.06,bend=6),1.8),(.85,D(lx=-.52,rx=.52,ly=-.26,ry=-.26,lz=.12,rz=.12,shr=.10,hp=12,hr=8),1.6),(1.9,D(lx=-.24,rx=.24,lz=-.05,rz=-.05,shr=0,hp=20,hr=0),1.)],[(0,'worry'),(1.9,'sad')],((0,'fist','fist'),(.8,'open','open')),seed=719,air=P(-.2,1.2),talk=[(.18,talk('inky6',7.16,9.06))])
    return SeaCam('W_yoake',[a],C((0,(.95,-1.55,1.0),(-.17,1.3,1.13),31,3),(T,(.75,-1.40,1.04),(-.18,1.3,1.15),33,-1)),key=GOLDK(-.2,1.2),post=warm,seed=707,hk=.4,rim=.5,blur=1.3,near=3.8)
@shot
def j8(T):   # she looks at his shoes
    a=kid([(0,D(turn=30,hp=22,lx=-.16,rx=.16,lap=0)),(.75,D(lap=14,lay=-.03),1.6)],[(0,'sad')],((0,'relax','relax'),),seed=720,air=P(-.2,1.2),lively=.6)
    return SeaCam('W_yoake',[a],C((0,(.85,-1.25,.40),(-.18,1.2,.16),46,3),(.95,(.80,-1.20,.42),(-.18,1.2,.20),46,1),(1.7,(.80,-1.65,1.0),(-.18,1.2,1.08),32,0),(T,(.75,-1.6,1.04),(-.18,1.2,1.14),33,-1)),key=GOLDK(-.2,1.2),post=warm,seed=708,hk=.35,rim=.5,blur=1.3,near=3.6)
@shot
def j9(T):   # dinner's at six
    g=granny([(0,D(turn=-26,hp=22)),(.35,D(hp=2,ht=6),1.),(1.45,D(hp=-6,rx=.12,ry=-.40,rz=.30),1.6),(2.05,D(turn=60,hp=0,ht=-30,rx=.18,ry=-.05,rz=0.),1.2),(3.1,D(ht=0),1.)],[(0,'worry'),(.4,'tired'),(1.4,'stern'),(2.4,'smirk')],721,P(1.0,1.9),talk=[(.50,talk('gran5',3.60,5.20)),(2.45,talk('gran5',6.06,7.12))])
    return SeaCam('W_yoake',[g],C((0,(-.35,-.35,1.02),(.95,1.9,1.12),40,2),(1.9,(-.10,-.15,1.04),(1.0,1.9,1.14),44,0),(T,(-.25,-.55,1.0),(1.05,1.9,1.10),39,-2)),props=lambda t:[trolley(1.72,1.5,60,0,tilt=0)],key=GOLDK(1.,1.9,.9),post=warm,seed=709,hk=.35,rim=.5,blur=1.5,near=3.4)
@shot
def ja(T):   # SIX!
    r0=1.18;gy=lambda t:4.2+1.15*t;g=granny([(0,D(turn=172)),(.12,D(ht=-38,rx=.32,ry=-.1,rz=.95),2.4),(.85,D(ht=0,rx=.18,ry=-.05,rz=.0),1.5)],[(0,'shout')],722,lambda p,t:dict(p,x=1.0,y=gy(t)),walk=lambda t:D(ph=t*1.9,step=.24,run=0),G_=((0,'fist','fist'),),talk=[(.25,talk('gran5',8.38,9.12))])
    ay=lambda t:.6 if t<r0 else .6+3.2*(t-r0);a=kid([(0,D(turn=180,hp=10,lx=-.18,rx=.18)),(.38,D(hp=-10,sq=1.08,shr=.1,lx=-.34,rx=.34,lz=.3,rz=.3),3.),(r0,D(bend=14,sq=1.,lx=-.3,rx=.3,ly=-.2,ry=-.2,lz=.2,rz=.2),2.)],[(0,'sad'),(.38,'shock')],((0,'open','open'),(r0,'fist','fist')),seed=723,walk=lambda t:D(ph=(t-r0)*2.5,step=.44 if t>r0 else 0,run=1. if t>r0 else 0),air=lambda p,t:dict(p,x=-.45,y=ay(t)))
    return SeaCam('W_yoake',[g,a],C((0,(-.1,-3.4,1.15),(.15,8,1.75),31,-2),(1.2,(-.1,-3.2,1.15),(.15,8,1.75),32,-1),(T,(.0,-4.4,2.2),(.1,10,2.3),27,0)),props=lambda t:[trolley(1.55,gy(t)-.1,172,-t*900,tilt=3)],key=GOLDK(.2,3.,.8),post=lambda im,t,s:warm(over(im,lambda c:[splash(c,s,(-.45,ay(q),.02),t-q,1.1,8,i,.34) for i,q in enumerate(np.arange(r0+.1,T,.2))]),t,s),seed=710,hk=.4,rim=.55)
from legends import Jizo
@shot
def jb(T):   # a hundred umbrellas
    j=Jizo(JX,JY,0,30,1.05) if 'Jizo' in globals() else None
    return LCam('W_kasaharu',[],C((0,(JX-.10,JY-2.0,.52),(JX+.02,JY+.1,.52),34,2),(1.2,(JX-.2,JY-2.6,.80),(JX+.02,JY+.2,.55),30,1),(T,(JX-.9,JY-6.4,3.6),(JX+.1,JY+1.0,.55),24,-1)),props=lambda t:[j.at(t)],key=lambda t:((JX+4.,JY-5.,6.),(JX,JY,.4),30,18,(.80,.62,.46)),post=warm,seed=711,hk=.25,rim=.35)
@shot
def jc(T):   # they'd voted for him
    x=lambda t:2.6-2.35*t;on=lambda t:abs(x(t)-.02)<.30
    def post(im,t,s):
        k=.50-.10*max(0,1-abs(x(t))/.25);im0=mask2(im,s,A(0.,1.5,.02),-14+(9*math.exp(-max(0,t-1.1)*5)*math.sin((t-1.1)*22) if t>1.1 else 0),1.05,k);m=1-np.clip(s.a,0,1);return warm(im+(im0-im)*m,t,s)
    return SeaCam('W_yoake',[],C((0,(-.45,-.35,.62),(.0,1.5,.10),38,3),(T,(-.30,-.15,.66),(.02,1.5,.12),40,-1)),props=lambda t:[trolley(x(t),1.32,-90,-t*1500,z=.05*max(0,1-abs(x(t)+.02)/.16),tilt=-3+5*max(0,1-abs(x(t))/.2))],key=GOLDK(0,1.5),post=post,seed=712,hk=.3,rim=.45)
@shot
def jd(T):   # do I look pretty?
    z0=.70;zo=lambda t:.02+.98*S01((t-z0)/.55);w=viv(hers([(0,D(turn=0,hp=8,hr=0)),(1.35,D(hr=11,hp=2),1.4)],[(0,'smile')],0,3.0,730,zf=zo,talk=[(1.45,talk('slit5',6.76,8.12))]))
    def pre(im,t,s):return im*0.
    def post(im,t,s):
        h=np.asarray(w.B.at['head'][1]);q=pj(s,h+A(-.022,-.1,.030));P_=q[0];x,y=(P_.x(),P_.y()) if callable(getattr(P_,'x',None)) else (P_[0],P_[1]);yy,xx=np.mgrid[:H,:W]/SC;u=S01((t-z0+.1)/.6);v=E3_((t-1.32)/.28);r=np.hypot((xx-x)/(40+190*u+640*v),(yy-y+130*v)/(14+80*u+520*v));a=np.clip(1.35-r,0,1)[...,None]*S01((t-z0+.12)/.15);return im*a
    return SeaCam('W_yamiyo',[w],face_cam(w,(.0,-1.35,-.02),.095,54,60,0,0,T),key=lambda t:((-.5,.8,1.5),(0,3.,1.62),16,6,(.95,.86,.80)),pre=pre,post=post,seed=713,hk=.12,rim=.2)
if __name__=='__main__':
    G.c.gc_mode='auto'
    for n in sys.argv[4:]:
        t0=time.time();T=DU[n]
        try:
            G.mute=MUTE[SETS[n]];f=SH[n](T);N=round(T*FPS);m=0
            for i in range(N):
                if (STEP>1 and i%STEP) or os.path.exists(f'{OUT}/{n}_{i:03d}.jpg'):
                    for a in getattr(f,'also',f.acts):quiet(a,i/FPS)
                    continue
                im=grade(f.frame(i/FPS),n);(gc.collect(),TRIM(0)) if m%12==0 else None;cv2.imwrite(f'{OUT}/{n}_{i:03d}.jpg',(im[...,::-1]*255).clip(0,255).astype(np.uint8),[1,97]);m+=1
            print(n,m,round((time.time()-t0)/max(1,m),2),flush=True)
        except Exception as e:
            import traceback;print(n,'ERR',traceback.format_exc()[-700:],flush=True)
            if STEP==1:raise
