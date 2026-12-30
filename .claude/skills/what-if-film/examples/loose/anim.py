"""Movement: every joint is a spring that chases its pose, so nothing starts or stops together."""
import math,numpy as np
from rig import P0,V,F0
# how fast (per second) and how bouncy each joint is: hips lead, chest follows, head and hands trail behind
SP={'hx':(3.6,.72),'hy':(4.2,.55),'lean':(3.2,.55),'bow':(2.8,.5),'sq':(5.5,.38),'nx':(2.7,.45),'ny':(3.0,.45),'nr':(2.5,.40),'yaw':(3.4,.7),'fy':(3.8,.7),'fp':(3.6,.65),'lhx':(3.4,.52),'lhy':(3.4,.50),'rhx':(3.5,.50),'rhy':(3.5,.52),'lha':(3.0,.48),'rha':(3.0,.48)}
class Spring:
    def __init__(s,p):s.x=dict(p);s.v={k:0. for k in p}
    def to(s,g,dt,k=1.):
        n=4;h=dt/n
        for q,x1 in g.items():
            f,z=SP.get(q,(5.,.8));f*=k;w=2*math.pi*f;x,v=s.x[q],s.v[q]
            for _ in range(n):a=w*w*(x1-x)-2*z*w*v;v+=a*h;x+=v*h
            s.x[q],s.v[q]=x,v
        return s.x
def noise(t,seed):   # slow smooth wandering, about -1..1
    return .5*math.sin(t*2.1+seed*1.7)+.3*math.sin(t*3.7+seed*4.1+1)+.2*math.sin(t*5.9+seed*2.3+2)
def life(p,t,seed=0,k=1.):   # nobody is ever a statue: breath, weight shift, small hand and head drift
    q=dict(p);b=math.sin(t*3.0+seed);q['hy']+=.012*b*k;q['sq']+=.010*b*k;q['rise']+=.05*b*k;q['hx']+=.030*noise(t*.8,seed)*k;q['lean']+=1.6*noise(t*.7,seed+3)*k;q['nr']+=2.6*noise(t*.8,seed+5)*k;q['ny']+=.012*noise(t,seed+6)*k
    for i,h in enumerate(('lhx','lhy','rhx','rhy')):q[h]+=.028*noise(t*1.1,seed+8+i)*k+(.030*noise(t*.8,seed)*k if h[2]=='x' else .012*b*k)
    q['lha']+=5*noise(t,seed+20)*k;q['rha']+=5*noise(t,seed+21)*k;return q
def keys(K,t):   # last pose asked for
    c=dict(P0);sp=1.
    for q in K:
        if q[0]<=t:c.update(q[1]);sp=q[2] if len(q)>2 else 1.
    return c,sp
def gait(p,ph,step=.62,lift=.26,run=0.,arm=.55,d=1):   # ph in steps pairs (1 = both feet); d = direction
    q=dict(p);tau=2*math.pi
    for n,o in(('l',0.),('r',.5)):
        u=(ph+o)%1;duty=.60-.24*run
        if u<duty:k=u/duty;x=step*(1-2*k);y=0;a=(-16*(1-k*5) if k<.2 else (30+20*run)*((k-.62)/.38) if k>.62 else 0)
        else:k=(u-duty)/(1-duty);x=step*(-1+2*(k*k*(3-2*k)));y=-(lift+.30*run)*math.sin(math.pi*min(1,k*1.05))**.9-.10*run*math.sin(math.pi*k);a=(50+25*run)*(1-k)**1.5-16*k
        q[n+'fx']=p['hx']+d*(x+.05)-0*(.05 if n=='l' else 0);q[n+'fy']=y;q[n+'fa']=a*d
    b=math.cos(tau*2*(ph-.07));q['hy']=p['hy']+(.055+.05*run)*b-(.10*run if 1 else 0)*max(0,-b)+.05;q['hx']=p['hx'];q['lean']=p['lean']+d*(5+15*run)+2*b;q['bow']=p['bow']+d*.25*run;s=math.sin(tau*ph+.35)
    q['sq']=1+.022*b*(1+run);q['nr']=p['nr']+d*(2+3*run)*math.sin(tau*2*ph+1.2);q['ny']=p['ny']-.025*b
    for n,g in(('l',-1),('r',1)):
        w=g*s*d;q[n+'hx']=p['hx']+d*(.10+.16*run+w*arm*(1+.25*run));q[n+'hy']=p['hy']+.06-(.30*run+.10)*abs(w)-.36*run-(.10*max(0,w));q[n+'e']=-d;q[n+'ha']=(90 if d>0 else 90)-d*w*50-d*(60*run)
    q['lk']=q['rk']=-1.*d;return q
class Chain:   # hair, coat tails, ears: hangs, whips and settles by itself
    def __init__(s,rest,g=2.2,stiff=(60,26),damp=.90):s.rest=np.asarray(rest,float);s.x=None;s.g=g;s.k=stiff;s.d=damp
    def step(s,root,R,dt,wind=(0,0)):
        T=np.asarray(root)+(s.rest@np.asarray(R).T)
        if s.x is None:s.x=T.copy();s.o=T.copy()
        n=len(T);m=6;h=dt/m;ks=np.linspace(s.k[0],s.k[1],n)[:,None]
        for j in range(m):
            v=(s.x-s.o)*s.d**(1/m) if 1 else 0;s.o=s.x.copy();s.x=s.x+v+(ks*ks*(T-s.x)*.10+np.array([wind[0],s.g+wind[1]]))*h*h;s.x[0]=T[0]
            for i in range(1,n):
                L=np.linalg.norm(s.rest[i]-s.rest[i-1]);d=s.x[i]-s.x[i-1];l=np.linalg.norm(d)+1e-9;s.x[i]=s.x[i-1]+d*(L*(1+.10*min(1.2,max(0,l/L-1)))/l)
        return s.x
def mix(a,b,u):return {k:a[k]+(b[k]-a[k])*u if k in a else b[k] for k in b}
class Actor:
    """who draws him, keys=[(t,pose,speed)], faces=[(t,name or dict)], hands=[(t,left,right)]"""
    def __init__(s,draw,K,Fc=(),G=((0,'relax','relax'),),seed=0,lively=1.,talk=(),walk=None,blink=2.6,air=None,sp=1.):
        s.draw=draw;s.K=K;s.F=Fc;s.G=G;s.seed=seed;s.lv=lively;s.talk=talk;s.walk=walk;s.bl=blink;s.sp=None;s.fc=None;s.t=None;s.st={};s.air=air;s.k=sp
    def at(s,t,dt=1/30):
        from rig import face,VIS
        if s.t is None:
            c,_=keys(s.K,0);s.sp=Spring(c);s.t=-.8
            while s.t<t-1e-6:s._go(dt)
        else:
            while s.t<t-1e-6:s._go(dt)
        return s.p,s.f,s.g
    def _go(s,dt):
        from rig import face,VIS
        s.t+=dt;t=s.t;c,k=keys(s.K,max(0,t));
        if s.walk:
            w=s.walk(max(0,t))
            if w:c=gait(c,**w)
        c=life(c,t,s.seed,s.lv);x=s.sp.to(c,dt,k*s.k);p=dict(x)
        if s.walk and s.walk(max(0,t)):
            for q in('lfx','lfy','lfa','rfx','rfy','rfa','lk','rk'):p[q]=c[q];s.sp.x[q]=c[q]
        if s.air:p=s.air(p,t)
        f=dict(F0)
        for q in s.F:
            if q[0]<=max(0,t):f=face(q[1]) if isinstance(q[1],str) else face(**q[1]);tf=q[0]
        f0=s.fc or dict(f);u=1-math.exp(-dt*26);s.fc={z:(f0[z]+(f[z]-f0[z])*u if z not in('arc','ring','teeth') else f[z]) for z in f};o=dict(s.fc)
        if f['eh']<0 or f0['eh']<0:o['eh']=f['eh']
        for a,fn in s.talk:
            v=fn(t-a)
            if v and v!='rest':o.update({z:VIS[v][z] for z in VIS[v]})
        b=(t+s.seed*.7)%s.bl
        if b<.10 and o['ring']<.5 and abs(o['arc'])<.5 and o['eh']>0:o['eh']=.10 if b>.03 else .45
        s.p,s.f=p,o;s.g=[q for q in s.G if q[0]<=max(0,t)][-1][1:]
