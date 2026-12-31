"""Part three of the film: Mrs Nosy, the river under the streets, Granny Knit, and the last train.   part3.py OUT SCALE STEP shots"""
import part2 as P2
from part2 import *
import worlds_part3 as W3
from worlds_part3 import TR,LOOP,WINS,FL
from legends import tubes,raw
from part1 import mayor_
SH.clear()
DU.clear();DU.update(c1=2.35,c2=2.35,c3=2.3,c4=2.05,c5=2.2,c6=4.0,c7=1.65,c8=1.35,c9=3.6,ca=1.7,cb=1.55,cc=1.6,cd=2.1,ce=2.2,cf=3.2,cg=3.1,ch=2.1,ci=2.3,cj=2.3,ck=2.5,cl=2.4,cm=1.5,cn=4.4,co=2.9,
 d1=2.8,d2=3.4,d3=2.5,d4=1.6,d5=4.0,d6=2.0,d7=2.4,d8=2.4,d9=2.5,da=2.5,db=3.1,dc=4.0,dd=2.3,de=2.2,df=2.4,dg=2.0,dh=2.2,di=5.0,dj=1.8,dk=2.2,dl=2.7,dm=1.3,dn=1.9,do=2.3,dp=3.0)
SETS.clear();SETS.update({k:'danchi' for k in 'c1 c2 c3 c4 c5 c6 c7 c8 c9 ca cb cc cd ce'.split()},**{k:'mizo' for k in('cf','cg')},**{k:'genba' for k in 'ch ci cj ck cl cm cn co'.split()},**{k:'station' for k in 'd1 d2 d3 d4 d5 d6 d7'.split()},d8='umi',d9='umi',**{k:'sora' for k in 'da db dc dd'.split()},**{k:'owari' for k in 'de df dg dh di dj dk dl dm dn do dp'.split()})
MUTE.update(danchi=.70,mizo=1.,genba=.86,station=1.,umi=1.,sora=1.,owari=.52)
ORDER='c1 c2 c3 c4 c5 c6 c7 c8 c9 ca cb cc cd ce cf cg ch ci cj ck cl cm cn co d1 d2 d3 d4 d5 d6 d7 d8 d9 da db dc dd de df dg dh di dj dk dl dm dn do dp'.split()
def talk(k,a,b):
    subprocess.run=lambda c,**o:P2._run([q.replace('vo4/','vo7/') if isinstance(q,str) else q for q in c],**o)
    try:return CH.talk(k,a,b)
    finally:subprocess.run=P2._run
EYE=np.eye(3);ZERO=np.zeros(3);NIGHT=(.62,.70,.92)
class Lines:   # any number of ropes whose shape is worked out afresh every frame
    def __init__(s,n,m,sg=8,cols=RED,line=.8,vivid=0):
        s.n,s.m,s.sg=n,m,sg;F=[]
        for k in range(n):
            i,j=np.meshgrid(np.arange(m-1),np.arange(sg),indexing='ij');i,j=i.ravel(),j.ravel();o=k*m*sg;j2=(j+1)%sg;a,b,c,d=o+i*sg+j,o+i*sg+j2,o+(i+1)*sg+j2,o+(i+1)*sg+j;F+=[np.c_[a,b,c],np.c_[a,c,d]]
        s.F=np.concatenate(F);an=np.linspace(0,2*math.pi,sg,endpoint=False);s.c,s.s=np.cos(an),np.sin(an);s.vivid=vivid;P=np.zeros((n,m,3));P[...,1]=np.linspace(0,1,m);P[...,0]=np.arange(n)[:,None]*.1;v,q=s.skin(P,.03);s.part=raw(v,q,s.F,['x'],cols,line)
    def skin(s,P,r):
        P=np.asarray(P,float);T=np.gradient(P,axis=1);T/=np.linalg.norm(T,axis=2)[...,None]+1e-9;up=np.where(np.abs(T[:,0,2:3])>.9,np.array([0,1.,0]),np.array([0,0,1.]));S_=np.zeros_like(T);S_[:,0]=np.cross(T[:,0],up);S_[:,0]/=np.linalg.norm(S_[:,0],axis=1)[:,None]+1e-9
        for i in range(1,s.m):q=S_[:,i-1]-T[:,i]*(S_[:,i-1]*T[:,i]).sum(1)[:,None];S_[:,i]=q/(np.linalg.norm(q,axis=1)[:,None]+1e-9)   # carried along the rope, never flipped
        U_=np.cross(S_,T);N=S_[:,:,None]*s.c[None,None,:,None]+U_[:,:,None]*s.s[None,None,:,None];R=np.broadcast_to(np.asarray(r,float),(s.n,s.m)) if np.ndim(r)!=1 else np.broadcast_to(np.asarray(r)[None],(s.n,s.m));return (P[:,:,None]+N*R[:,:,None,None]).reshape(-1,3).astype(np.float32),N.reshape(-1,3).astype(np.float32)
    def __call__(s,P,r=.03,**k):v,n=s.skin(P,r);return dict(put(s.part,EYE,ZERO,1.),v=v,n=n,lines=[],vivid=s.vivid,**k)
def bez(P,m=30):P=W3.spl(P,12);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.linspace(0,u[-1],m);return np.stack([np.interp(q,u,P[:,j]) for j in range(3)],1)
def quilt(P,**k):   # look-at basis for a head: turn, pitch, roll
    pass
class Nosy:   # only the head and as much neck as she likes.  path(t) -> (points from the window to the head, turn, pitch, roll)
    def __init__(s,path,F,talk=(),seed=0,k=1.32,F2=None):
        s.a=Actor('longneck',[(0,D(turn=0))],F,((0,'relax','relax'),),talk=talk,seed=seed,lively=.6);s.path=path;s.k=k;s.nk=Lines(1,110,14,('E8D8C8','9A7A96'),1.1);s.rn=Lines(9,9,5,('9A7A96','7A5E7E'),0.);s.ink=False;s.t=None;s.seed=seed;s.b=s.a.b;s.B=s.a.B
    def curve(s,P,E,R,t):   # along the way she came, then a soft bend up into the back of her head.  Never a corner
        D_=bez(P+[E],240);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(D_,axis=0),axis=1))];L=l[-1];d=min(.62*s.k,.55*L);i=int(np.searchsorted(l,L-d));i=max(2,min(i,237));p0=D_[i];t0=D_[i]-D_[max(0,i-14)];t0/=np.linalg.norm(t0)+1e-9;t1=R@A(0,-.30,1.);t1/=np.linalg.norm(t1);g=np.linalg.norm(E-p0);u=np.linspace(0,1,60)[:,None];h=(2*u**3-3*u**2+1)*p0+(u**3-2*u**2+u)*t0*g*1.25+(-2*u**3+3*u**2)*E+(u**3-u**2)*t1*g*1.15
        Q=np.r_[D_[:i],h];l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];q=np.linspace(0,l[-1],110);Q=np.stack([np.interp(q,l,Q[:,j]) for j in range(3)],1)
        for _ in range(4):Q[1:-1]=(Q[:-2]+2*Q[1:-1]+Q[2:])/4
        T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;n=np.cross(T,A(0,1,0));n/=np.linalg.norm(n,axis=1)[:,None]+1e-6;en=np.clip(q/.9,0,1)*np.clip((l[-1]-q)/1.1,0,1)*min(1,l[-1]/3);return Q+n*(.075*np.sin(q*2.3-t*5.2)*en*en*(3-2*en))[:,None]
    def _go(s,dt):s.t=(s.t or 0)+dt
    def at(s,t,dt=1/30):
        s.t=t;L=s.a.at(t);F,h=s.a.B.at['head'];F=np.asarray(F,float);h=np.asarray(h,float);P,tu,pi,ro=s.path(t);H=np.array(P[-1],float);R=rz(tu)@rx(-pi)@ry(ro);s.H=H;s.R=R;o=[]
        for q in L:
            if list(q['part'].bones)!=['head']:continue
            M=(R@F.T)*s.k;o.append(dict(q,v=((q['v']-h)@M.T+H).astype(np.float32),n=(q['n']@(R@F.T).T).astype(np.float32),lines=[((l-h)@M.T+H,nn@(R@F.T).T,w) for l,nn,w in q['lines']],k=s.k))
        E_=H+R@A(0,.012,.05)*s.k;C_=s.curve([np.array(p,float) for p in P[:-1]],E_,R,t);N_=len(C_);w=1+.045*np.sin(np.arange(N_)*.27-t*5);r=.060*s.k*w;r[-9:]*=np.linspace(1,.80,9);o.append(s.nk(C_[None],r))
        i=np.linspace(12,N_-13,9).astype(int);T=np.gradient(C_,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;Q=[]
        for j in i:u=np.cross(T[j],A(.1,1,.2));u/=np.linalg.norm(u)+1e-9;v=np.cross(T[j],u);Q.append([C_[j]+(u*math.cos(a)+v*math.sin(a))*r[j]*1.0 for a in np.linspace(0,5.9,9)])
        o.append(s.rn(np.array(Q),.0075*s.k)) if np.linalg.norm(np.diff(C_,axis=0),axis=1).sum()>2.2 else 0;s.B.at['head']=(R,H);return o
FLAT=lambda c:(c,c)
_PP={}
def parts(n,f):
    if n not in _PP:
        _PP[n]=f()
        for q in _PP[n]:q.flat=1   # big flat faces take no edge light
    return _PP[n]
def B(c,s,cols,ln=.9,r=.0,st=None):return Part((lambda p:bx(p,c,s,r)) if r else (lambda p:np.max(np.abs(p-A(*c))-A(*s),axis=1)),tuple(np.array(c)-s-.04),tuple(np.array(c)+s+.04),st or max(.014,min(s)*.5),['x'],cols,ln)
def many(L,cols,st,ln=.6):   # lots of small blocks as one thing
    lo=np.min([np.array(c)-s for c,s in L],0)-.04;hi=np.max([np.array(c)+s for c,s in L],0)+.04;return Part(lambda p:np.minimum.reduce([np.max(np.abs(p-A(*c))-A(*s),axis=1) for c,s in L]),tuple(lo),tuple(hi),st,['x'],cols,ln)
def place3(L,o,R=EYE,k=1.,**q):return [dict(put(p,R,np.asarray(o,float),k),**q) for p in L]
def sunk(a,z=-.04):   # whatever is under the ground stays there, and out of the puddles
    at0=a.at
    def at(t,dt=1/30):
        o=[]
        for q in at0(t,dt):v=q['v'].copy();v[:,2]=np.maximum(v[:,2],z);o.append(dict(q,v=v,lines=[l for l in q['lines'] if np.asarray(l[0])[:,2].min()>0]))
        return o
    a.at=at;return a
_SHEET=[('8A9AA2','56666E'),('7A8A94','4C5A64'),('9AA8AE','62727A'),('7E8E96','50606A'),('8A9AA2','56666E')]
def awning(t,br=None,sag=0.):   # corrugated tin over the window below.  br = the moment it lets go
    o=[]
    for i in range(5):
        P_=parts('tin%d'%i,lambda:[Part(lambda p:np.maximum(np.maximum(np.abs(p[:,2]+.012*np.sin(p[:,0]*52))-.016,np.abs(p[:,0])-.235),np.abs(p[:,1])-.62),(-.26,-.66,-.06),(.26,.66,.06),.017,['x'],_SHEET[i],.9)]);x=7.25+.45*i;u=max(0,t-br-.03*abs(i-2)) if br is not None else 0;d=[1.,.6,.2,-.5,-1.][i]
        z=11.06-4.9*u*u*2-.10*sag*(1-abs(i-2)/3.);R=rx(8+sag*9+u*(170+60*i))@ry(d*u*190);o+=place3(P_,(x-d*u*.9,-.66-u*(.5+.3*(i%2)),z),R)
    return o
def vandal(x,y,turn,t,sq=1.,h=0.,roll=0.,pitch=0.,spin=0.):   # police van.  front towards -y
    W_=('F2F2F8','9EA2C0');N_=('2A3C7E','141E4A');GL_=('8AC8E0','4A88AC');K_=('241E38','120E20')
    P_=parts('van',lambda:[B((0,.0,.80),(.98,2.35,.48),W_,1.2,.12,.045),B((0,.22,1.62),(.92,2.05,.50),W_,1.2,.15,.045),B((0,.0,.86),(1.0,2.37,.17),N_,.8,.05,.05),B((0,-1.80,1.62),(.80,.06,.33),GL_,.9,.03,.03),many([((s*.915,y_,1.66),(.03,.52,.26)) for s in(-1,1) for y_ in(-1.05,.25,1.5)],GL_,.03,.9),B((0,-2.36,.42),(.92,.10,.14),K_,.9,.04,.03),B((0,2.36,.42),(.92,.10,.14),K_,.9,.04,.03),many([((s*.66,-2.36,.86),(.18,.05,.10)) for s in(-1,1)],FLAT('FFF6CC'),.02,.8),many([((s*.80,2.36,.95),(.10,.04,.18)) for s in(-1,1)],FLAT('FF5A4A'),.02,.8),B((0,-.9,2.16),(.72,.16,.07),W_,.9,.03,.03),B((-.42,-.9,2.26),(.27,.14,.10),FLAT('FF4A4A'),.9,.03,.025),B((.42,-.9,2.26),(.27,.14,.10),FLAT('5A9AFF'),.9,.03,.025),many([((0,-2.44,.62),(.34,.03,.09))],W_,.02,.7)]);WH_=parts('wheel',lambda:[Part(lambda p:np.maximum(np.hypot(p[:,1],p[:,2])-.36,np.abs(p[:,0])-.13),(-.18,-.4,-.4),(.18,.4,.4),.03,['x'],('241E38','120E20'),1.),Part(lambda p:np.maximum(np.hypot(p[:,1],p[:,2])-.19,np.abs(p[:,0])-.15),(-.2,-.23,-.23),(.2,.23,.23),.03,['x'],('C8D0E0','7A84A8'),.8)])
    R=rz(turn)@ry(roll)@rx(pitch);o=A(x,y,h);S_=np.diag([1+.10*(1-sq),1.,1.]);out=[]
    for q in P_:d=put(q,EYE,ZERO,1.);v=d['v'].copy();v[:,2]=np.where(v[:,2]>1.0,1.0+(v[:,2]-1.0)*(sq if abs(sq-1)>.01 else 1),v[:,2]);v[:,2]-=(1-sq)*.75*np.clip(1-np.hypot(v[:,0]/.9,(v[:,1]-.4)/1.3),0,1)*(v[:,2]>1.6);out.append(dict(d,v=((v@S_)@R.T+o).astype(np.float32),n=(d['n']@R.T).astype(np.float32),lines=[]))
    for s in(-1,1):
        for y_ in(-1.5,1.5):out+=place3(WH_,o+R@A(s*.90,y_,.36),R@rx(spin))
    return out
COVER=lambda:parts('cover',lambda:[Part(lambda p:(lambda r,a:np.maximum(r-.62,np.abs(p[:,2]-.03)-(.030+.014*((np.abs(r-.55)<.05)|(np.abs(r-.33)<.03)|((r>.33)&(r<.55)&(np.abs(((a*12/6.283)%1)-.5)<.16))|(r<.10)))))(np.hypot(p[:,0],p[:,1]),np.arctan2(p[:,1],p[:,0])),(-.66,-.66,-.03),(.66,.66,.11),.018,['x'],('8A8EB4','3E4070'),1.2)])
HOLE=lambda:parts('hole',lambda:[Part(lambda p:np.maximum(np.hypot(p[:,0],p[:,1])-.60,np.abs(p[:,2]+.012)-.022),(-.64,-.64,-.06),(.64,.64,.04),.015,['x'],FLAT('0A0818'),.0),Part(lambda p:np.maximum(np.abs(np.hypot(p[:,0],p[:,1])-.64)-.055,np.abs(p[:,2]-.008)-.018),(-.72,-.72,-.03),(.72,.72,.05),.016,['x'],('8A8EA8','4A4A6E'),.9)])
def swing(t,a,w,d=4.):return math.exp(-max(0,t)*d)*math.sin(t*w)*a*(t>0)
def torchlight(x,y,z,tx,ty,tz,an=12,r=22,c=(1.25,1.15,.86)):return ((x,y,z),(tx,ty,tz),an,r,c)
MH=(8.2,-6.1)   # the manhole in the road
# ------------------------------------------------------------------ the flats
@shot
def c1(T):   # they've stopped getting lost
    N=['cop','builder','cabbie','rider','nurse','chef','cop2','suit','tourist','girl'];B_=[]
    for i,n in enumerate(N):
        r,l=divmod(i,2);h=chaser(n,.2-1.7*r,-9.6+2.3*l,3.4,4,turn=90,weave=0.,ph=.0,face='stern');h.seed=40+i;B_.append(h)
    def post(im,t,s):return vig(over(beams(hot(im,k=.4),s,tipv2(B_,s),k=.8),lambda c:feet(c,s,t,B_[:4])),.4)
    return LCam('W_danchi',B_,C((0,(8.2,-10.9,.50),(-1,-8.2,1.25),23,3),(T,(12.0,-10.6,.75),(4.5,-8.3,1.20),24,-2)),lights=LITE(B_,r=2.8),key=lambda t:((12,-14.,7.5),(3+3.*t,-8.2,.6),30,24,(.55,.62,.80)),post=post,seed=301,hk=1.2,rim=.34)
def tipv2(B_,s,m=6):return [q for q in tips(B_)][:m]
@shot
def c2(T):   # somebody is teaching them
    m=mayor_([(0,D(turn=172,lx=-.16,ly=.10,lz=.10,rx=.18,ry=-.10,rz=.04,hp=2)),(.55,D(turn=166,rx=.30,ry=-.60,rz=.60,re=0,ht=-10,tw=6),2.4),(1.5,D(hr=8,hp=-4),1.1)],[(0,'smirk'),(1.4,'laugh')],((0,'fist','relax'),(.55,'fist','point')),seed=302,air=lambda p,t:dict(p,x=1.4,y=-16.15,z=14.9),lively=.7)
    B_=[Hunter('cop',[(0,D(turn=170,hp=6)),(.8,D(hp=-6,ht=14),2.),(1.3,D(hp=10),2.)],[(0,'stern')],((0,'fist','fist'),),seed=3,up=D(r=(.16,-.24,.60)),wob=.2,air=lambda p,t:dict(p,x=-.2,y=-17.1,z=14.9)),Hunter('suit',[(0,D(turn=186,hp=10))],[(0,'stern')],((0,'fist','fist'),),seed=5,hold=(('r','phone'),),up=D(r=(.16,-.34,.40)),wob=.2,air=lambda p,t:dict(p,x=3.0,y=-17.0,z=14.9))]
    return LCam('W_danchi',[m]+B_,C((0,(3.4,-11.6,14.5),(1.25,-16.2,16.1),30,5),(T,(2.6,-12.7,14.75),(1.25,-16.2,16.22),33,1)),key=lambda t:((4.4,-10.5,18.8),(1.4,-16.2,16.),22,16,(.66,.70,.80)),post=lambda im,t,s:vig(hot(im,k=.3),.4),seed=302,hk=.7,rim=.42)
AW=(8.15,-.88,11.12)   # where he stands on the tin
def onled(K=(),F=((0,'scared'),),G_=((0,'open','open'),),seed=0,turn=0,**o):return kid([(0,D(turn=turn,hz=-.04,bend=-4,hp=-4,lx=-.40,rx=.40,ly=.06,ry=.06,lz=.10,rz=.10,shr=.05))]+list(K),list(F),G_,seed=seed,**dict(D(air=lambda p,t:dict(p,x=AW[0],y=AW[1],z=AW[2]),lively=1.3),**o))
@shot
def c3(T):   # out along the corridor and off the end of it
    j0,j1=.92,1.42;V_=5.2
    def air(p,t):
        if t<j0:x=2.75-V_*(j0-t);return dict(p,x=x,y=-.80,z=11.2+1.0*S01((t-j0+.16)/.16))
        if t<j1:u=(t-j0)/(j1-j0);return dict(p,x=2.75+(AW[0]-2.75)*u,y=-.80+.06*u,z=12.2-1.06*u+3.2*u*(1-u))
        return dict(p,x=AW[0],y=AW[1],z=AW[2]-.10*math.exp(-(t-j1)*7)*math.cos((t-j1)*22))
    a=kid([(0,D(turn=90,hp=-6,lx=-.30,rx=.30,ly=-.2,ry=-.2,lz=.26,rz=.26)),(j0-.03,D(bend=18,lx=-.50,rx=.56,ly=-.30,ry=-.40,lz=.60,rz=.80,sq=1.06),3.4),(j1-.02,D(bend=26,hz=-.34,sq=.84,lx=-.40,rx=.40,ly=-.2,ry=-.2,lz=-.05,rz=-.05),4.5),(j1+.26,D(turn=0,bend=-4,hz=-.04,sq=1.,lx=-.40,rx=.40,ly=.06,ry=.06,lz=.10,rz=.10,hp=-4,shr=.05),2.6),(j1+.6,D(ht=-24),1.5)],[(0,'shock'),(j0,'scared'),(j1,'hurt'),(j1+.3,'worry')],((0,'fist','fist'),(j0,'open','open')),seed=303,walk=lambda t:D(ph=t*2.7,step=.46 if t<j0-.05 else 0.,run=1. if t<j0-.05 else 0.),air=air,wind=(-.5,0,.1))
    B_=[chaser(n,-3.4-1.2*i,-.80,5.0,i+3,turn=90,weave=.04) for i,n in enumerate(('cop','sumo','nurse','cabbie'))]
    for h in B_:
        a0=h.air;h.air=lambda p,t,a0=a0:(lambda q:dict(q,x=min(q['x'],1.9-.0),z=11.2))(a0(p,t))
    def cam(t):u=S01(t/1.35);return np.array([5.0+4.6*u,-7.6+.9*u,11.6+.9*u]),np.array([1.9+5.4*u,-.6,12.35-.15*u]),23+4*u,-6+8*u
    return LCam('W_danchi',[a]+B_,jolt(cam,[(j1,.09)]),props=lambda t:awning(t,sag=(.5*math.exp(-(t-j1)*5)*math.cos((t-j1)*20) if t>j1 else 0)),lights=LITE(B_,r=2.4),key=lambda t:((-1,-12,3.),(a.p['x'] if hasattr(a,'p') else 0,-.4,12.),13,22,(.42,.44,.42)),post=lambda im,t,s:vig(beams(hot(im,k=.4),s,tips(B_),k=.5),.38),seed=303,hk=.9,rim=.36)
def sash(t,o):   # her window: two panes that swing out
    x,z,w,h=WINS['nosy'];P_=parts('sash',lambda:[Part(lambda p:np.maximum(np.max(np.abs(p-A(.325,0,h/2))-A(.325,.028,h/2),axis=1),-np.max(np.abs(p-A(.325,0,h/2))-A(.235,.10,h/2-.10),axis=1)),(-.03,-.06,-.03),(.69,.06,h+.03),.022,['x'],('F2F0E4','A8A8B8'),.9),B((.325,0,h/2),(.245,.008,h/2-.09),('5E8A8E','34565E'),.0)]);e=112*E3_((t-o)/.30)+swing(t-o-.24,16,17)
    return place3(P_,(x-w/2,-.06,z),rz(-e))+[dict(q,v=(q['v']*A(-1,1,1)).astype(np.float32),n=q['n']*A(-1,1,1),mir=True) for q in []]+place3(P_,(x+w/2,-.06,z),rz(180+e))
NW=(5.6,.75,15.5)
@shot
def c4(T):   # a window opens
    o=.42;a=onled([(o-.05,D(ht=30,hp=-24,sq=1.04),2.6)],[(0,'worry'),(o,'shock')],seed=304)
    def pa(t):u=S01((t-.80)/1.30);return [(5.6,1.5,13.9),(5.6,1.15,14.5),(5.6,.80-.35*u,14.95+.1*u),(5.6,.72-.98*u,15.0+.62*u)],-6+34*S01((t-1.2)/.8),10-10*u,9*math.sin(t*2.2)*u
    n=Nosy(pa,[(0,'sus')],seed=305)
    return LCam('W_danchi',[a,n],C((0,(8.95,-3.0,11.7),(6.2,-.2,14.7),25,8),(.9,(8.7,-2.8,12.2),(5.95,-.1,15.0),28,5),(T,(7.7,-3.1,13.6),(5.7,-.1,15.4),32,2)),props=lambda t:awning(t)+sash(t,o),key=lambda t:((8,-7,17.5),(5.8,0,15.4),16,16,(.30,.33,.38)),post=lambda im,t,s:vig(hot(im,k=.3),.42),seed=304,hk=.6,rim=.34)
@shot
def c5(T):   # then the head comes out
    def pa(t):
        u=S01((t+.35)/1.35);v=S01((t-.95)/1.15);x=.16*math.sin(t*2.4)*(1-v)+.46*v;return [(5.6,1.5,13.9),(5.6,1.15,14.5),(5.6+.2*x,.45-.45*u,15.05),(5.6+.6*x,-.02-.62*u-.1*v,15.32+.10*v),(5.6+x,-.02-1.02*u-.22*v,15.60+.12*u+.20*v)],-16+34*S01((t-.35)/.6)-40*S01((t-1.15)/.7),4-12*S01((t-1.2)/.6),11*math.sin(t*2.7)
    n=Nosy(pa,[(0,'sus'),(.55,'smirk'),(1.4,'laugh')],seed=306)
    return LCam('W_danchi',[n],C((0,(6.55,-3.5,15.05),(5.62,-.2,15.66),33,-4),(T,(6.30,-3.6,15.25),(5.86,-.5,15.86),34,3)),props=lambda t:sash(1.2+t,.42),key=lambda t:((8.,-6,18.),(5.7,-.4,15.6),16,16,(.30,.33,.38)),post=lambda im,t,s:vig(hot(im,k=.3),.42),seed=305,hk=.6,rim=.40)
_NP=None
def nosytalk(u):   # the whole way down: out, along, past the fan, under it, and back up to him
    global _NP
    if _NP is None:_NP=bez(np.array([(5.6,1.5,13.9),(5.6,1.0,14.7),(5.6,.10,15.25),(5.75,-.95,15.55),(6.45,-1.62,15.30),(7.6,-1.80,14.65),(8.9,-1.78,14.05),(9.75,-1.72,13.25),(9.70,-1.72,12.40),(8.95,-1.72,11.95),(8.05,-1.66,11.98),(7.18,-1.42,12.40)],float),260)
    n=min(259,max(20,259*u));i=int(n);f=n-i;q=_NP[min(i,259)]*(1-f)+_NP[min(i+1,259)]*f;return _NP,i,q
@shot
def c6(T):   # then the neck.  then more neck
    g=lambda t:min(1.,.30+.15*S01(t/.9)+.16*S01((t-.6)/1.3)+.39*S01((t-1.6)/1.9))
    def pa(t):
        P,i,q=nosytalk(g(t));k=[P[int(z)] for z in np.linspace(0,max(4,i-6),16)];a_=P[min(259,i+8)]-P[max(0,i-16)];a_=a_/np.linalg.norm(a_);tu=math.degrees(math.atan2(a_[0],-min(a_[1],-.35)));e=S01((g(t)-.80)/.18);return k+[q],tu*.9*(1-e)+64*e,-math.degrees(math.asin(np.clip(a_[2],-1,1)))*-.45*(1-e)-4*e,13*math.sin(t*2.1)*(1-.6*e)
    n=Nosy(pa,[(0,'smirk'),(1.1,'sus'),(2.4,'laugh'),(3.3,'smirk')],seed=307)
    a=onled([(0,D(ht=28,hp=-26)),(1.0,D(ht=34,hp=-20),1.4),(2.0,D(ht=30,hp=-6),1.6),(2.75,D(ht=6,hp=8),2.),(3.05,D(turn=-60,ht=-10,hp=0,lean=10,lx=-.36,rx=.34,lz=.34,rz=.34,ly=-.2,ry=-.1),3.)],[(0,'shock'),(1.4,'worry'),(2.2,'shock'),(3.1,'scared')],seed=308)
    def cam(t):h=nosytalk(g(t))[2];u=S01(t/T);return A(8.6-.5*u,-6.9+1.1*u,14.9-2.3*u),A(7.0+.4*u,-.7,14.4-1.7*u)*.70+h*.30,26+5*u,5-8*u
    return LCam('W_danchi',[a,n],cam,props=lambda t:awning(t)+sash(3,.42),key=lambda t:((10.5,-9,18.),(7.3,-.6,13.4),20,18,(.28,.31,.36)),post=lambda im,t,s:vig(hot(im,k=.3),.4),seed=306,hk=.5,rim=.36)
def stairpos(u):f=int(math.floor(u));r=min(1,max(0,(u-f)*1.18-.09));s=1 if f%2==0 else -1;a=-13.1 if s>0 else -9.5;return a+s*3.6*r,FL*(f+r),s
def climber(n,u0,v,seed):
    def air(p,t):u=u0+v*t;x,z,s=stairpos(u);x2,_,s2=stairpos(u+.10);tn=90*s if s==s2 else 180;return dict(p,x=x,y=-2.32,z=z+.05*abs(math.sin((u*6)*math.pi)),turn=tn,hp=-10)
    h=HO.get(n,());up=dict(UPS.get(n,{}));[up.setdefault(q,(.26 if q=='r' else -.26,-.42,.30)) for q,_ in h]
    return Hunter(n,[(0,D(lx=-.30,rx=.30,ly=-.2,ry=-.2,lz=.3,rz=.3))],[(0,'shout' if seed%3 else 'angry')],((0,'fist','fist') if n!='sumo' else (0,'claw','claw'),),seed=60+seed,walk=lambda t:D(ph=(u0+v*t)*3.,step=.40,run=1.),air=air,hold=h,up=up,lively=1.3)
@shot
def c7(T):   # eleven on the stairs
    N=['cop','chef','nurse','builder','girl','cop2','cabbie','rider','idol','suit','biglen'];B_=[climber(n,3.95-.30*i,1.05,i) for i,n in enumerate(N)]
    return LCam('W_danchi',B_,C((0,(-9.6,-8.6,8.2),(-11.2,-2.2,9.9),27,7),(T,(-9.2,-7.6,10.4),(-11.3,-2.2,12.2),29,2)),lights=LITE(B_,r=2.4),key=lambda t:((-5,-14,5.),(-11.3,-2.,9.5+1.5*t),18,24,(.55,.56,.50)),post=lambda im,t,s:vig(beams(hot(im,k=.4),s,tips(B_)[:6],k=.5),.38),seed=307,hk=1.1,rim=.34)
RZ=19.6+.06
@shot
def c8(T):   # four on the roof
    B_=[]
    for i,(n,x) in enumerate((('sumo',7.0),('cop',8.35),('chef',9.6),('builder',10.9))):
        h=HO.get(n,());up={q:((.20 if q=='r' else -.20),-.62,.10) for q,_ in h};B_.append(Hunter(n,[(0,D(turn=0,bend=14,hp=10)),(.12+.09*i,D(bend=44,hp=30,hz=-.03,ly=-.40,lx=-.34,lz=-.02),3.)],[(0,FX.get(n,'angry')),(.7,'shout' if i%2 else 'greedy')],((0,'fist','fist') if n!='sumo' else (0,'claw','claw'),),seed=70+i,hold=h,up=up,wob=.5,air=lambda p,t,x=x:dict(p,x=x,y=.52,z=RZ+.06)))
    return LCam('W_danchi',B_,C((0,(8.0,-5.6,19.5),(8.9,.2,20.72),27,-6),(T,(8.4,-4.7,19.7),(8.9,.2,20.78),29,3)),lights=LITE(B_,r=2.6),key=lambda t:((7.5,-7,15.),(8.9,.4,20.8),20,16,(.55,.54,.50)),post=lambda im,t,s:vig(beams(hot(im,k=.4),s,tips(B_),k=.8),.38),seed=308,hk=1.,rim=.4)
def close(t,wx=0.):return [(5.6,.10,15.25),(5.75,-.95,15.55),(6.45,-1.62,15.30),(7.6,-1.80,14.65),(8.9,-1.85,14.05),(9.75,-1.95,13.25),(9.70,-2.05,12.40),(8.95,-2.05,11.80),(7.9,-1.85,11.70),(7.02+.10*math.sin(t*1.7)+wx,-1.05,12.40+.04*math.sin(t*2.3))]
@shot
def c9(T):   # and the man in 6B
    g=talk('nosy',3.36,6.42);n=Nosy(lambda t:(close(t,.16+.20*S01((t-.2)/.4)),50+6*math.sin(t*2)-34*S01((t-1.15)/.3)*S01((2.5-t)/.3),2+3*math.sin(t*3.1),12*math.sin(t*1.9)-10),[(0,'smirk'),(1.0,'sus'),(1.7,'smirk'),(2.6,'laugh')],[(.30,g)],seed=309,k=1.42)
    a=onled([(0,D(turn=-58,lean=8,ht=-6,lx=-.34,rx=.30,ly=-.1,ry=.0,lz=.20,rz=.20)),(1.35,D(ht=26,hp=-6,lean=2),1.8),(2.0,D(ht=-10,hp=4,turn=-30),1.6),(2.85,D(hp=10,hr=6),1.6)],[(0,'scared'),(.9,'sus'),(1.4,'wow'),(2.1,'sus'),(2.9,'bored')],seed=309)
    return LCam('W_danchi',[a,n],C((0,(7.75,-4.6,12.55),(7.62,-.9,12.36),41,2),(T,(7.72,-4.0,12.5),(7.66,-.9,12.38),43,-2)),props=lambda t:awning(t),key=lambda t:((5.2,-6.5,15.),(7.6,-.8,12.3),15,14,(.32,.34,.36)),post=lambda im,t,s:vig(hot(im,k=.3),.42),seed=309,hk=.5,rim=.38,blur=1.2,near=5.)
def bunch(p,R):   # flowers for somebody who isn't his wife
    P_=parts('bunch',lambda:[Part(lambda p:cone(p,(0,0,-.16),(0,0,.12),.016,.075),(-.10,-.10,-.2),(.10,.10,.2),.009,['x'],('F2EAD8','A89AA8'),.9),many([((.05*math.cos(a),.05*math.sin(a),.20+.03*(i%2)),(.01,.01,.06)) for i,a in enumerate(np.linspace(0,6.28,7)[:-1])],('4E9A5E','2A5E46'),.008,.5),Part(lambda p:np.minimum.reduce([np.linalg.norm(p-A(.085*math.cos(a)*(i>0),.085*math.sin(a)*(i>0),.27+.03*(i%2)),axis=1)-.046 for i,a in enumerate(np.linspace(0,6.28,8)[:-1])]),(-.16,-.16,.19),(.16,.16,.37),.009,['x'],('F04A6A','9A1E48'),.9)]);return place3(P_,p,R,1.15,vivid=1)
@shot
def ca(T):   # caught
    x,z,w,h=WINS['six'];sh=.72
    m=Actor('biglen',[(0,D(turn=-34,hp=-4,ht=-10,rx=.30,ry=-.30,rz=.10,lx=-.22,lz=.05)),(.42,D(turn=0,hp=0,ht=0,sq=1.05,rx=.26,ry=-.30,rz=.14),3.6),(sh+.28,D(sq=.98,hp=4,shr=.10),1.4)],[(0,'smirk'),(.42,'shock'),(1.05,'worry')],((0,'fist','fist'),),seed=310,air=lambda p,t:dict(p,x=x+.02,y=.62,z=z-.72),lively=.5)
    bl=lambda t:h*E3_((t-1.12)/.30)
    def props(t):
        c,F=m.B.at['hands']['r'] if m.B.__dict__.get('at') else (np.array([x,.2,z+.5]),EYE);o=bunch(np.asarray(c)+A(0,-.03,.08),rz(0));q=bl(t);P_=parts('blind',lambda:[Part(lambda p:np.max(np.abs(p-A(0,0,-h/2))-A(w/2-.02,.012+.006*np.sin(p[:,2]*60),h/2),axis=1) if 0 else np.maximum(np.maximum(np.abs(p[:,0])-w/2+.02,np.abs(p[:,2]+h/2)-h/2),np.abs(p[:,1]+.034*(((p[:,2]*9)%1)-.5))-.012),(-w/2,-.06,-h-.02),(w/2,.06,.03),.013,['x'],('C8A878','7A5E4A'),.9)]);o+=place3(P_,(x,.06,z+h+h*.0-0+(h-q)*1.0),EYE) if q>.02 else [];return o
    n=Nosy(lambda t:([(12.6,-1.7,15.4),(12.9,-1.5,14.3),(12.4,-1.35,13.4),(11.75,-.95-.0*t,13.15)],150-6*math.sin(t*3),4,-16+5*math.sin(t*2.5)),[(0,'smirk'),(1.2,'laugh')],seed=311,k=1.1)
    return LCam('W_danchi',[m,n],C((0,(10.35,-3.4,13.15),(10.85,.2,13.45),34,-3),(T,(10.45,-3.0,13.2),(10.85,.2,13.45),36,2)),props=props,key=lambda t:((9.2,-5,14.6),(10.8,.2,13.4),16,12,(.34,.32,.30)),post=lambda im,t,s:vig(hot(im,k=.4),.42),seed=310,hk=.5,rim=.36)
@shot
def cb(T):   # the biggest one jumps
    L_=.60;b=.92
    su=Hunter('sumo',[(0,D(turn=8,lx=-.62,rx=.62,ly=-.2,ry=-.2,lz=.75,rz=.75,hp=14)),(L_,D(hz=-.30,sq=.82,bend=18,lz=.1,rz=.1,hp=0),5.),(L_+.2,D(hz=-.10,sq=1.,lx=-.5,rx=.5,lz=.2,rz=.2),2.4),(b,D(lx=-.6,rx=.6,lz=.95,rz=.95,sq=1.08,hp=-10),4.)],[(0,'shout'),(L_+.08,'smirk'),(b-.02,'shock')],((0,'open','open'),),seed=71,air=lambda p,t:dict(p,x=8.95,y=-.74,z=(AW[2]+max(0,1-t/L_)**1.0*7.4*(1.+0*t) if t<L_ else AW[2]-.16*math.exp(-(t-L_)*6)*math.cos((t-L_)*24)-.10*(t>L_)-7.5*max(0,t-b)**2)),lively=1.2)
    a=onled([(.30,D(ht=20,hp=-30),3.),(L_,D(turn=60,sq=.92,hz=-.1,lx=-.45,rx=.40,lz=.5,rz=.5),4.),(b,D(turn=20,lx=-.5,rx=.5,lz=.95,rz=.95,sq=1.10,hp=-16,hz=.04),4.)],[(0,'sus'),(.3,'shock'),(L_+.12,'worry'),(b,'shock')],seed=312);a.air=lambda p,t:dict(p,x=7.55,y=AW[1],z=AW[2]-.12*math.exp(-max(0,t-L_)*6)*math.sin(max(0,t-L_)*22)-7.5*max(0,t-b-.03)**2+.10*(t>L_)*S01((t-L_)/.1)*(t<b))
    def post(im,t,s):return vig(smoke(im,s,ruin((8.4,-.8,11.0),b,5,.5,4,.45,.4),t,('D8DCE4','9AA4B4','5E6880')),.38)
    return LCam('W_danchi',[a,su],jolt(C((0,(9.9,-5.6,12.0),(8.1,-.6,13.0),25,-5),(L_,(9.7,-5.2,11.6),(8.2,-.6,12.2),26,0),(b,(9.6,-5.1,11.4),(8.2,-.6,12.1),26,3),(T,(9.6,-5.0,11.2),(8.2,-.8,10.7),25,6)),[(L_,.13),(b,.10)]),props=lambda t:awning(t,b,sag=(1.3+.8*math.exp(-(t-L_)*5)*math.cos((t-L_)*24) if t>L_ else 0)),key=lambda t:((12,-8,15.),(8.3,-.6,12.2),18,16,(.36,.38,.40)),post=post,seed=311,hk=1.,rim=.36)
def tubmouth(t,o,sl=1.05):   # the cover slides off its hole
    u=E3_((t-o)/.34);return place3(HOLE(),(*MH,.012))+place3(COVER(),(MH[0]+sl*u,MH[1]+.25*u,.02),rz(120*u))
@shot
def cc(T):   # down
    z=lambda t:11.0-1.2*t-2.55*t*t;yy=lambda t:-1.0-(MH[1]+1.0)*-1*S01(t/1.45) if 0 else -1.0+(MH[1]+1.0)*min(1,t/1.35)
    a=kid([(0,D(turn=170,bend=-24,hp=-58,lx=-.62,rx=.62,ly=-.1,ry=-.1,lz=.8,rz=.7,lap=40,rap=20,lay=.2,ray=-.2)),(.5,D(turn=130,lx=-.5,rx=.66,lz=.5,rz=.9),2.2),(1.0,D(turn=210,lx=-.66,rx=.5,lz=.9,rz=.5),2.2)],[(0,'shock')],((0,'open','open'),),seed=313,air=lambda p,t:dict(p,x=7.9+.3*t,y=yy(t),z=max(.6,z(t)),lean=24*math.sin(t*6),pitch=0),lively=2.2,wind=(0,0,3.))
    m=sunk(Actor('kappa',[(0,D(turn=20,hp=-52,rx=.40,ry=-.1,rz=.5))],[(0,'calm')],((0,'claw','claw'),),seed=314,air=lambda p,t:dict(p,x=MH[0],y=MH[1]+.12,z=-1.30+.25*S01((t-.75)/.3)),k=1.15))
    def cam(t):zz=max(.6,z(t));return np.array([9.1,min(-.35,yy(t)+1.5),zz+4.6-.4*t]),np.array([8.15,yy(t)-1.1,zz-1.6]),23+2*t,-14+34*t
    return LCam('W_danchi',[a,m],cam,props=lambda t:tubmouth(t,.45),key=lambda t:((5,-10,z(t)+5 if z(t)>1 else 6),(8,-4,0),30,26,(.72,.76,.88)),post=lambda im,t,s:vig(hot(im,k=.3),.4),seed=312,hk=1.6,rim=.36)
@shot
def cd(T):   # mind the step.  He catches him on his shoulders, sags, straightens up, and takes him down
    g=talk('man',.40,1.46);L_=.56;q0=1.46
    def zk(t):   # how far out of the hole he is
        u=t-L_;b=-.40*math.exp(-u*7.)*math.sin(min(u,.9)*15.) if u>0 else 0.;return -.92+.16*S01(t/.35)+b-2.4*S01((t-q0)/.34)
    m=sunk(Actor('kappa',[(0,D(turn=22,hp=-34,lx=-.34,ly=-.16,lz=.92,rx=.34,ry=-.16,rz=.92)),(L_-.04,D(hp=4,bend=8,shr=.10,lx=-.30,rx=.30,ly=-.30,ry=-.30,lz=.66,rz=.66,sq=.92),4.),(L_+.24,D(hp=-6,bend=0,shr=0,sq=1.02,hr=6),2.),(1.12,D(hr=-8,ht=8),1.6)],[(0,'calm')],((0,'claw','claw'),),talk=[(.16,g)],seed=315,air=lambda p,t:dict(p,x=MH[0],y=MH[1]+.04,z=zk(t)),k=1.30,lively=.6),-.03)
    SH_=1.13   # his shoulders, above his feet
    def air(p,t):
        zs=zk(t)+SH_
        if t<L_:u=t/L_;return dict(p,x=MH[0]+.05*(1-u),y=MH[1]+.17,z=zs-.18+.18+(1-u*u*.72-.28*u)*3.6)
        return dict(p,x=MH[0]+.01*math.sin(t*20)*math.exp(-(t-L_)*5),y=MH[1]+.17,z=zs)
    sit=D(turn=22,hz=-.30,bend=6,hp=-4,lx=-.15,rx=.15,ly=-.36,ry=-.36,lz=-.10,rz=-.10,lax=-.17,rax=.17,lay=-.36,ray=-.36,laz=-.10,raz=-.10,lap=-8,rap=-8)
    a=sunk(kid([(0,D(turn=22,bend=-6,hp=20,lx=-.50,rx=.50,ly=-.12,ry=-.12,lz=.86,rz=.86,hz=.02,lax=-.12,rax=.12,lay=-.14,ray=-.10,laz=.14,raz=.10,lap=20,rap=20)),(L_-.10,D(**dict(sit,lx=-.46,rx=.46,lz=.62,rz=.62)),3.6),(L_,D(**dict(sit,sq=.86,hp=16)),4.4),(L_+.22,D(**dict(sit,sq=1.03,hp=-6)),2.4),(1.0,D(hp=24,ht=0),1.6),(q0-.04,D(hp=-10,lz=-.02,rz=-.02),2.)],[(0,'shock'),(L_,'hurt'),(L_+.30,'wow'),(1.05,'sus'),(q0,'shock')],((0,'open','open'),(L_+.10,'fist','fist')),seed=316,air=air,wind=(0,0,2.2)),-.03)
    a.K=[a.K[0]]+a.K[1:]
    def props(t):
        o=E3_((t-1.60)/.15);u=1-o;return place3(HOLE(),(*MH,.012),EYE,1.34)+place3(COVER(),(MH[0]-1.42*u,MH[1]+.10*u,.02+.02*u),rz(150*u),1.28)
    def post(im,t,s):return vig(over(smoke(hot(im,k=.3),s,ruin((*MH,.05),1.74,4,.35,6,.4,.3),t,('C8CCD8','8E96A8','5E6680')),lambda c:[ringw(c,s,MH,t-1.74,1.8,'E8ECF8',.3)]+[splash(c,s,(MH[0]+q,MH[1]-.7,.02),t-L_-.02,1.1,7,j,.34) for j,q in enumerate((-.6,.6))]),.42)
    return LCam('W_danchi',[m,a],jolt(C((0,(9.75,-10.2,.85),(8.15,-6.1,1.75),25,4),(L_,(9.65,-10.0,.85),(8.18,-6.1,1.10),27,1),(1.2,(9.55,-9.7,.90),(8.18,-6.1,1.05),29,0),(T,(9.4,-9.6,.85),(8.18,-6.1,.62),29,-2)),[(L_,.12),(1.74,.09)]),props=props,key=lambda t:((4.4,-4.2,4.8),(8.2,-6.2,.6),24,14,(.95,.82,.60)),post=post,seed=313,hk=.6,rim=.24,blur=1.,near=6.)
@shot
def ce(T):   # and somebody parks on it
    st=.62;sl=1.42;X=lambda t:MH[0]-16*(1-min(1,t/st))**1.55
    sz=lambda t:2.40+max(0,(sl-t))*13. if t<sl else 2.40-.92*E3_((t-sl)/.10)
    su=Hunter('sumo',[(0,D(turn=20,lx=-.6,rx=.6,lz=.9,rz=.9,bend=0,hz=-.0)),(sl-.02,D(hz=-.32,sq=.84,bend=16,lx=-.55,rx=.55,ly=-.3,ry=-.3,lz=.0,rz=.0,hp=8),5.),(sl+.35,D(sq=1.,hr=10),1.4)],[(0,'shout'),(sl+.03,'shock'),(sl+.45,'worry')],((0,'open','open'),),seed=72,air=lambda p,t:dict(p,x=MH[0]+.15,y=MH[1]+.05,z=sz(t)-.02),lively=.8)
    C1=Hunter('cop',[(0,D(turn=-60)),(1.1,D(ht=40),2.),(1.5,D(ht=0,turn=20,hp=-20,bend=-8),3.)],[(0,'stern'),(1.45,'shock')],((0,'fist','fist'),),seed=73,hold=(('r','torch'),),up=D(r=(.26,-.5,.24)),walk=lambda t:D(ph=t*2.4,step=.40 if .8<t<1.2 else .02,run=.6),air=lambda p,t:dict(p,x=MH[0]+1.9+1.0*S01((t-.72)/.5) if t>.7 else 60.,y=MH[1]-1.5-.5*S01((t-.72)/.5)))
    bump=lambda t:-6*math.exp(-max(0,t-st)*5)*math.cos(max(0,t-st)*17) if t>st else 3.
    def post(im,t,s):
        im=smoke(im,s,ruin((MH[0]-3,MH[1]-.9,.1),st-.2,5,.5,8,.5,.35)+ruin((*MH,2.),sl,5,.6,9,.45,.5),t,('D8DCE8','9AA2B8','5E6680'));return vig(hot(im,k=.4),.38)
    return LCam('W_danchi',[su,C1],jolt(C((0,(11.6,-13.6,1.0),(6.5,-6.0,1.3),23,-5),(st,(12.0,-13.2,1.0),(8.5,-6.1,1.35),25,0),(T,(11.6,-12.6,1.15),(8.5,-6.1,1.65),26,3)),[(st,.08),(sl,.20)]),props=lambda t:vandal(X(t),MH[1],90,t,1. if t<sl else 1-.36*E3_((t-sl)/.10)+.10*math.exp(-(t-sl)*6)*math.sin((t-sl)*22),0,0,bump(t),X(t)*150),lights=lambda t:[(X(t)-.2,MH[1]-1.6,2.6,6.,'FF4A4A' if int(t*7)%2 else '5A8AFF')]+LITE([C1],r=2.6)(t),key=lambda t:((4.4,-4.2,6.),(8.2,-6.4,.8),30,18,(.80,.76,.68)),post=post,seed=314,hk=.9,rim=.12)
# ------------------------------------------------------------------ nine streets down
def ride(K,F,G_,my,seed,k=1.,**o):   # Inky on his back
    return kid([(0,D(turn=180,bend=22,hz=-.10,lx=-.20,rx=.20,ly=-.46,ry=-.46,lz=.16,rz=.16,lax=-.20,rax=.20,lay=-.34,ray=-.34,laz=.30,raz=.30,lap=-20,rap=-20,hp=-6))]+list(K),F,G_,seed=seed,**dict(D(air=lambda p,t:dict(p,x=.05+.05*math.sin(my(t)*2.2),y=my(t)-.62,z=.60+.05*math.sin(my(t)*4.4)),lively=1.),**o))
def wade(K,my,seed,F=((0,'calm'),),G_=((0,'claw','claw'),),talk=(),go=1):
    return sunk(Actor('kappa',[(0,D(turn=180,bend=20,hp=-14,lx=-.52,rx=.52,ly=-.2,ry=-.2,lz=.05,rz=.05))]+list(K),list(F),G_,talk=talk,seed=seed,walk=(lambda t:D(ph=my(t)*1.1,step=.34,run=0)) if go else None,air=lambda p,t:dict(p,x=.05*math.sin(my(t)*2.2),y=my(t),z=-.34+.05*math.sin(my(t)*4.4),lean=p['lean']+5*math.sin(my(t)*2.2)),k=1.25,lively=.8),-.02)
def grates(s):return [((0,y+2.1,3.8),np.array([0,0,-1.])) for y in np.arange(1.,82,8.)]
def shaft(im,s,k=1.):   # light coming down through the grates
    S=skia.Surface(W//2,H//2);c=S.getCanvas();c.clear(skia.ColorBLACK);c.scale(W/3840,H/2160)
    for j,y in enumerate(np.arange(1.,82,8.)):
        cl=[(1,.80,.45),(.55,.92,1.),(1,.62,.48),(1,.88,.55),(.66,.95,.70),(1,.70,.84)][j%6];Q=[pj(s,p) for p in((-.45,y+2.1,3.75),(.45,y+2.1,3.75),(1.0,y+2.1,.02),(-1.0,y+2.1,.02))]
        if not all(Q) or min(q[1] for q in Q)<1.2:continue
        P_=[q[0] for q in Q];c.drawPath(poly(P_),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([skia.Point(*map(float,(P_[0]+P_[1])/2)),skia.Point(*map(float,(P_[2]+P_[3])/2))],[skia.Color4f(*cl,.42*k).toColor(),skia.Color4f(*cl,.08*k).toColor()])))
    q=cv2.resize(S.makeImageSnapshot().toarray()[...,:3][...,::-1].astype(np.float32)/255,(W,H));return im+q*(1.02-im*.55)
@shot
def cf(T):   # on his back
    my=lambda t:7.+3.4*t;m=wade([],my,317);a=ride([(1.0,D(ht=24,hp=-22),1.4),(2.1,D(ht=-22,hp=-16),1.4)],[(0,'wow'),(1.8,'smile' if 'smile' in FACES_ else 'wow')],((0,'fist','fist'),),my,318)
    def wake(c,s,t):
        for i in range(7):u=(t*2.2+i/7)%1;y=my(t-.45*u)+.55;r=.35+1.5*u;[c.drawPath(taper(resamp([p[0] for p in [pj(s,(sd*r*.55+.0,y-.9*u-.2*q*q,.03)) for q in(0,.5,1.,1.5)] if p],12) if all(pj(s,(sd*r*.55,y-.9*u-.2*q*q,.03)) for q in(0,.5,1.,1.5)) else [(0,0),(1,1)],[.5,3.4*(1-u)+.6,.5]),fillp('BFF6EE',.75*(1-u))) for sd in(-1,1)]
    return LCam('W_mizo',[m,a],lambda t:(np.array([-2.0+.9*S01(t/T),my(t)+3.7,1.55-.1*S01(t/T)]),np.array([.05,my(t)-.3,1.22]),31+2*t,-6+4*t),lights=lambda t:[(0,my(t)+1.2,2.2,3.2,'FFE0A8')],key=lambda t:((.8,my(t)+5.5,3.2),(0,my(t),.8),22,14,(.55,.66,.66)),post=lambda im,t,s:vig(over(shaft(im,s),lambda c:wake(c,s,t)),.45),seed=315,hk=.8,rim=.42)
CUC=lambda:parts('cuc',lambda:[Part(lambda p:np.minimum(cone(p,(-.17,0,0),(0,0,.015),.030,.036),cone(p,(0,0,.015),(.17,0,0),.036,.028))+.003*np.sin(p[:,0]*90)*np.cos(np.arctan2(p[:,2],p[:,1])*5),(-.23,-.06,-.06),(.23,.06,.08),.009,['x'],('5AC04A','1E7A4A'),.9),Part(lambda p:np.linalg.norm(p-A(.205,0,-.002),axis=1)-.013,(.18,-.03,-.03),(.23,.03,.03),.006,['x'],('F2D23E','B8862E'),.4)])
def chalkcuc(im,s,p,t):   # what he'd like, drawn in the air
    q=pj(s,p)
    if q is None or t<0:return im
    q,z=q;k=640/z*s.l/24;u=min(1,t/.35);r=np.random.default_rng(int(t*8))
    def f(c):
        O=[(-1.05,.10),(-.9,-.12),(-.4,-.24),(.3,-.24),(.9,-.10),(1.08,.12),(.9,.30),(.3,.26),(-.4,.26),(-.9,.30),(-1.05,.10)];P_=resamp([q+V(a*k,b*k) for a,b in O],80);n=max(3,int(80*u));j=lambda P:[p_+V(r.normal(),r.normal())*1.1 for p_ in P];c.drawPath(poly([*j(P_[:n])],False) if 0 else spline(j(P_[:n:3])+[P_[n-1]],False,.5),strk('FFFFFF',10,.95))
        if u>=1:
            for a,b in((-.7,.04),(-.35,.14),(0,-.02),(.35,.12),(.7,.02)):c.drawLine(*(q+V(a*k,b*k-6)),*(q+V(a*k+k*.05,b*k+7)),strk('FFFFFF',5,.9))
            words(c,'x 1',q[0]+k*1.55,q[1]+k*.05,k*.42,'FFFFFF',skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()))
    return over(im,f)
@shot
def cg(T):   # one cucumber
    Y0=30.4;my=lambda t:Y0-.35+.35*S01(t/.4);gv=1.55
    m=wade([(.25,D(turn=196,bend=8,hp=-10,ht=-38,hr=10,lx=-.74,ly=-.26,lz=.40),1.8),(gv+.10,D(lx=-.66,ly=-.20,lz=.62,ht=-24),1.6),(gv+.50,D(lx=-.42,ly=-.40,lz=.34,hp=6,ht=-6),2.6),(gv+.85,D(hp=4,hr=-6),3.),(gv+1.15,D(hp=-14,hr=6),3.)],my,319,[(0,'calm'),(gv+.5,'smile')],((0,'point','claw'),(gv-.1,'open','claw'),(gv+.12,'fist','claw')),go=0)
    a=ride([(.3,D(ht=20,hp=14,lean=-6),1.6),(.95,D(ht=-12,hp=6,hr=12),1.5),(gv-.35,D(lx=-.42,ly=-.62,lz=.34,hr=0,ht=-22,hp=16),1.8),(gv+.25,D(lx=-.2,ly=-.4,lz=.2),1.6)],[(0,'worry'),(.5,'sus'),(1.1,'smile'),(gv+.5,'shock'),(gv+1.,'smile')],((0,'fist','fist'),(gv+.2,'fist','fist')),my,320)
    def props(t):
        o=[]
        if m.B.__dict__.get('at') and a.B.__dict__.get('at'):
            ha=np.asarray(a.B.at['hands']['l'][0]);hm=np.asarray(m.B.at['hands']['l'][0]);u=S01((t-gv)/.12);cut=S01((t-gv-.80)/.05)*.45
            if t>gv-.42 and t<gv+1.12:p=ha*(1-u)+hm*u+A(0,-.03,.06);R=rz(30+20*u)@ry(-20-50*u);o+=[dict(q,v=q['v']) for q in place3(CUC(),p,R@np.diag([1-cut,1,1]),1.5,vivid=1)]
        return o
    def post(im,t,s):
        F,h=m.B.at['head'];im=shaft(im,s,.9);im=chalkcuc(im,s,np.asarray(h)+A(-.95,-.1,.62),t-.55) if .55<t<gv+.35 else im
        def f(c):
            r=np.random.default_rng(5)
            for k0 in(gv+.80,gv+1.08):   # crunch
                u=(t-k0)/.34
                if 0<u<1:
                    q,z=pj(s,np.asarray(h)+np.asarray(F)@A(0,-.20,.05));k=300/z*s.l/24
                    for i in range(8):a_=r.uniform(-2.8,-.3);d=k*u*r.uniform(.5,1.2);p=q+V(math.cos(a_)*d,math.sin(a_)*d+k*1.3*u*u);c.drawPath(ell(*p,7*(1-u)+2,5*(1-u)+2),fillp(['8AE05A','C8F08A'][i%2]));
        return vig(over(im,f),.45)
    return LCam('W_mizo',[m,a],C((0,(1.9,Y0+3.0,1.45),(-.05,Y0-.1,1.36),33,4),(1.2,(1.75,Y0+2.8,1.40),(-.10,Y0-.1,1.42),34,1),(T,(1.4,Y0+2.7,1.35),(-.02,Y0-.1,1.46),35,-3)),props=props,lights=lambda t:[(0,Y0+1.2,2.2,3.2,'FFE0A8')],key=lambda t:((1.6,Y0+4.5,3.0),(0,Y0,1.),22,12,(.60,.68,.66)),post=post,seed=316,hk=.6,rim=.40)
# ------------------------------------------------------------------ the building site
IP=(0.,4.6)
RING=[('cop',-3.1,9.6),('builder',-1.9,9.0),('sumo',-.55,9.7),('nurse',.75,9.0),('chef',2.0,9.5),('cabbie',3.2,9.2),('girl',-3.9,10.9),('suit',-2.4,10.9),('biglen',-.9,11.2),('idol',.6,11.0),('rider',1.9,11.1),('tourist',3.4,11.0),('cop2',4.4,10.0),('kit',-4.6,9.9)]
def site(t0=0,F='greedy',seed=80,mk=None,arms=1,R_=RING):   # hunters holding one enormous net between them
    B_=[]
    for i,(n,x,y) in enumerate(R_):
        tn=math.degrees(math.atan2(IP[0]-x,y-IP[1]));up=D(l=(-.34,-.30,.86),r=(.34,-.30,.86)) if arms and i<6 else D(l=(-.36,-.44,.30),r=(.36,-.44,.30));B_.append(Hunter(n,[(0,D(turn=tn,hp=4))],[(0,F if i%3 else 'angry'),(.5+.1*(i%5),['shout','greedy','laugh'][i%3])],((0,'fist','fist') if n!='sumo' else (0,'claw','claw'),),seed=seed+i,up=up,wob=.7,air=lambda p,t,x=x,y=y,i=i:(lambda m:dict(p,x=x+m[0],y=y+m[1],z=m[2]))(mk(i,t) if mk else (0,0,0)),lively=1.3))
    return B_
_NET=None
def net(t,y0=8.95,y1=10.3,x=3.9,z=1.95,sag=.5,drop=0.):   # rope, knotted, held over their heads
    global _NET
    if _NET is None:_NET=(Lines(17,25,5,('F2E8CC','A8946E'),.45),Lines(9,33,5,('F2E8CC','A8946E'),.45),Lines(2,33,6,('C89A5A','7A5230'),.7))
    f=lambda u,v:np.stack([(u*2-1)*x,y0+(y1-y0)*v,z-.0*v+.22*np.sin(u*15+t*4)*.35*(.3+v)-sag*(1-np.abs(u*2-1)**2)*np.sin(v*math.pi)-drop*(1-v)+.05*np.sin(u*8+v*6+t*7)],-1);a=np.linspace(0,1,17);b=np.linspace(0,1,25);c=np.linspace(0,1,9);d=np.linspace(0,1,33)
    return [_NET[0](f(a[:,None]*np.ones(25),b[None]*np.ones((17,1))),.014),_NET[1](f(np.ones((9,1))*d[None],c[:,None]*np.ones(33)),.014),_NET[2](f(np.ones((2,1))*d[None],np.array([[0.],[1.]])*np.ones(33)),.030)]
FL_=lambda t,k=1.:((-7.5,-1.,6.5),(0,6.6,.6),34,26,(.44*k,.42*k,.40*k))
@shot
def ch(T):   # up through the floor
    M_=IP;m=sunk(Actor('kappa',[(0,D(turn=164,hp=-6,lx=-.3,ly=-.2,lz=.7)),(.75,D(ht=30,hp=-14),2.),(1.0,D(ht=-34),2.),(1.30,D(ht=0,hp=8),2.)],[(0,'calm')],((0,'claw','claw'),),seed=321,air=lambda p,t:dict(p,x=M_[0]-.10,y=M_[1]+.24,z=-2.4+1.42*E3_((t-.10)/.24)-1.6*S01((t-1.45)/.35)),k=1.15,lively=.7),-.03)
    a=sunk(kid([(0,D(turn=172,hp=-8,lx=-.34,rx=.34,ly=-.30,ry=-.30,lz=.06,rz=.06)),(.80,D(sq=1.06,hp=-14),3.),(1.35,D(turn=120,ht=-30,hp=10),1.8),(1.85,D(turn=172,ht=0,hp=-12),2.)],[(0,'smile'),(.62,'sus'),(.80,'shock'),(1.5,'worry')],((0,'open','open'),),seed=322,air=lambda p,t:dict(p,x=M_[0]+.42+.80*S01((t-1.05)/.30),y=M_[1]-.10,z=-2.4+1.55*E3_((t-.30)/.26)+.85*E3_((t-1.05)/.22)+.25*math.sin(math.pi*min(1,max(0,(t-1.05)/.32))))),-.03)
    lt=lambda t:t>.72
    def pre(im,t,s):return im if lt(t) else im*np.array([.42,.40,.62],np.float32)
    def post(im,t,s):
        fl=max(0,1-(t-.72)/.22) if lt(t) else 0;return vig(im*(1+.5*fl)+.25*fl,.4)
    f=LCam('W_genba',[m,a],C((0,(-1.5,7.9,.55),(.12,4.6,.55),30,4),(.7,(-1.4,7.7,.60),(.15,4.6,.75),32,1),(T,(-1.0,7.8,.85),(.55,4.6,1.0),26,-2)),props=lambda t:place3(HOLE(),(M_[0]+.14,M_[1],.012),EYE,1.25)+place3(COVER(),(M_[0]-1.35*E3_((t-.02)/.18),M_[1]-.75*E3_((t-.02)/.18),.03+.35*math.sin(math.pi*min(1,t/.2))),ry(-20*math.sin(math.pi*min(1,t/.2))),1.2),key=lambda t:((3.,9.5,4.4),(0,4.6,.5),24,14,(1.25,1.18,1.0) if lt(t) else (.05,.05,.08)),pre=pre,post=post,seed=317,hk=.7,rim=.2)
    return f
@shot
def ci(T):   # they brought a net
    st=lambda i,t:(0,-.55*sum(E3_((t-.5-.45*j-.02*(i%3))/.16) for j in range(4))*.55,.05*sum(math.sin(math.pi*min(1,max(0,(t-.5-.45*j-.02*(i%3))/.16))) for j in range(4)))
    B_=site(mk=st);a=kid([(0,D(turn=180,bend=4,lx=-.30,rx=.30,ly=-.1,ry=-.1,lz=.10,rz=.10)),(.9,D(bend=-8,lx=-.40,rx=.40,lz=.30,rz=.30,ht=22),1.8),(1.5,D(ht=-24),1.8)],[(0,'shock')],((0,'open','open'),),seed=323,air=lambda p,t:dict(p,x=IP[0],y=IP[1]-.35*S01((t-.9)/.4)))
    stp=lambda t:.55*sum(E3_((t-.5-.45*j)/.16) for j in range(4))*.55
    return LCam('W_genba',[a]+B_,jolt(C((0,(-1.6,1.0,1.55),(.3,9.5,1.75),23,-5),(T,(1.1,1.5,1.05),(-.1,9.2,1.65),25,3)),[(.5+.45*j,.045) for j in range(4)]),props=lambda t:net(t,9.0-stp(t),10.6-stp(t)),key=lambda t:FL_(t,.7),post=lambda im,t,s:vig(hot(im,k=.4),.36),seed=318,hk=.9,rim=.3)
ND=[(math.cos(a)*1.45*r,math.sin(a)*1.15*r) for a,r in((-2.5,1.),(-.6,1.05),(2.6,1.1),(.5,1.),(-1.9,1.25),(-1.2,1.3),(2.0,1.2),(1.1,1.25))]
def spike(x,y,z,lean,az,k=1.):P_=parts('ndl',lambda:[Part(lambda p:cone(p,(0,0,.02),(0,0,.5),.002,.055),(-.09,-.09,-.03),(.09,.09,.6),.016,['x'],('E8ECFA','8088B8'),1.),Part(lambda p:cone(p,(0,0,.5),(0,0,7.),.055,.060),(-.10,-.10,.42),(.10,.10,7.1),.030,['x'],('E8ECFA','8088B8'),1.)]);return place3(P_,(x,y,z),rz(az)@rx(lean),k)
NT=lambda i:.16+.20*i-.012*i*i
@shot
def cj(T):   # eight of them, one at a time
    a=kid([(0,D(turn=30,bend=-4,lx=-.36,rx=.36,ly=-.1,ry=-.1,lz=.2,rz=.2))]+[q for i in range(8) for q in((NT(i),D(sq=1.05,shr=.12,lx=-.20-.1*(i%2),rx=.20+.1*((i+1)%2),lz=.45,rz=.45,ly=-.2,ry=-.2,ht=(34 if i%2 else -34),hp=-6,turn=20+34*(-1)**i),4.),(NT(i)+.10,D(sq=.98,shr=.06),2.))]+[(1.85,D(ht=0,hp=-40,turn=8,lx=-.2,rx=.2,lz=.3,rz=.3),1.6)],[(0,'worry')]+[(NT(i),'shock' if i%2 else 'scared') for i in range(8)]+[(1.85,'scared')],((0,'open','open'),),seed=324,air=P(*IP))
    def props(t):
        o=[]
        for i,(x,y) in enumerate(ND):
            u=(NT(i)-t)/.14;z=max(0,u)*7.5
            if u<1.4:az=math.degrees(math.atan2(y,x))+90;o+=spike(IP[0]+x,IP[1]+y,z-.10,-9+swing(t-NT(i),2.4,40,9),az)
        return o
    def post(im,t,s):
        im=smoke(im,s,sum([ruin((IP[0]+x,IP[1]+y,.05),NT(i),3,.26,20+i,.4,.35) for i,(x,y) in enumerate(ND)],[]),t,('F2E8F0','B8A8CC','7A6A9E'))
        def f(c):
            for i,(x,y) in enumerate(ND):
                ringw(c,s,(IP[0]+x,IP[1]+y),t-NT(i),1.1,'FFFFFF',.22);q=pj(s,(IP[0]+x,IP[1]+y,.02));u=t-NT(i)
                if q and u>0:
                    r=np.random.default_rng(i);k=260/q[1]*s.l/24*min(1,u/.05)
                    for j in range(5):b=j*1.256+r.uniform(-.3,.3);p=q[0]+V(math.cos(b),math.sin(b)*.35)*k*r.uniform(.6,1.1);c.drawPath(taper(resamp([q[0],(q[0]+p)/2+V(r.normal(),r.normal())*6,p],8),[4.5,3,.5]),fillp('2A2040',.9))
        return vig(over(hot(im,k=.3),f),.4)
    return LCam('W_genba',[a],jolt(C((0,(1.9,1.0,.55),(0,4.7,1.1),25,-5),(1.7,(1.2,.7,.50),(0,4.7,1.25),24,3),(T,(1.0,.8,.45),(0,4.8,1.75),22,5)),[(NT(i),.10) for i in range(8)]),props=props,key=lambda t:((-2.4,-1.6,4.0),(0,4.6,.8),26,14,(.80,.76,.70)),post=post,seed=319,hk=1.1,rim=.30)
KK=2.25
def knitter(K,F,talk=(),seed=0,G_=((0,'claw','claw'),),x=IP[0],y=IP[1]-.15,**o):   # she stands over him on her needles.  faces the hunters
    return Actor('spider',[(0,D(turn=180,bend=22,lx=-.22,rx=.22,ly=-.40,ry=-.40,lz=.16,rz=.16,hp=4))]+list(K),F,G_,talk=talk,seed=seed,air=o.pop('air',lambda p,t:dict(p,x=x,y=y,z=o.get('z',-.05))),k=KK,lively=.8)
def crouch(K,F,seed,turn=180,G_=((0,'open','open'),),y=IP[1]+.55,**o):return kid([(0,D(turn=turn,hz=-.16,bend=10,lx=-.24,rx=.24,ly=-.24,ry=-.24,lz=.24,rz=.24,shr=.06))]+list(K),F,G_,seed=seed,air=P(IP[0]+o.pop('dx',0.),y),**o)
@shot
def ck(T):   # oh, sweetheart
    g=talk('knit',.24,2.06);w=knitter([(.25,D(bend=52,hp=16,hr=8),1.2),(1.3,D(hr=-8,hp=10),1.)],[(0,'smile'),(1.8,'smirk')],[(.22,g)],325)
    a=crouch([(.35,D(hp=-34),1.6),(1.2,D(hp=-40,hr=10),1.2)],[(0,'scared'),(1.1,'worry')],326)
    return LCam('W_genba',[w,a],C((0,(-1.9,8.7,.75),(.05,4.7,1.95),22,5),(T,(-1.1,8.3,.85),(.05,4.8,2.12),23,-2)),key=lambda t:((-4.,9.5,4.6),(0,4.8,1.7),24,16,(.95,.90,.82)),post=lambda im,t,s:vig(hot(im,k=.35),.42),seed=320,hk=.7,rim=.40)
@shot
def cl(T):   # that's not a net
    g=talk('knit',3.06,4.64);w=knitter([(0,D(bend=40,hp=6)),(.28,D(bend=24,hp=-4,ht=0,hr=0),1.8),(1.55,D(lx=-.10,rx=.10,ly=-.44,ry=-.44,lz=.26,rz=.26,hp=2),2.4)],[(0,'smirk'),(.4,'smirk'),(1.5,'laugh')],[(.12,g)],327)
    B_=site(F='greedy',seed=100,mk=lambda i,t:(0,-.85,0),R_=RING[:6]);a=crouch([],[(0,'worry'),(.9,'sus')],328)
    for i,h in enumerate(B_):h.F=[(0,'greedy'),(.9+.08*i,'worry'),(1.5+.05*i,'shock')];a0=h.air;h.air=lambda p,t,a0=a0:(lambda q:dict(q,lz=q['lz']-.55*S01((t-.9)/.8),rz=q['rz']-.55*S01((t-.9)/.8)))(a0(p,t))
    return LCam('W_genba',[w,a]+B_,C((0,(1.5,11.9,2.75),(.0,5.0,2.20),25,-4),(T,(.7,11.2,2.55),(.0,4.9,2.35),30,2)),props=lambda t:net(t,8.15,9.4,3.6,1.9-.55*S01((t-.9)/.8)),key=lambda t:((-4.,8.5,5.0),(0,4.8,2.2),24,16,(.90,.86,.78)),post=lambda im,t,s:vig(hot(im,k=.35),.42),seed=321,hk=.7,rim=.36,blur=.8,near=9.)
_WL=None
def wool(t,t0,B_,src,n=14):   # red wool, everywhere at once
    global _WL
    if _WL is None:_WL=Lines(14,46,7,('F0344E','8A1238'),.75,vivid=1)
    P_=[];g=np.random.default_rng(3)
    for i in range(14):
        h=B_[i%len(B_)];x,y=h.p['x'],h.p['y'];u=S01((t-t0-.035*i)/.42);s=np.linspace(0,1,46);s0=np.array(src)+g.normal(size=3)*.10;r=.36+.10*(i%3);tw=2.2;a=i*1.3+s*tw*6.283*1.0+t*7;m=np.clip((s-.45)/.55,0,1);end=np.stack([x+r*np.cos(a),y+r*np.sin(a),.35+1.15*m+0*a],-1);mid=s0[None]*(1-s[:,None]/.45)+np.array([x+r*math.cos(i*1.3+t*7+.45*tw*6.283),y+r*math.sin(i*1.3+t*7+.45*tw*6.283),.35])[None]*(s[:,None]/.45);mid[:,2]+=.9*np.sin(np.clip(s/.45,0,1)*math.pi)+.12*np.sin(s*40+t*30)
        L=np.where((s<.45)[:,None],mid,end);k=max(2,int(45*u));P_.append(L[np.linspace(0,k,46).round().astype(int)]+np.linspace(0,1e-3,46)[:,None])
    return [_WL(np.array(P_),.030)]
@shot
def cm(T):   # click, click
    w=knitter([(0,D(lx=-.10,rx=.10,ly=-.44,ry=-.44,lz=.26,rz=.26,bend=26,hp=10))]+[q for i in range(9) for q in((.10+.14*i,D(lx=-.02,rx=.16,lz=.36,rz=.16),4.5),(.17+.14*i,D(lx=-.16,rx=.02,lz=.16,rz=.36),4.5))],[(0,'laugh')],(),329)
    tt=lambda i,t:(lambda u:(-RING[i][1]*.55*u,(9.6-.85-RING[i][2]+.85)*.0-.85-.25*u,.10*abs(math.sin(t*26+i))*(0<u<1)))(S01((t-.55-.03*i)/.5));B_=site(F='shock',seed=110,mk=tt,arms=0,R_=RING[:12])
    for i,h in enumerate(B_):h.F=[(0,'worry'),(.35+.04*i,'shock')];h.up=D(l=(-.46,-.30,.60),r=(.46,-.30,.60));h.wob=2.4
    src=lambda:(IP[0],IP[1]+1.0,2.2)
    return LCam('W_genba',[w]+B_,jolt(C((0,(-4.6,7.4,2.7),(.7,7.9,1.35),20,-7),(T,(-4.0,8.2,2.2),(.5,7.8,1.35),23,6)),[(.55,.10),(.95,.08)]),props=lambda t:wool(t,.12,B_,src()),key=lambda t:FL_(t,.9),post=lambda im,t,s:vig(hot(im,k=.3),.38),seed=322,hk=1.4,rim=.3)
class Jumper:   # one garment, forty people.  c(t): where it has been dragged to.  cut(z,t): how far the front has been opened at that height
    Z=np.array([1.50,1.45,1.38,1.28,1.16,1.03,.90,.77,.64,.52,.41,.33,.26]);GX=.30
    def __init__(s,c=(0,9.2),rx=2.80,ry=1.02,cut=None,flap=None):
        s.c=c if callable(c) else (lambda t:c);s.rx,s.ry=rx,ry;s.cut=cut;s.parts=[];R_,D_=('F0344E','8A1238'),('D42844','7A0E34');W_,N_=('F8F4FF','B4A6CC'),('2E3A8A','161C52');s.cl=[W_,W_,R_,R_,W_,N_,N_,W_,R_,R_,W_,W_]
        s.bu=[(x,w_) for x,w_ in((-2.1,.0),(-1.35,1.3),(-.62,2.9),(1.05,4.1),(1.75,5.3),(2.3,.7))]
        # the way round: starts at the front, just where she will cut, and comes back to it.  straight front and back, round ends
        a0=rx-ry;f=np.array([a0-s.GX,math.pi*ry,2*a0,math.pi*ry,a0+s.GX]);s.L=f.sum();e=np.r_[0,np.cumsum(f)]
        def at(u):
            u=np.clip(u,0,s.L);x=np.zeros_like(u);y=np.zeros_like(u);nx=np.zeros_like(u);ny=np.zeros_like(u);k=np.clip(np.searchsorted(e,u,side='right')-1,0,4);d=u-e[k]
            for i_,(x0,sg,yy) in((0,(s.GX,1,-ry)),(2,(a0,-1,ry)),(4,(-a0,1,-ry))):m=k==i_;x[m]=x0+sg*d[m];y[m]=yy;ny[m]=np.sign(yy)
            m=k==1;q=d[m]/ry-math.pi/2;x[m]=a0+ry*np.cos(q);y[m]=ry*np.sin(q);nx[m]=np.cos(q);ny[m]=np.sin(q);m=k==3;q=d[m]/ry+math.pi/2;x[m]=-a0+ry*np.cos(q);y[m]=ry*np.sin(q);nx[m]=np.cos(q);ny[m]=np.sin(q);return x,y,nx,ny
        s.ring=at;g=np.r_[np.linspace(0,.5,18)[:-1],np.linspace(.5,s.L-.5,150)[:-1],np.linspace(s.L-.5,s.L,18)];s.g=g;s.n=len(g);m=3;i,j=np.meshgrid(np.arange(m-1),np.arange(s.n-1),indexing='ij');i,j=i.ravel(),j.ravel();a,b,c_,d=i*s.n+j,i*s.n+j+1,(i+1)*s.n+j+1,(i+1)*s.n+j;F=np.r_[np.c_[a,c_,b],np.c_[a,d,c_]];s.F=np.r_[F,F[:,::-1]+m*s.n]
        for k in range(12):v,q,_=s.band(k,0);s.parts.append(raw(v,q,s.F,['x'],s.cl[k],.9 if k in(0,11) else .30));s.parts[-1].flat=1
        s.rib=Lines(2,330,7,W_,.55,vivid=1);s.ht=Lines(9,40,6,W_,.5,vivid=1);s.sl=[Lines(1,26,18,R_,1.) for _ in(0,1)];s.st=[Lines(3,3,18,W_,.4) for _ in(0,1)];s.cu=[Lines(1,4,18,W_,.9) for _ in(0,1)];s.ed=Lines(2,26,5,W_,.6,vivid=1)
    def pt(s,u,z,t,off=0.):   # a point on the wool
        t=t or 0.;u=np.asarray(u,float);z=np.asarray(z,float)+0*u;x,y,nx,ny=s.ring(u);h=(1.50-z)/1.24;sh=np.interp(z,[.26,.33,.42,.70,1.16,1.38,1.45,1.50],[.93,.92,1.0,1.03,1.01,.95,.90,.91]);x=x*(1-(1-sh)*.5);y=y*sh;w0=2*math.pi/s.L;fr=np.where(y<0,1.,.4)
        bul=.05*np.sin(u*w0*5+1)*np.sin(h*3)+.035*np.sin(u*w0*11+h*2.2)*h   # folds that hang from the shoulders
        for q,w_ in s.bu:p_=np.exp(-((x-q)/.24)**2);kn=max(0,math.sin(t*3.1+w_*2.3));bul=bul+p_*fr*(.075*np.sin(h*math.pi)+.20*kn**5*np.exp(-((z-(.62+.42*math.sin(w_*5+t*.7)))/.15)**2))   # elbows
        X=x+nx*(bul+off);Y=y+ny*(bul+off)
        if s.cut is not None:   # opened: each side slides away and curls out
            d=np.minimum(u,s.L-u);sg=np.where(u<s.L/2,1.,-1.);op=s.cut(z,t);X=X+sg*op*np.exp(-d/.30);Y=Y-op*.42*np.exp(-d/.10)
        c=s.c(t);return np.stack([c[0]+X+.025*np.sin(t*7+z*4),c[1]+Y,z+.030*np.sin(u*w0*4+t*5)*(z<1.48)+.045*np.sin(u*w0*3+.6)*h+.02*np.sin(t*8+u*w0)],-1)
    def nr(s,u):_,_,a,b=s.ring(np.asarray(u,float));return np.stack([a,b,0*a],-1)
    def band(s,k,t):
        z=np.linspace(s.Z[k],s.Z[k+1],3);P_=np.stack([s.pt(s.g,q,t) for q in z]);da=np.gradient(P_,axis=1);dz=np.gradient(P_,axis=0);N=np.cross(dz,da);N/=np.linalg.norm(N,axis=2)[...,None]+1e-9;O=s.nr(s.g);N*=np.sign((N*O[None]).sum(2).mean());v=P_.reshape(-1,3);n=N.reshape(-1,3);L=[]
        if t is not None and k in(2,3,8,9):   # rows of knitting
            for q in(.22,.52,.82):zz=s.Z[k]*(1-q)+s.Z[k+1]*q;b=np.linspace(.02,s.L-.02,400);p=s.pt(b,zz+.017*((np.arange(400)%2)*2-1),t);nn=s.nr(b);L.append((p+nn*.010,nn,.42))
        if t is not None and k in(0,11):   # ribbing round the neck and the hem
            for b in np.linspace(.05,s.L-.05,96):q=s.pt(np.array([b,b]),np.array([s.Z[k]-.01,s.Z[k+1]+.01]),t);nn=s.nr(np.array([b,b]));L.append((q+nn*.010,nn,.45))
        return np.r_[v,v-n*.022].astype(np.float32),np.r_[n,-n].astype(np.float32),L
    def __call__(s,t,al=0.):
        o=[]
        for k in range(12):v,n,L=s.band(k,t);o.append(dict(put(s.parts[k],EYE,ZERO,1.),v=v,n=n,lines=L,vivid=1))
        b=np.linspace(0,s.L,330);tri=np.abs((np.arange(330)/7.%1)-.5)*2;o.append(s.rib(np.stack([s.pt(b,.835+.075*tri,t,.016),s.pt(b,1.475+0*b,t,.022)]),np.array([[.024],[.042]])*np.ones(330)))
        w=np.linspace(0,2*math.pi,40);hx,hz=.0085*16*np.sin(w)**3,.0085*(13*np.cos(w)-5*np.cos(2*w)-2*np.cos(3*w)-np.cos(4*w));H=[]
        for i in range(9):   # a heart for every four or five of them
            x0=-2.35+i*.60;x0+=.0 if abs(x0-s.GX)>.22 else (.24 if x0>s.GX else -.24);u0=np.mod(np.where(x0+hx>=s.GX,x0+hx-s.GX,s.L-(s.GX-x0-hx)),s.L);H.append(s.pt(u0,1.095+hz,t,.014))
        o.append(s.ht(np.array(H),.017));c=s.c(t)
        for i,sd in enumerate((-1,1)):
            r0=np.array([c[0]+sd*s.rx*.90,c[1]-.05,1.08]);w=.14*math.sin(t*5.2+i*2.4);P_=bez([r0,r0+A(sd*.42,-.14,.10+w*.5),r0+A(sd*.86,-.42,-.10+w),r0+A(sd*1.12,-.80,-.48+w*.8),r0+A(sd*1.16,-1.12,-.80+.25*max(0,w))],26);o.append(s.sl[i](P_[None],np.linspace(.40,.235,26)*(1+.05*np.sin(np.arange(26)*1.5+t*3))));T=np.gradient(P_,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]
            o.append(s.st[i](np.array([[P_[q]-T[q]*.05,P_[q],P_[q]+T[q]*.05] for q in(8,13,18)]),np.array([[np.interp(q,[0,25],[.40,.235])*1.06]*3 for q in(8,13,18)])));e=P_[-1];d=T[-1];o.append(s.cu[i](np.stack([e-d*.03,e+d*.05,e+d*.12,e+d*.18])[None],np.array([[.255,.27,.265,.235]])))
        if s.cut is not None:   # white edge along the cut
            z=np.linspace(1.44,.28,26);E_=np.stack([s.pt(np.full(26,q),z,t,.004) for q in(0.,s.L)]);w_=np.array([float(s.cut(q,t)) for q in z]);o.append(s.ed(E_,np.where(w_>.012,.016,.0005)[None]*np.ones((2,1)))) if w_.max()>.012 else 0
        return o
JP_=[(-2.25,.1,'cop'),(-1.75,-.42,'girl'),(-1.3,.25,'builder'),(-.80,-.45,'nurse'),(-.25,.30,'sumo'),(.35,-.46,'chef'),(.85,.28,'suit'),(1.30,-.40,'cabbie'),(1.80,.22,'rider'),(2.28,-.15,'idol'),(-1.0,.62,'biglen'),(.35,.66,'tourist'),(1.45,.66,'kit')]
def packed(c,seed,F=('shock','angry','worry','shout'),keep=None):   # everybody inside, all going different ways
    B_=[];c=c if callable(c) else (lambda t,c=c:c);mvx=lambda t:(c(t+.05)[0]-c(t-.05)[0])*10
    for i,(x,y,n) in enumerate(JP_):
        if keep and not keep(x,y):continue
        ph=i*1.7;B_.append(Hunter(n,[(0,D(turn=14*math.sin(i*2.3),hp=-6,lx=-.14,rx=.14,ly=-.24,ry=-.24,lz=.22,rz=.22,ht=30*(-1)**i)),(.35+.11*(i%6),D(ht=-38*(-1)**i,hp=8,turn=-22*(-1)**i,hr=8),2.4),(.95+.12*(i%5),D(ht=20*(-1)**i,hp=-14,hr=-6,turn=16*(-1)**i),2.4),(1.7+.1*(i%7),D(ht=-26*(-1)**i,hp=4,hr=10),2.4),(2.4+.1*(i%4),D(ht=34*(-1)**i,hp=-10,turn=-14*(-1)**i),2.4),(3.2+.13*(i%5),D(ht=-20*(-1)**i,hp=6,hr=-8),2.4)],[(0,F[i%4]),(.6+.1*(i%5),F[(i+1)%4]),(1.5+.1*(i%3),F[(i+2)%4]),(2.5+.1*(i%4),F[(i+3)%4]),(3.4+.1*(i%4),F[(i+1)%4])],((0,'fist','fist'),),seed=seed+i,walk=lambda t,ph=ph:D(ph=ph+t*(1.5+.3*(i%3)),step=.20,run=0),air=lambda p,t,x=x,y=y,i=i:dict(p,x=c(t)[0]+x+.07*math.sin(t*5+i),y=c(t)[1]+y+.05*math.sin(t*6+i*2),z=.05+.07*abs(math.sin(t*6.5+i*1.7))+(.16 if n_short(i) else 0),lean=p['lean']+5*math.sin(t*4+i*1.3)-6*mvx(t)*.25),lively=1.6))
    return B_
n_short=lambda i:JP_[i][2] in('girl','idol')
@shot
def cn(T):   # forty hunters, one enormous jumper, and no two of them running the same way
    hv=[(.30,-.55),(1.05,.62),(1.85,-.50),(2.65,.75),(3.45,-.35)]
    def c(t):x=0.;[x:=x+(q-(hv[i-1][1] if i else 0))*S01((t-b)/.55) for i,(b,q) in enumerate(hv)];return (x,9.2-.10*abs(math.sin(t*4.)))
    J=Jumper(c);B_=packed(c,130);w=knitter([(0,D(turn=172,bend=14,hp=0,lx=-.10,rx=.10,ly=-.44,ry=-.44,lz=.26,rz=.26)),(1.0,D(hr=-10,bend=20),1.),(2.6,D(hr=12,hp=8,bend=12),1.)],[(0,'smile'),(2.2,'laugh')],(),331,x=0,y=13.6,air=lambda p,t:dict(p,x=.0,y=13.4,z=-.05,turn=0))
    def cam(t):u=S01((t-1.15)/.95);v=t/T;x=c(t)[0]*.45;return np.array([(-1.9+2.3*min(1,t/1.5))*(1-u)+.9*u+.5*v+x*.4,6.0-3.4*u-.5*v,1.78-.30*u]),np.array([(-1.5+2.5*min(1,t/1.5))*(1-u)+x*.8,9.2,1.52-.38*u+.06*v]),33-5.5*u,-4+6*v
    def post(im,t,s):return vig(smoke(hot(im,k=.35),s,sum([ruin((c(b+.5)[0]+(2.6 if q>0 else -2.6),8.6,.05),b+.45,3,.34,i,.6,.4) for i,(b,q) in enumerate(hv)],[]),t,('F2E8F0','B8A8CC','7A6A9E')),.36)
    return LCam('W_genba',B_+[w],jolt(cam,[(b+.5,.035) for b,_ in hv]),props=lambda t:J(t),key=lambda t:((-6.,-1.,7.),(c(t)[0],8.8,.8),30,26,(.66,.62,.58)),post=post,seed=323,hk=.7,rim=.22)
SCI=lambda:parts('sci',lambda:[Part(lambda p:np.minimum(cone(p,(0,0,0),(.004,-.17,0),.010,.0015),np.abs(np.hypot(np.hypot(p[:,0]-.028,p[:,1]-.075)-.026,p[:,2]))-.0065),(-.03,-.19,-.03),(.07,.12,.03),.0042,['x'],('E8ECFA','8088B8'),.8)])
def scissors(p,R,op,k=1.4):return [dict(q) for q in place3(SCI(),p,R@rz(-op),k)]+[dict(put(q,R@rz(op)@np.diag([-1.,1,1]),np.asarray(p,float),k),mir=True) for q in SCI()]
@shot
def co(T):   # that one's going to be a problem.  The points come through from the inside, and run down
    c=(0,9.2);SN=[(.14,.30),(.46,.62),(.80,1.0)];o=1.12;gx=Jumper.GX
    pr=lambda t:sum((q-(SN[i-1][1] if i else 0))*S01((t-b)/.20) for i,(b,q) in enumerate(SN))   # how far down she has got
    zc=lambda t:1.36-1.12*pr(t);op=lambda t:.035+.30*S01((t-o)/.34)+.05*math.exp(-max(0,t-o-.3)*4)*math.sin(max(0,t-o-.3)*16)
    def cut(z,t):z=np.asarray(z,float);d=np.clip((z-zc(t))/.20,0,1);top=np.clip((1.40-z)/.24,0,1);u=S01((t-o)/.34);mid=np.sin(np.clip((1.42-z)/1.30,0,1)*math.pi*.62+.10);return op(t)*np.sqrt(d*top)*(mid*u+1*(1-u))*(pr(t)>.004)
    J=Jumper(c,cut=cut);B_=packed(c,150,keep=lambda x,y:abs(x-gx)>.44 or y>.5);gy=lambda t:8.56-.95*S01((t-o-.22)/.55)
    sn=lambda t:sum(math.sin(math.pi*min(1,max(0,(t-b)/.20))) for b,_ in SN)   # the blades closing on each snip
    g=Hunter('gran',[(0,D(turn=0,bend=8,hp=6,lx=-.14,ly=-.22,lz=.20)),(o-.10,D(lx=-.30,ly=-.40,lz=.34,bend=12,hp=4),3.4),(o+.26,D(lx=-.52,ly=-.30,lz=.26,bend=10),3.),(o+.72,D(bend=0,hp=-4,lx=-.22,ly=-.14,lz=.02),2.2),(2.10,D(turn=-14,hp=-16,ht=10,sq=1.03),2.2)],[(0,'angry'),(o+.5,'stern'),(2.05,'angry')],((0,'fist','fist'),(o-.1,'open','fist'),(o+.72,'fist','fist')),seed=332,walk=lambda t:D(ph=gy(t)*2.2,step=.20 if o+.2<t<o+.8 else .01,run=0),air=None,lively=.7)
    def air(p,t):
        u=S01((t-o-.05)/.35);x,y,z=aim((gx,gy(t)),0,g.b,A(gx+.03,8.22,zc(t)+.10));q=(.24,-.34,.34);return dict(p,x=gx,y=gy(t),z=0.,rx=x*(1-u)+q[0]*u,ry=y*(1-u)+q[1]*u,rz=z*(1-u)+q[2]*u)
    g.air=air
    def props(t):
        q=J(t)
        if g.B.__dict__.get('at'):
            h=np.asarray(g.B.at['hands']['r'][0]);u=S01((t-o-.05)/.35);an=4+15*(1-min(1,sn(t))) if t<o else 4+13*abs(math.sin(max(0,t-2.15)*13))*(2.15<t<2.7);q+=scissors(h+A(0,-.03,.015),rx(24*(1-u)-66*u)@rz(0),an,1.25)
        return q
    def post(im,t,s):   # bits of red wool
        def f(cv):
            for i,(b,_) in enumerate(SN+[(o,0)]):
                u=t-b-.08
                if not 0<u<.7:continue
                r=np.random.default_rng(i);q=pj(s,(gx,8.1,zc(b+.1)))
                if q:
                    for j in range(9):p=q[0]+V(r.uniform(-1,1)*300*u,(-r.uniform(.2,1.)*330*u+620*u*u));an=r.uniform(0,6)+u*8;d=V(math.cos(an),math.sin(an))*r.uniform(8,20);cv.drawPath(taper(resamp([p-d,p+V(-d[1],d[0])*.5,p+d],8),[1,4.5,1]),fillp(['F0344E','F8F4FF'][j%3==0]))
        return vig(over(hot(im,k=.35),f),.4)
    return LCam('W_genba',B_+[g],jolt(C((0,(.95,5.9,1.02),(.30,8.1,1.02),36,-3),(o,(.85,5.6,.86),(.30,8.1,.80),35,0),(T,(.58,5.0,.86),(.29,7.6,.72),37,3)),[(b+.12,.012) for b,_ in SN]+[(o+.2,.03)]),props=props,key=lambda t:((-3.4,3.6,3.8),(.2,8.,.7),24,12,(.62,.58,.54)),post=post,seed=324,hk=.5,rim=.2)
# ------------------------------------------------------------------ the last station
PZ_=.55
from clouds3 import Clouds
def _field(seed,n,x,y,z,w,kinds,keep=None):
    g=np.random.default_rng(seed);L=[]
    while len(L)<n:
        a,b,c,d=g.uniform(*x),g.uniform(*y),g.uniform(*z),g.uniform(*w);i=int(g.choice(kinds));f=int(g.random()<.5)
        if keep is None or keep(a,b,c,d):L.append((a,b,c,d,i,f))
    return L
def _clear(a,b,c,d):return np.linalg.norm(W3.TP[::8]-[a,b,c+d*.12],axis=1).min()>d*.42+5 and not(a<6 and abs(b-130)<36+d*.4 and c>14)
def _bank(seed,y,z,w,n,x=(-520,520)):g=np.random.default_rng(seed);return [(x[0]+(x[1]-x[0])*(j+.5)/n+g.uniform(-20,20),y+g.uniform(-30,30),z+g.uniform(-3,6),w*g.uniform(.8,1.25),int(g.choice([0,1,2,3,4,5,6])),int(g.random()<.5)) for j in range(n)]
_SKY=_bank(5,560,2,150,11)+_bank(6,470,58,95,9)+_field(7,26,(-190,190),(60,430),(16,86),(20,52),[0,1,2,3,4,7,8,9],_clear)+_field(9,9,(-240,240),(150,420),(95,150),(70,120),[10,11,7])
_BK=[(x*1.2,-y*.8-60,z,w,i,f) for x,y,z,w,i,f in _bank(15,360,1,120,9)+_bank(16,300,42,80,7)]+_field(17,12,(-160,160),(-330,-90),(24,80),(26,60),[0,1,2,3,4,8])
def _cl(key,back,sky,base,haze,moon,sun,L,**k):return Clouds(L,key,back,sky,base,moon,sun,haze,**k)
CLD=dict(W_station=_cl((.20,.34,.40),(.62,.66,.52),(.16,.34,.42),(.10,.22,.34),(90,620,(.20,.62,.68),.55),(.33,1,.30),(.1,-.45,.75),_bank(25,520,2,140,10)+_bank(26,430,64,90,8)+_field(27,14,(-170,170),(120,400),(30,90),(34,70),[0,1,2,3,4,7,8,9])),
 W_umi=_cl((.40,.44,.52),(.62,.70,.86),(.20,.26,.44),(.12,.14,.34),(120,640,(.22,.42,.72),.60),(.14,1,.30),(.45,-.35,.72),_SKY+_BK),W_sora=_cl((.42,.46,.54),(.66,.74,.90),(.20,.26,.44),(.12,.14,.34),(120,640,(.22,.42,.72),.60),(.14,1,.30),(.45,-.35,.72),_SKY+_BK),
 W_owari=_cl((.20,.19,.24),(.34,.32,.36),(.12,.12,.17),(.12,.115,.18),(90,520,(.34,.33,.44),.70),(-.30,1,.34),(.45,-.35,.72),[(x,min(y,470.)+(210 if y>300 else 170),z+4,w,i,f) for x,y,z,w,i,f in _field(37,40,(-190,190),(90,330),(20,76),(30,80),[0,1,2,3,4,5,6,7,8])]+_field(38,16,(-160,160),(150,300),(26,70),(30,64),[0,1,2,3,4,7],_clear)+_bank(39,240,2,110,8),mir=.45))
CLD['W_spike']=CLD['W_owari']
def SeaCam(wn,*a,**k):   # any camera, with that sky in it
    p=k.pop('pre',None);c=CLD[wn];return LCam(wn,*a,**dict(k,pre=lambda im,t,s:(lambda q:p(q,t,s) if p else q)(c.pre(im,t,s,pj,over))))
_TR0=TR
def TR(s):   # s>5000: a long hump of line, side on, in front of the moon
    if s<4000:return _TR0(s)
    u=s-5060;r=95.;a=u/r;f=A(math.cos(a),0,-math.sin(a));up=A(math.sin(a),0,math.cos(a));return A(-40+r*math.sin(a),150,104-r*(1-math.cos(a))),np.stack([np.cross(f,up),f,up],1)
def pax(n,x,y,seed,turn=90,act='wait',K=(),F=None,z=None,**o):   # somebody waiting for a train.  They never stop fidgeting
    g=np.random.default_rng(seed*7+1);p0=D(turn=turn,hp=6,lx=-.18,rx=.18,ly=-.06,ry=-.06,lz=.0,rz=.0);Q=[];G_=((0,'relax','relax'),);o_=g.uniform(0,.7)
    def cyc(L,per):   # a little loop of poses, for as long as it takes
        r=[];b=-o_
        while b<6.5:[r.append((b+a,D(**q),w)) for a,q,w in L if b+a>0];b+=per
        return r
    if act=='watch':Q=cyc([(0,dict(lx=-.02,ly=-.36,lz=.34,hp=28,ht=-14),2.),(.9,dict(lx=-.20,ly=-.06,lz=.0,hp=-4,ht=30,lean=3),1.6),(1.7,dict(ht=-10,lean=-3,hp=4),1.4)],2.4);f=[(0,'worry'),(1.,'tired'),(1.9,'worry')]
    elif act=='paper':p0.update(lx=-.20,rx=.20,ly=-.40,ry=-.40,lz=.34,rz=.34,hp=20);Q=cyc([(.6,dict(rx=.02,rz=.40,ht=10),2.6),(.95,dict(rx=.20,rz=.34,ht=-8),2.4),(1.7,dict(hp=8,ht=26),1.8),(2.3,dict(hp=22,ht=0),1.8)],2.9);f=[(0,'calm'),(1.5,'sus'),(2.4,'calm')];G_=((0,'fist','fist'),)
    elif act=='chat':Q=cyc([(0,dict(ht=30,lx=-.40,ly=-.34,lz=.52,hr=9,lean=5,bend=6),2.6),(.34,dict(lx=-.16,lz=.26,hr=-8,hp=-6,lean=-2),3.),(.68,dict(lx=-.44,lz=.60,hp=10,rx=.36,ry=-.24,rz=.34),2.8),(1.12,dict(lx=-.18,ly=-.10,lz=.02,rx=.18,ry=-.06,rz=0,ht=8,bend=-10,hp=-18,sq=1.03),2.2),(1.5,dict(bend=4,hp=4,sq=1.,lean=-5),2.2)],1.95);f=[(0,'smile'),(.6,'laugh'),(1.3,'smile'),(2.,'laugh')];G_=((0,'open','relax'),)
    elif act=='hop':Q=cyc([(0,dict(sq=.90,hz=-.08),3.2),(.16,dict(sq=1.05,hz=.02,lz=.24,rz=.24),3.4),(.42,dict(sq=1.,hz=0,lz=0,rz=0,ht=28),2.4),(.9,dict(ht=-26,hr=8),2.)],1.35);f=[(0,'smile'),(.7,'laugh'),(1.5,'smile')]
    elif act=='case':p0.update(lx=-.22,lz=-.04);Q=cyc([(0,dict(lean=4,ht=-24,hp=-4),1.4),(.9,dict(lean=-4,ht=20,rx=.10,ry=-.30,rz=.52),1.6),(1.6,dict(rx=.18,ry=-.06,rz=0,ht=0,hp=10),1.6)],2.5);f=[(0,'tired'),(1.2,'calm')];G_=((0,'fist','relax'),)
    elif act=='walk':p0.update(hp=-2);Q=cyc([(0,dict(ht=24),1.6),(.8,dict(ht=-10,hp=6),1.6),(1.4,dict(ht=0),1.6)],2.2);f=[(0,'calm'),(1.,'sus'),(2.,'smile')];v=o.pop('v',(0,-.8));o.setdefault('walk',lambda t:D(ph=t*math.hypot(*v)*1.05,step=.28,run=0));o.setdefault('air',lambda p,t:dict(p,x=x+v[0]*t,y=y+v[1]*t,z=PZ_))
    elif act=='wave':Q=cyc([(0,dict(rx=.30,ry=-.12,rz=.92,ht=16),2.4),(.3,dict(rx=.16,rz=.94),3.),(.55,dict(rx=.36,rz=.92),3.),(.8,dict(rx=.18,rz=.94),3.),(1.3,dict(rx=.18,ry=-.06,rz=0,ht=-8),1.6)],2.6);f=[(0,'smile'),(1.,'laugh')];G_=((0,'relax','open'),)
    else:Q=cyc([(0,dict(lean=4,ht=22,hr=4),1.4),(.8,dict(lean=-3,ht=-18,hp=12),1.4),(1.5,dict(lx=-.10,ly=-.24,lz=.10,rx=.10,ry=-.24,rz=.10,ht=6),1.6),(2.2,dict(lx=-.18,ly=-.06,lz=0,rx=.18,ry=-.06,rz=0),1.6)],2.8);f=[(0,'calm'),(1.1,'sus'),(1.9,'calm')]
    K=list(K);k0=min([q[0] for q in K],default=99);a=Actor(n,[(0,p0)]+[q for q in Q if q[0]<k0-.05]+K,F or f,G_,seed=seed,air=o.pop('air',lambda p,t:dict(p,x=x,y=y,z=(PZ_ if z is None else z)+.0)),lively=o.pop('lively',1.),**o);a.act=act;at0=a.at;C1=np.array(c4_('BFE8FF'))
    def at(t,dt=1/30):   # their own colours, with a little of the sea in them
        r=[]
        for q in at0(t,dt):
            c=q.get('cols') or q['part'].cols
            if isinstance(c[0],str):q=dict(q,cols=tuple(''.join('%02X'%int(255*v) for v in np.clip(np.array(c4_(h))*.93+C1*.07,0,1)) for h in c),vivid=1)
            q=dict(q,tn=(-.30,-.40,-.42) if n=='crane' else (-.13,-.18,-.17))
            r.append(q)
        return r
    a.at=at;return a
def ghost(n,x,y,seed,turn=90,K=(),k=0.):return pax(n,x,y,seed,turn,['watch','paper','hop','chat','case','wait','wave','chat'][seed%8],K)
def paxprops(L):   # what they are carrying
    NW_=parts('news',lambda:[Part(lambda p:np.max(np.abs(p-A(0,0,0))-A(.21,.007,.155),axis=1),(-.24,-.04,-.19),(.24,.04,.19),.008,['x'],('F4F0E4','B8B0C0'),.9,[([((-.18+.0*q,-.009,z),(0,-1,0)) for q in(0,)]+[((x_,-.009,z),(0,-1,0)) for x_ in np.linspace(-.17,.17,6)],.7) for z in(.10,.05,.01,-.03,-.07,-.11)])]);CS_=parts('trunk',lambda:[B((0,0,.24),(.27,.11,.20),('B8622E','6E3222'),1.,.03,.014),many([((q,0,.24),(.022,.118,.208)) for q in(-.16,.16)],('F2C86A','A8743A'),.014,.7),B((0,0,.47),(.07,.02,.03),('4A2A2A','2A1620'),.8,.01,.010)]);o=[]
    for a in L:
        if not a.B.__dict__.get('at'):continue
        h=a.B.at['hands'];r=np.asarray(h['r'][0]);l=np.asarray(h['l'][0]);tn=a.p['turn'] if hasattr(a,'p') and 'turn' in a.p else 90
        if a.act=='paper':m=(r+l)/2;d=r-l;o+=place3(NW_,m+A(0,0,.10),rz(math.degrees(math.atan2(d[1],d[0])))@rx(-16),1.05)
        elif a.act=='case':q=A(l[0],l[1],PZ_);o+=place3(CS_,q+rz(tn)@A(-.10,-.05,0),rz(tn+8),1.1)
    return o
c4_=lambda h:tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
LET=dict(P=[[(0,0),(0,1),(.6,1),(.6,.5),(0,.5)]],O=[[(0,0),(0,1),(.6,1),(.6,0),(0,0)]],L=[[(0,1),(0,0),(.55,0)]],I=[[(.2,0),(.2,1)]],C=[[(.6,1),(0,1),(0,0),(.6,0)]],E=[[(.6,1),(0,1),(0,0),(.6,0)],[(0,.5),(.5,.5)]])
def lettering(w,o,ux,h,n,wd=2.2):   # painted words: strokes on a surface.  o: start, ux: along, n: out of the surface
    L=[];o=np.array(o,float);ux=np.array(ux,float)
    for i,c in enumerate(w):
        for st in LET[c]:q=resamp([V(*p) for p in st],16);L.append(([(tuple(o+ux*(i*.86*h+p[0]*h)+A(0,0,p[1]*h)),n) for p in q],wd))
    return L
WHT=('F4F6FC','8E98BE');NVY=('22357A','111A48');GLS=('4FA6CE','1D4C7C');DKG=('3A4166','1A1D3C')
def _hw(y,z):return 1.36*(1-np.clip((-y-.4)/4.5,0,1)**2.3)*(.66+.34*np.clip((z+.35)/1.25,0,1))*(1-.10*np.clip((y-2.6)/1.4,0,1))
def _sh(y):return .86+.44*np.clip((-y+.2)/4.6,0,1)**1.7
def stepboat(p,k=1.,yaw=0.,t=0.,s=0):   # police launch: flared bow, wheelhouse, radar going round
    H_=lambda p,e=0.:np.maximum(np.maximum((np.abs(p[:,0])-_hw(p[:,1],p[:,2])-e)*.72,np.maximum(p[:,2]-_sh(p[:,1])-e*.5,-.45-p[:,2])),np.maximum(p[:,1]-3.9-e,-4.9-p[:,1]))
    P_=parts('boat2',lambda:[Part(lambda p:np.maximum(H_(p),-np.maximum(H_(p*A(1,1,1)-A(0,0,.0))+.13,.62-p[:,2])),(-1.5,-5.,-.5),(1.5,4.0,1.4),.045,['x'],WHT,1.3,lettering('POLICE',(1.395,.05,.30),(0,1.,0),.34,(1,0,0))+lettering('POLICE',(-1.395,2.0,.30),(0,-1.,0),.34,(-1,0,0))),
        Part(lambda p:np.maximum(np.maximum(H_(p,.022),-H_(p,-.05)),np.abs(p[:,2]-_sh(p[:,1])+.27)-.075),(-1.55,-5.,.3),(1.55,4.05,1.3),.034,['x'],('E0344A','861638'),.6),Part(lambda p:np.maximum(np.maximum(H_(p,.022),-H_(p,-.05)),p[:,2]-.06),(-1.5,-5.,-.5),(1.5,4.05,.12),.045,['x'],NVY,.7),Part(lambda p:np.maximum(H_(p,-.12),np.abs(p[:,2]-.60)-.03),(-1.4,-4.8,.5),(1.4,3.9,.7),.04,['x'],('C8A878','7E5E58'),.6),
        Part(lambda p:np.maximum(np.maximum(np.abs(p[:,0])-.86-.05*(p[:,2]-1.2),np.maximum(-1.55+.34*(p[:,2]-.6)-p[:,1],p[:,1]-1.55)),np.maximum(.58-p[:,2],p[:,2]-2.28)),(-1.,-1.7,.5),(1.,1.7,2.4),.036,['x'],WHT,1.2),Part(lambda p:np.maximum(np.maximum(np.abs(p[:,0])-1.02,np.maximum(-1.42-p[:,1],p[:,1]-1.80)),np.abs(p[:,2]-2.34)-.07),(-1.1,-1.5,2.2),(1.1,1.9,2.5),.036,['x'],NVY,1.),
        Part(lambda p:np.maximum(np.maximum(np.minimum.reduce([np.abs(p[:,0]-q)-.245 for q in(-.56,0,.56)]),np.abs(p[:,2]-1.74)-.30),np.abs(p[:,1]+1.55-.34*(p[:,2]-.6))-.05),(-.9,-1.65,1.3),(.9,-.9,2.15),.024,['x'],GLS,.8),many([((q*.905,y_,1.76),(.035,.28,.27)) for q in(-1,1) for y_ in(-.62,.10,.82)],GLS,.024,.8),
        Part(lambda p:np.minimum.reduce([cone(p,(q*.72,1.1,2.35),(q*.50,1.35,3.25),.045,.04) for q in(-1,1)]+[cone(p,(-.5,1.35,3.25),(.5,1.35,3.25),.05,.05),cone(p,(0,1.35,3.25),(0,1.35,4.05),.035,.02),cone(p,(.62,1.2,2.4),(.80,1.5,4.2),.016,.010)]),(-.85,.95,2.25),(.95,1.6,4.3),.026,['x'],('C8D0EA','6E78A8'),.8),
        many([((-.34,-.2,2.50),(.26,.13,.10))],FLAT('FF4A54'),.03,.7),many([((.34,-.2,2.50),(.26,.13,.10))],FLAT('4A8AFF'),.03,.7),Part(lambda p:np.minimum(np.linalg.norm(p-A(0,-1.0,2.62),axis=1)-.19,cone(p,(0,-1.,2.40),(0,-1.,2.60),.07,.07)),(-.25,-1.25,2.35),(.25,-.75,2.85),.026,['x'],FLAT('FFFBE0'),.8),
        Part(lambda p:np.minimum.reduce([cone(p,(q*(_hw(np.array([y_]),np.array([1.]))[0]-.05),y_,_sh(np.array([y_]))[0]-.02),(q*(_hw(np.array([y_]),np.array([1.]))[0]-.07),y_,_sh(np.array([y_]))[0]+.44),.020,.020) for q in(-1,1) for y_ in(-4.1,-3.4,-2.6,-1.9,2.4,3.1,3.8)]+[cone(p,(q*(_hw(np.array([a]),np.array([1.]))[0]-.07),a,_sh(np.array([a]))[0]+.44),(q*(_hw(np.array([b]),np.array([1.]))[0]-.07),b,_sh(np.array([b]))[0]+.44),.022,.022) for q in(-1,1) for a,b in((-4.55,-4.1),(-4.1,-3.4),(-3.4,-2.6),(-2.6,-1.9),(2.4,3.1),(3.1,3.8))]),(-1.5,-4.7,.7),(1.5,3.95,1.95),.022,['x'],('DCE4F8','7A84B4'),.55),
        Part(lambda p:np.minimum.reduce([np.hypot(np.hypot(p[:,1]-y_,p[:,2]-1.05)-.20,p[:,0]-q*.91)-.055 for q in(-1,1) for y_ in(-1.05,1.25)]),(-1.05,-1.35,.75),(1.05,1.55,1.35),.022,['x'],('FF8A3A','A8421E'),.7),Part(lambda p:np.minimum.reduce([cone(p,(q*1.36,y_,.62),(q*1.38,y_,.10),.085,.085) for q in(-1,1) for y_ in(-.75,2.45,3.5)]),(-1.5,-.95,-.05),(1.5,3.7,.75),.034,['x'],DKG,.7),many([((q*.45,3.95,.42),(.18,.14,.40)) for q in(-1,1)],DKG,.04,.8)])
    RD_=parts('radar',lambda:[B((0,0,0),(.52,.05,.075),('F4F6FC','8E98BE'),.8,.0,.024)]);R=rz(yaw)@ry(5*math.sin(t*2.1+s))@rx(4+3*math.sin(t*2.9+s));o=np.array([p[0],p[1],p[2]+.10*math.sin(t*2.6+s)-.05]);return place3(P_,o,R,k)+place3(RD_,o+R@A(0,1.35,3.36)*k,R@rz(t*260+s*50),k)
def bow_(c,s,p,yaw,t,k=1.,v=1.,seed=0):   # white water: a curl off the bow, and a road of foam behind
    R=rz(yaw);p=np.asarray(p,float);r=np.random.default_rng(seed)
    for sd in(-1,1):
        for m in range(3):   # the curl, broken into three, never the same twice
            h0,h1=[(0,.42),(.30,.66),(.56,.95)][m];wb=lambda u:.05*math.sin(u*19+t*11+m*2)
            P=[pj(s,p+R@A(sd*(.10+.95*u+.55*u*u+wb(u)+.16*m)*k,(-4.75+4.6*u)*k,(.30*math.sin(min(1,u*2.2)*math.pi)*(m==0)+.05)*k)) for u in np.linspace(h0,h1,10)]
            if all(P) and min(q[1] for q in P)>1.:q=[a[0] for a in P];w=[230,170,110][m]*k/P[3][1]*s.l/24;c.drawPath(taper(q,[1,w*.7,w*1.1,w*.8,1]),fillp('F6FCFF',.95));c.drawPath(taper([a+V(0,w*.36) for a in q],[1,w*.3,w*.5,w*.3,1]),fillp('A4D0EC',.85))
        if 1:
            for i in range(16):   # spray
                u=(t*2.3+r.random())%1;b=p+R@A(sd*(.3+1.0*u+r.uniform(0,.5))*k,(-4.3+2.6*r.random()+1.6*u)*k,(.15+1.7*u-1.9*u*u)*k*r.uniform(.6,1.2));z=pj(s,b)
                if z:m=70*k*r.uniform(.04,.13)/z[1]*s.l/24*10;c.drawPath(ell(*z[0],m,m),fillp('FFFFFF',.9*(1-u)))
    for i in range(7):
        u=(t*1.4+i/7)%1;a=pj(s,p+R@A(0,(3.9+9*u)*k,.03))
        if a and a[1]>1:w=(1.1+1.6*u)*560*k/a[1]*s.l/24*.5;c.drawPath(ell(*a[0],w,w*.16),strk('EAF6FF',max(1.,w*.07*(1-u)+1),.75*(1-u)))
def heli(p,yaw,t,k=1.,pitch=8.,roll=0.,sp=1.):   # front towards -y
    bd=lambda p:SU3(elp(p,(0,-.10,0),(.98,1.72,.98)),elp(p,(0,.9,.18),(.72,1.35,.80)),.25)
    P_=parts('heli2',lambda:[Part(lambda p:np.minimum(np.maximum(bd(p),-1.05-p[:,2]),cone(p,(0,1.5,.32),(0,5.3,.74),.36,.12)),(-1.1,-1.95,-1.1),(1.1,5.5,1.2),.050,['x'],WHT,1.3,lettering('POLICE',(.335,2.2,.36),(0,1,0),.22,(1,0,0),1.7)+lettering('POLICE',(-.335,3.35,.36),(0,-1,0),.22,(-1,0,0),1.7)+[([(tuple(A(q*.985,y_,z_)*A(1-.30*abs(y_*.5)**2,1,1)),(q,0,.1)) for y_,z_ in((-.42,.62),(-.42,-.60),(.42,-.60),(.42,.62),(-.42,.62))],1.5) for q in(-1,1)]),
        Part(lambda p:np.maximum(bd(p)-.028,np.maximum(np.maximum(p[:,1]+.58-.35*p[:,2],-.42-p[:,2]),-np.minimum(np.abs(p[:,0])-.035,np.abs(np.abs(p[:,0])-.62)-.03))),(-1.15,-1.95,-.5),(1.15,.1,1.1),.040,['x'],GLS,.9),Part(lambda p:np.maximum(np.maximum(bd(p)-.026,np.abs(p[:,1]-.02)-.36),np.abs(p[:,2]-.28)-.26),(-1.15,-.45,-.05),(1.15,.45,.6),.034,['x'],GLS,.8),
        Part(lambda p:np.maximum(bd(p)-.030,np.abs(p[:,2]+.52+.10*p[:,1])-.10),(-1.15,-1.9,-.95),(1.15,2.3,-.2),.040,['x'],('E0344A','861638'),.6),Part(lambda p:np.maximum(bd(p)-.024,p[:,2]+.70+.10*p[:,1]),(-1.15,-1.9,-1.1),(1.15,2.3,-.4),.046,['x'],NVY,.6),
        Part(lambda p:np.minimum(elp(p,(0,.55,.98),(.44,.95,.34)),np.minimum.reduce([cone(p,(q*.30,1.15,1.02),(q*.38,1.72,1.12),.12,.10) for q in(-1,1)])),(-.6,-.5,.6),(.6,1.9,1.4),.040,['x'],('C8D0EA','6E78A8'),1.),
        Part(lambda p:np.minimum.reduce([cone(p,(q*.92,-1.55,-1.50),(q*.92,1.35,-1.50),.055,.055) for q in(-1,1)]+[cone(p,(q*.92,-1.55,-1.50),(q*.92,-1.85,-1.32),.055,.04) for q in(-1,1)]+[cone(p,(q*.92,y,-1.50),(q*.50,y*.8,-.82),.045,.045) for q in(-1,1) for y in(-.75,.75)]),(-1.1,-2.,-1.65),(1.1,1.5,-.7),.034,['x'],DKG,.9),
        Part(lambda p:np.maximum(np.maximum(np.abs(p[:,0])-.055,np.abs(p[:,1]-5.15-.32*(p[:,2]-1.))-.36),np.abs(p[:,2]-1.12)-.66),(-.12,4.4,.35),(.12,5.9,1.9),.034,['x'],('E0344A','861638'),.9),Part(lambda p:np.maximum(np.maximum(np.abs(p[:,2]-.62)-.04,np.abs(p[:,1]-4.4)-.24),np.abs(p[:,0])-.85),(-.95,4.1,.5),(.95,4.7,.75),.034,['x'],NVY,.8),
        Part(lambda p:np.minimum(cone(p,(0,.35,1.2),(0,.35,1.62),.10,.07),elp(p,(0,.35,1.66),(.20,.20,.09))),(-.3,.1,1.1),(.3,.6,1.85),.030,['x'],DKG,.8),Part(lambda p:np.linalg.norm(p-A(0,-1.05,-1.12),axis=1)-.20,(-.3,-1.35,-1.4),(.3,-.75,-.85),.030,['x'],FLAT('FFFBE0'),.8)])
    BL=parts('blade2',lambda:[Part(lambda p:np.maximum(np.maximum(np.abs(p[:,0])-3.9,np.abs(p[:,1]+.03*np.sign(p[:,0]))-.115),np.abs(p[:,2]+.010*p[:,0]**2-.02)-.030),(-4.,-.2,-.25),(4.,.2,.08),.042,['x'],('4A5278','20244A'),.7),many([((q*3.7,0,-.12),(.18,.12,.032)) for q in(-1,1)],('F2C83A','A8782A'),.03,.6)]);TR_=parts('trot',lambda:[Part(lambda p:np.maximum(np.maximum(np.abs(p[:,2])-.62,np.abs(p[:,1])-.06),np.abs(p[:,0])-.02),(-.06,-.1,-.7),(.06,.1,.7),.026,['x'],('4A5278','20244A'),.7)])
    R=rz(yaw)@ry(roll)@rx(pitch);o=np.asarray(p,float);return place3(P_,o,R,k)+place3(BL,o+R@A(0,.35,1.70)*k,R@rz(t*1490*sp),k)+place3(BL,o+R@A(0,.35,1.70)*k,R@rz(t*1490*sp+90),k)+place3(TR_,o+R@A(.14,5.25,1.15)*k,R@rx(t*2300*sp),k)
def SU3(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def discs(im,s,L,t):   # the blur of the blades, and the ring they beat into the water.  L: (position, yaw, pitch, roll, size)
    def f(c):
        for p,yaw,pi_,ro,k in L:
            R=rz(yaw)@ry(ro)@rx(pi_);o=np.asarray(p,float)+R@A(0,.35,1.62)*k;P=[pj(s,o+R@A(3.9*k*math.cos(a),3.9*k*math.sin(a),0)) for a in np.linspace(0,6.283,37)[:-1]]
            if not all(P) or min(q[1] for q in P)<1.:continue
            q=[a[0] for a in P];c.drawPath(spline(q,True),fillp('DCE8FF',.17));j=int(t*46)%36
            for m in range(4):c.drawPath(taper([q[(j+m*9+z)%36] for z in range(7)],[.5,3.4,.5]),fillp('FFFFFF',.55))
            if 1.5<p[2]<16:
                for m in range(3):
                    u=(t*1.5+m/3)%1;r=(2.4+5.5*u)*k;g=[pj(s,(p[0]+r*math.cos(a),p[1]+r*math.sin(a),.02)) for a in np.linspace(0,6.283,33)[:-1]]
                    if all(g) and min(z[1] for z in g)>1.:c.drawPath(spline([z[0] for z in g],True),strk('E6F4FF',max(1.,60/g[0][1]*s.l/24*(1-u)*1.5),.6*(1-u)))
    return over(im,f)
def spotl(im,s,L,k=1.):   # searchlights through the air: (from, to, half width at the far end)
    S=skia.Surface(W//2,H//2);c=S.getCanvas();c.clear(skia.ColorBLACK);c.scale(W/3840,H/2160)
    for p,q,w in L:
        a,b=pj(s,p),pj(s,q)
        if not a or not b:continue
        a0,b0=a[0],b[0];d=b0-a0;n=V(-d[1],d[0])/(np.linalg.norm(d)+1e-6);wb=w*1200/b[1]*s.l/24;wa=.25*1200/a[1]*s.l/24
        for m,al in((1.,.20),(.6,.22)):c.drawPath(poly([a0+n*wa,b0+n*wb*m,b0-n*wb*m,a0-n*wa]),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([skia.Point(*map(float,a0)),skia.Point(*map(float,b0))],[skia.Color4f(.90,.96,1.,al*k).toColor(),skia.Color4f(.8,.9,1.,al*k*.12).toColor()])))
        r0=170/a[1]*s.l/24*k;[c.drawCircle(*a0,r0*z,skia.Paint(Color4f=skia.Color4f(1,1,.95,al),AntiAlias=True,BlendMode=skia.BlendMode.kPlus)) for z,al in((2.6,.12),(1.4,.25),(.6,.8))]
    q=cv2.resize(S.makeImageSnapshot().toarray()[...,:3][...,::-1].astype(np.float32)/255,(W,H));return im+q*(1.04-im*.5)
def lampface(im,s,a,k,on=1.,reach=9.,w=1.7,rays=True):   # the headlamp he has instead of a face
    if on<=.02 or not a.B.__dict__.get('at'):return im
    F,h=a.B.at['head'];F=np.asarray(F);p=np.asarray(h)+F@A(0,-.125,.108)*k;q=pj(s,p)
    if q is None:return im
    d=F@A(0,-1,0);e=s.e-p;co=float(d@e/np.linalg.norm(e));im=flame(im,s,p,(.55+.75*max(0,co)**2)*k*on,0,False) if co>-.2 else im;rays=rays and co<.80
    return spotl(im,s,[(p,p+d*reach*k,w*k)],.85*on) if rays else im
def lastman(K,F,seed,G_=((0,'claw','claw'),),k=1.45,talk=(),**o):return Actor('crawler',K,F,G_,talk=talk,seed=seed,k=k,**D(dict(lively=.9),**o))
@shot
def d1(T):   # this is the last station
    a=kid([(0,D(turn=180,ht=20,lx=-.24,rx=.24,lz=.04,rz=.04)),(1.1,D(ht=-24,hp=-6),1.1),(2.1,D(ht=8,hp=2),1.1)],[(0,'wow'),(1.4,'worry')],seed=341,walk=lambda t:D(ph=t*1.2,step=.26,run=0),air=lambda p,t:dict(p,x=-.9+.12*t,y=.2+.85*t,z=PZ_))
    return SeaCam('W_station',[a],C((0,(-3.1,-5.2,3.4),(1.2,9,2.5),21,-3),(T,(-2.3,-3.0,2.1),(1.1,10,2.6),23,1)),key=lambda t:((-3.5,-3,5.),(-.6,1.5+t,.9),24,16,(.50,.56,.60)),post=lambda im,t,s:vig(hot(im,k=.5),.35),seed=341,hk=.5,rim=.36)
@shot
def d2(T):   # the trains stop.  the passengers don't
    L=[('crane',-.05,5.0),('priya',.10,6.5),('tobi',-.12,8.1),('nan',.12,9.6),('quill',-.05,11.2),('amal',.08,12.9),('kit',-.1,14.7),('mara',.06,16.6)];B_=[ghost(n,x,y,i,K=[(1.75+.05*i,D(ht=0,turn=16-3*i,hp=2,lean=0,hr=0,lx=-.18,rx=.18,ly=-.06,ry=-.06,lz=0,rz=0),2.2),(2.35+.07*((i*3)%5),D(hr=14*(-1)**i,hp=6),1.4)]) for i,(n,x,y) in enumerate(L)]
    a=kid([(0,D(turn=178,ht=-30,lx=-.2,rx=.2)),(1.95,D(turn=170,ht=0,sq=1.05,shr=.08,lx=-.36,rx=.36,ly=-.1,ry=-.1,lz=.3,rz=.3,bend=-8),3.),(2.5,D(bend=0,sq=1.),1.6)],[(0,'sus'),(1.95,'shock'),(2.6,'worry')],((0,'relax','relax'),(1.95,'open','open')),seed=342,walk=lambda t:D(ph=t*1.15,step=.24 if t<1.7 else .01,run=0),air=lambda p,t:dict(p,x=-1.30,y=2.0+1.3*min(t,1.75)-.25*E3_((t-1.95)/.2),z=PZ_))
    def post(im,t,s):   # they have been out in it: water runs off them
        def f(c):
            r=np.random.default_rng(4)
            for i,(n,x,y) in enumerate(L):
                for j in range(5):
                    u=(t*1.3+r.random())%1;q=pj(s,(x+r.uniform(-.2,.2),y+r.uniform(-.1,.1),PZ_+1.0-1.0*u*u))
                    if q and q[1]>1:k=60/q[1]*s.l/24;c.drawLine(q[0][0],q[0][1]-k*.5,q[0][0],q[0][1]+k*.5,strk('C8F8F4',max(1.2,k*.12),.75))
        return vig(over(hot(im,k=.5),f),.4)
    return SeaCam('W_station',B_+[a],C((0,(1.75,.6,2.1),(-.85,8.2,1.5),25,4),(T,(1.45,1.0,1.9),(-.95,8.2,1.45),27,-1)),props=lambda t:paxprops(B_),key=lambda t:((-3.,.5,4.6),(-.6,5.5,1.),26,16,(.50,.60,.62)),post=post,seed=342,hk=.5,rim=.36)
CX=2.6
def drag(y0,v,t):   # arm over arm: he moves in pulls
    u=t*1.35;f=math.floor(u);return y0-v*(f+S01((u-f)/.55))
def pull(t,k=1.):a=t*1.35*math.pi;return D(ly=-.62-.30*math.sin(a),ry=-.62+.30*math.sin(a),lz=-.10+.22*max(0,math.cos(a)),rz=-.10+.22*max(0,-math.cos(a)),tw=12*math.sin(a),hr=8*math.sin(a))
@shot
def d3(T):   # something drags itself along the rails
    on=1.42;m=lastman([(0,D(turn=0,bend=60,hp=-40)),(on-.15,D(hp=-66,ht=10),2.4)],[(0,'calm')],343,air=lambda p,t:dict(p,x=CX,y=drag(10.4,1.25,t),z=-.62*1.45+.50,**{k:(v if k in('ly','ry','lz','rz') else p[k]+v) for k,v in pull(t).items()}))
    return SeaCam('W_station',[m],C((0,(1.55,2.2,1.05),(2.5,9.5,1.0),25,-5),(T,(1.75,2.5,.85),(2.55,7.0,1.15),28,3)),props=None,key=lambda t:((CX,drag(10.4,1.25,t)-1.4,1.4),(1.6,-3,.2),30,14,(1.3,1.15,.70)) if t>on else None,lights=lambda t:[(CX,drag(10.4,1.25,t)-1.6,1.1,4.2,'FFE0A0')] if t>on else [],post=lambda im,t,s:vig(lampface(hot(im,k=.4),s,m,1.45,0 if t<on else (1 if int((t-on)*22)%3 else .3) if t<on+.22 else 1.,4.),.45),seed=343,hk=.8,rim=.40)
def loom(K,F,seed,talk=(),G_=((0,'claw','claw'),),**o):return lastman([(0,D(turn=-90,bend=16,hp=-8,lx=-.46,rx=.44,ly=-.52,ry=-.40,lz=.02,rz=.0))]+list(K),F,seed,G_,1.55,talk,air=lambda p,t:dict(p,x=2.30,y=4.3,z=.35),**o)
def facing(K,F,seed,G_=((0,'open','open'),),**o):return kid([(0,D(turn=90,bend=-6,lx=-.26,rx=.26,ly=-.1,ry=-.1,lz=.10,rz=.10,shr=.04))]+list(K),F,G_,seed=seed,**D(dict(air=lambda p,t:dict(p,x=.18,y=4.3,z=PZ_)),**o))
def crowd3(which,seed=0):   # they lean out to see, and talk about it
    P=dict(d4=[('priya',-.10,6.25,'chat',30),('tobi',-.42,7.0,'hop',10),('crane',.10,7.7,'watch',40),('nan',-.35,8.6,'chat',-20)],d5=[('crane',-1.75,3.15,'watch',60),('priya',-2.30,4.55,'chat',100),('quill',-1.95,5.55,'chat',20),('tobi',-1.45,6.1,'hop',50),('amal',-2.9,3.55,'paper',70),('mara',-2.45,7.2,'walk',0),('kit',-2.75,5.35,'wave',80)],d7=[('priya',-.30,6.35,'chat',20),('tobi',.18,7.0,'wave',30),('crane',-.45,7.6,'watch',10),('quill',.10,8.5,'chat',-10),('nan',-.40,9.4,'case',30),('kit',-1.05,8.8,'walk',0)])[which];return [pax(n,x,y,60+seed+i,tn,ac) for i,(n,x,y,ac,tn) in enumerate(P)]
LK=lambda t:((2.05,4.3,2.35),(-.2,4.3,1.3),34,9,(1.05,.94,.58))
@shot
def d4(T):   # tickets
    g=talk('train',.16,.92);m=loom([(.10,D(rx=.34,ry=-.80,rz=.10,bend=26,hp=-4),2.2)],[(0,'calm')],344,[(.18,g)],((0,'claw','claw'),(.10,'claw','open')));a=facing([(.12,D(bend=-14,hp=-16),2.)],[(0,'shock')],345);X_=crowd3('d4')
    return SeaCam('W_station',[a,m]+X_,C((0,(-1.45,1.75,1.80),(1.15,4.75,1.78),25,-4),(T,(-1.25,1.90,1.75),(1.10,4.75,1.78),26,1)),props=lambda t:paxprops(X_),key=lambda t:((-1.8,2.2,3.6),(1.9,4.3,1.5),24,10,(.34,.40,.44)),lights=lambda t:[(1.3,4.3,1.8,3.0,'FFE0A0')],post=lambda im,t,s:vig(lampface(hot(im,k=.4),s,m,1.55,.8,1.6,.9),.42),seed=344,hk=.6,rim=.40)
@shot
def d5(T):   # you've never had a ticket
    a=facing([(.25,D(lx=-.17,rx=.17,ly=-.12,ry=-.12,lz=.02,rz=.02,bend=10,hp=24),3.),(.55,D(lx=-.14,rx=.20,lz=-.03,rz=.05),3.),(.85,D(lx=-.20,rx=.14,lz=.05,rz=-.03),3.),(1.15,D(lx=-.19,rx=.19,ly=.14,ry=.14,lz=-.0,rz=.0,bend=2,hp=10),3.),(1.65,D(lx=-.34,rx=.34,ly=-.30,ry=-.30,lz=.30,rz=.30,shr=.10,bend=-4,hp=-14,hr=8),2.4),(2.7,D(hr=-10,hp=-10,shr=.12,lz=.34,rz=.34),1.4),(3.3,D(hp=8,shr=.02,lz=.16,rz=.16),1.4)],[(0,'worry'),(.3,'sus'),(1.65,'guilty'),(2.6,'worry'),(3.3,'smile')],346,((0,'open','open'),(.2,'fist','fist'),(1.6,'open','open')))
    X_=crowd3('d5',10)
    return SeaCam('W_station',[a]+X_,C((0,(2.75,3.40,2.0),(-.25,4.40,1.62),27,3),(T,(2.45,3.46,1.98),(-.20,4.42,1.70),28,-3)),props=lambda t:paxprops(X_),key=LK,lights=lambda t:[(1.4,4.2,1.8,3.2,'FFE0A0')],post=lambda im,t,s:vig(hot(im,k=.4),.42),seed=345,hk=.5,rim=.38,blur=1.,near=4.)
BOATS=[(-8.6,27.,1.),(-17.5,36,1.05),(-3.2,44,1.),(-24.,52,1.05),(-11.5,60,1.1),(-32,66,1.1),(3.,72,1.1),(-20,82,1.15)]
@shot
def d6(T):   # they've come by sea, and by air
    def bp(i,t):x,y,k=BOATS[i];d=np.array([-1.5+.35*x-x,3.-y]);d/=np.linalg.norm(d);v=6.4+.7*(i%3);return np.array([x+d[0]*v*t,y+d[1]*v*t,0.]),math.degrees(math.atan2(d[0],-d[1]))+3*math.sin(t*1.7+i)
    HP=lambda j,t:np.array([[-13.5,-22.,-2.][j]+[2.2,1.4,-1.6][j]*t,[30.,48.,56.][j]-[7.,8.,9.][j]*t,[8.4,14.5,13.][j]-[.9,.6,.5][j]*t+.25*math.sin(t*2.4+j)]);HY=(14,24,-4);HR=lambda j,t:5*math.sin(t*1.5+j*2)
    def props(t):return [q for i in range(len(BOATS)) for q in stepboat(bp(i,t)[0],BOATS[i][2],bp(i,t)[1],t,i)]+[q for j in range(3) for q in heli(HP(j,t),HY[j],t,1.15,12,HR(j,t))]
    def post(im,t,s):
        im=over(im,lambda c:[bow_(c,s,bp(i,t)[0],bp(i,t)[1],t+i*.3,BOATS[i][2],1.,i) for i in sorted(range(len(BOATS)),key=lambda i:-BOATS[i][1])]);im=discs(im,s,[(HP(j,t),HY[j],12,HR(j,t),1.15) for j in range(3)],t)
        L=[(bp(i,t)[0]+A(0,-1.,2.62),A(-9+7*math.sin(t*1.4+i*2),10+4*math.cos(i*1.7),.3),1.1) for i in(1,2,4,6)]+[(HP(j,t)+rz(HY[j])@A(0,-1.2,-1.2),A([-12,-17,-5][j]+3*math.sin(t*1.6+j),[17,28,32][j]-3*t,0),1.9) for j in range(3)];return vig(spotl(hot(im,k=.3),s,L,.48),.35)
    fl=lambda i,t:'FF5A64' if int(t*6+i)%2 else '5A96FF'
    return SeaCam('W_station',[],C((0,(-15.5,11.,1.5),(-9.5,34,4.6),25,-4),(1.0,(-15.2,11.2,1.35),(-9.8,30,4.2),25,0),(T,(-14.6,10.6,1.5),(-9.0,24,3.4),26,3)),props=props,key=lambda t:((-22,6.,15.),(-9,28-6*t,2.),34,60,(.46,.50,.52)),lights=lambda t:[(*(bp(i,t)[0]+A(0,-.4,3.1)),5.,fl(i,t)) for i in range(6)],post=post,seed=346,hk=.9,rim=.12)
def handto(a,p,w):   # hand numbers that put one of a's hands on a point.  a may be any size
    d=(np.asarray(w,float)-A(p['x'],p['y'],p['z']))/a.k;return aim((0.,0.),p['turn'],a.b,d)
@shot
def d7(T):   # hold on to something.  Two hands round the middle, and up
    g=talk('train',2.5,4.44);gb=1.10;up=1.30
    ft=lambda t:A(.18+.44*S01((t-.42)/.40),4.3,PZ_)*(1-S01((t-up)/.80))+S01((t-up)/.80)*A(1.52,4.12,1.86)+A(0,0,.10*math.sin(math.pi*min(1,max(0,(t-up)/.80))))   # his feet
    m=lastman([(0,D(turn=-150,ht=-20,hp=-6,bend=10,lx=-.40,rx=.40,ly=-.40,ry=-.40,lz=.10,rz=.10)),(.42,D(turn=-92,ht=0,hp=6,bend=34),2.2),(up+.05,D(bend=14,hp=0),2.2),(up+.45,D(turn=-80,bend=0,hp=-14),1.8)],[(0,'calm')],347,((0,'claw','claw'),(gb-.02,'fist','fist')),1.55,[(.10,g)])
    def air(p,t):
        p=dict(p,x=2.18-.10*S01((t-.3)/.5),y=4.3,z=.35+.34*S01((t-up)/.7));u=S01((t-.62)/.42);w=ft(t)+A(0,0,.88);op=.30-.155*S01((t-gb+.10)/.14)
        for h,sg in(('l',1),('r',-1)):q=handto(m,p,w+A(.05,sg*op,0));p.update({h+c:p[h+c]*(1-u)+q[i]*u for i,c in enumerate('xyz')})
        return p
    m.air=air
    a=facing([(0,D(ht=34)),(.30,D(ht=0,hp=-16),2.),(gb,D(sq=1.05,shr=.08,lx=-.28,rx=.28,ly=-.30,ry=-.30,lz=.30,rz=.30,hp=8),4.),(up+.06,D(lx=-.24,rx=.24,ly=-.20,ry=-.20,lz=.16,rz=.16,lay=-.10,ray=.08,laz=.10,raz=.04,lap=26,rap=30,sq=1.02,bend=4,hp=22),2.6),(up+.42,D(lay=.08,ray=-.12,laz=.04,raz=.12,hp=10,ht=20),2.),(up+.80,D(lay=-.08,ray=.06,hp=-6,ht=-10),2.)],[(0,'worry'),(.45,'sus'),(gb,'shock'),(up+.55,'wow')],348,((0,'open','open'),(up+.05,'fist','fist')),air=lambda p,t:dict(p,x=ft(t)[0],y=ft(t)[1],z=ft(t)[2]),walk=lambda t:D(ph=t*1.3,step=.20 if .42<t<.86 else .01,run=0));X_=crowd3('d7',20)
    return SeaCam('W_station',[m,a]+X_,jolt(C((0,(-1.55,1.35,1.75),(1.15,4.45,1.62),26,3),(gb,(-1.35,1.55,1.70),(1.15,4.40,1.66),28,0),(up+.7,(-1.35,1.15,1.55),(1.40,4.3,2.20),25,-3),(T,(-1.35,1.05,1.50),(1.45,4.3,2.40),24.5,-4)),[(gb+.06,.02)]),props=lambda t:paxprops(X_),key=lambda t:((-2.4,1.2,3.8),(1.2,4.3,1.6),28,12,(.44,.50,.54)),lights=lambda t:[(1.3,4.3,1.8,3.0,'FFE0A0')],post=lambda im,t,s:vig(lampface(hot(im,k=.4),s,m,1.55,.9,2.,1.),.42),seed=347,hk=.5,rim=.40)
# ------------------------------------------------------------------ the train
RED2=('D8304A','7A1440');CRM=('F6F2E0','B0A4B8');NV=('20245E','0E1038')
def coach():return parts('coach',lambda:[B((0,0,1.45),(1.02,3.45,1.02),RED2,1.3,.14,.06),B((0,0,1.08),(1.045,3.40,.07),CRM,.7,.02,.04),B((0,0,.42),(.86,3.3,.12),NV,.9,.03,.06),Part(lambda p:np.maximum(np.maximum(np.hypot(p[:,0]/1.12,(p[:,2]-2.30)/.44)-1,-1)*.44,np.maximum(np.abs(p[:,1])-3.58,2.32-p[:,2])),(-1.25,-3.7,2.2),(1.25,3.7,2.85),.055,['x'],NV,1.2),many([((s*1.02,y,1.72),(.035,.34,.36)) for s in(-1,1) for y in np.linspace(-2.85,2.85,6)],FLAT('FFE08A'),.030,.9),Part(lambda p:np.minimum.reduce([np.minimum(np.maximum(np.hypot(p[:,1]-y-.08*(-1)**i,p[:,2]-1.70)-.115,np.abs(np.abs(p[:,0])-1.05)-.022),np.maximum(np.maximum(np.abs(p[:,1]-y-.08*(-1)**i)-.19,np.abs(p[:,2]-1.47)-.12),np.abs(np.abs(p[:,0])-1.05)-.022)) for i,y in enumerate(np.linspace(-2.85,2.85,6)) if i!=3]),(-1.12,-3.2,1.3),(1.12,3.2,1.9),.028,['x'],FLAT('4A2A5A'),.0),many([((0,s*3.50,1.35),(.42,.06,.74)) for s in(-1,1)],('F6D88A','B07A3A'),.04,.9),many([((s*.62,y,.30),(.10,.34,.30)) for s in(-1,1) for y in(-2.5,-1.8,1.8,2.5)],('3A3E6E','1A1C40'),.05,.9),many([((0,s*3.72,.45),(.09,.28,.07)) for s in(-1,1)],('8A8EB4','3E4070'),.03,.8)])
CP=7.75;E0=4.6   # coach spacing; middle of the first coach behind his hands
def tr_at(s,off):return TR(s+off)
def cars(s,n=5,z=.10,mk=None):   # mk(i)->(R extra, offset, visible)
    o=[]
    for i in range(n):
        p,R=TR(s-E0-CP*i);Rx,d,k=mk(i) if mk else (EYE,ZERO,1)
        if k:o.append(place3(coach(),p+R@(A(0,0,z)+np.asarray(d,float)),R@Rx,1.,vivid=1 if k==1 else 0))
    return o
class Carry:   # somebody acting on the train.  their own space: x right, y forward, z up from the rails
    ink=True
    def __init__(s,a,sf):s.a=a;s.sf=sf;s.b=a.b;s.t=None;s.B=type('Q',(),{})();s.hold=()
    def at(s,t,dt=1/30):
        L=s.a.at(t);p,R=TR(s.sf(t));s.p=dict(s.a.p);s.t=t;Rt=R.T.astype(np.float32);o=[dict(q,v=(q['v']@Rt+p).astype(np.float32),n=(q['n']@Rt).astype(np.float32),lines=[(l@R.T+p,nn@R.T,w) for l,nn,w in q['lines']]) for q in L];g=lambda q:(R@np.asarray(q[0]),R@np.asarray(q[1])+p);s.B.at=dict(head=g(s.a.B.at['head']),hands={h:(R@np.asarray(c)+p,R@np.asarray(F)) for h,(c,F) in s.a.B.at['hands'].items()});return o
KE=2.35
def engine(sf,K=(),seed=0,talk=(),G_=((0,'claw','claw'),),rate=.16,**o):   # him, being the front of it
    def air(p,t):a=sf(t)*rate*math.pi;return dict(p,x=0,y=.0,z=-.62*KE+.12,ly=p['ly']-.24*math.sin(a),ry=p['ry']+.24*math.sin(a),lz=p['lz']+.16*max(0,math.cos(a)),rz=p['rz']+.16*max(0,-math.cos(a)),tw=p['tw']+8*math.sin(a))
    return Carry(lastman([(0,D(turn=180,bend=50,hp=-46,lx=-.44,rx=.44,ly=-.56,ry=-.56,lz=-.14,rz=-.14))]+list(K),[(0,'calm')],seed,G_,KE,talk,air=o.pop('air',air),**o),sf)
def rider_(sf,K,F,G_=((0,'fist','fist'),),seed=0,x=0.,y=-1.75,z=2.72,**o):   # Inky on the roof of the first coach
    return Carry(kid([(0,D(turn=180,hz=-.34,bend=26,hp=-16,lx=-.30,rx=.30,ly=-.40,ry=-.40,lz=-.10,rz=-.10,lay=-.10,ray=.16))]+list(K),F,G_,seed=seed,air=o.pop('air',lambda p,t:dict(p,x=x+.02*math.sin(t*31),y=y,z=z+.02*math.sin(t*37))),wind=o.pop('wind',(0,-1.5,.1)),**o),sf)
def rc(sf,*K):   # a camera that travels with the train: (t, eye, target, lens, roll) in its own space
    c=C(*K)
    def f(t):e,g,l,r=c(t);p,R=TR(sf(t));return p+R@np.asarray(e,float),p+R@np.asarray(g,float),l,r
    return f
def rush(im,t,n=26,seed=0,al=.5,c=(960,520)):   # air going past
    def f(cv):
        r=np.random.default_rng(int(t*30)*3+seed)
        for i in range(n):a=r.uniform(0,6.283);d=r.uniform(620,1000);L=r.uniform(120,360);u=V(math.cos(a),math.sin(a));p=V(*c)+u*d;cv.drawPath(taper([p,p+u*L*.5,p+u*L],[.5,3.2,.5]),fillp('FFFFFF',al))
    return over(im,f)
_RP=None
def newrail(i,u,t):   # half a metre of line, flung up out of the sea into its place
    P_=parts('rseg',lambda:[many([((s*.60,0,.10),(.065,.52,.065)) for s in(-1,1)],('E8F0FF','8A94C8'),.032,.8),B((0,0,-.03),(.95,.13,.07),('8A4E4A','4A2438'),.8,.0,.03)])
    p,R=TR(i);e=1-u;d=A(1.6*math.sin(i*2.1)*e,-1.5*e,-(TP_z(i)+2.5)*e*e+3.2*math.sin(u*math.pi)*(u<1));return place3(P_,p+d,R@rx(150*e*math.cos(i))@ry(120*e*math.sin(i*1.7)))
TP_z=lambda s:TR(s)[0][2]
def spray(im,s,L,t,k=1.):   # water flung up: (point, born, size)
    def f(c):
        for j,(p,b,z) in enumerate(L):splash(c,s,p,t-b,z*k,11,j,.55);ringw(c,s,(p[0],p[1]),t-b,z*2.2,'DFF4FF',.5)
    return over(im,f)
@shot
def d8(T):   # the coaches have been standing here all along.  He sets him down on the roof, takes hold of the rails, and pulls
    st=[.70,1.02,1.30,1.54,1.74];dn=.36;tk=.70;sf=lambda t:34+.0*t+1.9*max(0,t-.86)+7.*max(0,t-1.55)**2;L0=lambda t:A(0,-1.75,2.72+1.05*(1-S01(t/dn)))
    e_=lastman([(0,D(turn=0,bend=-4,hp=8,lx=-.3,rx=.3,ly=-.5,ry=-.5,lz=.5,rz=.5)),(dn+.02,D(turn=180,bend=50,hp=-46,lx=-.44,rx=.44,ly=-.56,ry=-.56,lz=-.14,rz=-.14),3.4),(st[1],D(hp=-34,bend=56),3.),(st[2],D(hp=-46,bend=50),2.)],[(0,'calm')],351,((0,'fist','fist'),(dn,'open','open'),(dn+.12,'claw','claw')),KE)
    def air(p,t):
        u=S01((t-dn-.02)/.34);a_=max(0,sf(t)-34)*.16*math.pi;p=dict(p,x=0,y=.15*(1-u)-0.*u,z=(-.62*KE+1.10)*(1-u)+(-.62*KE+.12)*u+.55*math.sin(math.pi*u))
        if u<1:
            w=L0(t)+A(0,.02,.80);op=.16+.30*S01((t-dn+.03)/.10)
            for h,sg in(('l',1),('r',-1)):q=handto(e_,p,w+A(sg*op*(1 if True else 1),.04,.35*S01((t-dn+.02)/.12)));p.update({h+c:p[h+c]*u+q[i]*(1-u) for i,c in enumerate('xyz')})
        if t>tk:p.update(ly=p['ly']-.22*math.sin(a_),ry=p['ry']+.22*math.sin(a_),tw=8*math.sin(a_))
        return p
    e_.air=air;m=Carry(e_,sf)
    gv=lambda i,t:.34*S01((t-st[min(4,i)])/.10)*0+(-.30 if t<st[i] else -.30*math.exp(-(t-st[i])*9)*math.cos((t-st[i])*26))   # the slack coming out of the couplings, one after another
    def mk(i):u=t_[0]-st[i];return EYE,(0,gv(i,t_[0])-.06*i*(1-S01((t_[0]-st[i])/.1)),.05*math.exp(-max(0,u)*10)*abs(math.sin(max(0,u)*30))*(u>0)),1
    t_=[0.];a=rider_(sf,[(0,D(hz=0,bend=2,lx=-.22,rx=.22,ly=-.18,ry=-.18,lz=.18,rz=.18,lay=0,ray=0,lap=20,rap=20,hp=20)),(dn-.03,D(hz=-.16,sq=.92,bend=14,lx=-.42,rx=.42,ly=-.1,ry=-.1,lz=.2,rz=.2,lap=0,rap=0),4.),(dn+.26,D(hz=-.04,sq=1.,bend=2,hp=-6),2.),(st[1]-.02,D(hz=-.34,bend=30,lx=-.30,rx=.30,ly=-.40,ry=-.40,lz=-.10,rz=-.10,sq=.96),4.)]+[(b,D(hr=12*(-1)**i,sq=.96),5.) for i,b in enumerate(st[2:])],[(0,'wow'),(dn,'worry'),(st[1],'shock'),(1.6,'scared')],((0,'fist','fist'),(dn,'open','open'),(st[1],'fist','fist')),seed=352,air=lambda p,t:dict(p,x=0,y=L0(t)[1],z=L0(t)[2]))
    def props(t):t_[0]=t;return cars(sf(t),5,mk=mk)
    def post(im,t,s):
        L=[(TR(sf(b)-E0-CP*i)[0]*A(1,1,0)+A(1.6,3.4,.05),b,.8) for i,b in enumerate(st)]
        def f(c):   # sparks where the couplings catch
            for i,b in enumerate(st):
                u=t-b
                if 0<u<.26:
                    p,R=TR(sf(t)-E0-CP*i+3.6);q=pj(s,p+R@A(.9,0,.5));r=np.random.default_rng(i)
                    if q:
                        for j in range(8):an=r.uniform(-2.8,-.3);d=V(math.cos(an),math.sin(an));k=420/q[1]*s.l/24;c.drawPath(taper([q[0]+d*k*(.1+1.2*u),q[0]+d*k*(.3+2.2*u),q[0]+d*k*(.42+2.8*u)],[1,5*(1-u*3.6)+1,1]),fillp('FFE08A'))
        return vig(over(lampface(hot(im,k=.4),s,m,KE,S01((t-tk)/.08),6.),f),.36)
    return SeaCam('W_umi',[m,a],jolt(rc(lambda t:34+.6*max(0,t-.9),(0,(6.4,4.6,3.2),(0,-1.0,2.6),27,4),(dn+.1,(6.8,4.8,2.9),(0,-1.8,2.3),26,1),(1.35,(8.6,5.6,2.3),(-.4,-7.5,2.0),24,-1),(T,(7.6,8.0,1.7),(-.2,-3.,2.1),24,-3)),[(tk,.10)]+[(b,.07) for b in st[1:]]),props=props,key=lambda t:((9,TR(sf(t))[0][1]+5,9),(0,TR(sf(t))[0][1]-3,1.6),32,28,(.52,.52,.54)),post=post,seed=348,hk=.8,rim=.34)
@shot
def d9(T):   # the line gets up out of the sea
    sf=lambda t:62+27*t+5*t*t;m=engine(sf,[],353);a=rider_(sf,[(.5,D(bend=34,hz=-.38),2.)],[(0,'scared')],seed=354)
    def props(t):
        s0=sf(t);o=cars(s0,5);
        for i in np.arange(75,s0+44,1.0):
            u=1-max(0,(i-s0-9)/30);
            if u>.0:o.append(newrail(i,min(1,max(0,u)**.8),t))
        return o
    def bt(t):return stepboat((-9,96,.0),1.,205+12*math.sin(t*5),t,1)+stepboat((-15,116,.0),1.,190,t,3)+stepboat((13,108,.0),1.,165-10*math.sin(t*4),t,2)
    def post(im,t,s):
        L=[]
        for i in range(78,190,6):
            tb=np.interp(i-34,[sf(q) for q in np.linspace(0,T,60)],np.linspace(0,T,60));p=TR(i)[0];L.append(((p[0]+1.5*math.sin(i),p[1]-1.,.05),tb,2.4))
        return vig(spray(lampface(hot(im,k=.4),s,m,KE,1.,9.),s,L,t),.34)
    def cam(t):p,R=TR(sf(t));u=S01(t/T);return np.array([-11.5+3*u,72+34*t,3.0+2.*u+.6*(p[2])]),p+A(0,2+3*u,1.5+2.*u),30-1*u,-8+10*u
    return SeaCam('W_umi',[m,a],cam,props=lambda t:props(t)+bt(t),key=lambda t:(tuple(TR(sf(t))[0]+A(-9,2,10)),tuple(TR(sf(t))[0]+A(0,-3,1.5)),32,30,(.50,.54,.60)),post=post,seed=349,hk=1.2,rim=.34)
@shot
def da(T):   # up through the clouds
    sf=lambda t:118+20*t;m=engine(sf,[],355,rate=.10);a=rider_(sf,[(.7,D(hp=-30,ht=24),1.6),(1.35,D(hz=-.18,bend=6,lx=-.42,rx=.42,ly=-.2,ry=-.2,lz=.1,rz=.1,hp=-24,ht=-20),1.6),(1.9,D(hz=-.10,bend=-4,lx=-.6,rx=.6,lz=.55,rz=.55,ht=0),2.)],[(0,'scared'),(.8,'shock'),(1.3,'wow'),(1.95,'grin')],((0,'fist','fist'),(1.3,'open','open')),356)
    return SeaCam('W_sora',[a,m],rc(sf,(0,(-2.6,3.2,4.5),(.1,-2.6,3.35),25,7),(T,(-1.9,2.1,4.2),(.05,-2.2,3.65),29,-6)),props=lambda t:cars(sf(t),5),key=lambda t:(tuple((lambda p,R:p+R@A(-4,3,8))(*TR(sf(t)))),tuple((lambda p,R:p+R@A(0,-1.8,3))(*TR(sf(t)))),28,16,(.50,.54,.62)),post=lambda im,t,s:vig(rush(hot(im,k=.4),t,18,1,.40),.36),seed=350,hk=1.3,rim=.40)
@shot
def db(T):   # they loop.  the helicopters don't
    s0,s1=LOOP;sf=lambda t:s0-34+52*t;m=engine(sf,[],357,rate=.08);a=rider_(sf,[(.6,D(lx=-.55,rx=.55,lz=.6,rz=.6,hz=-.2,bend=0),2.)],[(0,'shock'),(1.2,'grin')],((0,'open','open'),),358)
    hit=1.72;ce=TR((s0+s1)/2)[0];TOP=ce+A(-1.,-6,-1.)
    def hp(j,t):
        s=sf(t-.34-.16*j);p,R=TR(min(s,s0+30));u=max(0,t-hit-.05*j);b=p+R@A(-2.2+2.2*j,0,4.4)
        if t<1.10:return b,180,-10.,0.
        q=S01((t-1.10)/(hit-1.10));b0=TR(min(sf(1.10-.34-.16*j),s0+30))[0]+A(-2.2+2.2*j,0,4.4);g=TOP+A([-2.2,2.4,.2][j],[-1.,.5,2.2][j],[-.5,.8,2.6][j]);c=b0*(1-q)+g*q+A(0,0,3.*math.sin(q*math.pi)*.4);v=[A(-9,-5,3),A(9,-3,5),A(1,-8,9)][j];return c+v*u-A(0,0,11*u*u),180+(620*u*(1 if j%2 else -1)),-10+70*q*(1-min(1,u*2)),(40*u)*(-1)**j
    def props(t):return cars(sf(t),5)+[q for p,y,pi,ro in(hp(j,t) for j in range(3)) for q in heli(p,y,t,1.15,pi,ro,1. if t<hit else .5)]
    def post(im,t,s):
        im=smoke(im,s,ruin(TOP,hit,8,2.6,3,.7,2.),t,('EAF0FF','A8B4E0','5E6CB0'))
        def f(c):
            q=pj(s,TOP);u=t-hit
            if q and 0<u<.14:k=1700/q[1]*s.l/24;P_=[];[P_.append(q[0]+V(math.cos(i*math.pi/9),math.sin(i*math.pi/9))*k*(1.0 if i%2 else 2.2)) for i in range(18)];c.drawPath(poly(P_),fillp('FFF6C8'));c.drawPath(poly(P_),strk('17112A',7))
        return vig(over(discs(hot(im,k=.4),s,[(p,y,pi,ro,1.15) for p,y,pi,ro in(hp(j,t) for j in range(3))] if t<hit else [],t),f),.3)
    return SeaCam('W_sora',[m,a],jolt(C((0,(-29,ce[1]-24,32),(1.,ce[1]-15,33.5),25,-8),(1.5,(-32,ce[1]-9,37),(2,ce[1]-1.,45.5),22.5,-2),(T,(-31,ce[1]+4,37),(3.5,ce[1]+3,42.),25,6)),[(hit,.5)]),props=props,key=None,post=post,seed=351,hk=1.4,rim=.30)
@shot
def dc(T):   # for the first time tonight
    sf=lambda t:LOOP[1]+16+15*t;g=talk('inky4',3.42,6.30);m=engine(sf,[],359,rate=.10);L0=1.75
    a=rider_(sf,[(0,D(hz=-.12,bend=-2,lx=-.60,rx=.60,ly=-.1,ry=-.1,lz=.42,rz=.42,hp=-14)),(.9,D(hr=10,hp=-4,lz=.34),1.2),(L0-.25,D(hp=8,bend=8,sq=.97),2.4),(L0,D(bend=-18,hp=-30,sq=1.05,shr=.04,lx=-.66,rx=.66,lz=.72,rz=.72),2.8)]+[(L0+.42+.34*i,D(bend=(-6 if i%2==0 else -18),hp=(-12 if i%2==0 else -32),hr=9*(-1)**i,shr=.10*(i%2==0),sq=(.98 if i%2==0 else 1.04)),2.8) for i in range(6)],[(0,'wow'),(.7,'smile'),(1.25,'grin'),(L0,'laugh')],((0,'open','open'),),360,talk=[(L0+.02,g)])
    return SeaCam('W_sora',[a,m],rc(sf,(0,(-1.15,1.35,4.25),(.05,-1.8,3.82),31,-5),(L0,(-.75,.9,4.15),(.02,-1.8,3.86),36,2),(T,(.95,.75,4.10),(.0,-1.8,3.90),34,8)),props=lambda t:cars(sf(t),5),key=lambda t:(tuple((lambda p,R:p+R@A(-3.5,2.5,6.5))(*TR(sf(t)))),tuple((lambda p,R:p+R@A(0,-1.8,3.6))(*TR(sf(t)))),26,14,(.46,.50,.58)),post=lambda im,t,s:vig(hot(im,k=.4),.34),seed=352,hk=1.0,rim=.44)
@shot
def dd(T):   # across the moon
    sf=lambda t:5060+17*t;m=engine(sf,[],361,rate=.10);a=rider_(sf,[(0,D(hz=-.0,bend=-14,lx=-.66,rx=.66,lz=.85,rz=.85,hp=-24)),(.7,D(lx=-.75,rx=.55,lz=.6,rz=1.0),2.),(1.4,D(lx=-.55,rx=.75,lz=1.0,rz=.6),2.)],[(0,'laugh')],((0,'open','open'),),362)
    def cam(t):md=np.array([.14,1,.30]);md/=np.linalg.norm(md);p=A(-40,150,106.5);return p-md*(66-6*t/T)+A(-1.+2*t/T,0,0),p+A(0,0,0),24.,-3+3*t
    return SeaCam('W_sora',[m,a],cam,props=lambda t:cars(sf(t),6)+[newrail(i,1,t) for i in range(5015,5106)],post=lambda im,t,s:vig(lampface(hot(im,k=.4),s,m,KE,1.,9.),.3),seed=353,hk=.7,rim=.5)
# ------------------------------------------------------------------ somebody steps aboard
S9=430.   # the straight, low over the water
PAL.append(('26263A','0C0A18'));BLACKCAR=len(PAL)-1
def limo(s,x,t,z=0.,dy=0.,op=0.):   # his car, on the water, beside the train
    p,R=TR(s);q=p+A(x,dy,0);h=.04+.05*math.sin(t*9);return auto(float(q[0]),float(q[1]),h+z,180,1.5*math.sin(t*7),1.2*math.sin(t*5),BLACKCAR,-t*900)
@shot
def de(T):   # a black car, driving on the sea
    sf=lambda t:S9+13*t;dy=lambda t:-34+30*S01(t/1.75);m=engine(sf,[(1.2,D(ht=36),2.)],363,rate=.11);a=rider_(sf,[(0,D(hz=-.12,bend=-6,lx=-.5,rx=.5,lz=.4,rz=.4,hp=-14)),(.85,D(turn=130,ht=30,hp=6,lx=-.3,rx=.3,lz=.1,rz=.1,bend=4),2.4)],[(0,'laugh'),(.75,'smile'),(1.1,'sus'),(1.6,'worry')],((0,'open','open'),),364)
    def post(im,t,s):
        p=TR(sf(t))[0]+A(6.2,dy(t),0);im=spotl(im,s,[(p+A(sx,2.35,.75),p+A(sx*1.5,22,.2),2.2) for sx in(-.6,.6)],1.15);L=[((p[0]+sx,p[1]-13*0-2.2-13*(t-b)*0,.03),b,1.5) for b in np.arange(max(0,t-.5),t,.1) for sx in(-1.,1.)]
        def f(c):
            for j,b in enumerate(np.arange(0,T,.075)):
                if 0<t-b<.5:pp=TR(sf(b))[0]+A(6.2,dy(b),0);[splash(c,s,(pp[0]+sx,pp[1]-2.0,.03),t-b,1.7,9,j*2+(sx>0),.5) for sx in(-1.05,1.05)]
        return vig(over(im,f),.45)
    return SeaCam('W_owari',[a,m],rc(sf,(0,(9.8,7.5,2.2),(3.2,-14,1.7),25,-4),(T,(10.6,6.0,1.9),(3.0,-8,1.8),27,2)),props=lambda t:cars(sf(t),5)+[limo(sf(t),6.2,t,0,dy(t))],key=lambda t:(tuple(TR(sf(t))[0]+A(8,9,9)),tuple(TR(sf(t))[0]+A(2,-4,1.4)),34,30,(.42,.42,.46)),post=post,seed=354,hk=.9,rim=.28)
def mayon(sf,K,F,G_=((0,'fist','relax'),),seed=0,talk=(),pos=None,**o):return Carry(mayor_([(0,D(turn=180,lx=-.16,ly=.10,lz=.10,rx=.20,ry=.02,rz=.02,hp=2))]+list(K),F,G_,seed=seed,talk=talk,air=lambda p,t:(lambda q:dict(p,x=q[0],y=q[1],z=q[2]))(pos(t)),**D(dict(lively=.6),**o)),sf)
RF=2.74;CR=.44   # roof of the coach, roof of the car (from the rails)
@shot
def df(T):   # he steps across as if it were a kerb
    sf=lambda t:S9+34+13*t;yb=-E0-CP*4-2.6;st=.62
    ld=1.14;U_=lambda t:min(1,max(0,(t-st)/(ld-st)));pos=lambda t:(3.6-3.45*U_(t),yb+.45*U_(t)+.80*max(0,t-1.72),CR+(RF-CR)*U_(t)+3.3*U_(t)*(1-U_(t)))
    m=mayon(sf,[(0,D(turn=-90,lx=-.18,rx=.18,ly=-.02,ry=-.02,lz=.0,rz=.0,hp=-8,bend=0,hz=0)),(.26,D(hz=-.24,bend=30,lx=-.34,rx=.34,ly=.34,ry=.34,lz=.02,rz=.02,hp=-24,sq=.97),2.4),(st-.03,D(hz=.03,bend=12,lx=-.46,rx=.46,ly=-.42,ry=-.42,lz=.62,rz=.62,hp=-8,sq=1.05,ray=-.36,raz=.24,rap=20,lay=.34,laz=.10,lap=34),4.4),(st+.30,D(ray=-.40,raz=.06,rap=16,lay=-.16,laz=.12,lap=10,lx=-.56,rx=.56,ly=-.22,ry=-.22,lz=.44,rz=.44),2.4),(ld-.03,D(hz=-.30,bend=34,sq=.93,ray=-.20,raz=0,rap=0,lay=.20,laz=0,lap=0,lx=-.50,rx=.50,ly=-.10,ry=-.10,lz=-.04,rz=.10,hp=-10),4.6),(ld+.26,D(hz=-.03,bend=4,sq=1.02,ray=0,lay=0,lx=-.16,rx=.14,ly=-.28,ry=-.30,lz=.10,rz=.42,hp=-4),2.),(ld+.40,D(turn=180),1.8),(1.72,D(lx=-.16,ly=.10,lz=.10,rx=.20,ry=.02,rz=.02,hz=0,hp=0,bend=2,sq=1.),1.8)],[(0,'smile'),(st,'stern'),(ld+.1,'smile'),(1.55,'smirk')],((0,'fist','fist'),(st,'open','open'),(ld+.3,'fist','fist')),365,pos=pos,walk=lambda t:D(ph=t*1.1,step=.30 if t>1.72 else .0,run=0),wind=(0,-.6,0))
    def post(im,t,s):
        def f(c):
            for j,b in enumerate(np.arange(0,T,.075)):
                if 0<t-b<.5:pp=TR(sf(b)+yb)[0]+A(3.6,0,0);[splash(c,s,(pp[0]+sx,pp[1]-2.0,.03),t-b,1.6,9,j*2+(sx>0),.5) for sx in(-1.05,1.05)]
        im=smoke(im,s,ruin(TR(sf(ld)+yb)[0]+A(.15,.4,RF+.05),ld,4,.26,9,.4,.35),t,('C8C4D6','8A86A2','5A5676'));return vig(over(hot(im,k=.3),f),.45)
    return SeaCam('W_owari',[m],jolt(rc(sf,(0,(6.8,yb+7.6,2.0),(1.9,yb,1.75),25,4),(st+.25,(6.0,yb+7.4,2.6),(1.1,yb+.2,2.9),25,1),(ld+.1,(5.0,yb+7.0,3.0),(.25,yb+.45,3.35),30,-1),(T,(3.7,yb+6.6,3.2),(.15,yb+.9,3.60),33,-3)),[(ld,.05)]),props=lambda t:cars(sf(t),5)+[limo(sf(t)+yb,3.6-0*t+max(0,t-1.3)*3.,t,0,-max(0,t-1.3)*6)],key=lambda t:(tuple(TR(sf(t)+yb)[0]+A(5,7,8)),tuple(TR(sf(t)+yb)[0]+A(1,0,2.6)),30,20,(.52,.50,.54)),post=post,seed=355,hk=.8,rim=.34)
MY=lambda t,y0,v=1.15:(0.,y0+v*t,RF)
def roar(sf,K,seed,on=lambda t:1.,**o):   # turned right round on his own spine to look back along the train
    def air(p,t):return dict(p,x=0,y=-.35,z=.95)
    return Carry(lastman([(0,D(turn=0,bend=14,hp=0,lx=-.62,rx=.62,ly=-.42,ry=-.42,lz=.10,rz=.10))]+list(K),[(0,'calm')],seed,((0,'claw','claw'),),KE,(),air=air,**o),sf)
@shot
def dg(T):   # he isn't scared of the light
    sf=lambda t:S9+62+13*t;y0=-17.;m=mayon(sf,[(.42,D(hp=-2),2.),(1.2,D(hr=6),1.2)],[(0,'smirk'),(.9,'smile')],seed=366,pos=lambda t:MY(t,y0),walk=lambda t:D(ph=t*1.15,step=.30,run=0),wind=(0,-.6,0));r=roar(sf,[(.25,D(bend=-6,hp=-4),2.6)],367)
    on=lambda t:S01((t-.30)/.06)
    def key(t):p,R=TR(sf(t));return (tuple(p+R@A(0,-1.4,4.7)),tuple(p+R@A(0,y0+1.15*t,3.3)),11,40,(1.7*on(t),1.55*on(t),1.05*on(t)))
    def post(im,t,s):
        F,h=r.B.at['head'];p=np.asarray(h)+np.asarray(F)@A(0,-.14,.108)*KE;q=np.asarray(m.B.at['head'][1]);im=flame(im,s,p,4.*on(t),0,False);return vig(spotl(im,s,[(p,q+(q-p)*.5,2.6)],1.2*on(t)),.45)
    return SeaCam('W_owari',[r,m],rc(sf,(0,(-1.9,3.4,6.0),(.1,-9,3.7),24,-4),(T,(-1.5,2.2,5.7),(.05,-10,3.7),27,2)),props=lambda t:cars(sf(t),5),key=key,post=post,seed=356,hk=.9,rim=.40)
@shot
def dh(T):   # or the teeth
    sf=lambda t:S9+88+13*t;b=.55;ym=-3.6;m=mayon(sf,[(0,D(turn=180)),(b+.30,D(hr=8,hp=-8),1.6),(1.25,D(rx=.16,ry=-.46,rz=.52),1.6)],[(0,'smile'),(1.2,'smirk')],((0,'fist','relax'),(1.2,'fist','open')),368,pos=lambda t:(0.,ym,RF),lively=.4,wind=(0,-.6,0))
    r=roar(sf,[(0,D(bend=-14,hp=-20)),(b-.12,D(bend=46,hp=-34,lx=-.72,rx=.72,ly=-.60,ry=-.60,lz=.35,rz=.35,sq=1.08),4.2),(1.1,D(bend=40,hp=-28),1.2)],369)
    def key(t):p,R=TR(sf(t));return (tuple(p+R@A(.4,-.8,4.8)),tuple(p+R@A(0,ym,3.6)),26,14,(1.1,1.0,.70))
    def post(im,t,s):
        im=lampface(im,s,r,KE,1.,1.,.6,False);return vig(rush(im,t,26,5,.5) if b-.05<t<b+.45 else im,.42)
    return SeaCam('W_owari',[r,m],jolt(rc(sf,(0,(3.7,-3.1,4.0),(0,-2.4,3.92),24,3),(b,(3.5,-3.2,4.05),(0,-2.6,3.95),25,-1),(T,(3.1,-3.5,4.05),(0,-2.8,3.98),27,-4)),[(b+.02,.12)]),props=lambda t:cars(sf(t),5),key=key,post=post,seed=357,hk=.8,rim=.40)
@shot
def di(T):   # didn't they tell you?
    sf=lambda t:S9+100+9*t;g=talk('mayor3',.20,4.60);m=mayon(sf,[(0,D(turn=180,hp=-4)),(1.5,D(hr=9,ht=-8,hp=2),1.1),(2.9,D(hp=8,hr=0,ht=0),1.),(3.35,D(hp=-6,hr=-9,bend=8),1.2)],[(0,'smile'),(2.8,'smirk')],((0,'fist','relax'),),370,talk=[(.22,g)],pos=lambda t:(0,-3.6,RF),wind=(0,-.6,0))
    st={}
    def cam(t):
        m.at(t);p,R=TR(sf(t));h=R.T@(np.asarray(m.B.at['head'][1])-p);st.setdefault('h',h.copy());st['h']=st['h']*.86+h*.14;u=S01(t/T);g_=st['h']+A(-.02,0,.06);return p+R@(g_+A(-.50+.35*u,1.75-.25*u,-.16)),p+R@g_,40+13*u,4-6*u
    return SeaCam('W_owari',[m],cam,props=lambda t:cars(sf(t),5),key=lambda t:(tuple((lambda p,R:p+R@A(1.6,-.4,5.2))(*TR(sf(t)))),tuple((lambda p,R:p+R@A(0,-3.6,4.2))(*TR(sf(t)))),24,9,(.66,.62,.52)),post=lambda im,t,s:vig(im,.48),seed=358,hk=.4,rim=.40,blur=1.2,near=3.)
def nail(p,R):return place3(parts('nail',lambda:[Part(lambda p:np.minimum(cone(p,(0,0,-.30),(0,0,0),.004,.024),np.maximum(np.maximum(np.abs(p[:,0])-.052,np.abs(p[:,1])-.040),np.abs(p[:,2]-.012)-.020)),(-.08,-.08,-.33),(.08,.08,.06),.008,['x'],('C8CCE8','5E6490'),1.)]),p,R,1.25)
@shot
def dj(T):   # one spike
    pu=.92;up=lambda t:.36*E3_((t-pu)/.14)+.02*math.sin(t*50)*(.55<t<pu);S0=S9+150
    P_=parts('close',lambda:[many([((s*.60,0,.10),(.065,3.4,.075)) for s in(-1,1)],('DCE4F8','7A84B4'),.040,1.),many([((s*.60,0,.025),(.16,3.4,.02)) for s in(-1,1)],('A8B0D0','5A6290'),.030,.7),many([((0,y,-.07),(1.02,.15,.085)) for y in np.arange(-3,3.1,.75)],('8A5650','42243C'),.045,1.),many([((s*.60+q*.13,y+.07,.055),(.034,.034,.018)) for s in(-1,1) for q in(-1,1) for y in np.arange(-3,3.1,.75) if not(s==1 and q==1 and abs(y)<.1)],('C8CCE8','5E6490'),.017,.7)])
    m=mayor_([(0,D(turn=180,hz=-.44,bend=48,hp=20,lx=-.22,ly=-.30,lz=.10,rx=.20,ry=-.62,rz=-.30,lay=-.1,ray=.25)),(pu-.35,D(rz=-.31),2.),(pu,D(rz=.10,bend=36),5.)],[(0,'smirk')],((0,'fist','fist'),),seed=371,air=lambda p,t:dict(p,x=.50,y=-.78,z=-.02),lively=.4)
    def props(t):
        o=[place3(P_,ZERO)]
        if m.B.__dict__.get('at'):c,F=m.B.at['hands']['r'];o.append(nail(A(.73,.07,.075+up(t)),rx(8*S01((t-pu)/.2))))
        return o
    a0=m.air
    def air(p,t):p=a0(p,t);x,y,z=aim((p['x'],p['y']),180,m.b,A(.74,.03,.15+up(t)));return dict(p,rx=x,ry=y,rz=z+.44*0)
    m.air=air
    def post(im,t,s):
        def f(c):
            q=pj(s,(.73,.07,.09));u=(t-pu)/.24
            if q and 0<u<1:
                r=np.random.default_rng(3);k=520/q[1]*s.l/24
                for i in range(9):an=r.uniform(-2.9,-.2);d=V(math.cos(an),math.sin(an));c.drawPath(taper([q[0]+d*k*(.12+.4*u),q[0]+d*k*(.25+.5*u),q[0]+d*k*(.35+.62*u)],[1,6*(1-u)+1,1]),fillp('FFF2B0'))
        return vig(over(im,f),.5)
    return SeaCam('W_spike',[m],jolt(C((0,(1.9,1.35,.62),(.66,.05,.16),36,-5),(pu,(1.75,1.25,.55),(.68,.05,.18),40,-2),(T,(1.7,1.2,.62),(.68,.03,.36),37,2)),[(pu,.03)]),props=props,key=lambda t:((2.2,1.8,2.2),(.6,0,.1),24,9,(.66,.62,.56)),post=post,seed=359,hk=.5,rim=.2)
@shot
def dk(T):   # and the train comes apart
    sf=lambda t:S9+150+15*t;m=engine(sf,[(.7,D(ht=30,hp=-20,tw=20),2.4),(1.3,D(ht=-34),2.4)],372);a=rider_(sf,[(0,D(turn=150)),(.4,D(turn=20,lx=-.5,rx=.5,lz=.3,rz=.3,hz=-.2),2.6)],[(0,'worry'),(.4,'shock')],((0,'open','open'),),373);BR=lambda i:.20+.30*(4-i)
    def mk(i):
        u=max(0,t_[0]-BR(i));sd=(-1)**i;return rz(sd*46*min(1,u*1.3))@ry(sd*95*min(1.4,u*1.25))@rx(-22*min(1,u*2)),(sd*(3.2*u+3.*u*u),-9*u-4*u*u,2.4*math.sin(min(1,u*1.6)*math.pi)-5.2*u*u*(u>.2)),1
    t_=[0.]
    def props(t):t_[0]=t;return cars(sf(t),5,mk=mk)
    def post(im,t,s):
        L=[]
        for i in range(5):
            b=BR(i)+.62;q=TR(sf(b)-E0-CP*i)[0];sd=(-1)**i;[L.append(((q[0]+sd*(3.4+j*1.1),q[1]-7+3.*j,.05),b+.05*j,4.2)) for j in range(-1,3)]
        def f(c):
            r=np.random.default_rng(2)
            for i in range(60):   # rails and sleepers in the air
                u=t-.15-1.6*r.random()
                if 0<u<.9:
                    q=TR(sf(t)-12-26*r.random())[0];p=pj(s,q+A(r.uniform(-1,1)*(1+6*u),0,7*u-9*u*u+.6))
                    if p:k=640/p[1]*s.l/24;an=r.uniform(0,6.28)+u*9;d=V(math.cos(an),math.sin(an))*k;c.drawLine(*(p[0]-d),*(p[0]+d),strk('17112A',k*.42));c.drawLine(*(p[0]-d),*(p[0]+d),strk(['6A4656','C8CCE0'][i%2],k*.24))
        return vig(over(spray(im,s,L,t),f),.42)
    return SeaCam('W_owari',[m,a],jolt(rc(sf,(0,(-13,3.5,5.2),(0,-13,2.2),23,6),(T,(-11,9.,4.0),(0,-8.5,2.4),24,-6)),[(BR(i),.16) for i in range(5)]+[(BR(i)+.62,.12) for i in range(5)]),props=props,key=lambda t:(tuple(TR(sf(t))[0]+A(-9,4,11)),tuple(TR(sf(t))[0]+A(0,-8,2)),36,36,(.46,.44,.46)),post=post,seed=360,hk=1.4,rim=.32)
def flick(t,L):return 1. if not any(a<t<b for a,b in L) else .15
@shot
def dl(T):   # end of the line, kid
    sf=lambda t:S9+190+6*t;g=talk('train',5.92,7.24);m=Carry(lastman([(0,D(turn=-137,bend=20,hp=-6,lx=-.40,ly=-.50,lz=-.05,rx=.08,ry=-.62,rz=.36)),(1.1,D(hr=10,hp=2,ht=-8),1.),(2.0,D(hr=-4,hp=8),1.)],[(0,'calm')],374,((0,'claw','fist'),),KE,[(.55,g)],air=lambda p,t:dict(p,x=0,y=0,z=-.52+.05*math.sin(t*9)),lively=.6),sf)
    a=Carry(kid([(0,D(turn=84,ht=-14,lx=-.16,rx=.16,ly=-.38,ry=-.38,lz=.34,rz=.34,lap=30,rap=30,lay=.06,ray=-.04,hp=-12)),(1.0,D(hp=-6,hr=8,lz=.42,rz=.42),1.3),(2.0,D(hp=-16,hr=-6),1.3)],[(0,'worry'),(1.2,'sad'),(2.2,'cry' if 'cry' in FACES_ else 'sad')],((0,'open','open'),),seed=375,air=lambda p,t:dict(p,x=-1.07,y=1.15,z=.80+.05*math.sin(t*9)),wind=(0,-.6,0)),sf)
    # hold him by the shirt
    b0=m.a.air
    def air(p,t):p=b0(p,t);return p
    fl=[(.30,.36),(.44,.50),(1.62,1.72),(1.90,1.95),(2.26,2.5)]
    return SeaCam('W_owari',[m,a],rc(sf,(0,(2.5,3.9,1.75),(-.72,.86,1.80),28,-3),(T,(2.1,3.7,1.75),(-.76,.90,1.86),31,2)),props=None,key=lambda t:(tuple((lambda p,R:p+R@A(-.4,2.2,3.2))(*TR(sf(t)))),tuple((lambda p,R:p+R@A(-1.7,1.6,1.9))(*TR(sf(t)))),40,7,tuple(np.array((.95,.84,.52))*flick(t,fl))),post=lambda im,t,s:vig(lampface(im,s,m,KE,.75*flick(t,fl),1.6,.8),.5),seed=361,hk=.7,rim=.40)
@shot
def dm(T):   # go
    sf=lambda t:S9+206+4*t;g=talk('train',8.2,8.62);b=.40;m=Carry(lastman([(0,D(turn=10,bend=-16,hp=-10,lx=-.42,ly=-.3,lz=.0,rx=.36,ry=.10,rz=.62,tw=-30)),(b-.10,D(turn=-6,bend=44,hp=-16,rx=.10,ry=-1.05,rz=.62,tw=30,sq=1.05),4.6)],[(0,'calm')],376,((0,'claw','fist'),(b+.03,'claw','open')),KE,[(b-.10,g)],air=lambda p,t:dict(p,x=0,y=0,z=-.42),lively=.6),sf);m.a.K=[(q[0],dict(q[1],**({'turn':q[1]['turn']+180} if 'turn' in q[1] else {})),*q[2:]) for q in m.a.K]
    def air(p,t):
        if t<b:u=S01((t-b+.14)/.14);return dict(p,x=1.0-.9*u,y=-.6+2.6*u,z=2.0+.9*u)
        u=t-b;return dict(p,x=.1-1.2*u,y=2.+13*u,z=2.9+5.5*u-5*u*u)
    a=Carry(kid([(0,D(turn=170,lx=-.4,rx=.4,lz=.4,rz=.4)),(b,D(turn=0,bend=30,lx=-.30,rx=.34,ly=-.62,ry=-.66,lz=.62,rz=.66,lay=-.34,ray=-.2,lap=30,rap=20),4.)],[(0,'shock')],((0,'open','open'),),seed=377,air=air,wind=(0,1.2,0)),sf)
    return SeaCam('W_owari',[m,a],jolt(rc(sf,(0,(3.0,7.6,1.5),(.3,.6,2.5),24,4),(b,(2.8,8.4,1.6),(.1,1.6,3.1),23,0),(T,(2.4,19.,2.6),(-.8,9.5,4.0),22,-7)),[(b,.10)]),props=None,key=lambda t:(tuple((lambda p,R:p+R@A(3.,6,6))(*TR(sf(t)))),tuple((lambda p,R:p+R@A(0,1,2.2))(*TR(sf(t)))),34,16,(.52,.50,.50)),post=lambda im,t,s:vig(rush(lampface(im,s,m,KE,1.,3.),t,24,7,.5 if t>b-.05 else 0.),.42),seed=362,hk=1.,rim=.36)
@shot
def dn(T):   # no
    S1=S9+212;p0,R0=TR(S1);g=talk('inky4',8.62,9.68)
    m=Carry(lastman([(0,D(turn=180,bend=26,hp=-14,lx=-.5,rx=.16,ly=-.5,ry=-.75,lz=.0,rz=.42))],[(0,'calm')],378,((0,'claw','open'),),KE,air=lambda p,t:dict(p,x=0,y=0,z=-.45-.5*S01((t-.5)/1.3)),lively=.6),lambda t:S1)
    q=lambda t:p0+A(-1.2,6.5+8.5*t,5.0+2.6*t-3.0*t*t);a=kid([(0,D(turn=0,bend=34,hp=-20,lx=-.46,rx=.50,ly=-.70,ry=-.62,lz=.40,rz=.36,lay=.36,ray=.28,lap=-30,rap=-40)),(.55,D(lx=-.40,ly=-.60,rx=.16,ry=-.84,rz=.52),2.)],[(0,'shock'),(.35,'shout')],((0,'open','open'),),seed=379,air=lambda p,t:dict(p,x=q(t)[0],y=q(t)[1],z=q(t)[2],lean=8*math.sin(t*3)),wind=(0,1.4,.2),talk=[(.35,g)])
    return SeaCam('W_owari',[a,m],lambda t:(lambda w:(q(t)+A(2.75*math.sin(w)*(1+.05*t),-2.75*math.cos(w),.95+.75*S01((t-1.15)/.40)),q(t)+A(.0,-.35,.98),27+2*t,8-14*t/T))(math.radians(-22+178*S01((t-1.15)/.40))),props=lambda t:[newrail(S1+3.5-i,1,t) for i in range(8)],key=lambda t:(tuple(q(t)+A(2,3,4.5)),tuple(q(t)+A(0,-.4,1.)),30,12,(.50,.50,.56)),post=lambda im,t,s:vig(rush(lampface(im,s,m,KE,1.-.45*S01((t-1.2)/.5),1.5,.7),t,18,9,.35),.45),seed=363,hk=.8,rim=.40)
@shot
def do(T):   # his light goes out
    S1=S9+196;p0,R0=TR(S1);of=1.30;z=lambda t:.15-1.75*S01(t/of)**1.4
    m=sunk(Actor('crawler',[(0,D(turn=150,bend=10,hp=-24,lx=-.5,rx=.24,ly=-.3,ry=-.35,lz=.1,rz=1.05,hr=10)),(.6,D(hr=-6,hp=-34),1.)],[(0,'calm')],((0,'claw','open'),),seed=380,k=1.9,air=lambda p,t:dict(p,x=p0[0]+4.,y=p0[1],z=z(t)-.6),lively=.4),-.03)
    on=lambda t:(1.-.35*S01(t/of))*(0 if t>of else .25 if 1.02<t<1.08 or 1.18<t<1.22 else 1.)
    def post(im,t,s):
        o=on(t);q=pj(s,(p0[0]+4.,p0[1]-.3,.02))
        def f(c):
            for i in range(3):ringw(c,s,(p0[0]+4.,p0[1]),(t*.8+i*.33)%1*1.3,3.4,'C8D0E8',1.3)
        im=over(im,f)
        if q and o>0:
            S=skia.Surface(W//2,H//2);c=S.getCanvas();c.clear(skia.ColorBLACK);c.scale(W/3840,H/2160);k=1500/q[1]*s.l/24*(1-.30*S01(t/of));[c.drawPath(ell(*q[0],k*r,k*r*.34),skia.Paint(Color4f=skia.Color4f(1.,.86,.50,al*o),AntiAlias=True,BlendMode=skia.BlendMode.kPlus)) for r,al in((1.5,.10),(1.0,.18),(.62,.30),(.32,.45))];g=cv2.resize(S.makeImageSnapshot().toarray()[...,:3][...,::-1].astype(np.float32)/255,(W,H));im=im+g*(1.05-im*.5)
        dk=.62+.38*o;return vig(lampface(im,s,m,1.9,o*S01((.95-t)/.3),2.,1.)*dk,.6)
    return SeaCam('W_owari',[m],C((0,(p0[0]+.6,p0[1]-6.6,2.1),(p0[0]+4.,p0[1],.65),27,-3),(T,(p0[0]+1.4,p0[1]-5.4,2.5),(p0[0]+4.,p0[1],.05),30,1)),props=None,pre=lambda im,t,s:im*np.array([.60,.60,.68],np.float32),lights=lambda t:[(p0[0]+4,p0[1]-.6,.9,5.,'FFD27A')] if on(t)>.5 else [],post=post,seed=364,hk=.4,rim=.30)
@shot
def dp(T):   # you stop laughing
    p0=TR(S9+203)[0]+A(5,6,0);bb=lambda t:.05*math.sin(t*2.2);a=sunk(kid([(0,D(turn=20,hp=-6,lx=-.34,rx=.34,ly=-.34,ry=-.34,lz=.28,rz=.28,bend=6)),(.9,D(hp=2,ht=-16),1.),(1.9,D(hp=14,ht=0,hr=5,shr=.04),.8)],[(0,'shock'),(.8,'worry'),(1.5,'sad')],((0,'open','open'),),seed=381,air=lambda p,t:dict(p,x=p0[0],y=p0[1],z=-.92+bb(t)),lively=.7),-.02)
    def post(im,t,s):
        def f(c):
            for i in range(2):
                u=(t*.62+i*.5)%1
                if u>.30:ringw(c,s,(p0[0],p0[1]),u*1.1,2.3,'D8DCEC',1.1)
            r=np.random.default_rng(6)
            for i in range(9):   # what's left of a railway
                x,y=p0[0]+r.uniform(-7,7),p0[1]+r.uniform(2.5,16);q=pj(s,(x,y,.03+.03*math.sin(t*2+i)))
                if q:k=560/q[1]*s.l/24;an=r.uniform(-.25,.25);d=V(math.cos(an),math.sin(an)*.3)*k;c.drawLine(*(q[0]-d),*(q[0]+d),strk('17112A',k*.30));c.drawLine(*(q[0]-d),*(q[0]+d),strk('6A4C5E',k*.18))
        return vig(over(im,f),.55)*(1-.0*t)
    return SeaCam('W_owari',[a],C((0,(p0[0]+1.0,p0[1]-3.0,.72),(p0[0]-.05,p0[1],.52),31,4),(T,(p0[0]+.55,p0[1]-2.4,.62),(p0[0],p0[1],.58),36,0)),pre=lambda im,t,s:im*np.array([.78,.78,.84],np.float32),key=lambda t:(tuple(p0+A(-2.4,-2.6,3.2)),tuple(p0+A(0,0,.5)),26,9,(.40,.40,.46)),post=post,seed=365,hk=.4,rim=.38)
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
