"""Hobbleton School from the gate, on a Monday morning.   front.py DIR W H SPP cams.."""
from skul import *
S=start();r=np.random.default_rng(3)
gr=mat('8ACB5A',.95,.28,.5,40);box((0,12,-.06),(30,26,.05),gr,0);box((0,5.6,-.02),(1.7,12.85,.03),mat('E4CFA4',.95,.15,.3,10),0);box((0,-9.5,-.01),(30,2.2,.02),mat('D8C8B0',.9,.1,.2,9),0)
BR=mat('C8644A',.9,.16,.35,16);BR2=mat('D87A5A',.9,.1,.2,16);RF=mat('5A5A80',.85,.25,.6,14);GL=mat('7AB4D4',.15,.1,.02,6,coat=.9);Y=15.
def bricks(x0,x1,y,z0,z1,seed=1):
    q=np.random.default_rng(seed);b=Batch(seed);s,hh=.42,.17
    for j in range(int((z1-z0)/hh)):
        for i in range(-1,int((x1-x0)/s)+1):
            a=x0+(i+.5*(j%2))*s;c0,c1=max(x0,a+.012),min(x1,a+s-.012)
            if c1-c0>.05:b.box(((c0+c1)/2,y-.02,z0+(j+.5)*hh),((c1-c0)/2,.03,hh/2-.012),('C8644A','D0704E','BC5840','DA7E5C')[q.integers(4)],None,.05)
    b.done(mat('FFFFFF',.85,.08,.15,20,attr=1),bevel=.006,seg=1)
def win(x,z,w=.62,h=1.05,arch_=0,y=Y-.06):
    box((x,y,z),(w+.10,.06,h+.10),CR,.015);box((x,y-.05,z),(w,.03,h),GL,0);[box((x+q,y-.09,z),(.03,.02,h),CR,.004) for q in(-w/3,w/3)];box((x,y-.085,z+h*.25),(w,.018,.03),CR,.004);box((x,y-.12,z-h-.10),(w+.18,.12,.06),CR,.01)
    if arch_:
        v=[(x+(w+.10)*math.cos(t),y-.06,z+h+.08+(w*.75)*math.sin(t)) for t in np.linspace(0,math.pi,18)];obj(v,[tuple(range(18))[::-1]],CR);v=[(x+w*.86*math.cos(t),y-.10,z+h+.08+(w*.60)*math.sin(t)) for t in np.linspace(0,math.pi,18)];obj(v,[tuple(range(18))[::-1]],GL)
for x0,x1,h in((-11,-3,6.2),(3,11,6.2),(-3,3,7.2)):
    yy=Y if abs(x0)>3.5 or x0==3 else Y-.5
    box(((x0+x1)/2,yy+2,h/2),((x1-x0)/2,2,h/2),BR,0);bricks(x0,x1,yy,0,h,int(x0)+20);box(((x0+x1)/2,yy-.06,h-.06),((x1-x0)/2+.1,.14,.10),CR,.02);box(((x0+x1)/2,yy-.06,3.35),((x1-x0)/2,.07,.07),CR,.01);box(((x0+x1)/2,yy-.06,.25),((x1-x0)/2,.08,.25),mat('B8AE98',.95,.2,.5,6),.01)
for x0,x1 in((-11.2,-2.9),(2.9,11.2)):obj([(x0,Y-.35,6.15),(x1,Y-.35,6.15),(x1,Y+2,8.4),(x0,Y+2,8.4)],[(0,1,2,3)],RF);[box((x,Y+1.2,8.4),(.28,.28,.9),BR2,.02) for x in(x0+1.6,x1-1.6)]
obj([(-3.2,Y-.85,7.15),(3.2,Y-.85,7.15),(0,Y-.85,9.3)],[(0,1,2)],CR);obj([(-2.7,Y-.90,7.3),(2.7,Y-.90,7.3),(0,Y-.90,9.05)],[(0,1,2)],BR2);obj([(-3.3,Y-.95,7.1),(0,Y-.95,9.45),(0,Y+3,9.45),(-3.3,Y+3,7.1)],[(0,1,2,3)],RF);obj([(3.3,Y-.95,7.1),(0,Y-.95,9.45),(0,Y+3,9.45),(3.3,Y+3,7.1)],[(0,1,2,3)],RF);clock(0,Y-.96,7.95,.52,t=(8,50))
box((0,Y+.8,10.1),(.75,.75,1.0),CR,.03);[box((a,Y+b,10.1),(.42,.04,.62) if b<.5 else (.04,.42,.62),DK,0) for a,b in((0,.02),)];lathe((0,Y+.8,11.1),[(1.15,0),(.80,.35),(.28,1.0),(.05,1.6),(.03,2.2),(0,2.25)],RF,4,Rz(45));lathe((0,Y+.05,9.72),[(.30,0),(.24,.14),(.18,.40),(.05,.52),(0,.54)],GOLD,24)
for x in(-9.6,-7.7,-5.8,-4.1,4.1,5.8,7.7,9.6):win(x,1.95,.60,1.0);win(x,4.75,.60,.95,1)
for x in(-1.9,1.9):win(x,1.95,.52,1.0,0,Y-.56);win(x,4.75,.55,1.0,1,Y-.56)
win(0,4.9,.72,1.0,1,Y-.56)
st=mat('D8CBB0',.9,.12,.4,8);box((0,Y-.60,1.55),(1.15,.10,1.55),st,.03);box((0,Y-.72,1.38),(.82,.05,1.36),mat('2F7A74',.45,.1,.1,8,'woodz',coat=.4),.01);box((0,Y-.78,1.38),(.02,.02,1.34),DK,0);[box((q*.40,Y-.78,1.75),(.26,.02,.62),mat('FFE9B0',.3,emit=.7),.008) for q in(-1,1)];[box((0,Y-1.1-.30*i,.24-.08*i),(1.5+.16*i,.30,.08),st,.02) for i in range(3)];box((0,Y-.74,3.12),(1.75,.06,.24),mat('2A3A66',.7),.01)
def txt(s,x,y,z,sz,c):t=bpy.data.curves.new('t','FONT');t.body=s;t.size=sz;t.align_x='CENTER';t.align_y='CENTER';o=bpy.data.objects.new('t',t);o.location=(x,y,z);o.rotation_euler=(math.pi/2,0,0);t.extrude=.004;t.materials.append(mat(c,.5,emit=.15));bpy.context.scene.collection.objects.link(o)
txt('HOBBLETON SCHOOL',0,Y-.81,3.18,.27,'F6D46A');txt('1563',0,Y-.81,2.96,.14,'FBF2DE')
# the wall, the gate, trees, flowerbeds, a bike rack
for q in(-1,1):
    box((q*9.2,-5.6,.45),(6.9,.14,.45),BR,0);bricks(min(q*2.3,q*16),max(q*2.3,q*16),-5.75,0,.90,q+5);box((q*9.2,-5.6,.94),(6.95,.20,.05),CR,.015);[tube([(q*(2.7+.34*i),-5.6,.98),(q*(2.7+.34*i),-5.6,1.75)],.016,DK,sp=0) for i in range(38)];tube([(q*2.4,-5.6,1.62),(q*16,-5.6,1.62)],.018,DK,sp=0)
    box((q*2.1,-5.6,1.15),(.26,.26,1.15),BR,0);bricks(q*2.1-.26,q*2.1+.26,-5.87,0,2.3,q+9);box((q*2.1,-5.6,2.34),(.34,.34,.07),CR,.02);lathe((q*2.1,-5.6,2.41),[(.06,0),(.10,.05),(.22*1,.20),(.24,.30),(.18,.44),(0,.52)],CR,26)
    for i,(x,y,h,s_) in enumerate(((4.6,-2.5,3.6,1.3),(8.6,2.5,3.8,1.45),(12.6,-1.,3.5,1.35),(6.2,9.,3.4,1.2),(13.5,9.5,4.2,1.6))):tree(q*x,y,0,h,s_,i+(3 if q>0 else 0),('6CBB4E','8ACC52','58A844') if i%3 else ('E8A83A','F0BC4A','DE9430'))
    for i in range(7):x,y=q*2.3,-4+2.3*i;blob((x,y,.16),.34,('58A844','6CBB4E')[i%2],sd=i);P=[A(x+r.uniform(-.3,.3),y+r.uniform(-.3,.3),.40+r.uniform(0,.08)) for _ in range(14)];[lathe(p,[(0,-.02),(.05,0),(0,.04)],mat(('F0587A','F6D04A','FFFFFF','E8783A')[k%4],.8),8) for k,p in enumerate(P)]
sunroom((52,0,38),5.6,1.0)
go(dict(A=((1.4,-15.5,1.55),(-.1,4.5,3.05),27,None,8),B=((-1.9,4.2,1.35),(.35,14.5,2.35),30,None,8)))
