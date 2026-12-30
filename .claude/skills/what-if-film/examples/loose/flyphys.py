"""Hanging from an umbrella, properly.  The umbrella chases a path on a spring and flaps to climb; the body underneath is a real
two-part pendulum (body, then legs), so every pull, drop and turn runs down through it: hand first, hips late, feet last."""
import numpy as np,math
A_=np.array
def cr(K):   # smooth path through (time, x, y, z), any spacing
    K=np.array(K,float);t=K[:,0];X=K[:,1:];m=np.gradient(X,t,axis=0)
    def f(u):
        if u<=t[0]:return X[0]+m[0]*(u-t[0])*0
        if u>=t[-1]:return X[-1]+m[-1]*(u-t[-1])
        i=int(np.searchsorted(t,u)-1);h=t[i+1]-t[i];s=(u-t[i])/h;return (2*s**3-3*s*s+1)*X[i]+(s**3-2*s*s+s)*h*m[i]+(3*s*s-2*s**3)*X[i+1]+(s**3-s*s)*h*m[i+1]
    return f
def turnto(a,b):   # the shortest turn taking direction a to b
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b
    if c<-.9999:return np.diag([1.,-1,-1])
    K=A_([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
class Fly:
    """Fly(actor,path,flaps).  Wraps the actor so that its raised right hand rides the grip; .umb(t) gives the umbrella's lean."""
    def __init__(s,a,path,flaps=(),t0=None,T=5.,g=30.,f=1.7,z=.55,kick=5.5,drag=1.5,k=None,legs=1.,yaw=None):
        s.a=a;s.path=path;s.fl=list(flaps);s.t0=t0;s.T=T;s.g=g;s.w=2*math.pi*f;s.z=z;s.kick=kick;s.drag=drag;s.k=k or a.k;s.legs=legs;s.S=None;s._at=a.at;a.at=s.at;s._air=a.air;a.air=s.air;s.now=None;s.yaw=yaw
    def sim(s,p0,hip=None):
        dt=1/240;a=s.t0 if s.t0 is not None else -.8;n=int((s.T+.4-a)/dt);k=s.k;L1,L2=1.18*k,.80*k;f=s.path;o=p0-f(a) if s.t0 is not None else 0.;g=f(a)+o;v=np.zeros(3) if s.t0 is not None else (f(a+.01)-f(a-.0))/.01
        b1=hip.copy() if hip is not None else g-A_([0,0,L1]);b2=b1-A_([0,0,L2]);q1,q2=b1-v*dt,b2-v*dt;ax=A_([0,0,1.]);R=[];ac=np.zeros(3)
        for i in range(n):
            t=a+i*dt;tg=f(t)+o;tv=(f(t+.004)-f(t-.004))/.008;F=s.w**2*(tg-g)+2*s.z*s.w*(tv-v)
            for u in s.fl:
                if 0<=t-u<.07:F=F+ax*s.kick/.07
            v=v+F*dt;g=g+v*dt;ac=ac+(F-ac)*min(1,dt*14);w_=ac*.42+A_([0,0,s.g]);w_/=np.linalg.norm(w_);ax=ax+(w_-ax)*min(1,dt*9);ax/=np.linalg.norm(ax)
            d=1-s.drag*dt;gr=A_([0,0,-s.g])*dt*dt;n1,n2=b1+(b1-q1)*d+gr,b2+(b2-q2)*(1-s.drag*2.2*dt)+gr;q1,q2=b1,b2;b1,b2=n1,n2
            for _ in range(5):
                e=b1-g;b1=g+e/np.linalg.norm(e)*L1;e=b2-b1;l=np.linalg.norm(e);c=e*(1-L2/l);b2=b2-c*.72;b1=b1+c*.28
                u_=b1-g;h_=b2-b1;cs=(u_@h_)/(np.linalg.norm(u_)*np.linalg.norm(h_))
                if cs<.45:b2=b2+u_/np.linalg.norm(u_)*L2*(.45-cs)*.3   # knees and hips only bend so far
            e=b1-g;b1=g+e/np.linalg.norm(e)*L1;R.append(np.r_[g,b1,b2,ax,v])
        s.S=np.array(R);s.a0=a;s.dt=dt
    def st(s,t):
        if s.S is None:s.sim(None)
        x=np.clip((t-s.a0)/s.dt,0,len(s.S)-1.001);i=int(x);r=s.S[i]+(s.S[i+1]-s.S[i])*(x-i);return r[:3],r[3:6],r[6:9],r[9:12]/np.linalg.norm(r[9:12]),r[12:15]
    def on(s,t):return s.t0 is None or t>=s.t0
    def air(s,p,t):
        if s._air:p=s._air(p,t)
        if not s.on(t):return p
        if s.S is None:
            if s.t0 is None:s.sim(None)
            else:h=np.asarray(s.a.B.at['hands']['r'][0],float);s.sim(h,A_([p['x'],p['y'],p['z']+.78*s.k]))
        g,b1,b2,ax,v=s.st(t);ty=math.radians((s.yaw(t) if s.yaw else p['turn']));u=g-b1;u=u/np.linalg.norm(u);c,q=math.cos(ty),math.sin(ty);Rz=A_([[c,-q,0],[q,c,0],[0,0,1]]);loc=Rz.T@(turnto(u,A_([0,0,1.]))@(b2-b1))/s.k;fx,fy=loc[0]*s.legs,loc[1]*s.legs;up=max(0,.80+loc[2]);w=6.283*2.1*t
        kx,ky=.13*math.sin(w),.13*math.sin(w+2.6);m=min(1.,math.hypot(fx,fy)/.5)
        return dict(p,turn=math.degrees(ty),x=g[0],y=g[1],z=g[2]-1.9*s.k,lax=-.12+fx*.92,rax=.12+fx*1.06,lay=fy*.9+kx,ray=fy*1.08+ky,laz=.03+up*.8+.05*math.sin(w+1),raz=.12+up*.95+.05*math.sin(w+3.4),lap=-34-fy*50,rap=-42-fy*50,lx=-.50-fx*.55+.05*math.sin(w*.8),ly=-.12-fy*.55,lz=.42-.30*m+.09*math.sin(w*.9+1),bend=p['bend']+fy*34,lean=p['lean']-fx*30,hr=p['hr']+fx*24,hp=p['hp']-fy*22)
    def at(s,t,dt=1/30):
        o=s._at(t,dt)
        if not s.on(t) or s.S is None:return o
        a=s.a;h=np.asarray(a.B.at['hands']['r'][0],float);g,b1,b2,ax,v=s.st(t);hip=A_([a.p['x'],a.p['y'],a.p['z']+.86*s.k]);R=turnto(h-hip,g-b1);W=lambda x:(x-h)@R.T+g;O=[]
        for q in o:q=dict(q,v=W(q['v']).astype(np.float32),n=(q['n']@R.T).astype(np.float32),lines=[(W(l),m@R.T,w) for l,m,w in q['lines']]);O.append(q)
        s.now=(g,ax,h,R);a.grip=g;return O
    def umb(s,t,turn=0.):   # turn, lean and pitch that point the umbrella along its own pull
        g,b1,b2,ax,v=s.st(t);r=math.radians(turn);c,q=math.cos(r),math.sin(r);x,y,z=c*ax[0]+q*ax[1],-q*ax[0]+c*ax[1],ax[2];return math.degrees(math.atan2(x,z)),-math.degrees(math.asin(max(-1,min(1,y)))),g
    def flap(s,t):   # it shuts, then snaps open: (openness, stretch)
        op,sq=1.08,1.05
        for u in s.fl:
            d=t-u
            if -.17<d<0:e=(d+.17)/.17;op=min(op,1.08-.50*math.sin(e*math.pi/2));sq=max(sq,1.05+.22*e)
            elif 0<=d<.6:op=max(op,1.0) if d>.05 else .58+(d/.05)*.62;op=op+.16*math.exp(-d*7)*math.cos(d*26);sq=1.05-.20*math.exp(-d*8)*math.cos(d*24)
        return op,sq
