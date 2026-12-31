"""TOON PEOPLE IN A SOFT REAL WORLD.  Flat outlined people with round heads; houses, grass, wood and tiles lit like the real thing.  Blender + Cycles."""
import bpy,sys,math,os,numpy as np
from mathutils import Matrix,Vector
sys.path.insert(0,'/tmp/claude-0/s/438989015424/scratchpad/loose')
from skimage.measure import marching_cubes
A=lambda *v:np.array(v,float)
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
LD=Vector((-.52,-.62,.60)).normalized()
def toon(c,sh=None,grad=None,cut=-.10):   # one colour, one soft-edged shadow, no reaction to the room
    k=('toon',c,sh,grad,cut)
    if k in _M:return _M[k]
    m=bpy.data.materials.new('t');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');L.new(e.outputs[0],o.inputs[0]);g=N.new('ShaderNodeNewGeometry');dt=N.new('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';dt.inputs[1].default_value=LD;L.new(g.outputs['Normal'],dt.inputs[0]);r=N.new('ShaderNodeValToRGB');r.color_ramp.interpolation='EASE';E=r.color_ramp.elements;E[0].position=.5+cut*.5-.012;E[1].position=.5+cut*.5+.022
    if sh is None:q=np.array([int(c[i:i+2],16) for i in(0,2,4)])*A(.62,.56,.74);sh='%02X%02X%02X'%tuple(q.astype(int))
    E[0].color=lin(sh);E[1].color=lin(c);mp=N.new('ShaderNodeMapRange');mp.inputs[1].default_value=-1;mp.inputs[2].default_value=1;L.new(dt.outputs['Value'],mp.inputs[0]);L.new(mp.outputs[0],r.inputs[0]);L.new(r.outputs[0],e.inputs[0]);_M[k]=m;return m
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
def cone(p,a,b,r0,r1):a,b=A(*a),A(*b);d=b-a;t=np.clip(((p-a)@d)/(d@d+1e-12),0,1);return np.linalg.norm(p-a-t[:,None]*d,axis=1)-(r0+(r1-r0)*t)
def elp(p,c,r,R=None):q=p-A(*c);q=q if R is None else q@R;r=A(*r);k=np.linalg.norm(q/r,axis=1);g=np.linalg.norm(q/r**2,axis=1)+1e-9;return k*(k-1)/g
def sdf(f,lo,hi,s):
    lo,hi=A(*lo),A(*hi);n=np.ceil((hi-lo)/s).astype(int)+1;g=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*s for i in range(3)],indexing='ij'),-1).reshape(-1,3);v,F,_,_=marching_cubes(f(g).reshape(n),0,spacing=(s,)*3);v=v+lo;e=s*.6;N=np.stack([f(v+e*np.eye(3)[i])-f(v-e*np.eye(3)[i]) for i in range(3)],1);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    if ((np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]])*N[F[:,0]]).sum(1)).mean()<0:F=F[:,::-1]
    return v,F,N
def ik(a,h,l0,l1,pole):
    d=h-a;L=min(np.linalg.norm(d),(l0+l1)*.999);u=d/(np.linalg.norm(d)+1e-9);h=a+u*L;x=(l0*l0-l1*l1+L*L)/(2*L);q=math.sqrt(max(0,l0*l0-x*x));p=pole-u*(pole@u);p/=np.linalg.norm(p)+1e-9;return a+u*x+p*q,h
WHT,SHW='F4F1FA','BBA6DE'
class Person:
    """o: hair,hairc,top,topc,legc,shoe=(l,r),face..  pose: lh,rh hands; le,re elbow pole; lf,rf feet; hip; yaw,pitch,roll of the head; lean"""
    def __init__(s,pos,turn=0,H=1.,line=.0075,**o):
        s.H=H;s.p=A(*pos);s.R=Rz(turn);s.ln=line;s.o=o;s.build()
    def w(s,v):return (np.asarray(v,float)*s.H)@s.R.T+s.p
    def put(s,v,F,m,N=None,line=1.,smooth=1):
        ob=obj(s.w(v),F,m,smooth=smooth,toonish=1)
        if line and N is not None:h=obj(s.w(v+N*s.ln*line),F,linem(),smooth=1,toonish=1);h.visible_shadow=False
        return ob
    def part(s,f,lo,hi,m,st=.0062,line=1.):v,F,N=sdf(f,lo,hi,st);s.put(v,F,m,N,line);return v,N
    def ink(s,P,r=.0022,col=NAVY,sp=1):v,f=tubev(spl(P,8) if sp else P,[r*.35,r,r,r*.35],7);s.put(v,f,flatm(col),None,0)
    # --- the head: everything drawn on it follows the ball
    def on(s,x,y,k=1.004):   # x right, y up, in head radii, as seen from the front
        q=np.stack([np.asarray(x,float),np.asarray(y,float)],-1);r=np.linalg.norm(q,axis=-1)[...,None].clip(1e-6);a=r*1.03;d=np.concatenate([q/r*np.sin(a),-np.cos(a)],-1)[...,[0,2,1]];return (d*s.hr*k)@s.HR.T+s.hc
    def fill(s,P,m,k=1.006,cols=None,rings=6):
        P=np.asarray(P,float);c=P.mean(0);n=len(P);V=[c]+[c+(p-c)*t for t in np.linspace(0,1,rings+1)[1:] for p in P];V=np.array(V);f=[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+i*n+j,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n,1+i*n+(j+1)%n) for i in range(rings-1) for j in range(n)];C=None
        if cols is not None:fy=np.array([V[list(q)].mean(0)[1] for q in f]);t=((fy-P[:,1].min())/(np.ptp(P[:,1])+1e-9))[:,None];C=np.array(lin(cols[0]))*(1-t)+np.array(lin(cols[1]))*t
        return obj(s.w(s.on(V[:,0],V[:,1],k)),f,m,cols=C,toonish=1)
    def stroke(s,P,w,m,k=1.010):
        P=spl(P,8);w=np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(w)),w);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;n=np.c_[-T[:,1],T[:,0]]*w[:,None]/2;V=np.r_[P+n,P-n];m_=len(P);return obj(s.w(s.on(V[:,0],V[:,1],k)),[(i,i+1,m_+i+1,m_+i) for i in range(m_-1)],m,toonish=1)
    def face(s,eyes='half',brow=0.,ang=0.,mouth='smile',look=(0,0),lash=0,scar=0,nick=0,bc=NAVY,**_):
        ink=flatm(NAVY);gm=flatm('FFFFFF',1);sp=.37;ew,eh=.190,.225;ey=.0
        for q in(-1,1):
            cx=q*sp+look[0]*.10;cy=ey+look[1]*.08;lid=dict(half=.30,open=1.,wide=1.08,tired=.02,shut=None,happy=None)[eyes] if isinstance(eyes,str) else (eyes if eyes>-.62 else None)
            a=np.linspace(0,2*math.pi,40,endpoint=False);X=cx+ew*np.cos(a);Y=cy+eh*np.sin(a)*(1. if lid is None or lid<1.05 else 1.12)
            if lid is None:s.stroke([(cx-ew,cy+(-.02 if eyes=='happy' else .02)),(cx,cy+(.10 if eyes=='happy' else -.05)),(cx+ew,cy+(-.02 if eyes=='happy' else .02))],[.015,.05,.05,.015],ink)
            else:
                t=cy+eh*lid;Y=np.minimum(Y,t);s.fill(np.c_[X,Y],gm,cols=('5E40B4','0E0728'));wl=ew*math.sqrt(max(0,1-min(1,lid)**2));
                if lid<.95:s.stroke([(cx-wl*1.16,t-.012),(cx,t+.012),(cx+wl*1.16,t-.012)],[.02,.045,.02],ink)
                hx,hy=cx-.055,min(cy+.055,t-.075);s.fill(np.c_[hx+.030*np.cos(a),hy+.038*np.sin(a)],flatm('FFFFFF'),1.012,rings=2)
                if lash:[s.stroke([(cx+q*ew*(.80+.12*j),t-.015-.05*j),(cx+q*ew*(1.22+.16*j),t+.055-.05*j)],[.032,.010],ink) for j in(0,1)]
            by=cy+.335+.06*brow;L=[(cx-q*.15,by-.02-q*0-ang*.0045),(cx,by+.035),(cx+q*.165,by-.02+ang*.0045)]
            if nick and q>0:s.stroke([L[0],(cx+.045,by+.036)],[.035,.075,.070],flatm(bc));s.stroke([(cx+.085,by+.026),L[2]],[.065,.028],flatm(bc))
            else:s.stroke(L,[.035,.078,.070,.024],flatm(bc))
        my=-.41
        if mouth=='smile':s.stroke([(-.13,my+.035),(0,my-.03),(.13,my+.035)],[.014,.036,.036,.014],ink)
        if mouth=='flat':s.stroke([(-.075,my),(.075,my)],[.02,.036,.02],ink)
        if mouth=='smirk':s.stroke([(-.10,my-.01),(.02,my-.025),(.13,my+.05)],[.014,.036,.036,.014],ink)
        if mouth in('open','laugh'):
            k=1. if mouth=='open' else 1.35;t=np.linspace(0,1,14);up=np.c_[-.17*k+.34*k*t,my+.055-.035*np.sin(t*math.pi)];dn=np.c_[.17*k-.34*k*t,my+.055-.23*k*np.sin(t*math.pi)**.75];P=np.r_[up,dn[1:-1]];s.fill(P,flatm('5A0F28'),1.008);z=my+.055-.23*k;c=np.c_[.09*k*np.cos(np.linspace(0,6.1,18)),z+.075*k+.050*k*np.sin(np.linspace(0,6.1,18))];s.fill(c,flatm('E0506A'),1.011,rings=3);s.fill(np.r_[up,np.c_[.15*k-.30*k*t,my+.012-.035*np.sin(t*math.pi)]],flatm('FFFFFF'),1.012,rings=3);s.stroke(np.r_[P,P[:2]][::2],[.030,.030],ink,1.014)
        if isinstance(mouth,tuple):   # talking: how far open, how wide, how much of a smile
            mo,mw,mc=mouth;W0=.155*mw
            if mo<.10:s.stroke([(-W0,my+.030*mc),(0,my-.026*mc),(W0,my+.030*mc)],[.014,.036,.036,.014],ink)
            else:
                t=np.linspace(0,1,14);up=np.c_[-W0+2*W0*t,my+.045+.02*mc*np.abs(2*t-1)-.02*np.sin(t*math.pi)];dn=np.c_[W0-2*W0*t,my+.045-.24*mo*np.sin(t*math.pi)**.7];P=np.r_[up,dn[1:-1]];s.fill(P,flatm('5A0F28'),1.008)
                if mo>.35:a=np.linspace(0,6.1,18);s.fill(np.c_[W0*.55*np.cos(a),my+.045-.24*mo+.060*mo+.045*mo*np.sin(a)],flatm('E0506A'),1.011,rings=3)
                if mo>.30:s.fill(np.r_[up,np.c_[W0*.88-2*W0*.88*t,my+.045-.045*mo-.02*np.sin(t*math.pi)]],flatm('FFFFFF'),1.012,rings=3)
                s.stroke(np.r_[P,P[:2]][::2],[.030,.030],ink,1.014)
        if mouth=='oh':a=np.linspace(0,2*math.pi,24,endpoint=False);s.fill(np.c_[.055*np.cos(a),my-.02+.075*np.sin(a)],flatm('5A0F28'))
        if scar:[s.stroke([(.62-.045,-.10+j*.05),(.62+.045,-.10-j*.05)],[.012,.026,.012],ink) for j in(-1,1)]
    def hand(s,h,d,sd,kind='relax'):   # a white mitt with stubby fingers
        d=d/(np.linalg.norm(d)+1e-9);side=np.cross(d,A(0,-1,0));side/=np.linalg.norm(side)+1e-9;fw=np.cross(side,d);r=.030;c=h+d*.022;F=[];cl=.55 if kind=='fist' else 1.
        for i,(o,L) in enumerate(((-.020,.030),(-.001,.036),(.018,.030))):b=c+d*.020+side*o*1.05;F.append((b,b+d*L*cl+fw*(.012 if kind=='relax' else 0)+side*o*(.5 if kind=='open' else .1),.0135,.0125))
        th=c-side*.012*sd*0+fw*.012;q=side*sd;F.append((c+q*.018+fw*.006,c+q*.043+d*.018+fw*.012,.0135,.0125))
        s.part(lambda p:U(.007,elp(p,c,(.032,.032,.034)),*[cone(p,*z) for z in F]),h-.085,h+.085,toon(WHT,SHW,cut=-.45),.0042,.80)
    def build(s):
        o=s.o;P=dict(lh=(-.152,-.018,.345),rh=(.152,-.018,.345),le=(-.5,.6,-.2),re=(.5,.6,-.2),lf=(-.062,0,0),rf=(.062,0,0),hip=(0,0,.325),lk=(-.1,-1,0),rk=(.1,-1,0),lean=0,yaw=0,pitch=0,roll=0,lt=0,rt=0,lhk='relax',rhk='relax');P.update(o.get('pose',{}));hip=A(*P['hip']);B=Rx(P['lean']);bd=lambda q:hip+B@(A(*q)-A(0,0,.325));g=o.get('build',1.)
        neck=bd((0,0,.605));T_=toon(o['topc']);s.hr=.192;s.HR=B@Rz(P['yaw'])@Rx(P['pitch'])@Ry(P['roll']);s.hc=neck+s.HR@A(0,-.006,.196)
        # legs
        L=[]
        for q,f,k in((-1,P['lf'],P['lk']),(1,P['rf'],P['rk'])):h=hip+A(q*.054*g,0,.012);an=A(*f)+A(0,.006,.062);kn,an=ik(h,an,.138,.138,A(*k));L.append((h,kn,an,q,A(*f)))
        lo=np.min([np.min(z[:3],0) for z in L],0)-.09;hi=np.max([np.max(z[:3],0) for z in L],0)+.09;s.part(lambda p:U(.020,elp(p,hip+A(0,0,.012),(.104*g,.070,.052)),*[np.minimum.reduce([U(.016,cone(p,h,k,.052,.047),cone(p,k,a,.047,.044))]) for h,k,a,_,_ in L]),lo,hi,toon(o['legc']))
        for h,k,a,q,f in L:   # shoes
            c=toon(o['shoe'][0 if q<0 else 1]);y=Rz(P['lt' if q<0 else 'rt']);z=lambda p,f=f,y=y:(p-f)@y;s.part(lambda p:np.maximum(U(.014,elp(z(p),(0,-.030,.032),(.041,.072,.034)),elp(z(p),(0,.012,.045),(.037,.040,.040))),-(z(p)[:,2]-.004)),f-A(.12,.12,.02),f+A(.12,.12,.10),c,.0055);s.part(lambda p:np.maximum(elp(z(p),(0,-.028,.012),(.045,.077,.030)),np.abs(z(p)[:,2]-.008)-.008),f-A(.12,.12,.02),f+A(.12,.12,.05),toon('F6F3FA',SHW),.0045,.8)
            m=(h+k)/2;[s.ink([k+A(q*(.020+.012*j),-.046,.012-.016*j),k+A(q*(.040+.008*j),-.034,.018-.016*j)],.0022) for j in(0,1)]
        # top and sleeves in one skin
        AR=[]
        for q,h,e,hk in((-1,P['lh'],P['le'],P['lhk']),(1,P['rh'],P['re'],P['rhk'])):sh=bd((q*.103*g,0,.560));el,ha=ik(sh,A(*h),.108,.112,A(*e));AR.append((sh,el,ha,q,hk))
        short=o.get('short',0);body=lambda p:(lambda z:U(.030,elp(z,(0,0,.500),(.118*g,.074,.105)),elp(z,(0,-.004*g,.395),(.110*g,.072+.016*(g-1)*4,.095))))((p-hip)@B+A(0,0,.325));hem=o.get('hem',.318);cut=lambda p:hem-((p-hip)@B+A(0,0,.325))[:,2]
        def topf(p):
            d=SM(body(p),cut(p),.012)
            for sh,el,ha,q,_ in AR:e=el if short else ha-(ha-el)/np.linalg.norm(ha-el)*.010;d=smin(d,(U(.012,cone(p,sh,el,.045,.042),cone(p,el,e,.042,.037)) if not short else SM(cone(p,sh,el,.047,.051),(p-(sh+(el-sh)*.80))@((el-sh)/np.linalg.norm(el-sh)),.012)),.022)
            return d
        pts=np.array([z for a in AR for z in a[:3]]+[neck,hip]);s.part(topf,pts.min(0)-.10,pts.max(0)+.09,T_)
        if short:
            for sh,el,ha,q,_ in AR:s.part(lambda p:np.maximum(U(.010,cone(p,sh,el,.030,.029),cone(p,el,ha,.029,.026)),-(p-(sh+(el-sh)*.70))@((el-sh)/np.linalg.norm(el-sh))),np.minimum(sh,np.minimum(el,ha))-.05,np.maximum(sh,np.maximum(el,ha))+.05,toon(WHT,SHW),.0055,.85)
        else:
            for sh,el,ha,q,_ in AR:d=(ha-el)/np.linalg.norm(ha-el);c=ha-d*.016;s.part(lambda p:SM(cone(p,c-d*.05,c+d*.05,.0425,.0425),np.abs((p-c)@d)-.014,.010),c-.065,c+.065,toon(o.get('cuffc',o['topc'])),.0050,.8)
        [s.hand(ha,ha-el,-q,hk) for sh,el,ha,q,hk in AR]
        for sh,el,ha,q,_ in AR:
            if not short:[s.ink([el+A(q*.012,-.043,.020-.018*j),el+A(q*.034,-.030,.026-.018*j)],.0022) for j in(0,1)]
        # front of the clothes: drawn on by casting straight back onto the cloth
        def on(x,z,k=.003):
            y=np.linspace(-.16,.02,90);q=np.array([bd((x,yy,z)) for yy in y]);v=topf(q);i=np.nonzero(v<0)[0];return bd((x,y[i[0]]-k if len(i) else -.07,z))
        s.onb=on
        def patch(Q,m,k=.0025,n=7):
            Q=np.asarray(Q,float);c=Q.mean(0);m_=len(Q);V=[c]+[c+(q-c)*t for t in np.linspace(0,1,n+1)[1:] for q in Q];f=[(0,1+(j+1)%m_,1+j) for j in range(m_)]+[(1+i*m_+j,1+i*m_+(j+1)%m_,1+(i+1)*m_+(j+1)%m_,1+(i+1)*m_+j) for i in range(n-1) for j in range(m_)];s.put([on(x,z,k) for x,z in V],f,m,None,0,0)
        rs=lambda Q,n=8:np.concatenate([np.linspace(a,b,n,endpoint=False) for a,b in zip(np.array(Q,float),np.roll(np.array(Q,float),-1,0))])
        ln=lambda Q,r=.0024,k=.002:s.ink([on(x,z,k) for x,z in np.concatenate([np.linspace(a,b,5) for a,b in zip(np.array(Q,float),np.array(Q,float)[1:])])],r,sp=0)
        t=o['top']
        if t in('blazer','cardi'):
            zb=.44 if t=='blazer' else .40;patch(rs([(-.040,.598),(.040,.598),(0,zb)]),toon('F6F3FA',SHW,cut=-.5));ln([(-.042,.600),(0,zb),(.042,.600)]);ln([(0,zb),(0,.322)])
            if t=='blazer':[ln([(q*.044,.600),(q*.075,.545),(q*.052,.530),(0,zb)]) for q in(-1,1)];patch(rs([(-.013,.590),(.013,.590),(.009,.572),(.020,.475),(0,.452),(-.020,.475),(-.009,.572)],4),flatm('D8263E'),.0045);ln([(-.013,.590),(-.009,.572),(-.020,.475),(0,.452),(.020,.475),(.009,.572),(.013,.590)],.0017,.005);[ln([(q*.045,.385),(q*.088,.385)]) for q in(-1,1)]
            else:[ln([(q*.040,.395),(q*.088,.395),(q*.086,.350),(q*.042,.350),(q*.040,.395)],.0019) for q in(-1,1)]
            [s.put(*(lambda c:(lambda v,f:(v+c,f))(*(lambda q:(q[0],q[1]))(tubev(np.array([(0,.002,0),(0,-.004,0)]),.0065,12))))(on(.010,z,.002)),flatm('F2C14E'),None,0) for z in((.400,) if t=='blazer' else (.372,.342))]
        if t=='tee':ln([(-.105*g,.334),(0,.328),(.105*g,.334)],.0017)
        nk=dict(blazer='F6F3FA',cardi=o['topc'],tee=o['topc']).get(t,o['topc']);s.part(lambda p:np.maximum(cone(p,neck-B@A(0,0,.03),neck+B@A(0,0,.03),.052,.047),np.abs((p-neck)@(B@A(0,0,1)))-.013),neck-.075,neck+.075,toon(nk,SHW if nk=='F6F3FA' else None),.0045,.8);s.part(lambda p:cone(p,neck-A(0,0,.03),neck+B@A(0,0,.035),.034,.034),neck-.08,neck+.08,toon(WHT,SHW),.006,.8)
        # head
        s.part(lambda p:elp((p-s.hc)@s.HR,(0,0,0),(s.hr,s.hr,s.hr*1.0)),s.hc-.21,s.hc+.21,toon(WHT,SHW),.0070,1.25);s.face(**o.get('face',{}));s.hair(o.get('hair'),o.get('hairc','3A2A2A'))
    def hair(s,k,c):
        m=toon(c);R=s.hr;loc=lambda p:((p-s.hc)@s.HR)/R;W_=lambda v:s.hc+s.HR@(A(*v)*R);lo,hi=s.hc-.36,s.hc+.36
        if k=='drop':   # Inku: one heavy drop of ink
            sw=s.o.get('sway',0.);sw=sw if sw<0 else sw*.3;P=spl([W_((q[0]+sw*max(0,q[2]-.9)*.55*(1+abs(q[0])),q[1],q[2]+sw*q[0]*.22)) for q in((0,.02,.93),(-.02,.02,1.26),(-.20,.02,1.58),(-.55,.02,1.70),(-.88,.02,1.52),(-1.00,.02,1.20),(-1.00,.02,1.02))],10);t=np.linspace(0,1,len(P));r=R*np.interp(t,[0,.12,.55,.80,.92,1],[.20,.135,.105,.115,.185,.21]);v,f=tubev(P,r,18);T=P[-1];n=len(P)*18
            def drop(p):d=np.min(np.linalg.norm(p[:,None]-P[None],axis=2)-r[None],1);return smin(d,elp((p-s.hc)@s.HR/1.,((-1.0+sw*.06)*R,.02*R,(.86-sw*.22)*R),(.235*R,.235*R,.27*R)),.02)
            s.part(drop,P.min(0)-.09,P.max(0)+.07-A(0,0,0),toon('2A2140','100A22',cut=.05),.0050,1.1)
        if k=='curls':
            r=np.random.default_rng(3);C=[]
            for i in range(230):
                d=r.normal(size=3);d/=np.linalg.norm(d)
                if d[2]>.42-.30*max(0,d[1])*2.2 and not(d[1]<-.35 and d[2]<.62) or (abs(d[0])>.80 and -.12<d[2]<.55 and d[1]>-.25) or (d[1]>.25 and d[2]>-.25):
                    if all(np.linalg.norm(d-q)>.235 for q in C):C.append(d)
            f=lambda p:(lambda z:np.minimum.reduce([np.linalg.norm(z-A(*d)*1.03,axis=1)-.185 for d in C])*R)(loc(p));s.part(f,lo,hi,m,.0062,1.)
        if k in('pony','cap'):
            f=lambda p:(lambda z:SM(np.linalg.norm(z-A(0,.03,.02),axis=1)-1.075,np.maximum(-(np.linalg.norm((z-A(.0,-1.10,-.62))/A(1.00,1.15,1.16),axis=1)-1.),-(z[:,2]+.30+.55*np.clip(-z[:,1],-.2,1))))*R)(loc(p));s.part(f,lo,hi,m,.0062,1.)
            if k=='pony':
                P=spl([W_(q) for q in((0,.55,.86),(.10,.95,1.22),(.35,1.30,1.06),(.52,1.42,.45),(.46,1.38,-.25),(.36,1.30,-.72))],9);t=np.linspace(0,1,len(P));r=R*np.interp(t,[0,.1,.35,.7,1],[.15,.22,.33,.29,.04]);s.part(lambda p:np.min(np.linalg.norm(p[:,None]-P[None,::2],axis=2)-r[None,::2],1),P.min(0)-.09,P.max(0)+.09,m,.0062);c0=W_((0,.62,.90));s.part(lambda p:np.linalg.norm(p-c0,axis=1)-.17*R*1.35,c0-.07,c0+.07,toon('F2C14E'),.006,.8)
            for q in(-1,1):s.part(lambda p:(lambda z:np.linalg.norm((z-A(q*.97,-.10,-.10))/A(.13,.17,.34),axis=1)*.13-.13)(loc(p))*R,W_((q*.97,-.1,-.1))-.11,W_((q*.97,-.1,-.1))+.11,m,.005,.85)
        if k=='flat':   # tall flat top
            f=lambda p:(lambda z:SM(SM(np.linalg.norm(z*A(1,1,.0)-A(0,.04,0),axis=1)-.90-.12*np.clip(z[:,2]-.5,0,1),z[:,2]-1.40,.16),np.maximum(.44-.62*np.clip(z[:,1],-.3,1)-z[:,2],.99-np.linalg.norm(z,axis=1)),.05)*R)(loc(p));s.part(f,lo,hi,m,.0062)
        if k=='bob':
            f=lambda p:(lambda z:SM(U(.12,np.linalg.norm(z-A(0,.05,.03),axis=1)-1.10,elp(z,(0,.12,-.35),(1.12,.95,.75))),np.maximum(-(np.linalg.norm((z-A(0,-1.15,-.42))/A(.86,.98,.98),axis=1)-1.),-.92-z[:,2]))*R)(loc(p));s.part(f,lo-.05,hi,m,.0065)
        if k=='messy':
            r=np.random.default_rng(5);D=[(a,e) for a,e in((-70,20),(-40,38),(-8,44),(24,42),(55,30),(85,18),(-100,25),(-55,66),(0,72),(50,64),(110,40),(150,45),(180,30),(-140,45),(150,5),(-150,5),(180,70))];C=[A(math.sin(math.radians(a))*math.cos(math.radians(e)),-math.cos(math.radians(a))*math.cos(math.radians(e)),math.sin(math.radians(e))) for a,e in D];f=lambda p:(lambda z:np.minimum(SM(np.linalg.norm(z-A(0,.03,.03),axis=1)-1.06,.50-.60*np.clip(z[:,1],-.3,1)-z[:,2]),np.minimum.reduce([cone(z,c*.92,c*1.12+A(.10,0,.16),.24,.03) for c in C]))*R)(loc(p));s.part(f,lo,hi+.05,m,.0062)
        if k=='puffs':
            f=lambda p:(lambda z:SM(np.linalg.norm(z-A(0,.03,.02),axis=1)-1.055,.40-.75*np.clip(z[:,1],-.4,1)-z[:,2])*R)(loc(p));s.part(f,lo,hi,m,.0062)
            for q in(-1,1):s.part(lambda p:(np.linalg.norm(loc(p)-A(q*.98,.12,.78),axis=1)-.40-.03*np.sin(loc(p)[:,0]*26)*np.sin(loc(p)[:,2]*26))*R,W_((q*.98,.12,.78))-.11,W_((q*.98,.12,.78))+.11,m,.0055);s.part(lambda p:(np.linalg.norm(loc(p)-A(q*.74,.08,.62),axis=1)-.13)*R,W_((q*.74,.08,.62))-.05,W_((q*.74,.08,.62))+.05,toon('F2C14E'),.0045,.8)
        if s.o.get('ears'):[s.part(lambda p,q=q:elp(loc(p),(q*1.0,.05,-.05),(.13,.10,.19))*R,W_((q,.05,-.05))-.07,W_((q,.05,-.05))+.07,toon(WHT,SHW),.0045,.9) for q in(-1,1)]
        if s.o.get('glasses'):
            for q in(-1,1):a=np.linspace(0,2*math.pi,41);v,f=tubev(s.on(q*.37+.262*np.cos(a),.0+.270*np.sin(a),1.055),.0052,8);s.put(v,f,flatm(NAVY),None,0)
            v,f=tubev(s.on(np.linspace(-.12,.12,6),.05+.03*np.cos(np.linspace(-1.5,1.5,6)),1.06),.0048,8);s.put(v,f,flatm(NAVY),None,0)
        if s.o.get('tache'):
            for q in(-1,1):s.stroke([(0,-.290),(q*.10,-.262),(q*.20,-.290),(q*.30,-.245)],[.080,.115,.085,.012],flatm(s.o['tache']),1.02)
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
DAD=dict(hair='curls',hairc='6A4230',top='blazer',topc='B98A4E',legc='4A4660',shoe=('7A4A30','7A4A30'),glasses=1,tache='5A3626',ears=0)
MUM=dict(hair='pony',hairc='D2562C',top='cardi',topc='E86C94',legc='2F4A86',shoe=('F2C14E','F2C14E'))
INKU=dict(hair='drop',top='tee',topc='2E2844',short=1,legc='3F6CB0',shoe=('E2263C','F6F3FA'))
