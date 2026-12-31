"""world.py with proper light: the sun throws real shadows from every building and person onto everything, one moving spotlight
(torch, headlamp) does the same, crowds stand correctly among things, and every person is tinted by the lamps near them."""
from world import *
import world as _w,gl3,film3
c4=gl3.c4
_FS=gl3.FS.replace("void main(){","uniform sampler2D zs;uniform vec4 oc;uniform vec2 rs;uniform vec3 kp;uniform vec3 kc;uniform float kr;\nvoid main(){if(oc.z>.5){vec2 u=gl_FragCoord.xy/rs;float rd=length(vec3((u*2.-1.)*oc.xy,1.))/gl_FragCoord.w;if(rd>texture(zs,u).b+.10)discard;}",1)
_FS=_FS.replace("if(gloss>.5){vec3 rt","if(kr>0.){vec3 q=kp-P;float dd=length(q);float g=st(.12,dot(n,q/dd))*max(0.,1.-dd/kr);c+=b*kc*(st(.12,g)*.30+st(.4,g)*.34)*(1.-pa*.97);c=mix(c,kc,st(.62,1.-max(dot(n,e),0.))*st(.0,dot(n,q/dd))*st(.05,g)*.85);}\nif(gloss>.5){vec3 rt",1)
_HF="#version 330\nuniform vec4 c;uniform sampler2D zs;uniform vec4 oc;uniform vec2 rs;out vec4 o;void main(){if(oc.z>.5){vec2 u=gl_FragCoord.xy/rs;float rd=length(vec3((u*2.-1.)*oc.xy,1.))/gl_FragCoord.w;if(rd>texture(zs,u).b+.14)discard;}o=c;}"
DV='#version 330\nin vec3 v;uniform mat4 M;void main(){gl_Position=M*vec4(v,1);}';DF='#version 330\nout vec4 o;void main(){o=vec4(1);}'
u4=lambda p,n,m:p[n].write(np.asarray(m).T.astype('f4').tobytes())
def coarse(P,mir,k=2.3):   # the same skin with far fewer triangles, for people a long way off
    if not hasattr(P,'_co'):
        v=np.asarray(P.v);st=getattr(P,'st',.006)*k
        if len(v)<400:P._co=P.f
        else:
            o=np.floor((v-v.min(0))/st).astype(np.int64);h=o[:,0]*1000003+o[:,1]*1009+o[:,2];n=np.round(P.n*1.2).astype(np.int64);h=h*27+(n[:,0]+1)*9+(n[:,1]+1)*3+n[:,2]+1;_,fi,iv=np.unique(h,return_index=True,return_inverse=True);f=fi[iv.ravel()][P.f];f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])];P._co=f
    f=P._co;return f[:,::-1] if mir else f
class GL2(gl3.GL):
    mute=1.   # below 1 the clothes and props lose their colour, except things marked vivid
    def __init__(s,W,H,ss=1.5):
        s.W,s.H=W,H;s.w,s.h=int(W*ss),int(H*ss);c=s.c=moderngl.create_standalone_context(backend='egl');s.p=c.program(vertex_shader=gl3.VS,fragment_shader=_FS);s.o=c.program(vertex_shader=gl3.HV,fragment_shader=_HF);s.l=c.program(vertex_shader=gl3.LV,fragment_shader=_HF);s.d=c.program(vertex_shader=DV,fragment_shader=DF);s.fm=c.framebuffer(c.renderbuffer((s.w,s.h),4,samples=4),c.depth_renderbuffer((s.w,s.h),samples=4));s.ft=c.framebuffer(c.texture((s.w,s.h),4));s.ib={};s.tex={}
        s.sf={}
        for k,n in(('sun',3072),('spot',2048)):t=c.depth_texture((n,n));t.compare_func='';t.repeat_x=t.repeat_y=False;s.sf[k]=(c.framebuffer(depth_attachment=t),t)
    def prep(s,figs,L):   # upload everybody once, and draw what the sun sees of them
        c=s.c;B=[];L=np.array(L,float);L/=np.linalg.norm(L)
        for f in figs:
            for q in f:
                P=q['part'];vb=c.buffer(np.concatenate([q['v'],q['n'],P.v],1).astype('f4').tobytes());kk=(id(P.f),bool(q.get('mir')))
                if kk not in s.ib:s.ib[kk]=(c.buffer((P.f[:,::-1] if kk[1] else P.f).astype('i4').tobytes()),P.f)
                if kk+(1,) not in s.ib:s.ib[kk+(1,)]=(c.buffer(np.ascontiguousarray(coarse(P,kk[1])).astype('i4').tobytes()),P.f)
                B.append((q,vb,s.ib[kk][0],s.ib[kk+(1,)][0]))
        s.SM=np.eye(4)*0;s.SM[3,3]=1;s.SM[0,3]=9;s.B=B;fb,_=s.sf['sun'];fb.use();fb.clear(depth=1.)
        if B:
            v=np.concatenate([q['v'][::9] for q,_,_,_ in B]);ce=(v.max(0)+v.min(0))/2;rad=max(.6,np.linalg.norm(v-ce,axis=1).max()*1.03);s.SM=ortho(rad,.01,rad*4+.1)@look(ce+L*rad*2,ce);s.depth(fb,s.SM)
        return s
    def depth(s,fb,M):
        c=s.c;fb.use();c.enable(moderngl.DEPTH_TEST);c.disable(moderngl.CULL_FACE);u4(s.d,'M',M)
        for q,vb,_,ib in s.B:0 if getattr(q['part'],'nosh',0) else c.vertex_array(s.d,[(vb,'3f 24x','v')],ib).render()
    def free(s):[z[1].release() for z in s.B];s.B=[]
    def paint(s,eye,tgt,lens,roll=0,L=(-.5,-.75,.62),tint=(1,1,1),tsh=(1,1,1),rim=.0,rimc=(1,1,1),rimd=(.8,.3,.4),lw=1.,flip=False,occ=None,key=None):
        c=s.c;L=np.array(L,float);L/=np.linalg.norm(L);M=persp(lens,s.W/s.H)@look(eye,tgt,roll)
        if flip:M=M@np.diag([1,1,-1,1.])
        E=np.array(eye,float)*([1,1,-1] if flip else 1);B=[];Mv=M[3]
        for q,vb,i0,i1 in s.B:   # leave out what is off the picture, and pick the skin by size on screen
            if q.get('only')==('r' if flip else 'm'):continue   # some things are only in the mirror, and some only out of it
            v=q['v'][::40];x=np.c_[v,np.ones(len(v))]@M.T;w_=x[:,3];o=w_>.05
            if not o.any():continue
            if o.all() and ((x[:,0]>w_*1.15).all() or (x[:,0]<-w_*1.15).all() or (x[:,1]>w_*1.15).all() or (x[:,1]<-w_*1.15).all()):continue
            px_=getattr(q['part'],'st',.006)*q.get('k',1.)*2.3*lens/36*s.W/max(.3,w_[o].min());B.append((q,vb,i1 if px_<(4. if flip else 2.1) else i0))
        t_=18/lens;oc=(t_,t_*s.H/s.W,1. if occ else 0.,0.)
        if occ:occ.filter=(moderngl.NEAREST,moderngl.NEAREST);occ.use(5)
        for p in(s.p,s.o,s.l):p['zs']=5;p['oc']=oc;p['rs']=(s.w,s.h)
        if flip and not hasattr(s,'fm2'):s.fm2=c.framebuffer(c.renderbuffer((s.w//2,s.h//2),4,samples=4),c.depth_renderbuffer((s.w//2,s.h//2),samples=4));s.ft2=c.framebuffer(c.texture((s.w//2,s.h//2),4))
        FM,FT,w0,h0=(s.fm2,s.ft2,s.w//2,s.h//2) if flip else (s.fm,s.ft,s.w,s.h)
        for p in(s.p,s.o,s.l):p['rs']=(w0,h0)
        FM.use();FM.clear(0,0,0,0,depth=1.);c.enable(moderngl.DEPTH_TEST);c.disable(moderngl.CULL_FACE);px=(2/s.w,2/s.h);p=s.p;u4(p,'M',M);u4(p,'S',s.SM);p['L']=tuple(L);p['E']=tuple(E);p['tint']=tint;p['tsh']=tsh;p['rimc']=rimc;p['rimd']=tuple(np.array(rimd)/np.linalg.norm(rimd));p['dark']=1.;s.sf['sun'][1].use(1);p['sm']=1;p['face']=0;ss=s.h/1080
        p['kr']=key[3] if key else 0.;p['kp']=tuple(key[0]) if key else (0,0,0);p['kc']=tuple(key[4]) if key else (0,0,0)
        for q,vb,ib in B:
            P=q['part'];b,h=q.get('cols') or P.cols;mu=1. if q.get('vivid') else s.mute;p['base'],p['shade']=[tuple(z) if mu>=1 else tuple(np.clip((lambda z,y:y+(z-y)*mu)(np.array(z),np.dot(z,(.30,.55,.15))),0,1)) for z in(c4(b),c4(h))];p['gloss']=P.gloss;p['rim']=0. if getattr(P,'flat',0) else rim if P.line>=1.5 or rim>.2 else 0.;p['kr']=0. if getattr(P,'flat',0) or not key else key[3];tn=q.get('tn');p['tint']=tuple(np.array(tint)+(tn if tn is not None else 0));p['tsh']=tuple(np.array(tsh)+(tn*.9 if tn is not None else 0));t=q.get('face');p['hasf']=1. if t else 0.
            if t:
                im,bx=t;k=id(P);tx=s.tex.get(k)
                if tx is None or tx[0]!=im.shape:tx=[im.shape,c.texture((im.shape[1],im.shape[0]),4),None];s.tex[k]=tx
                if tx[2] is not im:tx[1].write(im.tobytes());tx[1].build_mipmaps(max_level=4);tx[1].anisotropy=8;tx[2]=im
                tx[1].use(0);p['fb']=bx
            c.vertex_array(p,[(vb,'3f 3f 3f','v','n','r')],ib).render()
        c.enable(moderngl.CULL_FACE);c.front_face='ccw';c.cull_face='back' if flip else 'front';u4(s.o,'M',M);s.o['px']=px;s.o['c']=(*c4('17112A'),1)
        for q,vb,ib in B:
            z=max(.3,np.linalg.norm(q['v'][::50].mean(0)-E));q['z_']=z;ln=q['part'].line;w=np.clip(lens/36*s.h*.0066/z**.75,1.3*ss,9*ss)*(ln*1.75 if ln>=1.5 else ln*1.35)*lw*q.get('k',1.)**.4;s.o['zb']=.00002+getattr(q['part'],'push',0.)*q.get('k',1.)*.1/z**2;s.o['w']=float(w);c.vertex_array(s.o,[(vb,'3f 3f 12x','v','n')],ib).render()
        c.disable(moderngl.CULL_FACE);u4(s.l,'M',M);s.l['px']=px;s.l['c']=(*c4('17112A'),1);R=[]
        for q,vb,ib in B:
            z=q['z_']
            if z>16:continue
            w=np.clip(lens/36*s.h*.0040/z**.75,.8*ss,5*ss)*lw*.62*q['part'].line
            for (l,n,wd) in q['lines']:
                x=np.c_[l,np.ones(len(l))]@M.T;y=x[:,:2]/x[:,3:]/np.array(px);t=np.gradient(y,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-6;m=np.c_[-t[:,1],t[:,0]];tw=w*wd*np.sin(np.linspace(.25,math.pi-.12,len(l)))**.6;vis=((E-l)*n).sum(1)>0;tw=tw*vis;l=l+(E-l)/np.linalg.norm(E-l,axis=1)[:,None]*max(.004,getattr(q['part'],'st',0)*.55)*q.get('k',1.);a=np.c_[l,m*tw[:,None]];b=np.c_[l,-m*tw[:,None]];R.append(np.stack([a[:-1],b[:-1],a[1:],a[1:],b[:-1],b[1:]],1).reshape(-1,5))
        if R:s.l['zb']=.00003;vb=c.buffer(np.concatenate(R).astype('f4').tobytes());c.vertex_array(s.l,[(vb,'3f 2f','v','d')]).render();vb.release()
        c.copy_framebuffer(FT,FM);a=np.frombuffer(FT.color_attachments[0].read(),np.uint8).reshape(h0,w0,4)[::-1];return cv2.resize(a,(s.W,s.H),interpolation=cv2.INTER_LINEAR if flip else cv2.INTER_AREA)
G=film3.G=GL2(W,H,1.5);G.c.gc_mode='auto'
_CF=_w.CF.replace("uniform vec3 mc;","uniform vec3 mc;uniform sampler2D s1,s2,s3;uniform mat4 m1,m2,m3;uniform vec3 kp,kc;uniform float kr;",1)
_CF=_CF.replace("void main(){vec3 n","""float sh(sampler2D t,mat4 m,vec3 p,float b){vec4 q=m*vec4(p,1.);vec3 u=q.xyz/q.w*.5+.5;if(q.w<=0.||any(lessThan(u,vec3(0)))||any(greaterThan(u,vec3(1))))return 1.;vec2 px=1./vec2(textureSize(t,0));float s=0.;for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)s+=step(u.z-b,texture(t,u.xy+vec2(i,j)*px*.8).r);float f=max(fwidth(u.x),fwidth(u.y))/px.x;return smoothstep(.5-clamp(.16+f*.2,.16,.5),.5+clamp(.16+f*.2,.16,.5),s/9.);}
void main(){vec3 n""",1)
_CF=_CF.replace("float k=dot(n,sun);vec3 L=mix(cs,cl,st(.16,k));","float k=dot(n,sun);vec3 wo=w+n*.035;float sd=min(sh(s1,m1,wo,.0006),sh(s2,m2,wo,.0012));vec3 L=mix(cs,cl,min(st(.16,k),sd));",1)
_CF=_CF.replace("c=b*(L+min(A,vec3(1.1)));","""if(kr>0.){vec4 q=m3*vec4(w,1.);if(q.w>0.){float r=length(q.xy/q.w);vec3 z=kp-w;float dd=length(z);float g=(1.-smoothstep(.94,.99,r))*max(0.,1.-dd/kr)*step(0.,dot(n,z/dd))*(.45+.55*max(dot(n,z/dd),0.));if(g>0.)A+=kc*sh(s3,m3,w+n*.03,.0004)*(st(.05,g)*.42+st(.20,g)*.42+st(.42,g)*.36);}}c=b*(L+min(A,vec3(1.5)));""",1)
class World2(World):
    C={}
    def __init__(s,name):
        s.key=None;s.box=(0,20,34);_w.CF,o=_CF,_w.CF;World.fb=World.fb if getattr(World,'ctx',None) is G.c else None;World.ctx=G.c;super().__init__(name);_w.CF=o;c=G.c;s.dv=[]
        for va,t,ti,gl in s.B:s.dv.append(None)
        su=np.array(s.sun,float);su/=np.linalg.norm(su);x,y,r=s.box;ce=np.array([x,y,6.]);n=4096;t=c.depth_texture((n,n));t.compare_func='';t.repeat_x=t.repeat_y=False;s.s1=t;f=c.framebuffer(depth_attachment=t);s.m1=ortho(r,.1,r*5)@look(ce+su*r*2.4,ce);f.use();f.clear(depth=1.);s.cast(f,s.m1)
    def cast(s,f,M):
        c=G.c;f.use();c.enable(moderngl.DEPTH_TEST);c.disable(moderngl.CULL_FACE);u4(G.d,'M',M)
        for i,(a,gl) in enumerate(s.raw):
            if gl>-.5 and gl<=4.:c.vertex_array(G.d,[(a,f'3f {24}x','v')]).render()
    def go(s,f,M,B,fo,ey,mir):
        p=s.pr;s.s1.use(6);G.sf['sun'][1].use(7);G.sf['spot'][1].use(8);p['s1'],p['s2'],p['s3']=6,7,8;u4(p,'m1',s.m1);u4(p,'m2',G.SM);k=s.key;p['kr']=k[3] if k else 0.
        if k:p['kp']=tuple(k[0]);p['kc']=tuple(k[4]);u4(p,'m3',s.m3)
        super().go(f,M,B,fo,ey,mir)
    def spot(s):   # key = (position, target, half angle in degrees, reach, colour)
        k=s.key
        if not k:return
        s.m3=persp(18/math.tan(math.radians(k[2])),1.,.15,max(20,k[3]*1.2))@look(k[0],k[1]);f=G.sf['spot'][0];f.use();f.clear(depth=1.);s.cast(f,s.m3);G.depth(f,s.m3)
cam3.set3=lambda n:(World2.C.get(n) or World2.C.setdefault(n,World2(n[2:]))) if n[:2]=='W_' else _w.set3w(n)
class LCam(WCam):
    """key(t) moves the spotlight; lights(t) gives extra lamps for this moment [(x,y,z,radius,colour)]."""
    def __init__(s,*a,key=None,lights=None,tk=1.,**k):s.key=key;s.lights=lights;s.tk=tk;super().__init__(*a,**k);s.L0=list(s.S.L)
    def frame(s,t):
        w=s.S;e,g,l,r=s.cam(t);e,g=np.array(e,float),np.array(g,float);k=s.hk;n=lambda f,i:noise(t*f,s.seed*3.1+i);D_=np.linalg.norm(g-e);e=e+np.array([n(.9,1),n(.8,2),n(1.1,3)])*.016*k;g=g+np.array([n(1.3,4),n(1.2,5),n(1.5,6)])*.010*k*D_;r=r+n(1.,7)*.5*k;s.M=persp(l,W/H)@look(e,g,r);s.t=t;w.V=look(e,g,r);w.t=t;w.lens=l;s.e=e;s.l=l
        F=[f for f in [a.at(t) for a in s.acts]+[q if isinstance(q,list) else [q] for q in (s.props(t) if s.props else [])] if f];w.L=(s.lights(t) if s.lights else [])+s.L0;w.key=s.key(t) if s.key else None
        w.L=w.L or [(0,0,-500,.1,'000000')];P=np.array([q[:3] for q in w.L]);Rr=np.array([q[3] for q in w.L]);Cc=np.array([hx(q[4]) for q in w.L])
        for f in F:   # everybody takes the colour of the lamps beside them
            c_=np.concatenate([q['v'][::60] for q in f]).mean(0);d=np.linalg.norm(P-c_,axis=1);a=np.clip(1-d/Rr,0,1)**1.5 if len(P) else np.zeros(0);tn=np.minimum((Cc*a[:,None]).sum(0)*.34*s.tk,.42) if len(P) else 0
            for q in f:q['tn']=tn
        G.prep(F,w.sun);w.spot();im,mk=w.draw(s.M,None,0,e);im=im.copy();s.mk=mk;s.hole=0;s.dep=w.dep;kw=dict(L=w.lup or w.sun,tint=w.fig[0],tsh=w.fig[1],key=w.key)
        if s.blur:   # far things soft, near things sharp
            b=(s.blur(t) if callable(s.blur) else s.blur);nr=s.near or 7.;hb=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA),(0,0),max(.4,b*SC/2)),(W,H));m=cv2.GaussianBlur(np.clip((w.dep-nr)/(nr*.8),0,1).astype(np.float32),(0,0),2*SC)[...,None];im=im*(1-m)+hb*m
        if s.pre:im=s.pre(im,t,s)
        s.a=np.zeros((H,W,1),np.float32)
        if F:
            if mk[...,0].max()>.04:q=G.paint(e,g,l,roll=r,flip=True,lw=.7,occ=World.fr.color_attachments[1],**kw).astype(np.float32)/255;z=mk[...,:1]*q[...,3:]*.92;im=im*(1-z)+q[...,:3]*mk[...,:1]*.92
            q=G.paint(e,g,l,roll=r,rim=s.rim,occ=World.fb.color_attachments[1],**kw).astype(np.float32)/255;im=im*(1-q[...,3:])+q[...,:3];s.a=q[...,3:]
        G.free()
        if s.post:im=s.post(im,t,s)
        return np.clip(im,0,1)
