"""The clothes shop: a rail of coats, the changing rooms, and the window from the street.   shop.py DIR SPP cam:W:H .."""
from sets import *;import time
reset();S=bpy.context.scene;light((55,0,-25),3.4,('CFE8F4','F4F4EA'),.95);al=lambda p,e,c='FFF0D8',s=1.6,r=None:(lambda l,o:(setattr(l,'energy',e),setattr(l,'size',s),setattr(l,'color',lin(c)[:3]),setattr(o,'location',p),r and setattr(o,'rotation_euler',r),S.collection.objects.link(o)))(*(lambda l:(l,bpy.data.objects.new('a',l)))(bpy.data.lights.new('a','AREA')))
CO=('E2463E','F2B632','3E78C8','3FA06A','8A5AC0','F08AA8','E8783A','2F9AA8','C8A070','5A5F9A')
def coat(c,col,rot=0,L=.95,k=0):
    c=A(*c);R=Rz(rot);m=mat(col,.88,.08,.22,40);rb(c+A(0,0,-L/2),(.09,.21,L/2),.075,m,R);[rb(c+R@A(.02,q*.235,-.36),(.06,.055,.34),.05,m,R@Rx(q*5)) for q in(-1,1)];[lathe(c+R@A(.095,.03,-.24-.15*i),[(.001,.008),(.016,.006),(.018,0)],mat('FBF4E6',.4),12,R@Ry(90),cap=0) for i in range(4)] if k else 0;tube([c+A(0,0,.02),c+A(0,0,.10)],.008,mat('8A8A98',.3,met=.8),sp=0)
wt=WH();oak=mat('B8793F',.45,.2,.12,7,'woodx',coat=.3)
# --- the shop floor (inside): x -6..6, y -3..4
boards(-7.2,7.2,-4,4.2,('D9A868','CF9A58','E0B478','C68E4C'),seed=2);wl=mat('F6D9A0',.85,.05,.10,5);box((0,4.2,2.6),(8.2,.05,2.6),wl,0);[box((x,4.14,2.6),(.045,.012,2.6),mat('F0C880',.85),0) for x in np.arange(-8,8.1,.40)];box((0,4.12,.12),(8.2,.03,.12),wt,.01);box((-7.0,1.0,2.6),(.05,3.2,2.6),wl,0)
# a long rail of coats
for x0,x1,yy in((-5.6,-1.5,2.6),):
    [tube([(x,yy,0),(x,yy,1.62)],.028,mat('C98A2E',.3,met=.7),sp=0) for x in(x0,x1)];tube([(x0-.1,yy,1.62),(x1+.1,yy,1.62)],.024,mat('C98A2E',.3,met=.7),sp=0);[coat((x,yy,1.52),CO[(i*3)%10],90+4*math.sin(i*3),.92+.10*(i%3),1) for i,x in enumerate(np.arange(x0+.22,x1-.1,.245))]
box((-3.55,3.9,2.35),(2.0,.20,.03),oak,.01);[box((-5.2+.42*i,3.86,2.45+.05*(i%3)),(.15,.14,.07+.05*(i%3)),mat(CO[(i*7+1)%10],.7),.02) for i in range(9)]
# three changing rooms with curtains
for i,x in enumerate((.35,1.75,3.15)):
    c=('E2463E','2F9AA8','F2B632')[i];box((x,4.05,1.15),(.62,.02,1.12),mat('FBEBCB',.8),0);[box((x+q*.70,3.55-.004*i,1.15),(.05,.60,1.15),oak,.012) for q in((-1,1) if i==2 else (-1,))];tube([(x-.66,2.98,2.18),(x+.66,2.98,2.18)],.022,mat('C98A2E',.3,met=.7),sp=0)
    curtain(x-.62,x+(.62 if i!=1 else -.30),3.0,.10,2.16,c,i);[lathe((x-.6+.155*j,2.98,2.18),[(.030,-.006),(.038,0),(.030,.006)],mat('C98A2E',.3,met=.7),14,Ry(90),cap=0) for j in range(9 if i!=1 else 3)]
    s=lathe((x,2.90,2.50),[(.001,0),(.15,0),(.15,.02)],wt,30,Rx(90),cap=0);t=bpy.data.curves.new('t','FONT');t.body=str(i+1);t.size=.20;t.align_x='CENTER';t.align_y='CENTER';o=bpy.data.objects.new('t',t);S.collection.objects.link(o);o.location=(x,2.872,2.50);o.rotation_euler=(math.pi/2,0,0);t.materials.append(mat('7A2E1C',.6))
box((2.4,1.9,.225),(.75,.24,.05),mat('E8623E',.8,.06,.2,40),.04);[box((2.4+q*.62,1.9,.09),(.03,.18,.09),oak,.006) for q in(-1,1)];plant((4.7,3.4,0),1.35);lathe((5.4,2.6,0),[(.28,0),(.28,.02)],oak,24)
[al((x,.8,3.1),70) for x in(-3.6,0,3.2)]
# --- the front, seen from the street: far away from the inside, at x=40
X=40.;tl=mat('2F8A8E',.5,.08,.10,8,'woodz',coat=.25);gd=mat('F2C14E',.4,.03,0,coat=.4);bx=lambda c,h,m,b=.012:box(c,h,m,b)
bx((X-3.05,0,1.7),(.75,.20,1.7),tl);bx((X+3.05,0,1.7),(.75,.20,1.7),tl);bx((X,.002,.32),(2.32,.198,.32),tl);bx((X,.002,3.05),(2.32,.198,.35),tl);bx((X,-.24,3.02),(3.70,.05,.26),mat('24686C',.5,coat=.3));[bx((X+q*3.05,-.215,1.45),(.50,.015,.95),mat('3A9CA0',.5,.08,.1,8,'woodz',coat=.25)) for q in(-1,1)];bx((X,-.02,.66),(2.36,.28,.035),wt);bx((X,-.24,2.70),(3.75,.10,.05),wt)
t=bpy.data.curves.new('t','FONT');t.body='COATS & THINGS';t.size=.36;t.align_x='CENTER';t.align_y='CENTER';t.extrude=.012;o=bpy.data.objects.new('t',t);S.collection.objects.link(o);o.location=(X,-.31,3.01);o.rotation_euler=(math.pi/2,0,0);t.materials.append(gd)
[bx((X+q*2.30,-.10,1.68),(.045,.10,1.02),wt) for q in(-1,1)];bx((X,-.10,2.655),(2.30,.10,.045),wt)
box((X,1.6,1.7),(2.34,.04,1.05),mat('F6D9A0',.85),0);[box((X-2.2+.40*i,1.55,1.7),(.09,.006,1.05),mat('F0B87A',.85),0) for i in range(12)];box((X,.85,.66),(2.34,.75,.04),mat('E8C890',.6,.1,.1,8,'woodx'),0);[box((X+q*2.36,.85,1.7),(.04,.75,1.05),mat('F2CC8C',.85),0) for q in(-1,1)];box((X,.85,2.75),(2.34,.75,.04),mat('FBF4E6',.8),0)
for i in range(11):   # a striped awning
    u=X-3.6+.655*i;a=[(u,-.30,2.86),(u+.655,-.30,2.86),(u+.655,-1.25,2.42),(u,-1.25,2.42)];obj(a+[(x,y,z-.02) for x,y,z in a],[(0,1,2,3),(7,6,5,4),(0,3,7,4),(1,5,6,2),(3,2,6,7)],mat('F4F1EA' if i%2 else 'E2463E',.8,.05,.1,30));box((u+.3275,-1.25,2.35),(.3275,.012,.075),mat('F4F1EA' if i%2 else 'E2463E',.8),.01)
box((X,-3.2,-.06),(9,3.0,.05),mat('C9BFB4',.9,.14,.35,6),0);[box((X-8+1.0*i,-3.2,-.009),(.008,3.0,.001),mat('A59A90'),0) for i in range(17)];[box((X,-.6-1.0*i,-.009),(9,.008,.001),mat('A59A90'),0) for i in range(6)]
bricks((X-5.0,.25,2.1),(1.2,.2,2.1),seed=2);bricks((X+5.0,.25,2.1),(1.2,.2,2.1),('E8D8C0','DCC8AC','F0E2CC','D8C0A0'),seed=4);plant((X-2.95,-.60,0),1.0,'3E86D8',3);plant((X+2.95,-.60,0),1.0,'E8623E',5)
al((X,.35,2.62),42,'FFE8C0',1.2)
CAMS=dict(S=((-3.55,-1.9,1.20),(-3.55,2.6,1.18),30,4.5,8),C=((1.75,-1.9,1.25),(1.75,3.0,1.28),28,4.9,9),W=((X,-6.3,1.50),(X,.3,1.52),29,6.6,10))
o=sys.argv[1];os.makedirs(o,exist_ok=True)
for q in sys.argv[3:]:k,w,h=q.split(':');e,g,l,f,s=CAMS[k];t1=time.time();shoot(e,g,l,f'{o}/{k}.png',int(w),int(h),int(sys.argv[2]),f,s);print(k,round(time.time()-t1,1),flush=True)
