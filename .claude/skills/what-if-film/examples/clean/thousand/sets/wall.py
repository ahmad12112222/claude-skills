"""The church wall at the end of the day, with the car park on the other side of the road.   wall.py DIR W H SPP cams.."""
from skul import *
S=start();r=np.random.default_rng(7);SN=mat('C8B898',.95,.25,.8,7);SD=mat('A89A84',.95,.25,.8,7);box((0,6,-.05),(20,12,.05),mat('7AB852',.95,.28,.5,40),0);box((0,-3.5,-.02),(20,2.5,.035),mat('D8C4A8',.9,.12,.3,9),0);box((0,-9.2,-.06),(20,3.4,.03),mat('6A6678',.9,.10,.3,10),0)
b=Batch(4)
for j in range(5):
    x=-9.
    while x<9:
        w=r.uniform(.22,.42);
        if not(1.9<x+w<3.5):b.box((x+w,0,.10+.19*j),(w-.012,.19+r.uniform(-.02,.02),.088),('C8B898','B8A888','D4C6A6','AE9E82')[r.integers(4)],None,.05)
        x+=2*w
b.done(mat('FFFFFF',.95,.15,.5,10,attr=1),bevel=.028,seg=2)
for x0,x1 in((-9,1.85),(3.5,9)):box(((x0+x1)/2,0,1.0),((x1-x0)/2,.26,.055),mat('DCCEB0',.9,.15,.5,8),.02)
for x in(1.95,3.4):box((x,0,.75),(.20,.24,.75),SN,.03);lathe((x,0,1.5),[(.22,0),(.20,.08),(.0,.26)],SD,4,Rz(45))
[tube([(3.28+.0*i-.02,.1+.16*i,.15),(3.28-.02,.1+.16*i,1.15)],.014,DK,sp=0) for i in range(8)];[tube([(3.26,.05,z),(3.26,1.3,z)],.016,DK,sp=0) for z in(.25,1.05)]
# the church
box((-4.2,10,2.0),(3.2,1.8,2.0),SN,0);[obj([(-7.6,8.0,3.95),(-.8,8.0,3.95),(-.8,10,6.0),(-7.6,10,6.0)],[(0,1,2,3)],mat('7A6A8A',.85,.25,.6,14))];box((.1,9.6,2.9),(1.15,1.15,2.9),SN,0);lathe((.1,9.6,5.8),[(1.75,0),(1.2,.6),(.3,3.0),(0,4.2)],mat('7A6A8A',.85,.25,.6,14),4,Rz(45))
for x in(-6.6,-5.1,-3.6,-2.1):v=[(x-.34,8.17,1.2),(x+.34,8.17,1.2)]+[(x+.34*math.cos(t),8.17,2.5+.62*math.sin(t)) for t in np.linspace(0,math.pi,14)];obj(v,[tuple(range(16))[::1]],mat(('F6B04A','E8703E','6AA0D8','F6D46A')[int(x*2)%4],.3,emit=1.2))
box((.1,8.43,.95),(.5,.03,.95),mat('7A4E34',.6,.1,.1,8,'woodz'),.01);lathe((.1,8.42,4.3),[(0,-.03),(.5,-.03),(.5,.03),(0,.03)],mat('FBF6E8',.5),30,Rx(90))
def grave(x,y,h,s,txt_):
    v=[(x-.30*s,y,0),(x+.30*s,y,0)]+[(x+.30*s*math.cos(t),y,h-.3*s+.30*s*math.sin(t)) for t in np.linspace(0,math.pi,14)];n=len(v);v2=v+[(a,b_+.13,c) for a,b_,c in v];obj(v2,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat('B8B4BC',.95,.25,.8,8))
    for k,q in enumerate(txt_):t=bpy.data.curves.new('t','FONT');t.body=q;t.size=(.15 if k==0 else .085)*s;t.align_x='CENTER';o=bpy.data.objects.new('t',t);o.location=(x,y-.006,h-.36*s-.17*s*k);o.rotation_euler=(math.pi/2,0,0);t.extrude=.003;t.materials.append(mat('5A5468',.95));bpy.context.scene.collection.objects.link(o)
for x,y,h,s,q in((-2.7,2.3,.92,1.15,('INKU','1191')),(-1.75,2.9,.95,1.15,('INKU','1348')),(-.80,2.4,1.02,1.2,('INKU','1642')),(.20,2.9,1.10,1.25,('INKU','1890','much missed')),(-5.0,3.2,.9,1.,('',)),(-6.3,2.4,.8,1.,('',)),(4.8,3.1,.95,1.,('',)),(6.2,2.5,.85,1.,('',))):grave(x,y,h,s,q)
tree(5.6,6.5,0,4.4,1.7,3,('6CA04E','84B45A','587A44'));tree(-9,5.5,0,4.0,1.5,5)
# across the road: a great many parked cars
for j in range(3):[car(-9+2.1*i,-8.0-2.0*j,('D8443A','F4F0E8','3E7AC0','E8B03A','4E9A5E','8A5AB0')[(i*2+j)%6],90) for i in range(10)]
for x in(-6,0,6):tube([(x,-7.0,0),(x,-7.0,3.4),(x,-7.5,3.6)],.05,DK,sp=0);lathe((x,-7.6,3.55),[(0,.0),(.16,.02),(.10,.10)],mat('FFE8B0',.4,emit=5),16)
box((3.2,-6.6,1.9),(.42,.03,.42),mat('2A6AC0',.5,emit=.4),.02);box((3.2,-6.6,.75),(.04,.04,.75),DK,0);t=bpy.data.curves.new('t','FONT');t.body='P';t.size=.7;t.align_x='CENTER';t.align_y='CENTER';o=bpy.data.objects.new('t',t);o.location=(3.2,-6.56,1.9);o.rotation_euler=(math.pi/2,0,math.pi);t.materials.append(mat('FFFFFF',.5,emit=1.));bpy.context.scene.collection.objects.link(o)
light((68,0,-62),4.6,('7A7AC8','FFC08A'),.95,1.2,'FFB070')
go(dict(W=((-1.5,-5.6,1.45),(-.9,2.2,1.45),30,None,8),G=((-1.25,-.55,1.95),(-1.25,2.7,.62),30,None,8),P=((-1.2,3.9,1.75),(-.4,-7.5,.95),28,None,8),C=((-.9,-3.2,1.25),(-1.1,4.0,1.35),38,2.8,2.4)))
