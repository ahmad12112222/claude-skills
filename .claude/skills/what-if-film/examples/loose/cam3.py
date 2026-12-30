"""A camera that really moves: the painted set is put back on its own 3D shape, so the lens can walk, circle, rise and tilt
through it, with things near the lens sliding past faster than things far away.  Characters are drawn from the same lens."""
from film3 import *;import moderngl
VS_='''#version 330
in vec3 v;in vec2 q;uniform mat4 M;uniform vec3 dc;uniform float da;out vec2 t;out vec3 w;
void main(){vec3 p=v;float r=length((v.yz-dc.yz)/vec2(.34,.52));p.x+=da*exp(-r*r*1.6)*step(1.6,v.x);w=p;t=q;gl_Position=M*vec4(p,1.);}'''
FS_='''#version 330
in vec2 t;in vec3 w;uniform sampler2D A,B;uniform vec3 dc;uniform float da;uniform vec3 ey;layout(location=0) out vec4 o;layout(location=1) out vec4 m;
void main(){vec3 c=texture(A,t).rgb;vec2 d=(w.yz-dc.yz)/vec2(.34,.52);float r=length(d);float k=exp(-r*r*1.6)*step(1.6,w.x)*clamp(da*9.,0.,1.);c*=mix(vec3(1.),vec3(.50,.44,.66),k*smoothstep(-.35,.25,-d.x*.6+d.y));o=vec4(c,1.);m=vec4(texture(B,t).rg,clamp(length(w-ey)/200.,0.,1.),1.);}'''
class Set3:
    C={};fb=None
    def __init__(s,n,step=2):
        c=G.c;q=np.load(f'pl/{n}.npz');s.cam=q['cam'];e,t,l=s.cam[:3],s.cam[3:6],s.cam[6];x=q['x'];h,w=x.shape[:2];d=q['d'].astype(np.float32);R=look(e,t)[:3,:3];f=l/36*w
        d=cv2.medianBlur(d,3);jj,ii=np.mgrid[0:h:step,0:w:step];jj=np.minimum(jj,h-1);ii=np.minimum(ii,w-1);jj[-1]=h-1;ii[:,-1]=w-1
        r=np.stack([(ii-w/2+.5)/f,-(jj-h/2+.5)/f,-np.ones(ii.shape)],-1);r/=np.linalg.norm(r,axis=-1,keepdims=True);wd=r@R;hall=n[:2]=='h_' or n[:4]=='n_br';dd_=np.minimum(d[jj,ii],120. if hall else 380.);lim=np.where(np.abs(wd[...,0])>1e-4,((np.sign(wd[...,0])*2.32)-e[0])/np.where(np.abs(wd[...,0])>1e-4,wd[...,0],1),1e9);dd_=np.minimum(dd_,np.where(lim>0,lim,1e9)) if n[:2]=='h_' else dd_;P=e+wd*dd_[...,None];   # the sky sits on the glass
        H_,W_=ii.shape
        uv=np.stack([(ii+.5)/w,(jj+.5)/h],-1);I=np.arange(H_*W_).reshape(H_,W_);a,b,cc,dd=I[:-1,:-1],I[:-1,1:],I[1:,:-1],I[1:,1:];F=np.stack([a,cc,b,b,cc,dd],-1).reshape(-1,3);z_=dd_.ravel()[F];sp=z_.max(1)-z_.min(1);F=F[(sp<(.34 if hall else .9)+(.05 if hall else .09)*z_.min(1))&(z_.min(1)>.35)]   # no skin stretched between near and far
        s.pr=c.program(vertex_shader=VS_,fragment_shader=FS_);s.va=c.vertex_array(s.pr,[(c.buffer(np.concatenate([P,uv],-1).astype('f4').tobytes()),'3f 2f','v','q')],c.buffer(F.astype('i4').tobytes()))
        # the mirror of the set in the floor is painted on; the people's mirror is added live
        W3=q['w'].astype(np.float32)/255;rf=cv2.resize(q['r'],(w,h)).astype(np.float32);xx=x.astype(np.float32)*(1-W3[...,None])+rf*W3[...,None]*.95
        z=e[2]+((np.stack([np.zeros(d.shape),-(np.mgrid[:h,:w][0]-h/2+.5)/f,-np.ones(d.shape)],-1)@R)[...,2])*0;yy,xi=np.mgrid[:h,:w].astype(np.float32);ry=np.stack([(xi-w/2)/f,-(yy-h/2)/f,-np.ones_like(xi)],-1);ry/=np.linalg.norm(ry,axis=-1,keepdims=True);z=e[2]+(ry@R)[...,2]*d;fl=((z<.05)&(d<60)).astype(np.float32)
        def tex(a):t=c.texture((w,h),a.shape[2],a.astype(np.uint8).tobytes(),alignment=1);t.build_mipmaps();t.anisotropy=8;t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR);return t
        s.A=tex(np.ascontiguousarray(np.clip(xx,0,255)));s.B=tex(np.ascontiguousarray(np.stack([W3*255,fl*255,fl*0],-1)))
        if Set3.fb is None:
            k=1.5 if SC>=.9 else 1.;Set3.w,Set3.h=int(W*k),int(H*k);Set3.fb=c.framebuffer([c.texture((Set3.w,Set3.h),4),c.texture((Set3.w,Set3.h),4)],c.depth_renderbuffer((Set3.w,Set3.h)))
    def draw(s,M,dc=(2.1,0,0),da=0.,ey=(0,0,0)):
        c=G.c;f=Set3.fb;f.use();f.clear(0,0,0,0,depth=1.);c.enable(moderngl.DEPTH_TEST);c.disable(moderngl.CULL_FACE);s.pr['M'].write(M.T.astype('f4').tobytes());s.pr['dc']=tuple(dc);s.pr['da']=da;s.pr['ey']=tuple(float(v) for v in ey);s.A.use(0);s.B.use(1);s.pr['A']=0;s.pr['B']=1;s.va.render()
        g=lambda i:cv2.resize(np.frombuffer(f.color_attachments[i].read(),np.uint8).reshape(Set3.h,Set3.w,4)[::-1],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
        x,m=g(0),g(1);a=x[...,3:];s.hole=float((a<.5).mean())
        if s.hole>0:   # what the painting never saw: borrow the colours next to it
            y=x[...,:3]*1.;al=(a>.97).astype(np.float32);y=y*al;acc=np.zeros_like(y);wt=np.zeros_like(a);z,q=y,al
            fill=None;L=[]
            for _ in range(8):L.append((z,q));z=cv2.pyrDown(z);q=cv2.pyrDown(q);q=q[...,None] if q.ndim==2 else q
            for z,q in L[::-1]:
                n=z/np.maximum(q,1e-4)
                if fill is not None:u=cv2.resize(fill,(z.shape[1],z.shape[0]));k=np.clip(q*1.6,0,1);n=n*k+u*(1-k)
                fill=n
            return y+fill*(1-al),m
        return x[...,:3],m
def set3(n):
    if n not in Set3.C:Set3.C[n]=Set3(n)
    return Set3.C[n]
class Cam(Shot):
    """cam(t) -> eye(3), target(3), lens, roll.  dent(t) -> (centre, depth) pushes a locker in."""
    def __init__(s,st,acts=(),cam=None,blur=0.,post=None,seed=0,hk=1.,rim=.12,shadow=.42,dent=None,props=None,near=None,L=None,pre=None,back=(),occ=None):
        s.back,s.occ=list(back),occ
        s.pre=pre
        s.st,s.acts,s.cam,s.blur,s.post,s.seed,s.hk,s.rim,s.shadow,s.dent,s.props,s.near,s.L=st,list(acts),cam,blur,post,seed,hk,rim,shadow,dent,props,near,L;s.S=set3(st);s.m=st[0]
    def frame(s,t):
        figs=[a.at(t) for a in s.acts]
        if s.props:
            for q in s.props(t):figs.append([q] if isinstance(q,dict) else q)
        e,g,l,r=s.cam(t);e,g=np.array(e,float),np.array(g,float);k=s.hk;D_=np.linalg.norm(g-e);n=lambda f,i:noise(t*f,s.seed*3.1+i)   # breathing hand
        e=e+np.array([n(.9,1),n(.8,2),n(1.1,3)])*.016*k;g=g+np.array([n(1.3,4),n(1.2,5),n(1.5,6)])*.010*k*D_;r=r+n(1.,7)*.5*k
        s.M=persp(l,W/H)@look(e,g,r);s.t=t;dc,da=s.dent(t) if s.dent else ((2.1,0,0),0.);s.S.V=look(e,g,r);s.S.t=t;s.S.lens=l;im,mk=s.S.draw(s.M,dc,da,e);im=im.copy();s.hole=s.S.hole
        if s.blur:b=(s.blur(t) if callable(s.blur) else s.blur)*SC;im=cv2.GaussianBlur(im,(0,0),b) if b>.3 else im
        if dc is not None and da>.02:   # creases in the metal
            def cr(c):
                r_=np.random.default_rng(6)
                for i in range(13):
                    an=i/13*6.283+r_.uniform(-.12,.12);r0,r1=r_.uniform(.16,.22),r_.uniform(.36,.66);k=min(1,da/.12);q=[s.px((2.16,dc[1]+math.cos(a)*r*.75,dc[2]+math.sin(a)*r)) for a,r in((an,r0),(an+r_.uniform(-.16,.16),(r0+r1)/2),(an+r_.uniform(-.1,.1),r0+(r1-r0)*k))];c.drawPath(taper(resamp(np.array(q),9),[7,5,1]),fillp('2A1730'))
            im=over(im,cr)
        if s.pre:im=s.pre(im,t,s)
        ti,ts=TI[s.m];kw=dict(L=s.L or LUP[s.m],tint=ti,tsh=ts,rimc=(1,1,1),rimd=(.75,.25,.45))
        if s.back:   # someone far off, hidden by whatever stands nearer
            bf=[]
            for a in s.back:
                r_=a(t) if callable(a) else a.at(t);bf+=r_ if r_ and isinstance(r_[0],list) else [r_]
            bf=[f for f in bf if f]
        if s.back and bf:
            if mk[...,0].max()>.04:q=G.draw(bf,e,g,l,roll=r,flip=True,lw=.7,**kw).astype(np.float32)/255;w=mk[...,:1]*q[...,3:]*.8;im=im*(1-w)+q[...,:3]*mk[...,:1]*.8
            q=G.draw(bf,e,g,l,roll=r,rim=s.rim*1.5,shadow=s.shadow,**kw).astype(np.float32)/255;o=(s.occ(t) if callable(s.occ) else s.occ)
            sh=G.sha.astype(np.float32)/255*mk[...,1] if G.sha is not None else 0;im=im*(1-sh[...,None]*s.shadow*np.array([1.,.95,.72])) if G.sha is not None else im
            m_=cv2.GaussianBlur((mk[...,2]*200>o).astype(np.float32),(0,0),.7)[...,None] if o else 1.;im=im*(1-q[...,3:]*m_)+q[...,:3]*m_;s.ab=q[...,3:]*m_
        if figs:
            if mk[...,0].max()>.04:q=G.draw(figs,e,g,l,roll=r,flip=True,lw=.7,**kw).astype(np.float32)/255;w=mk[...,:1]*q[...,3:]*.95;im=im*(1-w)+q[...,:3]*mk[...,:1]*.95
            q=G.draw(figs,e,g,l,roll=r,rim=s.rim,shadow=s.shadow,**kw).astype(np.float32)/255;a,c=q[...,3:],q[...,:3]
            if G.sha is not None:sh=G.sha.astype(np.float32)/255*mk[...,1];im=im*(1-sh[...,None]*s.shadow*np.array([1.,.95,.72]))
            im=im*(1-a)+c;s.a=a
        s.M=persp(l,W/H)@look(e,g,r)
        if s.post:im=s.post(im,t,s)
        return np.clip(im,0,1)
def path(K):   # smooth curve through (time,eye,target,lens,roll) that never stops dead at a key
    T=np.array([k[0] for k in K],float);V_=np.array([[*k[1],*k[2],k[3],k[4]] for k in K],float);m=np.zeros_like(V_)
    for i in range(1,len(K)-1):m[i]=(V_[i+1]-V_[i-1])/(T[i+1]-T[i-1])
    if len(K)>1:m[0]=(V_[1]-V_[0])/(T[1]-T[0])*.7;m[-1]=(V_[-1]-V_[-2])/(T[-1]-T[-2])*.5
    def f(t):
        t=min(max(t,T[0]),T[-1]);i=min(max(int(np.searchsorted(T,t,'right'))-1,0),len(K)-2) if len(K)>1 else 0
        h=T[i+1]-T[i];u=(t-T[i])/h;v=(2*u**3-3*u*u+1)*V_[i]+(u**3-2*u*u+u)*h*m[i]+(-2*u**3+3*u*u)*V_[i+1]+(u**3-u*u)*h*m[i+1];return v[:3],v[3:6],v[6],v[7]
    return f
