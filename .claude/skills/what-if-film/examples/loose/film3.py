"""The shots.  film3.py OUT SCALE STEP shot shot ...   (SCALE 1 = 1920x1080)"""
import sys,os,json,time
from actor import *;from props import *
import cv2
OUT,SC,STEP=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);W,H=int(1920*SC),int(1080*SC);FPS=30;os.makedirs(OUT,exist_ok=True);G=GL(W,H,1.5 if SC>=.9 else 2.)
import timing as TM
LUP={'y':(-.55,-.75,.70),'n':(-.7,-.62,.55),'d':(-.30,-.62,.66),'h':(-.80,-.42,.55)}
TI={'y':((1.,.99,.97),(1.,1.,1.)),'n':((.93,.90,1.06),(.74,.70,1.12)),'d':((1.,.985,.96),(1.,1.,1.)),'h':((1.,.985,.95),(.97,.95,1.03))}
class Set:
    C={}
    def __init__(s,n):
        q=np.load(f'pl/{n}.npz');rs=lambda a,i=cv2.INTER_AREA:cv2.resize(a,(W,H),interpolation=i);s.x=rs(q['x']).astype(np.float32)/255;s.r=rs(q['r'],cv2.INTER_LINEAR).astype(np.float32)/255;s.w=rs(q['w']).astype(np.float32)[...,None]/255;s.d=cv2.resize(q['d'].astype(np.float32),(W,H),interpolation=cv2.INTER_NEAREST);s.cam=q['cam'];s.m=n[0];s.g=None if q['g'].shape[0]<4 else rs(q['g']).astype(np.float32)[...,None]/255
        # which picture points are floor
        e,t,l=s.cam[:3],s.cam[3:6],s.cam[6];M=look(e,t);f=l/36*W;yy,xx=np.mgrid[:H,:W].astype(np.float32);r=np.stack([(xx-W/2)/f,-(yy-H/2)/f,-np.ones_like(xx)],-1);r/=np.linalg.norm(r,axis=-1,keepdims=True);z=e[2]+(r@M[:3,:3])[...,2]*s.d;s.wz=z;s.wx=e[0]+(r@M[:3,:3])[...,0]*s.d;s.fl=((z<.24)&(s.d<200)).astype(np.float32)
def getset(n):
    if n not in Set.C:Set.C[n]=Set(n)
    return Set.C[n]
def aff(z,cx,cy,r=0):   # picture point (cx,cy) goes to the middle, zoom z, roll r
    a=math.radians(r);c,s=math.cos(a)*z,math.sin(a)*z;return np.array([[c,-s,W/2-(c*cx-s*cy)*1.],[s,c,H/2-(s*cx+c*cy)],[0,0,1]])
def ndc(Af):T=np.array([[W/2,0,W/2],[0,-H/2,H/2],[0,0,1.]]);N=np.linalg.inv(T)@Af@T;M=np.eye(4);M[0,0],M[0,1],M[0,3]=N[0];M[1,0],M[1,1],M[1,3]=N[1];return M
def hand(t,seed,k=1.):return k*13*noise(t*1.25,seed),k*9*noise(t*1.4,seed+3),k*.32*noise(t*1.1,seed+7)
E3=lambda u:1-(1-max(0,min(1,u)))**3
class Shot:
    """set, seconds, performers, camera: zoom,x,y,roll as a function of time (x,y in 1920x1080 picture points)"""
    def __init__(s,st,acts=(),cam=None,blur=0.,props=None,pre=None,post=None,occ=None,L=None,hk=1.,seed=0,rainy=None,rim=.12,par=0.,shadow=.42,trk=None,dirx=0):
        s.st,s.acts,s.cam,s.blur,s.props,s.pre,s.post,s.occ,s.L,s.hk,s.seed,s.rim,s.par,s.shadow,s.dirx,s.trk=st,list(acts),cam or (lambda t:(1.08,960,540,0)),blur,props,pre,post,occ,L,hk,seed,rim,par,shadow,dirx,trk;s.tp=None;s.rainy=(st[0]=='n') if rainy is None else rainy
        S=s.S=getset(st);s.x,s.rf=S.x,S.r
        if blur:b=blur*SC;s.x=cv2.GaussianBlur(S.x,(0,0),b);s.x=s.x+.0
    def frame(s,t):
        S=s.S;z,cx,cy,r=s.cam(t);figs=[a.at(t) for a in s.acts]
        if s.props:
            for q in s.props(t):figs.append([q] if isinstance(q,dict) else q)
        if s.trk is not None:   # the lens follows a head (or a place), a little late
            if isinstance(s.trk,int):b=s.acts[s.trk];F_,hd=b.B.at['head'];p=hd+F_@A(0,0,(b.b['R']*.98 if b.ink else .125))*b.k
            else:p=np.array(s.trk(t) if callable(s.trk) else s.trk)
            s.N=np.eye(4);s.M=persp(S.cam[6],W/H)@look(S.cam[:3],S.cam[3:6]);p=s.px(p);s.tp=p if s.tp is None else s.tp+(p-s.tp)*min(1,(t-s.lt)*7);cx+=s.tp[0]-960;cy+=s.tp[1]-540
        s.lt=t;hx_,hy_,hr=hand(t,s.seed,s.hk);z=max(z,1.045);cx=(cx+hx_)*SC;cy=(cy+hy_)*SC;mx,my=W/2/z,H/2/z;ex=0 if abs(r)<.5 else abs(r)*.012*W/z;c0=(cx,cy);cl=lambda a,b,l:min(max(a,b),l-b);cx=cl(cx,mx+ex,W);cy=cl(cy,my+ex,H);rr=r+hr*(1 if z>1.06 else .3);Af=aff(z,cx,cy,rr);Ab=Af
        if s.blur:   # soft background slides on its own, slower than the person
            zb=max(1.09,1+(z-1)*(1-s.par));e2=abs(rr)*.012*W/zb;Af=aff(z,*c0,rr);Ab=aff(zb,cl(W/2+(c0[0]-W/2)*(1-s.par),W/2/zb+e2,W),cl(H/2+(c0[1]-H/2)*(1-s.par),H/2/zb+e2,H),rr)
        N=ndc(Af);wp=lambda a,b=Ab,i=cv2.INTER_CUBIC:cv2.warpAffine(a,b[:2],(W,H),flags=i,borderMode=cv2.BORDER_REPLICATE);im=wp(s.x).clip(0,1);s.Af=Af;s.N=N;s.t=t
        e,tg,l=S.cam[:3],S.cam[3:6],S.cam[6];ti,ts=TI[S.m];kw=dict(L=s.L or LUP[S.m],tint=ti,tsh=ts,rimc=(1,1,1) if S.m!='n' else (.80,.90,1.),rimd=(.75,.25,.45))
        s.M=ndc(Af)@persp(l,W/H)@look(e,tg)
        wet=wp(S.w,Ab,cv2.INTER_LINEAR);wet=wet[...,None] if wet.ndim==2 else wet;need=float(wet.max())>.05 and not s.blur
        if need:
            rf=wp(S.r).clip(0,1)
            if figs:
                q=G.draw(figs,e,tg,l,flip=True,ndc=N,lw=.7,**kw);a=q[...,3:]/255.;rf=rf*(1-a)+q[...,:3]/255.
            yy,xx=np.mgrid[:H,:W].astype(np.float32);k=np.clip((yy/H-.45)*2,0,1)*(S.m=='n');rf=cv2.remap(rf.astype(np.float32),xx+(np.sin(yy/SC*.115+t*5.2)*3.2+np.sin(yy/SC*.043-t*3.1+xx/SC*.012)*4.2)*k*SC,yy+np.sin(xx/SC*.03+t*4)*1.5*SC*(S.m=='n'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if s.pre:im=s.pre(im,t,s)
        occ=None
        if figs:
            q=G.draw(figs,e,tg,l,ndc=N,rim=s.rim,shadow=s.shadow,**kw);a=q[...,3:].astype(np.float32)/255;c=q[...,:3].astype(np.float32)/255
            if s.occ is not None:o=s.occ(t) if callable(s.occ) else s.occ;m=cv2.GaussianBlur(wp(((S.d>o)|((abs(S.wx)<6.2)&(S.wz>5.5)&(S.d<60)&(S.m=='d'))).astype(np.float32),Ab,cv2.INTER_LINEAR),(0,0),.7);a=a*m[...,None];c=c*m[...,None]
            if G.sha is not None and not s.blur:sh=G.sha.astype(np.float32)/255*wp(S.fl,Ab,cv2.INTER_LINEAR);im=im*(1-sh[...,None]*s.shadow*np.array([1.,.95,.72]))
        if need:im=im*(1-wet)+rf*wet*.95
        if S.g is not None:
            g=wp(S.g,Ab,cv2.INTER_LINEAR);g=g[...,None] if g.ndim==2 else g;b=cv2.GaussianBlur((im*g).astype(np.float32),(0,0),34*SC);im=im+b*.22
        if figs:im=im*(1-a)+c;s.a=a
        if s.rainy:im=over(im,lambda c:rain(c,t))
        if s.post:im=s.post(im,t,s)
        return np.clip(im,0,1)
    def px(s,p):   # a place in the set -> 1920x1080 point
        q=s.M@np.array([*p,1.]);return np.array([(q[0]/q[3]+1)*960,(1-q[1]/q[3])*540])
def lerp(K):   # smooth path through (time, value...) with easing
    def f(t):
        if t<=K[0][0]:return K[0][1:]
        for a,b in zip(K[:-1],K[1:]):
            if t<b[0]:u=(t-a[0])/(b[0]-a[0]);u=u*u*(3-2*u);return tuple(x+(y-x)*u for x,y in zip(a[1:],b[1:]))
        return K[-1][1:]
    return f
def pn(t,a,b,n=5):   # snap in, then keep drifting
    e=1-math.exp(-t*n*2);return tuple(x+(y-x)*e for x,y in zip(a,b))
SH={};shot=lambda f:SH.setdefault(f.__name__,f)
D=dict
FIST=D(lx=-.24,ly=-.26,lz=.30,rx=.20,ry=-.32,rz=.27,le=.3,re=.3)
# ================================================================== school
@shot
def a1(T):   # runs up and hits the ball
    k=.62
    def walk(t):return D(ph=t*2.5+.1,step=.36,run=.85) if t<k-.14 else None
    def x(t):return -3.3+min(t,k)*3.7
    K=[(0,D(turn=62)),(k-.14,D(turn=40,bend=-10,tw=-34,lean=-6,ray=.40,raz=.22,rap=-50,rax=.10,lx=-.42,ly=-.30,lz=.35,rx=.40,ry=.22,rz=.20,hz=-.04),1.8),(k-.03,D(tw=30,bend=8,ray=-.44,raz=.34,rap=36,lx=-.40,ly=.24,lz=.30,rx=.34,ry=-.34,rz=.40,hz=.02),2.6),(k+.24,D(tw=6,bend=2,ray=-.06,raz=0,rap=0,rx=.32,rz=.10,ry=-.1,lx=-.34,lz=.10,ly=-.1),1.),(k+.42,D(turn=20,hp=-14))]
    a=Actor('inky',K,[(0,'grin'),(k-.1,'grit'),(k+.22,'smile')],((0,'fist','fist'),(k+.3,'open','relax')),walk=walk,air=lambda p,t:dict(p,x=x(t),y=.35),seed=1)
    def b(t):
        if t<k:return ball((-.62,-.05,.13),t*30)
        q=t-k;return ball((-.62+q*1.9,-.05+q*7.2,.13+q*5.6-q*q*2.6),q*1300)
    return Shot('y_wide',[a],lambda t:lerp([(0,1.55,700,700,-1.5),(k-.05,1.65,840,700,-1.),(k+.12,1.40,960,600,1.6),(1.3,1.08,980,500,0)])(t),props=b,seed=1,hk=1.3,post=lambda im,t,s:dust(im,[(*(s.px((-.7,0,.05))+V(i*34-60,0)),46+9*i,(i-2)*190,-40,k,.6) for i in range(5)],t) if t>k else im)
def hole(s,c,t,cen=(0,3.86,2.62),r=.62,seed=4):   # the broken pane
    R=np.random.default_rng(seed);n=22;P=[s.px((cen[0]+math.cos(i/n*6.283)*r*(1.25 if i%2 else .62)*R.uniform(.8,1.15),cen[1],cen[2]+math.sin(i/n*6.283)*r*(1.2 if i%2 else .62)*R.uniform(.8,1.15))) for i in range(n)];p=poly(P);c.drawPath(p,fillp('1C1636'));c.drawPath(p,strk('F4FAFF',7));c.drawPath(p,strk('2A2A5A',2.4));m=s.px(cen)
    for i in range(0,n,2):
        q=P[(i+1)%n];d=q-m;e=q+d*R.uniform(.25,.65);c.drawLine(*q,*e,strk('F4FAFF',3.4));c.drawLine(*(q+d*.2),*(q+d*.2+rot(70)@d*.18),strk('F4FAFF',2.4))
@shot
def a2(T):
    h=.20;sh=Shards((960,470),74,1700,(26,130),3,h,1700,1.6,spread=(130,130))
    def b(t):u=min(t/h,1.35);return ball((.35-.35*u,.9+2.95*u,2.0+.62*u),t*1500) if t<h+.05 else []
    def post(im,t,s):
        if t<h:return over(im,lambda c:streaks(c,t,n=34,a=.55))
        im=over(im,lambda c:(hole(s,c,t),sh(c,t)))
        if t-h<1.5/30:im=1-im*.9 if 0 else im*.25+.75
        return im
    return Shot('y_win',[],lambda t:(1.06+.18*E3(max(0,t-h)*2) if t>h else 1.30-.24*t/h,960+(18*math.sin(t*95)*math.exp(-(t-h)*8) if t>h else 0),500+(14*math.sin(t*81+1)*math.exp(-(t-h)*8) if t>h else 0),2.5*math.exp(-max(0,t-h)*4)),props=b,post=post,seed=2,shadow=0)
@shot
def a3(T):   # oh no
    a=Actor('inky',[(0,D(turn=14,lz=.05)),(.05,D(sq=1.09,shr=.05,lx=-.30,ly=-.30,lz=.62,rx=.30,ry=-.30,rz=.62,hz=.05,hp=-8),1.5),(.42,D(sq=.97,shr=.02,lx=-.16,ly=.17,lz=.04,rx=.16,ry=.17,rz=.04,ht=-46,hz=-.02,hr=5),1.3),(.70,D(ht=38,hr=-5),1.3)],[(0,'smile'),(.04,'shock'),(.44,'lie')],((0,'relax','relax'),(.05,'claw','claw')),seed=4)
    return Shot('y_back',[a],lambda t:(*pn(t,(1.7,960,560),(1.95,960,590)),1.5*math.sin(t*3)),blur=7,seed=3,hk=1.5,par=.45,post=lambda im,t,s:over(im,lambda c:streaks(c,t,960,520,40,.6,r0=640)) if t<.16 else im,trk=0)
@shot
def a4(T):   # Quill strides in and points
    q=Actor('quill',[(0,D(turn=-68)),(.52,D(turn=-50,bend=14,lean=-3,lx=-.18,ly=-.10,lz=.10,rx=.20,ry=-.60,rz=.30,hp=8,shr=.03),1.5),(.86,D(bend=6,ry=-.44,rz=.40,rf=-30),1.2),(1.10,D(bend=19,rx=.20,ry=-.64,rz=.24,rf=0,hp=11,ht=-4),1.8),(1.45,D(bend=15,ht=8))],[(0,'stern'),(.5,D(n='angry')),(1.4,'stern')],((0,'fist','relax'),(.46,'fist','point')),walk=lambda t:D(ph=t*1.7,step=.40) if t<.50 else None,air=lambda p,t:dict(p,x=.25-min(t,.5)*3.0,y=.9),seed=5,talk=[(.5,lambda t:'EAOEAEMOA'[int(t*10)%9] if t<.9 else None)])
    i=Actor('inky',[(0,D(turn=30,lx=-.14,ly=.18,lz=.03,rx=.14,ry=.18,rz=.03)),(.54,D(bend=-15,hy=.05,hp=-12,ht=8,shr=.04,sq=.95),1.6),(.9,D(bend=-8,ht=-6)),(1.15,D(bend=-18,sq=.93),1.8)],[(0,'worry'),(.52,'scared'),(1.2,'lie')],seed=2,air=lambda p,t:dict(p,x=-2.35,y=.75))
    return Shot('y_mid',[q,i],lambda t:lerp([(0,1.12,1100,560,1.2),(.42,1.22,980,560,0),(.60,1.42,960,560,-1.6),(T,1.52,940,560,-1.)])(t),seed=5,hk=1.2,trk=(-1.72,.85,1.12))
@shot
def a5(T):   # looks at his shoes
    a=Actor('inky',[(0,D(turn=-14,hp=-6,lx=-.14,ly=.18,lz=.03,rx=.14,ry=.18,rz=.03)),(.16,D(hp=25,bend=9,shr=-.02,ht=12,hr=6),1.1),(.55,D(ht=-8,hr=-5))],[(0,'worry'),(.18,'guilty')],seed=7)
    return Shot('y_back',[a],lambda t:(*pn(t,(1.75,960,520),(2.0,960,575)),-1.4),blur=7,seed=6,par=.45,hk=1.3,trk=0)
@shot
def a6(T):   # the shoes
    a=Actor('inky',[(0,D(turn=6,law=-10,raw=10,rax=.10,lax=-.10)),(.10,D(raw=-26,rap=-16,raz=.03),1.4),(.34,D(raw=22,rap=0,raz=0,law=12),1.4),(.52,D(law=-14,raw=8),1.2)],seed=3,air=lambda p,t:dict(p,y=2.4))
    return Shot('y_wide',[a],lambda t:(*pn(t,(5.2,960,470),(6.2,960,480)),2),blur=3,seed=8,hk=.5,trk=(0,2.4,.12))
@shot
def a7(T):   # says no
    a=Actor('inky',[(0,D(turn=-8,hp=20,bend=6,lx=-.14,ly=.18,lz=.03,rx=.14,ry=.18,rz=.03)),(.08,D(hp=-7,bend=-3,ht=26,sq=1.05,shr=.03),1.7),(.24,D(ht=-28),1.8),(.40,D(ht=24),1.8),(.55,D(ht=0,hr=10,sq=1.,lx=-.36,ly=-.30,lz=.44,rx=.36,ry=-.30,rz=.44,shr=.045),1.3)],[(0,'guilty'),(.06,'lie'),(.56,D(name='lie',mc=.8,mw=.24,by=.14))],((0,'relax','relax'),(.55,'open','open')),seed=8,talk=[(.10,lambda t:['M','O','O','O','A'][int(t*12)] if t<.40 else None)])
    return Shot('y_back',[a],lambda t:(*pn(t,(2.2,960,540),(1.8,960,590)),1.2),blur=7,seed=9,par=.45,hk=1.4,trk=0)
@shot
def a8(T):   # Quill does not buy it
    a=Actor('quill',[(0,D(turn=-22,bend=4,hp=-4)),(.06,D(bend=17,hp=-6,ht=8,hr=-7),1.3),(.40,D(hr=6,ht=-6),1.5)],[(0,'stern'),(.18,D(n='stern',lid=.55,by=.3,ba=8))],seed=9,air=lambda p,t:dict(p,y=.2))
    return Shot('y_mid',[a],lambda t:(*pn(t,(2.7,960,580),(3.3,960,560)),-2),blur=8,seed=10,par=.6,hk=1.3,trk=0)
@shot
def a9(T):   # one inch
    g=.34;gr=lambda t:0 if t<g else (1-math.exp(-(t-g)*9)*math.cos((t-g)*26))
    a=Actor('inky',[(0,D(turn=10,lz=.02)),(g-.10,D(sq=.86,hz=-.07,shr=.03,lx=-.40,rx=.40,lz=-.02,rz=-.02),2.),(g,D(sq=1.16,hz=.05,lx=-.44,ly=-.1,lz=.36,rx=.44,ry=-.1,rz=.36,hp=-12),2.2),(g+.24,D(sq=1.,hz=0,lx=-.26,ly=-.30,lz=.14,rx=.26,ry=-.30,rz=.14,hp=24,bend=9),1.2),(g+.62,D(hp=-6,bend=0,ht=22,lx=-.33,rx=.33,ly=-.06,ry=-.06,lz=.02,rz=.02),1.2)],[(0,'smile'),(g-.1,'closed'),(g,'shock'),(g+.30,'wow'),(g+.70,'sus')],((0,'relax','relax'),(g,'open','open'),(g+.3,'relax','relax')),seed=10)
    def at(t,dt=1/30,f=a.at):a.k=1+.10*gr(t);return f(t,dt)
    a.at=at;a.air=lambda p,t:dict(p,x=.15,y=2.3)
    def post(im,t,s):
        q=t-g
        if q<0:return im
        c_=s.px((.15,2.3,.9))
        def f(c):
            for i in range(14):
                an=i/14*6.283+.2;r0=300+330*E3(q*3.2);r1=r0+90*(1-min(1,q*2.6))
                if q<.38:c.drawPath(taper([c_+r0*V(math.cos(an),math.sin(an)),c_+r1*V(math.cos(an),math.sin(an))],[3,9]),fillp('FFFFFF'))
        im=dust(im,[(*(s.px((.15,2.3,.03))+V(i*40-100,0)),44+6*(i%3),(i-2.5)*230,-30,g,.55) for i in range(6)],t);return over(im,f)
    return Shot('y_wide',[a],lambda t:lerp([(0,2.4,985,700,-1),(g,2.55,985,700,-1),(g+.10,2.1,985,680,1.4),(T,2.5,985,650,.4)])(t),post=post,seed=11,hk=1.2)
# ================================================================== wet night street
def splash(im,t,s,p,t0,n=9,k=1.):return dust(im,[(*(s.px(p)+V((i-n/2)*42*k,0)),(40+14*(i%3))*k,(i-n/2)*150*k,(-300-60*(i%4))*k,t0+.02*(i%3),.55) for i in range(n)],t,('E8F2FF','A8B8F0','6A70C8'),'3A3A90')
@shot
def b1(T):   # the white car slides in
    st=.72;yy=lambda t:15-13.2*E3(min(1,t/st)) if t<st else 1.8;tu=lambda t:38*math.sin(min(1,t/st)*math.pi*.86)**1.2+18*min(1,t/st)
    def c(t):q=max(0,t-st);b=math.exp(-q*5)*math.sin(q*22) if t>st else 0;return car(-.75+.9*math.sin(min(1,t/st)*2.4),yy(t),tu(t),pitch=(3.5*(1-min(1,t/st)) if t<st else -4*b),roll=(-5*math.sin(min(1,t/st)*3.1) if t<st else 2.5*b),wheel=-yy(t)*170,steer=-22*math.sin(min(1,t/st)*3))
    def post(im,t,s):return splash(splash(im,t,s,(-.6,3.3,.0),.30,8,.55),t,s,(-.5,.6,.0),.52,9,.7)
    return Shot('n_low',[],lambda t:lerp([(0,1.12,900,560,-3),(st,1.16,1010,560,2.5),(T,1.24,1010,560,1.2)])(t),props=c,post=post,seed=12,hk=1.6)
@shot
def b2(T):   # wheel, brake, spray
    st=.34;yy=lambda t:.6-2.4*E3(min(1,t/st))
    def c(t):q=max(0,t-st);b=math.exp(-q*6)*math.sin(q*24);return car(-1.1,yy(t)+1.6,64,pitch=-5*b,roll=3*b,wheel=-yy(t)*170,steer=16)
    return Shot('n_wide',[],lambda t:lerp([(0,1.7,760,760,3),(st,1.72,930,760,-1),(T,1.62,930,750,-2)])(t),props=c,post=lambda im,t,s:splash(im,t,s,(-1.9,-1.1,.0),.05,9,1.3),seed=13,hk=1.6)
@shot
def b3(T):   # Crane steps out, coat swinging
    a=Actor('crane',[(0,D(turn=110,bend=16)),(.50,D(turn=46,bend=-3,tw=-8,lx=-.30,ly=-.06,lz=.22,rx=.42,ry=-.20,rz=.56,hp=-5,lean=2,hz=0,lax=-.17,rax=.15,law=-26),1.3),(.86,D(rx=.16,ry=-.24,rz=.40,tw=6,ht=8),1.2),(1.20,D(rx=.30,ry=-.34,rz=.62,ht=-6,hr=-6,rf=-20),1.4)],[(0,'smirk'),(1.15,D(n='smirk',mo=.5,teeth=1))],((0,'fist','relax'),(.46,'fist','open'),(.86,'fist','fist'),(1.18,'fist','open')),walk=lambda t:D(ph=t*1.8+.2,step=.42) if t<.48 else None,air=lambda p,t:dict(p,x=-1.35+min(t,.48)*1.5,y=5.75-min(t,.48)*.5),seed=14)
    return Shot('n_left',[a],L=(.75,-.75,.62),cam=lambda t:lerp([(0,1.5,960,640,-1.6),(.46,1.8,960,700,0),(T,2.5,960,650,1.2)])(t),blur=2.2,trk=0,par=.25,props=lambda t:car(-3.9,7.6,72,wheel=0),seed=14,hk=1.3)
@shot
def b4(T):   # close on him
    a=Actor('crane',[(0,D(turn=-70,bend=2,hp=8)),(.08,D(hp=-7,ht=10,hr=-5),1.),(.55,D(ht=-8,hr=8,bend=7),1.1),(.95,D(ht=6,hr=2))],air=lambda p,t:dict(p,x=.7,y=5.0),F=[(0,D(n='calm',lid=.9)),(.12,'smirk'),(.60,D(n='smirk',by=1.1,ba=-9))],seed=15,wind=(0,0,0))
    return Shot('n_right',[a],L=(-.95,-.15,.6),cam=lambda t:(*pn(t,(3.3,960,610),(4.0,960,580),2),-2+1.2*t),blur=9,seed=15,par=.5,hk=1.4,trk=0)
@shot
def b5(T):   # Inky is not impressed
    a=Actor('inky',[(0,D(turn=82,hp=-3)),(.10,D(ht=-34,hr=4),1.4),(.48,D(ht=14,hr=-9,lean=-4,shr=.02),1.2),(.80,D(ht=6,hr=5))],air=lambda p,t:dict(p,x=-.4,y=5.2),F=[(0,'calm'),(.12,D(name='bored',ex=-.14)),(.50,'sus')],seed=16)
    return Shot('n_left',[a],L=(.75,-.75,.62),cam=lambda t:(*pn(t,(2.0,960,560),(2.25,960,560),2),1.6),blur=9,seed=16,par=.5,hk=1.4,trk=0)
def talkA(a,b):
    E=TM.ENV['crane'];
    def f(t):
        i=int((a+t)*100);
        if t<0 or t>b-a or i>=len(E):return None
        e=E[i];return None if e<.10 else ['E','A','O','E','A','M','O','A','E'][int((a+t)*11.5)%9] if e>.26 else 'M'
    return f
@shot
def b6(T):   # talks with his whole body
    L=TM.L['crane3'];a=Actor('crane',[(0,D(turn=60,lx=-.30,ly=-.1,lz=.12,rx=.26,ry=-.36,rz=.46)),(.22,D(rx=.46,ry=-.24,rz=.78,bend=5,ht=-10,hr=-6,rf=-30),1.3),(.58,D(rx=.18,ry=-.42,rz=.50,bend=10,ht=8,hr=5,rf=10,tw=-10),1.4),(.95,D(lx=-.56,ly=-.26,lz=.62,rx=.56,ry=-.26,rz=.62,bend=-7,hp=-9,tw=4,shr=.02),1.3),(1.40,D(lx=-.30,ly=-.38,lz=.46,rx=.30,ry=-.40,rz=.46,bend=12,hp=0,ht=-6),1.5)],[(0,'smirk'),(.2,D(n='smile',by=.9)),(.95,D(n='greedy',by=1.3)),(1.4,'greedy')],((0,'fist','open'),(.58,'fist','point'),(.95,'open','open'),(1.4,'claw','claw')),seed=17,talk=[(TM.off('b6','crane3'),talkA(*L))],air=lambda p,t:dict(p,x=-.35,y=5.2))
    return Shot('n_left',[a],L=(.75,-.75,.62),cam=lambda t:lerp([(0,2.5,960,640,1),(.9,2.2,960,640,-.6),(T,2.9,960,610,-1.4)])(t),blur=3.5,trk=0,par=.4,props=lambda t:car(-3.9,7.6,72),seed=17,hk=1.3)
@shot
def b7(T):   # both of them, mirrored in the road
    L=TM.L['crane3'];o=TM.off('b7','crane3');c=Actor('crane',[(0,D(turn=52,rx=.30,ry=-.36,rz=.46)),(.12,D(bend=16,rx=.30,ry=-.52,rz=.22,hp=6),1.3),(.60,D(bend=22,rx=.24,ry=-.60,rz=.34,ht=-8,hr=5),1.3)],[(0,'greedy')],((0,'fist','open'),),seed=18,talk=[(o,talkA(*L))],air=lambda p,t:dict(p,x=-.62,y=1.7))
    i=Actor('inky',[(0,D(turn=-42,hp=-14)),(.25,D(bend=-9,hy=.03,ht=8,hr=-6),1.3),(.62,D(bend=-15,hp=-9,ht=-10,lx=-.20,ly=-.34,lz=.22,rx=.20,ry=-.34,rz=.22,shr=.03),1.4)],[(0,'sus'),(.55,'worry')],((0,'relax','relax'),(.6,'open','open')),seed=19,air=lambda p,t:dict(p,x=.55,y=1.7))
    return Shot('n_wide',[c,i],lambda t:lerp([(0,1.72,930,700,-1.4),(T,2.02,930,680,.8)])(t),seed=18,hk=1.2)
@shot
def b8(T):   # very close: my boy
    L=TM.L['crane3'];o=TM.off('b8','crane3');a=Actor('crane',[(0,D(turn=-62,bend=6)),(.06,D(bend=15,hp=-9,hr=-6),1.2),(.42,D(hr=8,ht=8,hp=-3),1.5)],air=lambda p,t:dict(p,x=.7,y=5.0),F=[(0,D(n='greedy',by=1.2))],seed=20,talk=[(o,talkA(*L))])
    return Shot('n_right',[a],L=(-.95,-.15,.6),cam=lambda t:(*pn(t,(4.6,960,565),(5.8,960,560),2),2.4-2*t),blur=10,seed=20,par=.6,hk=1.6,trk=0)
# ================================================================== eighty-four feet
KG=17.3
def rocks(c,n,v,t,seed=0,k=(.05,.22),t0=0.,g=11.):
    q=t-t0
    if q<0:return []
    r=np.random.default_rng(seed);o=[]
    for i in range(n):
        a=r.uniform(0,6.283);s=r.uniform(.3,1)*v;u=r.uniform(.5,1.)*v*1.0;z=u*q-.5*g*q*q;kz=r.uniform(*k)
        if z<-kz:z=-kz*.2;a_=0
        d=min(q,2*u/g);o.append([put(rock(i%6),rz(r.uniform(0,360)+q*400*r.normal())@rx(q*500*r.normal()*(1 if z>0 else 0)),(c[0]+math.cos(a)*(s*d+.3*r.random()),c[1]+math.sin(a)*(s*d+.3*r.random()),c[2]+max(z,0)+kz*.3),kz)])
    return o
@shot
def c1(T):   # up out of the street
    g=.16;gr=lambda t:min(1.035,1-math.exp(-max(0,t-g)*5.2)*math.cos(max(0,t-g)*5.5))
    a=Actor('inky',[(0,D(sq=.80,hz=-.10,lx=-.36,rx=.36,lz=.0,rz=.0)),(g,D(sq=1.16,hz=.02,hp=-16,lx=-.30,ly=-.05,lz=-.10,rx=.30,ry=-.05,rz=-.10,shr=.03),1.6),(g+.42,D(sq=.97,lx=-.42,ly=-.16,lz=.26,rx=.42,ry=-.16,rz=.26,hp=16),.9),(g+.85,D(sq=1.,hp=22,ht=-22,lx=-.33,rx=.33,lz=.06,rz=.06),.8),(g+1.25,D(ht=20,hp=18),.8)],[(0,'closed'),(g,'shock'),(g+.6,'wow'),(g+1.1,'worry')],((0,'fist','fist'),(g,'open','open')),seed=21)
    def at(t,dt=1/30,f=a.at):a.k=1+(KG-1)*gr(t);return f(t,dt)
    a.at=at;a.air=lambda p,t:dict(p,y=36.5,z=-.2)
    pf=[(960+(i-7)*58,985-26*(i%3),105+26*(i%4),(i-7)*135,-40-75*(i%3),g+.03*(i%4),1.35) for i in range(15)]
    P=[Actor('p',[(0,D(turn=160 if i%2 else 185,hp=-10)),(g+.05,D(bend=-14,lx=-.36,ly=-.2,lz=.62,rx=.36,ry=-.2,rz=.62),1.4),(g+.5,D(turn=20 if i%2 else -18,bend=16))],[(0,'shock')],((0,'open','open'),),i=[0,3,5,1][i],seed=30+i,air=lambda p,t,i=i:dict(p,x=[-2.5,2.4,-1.5,1.6][i],y=[3.4,4.2,8,9.5][i]-max(0,t-g-.5)*4.6),walk=lambda t:D(ph=t*2.7,step=.4,run=1.) if t>g+.52 else None) for i in range(4)]
    def post(im,t,s):
        im0=im;a_=s.a;im=dust(im,pf,t,('F4E8D8','D0BCC0','9484A4'));m=G.draw([p.at(t) for p in P],s.S.cam[:3],s.S.cam[3:6],s.S.cam[6],ndc=s.N,L=LUP['d'],shadow=0);k=m[...,3:]/255.;im=im*(1-k)+m[...,:3]/255.
        return over(im,lambda c:streaks(c,t,960,300,40,.55,r0=640)) if g<t<g+.22 else im
    return Shot('d_up',[a],lambda t:lerp([(0,1.42,960,800,2),(g,1.42,960,790,2),(g+.17,1.04,960,525,-1.2),(T,1.10,960,500,.6)])(t),post=post,occ=lambda t:38*1.0,seed=21,hk=1.+0*2,shadow=0)
def giant(K,F,G_=((0,'relax','relax'),),seed=0,turn=0,**k):return Actor('inky',[(0,D(turn=turn))]+K,F,G_,seed=seed,k=KG,air=lambda p,t:dict(p,x=4.8,y=30),sp=.72,**k)
def birds(c,t,n=11,seed=2,cx=700,cy=360,sp=230):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=cx+r.normal()*230+t*sp*r.uniform(.8,1.3);y=cy+r.normal()*110-t*60*r.random();f=math.sin(t*16+i*1.7);z=r.uniform(13,26);c.drawPath(taper(resamp([(x-z,y-z*.7*f),(x-z*.4,y-z*.15),(x,y),(x+z*.4,y-z*.15),(x+z,y-z*.7*f)],16),[1,z*.13,z*.17,z*.13,1]),fillp('2A2440'))
@shot
def c2(T):   # above the roofs
    a=giant([(0,D(lx=-.34,rx=.34,hp=16)),(.10,D(tw=-16,ht=-30,hp=22,lx=-.42,ly=-.2,lz=.20,rx=.40,ry=-.14,rz=.16),1.),(.70,D(tw=16,ht=30,hp=20,hr=-6,lx=-.40,rx=.46,rz=.30),1.),(1.30,D(tw=0,ht=4,hp=8,hr=6,lx=-.28,ly=-.34,lz=.34,rx=.28,ry=-.34,rz=.34,shr=.03),1.1)],[(0,'wow'),(.7,'worry'),(1.35,'scared')],((0,'open','open'),),seed=23)
    d=np.linalg.norm(np.array([4.8,30,12])-getset('d_sky').cam[:3]);return Shot('d_sky',[a],lambda t:lerp([(0,1.10,1040,520,-1.6),(T,1.42,1050,430,1.)])(t),occ=d-1,seed=23,shadow=0,post=lambda im,t,s:over(im,lambda c:birds(c,t)))
def cracks3(s,c,o,t,n=9,R=5.,seed=5):   # splits running through the road
    r=np.random.default_rng(seed)
    for i in range(n):
        a=i/n*6.283+r.uniform(-.25,.25);p=np.array([o[0],o[1]],float);P=[p.copy()]
        for _ in range(9):a+=r.normal()*.34;p=p+np.array([math.cos(a),math.sin(a)])*R/9*r.uniform(.7,1.3);P.append(p.copy())
        m=max(2,int(len(P)*min(1,t*5)));Q=[];
        for q in P[:m]:
            w=s.M@np.array([*q,.06,1.])
            if w[3]<.4:break
            Q.append([(w[0]/w[3]+1)*960,(1-w[1]/w[3])*540,1/w[3]])
        if len(Q)<2:continue
        Q=np.array(Q);w=np.linspace(1,.12,len(Q))*Q[:,2]*r.uniform(70,130);T_=np.gradient(Q[:,:2],axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None]+1e-6;N=np.c_[-T_[:,1],T_[:,0]*.45];z=poly(list(Q[:,:2]+N*w[:,None])+list((Q[:,:2]-N*w[:,None])[::-1]));c.drawPath(z,fillp('1A1230'));c.drawPath(z,strk('F0E4EE',3.,.55))
@shot
def c3(T):   # the road breaks
    h=.24;z=lambda t:(7.5*(1-(t/h)**2.2) if t<h else 0)
    a=Actor('inky',[(0,D(turn=62,lap=-6)),(h,D(sq=.97))],seed=24,k=KG,air=lambda p,t:dict(p,x=2.0+1.2,y=9.2,z=z(t)-.05))
    def pre(im,t,s):return over(im,lambda c:cracks3(s,c,(1.6,5.4),t-h,11,6.5)) if t>h else im
    def post(im,t,s):
        im=dust(im,[(*(s.px((1.4+(i-6)*.42,4.3+.5*(i%3),.05))),88+20*(i%4),(i-6)*170,-70-45*(i%4),h+.02*(i%3),1.1) for i in range(13)],t,('F4E8D8','D0BCC0','9484A4'));return im*.2+.8 if h<=t<h+1.4/30 else im
    sk=lambda t:math.exp(-max(0,t-h)*5)*(t>h)
    return Shot('d_foot',[a],lambda t:(1.20-.08*E3(t/h)+.05*max(0,t-h),960+46*math.sin(t*88)*sk(t),560+40*math.sin(t*101+1)*sk(t),-2+5*sk(t)*math.sin(t*60)),props=lambda t:rocks((1.6,4.6,0),34,5.4,t,7,(.05,.24),h),pre=pre,post=post,seed=24,shadow=.5)
@shot
def c4(T):   # everyone runs
    P=[Actor('p',[(0,D(turn=[8,-10,4,-6,14,-14][i],bend=6,hp=-4)),(.35+.1*i,D(ht=[150,0,-60,0,70,0][i]*.4),1.2),(.8,D(ht=0))],[(0,['shock','angry','shock','worry','shock','shock'][i])],((0,'open','open'),),i=[4,1,7,2,6,3][i],seed=40+i*3,walk=lambda t,i=i:D(ph=t*(2.7+.2*(i%3))+i*.37,step=.42,run=1.),air=lambda p,t,i=i:dict(p,x=[-1.9,.95,-.5,2.2,-2.9,.2][i]+.12*math.sin(t*4+i),y=[4.4,3.8,7.2,7.6,9.4,10.6][i]-t*[4.2,3.6,4.8,4.4,5.,4.6][i])) for i in range(6)]
    q=Actor('inky',[(0,D(turn=20,hp=26,bend=12,lx=-.42,ly=-.36,lz=.30,rx=.42,ry=-.36,rz=.30)),(.3,D(ht=-16,hr=8,lz=.42,rz=.36),1.),(.8,D(ht=14,hr=-6,lz=.30,rz=.46),1.)],[(0,'scared'),(.7,'worry')],((0,'open','open'),),seed=26,k=KG,sp=.8,air=lambda p,t:dict(p,x=0,y=42,z=-.2))
    def pre(im,t,s):
        m=G.draw([q.at(t)],s.S.cam[:3],s.S.cam[3:6],s.S.cam[6],ndc=s.N,L=LUP['d'],shadow=0,rim=.12);o=cv2.warpAffine(((s.S.d>38)|((abs(s.S.wx)<6.2)&(s.S.wz>5.5)&(s.S.d<60))).astype(np.float32),s.Af[:2],(W,H));a=m[...,3:]/255.*o[...,None];im=im*(1-a)+m[...,:3]/255.*o[...,None];return dust(im,[(960+(i-6)*92,985-24*(i%3),112+24*(i%4),(i-6)*60,-40-30*(i%3),-.5+.05*(i%5),2.6) for i in range(13)],t,('F4E8D8','D0BCC0','9484A4'),amt=.95)
    return Shot('d_up',P,lambda t:(1.10+.05*t,960+8*math.sin(t*13),560+9*math.sin(t*17),1.4*math.sin(t*4)),pre=pre,seed=25,hk=1.3)
@shot
def c5(T):   # a whisper
    a=giant([(0,D(hp=6,lx=-.28,ly=-.34,lz=.34,rx=.28,ry=-.34,rz=.34)),(.06,D(bend=9,hp=8,rx=.10,ry=-.42,rz=.50,rf=-10,lx=-.30,lz=.16,shr=.03,ht=-10),1.6),(.55,D(ht=8,hr=6,bend=13),1.2)],[(0,'worry'),(.10,'guilty')],((0,'open','open'),(.05,'relax','point')),seed=27,talk=[(.22,lambda t:['O','O','E','E','M'][int(t*9)] if t<.5 else None)])
    return Shot('d_sky',[a],lambda t:(*pn(t,(2.35,960,570),(2.6,960,555),2),1.5),blur=5,seed=27,shadow=0,par=.3,hk=1.2,trk=0)
@shot
def c6(T):   # all the windows go
    Q=TM.WINS;Z=[]
    for i,(x,y,k) in enumerate(Q):Z.append((x,y,k,.06+.055*i))
    SHD=[]
    for i,(x,y,k,b) in enumerate(Z):SHD.append((Shards((0,0),26,620*k+300,(10+12*k,46*k+18),50+i,b,1300,.9,spread=(34*k,46*k)),x,y,k,b))
    def post(im,t,s):
        A=s.Af;SCk=SC
        def f(c):
            for S_,x,y,k,b in SHD:
                if t<b:continue
                q=A@np.array([x*SC,y*SC,1.]);X,Y=q[0]/SC,q[1]/SC;z=A[0,0];r=np.random.default_rng(int(x+y));P=[(X+math.cos(j/16*6.283)*62*k*z*(1.2 if j%2 else .6)*r.uniform(.8,1.2),Y+math.sin(j/16*6.283)*84*k*z*(1.2 if j%2 else .6)*r.uniform(.8,1.2)) for j in range(16)];p=poly(P);c.drawPath(p,fillp('1C1636'));c.drawPath(p,strk('F4FAFF',4.5*k));c.drawPath(p,strk('2A2A5A',1.8))
            for S_,x,y,k,b in SHD:
                if t<b:continue
                q=A@np.array([x*SC,y*SC,1.]);c.save();c.translate(q[0]/SC-60*k*0,q[1]/SC);S_(c,t);c.restore()
        return over(im,f)
    return Shot('d_face',[],lambda t:lerp([(0,1.20,760,540,2),(.5,1.10,960,540,-1.5),(T,1.16,1020,560,-2.4)])(t),post=post,seed=28,hk=2.6,shadow=0)
@shot
def c7(T):   # hands over his mouth
    a=giant([(0,D(bend=9,rx=.10,ry=-.42,rz=.50,lx=-.30,lz=.16)),(.05,D(sq=1.07,hp=-6,lx=-.44,ly=-.2,lz=.62,rx=.44,ry=-.2,rz=.62,bend=-4,shr=.05),1.7),(.36,D(sq=.96,hp=9,bend=8,lx=-.085,ly=-.40,lz=.53,rx=.085,ry=-.40,rz=.53,lf=20,rf=20,shr=.06),1.6),(.80,D(ht=-24,hr=5),1.4),(1.05,D(ht=22,hr=-5),1.4)],[(0,'guilty'),(.05,'shock'),(.40,D(name='scared',mo=0,teeth=0,mw=.01))],((0,'open','open'),),seed=29)
    d=np.linalg.norm(np.array([4.8,30,12])-getset('d_sky').cam[:3]);return Shot('d_sky',[a],lambda t:lerp([(0,2.6,1050,440,1.5),(.30,2.0,1050,470,-1),(T,1.66,1050,470,-.4)])(t),occ=d-1,seed=29,shadow=0,hk=1.4,post=lambda im,t,s:over(im,lambda c:birds(c,t,9,5,900,300,-300)))
@shot
def c8(T):   # Quill, looking up
    a=Actor('quill',[(0,D(turn=8,hp=10,lx=-.14,ly=.16,lz=.04,rx=.14,ry=.16,rz=.04)),(.10,D(hp=-26,bend=-8),1.),(.55,D(ry=-.34,rx=.14,rz=.62,rf=-30,hr=-4),1.2),(.95,D(rx=.30,ry=-.10,rz=.06,hp=-14,ht=-12,shr=-.01),1.2),(1.2,D(hp=-6,ht=0),1.3)],[(0,'stern'),(.14,'shock'),(1.0,D(n='stern',lid=.5,by=.6))],((0,'relax','relax'),(.5,'relax','grip'),(1.,'relax','relax')),seed=31)
    def pre(im,t,s):   # a very large shadow slides over him
        return im*(1-.45*E3(t*1.6))+np.array([.05,.03,.13])*.45*E3(t*1.6)
    return Shot('y_back',[a],lambda t:(*pn(t,(3.0,960,560),(2.4,960,590),1.6),-1.5+t),blur=7,seed=31,par=.5,hk=1.3,pre=pre,trk=0)
if __name__=='__main__':
    for n in sys.argv[4:]:
        t0=time.time();T=TM.DUR[n];f=SH[n](T);N=round(T*FPS);m=0
        for i in range(0,N) if STEP==1 else sorted({0,N//5,2*N//5,3*N//5,4*N//5,N-1}) if STEP==0 else range(0,N,STEP):
            p=f'{OUT}/{n}_{i:03d}.jpg'
            if STEP==1 and os.path.exists(p):
                for a in f.acts:a.at(i/FPS)
                continue
            im=f.frame(i/FPS);cv2.imwrite(p,(im[...,::-1]*255).astype(np.uint8),[1,97]);m+=1
        print(n,m,round((time.time()-t0)/max(1,m),2),flush=True)
