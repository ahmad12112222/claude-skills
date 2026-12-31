"""A city's worth of people.  Every one is one of our own hunters, drawn once from four sides in three moods, then stood in the street by the hundred.
  python3 crowd.py make K     draws the cut-outs (tex/w_cr_*.webp)
  Crowd(P).pre(im,t,s,mood=,...)  P=[(x,y,turn,name,seed),...]"""
import sys
from part4 import *
NM='cop suit chef nurse girl cabbie builder tourist idol rider gran kit biglen omari jay lulu nan tobi crane quill amal priya mara sumo'.split()
MOOD=dict(a=dict(K=D(rx=.30,ry=-.44,rz=.46,lx=-.18,ly=-.06,lz=.0,bend=4),f='stern'),b=dict(K=D(lx=-.44,rx=.44,ly=-.18,ry=-.18,lz=.52,rz=.60,bend=-8,hp=-6),f='scared'),c=dict(K=D(lx=-.17,rx=.17,ly=-.03,ry=-.03,lz=.0,rz=.0,hp=10),f='shock'))
VW=(0,50,-50,180);HP=384
def make(k):
    import live;w,h=256,448;os.makedirs('tex',exist_ok=True);g=G
    for i,n in enumerate(NM):
        if i%4!=k:continue
        for m,q in MOOD.items():
            for v in VW:
                K=dict(q['K'],turn=v+(6 if i%2 else -6),ht=(8 if i%3 else -10))
                if m=='a' and i%3==1:K.update(rx=.18,ry=-.03,rz=.02)
                a=Hunter(n,[(0,D(**K))],[(0,q['f'])],((0,'relax','fist') if m=='a' else (0,'open','open') if m=='b' else (0,'relax','relax'),),seed=700+i,hold=(('r',['torch','phone','lamp'][i%3] if ['torch','phone','lamp'][i%3]!='lamp' else 'torch'),) if m=='a' and i%3!=1 else (),lively=.2,air=P(0,0))
                f=[a.at(.0+.033*z) for z in range(6)][-1];G.mute=1.;G.prep([f],(-.35,-.55,.72))
                im=G.paint((0,-9.,.98),(0,0,.98),36*9/2.28*9/16,L=(-.35,-.60,.70),tint=(1,1,1),tsh=(.62,.60,.86),rim=.24,lw=1.25).astype(np.float32);G.free();c=W//2;hw=int(H*256/448/2);im=im[:,c-hw:c+hw];al=im[...,3:]/255.;im[...,:3]=np.where(al>.01,im[...,:3]/np.maximum(al,.01),0)
                im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA);cv2.imwrite(f'tex/w_cr_{n}_{m}{v}.webp',np.clip(im[...,[2,1,0,3]],0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90])
_SP={}
def sprite(n,m,v,lv):
    q=(n,m,v,lv)
    if q not in _SP:
        im=cv2.cvtColor(cv2.imread(f'tex/w_cr_{n}_{m}{v}.webp',-1),cv2.COLOR_BGRA2RGBA);a=im[...,3:].astype(np.float32)/255;im=(np.concatenate([im[...,:3]*a,im[...,3:]],-1)).astype(np.float32);k=2**lv;im=cv2.resize(im,(im.shape[1]//k,im.shape[0]//k),interpolation=cv2.INTER_AREA) if lv else im;_SP[q]=skia.Image.fromarray(np.clip(im,0,255).astype(np.uint8).copy(order='C'),colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
    return _SP[q]
def ringof(n,r0,r1,seed,gap=(),c=(0.,0.),face=None,sq=1.,dy=1.):   # people packed round a middle, all facing it.  gap=((deg,half),...) ways left open, 270 = towards -y
    g=np.random.default_rng(seed);L=[];tries=0
    while len(L)<n and tries<n*60:
        tries+=1;r=math.sqrt(g.uniform(r0*r0,r1*r1));a=g.uniform(0,6.283);x,y=c[0]+r*math.cos(a)*sq,c[1]+r*math.sin(a)*dy
        if any(abs((math.degrees(a)-q+180)%360-180)<h for q,h in gap):continue
        if any((x-p[0])**2+(y-p[1])**2<(.40 if r<r0+6 else .30) for p in L):continue
        L.append((x,y,math.degrees(math.atan2(c[0]-x,-(c[1]-y))),NM[int(g.integers(len(NM)))],int(g.integers(999))))
    return L
class Crowd:
    def __init__(s,P,tint=(.80,.82,1.08),lights=.5,h=1.72,sat=.62):s.P=P;s.ti=tint;s.li=lights;s.h=h;s.sat=sat
    def pre(s,im,t,sc,mood=lambda i,t:'a',move=None,tint=None,lights=None,far=(26,120,(.20,.22,.52)),turnto=None,bounce=.03,mir=.55,sat=None,rock=1.6):
        e=sc.e;fl=sc.l/18*960;Q=[];ti=np.array(tint or s.ti,float);li=s.li if lights is None else lights;sat=s.sat if sat is None else sat
        for i,(x,y,tn,n,sd) in enumerate(s.P):
            z=0.
            if move:
                m_=move(i,x,y,tn,t)
                if m_ is None:continue
                x,y,tn,z=m_
            if turnto is not None:tt=turnto(i,t);tn=math.degrees(math.atan2(tt[0]-x,-(tt[1]-y))) if tt is not None else tn
            q=pj(sc,(x,y,0));
            if q is None or q[1]<1.2:continue
            Q.append((q[1],x,y,z,tn,n,sd,i))
        if not Q:return im
        Q.sort(key=lambda q:-q[0]);D_=np.array([q[0] for q in Q]);B=[];b0=0   # far to near in slabs, each hidden by whatever stands in front of it
        for j in range(1,len(Q)+1):
            if j==len(Q) or D_[j]<D_[b0]*.80 or j-b0>220:B.append(Q[b0:j]);b0=j
        mk=getattr(sc,'mk',None);mk=None if mk is None or mir<=0 else mk[...,:1]
        for b in B:
            L=[]
            def f(c,fl_=0):
                for d,x,y,z,tn,n,sd,i in b:
                    dr=(math.sin(i*1.7+t*(2.+.5*(i%3))*(1. if rock<3 else 5.))*.5+.5)*bounce;p0=pj(sc,(x,y,(z+dr)*(1 if not fl_ else -1)));p1=pj(sc,(x,y,(z+dr+s.h)*(1 if not fl_ else -1)))
                    if p0 is None or p1 is None:continue
                    a,bb=p0[0],p1[0];hh=math.hypot(bb.x()-a.x(),bb.y()-a.y()) if hasattr(a,'x') and callable(getattr(a,'x',None)) else math.hypot(bb[0]-a[0],bb[1]-a[1])
                    if hh<3:continue
                    k=dict(gran=.90,kit=.88,lulu=.93,girl=.95,sumo=1.03,biglen=1.06,crane=1.07).get(n,1.)*(.97+.06*((sd%10)/10));H_=hh*448/HP*k;W_=H_*256/448;tc=math.degrees(math.atan2(e[0]-x,-(e[1]-y)));rel=(tn-tc+180)%360-180;v=0 if abs(rel)<24 else 180 if abs(rel)>112 else 50 if rel>0 else -50;m=mood(i,t);px=H_*SC;lv=0 if px>300 else 1 if px>140 else 2 if px>66 else 3
                    fo=min(1,max(0,(d-far[0])/(far[1]-far[0])));Lm=np.array([.30,.55,.15]);M=np.zeros((4,5))
                    for r_ in range(3):M[r_,:3]=((1-sat)*Lm+sat*np.eye(3)[r_])*ti[r_]*(1-fo*.8);M[r_,3]=far[2][r_]*fo*.8
                    M[3,3]=1;P_=skia.Paint(AntiAlias=True,ColorFilter=skia.ColorFilters.Matrix([float(q) for q in M.flatten()]));ax,ay=(a.x(),a.y()) if callable(getattr(a,'x',None)) else (a[0],a[1]);bx_,by_=(bb.x(),bb.y()) if callable(getattr(bb,'x',None)) else (bb[0],bb[1])
                    c.save();c.translate(ax,ay);c.rotate(math.degrees(math.atan2(bx_-ax,-(by_-ay)))+((rock*math.sin(t*(2.3 if rock<3 else 13.)+i*1.7)) if bounce else 0));of=(448-HP)*.36/448;c.drawImageRect(sprite(n,m,v,lv),skia.Rect.MakeLTRB(-W_/2,-H_*(1-of*0-.055),W_/2,H_*.055),skia.SamplingOptions(skia.FilterMode.kLinear),P_);c.restore()
                    if not fl_ and li and m=='a' and i%3!=1 and v!=180 and d>5.5 and e[2]<11+d*.4:L.append((ax+W_*(-.20 if v==0 else -.10),ay-H_*.66,min(H_,420.),i))
            dn=min(q[0] for q in b);oc=np.clip((sc.dep-dn+.6)/.3,0,1)[...,None].astype(np.float32)
            if mk is not None and dn<60:o=over(im,lambda c:f(c,1));im=im+(o-im)*mk*mir*np.clip((sc.dep-dn*.45)/.5,0,1)[...,None].astype(np.float32)
            o=over(im,f)
            if L:   # torches and phones
                def lt(c):
                    for x,y,h_,i in L:
                        k=li*min(1.,70./max(1,len(L)))**.5*(.8+.2*math.sin(t*7+i));r=h_*(.20 if i%2 else .14);c.drawCircle(x,y,r*2.2,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),max(1,r*2.2),[skia.Color4f(.80,.86,1.,.55*k).toColor() if hasattr(skia.Color4f,'toColor') else skia.Color(204,220,255,int(140*k)),skia.Color(204,220,255,0)])));c.drawCircle(x,y,max(1.2,h_*.022),fillp('FFFFFF'))
                o=over(o,lt)
            im=im+(o-im)*oc
        return im
if __name__=='__main__' and 'make' in sys.argv:make(int(sys.argv[-1]))
