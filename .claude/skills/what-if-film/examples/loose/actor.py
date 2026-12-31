"""One performer: poses melt through springs, the face is repainted every frame, the hair drop swings."""
from cast3 import *;from pose3 import *;from people import hface,HV
from rig import face,VIS,F0
import math
# speed and bounce of each joint: hips first, then chest, then arms, head and hands trail
SP=dict(hx=(3.4,.70),hy=(3.4,.7),hz=(4.4,.52),lean=(3.2,.52),bend=(3.2,.55),tw=(3.4,.55),hr=(2.7,.45),hp=(3.0,.50),ht=(3.6,.62),sq=(5.6,.36),turn=(3.2,.75),hturn=(3.2,.7),shr=(4.,.5),lt=(3.4,.5),lf=(3.4,.4),rt=(3.4,.5),rf=(3.4,.4));[SP.update({n+a:(3.7,.54)}) for n in'lr' for a in'xyze'];[SP.update({n+a:(5.,.85)}) for n in'lr' for a in('ax','ay','az','ap','aw')]
def noise(t,s):return .5*math.sin(t*2.1+s*1.7)+.3*math.sin(t*3.7+s*4.1+1)+.2*math.sin(t*5.9+s*2.3+2)
_C={}
def get(name,**o):
    k=(name,tuple(o.items()))
    if k not in _C:_C[k]=build(name,**o)
    return _C[k]
def gait(q,ph,step=.34,run=0.):
    tau=2*math.pi;q=dict(q)
    for n,o,sx in(('l',0.,-1),('r',.5,1)):
        u=(ph+o)%1;du=.60-.24*run
        if u<du:k=u/du;y=-step*(1-2*k);z=0;a=(18*(1-k*5) if k<.2 else -(34+20*run)*((k-.62)/.38) if k>.62 else 0)
        else:k=(u-du)/(1-du);y=-step*(-1+2*(k*k*(3-2*k)));z=(.10+.20*run)*math.sin(math.pi*k)**.9;a=-(52+25*run)*(1-k)**1.5+18*k
        q[n+'ay']=y;q[n+'az']=z+(.05*run if u>=du else 0);q[n+'ap']=a;q[n+'ax']=sx*.085
        w=math.sin(tau*(ph+o)+.35);q[n+'y']=-.05-.12*run+w*(.24+.08*run);q[n+'z']=.02+.13*run+abs(w)*.06+(.12-.02*run)*max(0,-w);q[n+'x']=sx*(.30-.05*run);q[n+'e']=-.38*run
    b=math.cos(tau*2*(ph-.07));q['hz']=q.get('hz',0)+(.028+.03*run)*b-.02;q['bend']=q.get('bend',0)+5+13*run;q['tw']=q.get('tw',0)+11*math.sin(tau*ph+.3);q['hturn']=q.get('hturn',0)-7*math.sin(tau*ph+.3);q['lean']=q.get('lean',0)+2.5*math.sin(tau*ph);q['hr']=q.get('hr',0)+3*math.sin(tau*2*ph+1);q['sq']=1+.016*b*(1+run);return q
class Drop:   # the ink hair: a chain hung over the head, heavy at the end
    R=np.array([(0,0,0),(-.010,0,.070),(-.042,0,.128),(-.100,0,.158),(-.158,0,.142),(-.190,0,.092),(-.196,0,.040)],np.float32)
    def __init__(s,b):s.x=None;s.b=b
    def step(s,root,F,dt,k=1.,wind=(0,0,0)):   # bends as one clean curve, the tip last
        r=root/k;up=F@A(0,0,1)
        if s.x is None:s.x=r.copy();s.v=r*0;s.th=np.zeros(3);s.w=np.zeros(3);s.t2=np.zeros(3)
        v=(r-s.x)/dt+up*0;ac=np.clip((v-s.v)/dt,-60,60);s.x=r.copy();s.v=v;ups=getattr(s,'up',up);du=np.clip((up-ups)/dt,-9,9);s.up=up.copy();W=2*math.pi*2.5;h=dt/4
        for _ in range(4):a=-W*W*s.th-2*.26*W*s.w-ac*.95-du*9+np.array(wind)*W*W*.05;s.w=s.w+a*h;s.th=s.th+s.w*h
        L=np.linalg.norm(s.th);th=s.th*(math.tanh(L/1.15)*1.15/(L+1e-9));s.t2=s.t2+(th-s.t2)*min(1,dt*13);P=[root.copy()];n=len(s.R)
        for i in range(1,n):
            d=F@((s.R[i]-s.R[i-1])*1.02);u=i/(n-1);b=th*(1-u)*u*1.3+s.t2*u*u*1.35+th*.25*u;m=np.linalg.norm(b)
            if m>1e-5:ax=np.cross(up,b);q=np.linalg.norm(ax);d=d if q<1e-6 else (lambda e,c_,s_:d*c_+np.cross(e,d)*s_+e*(e@d)*(1-c_))(ax/q,math.cos(m),math.sin(m))
            P.append(P[-1]+d*k)
        return np.array(P)
_dr=None
def droppart(line=1.1):
    global _dr
    if _dr is None:
        L=.62;f=lambda p:U(.012,cone(p,(0,0,0),(.50,0,0),.026,.0105),cone(p,(.46,0,0),(.52,0,0),.010,.013),elp(p,(.555,0,0),(.052,.0385,.0385)));_dr=Part(f,(-.04,-.055,-.055),(.63,.055,.055),.0062,['x'],('332C4C','140F22'),line,gloss=0.)
    return _dr
class Actor:
    def __init__(s,who,K,F=(),G=((0,'relax','relax'),),talk=(),seed=0,walk=None,air=None,lively=1.,sp=1.,k=1.,look=None,wind=(0,0,0),dirt=None,**o):
        s.b=get(who,**o);s.B=Body(s.b);s.K=K;s.F=F;s.G=G;s.talk=talk;s.seed=seed;s.walk=walk;s.air=air;s.lv=lively;s.sp=sp;s.k=k;s.ink=who=='inky';s.t=None;s.wind=wind;s.sw=[0,0,0,0];s.lp=None;s.fc=None;s.dr=Drop(s.b);s.ch={}
        if s.b['body'][-1].face or any(p.face for p in s.b['body']):
            for p in s.b['body']:
                if p.face in('crane','quill'):s.ch[p.face]=chest(p.face,s.b['H'],0)
                elif p.face and p.face!='inky':s.ch[p.face]=chestpaint(p.face,s.b['H'],s.b.get('cq',{}))
    def key(s,t):
        c={};sp=1.
        for q in s.K:
            if q[0]<=t:c.update(q[1]);sp=q[2] if len(q)>2 else 1.
        return dict(P3,**c),sp
    def _go(s,dt):
        s.t+=dt;t=max(0,s.t);c,sp=s.key(t);sp*=s.sp;w=s.walk(t) if s.walk else None
        if w:c=gait(c,**w)
        n=lambda i,f=1.:noise(s.t*f,s.seed+i)*s.lv;br=math.sin(s.t*3.1+s.seed)*s.lv;c['hz']+=.004*br;c['sq']+=.006*br;c['shr']+=.004*br;c['hx']+=.016*n(0,.8);c['lean']+=1.8*n(3,.8);c['bend']+=1.2*n(4,.7);c['tw']+=3.0*n(5,.8);c['hr']+=3.2*n(6);c['ht']+=4.0*n(7,.8);c['hp']+=2.4*n(8)
        for i,h in enumerate(('lx','ly','lz','rx','ry','rz')):c[h]+=.016*n(9+i,1.1)
        c['lt']+=7*n(20);c['rt']+=7*n(21);c['lf']+=6*n(22);c['rf']+=6*n(23)
        if s.t0:s.x=dict(c);s.v={k:0. for k in c};s.t0=False
        for q,x1 in c.items():
            if q in('x','y','z') or (w and q[1:] in('ax','ay','az','ap','aw')):s.x[q]=x1;continue
            f,z=SP.get(q,(4.,.8));W=2*math.pi*f*sp;x,v=s.x[q],s.v[q];n_=max(5,int(W*dt*2.4)+1);h=dt/n_   # quick springs need finer steps or they burst
            for _ in range(n_):v+=(W*W*(x1-x)-2*z*W*v)*h;x+=v*h
            s.x[q],s.v[q]=x,v
        p=dict(s.x)
        if s.air:p=s.air(p,t)
        s.p=p
        vx=np.array([p['x']+p['hx'],p['y']+p['hy']])
        if s.lp is None:s.lp=vx;s.vv=vx*0
        vel=(vx-s.lp)/dt;s.lp=vx;r=math.radians(p['turn']);lv=np.array([vel[0]*math.cos(r)+vel[1]*math.sin(r),-vel[0]*math.sin(r)+vel[1]*math.cos(r)]);tg=(lv[0]*7+n(30)*2,-lv[1]*9+p['bend']*.4+n(31)*2)
        for i in(0,1):s.sw[i+2]+=((tg[i]-s.sw[i])*90-s.sw[i+2]*9)*dt;s.sw[i]+=s.sw[i+2]*dt
        f=dict(F0) if s.ink else hface('calm')
        for q in s.F:
            if q[0]<=t:f=(face if s.ink else hface)(q[1]) if isinstance(q[1],str) else (face if s.ink else hface)(**q[1])
        a=s.fc or dict(f);u=1-math.exp(-dt*24);s.fc={z:(a[z]+(f[z]-a[z])*u if z not in('arc','ring','teeth') else f[z]) for z in f}
        if s.ink and (f['eh']<0 or a['eh']<0):s.fc['eh']=f['eh']
        o=dict(s.fc)
        for a,fn in s.talk:
            v=fn(t-a)
            if v and v!='rest':o.update((VIS if s.ink else HV)[v])
        if not s.ink:o['ex']+=.8*max(-1,min(1,noise(t*.6,s.seed+40)*1.6));o['by']+=.35*noise(t*1.3,s.seed+41)
        b=(s.t+s.seed*.7)%2.7
        if b<.11:
            if not s.ink:o['lid']=1.
            elif o['ring']<.5 and abs(o['arc'])<.5 and o['eh']>0:o['eh']=.10 if .03<b<.09 else .45
        s.f=o;s.g=[q for q in s.G if q[0]<=t][-1][1:]
    def at(s,t,dt=1/30):
        if s.t is None:s.t=-.6;s.t0=True
        while s.t<t-1e-6:
            s._go(dt)
            if s.ink:   # keep the hair moving on every step
                s.fig=s._pose(dt)
        return s.fig if s.ink else s._pose(dt)
    def _pose(s,dt):
        tx={} if s.ink else dict(s.ch)
        if s.ink:tx['inky']=(np.zeros((900,900,4),np.uint8),(-1,0,1,0))
        else:tx['human']=humantex(s.b['q'],s.f)
        out=s.B.pose(s.p,s.g,tx,s.k,sway=(s.sw[0],s.sw[1]))
        if s.ink:
            F,hd=s.B.at['head'];R=s.b['R'];root=hd+F@A(0,0,R*1.93)*s.k;c=s.dr.step(root,F,dt,s.k,s.wind);P=droppart();n=40;m=np.linspace(0,len(c)-1,n);i=np.minimum(m.astype(int),len(c)-2);f=(m-i)[:,None];g=lambda j:c[np.clip(j,0,len(c)-1)];a,b,d,e=g(i-1),g(i),g(i+1),g(i+2);C=.5*(2*b+(d-a)*f+(2*a-5*b+4*d-e)*f*f+(3*b-a-3*d+e)*f**3);ds=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
            t=P.v[:,0]/.50*ds[-1];q=np.stack([np.interp(np.clip(t,0,ds[-1]),ds,C[:,j]) for j in range(3)],-1);tt=np.stack([np.interp(np.clip(t,0,ds[-1]),ds,T[:,j]) for j in range(3)],-1);tt/=np.linalg.norm(tt,axis=1)[:,None];ax=F@A(0,1,0);B=np.cross(tt,ax);B/=np.linalg.norm(B,axis=1)[:,None]+1e-9;A2=np.cross(B,tt);ov=np.where(t>ds[-1],t-ds[-1],np.minimum(t,0))*1.
            dk=getattr(s,'dk',1.);g_=1+(dk-1)*np.clip((P.v[:,0]-.44)/.08,0,1);over=(P.v[:,0]-.50).clip(0)*dk*s.k+(P.v[:,0]).clip(None,0)*s.k;v=q+tt*over[:,None]+(A2*P.v[:,1:2]+B*P.v[:,2:3])*s.k*g_[:,None];nn=tt*P.n[:,:1]+A2*P.n[:,1:2]+B*P.n[:,2:3];out.append(dict(v=v.astype(np.float32),n=nn.astype(np.float32),part=P,lines=[],k=s.k))
            im,bx=inkytex(s.f,R,s.b.get('vein',0),s.flow(s.t) if getattr(s,'flow',None) else s.b.get('flow',0))
            for q in out:
                if q['part'].face=='inky':q['face']=(im,(-R,R*.96-R,R*.96+R,.02))
        return out
def paint(G,acts,t,eye,tgt,lens,**k):return G.draw([a.at(t) for a in acts],eye,tgt,lens,**k)
