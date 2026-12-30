"""Inky vs Unit 7: an intro in the style of a cold open. Renders raw passes per frame; intro_mix.py paints them.
args: W H SPP FRAMES OUT THREADS"""
import os,sys
os.environ['TOON_SUN']='(-.62,-.58,.53)'
from hero_v4 import *
from cast_two import Side2,CAST
import numpy as np
from PIL import Image
from bpy_extras.object_utils import world_to_camera_view as w2c
R_=random.Random(5)
from intro_timing import *
CUT=(D2,S2,S4,S5,S6,S7,S8,END)
# ---------------------------------------------------------------- the city and the roof
OLDCITY=bool(os.environ.get('OLDCITY'));import buildings
BK=buildings.City(out,os.environ.get('CITYTIME','night'))
CITY=bpy.data.objects.new('city',None);C.objects.link(CITY);FAR=[];SP0=V((150,108,70));DD=V((-.70,-.42,-.58)).normalized();SPD=1.6;D2D=V((-.66,-.60,-.45)).normalized()
def far(o):o.visible_shadow=False;o.parent=CITY;FAR.append(o.name);return o
def box(n,a,b,m,line=0):
    (x0,y0,z0),(x1,y1,z1)=a,b;v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)];return obj(n,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,line,False)
def windows():   # one picture of lit and dark windows, repeated over every tower
    f=f'{out}/win_{os.getpid()}.png';n=48;im=Image.new('RGB',(n*12,n*16),(30,40,72));r=random.Random(3);px=im.load()
    for i in range(n):
        for j in range(n):
            q=r.random();c=(38,52,88) if q<.50 else (58,84,118) if q<.66 else (255,206,128) if q<.86 else (255,166,92) if q<.93 else (150,226,226)
            for x in range(3,10):
                for y in range(4,13):px[i*12+x,j*16+y]=c
    im.save(f);return bpy.data.images.load(f)
IMG=windows()
def tower(k,tint):
    m=bpy.data.materials.new('tw%d'%k);m.use_nodes=True;t=m.node_tree;n=t.nodes;n.clear();L=t.links.new
    g=n.new('ShaderNodeNewGeometry');s=n.new('ShaderNodeSeparateXYZ');tc=n.new('ShaderNodeTexCoord');tc.object=CITY;L(tc.outputs['Object'],s.inputs[0]);ns=n.new('ShaderNodeSeparateXYZ');L(g.outputs['Normal'],ns.inputs[0])
    a=n.new('ShaderNodeMath');a.operation='ADD';L(s.outputs[0],a.inputs[0]);L(s.outputs[1],a.inputs[1]);c=n.new('ShaderNodeCombineXYZ')
    for i,(src,q) in enumerate(((a.outputs[0],1/(48*2.1)),(s.outputs[2],1/(48*3.0)))):
        x=n.new('ShaderNodeMath');x.operation='MULTIPLY_ADD';L(src,x.inputs[0]);x.inputs[1].default_value=q;x.inputs[2].default_value=.137*k*(i+1);L(x.outputs[0],c.inputs[i])
    im=n.new('ShaderNodeTexImage');im.image=IMG;im.interpolation='Closest';L(c.outputs[0],im.inputs[0])
    def mix(f,a_,b_,mode='MIX'):
        x=n.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type=mode;x.inputs[0].default_value=1
        if not isinstance(f,float):L(f,x.inputs[0])
        for i,v in((6,a_),(7,b_)):
            if isinstance(v,list):x.inputs[i].default_value=v
            else:L(v,x.inputs[i])
        return x.outputs[2]
    top=n.new('ShaderNodeMath');top.operation='GREATER_THAN';L(ns.outputs[2],top.inputs[0]);top.inputs[1].default_value=.5
    e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial');L(mix(top.outputs[0],mix(1.,im.outputs[0],lin(tint),'MULTIPLY'),lin('2C3A5C')),e.inputs[0]);L(e.outputs[0],o.inputs[0]);return m
TW=[tower(i,c) for i,c in enumerate(('FFFFFF','D8E4FF','F4DCEC','CFEFF4'))];LED=flat('led','39536F')
cam.data.clip_end=3000
_g=grad('sky',[(0,'33506C'),(.44,'44707F'),(.50,'3F6A7E'),(.56,'2C5270'),(.70,'1F3A5E'),(1,'141F44')],10,0,0);_m=_g.data.materials[0];bpy.data.objects.remove(_g);_v,_f=sph(1100,64,40);far(obj('sky',_v,_f,_m))
GZ=-95;gm=flat('street','222A48');far(obj('street',[(-500,-420,GZ),(500,-420,GZ),(500,420,GZ),(-500,420,GZ)],[(0,1,2,3)],gm))
lampA,lampB=flat('la','FFB066'),flat('lb','FF8E4E')
for i in range(-14,15):   # streets glowing between the blocks
    far(box('st',(i*34-1.6,-400,GZ+.1),(i*34+1.6,400,GZ+.4),lampA if i%2 else lampB));far(box('st',(-480,i*34-1.6,GZ+.1),(480,i*34+1.6,GZ+.4),lampB if i%2 else lampA))
for i in range(-13,14):
    for j in range(-11,12):
        x,y=i*34+17,j*34+17
        if -30<x<62 and -45<y<62:continue
        d=math.hypot(x,y);w,q=R_.uniform(9,13.5),R_.uniform(9,13.5);h_=R_.uniform(-62,-8)+(R_.random()<.22)*R_.uniform(12,52)
        if y<0 and abs(x)<130:h_=min(h_,-22)
        u_=max(0,min(141,(V((x,y,0))-V((SP0.x,SP0.y,0))).dot(DD)/(1-DD.z**2)));c_=SP0+DD*u_
        if math.hypot(x-c_.x,y-c_.y)<30:h_=min(h_,c_.z-R_.uniform(20,34))
        if not OLDCITY:
            if y>62 and not(math.hypot(x-c_.x,y-c_.y)<34) and R_.random()<.55:h_=max(h_,R_.uniform(-34,34))
            BK.tower(x,y,w,q,GZ,h_);continue
        far(box('tw',(x-w,y-q,GZ),(x+w,y+q,h_),R_.choice(TW)));far(box('lip',(x-w-.4,y-q-.4,h_),(x+w+.4,y+q+.4,h_+1.0),LED))
        if R_.random()<.5:far(box('hut',(x-3,y-3,h_),(x+4,y+2,h_+R_.uniform(3,7)),LED))
        if R_.random()<.14:far(box('neon',(x-w*.7,y-q-.7,h_-8),(x+w*.7,y-q-.5,h_-3.5),flat('n',R_.choice(('42D8CF','FF7A5C','F2C45C')))))
# clouds: heaps of balls lit orange from the streets underneath
import smash_parts as SP
CL=SP.tone('cloud',('33506C','47687F'),(.10,),(-.5,-.4,.75),'F0926A',(.35,-.2,-1),.42)
for i in range(16):
    cx=-330+i*44+R_.uniform(-14,14);cz=R_.uniform(28,120);cy=R_.uniform(330,400)
    for _ in range(15):
        s_=R_.uniform(5,13);v,f=sph(1,24,14,(cx+R_.gauss(0,15),cy,cz+abs(R_.gauss(0,5))),(s_*1.15,s_*.5,s_*.85));far(obj('cl',v,f,CL))
ROOF=mat('roof','5C6486','343A60',None);RL=flat('rl','2E3354');box('roof',(-3.4,-26,-1.2),(46,34,0),ROOF);TRIM=mat('trim','8A90B0','4A4E78',None)
far(box('wall',(-3.0,-25.6,GZ),(45,33.6,-1.2),TW[1]))
for x in range(-1,46,3):obj('j',[(x-.018,-26,.004),(x+.018,-26,.004),(x+.018,34,.004),(x-.018,34,.004)],[(0,1,2,3)],RL)
for y in range(-24,34,3):obj('j',[(-3.0,y-.018,.004),(46,y-.018,.004),(46,y+.018,.004),(-3.0,y+.018,.004)],[(0,1,2,3)],RL)
box('ledge',(-3.5,-26,0),(-2.95,34,.34),TRIM,.02);box('ledge',(-3.4,33.4,0),(46,34,.6),TRIM,.02)
box('vent',(7,9,0),(10.2,12,1.7),TRIM,.03);box('vent2',(7.3,8.9,.4),(9.9,9.0,1.35),RL);box('hut',(15,14,0),(23,21,4.2),mat('hut','6A7098','3C4068',None),.04);box('hutr',(14.6,13.6,4.2),(23.4,21.4,4.6),TRIM,.03);box('door',(16.4,13.9,0),(18,13.98,2.5),flat('dr','FFC47A'));box('pipe',(1,13.4,.3),(7,13.7,.6),TRIM,.02)
for x,y in((3.0,17),(12,24)):
    box('mast',(x-.06,y-.06,0),(x+.06,y+.06,6.5),TRIM,.02);box('arm',(x-.9,y-.04,5.2),(x+.9,y+.04,5.3),TRIM,.02)
def merge(names,nm):   # one big mesh instead of two thousand small ones
    v=[];f=[];mi=[];ms=[];ix={}
    for n in names:
        o=bpy.data.objects[n];b=len(v);m=o.data.materials[0];k=ix.setdefault(m.name,len(ms));k==len(ms) and ms.append(m);v+=[tuple(q.co) for q in o.data.vertices];f+=[tuple(b+i for i in p.vertices) for p in o.data.polygons];mi+=[k]*len(o.data.polygons)
    me=bpy.data.meshes.new(nm);me.from_pydata(v,[],f);[me.materials.append(m) for m in ms];me.polygons.foreach_set('material_index',mi);me.polygons.foreach_set('use_smooth',[len(p.vertices)==4 and ms[p.material_index].name.startswith(('cloud',)) for p in me.polygons]);[bpy.data.objects.remove(bpy.data.objects[n]) for n in names];q=bpy.data.objects.new(nm,me);C.objects.link(q);return q
_n=list(FAR);FAR.clear();far(merge([n for n in _n],'CITYM'))
if not OLDCITY:far(BK.done('CITYB',INK))
ROOFO=[o for o in C.objects if o.type=='MESH' and o.name not in FAR and not o.name.startswith(('te','puffb'))];ROOFO=[o for o in ROOFO if not o.hide_render]
# ---------------------------------------------------------------- Inky and Hammer
CAST['HAMMER']=dict(CAST['UNIT7'],k=1.46,g=1.24,hs=1.02,hc=('F4B73A','9A4C46'),coat=('F4B73A','9A4C46'),shoe=('F4B73A','9A4C46'),trim=('3B3950','1D1B2E'),pant=('3B3950','1D1B2E'),sole=('3B3950','1D1B2E'),tint='9A6A7A')
def hammer(name):   # demolition robot made for this scene: one huge fist, chimneys, warning stripes, a crane-hook crest
    e=Side2(name,'HAMMER');dk=e.M['pant'];ye=e.M['coat'];L=LN*.85;st=mat(name+'steel','B9BCD0','62628C',None);bk=flat(name+'bk','1D1B2E')
    lo=lambda rows,m,b,c=(0,0,0),n=28,ln=L*1.3:e.add(b,([(c[0]+rr*math.cos(math.tau*j/n),c[1]+y,c[2]+rr*math.sin(math.tau*j/n)) for y,rr in rows for j in range(n)],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rows)-1) for j in range(n)]),m,line=ln)
    lo([(.00,.05),(.015,.118),(.05,.128),(.15,.128),(.185,.118),(.205,.06)],ye,'fore.R')          # the gauntlet
    for y in(.055,.135):lo([(y,.127),(y,.136),(y+.022,.136),(y+.022,.127)],dk,'fore.R',ln=L*.7)
    for k in range(3):
        a=math.tau*k/3+.5;lo([(.02,.0),(.02,.020),(.165,.020),(.175,.012),(.175,0)],st,'fore.R',(.142*math.cos(a),0,.142*math.sin(a)),12,L*.8)
    for x in(-1,1):   # chimneys on the back
        lo([(.10,.0),(.10,.045),(.40,.045),(.40,.056),(.45,.056),(.45,.036),(.42,.0)],dk,'chest',(x*.135,0,-.205),20);lo([(.32,.0465),(.35,.0465)],ye,'chest',(x*.135,0,-.205),20,0)
    for q in('.L','.R'):lo([(-.005,.0),(-.005,.125),(.05,.128),(.075,.105),(.09,.05)],ye,'arm'+q,ln=L*1.4);lo([(.030,.1285),(.048,.1290)],bk,'arm'+q,ln=0)
    return e
h,sc=mk('Inky','inkarch','wander')
import cast as _c1,cast_two as _c2
_tx=[(m,m.texture) for m in(_c1,_c2) if hasattr(m,'texture')]
for m,_ in _tx:m.texture=lambda q,*a,**k:q      # smooth painted metal, no grain or dirt
en=hammer('Bot')
for m,f in _tx:m.texture=f
[setattr(o,'hide_render',True) for o in C.objects if o.type=='MESH' and o.material_slots and o.material_slots[0].material==SHADOW]
def group(k):return {p[0].name for p in k.parts}
for k_ in(h,en):
    for p in k_.parts:
        if p[3] and p[3].name in C.objects:C.objects.unlink(p[3])
GH=group(h)|{o[0].name for o in sc};GE=group(en)
for n in GH:bpy.data.objects[n].color=(1,0,0,1)
for n in GE:bpy.data.objects[n].color=(.5,0,0,1)
for o in C.objects:
    if o.name not in GH|GE:o.color=(0,0,0,1)
# the one hair: find the stem, the heavy drop and its shine, and let them swing
hair=[]
for p in h.parts:
    if p[1]!='head' or p[4]:continue
    vs=[p[2]@v.co for v in p[0].data.vertices];mx=max(v.y for v in vs)-O.y;c=sum(vs,V())/len(vs)
    if (mx>R*1.12 and c.y-O.y>R*.6) or (c-O).length>R*1.15:hair.append([p,p[2].copy(),c])
print('HAIR',len(hair),[tuple(round(x,3) for x in q[2]) for q in hair])
ROOTP=O+R*V((0,.95,-.10));TIP=O+R*V((-.80,1.20,.62));stem_=max(hair,key=lambda q:max(v.co.y for v in q[0][0].data.vertices))
HY=0
def swing(a,b):   # a = whole hair, b = drop on its tip (degrees, sideways / forwards)
    X=Matrix.Translation(ROOTP);J=X@Matrix.Rotation(rad(a[0]),4,'Z')@Matrix.Rotation(rad(a[1]),4,'X')@Matrix.Rotation(rad(HY),4,'Y')@Matrix.Diagonal((1.42,.86,1.42,1))@X.inverted();tp=J@TIP
    M2=Matrix.Translation(tp)@Matrix.Rotation(rad(b[0]),4,'Z')@Matrix.Rotation(rad(b[1]),4,'X')@Matrix.Scale(1.22,4)@Matrix.Translation(-TIP)
    for q in hair:q[0][2]=(J if q is stem_ else M2)@q[1]
eyes=[m for m in bpy.data.materials if m.name.startswith('Boteye')];print('EYE',[m.name for m in eyes])
FD=(TARGET:=V((-.165,-.02,.90)))
def enemy_fly(p,d,roll=0,wob=0):   # body stretched out behind the fist; p = where the fist is
    P=dict(pelvis=V((0,0,.684)),hipR=(0,-4+wob,0),chestR=(8,-4-wob,0),headR=(4,-34,0));P['hand.R']=V((-.13,-.12,1.50));P['handD.R']=V((.05,-.05,1)).normalized();P['handN.R']=V((0,-1,0));P['pole.R']=V((-1,.3,0));P['hand.L']=V((.30,.10,.70));P['handD.L']=V((.1,.1,-1)).normalized();P['pole.L']=V((.8,.6,0))
    P['foot.L']=(V((.10,.10,.13)),0,62,0);P['foot.R']=(V((-.09,-.06,.30)),0,58,0);en.gest('fist','fist')
    d=d.normalized();y=V((0,0,1))-d*d.z;y=(Matrix.Rotation(rad(roll),3,d)@y.normalized());x=y.cross(d);Rm=Matrix((x,y,d)).transposed();k=en.k;F_=V((-.128,-.125,1.60))
    en.W=Matrix.Translation(p-Rm@(F_*k))@Rm.to_4x4()@Matrix.Diagonal((k,k,k,1));en.solve(P);return Rm
def enemy_punch(k_=0,lift=0,px=-1.02,sh=0):   # planted in front of Inky, fist still in his stomach
    yaw=88;f=rot(yaw);B=lambda x,y,z:f@V((x,y,z));P=dict(pelvis=B(0,-.05,.60),hipR=(yaw-18,6,0),chestR=(yaw+20,20,0),headR=(yaw,8+k_*10,0))
    W0=V((px,.02,0));tgt=(TARGET+V((sh,0,0))-W0)/en.k;P['hand.R']=tgt-V((.085,0,-.01));P['handD.R']=V((1,0,-.06)).normalized();P['handN.R']=V((0,0,1));P['pole.R']=B(-1,.2,.1);P['hand.L']=B(.26,.20,.86);P['handD.L']=B(.1,-.9,.3).normalized();P['pole.L']=B(.5,1,-.2)
    P['foot.L']=(B(.15,-.20,.09),yaw+8,0,0);P['foot.R']=(B(-.15,.34,.09),yaw-26,0,0);en.gest('fist','fist');en.place_at(W0);en.solve(P)
def enemy_look(q):   # steps back half a pace, lifts the ruined fist and looks at it
    yaw=26;f=rot(yaw);B=lambda x,y,z:f@V((x,y,z));e=lambda a,b:(lambda u:u*u*(3-2*u))(max(0,min(1,(q-a)/(b-a))))
    a=e(-6,8);b=e(26,34);P=dict(pelvis=V((0,0,.676)),hipR=(yaw,0,0),chestR=(yaw-6*a,3,0),headR=(yaw-16*a+20*b,22*a-18*b,-5*a+9*b))
    P['hand.R']=B(-.25,-.12,.72).lerp(B(-.15,-.30,1.02+.004*math.sin(q*2.6)),a);P['handD.R']=B(0,-.3,-1).normalized().lerp(B(.18,-.25,1).normalized(),a).normalized();P['handN.R']=B(0,-1,.1);P['pole.R']=B(-.8,.5,-.5);P['hand.L'],P['handD.L']=hang(en,P,1,3,14,.30);P['pole.L']=B(.3,1,0)
    for q_,x in(('.L',1),('.R',-1)):P['foot'+q_]=(B(x*.15,0,.09),yaw+x*12,0,0)
    en.gest('fist','fist');en.place_at((-1.9,.0,0));en.solve(P)
HS=1;SW=((0,0),(0,0))
def sw(a,b):
    global SW;SW=(a,b)
def inky(t,wind,yaw=-52,hy=None,jolt=0,mood='calm'):
    P=stand(h,yaw,yaw+4 if hy is None else hy);P['pelvis']=P['pelvis']+V((jolt*.6,0,-abs(jolt)*.25));P['chestR']=(yaw,1+jolt*40,0);f=rot(yaw)
    for q,x in(('.L',1),('.R',-1)):P['hand'+q],P['handD'+q]=hang(h,P,x,2,10,.13)
    global HY;y_=rad(yaw if hy is None else hy);HY=138-math.degrees(math.atan2(-math.sin(y_),-math.cos(y_)))-14;swing(*SW);h.set(mood);h.solve(P);scarf(h,sc,t/FPS,wind);return P
def show(k,on):
    for n in(GH if k is h else GE):bpy.data.objects[n].hide_render=not on
    if on:
        for p in k.parts:
            if p[3]:p[3].hide_render=True
        k.gest(*(('relax','relax') if k is h else ('fist','fist')))
        for p in k.parts:
            if p[3]:p[3].hide_render=True
# ---------------------------------------------------------------- what breaks
r=random.Random(12);A0=-1.0,1.0
slabs=[]
for ring in range(7):
    r0,r1=.55+ring*.62,1.15+ring*.62;n=5+ring;cut=[-1.15+2.3*(k+r.uniform(-.2,.2)*(0<k<n))/n for k in range(n+1)]
    for k in range(n):
        if ring>4 and r.random()<.35:continue
        a0,a1=cut[k],cut[k+1];am=(a0+a1)/2;j=lambda:r.uniform(-.07,.07);pts=[(r0+j(),a0+.02),(r1+j(),a0+.02),(r1+j()+.07,am),(r1+j(),a1-.02),(r0+j(),a1-.02)];c=V((math.cos(am)*(r0+r1)/2,math.sin(am)*(r0+r1)/2,0))
        slabs.append((SP.slab([V((q*math.cos(a),q*math.sin(a),0))-c for q,a in pts],.12+.02*ring),c,am,ring,r.uniform(10,30)*(1.2-ring*.10),r.uniform(.03,.14),r.uniform(-12,12),r.uniform(.2,.9)*(1.1-ring*.12)))
HO=flat('hole','141A34');v=[(.38*math.cos(-1.3+2.6*i/20),.38*math.sin(-1.3+2.6*i/20),.006) for i in range(21)]+[(q*math.cos(a),q*math.sin(a),.006) for i in range(20,-1,-1) for a,q in[(-1.3+2.6*i/20,5.0+r.uniform(-.6,.5))]];hole=obj('hole',v,[(i,i+1,40-i,41-i) for i in range(20)],HO)
cr=[]
for k in range(22):
    a=k/22*math.tau+r.uniform(-.1,.1);w0=.030;fr=math.cos(a)>0;p=V((math.cos(a),math.sin(a),0))*(.40 if not fr else 4.4);pts=[p];n=7 if not fr else 10
    for q in range(n):a+=r.uniform(-.4,.4);p=p+V((math.cos(a),math.sin(a),0))*r.uniform(.12,.30)*(1.8 if fr else 1);pts.append(p)
    v=[]
    for i,p in enumerate(pts):t_=(pts[min(n,i+1)]-pts[max(0,i-1)]).normalized();n_=V((-t_.y,t_.x,0))*w0*(1-i/(n+.2))*(1.6 if fr else 1);v+=[(p.x+n_.x,p.y+n_.y,.007),(p.x-n_.x,p.y-n_.y,.007)]
    cr.append(obj('cr',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],HO))
rk=[SP.rock(r,r.choice((.05,.07,.09,.13,.18,.26)),V((r.uniform(.3,3.0),r.uniform(-1.4,1.4),.1)),V((r.uniform(1,7),r.uniform(-2.6,2.6),r.uniform(1.5,6.5)))) for _ in range(80)]
pf=[]
for i in range(520):   # the shock goes straight through him and out behind
    a=max(-.62,min(1.2,r.gauss(.12,.50)));b=abs(r.gauss(0,.22));f_=r.random()**.6;d=V((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b)*.9));pf.append(SP.puff(r,V((.45,0,.08))+d*r.uniform(.1,.5),d,1.2+7.4*f_,(.14+.42*f_)*r.uniform(.55,1.2),r.uniform(0,3.5),r.uniform(46,90)))
chips=[SP.rock(r,r.choice((.018,.028,.040,.055)),V((0,0,0)),V((r.uniform(-1.5,1.2),r.uniform(-1.6,.2),r.uniform(.3,2.6))),metal=True) for _ in range(46)]
peb=SP.rock(r,.035,V((.16,-.22,.9)),V((-.25,-.1,0)));ALL=[*rk,*chips,peb]
for o in C.objects:
    if o.name not in GH|GE:o.color=(0,0,0,1)
def debris(q,on):
    for o,c,a,ring,tilt,lift,tw,up in slabs:
        u=(q-ring*.9)/FPS;o.hide_render=not on or u<0
        if o.hide_render:continue
        k=1-math.exp(-u*13);fly=max(0,up*3.3*u-4.9*u*u);d=V((math.cos(a),math.sin(a),0));osc=1+.45*math.exp(-u*7)*math.cos(u*22);tl=rad(tilt)*k*osc
        o.matrix_world=Matrix.Translation(c+d*.16*k+V((0,0,.02+fly+.26*math.sin(tl)+lift*.3)))@Matrix.Rotation(tl+fly*1.4,4,V((math.sin(a),-math.cos(a),0)))@Matrix.Rotation(rad(tw)*k,4,'Z')
    hole.hide_render=not on
    for o in cr:o.hide_render=not on
    for g in rk:SP.fall(g,q/FPS if on else -1)
def puffs(q,ls,clear=None):
    for g in pf:SP.puffat(g,q,ls,clear)
def lines(f):
    h.lines(f*1.0);en.lines(f*1.35)
    for o in C.objects:
        if 'line' in o.modifiers and o.name not in GH|GE and not o.name.startswith('puff'):m=o.modifiers['line'];o['t']=o.get('t',m.thickness);abs(m.thickness-o['t']*f)>1e-6 and setattr(m,'thickness',o['t']*f)
sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(max(0,min(1,(x-a)/(b-a))))
def camat(p,g,w,ro=0):p,g=V(p),V(g);look(p,g,36*(g-p).length/w,ro);return w
def spring(q,A,w,k):return A*math.exp(-q/k)*math.sin(q*w)
DIR=V((.29,-.86,-.35)).normalized()
def shot(t):
    """places everything for frame t (may be fractional); returns dict for the mixer"""
    CITY.location=(0,0,0);[setattr(o,'hide_render',False) for o in ROOFO];s=dict(streak=[],ring=[],focus=0,line=1);show(en,True);show(h,True);hs=False
    for g in chips:g[0].hide_render=True
    peb[0].hide_render=True
    if t<S2:   # 1 the dive: once round it from behind, then straight into its face
        d=DD if t<D2 else D2D;p=V((0,0,0));CITY.location=-(SP0+d*(t*SPD) if t<D2 else SP0+DD*92+V((0,0,42))+d*((t-D2)*SPD));[setattr(o,'hide_render',True) for o in ROOFO];side=d.cross(V((0,0,1))).normalized();up=side.cross(d);k=en.k
        if t<D2:
            e=sm(0,44,t);enemy_fly(p,d,roll=24-30*e,wob=3*math.sin(t*.9));c=p-d*1.15*k;a=rad(-84-58*e);dist=8.4-1.6*e;cp=c+(d*math.cos(a)*-1+side*math.sin(a)*-1+up*(.24+.34*e))*dist
            w=camat(cp,c+d*(.10+.25*e),6.0-1.1*e,-6+10*e+.8*math.sin(t*1.7))
        else:
            q=t-D2;e=q/42;enemy_fly(p,d,roll=-10-14*e,wob=2.5*math.sin(t*.9));sh=.012*(1+2*e);c=p-d*.55*k;e2=e**2.4;cp=c+d*(4.6-1.5*e2)+side*(-2.3+.9*e)+up*(1.30-.20*e);w=camat(cp+up*sh*math.sin(t*2.7)+side*sh*math.sin(t*3.9),c+side*.02+d*.55*k*e2+up*.42*e2,3.5-1.75*e2,-10+16*e)
        s.update(line=w/2.7,depth=130,who='en');show(h,False);debris(-1,False);puffs(-1,1);ft=((en.W@en.B['foot.L']).translation+(en.W@en.B['foot.R']).translation)/2;s['trail']=[ft-d*(i*.5)+side*.04*math.sin(i*.8+t) for i in range(28)];return s
    if t<HIT+2:   # 2 a small figure on a big roof
        q=max(0,HIT-t);p=TARGET-DIR*(q*1.15) if t<HIT else TARGET;enemy_fly(p,DIR,roll=-20);show(en,True);sw((3*math.sin(t*.5),0),(8*math.sin(t*.5-.8),0));inky(t,V((1.0,.4,-.3)),hy=-60)
        e=sm(S2+4,HIT+2,t);w=camat((2.6-2.7*e,-13.4+3.4*e,1.15+.75*e),(-1.9+1.75*e,0,3.30-2.0*e**2.2),13.2-7.0*e**1.3,3-3*e);s.update(line=w/3.4,depth=26,who='h');debris(-1,False);puffs(-1,1)
        if 1:s['trail']=[p-DIR*(2.55+i*.6) for i in range(22)]
        if t>=HIT:s['impact']=t-HIT
        return s
    q=t-S4
    if t<S5:   # 3 fist against stomach
        j=spring(q,.035,1.7,3.5);enemy_punch(sh=j*.5);inky(t,V((3.2,.6,.5)),jolt=j);w=camat((-.60+.12*q/16,-2.9,.86),(-.33,0,.98),1.30-.08*q/16,-4+j*30);s.update(line=.60,depth=30,who='h',foc=1,flash=max(0,1-q/3.));debris(-1,False);puffs(-1,1)
        for k0 in(0,3.5):
            u=q-k0
            if u>=0:g=1-math.exp(-u/3.2);s['ring'].append((TARGET+V((-.02,0,0)),V((1,0,0)),.05+.62*g,max(0,.95*(1-u/11))))
        for g in chips[:26]:
            SP.fall(g,q/FPS*.7,TARGET+V((-.08,-.16,.02)));g[0].scale=(.45,)*3
        return s
    if t<S6:   # 4 everything behind him goes
        q=t-S5+2.2;sw((spring(q,16,.62,14),0),(spring(q-1.5,46,.55,17) if q>1.5 else 0,0));j=spring(q,.03,1.5,4);enemy_punch(sh=j*.4);inky(t,V((3.4,.5,.4))*math.exp(-q/24)+V((.8,.3,-.3)),jolt=j);a=.16*math.exp(-q/7);n=lambda k:a*(math.sin(t*2.7+k)+.6*math.sin(t*4.9+k*2));e=q/48
        w=camat((-3.0-1.0*e+n(0),-9.6+.4*e,2.75+.35*e+n(1)),(1.05+.25*e+n(2),0,1.08+n(3)),5.5+1.7*(1-math.exp(-q/5)),n(4)*9);s.update(line=w/3.3,depth=34,who='h',foc=.15);debris(q,True);puffs(q,w/3.6)
        u=q
        for k0 in(0,3):
            u=q-k0
            if u>0:s['ring'].append((V((.2,0,.9)),V((1,0,0)),.4+5.2*(1-math.exp(-u/5)),max(0,.8*(1-u/13))))
        return s
    if t<S7:   # 5 his feet have not moved
        q=t-S6;enemy_punch();show(en,False);inky(t,V((.8,.3,-.3)));w=camat((-.55-.10*q/24,-3.1,.40),(.05,0,.235),1.5-.12*q/24,-2);s.update(line=.66,depth=22,who='h',foc=1,dust=1);debris(60+q,True);puffs(52+q*.6,.55,clear=.55)
        return s
    if t<S8:   # 6 calm
        q=t-S7;sw((spring(q+4,11,.36,26),0),(spring(q+2,40,.40,28),spring(q,12,.31,24)));bl=q in(15,16,17);inky(t,V((.9,.2,-.2)),yaw=-34,hy=-30+5*sm(28,38,q),mood='sleepblink' if bl else 'calm');show(en,False);c=h.headc;w=camat(c+V((-.35+.12*q/50,-4,.10)),c+V((-.02,0,.055+.055*sm(0,50,q))),1.52-.12*sm(0,50,q)-.04*q/50,-1.5)
        s.update(line=.60,depth=30,who='h',foc=1,dust=.6);debris(80+q,True);puffs(60+q*.35,.6,clear=1.0);return s
    q=t-S8;enemy_look(q);show(h,False);c=en.B['chest'].translation*1;c=en.W@V((0,0,1.12));e=sm(0,80,q);w=camat(c+V((-.2+.5*e,-5.2,-.30+.25*e)),c+V((-.02,0,.02+.17*e)),2.50-.95*e-.1*q/52,3-5*e);s.update(line=.98-.30*e,depth=34,who='en',foc=1,dust=.5);debris(90,True);puffs(-1,1)
    HR=[p for p in en.parts if p[1]=='hand.R'];br=q>=11
    if br:
        [setattr(p[0],'hide_render',True) for p in HR];hp=(en.W@en.B['hand.R']).translation
        global HP0
        if 'HP0' not in globals():enemy_look(11);HP0=(en.W@en.B['hand.R']).translation+V((0,0,.06));enemy_look(q)
        for i,g in enumerate(chips):SP.fall(g,(q-11-i%5*.8)/FPS*.8,HP0+V((.05*math.sin(i*2.4),.05*math.cos(i*1.7),.12*math.sin(i*3.1))),slow=.55)
        s['spark']=(hp,q-11)
    s['eye']=(1 if q<26 else (.15 if q in(26,27,30,31,33) else 1),q>=34);return s
def wire(m,hx,st):e=[k for k in m.node_tree.nodes if k.type=='EMISSION'][0];e.inputs[0].default_value=lin(hx);e.inputs[1].default_value=st
import facepaint
def sleepblink():pass
_set=h.set
MO=dict(calm='calm',sleepblink='peace');h.set=lambda ex,**k:_set(MO.get(ex,ex),**k)
# ---------------------------------------------------------------- passes
VL=S.view_layers[0]
def nodes(n,f):m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(f(t),o.inputs[0]);return m
RIMD=V((.80,.50,.10)).normalized()
def cl(t):a=t.nodes.new('ShaderNodeBsdfDiffuse');a.inputs[0].default_value=(1,1,1,1);return a.outputs[0]
def fc(t):   # facing the sun (G), facing the rim light (B)
    N=t.nodes.new;L=t.links.new;g=N('ShaderNodeNewGeometry');c=N('ShaderNodeCombineColor')
    for i,d in((1,SUN),(2,RIMD)):q=N('ShaderNodeVectorMath');q.operation='DOT_PRODUCT';L(g.outputs['Normal'],q.inputs[0]);q.inputs[1].default_value=d;x=N('ShaderNodeMath');x.operation='MAXIMUM';x.inputs[1].default_value=0;L(q.outputs['Value'],x.inputs[0]);L(x.outputs[0],c.inputs[i])
    e=N('ShaderNodeEmission');L(c.outputs[0],e.inputs[0]);return e.outputs[0]
def dp(t):
    a=t.nodes.new('ShaderNodeCameraData');b=t.nodes.new('ShaderNodeMath');b.operation='DIVIDE';b.inputs[1].default_value=100;i=t.nodes.new('ShaderNodeObjectInfo');sp=t.nodes.new('ShaderNodeSeparateColor');c=t.nodes.new('ShaderNodeCombineColor');e=t.nodes.new('ShaderNodeEmission');L=t.links.new
    L(a.outputs[1],b.inputs[0]);L(b.outputs[0],c.inputs[0]);L(i.outputs['Color'],sp.inputs[0]);L(sp.outputs[0],c.inputs[1]);L(c.outputs[0],e.inputs[0]);return e.outputs[0]
face_=nodes('face_',fc);clay,dep=nodes('clay',cl),nodes('dep',dp)
for m in bpy.data.materials:m.cycles.emission_sampling='NONE'   # painted surfaces are not lamps
S.world=bpy.data.worlds.new('w');S.world.color=(0,0,0)
def sun(d,col,sh):l=bpy.data.lights.new('s','SUN');l.energy=math.pi;l.angle=0;l.color=col;l.use_shadow=sh;o=bpy.data.objects.new('s',l);C.objects.link(o);o.rotation_euler=(-V(d)).to_track_quat('-Z','Y').to_euler()
sun(SUN,(1,0,0),True)
S.cycles.pixel_filter_type='BLACKMAN_HARRIS';S.cycles.filter_width=1.2
IS=S.render.image_settings;PID=os.getpid()
def exr(tag,spp):
    IS.file_format='OPEN_EXR';IS.color_mode='RGB';IS.color_depth='16';S.view_settings.view_transform='Raw';S.cycles.samples=spp;f=f'{out}/tmp_{PID}_{tag}.exr';S.render.filepath=f;bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(f,check_existing=False);im.colorspace_settings.name='Non-Color';a=np.empty(W*H*4,np.float32);im.pixels.foreach_get(a);bpy.data.images.remove(im);return a.reshape(H,W,4)[::-1,:,:3].astype(np.float16)
def proj(p):q=w2c(S,S.camera,V(p));return (q.x*W,(1-q.y)*H,q.z)
def grid(depth):   # four points of still scenery, to know how the background slides past
    M=cam.matrix_world;f=cam.data.lens/36;return [M@V((x/f*depth*.5,y/f*depth*.5*H/W,-depth)) for x in(-1,1) for y in(-1,1)]
if __name__=='__main__':
    import time
    for t in frames:
        if os.environ.get('PAINT') and os.path.exists(f'{os.environ["PAINT"]}/{t:04d}.png'):continue
        t0=time.time();shot(t+.0 if t+1 not in CUT else t-1);T_=[];tk=lambda:T_.append(round(time.time()-t0,1));bpy.context.view_layer.update();d0=70 if t<S2 else 30 if t<HIT+2 else 30
        tt=t if t+1 not in CUT else t-1
        G0=grid(d0);shot(tt+1);bpy.context.view_layer.update();mvc=-(DD if t<D2 else D2D)*SPD if t<S2 else V((0,0,0));b1=[proj(p+mvc) for p in G0];s=shot(t);bpy.context.view_layer.update();b0=[proj(p) for p in G0]
        if tt!=t:shot(tt);bpy.context.view_layer.update();b0=[proj(p) for p in G0];s=shot(t);bpy.context.view_layer.update()
        tk();lines(s['line'])
        if 'eye' in s:[wire(m,'FF4A3C' if s['eye'][1] else '9FF2FF',1.3*s['eye'][0]) for m in eyes]
        else:[wire(m,'9FF2FF',1.3) for m in eyes]
        meta=dict(t=t,b0=b0,b1=b1,foc=s.get('foc',0),dust=s.get('dust',0),flash=s.get('flash',0))
        if 'trail' in s:meta['trail']=[proj(p) for p in s['trail']]
        rg=[]
        for c,n,rr,al in s['ring']:
            u=n.orthogonal().normalized();v_=n.cross(u);rg.append(([proj(c+u*rr*math.cos(a)+v_*rr*math.sin(a)) for a in[math.tau*i/72 for i in range(73)]],al))
        meta['ring']=rg
        if 'spark' in s:meta['spark']=(proj(s['spark'][0]),s['spark'][1])
        if 'impact' in s:meta['impact']=s['impact'];meta['hit']=proj(TARGET);meta['gx']=[proj(TARGET*0+V((math.cos(a),math.sin(a),0))*3+V((0,0,.0))) for a in[math.tau*i/60 for i in range(60)]];meta['g0']=proj((0,0,0))
        k=h if s['who']=='h' else en;hc=proj(h.headc if k is h else en.W@en.B['head'].translation);meta['c']=hc;meta['near']=hc[2]
        IS.file_format='PNG';IS.color_mode='RGB';IS.color_depth='8';S.view_settings.view_transform='Standard';S.cycles.samples=SPP;VL.material_override=None;S.render.filepath=f'{out}/tmp_{PID}_f.png';bpy.ops.render.render(write_still=True);F_=np.asarray(Image.open(S.render.filepath).convert('RGB'))
        tk();VL.material_override=dep;D=exr('d',3);tk();md=[m for o in C.objects if not o.hide_render for m in o.modifiers if m.name=='line'];[setattr(m,'show_render',False) for m in md];[setattr(g[0],'data',SP.MB[g[8]]) for g in pf];VL.material_override=clay;L_=exr('l',3);VL.material_override=face_;L_[...,1:]=exr('n',2)[...,1:];[setattr(m,'show_render',True) for m in md];[setattr(g[0],'data',SP.ME[g[8]]) for g in pf];VL.material_override=None
        np.savez(f'{out}/{t:04d}.npz',flat=F_,d=D[...,:2],l=L_,meta=np.array(meta,dtype=object));tk();print('T',t,T_,round(time.time()-t0,1),flush=True)
        if os.environ.get('PAINT'):import intro_mix as mix;f_=f'{out}/{t:04d}.npz';mix.paint(f_,f'{os.environ["PAINT"]}/{t:04d}.png');os.remove(f_)
