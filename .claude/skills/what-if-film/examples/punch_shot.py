"""Tested example: 4.5 s fight, 4 shots, two characters with IK limbs. Needs toon.py beside it.

python3 punch_shot.py WIDTH HEIGHT SAMPLES "FRAMES" OUTDIR THREADS   (same arguments as falling_shot.py)
python3 punch_sound.py writes the matching punch.wav.
OUTDIR "bake" plus a 7th argument (a Blender measuring script) prints the fist-to-face gap,
over-stretched limbs and speed jumps. HIT is the contact frame; everything is timed from it.
"""
from toon import *
import toon, numpy as np
N=108;S.frame_end=N;HIT=60;V=Vector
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
SHADOW=flat('shadow','6E2F55')
R=.25;BN=['hips','chest','neck','head']+[a+s for s in('.L','.R') for a in('arm','fore','hand','thigh','shin','foot')]
SKIN=mat('skin','F6EEE6','B79CB8');COAT=mat('coat','2F6F73','1B3A52','FFC98A');PANT=mat('pant','3B3350','241E3A','FFC98A');BOOT=mat('boot','6A3F35','3A2234','FFC98A')
SCARF=mat('scarf','F0503C','9C2647','FFD08A',0,.75)
O_BODY=mat('obody','5A3A6E','33234C','FFC98A');O_ARM=mat('oarm','B98A4A','6E4540','FFE2A8');O_HEAD=mat('ohead','35304A','211B33','FFC98A');VIS=flat('vis','FF9A2E');VIS2=flat('vis2','FFE9A8')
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
# --- the fight. hero faces +X, brute faces -X, camera always stays on the -Y side ---
def step(f,*k):   # planted feet: (from,to,pos) moves only inside the window, lifted in an arc
    p=V(k[0]);
    for a,b,t,h in k[1:]:
        if f>=b:p=V(t)
        elif f>a:x=ease((f-a)/(b-a),'s');q=p.lerp(V(t),x);q.z+=h*math.sin(math.pi*x);return q
    return p
def opp(f,free=False):
    t=f/FPS;br=.012*math.sin(t*5)
    P={}
    P['pelvis']=K(f,(1,(2.75,0,.80)),(9,(1.95,0,.76),'l'),(18,(1.08,0,.76),'l'),(24,(.74,0,.70),'o'),(35,(.76,0,.70)),(49,(1.14,0,.70)),(HIT,(1.12,0,.70),'l'),(HIT+3,(1.17,0,.73),'l'),(HIT+11,(2.15,.05,1.22),'O'),(HIT+20,(3.2,.1,1.02),'l'),(87,(3.95,.12,.50),'i'),(101,(4.75,.12,.40),'O'),(108,(4.76,.12,.41)))
    P['pelvis'].z+=br
    y=K(f,(1,-70.),(15,-52.),(20,-70.,'i'),(24,-128.,'o'),(44,-112.),(HIT+1,-108.,'l'),(HIT+6,-70.,'o'),(87,-85.),(101,-84.))
    P['hipR']=(y*.6-36,K(f,(1,8.),(18,14.),(25,26.),(HIT,24.),(HIT+1,22.),(HIT+9,-48.,'o'),(80,-52.),(89,30.),(108,34.)),0)
    P['chestR']=(y,K(f,(1,10.),(18,16.),(25,44.),(HIT-1,40.),(HIT,36.,'l'),(HIT+3,20.,'l'),(HIT+7,-52.,'o'),(80,-58.),(89,58.),(98,64.),(108,60.)),0)
    P['headR']=(K(f,(1,-62.),(HIT-1,-64.),(HIT,-40.,'l'),(HIT+3,-28.,'l'),(80,-40.),(90,-44.),(108,-46.)),K(f,(1,8.),(25,18.),(44,12.),(HIT-1,10.),(HIT,-24.,'l'),(HIT+3,-34.,'l'),(HIT+8,-70.,'o'),(80,-66.),(89,38.),(97,30.),(108,4.)),K(f,(HIT-1,0.),(HIT,14.,'l'),(HIT+8,4.),(108,0.)))
    P['headO']=K(f,(HIT-1,(0,0,0)),(HIT,(.035,0,.02),'l'),(HIT+3,(.075,0,.045),'l'),(HIT+8,(0,0,0)))
    cr=rot(*P['chestR'])
    def loc(x,y_,z):return P['pelvis']+rot(P['chestR'][0])@V((x,y_,z))*1.24
    # near (left) arm throws the wide hook
    c=P['pelvis']
    P['hand.L']=K(f,(1,tuple(loc(.34,-.30,.36))),(12,tuple(c+V((.35,-.62,.62)))),(17,tuple(c+V((.42,-.62,.70)))),(20,tuple(c+V((-.35,-.62,.74))),'i'),(22,tuple(c+V((-1.02,-.12,.66))),'l'),(26,tuple(c+V((-.50,.42,.42))),'o'),(44,tuple(c+V((-.28,-.38,.12)))),(HIT,tuple(c+V((-.24,-.44,.10)))),(HIT+3,tuple(c+V((-.24,-.46,.12))),'l'),(HIT+9,tuple(c+V((-.62,-.35,.62))),'o'),(80,tuple(c+V((-.72,-.30,.50)))),(89,(3.62,-.34,.13)),(101,(4.36,-.34,.12),'O'),(108,(4.36,-.34,.12)))
    P['hand.R']=K(f,(1,tuple(loc(-.26,-.36,.42))),(25,tuple(c+V((.12,.42,.42)))),(HIT+2,tuple(c+V((.10,.42,.40)))),(HIT+9,tuple(c+V((-.45,.50,.66))),'o'),(80,tuple(c+V((-.6,.45,.62)))),(90,tuple(c+V((.30,.42,.36)))),(108,tuple(c+V((.02,.40,.22)))))
    P['pole.L']=V((.3,-.7,.35)) if f<45 else V((.4,-.5,-.6));P['pole.R']=V((.6,.6,-.3))
    air=ease(max(0,min(1,(f-(HIT+3))/5)),'s')*(1-ease(max(0,min(1,(f-79)/9)),'s'))
    for q,y_,g0 in(('.L',-.20,[(2.45,-.20,.112),(8,17,(.66,-.24,.112),.16),(37,43,(1.05,-.24,.112),.10)]),('.R',.20,[(3.05,.20,.112),(1,9,(1.62,.20,.112),.16),(16,23,(1.16,.24,.112),.10),(43,49,(1.62,.24,.112),.10)])):
        a=step(f,*g0);tr=c+V((-.52 if q=='.L' else -.36,y_,-.42 if q=='.L' else -.58));ld=V((K(f,(87,3.72 if q=='.L' else 4.35),(101,4.50 if q=='.L' else 5.12,'O')),y_*1.2+.1,.112))
        w=air if f<82 else 1;base=a if f<76 else ld
        pos=base.lerp(tr,air)
        P['foot'+q]=(pos,-90+(-12 if q=='.L' else 14),-60*air)
    return P
def hero(f):
    t=f/FPS;br=.010*math.sin(t*6);P={}
    P['pelvis']=K(f,(1,(-.62,0,.60)),(15,(-.62,0,.60)),(21,(-.70,0,.42),'o'),(26,(-.72,0,.40)),(50,(-.70,0,.41)),(55,(-.74,0,.38)),(HIT,(.13,0,.61),'i'),(HIT+3,(.16,0,.615),'o'),(HIT+8,(.21,0,.60),'o'),(88,(.14,0,.57)),(108,(.14,0,.575)));P['pelvis'].z+=br
    P['hipR']=(K(f,(1,62.),(21,48.),(54,34.),(HIT-1,118.,'s'),(HIT+3,126.,'o'),(92,95.)),K(f,(1,6.),(21,26.),(55,22.),(HIT,10.),(92,6.)),0)
    P['chestR']=(K(f,(1,58.),(21,44.),(50,34.),(56,22.),(HIT,128.,'i'),(HIT+4,146.,'o'),(75,144.),(95,92.)),K(f,(1,8.),(15,8.),(21,56.,'o'),(40,46.),(55,42.),(HIT,24.),(HIT+6,20.),(95,6.)),0)
    P['headR']=(K(f,(1,66.),(21,60.),(37,60.),(50,66.),(HIT,72.),(108,66.)),K(f,(1,4.),(20,36.,'o'),(34,24.),(38,20.),(46,-2.),(55,2.),(HIT,-12.),(108,0.)),0)
    P['foot.L']=(step(f,(-.36,.12,.09),(54,59,(.42,.12,.09),.07)),82,0)
    heel=K(f,(53,0.),(57,34.,'o'),(HIT+3,48.,'o'),(82,40.),(94,0.))
    base=step(f,(-.98,-.12,.09),(57,61,(-.24,-.13,.09),.03),(80,92,(-.14,-.14,.09),.05));P['foot.R']=(base+V((.05,0,.10))*(heel/40 if f<80 else 0),70,heel if f<80 else 0)
    c=P['pelvis'];g=V((0,0,0))
    P['hand.L']=K(f,(1,tuple(c+V((.40,-.02,.52)))),(21,tuple(c+V((.38,.02,.50)))),(55,tuple(c+V((.42,.04,.50)))),(HIT,tuple(c+V((.05,.22,.40)))),(HIT+4,tuple(c+V((.0,.26,.36)))),(95,tuple(c+V((.30,.10,.34)))))
    P['pole.L']=V((-.2,.4,-1));P['pole.R']=V((-.5,-.45,-.7))
    load=V((-.13,-.24,.42));lo=lambda q:tuple(q)
    o=opp(min(f,HIT) if f<=HIT else f);OP.solve(opp(HIT));hc=OP.headc.copy()
    d=V((.80,-.12,.58)).normalized();con=hc-d*(R*OP.k+.110+.014);hand_at=con   # wrist position when knuckles touch
    a=K(f,(1,lo(c+V((.30,-.20,.46)))),(21,lo(c+V((.34,-.18,.44)))),(50,lo(c+V((.26,-.26,.40)))),(56,lo(c+load)))
    if f>56:
        s0=hero_c0+load
        if f<=HIT:
            x=(f-56)/(HIT-56);x=x**2.1;ct=s0.lerp(con,.45)+V((0,-.10,-.10));a=s0*(1-x)**2+ct*2*x*(1-x)+con*x*x
        else:a=K(f,(HIT,lo(con)),(HIT+3,lo(con+V((.06,0,.035))),'l'),(HIT+6,lo(con+V((.26,.03,.18))),'o'),(74,lo(con+V((.27,.03,.16)))),(95,lo(c+V((.24,-.20,.20)))))
    P['hand.R']=a
    if HIT-2<=f<=74:P['handD.R']=d
    hero.con=con;return P
hero_c0=K(56,(55,(-.74,0,.38)),(HIT,(.13,0,.61),'i'))
# --- cloth with lag: it streams against the wearer's own speed ---
def neck(F,fn,f):F.solve(fn(f));return F.B['neck'].translation.copy()
vel={}
for F,fn in((H_,hero),(OP,opp)):
    p=[neck(F,fn,f) for f in range(0,N+2)];v=V((0,0,0));L_=[]
    for a,b in zip(p,p[1:]):v=v*.72+(b-a)*FPS*.28;L_.append(v.copy())
    vel[F.name]=L_
def cloth(rb,M,anchor,across,length,w0,w1,t,ph,wind,drop):
    o,nu,nv=rb;a0=M@V(anchor);ac=(M.to_3x3()@V(across)).normalized();start=(M.to_3x3()@V(drop)).normalized();p=a0.copy();vs=[];st=length/nv;e=min(1.6,.5+wind.length*.25);wd=(wind+V((0,0,-.35))).normalized()
    for i in range(nv+1):
        s=i/nv;w=w0+(w1-w0)*s;d=(start*(1-s)**3+wd*(1-(1-s)**3)).normalized();n_=d.cross(ac).normalized()
        off=n_*(.075*e*s*math.sin(t*11-s*6+ph))+V((0,0,1))*(.05*e*s*math.sin(t*8-s*5+ph*1.7))
        for j in range(nu+1):
            q=j/nu-.5;x=p+off+ac*(q*w)+n_*(.022*math.sin(q*7+s*6-t*9+ph)*s**.5);x.z=max(x.z,.03);vs.extend(x)
        p+=d*st
    o.data.vertices.foreach_set('co',vs);o.data.update()
sc1=ribbon('scA',5,24,SCARF);sc2=ribbon('scB',5,20,SCARF);tl=[ribbon('t%d'%i,6,12,COAT) for i in range(3)];cape=ribbon('cape',12,18,mat('cape','8C2F4A','521F40','FFC98A',0,.75))
# --- rooftop, city, sky ---
sky=grad('sky',[(.0,'A83A62'),(.40,'D9566A'),(.50,'F0764F'),(.575,'FBB362'),(.68,'B65F86'),(.85,'4B3A80')],260,150,-130)
for r,al in((46,.10),(36,.14),(28,.2)):disc(r,149-r*.01,16,17,'FFE3A0',al)
sky.scale.x=4;obj('sky2',[(-1100,150,129.9),(1100,150,129.9),(1100,150,900),(-1100,150,900)],[(0,1,2,3)],flat('s2','4B3A80'));disc(20,147,16,17,'FFF3CF')
bv,bf,wv,wf=[],[],[],[]
for i in range(130):
    x=random.uniform(-95,95);y=random.uniform(60,130);w=random.uniform(2.2,5);h=random.uniform(6,20)*(1.5 if random.random()<.12 else 1);z=-9;k=len(bv);bv+=[(x+a*w,y+b*w,z+c*h) for c in(0,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];bf+=[tuple(k+q for q in F) for F in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7))]
    for r in range(int(h/1.5)):
        for c in range(int(w*1.5)):
            if random.random()<.34:X=x-w+.6+c*1.3;Z=z+h-1.2-r*1.5;q=len(wv);wv+=[(X,y-w-.05,Z),(X+.6,y-w-.05,Z),(X+.6,y-w-.05,Z+.75),(X,y-w-.05,Z+.75)];wf.append((q,q+1,q+2,q+3))
obj('city',bv,bf,mat('city','8A3F66','4A2A5C',None),.14,False);obj('win',wv,wf,flat('win','FFD27A'),0,False)
def quad(x0,x1,y0,y1,z,m):return obj('q',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,0,False)
quad(-20,24,-9,8,0,flat('roof','B4566B'));LN_=flat('tile','984461')
for i in range(-20,25,2):quad(i-.014,i+.014,-9,8,.003,LN_)
for i in range(-8,8,2):quad(-20,24,i-.02,i+.02,.003,LN_)
def box(x,y,w,d,z0,h,m,l=.02):v=[(x+a*w,y+b*d,z0+c*h) for c in(0,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];return obj('box',v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],m,l,False)
WALL=mat('wall','C9707A','7A3A62','FFD7A0');MET=mat('met','8D6F8F','54406C','FFD7A0')
box(2,8,22,.18,0,.62,WALL);box(2,7.95,22,.28,.62,.10,MET);box(-4.6,6.2,1.0,.8,0,1.5,MET);box(-4.6,6.2,1.1,.9,1.5,.12,WALL);box(6.9,6.6,.75,.6,0,.95,MET)
for z in(.35,.6,.85,1.1):box(-4.6,5.38,.72,.02,z,.09,BLACK,0)
for x,y in((3.6,6.8),(4.3,6.8)):
    for i in range(2):box(x,y,.05,.05,0,2.0,MET,.012)
v,f=limb(1.1,.05,.05,1,28,3);v,f=[],[];
for i in range(29):
    for z,r in((1.95,.75),(3.05,.75),(3.5,.04)):a=2*math.pi*i/28;v.append((3.95+r*math.cos(a),6.9+r*math.sin(a),z))
obj('tank',v,[(i*3+j,i*3+3+j,i*3+4+j,i*3+1+j) for i in range(28) for j in range(2)],WALL,.02,False)
CL=[mat('c0','F3A184','8C4A86','FFE2B0',.1,.6)]
for i in range(9):
    v,f=[],[];sz=random.uniform(3,6);x0,y0,z0=-75+i*18+random.uniform(-5,5),random.uniform(120,140),random.uniform(17,46)
    for k in range(18):
        a=random.uniform(-1,1);r=sz*random.uniform(.45,.9)*(1.35-.75*abs(a));vv,ff=sph(r,22,12,(x0+a*sz*2.2,y0,z0+random.uniform(-.1,.55)*sz*(1.1-abs(a))));q=len(v);v+=vv;f+=[tuple(q+e for e in g) for g in ff]
    obj('cloud',v,f,CL[0],.12)
# --- effects ---
DUST=mat('dust','FFDDB8','D08A8E','FFF4D6',.0,.6);STONE=mat('stone','B4667A','5A3158','FFD7A0');puffs=[];rocks=[]
def puff(f0,p,v,r,life):
    vv,ff=[],[]
    for i in range(6):
        g_,h_=sph(random.uniform(.35,.62),14,8,(random.uniform(-.8,.8),random.uniform(-.4,.4),random.uniform(-.25,.45)));q=len(vv);vv+=g_;ff+=[tuple(q+e for e in g) for g in h_]
    puffs.append((obj('puff',vv,ff,DUST,.05),f0,V(p),V(v),r,life))
for i in range(12):a=random.uniform(-.5,.5);puff(57+random.random()*3,(-.95+random.uniform(-.1,.1),a*.5,.05),(-random.uniform(.6,2.2),a*2,random.uniform(.3,1)),random.uniform(.06,.15),random.randint(11,18))
for i in range(10):a=i/10*2*math.pi;puff(HIT,(.28,.1,.03),(2.6*math.cos(a),1.8*math.sin(a),.35),random.uniform(.05,.11),random.randint(10,15))
for i in range(30):q=random.random();puff(86+q*13,(3.8+1.1*q+random.uniform(-.1,.5),random.uniform(-.45,.5),.05),(random.uniform(.6,2.4)*(1-q*.6),random.uniform(-.9,.9),random.uniform(.4,1.4)),random.uniform(.07,.19),random.randint(12,20))
for i in range(26):
    v,f=sph(1,6,4);v=[tuple(c*random.uniform(.65,1.15) for c in p) for p in v];r=random.uniform(.015,.05);late=i>13;o=obj('rock',[tuple(c*r for c in p) for p in v],f,STONE,.006,False)
    rocks.append((o,86+random.random()*8 if late else HIT,V((3.9+random.random()*.8,random.uniform(-.4,.4),.05)) if late else V((random.uniform(-.2,.6),random.uniform(-.4,.4),.03)),V((random.uniform(.5,3),random.uniform(-1.5,1.2),random.uniform(1.6,4))) if late else V((random.uniform(-1.5,3),random.uniform(-1.5,1.5),random.uniform(1.5,4.5))),[random.uniform(-9,9) for _ in range(3)]))
def star(n,r0,r1,h):
    v=[(0,0,0)]
    for i in range(2*n):a=math.pi*i/n;r=(r1*random.uniform(.6,1.15) if i%2==0 else r0);v.append((r*math.cos(a),0,r*math.sin(a)))
    return obj('star',v,[(0,i+1,(i+1)%(2*n)+1) for i in range(2*n)],flat('st'+h,h),0,False)
st=[star(11,.16,.62,'FF7A3C'),star(11,.11,.44,'FFFFFF')]
sm_=obj('smear',[(0,0,0)]*18,[(i,i+1,i+10,i+9) for i in range(8)],flat('smear','FFF3DC'),0,False)
WL=flat('wl','FFF0D8');wl=[]
for i in range(40):l=random.uniform(.5,1.6);w=random.uniform(.002,.007);o=obj('w',[(-l/2,0,0),(0,0,-w),(l/2,0,0),(0,0,w)],[(0,1,2,3)],WL,0,False);wl.append((o,random.random(),random.uniform(.2,3.4),random.uniform(.6,4)))
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));C.objects.link(cam);S.camera=cam;cam.data.clip_end=1000
SH=[(1,'wide'),(37,'close'),(51,'hit'),(80,'after')]
def upd(f):
    t=f/FPS;hp=hero(f);H_.solve(hp);con=hero.con;OP.solve(opp(f))
    # head squash on the hit
    q=K(f,(HIT-1,0.),(HIT,1.,'l'),(HIT+3,.8,'l'),(HIT+6,0.))
    if q>0:
        c=OP.headc;d=V((.8,-.12,.58)).normalized();D=Matrix.Translation(c)@(Matrix.Scale(1-.13*q,4,d)@Matrix.Scale(1+.05*q,4,V((-.58,0,.8)).normalized()))@Matrix.Translation(-c)
        for o,b,l,_ in OP.parts:
            if b=='head':place(o,D@OP.B[b]@l)
    for c in crack:c.hide_render=f<HIT
    vh,vo=vel['Hero'][min(f,N)],vel['Brute'][min(f,N)];amb=V((-1.5,.2,.35));M=H_.B['neck'];c=H_.B['chest']
    cloth(sc1,M,(.03,.05,-.13),(1,0,0),1.05,.14,.19,t,0,amb-vh,(0,-.3,-1));cloth(sc2,M,(-.06,.05,-.13),(1,0,0),.80,.13,.16,t,2,amb-vh+V((0,-.25,.1)),(0,-.3,-1))
    for i,rb in enumerate(tl):cloth(rb,H_.B['hips'],((i-1)*.09,.02,-.10+.03*abs(i-1)),(1,0,(1-i)*.5),.44,.16,.22,t,i*1.3,(amb-vh)*.7+V((0,0,-1.0)),(0,-1,-.6))
    cloth(cape,OP.B['chest'],(0,.33,-.22),(1,0,0),1.15,.55,.95,t,1,amb*K(f,(76,.7),(84,-.3))-vo*K(f,(76,.9),(84,.12))+V((.5,.4,-1.0-K(f,(78,0.),(86,1.4)))),(0,-.5,-1))
    for o,f0,p,v,r,l in puffs:
        a=(f-f0)/l;o.hide_render=not 0<=a<1
        if 0<=a<1:e=1-(1-a)**2.2;k=r*(.35+1.5*e)*(1-a**2.5);o.location=p+v*e*l/FPS*.8+V((0,0,k*.3));o.scale=(k,k,k*.9)
    for o,f0,p,v,ro in rocks:
        a=(f-f0)/FPS;o.hide_render=a<0
        if a>=0:g=p+v*a+V((0,0,-4.9*a*a));tt=(v.z+math.sqrt(v.z**2+19.6*p.z))/9.8;a=min(a,tt);g=p+v*a+V((0,0,-4.9*a*a));o.location=g;o.rotation_euler=[k*a for k in ro]
    face_=con+V((.80,-.12,.58)).normalized()*.12
    for i,o in enumerate(st):
        k=[1.25,1.0,.55][f-HIT] if HIT<=f<HIT+3 else 0;o.hide_render=k==0;o.location=face_+V((0,-.36-.02*i,0));o.scale=(k,k,k);o.rotation_euler=(0,(f-HIT)*.5,0)
    sm_.hide_render=not HIT-2<=f<=HIT
    if not sm_.hide_render:
        ps=[hero(max(56,f-2.2*(1-i/8)))['hand.R']+V((.03,-.06,.02)) for i in range(9)];vs=[]
        for i,p in enumerate(ps):w=.075*(i/8)**1.2;vs+=[p+V((-.5,0,.85))*w,]
        vs+=[p-V((-.5,0,.85))*w for i,p in enumerate(ps) for w in[.075*(i/8)**1.2]]
        sm_.data.vertices.foreach_set('co',[c for v in vs for c in v]);sm_.data.update()
    sh=[n for a,n in SH if f>=a][-1];n1=lambda q:noise(t*1.3,q);amp=(.13*math.exp(-(f-HIT)/4.5) if f>=HIT else 0)+(.07*math.exp(-(f-87)/4) if f>=87 else 0);sk=V((math.sin(f*2.9),0,math.cos(f*3.7)))*amp
    if sh=='wide':p=K(f,(1,(.65,-5.6,1.15)),(36,(.15,-5.0,1.05)));g=K(f,(1,(.75,0,.95)),(36,(.22,0,.90)));ln=34;ro=0
    elif sh=='close':p=K(f,(37,(.62,-1.75,.78)),(50,(.46,-1.50,.80)));g=K(f,(37,(-.36,0,.93)),(50,(-.34,0,.98)));ln=38;ro=-6
    elif sh=='hit':p=K(f,(51,(.25,-3.7,.62)),(HIT,(.30,-3.1,.66),'i'),(HIT+3,(.30,-3.05,.66)),(79,(.85,-4.3,.85),'o'));g=K(f,(51,(.18,0,.98)),(HIT,(.28,0,1.08)),(HIT+3,(.30,0,1.10)),(79,(1.15,0,1.05),'o'));ln=32;ro=5
    else:
        px=opp(f)['pelvis'].x;p=V((px-1.75,-2.15,.50));g=V((px-.22,0,K(f,(80,1.30),(92,.92),(108,.98))));ln=K(f,(80,26.),(92,27.),(108,32.));ro=-4
    cam.data.lens=ln;cam.location=p+sk+V((n1(1),0,n1(4)))*.012;g=g+sk*.6;cam.rotation_euler=((g-cam.location).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(rad(ro+30*amp*math.sin(f*2.1)),3,'Z')).to_euler()
    on_=(HIT-3<=f<=HIT+16) or f>=80 and f<98
    for o,ph,z,y in wl:
        o.hide_render=not on_;o.location=((g.x-4+((ph*8+(18 if f<HIT else -18 if f>=80 else 16)*t)%8)),y,z)
if out=='bake':
    import io
    prev=None
    for f in range(1,N+1):
        upd(f);bpy.context.view_layer.update()
        for F in(H_,OP):
            for b in F.rig.pose.bones:b.rotation_mode='QUATERNION';b.keyframe_insert('location',frame=f);b.keyframe_insert('rotation_quaternion',frame=f)
        r={**{'H'+k:v for k,v in H_.reach.items()},**{'O'+k:v for k,v in OP.reach.items()}};bad={k:round(v,2) for k,v in r.items() if v>1.02}
        if bad:print('OVERREACH',f,bad)
        if HIT-3<=f<=HIT+3:
            d=V((.8,-.12,.58)).normalized();kn=H_.B['hand.R'].translation+H_.B['hand.R'].to_3x3().col[1]*.124;print('fist gap to face (cm)',f,round(((kn-OP.headc).length-R*OP.k)*100,1))
    sys.argv+=['--','--bones','hand.L,hand.R,foot.L,foot.R,head'];exec(open(sys.argv[7]).read(),{'__name__':'m'})
else:
    for f in frames:S.frame_set(f);upd(f);S.render.filepath=f'{out}/{f:04d}.png';bpy.ops.render.render(write_still=True)
