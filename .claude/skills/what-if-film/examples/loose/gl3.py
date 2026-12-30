"""Draws solid bodies the comic way: flat colour, one hard shadow edge, cast shadows, true smooth outlines."""
import moderngl,numpy as np,skia,math,cv2
from sculpt import *
from rig import *
VS='#version 330\nin vec3 v;in vec3 n;in vec3 r;uniform mat4 M;uniform mat4 S;out vec3 N;out vec3 P;out vec3 Rr;out vec4 Q;void main(){N=n;P=v;Rr=r;Q=S*vec4(v,1);gl_Position=M*vec4(v,1);}'
FS='''#version 330
in vec3 N;in vec3 P;in vec3 Rr;in vec4 Q;uniform vec3 base;uniform vec3 shade;uniform vec3 L;uniform vec3 E;uniform vec3 tint;uniform vec3 tsh;uniform float rim;uniform vec3 rimc;uniform vec3 rimd;uniform float gloss;uniform sampler2D face;uniform vec4 fb;uniform float hasf;uniform sampler2D sm;uniform float dark;layout(location=0) out vec4 o;
float st(float a,float x){float w=max(fwidth(x),.004)*.75;return smoothstep(a-w,a+w,x);}
void main(){vec3 n=normalize(N);vec3 e=normalize(E-P);if(dot(n,e)<0.&&!gl_FrontFacing)n=-n;float d=dot(n,L);vec3 q=Q.xyz/Q.w*.5+.5;float s=0.;vec2 px=1./vec2(textureSize(sm,0));for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)s+=step(q.z-.0035-.004*(1.-max(d,0.)),texture(sm,q.xy+vec2(i,j)*px*.9).r);s=(any(lessThan(q.xy,vec2(0)))||any(greaterThan(q.xy,vec2(1))))?1.:smoothstep(.35,.65,s/9.);
float k=min(st(.10,d),s);vec3 b=base,h=shade;vec3 paint=vec3(0);float pa=0.;if(hasf>.5&&Rr.y<fb.w){vec2 uv=vec2((Rr.x-fb.x)/(2.*-fb.x),1.-(Rr.z-fb.y)/(fb.z-fb.y));if(uv.x>0.&&uv.x<1.&&uv.y>0.&&uv.y<1.){vec4 t=texture(face,uv);pa=t.a;paint=t.rgb;}}
vec3 mid=mix(h,b,.5);float k2=gloss>.5?st(-.28,d):0.;vec3 c=mix(gloss>.5?mix(h,mid*.55+h*.45,k2*s):h,b,k);vec3 lt=mix(tsh,tint,k);c*=lt;vec3 f=paint*mix(vec3(1),mix(h/b,vec3(1),k),.75)*lt;c=c*(1.-pa)+f;
float fr=1.-max(dot(n,e),0.);float r=st(1.-rim,fr)*st(.05,dot(n,rimd));c=mix(c,rimc,r*.92);
if(gloss>.5){vec3 rt=normalize(cross(-e,vec3(0,0,1)));vec3 up=cross(rt,-e);float X=dot(n,rt),Y=dot(n,up);float an=atan(Y,-X),ra=length(vec2(X,Y));float hw=.055*sqrt(max(0.,1.-pow((an-.78)/.46,2.)));float g=1.-smoothstep(-.004,.004,abs(ra-.80)-hw);g=max(g,1.-smoothstep(-.004,.004,length(vec2(an-.12,(ra-.80)*1.0))-.045));c=mix(c,vec3(1.),g*k*(1.-pa));}
o=vec4(c*dark,1);}'''
HV='#version 330\nin vec3 v;in vec3 n;uniform mat4 M;uniform vec2 px;uniform float w;uniform float zb;void main(){vec4 p=M*vec4(v,1);vec4 q=M*vec4(v+n*.01,1);vec2 d=(q.xy/q.w-p.xy/p.w)/px;d=length(d)>1e-5?normalize(d):vec2(0);p.xy+=d*w*px*p.w;p.z+=zb*p.w;gl_Position=p;}'
HF='#version 330\nuniform vec4 c;out vec4 o;void main(){o=c;}'
LV='#version 330\nin vec3 v;in vec2 d;uniform mat4 M;uniform vec2 px;uniform float zb;void main(){vec4 p=M*vec4(v,1);p.xy+=d*px*p.w;p.z-=zb*p.w;gl_Position=p;}'
c4=lambda h:tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def look(e,t,roll=0):
    e,t=np.array(e,float),np.array(t,float);f=t-e;f/=np.linalg.norm(f);s=np.cross(f,[0,0,1]);s/=np.linalg.norm(s);u=np.cross(s,f);a=math.radians(roll);s,u=s*math.cos(a)+u*math.sin(a),u*math.cos(a)-s*math.sin(a);M=np.eye(4);M[0,:3]=s;M[1,:3]=u;M[2,:3]=-f;M[:3,3]=-M[:3,:3]@e;return M
def persp(lens,asp,n=.05,f=400):t=18/lens;P=np.zeros((4,4));P[0,0]=1/t;P[1,1]=asp/t;P[2,2]=(f+n)/(n-f);P[2,3]=2*f*n/(n-f);P[3,2]=-1;return P
def ortho(w,n,f):P=np.eye(4);P[0,0]=P[1,1]=1/w;P[2,2]=-2/(f-n);P[2,3]=-(f+n)/(f-n);return P
class GL:
    def __init__(s,W=1920,H=1080,ss=1.5):
        s.W,s.H=W,H;s.w,s.h=int(W*ss),int(H*ss);c=s.c=moderngl.create_standalone_context(backend='egl');s.p=c.program(vertex_shader=VS,fragment_shader=FS);s.o=c.program(vertex_shader=HV,fragment_shader=HF);s.l=c.program(vertex_shader=LV,fragment_shader=HF);s.fm=c.framebuffer(c.renderbuffer((s.w,s.h),4,samples=4),c.depth_renderbuffer((s.w,s.h),samples=4));s.ft=c.framebuffer(c.texture((s.w,s.h),4));s.st=c.depth_texture((2048,2048));s.st.compare_func='';s.sf=c.framebuffer(depth_attachment=s.st);s.ib={};s.tex={}
    def draw(s,figs,eye,tgt,lens,roll=0,L=(-.5,-.75,.62),tint=(1,1,1),tsh=(1,1,1),rim=.0,rimc=(1,1,1),rimd=(.8,.3,.4),lw=1.,flip=False,dark=1.,ndc=None,shadow=0.):
        """figs: lists of posed parts dict(v,n,part,lines,rest,face,k).  Returns RGBA straight from the lens"""
        c=s.c;L=np.array(L,float);L/=np.linalg.norm(L);asp=s.W/s.H;V=look(eye,tgt,roll);M=persp(lens,asp)@V
        if ndc is not None:M=ndc@M
        if flip:M=M@np.diag([1,1,-1,1.])
        allv=np.concatenate([q['v'][::9] for f in figs for q in f]);ce=(allv.max(0)+allv.min(0))/2;rad=max(.6,np.linalg.norm(allv-ce,axis=1).max()*1.03);SM=ortho(rad,.01,rad*4+.1)@look(ce+L*rad*2,ce);u=lambda p,n,m:p[n].write(m.T.astype('f4').tobytes())
        E=np.array(eye,float)*([1,1,-1] if flip else 1);B=[]
        for f in figs:
            for q in f:
                P=q['part'];vb=c.buffer(np.concatenate([q['v'],q['n'],P.v],1).astype('f4').tobytes())
                kk=(id(P.f),bool(q.get('mir')));0 if kk in s.ib else s.ib.__setitem__(kk,(c.buffer((P.f[:,::-1] if kk[1] else P.f).astype('i4').tobytes()),P.f))
                B.append((q,vb,s.ib[kk][0]))
        s.sf.use();s.sf.clear(depth=1.);c.enable(moderngl.DEPTH_TEST);c.disable(moderngl.CULL_FACE);u(s.o,'M',SM);s.o['w']=0;s.o['zb']=0;s.o['px']=(1,1);s.o['c']=(0,0,0,1)
        for q,vb,ib in B:0 if getattr(q['part'],'nosh',0) else c.vertex_array(s.o,[(vb,'3f 3f 12x','v','n')],ib).render()
        s.sha=None
        if shadow:   # their shadow on the ground
            Sh=np.eye(4);Sh[0,2]=-L[0]/L[2];Sh[1,2]=-L[1]/L[2];Sh[2,2]=0;Sh[2,3]=.01;s.fm.use();s.fm.clear(0,0,0,0,depth=1.);u(s.o,'M',M@Sh);s.o['c']=(1,1,1,1)
            for q,vb,ib in B:c.vertex_array(s.o,[(vb,'3f 3f 12x','v','n')],ib).render()
            c.copy_framebuffer(s.ft,s.fm);s.sha=cv2.resize(np.frombuffer(s.ft.color_attachments[0].read(),np.uint8).reshape(s.h,s.w,4)[::-1][...,3],(s.W,s.H),interpolation=cv2.INTER_AREA)
        s.fm.use();s.fm.clear(0,0,0,0,depth=1.);px=(2/s.w,2/s.h);u(s.p,'M',M);u(s.p,'S',SM);p=s.p;p['L']=tuple(L);p['E']=tuple(E);p['tint']=tint;p['tsh']=tsh;p['rimc']=rimc;p['rimd']=tuple(np.array(rimd)/np.linalg.norm(rimd));p['dark']=dark;s.st.use(1);p['sm']=1;p['face']=0;ss=s.h/1080
        for q,vb,ib in B:
            P=q['part'];b,h=q.get('cols') or P.cols;p['base']=c4(b);p['shade']=c4(h);p['gloss']=P.gloss;p['rim']=rim if P.line>=1.5 else 0.;t=q.get('face');p['hasf']=1. if t else 0.
            if t:
                im,bx=t;k=(id(P));tx=s.tex.get(k)
                if tx is None or tx[0]!=im.shape:tx=(im.shape,c.texture((im.shape[1],im.shape[0]),4));s.tex[k]=tx
                tx[1].write(im.tobytes());tx[1].build_mipmaps();tx[1].anisotropy=8;tx[1].use(0);p['fb']=bx
            c.vertex_array(p,[(vb,'3f 3f 3f','v','n','r')],ib).render()
        c.enable(moderngl.CULL_FACE);c.front_face='ccw' ;c.cull_face='back' if flip else 'front';u(s.o,'M',M);s.o['px']=px;s.o['c']=(*c4('17112A'),1);s.o['zb']=.00002
        for q,vb,ib in B:
            z=max(.3,np.linalg.norm(q['v'][::50].mean(0)-E));w=np.clip(lens/36*s.h*.0066/z**.75,1.3*ss,9*ss)*(q['part'].line*1.75 if q['part'].line>=1.5 else q['part'].line*1.35)*lw*q.get('k',1.)**.4;s.o['zb']=.00002+getattr(q['part'],'push',0.)*q.get('k',1.)*.1/z**2;s.o['w']=float(w);c.vertex_array(s.o,[(vb,'3f 3f 12x','v','n')],ib).render()
        c.disable(moderngl.CULL_FACE);u(s.l,'M',M);s.l['px']=px;s.l['c']=(*c4('17112A'),1);R=[]
        for q,vb,ib in B:
            z=max(.3,np.linalg.norm(q['v'][::50].mean(0)-E));w=np.clip(lens/36*s.h*.0040/z**.75,.8*ss,5*ss)*lw*.62*q['part'].line
            for (l,n,wd) in q['lines']:
                x=np.c_[l,np.ones(len(l))]@M.T;y=x[:,:2]/x[:,3:]/np.array(px);t=np.gradient(y,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-6;m=np.c_[-t[:,1],t[:,0]];tw=w*wd*np.sin(np.linspace(.25,math.pi-.12,len(l)))**.6;vis=((E-l)*n).sum(1)>0;tw=tw*vis;l=l+(E-l)/np.linalg.norm(E-l,axis=1)[:,None]*max(.004,getattr(q['part'],'st',0)*.55)*q.get('k',1.);a=np.c_[l,m*tw[:,None]];b=np.c_[l,-m*tw[:,None]];g=np.stack([a[:-1],b[:-1],a[1:],a[1:],b[:-1],b[1:]],1).reshape(-1,5);R.append(g)
        if R:s.l['zb']=.00003;vb=c.buffer(np.concatenate(R).astype('f4').tobytes());c.vertex_array(s.l,[(vb,'3f 2f','v','d')]).render();vb.release()
        c.copy_framebuffer(s.ft,s.fm);a=np.frombuffer(s.ft.color_attachments[0].read(),np.uint8).reshape(s.h,s.w,4)[::-1];[vb.release() for _,vb,_ in B];s.M=M;return cv2.resize(a,(s.W,s.H),interpolation=cv2.INTER_AREA)
