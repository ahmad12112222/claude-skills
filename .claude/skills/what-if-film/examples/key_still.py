"""Finished key stills. args: W H SPP [] OUT THREADS SHOT(gate|face|hall). Writes OUT/SHOT.npz for key_paint.py."""
import os,sys
SHOT=sys.argv[7];os.environ['TOON_SUN']={'gate':'(-.86,.10,.42)','face':'(-.80,-.28,.50)','hall':'(-.55,.62,.62)'}[SHOT]
from hero_v4 import *
from cast_two import Side2,stance,CAST
import numpy as np
from PIL import Image
R_=random.Random(5);NS=[]
def bg(o):o.visible_shadow=False;NS.append(o);return o
def box(n,a,b,m,line=0):
    (x0,y0,z0),(x1,y1,z1)=a,b;v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)];return obj(n,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,line,False)
def rock(p,s,m,line=.012,seed=0):   # chipped stone, flat faces
    r=random.Random(seed);n=11;v,f=sph(1,8,5);v=[tuple(V(q)*r.uniform(.72,1.12)) for q in v];v=[(p[0]+x*s*r.uniform(.95,1.05),p[1]+y*s*.8,p[2]+z*s*.75) for x,y,z in v];return obj('rock',v,f,m,line,False)
def plane(n,x0,x1,y0,y1,z,m):return obj(n,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,0,False)
hf=[]
if SHOT=='gate':
    bg(grad('sky',[(0,'FFA050'),(.12,'F4784C'),(.24,'B8406E'),(.38,'5A2F82'),(.60,'221C56'),(1,'1A1644')],120,90,-8));S0=bg(disc(9,88,3,25,'FFE7A6'));bg(disc(11.2,88.5,3,25,'FFB45E',.55))
    for lay,(y,c,h0,h1,n) in enumerate(((80,'8E3A72',4,13,30),(64,'5E2C6C',5,17,22),(48,'37235A',3,12,18))):
        m=flat('c%d'%lay,c)
        for i in range(n):
            x=-60+120*i/n+R_.uniform(-1,1);w=R_.uniform(1.2,3.2);h_=R_.uniform(h0,h1)*(1-.5*math.exp(-((x-3*y/88)/13)**2));bg(box('b',(x-w,y,-2),(x+w,y+2,h_),m))
            R_.random()<.4 and bg(box('t',(x-.12,y,h_),(x+.12,y+1,h_+R_.uniform(1,4)),m))
        if lay>0:
            wm=flat('w%d'%lay,['','D8604E','FF9A4E'][lay])
            for _ in range(26):x=R_.uniform(-36,36);z=R_.uniform(.6,7);bg(box('w',(x,y-.1,z),(x+.22,y-.05,z+.4),wm))
    gm=mat('gr','B4566A','35245A',None);plane('g',-70,70,-12,80,0,gm)
    dk=flat('crk','241A42')
    for i in range(26):   # cracks running to the horizon
        x=R_.uniform(-12,12);y=R_.uniform(-3,22);p=[V((x,y,.006))]
        for _ in range(6):p.append(p[-1]+V((R_.uniform(-.8,.8),R_.uniform(.2,1.3),0)))
        v=[];[v.extend([(q.x-.035*math.sin(math.pi*k/6)-.004,q.y,.006),(q.x+.035*math.sin(math.pi*k/6)+.004,q.y,.006)]) for k,q in enumerate(p)];obj('cr',v,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(6)],dk,0,False)
    rm=mat('rk','D07A70','3C2A62',None)
    for i in range(70):
        x=R_.uniform(-14,14);y=R_.uniform(-2,34);
        if abs(x-1.0)<1.3 and y<2:continue
        rock((x,y,.05),R_.uniform(.06,.34)*(1 if y<8 else 2.2),rm,.012,i)
    for i,(x,y,z,s) in enumerate(((-1.7,-1.5,2.0,.16),(2.7,-.6,2.3,.13),(-2.9,1.2,2.9,.22),(3.4,2.4,3.3,.26),(.0,3,3.7,.2),(-.9,-1.9,.75,.08),(2.2,-1.8,.55,.10),(-3.7,.6,1.3,.15))):rock((x,y,z),s,rm,.012,90+i)
    fg=flat('fg','1C1438');[rock(p,s,fg,0,130+i) for i,(p,s) in enumerate((((-1.45,-4.6,.42),.52),((1.55,-4.75,.30),.42),((1.30,-4.9,1.98),.13),((-.6,-5.0,.33),.12)))]
    G=Side2('G','UNIT7');P=stance(G,'UNIT7',14);P['hand.R']=V((-.44,-.42,.93));P['handD.R']=V((-.1,-.75,-.45)).normalized();P['pole.R']=V((-1,.4,.2));P['chestR']=(20,16,6);P['headR']=(26,24,0)
    G.W=Matrix.Translation(V((-4.5,9.5,0)))@Matrix.Diagonal((4.3,4.3,4.3,1));G.solve(P);G.lines(.85);[setattr(p[3],'hide_render',True) for p in G.parts if p[3]]
    h,sc=mk('H','flick','wander');setp(h,sc,'stance',-34,(2.4,.4,.25),1.0,px=1.25);h.set('determined');look(V((.10,-6.6,.55)),V((.0,0,1.62)),36*6.6/6.1);near=6.6;H_LOOK=h
if SHOT=='face':
    bg(plane('g',-30,30,-6,60,0,mat('gr','1F6A72','12324E',None)));bg(obj('sky',[(-60,52,-2),(60,52,-2),(60,52,40),(-60,52,40)],[(0,1,2,3)],flat('sk','164A60')))
    cm=mat('cm','2E8A8A','163E5C',None);gl=flat('gl','8FF0D8')
    for i in range(7):
        for x in(-1,1):y=4+i*5.5;box('col',(x*3.6-.55,y,0),(x*3.6+.55,y+1.1,14),cm,0);bg(box('gl',(x*3.0-.05-.0,y-.06,.6),(x*3.0+.05,y-.02,9),gl))
    bg(obj('door',[(-1.5,50,0),(1.5,50,0),(1.5,50,9),(0,50,11),(-1.5,50,9)],[(0,1,2,3,4)],flat('dr','D8FFF0')))
    h,sc=mk('H','flick','wander');setp(h,sc,'stand',26,lw=.62,px=.36);h.set('determined',lid=.72);c=h.headc.copy()
    import cast_two;cast_two.PZ['SILAS']='calm';a=Side2('S','SILAS');P=stance(a,'SILAS',196);a.W=Matrix.Translation(V((-.50,-1.28,-.60)))@Matrix.Diagonal((1.46,1.46,1.46,1));a.solve(P);a.lines(.7);b=Side2('B','PIP');P=stance(b,'PIP',30);b.W=Matrix.Translation(V((1.24,2.0,.10)))@Matrix.Diagonal((.72,.72,.72,1));b.solve(P);b.lines(1)
    for q in(a,b):[setattr(p[3],'hide_render',True) for p in q.parts if p[3]]
    look(c+V((-.42,-3.0,.02)),c+V((-.30,0,-.10)),36*3.0/1.95);near=3.0
if SHOT=='hall':
    fl=mat('gr','4A4C9A','221E54',None);plane('g',-40,40,-14,60,0,fl);tl=flat('tl','2C2A6A');pa=mat('pa','F0A25A','8A4A6A',None)
    for i in range(20):plane('l',-14,14,-10+i*2.6,-9.94+i*2.6,.004,tl)
    for i in range(-5,6):plane('l',i*2.4-.03,i*2.4+.03,-12,44,.004,tl)
    plane('path',-1.15,1.15,-12,31,.008,pa);bg(obj('back',[(-40,44,-2),(40,44,-2),(40,44,40),(-40,44,40)],[(0,1,2,3)],flat('bk','2A2566')))
    cm=mat('cm','6C62C0','2B2464',None);tr=mat('ct','F0A25A','7A3A6A',None)
    for i in range(6):
        for x in(-1,1):
            y=3+i*6.4;v,f=limb(16,.95,.95,1,20,3);v=[(a+x*8.2,b_+y,c_) for a,c_,b_ in v];obj('col',v,[q[::-1] for q in f],cm,.03);box('base',(x*8.2-1.3,y-1.3,0),(x*8.2+1.3,y+1.3,.7),cm,.03);box('band',(x*8.2-1.06,y-1.06,3.2),(x*8.2+1.06,y+1.06,3.5),tr,.03)
    v=[(7.6*math.cos(rad(a)),43,9.5+7.6*math.sin(rad(a))) for a in range(0,360,4)];bg(obj('win',v,[tuple(range(len(v)))],flat('wn','FFC27A')))
    for k in range(6):a=rad(30*k);d=V((math.cos(a),0,math.sin(a)));n=V((-d.z,0,d.x))*.16;o=V((0,42.8,9.5));bg(obj('bar',[tuple(o+d*7.8+n),tuple(o-d*7.8+n),tuple(o-d*7.8-n),tuple(o+d*7.8-n)],[(0,1,2,3)],flat('br','2A2566')))
    for i in range(6):box('st',(-4.2+.3*i,31+i*.7,0),(4.2-.3*i,40,.35*(i+1)),cm,.03)
    who=['HARJ','ROSA','BRAM','ORU','VERA','GRAN','MEI','OMAR','ZURI','PIP','JONAH','AMIRA','LARS','KENJI'];CR=[]
    for i,w in enumerate(who):
        x=(-1)**i;q=i//2;g_=Side2('C%d'%i,w);yw=-90*x*1.0+(-18*x);P=stance(g_,w,-yw if 0 else (72 if x<0 else -72));k=CAST[w]['k'];g_.W=Matrix.Translation(V((x*(2.9+.5*(q%2)),.2+q*2.7,0)))@Matrix.Diagonal((k,k,k,1));g_.solve(P);g_.lines(1.1);[setattr(p[3],'hide_render',True) for p in g_.parts if p[3]]
    z=Side2('Z','SILAS');P=stance(z,'SILAS',4);z.W=Matrix.Translation(V((0,34.6,2.1)))@Matrix.Diagonal((2.7,2.7,2.7,1));z.solve(P);z.lines(1.6);[setattr(p[3],'hide_render',True) for p in z.parts if p[3]]
    h,sc=mk('H','flick','wander');setp(h,sc,'stand',184,(1.5,-.5,.0),1.1);h.set('calm');look(V((1.55,-7.2,2.3)),V((-.25,10,.85)),28.5);near=7.4
VL=S.view_layers[0]
def nodes(n,f):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(f(t),o.inputs[0]);return m
def cl(t):a=t.nodes.new('ShaderNodeBsdfDiffuse');a.inputs[0].default_value=(1,1,1,1);return a.outputs[0]
def dp(t):
    a=t.nodes.new('ShaderNodeCameraData');b=t.nodes.new('ShaderNodeMath');b.operation='DIVIDE';b.inputs[1].default_value=100;e=t.nodes.new('ShaderNodeEmission');t.links.new(a.outputs[1],b.inputs[0]);t.links.new(b.outputs[0],e.inputs[0]);return e.outputs[0]
clay,dep=nodes('clay',cl),nodes('dep',dp);S.world=bpy.data.worlds.new('w');S.world.color=(0,0,0);LS=[]
def sun(d,col,sh):l=bpy.data.lights.new('s','SUN');l.energy=math.pi;l.angle=0;l.color=col;l.use_shadow=sh;o=bpy.data.objects.new('s',l);C.objects.link(o);o.rotation_euler=(-V(d)).to_track_quat('-Z','Y').to_euler();LS.append(o)
sun(SUN,(1,0,0),True);sun(SUN,(0,1,0),False);sun(V({'gate':(.45,.85,.25),'face':(.75,.62,.25),'hall':(.5,.8,.4)}[SHOT]).normalized(),(0,0,1),False)
def ren(t):S.render.filepath=f'{out}/{SHOT}_{t}.png';bpy.ops.render.render(write_still=True);return np.asarray(Image.open(S.render.filepath)).astype(np.float32)
S.render.image_settings.color_mode='RGB';F_=ren('flat')/255
S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';mine={p[0].name for p in h.parts}|{o[0].name for o in sc or []};off=[o for o in C.objects if o.type=='MESH' and not o.hide_render and o.name not in mine];[setattr(o,'hide_render',True) for o in off];A=ren('mask')[...,3]/255;[setattr(o,'hide_render',False) for o in off];S.render.film_transparent=False;S.render.image_settings.color_mode='RGB'
mods=[m for o in C.objects for m in o.modifiers if m.name=='line'];[setattr(m,'show_render',False) for m in mods];S.view_settings.view_transform='Raw';VL.material_override=clay;pp=[]
for i in range(3):[setattr(o,'hide_render',i!=j) for j,o in enumerate(LS)];pp.append(ren(f'l{i}')[...,i]/255)
S.cycles.samples=4;VL.material_override=dep;S.render.image_settings.color_depth='16';S.render.image_settings.color_mode='BW';z=ren('z');z=z/65535*100
from bpy_extras.object_utils import world_to_camera_view as w2c
hc=w2c(S,S.camera,h.headc);e=w2c(S,S.camera,h.headc+V((0,0,R)))
np.savez_compressed(f'{out}/{SHOT}.npz',flat=F_,a=A,lm=np.stack(pp,-1),z=z if z.ndim==2 else z[...,0],near=near,head=[hc.x,hc.y,e.y-hc.y])
