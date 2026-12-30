"""Things that move: ball, white car, rocks, and flat effects (glass, dust, rain, speed)."""
from sculpt import *;from gl3 import *;import skia,math
from rig import *
_P={}
def P_(k,f):
    if k not in _P:_P[k]=f()
    return _P[k]
def put(part,R,t,k=1.,**o):R=np.asarray(R,np.float32);return dict(v=(part.v@R.T*k+np.asarray(t)).astype(np.float32),n=(part.n@R.T).astype(np.float32),part=part,lines=[(l@R.T*k+np.asarray(t),np.tile(R@A(0,0,1),(len(l),1)) if 0 else (l/(np.linalg.norm(l,axis=1)[:,None]+1e-9))@R.T,w) for l,_,w in part.L],k=k,**o)
def balltex():
    S=skia.Surface(500,500);c=S.getCanvas();c.clear(skia.Color4f(0,0,0,0));c.translate(250,250);c.scale(250,250);pt=lambda x,y,r:poly([(x+r*math.cos(a+.3),y+r*math.sin(a+.3)) for a in np.linspace(0,6.283,5,endpoint=False)]);c.drawPath(pt(0,0,.34),fillp('2A2440'))
    for i in range(5):a=i*1.2566+.3;c.drawPath(pt(.86*math.cos(a),.86*math.sin(a),.26),fillp('2A2440'));c.drawLine(.34*math.cos(a),.34*math.sin(a),.62*math.cos(a),.62*math.sin(a),strk('2A2440',.045))
    return S.toarray(alphaType=skia.kPremul_AlphaType,colorType=skia.kRGBA_8888_ColorType).copy()
def ball(t,spin,r=.13):
    p=P_('ball',lambda:Part(lambda p:np.linalg.norm(p,axis=1)-1,(-1.08,)*3,(1.08,)*3,.07,['x'],('F6F2FC','A79FCB'),1.2,face='b'));return[put(p,rx(spin)@rz(spin*.6),t,r,face=(P_('bt',balltex),(-1,-1,1,1.2)))]
def rock(i):
    r=np.random.default_rng(i);N=r.normal(size=(11,3));N/=np.linalg.norm(N,axis=1)[:,None];d=r.uniform(.62,1.,11);return P_(('rock',i),lambda:Part(lambda p:np.max(p@N.T.astype(np.float32)-d.astype(np.float32),axis=1),(-1.5,)*3,(1.5,)*3,.10,['x'],[('A9A2B4','5E5678'),('958E9E','504868'),('B8AFB8','6A6082')][i%3],.8))
def car(x,y,turn=0,pitch=0.,roll=0.,wheel=0.,steer=0.,h=0.,lights=True):   # rounded white saloon, nose towards -y
    def cab(p,g):
        y,z=p[:,1],p[:,2];mx=lambda a,b,k:-smin(-a,-b,k);return mx(mx(bx(p,(0,.30,1.10),(.66+g,1.20+g,.38+g),.20),(y+.80)*-.70+(z-.95)*.71-g,.10),(y-1.38)*.84+(z-.95)*.54-g,.10)
    def body():
        def f(p):
            q=np.abs(p[:,0]);o=U(.10,bx(p,(0,.05,.56),(.84,2.12,.24),.20),bx(p,(0,-1.25,.72),(.70,.95,.17),.16),bx(p,(0,1.45,.72),(.72,.75,.18),.16));o=smin(o,cab(p,0),.10)
            for w in(-1.30,1.32):o=-smin(-o,np.maximum(np.hypot(p[:,1]-w,p[:,2]-.34)-.42,.55-q),.02)
            return o
        k=lambda y,z:((-.5,y,z),(-1,0,0));k2=lambda y,z:((.5,y,z),(1,0,0));L=[]
        for g in(k,k2):L+=[([g(-.52,.95),g(-.55,.70),g(-.50,.42)],1.),([g(.42,.98),g(.42,.70),g(.42,.40)],1.),([g(1.02,.95),g(.98,.75),g(.86,.55)],.9),([g(-1.95,.66),g(-1.,.70),g(0,.71),g(1.,.70),g(2.,.66)],.8)]
        return Part(f,(-.95,-2.3,.2),(.95,2.3,1.6),.030,['x'],('F4F1FA','A9A1CC'),1.1,L)
    def glass():
        def f(p):
            c=cab(p,.013);side=np.abs(p[:,0])>.50;z=p[:,2];y=p[:,1];win=np.maximum(np.maximum(1.02-z,z-1.33-0*y),np.where(side,np.minimum(np.maximum(-.52-y+(z-1.02)*.95,y-.34),np.maximum(.44-y,y-1.12+(z-1.02)*.6)),np.abs(p[:,0])-.46));return np.maximum(c,win)
        return Part(f,(-.72,-1.0,.95),(.72,1.6,1.55),.020,['x'],('5E86C4','2E3A7A'),.7)
    B=P_('cb',body);W=P_('cg',glass);wh=P_('cw',lambda:Part(lambda p:np.maximum(np.hypot(p[:,1],p[:,2])-.34,np.abs(p[:,0])-.11)+.0,(-.14,-.37,-.37),(.14,.37,.37),.022,['x'],('3A3450','1C1730'),.9));hub=P_('ch',lambda:Part(lambda p:np.maximum(np.hypot(p[:,1],p[:,2])-.20+.035*np.cos(6*np.arctan2(p[:,1],p[:,2])),np.abs(p[:,0])-.13),(-.15,-.25,-.25),(.15,.25,.25),.014,['x'],('E8E4F4','8E86B0'),.6));ch=P_('cc',lambda:Part(lambda p:np.minimum(bx(p,(0,-2.24,.42),(.82,.07,.075),.05),np.minimum(bx(p,(0,2.27,.42),(.82,.07,.075),.05),np.maximum(bx(p,(0,-2.20,.64),(.36,.05,.105),.03),.012-np.abs((p[:,0]*14)%1-.5)/14))),(-.9,-2.4,.3),(.9,2.4,.8),.018,['x'],('D8D4EA','7A72A0'),.7));li=P_('cl',lambda:Part(lambda p:np.minimum(elp(p,(-.58,-2.17,.66),(.145,.10,.145)),elp(p,(.58,-2.17,.66),(.145,.10,.145))),(-.76,-2.32,.48),(.76,-2.0,.86),.016,['x'],('FFF6C8','FFF0B0'),.7));tl=P_('ct',lambda:Part(lambda p:np.minimum(bx(p,(-.60,2.21,.68),(.14,.06,.07),.04),bx(p,(.60,2.21,.68),(.14,.06,.07),.04)),(-.8,2.1,.55),(.8,2.32,.8),.016,['x'],('FF5A5A','C0304A'),.6))
    R=rz(turn);Rb=R@ry(roll)@rx(pitch);o=A(x,y,h);out=[put(q,Rb,o+A(0,0,0)) for q in(B,W,ch,li,tl)]
    for sx in(-1,1):
        for w,st in((-1.30,steer),(1.32,0)):
            for q in(wh,hub):out.append(put(q,R@rz(st)@rx(wheel),R@A(sx*.74,w,.34)+o))
    return out
# ------------------------------------------------------------------ flat effects, drawn over a picture (h,w,3 float 0..1)
def over(im,f):   # f(canvas) in 1920x1080 pixels
    h,w=im.shape[:2];S=skia.Surface(w,h);c=S.getCanvas();c.clear(skia.Color4f(0,0,0,0));c.scale(w/1920,h/1080);f(c);a=S.toarray(alphaType=skia.kPremul_AlphaType,colorType=skia.kRGBA_8888_ColorType).astype(np.float32)/255;return im*(1-a[...,3:])+a[...,:3]
class Shards:   # flying glass or paper: real tumbling triangles
    def __init__(s,c,n,v,size=(14,70),seed=0,t0=0.,g=1500,grow=0.,cols=('CFEBFA','A8D4F0','FFFFFF','86B8E0'),spread=(60,60)):
        r=np.random.default_rng(seed);s.p=np.array(c)+r.normal(size=(n,2))*spread;a=r.uniform(0,6.283,n);m=r.uniform(.25,1.,n)*v;s.v=np.c_[np.cos(a)*m,np.sin(a)*m-v*.25];s.a=r.uniform(0,6.3,n);s.w=r.normal(size=n)*9;s.f=r.uniform(5,14,n);s.s=r.uniform(*size,n)*r.uniform(.5,1,n);s.g=g;s.t0=t0;s.gr=grow;s.c=[cols[i%len(cols)] for i in range(n)];s.sh=[np.c_[np.cos(q),np.sin(q)]*r.uniform(.5,1,(len(q),1)) for q in [np.sort(r.uniform(0,6.283,r.integers(3,6))) for _ in range(n)]];s.z=r.uniform(.5,1.6,n)
    def __call__(s,c,t):
        t=t-s.t0
        if t<0:return
        k=1-math.exp(-t*3.2);
        for i in range(len(s.p)):
            q=s.p[i]+s.v[i]*k/3.2*(1+s.gr*t*s.z[i])+V(0,.5*s.g*t*t);z=s.s[i]*(1+s.gr*t*s.z[i]);sq=math.cos(s.f[i]*t+i);P=(s.sh[i]*[1,max(.12,abs(sq))])@rot(math.degrees(s.a[i]+s.w[i]*t)).T*z+q
            if q[1]>1200 or q[1]<-300:continue
            p=poly(P);c.drawPath(p,fillp(s.c[i] if sq>0 else 'FFFFFF',.94));c.drawPath(p,strk('2A2A5A',max(1.6,z*.035)))
_N=None
def fbm():
    global _N
    if _N is None:
        r=np.random.default_rng(2);a=np.zeros((512,512),np.float32)
        for k,m in enumerate((5,11,23,47)):a+=cv2.resize(np.pad(r.random((m,m)).astype(np.float32),3,mode='wrap'),(int(512*(m+6)/m),)*2,interpolation=cv2.INTER_CUBIC)[int(3*512/m):int(3*512/m)+512,int(3*512/m):int(3*512/m)+512]*.55**k
        _N=(a-a.min())/np.ptp(a)
    return _N
def dust(im,puffs,t,cols=('F2E6D8','CDB9C4','8E7EA6'),line='4A3A66',amt=1.):
    """rolling smoke: puffs = [(x,y,r,vx,vy,born,life)].  One torn, folding mass, never single balls"""
    H,W=im.shape[:2];h,w=H//2,W//2;f=np.zeros((h,w),np.float32);sh=np.zeros((h,w),np.float32);yy,xx=np.mgrid[:h,:w].astype(np.float32);k=w/1920;N=fbm();any_=0
    n1=N[((yy*1.05-t*46).astype(int))%512,((xx*1.05+t*20).astype(int))%512];n2=N[((yy*2.3+t*30).astype(int))%512,((xx*2.3).astype(int))%512];rm=np.mean([q[2] for q in puffs]);dx=(n1-.5)*1.5*rm*k;dy=(n2-.5)*1.0*rm*k
    for (x,y,r,vx,vy,b,l) in puffs:
        q=t-b
        if q<0 or q>l:continue
        any_=1;e=1-math.exp(-q*4.);R=r*(.35+.85*e)*k*2/2;a=min(1,q*14)*(1-(q/l)**2.2);px=(x+vx*e*.42)*k;py=(y+vy*e*.42-q*24)*k;X=(xx+dx-px)/R;Y=(yy+dy-py)/(R*.80);d=X*X+Y*Y;g=np.exp(-d*1.5)*a;f+=g;sh+=g*(X*.55+Y*.80)
    if not any_:return im
    m=f*1.15+(n2-.5)*.26*np.clip(f*2.2,0,1);m=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.2*k*2);A_=lambda z,q:np.clip((z-q)/.030+.5,0,1);a=A_(m,.42);hh=cv2.GaussianBlur(np.minimum(f,1.4)*.55+n1*.80+n2*.22,(0,0),7*k*2);gy,gx=np.gradient(hh);tone=-(gx*.35+gy*.95)*150*k*2;c=np.array(c4(cols[0]))*np.ones((h,w,1));t1=np.clip((tone+.10)/.05+.5,0,1)[...,None];t2=np.clip((tone-.62)/.05+.5,0,1)[...,None];c=c*(1-t1)+np.array(c4(cols[1]))*t1;c=c*(1-t2)+np.array(c4(cols[2]))*t2;ed=(np.clip(1-np.abs(m-.445)/.030,0,1)*a)[...,None];c=c*(1-ed*.8)+np.array(c4(line))*ed*.8
    a=cv2.resize(a*amt,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)[...,None];c=cv2.resize(c.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR);return im*(1-a)+c*a
def rain(c,t,n=130,seed=1,a=.5,slant=.12):
    r=np.random.default_rng(seed)
    for i in range(n):
        z=r.uniform(.5,1.5);sp=2600*z;x=r.uniform(-200,2100);y=(r.uniform(0,1500)+sp*t)%1500-250;l=60*z;x=(x-slant*(y+250))%2200-120;c.drawLine(x,y,x-slant*l,y+l,strk('D8E4FF',1.5*z,a))
def streaks(c,t,cx=960,cy=540,n=46,a=.8,cl='FFFFFF',r0=520,seed=3):
    r=np.random.default_rng(seed+int(t*30))
    for i in range(n):
        q=r.uniform(0,6.283);b=r.uniform(r0,r0+240);e=1300;w=r.uniform(.004,.016);c.drawPath(poly([(cx+b*math.cos(q),cy+b*math.sin(q)*.75),(cx+e*math.cos(q-w),cy+e*math.sin(q-w)),(cx+e*math.cos(q+w),cy+e*math.sin(q+w))]),fillp(cl,a))
def mblur(im,dx,dy=0):   # smear for whip pans
    n=int(max(abs(dx),abs(dy)));
    if n<3:return im
    k=np.zeros((n|1,n|1),np.float32);c=(n|1)//2;cv2.line(k,(int(c-dx/2),int(c-dy/2)),(int(c+dx/2),int(c+dy/2)),1.,1);return cv2.filter2D(im,-1,k/k.sum(),borderType=cv2.BORDER_REPLICATE)
