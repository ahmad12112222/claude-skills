"""Shorts, drawn tall, with a camera that really moves.
Each painted set (bld/paint.py) comes with its distances, so it is a relief you can fly through.  Flat people stand in it at real places."""
PLT={};ALT={};CAMS_={};CUE_T={}
import os as _os;_os.environ.setdefault('LP_NUM_THREADS','1')
exec(open('stage.py').read());import moderngl
W,H,FPS=1080,1920,30;_w=json.load(open('words_s.json'));R_=np.random.default_rng(5);VG=None
c4=lambda h:tuple(int(h[i:i+2],16)/255 for i in(0,2,4));cl=lambda x,a=0.,b=1.:min(b,max(a,x));ease=lambda x:(lambda q:q*q*(3-2*q))(cl(x));lerp=lambda a,b,u:np.asarray(a,float)+(np.asarray(b,float)-np.asarray(a,float))*u;outq=lambda x:1-(1-cl(x))**3;inq=lambda x:cl(x)**3
class Cam:
    def __init__(s,e,t,lens=26,roll=0.):
        s.e,s.t,s.lens,s.roll=np.array(e,float),np.array(t,float),lens,roll;f=s.t-s.e;f/=np.linalg.norm(f);r=np.cross(f,[0,0,1]);r/=np.linalg.norm(r)+1e-9;u=np.cross(r,f);a=math.radians(roll);r,u=r*math.cos(a)+u*math.sin(a),u*math.cos(a)-r*math.sin(a);s.f,s.r,s.u=f,r,u;s.F=H/2/(18/lens)
    def M(s):V=np.eye(4);V[0,:3],V[1,:3],V[2,:3]=s.r,s.u,-s.f;V[:3,3]=-V[:3,:3]@s.e;n,g=.03,120.;k=18/s.lens;P=np.zeros((4,4));P[1,1]=1/k;P[0,0]=H/W/k;P[2,2]=(g+n)/(n-g);P[2,3]=2*g*n/(n-g);P[3,2]=-1;return P@V
    def pt(s,p):d=np.asarray(p,float)-s.e;z=max(.05,d@s.f);return 540+d@s.r/z*s.F,960-d@s.u/z*s.F,s.F/z,z
    def ray(s,x,y):return s.f+s.r*(x-540)/s.F-s.u*(y-960)/s.F
VS_='#version 330\nin vec3 v;in vec2 uv;uniform mat4 M;out vec2 T;out vec3 P;void main(){T=uv;P=v;gl_Position=M*vec4(v,1);}'
FS_='''#version 330
in vec2 T;in vec3 P;uniform sampler2D im;uniform float L;uniform float gl;uniform vec3 tint;uniform float sat;uniform float soft;uniform float zc;out vec4 o;
void main(){if(P.z>zc)discard;vec3 c=texture(im,T,soft).rgb;float g=dot(c,vec3(.114,.587,.299));c=mix(vec3(g),c,sat)*tint;float h=exp(-max(0.,P.z-L)*2.1);c+=vec3(.02,.20,.62)*h*gl*(.35+.9*c);o=vec4(c,1);}'''
LV_='#version 330\nin vec2 v;uniform mat4 M;uniform float L;uniform float t;out vec3 P;void main(){float h=.035*sin(v.x*2.3+t*1.7)*cos(v.y*1.9-t*1.3)+.02*sin(v.x*5.1-t*2.1+v.y*3.);P=vec3(v,L+h);gl_Position=M*vec4(P,1);}'
LF_='''#version 330
in vec3 P;uniform float t;uniform vec3 E;out vec4 o;
vec2 h2(vec2 p){p=vec2(dot(p,vec2(127.1,311.7)),dot(p,vec2(269.5,183.3)));return fract(sin(p)*43758.5453);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i).x,h2(i+vec2(1,0)).x,f.x),mix(h2(i+vec2(0,1)).x,h2(i+vec2(1,1)).x,f.x),f.y);}
void main(){vec2 p=P.xy*1.15;p+=.45*vec2(ns(p*1.1+t*.25),ns(p*1.1+7.-t*.22));p.y+=t*.10;vec2 n=floor(p),f=fract(p);float a=9.,b=9.;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 g=vec2(i,j);vec2 q=h2(n+g);q=.5+.42*sin(t*.55+6.28*q);float d=length(g+q-f);if(d<a){b=a;a=d;}else if(d<b)b=d;}
float e=b-a+.10*(ns(p*6.)-.5);float w=max(fwidth(e),.004);float k0=smoothstep(.055-w,.055+w,e),k1=smoothstep(.15-w,.15+w,e),k2=smoothstep(.30-w,.30+w,e);vec3 c=mix(vec3(.60,.97,1.),vec3(.16,.72,1.),k0);c=mix(c,vec3(.06,.42,.98),k1);c=mix(c,vec3(.10,.22,.84),k2*.9);float s=ns(p*2.3-t*.3);c+=vec3(.05,.16,.10)*smoothstep(.62,.72,s)*k2;
float D=length(P-E);c=mix(c,vec3(.10,.55,1.),clamp((D-5.)/12.,0.,.55));o=vec4(c,1);}'''
DF_='#version 330\nin vec3 P;uniform vec3 E;uniform vec3 F;out float o;void main(){o=dot(P-E,F);}'
def skirt(D):   # carry walls and ceilings on past the edge of the painting, in a straight line (1/distance is straight on a flat wall)
    I=1/np.clip(D,.15,90)
    def ext(I,n):   # one more row at the top, n rows away
        sl=(I[0]-I[14])/14;k=np.ones(61)/61;sl=np.convolve(np.pad(cv2.medianBlur(sl.reshape(1,-1).astype(np.float32),5)[0],30,mode='edge'),k,'valid');return np.clip(I[0]+sl*n,1/90,np.minimum(I[0]*6+.02,1/.25))[None]
    h,w=I.shape;I=np.concatenate([ext(I,(2.6-1)/2*(h-1)),I,ext(I[::-1],(2.6-1)/2*(h-1))]);I=I.T;I=np.concatenate([ext(I,(3.2-1)/2*(w-1)),I,ext(I[::-1],(3.2-1)/2*(w-1))]).T;return (1/I).astype(np.float32)
def behind(D,m,k=75):   # the same view with the small near things taken away
    h,w=D.shape;F=cv2.dilate(D,np.ones((k,k),np.uint8));I=1/D;bl=cv2.medianBlur((I*6000).clip(0,65000).astype(np.uint16),5).astype(np.float32)/6000
    sm=cv2.erode(I,np.ones((k,k),np.uint8));op=cv2.dilate(sm,np.ones((k,k),np.uint8));fg=(I>op*1.16)   # nearer than anything wide around it
    fg=cv2.dilate(fg.astype(np.uint8),np.ones((7,7),np.uint8));D2=np.where(fg>0,1/np.maximum(op,1e-3),D).astype(np.float32);D2=np.where(fg>0,cv2.GaussianBlur(D2,(0,0),3),D2);q=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA);q=cv2.inpaint(q,fg,5,cv2.INPAINT_TELEA);M=cv2.resize(fg*255,(m.shape[1],m.shape[0]),interpolation=cv2.INTER_LINEAR)[...,None]>20;return D2,np.where(M,cv2.resize(q,(m.shape[1],m.shape[0]),interpolation=cv2.INTER_CUBIC),m)
def fillgap(o,A,cam):   # road that no painting reached: carry its neighbours across.  sky stays sky
    if A.min()>250:return o
    yy=np.arange(H)[:,None];xx=np.arange(W)[None];dn=cam.f[2]+cam.r[2]*(xx-540)/cam.F-cam.u[2]*(yy-960)/cam.F;g=((A<250)&(dn<-.01)).astype(np.uint8)
    if g.sum()<40:return o
    q=8;ok=1-cv2.dilate(g,np.ones((9,9),np.uint8));w=cv2.resize(ok.astype(np.float32),(W//q,H//q),interpolation=cv2.INTER_AREA);c=cv2.resize(o.astype(np.float32)*ok[...,None],(W//q,H//q),interpolation=cv2.INTER_AREA);R=np.zeros_like(c);V=np.zeros_like(w)
    for sg in (1.5,4,10,26,60):a=cv2.GaussianBlur(c,(0,0),sg);b=cv2.GaussianBlur(w,(0,0),sg);m=(V<.5)&(b>.02);R[m]=a[m]/b[m][:,None];V[m]=1
    R=cv2.GaussianBlur(R,(0,0),1.5);R=cv2.resize(R,(W,H),interpolation=cv2.INTER_CUBIC);n=np.random.default_rng(3).normal(0,3,(H//4,W//4,1)).astype(np.float32);R=R+cv2.resize(n,(W,H))[...,None];m=cv2.GaussianBlur(cv2.dilate(g,np.ones((13,13),np.uint8)).astype(np.float32),(0,0),4)[...,None];return (o*(1-m)+R*m).clip(0,255).astype(np.uint8)
class GLs:
    def __init__(s):
        c=s.c=moderngl.create_standalone_context(backend='egl');s.p=c.program(vertex_shader=VS_,fragment_shader=FS_);s.l=c.program(vertex_shader=LV_,fragment_shader=LF_);s.dp=c.program(vertex_shader=VS_.replace('in vec2 uv;','').replace('out vec2 T;','').replace('T=uv;',''),fragment_shader=DF_);s.dl=c.program(vertex_shader=LV_,fragment_shader=DF_)
        s.fm=c.framebuffer(c.renderbuffer((W,H),4,samples=4),c.depth_renderbuffer((W,H),samples=4));s.ft=c.framebuffer(c.texture((W,H),4));s.fd=c.framebuffer(c.texture((W//3,H//3),1,dtype='f4'),c.depth_renderbuffer((W//3,H//3)));s.pl={}
        g=np.arange(-7,14,.10,np.float32);n=len(g);X,Y=np.meshgrid(g,g);i=np.arange((n-1)*(n-1));a=i//(n-1)*n+i%(n-1);f=np.stack([a,a+1,a+n+1,a,a+n+1,a+n],1).astype('i4');s.lb=c.buffer(np.stack([X,Y],2).astype('f4').tobytes());s.li=c.buffer(f.tobytes());s.lv=c.vertex_array(s.l,[(s.lb,'2f','v')],s.li);s.ldv=c.vertex_array(s.dl,[(s.lb,'2f','v')],s.li)
    def plate(s,n,sk=1):
        if '+' in n:return [l for q in n.split('+') for l in s.plate(q,0)]
        key=(n,sk)
        if key not in s.pl:
            m=cv2.imread('../bld/'+n+'.png');z=np.load('../bld/'+n+'.npz');D=z['D'];R,e,k,a=z['R'],z['e'],float(z['k']),float(z['asp']);h,w=D.shape;h-=1;w-=1
            m=m.astype(np.float32)/255;m=np.clip((m-.5)*1.06+.497,0,1);g=m.mean(2,keepdims=True);m=(np.clip(g+(m-g)*1.14,0,1)*255).astype(np.uint8)
            D=cv2.medianBlur(D,3);D0=D.copy();D2,m2=behind(D0,m);D,D2=(skirt(D),skirt(D2)) if sk else (np.pad(D,1,mode='edge'),np.pad(D2,1,mode='edge'));w+=2;h+=2;ux=np.arange(w+1)-1.;uy=np.arange(h+1)-1.;x=(2*ux/(w-2)-1);y=1-2*uy/(h-2);x[0],x[-1]=(-3.2,3.2) if sk else (x[1]-1e-4,x[-2]+1e-4);y[0],y[-1]=(2.6,-2.6) if sk else (y[1]+1e-4,y[-2]-1e-4);x=x*k*a;y=y*k;X,Y=np.meshgrid(x,y);uv=np.stack(np.meshgrid(np.clip(ux/(w-2),.002,.998),np.clip(uy/(h-2),.002,.998)),2);i=np.arange(w*h);q=i//w*(w+1)+i%w;L=[]
            for DD,mm,cut in((D2,m2,0),(D,m,1)):
                v=(X[...,None]*R[:,0]+Y[...,None]*R[:,1]-R[:,2])*DD[...,None]+e;b=np.concatenate([v,uv],2).astype('f4').reshape(-1,5);f=np.stack([q,q+1,q+w+2,q,q+w+2,q+w+1],1).astype('i4')
                if not sk:   # a roof and the sky behind it are not one surface
                    C5=np.stack([DD[:-1,:-1],DD[1:,:-1],DD[:-1,1:],DD[1:,1:]]);ks=~((C5.max(0)>45)&(C5.min(0)<40));Z5=v[...,2];Z5=np.maximum.reduce([Z5[:-1,:-1],Z5[1:,:-1],Z5[:-1,1:],Z5[1:,1:]]);ks&=~((Z5>4.6)&(C5.max(0)/C5.min(0)>1.06)&(C5.max(0)<45))
                    if not cut:f=f[(ks&~((Z5>4.6)&(C5.max(0)<45))).ravel()]
                if cut:
                    I=1/DD;C4=np.stack([I[:-1,:-1],I[1:,:-1],I[:-1,1:],I[1:,1:]]);hi,lo=C4.max(0),C4.min(0);lp=np.zeros_like(I);lp[1:-1]=np.abs(I[2:]+I[:-2]-2*I[1:-1]);lp[:,1:-1]=np.maximum(lp[:,1:-1],np.abs(I[:,2:]+I[:,:-2]-2*I[:,1:-1]));g=lp/I;g4=np.maximum.reduce([g[:-1,:-1],g[1:,:-1],g[:-1,1:],g[1:,1:]]);keep=~((hi/lo>1.13)&(g4>.05));keep=keep&ks if not sk else keep;f=f[keep.ravel()]
                t=s.c.texture((mm.shape[1],mm.shape[0]),3,mm.tobytes(),alignment=1);t.build_mipmaps();t.anisotropy=8.;t.repeat_x=t.repeat_y=False;B=s.c.buffer(b.tobytes());I_=s.c.buffer(f.tobytes());L.append((t,s.c.vertex_array(s.p,[(B,'3f 2f','v','uv')],I_),s.c.vertex_array(s.dp,[(B,'3f 8x','v')],I_)))
            s.pl[key]=L
            if len(s.pl)>15:k_=next(iter(s.pl));[o.release() for l_ in s.pl.pop(k_) for o in l_]   # more than any one picture uses
        return s.pl[key]
    def back(s,n):   # several paintings: first the middle one stretched out to every side, so no gap is ever empty
        if '+' not in n:return
        s.p['zc'].value=.25   # only the ground is carried on.  roofs would smear across the sky
        for q in n.split('+'):[(l_[0].use(0),l_[1].render()) for l_ in s.plate(q,1)];s.fm.color_mask=(False,)*4;s.fm.clear();s.fm.color_mask=(True,)*4;s.fm.use();s.p['zc'].value=1e6
    def draw(s,n,cam,t,lava=None,tint=(1,1,1),sat=1.,glow=1.,bg='1A1040',soft=0.,depth=0):
        M=cam.M().T.astype('f4').tobytes();c=s.c;c.enable(moderngl.DEPTH_TEST);r=None
        s.fm.use();b=c4(bg);s.fm.clear(b[2],b[1],b[0],0. if n and '+' in n else 1.)
        if n:LY=s.plate(n);s.p['M'].write(M);s.p['L'].value=-9. if lava is None else lava;s.p['gl'].value=0. if lava is None else glow;s.p['tint'].value=tint[::-1];s.p['sat'].value=sat;s.p['soft'].value=soft;s.p['zc'].value=1e6;s.back(n);[(l_[0].use(0),l_[1].render()) for l_ in LY]
        if lava is not None:s.l['M'].write(M);s.l['L'].value=lava;s.l['t'].value=t;s.l['E'].value=tuple(cam.e);s.lv.render()
        c.copy_framebuffer(s.ft,s.fm);o=np.frombuffer(s.ft.read(components=3,alignment=1),np.uint8).reshape(H,W,3)[::-1]
        if n and '+' in n:o=fillgap(o,np.frombuffer(s.ft.read(components=4,alignment=1),np.uint8).reshape(H,W,4)[::-1,:,3],cam)
        if depth:
            s.fd.use();s.fd.clear(99.);F=tuple(cam.f);E=tuple(cam.e)
            if n:s.dp['M'].write(M);s.dp['E'].value=E;s.dp['F'].value=F;[l_[2].render() for l_ in LY]
            if lava is not None:s.dl['M'].write(M);s.dl['L'].value=lava;s.dl['t'].value=t;s.dl['E'].value=E;s.dl['F'].value=F;s.ldv.render()
            r=np.frombuffer(s.fd.read(components=1,dtype='f4',alignment=1),np.float32).reshape(H//3,W//3)[::-1]
        return o.astype(np.float32),r
_G=None
def G():
    global _G
    if _G is None:_G=GLs()
    return _G
_P0=Pup.P
def _P1(s,v):   # where a point of a person is on the screen, also after they have been stood in the world
    p=_P0(s,v);r=getattr(s,'rt',0.)
    if not r:return p
    a=math.radians(r);dx,dy=p.x()-s.org[0],p.y()-s.org[1];return skia.Point(float(s.org[0]+dx*math.cos(a)-dy*math.sin(a)),float(s.org[1]+dx*math.sin(a)+dy*math.cos(a)))
Pup.P=_P1
class X_:   # what a shot is given: the camera, the distances, and ways to stand people in the world
    def __init__(s,c,cam,t,D):s.c,s.cam,s.t,s.D=c,cam,t,D
    def put(s,P,p,hm,z=1,turn2=0.,occ=0,**kw):   # a person hm metres tall with their feet at p
        x,y,k,d=s.cam.pt(p);c=s.c
        def f():P.rt=0.;c.save();c.translate(x,y);c.rotate(s.cam.roll+turn2);P.draw(c,0,0,hm*k,**kw);c.restore();P.org=V(x,y);P.rt=s.cam.roll+turn2
        s.occ(d,f) if occ else f();return x,y,k
    def at(s,p):return s.cam.pt(p)
    def prop(s,p,f,occ=0):   # f draws in metres, y down, origin at p
        x,y,k,d=s.cam.pt(p);c=s.c
        def g():c.save();c.translate(x,y);c.rotate(s.cam.roll);c.scale(k,k);f(c);c.restore()
        s.occ(d,g) if occ else g()
    def occ(s,d,f):
        if s.D is None:return f()
        c=s.c;c.saveLayer();f();m=((s.D>d-.06)*255).astype(np.uint8);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR);im=skia.Image.fromarray(np.dstack([m,m,m,m]),colorType=skia.kRGBA_8888_ColorType);c.save();c.resetMatrix();c.drawImage(im,0,0,skia.SamplingOptions(),skia.Paint(BlendMode=skia.BlendMode.kDstIn));c.restore();c.restore()
def mt(c,s_,x,y,z,col=LN):c.save();c.translate(x,y);c.scale(.01,.01);c.drawString(s_,0,0,skia.Font(LIL,z*100),Pt(col));c.restore()   # words on something drawn in metres
def nz_(t,s,a):return a*(math.sin(t*2.3+s)+.6*math.sin(t*5.1+s*2.7)+.35*math.sin(t*9.7+s*1.3))
def hand_(cam,t,n,a=.012):return Cam(cam.e+np.array([nz_(t,n,a),nz_(t,n+3,a*.5),nz_(t,n+5,a)]),cam.t+np.array([nz_(t,n+9,a*1.2),0,nz_(t,n+11,a*1.2)]),cam.lens,cam.roll+nz_(t,n+2,a*16))
def shk(cam,t,a):q=np.array([math.sin(t*97),math.cos(t*83),math.sin(t*71+1)])*a;return Cam(cam.e+q,cam.t+q*1.6,cam.lens,cam.roll+math.sin(t*89)*a*40)
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32);_vg=(1-.30*np.clip(np.hypot((_xx-540)/760,(_yy-960)/1280)-.42,0,1)**1.5)[...,None].astype(np.float32);_gr=[R_.normal(0,2.0,(H//2,W//2)).astype(np.float32) for _ in range(5)];_gr=[cv2.resize(g,(W,H))[...,None] for g in _gr]
def one(n,t,hd=1):
    nm,d,P,camf,drw,o=SH[n];g=lambda k,z:(lambda q:q(t) if callable(q) else q)(o.get(k,z));cam=camf(t);cam=hand_(cam,t,n,o.get('hh',.010)) if hd else cam
    s=g('shake',0.);cam=shk(cam,t,s) if s else cam;P=P(t) if callable(P) else P;tt=o.get('t0',0.)+t*o.get('slow',1.)
    bg,D=G().draw(P,cam,tt,g('lava',None),g('tint',(1,1,1)),g('sat',1.),g('glow',1.),o.get('bg','1A1040'),g('soft',0.),o.get('depth',0))
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);x=X_(c,cam,t,D);drw(c,t,x);m=S.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);A=m[...,3:]/255;pt=g('ptint',None);pt=np.float32(pt[::-1]) if pt is not None else np.float32([.95,.98,1.0]);r=m[...,:3]*pt*A+bg*(1-A)
    if g('lava',None) is not None:   # heat rising on to everybody from below
        k=np.clip((_yy-700)/1500,0,1)[...,None]*A*g('glow',1.);r=r+np.float32([6,52,120])*k*.62
    return r
def fspd(n,t):   # how far the picture jumps in one frame
    c=SH[n][3];a,b=c(t),c(t+1/FPS);p=a.e+a.f*3.5+a.r*.5;x,y,k,_=a.pt(p);u,v,j,_=b.pt(p);return math.hypot(u-x,v-y)+abs(j-k)*.6
ST0={}
def frame9(n,i,cap=1):
    t=i/FPS;o=SH[n][5];v=o.get('mb') or min(6,int(fspd(n,t)/38));k=max(1,v);r=sum(one(n,t+q/k*.55/FPS) for q in range(k))/k
    if o.get('bloom',0) or o.get('lava') is not None:
        s=cv2.resize(r,(270,480),interpolation=cv2.INTER_AREA);h=np.clip(s-np.float32([150,150,178]),0,255)*np.float32([.5,.8,1.]);h=cv2.GaussianBlur(h,(0,0),14)+.5*cv2.GaussianBlur(h,(0,0),5);r=r+cv2.resize(h,(W,H),interpolation=cv2.INTER_LINEAR)*o.get('bloom',.75)
    r=r*_vg+_gr[i%5];r=r.clip(0,255).astype(np.uint8);fx=o.get('post');S=skia.Surface(W,H);c=S.getCanvas();c.clear(0)
    if fx:r=fx(r,c,t) if fx(r,c,t) is not None else r
    if cap:caps(c,ST0[n]+t)
    m=S.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);A=m[...,3:]/255;return (m[...,:3]*A+r*(1-A)).clip(0,255).astype(np.uint8)
# ------------------------------------------------ words on screen
LIL=skia.Typeface.MakeFromFile('../fonts/LilitaOne-Regular.ttf');CARDS=[];NOCAP=set();COLS=dict(nar='FFFFFF',mum='FF9AD8',ink='6FE3FF',dad='FFB04A',nan='C79BFF',fly='8CF07A',wif='FF9AD8')
def cards(VO):   # VO: (cue, start)
    for k,t in VO:
        f,a,b=CUE[k];w=[(q[0],q[1],q[2]) for q in _w[f] if a-.06<=q[1]<b+.02];g=[[]]
        for q in w:
            if g[-1] and (len(' '.join(z[0] for z in g[-1]+[q]))>15 or len(g[-1])>=3 or g[-1][-1][0][-1] in '.,?!'):g.append([])
            g[-1].append(q)
        if k in NOCAP or not g[0]:continue
        for j,q in enumerate(g):CARDS.append([t+q[0][1]-a,t+(g[j+1][0][1] if j+1<len(g) else min(b,q[-1][2])+.22)-a,' '.join(z[0] for z in q).upper(),COLS[f[2:5]]])
    CARDS.sort()
    for a,b in zip(CARDS,CARDS[1:]):a[1]=min(a[1],b[0])
CY=1335
def words(c,s,x,y,z,col,k=1.,skew=-.08,w1='FFFFFF',mx=940):
    f=skia.Font(LIL,z);f.setSkewX(skew);w=f.measureText(s);q=min(1.,mx/w);c.save();c.translate(x,y);c.scale(k*q,k*q)
    for wd,cc in((z*.34,'140836'),):p=Pt(cc,1,wd);p.setStrokeJoin(skia.Paint.kRound_Join);c.drawString(s,-w/2,z*.06,f,p);c.drawString(s,-w/2,0,f,p)
    c.drawString(s,-w/2,0,f,Pt(col));c.restore()
def caps(c,T):
    for a,b,s,col in CARDS:
        if a-.03<=T<b-.03:u=(T-a+.03)/.13;words(c,s,540,CY,104,col,.72+.28*back(u,2.2))
# ------------------------------------------------ comic tricks
def lines(c,t,x=540,y=960,n=60,r0=520,col='FFFFFF',a=.8,w=14):   # speed lines rushing in
    r=np.random.default_rng(int(t*FPS/2)+3)
    for i in range(n):
        q=r.uniform(0,2*math.pi);e=r.uniform(.9,1.5)*r0;wd=r.uniform(.3,1.)*w;p=skia.Path();d=(math.cos(q),math.sin(q));R=1700;p.moveTo(x+d[0]*e,y+d[1]*e);p.lineTo(x+d[0]*R-d[1]*wd*2.4,y+d[1]*R+d[0]*wd*2.4);p.lineTo(x+d[0]*R+d[1]*wd*2.4,y+d[1]*R-d[0]*wd*2.4);p.close();c.drawPath(p,Pt(col,a))
def streaks(c,t,ang=0.,n=34,col='FFFFFF',a=.55,sp=5.,w=7):   # wind going past
    r=np.random.default_rng(9);c.save();c.translate(540,960);c.rotate(ang)
    for i in range(n):y=r.uniform(-1250,1250);L=r.uniform(260,900);x=((r.random()+t*sp*r.uniform(.7,1.3))%1.)*3800-1900;c.drawLine(x,y,x+L,y,Pt(col,a*r.uniform(.3,1),r.uniform(.3,1)*w))
    c.restore()
def ring(c,x,y,r,w,col='FFFFFF',a=1.):c.drawCircle(x,y,r,Pt(col,a,max(1,w)))
def impact(r,k=1):   # one or two frames of ink
    g=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY).astype(np.float32);g=cv2.GaussianBlur(g,(0,0),2);b=(g>np.percentile(g,52));b=b if k else ~b;return np.where(b[...,None],np.uint8([255,255,255]),np.uint8([54,8,20]))
def embers(c,t,n=46,a=.95,col=('FFE65A','FF9A1E','FFF6C8'),up=.34):
    r=np.random.default_rng(21)
    for i in range(n):x=r.uniform(0,W)+60*math.sin(t*2+i);y=H*(1.05-((r.random()+t*up*r.uniform(.6,1.5))%1.1));s=r.uniform(3,10);c.drawCircle(x,y,s*2.4,Pt(col[1],.22));c.drawCircle(x,y,s,Pt(col[i%3],a))
def splash(c,x,y,s,u,n=9,seed=0,cols=('FF8A1E','FFE07A')):   # a crown of drops, u 0..1
    if not 0<u<1:return
    r=np.random.default_rng(seed);D=[]
    for i in range(n):
        a=math.pi*(.12+.76*(i+r.uniform(-.3,.3))/max(1,n-1));v=s*r.uniform(.8,1.45);px=x+math.cos(a)*v*u*1.15;py=y-math.sin(a)*v*u*2.3+v*2.1*u*u;q=s*.17*r.uniform(.5,1.35)*(1-u*.6);vx,vy=math.cos(a)*1.15,-math.sin(a)*2.3+4.2*u;m=math.hypot(vx,vy)+1e-6;D.append((px,py,q,vx/m,vy/m))
    for wd,cc in((s*.045,LN),(0,cols[0])):
        for px,py,q,vx,vy in D:
            L=q*(1.5+1.3*(1-u));p=skia.Path();p.moveTo(px-vx*L,py-vy*L);p.cubicTo(px-vx*q*.7-vy*q*.55,py-vy*q*.7+vx*q*.55,px-vy*q,py+vx*q,px-vy*q*.9+vx*q*.55,py+vx*q*.9+vy*q*.55);p.quadTo(px+vx*q*1.25,py+vy*q*1.25,px+vy*q*.9+vx*q*.55,py-vx*q*.9+vy*q*.55);p.cubicTo(px+vy*q,py-vx*q,px-vx*q*.7+vy*q*.55,py-vy*q*.7-vx*q*.55,px-vx*L,py-vy*L);p.close();c.drawPath(p,Pt(cc,1,0) if not wd else Pt(cc));c.drawPath(p,Pt(cc,1,wd)) if wd else None
    for px,py,q,vx,vy in D:c.drawCircle(px-q*.22,py-q*.25,q*.38,Pt(cols[1]))
def smoke_(c,x,y,s,u,n=6,col='FFFFFF',a=.75,seed=2):
    r=np.random.default_rng(seed)
    for i in range(n):v=cl(u*1.3-i*.06);q=s*(.25+.5*v)*r.uniform(.6,1.1);c.drawCircle(x+r.uniform(-.6,.6)*s*v,y-s*2.0*v*r.uniform(.5,1.1),q,Pt(col,a*(1-v),0,q*.25))
# ------------------------------------------------ making it
def start(VO_,NAME):
    T=0.
    for n,q in enumerate(SH):ST0[n]=T;T+=round(q[1]*FPS)/FPS
    nm={q[0]:ST0[n] for n,q in enumerate(SH)};cards([(k,nm[a]+d) for k,a,d in VO_]);EN=sorted(list(ST0.values())+[T]);[q.__setitem__(1,min([q[1]]+[e for e in EN if e>q[1]-.24])) for q in CARDS];json.dump(dict(L=[(q[0],round(q[1]*FPS)/FPS) for q in SH],CUE=CUE,VO=VO_),open(f'tl_{NAME}.json','w'));return T
def _fr(a):
    n,i=a
    try:return n,i,frame9(n,i)
    except Exception:import traceback;print(SH[n][0],i,traceback.format_exc()[-500:],flush=True);return n,i,np.zeros((H,W,3),np.uint8)
def patch9(VO_,NAME,names):   # draw a few shots again and slip them into the finished picture
    from multiprocessing import get_context
    start(VO_,NAME);J=[(n,i) for n in range(len(SH)) for i in range(round(SH[n][1]*FPS))];cv2.setNumThreads(1);R=[j for j in J if SH[j[0]][0] in names];os.replace(f'v_{NAME}.mp4',f'o_{NAME}.mp4');d=subprocess.Popen(['ffmpeg','-v','error','-i',f'o_{NAME}.mp4','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p',f'v_{NAME}.mp4'],stdin=subprocess.PIPE)
    with get_context('fork').Pool(4) as q:
        it=q.imap(_fr,R,chunksize=4)
        for n,i in J:b=d.stdout.read(W*H*3);p.stdin.write(next(it)[2].tobytes() if SH[n][0] in names else b)
    p.stdin.close();p.wait();d.wait();print('patched',names,len(J),flush=True)
def main9(VO_,NAME):
    from multiprocessing import get_context
    if sys.argv[1]=='patch':return patch9(VO_,NAME,sys.argv[2].split(','))
    T=start(VO_,NAME);ctx=get_context('fork');m=sys.argv[1]
    if m=='-':   # - shot[.frame],...   or nothing for two of each
        nm=[q[0] for q in SH];J=[(nm.index(q.split('.')[0]),int(q.split('.')[1])) for q in sys.argv[2].split(',')] if len(sys.argv)>2 else [(n,int(SH[n][1]*FPS*u)) for n in range(len(SH)) for u in(.30,.78)];w=int(os.environ.get('WD','200'));I=[]
        with ctx.Pool(3) as p:
            for n,i,f in p.imap(_fr,J):q=cv2.resize(f,(w,w*16//9),interpolation=cv2.INTER_AREA);cv2.putText(q,f'{nm[n]}.{i}',(5,16),0,.45,(0,0,0),3);cv2.putText(q,f'{nm[n]}.{i}',(5,16),0,.45,(255,255,255),1);I.append(q)
        C=int(os.environ.get('CO','10'))
        while len(I)%C:I.append(I[0]*0)
        cv2.imwrite('z.jpg',np.vstack([np.hstack(I[i:i+C]) for i in range(0,len(I),C)]),[1,91]);print('total',round(T,2),len(SH));return
    J=[(n,i) for n in range(len(SH)) for i in range(round(SH[n][1]*FPS))];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',f'v_{NAME}.mp4'],stdin=subprocess.PIPE);cv2.setNumThreads(1);import time;t0=time.time()
    with ctx.Pool(4) as q:
        for k,(n,i,f) in enumerate(q.imap(_fr,J,chunksize=6)):
            p.stdin.write(f.tobytes())
            if k%150==149:print(f'{k+1} of {len(J)}, about {(time.time()-t0)/(k+1)*(len(J)-k-1)/60:.1f} minutes left',flush=True)
    p.stdin.close();p.wait();print(len(J),'frames',round(len(J)/FPS,2),'secs',round(time.time()-t0),'s',flush=True)
exec(open('loose.py').read())
