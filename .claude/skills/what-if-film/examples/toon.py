"""Shared toon kit: flat one-light shading, ink outlines, simple meshes, sky."""
import bpy, math, random, sys
from mathutils import Vector, Matrix, Euler
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); frames=eval(sys.argv[4]); out=sys.argv[5]; TH=int(sys.argv[6])
FPS=24;LN=.5/54
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=S.collection
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=SPP;S.cycles.use_denoising=False
S.cycles.use_adaptive_sampling=False;S.cycles.max_bounces=0;S.cycles.transparent_max_bounces=12
S.render.threads_mode='FIXED';S.render.threads=TH;S.render.use_persistent_data=True
S.render.resolution_x,S.render.resolution_y=W,H;S.render.fps=FPS;S.frame_start=1
S.view_settings.view_transform='Standard'
def lin(h): 
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return [x/12.92 if x<.04045 else((x+.055)/1.055)**2.4 for x in c]+[1]
SUN=Vector((.75,.45,.35)).normalized()   # one main light: low sun, behind and to the right
def mat(name,base,shade,rim='FFE2A8',th=.05,rimw=.5):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;n=t.nodes;n.clear();L=t.links.new
    g=n.new('ShaderNodeNewGeometry')
    d=n.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';L(g.outputs['Normal'],d.inputs[0]);d.inputs[1].default_value=SUN
    def gt(s,v):
        x=n.new('ShaderNodeMath');x.operation='GREATER_THAN';L(s,x.inputs[0]);x.inputs[1].default_value=v;return x.outputs[0]
    def mix(f,a,b):
        x=n.new('ShaderNodeMix');x.data_type='RGBA';L(f,x.inputs[0])
        for i,v in((6,a),(7,b)):
            if isinstance(v,list):x.inputs[i].default_value=v
            else:L(v,x.inputs[i])
        return x.outputs[2]
    c=mix(gt(d.outputs['Value'],th),lin(shade),lin(base))
    if rim:
        lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5
        a=n.new('ShaderNodeMath');a.operation='MULTIPLY';L(gt(lw.outputs['Facing'],rimw),a.inputs[0]);L(gt(d.outputs['Value'],.45),a.inputs[1])
        c=mix(a.outputs[0],c,lin(rim))
    e=n.new('ShaderNodeEmission');L(c,e.inputs[0]);o=n.new('ShaderNodeOutputMaterial');L(e.outputs[0],o.inputs[0]);return m
def flat(name,h,back=False,strength=1):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;n=t.nodes;n.clear()
    e=n.new('ShaderNodeEmission');e.inputs[0].default_value=lin(h);e.inputs[1].default_value=strength
    o=n.new('ShaderNodeOutputMaterial')
    if back: # inverted hull: only faces turned away from camera are drawn
        g=n.new('ShaderNodeNewGeometry');x=n.new('ShaderNodeMixShader');tr=n.new('ShaderNodeBsdfTransparent')
        t.links.new(g.outputs['Backfacing'],x.inputs[0]);t.links.new(e.outputs[0],x.inputs[1]);t.links.new(tr.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],o.inputs[0])
    else:t.links.new(e.outputs[0],o.inputs[0])
    return m
INK=flat('ink','17101F',True);BLACK=flat('black','17101F')
def obj(name,v,f,m,line=0,smooth=True):
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.materials.append(m)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me);C.objects.link(o)
    if line:
        me.materials.append(INK);s=o.modifiers.new('line','SOLIDIFY');s.thickness=line;s.offset=1;s.use_flip_normals=True;s.material_offset=1;s.use_rim=False
    return o
def sph(r=1,u=32,w=16,c=(0,0,0),sc=(1,1,1)):
    v=[];f=[]
    for i in range(w+1):
        p=math.pi*i/w
        for j in range(u):
            a=2*math.pi*j/u;v.append((c[0]+r*sc[0]*math.sin(p)*math.cos(a),c[1]+r*sc[1]*math.sin(p)*math.sin(a),c[2]+r*sc[2]*math.cos(p)))
    for i in range(w):
        for j in range(u):
            a=i*u+j;b=i*u+(j+1)%u;f.append((a,a+u,b+u,b))
    return v,f
def limb(L,r0,r1,flat=1,u=24,k=10): # capsule along +Y (bone axis)
    v=[];f=[];ring=[]
    for i in range(k+1):a=math.pi/2*i/k;ring.append((-r0*math.cos(a),r0*math.sin(a)))
    for i in range(k+1):a=math.pi/2*i/k;ring.append((L+r1*math.sin(a),r1*math.cos(a)))
    for y,r in ring:
        for j in range(u):
            a=2*math.pi*j/u;v.append((r*math.cos(a),y,r*math.sin(a)*flat))
    for i in range(len(ring)-1):
        for j in range(u):
            a=i*u+j;b=i*u+(j+1)%u;f.append((a,a+u,b+u,b))
    return v,f
def grad(name,stops,size,y,z0):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;n=t.nodes;n.clear();L=t.links.new
    c=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial')
    L(c.outputs['Generated'],s.inputs[0]);L(s.outputs[2],r.inputs[0]);L(r.outputs[0],e.inputs[0]);L(e.outputs[0],o.inputs[0])
    el=r.color_ramp.elements;el[0].position,el[0].color=stops[0][0],lin(stops[0][1]);el[1].position,el[1].color=stops[-1][0],lin(stops[-1][1])
    for p,h in stops[1:-1]:q=el.new(p);q.color=lin(h)
    return obj(name,[(-size,y,z0),(size,y,z0),(size,y,z0+size),(-size,y,z0+size)],[(0,1,2,3)],m)
def disc(r,y,x,z,h,al=1):
    m=flat('d',h)
    if al<1:
        t=m.node_tree;n=t.nodes;o=[k for k in n if k.type=='OUTPUT_MATERIAL'][0];e=[k for k in n if k.type=='EMISSION'][0]
        x_=n.new('ShaderNodeMixShader');tr=n.new('ShaderNodeBsdfTransparent');x_.inputs[0].default_value=al;t.links.new(tr.outputs[0],x_.inputs[1]);t.links.new(e.outputs[0],x_.inputs[2]);t.links.new(x_.outputs[0],o.inputs[0])
    return obj('disc',[(x+r*math.cos(2*math.pi*i/96),y,z+r*math.sin(2*math.pi*i/96)) for i in range(96)],[tuple(range(96))],m)
def noise(t,p):return .6*math.sin(t*9.1+p)+.4*math.sin(t*15.7+p*2.3)
def ribbon(name,nu,nv,m):
    f=[(i*(nu+1)+j,i*(nu+1)+j+1,(i+1)*(nu+1)+j+1,(i+1)*(nu+1)+j) for i in range(nv) for j in range(nu)]
    o=obj(name,[(0,0,0)]*((nu+1)*(nv+1)),f,m)
    s=o.modifiers.new('t','SOLIDIFY');s.thickness=.012;s.offset=0
    o.data.materials.append(INK);l=o.modifiers.new('line','SOLIDIFY');l.thickness=LN*1.1;l.offset=1;l.use_flip_normals=True;l.material_offset=1;l.use_rim=False
    return o,nu,nv
def noise(t,p):return .6*math.sin(t*9.1+p)+.4*math.sin(t*15.7+p*2.3)
