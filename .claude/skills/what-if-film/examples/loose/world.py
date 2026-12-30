"""Any world, built from nothing for the story in hand.  Describe places with a few shapes, their own sky, their own lamps and
their own floor; it is drawn live with ink lines, two-tone light, coloured pools of lamplight and true mirrors.
  @world('L')
  def lane(w): w.sky=...; w.lamp(...); box(...); ...
WCam('L_lane',...) then works like cam3.Cam."""
import sys
from cam3 import *;import cam3,film3,city3
_s=open(__file__.replace('world.py','setb.py')).read();_a=_s.index('def add(key');_b=_s.index('C_=lambda h')
G3={};G=G3;NID=[0];BG=5.;NS_={'np':np,'math':math,'G':G3,'NID':NID,'BG':BG,'samp':None};exec(_s[_a:_b],NS_)
quad,box,sph,wire,add=[NS_[k] for k in('quad','box','sph','wire','add')]
C_=lambda h,g=0.:('',h,g,0);T_=lambda t,h='FFFFFF',g=0.,s=1.:(t,h,g,s)
JP=skia.Typeface.MakeFromFile('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf')
SMO={}   # rounded things carry their own normals
def mesh_(key,V,F,N=None,UV=None):
    n0=G3.get(key,{}).get('n',0);add(key,V,F,UV if UV is not None else np.zeros((len(V),2)));SMO.setdefault(key,{})
    if N is not None:SMO[key][len(G3[key]['F'])-1]=np.asarray(N,np.float32)
def ball(key,c,r,sq=(1,1,1),n=14):
    a=np.linspace(0,math.pi,n);b=np.linspace(0,2*math.pi,2*n);A_,B_=np.meshgrid(a,b,indexing='ij');D_=np.stack([np.sin(A_)*np.cos(B_),np.sin(A_)*np.sin(B_),np.cos(A_)],-1).reshape(-1,3);i=np.arange(A_.size).reshape(A_.shape);F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4);q=np.array(sq,float);N=D_/q;N/=np.linalg.norm(N,axis=1)[:,None];mesh_(key,D_*q*r+np.array(c,float),F,N,np.stack([B_/6.2832,A_/math.pi],-1).reshape(-1,2))
def spl(P,k=8):
    L=np.array(P,float);n0=len(L)
    if n0<3:u=np.linspace(0,1,k+1)[:,None];return L[0]+(L[1]-L[0])*u
    u=np.linspace(0,n0-1,(n0-1)*k+1);i=np.minimum(u.astype(int),n0-2);f=(u-i)[:,None];g=lambda j:L[np.clip(j,0,n0-1)];a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
def pipe(key,P,r,sg=10,k=8,flat=1.,up=(0,0,1)):   # any tube along a curve; r a number or a list
    P=spl(P,k);m=len(P);R=np.interp(np.linspace(0,1,m),np.linspace(0,1,len(np.atleast_1d(r))),np.atleast_1d(r)) if np.ndim(r) else np.full(m,r);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-9;u0=np.array(up,float);s=np.cross(t,u0);bad=np.linalg.norm(s,axis=1)<.05;s[bad]=np.cross(t[bad],(1.,.02,0));s/=np.linalg.norm(s,axis=1)[:,None]
    for i in range(1,m):
        if s[i]@s[i-1]<0:s[i]*=-1
    v=np.cross(s,t);a=np.linspace(0,2*math.pi,sg+1);ca,sa=np.cos(a),np.sin(a);N=s[:,None]*ca[None,:,None]+v[:,None]*sa[None,:,None];V=P[:,None]+(s[:,None]*ca[None,:,None]+v[:,None]*sa[None,:,None]*flat)*R[:,None,None];i=np.arange(m*(sg+1)).reshape(m,sg+1);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);mesh_(key,V.reshape(-1,3),F,N.reshape(-1,3),np.stack(np.meshgrid(np.arange(m)/k,a/6.2832,indexing='ij'),-1).reshape(-1,2))
def cyl(key,c,r,h,r2=None,n=20,cap=1):
    r2=r if r2 is None else r2;a=np.linspace(0,2*math.pi,n+1);c=np.array(c,float);V=[];N=[]
    for z,q in((0,r),(h,r2)):
        for t in a:V.append(c+[q*math.cos(t),q*math.sin(t),z]);N.append((math.cos(t),math.sin(t),(r-r2)/max(abs(h),.01)))
    N=np.array(N);N/=np.linalg.norm(N,axis=1)[:,None];mesh_(key,V,[[i,i+1,n+2+i,n+1+i] for i in range(n)],N,[(j/n,q) for q in(0,1) for j in range(n+1)])
    if cap:
        for z,q in((h,r2),(0,r)):
            if q>.001:mesh_(key,[c+[0,0,z]]+[c+[q*math.cos(t),q*math.sin(t),z] for t in a],[[0,i+1,i+2,0] for i in range(n)],None)
def obox(key,c,s,yaw=0.,pitch=0.,roll=0.):   # a box turned any way about its middle
    a,b,g=[math.radians(q) for q in(yaw,pitch,roll)];Rz=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]);Rx=np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]]);Ry=np.array([[math.cos(g),0,math.sin(g)],[0,1,0],[-math.sin(g),0,math.cos(g)]]);turned(lambda:box(key,-np.array(s)/2,np.array(s)/2),Rz@Rx@Ry,c)
def turned(f,R,c=(0,0,0),k=1.):   # build something at the origin, then place it
    b={q:(len(g['V'])) for q,g in G3.items()};f()
    for q,g in G3.items():
        for j in range(b.get(q,0),len(g['V'])):
            g['V'][j]=((g['V'][j]*k)@np.asarray(R).T+np.array(c)).astype(np.float32)
            if j in SMO.get(q,{}):SMO[q][j]=SMO[q][j]@np.asarray(R).T
def Rz(a,b=0.,g=0.):a,b,g=[math.radians(q) for q in(a,b,g)];return np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])@np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]])@np.array([[math.cos(g),0,math.sin(g)],[0,1,0],[-math.sin(g),0,math.cos(g)]])
def tex(name,w,h,f,bg='FFFFFF'):   # paint a picture for a wall, sign or window: f(canvas) in w x h
    k=max(1,int(900/max(w,h)));S=skia.Surface(int(w*k),int(h*k));c=S.getCanvas();c.clear(skia.Color(*bytes.fromhex(bg)));c.scale(k,k);f(c);import os;q=f'tex/_{os.getpid()}_{name}.png';cv2.imwrite(q,S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3][...,::-1]);os.replace(q,f'tex/w_{name}.png');return 'w_'+name
def words(c,s,x,y,z,cl='FFFFFF',tf=None,vert=False,ol=None):
    f=skia.Font(tf or JP,z)
    for i,q in enumerate(s if vert else [s]):
        w=f.measureText(q);p=(x-w/2,y+(i*z*1.04 if vert else 0)+z*.36)
        c.drawString(q,*p,f,strk(cl if ol is None else ol,z*.09 if ol is None else z*.2));c.drawString(q,*p,f,fillp(cl))
def card(key,c,w,h,yaw=0.,pitch=0.,roll=0.):turned(lambda:quad(key,[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)]),Rz(yaw,pitch,roll),c)   # picture facing -y
def lantern(p,r=.22,cl='FF6A3A',h=1.15,dk='2A1A30',g=2.,string=.5):
    x,y,z=p;n=9
    a=np.linspace(0,math.pi,n*2);V=[];N=[];b=np.linspace(0,2*math.pi,17)
    for i,t in enumerate(a):
        for q in b:rr=r*(math.sin(t)**.62)*(1-.045*(i%2));V.append((x+rr*math.cos(q),y+rr*math.sin(q),z+r*h*math.cos(t)*1.02));N.append((math.cos(q),math.sin(q),.0))
    i=np.arange(len(V)).reshape(len(a),17);mesh_(C_(cl,g),V,np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4),N)
    for s in(1,-1):cyl(C_(dk),(x,y,z+s*r*h*.93-(0 if s>0 else r*.16)),r*.50,r*.16,n=14)
    if string:pipe(C_(dk),[(x,y,z+r*h),(x,y,z+r*h+string)],.012,5)
CF='''#version 330
in vec3 w;in vec3 N;in vec2 t;flat in float I;uniform sampler2D T;uniform sampler2D R;uniform float hasT;uniform vec3 tint;uniform float glow;uniform vec3 ey;uniform float mir;uniform vec2 res;
uniform vec3 sun,cs,cl,fc,fg;uniform vec4 lp[32];uniform vec3 lc[32];uniform int nl;uniform vec4 mist;uniform vec3 mc;layout(location=0) out vec4 o;layout(location=1) out vec4 g;
'''+city3.NS+'''
float st(float a,float x){float k=max(fwidth(x),.001)*.8;return smoothstep(a-k,a+k,x);}
void main(){vec3 n=normalize(N);vec3 e=normalize(ey-w);if(dot(n,e)<0.)n=-n;float d=length(ey-w);bool wt=glow<-.5;if(mir>.5&&(w.z<.012||wt))discard;vec3 b=tint;if(hasT>.5)b*=texture(T,t).rgb;vec3 c;float wet=0.;
if(glow>0.)c=b*(glow>4.?1.25:1.12)+.03;
else{float k=dot(n,sun);vec3 L=mix(cs,cl,st(.16,k));vec3 A=vec3(0.);for(int i=0;i<nl;i++){vec3 q=lp[i].xyz-w;float r=length(q);float s=max(0.,1.-r/lp[i].w);s=s*s*(.42+.58*max(dot(n,q/r),0.));A+=lc[i]*(st(.10,s)*.22+st(.26,s)*.30+st(.50,s)*.26);}c=b*(L+min(A,vec3(1.1)));}
if(wt){float am=glow<-1.5?1.:0.;float z=fb(w.xy*vec2(.55,.36)+3.);float pu=am>.5?1.:smoothstep(.47,.485,z);float fr=clamp(.55+d/30.,0.,1.);wet=mix(.36,.92,pu)*fr;vec2 uv=gl_FragCoord.xy/res;float rp=am>.5?sin(w.y*3.1+vn(w.xy*.9)*7.)*.0035:0.;uv+=vec2(vn(w.xy*3.)-.5,vn(w.xy*3.+9.)-.5)*mix(.012,am>.5?.006:.0025,pu)+vec2(rp,rp*.6);vec3 r=texture(R,uv).rgb;c=mix(c*mix(1.,.72,pu),r*1.0,wet*.92);
 if(am>.5){float cr=abs(vn(w.xy*vec2(1.1,2.6))-.5);c+=fg*.30*smoothstep(.022,.008,cr)*smoothstep(26.,4.,d);}else c+=vec3(.72,.78,1.)*.14*smoothstep(.007,.002,abs(z-.477))*smoothstep(26.,5.,d);}
float f=smoothstep(fc.x,fc.y,d)*fc.z;if(glow>0.)f*=.55;c=mix(c,fg,f);if(mist.w>0.){float m=smoothstep(mist.y,mist.x,w.z+ (fb(w.xy*.18+2.)-.5)*mist.z)*mist.w*smoothstep(3.,14.,d);c=mix(c,mc,floor(m*4.+.5)/4.);}
o=vec4(c,1.);g=vec4(I+(wt?2.:0.),dot(n,vec3(.7,.31,.11)),d,wt?1.+wet:0.);}'''
CV=city3.CV.replace('flat out vec3 N','out vec3 N')
SF='''#version 330
in vec2 u;uniform mat3 B;uniform vec2 f;uniform float mir;uniform vec3 s0,s1,s2,cc,md,mcol;uniform vec4 mp;uniform sampler2D MO;layout(location=0) out vec4 o;layout(location=1) out vec4 g;
'''+city3.NS+'''
void main(){vec3 r=normalize(B*vec3(u.x*f.x,u.y*f.y,-1.));if(mir>.5)r.z=abs(r.z);float e=max(r.z,0.);vec3 c=mix(s0,s1,smoothstep(0.,.24,e));c=mix(c,s2,smoothstep(.18,.75,e));
vec2 a=vec2(atan(r.y,r.x)*38.,r.z*38.);vec2 ce=floor(a);vec2 q=fract(a)-.5-(vec2(h1(ce+5.),h1(ce+9.))-.5)*.6;float s=step(.88,h1(ce))*smoothstep(.06,.03,length(q))*smoothstep(.08,.25,e)*mp.w;c=mix(c,vec3(1.),s);
float cv=1.;vec4 mt=vec4(0.);
if(mp.x>0.){float an=acos(clamp(dot(r,normalize(md)),-1.,1.));float dd=an/mp.x;vec3 rt=normalize(cross(md,vec3(0,0,1)));vec3 up=cross(rt,md);vec2 z=vec2(dot(r,rt),dot(r,up))/mp.x;
float gl=exp(-max(dd-1.,0.)*2.6)*.85+exp(-max(dd-1.,0.)*.62)*.42;gl*=1.-smoothstep(2.22,2.75,dd)*.38;c=1.-(1.-c)*(1.-mcol*gl);
float q=exp(-pow((dd-2.25)/.030,2.))*.62+exp(-pow((dd-2.25)/.15,2.))*.14+exp(-pow((dd-3.65)/.05,2.))*.10;c=1.-(1.-c)*(1.-vec3(.66,.80,1.)*q);
if(dd<1.1)mt=texture(MO,z*.5*.994+.5);cv=smoothstep(1.2,2.7,dd);}
vec2 p=r.xy/(e+.28)*1.5;float n=fb(p*vec2(1.0,1.6)+vec2(1.7,.4)+mp.y);c=mix(c,mix(c,cc,.55),smoothstep(.50,.512,n)*mp.z*cv);c=mix(c,cc,smoothstep(.60,.612,n)*mp.z*.9*cv);c=mix(c,mt.rgb,mt.a);o=vec4(c,1.);g=vec4(-1.,9.,900.,0.);}'''
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(0,2,4));WD={}
_MT={}
def moontex():   # the cratered moon from the jump film
    c=film3.G.c
    if id(c) not in _MT:a=np.load('tex/moon.npy')[::-1];q=c.texture((a.shape[1],a.shape[0]),4,np.ascontiguousarray(a).tobytes());q.build_mipmaps();q.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);_MT[id(c)]=q
    return _MT[id(c)]
class World:
    C={};fb=None
    def __init__(s,name):   # colours are plain hex; everything below is the place's own weather
        s.sky=('FF7AA8','8A48D0','28207E');s.cloud=('DC70CC',1.);s.stars=1.;s.moon=None;s.sun=(-.45,-.62,.64);s.shade,s.light=(.72,.62,1.04),(1.12,1.04,1.24);s.fog=(45,260,.62,'8F5CE0');s.mist=None;s.L=[];s.fig=((.93,.90,1.06),(.74,.70,1.12));s.lup=None;s.ink=(.095,.07,.19)
        s.pal=None;G3.clear();SMO.clear();NID[0]=0;WD[name](s);s.L=s.L if s.pal is None else [(*q[:4],'%02X%02X%02X'%tuple(int(255*z) for z in np.clip(s.pal(hx(q[4])),0,1))) for q in s.L];c=film3.G.c;s.pr=c.program(vertex_shader=CV,fragment_shader=CF);s.sk=c.program(vertex_shader=city3.SV,fragment_shader=SF);s.ed=c.program(vertex_shader=city3.SV,fragment_shader=city3.EF);q=c.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes());s.vs=c.vertex_array(s.sk,[(q,'2f','v')]);s.ve=c.vertex_array(s.ed,[(q,'2f','v')]);s.B=[];s.raw=[];s.hole=0.;s.t=0.;TX={};s.n=0
        for key,g in G3.items():
            V=np.concatenate(g['V']);F=np.concatenate(g['F']);U=np.concatenate(g['U']).reshape(-1,4,2);I=np.concatenate(g['I']);P=V[F];n=np.cross(P[:,2]-P[:,0],P[:,3]-P[:,1]);b=np.linalg.norm(n,axis=1)<1e-9;n[b]=np.cross(P[b,1]-P[b,0],P[b,2]-P[b,0]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-12;N=np.repeat(n[:,None],4,1);o=0;vo=0
            for j,(v,f) in enumerate(zip(g['V'],g['F'])):
                if j in SMO.get(key,{}):N[o:o+len(f)]=SMO[key][j][f-vo]
                o+=len(f);vo+=len(v)
            t=[0,1,2,0,2,3];a=np.concatenate([P[:,t].reshape(-1,3),N[:,t].reshape(-1,3),U[:,t].reshape(-1,2),np.repeat(I,6)[:,None]],1).astype('f4');s.n+=len(a)//3;tx=key[0]
            if tx and tx not in TX:im=cv2.cvtColor(cv2.imread(f'tex/{tx}.png'),cv2.COLOR_BGR2RGB)[::-1];im=im if s.pal is None else (s.pal(im/255.)*255).astype(np.uint8);q=c.texture((im.shape[1],im.shape[0]),3,np.ascontiguousarray(im).tobytes(),alignment=1);q.build_mipmaps();q.anisotropy=16;q.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);TX[tx]=q
            bf=c.buffer(a.tobytes());s.raw.append((bf,float(key[2])));s.B.append((c.vertex_array(s.pr,[(bf,'3f 3f 2f 1f','v','n','q','i')]),TX.get(tx),(hx(key[1]) if s.pal is None else tuple(float(q) for q in (lambda c,p:np.clip(p/max(1e-3,p.max())*max(c),0,1) if tx else p)(hx(key[1]),s.pal(hx(key[1]))))),float(key[2])))
        if World.fb is None:
            k=1.6 if SC>=.9 else 1.5;w,h=World.sz=(int(W*k),int(H*k));mk=lambda w,h:c.framebuffer([c.texture((w,h),4,dtype='f2'),c.texture((w,h),4,dtype='f4')],c.depth_renderbuffer((w,h)));World.fb=mk(w,h);World.fr=mk(w//2,h//2);World.fe=c.framebuffer([c.texture((w,h),4)])
    def lamp(s,p,cl='FFB04A',r=5.):s.L.append((*p,r,cl))
    def go(s,f,M,B,fo,ey,mir):
        c=film3.G.c;f.use();f.clear(0,0,0,0,depth=1.);c.enable(moderngl.DEPTH_TEST);c.disable(moderngl.CULL_FACE);p=s.pr;p['M'].write((M@np.diag([1,1,-1,1.]) if mir else M).T.astype('f4').tobytes());e=np.array(ey,float)*([1,1,-1] if mir else 1);p['ey']=tuple(e);p['mir']=float(mir);p['res']=(f.width,f.height);p['T']=0;p['R']=1
        su=np.array(s.sun,float);p['sun']=tuple(su/np.linalg.norm(su));p['cs']=s.shade;p['cl']=s.light;p['fc']=s.fog[:3];p['fg']=hx(s.fog[3]);m=s.mist or (0,1,0,0,'FFFFFF');p['mist']=m[:4];p['mc']=hx(m[4])
        L=sorted(s.L,key=lambda q:np.linalg.norm(np.array(q[:3])-ey)-q[3])[:32];p['nl']=len(L);a=np.zeros((32,4),'f4');b=np.zeros((32,3),'f4')
        for i,q in enumerate(L):a[i]=q[:4];b[i]=hx(q[4])
        p['lp'].write(a.tobytes());p['lc'].write(b.tobytes())
        if not mir:World.fr.color_attachments[0].use(1)
        for va,t,ti,gl in s.B:
            p['hasT']=1. if t else 0.;p['tint']=ti;p['glow']=gl
            if t:t.use(0)
            va.render()
        k=s.sk;moontex().use(3);k['MO']=3;k['B'].write(B.T.astype('f4').tobytes());k['f']=fo;k['mir']=float(mir);k['s0'],k['s1'],k['s2']=map(hx,s.sky);k['cc']=hx(s.cloud[0]);mo=s.moon or ((0,1,.3),0.,'FFFFFF');k['md']=tuple(np.array(mo[0],float)/np.linalg.norm(mo[0]));k['mcol']=hx(mo[2]);k['mp']=(mo[1],0.,s.cloud[1],s.stars);c.depth_func='<=';s.vs.render();c.depth_func='<'
    def draw(s,M,dc=None,da=0.,ey=(0,0,0)):
        c=film3.G.c;R=s.V[:3,:3].T;fo=(18/s.lens,18/s.lens*H/W);s.go(World.fr,M,R,fo,ey,1);s.go(World.fb,M,R,fo,ey,0);World.fe.use();c.disable(moderngl.DEPTH_TEST);World.fb.color_attachments[0].use(0);World.fb.color_attachments[1].use(1);s.ed['C']=0;s.ed['D']=1;s.ed['w']=max(1,round(World.sz[1]/1080*1.35));s.ve.render();c.enable(moderngl.DEPTH_TEST)
        w,h=World.sz;x=np.frombuffer(World.fe.color_attachments[0].read(),np.uint8).reshape(h,w,4)[::-1,:,:3];x=cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
        g=np.frombuffer(World.fb.color_attachments[1].read(),np.float32).reshape(h,w,4)[::-1];g=cv2.resize(g,(W,H),interpolation=cv2.INTER_NEAREST);r=(g[...,3]>.5).astype(np.float32);s.dep=g[...,2];return x,np.stack([np.clip(g[...,3]-1,0,1)*r,r*(g[...,2]<70),np.clip(g[...,2]/200,0,1)],-1)
def world(f):WD[f.__name__]=f;return f
_o=cam3.set3
def set3w(n):
    if n[:2]=='W_':return World.C.setdefault(n,None) or World.C.__setitem__(n,World(n[2:])) or World.C[n]
    return _o(n)
cam3.set3=set3w;film3.TI['W']=film3.TI['n'];film3.LUP['W']=film3.LUP['n']
class WCam(Cam):
    """Cam, but everybody can stand behind, between and in front of things: each figure is hidden by whatever is nearer than it."""
    def frame(s,t):
        w=s.S;e,g,l,r=s.cam(t);e,g=np.array(e,float),np.array(g,float);k=s.hk;n=lambda f,i:noise(t*f,s.seed*3.1+i);D_=np.linalg.norm(g-e);e=e+np.array([n(.9,1),n(.8,2),n(1.1,3)])*.016*k;g=g+np.array([n(1.3,4),n(1.2,5),n(1.5,6)])*.010*k*D_;s.M=persp(l,W/H)@look(e,g,r);s.t=t;w.V=look(e,g,r);w.t=t;w.lens=l;im,mk=w.draw(s.M,None,0,e);im=im.copy();dep=w.dep;s.hole=0
        if s.blur:b=(s.blur(t) if callable(s.blur) else s.blur)*SC;im=cv2.GaussianBlur(im,(0,0),b)
        if s.pre:im=s.pre(im,t,s)
        F=[a.at(t) for a in s.acts]+[q if isinstance(q,list) else [q] for q in (s.props(t) if s.props else [])];kw=dict(L=w.lup or w.sun,tint=w.fig[0],tsh=w.fig[1],rimc=(1,1,1),rimd=(.75,.25,.45));GG=film3.G;s.a=np.zeros((H,W,1),np.float32);Q=[]
        for f in F:v=np.concatenate([q['v'][::11] for q in f]);Q.append((np.linalg.norm(v-e,axis=1).min(),np.median(np.linalg.norm(v-e,axis=1)),f))
        Q.sort(key=lambda q:-q[1])
        for d0,d,f in Q:
            if mk[...,0].max()>.04:q=GG.draw([f],e,g,l,roll=r,flip=True,lw=.7,**kw).astype(np.float32)/255;z=mk[...,:1]*q[...,3:]*.95;im=im*(1-z)+q[...,:3]*mk[...,:1]*.95
        for d0,d,f in Q:
            q=GG.draw([f],e,g,l,roll=r,rim=s.rim,shadow=s.shadow,**kw).astype(np.float32)/255;m=cv2.GaussianBlur((dep>d0*.4+d*.6-.25).astype(np.float32),(0,0),.6)[...,None]
            if GG.sha is not None and s.shadow:sh=GG.sha.astype(np.float32)/255*mk[...,1]*(1-s.a[...,0]);im=im*(1-sh[...,None]*s.shadow*np.array([1.,.95,.72]))
            im=im*(1-q[...,3:]*m)+q[...,:3]*m;s.a=np.maximum(s.a,q[...,3:]*m)
        if s.post:im=s.post(im,t,s)
        return np.clip(im,0,1)
