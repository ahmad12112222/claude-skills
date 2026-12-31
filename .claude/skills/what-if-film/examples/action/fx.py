"""Speed, weight and ink: a body that can turn any way in the air, cloth that streams, plumes, brush lines, impact frames."""
from keep import *
import chase as CH
nrm=lambda v:np.asarray(v,float)/(np.linalg.norm(v)+1e-9);S01=lambda u:(lambda v:v*v*(3-2*v))(min(1.,max(0.,u)));E3=lambda u:1-(1-min(1.,max(0.,u)))**3;I3=lambda u:min(1.,max(0.,u))**3
def aim(f,u=(0,0,1)):   # body frame: looks along f (its -y), head toward u
    f=nrm(f);y=-f;x=np.cross(y,np.asarray(u,float));x=nrm(x) if np.linalg.norm(x)>1e-3 else A(1,0,0);z=np.cross(x,y);return np.stack([x,y,z],1)
class PM:   # a mesh that is worked out afresh every frame, for the figure painter
    def __init__(s,n,f,cols,line=1.):s.v=np.zeros((n,3),np.float32);s.n=s.v+A(0,0,1).astype(np.float32);s.f=f;s._co=f;s.cols=cols;s.line=line;s.gloss=0.;s.st=.02;s.push=0.;s.face=None
class Scarf:   # n links of cloth, a flat tube, dragged by the air
    def __init__(s,L=1.7,w=.20,n=16,cols=('FF2B40','A30E3C'),off=0.,seed=0):
        s.n=n;s.l=L/(n-1);s.w=w;s.m=10;s.q=(n-1)*4+1;i=np.arange(s.q*(s.m+1)).reshape(s.q,s.m+1);q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);s.p=PM(s.q*(s.m+1),np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]).astype(np.int32),cols,1.);s.x=None;s.seed=seed;s.off=off;s.t=0
    def step(s,root,back,dt,wind=(0,0,0),k=1.):
        root=np.asarray(root,float)
        if s.x is None:s.x=root+np.outer(np.arange(s.n)*s.l*k,nrm(np.asarray(back,float)+A(0,0,-.35)));s.o=s.x.copy();s.r=root.copy()
        s.t+=dt;jump=np.linalg.norm(root-s.r)
        if jump>6:s.x+=root-s.r;s.o+=root-s.r
        r0=s.r;s.r=root.copy();N=4;h=dt/N
        for j in range(N):
            v=(s.x-s.o)/h;f=np.asarray(wind,float)-v;sp=np.linalg.norm(f,axis=1)[:,None];ph=s.t*24+np.arange(s.n)*.85+s.seed+j*.3;fl=np.stack([np.sin(ph*.9),np.cos(ph*.7+1),np.sin(ph+s.off)],-1)*np.minimum(30.,9.+sp*1.5)*(np.arange(s.n)/s.n)[:,None];a=f*6.5+fl+A(0,0,-9.)
            nx=s.x+(s.x-s.o)*.965+a*h*h;s.o=s.x;s.x=nx;s.x[0]=r0+(root-r0)*(j+1)/N
            for _ in range(7):
                d=s.x[1:]-s.x[:-1];L=np.linalg.norm(d,axis=1)[:,None]+1e-9;c=d*(1-s.l*k/L)*.5;s.x[1:]-=c;s.x[:-1]+=c;s.x[0]=root
            d=s.x[1:]-s.x[:-1]
            for i in range(1,s.n):q=s.x[i]-s.x[i-1];L=np.linalg.norm(q);s.x[i]=s.x[i-1]+q/L*min(L,s.l*k*1.04)
    def mesh(s,up,k=1.):
        P=W3.spl(s.x,4);N0=s.q;T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;u=np.asarray(up,float);B=u-T*(T@u)[:,None];L=np.linalg.norm(B,axis=1)[:,None];B=np.where(L>.12,B/(L+1e-9),0);
        for i in range(1,N0):
            if not B[i].any():B[i]=B[i-1]
        if not B[0].any():B[0]=nrm(np.cross(T[0],A(1,.1,0)))
        tw=np.sin(s.t*9+np.arange(N0)*.42+s.seed)*.55*(np.arange(N0)/N0);N_=np.cross(T,B);B2=B*np.cos(tw)[:,None]+N_*np.sin(tw)[:,None];N2=np.cross(T,B2);a=np.linspace(0,2*math.pi,s.m+1);f=np.arange(N0)/(N0-1);w=s.w*k*.5*(.72+.5*f)*np.where(f>.97,.86,1.);th=.016*k;ca,sa=np.cos(a),np.sin(a);V_=P[:,None]+B2[:,None]*(ca[None]*w[:,None])[...,None]+N2[:,None]*(sa*th)[None,:,None];n=B2[:,None]*(ca*th)[None,:,None]+N2[:,None]*(sa[None]*w[:,None])[...,None];n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
        return dict(v=V_.reshape(-1,3).astype(np.float32),n=n.reshape(-1,3).astype(np.float32),part=s.p,lines=[],k=k)
_wrap={}
def wrap_(c,R,k=1.):   # two turns round the neck
    out=[]
    for j,(z,r,q) in enumerate(((.0,.112,.044),(.052,.098,.038))):
        key=j
        if key not in _wrap:
            a=np.linspace(0,2*math.pi,25);b=np.linspace(0,2*math.pi,11);A_,B_=np.meshgrid(a,b,indexing='ij');x=np.cos(A_)*(r+q*np.cos(B_));y=np.sin(A_)*(r+q*np.cos(B_));zz=q*1.15*np.sin(B_)+z+.018*np.sin(A_*2+j);n=np.stack([np.cos(A_)*np.cos(B_),np.sin(A_)*np.cos(B_),np.sin(B_)],-1);i=np.arange(A_.size).reshape(A_.shape);f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4);p=PM(A_.size,np.concatenate([f[:,[0,1,2]],f[:,[0,2,3]]]).astype(np.int32),('FF2B40','A30E3C'),1.);_wrap[key]=(np.stack([x,y,zz],-1).reshape(-1,3),n.reshape(-1,3),p)
        v,n,p=_wrap[key];out.append(dict(v=(v*k@R.T+c).astype(np.float32),n=(n@R.T).astype(np.float32),part=p,lines=[],k=k))
    return out
from pose3 import P3
P0_={k:v for k,v in P3.items() if k not in('x','y','z','turn')}
class Free:
    """Inky, anywhere, any way up.  go(t) -> (point of his hips, body frame R[, stretch direction, amount])"""
    def __init__(s,K,F,go,G_=((0,'fist','fist'),),seed=0,k=1.02,scarf=True,walk=None,lively=.4,sp=1.6,wind=(0,0,0),**o):
        s.a=kid([(q[0],dict(P0_,**q[1]),*q[2:]) for q in K],list(F),G_,seed=seed,k=k,lively=lively,walk=walk,sp=sp,**o);s.go=go;s.k=k;s.sc=[Scarf(1.75*k,.21,off=0.,seed=seed),Scarf(1.35*k,.19,off=1.6,seed=seed+3)] if scarf is True else [];s.wr=bool(scarf);s.j=None;s.fig=None;s.wf=wind if callable(wind) else None;s.w=np.zeros(3) if callable(wind) else np.array(wind,float);s.P=[];s.piv=A(0,0,.93*k)
    def one(s,t):
        if s.wf:s.w=np.array(s.wf(t),float)
        z=s.go(t);p,R=np.asarray(z[0],float),np.asarray(z[1],float);v=(p-s.p)*30 if s.j is not None else (np.asarray(s.go(t+1/30)[0],float)-p)*30;v=v if np.linalg.norm(v)<160 else v*0;s.p=p;s.v=v;lw=R.T@(s.w-v)*.045;L=np.linalg.norm(lw);s.a.wind=tuple(lw*min(1,1.5/(L+1e-9)));f=s.a.at(t);M=R
        if len(z)>2 and z[3]!=1:d=nrm(z[2]);M=(np.eye(3)*z[3]**-.35+(z[3]-z[3]**-.35)*np.outer(d,d))@R
        W_=lambda x:(x-s.piv)@M.T+p;out=[]
        for q in f:q=dict(q);q['v']=W_(q['v']).astype(np.float32);q['n']=(q['n']@R.T).astype(np.float32);q['lines']=[(W_(l),n@R.T,w) for l,n,w in q['lines']];out.append(q)
        h=s.a.B.at;s.neck=W_(np.asarray(h['neck'],float));s.head=W_(np.asarray(h['head'][1],float)+np.asarray(h['head'][0])@A(0,0,.23*s.k));s.hand={n:W_(np.asarray(h['hands'][n][0],float)) for n in'lr'};s.R=R;s.P.append((t,p))
        if s.wr:
            Rn=R@np.asarray(h['head'][0]);out+=wrap_(s.neck+R@A(0,0,.015)*s.k,R,s.k)
            for i,c in enumerate(s.sc):c.step(s.neck+R@A(.05-.10*i,.12,.02)*s.k,R@A(0,1,.1),1/30,s.w,1.);out.append(c.mesh(R@A(0,0,1)+R@A(1,0,0)*.35,s.k))
        return out
    def at(s,t):
        j=int(round(t*30))
        if s.j is None:
            i0=-14;s.p=np.asarray(s.go(i0/30)[0],float)
        else:i0=s.j+1
        for i in range(i0,j+1):s.fig=s.one(i/30);s.j=i
        return s.fig
class Plume:   # water or dust thrown as long bright splinters
    def __init__(s,p,n=60,t0=0.,sp=16.,d=(0,0,1),cone=.7,size=1.,L=3.,line=(0,0,0),cols=(('F4FFFA',0.),('A6F2DE',0.),('4FC9C0',0.)),life=.9,seed=0,g=GRAV,run=0.):
        r=np.random.default_rng(seed);s.t0=t0+run*r.random(n) if run else np.full(n,float(t0));f=r.random(n) if run==0 else (s.t0-t0)/run;s.p=np.array(p,float)+np.outer(f,line)+r.normal(size=(n,3))*size*.35*A(1,1,.2);v=np.array(nrm(d))+r.normal(size=(n,3))*cone*A(1,1,.55);v/=np.linalg.norm(v,axis=1)[:,None];v[:,2]=np.abs(v[:,2])+.05;s.v=v*(sp*r.uniform(.35,1.25,n))[:,None];s.L=L*r.uniform(.4,1.3,n);s.w=size*r.uniform(.12,.42,n);s.life=life*r.uniform(.6,1.2,n);s.g=g;b=Blk()
        c=np.array([(-1,-1,-.5),(1,-1,-.5),(1,1,-.5),(-1,1,-.5),(-.05,-.05,.5),(.05,-.05,.5),(.05,.05,.5),(-.05,.05,.5)],float);[b.add([c],cols[int(i)]) for i in r.choice(len(cols),n,p=np.array([.55,.3,.15][:len(cols)])/sum([.55,.3,.15][:len(cols)]))];s.b=b.done();s.n=n
    def mesh(s,t):
        u=np.maximum(0,t-s.t0);on=(t>s.t0)&(u<s.life);d=(1-np.exp(-u*1.6))/1.6;P=s.p+s.v*d[:,None];P[:,2]-=.5*s.g*u*u*.7;V_=s.v*np.exp(-u*1.6)[:,None];V_[:,2]-=s.g*u*.7;z=V_/(np.linalg.norm(V_,axis=1)[:,None]+1e-6);x=np.cross(z,A(.3,.9,.1));x/=np.linalg.norm(x,axis=1)[:,None]+1e-6;y=np.cross(z,x);f=np.clip(u/.07,0,1)*np.clip((s.life-u)/(s.life*.6),0,1);R=np.stack([x*(s.w*f)[:,None],y*(s.w*f)[:,None],z*(s.L*(.35+.65*f)*np.clip(np.linalg.norm(V_,axis=1)/12,.25,1.3))[:,None]],-1);Q=np.einsum('nij,nkj->nki',R,s.b.P-s.b.C[:,None]*0);on&=(f>.02);out=[]
        for i,c in enumerate(s.b.K):
            m=(s.b.ci==i)&on
            if m.any():out.append((c,quads_(Q[m]+P[m][:,None],np.full(m.sum(),55.+i))))
        return out
def chips(p,n,t0,sp,seed=0,size=.5,cols=(CRM_,CR2,PLM),d=(0,0,1),cone=.8,spin=12.,away=False):   # broken stone
    r=np.random.default_rng(seed);b=Blk()
    for i in range(n):
        h=size*r.uniform(.25,1.2,3);q=np.array([(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)],float)*h*r.uniform(.6,1.15,(8,3));b.add([q+np.array(p)+r.normal(size=3)*size*.8],cols[int(r.integers(len(cols)))])
    b.done();v=np.array(nrm(d))+r.normal(size=(n,3))*cone;v*=(sp*r.uniform(.3,1.3,n)/np.linalg.norm(v,axis=1))[:,None];v[:,1]=np.abs(v[:,1]) if away else v[:,1];ax=r.normal(size=(n,3));w=r.normal(size=n)*spin
    def f(t):
        u=t-t0
        if u<0:return []
        dr=(1-math.exp(-u*.9))/.9;T=b.C+v*dr;T[:,2]-=.5*GRAV*u*u;return b.mesh(rodr(ax,w*u),T,T[:,2]>-2)
    return f
def path3(K,k=.5):   # smooth way through (t,x,y,z)
    T=np.array([q[0] for q in K],float);X=np.array([q[1:] for q in K],float);m=np.gradient(X,T,axis=0) if len(K)>2 else np.repeat((X[1:]-X[:1])/(T[1]-T[0]),2,0)
    def f(t):
        if t<=T[0]:return X[0]+m[0]*(t-T[0])
        if t>=T[-1]:return X[-1]+m[-1]*(t-T[-1])
        i=int(np.searchsorted(T,t,'right'))-1;h=T[i+1]-T[i];u=(t-T[i])/h;return (2*u**3-3*u*u+1)*X[i]+(u**3-2*u*u+u)*h*m[i]+(-2*u**3+3*u*u)*X[i+1]+(u**3-u*u)*h*m[i+1]
    return f
def quake(cam,L,drift=0.):   # L: (moment, size in fractions of the picture, fade)
    def f(t):
        e,g,l,r=cam(t);e,g=np.array(e,float),np.array(g,float);D_=np.linalg.norm(g-e);k=drift+sum(a*math.exp(-(t-b)*(q if q else 7.)) for b,a,q in L if t>=b)
        if k>0:n=lambda f_,i:math.sin(t*f_*6.283+i*2.1)+.6*math.sin(t*f_*10.7+i*4.7);a=k*D_*18/l;g=g+np.array([n(9.3,1),n(8.1,2),n(10.7,3)])*a*.5;e=e+np.array([n(8.7,4),n(9.9,5),n(11.3,6)])*a*.18;r=r+n(8.9,7)*k*22
        return e,g,l,r
    return f
P2=lambda s,p:(lambda q:None if q is None else (V(*q[0]),q[1]))(CH.pj(s,np.asarray(p,float)))
INKB,CREAM='120C22','FFFBEA'
def brush(c,a,b,w,cl,r,al=1.):   # one stroke of a loaded brush: a body and a few split hairs
    d=b-a;L=np.linalg.norm(d)
    if L<2:return
    n=V(-d[1],d[0])/L;m=(a+b)/2+n*r.normal()*w*.4;c.drawPath(taper([a,a+d*.25+n*w*.05,m,a+d*.8,b],[.4,w*.55,w,w*.9,.4]),fillp(cl,al))
    for _ in range(2):o=n*w*r.uniform(-1.5,1.5);k=r.uniform(.12,.45);c.drawPath(taper([a+d*k+o,a+d*(k+.35)+o,b+o],[.3,w*.16,.3]),fillp(cl,al))
def zoom(im,s,t,q,k=1.,n=54,r0=430,seed=0,dark=.68,spread=6.283,a0=0.,w=1.):   # everything rushes out of (or into) one point.  re-inked every second frame
    if k<=0:return im
    q=V(*q);r=np.random.default_rng(seed*977+int(t*30)//2)
    def f(c):
        for i in range(int(n*min(1.4,k))):
            a=a0+spread*(i+r.uniform(-.45,.45))/max(1,int(n*min(1.4,k)));u=V(math.cos(a),math.sin(a));z=r0*r.uniform(.85,2.1);brush(c,q+u*z,q+u*(z+r.uniform(1100,1900)),w*r.uniform(3,22)*(.6+.4*k),INKB if r.random()<dark else CREAM,r)
    return over(im,f)
def dash(im,s,t,d,k=1.,n=40,seed=0,dark=.6,keep=None,w=1.):   # wind along one direction across the picture; keep=(x,y,r) stays clear
    r=np.random.default_rng(seed*733+int(t*30)//2);d=nrm(np.array(d,float));m=V(-d[1],d[0])
    def f(c):
        for i in range(int(n*k)):
            p=V(r.uniform(-300,2220),r.uniform(-60,1140))
            if keep and np.linalg.norm(p-V(*keep[:2]))<keep[2]:continue
            L=r.uniform(260,1100);sw=w*r.uniform(1.2,8.5);c.drawPath(taper([p-d*L/2,p-d*L*.1+m*sw*.2,p+d*L*.25,p+d*L/2],[.3,sw*.8,sw,.3]),fillp(INKB if r.random()<dark else CREAM,.96))
    return over(im,f)
def trail(im,s,P,t,life=.30,w=.20,cl=INKB,edge='FF2B40',seed=0):   # ink left in the air behind him
    Q=[(a,p) for a,p in P if t-life<=a<=t+1e-6]
    if len(Q)<3:return im
    L=[];Wd=[]
    for a,p in Q:
        z=P2(s,p)
        if z is None or z[1]<.6:continue
        L.append(z[0]);u=(t-a)/life;Wd.append(max(.5,w*s.l/36*1920/z[1]*(1-u)**.8*.5))
    if len(L)<3:return im
    L=np.array(L);r=np.random.default_rng(seed+int(t*30)//2);g=np.gradient(L,axis=0);g/=np.linalg.norm(g,axis=1)[:,None]+1e-6;n=np.stack([-g[:,1],g[:,0]],-1)
    def f(c):
        c.drawPath(taper(list(L),[q*1.35 for q in Wd]),fillp(edge));c.drawPath(taper(list(L),Wd),fillp(cl))
        for _ in range(5):i=int(r.integers(0,max(1,len(L)-3)));o=r.uniform(-1.6,1.6)*Wd[i];j=min(len(L)-1,i+int(r.integers(3,9)));K_=[L[z]+n[z]*o for z in range(i,j+1)];c.drawPath(taper(K_,[max(.6,Wd[i]*.10)]*len(K_)),fillp(cl))
        for _ in range(16):i=int(r.integers(0,len(L)));p=L[i]+n[i]*r.normal()*Wd[i]*1.9;c.drawCircle(*p,max(1.,Wd[i]*r.uniform(.05,.24)),fillp(cl if r.random()<.75 else edge))
    return over(im,f)
def ringf(c,s,o,R,w,ax=(0,0,1),cl=CREAM,al=1.,n=72,brk=0.,seed=0):   # a hoop of force in space, broken like a brush mark
    a=nrm(ax);x=nrm(np.cross(a,A(.31,.9,.12)));y=np.cross(a,x);r=np.random.default_rng(seed);L=[]
    for i in range(n+1):
        z=P2(s,np.asarray(o,float)+(x*math.cos(i/n*6.283)+y*math.sin(i/n*6.283))*R);ok=z is not None and z[1]>.5 and abs(z[0][0])<9000 and abs(z[0][1])<9000 and r.random()>brk
        if ok:L.append((z[0],min(34.,max(.6,w*s.l/36*1920/z[1]))))
        if (not ok or i==n) and len(L)>2:c.drawPath(taper([q for q,_ in L],[g*(.35+.65*math.sin(math.pi*(j+.5)/len(L))) for j,(_,g) in enumerate(L)]),fillp(cl,al));L=[]
        elif not ok:L=[]
def impact(im,s,q,u,seed=0,inv=False,red=None,n=70,subj=None):   # a drawing, not a filter: u = 0,1,2 frames after the blow
    q=V(*q);r=np.random.default_rng(seed+u*31);g=cv2.GaussianBlur(im.mean(-1).astype(np.float32),(0,0),1.1*SC);e=np.abs(cv2.Laplacian(g,cv2.CV_32F,ksize=3));e=(cv2.dilate((e>.05).astype(np.float32),np.ones((max(1,int(2*SC)),)*2))>.5);m=(s.a[...,0]>.5) if subj is None else subj;wh=(u%2==0)!=inv
    bg=np.ones((H,W,3),np.float32) if wh else np.zeros((H,W,3),np.float32)+np.array([.05,.03,.12],np.float32);line=INKB if wh else 'FFFFFF'
    def rays(c):
        for i in range(n):
            a=6.283*(i+r.uniform(-.5,.5))/n;d=V(math.cos(a),math.sin(a));z=r.uniform(120,620);brush(c,q+d*z,q+d*(z+2400),r.uniform(6,64),line,r)
        if red:
            for i in range(12):a=r.uniform(0,6.283);d=V(math.cos(a),math.sin(a));z=r.uniform(60,300);brush(c,q+d*z,q+d*(z+r.uniform(400,1500)),r.uniform(6,26),red,r)
    o=over(bg,rays);fg,ln=(np.array([.05,.03,.12]),1.) if wh else (np.array([1.,1.,1.]),0.);hl=g>.62
    o=np.where(m[...,None],np.where((e if wh else e)[...,None],ln*np.ones(3) if wh else np.array([.05,.03,.12]),fg),o);ed=cv2.dilate(m.astype(np.float32),np.ones((max(1,int(7*SC)),)*2))-m;o=o*(1-ed[...,None])+(1. if wh else 0.05)*ed[...,None]
    def core(c):
        k=[90,150,60][min(u,2)]
        L=[]
        for i in range(26):a=6.283*i/26;d=V(math.cos(a),math.sin(a));L.append(q+d*k*(r.uniform(1.3,3.4) if i%2 else .55))
        pt=skia.Path();pt.moveTo(*L[0]);[pt.lineTo(*z) for z in L[1:]];pt.close();c.drawPath(pt,fillp('FFFFFF' if not wh else INKB));k2=skia.Path();L=[q+(z-q)*.55 for z in L];k2.moveTo(*L[0]);[k2.lineTo(*z) for z in L[1:]];k2.close();c.drawPath(k2,fillp(red or ('FFFFFF' if wh else INKB)))
    return over(o.astype(np.float32),core)
def flare(im,s,p,k=1.,cl=(1.,.22,.28),r=1.,rays=6,seed=0):   # light spilling from an eye or a crack
    z=P2(s,p)
    if z is None:return im
    q,d=z;R=r*s.l/36*1920/d;S=skia.Surface(W//2,H//2);c=S.getCanvas();c.clear(skia.ColorBLACK);c.scale(W/3840,H/2160)
    for m,al in((3.4,.16),(1.7,.28),(.8,.5)):c.drawCircle(*q,R*m,skia.Paint(Color4f=skia.Color4f(*cl,al*k),AntiAlias=True,BlendMode=skia.BlendMode.kPlus,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,max(1.,R*m*.42))))
    for i in range(rays):
        a=math.pi*i/rays+.2+seed;u=V(math.cos(a),math.sin(a)*.5)*R*(5.5 if i%3==0 else 2.6);c.drawPath(taper([q-u,q,q+u],[.2,R*.16,.2]),skia.Paint(Color4f=skia.Color4f(1.,.8,.75,.8*k),AntiAlias=True,BlendMode=skia.BlendMode.kPlus))
    g=cv2.resize(S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3],(W,H)).astype(np.float32)/255;return 1-(1-np.clip(im,0,1))*(1-np.clip(g,0,1))
def near_(im,t,L,seed=0):   # lumps that pass right by the lens: dark smears along their own flight.  L: (t0, x0,y0, vx,vy, size)
    return im   # they only ever hid the good part
    def f(c):
        for i,(t0,x,y,vx,vy,z) in enumerate(L):
            u=t-t0
            if not 0<=u<.5:continue
            v=V(vx,vy);d=v/np.linalg.norm(v);p=V(x,y)+v*u;P_=fillp('1C1436',.92);P_.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9));c.drawPath(taper([p-d*z*2.6,p-d*z*.9,p+d*z*.6,p+d*z*1.3],[1,z*.75,z*1.15,z*.3]),P_)
    return over(im,f)
def look_(im,k=1.):   # last pass: a little more punch, and a soft dark edge
    g=im.mean(-1,keepdims=True);im=np.clip(g+(im-g)*1.08,0,1);im=np.clip((im-.5)*1.05+.51,0,1);yy,xx=np.mgrid[:H,:W];d=np.hypot((xx-W/2)/(W*.62),(yy-H/2)/(H*.68));return im*(1-.24*k*np.clip(d-.62,0,1))[...,None]
# ---- poses.  numbers are the usual hand and foot targets
RUN=D(bend=16,hp=-12,shr=.02)
def sprint(sp=4.6,ph=0.,step=.52):return lambda t:D(ph=ph+t*sp,step=step,run=1.)
TUCK=D(lx=-.42,ly=.10,lz=.36,rx=.46,ry=-.18,rz=.42,lax=-.12,lay=-.18,laz=.52,rax=.13,ray=.16,raz=.40,lap=-24,rap=-46,bend=24,hp=-14)
DIVE=D(lx=-.30,ly=.34,lz=.02,rx=.30,ry=.38,rz=.06,lax=-.09,lay=.14,laz=.10,rax=.10,ray=.30,raz=.24,lap=-60,rap=-64,bend=6,hp=-26)
PUSH=D(lx=-.46,ly=.24,lz=.30,rx=.44,ry=.22,rz=.36,lax=-.10,lay=.02,laz=-.06,rax=.13,ray=-.22,raz=.50,lap=-52,rap=-10,bend=8,hp=-18)
LANDC=D(hz=-.40,bend=34,hp=-24,lx=-.34,ly=-.34,lz=-.40,rx=.52,ry=.30,rz=.34,lax=-.22,lay=-.20,rax=.24,ray=.30,rap=-34,shr=.02)
WIDE=D(lx=-.66,ly=.02,lz=.46,rx=.66,ry=.02,rz=.46,lax=-.32,lay=.0,laz=.10,rax=.34,ray=-.06,raz=.16,bend=-10,hp=-6,lap=-20,rap=-20)
COIL=D(lx=-.16,ly=-.56,lz=.44,rx=.42,ry=.46,rz=.34,tw=-46,bend=6,hp=-8,lax=-.16,lay=-.26,laz=.42,rax=.16,ray=.34,raz=.22,lap=-14,rap=-60,hturn=-14)
HIT=D(lx=-.44,ly=.40,lz=.18,rx=.03,ry=-.74,rz=.46,tw=42,bend=16,hp=-16,lax=-.14,lay=.34,laz=.12,rax=.16,ray=-.24,raz=.34,lap=-60,rap=-10,hturn=16,shr=.03)
CALM_=D(lx=-.17,ly=.03,lz=.0,rx=.17,ry=.03,rz=.0,shr=.0)
