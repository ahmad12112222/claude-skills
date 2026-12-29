"""Destruction test: a stone titan punches, the hero stops it with one palm, the arm falls to pieces.
args: W H SPP FRAMES OUT THREADS"""
import sys
from hero_v3 import *
import bmesh
S.cycles.pixel_filter_type='BLACKMAN_HARRIS';S.cycles.filter_width=1.15   # crisp edges
R0=random.Random(7);HIT=34;BWF=range(34,36);END=112
WORLD=[]
def tone(name,cols,ths,ld,rim=None,rd=(-.5,.6,.6),rf=.62,crease=None):
    """flat steps of colour by angle to the light, plus an optional coloured edge light"""
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;n=t.nodes;n.clear();Lk=t.links.new
    g=n.new('ShaderNodeNewGeometry')
    def dot(v):x=n.new('ShaderNodeVectorMath');x.operation='DOT_PRODUCT';Lk(g.outputs['Normal'],x.inputs[0]);x.inputs[1].default_value=V(v).normalized();return x.outputs['Value']
    def gt(s,v):x=n.new('ShaderNodeMath');x.operation='GREATER_THAN';Lk(s,x.inputs[0]);x.inputs[1].default_value=v;return x.outputs[0]
    def mul(a,b):x=n.new('ShaderNodeMath');x.operation='MULTIPLY';Lk(a,x.inputs[0]);Lk(b,x.inputs[1]);return x.outputs[0]
    def mix(f,a,b):
        x=n.new('ShaderNodeMix');x.data_type='RGBA';Lk(f,x.inputs[0]);[setattr(x.inputs[i],'default_value',v) if isinstance(v,list) else Lk(v,x.inputs[i]) for i,v in((6,a),(7,b))];return x.outputs[2]
    d=dot(ld);c=lin(cols[0])
    for q,h in zip(ths,cols[1:]):c=mix(gt(d,q),c,lin(h))
    lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5
    if crease:c=mix(mul(gt(lw.outputs['Facing'],crease[1]),gt(d,crease[2])),c,lin(crease[0]))
    if rim:c=mix(mul(gt(lw.outputs['Facing'],rf),gt(dot(rd),.25)),c,lin(rim))
    e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial');Lk(c,e.inputs[0]) if not isinstance(c,list) else setattr(e.inputs[0],'default_value',c);Lk(e.outputs[0],o.inputs[0]);WORLD.append(m);return m
def ink(name,h):m=flat(name,h,True);WORLD.append(m);INKS.append(m);return m
INKS=[]
LD=(-.45,-.62,.72)
IW=ink('inkw','140E1E');IC=ink('inkc','7A4A4E');EDGE=flat('edge','140E1E');WORLD.append(EDGE);INKS.append(EDGE)
STONE=tone('stone',('1F2C44','34506A','55809A','8FBCC4'),(-.10,.36,.72),LD,'FF9A4A',(.85,.35,.35),.80)
ROCKM=tone('rock',('1C2438','33465F','6C93A6','CFE4DF'),(-.15,.30,.66),LD)
SLAB=tone('slab',('17152A','2B2A46','E9DCCB'),(-.2,.60),(-.15,-.25,1))
PUFF=tone('puff',('B27478','E2AC94'),(-.36,),(-.50,-.35,.80),crease=('FFE3C2',.52,.30))
SPARK=flat('spark','FFEBD0');WORLD.append(SPARK);SPM=SPARK;FLK=flat('flk','F6E2D0');WORLD.append(FLK)
def hull(pts):
    bm=bmesh.new();[bm.verts.new(p) for p in pts];r=bmesh.ops.convex_hull(bm,input=bm.verts);bmesh.ops.delete(bm,geom=[g for g in set(r['geom_interior']+r['geom_unused']) if isinstance(g,bmesh.types.BMVert) and g.is_valid],context='VERTS')
    bmesh.ops.dissolve_limit(bm,angle_limit=rad(16),verts=bm.verts,edges=bm.edges);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);return bm
def solid(name,bm,m,line=LN*1.2,crease=.0045,extra=None):
    """flat-faced lump: every edge gets a thin ink bar, the outside gets the thicker outline"""
    bm.verts.index_update();v=[tuple(x.co) for x in bm.verts];f=[tuple(x.index for x in g.verts) for g in bm.faces];mi=[0]*len(f)
    for e in bm.edges:
        if crease and (len(e.link_faces)<2 or e.calc_face_angle(0)>rad(14)):
            a,b=e.verts[0].co,e.verts[1].co;n=sum((q.normal for q in e.link_faces),V()).normalized();t=(b-a).normalized();s_=t.cross(n).normalized()*crease;o=n*crease*.55;q=len(v)
            v+=[tuple(p) for p in(a+s_-o*.6,a+o,a-s_-o*.6,b+s_-o*.6,b+o,b-s_-o*.6)];f+=[(q,q+1,q+4,q+3),(q+1,q+2,q+5,q+4)];mi+=[2,2]
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);[me.materials.append(k) for k in(m,IW,EDGE)];me.polygons.foreach_set('material_index',mi);o=bpy.data.objects.new(name,me);C.objects.link(o);bm.free()
    if line:
        # outline shell from the lump alone, so the edge bars do not fatten it
        k=o.modifiers.new('line','SOLIDIFY');k.thickness=line;k.offset=1;k.use_flip_normals=True;k.material_offset=1;k.use_rim=False;g=o.vertex_groups.new(name='b');g.add(range(len(v)-6*(len(mi)-mi.count(0))//2),1,'REPLACE');k.vertex_group='b';k.thickness_vertex_group=0
    return o
def boxpts(sx,sy,sz,ch=.12,j=.03,r=R0,tap=1.):
    P=[]
    for x in(-1,1):
        for y in(-1,1):
            for z in(-1,1):
                for a in range(3):
                    p=[x*sx,y*sy,z*sz];p[a]-=[x,y,z][a]*ch*r.uniform(.6,1.4);w=tap if x<0 else 1;P.append(V((p[0]+r.uniform(-j,j),(p[1]+r.uniform(-j,j))*w,(p[2]+r.uniform(-j,j))*w)))
    return P
def rockpts(s,r=R0):return [V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()*s*r.uniform(.72,1.12) for _ in range(r.choice((9,10,12)))]
# ------------------------------------------------ the titan: arm frame has +X along the punch
PALM=V((-.46,-.03,1.06));AD=V((.86,0,-.50)).normalized();AX=Matrix((AD,V((0,1,0)),AD.cross(V((0,1,0))))).transposed()   # columns: along, side, up
AX=Matrix((AD,V((0,1,0)),AD.cross(V((0,1,0)))));AX.transpose()
arm=[]
def apart(name,pts,loc,crack,m=None):o=solid(name,hull(pts),m or STONE);arm.append((o,V(loc),crack));return o
apart('back',boxpts(.42,.62,.60,.14),(-.78,0,.02),0)
for i in range(4):
    y=-.47+.313*i;apart('fing',boxpts(.23,.142,.27,.07,.015),(-.23,y,.30-.02*abs(i-1.5)),0);apart('fing2',boxpts(.21,.138,.25,.07,.015),(-.25,y,-.22),0)
apart('thumb',boxpts(.30,.13,.15,.06,.015),(-.50,-.66,-.10),0);apart('thumb2',boxpts(.15,.12,.13,.05,.015),(-.20,-.66,-.16),0)
def ringpts(l,r0,r1,n=9,j=.03):return [V((x,rr*math.cos(a)+R0.uniform(-j,j),rr*math.sin(a)+R0.uniform(-j,j))) for x,rr in((-l,r0),(l,r1)) for a in[i/n*math.tau for i in range(n)]]
apart('cuff',ringpts(.11,.60,.62,11,.01),(-1.30,0,0),2);apart('cuff2',ringpts(.09,.52,.52,11,.01),(-1.50,0,0),3)
SEG=[]
for i in range(7):x=-2.05-1.0*i;apart('fore%d'%i,ringpts(.51,.62+.07*i if i<3 else .80,.52+.07*i if i<3 else .74,8,.05),(x,0,0),4+2.2*i)
body=[]
for nm,p,l in(('torso',boxpts(1.75,1.5,1.9,.55,.12),(-9.0,1.2,4.6)),('belly',boxpts(1.35,1.2,1.0,.35,.1),(-9.2,1.2,2.1)),('neck',boxpts(.5,.5,.4,.12),(-8.6,1.0,6.5)),('head',boxpts(.85,.75,.80,.26,.05),(-8.2,.8,7.2)),('brow',boxpts(.25,.70,.14,.06,.02),(-7.35,.75,7.42)),('shR',boxpts(1.05,1.0,1.0,.42,.08),(-7.7,-.2,5.4)),('shL',boxpts(1.0,1.0,1.0,.4,.08),(-10.3,2.6,5.4)),('armL',boxpts(.62,.65,1.5,.25,.06),(-10.9,2.9,3.4)),('fistL',boxpts(.75,.75,.65,.22,.05),(-10.8,2.8,1.4)),('legA',boxpts(.75,.75,1.2,.25,.06),(-8.7,.6,.6)),('legB',boxpts(.75,.75,1.2,.25,.06),(-10.0,2.0,.6))):
    o=solid(nm,hull(p),STONE,LN*1.8,.012);body.append((o,V(l)))
EY=flat('eye','FFB45A');WORLD.append(EY)
rr=random.Random(4)
for x,z,w,h_ in((-9.9,5.5,.62,.5),(-8.6,5.6,.55,.42),(-9.9,4.2,.60,.62),(-8.55,4.3,.62,.68),(-9.3,3.2,.9,.28),(-9.2,2.2,.8,.3)):
    o=solid('plate',hull(boxpts(w,.09,h_,.10,.03,rr)),STONE,LN*1.6,.012);body.append((o,V((x,-.36 if z>3 else -.05,z))))
for x,z,w,h_ in((-7.75,5.55,.50,.42),):o=solid('plate',hull(boxpts(w,.09,h_,.12,.03,rr)),STONE,LN*1.6,.012);body.append((o,V((x,-1.24,z))))
def seam(p,yy,w):
    v=[];n=len(p)
    for i,(a,b) in enumerate(p):q=w*(1-abs(2*i/(n-1)-1)*.75);v+=[(a-q,yy,b),(a+q,yy,b+.02)]
    body.append((obj('seam',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],EY),V((0,0,0))))
seam([(-9.25,5.75),(-9.12,5.35),(-9.32,5.0),(-9.10,4.55),(-9.26,4.1),(-9.14,3.7)],-.50,.05);seam([(-9.12,5.35),(-8.98,5.18),(-8.92,4.98)],-.50,.03);seam([(-9.32,5.0),(-9.42,4.85),(-9.40,4.72)],-.50,.03)
for y in(-.02,.0):
    pass
for z,y in((7.22,.05),(7.22,.75)):o=obj('eye',[(0,-.16,-.05),(0,.16,-.05),(0,.16,.05),(0,-.16,.05)],[(0,1,2,3)],EY);body.append((o,V((-7.33,y,z))))
for y in(.0,):o=obj('eye',[(-.13,0,-.05),(.13,0,-.05),(.13,0,.05),(-.13,0,.05)],[(0,1,2,3)],EY);body.append((o,V((-7.75,-.0,7.22))))
# ------------------------------------------------ hall
FLO=flat('floor','1C5A66');WORLD.append(FLO)
def quad(n,x0,x1,z0,z1,y,m):return obj(n,[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,1,2,3)],m)
def fl(h):m=flat('w'+h,h);WORLD.append(m);return m
def paint(m,sc,lo,hi,st=(1,1,1),th=(.44,.56)):   # broad brushy patches of a second value
    t=m.node_tree;n=t.nodes;e=[k for k in n if k.type=='EMISSION'][0];c=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=sc;z.inputs['Detail'].default_value=5;z.inputs['Roughness'].default_value=.62
    r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position,r.color_ramp.elements[1].position=th;r.color_ramp.elements[0].color=lin(lo);r.color_ramp.elements[1].color=lin(hi);t.links.new(c.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],z.inputs[0]);t.links.new(z.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],e.inputs[0]);return m
paint(FLO,.55,'174A5C','277A80',(1,2.6,1),(.47,.53))
obj('ground',[(-60,-30,0),(60,-30,0),(60,16,0),(-60,16,0)],[(0,1,2,3)],FLO)
G2=fl('123A4C')
for x in range(-24,25,2):quad_=obj('tl',[(x-.012+(-30)*0,-14,.003),(x+.012,-14,.003),(x+.012,16,.003),(x-.012,16,.003)],[(0,1,2,3)],G2)
for y in range(-12,17,2):obj('tl',[(-40,y-.012,.003),(40,y-.012,.003),(40,y+.012,.003),(-40,y+.012,.003)],[(0,1,2,3)],G2)
WALL=paint(fl('15394C'),.35,'12304A','1B4A5E',(1,1,.45),(.42,.58));quad('wall',-60,60,0,30,16,WALL)
WIN=grad('win',[(0,'FFC27A'),(.35,'F98E5E'),(1,'A8506A')],1,0,0);WM=WIN.data.materials[0];WORLD.append(WM);bpy.data.objects.remove(WIN)
PIL_=tone('pil',('16304A','24566A','3F8790'),(-.05,.62),(-.75,-.5,.25),'FF9A5A',(.9,.2,.1),.70)
for i in range(-5,6):
    x=i*5.2+1.6;v=[(x-1.25,15.8,.9),(x+1.25,15.8,.9)]+[(x+1.25*math.cos(a),15.8,7+1.25*math.sin(a)) for a in[math.pi*k/20 for k in range(21)]];obj('win',v,[tuple(range(len(v)))],WM)
    for w in(-.42,.42):quad('bar',x+w-.045,x+w+.045,.9,8.2,15.7,fl('16304A'))
    for z in(2.6,4.4,6.2):quad('bar',x-1.25,x+1.25,z-.04,z+.04,15.7,fl('16304A'))
    px=x+2.6;n=14
    for r0,z0,z1 in((.62,0,14),(.90,0,.55),(.78,.55,.85),(.80,9.2,9.6)):
        v=[(px+r0*math.cos(k/n*math.tau),12+r0*math.sin(k/n*math.tau),z) for z in(z0,z1) for k in range(n)];bm=bmesh.new();vs=[bm.verts.new(q) for q in v];[bm.faces.new((vs[k],vs[(k+1)%n],vs[n+(k+1)%n],vs[n+k])) for k in range(n)];bm.faces.new(vs[n:]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);solid('pil',bm,PIL_,LN*2.2,0)
quad('beam',-60,60,10.6,11.4,11,fl('10283E'))
# light shafts lying on the floor
SH=fl('E88B62');
for i in range(-5,6):
    x=i*5.2+1.6;obj('sh',[(x-1.0,13.5,.004),(x+1.0,13.5,.004),(x-1.2,6.6,.004),(x-3.2,6.6,.004)],[(0,1,2,3)],SH)
# ------------------------------------------------ what breaks
rk=[];r=random.Random(11);T0=HIT+1
def chunk(p,s,v,t0,g=9.8,floor=True):
    o=solid('rk',hull(rockpts(s,r)),ROCKM,LN*1.1,.0042);rk.append((o,V(p),s,V(v),t0,V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1))).normalized(),r.uniform(2,8)))
CON=PALM-AD*.03+AX@V((0,0,-.24 if (AX@V((0,0,1))).z>0 else .24))
def onarm(a,y,z):return CON+AX@V((a,y,z))
for i in range(46):   # the fist
    q=V((r.uniform(-1.15,-.05),r.uniform(-.6,.6),r.uniform(-.55,.55)));p=onarm(*q);d=(AX@V((-.5,q.y*1.5,q.z*1.5))+V((0,0,.35)))
    chunk(p,r.choice((.09,.12,.16,.20,.28)),d*r.uniform(1.6,4.6)+V((r.uniform(-1,.3),r.uniform(-1.4,.6),r.uniform(.2,2.2))),T0+r.uniform(0,1.5))
for i in range(7):    # the arm gives way piece after piece
    for k in range(8 if i<4 else 5):
        a=r.uniform(0,math.tau);p=onarm(-2.05-1.0*i+r.uniform(-.4,.4),.42*math.cos(a),.42*math.sin(a));chunk(p,r.choice((.20,.28,.36,.44)),V((r.uniform(-1.3,.7),r.uniform(-1.3,.9),r.uniform(-.2,2.0)))+AX@V((-.8,0,0)),HIT+4+2.2*i+r.uniform(0,1.5))
slabs=[];nS=13
for ring,(r0,r1,n) in enumerate(((.62,1.12,11),(1.14,1.80,13),(1.82,2.60,15))):
    ph=r.uniform(0,1);cut=sorted((k+r.uniform(-.22,.22))/n*math.tau+ph for k in range(n))
    for k in range(n):
        a0,a1=cut[k],cut[(k+1)%n]+(math.tau if k==n-1 else 0);am=(a0+a1)/2
        if ring==2 and r.random()<.35:continue
        j=lambda:r.uniform(-.07,.07)*(ring+.6);P=[(r0+j(),a0+.012),(r1+j(),a0+.012),(r1+j()+.06,am),(r1+j(),a1-.012),(r0+j(),a1-.012)];c=V((math.cos(am)*(r0+r1)/2,math.sin(am)*(r0+r1)/2,0));th=.10+.05*ring
        top=[V((q*math.cos(a),q*math.sin(a),0))-c for q,a in P];bm=bmesh.new();vs=[bm.verts.new(p) for p in top]+[bm.verts.new(p*.93-V((0,0,th))) for p in top];m_=len(P);bm.faces.new(vs[:m_]);bm.faces.new(vs[m_:][::-1]);[bm.faces.new((vs[i],vs[m_+i],vs[m_+(i+1)%m_],vs[(i+1)%m_])) for i in range(m_)];bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.normal_update()
        lo=.30 if math.sin(am)<.15 else 1;slabs.append((solid('slab',bm,SLAB,LN*1.25,.0048),c,am,ring,r.uniform(8,24)*(1 if ring else .7)*(.55 if lo<1 else 1),r.uniform(.05,.20)*lo,r.uniform(-9,9),r.uniform(.25,.8)*(1.3 if ring==1 else 1)*lo))
HOLE=fl('0E1626');v=[(r_*math.cos(a),r_*math.sin(a),.005) for a,r_ in[(k/44*math.tau,2.35+.42*(k%2)+r.uniform(-.2,.35)) for k in range(44)]];hole=obj('hole',v,[tuple(range(44))],HOLE)
DISC=paint(fl('1C5A66'),.55,'174A5C','277A80',(1,2.6,1),(.47,.53));v=[(r_*math.cos(a),r_*math.sin(a),.0065) for a,r_ in[(k/22*math.tau,.60+r.uniform(-.05,.04)) for k in range(22)]];dsc=obj('disc',v,[tuple(range(22))],DISC)
cr=[]     # cracks racing outward over the floor
for k in range(15):
    a=k/15*math.tau+r.uniform(-.15,.15);p=V((2.3*math.cos(a),2.3*math.sin(a),.007));pts=[p]
    for q in range(9):a+=r.uniform(-.55,.55);a=a*.85+.15*(k/15*math.tau);p=p+V((math.cos(a),math.sin(a),0))*r.uniform(.22,.5);pts.append(p)
    v=[];w0=.045
    for i,p in enumerate(pts):t=(pts[min(9,i+1)]-pts[max(0,i-1)]).normalized();n_=V((-t.y,t.x,0))*w0*(1-i/9.2);v+=[tuple(p+n_),tuple(p-n_)]
    cr.append(obj('cr',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(9)],HOLE))
# puffs: every one is a slightly lumpy ball with its own thin tan outline
pf=[];ME=[]
for q in range(6):
    v,f=sph(1,56,34);z=random.Random(q);A=[(V((z.gauss(0,1),z.gauss(0,1),z.gauss(0,1))).normalized(),z.uniform(.12,.24)) for _ in range(20)]
    v=[tuple(V(p)*(1+max(max(0,(V(p).dot(a)-.80)/.20)**.5*h for a,h in A))) for p in v];o=obj('puffm',v,f,PUFF);o.data.materials.append(IC);ME.append(o.data);bpy.data.objects.remove(o)
def puff(p,d,dist,s,t0,life,up=.25):
    o=bpy.data.objects.new('puff',r.choice(ME));C.objects.link(o);k=o.modifiers.new('line','SOLIDIFY');k.offset=1;k.use_flip_normals=True;k.material_offset=1;k.use_rim=False;pf.append((o,V(p),V(d).normalized(),dist,s,t0,life,up,Euler((r.uniform(0,6),r.uniform(0,6),r.uniform(0,6))).to_matrix().to_4x4(),k))
for i in range(190):   # out of the fist, away from him
    a=r.uniform(-1.15,1.15);b=r.uniform(-.55,1.0);d=V((-math.cos(a)*math.cos(b),math.sin(a)*.8+.25,math.sin(b)));puff(onarm(-.7,0,0)+V((r.uniform(-.3,.1),r.uniform(.0,.5),r.uniform(-.4,.4))),d,r.uniform(.5,2.7),r.choice((.14,.18,.22,.28,.36)),T0+r.uniform(0,3),r.uniform(34,62))
for i in range(130):   # low ring along the ground
    a=r.uniform(0,math.tau)
    if math.sin(a)<-.25 and math.cos(a)>-.75:a=-a
    puff((1.2*math.cos(a),1.2*math.sin(a),.1),(math.cos(a),math.sin(a),.10),r.uniform(.8,3.1),r.choice((.10,.14,.18,.24,.30)),T0+r.uniform(0,4),r.uniform(26,50),.12)
for i in range(7):
    for k in range(17):puff(onarm(-2.05-i+r.uniform(-.5,.5),r.uniform(-.1,.5),r.uniform(-.4,.4)),(r.uniform(-1,1),r.uniform(-.2,1),r.uniform(-.7,.7)),r.uniform(.4,1.4),r.choice((.16,.22,.28,.36)),HIT+4+2.2*i+r.uniform(0,3),r.uniform(30,54),.05)
sk=[];v,f=[],[]
for i in range(9):
    s_=i/8;w=(.5-abs(0))*math.sin(math.pi*min(1,s_*.62+.0))**1.0*(1 if i<8 else .0);w=[.0,.03,.08,.14,.22,.32,.42,.40,.0][i]
    v+=[(s_*1.0-(1 if 1 else 0),w*math.cos(a),w*math.sin(a)) for a in[k/8*math.tau for k in range(8)]]
f=[(i*8+k,i*8+(k+1)%8,(i+1)*8+(k+1)%8,(i+1)*8+k) for i in range(8) for k in range(8)];TEo=obj('te',v,f,SPARK);TE=TEo.data;TEo.hide_render=True
for i in range(64):
    a=r.uniform(-2.0,2.0);b=r.uniform(-.9,1.2);d=V((-math.cos(a)*math.cos(b),math.sin(a)*.6-.25,math.sin(b))).normalized();o=bpy.data.objects.new('sk',TE);C.objects.link(o);sk.append((o,PALM+d*.12,d*r.uniform(5,13),T0+r.uniform(-1,3),r.uniform(6,13),r.uniform(.018,.040)))
fk=[]
for i in range(110):
    z=r.uniform(.010,.030);pts=[(z*math.cos(q+r.uniform(-.5,.5)),0,z*math.sin(q+r.uniform(-.5,.5))) for q in(0,2.1,4.2)];o=obj('fk',pts,[(0,1,2)],FLK);fk.append((o,PALM+V((r.uniform(-1,.1),r.uniform(-1.2,.3),r.uniform(-.7,.5))),V((r.uniform(-1.6,1.7),r.uniform(-1.2,.3),r.uniform(.2,3.4))),T0+r.uniform(0,2),r.uniform(3,12),r.uniform(0,6)))
# ------------------------------------------------ hero
SHADOW.node_tree.nodes['Emission'].inputs[0].default_value=lin('123446')
h=Hero3('Hero','sweep');sc=[ribbon('a',5,18,h.M['scarf']),ribbon('b',5,16,h.M['scarf'])]
HMAT={m for p in h.parts for m in p[0].data.materials if m not in(INK,)}|{h.M['scarf']}
def wire(m,to):   # swap a material for one flat colour (impact frames) or put it back
    t=m.node_tree;o=[k for k in t.nodes if k.type=='OUTPUT_MATERIAL'][0];e=[k for k in t.nodes if k.type=='EMISSION'][0]
    if '_l' not in m:
        m['_l']=1;SAVE[m.name]=([(l.from_socket) for l in e.inputs[0].links],list(e.inputs[0].default_value))
    for l in list(e.inputs[0].links):t.links.remove(l)
    e.inputs[0].default_value=lin(to) if to else SAVE[m.name][1]
    if not to and SAVE[m.name][0]:t.links.new(SAVE[m.name][0][0],e.inputs[0])
SAVE={}
def bw(on,inv=False):
    a,b=('F4F1F6','08070C')
    for m in WORLD:
        isink=m in INKS or m in(SPARK,FLK);wire(m,(a if isink else b) if on else None)
    for m in(SLAB,):on and wire(m,a)
    wire(SHADOW,b if on else None)
def pose(t):
    k=max(0,min(1,(t-13)/9));k=k*k*(3-2*k);hit=max(0,t-HIT);j=math.exp(-hit/5)*math.sin(hit*1.5)*.035 if t>=HIT else 0;push=.05*(1-math.exp(-hit/3)) if t>=HIT else 0
    low=max(0,min(1,(t-92)/12));low=low*low*(3-2*low)
    yaw=-62-8*k;P=dict(pelvis=V((push*.6+j*.3,0,.684-.012*k-.35*abs(j))),hipR=(yaw,0,0),chestR=(yaw-6*k,1+1.5*k+50*j*.2,0),headR=(-58-6*k,1+2*k+40*j*.3,0));f=rot(yaw)
    for q,x in(('.L',1),('.R',-1)):P['hand'+q],P['handD'+q]=hang(h,P,x,3,15,.13);P['pole'+q]=f@V((x*.3,1,-.3));P['foot'+q]=(f@V((x*.115,.06*x,0))+V((0,0,.090)),yaw+x*12,0,0)
    q='.R';a,dn=P['hand'+q],P['handD'+q];tgt=PALM+V((.030+push+j,0,-.095))*1.0;kk=k*(1-low);mid=V((-.16,-.12,.10))*math.sin(math.pi*kk)
    P['hand'+q]=a.lerp(tgt,kk)+mid*.6;P['handD'+q]=dn.lerp(V((-.10,0,1)),kk).normalized() if kk<1 else V((-.10,0,1)).normalized();P['pole'+q]=(f@V((-.5,.6,-1)));bk=(rot(yaw-6*k)@V((-1,0,0))).lerp(V((1,.10,0)),kk).normalized();P['handN'+q]=bk
    h.gest('relax','open' if kk>.35 else 'relax');bl=t in(70,71);h.set('focused' if t<HIT or t>HIT+40 else 'angry');h.solve(P)
    w=V((2.6,.5,.35))*math.exp(-hit/16) if t>=HIT else V((0,0,0));w+=V((.75,.25,-.35))
    scarf(h,sc,t/FPS,w)
def world(t):
    hitd=t-HIT;s_=max(0,(HIT-t))/33;fist=-(4.2*(s_**1.0)**1.0*(1-(1-s_)**6*0)) if t<HIT else 0;x=max(0,HIT-t)/33;fist=-4.4*(1-(1-x)**2.6) if t<HIT else 0
    base=CON+AD*fist
    for o,l,c in arm:
        gone=t>=HIT+(1+c if c else 2);o.hide_render=gone;o.matrix_world=Matrix.Translation(base+AX@l)@AX.to_4x4()
    for o,l in body:o.location=l+V((fist*.38+1.0,0,fist*-.04))
    for o,p,s,v,t0,ax,w in rk:
        q=(t-t0)/FPS;o.hide_render=q<0
        if q<0:continue
        fz=s*.62;z0=p.z;disc_=v.z**2+2*9.8*(z0-fz);tl=(v.z+math.sqrt(max(0,disc_)))/9.8
        if q<tl:c=p+v*q;c.z=z0+v.z*q-4.9*q*q;ang=w*q
        else:
            u=q-tl;vz=1.5*min(1,s*4);hop=max(0,vz*u-4.9*u*u);sl=.22*(1-math.exp(-u*5));c=p+v*tl;c+=V((v.x,v.y,0))*sl;c.z=fz+hop;ang=w*tl+w*.10*(1-math.exp(-u*6))
        o.matrix_world=Matrix.Translation(c)@Matrix.Rotation(ang,4,ax)
    for o,c,a,ring,tilt,lift,tw,up in slabs:
        q=(t-(HIT+1+ring*1.6))/FPS;o.hide_render=q<0
        if q<0:continue
        k=1-math.exp(-q*14);fly=max(0,up*3.2*q-4.9*q*q);osc=1+.5*math.exp(-q*7)*math.cos(q*22);d=V((math.cos(a),math.sin(a),0));axd=V((-math.sin(a),math.cos(a),0))
        th=.10+.05*ring;half=.25+.08*ring;tl=rad(tilt)*k*osc;o.matrix_world=Matrix.Translation(c+d*.10*k+V((0,0,.03+fly+half*math.sin(abs(tl))*.75+lift*.25)))@Matrix.Rotation(tl+fly*1.6,4,-axd)@Matrix.Rotation(rad(tw)*k,4,'Z')
    for o in(hole,dsc,*cr):o.hide_render=t<HIT+1
    k=max(.01,min(1,(t-HIT)/5));
    for o in cr:c=V((0,0,0));o.scale=(.45+.55*k,)*2+(1,)
    for o,p,d,dist,s,t0,life,up,R_,md in pf:
        q=t-t0;o.hide_render=q<0 or q>life
        if o.hide_render:continue
        g=1-math.exp(-q/3.6);sz=s*(.35+.75*g+.004*q)*(1 if q<life*.55 else max(0,1-(q-life*.55)/(life*.45))**.7);c=p+d*dist*(g+.004*q)+V((0,0,up*q/FPS));c.z=max(c.z,sz*.35)
        if sz<.012:o.hide_render=True;continue
        # keep the hero clear: anything drifting in front of him is pushed behind
        if c.x>-.75-sz*.3 and c.y<.45+sz:c.y=.45+sz
        o.matrix_world=Matrix.Translation(c)@R_@Matrix.Rotation(q*.012,4,'Z')@Matrix.Scale(sz,4);md.thickness=LN*.85*LS/sz
    for o,p,v,t0,life,w in sk:
        q=t-t0;o.hide_render=q<0 or q>life
        if o.hide_render:continue
        e=(1-math.exp(-q/4))*4/FPS;c=p+v*e*2.0;L_=v.length*.075*math.exp(-q/5)+.03;d=v.normalized();u=d.cross(V((0,1,0))).normalized();n_=d.cross(u);M=Matrix((d,u,n_)).transposed().to_4x4();ww=w*(1-q/life)**.6;o.matrix_world=Matrix.Translation(c)@M@Matrix.Diagonal((L_,ww*2,ww*2,1))
    for o,p,v,t0,w,a in fk:
        q=(t-t0)/FPS;o.hide_render=q<0
        if q<0:continue
        c=p+v*q*(1-.25*min(1,q));c.z=max(.012,p.z+v.z*q-2.6*q*q);w_=w if c.z>.013 else 0;o.matrix_world=Matrix.Translation(c)@Matrix.Rotation(a+w_*q,4,'Y')@Matrix.Rotation(a*2+w_*q*.7,4,'X')
LS=1
def width(f):   # ink width is set per shot, so lines are equally sharp in wide and close views
    global LS;LS=f
    h.lines(f)
    for o in C.objects:
        if 'line' in o.modifiers and o.name[:4]!='puff' and o.name[:4]!='Hero':
            m=o.modifiers['line'];o['t']=o.get('t',m.thickness);m.thickness=o['t']*f
def camera(t):
    if t<HIT-8:x=t/26;look(V((-3.6+.35*x,-15,1.0)),V((-3.6+.35*x,0,1.0)),36*15/17.4);cam.data.shift_y=.175;return 2.2
    cam.data.shift_y=0;hit=t-HIT;sh=.085*math.exp(-hit/6) if hit>=0 else 0;n=lambda p:sh*(math.sin(t*2.9+p)+.6*math.sin(t*5.1+p*2))
    x=max(0,min(1,(t-38)/70));look(V((-1.05+.10*x+n(0),-7.2+.35*x,.98+n(2))),V((-1.05+.10*x+n(0),0,1.22+n(2)*1.3)),36*7.2/5.0,n(4)*4);return 1.0
if __name__=='__main__':
    lastw=None
    for t in frames:
        w=camera(HIT if t in BWF else t-1 if t>=BWF[-1] else t)
        if w!=lastw:width(w/(lastw or 1)*(lastw or 1));lastw=w
        on=t in BWF;tw=HIT if on else t-1 if t>=BWF[-1] else t
        world(tw);pose(tw);bw(on)
        for o,*_ in arm:
            if on:o.hide_render=False
        for o,*_ in(*rk,*slabs,*pf):
            if on:o.hide_render=True
        for o in(hole,dsc,*cr):
            if on:o.hide_render=True
        if on:
            for i,(o,p,v,t0,life,w_) in enumerate(sk):
                o.hide_render=i%3>0
                if i%3:continue
                d=V((v.x,v.y-.4*v.length,v.z)).normalized();u=d.cross(V((.1,1,.2))).normalized();n_=d.cross(u);L_=(.35+.65*((i*37%64)/64))*(1.0+.25*(t-34));o.matrix_world=Matrix.Translation(PALM+d*(L_*.9+.10+.1*(t-34)))@Matrix((d,u,n_)).transposed().to_4x4()@Matrix.Diagonal((L_,.09,.09,1))
        S.render.filepath=f'{out}/{t:04d}.png';bpy.ops.render.render(write_still=True)
        if t in(20,33):print('REACH',t,{k:round(v,2) for k,v in h.reach.items()})
