"""The town museum, second floor.  One long wall of gold frames running away, tall windows opposite, a waxed floor.    museum.py DIR W H SPP cams.."""
import sys;from sets import *
reset();S=bpy.context.scene;D,W,H,SP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);os.makedirs(D,exist_ok=True);r=np.random.default_rng(5)
X0,X1,Y0,Y1,HT=-9.,6.2,-4.2,4.0,4.2    # paintings on y=Y1, windows on y=Y0, end wall at x=X1
def texm(f):
    m=bpy.data.materials.new('p');m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=.55;i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.abspath(f));t.links.new(i.outputs[0],p.inputs['Base Color']);return m
def quad(v,m):o=obj(v,[(0,1,2,3)],m);u=o.data.uv_layers.new();[setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];return o
GOLD=mat('D69A34',.34,.16,.12,14,'',met=.0,coat=.5);GD2=mat('A86E22',.4,.1,.1,14,coat=.3);wall=mat('2F6F70',.92,.10,.16,26);wal2=mat('8A3340',.92,.10,.16,26);WD=mat('5E3222',.42,.16,.14,5,'woodz',coat=.35);WD2=mat('7A4630',.42,.16,.14,5,'woodx',coat=.35);CR=mat('F0E2C6',.8,.05,.08,20)
# floor: herringbone, each board its own shade
b=Batch(3);w_,l_=.20,.80;cols=('B9763E','C98A4E','A8652F','D09858','9C5A2A');R=(Rz(45),Rz(-45));d=w_*2*math.sqrt(2)/1.
for i in range(-34,34):
    for j in range(-17,17):
        for k in(0,1):
            x=i*w_*math.sqrt(2)*.5*2+(k*l_*.3536*2*.5);y=j*l_*math.sqrt(2)*.5*1.+(0 if k else 0)
            c=A(i*w_*math.sqrt(2)+k*(l_/2+w_/2)*.7071*0+(.2828 if k else -.2828),j*l_*.7071*2+((i%8)*0),-.02)
b=Batch(3)
s2=math.sqrt(2);st=w_*s2;col_w=l_/s2
for a in range(int((X1-X0)/col_w)+3):    # columns of slanted boards, leaning left then right
    x=X0+(a-.5)*col_w;sg=1 if a%2 else -1
    for j in range(int((Y1-Y0)/st)+8):
        y=Y0-1+j*st;q=[A(x,y,0),A(x+col_w,y+sg*col_w,0),A(x+col_w,y+sg*col_w+st,0),A(x,y+st,0)]
        if max(p[1] for p in q)<Y0-.3 or min(p[1] for p in q)>Y1+.1:continue
        g=.006;c=sum(q)/4;q=[c+(p-c)*(1-g/ .2) for p in q];b.add(q,[(0,1,2,3)],cols[r.integers(5)],.05)
fm=mat('FFFFFF',.20,.10,.05,8,'woodx',attr=1,coat=.55);o=b.done(fm);box(((X0+X1)/2,0,-.03),((X1-X0)/2+.5,(Y1-Y0)/2+.5,.027),mat('5A3018',.5),0)
# walls
def panel(a,bb,axis):   # wood below, colour above, gold line between
    (x0,y0),(x1,y1)=a,bb;cx,cy=(x0+x1)/2,(y0+y1)/2;L=max(abs(x1-x0),abs(y1-y0))/2;hx=(lambda t,z:(L,t,z)) if axis=='x' else (lambda t,z:(t,L,z));return cx,cy,hx
n=A(0,-1,0)
box((-1.4,Y1+.1,HT/2),(7.8,.1,HT/2),wall,0);box((-1.4,Y1-.02,.55),(7.8,.03,.55),WD,0);box((-1.4,Y1-.05,1.12),(7.8,.05,.035),GOLD,.01);box((-1.4,Y1-.05,.10),(7.8,.05,.10),WD2,.01);box((-1.4,Y1-.06,HT-.10),(7.8,.07,.10),CR,.02);box((-1.4,Y1-.045,HT-.28),(7.8,.03,.02),GOLD,0)
for i in range(11):box((X0+.8+1.42*i,Y1-.055,.60),(.56,.012,.33),WD2,.01)
box((X1+.1,0,HT/2),(.1,4.3,HT/2),wal2,0);box((X1-.02,0,.55),(.03,4.3,.55),WD,0);box((X1-.05,0,1.12),(.05,4.3,.035),GOLD,.01);box((X1-.05,0,.10),(.05,4.3,.10),WD2,.01);box((X1-.06,0,HT-.10),(.07,4.3,.10),CR,.02)
for i in range(6):box((X1-.055,-3.4+1.36*i,.60),(.012,.54,.33),WD2,.01)
# a tall doorway in the end wall with a darker room beyond
box((X1-.07,2.35,1.45),(.06,.74,1.45),WD2,.02);box((X1-.11,2.35,1.38),(.05,.60,1.36),mat('2A1B30',.9),0);box((X1-.12,2.35,2.98),(.08,.86,.10),GOLD,.02)
# ceiling with beams
box((-1.4,0,HT+.06),(7.8,4.3,.06),mat('E6D2B0',.9,.05,.05,20),0);[box((x,0,HT-.08),(.10,4.2,.09),WD,.01) for x in np.arange(-8,6.2,2.1)]
# window wall: piers, glass, curtains.  the sun comes through onto the floor
WX=(-7.0,-4.0,-1.0,2.0,5.0)
for i,x in enumerate(WX):
    lo=(WX[i-1]+.72 if i else X0);box(((lo+x-.72)/2,Y0-.1,HT/2),((x-.72-lo)/2,.1,HT/2),wall,0);box((x,Y0-.1,.35),(.72,.1,.35),WD,0);box((x,Y0-.1,HT-.28),(.72,.1,.28),wall,0)
    for q in(-.72,0,.72):box((x+q,Y0-.06,2.3),(.035,.05,1.64),CR,.008)
    for z in(.72,1.75,2.78,3.9):box((x,Y0-.06,z),(.74,.05,.035),CR,.008)
    for sg in(-1,1):
        P=[];k=14
        for j in range(k+1):P+=[(x+sg*(.60+.40*j/k),Y0+.10+.055*(j%2),.06),(x+sg*(.74+.24*j/k),Y0+.10+.055*(j%2),3.95)]
        obj(P,[(2*j,2*j+2,2*j+3,2*j+1) for j in range(k)],mat('B8323E',.85,.10,.1,14),smooth=1)
    tube([(x-1.05,Y0+.14,3.98),(x+1.05,Y0+.14,3.98)],.03,GOLD,sp=0)
box((X0-.1,0,HT/2),(.1,4.3,HT/2),wal2,0);box((X0+.02,0,.55),(.03,4.3,.55),WD,0);box((X0+.05,0,1.12),(.05,4.3,.035),GOLD,.01);box((X0+.06,0,HT-.10),(.07,4.3,.10),CR,.02);box((X0+.09,-.2,1.45),(.06,.95,1.45),WD2,.02);box((X0+.13,-.2,1.38),(.05,.80,1.34),mat('3A2436',.9),0);box((5.95,Y0-.1,HT/2),(.25,.1,HT/2),wall,0)
# the trees and roofs you can see outside
for i,x in enumerate(np.arange(-16,12,2.2)):lathe((x,Y0-9-(i%3),-1.5),[(.01,0),(1.3,.4),(1.7,1.6),(1.2,2.9),(.01,3.4)],mat(('5A9A42','6BAE4E','4C8A3C')[i%3],.95,.4,.8,7),18)
for i,x in enumerate(np.arange(-18,14,3.1)):box((x,Y0-15,0),(1.4,1,2.6+.5*(i%3)),mat(('E8C49A','D89A7E','F0DDB6')[i%3],.9),0);obj([(x-1.6,Y0-13.9,2.6+.5*(i%3)),(x+1.6,Y0-13.9,2.6+.5*(i%3)),(x+1.2,Y0-15,4.2+.5*(i%3)),(x-1.2,Y0-15,4.2+.5*(i%3))],[(0,1,2,3)],mat('B8583E',.9))
# the pictures
def pic(x,z,h,f,rat,lab=1):
    w=h*rat;y=Y1-.05;t=.085+.02*h;v=[(x-w/2,y-.05,z-h/2),(x+w/2,y-.05,z-h/2),(x+w/2,y-.05,z+h/2),(x-w/2,y-.05,z+h/2)];quad(v,texm(f))
    for k,(rw,ry) in enumerate(((t,.10),(t*.42,.125))):
        q=rw if k==0 else t*.42;o_=0 if k==0 else t*.58;m=GOLD if k==0 else GD2
        for cx,cz,hx,hz in((x,z+h/2+o_+q/2,w/2+o_+q,q/2),(x,z-h/2-o_-q/2,w/2+o_+q,q/2),(x-w/2-o_-q/2,z,q/2,h/2+o_-.004),(x+w/2+o_+q/2,z,q/2,h/2+o_-.004)):box((cx,y-ry/2,cz),(hx,ry/2,hz),m,.008)
    if lab:box((x,y-.06,z-h/2-t-.12),(.17,.02,.05),GOLD,.006)
def sconce(x):
    box((x,Y1-.07,2.45),(.05,.02,.13),GOLD,.01)
    for q in(-.13,.13):tube([(x,Y1-.09,2.40),(x+q*.7,Y1-.16,2.36),(x+q,Y1-.16,2.46)],.014,GOLD);lathe((x+q,Y1-.16,2.46),[(.045,0),(.075,.17)],mat('FFF0C4',.8,emit=2.4),24,cap=0)
T='../th/'
pic(-7.2,2.45,1.25,T+'hills.png',1300/820);pic(-4.85,2.45,1.5,T+'lady.png',820/1060);pic(-2.9,2.40,1.15,T+'ship.png',1.375);pic(-.15,2.42,1.78,T+'boy.png',900/1120);pic(2.35,2.45,1.62,T+'godfrey.png',1000/1240);pic(4.6,2.40,1.0,T+'fruit.png',9/7)
for x in(-5.95,-3.95,-1.55,1.15,3.6):sconce(x)
# the vase's stand, and brass posts with a red rope
def stand(x,y):box((x,y,.46),(.25,.25,.46),mat('F0E6D4',.55,.06,.08,8,coat=.2),.012);box((x,y,.95),(.30,.30,.035),mat('D8C8AE',.5,.06,.08,8,coat=.2),.012);box((x,y,.05),(.31,.31,.05),mat('D8C8AE',.5,.06,.08,8),.012);box((x-.252*0,y-.256,.62),(.12,.008,.05),GOLD,.004)
stand(1.35,1.05)
def post(x,y):lathe((x,y,0),[(.15,0),(.15,.02),(.05,.045),(.022,.07),(.022,.86),(.04,.88),(.045,.92),(.025,.96),(.001,.98)],GOLD,28)
def rope(a,b_):P=[A(*a,.86)+(A(*b_,.86)-A(*a,.86))*u-A(0,0,.20*math.sin(math.pi*u)) for u in np.linspace(0,1,12)];tube(P,.022,mat('B8242E',.8,.1,.2,30))
PO=[(-5.9,3.05),(-4.5,3.05),(-3.1,3.05)];[post(*p) for p in PO];[rope(a,b_) for a,b_ in zip(PO,PO[1:])];PO=[(3.3,3.0),(4.6,3.0),(5.7,3.0)];[post(*p) for p in PO];[rope(a,b_) for a,b_ in zip(PO,PO[1:])]
rb((-5.0,-.9,.42),(1.0,.30,.07),.05,mat('8A2A36',.8,.1,.1,14));[box((-5+q,-.9+p,.18),(.035,.035,.18),WD,.006) for q in(-.85,.85) for p in(-.2,.2)]
# a case with a helmet at the far end
box((5.35,-1.6,.42),(.42,.62,.42),WD,.015);box((5.35,-1.6,.87),(.45,.65,.03),GOLD,.01);lathe((5.35,-1.6,.95),[(.20,0),(.22,.08),(.20,.24),(.12,.36),(.01,.42)],mat('9AA2B4',.35,.1,.1,10,coat=.4),30);plant((5.7,-3.6,0),1.5,'3A6A8A',3);plant((-8.3,3.3,0),1.5,'C8703E',5)
light((54,0,-24),8.5,('7CC0F0','E4F2FA'),1.15,1.0,'FFD696')     # sun in through the windows, towards the pictures
l=bpy.data.lights.new('f','AREA');l.energy=190;l.size=7;l.color=lin('FFE0B4')[:3];o=bpy.data.objects.new('f',l);o.location=(-1,0,3.9);S.collection.objects.link(o)
CAMS=dict(A=((-3.6,-3.1,1.55),(2.0,2.1,1.32),25,None,8),P=((-.9,-2.0,1.50),(.05,4.0,1.72),27,None,8),K=((-2.2,-1.6,1.45),(2.2,3.6,1.62),42,2.2,1.6),F=((1.6,3.3,1.62),(-2.2,-2.4,1.18),25,None,8),L=((-.9,-1.6,.34),(1.7,1.6,.86),27,None,8),V=((.45,-.9,1.16),(1.55,2.4,1.10),45,2.1,2.0),Q=((3.6,-2.2,1.5),(-2.6,3.4,1.5),27,None,8))
for k in sys.argv[5:]:e,g,l,f,ap=CAMS[k];shoot(e,g,l,f'{D}/{k}.png',W,H,SP,f,ap);print(k,'painted',flush=True)
