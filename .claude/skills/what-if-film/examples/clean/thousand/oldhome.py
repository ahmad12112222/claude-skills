"""Your house.  A thousand years of things, one lamp, and the last of the daylight.   oldhome.py DIR W H SPP cams.."""
import sys;from sets import *
reset();S=bpy.context.scene;D,W,H,SP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);os.makedirs(D,exist_ok=True);r=np.random.default_rng(8)
GOLD=mat('D69A34',.34,.16,.12,14,coat=.5);WD=mat('6A3A26',.5,.18,.16,5,'woodz',coat=.2);WX=mat('8A5230',.5,.18,.16,5,'woodx',coat=.25);wl=mat('5A2E58',.92,.10,.16,22);CR=mat('E8D6B4',.8,.06,.1,18);RED=mat('9A2A3A',.85,.12,.12,14);ST=mat('9AA2B8',.34,.14,.1,9,coat=.5)
def texm(f):
    m=bpy.data.materials.new('p');m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=.6;i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.abspath(f));t.links.new(i.outputs[0],p.inputs['Base Color']);return m
def quad(v,m):o=obj(v,[(0,1,2,3)],m);u=o.data.uv_layers.new();[setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]
b=Batch(3);[b.box((x+.0,-4+2.3*j+1.15*(i%2),-.02),(.108,1.14,.02),('7A4428','8A5030','6A3A22','945A36')[r.integers(4)],None,.05) for i,x in enumerate(np.arange(-5,5,.22)) for j in range(6)];b.done(mat('FFFFFF',.34,.16,.1,7,'woody',attr=1,coat=.35),bevel=.004)
# back wall (y=3.2) with a big window, left wall (x=-4) with the door, right wall (x=4) shelves
Y=3.2
for c,h in(((-2.6,Y+.1,1.8),(1.5,.1,1.8)),((3.0,Y+.1,1.8),(1.1,.1,1.8)),((.4,Y+.1,.38),(1.5,.1,.38)),((.4,Y+.1,3.35),(1.5,.1,.25))):box(c,h,wl,0)
box((0,Y-.02,.42),(4.1,.03,.42),WX,0);box((0,Y-.05,.86),(4.1,.05,.03),GOLD,.008);box((0,Y-.05,.08),(4.1,.05,.08),WD,.01);box((0,Y-.05,3.52),(4.1,.06,.08),WD,.02)
box((-4.1,0,1.8),(.1,3.4,1.8),wl,0);[(box((-3.98,c,.42),(.03,h,.42),WX,0),box((-3.95,c,.86),(.05,h,.03),GOLD,.008)) for c,h in((-1.35,1.95),(2.65,.66))];box((4.1,0,1.8),(.1,3.4,1.8),wl,0);box((3.98,0,.42),(.03,3.3,.42),WX,0)
box((0,0,3.68),(4.2,3.4,.06),mat('C8A888',.9),0);[box((x,0,3.56),(.11,3.3,.10),WD,.015) for x in(-2.9,-.9,1.1,3.1)]
for q in(-1.1,-.35,.4,1.15,1.9):box((q,Y+.02,1.95),(.035,.05,1.2),CR,.008)
for z in(.78,1.6,2.4,3.12):box((.4,Y+.02,z),(1.53,.043,.035),CR,.008)
box((.4,Y-.08,.76),(1.30,.13,.035),WX,.01)
for sg in(-1,1):
    P=[];k=16
    for j in range(k+1):P+=[(.4+sg*(1.28+.62*j/k),Y-.36+.06*(j%2),.05),(.4+sg*(1.5+.4*j/k),Y-.20+.06*(j%2),3.28)]
    obj(P,[(2*j,2*j+2,2*j+3,2*j+1) for j in range(k)],mat('C2622E',.85,.1,.1,14),smooth=1)
tube([(-1.75,Y-.10,3.32),(2.55,Y-.10,3.32)],.035,GOLD,sp=0)
# outside: a town going to sleep
b=Batch(7)
for i in range(46):
    x=r.uniform(-16,18);y=r.uniform(12,30);h=r.uniform(.8,2.6);c=('3A3468','463C78','54428A','2E2A58')[r.integers(4)];b.box((x,y,h/2-2.2),(r.uniform(.6,1.1),.6,h/2+1),c,None,.05)
    for _ in range(3):b.box((x+r.uniform(-.5,.5),y-.62,-1.7+r.uniform(0,1)*(h-.6)),(.09,.01,.12),'FFD77A')
b.done(mat('FFFFFF',.9,attr=1));
for i in range(30):x=r.uniform(-16,18);y=r.uniform(12,30);h=r.uniform(.2,1.0);obj([(x-1,y-.6,h-1),(x+1,y-.6,h-1),(x+1,y+.6,h-1),(x-1,y+.6,h-1),(x,y,h)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],mat(('5A3A6A','6A4474')[i%2],.9))
w=[obj([(x-.09,y,z-.12),(x+.09,y,z-.12),(x+.09,y,z+.12),(x-.09,y,z+.12)],[(0,1,2,3)],mat('FFCF70',.8,emit=3.)) for x,y,z in zip(r.uniform(-9,11,70),np.full(70,11.5),r.uniform(-1.6,.6,70))]
# the door with four hundred years of pencil marks on its frame
box((-3.99,1.3,1.1),(.04,.52,1.1),mat('3E7A74',.55,.12,.1,8,'woodz',coat=.3),.015);[box((-3.94,1.3+q,z),(.012,.17,h),mat('2F625E',.6),.01) for q in(-.24,.24) for z,h in((.55,.36),(1.55,.40))];lathe((-3.90,.90,1.02),[(.0,-.03),(.035,-.02),(.045,0),(.035,.02),(.0,.03)],GOLD,20)
for c,h in(((-3.96,.70,1.16),(.06,.09,1.16)),((-3.96,1.90,1.16),(.06,.09,1.16)),((-3.96,1.3,2.36),(.07,.72,.08))):box(c,h,CR,.012)
bk=mat('2A1F3A',.9);[box((-3.895,.70+r.uniform(-.01,.01),1.245+r.normal()*.004),(.004,r.uniform(.045,.075),.0035),bk,0) for _ in range(26)];[box((-3.895,.66,z),(.003,.025,.002),bk,0) for z in np.linspace(.9,1.6,15)]
# a throne with the washing on it
def throne(x,y,a):
    M=Rz(a);P=lambda *q:A(x,y,0)+M@A(*q);box(P(0,0,.24),(.40,.36,.24),WD,.02,M);rb(P(0,-.02,.52),(.34,.32,.07),.05,RED,M);box(P(0,.34,.95),(.42,.06,.95),GOLD,.03,M);rb(P(0,.27,1.05),(.30,.04,.48),.04,RED,M);[box(P(q,-.02,.72),(.06,.36,.05),GOLD,.02,M) for q in(-.42,.42)];[lathe(P(q,-.36,.72),[(0,-.07),(.06,-.04),(.075,0),(.06,.04),(0,.07)],GOLD,20) for q in(-.42,.42)]
    for i in range(5):t=(i-2)*.19;obj([P(t-.08,.33,1.88),P(t+.08,.33,1.88),P(t,.33,2.10+.10*(i==2))],[(0,1,2)],GOLD);lathe(P(t,.33,2.12+.10*(i==2)),[(0,-.04),(.04,0),(0,.04)],mat(('D8344A','3E86D8')[i%2],.2,coat=1.),14)
    for dx,dz,c,s in((-.16,.63,'E8E2F0',.16),(.10,.66,'7AB8D8',.15),(-.02,.76,'F2C14E',.13)):rb(P(dx,-.05,dz),(s,s*.9,.06),.05,mat(c,.95,.15,.4,7),M@Rz(dx*90))
throne(-2.75,2.35,24)
# a suit of armour wearing a bobble hat
def armour(x,y,a):
    M=Rz(a);P=lambda *q:A(x,y,0)+M@A(*q);box(P(0,0,.05),(.26,.22,.05),WD,.01);[lathe(P(q,0,.10),[(.07,0),(.06,.05),(.055,.30),(.075,.36),(.065,.42),(.085,.72)],ST,20) for q in(-.10,.10)];lathe(P(0,0,.80),[(.17,0),(.15,.10),(.21,.34),(.20,.48),(.09,.55)],ST,28);[lathe(P(q,0,1.20),[(.0,.10),(.09,.06),(.10,0),(.05,-.06)],ST,18) for q in(-.24,.24)];[tube([P(q,0,1.18),P(q*1.18,-.02,.95),P(q*1.05,-.10,.76)],[.05,.045,.05],ST) for q in(-.24,.24)];lathe(P(0,0,1.36),[(.10,0),(.14,.06),(.14,.20),(.10,.30),(.0,.34)],ST,26);box(P(0,-.135,1.49),(.10,.02,.012),mat('1A1430',.9),.004,M)
    lathe(P(0,0,1.575),[(.155,0),(.16,.05),(.15,.06),(.13,.15),(.06,.21),(0,.22)],mat('D8344A',.95,.2,.6,30),24);lathe(P(0,0,1.80),[(0,-.05),(.055,0),(0,.05)],mat('F7F2E6',.95,.3,1.,30),16)
armour(2.75,2.55,-18)
# shelves all the way up the right wall
for z in(.95,1.42,1.90,2.40,2.90):box((3.80,.1,z),(.20,1.75,.02),WX,.006)
for y in(-1.65,.1,1.85):box((3.80,y,1.9),(.20,.025,1.05),WD,.006)
for z in(.97,1.44,1.92,2.42):
    y=-1.58
    while y<1.75:
        k=r.random()
        if k<.72:t=r.uniform(.03,.06);h=r.uniform(.22,.36);box((3.76,y+t/2,z+h/2),(.13,t/2*.94,h/2),mat(('8A2A3A','2F6A6A','B8823A','3A4A86','5A7A3A','A8522E','6A3A6A')[r.integers(7)],.7,.12,.1,20),.004,Rx(r.uniform(-3,3)));y+=t+.004
        elif k<.86:lathe((3.72,y+.09,z),[(.05,0),(.08,.06),(.07,.14),(.03,.18),(.04,.23)],mat(('3E8AB0','D8703E','E8D6B4')[r.integers(3)],.35,.1,.05,12,coat=.6),22);y+=.20
        else:y+=.12
lathe((3.72,.95,2.92),[(.10,0),(.03,.03),(.02,.10)],GOLD,20);lathe((3.72,.95,3.16),[(.17*math.sin(a) if 0<a<3.14 else .001,-.17*math.cos(a)) for a in np.linspace(0,3.1416,18)],mat('3E86B0',.4,.5,.1,7,coat=.5),28)
# table, lamp, rug, chair, a long clock, pictures
lathe((.55,.75,0),[(.24,0),(.24,.04),(.06,.08),(.05,.60),(.16,.68)],WD,28);lathe((.55,.75,.68),[(.72,0),(.74,.02),(.74,.045),(.72,.055)],WX,48)
rug=Batch(2);[rug.add([(x,y,.004),(x+.18,y,.004),(x+.18,y+.18,.004),(x,y+.18,.004)],[(0,1,2,3)],('A83A44','D8963E','3A4A86','A83A44')[(int((x+5)/.18)+int((y+5)/.18)*2)%4] if (x*x/3.4+(y-.6)**2/1.5)<1 else '5A2432') for x in np.arange(-2.1,2.1,.18) for y in np.arange(-.9,2.1,.18) if (x*x/4.0+(y-.6)**2/1.9)<1];rug.done(mat('FFFFFF',.95,.2,.5,30,attr=1))
lathe((-1.62,1.95,0),[(.17,0),(.17,.03),(.025,.06),(.022,1.45)],GOLD,24);lampshade((-1.62,1.95,1.42),.30,.32,'FFC870',2.2)
box((3.0,-2.0,1.05),(.24,.18,1.05),WD,.02);lathe((2.99,-2.0,1.74),[(.16,0),(.16,.01)],CR,30,Rx(0))
T='../th/'
def fr(x,z,w,h,f):
    y=Y-.05;quad([(x-w/2,y-.05,z-h/2),(x+w/2,y-.05,z-h/2),(x+w/2,y-.05,z+h/2),(x-w/2,y-.05,z+h/2)],texm(f));t=.05
    for cx,cz,hx,hz in((x,z+h/2+t/2,w/2+t,t/2),(x,z-h/2-t/2,w/2+t,t/2),(x-w/2-t/2,z,t/2,h/2-.002),(x+w/2+t/2,z,t/2,h/2-.002)):box((cx,y-.035,cz),(hx,.035,hz),GOLD,.008)
fr(-3.35,2.55,.50,.66,T+'lady.png');fr(-2.55,2.72,.78,.50,T+'hills.png');fr(3.15,2.75,.70,.50,T+'ship.png');plant((3.35,1.95,0),1.1,'3A6A8A',4)
rb((-2.9,-.6,.22),(.34,.30,.20),.06,mat('7A4A2E',.6,.2,.2,8));box((-2.9,-.6,.44),(.35,.31,.03),WX,.01);[box((-2.9+q,-.6,.25),(.02,.315,.21),GOLD,.004) for q in(-.2,.2)]
light((70,0,150),2.2,('40307E','F08A5A'),.62,3.0,'FF9A5A')
def area(p,e,s,c):l=bpy.data.lights.new('f','POINT');l.energy=e;l.shadow_soft_size=s;l.color=lin(c)[:3];o=bpy.data.objects.new('f',l);o.location=p;S.collection.objects.link(o)
area((-1.62,1.85,1.34),95,.16,'FFB860');area((.2,-2.2,2.9),70,.9,'E8A8C0');area((2.6,-.6,2.6),55,.5,'FFC078')
CAMS=dict(W=((-1.7,-3.0,1.60),(.75,1.9,1.18),24,None,8),G=((-.15,-.55,1.02),(.72,1.75,1.03),42,1.5,2.4),I=((1.7,-1.5,1.38),(-1.5,2.4,1.45),36,2.2,2.2),R=((-1.1,-1.3,1.30),(2.6,1.5,1.45),36,2.2,2.2),D=((-2.5,.35,1.30),(-3.95,.95,1.24),48,1.4,3.5),L=((-.9,-2.2,.45),(.6,1.6,1.1),26,None,8))
for k in sys.argv[5:]:e,g,l,f,ap=CAMS[k];shoot(e,g,l,f'{D}/{k}.png',W,H,SP,f,ap);print(k,'painted',flush=True)
