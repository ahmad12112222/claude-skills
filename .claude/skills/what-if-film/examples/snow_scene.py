"""Tested example: 9 s, 7 shots, our closest match to the Miko look. Needs snow_toon.py and punch_shot.py beside it.

mkdir -p OUT/c OUT/b OUT/o; cd OUT
python3 snow_scene.py 64 36 1 "[]" bake 2                         # measures contact, writes heel.json for the tag box
python3 snow_scene.py 1280 720 10 "range(1,217)" OUT 1            # c = characters, b = background
python3 snow_comp.py OUT "range(1,217)"                           # blur, light, snow, text -> o
python3 snow_sound.py                                             # snow.wav, then join with ffmpeg at 24 fps
Four copies in parallel (range(k,217,4)) took about 8 minutes on 4 CPU cores.
"""
import os;PUNCH=os.path.join(os.path.dirname(os.path.abspath(__file__)),'punch_shot.py')
from snow_toon import *
import snow_toon as toon, numpy as np
N=216;S.frame_end=N;V=Vector
random.seed(11)
def ease(x,k):return {'s':x*x*(3-2*x),'l':x,'i':x*x,'o':1-(1-x)**2,'O':1-(1-x)**3}[k]
def K(f,*p):   # keys: (frame, value, ease used to arrive there)
    if f<=p[0][0]:return V(p[0][1]) if isinstance(p[0][1],tuple) else p[0][1]
    for a,b in zip(p,p[1:]):
        if f<=b[0]:
            x=ease((f-a[0])/(b[0]-a[0]),b[2] if len(b)>2 else 's')
            return V(a[1]).lerp(V(b[1]),x) if isinstance(b[1],tuple) else a[1]+(b[1]-a[1])*x
    return V(p[-1][1]) if isinstance(p[-1][1],tuple) else p[-1][1]
rad=math.radians
def rot(yaw,lean=0,roll=0):return Matrix.Rotation(rad(yaw),3,'Z')@Matrix.Rotation(rad(lean),3,'X')@Matrix.Rotation(rad(roll),3,'Y')
B0=Matrix(((1,0,0),(0,0,-1),(0,1,0)))
def M4(p,R):m=R.to_4x4();m.translation=p;return m
def along(a,b,front):
    y=(b-a).normalized();x=y.cross(front);x=x.normalized() if x.length>1e-5 else V((1,0,0));z=x.cross(y);return M4(a,Matrix((x,y,z)).transposed())
def ik(a,t,l0,l1,pole):
    d=t-a;L=min(d.length,(l0+l1)*.999);u=d.normalized();c=(l0*l0+L*L-l1*l1)/(2*l0*L);h=l0*math.sqrt(max(0,1-c*c))
    q=(pole-u*pole.dot(u));q=q.normalized() if q.length>1e-5 else V((0,0,1));return a+u*l0*c+q*h,a+u*L,d.length/(l0+l1)
SUNS=V((SUN.x,SUN.y,.62));PROJ=Matrix(((1,0,-SUNS.x/SUNS.z,0),(0,1,-SUNS.y/SUNS.z,0),(0,0,0,.006),(0,0,0,1)))
SHADOW=flat('shadow','6D7CA3')
R=.25;BN=['hips','chest','neck','head']+[a+s for s in('.L','.R') for a in('arm','fore','hand','thigh','shin','foot')]
SKIN=mat('skin','F3F0F6','A49CCB',None);COAT=mat('coat','5E8088','36486A',None);PANT=mat('pant','4A4C66','2C2E4B',None);BOOT=mat('boot','6B5A66','3C3650',None)
SCARF=mat('scarf','E2483C','8E2A4C',None)
O_BODY=mat('obody','2C3046','191B2C','A9BEDC',.05,.80);O_ARM=mat('oarm','5A6078','30344E','C9D8EC',.05,.80);O_HEAD=mat('ohead','20233A','131524','A9BEDC',.05,.82);VIS=flat('vis','FFB347');VIS2=flat('vis2','FFF0C0')
ROOT=bpy.data.objects.new('root',None);C.objects.link(ROOT)
def place(o,m):
    if o.parent is None:o.parent=ROOT
    o.matrix_parent_inverse=m;o.location=(0,0,0);o.update_tag()
class Fighter:
    def __init__(s,name,k,mats,girth=1):
        s.k=k;s.parts=[];s.name=name;s.g=girth;skin,coat,pant,boot=mats;L=2*R*k/54;s.L=L
        a=bpy.data.armatures.new(name);s.rig=bpy.data.objects.new(name,a);C.objects.link(s.rig);bpy.context.view_layer.objects.active=s.rig
        bpy.ops.object.mode_set(mode='EDIT')
        for b in BN:e=a.edit_bones.new(b);e.head=(0,0,0);e.tail=(0,.1,0)
        bpy.ops.object.mode_set(mode='OBJECT')
        def add(b,geo,m,loc=(0,0,0),r=(0,0,0),line=L,sh=True):
            v,f=geo;o=obj(name+b,[tuple(c*k for c in p) for p in v],f,m,line);s.parts.append([o,b,Matrix.Translation(V(loc)*k)@Euler(r).to_matrix().to_4x4(),None])
            if sh:
                q=bpy.data.objects.new('sh',o.data);C.objects.link(q)
                for i in range(len(o.data.materials)):q.material_slots[i].link='OBJECT';q.material_slots[i].material=SHADOW
                s.parts[-1][3]=q
            return o
        s.add=add;g=girth
        add('hips',limb(.14,.155*g,.15*g,.8),coat);add('chest',limb(.20,.15*g,.205*g,.70),coat);add('neck',limb(.10,.065*g,.065*g),skin);add('head',sph(R,64,32,(0,R-.02,0)),skin)
        add('hips',limb(.012,.166*g,.166*g,.82),boot,(0,.075,0))
        for q,x in(('.L',1),('.R',-1)):
            add('arm'+q,limb(.25,.088*g,.070*g),coat);add('fore'+q,limb(.20,.070*g,.064*g),coat);add('fore'+q,limb(.022,.076*g,.076*g),boot,(0,.185,0))
            add('thigh'+q,limb(.32,.105*g,.082*g),pant);add('shin'+q,limb(.25,.082*g,.066*g),pant);add('shin'+q,limb(.12,.078*g,.076*g),boot,(0,.16,0));add('foot'+q,limb(.13,.068*g,.058*g,.8),boot)
            add('hand'+q,limb(.05,.052*g,.062*g,.85),skin)       # closed fist: palm, four curled fingers, thumb
            for i in range(4):add('hand'+q,limb(.052,.021*g,.021*g,1,12,5),skin,((-.045+.03*i)*g,.098*g,-.03),(rad(90),0,0),L*.7)
            add('hand'+q,limb(.055,.021*g,.018*g,1,12,5),skin,(-.03*x,.05,.058*g),(0,0,x*.9),L*.7)
    def face(s,px,py,sx,sy,rot=0,m=BLACK,lift=.004):
        z=math.sqrt(max(0,R*R-px*px-py*py));n=V((px,py,z)).normalized();X=V((0,1,0)).cross(n).normalized();o=s.add('head',sph(1,20,10,(0,0,0),(sx,sy,.004)),m,line=0,sh=False)
        s.parts[-1][2]=M4((V((0,R-.02,0))+n*(R+lift))*s.k,Matrix((X,n.cross(X).normalized(),n)).transposed()@Matrix.Rotation(rot,3,'Z'));return o
    def solve(s,P):
        k=s.k;B={};hr=rot(*P['hipR']);cr=rot(*P['chestR']);p=P['pelvis'];up=hr@V((0,0,1));mid=p+up*.18*k;cu=cr@V((0,0,1));nk=mid+cu*.31*k
        hd=nk+(cu*.6+V((0,0,.4))).normalized()*.10*k+P.get('headO',V((0,0,0)))
        B['hips']=M4(p,hr@B0);B['chest']=M4(mid,cr@B0);B['neck']=along(nk,hd,cr@V((0,-1,0)));B['head']=M4(hd,rot(*P['headR'])@B0);s.headc=hd+rot(*P['headR'])@V((0,0,(R-.02)*k))
        s.reach={}
        for q,x in(('.L',1),('.R',-1)):
            sh=mid+cr@V((x*.235*s.g*k,0,.25*k));el,wr,r=ik(sh,P['hand'+q],.25*k,.23*k,P.get('pole'+q,V((0,0,-1))));s.reach[q]=r;fr=cr@V((0,-1,0))
            B['arm'+q]=along(sh,el,fr);B['fore'+q]=along(el,wr,fr);hdv=P.get('handD'+q,(wr-el).normalized());B['hand'+q]=along(wr,wr+hdv,V((0,0,-1)) if abs(hdv.z)<.8 else fr)
            hj=p+hr@V((x*.10*s.g*k,0,.02*k));kn,an,r=ik(hj,P['foot'+q][0],.32*k,.29*k,hr@V((x*.18,-1,.1)));s.reach['leg'+q]=r
            B['thigh'+q]=along(hj,kn,fr);B['shin'+q]=along(kn,an,fr);fd=rot(P['foot'+q][1],P['foot'+q][2])@V((0,-.92,-.32));B['foot'+q]=along(an,an+fd,V((0,0,1)))
        s.B=B
        for o,b,l,q in s.parts:
            m=B[b]@l;place(o,m)
            if q:place(q,PROJ@m)
        for b in BN:s.rig.pose.bones[b].matrix=B[b]
H_=Fighter('Hero',1,(SKIN,COAT,PANT,BOOT));OP=Fighter('Brute',1.24,(O_HEAD,O_BODY,O_HEAD,O_ARM),1.22)
eyes=[H_.face(x*.078,-.005,.019,.036) for x in(1,-1)]
for x in(1,-1):H_.face(x*.078+.006,.012,.006,.009,0,flat('w','FFFFFF'),.009);H_.face(x*.076,.060,.036,.009,x*.34)
H_.face(.0,-.092,.026,.005);H_.face(-.128,-.060,.030,.005,.5,flat('scar','D8584A'))
v,f=[],[]
for i in range(40):
    for j in range(14):
        a=2*math.pi*i/40;b=2*math.pi*j/14;r=.112+.052*math.cos(b);v.append((r*math.cos(a),.055+.058*math.sin(b)+.012*math.sin(3*a),r*math.sin(a)));f.append((i*14+j,i*14+(j+1)%14,((i+1)%40)*14+(j+1)%14,((i+1)%40)*14+j))
H_.add('neck',(v,f),SCARF)
def patch(fn,nu,nv,rr):
    v=[];
    for i in range(nv+1):
        for j in range(nu+1):
            th,ph=fn(j/nu,i/nv);v.append((rr*math.sin(th)*math.cos(ph),R-.02+rr*math.sin(ph),rr*math.cos(th)*math.cos(ph)))
    return v,[(i*(nu+1)+j,i*(nu+1)+j+1,(i+1)*(nu+1)+j+1,(i+1)*(nu+1)+j) for i in range(nv) for j in range(nu)]
band=lambda w,h,c:(lambda u,q:((u*2-1)*w,c+(q*2-1)*h*(1-abs(u*2-1)**4)+.10*abs(u*2-1)**2))
OP.add('head',patch(band(1.02,.235,.12),40,6,R*1.012),BLACK,line=0,sh=False)
visor=OP.add('head',patch(band(.90,.145,.12),40,6,R*1.022),VIS,line=0,sh=False)
OP.add('head',patch(band(.60,.045,.17),30,3,R*1.030),VIS2,line=0,sh=False)
crack=[]
for pts in ([(-.95,.42),(-.6,.24),(-.42,.33),(-.12,.08),(.0,.14),(.2,-.08)],[(-.42,.33),(-.35,.02),(-.5,-.16)],[(-.12,.08),(-.18,-.2)]):
    def fn(u,q,pts=pts):
        t_=u*(len(pts)-1);i=min(int(t_),len(pts)-2);a,b=pts[i],pts[i+1];x=t_-i;return a[0]+(b[0]-a[0])*x,a[1]+(b[1]-a[1])*x+(q-.5)*.05*(1-.7*u)
    crack.append(OP.add('head',patch(fn,20,1,R*1.045),BLACK,line=0,sh=False))
for x in(1,-1):OP.add('head',limb(.17,.055,.012),O_ARM,(x*.13,.40,0),(0,0,-x*.55));OP.add('chest',sph(.135,28,14),O_ARM,(x*.27,.29,0))
OP.add('chest',sph(.05,20,10,(0,0,0),(1,1,.5)),VIS,(0,.18,.16))

# ---------- scene: frozen plain ----------
HITF=138
def ck(f,*p):return K(f,*p)
for F in(H_,):
    for p in F.parts:
        if p[1].startswith('hand') and len(p[0].data.vertices)==12*12:p[0].hide_render=True;p[3].hide_render=True
    for q,x in(('.L',1),('.R',-1)):
        for i in range(4):F.add('hand'+q,limb(.085-.008*abs(i-1.5),.018,.014,1,12,5),SKIN,(-.042+.028*i,.075,0),(rad(8),0,-.10*(i-1.5)),F.L*.7)
        F.add('hand'+q,limb(.06,.019,.015,1,12,5),SKIN,(-.045*x,.03,.02),(0,0,x*.8),F.L*.7)
eyeP=[p for p in H_.parts if p[0] in eyes];hi=[H_.parts[i] for i,p in enumerate(H_.parts) if p[0].data.materials[0].name.startswith('w')]
eyeM=[p[2].copy() for p in eyeP]
vis_parts=[p for p in OP.parts if p[0].data.materials[0] in(VIS,VIS2)]
for c in crack:c.hide_render=True
tl=[ribbon('t%d'%i,6,12,COAT) for i in range(3)];sc1=ribbon('scA',5,24,SCARF);sc2=ribbon('scB',5,20,SCARF);cape=ribbon('cape',12,18,mat('cape','3A3654','211F36',None))
def step(f,*k):
    p=V(k[0])
    for a,b,t,h in k[1:]:
        if f>=b:p=V(t)
        elif f>a:x=ease((f-a)/(b-a),'s');q=p.lerp(V(t),x);q.z+=h*math.sin(math.pi*x);return q
    return p
def opp(f):
    t=f/FPS;P={};br=.018*math.sin(t*3.2)*(f<126)
    P['pelvis']=ck(f,(1,(2.15,.22,.78)),(100,(2.2,.22,.74)),(127,(2.25,.22,.70)),(133,(1.75,.24,.74),'i'),(HITF,(1.05,.26,.76),'l'),(150,(-1.0,.30,.66),'l'),(158,(-2.3,.30,.34),'l'),(182,(-4.6,.32,.24),'O'))+V((0,0,br))
    y=ck(f,(1,-70.),(100,-48.),(127,-40.),(HITF,-118.,'i'),(144,-140.,'o'),(158,-100.),(182,-96.))
    P['hipR']=(y*.6-36,ck(f,(1,10.),(127,14.),(HITF,26.),(150,48.),(158,78.),(182,82.)),0)
    P['chestR']=(y,ck(f,(1,14.),(100,18.),(127,20.),(HITF,40.),(150,66.),(158,84.),(182,86.)),0)
    P['headR']=(ck(f,(1,-66.),(150,-74.),(182,-80.)),ck(f,(1,16.),(HITF,14.),(150,30.),(160,48.),(182,40.)),0)
    c=P['pelvis'];tg=V((.02,.0,1.0))
    P['hand.L']=ck(f,(1,tuple(c+V((.25,-.50,.42)))),(60,tuple(c+V((.42,-.55,.55)))),(127,tuple(c+V((.55,-.50,.66)))),(131,tuple(c+V((.50,-.52,.68)))),(HITF,tuple(c+V((-.72,-.24,.30))),'i'),(144,tuple(c+V((-.78,.0,.05))),'l'),(152,tuple(c+V((-.75,-.2,-.35)))),(160,tuple(c+V((-.85,-.35,.0)))),(182,tuple(c+V((-.88,-.38,-.10)))))
    P['hand.R']=ck(f,(1,tuple(c+V((-.30,.42,.30)))),(127,tuple(c+V((-.40,.35,.42)))),(HITF,tuple(c+V((.35,.52,.25)))),(150,tuple(c+V((-.45,.62,.10)))),(160,tuple(c+V((-.80,.40,.0)))),(182,tuple(c+V((-.85,.42,-.08)))))
    P['pole.L']=V((.4,-.6,-.5));P['pole.R']=V((.5,.6,-.4))
    heel=ck(f,(86,0.),(96,30.,'o'),(127,34.),(133,40.),(HITF,20.))
    fl=step(f,(1.85,.0,.112),(128,136,(.80,.02,.112),.12),(141,148,(-.35,.05,.112),.10))
    fr=step(f,(2.62,.44,.112),(133,143,(.25,.46,.112),.14))
    if f>=148:w=ease(min(1,(f-148)/8),'s');fl=fl.lerp(c+V((.70,-.16,.06)),w);fr=fr.lerp(c+V((.74,.20,.05)),w)
    if f<128:P['pelvis'].x+=.0
    back=ease(max(0,min(1,(f-148)/8)),'s')
    hr=rot(*P['hipR'])
    def cl(q,x):
        h=c+hr@V((x*.15,0,.025));d=q-h;return h+d*min(1,.742/d.length)
    fl=cl(fl,1);fr=cl(fr,-1)
    P['foot.L']=(fl+V((0,0,.0)),-92,60*back);P['foot.R']=(fr+V((-.02,0,.13))*(heel/40 if f<136 else 0),-74,heel*(1-back)+70*back);return P
def hero(f):
    t=f/FPS;P={};br=.008*math.sin(t*3)
    P['pelvis']=ck(f,(1,(0,0,.595)),(130,(0,0,.595)),(133,(.0,-.05,.56),'i'),(137,(-.02,-.44,.53),'o'),(146,(-.02,-.46,.55)),(170,(-.02,-.46,.595)))+V((0,0,br))
    P['hipR']=(ck(f,(1,58.),(130,58.),(137,88.,'o'),(150,96.),(172,52.)),0,0)
    P['chestR']=(ck(f,(1,54.),(130,54.),(137,66.,'o'),(144,120.,'o'),(172,50.)),ck(f,(1,2.),(130,2.),(137,12.),(172,2.)),0)
    P['headR']=(ck(f,(1,60.),(130,60.),(138,78.),(150,84.),(178,44.)),ck(f,(1,5.),(108,5.),(114,0.),(178,2.)),0)
    P['foot.L']=(step(f,(.08,.13,.09),(131,137,(.10,-.30,.09),.05)),70,0);P['foot.R']=(step(f,(-.10,-.13,.09),(129,135,(-.14,-.62,.09),.05)),50,0)
    c=P['pelvis'];cr=rot(P['chestR'][0]);sidel=c+cr@V((.262,-.05,-.03));sider=c+cr@V((-.262,-.05,-.03))
    P['hand.R']=sider;P['pole.L']=cr@V((.25,1,0));P['pole.R']=cr@V((-.25,1,0))
    P['handD.R']=V((.05,-.02,-1)).normalized()
    a=sidel
    def tap(q):
        OP.solve(opp(q));m=OP.B['fore.L'];return m@V((0,.16,0))+V((0,-.115*1.0,.03))
    if 131<f<150:
        x=min(f,HITF+4);tp=tap(x);u=ease(max(0,min(1,(f-133)/5)),'i');v=ease(max(0,(f-HITF-4)/8),'s');a=sidel.lerp(tp,min(u,1)).lerp(sidel,min(v,1));d_=a-(c+cr@V((.235,0,.42)));a=(c+cr@V((.235,0,.42)))+d_*min(1,.47/d_.length);P['handD.L']=(V((0,0,-1)).lerp(V((-.35,.75,.5)),min(u,1-min(v,1)))).normalized();P['pole.L']=V((.2,-.5,-.8))
    else:P['handD.L']=V((.05,-.02,-1)).normalized()
    P['hand.L']=a;return P
i_=open(PUNCH).read();exec(i_[i_.index('def neck(F,fn,f)'):i_.index("sc1=ribbon('scA'")])
charset=set(C.objects)
# world: pale sky with one soft glow, readable in any direction
W_=bpy.data.worlds.new('w');S.world=W_;W_.use_nodes=True;n=W_.node_tree.nodes;L=W_.node_tree.links.new;n.clear()
tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');r_=n.new('ShaderNodeValToRGB');bg=n.new('ShaderNodeBackground');ow=n.new('ShaderNodeOutputWorld')
L(tc.outputs['Generated'],sp.inputs[0]);L(sp.outputs[2],r_.inputs[0]);L(r_.outputs[0],bg.inputs[0]);L(bg.outputs[0],ow.inputs[0])
el=r_.color_ramp.elements;el[0].position,el[0].color=0,lin('C6D2E2');el[1].position,el[1].color=.62,lin('3D4C6E')
for p,h in((.05,'B4C3D8'),(.16,'8EA0BE'),(.34,'61749A')):q=el.new(p);q.color=lin(h)
# painted ground: three flat snow tints cut by noise
m=bpy.data.materials.new('snow');m.use_nodes=True;n=m.node_tree.nodes;L=m.node_tree.links.new;n.clear()
tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.42,1.0,1);nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.0;nz.inputs['Detail'].default_value=5;nz.inputs['Roughness'].default_value=.62
cr_=n.new('ShaderNodeValToRGB');cr_.color_ramp.interpolation='CONSTANT';e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial')
L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],nz.inputs[0]);L(nz.outputs[0],cr_.inputs[0])
el=cr_.color_ramp.elements;el[0].color=lin('8494B4');el[1].position=.60;el[1].color=lin('D3DDEA')
for p,h in((.42,'9DADC8'),(.49,'B4C2D7')):q=el.new(p);q.color=lin(h)
cd=n.new('ShaderNodeCameraData');mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=6;mr.inputs[2].default_value=70;mx=n.new('ShaderNodeMix');mx.data_type='RGBA'
L(cd.outputs['View Distance'],mr.inputs[0]);L(mr.outputs[0],mx.inputs[0]);L(cr_.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=lin('C6D2E2');L(mx.outputs[2],e.inputs[0]);L(e.outputs[0],o.inputs[0])
obj('ground',[(-300,-300,-.002),(300,-300,-.002),(300,300,-.002),(-300,300,-.002)],[(0,1,2,3)],m,0,False)
random.seed(4)
for R0,h0,h1,col in((230,16,40,'A3B3CE'),(160,8,22,'8496B8')):
    v,f=[],[];n_=90
    for i in range(n_):a=2*math.pi*i/n_;h=random.uniform(h0,h1);v+=[(R0*math.cos(a),R0*math.sin(a),-1),(R0*math.cos(a),R0*math.sin(a),h)]
    f=[(2*i,2*((i+1)%n_),2*((i+1)%n_)+1,2*i+1) for i in range(n_)];obj('mtn',v,f,flat('m'+col,col),0,False)
def pine(vs,fs,x,y,h):
    a0=math.atan2(y,x)+math.pi/2;ux,uy=math.cos(a0),math.sin(a0)
    for k in range(6):
        z0=h*(.10+.15*k);z1=z0+h*.25;w=h*.20*(1-k*.145);q=len(vs);d=random.uniform(-.06,.06)*h
        vs+=[(x-ux*w,y-uy*w,z0+d),(x+ux*w,y+uy*w,z0-d),(x,y,z1)];fs.append((q,q+1,q+2))
    q=len(vs);vs+=[(x-ux*.02*h,y-uy*.02*h,-.1),(x+ux*.02*h,y+uy*.02*h,-.1),(x,y,h*.3)];fs.append((q,q+1,q+2))
for r0,r1,cnt,h,col in((70,110,240,9,'7486AA'),(34,60,120,7,'566890'),(16,30,30,5.5,'3E4C72')):
    v,f=[],[]
    for i in range(cnt):
        a=random.uniform(0,2*math.pi);r=random.uniform(r0,r1);pine(v,f,r*math.cos(a),r*math.sin(a),h*random.uniform(.6,1.4))
    obj('pines',v,f,flat('p'+col,col),0,False)
# one old fence line leading the eye
WOOD=mat('wood','6A6F8C','3B3F5E',None)
for i in range(-12,13):
    vv,ff=limb(1.05+random.uniform(-.2,.2),.05,.045,1,10,3);o=obj('post',[(p[0]+i*1.7,4.2+p[2]+random.uniform(-.004,.004)+.12*math.sin(i),p[1]-.1) for p in vv],[tuple(reversed(g)) for g in ff],WOOD,.012)
bgset=set(C.objects)-charset
# snow effects belong to the character layer so they pass in front and behind
random.seed(8);DUST=mat('dust','EEF3FA','A9B7D3',None,-.05);DUST2=mat('dust2','D6E0EE','8E9FC4',None,-.05);puffs=[]
def puff(f0,p,v,r,life,m=DUST,rise=0):
    vv,ff=[],[]
    for i in range(9):g_,h_=sph(random.uniform(.30,.62),18,10,(random.uniform(-.8,.8),random.uniform(-.4,.4),random.uniform(-.35,.55)));q=len(vv);vv+=g_;ff+=[tuple(q+e for e in g) for g in h_]
    puffs.append((obj('puff',vv,ff,m,0),f0,V(p),V(v),r,life))
for i in range(9):puff(131+random.random()*4,(random.uniform(-.2,.1),-.25+random.uniform(-.3,.2),.03),(random.uniform(-.8,.8),-.3,.5),random.uniform(.05,.11),16)
for i in range(12):q=random.random();puff(136+q*14,(1.0-1.6*q,.2+random.uniform(-.2,.3),.04),(random.uniform(-.3,1),random.uniform(-.5,.8),.7),random.uniform(.07,.16),20)
for i in range(64):   # the wall of snow he ploughs up
    q=(i/64)**.8;x=-1.6-3.6*q;puff(151+q*20+random.uniform(-1,1),(x+random.uniform(-.2,.3),.35+random.uniform(-.2,1.4),.0),(random.uniform(-.8,.5),random.uniform(-.3,.9),random.uniform(1.6,3.8)),random.uniform(.28,.70),75,DUST if random.random()<.55 else DUST2)
for i in range(10):puff(153+i*2.4,(-2.0-.34*i,-.25+random.uniform(-.15,.1),.0),(-.6,-.5,random.uniform(.5,1.1)),random.uniform(.12,.24),32)
rocks=[]
for i in range(46):
    v,f=sph(1,6,4);v=[tuple(c*random.uniform(.6,1.2) for c in p) for p in v];r=random.uniform(.02,.085);o=obj('chunk',[tuple(c*r for c in p) for p in v],f,DUST2,.005,False)
    rocks.append((o,151+random.random()*17,V((-1.8-random.random()*2.6,random.uniform(-.2,.6),.05)),V((random.uniform(-2.6,1.2),random.uniform(-1.6,1.2),random.uniform(2.2,5.6))),[random.uniform(-9,9) for _ in range(3)]))
breath=[];BR=flat('breath','F2F6FC');nt=BR.node_tree;o_=[k for k in nt.nodes if k.type=='OUTPUT_MATERIAL'][0];e_=[k for k in nt.nodes if k.type=='EMISSION'][0]
x_=nt.nodes.new('ShaderNodeMixShader');x_.inputs[0].default_value=.38;nt.links.new(nt.nodes.new('ShaderNodeBsdfTransparent').outputs[0],x_.inputs[1]);nt.links.new(e_.outputs[0],x_.inputs[2]);nt.links.new(x_.outputs[0],o_.inputs[0])
for f0 in(56,72,190,204):
    for i in range(3):puff(f0+i*2.0,(0,0,0),(0,0,0),.032+.008*i,17,BR);breath.append(puffs.pop()+(i,))
sm_=obj('smear',[(0,0,0)]*22,[(i,i+1,i+12,i+11) for i in range(10)],flat('smear','DCE8F6'),0,False)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));C.objects.link(cam);S.camera=cam;cam.data.clip_end=1000
fxset=set(C.objects)-charset-bgset
SH=[(1,'wide'),(43,'calm'),(85,'heel'),(109,'eyes'),(127,'act'),(151,'plough'),(184,'end')]
info={}
def upd(f):
    t=f/FPS;sh=[n for a,n in SH if f>=a][-1];OP.solve(opp(f));hp=hero(f);H_.solve(hp);OP.solve(opp(f))
    lid=ck(f,(1,1.),(42,1.),(43,.10),(110,.10),(114,1.12,'o'),(118,.92),(170,.92),(196,.92),(198,.08),(200,.08),(203,.8))
    for p,m0 in zip(eyeP,eyeM):p[2]=m0@Matrix.Diagonal((1.12,max(.10,lid)*1.12,1,1));place(p[0],H_.B['head']@p[2])
    for p in hi:p[0].hide_render=lid<.6
    fl=sh=='heel' and f%7<2
    vh,vo=vel['Hero'][min(f,N)],vel['Brute'][min(f,N)];gust=ck(f,(150,0.),(158,1.),(216,.75));amb=V((.9+1.3*gust,.25,.15));M=H_.B['neck']
    cloth(sc1,M,(.03,.05,-.13),(1,0,0),1.05,.14,.19,t,0,amb-vh,(0,-.3,-1));cloth(sc2,M,(-.06,.05,-.13),(1,0,0),.80,.13,.16,t,2,amb-vh+V((0,-.25,.1)),(0,-.3,-1))
    for i,rb in enumerate(tl):cloth(rb,H_.B['hips'],((i-1)*.09,.02,-.10+.03*abs(i-1)),(1,0,(1-i)*.5),.42,.16,.22,t*.7,i*1.3,(amb*.45-vh*.6)+V((0,0,-1.2)),(0,-1,-.6))
    cloth(cape,OP.B['chest'],(0,.33,-.22),(1,0,0),1.15,.55,.95,t*.7,1,amb*.5-vo*ck(f,(148,.6),(158,.12))+V((.4,.2,-1.0)),(0,-.5,-1))
    for o,f0,p,v,r,l in puffs:
        a=(f-f0)/l;o.hide_render=not 0<=a<1
        if 0<=a<1:e=1-(1-a)**2.4;k=r*(.30+1.6*e)*(1-a**4);o.location=p+v*e*l/FPS*.42+V((0,0,k*.35));o.scale=(k,k,k*.95)
    fwd=rot(*hp['headR'])@V((0,-1,0));mo=H_.headc+fwd*.27+V((0,0,-.125))
    for o,f0,p,v,r,l,i in breath:
        a=(f-f0)/l;o.hide_render=not 0<=a<1
        if 0<=a<1:e=1-(1-a)**2;k=r*(.5+1.3*e)*(1-a**3);o.location=mo+fwd*(.05+.26*e)+V((.26*e,0,-.05*e));o.scale=(k,k,k)
    for o,f0,p,v,ro in rocks:
        a=(f-f0)/FPS;o.hide_render=a<0
        if a>=0:tt=(v.z+math.sqrt(v.z**2+19.6*p.z))/9.8;a=min(a,tt);o.location=p+v*a+V((0,0,-4.9*a*a));o.rotation_euler=[k*a for k in ro]
    sm_.hide_render=not HITF-4<=f<=HITF+2
    if not sm_.hide_render:
        ps=[]
        for i in range(11):OP.solve(opp(max(128,f-3.4*(1-i/10))));ps.append(OP.B['hand.L']@V((0,.05,0)))
        OP.solve(opp(f));w=[.13*(i/10)**1.3 for i in range(11)];sm_.data.vertices.foreach_set('co',[c for v in [p+V((0,.12,a)) for p,a in zip(ps,w)]+[p+V((0,.12,-a)) for p,a in zip(ps,w)] for c in v]);sm_.data.update()
    n1=lambda q:noise(t*.7,q);amp=(.03*math.exp(-(f-HITF)/3) if HITF<=f<151 else 0)+(.10*math.exp(-(f-153)/7) if 153<=f<184 else 0);sk=V((math.sin(f*2.9),0,math.cos(f*3.7)))*amp
    hc=H_.headc;ro=0
    if sh=='wide':p=ck(f,(1,(3.75,-3.35,.42)),(42,(3.45,-3.1,.46),'l'));g=ck(f,(1,(1.15,0,1.02)),(42,(1.12,0,1.0),'l'));ln=30;ro=-3
    elif sh in('calm','eyes'):
        z=ck(f,(43,1.62),(84,1.42,'l'),(108,1.42),(109,1.24),(126,1.14,'l'));p=V((.62,-.80,.02)).normalized()*z+V((0,0,1.20));g=V((.14,0,1.27)) if sh=='calm' else V((.04,0,1.30));ln=40 if sh=='calm' else 42
    elif sh=='heel':p=ck(f,(85,(1.95,-1.75,.24)),(108,(2.05,-1.55,.22),'l'));g=ck(f,(85,(2.46,.4,.24)),(108,(2.50,.4,.24),'l'));ln=48
    elif sh=='act':p=ck(f,(127,(.95,-4.0,.80)),(HITF,(.55,-3.5,.80)),(150,(-.15,-3.6,.80)));g=ck(f,(127,(1.05,0,.92)),(HITF,(.45,0,.92)),(150,(-.35,0,.88)));ln=34;ro=4
    elif sh=='plough':p=ck(f,(151,(-1.0,-5.2,.62)),(183,(-1.45,-5.7,.70),'o'));g=ck(f,(151,(-1.7,0,1.05)),(183,(-2.15,0,1.25),'o'));ln=27;ro=-2
    else:p=V((-.02,-.46,0))+V((.80,-1.05,.90))*ck(f,(184,1.25),(216,1.10,'l'));p.z=1.16;g=V((-.24,-.35,1.27));ln=33
    cam.data.lens=ln;cam.location=p+sk+V((n1(1),0,n1(4)))*.010;g=g+sk*.6;cam.rotation_euler=((g-cam.location).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(rad(ro),3,'Z')).to_euler()
    for p_ in OP.parts:
        p_[0].hide_render=sh=='end' or p_[0] in crack
        if p_[3]:p_[3].hide_render=sh=='end'
    cape[0].hide_render=sh=='end'
    hero.gap=(H_.B['hand.L']@V((0,.06,0))-(OP.B['fore.L']@V((0,.16,0)))).length
S.cycles.samples=SPP
if out=='bake':
    from bpy_extras.object_utils import world_to_camera_view as w2c
    for f in range(1,N+1):
        upd(f);r={**{'H'+k:v for k,v in H_.reach.items()},**{'O'+k:v for k,v in OP.reach.items()}};bad={k:round(v,2) for k,v in r.items() if v>1.03}
        if bad and f>=(1):print('OVER',f,bad)
        if 134<=f<=143:print('palm to forearm axis cm',f,round(hero.gap*100,1))
        if 95<=f<=108:
            bpy.context.view_layer.update();S.render.resolution_x,S.render.resolution_y=1280,720;q=w2c(S,cam,OP.B['foot.R']@V((0,-.01,0)));info[f]=(q.x,1-q.y)
    import json;json.dump(info,open('heel.json','w'))
else:
    for f in frames:
        S.frame_set(f);upd(f)
        hid={o:o.hide_render for o in C.objects}
        for tag,on in(('c',charset|fxset),('b',bgset|{cam})):
            for o in C.objects:o.hide_render=hid[o] or o not in on
            S.render.film_transparent=tag=='c';S.render.image_settings.color_mode='RGBA' if tag=='c' else 'RGB'
            S.render.filepath=f'{out}/{tag}/{f:04d}.png';bpy.ops.render.render(write_still=True)
        for o,h in hid.items():o.hide_render=h
