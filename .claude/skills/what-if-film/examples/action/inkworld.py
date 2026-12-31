"""INKED WORLD.  A second look for the action kit: low burning sunset, half of everything in shadow, scratched stone, rough brush lines,
rolling dust.  Import this instead of opening/act.  Nothing in the first look is changed."""
import act,live,city3,world as _w
act.CRM_,act.CR2,act.PLM,act.PL2,act.SCA,act.GLD_,act.DRK,act.EYE_,act.WIN=('F3E7D2',0.),('DCCBB2',0.),('3A3358',0.),('4B4370',0.),('6B5C66',0.),('C2A886',0.),('1C1530',0.),('FFF3D6',2.),('FFC878',2.)
import numpy as np
def quads2(P,g,ix=None):   # as before, but every face also knows its own size in metres, so stone can be drawn on it
    q=P[:,act.FI].reshape(-1,4,3);n=np.cross(q[:,2]-q[:,0],q[:,3]-q[:,1]);L=np.linalg.norm(n,axis=1)[:,None];n=n/(L+1e-12);ce=np.repeat(P.mean(1),6,0);f=((q.mean(1)-ce)*n).sum(1)<0;n[f]*=-1;t=[0,1,2,0,2,3];N=len(q)
    e1=(np.linalg.norm(q[:,1]-q[:,0],axis=1)+np.linalg.norm(q[:,2]-q[:,3],axis=1))/2;e2=(np.linalg.norm(q[:,3]-q[:,0],axis=1)+np.linalg.norm(q[:,2]-q[:,1],axis=1))/2;sd=np.tile(np.array([0,0,1,1,1,1],bool),len(P));a_=np.where(sd,e2,e1);b_=np.where(sd,e1,e2);z=e1*0
    U=np.where(sd[:,None],np.stack([z,z,a_,a_],1),np.stack([z,a_,a_,z],1));V=np.where(sd[:,None],np.stack([z,b_,b_,z],1),np.stack([z,z,b_,b_],1));ix=np.arange(len(P)) if ix is None else ix;h=np.repeat((ix*7+3)%61,6)*1000.
    a=np.zeros((N*6,11),'f4');a[:,:3]=q[:,t].reshape(-1,3);a[:,3:6]=np.repeat(n,6,0);a[:,6]=U[:,t].reshape(-1);a[:,7]=V[:,t].reshape(-1);a[:,8]=np.repeat(a_,6);a[:,9]=np.repeat(b_+h,6);a[:,10]=np.repeat(np.repeat(g,6),6);return a
def mesh2(s,R=None,T=None,keep=None,own=None,k=1.):
    P=s.P-s.C[:,None]
    if R is not None:P=np.einsum('nij,nkj->nki',R,P)
    P=P*(k[:,None,None] if isinstance(k,np.ndarray) else k)+(s.C if T is None else T)[:,None];g=s.g if own is None else np.where(own,s.g*0+np.arange(s.N)*1.7+7000.,s.g);out=[]
    for i,c in enumerate(s.K):
        m=s.ci==i
        if keep is not None:m=m&keep
        if m.any():out.append((c,quads2(P[m],g[m],np.nonzero(m)[0])))
    return out
act.quads_=quads2;act.Blk.mesh=mesh2
def up2(s,h,g,a):c=live.film3.G.c;bf=c.buffer(a.tobytes());return (c.vertex_array(s.pr,[(bf,'3f 3f 4f 1f','v','n','q','i')]),None,act.hx(h),g),(bf,g),c.vertex_array(live.film3.G.d,[(bf,'3f 32x','v')])
act.AWorld.up=up2
# ---------------------------------------------------------------- shaders
_w.CV=_w.CV.replace('in vec2 q;','in vec4 q;').replace('out vec2 t;','out vec2 t;out vec4 t4;').replace('t=q;','t=q.xy;t4=q;')
F=live._CF
def sub(a,b):
    global F
    assert F.count(a)==1,(F.count(a),a[:60]);F=F.replace(a,b)
sub("in vec2 t;","in vec2 t;in vec4 t4;uniform float bo;")
sub("void main(){vec3 n=","""float hat(vec2 p,float an,float px,float sp,float wd){float c=cos(an),s=sin(an);p=vec2(c*p.x+s*p.y,-s*p.x+c*p.y);float lv=exp2(floor(log2(1./max(px*sp,1e-5))));p*=lv;float x=p.x+(vn(p*vec2(.4,.14))-.5)*.75;float f=abs(fract(x)-.5);float w=wd*(.35+1.3*vn(vec2(floor(x)*3.1,p.y*.30)));float k=max(fwidth(x),.02);return (1.-smoothstep(w-k*.6,w+k*.6,f))*step(.34,vn(vec2(floor(x)*7.7,p.y*.16+3.)));}
void main(){vec3 n=""")
sub("float f=smoothstep(fc.x,fc.y,d)*fc.z;","""float ru=glow<-.15?0.:1.;bool bl=glow<=0.&&(glow>-.05||glow<-.15)&&!wt&&t4.z>0.;
if(bl){float se=floor(t4.w/1000.+.0005);vec2 sz=vec2(t4.z,t4.w-se*1000.),uv=t4.xy,h=uv+vec2(se*13.7,se*5.3+I*.013);float px=max(length(vec2(dFdx(uv.x),dFdy(uv.x))),length(vec2(dFdx(uv.y),dFdy(uv.y))));px=clamp(px,.0008,3.);
 float lum=dot(b,vec3(.33)),pale=smoothstep(.42,.6,lum),near=(1.-smoothstep(.05,.16,px))*ru;float ka=dot(n,sun);
 float sdw=min(sh(s1,m1,w+n*.035,.0006),sh(s2,m2,w+n*.035,.0012));float lit=min(st(.16,ka),sdw);vec3 ink=vec3(.07,.045,.115);float K=0.;
 float big=fb(h*.16+2.),mid_=fb(h*.7+5.),fi=vn(h*5.3);c*=mix(1.,mix(.80,1.05,smoothstep(.40,.44,big)),pale)*(1.-.10*step(.60,mid_)*pale);                       // washes
 float run=vn(vec2(h.x*2.6,h.y*.16))*smoothstep(sz.y*1.1,0.,sz.y-uv.y)*pale;c*=1.-.26*ru*smoothstep(.60,.63,run);                                               // rain stains from the top
 if(min(sz.x,sz.y)>1.1&&ru>.5){float r=floor(uv.y/1.15);float bx=(uv.x+step(.5,fract(r*.5))*1.25)/2.5;float a=min(abs(fract(uv.y/1.15+.5)-.5)*1.15,abs(fract(bx+.5)-.5)*2.5);a+=(vn(h*2.3)-.5)*.10;float on=step(.44,vn(vec2(floor(bx)*3.3+se,r*2.7)+uv*.35));K=max(K,(1.-smoothstep(max(.030,px*.7),max(.05,px*1.6),a))*on*near*.85);float sto=h1(vec2(floor(bx)+se,r));c*=1.-pale*near*.13*step(.70,sto)+pale*near*.06*step(sto,.2);}   // courses of stone, half worn away
 float cr=abs(fb(h*.42+vec2(mid_*1.3,big*2.))-.5);cr/=max(fwidth(cr),2e-5);K=max(K,ru*(1.-smoothstep(.7,1.9+1.2*fi,cr))*step(.50,vn(h*.21+8.))*(1.-smoothstep(.10,.5,px)));                      // cracks
 float ed=min(min(uv.x,sz.x-uv.x),min(uv.y,sz.y-uv.y));float nick=(mid_-.34)*.55+(fi-.5)*.16;float wn=step(ed,nick*min(1.,min(sz.x,sz.y)*.5));c=mix(c,c*mix(vec3(.62,.58,.66),vec3(1.18,1.12,1.04),lit),wn*.75*near*pale);K=max(K,(1.-smoothstep(px*.6,px*1.9,abs(ed-nick)))*near*.8*step(.02,nick)*step(.42,vn(h*1.7+4.)));   // chipped edges
 float pd=clamp(2.*d/res.x,.0008,3.);float sp=mix(8.5,7.,pale);float cl_=smoothstep(.0045,.011,px);float tone=lit*(1.-smoothstep(.16,.50,ka+(mid_-.5)*.45));float h1_=hat(h,.72,pd,sp,.17);K=max(K,h1_*smoothstep(.25,.6,tone+.2*(1.-lit)*0.)*lit*.9);                              // hatching where light gives out
 float foot=smoothstep(.45,0.,uv.y/max(sz.y,.1)+(mid_-.5)*.5);K=max(K,hat(h+7.,-.62,pd,sp*1.2,.15)*foot*lit*.8*step(.5,pale)*cl_);
 float nd=(1.-smoothstep(.004,.013,px))*ru;float pt=fb(h*2.1+1.);c*=1.-.20*step(pt,.33)*nd*pale;K=max(K,(1.-smoothstep(.6,1.7,abs(pt-.33)/max(fwidth(pt),2e-5)))*nd*pale*.75*step(.40,vn(h*1.3+21.)));   // pits and flakes up close
 K=max(K,hat(h+5.,1.22,pd,7.,.12)*step(.50,vn(h*.8+11.)+.12*(fi-.5))*nd*lit*pale*.62);K=max(K,hat(h+9.,.30,pd,8.,.13)*smoothstep(.55,.0,ed)*nd*lit*pale*.8);                              // old scratches, worn rims
 c=mix(c,ink,K*mix(.88,.70,1.-lit));
 float bnc=max(-n.z,0.)*.55+max(0.,.35-w.z*.012)*.5;c+=(1.-lit)*b*fg*bnc*.75;                                                                                          // the glow comes back up off the water
 float sc=hat(h+3.,.72,pd,sp*1.15,.13)*(1.-lit)*smoothstep(.45,.62,mid_+.12*vn(h*.3));c=mix(c,c*1.75+fg*.10,sc*.75*pale);}
if(wt){float a1=vn(vec2(w.x*.33,w.y*1.15)+vec2(0.,bo*.35))*.6+vn(vec2(w.x*.9,w.y*3.1)+bo*.2)*.4;float fr=smoothstep(4.,60.,d);float gl=smoothstep(.66-.10*fr,.675-.10*fr,a1);c=mix(c,vec3(.075,.05,.13)*1.6,.30);c=mix(c,fg*1.18+vec3(.10,.07,.02),gl*(.35+.55*fr));float dk=smoothstep(.35,.34,vn(vec2(w.x*.5,w.y*2.2)+30.));c*=1.-.38*dk;}
float f=smoothstep(fc.x,fc.y,d)*fc.z;f*=mix(1.18,.78,clamp(w.z/60.,0.,1.));f=min(f,.93);""")
# the mirror is broken water, not glass
sub("wet=mix(.36,.92,pu)*fr;","wet=mix(.24,.60,pu)*fr;");sub("*mix(.012,am>.5?.006:.0025,pu)","*mix(.03,am>.5?.028:.02,pu)")
live._CF=F
S_=_w.SF
a="vec3 c=mix(s0,s1,smoothstep(0.,.24,e));c=mix(c,s2,smoothstep(.18,.75,e));";assert S_.count(a)==1
S_=S_.replace(a,"float az0=atan(r.y,r.x);float ee=e+(fb(vec2(az0*2.2,e*5.))-.5)*.16;vec3 c=mix(s0,s1,smoothstep(.02,.40,ee));c=mix(c,s1*vec3(.62,.46,.62),smoothstep(.40,.60,ee));c=mix(c,s2,smoothstep(.47,.80,ee));vec3 sd=normalize(vec3(-.52,.84,.07));float sg=dot(r,sd);c=mix(c,vec3(1.,.80,.46),smoothstep(.72,1.,sg)*.62*smoothstep(.62,.05,e));")
a="float lo=smoothstep(.62,.10,e);";assert S_.count(a)==1;S_=S_.replace(a,"float lo=smoothstep(.80,.16,e);")
a="c=mix(c,mix(cc,vec3(1.,.98,.86),.75),";assert S_.count(a)==1;S_=S_.replace(a,"c=mix(c,mix(cc,vec3(1.,.78,.46),.60),")
S_=S_.replace("c=mix(c,mt.rgb,mt.a);","{float az2=atan(r.y,r.x);float b1=fb(vec2(az2*2.6+3.,e*17.+.5*sin(az2*3.)));float b2=vn(vec2(az2*46.,e*300.));float db=smoothstep(.555,.60,b1+(b2-.5)*.10)*smoothstep(.03,.14,e)*smoothstep(.70,.30,e);c=mix(c,mix(s2,s1,.30),db*.62);}c=mix(c,mt.rgb,mt.a);")   # dark dry-brushed bars of cloud
_w.SF=S_
EF2='''#version 330
in vec2 u;uniform sampler2D C,D;uniform float w,bo;out vec4 o;
'''+city3.NS+'''
void main(){ivec2 z=textureSize(D,0)-1;vec2 fp=gl_FragCoord.xy*1080./float(z.y+1);float S=float(z.y+1)/1080.;
vec2 wob=(vec2(vn(fp*.030+bo*17.),vn(fp*.030+40.+bo*17.))-.5)*5.2+(vec2(vn(fp*.15+bo*31.),vn(fp*.15+70.+bo*31.))-.5)*2.4;ivec2 p=clamp(ivec2(gl_FragCoord.xy+wob*S),ivec2(0),z);vec4 a=texelFetch(D,p,0);float la=log(a.z),e=0.,e2=0.;
float W=w*(.55+1.9*pow(vn(fp*.017+bo*9.),1.4)+.5*(vn(fp*.21)-.5));
for(int k=1;k<=4;k++){if(float(k)>W+.999)break;float q=clamp(W-float(k)+1.,0.,1.);for(int i=0;i<4;i++){ivec2 d=(i==0?ivec2(1,0):i==1?ivec2(0,1):i==2?ivec2(1,1):ivec2(1,-1))*k;if(i>1&&k>1)continue;vec4 b=texelFetch(D,clamp(p+d,ivec2(0),z),0),c=texelFetch(D,clamp(p-d,ivec2(0),z),0);
 float m=min(a.z,min(b.z,c.z));float lap=abs(log(b.z)+log(c.z)-2.*la);float far=clamp(1.15-m/420.,.16,1.);e=max(e,q*clamp((lap-.014*float(k))*40.,0.,1.)*far);
 if(m<330.&&(abs(a.x-b.x)>.002||abs(a.x-c.x)>.002)&&a.x!=-1.)e2=max(e2,.92*far*step(float(k),W*clamp(1.4-m/170.,.3,1.)));if(m<210.&&(abs(a.y-b.y)>.18||abs(a.y-c.y)>.18))e2=max(e2,.8*far*step(float(k),W*clamp(1.-m/300.,.34,1.)*.75));}}
e2*=smoothstep(.20,.34,vn(fp*vec2(.060,.045)+bo*5.));e=max(e,e2);
o=vec4(mix(texelFetch(C,ivec2(gl_FragCoord.xy),0).rgb,vec3(.055,.035,.095),e*.96),1.);}'''
city3.EF=EF2
_go,_dr=_w.World.go,_w.World.draw
def draw(s,*a,**k):
    b=float(int(s.t*30)//4%7);s.ed['bo']=b*.131;s.pr['bo']=float(s.t);return _dr(s,*a,**k)
_w.World.draw=draw
from opening import *
import fx,functools,moderngl
fx.quads_=quads2
FS_=live.film3.G   # his own light: warm rim, cool dark side
_paint=FS_.paint;WARM=(1.,.74,.42)
def paint(*a,**k):
    flip=k.get('flip')
    if flip:return np.zeros((H,W,4),np.uint8)   # broken water: nobody's face in it
    k.setdefault('rimc',WARM);k.setdefault('rimd',(-.86,-.10,.42));q=_paint(*a,**k)
    if flip:return q
    r=np.random.default_rng(int(paint.t*30)//4%7);S=SC;g=lambda s_,am:cv2.resize(cv2.GaussianBlur(r.normal(size=(int(1080/s_)+2,int(1920/s_)+2)).astype(np.float32),(0,0),1.1),(W,H),interpolation=cv2.INTER_CUBIC)*am*S;yy,xx=np.mgrid[:H,:W].astype(np.float32);return cv2.remap(q,xx+g(26,2.7)+g(7,.9),yy+g(26,2.7)+g(7,.9),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
paint.t=0.;FS_.paint=paint
@world
def kurenai(w):   # the same drowned city, one hour before dark
    w.sky=('F7A046','C2481C','150B24');w.cloud=('E27A36',.9);w.stars=0.;w.sun=(-.80,-.53,.31);w.shade,w.light=(.235,.185,.40),(1.13,.98,.80);w.fog=(70,470,.80,'C9602A');w.fig=((1.10,.99,.86),(.60,.47,.66));w.box=(0,20,120);w.lup=(-.88,-.40,.34)
    quad(('','20173A',-2.,0),[(-1300,-1300,0),(1300,-1300,0),(1300,1300,0),(-1300,1300,0)])
def _far():return lowtown(7,46,70,260,skyline(3,130,100,560),act._near).done().mesh()
STAT['kurenai']=_far
def cam2(a,bl,c,bx=(0,20,120),wn='W_kurenai',**k):
    k.setdefault('hk',.35);k.setdefault('rim',.20);f=ACam(wn,a,c,blocks=bl,box=bx,seed=5,**k);o=f.frame
    def fr(t):paint.t=t;return o(t)
    f.frame=fr;return f
# ---------------------------------------------------------------- dust that rolls
DF_='''#version 330
in vec2 u;uniform sampler2D D;uniform mat3 B;uniform vec2 f;uniform vec3 ey,sun,fg;uniform vec2 res;uniform int n;uniform vec4 P[110];uniform vec4 Q[110];uniform vec2 rg;out vec4 o;
'''+city3.NS+'''
float fld(vec2 q,float s){return 1.-length(q)*1.18+(vn(q*1.5+s)-.5)*.62+(vn(q*3.4+s*2.)-.5)*.42+(vn(q*8.+s)-.5)*.17;}
void main(){vec3 r=B*vec3(u.x*f.x,u.y*f.y,-1.);float rl=length(r);r/=rl;float sd=texture(D,u*.5+.5).b;vec3 rt=normalize(cross(r,vec3(0,0,1))),up=cross(rt,r);float best=1e9;float PX=.001;vec3 C=vec3(0);float A=0.;
for(int i=0;i<n;i++){vec3 oc=P[i].xyz-ey;float tc=dot(oc,r);if(tc<.4||tc<rg.x||tc>rg.y)continue;vec3 off=(r*tc-oc)/P[i].w;vec2 q=vec2(dot(off,rt),dot(off,up));if(dot(q,q)>2.2)continue;q.y*=1.12;float s=Q[i].x+Q[i].y*.10;float v=fld(q,s)-Q[i].z;if(v<=0.)continue;float zz=tc-P[i].w*sqrt(min(v,1.))*.75;if(zz>sd+P[i].w*.12||zz>best)continue;
 best=zz;vec2 l2=normalize(vec2(dot(sun,rt),dot(sun,up)));float v2=fld(q+l2*.16,s);vec3 N=normalize(off+(-r)*sqrt(max(0.,1.05-dot(q,q))));float k=dot(N,sun)*.95+(v-v2+Q[i].z)*2.7+(vn(q*13.+s)-.5)*.18-.20;{float nr=smoothstep(16.,5.,tc);k+=((vn(q*vec2(3.1,4.6)+s)-.5)*1.05+(vn(q*8.5+s)-.5)*.40)*nr-.12*nr;}
 vec3 li=vec3(.97,.80,.58),l2_=vec3(.86,.62,.43),mi=vec3(.60,.37,.31),da=vec3(.27,.17,.28);C=k>.62?li:k>.30?l2_:k>.0?mi:da;C=mix(C,da*.9,step(.62,fract((q.x*.8+q.y)*9.+vn(q*3.)*1.4))*step(.02,k)*step(k,.34)*.6);{vec2 hq=vec2(q.x*.80+q.y*.60,-q.x*.60+q.y*.80);float hh=abs(fract(hq.y*13.+vn(q*2.5)*1.1)-.5);C=mix(C,mix(C,mi,.75),(1.-smoothstep(.10,.16,hh))*step(.46,vn(vec2(hq.x*3.2,floor(hq.y*13.)*3.7+s)))*step(.30,k)*step(k,.80)*smoothstep(30.,8.,tc));}
 float px=fwidth(q.x)+.0005;float br=step(.36,vn(q*3.7+s*3.));C=mix(C,vec3(.07,.04,.11),(1.-smoothstep(.020,.045,v))*br*.92);C=mix(C,fg*1.05,smoothstep(40.,260.,tc)*.7);A=1.;}
o=vec4(C,A);}'''
class Dust:   # L: (centre, how many, t0, final size, spread xyz, push xyz, seconds to swell, life, seed)
    def __init__(s,L):
        R=[]
        for c,n,t0,r1,sp,v,g,life,sd in L:
            r=np.random.default_rng(sd)
            for i in range(n):k=r.uniform(.55,1.25);R.append([*(np.array(c,float)+r.uniform(-1,1,3)*np.array(sp)),r1*k,t0+r.uniform(0,.22)*g,g*r.uniform(.8,1.3),life*r.uniform(.8,1.2),r.uniform(0,60),*(np.array(v,float)*r.uniform(.5,1.3)+r.normal(size=3)*np.linalg.norm(v)*.18)])
        s.R=np.array(R)
    def draw(s,im,t,cam,rg=(0,1e9)):
        R=s.R;u=t-R[:,4];on=(u>0)&(u<R[:,6])
        if not on.any():return im
        R=R[on];u=u[on];gr=1-np.exp(-u/R[:,5]*1.9);dr=(1-np.exp(-u*1.3))/1.3;P=R[:,:3]+R[:,8:11]*dr[:,None];rad=R[:,3]*(.18+.82*gr);P[:,2]=np.maximum(P[:,2],rad*.12);th=np.clip((u/R[:,6]-.55)/.45,0,1)*1.1;d=np.linalg.norm(P-cam.e,axis=1);k=np.argsort(d)[:110];P,rad,th,sd,u=P[k],rad[k],th[k],R[k,7],u[k]
        c=FS_.c
        if not hasattr(Dust,'p'):Dust.p=c.program(vertex_shader=city3.SV,fragment_shader=DF_);q=c.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes());Dust.v=c.vertex_array(Dust.p,[(q,'2f','v')]);Dust.f=c.framebuffer([c.texture((int(W*1.25),int(H*1.25)),4)])
        p=Dust.p;w=cam.S
        def st(n,v):
            if n in p:p[n]=v
        Dust.f.use();Dust.f.clear(0,0,0,0);c.disable(moderngl.DEPTH_TEST);_w.World.fb.color_attachments[1].use(1);st('D',1);p['B'].write(w.V[:3,:3].astype('f4').tobytes());st('f',(18/cam.l,18/cam.l*H/W));st('ey',tuple(cam.e));su=np.array(w.sun,float);st('sun',tuple(su/np.linalg.norm(su)));st('fg',hx(w.fog[3]));st('n',len(P));st('rg',rg)
        a=np.zeros((110,4),'f4');b=a.copy();a[:len(P),:3]=P;a[:len(P),3]=rad;b[:len(P),0]=sd;b[:len(P),1]=u;b[:len(P),2]=th;p['P'].write(a.tobytes());p['Q'].write(b.tobytes());Dust.v.render();c.enable(moderngl.DEPTH_TEST)
        x=np.frombuffer(Dust.f.color_attachments[0].read(),np.uint8).reshape(int(H*1.25),int(W*1.25),4)[::-1];x=cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255;return im*(1-x[...,3:])+x[...,:3]
def grade(im):   # paper and pigment
    g=im.mean(-1,keepdims=True);im=np.clip(g+(im-g)*1.04,0,1);r=np.random.default_rng(7);n=grade.n if hasattr(grade,'n') else None
    if n is None or n.shape[0]!=H:n=grade.n=(cv2.resize(cv2.GaussianBlur(r.normal(size=(540,960)).astype(np.float32),(0,0),.8),(W,H))*.028)[...,None]
    yy,xx=np.mgrid[:H,:W];d=np.hypot((xx-W/2)/(W*.62),(yy-H/2)/(H*.68));return np.clip(im*(1+n)*(1-.26*np.clip(d-.6,0,1))[...,None],0,1)
