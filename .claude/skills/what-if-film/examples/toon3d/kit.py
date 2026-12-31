"""TOON PEOPLE IN A SOFT REAL WORLD.  Flat outlined people with round heads; houses, grass, wood and tiles lit like the real thing.  Blender + Cycles."""
import bpy,sys,math,os,numpy as np
from mathutils import Matrix,Vector
sys.path.insert(0,'/tmp/claude-0/s/438989015424/scratchpad/loose')
from skimage.measure import marching_cubes
A=lambda *v:np.array(v,float)
_nm=np.linalg.norm
def _fast(a,*k,axis=None,**o):   # lengths of many points, quickly
    if axis==1 and not k and not o and getattr(a,'ndim',0)==2:return np.sqrt(np.einsum('ij,ij->i',a,a))
    return _nm(a,*k,axis=axis,**o)
np.linalg.norm=_fast
def lin(h,a=1.):c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]);c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);return(*c,a)
S=None;NAVY='1B1140'
def reset():
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;_M.clear();return S
_M={}
# ---------------------------------------------------------------- materials for the real world
def mat(col,rough=.62,var=.10,bump=.12,sc=9.,kind='',attr=0,spec=.35,coat=0.,col2=None,emit=0.,met=0.):
    k=(col,rough,var,bump,sc,kind,attr,spec,coat,col2,emit,met)
    if k in _M:return _M[k]
    m=bpy.data.materials.new(str(len(_M)));m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;p=N['Principled BSDF'];p.inputs['Roughness'].default_value=rough;p.inputs['Specular IOR Level'].default_value=spec;p.inputs['Coat Weight'].default_value=coat;p.inputs['Metallic'].default_value=met
    if emit:p.inputs['Emission Color'].default_value=lin(col);p.inputs['Emission Strength'].default_value=emit
    co=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');L.new(co.outputs['Object'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');L.new(mp.outputs[0],n.inputs['Vector']);n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=5
    if kind[:4]=='wood':ax='xyz'.index(kind[4]);v=[1.,1.,1.];v[ax]=.07;mp.inputs['Scale'].default_value=v;n.inputs['Distortion'].default_value=1.1;n.inputs['Detail'].default_value=7
    if attr:b=N.new('ShaderNodeVertexColor');b.layer_name='Col';base=b.outputs[0]
    else:b=N.new('ShaderNodeRGB');b.outputs[0].default_value=lin(col);base=b.outputs[0]
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.70;d=1-var*2.2 if kind[:4]=='wood' else 1-var;r.color_ramp.elements[0].color=(d,d*(.96 if kind else 1),d*(.92 if kind else 1),1);u=1+var*.5;r.color_ramp.elements[1].color=(u,u,u,1);L.new(n.outputs[0],r.inputs[0])
    x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1.;L.new(base,x.inputs[6]);L.new(r.outputs[0],x.inputs[7]);L.new(x.outputs[2],p.inputs['Base Color'])
    if bump:q=N.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.02;L.new(n.outputs[0],q.inputs['Height']);L.new(q.outputs[0],p.inputs['Normal'])
    _M[k]=m;return m
def leafm():   # leaves let the sun through
    if 'leaf' in _M:return _M['leaf']
    m=bpy.data.materials.new('leaf');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;b=N.new('ShaderNodeVertexColor');b.layer_name='Col';d=N['Principled BSDF'];d.inputs['Roughness'].default_value=.55;d.inputs['Specular IOR Level'].default_value=.25;tr=N.new('ShaderNodeBsdfTranslucent');x=N.new('ShaderNodeMixShader');x.inputs[0].default_value=.38;L.new(b.outputs[0],d.inputs['Base Color']);L.new(b.outputs[0],tr.inputs['Color']);L.new(d.outputs[0],x.inputs[1]);L.new(tr.outputs[0],x.inputs[2]);L.new(x.outputs[0],N['Material Output'].inputs[0]);_M['leaf']=m;return m
LD=Vector((-.52,-.62,.60)).normalized();GD=Vector((-.62,-.55,.86)).normalized()
def toon(c,sh=None,grad=None,cut=-.24,wet=0):   # one colour, one soft-edged shadow, no reaction to the room
    k=('toon',c,sh,grad,cut,wet)
    if k in _M:return _M[k]
    m=bpy.data.materials.new('t');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');L.new(e.outputs[0],o.inputs[0]);g=N.new('ShaderNodeNewGeometry');dt=N.new('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';dt.inputs[1].default_value=LD;L.new(g.outputs['Normal'],dt.inputs[0]);r=N.new('ShaderNodeValToRGB');r.color_ramp.interpolation='EASE';E=r.color_ramp.elements;E[0].position=.5+cut*.5-.014;E[1].position=.5+cut*.5+.020;E2=E.new(min(.97,.5+cut*.5+.30));E2.color=(1,1,1,1)
    if sh is None:q=np.array([int(c[i:i+2],16) for i in(0,2,4)])*A(.60,.55,.74);sh='%02X%02X%02X'%tuple(q.astype(int))
    b_=np.array([int(c[i:i+2],16) for i in(0,2,4)],float);hx_=lambda q:lin('%02X%02X%02X'%tuple(np.clip(q,0,255).astype(int)));E[0].color=lin(sh);E[1].color=hx_(b_*A(.935,.93,.96));E[2].color=lin(c);mp=N.new('ShaderNodeMapRange');mp.inputs[1].default_value=-1;mp.inputs[2].default_value=1;L.new(dt.outputs['Value'],mp.inputs[0]);L.new(mp.outputs[0],r.inputs[0]);
    def hot(d,lo,hi,col,amt,src,back=0):   # where the skin leans towards d, seen from the camera
        hv=N.new('ShaderNodeVectorMath');hv.operation='ADD';hv.inputs[1].default_value=d;L.new(g.outputs['Incoming'],hv.inputs[0]);nm=N.new('ShaderNodeVectorMath');nm.operation='NORMALIZE';L.new(hv.outputs[0],nm.inputs[0]);q=N.new('ShaderNodeVectorMath');q.operation='DOT_PRODUCT';L.new(g.outputs['Normal'],q.inputs[0]);L.new((g.outputs['Incoming'] if back else nm.outputs[0]),q.inputs[1]);u=N.new('ShaderNodeMapRange');u.interpolation_type='SMOOTHSTEP';u.inputs[1].default_value=lo;u.inputs[2].default_value=hi;u.inputs[3].default_value=0;u.inputs[4].default_value=amt;L.new(q.outputs['Value'],u.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(u.outputs[0],x.inputs[0]);L.new(src,x.inputs[6]);x.inputs[7].default_value=col;return x.outputs[2]
    b=np.array([int(c[i:i+2],16) for i in(0,2,4)],float);wh_=b.min()>215;up=lambda k:lin('%02X%02X%02X'%tuple((b+(255-b)*k).clip(0,255).astype(int)));out=r.outputs[0]
    if wh_:out=hot((0,0,0),.02,.55,lin('D3C6F0'),-.0,out,1) if 0 else out
    if not wet:L.new(out,e.inputs[0]);_M[k]=m;return m
    out=hot((0,0,0),.52,.16,up(.45) if not wh_ else lin('E4DAFA'),.55,out,1)   # rim
    out=hot(GD,.905,.985,up(.55) if not wh_ else lin('FFFFFF'),.60 if not wh_ else .9,out);out=hot(GD,.9855,.9895,lin('FFFFFF'),.92,out)
    L.new(out,e.inputs[0]);_M[k]=m;return m
def flatm(c,attr=0):
    k=('flat',c,attr)
    if k in _M:return _M[k]
    m=bpy.data.materials.new('f');m.use_nodes=True;t=m.node_tree;N=t.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');e.inputs[0].default_value=lin(c);t.links.new(e.outputs[0],o.inputs[0])
    if attr:b=N.new('ShaderNodeVertexColor');b.layer_name='Col';t.links.new(b.outputs[0],e.inputs[0])
    _M[k]=m;return m
def linem():
    if 'line' in _M:return _M['line']
    m=bpy.data.materials.new('line');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');e.inputs[0].default_value=lin(NAVY);tr=N.new('ShaderNodeBsdfTransparent');g=N.new('ShaderNodeNewGeometry');x=N.new('ShaderNodeMixShader');L.new(g.outputs['Backfacing'],x.inputs[0]);L.new(tr.outputs[0],x.inputs[1]);L.new(e.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0]);_M['line']=m;return m
# ---------------------------------------------------------------- meshes
def obj(v,f,m,smooth=0,cols=None,bevel=0.,seg=2,sub=0,toonish=0):
    me=bpy.data.meshes.new('m');v=np.asarray(v,float);me.from_pydata(v.tolist(),[],[list(map(int,q)) for q in f] if not isinstance(f,np.ndarray) else f.tolist());me.update();o=bpy.data.objects.new('o',me);S.collection.objects.link(o);me.materials.append(m)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if cols is not None:   # one colour a face
        a=me.color_attributes.new('Col','FLOAT_COLOR','CORNER');n=np.array([p.loop_total for p in me.polygons]);a.data.foreach_set('color',np.repeat(np.asarray(cols,np.float32),n,0).ravel())
    if bevel:b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=.6;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));w=o.modifiers.new('w','WEIGHTED_NORMAL')
    if sub:q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub
    if toonish:o.visible_diffuse=o.visible_glossy=False
    return o
BXF=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
class Batch:   # hundreds of little boxes or quads as one thing, each with its own shade
    def __init__(s,seed=0):s.v=[];s.f=[];s.c=[];s.n=0;s.r=np.random.default_rng(seed)
    def add(s,v,f,col,jit=0.):
        c=np.array(lin(col) if isinstance(col,str) else col);k=1+s.r.normal()*jit;c=np.r_[np.clip(c[:3]*k,0,1),1];s.v.append(np.asarray(v,float));s.f+=[tuple(i+s.n for i in q) for q in f];s.c+=[c]*len(f);s.n+=len(v)
    def box(s,c,h,col,R=None,jit=0.,tap=1.):
        v=np.array([(x*(tap if z>0 else 1),y*(tap if z>0 else 1),z) for z in(-1,1) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],float)*np.asarray(h,float);v=v if R is None else v@np.asarray(R).T;s.add(v+np.asarray(c,float),BXF,col,jit)
    def done(s,m=None,bevel=0.,**k):return obj(np.concatenate(s.v),s.f,m or mat('FFFFFF',attr=1),cols=s.c,bevel=bevel,**k)
Rx=lambda a:(lambda c,s_:np.array([[1,0,0],[0,c,-s_],[0,s_,c]]))(math.cos(math.radians(a)),math.sin(math.radians(a)))
Ry=lambda a:(lambda c,s_:np.array([[c,0,s_],[0,1,0],[-s_,0,c]]))(math.cos(math.radians(a)),math.sin(math.radians(a)))
Rz=lambda a:(lambda c,s_:np.array([[c,-s_,0],[s_,c,0],[0,0,1]]))(math.cos(math.radians(a)),math.sin(math.radians(a)))
def box(c,h,m,bevel=.012,R=None,seg=2,tap=1.):b=Batch();b.box(c,h,'FFFFFF',R,0,tap);return obj(np.concatenate(b.v),b.f,m,bevel=bevel,seg=seg)
def lathe(c,pr,m,n=40,R=None,cap=1,smooth=1,**k):
    a=np.linspace(0,2*math.pi,n,endpoint=False);v=np.array([[(r*math.cos(t),r*math.sin(t),z) for t in a] for r,z in pr]).reshape(-1,3);v=(v if R is None else v@np.asarray(R).T)+np.asarray(c,float);f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pr)-1) for j in range(n)]
    if cap:f+=[tuple(range(n))[::-1],tuple((len(pr)-1)*n+j for j in range(n))]
    o=obj(v,f,m,smooth=smooth,**k);e=o.modifiers.new('e','EDGE_SPLIT') if smooth else 0
    if smooth:e.split_angle=.7
    return o
def spl(P,m=12):
    P=np.asarray(P,float);Q=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]];o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,m,endpoint=False):a,b,c,d=Q[i-1:i+3];o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-1]])
def tubev(P,r,n=12):
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;u=np.cross(T[0],A(.13,.2,1));u/=np.linalg.norm(u);V=[];r=np.broadcast_to(np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,np.size(r)),np.atleast_1d(r)) if np.size(r)>1 else r,(len(P),))
    for i in range(len(P)):u=u-T[i]*(u@T[i]);u/=np.linalg.norm(u)+1e-9;w=np.cross(T[i],u);V+=[P[i]+(u*math.cos(a)+w*math.sin(a))*r[i] for a in np.linspace(0,2*math.pi,n,endpoint=False)]
    f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((len(P)-1)*n+j for j in range(n))];return np.array(V),f
def tube(P,r,m,n=12,sp=1,**k):v,f=tubev(spl(P) if sp else P,r,n);return obj(v,f,m,smooth=1,**k)
# ---------------------------------------------------------------- green things
GR=('3E8E2E','55A838','2F7426','6CBB45','478F2C')
def leaves(P,N,s,cols=GR,seed=0,spread=.8):   # folded leaves over any set of points
    r=np.random.default_rng(seed);n=len(P);N=N+r.normal(size=(n,3))*spread;N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;U_=np.cross(N,r.normal(size=(n,3)));U_/=np.linalg.norm(U_,axis=1)[:,None]+1e-9;W=np.cross(N,U_);k=(s*r.uniform(.65,1.25,n))[:,None];v=np.stack([P-U_*k,P-W*k*.52+N*k*.16,P+U_*k*1.05,P+W*k*.52+N*k*.16],1).reshape(-1,3);f=np.arange(n)[:,None]*4;f=np.concatenate([f+[0,1,2],f+[0,2,3]]);C=np.array([lin(c) for c in cols]);c=C[r.integers(0,len(C),n)]*np.r_[1,1,1,1];c[:,:3]*=r.uniform(.78,1.18,(n,1));return obj(v,f,leafm(),cols=np.concatenate([c,c]).clip(0,1))
def ball_pts(c,R,n,seed=0,sq=(1,1,1),hemi=0):r=np.random.default_rng(seed);d=r.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];d[:,2]=np.abs(d[:,2]) if hemi else d[:,2];return np.asarray(c)+d*R*np.asarray(sq)*r.uniform(.80,1.03,(n,1)),d
def bush(c,R,n=1500,s=.05,cols=GR,seed=0,sq=(1,1,1),hemi=0):P,d=ball_pts(c,R,n,seed,sq,hemi);leaves(P,d,s,cols,seed);w=np.asarray(sq)*R*.86;lathe(c,[(max(.001,math.sin(a)),-math.cos(a)) for a in np.linspace(.02,3.12,14)],mat('24581E'),16,np.diag(w))
FL=('E8506A','F6C63A','FFFFFF','F08AB0','D83A3A')
def flowers(P,s=.035,seed=0):leaves(P,np.tile(A(0,-.7,.7),(len(P),1)),s,FL,seed,.6)
_G={}
def lawn(x0,x1,y0,y1,h=.13,skip=None,seed=0,dens=1500,near=None):   # patches of real blades, laid like turf
    r=np.random.default_rng(seed);key=(h,dens)
    if key not in _G or _G[key] is None:
        V=[];F=[];C=[];n=0
        for i in range(dens):
            p=r.uniform(-.5,.5,2);a=r.uniform(0,6.28);hh=h*r.uniform(.5,1.2);b=r.uniform(.15,.75)*hh;w=.0065*r.uniform(.8,1.4);d=A(math.cos(a),math.sin(a),0);u=A(-d[1],d[0],0);o=A(p[0],p[1],0);q=[o-u*w,o+u*w,o+d*b*.30+u*w*.8+A(0,0,hh*.55),o+d*b*.30-u*w*.8+A(0,0,hh*.55),o+d*b+A(0,0,hh)];V+=q;F+=[(n,n+1,n+2,n+3),(n+3,n+2,n+4)];n+=5;c=np.array(lin(('4FA02C','67B83A','3C8624','7CC648')[r.integers(4)]));c[:3]*=r.uniform(.8,1.15);C+=[c*.62,c];C[-2][3]=1
        t=obj(V,F,leafm(),cols=C);t.hide_render=True;_G[key]=t.data
    for x in np.arange(x0+.5,x1,.96):
        for y in np.arange(y0+.5,y1,.96):
            if skip and skip(x,y):continue
            o=bpy.data.objects.new('g',_G[key]);o.location=(x,y,0);o.rotation_euler=(0,0,r.integers(4)*math.pi/2+r.uniform(-.2,.2));S.collection.objects.link(o)
    box(((x0+x1)/2,(y0+y1)/2,-.03),((x1-x0)/2,(y1-y0)/2,.03),mat('57A62E',sc=4,var=.2),0)
# ---------------------------------------------------------------- people, measured in their own height
U=lambda k,*d:__import__('functools').reduce(lambda a,b:smin(a,b,k),d)
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
SM=lambda a,b,k=.10:-smin(-a,-b,k)
SMN=lambda L,k:__import__('functools').reduce(lambda a,b:smin(a,b,k),L)
def cone(p,a,b,r0,r1):a,b=A(*a),A(*b);d=b-a;t=np.clip(((p-a)@d)/(d@d+1e-12),0,1);return np.linalg.norm(p-a-t[:,None]*d,axis=1)-(r0+(r1-r0)*t)
def elp(p,c,r,R=None):q=p-A(*c);q=q if R is None else q@R;r=A(*r);k=np.linalg.norm(q/r,axis=1);g=np.linalg.norm(q/r**2,axis=1)+1e-9;return k*(k-1)/g
def sdf(f,lo,hi,s):   # look roughly everywhere, then closely only near the skin
    lo,hi=A(*lo),A(*hi);q=4;nc=np.ceil((hi-lo)/(s*q)).astype(int)+1;n=(nc-1)*q+1;ax=[lo[i]+np.arange(nc[i])*s*q for i in range(3)];g=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3);c=f(g).reshape(nc);b=np.abs(c)<s*q*2.1
    cell=np.zeros(nc-1,bool)
    for x in(0,1):
        for y in(0,1):
            for z in(0,1):cell|=b[x:nc[0]-1+x,y:nc[1]-1+y,z:nc[2]-1+z]
    V=np.repeat(np.repeat(np.repeat(np.where(c>0,1.,-1.)*s*q,q,0),q,1),q,2)[:n[0],:n[1],:n[2]].copy();m=np.zeros(n,bool);k=np.repeat(np.repeat(np.repeat(cell,q,0),q,1),q,2)
    for x in(0,1):
        for y in(0,1):
            for z in(0,1):m[x:n[0]-1+x,y:n[1]-1+y,z:n[2]-1+z]|=k
    I=np.nonzero(m);V[I]=f(np.stack([lo[i]+I[i]*s for i in range(3)],1));v,F,_,_=marching_cubes(V,0,spacing=(s,)*3,mask=None);v=v+lo;e=s*.6;N=np.stack([f(v+e*np.eye(3)[i])-f(v-e*np.eye(3)[i]) for i in range(3)],1);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    if ((np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]])*N[F[:,0]]).sum(1)).mean()<0:F=F[:,::-1]
    return v,F,N
_KEEP={}
def ik(a,h,l0,l1,pole):
    d=h-a;L=min(np.linalg.norm(d),(l0+l1)*.999);u=d/(np.linalg.norm(d)+1e-9);h=a+u*L;x=(l0*l0-l1*l1+L*L)/(2*L);q=math.sqrt(max(0,l0*l0-x*x));p=pole-u*(pole@u);p/=np.linalg.norm(p)+1e-9;return a+u*x+p*q,h
WHT,SHW='F6F3FC','BBAADF'
class Person:
    """o: hair,hairc,top,topc,legc,shoe=(l,r),face..  pose: lh,rh hands; le,re elbow pole; lf,rf feet; hip; yaw,pitch,roll of the head; lean"""
    def __init__(s,pos,turn=0,H=1.,line=.0075,**o):
        s.H=H;s.p=A(*pos);s.R=Rz(turn);s.ln=line*1.75;s.o=o;s.build()
    def w(s,v):return (np.asarray(v,float)*s.H)@s.R.T+s.p
    _rec=None
    def once(s,key,make,R,t,sc=1.):   # sculpt it one time, in its own space, then only move it
        if key not in _KEEP:s._rec=[];make();_KEEP[key]=s._rec;s._rec=None
        for v,F,m,N,l,sm in _KEEP[key]:s.put(v*sc@R.T+t,F,m,None if N is None else N@R.T,l,sm)
    def put(s,v,F,m,N=None,line=1.,smooth=1):
        if s._rec is not None:s._rec.append((np.asarray(v,float),F,m,N,line,smooth));return
        ob=obj(s.w(v),F,m,smooth=smooth,toonish=1)
        if line and N is not None:h=obj(s.w(v+N*(s.ln*line*(.80+.55*np.clip((N@s.R.T)@A(.66,.10,-.74),-.35,1)))[:,None]),F,linem(),smooth=1,toonish=1);h.visible_shadow=False
        return ob
    def part(s,f,lo,hi,m,st=.0062,line=1.):v,F,N=sdf(f,lo,hi,st);s.put(v,F,m,N,line);return v,N
    def ink(s,P,r=.0022,col=NAVY,sp=1):v,f=tubev(spl(P,8) if sp else P,[r*.5,r*1.4,r*1.4,r*.5],7);s.put(v,f,flatm(col),None,0)
    # --- the head: everything drawn on it follows the ball
    def on(s,x,y,k=1.004):   # x right, y up, in head radii, as seen from the front
        q=np.stack([np.asarray(x,float),np.asarray(y,float)],-1);r=np.linalg.norm(q,axis=-1)[...,None].clip(1e-6);a=r*1.03;d=np.concatenate([q/r*np.sin(a),-np.cos(a)],-1)[...,[0,2,1]];return (d*s.hr*k)@s.HR.T+s.hc
    def fill(s,P,m,k=1.006,cols=None,rings=6):
        P=np.asarray(P,float);c=P.mean(0);n=len(P);V=[c]+[c+(p-c)*t for t in np.linspace(0,1,rings+1)[1:] for p in P];V=np.array(V);f=[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+i*n+j,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n,1+i*n+(j+1)%n) for i in range(rings-1) for j in range(n)];C=None
        if cols is not None:fy=np.array([V[list(q)].mean(0)[1] for q in f]);t=((fy-P[:,1].min())/(np.ptp(P[:,1])+1e-9))[:,None];t=np.clip((t-.02)*1.75,0,1)**.75;C=np.array(lin(cols[0]))*(1-t)+np.array(lin(cols[1]))*t
        return obj(s.w(s.on(V[:,0],V[:,1],k)),f,m,cols=C,toonish=1)
    def stroke(s,P,w,m,k=1.010):
        P=spl(P,8);w=np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(w)),w)*1.28;T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;n=np.c_[-T[:,1],T[:,0]]*w[:,None]/2;V=np.r_[P+n,P-n];m_=len(P);return obj(s.w(s.on(V[:,0],V[:,1],k)),[(i,i+1,m_+i+1,m_+i) for i in range(m_-1)],m,toonish=1)
    def face(s,eyes='half',brow=0.,ang=0.,mouth='smile',look=(0,0),lash=0,scar=0,nick=0,bc=NAVY,**_):
        ink=flatm(NAVY);gm=flatm('FFFFFF',1);ec=s.o.get('eye','7A4FE0');z_=[int(ec[i:i+2],16) for i in(0,2,4)];dk='%02X%02X%02X'%tuple(int(q*.05+r_) for q,r_ in zip(z_,(12,7,34)));br='%02X%02X%02X'%tuple(int(q+(255-q)*.38) for q in z_);sp=.375;ew,eh=.232,.255;ey=.02
        for q in(-1,1):
            cx=q*sp+look[0]*.10;cy=ey+look[1]*.08;lid=dict(half=.30,open=1.,wide=1.08,tired=.02,shut=None,happy=None)[eyes] if isinstance(eyes,str) else (eyes if eyes>-.62 else None)
            a=np.linspace(0,2*math.pi,40,endpoint=False);X=cx+ew*np.cos(a);Y=cy+eh*np.sin(a)*(1. if lid is None or lid<1.05 else 1.12)
            if lid is None:s.stroke([(cx-ew,cy+(-.02 if eyes=='happy' else .02)),(cx,cy+(.10 if eyes=='happy' else -.05)),(cx+ew,cy+(-.02 if eyes=='happy' else .02))],[.03,.072,.072,.03],ink)
            else:
                t=cy+eh*lid;Y=np.minimum(Y,t);s.fill(np.c_[X,Y],gm,cols=(ec,dk),rings=9);wl=ew*math.sqrt(max(0,1-min(1,lid)**2));
                if lid<.95:s.stroke([(cx-wl*1.16,t-.012),(cx,t+.012),(cx+wl*1.16,t-.012)],[.03,.062,.03],ink)
                if lash:[s.stroke([(cx+q*ew*(.80+.12*j),t-.015-.05*j),(cx+q*ew*(1.22+.16*j),t+.055-.05*j)],[.032,.010],ink) for j in(0,1)]
            by=cy+.375+.06*brow;L=[(cx-q*.17,by-.03-ang*.0050),(cx-q*.02,by+.035),(cx+q*.185,by-.035+ang*.0050)]
            if nick and q>0:s.stroke([L[0],(cx+.045,by+.036)],[.050,.105,.100],flatm(bc));s.stroke([(cx+.085,by+.026),L[2]],[.090,.034],flatm(bc))
            else:s.stroke(L,[.050,.108,.096,.030],flatm(bc))
        my=-.43
        if mouth=='smile':s.stroke([(-.185,my+.055),(-.10,my-.010),(0,my-.034),(.10,my-.010),(.185,my+.055)],[.040,.040,.046,.040,.040],ink)
        if mouth=='flat':s.stroke([(-.095,my),(.095,my)],[.030,.046,.030],ink)
        if mouth=='smirk':s.stroke([(-.11,my-.005),(.03,my-.030),(.165,my+.055)],[.026,.044,.044,.040],ink)
        if mouth in('open','laugh'):
            k=1. if mouth=='open' else 1.35;t=np.linspace(0,1,14);up=np.c_[-.17*k+.34*k*t,my+.055-.035*np.sin(t*math.pi)];dn=np.c_[.17*k-.34*k*t,my+.055-.23*k*np.sin(t*math.pi)**.75];P=np.r_[up,dn[1:-1]];s.fill(P,flatm('5A0F28'),1.008);z=my+.055-.23*k;c=np.c_[.09*k*np.cos(np.linspace(0,6.1,18)),z+.075*k+.050*k*np.sin(np.linspace(0,6.1,18))];s.fill(c,flatm('E0506A'),1.011,rings=3);s.fill(np.r_[up,np.c_[.15*k-.30*k*t,my+.012-.035*np.sin(t*math.pi)]],flatm('FFFFFF'),1.012,rings=3);s.stroke(np.r_[P,P[:2]][::2],[.030,.030],ink,1.014)
        if isinstance(mouth,tuple):   # talking: how far open, how wide, how much of a smile
            mo,mw,mc=mouth;W0=.185*mw
            if mo<.10:s.stroke([(-W0,my+.036*mc),(0,my-.028*mc),(W0,my+.036*mc)],[.030,.044,.044,.030],ink)
            else:
                t=np.linspace(0,1,14);up=np.c_[-W0+2*W0*t,my+.045+.02*mc*np.abs(2*t-1)-.02*np.sin(t*math.pi)];dn=np.c_[W0-2*W0*t,my+.045-.24*mo*np.sin(t*math.pi)**.7];P=np.r_[up,dn[1:-1]];s.fill(P,flatm('5A0F28'),1.008)
                if mo>.35:a=np.linspace(0,6.1,18);s.fill(np.c_[W0*.55*np.cos(a),my+.045-.24*mo+.060*mo+.045*mo*np.sin(a)],flatm('E0506A'),1.011,rings=3)
                if mo>.30:s.fill(np.r_[up,np.c_[W0*.88-2*W0*.88*t,my+.045-.045*mo-.02*np.sin(t*math.pi)]],flatm('FFFFFF'),1.012,rings=3)
                s.stroke(np.r_[P,P[:2]][::2],[.030,.030],ink,1.014)
        if mouth=='oh':a=np.linspace(0,2*math.pi,24,endpoint=False);P=np.c_[.105*np.cos(a),my-.03+.135*np.sin(a)];s.fill(P,flatm('5A0F28'),1.008);s.fill(np.c_[.070*np.cos(a),my-.100+.050*np.sin(a)],flatm('E0506A'),1.011,rings=3);s.stroke(np.r_[P,P[:2]][::2],[.040,.040],ink,1.014)
        if scar:[s.stroke([(.62-.045,-.10+j*.05),(.62+.045,-.10-j*.05)],[.012,.026,.012],ink) for j in(-1,1)]
    def hand(s,h,d,sd,kind='relax'):   # a white glove of a hand.  sd: +1 when the thumb goes to the right
        d=d/(np.linalg.norm(d)+1e-9);k=s.a['hand'];fw=A(0,-1,0)-d*(A(0,-1,0)@d);fw=fw/np.linalg.norm(fw) if np.linalg.norm(fw)>.25 else A(0,0,1);side=np.cross(fw,d)*sd;m=toon(WHT,SHW,cut=-.45);P=lambda x,y,z:h+(side*x+fw*y+d*z)*k   # x towards the thumb, y towards us, z along the arm
        if kind=='relax':   # hanging: a closed mitten seen edge on, thumb in front
            f=lambda p:U(.012*k,cone(p,P(0,0,.004),P(-.004,0,.030),.0255*k,.0300*k),cone(p,P(-.006,.003,.036),P(-.001,.006,.072),.0275*k,.0205*k),cone(p,P(.012,.016,.018),P(.018,.022,.047),.0130*k,.0115*k));L=[[(x,.034,.062),(x*.9,.026,.080),(x*.8,.014,.090)] for x in(-.016,-.004)]
        elif kind=='open':   # palm to us, four round fingers and a thumb
            F=[(-.021,.040,-.030,.060),(-.007,.044,-.010,.074),(.008,.044,.011,.073),(.021,.040,.031,.060)];f=lambda p:SMN([U(.010*k,cone(p,P(0,0,.004),P(0,0,.026),.0250*k,.0310*k),cone(p,P(.020,.004,.014),P(.046,.006,.030),.0130*k,.0120*k))]+[cone(p,P(a,0,b),P(c,.003,e),.0125*k,.0120*k) for a,b,c,e in F],.0055*k);L=[]
        elif kind=='point':f=lambda p:SMN([U(.010*k,cone(p,P(0,0,.004),P(0,.002,.030),.0250*k,.0300*k),cone(p,P(.014,.018,.020),P(.004,.027,.036),.0125*k,.0115*k)),cone(p,P(.012,.004,.040),P(.014,.004,.092),.0125*k,.0110*k)],.006*k);L=[[(-.016,.028,.030),(-.016,.026,.052)],[(-.004,.031,.032),(-.004,.028,.055)]]
        else:f=lambda p:U(.010*k,cone(p,P(0,0,.004),P(0,.002,.030),.0255*k,.0315*k),cone(p,P(.018,.018,.018),P(-.002,.030,.036),.0130*k,.0120*k));L=[[(x,.030-abs(x)*.25,.034),(x,.024-abs(x)*.25,.058)] for x in(-.016,-.002,.013)]
        s.part(f,h-.115*k-.02,h+.115*k+.02,m,.0040,.80)
        for q in L:s.ink([P(*z) for z in q],.0019)
    AGES=dict(man=dict(hr=.177,nz=.640,hz=.330,sh=.076,ch=.106,wa=.108,dp=.072,arm=.119,leg=(.053,.047,.050),foot=1.10,hand=1.16),woman=dict(hr=.174,nz=.646,hz=.345,sh=.070,ch=.094,wa=.092,dp=.064,arm=.117,leg=(.047,.042,.045),foot=1.02,hand=1.06),
        kid=dict(hr=.194,nz=.600,hz=.302,sh=.074,ch=.101,wa=.104,dp=.069,arm=.107,leg=(.049,.045,.048),foot=1.16,hand=1.16),small=dict(hr=.232,nz=.522,hz=.236,sh=.074,ch=.102,wa=.108,dp=.073,arm=.090,leg=(.047,.046,.049),foot=1.20,hand=1.14),baby=dict(hr=.262,nz=.460,hz=.188,sh=.072,ch=.102,wa=.110,dp=.078,arm=.076,leg=(.048,.047,.049),foot=1.12,hand=1.10))
    def build(s):
        o=s.o;a=s.a=s.AGES[o.get('age','man')];g=o.get('build',1.);T=a['nz']-a['hz'];kt=T/.28;kx=a['ch']*g/.118;hz,nz,ft=a['hz'],a['nz'],a['foot'];al=a['arm'];sz=nz-.066*kt;zz=lambda z:hz+(z-.325)*kt
        hx=a['sh']*g+al*.58+.006;P=dict(lh=(-hx,-.022,sz-al*1.90),rh=(hx,-.022,sz-al*1.90),le=(-.6,.6,-.1),re=(.6,.6,-.1),lf=(-.058*ft,0,0),rf=(.058*ft,0,0),hip=(0,0,hz),lk=(-.12,-1,0),rk=(.12,-1,0),lean=0,yaw=0,pitch=0,roll=0,lt=-11,rt=11,lhk='relax',rhk='relax',lfp=0,rfp=0);P.update(o.get('pose',{}));hip=A(*P['hip']);B=Rx(P['lean'])@Ry(P.get('tilt',0));bd=lambda q:hip+B@(A(*q)-A(0,0,hz));s.bd=bd;s.sz=sz
        neck=bd((0,0,nz));s.hr=a['hr'];s.HR=B@Rz(P['yaw'])@Rx(P['pitch'])@Ry(P['roll']);s.hc=neck+s.HR@A(0,-.004,s.hr*1.035)
        # legs: soft trousers that narrow at the knee and break over the shoe
        L=[];ll=(hz-.062*ft)/2+.004;r0,r1,r2=[q*g**.5 for q in a['leg']]
        for q,f,k,tu,fp in((-1,P['lf'],P['lk'],P['lt'],P['lfp']),(1,P['rf'],P['rk'],P['rt'],P['rfp'])):
            Q=Rz(tu)@Rx(-fp);h=hip+B@A(q*.047*kx,0,.004);an=A(*f)+Q@A(0,.010,.058)*ft;kn,an2=ik(h,an,ll,ll,A(*k));L.append((h,kn,an2,q,A(*f),Q))
        lo=np.min([np.min(z[:3],0) for z in L],0)-.09;hi=np.max([np.max(z[:3],0) for z in L],0)+.10
        def trous(p):
            d=elp((p-hip)@B,(0,0,.012),(.080*kx*g**.5,a['dp']*.90,.046))
            for h,k,an,_,_,Q in L:u=(an-k)/(np.linalg.norm(an-k)+1e-9);e=an+u*.012*ft;d=smin(d,SM(U(.020,cone(p,h,k,r0,r1),cone(p,k,e-u*.03,r1,r1*.98),cone(p,e-u*.034,e,r1*.98,r2)),(p-e)@u,.008),.016)
            return d
        s.part(trous,lo,hi,toon(o['legc']),.0058)
        for h,k,an,q,f,Q in L:
            c=o['shoe'][0 if q<0 else 1];kd=o.get('shoek','trainer')
            def shoe(f=A(0,0,0),Q=np.eye(3)):
                loc=lambda p:((p-f)@Q)/ft;W=lambda *v:f+Q@A(*v)*ft;bb=(f-A(.13,.13,.05)*ft,f+A(.13,.13,.13)*ft)
                up=lambda p:(lambda z:U(.018,elp(z,(0,.012,.040),(.0345,.044,.042)),elp(z,(0,-.044,.030),(.0410,.056,.034)))*ft)(loc(p));sole=lambda p:(lambda z:SM(U(.02,elp(z,(0,.014,.010),(.0385,.049,.05)),elp(z,(0,-.044,.010),(.0450,.062,.05))),np.abs(z[:,2]-.0085)-.0095,.005)*ft)(loc(p))
                s.part(lambda p:np.maximum(up(p),-(loc(p)[:,2]-.010)*ft),*bb,toon(c),.0048);sc_='3A2620' if kd!='trainer' else 'E2263C' if c=='F6F3FA' else 'F6F3FA';s.part(sole,*bb,toon(sc_,SHW if sc_=='F6F3FA' else None),.0042,.85)
                if kd=='trainer':
                    s.part(lambda p:SM(up(p)-.0012*ft,(loc(p)[:,1]+.083)*ft,.004),*bb,toon('F6F3FA',SHW),.0040,.0);front=lambda x,y:W(x,y,.030+.034*math.sqrt(max(0,1-(x/.041)**2-((y+.044)/.056)**2))+.001)
                    for y in(-.030,-.016,-.002):s.ink([W(-.016,y,.0655-.02*abs(y+.044)*0+(.012 if y>-.01 else .002)),W(0,y,.069+(.012 if y>-.01 else .002)),W(.016,y,.0655+(.012 if y>-.01 else .002))],.0022*ft,'FFFFFF' if c!='F6F3FA' else 'C9BEE0')
                else:s.ink([W(-.030,-.030,.052),W(0,-.040,.064),W(.030,-.030,.052)],.0022*ft)
            s.once(('shoe',c,kd,ft),shoe,Q,f)
            bend=np.linalg.norm(np.cross((k-h),(an-k)))/(ll*ll);[s.ink([k+A(q*(.002+.012*j),-r1*1.0,.004-.018*j),k+A(q*(.030+.006*j),-r1*.80,.030-.016*j)],.0030) for j in(0,1)];u=(an-k)/np.linalg.norm(an-k);e=an-u*.010;s.ink([e+Q@A(-r2*.55,-r2*.86,.002),e+Q@A(r2*.05,-r2*1.02,.010),e+Q@A(r2*.45,-r2*.92,.008)],.0019)
        # top and sleeves in one skin
        AR=[]
        for q,h,e,hk in((-1,P['lh'],P['le'],P['lhk']),(1,P['rh'],P['re'],P['rhk'])):sh=bd((q*a['sh']*g,.002,sz));el,ha=ik(sh,A(*h),al,al,A(*e));AR.append((sh,el,ha,q,hk))
        short=o.get('short',0);dp=a['dp'];rib='%02X%02X%02X'%tuple(int(int(o['topc'][q_:q_+2],16)*(.80 if o['top'] in('cardi','bomber','shirt','hoodie') else 1)) for q_ in(0,2,4));hem=hz-(.034 if o.get('top') in('blazer','cardi','hoodie') else .020)*kt;ar=.94+.14*kx
        def body(p):z=(p-hip)@B+A(0,0,hz);return U(.034,elp(z,(0,0,nz-.108*kt),(a['ch']*g,dp*1.06,.098*kt)),elp(z,(0,-.006*(g-1)*8,hz+.085*kt),(a['wa']*g*1.02,dp*(1.02+.9*(g-1)),.100*kt)),elp(z,(0,0,hz-.004),(a['wa']*g*1.07,dp*(1.08+.9*(g-1)),.080)))
        def topf(p):
            d=SM(body(p),hem-((p-hip)@B+A(0,0,hz))[:,2],.012)
            for sh,el,ha,q,_ in AR:u=(ha-el)/np.linalg.norm(ha-el);v=(el-sh)/np.linalg.norm(el-sh);s0=sh-B@A(-q*.006,0,.012);m0=s0+(el-s0)*.42;d=smin(d,cone(p,s0,m0,.0420*ar,.0400*ar),.034);d=smin(d,(U(.014,cone(p,m0,el,.0400*ar,.0375*ar),cone(p,el,ha-u*.012,.0380*ar,.0350*ar)) if not short else SM(cone(p,s0,el,.0420*ar,.0465*ar),(p-(sh+(el-sh)*.74))@v,.010)),.007)
            return d
        pts=np.array([z for q in AR for z in q[:3]]+[neck,hip]);s.part(topf,pts.min(0)-.10,pts.max(0)+.09,toon(o['topc']))
        for sh,el,ha,q,hk in AR:
            u=(ha-el)/np.linalg.norm(ha-el)
            if short:s.part(lambda p:SM(U(.012,cone(p,sh,el,.0310*ar,.0300*ar),cone(p,el,ha,.0300*ar,.0250*ar)),-(p-(sh+(el-sh)*.66))@((el-sh)/np.linalg.norm(el-sh)),.006),np.minimum(sh,np.minimum(el,ha))-.05,np.maximum(sh,np.maximum(el,ha))+.05,toon(WHT,SHW),.0052,.85)
            else:c=ha-u*.016;s.part(lambda p:SM(cone(p,c-u*.05,c+u*.05,.0385*ar,.0385*ar),np.abs((p-c)@u)-.0170,.012),c-.068,c+.068,toon(o.get('cuffc',rib)),.0046,.8);[s.ink([el+A(q*.006,-.0390*ar,.016-.018*j),el+A(q*.032,-.026*ar,.030-.018*j)],.0030) for j in(0,1)]
            s.hand(ha,ha-el,-q,hk)
        def on(x,z,k=.003):   # front of the clothes: cast straight back onto the cloth
            x=x*kx;z=zz(z);y=np.linspace(-.20,.02,110);q=np.array([bd((x,yy,z)) for yy in y]);v=body(q);i=np.nonzero(v<0)[0];j=i[0] if len(i) else 0;yy=(y[j-1]+(y[j]-y[j-1])*v[j-1]/(v[j-1]-v[j]) if j>0 else -dp);return bd((x,yy-k,z))
        s.onb=on
        def patch(Q,m,k=.0025,n=7):
            Q=np.asarray(Q,float);c=Q.mean(0);m_=len(Q);V=[c]+[c+(q-c)*t for t in np.linspace(0,1,n+1)[1:] for q in Q];f=[(0,1+(j+1)%m_,1+j) for j in range(m_)]+[(1+i*m_+j,1+i*m_+(j+1)%m_,1+(i+1)*m_+(j+1)%m_,1+(i+1)*m_+j) for i in range(n-1) for j in range(m_)];s.put([on(x,z,k) for x,z in V],f,m,None,0,1)
        rs=lambda Q,n=8:np.concatenate([np.linspace(a,b,n,endpoint=False) for a,b in zip(np.array(Q,float),np.roll(np.array(Q,float),-1,0))])
        ln=lambda Q,r=.0023,k=.002:s.ink([on(x,z,k) for x,z in np.concatenate([np.linspace(a,b,5) for a,b in zip(np.array(Q,float),np.array(Q,float)[1:])])],r,sp=0)
        t=o['top'];dot=lambda x,z,c,r=.0062:s.put(*(lambda p:(lambda v,f:(v+p,f))(*tubev(np.array([(0,.002,0),(0,-.004,0)]),r,14)))(on(x,z,.002)),flatm(c),None,0)
        if t in('blazer','cardi','shirt'):
            zb=.445 if t=='blazer' else .425;und=toon(o.get('under','F6F3FA'),SHW if 'under' not in o else None,cut=-.5);patch(rs([(-.040,.596),(.040,.596),(0,zb)]),und)
            if t=='blazer':patch(rs([(-.013,.588),(.013,.588),(.009,.572),(.019,.480),(0,.458),(-.019,.480),(-.009,.572)],4),flatm(o.get('tie','D8263E')),.0045);ln([(-.013,.588),(-.009,.572),(-.019,.480),(0,.458),(.019,.480),(.009,.572),(.013,.588)],.0016,.005);[ln([(q*.044,.598),(q*.076,.548),(q*.054,.532),(0,zb)]) for q in(-1,1)];[ln([(q*.046,.386),(q*.088,.390)]) for q in(-1,1)];dot(.010,.405,'F2C14E')
            else:ln([(-.042,.598),(0,zb),(.042,.598)]);[ln([(q*.042,.392),(q*.086,.392),(q*.084,.348),(q*.044,.348),(q*.042,.392)],.0018) for q in(-1,1)];[dot(.010,z,'F2C14E') for z in(.392,.358)]
            ln([(0,zb),(0,.296)])
        if t=='hoodie':
            ln([(-.060,.352),(-.052,.408),(.052,.408),(.060,.352)]);[s.ink([on(q*.016,.578,.006),on(q*.018,.545,.007),on(q*.017,.520,.006)],.0034,o.get('cord','F6F3FA')) for q in(-1,1)];c0=lambda q:bd((0,.012,nz-.004));v=[bd((a['sh']*.62*math.cos(q),dp*.30-dp*1.02*math.sin(q)*.95,nz-.018-.020*math.sin(q))) for q in np.linspace(0,2*math.pi,22)];s.part(lambda p:np.min(np.linalg.norm(p[:,None]-np.array(v)[None],axis=2),1)-.0185*kt,neck-A(.13,.13,.08),neck+A(.13,.13,.06),toon(o['topc']),.0036,.9)
        if t=='tee' and 'logo' in o:patch(rs([(-.036,.505),(.036,.505),(.036,.440),(-.036,.440)],4),flatm(o['logo'])) if o.get('logok')!='star' else patch([(.040*(1 if i%2==0 else .45)*math.sin(i*math.pi/5),.475+.042*(1 if i%2==0 else .45)*math.cos(i*math.pi/5)) for i in range(10)],flatm(o['logo']))
        if t=='dung':
            c=toon(o['legc']);patch(rs([(-.052,.520),(.052,.520),(.066,.430),(.118,.395),(.118,.297),(-.118,.297),(-.118,.395),(-.066,.430)],5),c,.0065);ln([(-.108,.395),(-.066,.430),(-.052,.520),(.052,.520),(.066,.430),(.108,.395)],.0022,.0085);ln([(-.030,.470),(.030,.470),(.028,.425),(-.028,.425),(-.030,.470)],.0017,.004)
            for q in(-1,1):s.ink([on(q*.045,.512,.004),on(q*.058,.560,.005),on(q*.060,.590,.004)],.0085,o['legc']);dot(q*.045,.508,'F2C14E',.0075)
        if o.get('stripe'):
            for z in(.520,.462,.404,.346):patch(rs([(-.098,z+.013),(.098,z+.013),(.098,z-.013),(-.098,z-.013)],7),flatm(o['stripe']),.0022,4)
        if t=='bomber':ln([(0,.590),(0,.312)],.0032);ln([(-.108,.330),(.108,.330)]);[ln([(q*.040,.420),(q*.078,.375)]) for q in(-1,1)];patch(rs([(-.010,.590),(.010,.590),(.010,.318),(-.010,.318)],4),flatm(o.get('zip','F6F3FA')),.003)
        if o.get('apron'):patch(rs([(-.050,.530),(.050,.530),(.062,.440),(.096,.405),(.098,.300),(-.098,.300),(-.096,.405),(-.062,.440)],5),flatm(o['apron']),.0060);ln([(-.096,.405),(-.062,.440),(-.050,.530),(.050,.530),(.062,.440),(.096,.405)],.0020,.008);ln([(-.036,.392),(.036,.392),(.034,.340),(-.034,.340),(-.036,.392)],.0017,.008)
        if o.get('badge'):dot(.050,.500,o['badge'],.012)
        if o.get('vis'):[patch(rs([(-.100,z+.014),(.100,z+.014),(.100,z-.014),(-.100,z-.014)],7),flatm('FFF27A'),.0026,4) for z in(.470,.392)]
        if o.get('skirt'):c0,c1=bd((0,0,hz+.035)),bd((0,.004,hz-.120*kt*hz/.37));u_=(c1-c0)/np.linalg.norm(c1-c0);s.part(lambda p:SM((lambda h:np.linalg.norm((p-c0-h[:,None]*u_)/A(1.,.84,1.),axis=1)-(a['wa']*g*.80+h*.50))((p-c0)@u_),np.maximum(-(p-c0)@u_,(p-c1)@u_),.012)*.85,np.minimum(c0,c1)-.20,np.maximum(c0,c1)+.20,toon(o['skirt']),.0056)
        if o.get('scarf'):
            v=[bd((.050*math.cos(q),.004-.050*math.sin(q),nz-.012-.008*math.sin(q))) for q in np.linspace(0,2*math.pi,20)];s.part(lambda p:np.min(np.linalg.norm(p[:,None]-np.array(v)[None],axis=2),1)-.0215,neck-.12,neck+.12,toon(o['scarf']),.0050,.9);e0=on(.030,.560,.010);e1=on(.040,.440,.012);s.part(lambda p:U(.010,elp((p-(e0+e1)/2)@B,(0,0,0),(.021,.012,.070))),np.minimum(e0,e1)-.05,np.maximum(e0,e1)+.05,toon(o['scarf']),.0046,.8)
        nk=dict(blazer='F6F3FA').get(t,rib);U_=B@A(0,0,1)
        if t in('cardi','bomber','hoodie'):zc=hem+.019;s.part(lambda p:SM(body(p)-.0045,np.abs(((p-hip)@B+A(0,0,hz))[:,2]-zc)-.0185,.012),hip-A(.24,.24,.12),hip+A(.24,.24,.10),toon(rib),.0052,.85)
        if t in('hoodie','tee') and not o.get('skirt'):zd=hem-.006;s.part(lambda p:SM(body(p)-.001,np.abs(((p-hip)@B+A(0,0,hz))[:,2]-zd)-.0095,.006),hip-A(.24,.24,.13),hip+A(.24,.24,.06),toon('F6F3FA',SHW),.0048,.8)
        if t in('cardi','bomber','shirt'):
            v_=np.array([bd((.054*ar*math.cos(q_),.002-.052*ar*math.sin(q_),nz-.004-.012*math.sin(q_))) for q_ in np.linspace(0,2*math.pi,26)]);s.part(lambda p:np.min(np.linalg.norm(p[:,None]-v_[None],axis=2),1)-.0185,neck-A(.10,.10,.05),neck+A(.10,.10,.05),toon(nk),.0032,.85)
        elif t!='hoodie':s.part(lambda p:SM(cone(p,neck-B@A(0,0,.03),neck+B@A(0,0,.03),.046*ar,.042*ar),np.abs((p-neck)@(B@A(0,0,1)))-.012,.006),neck-.075,neck+.075,toon(nk,SHW if nk=='F6F3FA' else None),.0044,.8)
        s.part(lambda p:cone(p,neck-A(0,0,.03),neck+B@A(0,0,.030),.031*ar,.031*ar),neck-.075,neck+.075,toon(WHT,SHW),.0055,.8)
        hR,hC=s.HR,s.hc;kk=o.get('hair')
        def head():s.HR,s.hc=np.eye(3),A(0,0,0);s.part(lambda p:elp(p,(0,0,0),(s.hr*1.01,s.hr*.99,s.hr)),-A(1,1,1)*(s.hr+.03),A(1,1,1)*(s.hr+.03),toon(WHT,SHW),.0068,1.2);(s.hair(kk,o.get('hairc','3A2A2A')) if kk!='drop' else 0);s.HR,s.hc=hR,hC
        s.once(('head',kk,o.get('hairc'),s.hr,str(o.get('glasses')),o.get('band'),o.get('hat'),o.get('hatc'),o.get('beard'),o.get('hatb')),head,hR,hC);(s.hair('drop','') if kk=='drop' else 0);s.face(**o.get('face',{}));s.tache()
    def shell(s,line,c,r=1.065,add=None,lo=.4,st=.0060,k=.05,cen=(0,.02,.015)):   # a haircut: hair sits above a line drawn round the head.  line: (degrees round from the nose, degrees up)
        R=s.hr;Z=np.array(sorted(line),float)
        def f(p):
            z=((p-s.hc)@s.HR)/R;az=np.degrees(np.arctan2(z[:,0],-z[:,1]));n=np.linalg.norm(z,axis=1)+1e-9;el=np.degrees(np.arcsin(np.clip(z[:,2]/n,-1,1)));d=SM(np.linalg.norm(z-A(*cen),axis=1)-r,np.radians(np.interp(az,Z[:,0],Z[:,1])-el)*n*.95,k)
            if add:d=add(z,d,az,el)
            return d*R
        s.part(f,s.hc-R*(1.2+lo),s.hc+R*(1.45+lo),toon(c),st,1.)
    def strand(s,P,w=.022,k=1.09,c=None):
        L=np.array([(math.sin(math.radians(a))*math.cos(math.radians(e)),-math.cos(math.radians(a))*math.cos(math.radians(e)),math.sin(math.radians(e))) for a,e in P]);L=spl(L,6);L/=np.linalg.norm(L,axis=1)[:,None];s.ink(L*s.hr*k@s.HR.T+s.hc,w*s.hr,c or NAVY,0)
    def hair(s,k,c):
        R=s.hr;W_=lambda v:s.hc+s.HR@(A(*v)*R);lo,hi=s.hc-R*1.9,s.hc+R*1.9;loc=lambda p:((p-s.hc)@s.HR)/R;D=lambda a,e,r=1.:A(math.sin(math.radians(a))*math.cos(math.radians(e)),-math.cos(math.radians(a))*math.cos(math.radians(e)),math.sin(math.radians(e)))*r;tb=lambda z,P,r:(lambda Q,rr:np.min(np.linalg.norm(z[:,None]-Q[None],axis=2)-rr[None],1))(*(lambda Q:(Q,np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,len(r)),r)))(spl(P,7)))
        ear=lambda:[s.part(lambda p,q=q:SM(elp(loc(p),(q*1.0,.06,-.04),(.115,.085,.175)),-(np.linalg.norm(loc(p)-A(q*1.10,-.06,-.03),axis=1)-.045),.02)*R,W_((q,.06,-.04))-.055,W_((q,.06,-.04))+.055,toon(WHT,SHW),.0036,.9) for q in(-1,1)]
        if k=='drop':   # Inku: one heavy drop of ink
            sw=s.o.get('sway',0.);sw=sw if sw<0 else sw*.3;P=spl([W_((q[0]+sw*max(0,q[2]-.9)*.55*(1+abs(q[0])),q[1],q[2]+sw*q[0]*.22)) for q in((.02,.02,.90),(.02,.02,1.22),(-.14,.02,1.52),(-.46,.02,1.62),(-.76,.02,1.46),(-.88,.02,1.18),(-.90,.02,1.02))],12);r=R*np.interp(np.linspace(0,1,len(P)),[0,.10,.30,.55,.80,.92,1],[.30,.19,.125,.095,.105,.165,.19])
            s.part(lambda p:smin(np.min(np.linalg.norm(p[:,None]-P[None],axis=2)-r[None],1),elp((p-s.hc)@s.HR,((-.90+sw*.06)*R,.02*R,(.87-sw*.22)*R),(.215*R,.215*R,.25*R)),.02),P.min(0)-.09,P.max(0)+.07,toon('2A2140','100A22',cut=.05,wet=1),.0046,1.1)
        if k=='neat':   # Dad: side parting, swept over, short back and sides
            ear();Q=[D(-34,50,1.02),D(-14,49,1.13),D(12,47,1.15),D(38,40,1.11),D(60,30,1.03)];Q2=[D(-30,62,1.06),D(0,63,1.14),D(34,56,1.11),D(66,42,1.03)]
            s.shell([(-180,-34),(-125,-26),(-104,-12),(-96,8),(-84,-8),(-76,-8),(-68,22),(-50,44),(-30,55),(0,50),(30,42),(52,33),(68,20),(76,-8),(84,-8),(96,8),(104,-12),(125,-26),(180,-34)],c,1.055,lambda z,d,az,el:smin(smin(d,tb(z,Q,[.05,.135,.165,.14,.05]),.05),tb(z,Q2,[.05,.13,.15,.05]),.06))
            s.strand([(-34,54),(-26,68),(0,82)],.024,1.075);s.strand([(-20,58),(8,58),(34,50)],.018,1.235);s.strand([(-6,72),(26,66),(52,52)],.018,1.17)
        if k=='long':   # Mum: long, wavy, tucked under a hairband
            def add(z,d,az,el):
                back=SM(U(.18,elp(z,(0,.34,-.30),(1.06,.66,1.05)),elp(z,(0,.42,-1.02),(.92,.46,.62))),.10-z[:,1]-.25*np.clip(-z[:,2]-.2,0,1),.08);d=smin(d,back,.08)
                for q in(-1,1):d=smin(d,tb(z,[(q*.90,-.18,.40),(q*1.03,-.16,.0),(q*1.00,-.20,-.42),(q*1.08,-.16,-.82),(q*.98,-.22,-1.16)],[.10,.150,.165,.145,.03]),.05)
                return smin(d,tb(z,[D(-30,60,1.02),D(-2,50,1.10),D(32,40,1.10),D(64,26,1.04),D(82,8,1.02)],[.05,.14,.15,.12,.03]),.05)
            s.shell([(-180,-60),(-100,-50),(-84,0),(-66,26),(-46,46),(-28,57),(0,50),(30,40),(52,31),(70,18),(84,-4),(100,-50),(180,-60)],c,1.075,add,.7);b=o_=s.o.get('band','F2C14E');s.part(lambda p:(lambda z:np.maximum(np.maximum(np.linalg.norm(z-A(0,.02,.015),axis=1)-1.135,1.04-np.linalg.norm(z-A(0,.02,.015),axis=1)),np.maximum(np.abs(z[:,1]-.10+.10*z[:,2])-.075,-z[:,2]-.02))*R)(loc(p)),lo,hi,toon(b),.0050,.85)
            s.strand([(-16,54),(16,47),(48,34)],.018,1.20);[s.strand([(q*78,-6),(q*80,-22),(q*78,-38)],.020,1.20) for q in(-1,1)]
        if k=='bob':   # Wren: a sharp bob with a straight fringe
            def add(z,d,az,el):
                b=SM(U(.10,elp(z,(0,.10,-.10),(1.17,1.08,1.02)),elp(z,(0,.10,-.42),(1.20,.98,.42))),-.70+.16*np.clip(z[:,1],-1,1)-z[:,2],.05);cut=np.where(np.abs(az)<54,np.radians(27-el)*1.0,-1.);d=np.minimum(d,SM(b,np.maximum(np.radians(27-el)*np.clip((60-np.abs(az))/10,-1,1),-1.),.04));return d
            s.shell([(-180,-40),(-62,-34),(-54,27),(54,27),(62,-34),(180,-40)],c,1.10,add,.5,k=.035);[s.strand([(a,29),(a*1.02,40),(a*1.05,52)],.018,1.135) for a in(-30,-4,24)];s.strand([(6,60),(20,76),(70,86)],.02,1.12)
        if k=='flat':   # Omari: a proper flat top with faded sides
            ear();s.shell([(-180,-30),(-120,-20),(-98,0),(-84,-4),(-74,-2),(-66,14),(-54,37),(-40,42),(40,42),(54,37),(66,14),(74,-2),(84,-4),(98,0),(120,-20),(180,-30)],c,1.035,lambda z,d,az,el:smin(d,SM(np.linalg.norm((z[:,:2]-A(0,.03))/A(.74,.80),axis=1)*.77-.77+.04*(z[:,2]-.9),np.maximum(z[:,2]-1.22+.06*z[:,0],.40-z[:,2]),.18),.20));s.strand([(-60,46),(-20,47),(20,47),(60,46)],.014,1.05,'5A5078')
        if k=='messy':   # Nico: big loose spikes all blown one way
            ear();L=[((-58,34),(-74,40),.22,1.30),((-34,50),(-30,58),.25,1.44),((-6,52),(10,56),.26,1.42),((24,46),(44,47),.24,1.40),((50,34),(70,30),.20,1.30),((-60,66),(-64,72),.27,1.46),((20,74),(40,76),.28,1.48),((100,56),(110,52),.27,1.40),((-120,50),(-128,46),.27,1.38),((160,50),(165,44),.28,1.38)]
            s.shell([(-180,-26),(-122,-18),(-98,2),(-84,-4),(-74,0),(-62,30),(-44,40),(-24,46),(0,42),(22,46),(44,38),(62,28),(74,0),(84,-4),(98,2),(122,-18),(180,-26)],c,1.055,lambda z,d,az,el:SMN([d]+[cone(z,D(*a,.92),D(*b,l),w,.025) for a,b,w,l in L],.06))
        if k=='puffs':   # Pip: middle parting, two round puffs
            ear();s.shell([(-180,-20),(-110,-8),(-86,6),(-74,14),(-60,34),(-34,44),(-8,52),(0,56),(8,52),(34,44),(60,34),(74,14),(86,6),(110,-8),(180,-20)],c,1.05)
            for q in(-1,1):C=D(q*70,46,1.30);s.part(lambda p:(np.linalg.norm(loc(p)-C,axis=1)-.36-.022*np.sin(loc(p)[:,0]*21)*np.sin(loc(p)[:,2]*21+1)*np.cos(loc(p)[:,1]*19))*R,W_(C)-.10,W_(C)+.10,toon(c),.0046);E=D(q*70,47,1.03);s.part(lambda p:elp(loc(p)-E,(0,0,0),(.17,.17,.17))*R,W_(E)-.05,W_(E)+.05,toon(s.o.get('band','F2C14E')),.0042,.85)
            s.strand([(0,57),(0,76),(180,84)],.020,1.058,'F4F1FA')
        if k=='bun':   # Grandma: silver, soft, up
            s.shell([(-180,-30),(-108,-20),(-88,4),(-74,8),(-58,32),(-30,46),(0,50),(30,46),(58,32),(74,8),(88,4),(108,-20),(180,-30)],c,1.085,lambda z,d,az,el:SMN([d]+[np.linalg.norm(z-D(a,e,1.0),axis=1)-.20 for a,e in((-64,30),(-40,46),(-14,54),(14,54),(40,46),(64,30))],.07));C=A(0,.18,1.22);s.part(lambda p:(np.linalg.norm((loc(p)-C)/A(1,1,.82),axis=1)-.36)*R,W_(C)-.09,W_(C)+.09,toon(c),.0050);s.strand([(-50,84),(-90,74),(-140,80)],.02,1.5) if 0 else 0
        if k=='afro':
            def add(z,d,az,el):return d-.020*np.sin(z[:,0]*13)*np.sin(z[:,2]*13+1)*np.sin(z[:,1]*13)
            s.shell([(-180,-34),(-104,-22),(-86,-4),(-72,12),(-52,33),(-26,43),(0,45),(26,43),(52,33),(72,12),(86,-4),(104,-22),(180,-34)],c,1.40,add,.5,k=.09,cen=(0,.16,.26))
        if k=='cloud':   # short soft curls
            ear();s.shell([(-180,-28),(-108,-16),(-92,2),(-76,6),(-60,30),(-34,42),(0,46),(34,42),(60,30),(76,6),(92,2),(108,-16),(180,-28)],c,1.09,lambda z,d,az,el:SMN([d]+[np.linalg.norm(z-D(a,e,1.05),axis=1)-.23 for a,e in((-58,40),(-30,50),(0,54),(30,50),(58,40),(-80,60),(80,60),(-10,74),(40,76),(-95,34),(95,34),(170,60))],.05))
        if k=='pony':   # scraped back, high tail
            ear();s.shell([(-180,-20),(-112,-10),(-94,6),(-76,10),(-58,34),(-30,47),(0,50),(30,47),(58,34),(76,10),(94,6),(112,-10),(180,-20)],c,1.05,None);T=[(.10,.30,.98),(.42,.36,1.42),(.92,.34,1.36),(1.24,.30,.86),(1.22,.26,.30),(1.02,.22,-.06)];s.part(lambda p:tb(loc(p),T,[.13,.24,.28,.27,.20,.03])*R,W_((.7,.3,.7))-R*1.1,W_((.7,.3,.7))+R*1.1,toon(c),.0050);C=A(.16,.30,1.10);s.part(lambda p:elp(loc(p)-C,(0,0,0),(.18,.18,.12))*R,W_(C)-.05,W_(C)+.05,toon(s.o.get('band','E2263C')),.0042,.85);[s.strand([(a,52),(a*.8,66),(a*.3+20,80)],.018,1.055) for a in(-34,6,36)]
        if k=='plaits':
            s.shell([(-180,-30),(-108,-18),(-88,0),(-74,12),(-58,32),(-30,45),(0,55),(30,45),(58,32),(74,12),(88,0),(108,-18),(180,-30)],c,1.065)
            for q in(-1,1):
                P=[(q*(1.00+.05*math.sin(j*.7)),-.02-.05*j,-.22-.21*j) for j in range(5)];s.part(lambda p:SMN([elp(loc(p)-A(*v),(0,0,0),(.165-.010*j,.15,.135)) for j,v in enumerate(P)],.03)*R,W_(P[2])-R*.75,W_(P[2])+R*.75,toon(c),.0046);E=(q*1.05,-.24,-1.20);s.part(lambda p:elp(loc(p)-A(*E),(0,0,0),(.10,.10,.075))*R,W_(E)-.04,W_(E)+.04,toon(s.o.get('band','E2263C')),.0038,.8);F_=(q*1.06,-.25,-1.36);s.part(lambda p:elp(loc(p)-A(*F_),(0,0,0),(.11,.10,.13))*R,W_(F_)-.05,W_(F_)+.05,toon(c),.0040,.8)
            s.strand([(0,57),(0,76),(180,84)],.020,1.072,'F4F1FA')
        if k=='hawk':   # a short crest, shaved sides
            ear();s.shell([(-180,-20),(-110,-12),(-96,4),(-84,0),(-74,4),(-62,30),(-40,41),(40,41),(62,30),(74,4),(84,0),(96,4),(110,-12),(180,-20)],s.o.get('band','4A3A5A'),1.022);L=[(D(0,46+q*24,.90),D(0,44+q*25,1.46+.05*(q%2)),.23,.05) for q in range(6)];s.part(lambda p:SMN([cone(loc(p),*l) for l in L],.10)*R,lo,hi,toon(c),.0050)
        if k=='quiff':   # one big wave up and over
            ear();s.shell([(-180,-28),(-116,-18),(-98,2),(-84,-2),(-74,2),(-64,28),(-46,42),(0,46),(46,42),(64,28),(74,2),(84,-2),(98,2),(116,-18),(180,-28)],c,1.045,lambda z,d,az,el:SMN([d,tb(z,[D(-46,46,1.02),D(-34,50,1.26),D(-4,52,1.42),D(28,52,1.40),D(52,56,1.16)],[.10,.24,.30,.25,.08]),tb(z,[D(-60,64,1.02),D(-10,70,1.26),D(60,66,1.10)],[.12,.26,.12])],.08));s.strand([(-30,53),(0,49),(32,53)],.02,1.70);s.strand([(-34,63),(0,60),(34,63)],.018,1.60)
        if k=='bowl':
            s.shell([(-180,-18),(-90,-10),(-78,14),(-60,24),(60,24),(78,14),(90,-10),(180,-18)],c,1.12,lambda z,d,az,el:d,.4,k=.03);[s.strand([(a,26),(a*.9,42),(a*.6,62)],.016,1.145) for a in(-44,-22,2,24,46)]
        if k=='wave':   # long, all to one side
            def add(z,d,az,el):
                b=SM(elp(z,(0,.34,-.16),(1.04,.64,.95)),.12-z[:,1],.08);d=smin(d,b,.08);d=smin(d,tb(z,[(.72,-.40,.66),(1.02,-.30,.18),(1.12,-.22,-.36),(1.00,-.28,-.84),(1.20,-.22,-1.18),(1.02,-.28,-1.44)],[.14,.25,.27,.25,.19,.03]),.06);return smin(d,tb(z,[D(-42,56,1.04),D(-8,54,1.16),D(30,42,1.18),D(64,22,1.10)],[.08,.19,.22,.16]),.06)
            s.shell([(-180,-50),(-100,-34),(-84,2),(-70,26),(-48,45),(-22,50),(8,42),(34,28),(54,10),(70,-8),(100,-44),(180,-50)],c,1.075,add,.7);s.strand([(-30,56),(4,48),(44,28)],.02,1.36)
        if k=='sides':   # bald on top, a bit left at the sides
            ear();s.shell([(-180,-999),(180,-999)],c,1.085,lambda z,d,az,el:np.maximum(d,np.maximum(np.radians(el-26),np.radians(82-np.abs(az)))+.0),.2)
        if k=='veil':   # a headscarf, face showing
            s.part(lambda p:(lambda z:SM(U(.20,np.linalg.norm(z-A(0,.05,.03),axis=1)-1.13,elp(z,(0,.02,-1.12),(.74,.52,.34))),-(np.linalg.norm((z-A(0,-1.1,-.02))/A(.80,1.2,.92),axis=1)-1.)*.8,.07))(loc(p))*R,lo,hi,toon(c),.0056);s.strand([(-58,42),(-20,62),(40,60)],.018,1.15);s.strand([(-74,-40),(-50,-62),(0,-72)],.018,1.15)
        hk,hc_=s.o.get('hat'),s.o.get('hatc','3E86D8');hb=s.o.get('hatb',hc_)
        if hk:ear() if k in(None,'tuft') else 0
        if k=='tuft':s.shell([(-180,-24),(-108,-16),(-92,0),(-78,-2),(-68,20),(-46,30),(46,30),(68,20),(78,-2),(92,0),(108,-16),(180,-24)],c,1.045)
        if hk=='beanie':   # soft, folded cuff, a bit of slouch
            s.part(lambda p:(lambda z:SM(smin(elp(z,(.04,.10,.34),(1.09,1.09,1.06)),np.linalg.norm((z-A(.42,.42,1.28))/A(1.2,1,.8),axis=1)*.9-.36,.30),.34-z[:,2]+.14*z[:,1],.05))(loc(p))*R,lo,hi,toon(hc_),.0056);[s.strand([(a,36),(a*.9+6,54),(a*.6+22,74)],.018,1.13) for a in(-60,-34,-8,18,44)];s.part(lambda p:(lambda z:np.linalg.norm(np.stack([np.linalg.norm(z[:,:2]-A(0,.03),axis=1)-1.03,(z[:,2]-.42-.14*z[:,1])*.62],1),axis=1)-.105)(loc(p))*R,lo,hi,toon(hb),.0054);[s.strand([(a,19),(a,30)],.020,1.175) for a in(-64,-52,-40,-28,-16,-4,8,20,32,44,56,68)]
        if hk=='cap':
            s.part(lambda p:(lambda z:SM(np.linalg.norm(z-A(0,.05,.06),axis=1)-1.09,.40-z[:,2]+.10*z[:,1],.03))(loc(p))*R,lo,hi,toon(hc_),.0056);s.part(lambda p:(lambda z:SM(elp(z,(0,-.86,.42),(.74,.74,.085)),z[:,1]+.72,.04))(loc(p))*R,lo,hi,toon(hb),.0050);s.strand([(0,34),(0,60),(0,88)],.018,1.145);[s.strand([(q*34,30),(q*34,56),(q*20,84)],.016,1.145) for q in(-1,1)]
        if hk=='flat':   # grandad's flat cap
            s.part(lambda p:(lambda z:SM(elp(z,(0,-.06,.62),(1.17,1.24,.58)),.46-z[:,2]+.10*z[:,1],.05))(loc(p))*R,lo,hi,toon(hc_),.0056);s.part(lambda p:(lambda z:SM(elp(z,(0,-.92,.46),(.66,.44,.07)),z[:,1]+.70,.04))(loc(p))*R,lo,hi,toon(hb),.0048)
        if hk=='straw':
            s.part(lambda p:(lambda z:elp(z,(0,.04,.50),(1.72,1.66,.085)))(loc(p))*R,lo-R*.4,hi+R*.4,toon(hc_),.0056);s.part(lambda p:(lambda z:SM(elp(z,(0,.05,.52),(.98,.98,.86)),.50-z[:,2],.04))(loc(p))*R,lo,hi,toon(hc_),.0054);s.part(lambda p:(lambda z:SM(np.linalg.norm(z[:,:2]-A(0,.05),axis=1)-.985,np.abs(z[:,2]-.66)-.085,.04))(loc(p))*R,lo,hi,toon(hb),.0050,.8)
        if hk=='chef':
            s.part(lambda p:(lambda z:SM(np.linalg.norm(z[:,:2]-A(0,.05),axis=1)-.90,np.abs(z[:,2]-.72)-.24,.05))(loc(p))*R,lo,hi,toon('F4F1FA',SHW),.0056);s.part(lambda p:(lambda z:SMN([np.linalg.norm(z-A(.62*math.cos(q),.05+.62*math.sin(q),1.22),axis=1)-.50 for q in np.arange(6)*math.pi/3]+[np.linalg.norm(z-A(0,.05,1.42),axis=1)-.55],.06))(loc(p))*R,lo,hi+R*.2,toon('F4F1FA',SHW),.0060)
        if hk=='hard':
            s.part(lambda p:(lambda z:SM(np.linalg.norm(z-A(0,.05,.16),axis=1)-1.12,.42-z[:,2],.03))(loc(p))*R,lo,hi,toon(hc_),.0056);s.part(lambda p:(lambda z:SM(np.linalg.norm((z[:,:2]-A(0,-.10))/A(1.,1.10),axis=1)-1.26,np.abs(z[:,2]-.43)-.045,.03))(loc(p))*R,lo,hi,toon(hc_),.0050);s.part(lambda p:(lambda z:np.maximum(np.linalg.norm(z-A(0,.05,.18),axis=1)-1.19,np.maximum(np.abs(z[:,0])-.15,.5-z[:,2])))(loc(p))*R,lo,hi,toon(hc_),.0050,.8)
        if hk=='peak':   # police, post, trains
            s.part(lambda p:(lambda z:SM(elp(z,(0,.02,.92),(1.26,1.24,.36)),.70-z[:,2]+.10*z[:,1],.06))(loc(p))*R,lo,hi,toon(hc_),.0056);s.part(lambda p:(lambda z:SM(np.linalg.norm(z[:,:2]-A(0,.05),axis=1)-.96,np.abs(z[:,2]-.60)-.14,.03))(loc(p))*R,lo,hi,toon(hb),.0052);s.part(lambda p:(lambda z:SM(elp(z,(0,-.84,.44),(.72,.52,.07)),z[:,1]+.66,.04))(loc(p))*R,lo,hi,toon('2A2140'),.0048);C=A(0,-1.02,.92);s.part(lambda p:elp(loc(p)-C,(0,0,0),(.15,.10,.17))*R,W_(C)-.05,W_(C)+.05,toon('F2C14E'),.0038,.7)
        if hk=='crown':s.part(lambda p:(lambda z:np.maximum(np.maximum(np.abs(np.linalg.norm(z[:,:2],axis=1)-.72)-.05,.72-z[:,2]),z[:,2]-1.02-.22*np.abs(np.mod(np.degrees(np.arctan2(z[:,1],z[:,0]))/51.4,1)-.5)*2))(loc(p))*R,lo,hi,toon('F2C14E'),.0046)
        bd_=s.o.get('beard')
        if bd_:   # full beard: from one ear, under the mouth, to the other
            s.part(lambda p:(lambda z:(lambda az,y:SM(SM(U(.10,elp(z,(0,.0,-.06),(1.09,1.10,1.10)),elp(z,(0,-.42,-.92),(.52,.46,.40))),z[:,2]-np.interp(np.abs(az),[0,20,34,60,84,94],[-.60,-.60,-.44,-.24,.10,.16]),.05),z[:,1]-.08,.04))(np.degrees(np.arctan2(z[:,0],-z[:,1])),0))(loc(p))*R,lo,hi,toon(bd_),.0054)
        if s.o.get('glasses'):
            gc=s.o['glasses'] if isinstance(s.o['glasses'],str) else NAVY
            for q in(-1,1):a=np.linspace(0,2*math.pi,41);v,f=tubev(s.on(q*.37+.292*np.cos(a),.015+.300*np.sin(a),1.055),.0275*R,8);s.put(v,f,flatm(gc),None,0);v,f=tubev(s.on(np.linspace(q*.665,q*.90,5),np.linspace(.06,.10,5),1.045),.020*R,8);s.put(v,f,flatm(gc),None,0)
            v,f=tubev(s.on(np.linspace(-.12,.12,6),.05+.03*np.cos(np.linspace(-1.5,1.5,6)),1.06),.025*R,8);s.put(v,f,flatm(gc),None,0)
    def tache(s):
        if s.o.get('tache'):
            for q in(-1,1):s.stroke([(0,-.262),(q*.09,-.236),(q*.18,-.262),(q*.27,-.222)],[.105,.150,.115,.020],flatm(s.o['tache']),1.02)
# ---------------------------------------------------------------- outlines for things people touch
def edge(objs,w=.008):
    for o in objs:
        h=o.copy();h.data=o.data.copy();h.data.materials.clear();h.data.materials.append(linem());S.collection.objects.link(h);d=h.modifiers.new('d','DISPLACE');d.strength=w;d.mid_level=0;h.visible_shadow=h.visible_diffuse=h.visible_glossy=False
# ---------------------------------------------------------------- light, camera, picture
def light(sun=(-38,0,-38),power=3.0,sky=('8FCDE8','CFEAF4'),amb=.80,ang=2.0,col='FFF1D8'):
    l=bpy.data.lights.new('s','SUN');l.energy=power;l.angle=math.radians(ang);l.color=lin(col)[:3];o=bpy.data.objects.new('s',l);o.rotation_euler=[math.radians(q) for q in sun];S.collection.objects.link(o);w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;t=w.node_tree;N=t.nodes;L=t.links;b=N['Background'];g=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Generated'],sp.inputs[0]);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(sky[1]);r.color_ramp.elements[1].color=lin(sky[0]);r.color_ramp.elements[1].position=.45;L.new(sp.outputs[2],r.inputs[0]);L.new(r.outputs[0],b.inputs[0]);b.inputs[1].default_value=amb;return o
def shoot(eye,tgt,lens,out,W=1920,H=1080,sp=48,focus=None,f=5.6,roll=0):
    c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=eye;d=Vector(tgt)-Vector(eye);o.rotation_euler=(d.to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(math.radians(roll),3,'Z')).to_euler();S.camera=o
    if focus:c.dof.use_dof=True;c.dof.focus_distance=focus;c.dof.aperture_fstop=f
    r=S.render;r.engine='CYCLES';S.cycles.samples=sp;S.cycles.use_denoising=True;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03;S.cycles.max_bounces=6;S.cycles.diffuse_bounces=3;S.cycles.transparent_max_bounces=24;S.cycles.device='CPU';r.resolution_x,r.resolution_y=W,H;S.view_settings.view_transform='Standard';r.image_settings.file_format='PNG';r.filepath=out;r.use_persistent_data=True;r.threads_mode='AUTO';bpy.ops.render.render(write_still=True)
E_=dict   # everybody.  the family first, then the street, the school and the town
DAD=E_(age='man',hair='neat',hairc='6A4230',eye='3FA25A',top='blazer',topc='B98A4E',legc='4A4660',shoe=('6E4430','6E4430'),shoek='loafer',glasses=1,tache='5A3626')
MUM=E_(age='woman',hair='long',hairc='5C2E52',eye='1FA6A0',band='F2C14E',top='cardi',topc='E86C94',legc='2F4A86',shoe=('F2C14E','F2C14E'))
INKU=E_(hair='drop',eye='8A4FF0',top='tee',topc='2E2844',short=1,legc='3F6CB0',shoe=('E2263C','F6F3FA'),logo='E2263C',logok='star')
OMARI=E_(age='kid',hair='flat',hairc='2C2438',eye='C8761E',top='hoodie',topc='3E86D8',legc='7A5238',shoe=('E2263C','E2263C'))
WREN=E_(age='kid',hair='bob',hairc='3A5AA8',eye='E0447A',top='cardi',topc='F2BE3C',legc='3A4680',shoe=('8A4A3A','8A4A3A'),glasses='D8433F')
NICO=E_(age='small',hair='messy',hairc='F08A32',eye='2FA84E',top='tee',short=1,topc='4AA85E',legc='E8803A',shoe=('3E86D8','3E86D8'))
PIP=E_(age='small',hair='puffs',hairc='5A3226',eye='D98A16',top='dung',topc='F6C63A',legc='3E9A6A',shoe=('E2263C','E2263C'))
GRAN=E_(age='woman',build=1.12,hair='bun',hairc='D9D4E6',eye='2E8FE0',top='cardi',topc='8E62B8',legc='5A5478',shoe=('5AA8B8','5AA8B8'),glasses='F2C14E')
LEN=E_(age='man',build=1.16,hair=None,eye='D2541E',top='tee',topc='D8433F',short=1,legc='3A3450',shoe=('F6F3FA','F6F3FA'),tache='A9A2C2')
BEE=E_(age='woman',hair='afro',hairc='3A2230',eye='E08A1E',top='blazer',topc='1F9E96',under='F2C14E',tie='F2C14E',legc='F4A23C',shoe=('E2263C','E2263C'))
STAN=E_(age='man',hair='sides',hairc='8E87A2',hat='flat',hatc='5E7A4A',eye='5C7488',beard='8E87A2',top='shirt',topc='7A8C4E',legc='6A4A34',shoe=('4A3226','4A3226'),shoek='loafer')
TESS=E_(age='kid',hair='pony',hairc='E8C04A',eye='1E9BE0',band='E86C94',top='tee',short=1,topc='F4F1FA',stripe='E86C94',skirt='3A5AA8',legc='EDE8F8',shoe=('E86C94','E86C94'))
AYA=E_(age='kid',hair='veil',hairc='2FA6A0',eye='8A5A2E',top='cardi',topc='F27C5A',legc='3A3450',shoe=('F2C14E','F2C14E'))
FINN=E_(age='kid',hair='tuft',hairc='C24A22',hat='beanie',hatc='F2A93C',hatb='D9822A',eye='38B06A',top='bomber',topc='3A4AA0',legc='4A4660',shoe=('F6F3FA','F6F3FA'))
JUN=E_(age='kid',hair='bowl',hairc='241C34',eye='C23A3A',top='tee',topc='7CC8E8',stripe='F4F1FA',legc='D8433F',shoe=('2A2140','2A2140'),glasses='241C34')
ROSA=E_(age='small',hair='plaits',hairc='A8432A',eye='6A4FD0',band='3E9A6A',top='dung',topc='F4F1FA',legc='B04A8A',shoe=('F2C14E','F2C14E'))
ZED=E_(age='kid',hair='hawk',hairc='E23C8E',eye='14B0C8',top='bomber',topc='2A2140',zip='E23C8E',legc='6A6488',shoe=('E23C8E','E23C8E'))
KIT=E_(age='small',hair='tuft',hairc='4A3024',hat='cap',hatc='3E86D8',hatb='E2263C',eye='4A78E0',top='tee',short=1,topc='F2C14E',logo='E2263C',legc='4A7A4A',shoe=('E2263C','E2263C'))
HEAD=E_(age='man',build=1.10,hair='sides',hairc='4A3A34',eye='A03A3A',top='blazer',topc='3A3F78',tie='F2C14E',legc='3A3F78',shoe=('241C34','241C34'),shoek='loafer',tache='4A3A34')
MISS=E_(age='woman',hair='wave',hairc='D8562E',eye='2FA06A',top='cardi',topc='6FB8A8',skirt='7A4A8E',legc='4A3A62',shoe=('7A4A8E','7A4A8E'),glasses='7A2E2E')
CHEF=E_(age='man',build=1.22,hair='tuft',hairc='2C2030',hat='chef',eye='B8862A',top='shirt',topc='F4F1FA',legc='6A6E86',apron='D8433F',scarf='D8433F',shoe=('2A2140','2A2140'),tache='2C2030')
POST=E_(age='woman',hair='tuft',hairc='F0D060',hat='peak',hatc='D8433F',hatb='A82A32',eye='3E8AE8',top='bomber',topc='D8433F',legc='2E3A6A',shoe=('2A2140','2A2140'),badge='F2C14E')
COP=E_(age='man',hair='tuft',hairc='6A3A22',hat='peak',hatc='2E4A9A',hatb='20346E',eye='7A8A2E',top='shirt',topc='4A72C8',under='F4F1FA',legc='26305E',shoe=('241C34','241C34'),badge='F2C14E',beard='6A3A22')
BOB_=E_(age='man',build=1.14,hair='tuft',hairc='D88A3A',hat='hard',hatc='F6C022',eye='2E9A8A',top='tee',topc='F2762E',vis=1,legc='4A5A8A',shoe=('A8743A','A8743A'))
FERN=E_(age='woman',build=1.05,hair='tuft',hairc='8A4A2A',hat='straw',hatc='F0D084',hatb='4A9A5A',eye='5AA02E',top='dung',topc='F4B0C0',legc='4A9A5A',shoe=('8A5A3A','8A5A3A'))
KAI=E_(age='man',hair='quiff',hairc='1E1A30',eye='E0A01E',top='bomber',topc='7A2E3E',legc='3E3A56',shoe=('F6F3FA','F6F3FA'))
SAL=E_(age='man',build=1.08,hair='cloud',hairc='7A3A1E',eye='C04A8A',beard='7A3A1E',top='hoodie',topc='E8A23A',legc='4A6A5A',shoe=('8A5A3A','8A5A3A'))
IVY=E_(age='woman',hair='bob',hairc='8A2E4E',eye='58A83A',top='blazer',topc='E8E0F4',under='8A2E4E',tie='8A2E4E',legc='8A2E4E',shoe=('241C34','241C34'))
NOOR=E_(age='woman',hair='veil',hairc='7A5AB8',eye='B06A2E',top='cardi',topc='F4C85A',skirt='4A3E7A',legc='4A3E7A',shoe=('E86C94','E86C94'),glasses=1)
LULU=E_(age='small',hair='cloud',hairc='E88AB0',hat='crown',eye='F0608A',top='tee',topc='C48AE8',skirt='F2A0C4',legc='EDE8F8',shoe=('F6F3FA','F6F3FA'))
