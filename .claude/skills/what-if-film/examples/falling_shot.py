"""Tested example: 4 s falling shot, original toon hero, one light, ink outlines, wind-blown cloth.

pip install bpy   (needs the Python version that matches the wheel; tested: bpy 5.3.1, Python 3.13)
python3 falling_shot.py WIDTH HEIGHT SAMPLES "FRAMES" OUTDIR THREADS
  python3 falling_shot.py 960 540 8 "[20,80]" out 2          # test frames, seconds
  python3 falling_shot.py 1280 720 12 "range(1,97,4)" out 1  # one of 4 parallel jobs
OUTDIR "bake" plus a 7th argument keyframes the rig and runs that Blender measuring script.
Flat emission materials do the toon shading, so it renders on a CPU without a graphics card.
"""
import bpy, math, random, sys
from mathutils import Vector, Matrix, Euler
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); frames=eval(sys.argv[4]); out=sys.argv[5]; TH=int(sys.argv[6])
FPS=24;N=96
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=S.collection
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=SPP;S.cycles.use_denoising=False
S.cycles.use_adaptive_sampling=False;S.cycles.max_bounces=0;S.cycles.transparent_max_bounces=12
S.render.threads_mode='FIXED';S.render.threads=TH;S.render.use_persistent_data=True
S.render.resolution_x,S.render.resolution_y=W,H;S.render.fps=FPS;S.frame_start,S.frame_end=1,N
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
# ---------- hero: 3.5 heads tall, head/shoulder .76 ----------
R=.25
A=bpy.data.armatures.new('Hero');rig=bpy.data.objects.new('Hero',A);C.objects.link(rig);bpy.context.view_layer.objects.active=rig
bpy.ops.object.mode_set(mode='EDIT')
B={}
def bone(n,h,t,p=None):
    b=A.edit_bones.new(n);b.head=h;b.tail=t;b.align_roll(Vector((0,-1,0)))
    if p:b.parent=A.edit_bones[p]
    B[n]=(Vector(t)-Vector(h)).length
bone('hips',(0,0,.68),(0,0,.86));bone('chest',(0,0,.86),(0,0,1.17),'hips');bone('neck',(0,0,1.17),(0,0,1.29),'chest');bone('head',(0,0,1.29),(0,0,1.75),'neck')
for s,x in(('L',1),('R',-1)):
    bone('arm.'+s,(x*.25,0,1.13),(x*.30,0,.88),'chest');bone('fore.'+s,(x*.30,0,.88),(x*.32,-.02,.65),'arm.'+s);bone('hand.'+s,(x*.32,-.02,.65),(x*.32,-.03,.55),'fore.'+s)
    bone('thigh.'+s,(x*.10,0,.70),(x*.11,0,.38),'hips');bone('shin.'+s,(x*.11,0,.38),(x*.115,.01,.09),'thigh.'+s);bone('foot.'+s,(x*.115,.01,.09),(x*.125,-.14,.03),'shin.'+s)
bpy.ops.object.mode_set(mode='OBJECT')
SKIN=mat('skin','F6EEE6','B79CB8');COAT=mat('coat','2F6F73','1B3A52','FFC98A');PANT=mat('pant','3B3350','241E3A','FFC98A');BOOT=mat('boot','6A3F35','3A2234','FFC98A')
SCARF=mat('scarf','F0503C','9C2647','FFD08A',0,.75)
LN=2*R/54
def on(b,geo,m,line=LN):
    o=obj(b,*geo,m,line);o.parent=rig;o.parent_type='BONE';o.parent_bone=b;o.matrix_parent_inverse=Matrix.Translation((0,-B[b],0));return o
on('hips',limb(.14,.155,.15,.78),COAT);on('chest',limb(.20,.15,.20,.68),COAT)
on('neck',limb(.10,.065,.065),SKIN)
hd=on('head',sph(R,64,32,(0,R-.02,0)),SKIN)
for s,x in(('L',1),('R',-1)):
    on('arm.'+s,limb(B['arm.'+s],.088,.068),COAT);on('fore.'+s,limb(B['fore.'+s]-.03,.068,.062),COAT)
    on('thigh.'+s,limb(B['thigh.'+s],.105,.082),PANT);on('shin.'+s,limb(B['shin.'+s]-.04,.082,.066),PANT)
    on('shin.'+s,limb(.12,.078,.076),BOOT).location.y=B['shin.'+s]-.13
    on('foot.'+s,limb(.11,.066,.058,.8),BOOT)
    on('hand.'+s,limb(.075,.046,.060,.55),SKIN)
    for i,(ox,sp,l) in enumerate(((-.044,-.24,.070),(-.015,-.08,.086),(.015,.08,.083),(.044,.24,.062))):
        o=on('hand.'+s,limb(l,.019,.016,1,12,5),SKIN,LN*.7);o.matrix_local=o.matrix_local;o.location=(ox,.115,0);o.rotation_euler=(0.12*(i%2),0,-sp)
    o=on('hand.'+s,limb(.065,.021,.017,1,12,5),SKIN,LN*.7);o.location=(-x*.052,.03,0);o.rotation_euler=(0,0,x*.85)
on('hips',limb(.012,.166,.166,.80),BOOT).location.y=.075
on('hips',limb(.012,.03,.03,.5,4),mat('buckle','F2C14E','A9762F',None)).location=(0,.075,.128)
for s,x in(('L',1),('R',-1)):on('fore.'+s,limb(.022,.074,.074),BOOT).location.y=B['fore.'+s]-.045
# face: drawn ink shapes lying on the head. head bone local: X side, Y up, Z front
def face(px,py,sx,sy,rot=0,m=BLACK,lift=.003):
    v,f=sph(1,20,10,(0,0,0),(sx,sy,.004));o=on('head',(v,f),m,0)
    z=math.sqrt(max(0,R*R-px*px-py*py));n=Vector((px,py,z)).normalized()
    o.location=Vector((0,R-.02,0))+n*(R+lift);o.rotation_euler=(Matrix((Vector((0,1,0)).cross(n).normalized(),n.cross(Vector((0,1,0)).cross(n)).normalized(),n)).transposed()@Matrix.Rotation(rot,3,'Z')).to_euler();return o
eyes=[face(x*.078,-.005,.019,.036) for x in(1,-1)]
glint=[face(x*.078+.006,.012,.006,.009,0,flat('w','FFFFFF'),.008) for x in(1,-1)]
lids=[face(x*.078,-.010,.030,.0045) for x in(1,-1)]
brow=[face(x*.080,.072,.034,.0075,-x*.22) for x in(1,-1)]
face(.004,-.092,.026,.005,.06)
face(-.128,-.060,.030,.005,.5,flat('scar','D8584A'))   # his one detail: a red scar, and a patched scarf
# ---------- cloth ribbons, recomputed each frame, streaming UP in the wind ----------
def ribbon(name,nu,nv,m):
    f=[(i*(nu+1)+j,i*(nu+1)+j+1,(i+1)*(nu+1)+j+1,(i+1)*(nu+1)+j) for i in range(nv) for j in range(nu)]
    o=obj(name,[(0,0,0)]*((nu+1)*(nv+1)),f,m)
    s=o.modifiers.new('t','SOLIDIFY');s.thickness=.012;s.offset=0
    o.data.materials.append(INK);l=o.modifiers.new('line','SOLIDIFY');l.thickness=LN*1.1;l.offset=1;l.use_flip_normals=True;l.material_offset=1;l.use_rim=False
    return o,nu,nv
def noise(t,p):return .6*math.sin(t*9.1+p)+.4*math.sin(t*15.7+p*2.3)
def cloth(rb,b,anchor,across,length,w0,w1,t,ph,wind):
    o,nu,nv=rb;M=rig.matrix_world@rig.pose.bones[b].matrix
    a0=M@Vector(anchor);ac=(M.to_3x3()@Vector(across)).normalized();start=(M.to_3x3()@Vector((0,-.2,-1))).normalized()
    p=a0.copy();vs=[];step=length/nv
    for i in range(nv+1):
        s=i/nv;w=w0+(w1-w0)*s
        dirn=(start*(1-s)**3+wind*(1-(1-s)**3)).normalized();side=ac
        off=dirn.cross(side).normalized()*(.11*s*math.sin(t*13-s*7+ph)+.03*s*noise(t,ph))+side*(.07*s*math.sin(t*8-s*5+ph*1.7))
        for j in range(nu+1):
            q=j/nu-.5;v=p+off+side*(q*w)+dirn.cross(side)*(.028*math.sin(q*7+s*6-t*11+ph)*s**.5);vs.extend(v)
        p+=dirn*step
    o.data.vertices.foreach_set('co',vs);o.data.update()
sc1=ribbon('scarfA',5,26,SCARF);sc2=ribbon('scarfB',5,22,SCARF);ct=[ribbon('tail%d'%i,8,14,COAT) for i in range(3)]
v,f=[],[]
for i in range(40):
    for j in range(14):
        a=2*math.pi*i/40;b=2*math.pi*j/14;r=.112+.052*math.cos(b);v.append((r*math.cos(a),.055+.058*math.sin(b)+.012*math.sin(3*a),r*math.sin(a)))
        f.append((i*14+j,i*14+(j+1)%14,((i+1)%40)*14+(j+1)%14,((i+1)%40)*14+j))
on('neck',(v,f),SCARF)
# ---------- world ----------
random.seed(7)
def grad(name,stops,size,y,z0):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;n=t.nodes;n.clear();L=t.links.new
    c=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial')
    L(c.outputs['Generated'],s.inputs[0]);L(s.outputs[2],r.inputs[0]);L(r.outputs[0],e.inputs[0]);L(e.outputs[0],o.inputs[0])
    el=r.color_ramp.elements;el[0].position,el[0].color=stops[0][0],lin(stops[0][1]);el[1].position,el[1].color=stops[-1][0],lin(stops[-1][1])
    for p,h in stops[1:-1]:q=el.new(p);q.color=lin(h)
    return obj(name,[(-size,y,z0),(size,y,z0),(size,y,z0+size),(-size,y,z0+size)],[(0,1,2,3)],m)
sky=grad('sky',[(.0,'43205C'),(.28,'A83A62'),(.42,'F0764F'),(.52,'FBB362'),(.66,'B65F86'),(.85,'4B3A80')],260,150,-130)
def disc(r,y,x,z,h,al=1):
    m=flat('d',h)
    if al<1:
        t=m.node_tree;n=t.nodes;o=[k for k in n if k.type=='OUTPUT_MATERIAL'][0];e=[k for k in n if k.type=='EMISSION'][0]
        x_=n.new('ShaderNodeMixShader');tr=n.new('ShaderNodeBsdfTransparent');x_.inputs[0].default_value=al;t.links.new(tr.outputs[0],x_.inputs[1]);t.links.new(e.outputs[0],x_.inputs[2]);t.links.new(x_.outputs[0],o.inputs[0])
    return obj('disc',[(x+r*math.cos(2*math.pi*i/96),y,z+r*math.sin(2*math.pi*i/96)) for i in range(96)],[tuple(range(96))],m)
for r,al in((44,.10),(34,.14),(27,.2)):disc(r,149-r*.01,24,10,'FFE3A0',al)
disc(20,147,24,10,'FFF3CF')
# city far below
bv,bf,wv,wf=[],[],[],[]
for i in range(150):
    x=random.uniform(-75,75);y=random.uniform(70,135);w=random.uniform(2,4.6);h=random.uniform(8,24)*(1.5 if random.random()<.12 else 1);z=-62
    k=len(bv);bv+=[(x+a*w,y+b*w,z+c*h) for c in(0,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
    bf+=[tuple(k+q for q in F) for F in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7))]
    for r in range(int(h/1.5)):
        for c in range(int(w*1.5)):
            if random.random()<.36:
                X=x-w+.6+c*1.3;Z=z+h-1.2-r*1.5;q=len(wv);wv+=[(X,y-w-.05,Z),(X+.6,y-w-.05,Z),(X+.6,y-w-.05,Z+.75),(X,y-w-.05,Z+.75)];wf.append((q,q+1,q+2,q+3))
city=obj('city',bv,bf,mat('city','8A3F66','3A2350',None),.16,False);win=obj('win',wv,wf,flat('win','FFD27A'),0,False)
# clouds rush up past him
CL=[mat('c0','FFD9B0','C9688A','FFF4D6',.1,.6),mat('c1','F3A184','8C4A86','FFE2B0',.1,.6)]
clouds=[]
for i in range(26):
    far=i%3;y=[7,16,34][far]+random.uniform(-1.5,3);span=y+6;sx=random.choice((-1,1))*random.uniform(.30,.62)*span if far<2 else random.uniform(-.6,.6)*span
    v,f=[],[];sz=[.55,1.3,2.8][far]
    for k in range(20):
        a=random.uniform(-1,1);r=sz*random.uniform(.45,.9)*(1.35-.75*abs(a));c=(a*sz*1.9,random.uniform(-.5,.5)*sz,random.uniform(-.25,.55)*sz*(1.1-abs(a)))
        vv,ff=sph(r,22,12,c);o0=len(v);v+=vv;f+=[tuple(o0+q for q in g) for g in ff]
    o=obj('cloud',v,f,CL[far>0],.012*(1+far*1.6))
    clouds.append((o,sx,y,random.uniform(0,1),[15,13,10][far],span*.62+sz*3))
# debris and wind lines
DB=mat('stone','8D6F8F','43305A','FFD7A0',.05,.5);deb=[]
for i in range(16):
    v,f=sph(1,6,4);v=[tuple(c*random.uniform(.65,1.15) for c in p) for p in v];near=i<3
    o=obj('stone',v,f,DB,0.0,False);r=random.uniform(.03,.10);o.scale=(r,r*.8,r*1.2)
    y=random.uniform(-3.2,-2.4) if near else random.uniform(-.8,4);x=random.choice((-1,1))*(random.uniform(.6,1) if near else random.uniform(.8,3.4))
    deb.append((o,x,y,random.random(),16 if near else random.uniform(7,11),[random.uniform(-6,6) for _ in range(3)],6 if near else 9))
LINE=flat('line','FFF0D8');lines=[]
for i in range(26):
    l=random.uniform(.5,1.6);w=random.uniform(.0015,.0045);o=obj('wl',[(-w,0,-l/2),(w,0,-l/2),(w*.2,0,l/2),(-w*.2,0,l/2)],[(0,1,2,3)],LINE)
    lines.append((o,random.choice((-1,1))*random.uniform(.55,3.2),random.uniform(-1.5,3),random.random(),random.uniform(22,30),12))
# ---------- animation ----------
P=rig.pose.bones
for b in P:b.rotation_mode='XYZ'
def sm(a,b,x):x=max(0,min(1,(x-a)/(b-a)));return x*x*(3-2*x)
def pose(t):
    w=lambda f,p=0:math.sin(t*f+p)
    wake=sm(1.9,2.35,t)
    rig.rotation_euler=(math.radians(-24+4*w(1.3)+6*wake),math.radians(26+6*w(.9,1)-10*wake),math.radians(18+5*w(.7)-8*wake))
    rig.location=Vector((-.12+.05*w(1.1),0,.02+.05*w(1.7,2)))-rig.rotation_euler.to_matrix()@Vector((0,0,1.0))
    def r(b,x,y,z):P[b].rotation_euler=[math.radians(k) for k in(x,y,z)]
    r('hips',0,0,0);r('chest',-8+3*w(2.1)+6*wake,0,4*w(1.6));r('neck',4,0,0);r('head',-10+16*wake+2*w(2.6),0,-8+4*w(1.4))
    for s,x in(('L',1),('R',-1)):
        r('arm.'+s,-18+6*w(5.2,x),0,x*(98+7*w(4.3,x*2)+(-14)*wake));r('fore.'+s,-28+7*w(6.1,x+1)-10*wake,0,x*(24+6*w(5.5,x)));r('hand.'+s,10+8*w(9,x),0,x*(12+7*w(8,x)))
    r('thigh.L',-44+5*w(3.1),0,10);r('shin.L',68+6*w(3.9,1),0,0);r('foot.L',22,0,0)
    r('thigh.R',4+5*w(2.8,2),0,-9);r('shin.R',36+7*w(3.5,2),0,0);r('foot.R',28,0,0)
    op=sm(2.0,2.12,t)
    for e in eyes:e.scale=(1,max(.02,op),1);e.hide_render=op<.05
    for g in glint:g.hide_render=op<.6
    for l in lids:l.hide_render=op>.5
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));C.objects.link(cam);S.camera=cam;cam.data.lens=40;cam.data.clip_end=1000
def upd(f):
    t=(f-1)/FPS;pose(t);bpy.context.view_layer.update()
    wind=Vector((-.30,.30,1)).normalized()
    cloth(sc1,'neck',(.03,.05,-.13),(1,0,0),1.25,.15,.20,t,0,wind);cloth(sc2,'neck',(-.06,.05,-.13),(1,0,0),.95,.14,.17,t,2,(wind+Vector((-.25,0,0))).normalized())
    for i,rb in enumerate(ct):cloth(rb,'hips',((i-1)*.10,.02,-.10+.035*abs(i-1)),(1,0,(1-i)*.5),.62,.17,.27,t,i*1.3+1,wind)
    for o,x,y,p,v,sp in clouds:o.location=(x,y,-sp+((p*2*sp+v*t)%(2*sp)))
    for o,x,y,p,v,ro,sp in deb:o.location=(x,y,-sp/2+((p*sp+v*t)%sp));o.rotation_euler=[k*t for k in ro]
    for o,x,y,p,v,sp in lines:o.location=(x,y,-sp/2+((p*sp+v*t)%sp))
    for o in(city,win):o.location.z=2.2*t;o.location.y=-3*t
    push=sm(1.7,2.6,t);sh=lambda q:.010*noise(t*1.6,q)
    cam.location=(.05+sh(1),-5.0+1.75*push,.25+sh(4)+.12*push);tgt=Vector((.0,0,-.10+.40*push))
    cam.rotation_euler=(tgt-cam.location).to_track_quat('-Z','Y').to_euler();cam.rotation_euler.z+=0
    cam.rotation_euler=(cam.rotation_euler.to_matrix()@Matrix.Rotation(math.radians(-5+sh(7)*40),3,'Z')).to_euler()
if out=='bake':   # keyframes so the creator's measure script can read the rig
    for f in range(1,N+1):
        upd(f);rig.keyframe_insert('location',frame=f);rig.keyframe_insert('rotation_euler',frame=f)
        for b in P:b.keyframe_insert('rotation_euler',frame=f)
    exec(open(sys.argv[7]).read(),{'__name__':'m'})
else:
    for f in frames:
        S.frame_set(f);upd(f);S.render.filepath=f'{out}/{f:04d}.png';bpy.ops.render.render(write_still=True)
