"""The night block drawn live, every frame: free lens, clean ink lines, and a wet road that is a true mirror (the whole
street is drawn a second time, upside down, and laid into the puddles)."""
import pickle,os
from cam3 import *
import cam3
CV='''#version 330
in vec3 v;in vec3 n;in vec2 q;in float i;uniform mat4 M;out vec3 w;flat out vec3 N;out vec2 t;flat out float I;void main(){w=v;N=n;t=q;I=i;gl_Position=M*vec4(v,1.);}'''
NS='''float h1(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return vn(p)*.55+vn(p*2.1+7.)*.28+vn(p*4.3+3.)*.17;}'''
CF='''#version 330
in vec3 w;flat in vec3 N;in vec2 t;flat in float I;uniform sampler2D T;uniform sampler2D R;uniform float hasT;uniform vec3 tint;uniform float glow;uniform vec3 ey;uniform float mir;uniform vec2 res;layout(location=0) out vec4 o;layout(location=1) out vec4 g;
'''+NS+'''
float st(float a,float x){float k=max(fwidth(x),.001)*.8;return smoothstep(a-k,a+k,x);}
void main(){vec3 n=N;vec3 e=normalize(ey-w);if(dot(n,e)<0.)n=-n;float d=length(ey-w);bool gr=N.z>.9&&w.z<.24;if(mir>.5&&gr)discard;vec3 b=tint;if(hasT>.5)b*=texture(T,t).rgb;vec3 c;float wet=0.;
if(glow>0.)c=b*(glow>4.?1.25:1.10)+.03;
else{float k=dot(n,normalize(vec3(-.45,-.62,.64)));vec3 L=mix(vec3(.72,.62,1.04),vec3(1.12,1.04,1.24),st(.18,k));
 float ax=abs(w.x),cr=smoothstep(20.,24.,w.y)*smoothstep(45.,41.,w.y);float s=exp(-abs(ax-10.6)/2.8)*exp(-max(w.z-1.2,0.)/2.6)*(1.-cr*.7);s*=.55+.45*max(dot(n,normalize(vec3(sign(w.x)*(ax>11.9?-1.:1.),0.,.7))),0.)+.3*float(gr);
 float hh=h1(vec2(floor(w.y/6.5),sign(w.x)));vec3 lc=hh<.45?vec3(1.,.72,.34):hh<.75?vec3(1.,.42,.66):vec3(.30,.86,1.);L+=lc*(st(.22,s)*.34+st(.46,s)*.42);
 L*=mix(1.,.86,smoothstep(8.,40.,w.z));c=b*L;}
if(gr&&w.z<.1){float z=fb(w.xy*vec2(.30,.20)+3.);float pu=smoothstep(.485,.50,z);float fr=clamp(.55+d/40.,0.,1.);wet=mix(.42,.90,pu)*fr;vec2 uv=gl_FragCoord.xy/res;uv+=vec2(vn(w.xy*3.)-.5,vn(w.xy*3.+9.)-.5)*mix(.012,.0025,pu);vec3 r=texture(R,uv).rgb;c=mix(c*mix(1.,.72,pu),r*1.02,wet*.92);c+=vec3(.72,.78,1.)*.16*smoothstep(.007,.002,abs(z-.492))*smoothstep(30.,6.,d);}
float f=smoothstep(45.,260.,d)*.62;c=mix(c,vec3(.56,.36,.88),f);o=vec4(c,1.);g=vec4(I+(gr?2.:0.),dot(N,vec3(.7,.31,.11)),d,gr&&w.z<.1?1.+wet:0.);}'''
SV='#version 330\nin vec2 v;out vec2 u;void main(){u=v;gl_Position=vec4(v,.99999,1.);}'
SF='''#version 330
in vec2 u;uniform mat3 B;uniform vec2 f;uniform float mir;layout(location=0) out vec4 o;layout(location=1) out vec4 g;
'''+NS+'''
void main(){vec3 r=normalize(B*vec3(u.x*f.x,u.y*f.y,-1.));if(mir>.5)r.z=abs(r.z);float e=max(r.z,0.);vec3 c=mix(vec3(1.,.46,.66),vec3(.52,.28,.82),smoothstep(0.,.22,e));c=mix(c,vec3(.16,.13,.50),smoothstep(.18,.75,e));
vec2 p=r.xy/(e+.28)*1.5;float n=fb(p*1.3+vec2(1.7,.4));c=mix(c,vec3(.42,.24,.76),smoothstep(.50,.512,n)*.8);c=mix(c,vec3(.86,.44,.80),smoothstep(.60,.612,n)*.85*smoothstep(.95,.3,e));
vec2 a=vec2(atan(r.y,r.x)*38.,r.z*38.);vec2 ce=floor(a);vec2 q=fract(a)-.5-(vec2(h1(ce+5.),h1(ce+9.))-.5)*.6;float s=step(.90,h1(ce))*smoothstep(.055,.03,length(q))*smoothstep(.12,.3,e)*(1.-smoothstep(.50,.51,n));c=mix(c,vec3(1.),s);o=vec4(c,1.);g=vec4(-1.,9.,900.,0.);}'''
EF='''#version 330
in vec2 u;uniform sampler2D C,D;uniform float w;out vec4 o;
void main(){ivec2 p=ivec2(gl_FragCoord.xy),z=textureSize(D,0)-1;vec4 a=texelFetch(D,p,0);float e=0.;float la=log(a.z);
for(int k=1;k<=int(w);k++)for(int i=0;i<4;i++){ivec2 d=(i==0?ivec2(1,0):i==1?ivec2(0,1):i==2?ivec2(1,1):ivec2(1,-1))*k;if(i>1&&k>1)continue;vec4 b=texelFetch(D,clamp(p+d,ivec2(0),z),0),c=texelFetch(D,clamp(p-d,ivec2(0),z),0);
 float m=min(a.z,min(b.z,c.z));float lap=abs(log(b.z)+log(c.z)-2.*la);float far=clamp(1.15-m/80.,.16,1.);e=max(e,clamp((lap-.014*float(k))*40.,0.,1.)*far);
 if(m<70.&&(abs(a.x-b.x)>.002||abs(a.x-c.x)>.002)&&a.x!=-1.)e=max(e,.92*far*step(float(k),w*clamp(1.4-m/40.,.3,1.)));if(m<42.&&(abs(a.y-b.y)>.18||abs(a.y-c.y)>.18))e=max(e,.75*far*step(float(k),w*.6));}
o=vec4(mix(texelFetch(C,p,0).rgb,vec3(.095,.07,.19),e*.94),1.);}'''
class City:
    fb=None
    def __init__(s,k):
        s.k=k;s.t=0.;c=G.c;s.pr=c.program(vertex_shader=CV,fragment_shader=CF);s.sk=c.program(vertex_shader=SV,fragment_shader=SF);s.ed=c.program(vertex_shader=SV,fragment_shader=EF);q=c.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes());s.vs=c.vertex_array(s.sk,[(q,'2f','v')]);s.ve=c.vertex_array(s.ed,[(q,'2f','v')]);s.B=[];s.hole=0.
        TX={}
        for key,a in pickle.load(open(f'pl/city{k}.pkl','rb')).items():
            tx=key[0]
            if tx and tx not in TX:im=cv2.cvtColor(cv2.imread(f'tex/{tx}.png'),cv2.COLOR_BGR2RGB)[::-1];t=c.texture((im.shape[1],im.shape[0]),3,np.ascontiguousarray(im).tobytes(),alignment=1);t.build_mipmaps();t.anisotropy=16;t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);TX[tx]=t
            s.B.append((c.vertex_array(s.pr,[(c.buffer(a.tobytes()),'3f 3f 2f 1f','v','n','q','i')]),TX.get(tx),tuple(int(key[1][j:j+2],16)/255 for j in(0,2,4)),float(key[2])))
        if City.fb is None:
            k=1.6 if SC>=.9 else 1.5;w,h=City.sz=(int(W*k),int(H*k));mk=lambda w,h:c.framebuffer([c.texture((w,h),4,dtype='f2'),c.texture((w,h),4,dtype='f4')],c.depth_renderbuffer((w,h)));City.fb=mk(w,h);City.fr=mk(w//2,h//2);City.fe=c.framebuffer([c.texture((w,h),4)])
    def go(s,f,M,B,fo,ey,mir):
        c=G.c;f.use();f.clear(0,0,0,0,depth=1.);c.enable(moderngl.DEPTH_TEST);c.disable(moderngl.CULL_FACE);p=s.pr;p['M'].write((M@np.diag([1,1,-1,1.]) if mir else M).T.astype('f4').tobytes());e=np.array(ey,float)*([1,1,-1] if mir else 1);p['ey']=tuple(e);p['mir']=float(mir);p['res']=(f.width,f.height);p['T']=0;p['R']=1
        if not mir:City.fr.color_attachments[0].use(1)
        for va,t,ti,gl in s.B:
            p['hasT']=1. if t else 0.;p['tint']=ti;p['glow']=gl
            if t:t.use(0)
            va.render()
        k=s.sk;k['B'].write(B.T.astype('f4').tobytes());k['f']=fo;k['mir']=float(mir);c.depth_func='<=';s.vs.render();c.depth_func='<'
    FI=((-10.4,12,.3,1.3),(-9.2,14.5,.2,.9),(10,54,.3,1.4),(8.6,56.5,.2,1.),(5.6,34,.0,1.))
    def fire(s,x,M,dep,ey):   # flames: three licking layers, redrawn every frame, mirrored in the road
        t=s.t
        for mir in(1,0):
            for j,(X,Y,Z,k) in enumerate(City.FI):
                d=np.linalg.norm(np.array([X,Y,Z+1])-np.array(ey));p=M@np.array([X,Y,(-Z if mir else Z),1.])
                if p[3]<2.5:continue
                cx,cy,u=(p[0]/p[3]+1)*960,(1-p[1]/p[3])*540,float(s.lens/36*1920/p[3])*k
                if not -400<cx<2300 or u<6:continue
                def f(c):
                    for hh,ww,cl in((3.0,1.35,'FF4A2E'),(2.2,1.0,'FF9A2E'),(1.3,.62,'FFE66A')):
                        L=[];Rr=[]
                        for q in np.linspace(0,1,15):
                            w=ww*(1-q)**.75*(1+.25*math.sin(q*9-t*13+j*2));o=.30*q*math.sin(q*6-t*10+j)+.10*math.sin(t*17+j);yy=q*hh*(1+.12*math.sin(t*11+j*3+ww*5))*(-1 if mir else 1);L.append((cx+(o-w)*u,cy-yy*u));Rr.append((cx+(o+w)*u,cy-yy*u))
                        z=poly(L+Rr[::-1]);c.drawPath(z,fillp(cl,.55 if mir else 1.));0 if mir or cl!='FF4A2E' else c.drawPath(z,strk(INK,max(1.5,u*.05)))
                y=over(x,f);m=(dep>d-1.2)[...,None];x=np.where(m,y,x)
        return x.astype(np.float32)
    def draw(s,M,dc=None,da=0.,ey=(0,0,0)):
        c=G.c;R=s.V[:3,:3].T;fo=(18/s.lens,18/s.lens*H/W)
        s.go(City.fr,M,R,fo,ey,1);s.go(City.fb,M,R,fo,ey,0)
        City.fe.use();c.disable(moderngl.DEPTH_TEST);City.fb.color_attachments[0].use(0);City.fb.color_attachments[1].use(1);s.ed['C']=0;s.ed['D']=1;s.ed['w']=max(1,round(City.sz[1]/1080*1.35));s.ve.render();c.enable(moderngl.DEPTH_TEST)
        w,h=City.sz;x=np.frombuffer(City.fe.color_attachments[0].read(),np.uint8).reshape(h,w,4)[::-1,:,:3];x=cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
        g=np.frombuffer(City.fb.color_attachments[1].read(),np.float32).reshape(h,w,4)[::-1];g=cv2.resize(g,(W,H),interpolation=cv2.INTER_NEAREST);r=(g[...,3]>.5).astype(np.float32);fl=((g[...,0]>1.5)&(g[...,2]<70)).astype(np.float32);x=s.fire(x,M,g[...,2],ey) if s.k else x;return x,np.stack([np.clip(g[...,3]-1,0,1)*r,fl,np.clip(g[...,2]/200,0,1)],-1)
_old=cam3.set3;CT={}
def set3c(n):
    if n[:3] in('n_c','n_w') and n!='n_wide':
        k=int(n[:3]=='n_w');CT.setdefault(k,None) or CT.__setitem__(k,City(k));return CT[k]
    return _old(n)
cam3.set3=set3c
