"""Market Street at noon, one second before everything goes wrong.   street9.py DIR cam.."""
from sets import *;from paint import *
reset();S=bpy.context.scene;light((48,0,-34),4.2,('6FC0EC','DDF1FA'),1.0);wt=WH();rng=np.random.default_rng(4)
# the road runs along x, pavements either side
rd=mat('7C7F92',.9,.14,.35,7);box((0,-.6,-.06),(26,2.6,.05),rd,0);pv=mat('D8CDBF',.9,.12,.3,5)
for y0,y1 in((2.0,5.2),(-7.4,-3.2)):
    box((0,(y0+y1)/2,.03),(26,(y1-y0)/2,.07),pv,.01);k=y0 if y0>0 else y1;box((0,k,.035),(26,.09,.085),mat('BDB2A8',.9,.1,.3,8),.02)
    [box((-26+1.0*i,(y0+y1)/2,.101),(.007,(y1-y0)/2,.001),mat('A89C92'),0) for i in range(53)];[box((0,y0+.9*j,.101),(26,.007,.001),mat('A89C92'),0) for j in range(1,5) if y0+.9*j<y1]
[box((-25+2.2*i,-.6,-.008),(.55,.06,.002),mat('F6F3EA',.8),0) for i in range(24)];[box((1.2+.62*(j-3),-.6,-.007),(.19,2.5,.002),mat('F6F3EA',.8),0) for j in range(7)]
# shops, each to their own, with flats above
Y=5.2
def shop(x,w,wall,front,aw,name,roof,seed,hh=5.6,goods=0):
    m=mat(wall,.85,.10,.3,5);fm=mat(front,.45,.06,.1,8,'woodz',coat=.3);gl=mat('9FD4E8',.08,.03,0,spec=.9,coat=.6);box((x,Y+1.4,hh/2+.1),(w,1.4,hh/2),m,.02);[quoin(x+q*w,Y,hh,-q,mat('EFE4D4',.8,.10,.3,10)) for q in(-1,1)]
    sd=1 if seed%2 else -1;box((x,Y-.05,1.45),(w-.12,.07,1.40),fm,.02);dx=x+(w-.72)*sd;gx=x-.50*sd;gw=w-.95;box((gx,Y-.13,1.52),(gw,.02,.82),gl,.01);[box((gx+q*gw,Y-.15,1.52),(.045,.04,.86),wt,.01) for q in(-1,1)];[box((gx,Y-.15,z),(gw+.04,.04,.045),wt,.01) for z in(.70,2.36)];box((gx,Y-.15,1.52),(.02,.03,.82),wt,.005)
    box((dx,Y-.13,1.18),(.40,.03,1.06),mat(aw,.4,.06,.1,8,'woodz',coat=.4),.02);box((dx,Y-.165,1.50),(.27,.012,.55),gl,.01);lathe((dx+.30,Y-.18,1.1),[(.02,0),(.04,.03),(.001,.06)],mat('E8B23A',.25,met=.7),14,Rx(90),cap=0)
    box((x,Y-.14,2.86),(w-.06,.07,.25),fm,.02);t=bpy.data.curves.new('t','FONT');t.body=name;t.size=.33;t.align_x='CENTER';t.align_y='CENTER';t.extrude=.012;o=bpy.data.objects.new('t',t);S.collection.objects.link(o);o.location=(x,Y-.225,2.85);o.rotation_euler=(math.pi/2,0,0);t.materials.append(mat('FFF3CC',.4))
    n=int(w*2/.42);st=(2*w-.1)/n
    for i in range(n):
        u=x-w+.05+st*i;a=[(u,Y-.18,2.62),(u+st,Y-.18,2.62),(u+st,Y-1.05,2.24),(u,Y-1.05,2.24)];cm=mat('F6F1EA' if i%2 else aw,.8,.05,.1,30);obj(a+[(p,q,z-.02) for p,q,z in a],[(0,1,2,3),(7,6,5,4),(0,3,7,4),(1,5,6,2),(3,2,6,7)],cm);box((u+st/2,Y-1.05,2.17),(st/2,.012,.075),cm,.01)
    nw=2 if w<2.2 else 3
    for i in range(nw):window(x+(i-(nw-1)/2)*(2*w/nw)*.92,4.15,.34,.50,Y,('2F7A5E','5A7AA8','8A5AA8','B8323E')[seed%4],1,('rect','arch')[seed%2],seed+i)
    box((x,Y-.10,hh+.08),(w+.08,.16,.10),wt,.02);shingles(x-w-.1,x+w+.1,Y-.14,hh+.14,Y+1.4,hh+1.5,roof,seed)
    for i in range(goods):
        gx_=gx-gw*.8+.52*i;box((gx_,Y-.62,.40),(.22,.26,.30),mat('B9793F',.6,.2,.15,7,'woodx'),.02);[lathe((gx_-.13+.13*(j%3),Y-.75+.13*(j//3),.76),[(.062*math.sin(q),-.062*math.cos(q)) for q in np.linspace(.02,math.pi-.02,8)],mat(('E2463E','F2B632','6DB36A','E8783A')[i%4],.4,coat=.4),12,cap=0) for j in range(9)]
shop(-9.4,2.1,'F2A08E','2F7A8E','2F9AA8','BOOKS',SLATE,2);shop(-5.0,2.1,'F2D48A','B8323E','E2463E','FRUIT & VEG',TILE,3,5.1,3);shop(-.5,2.2,'9ACCE4','5A3AA0','8A5AD8','PIANOS',PLUM,4,6.2);shop(4.1,2.2,'F6B8C4','C8546E','F0507A','CAKES',SLATE,5,5.3);shop(8.6,2.1,'B8D8A8','2F7A5E','3FA06A','BEDS',TILE,6,5.8);shop(13.0,2.1,'F2D48A','2F6FA8','3E86D8','FISH',PLUM,7,5.2);shop(-13.8,2.1,'C8B8E0','8A5A30','E8A03A','TEA ROOM',TILE,9,5.4)
# a crane on the piano shop roof, for the thing everybody is about to worry about
ir=mat('E8A82E',.35,.05,.05,12,coat=.4);tube([(-1.9,6.0,6.4),(-1.9,6.0,9.3)],.10,ir,sp=0);tube([(-2.3,6.1,9.1),(1.2,2.9,9.5)],.09,ir,sp=0);tube([(-1.9,6.0,8.0),(-.6,4.8,9.25)],.05,ir,sp=0);lathe((1.1,3.0,9.4),[(.001,-.07),(.20,-.07),(.20,.07),(.001,.07)],mat('3A3F5A',.4),24,Rx(90),cap=0)
# street furniture
tree((-7.2,2.75,.1),3.3,.95,4200,1);tree((6.3,2.75,.1),3.2,.95,4200,4,('7CC04E','9AD05E','5FA83A'));tree((11.2,2.8,.1),3.4,1.,4200,7)
for x in(-3.0,2.6,10.0,-11.0):
    lathe((x,2.55,.1),[(.13,0),(.11,.22),(.05,.30)],mat('2E3A5A',.4),18);tube([(x,2.55,.1),(x,2.55,3.1)],.045,mat('2E3A5A',.4),sp=0);lathe((x,2.55,3.1),[(.06,0),(.16,.10),(.19,.42),(.05,.52),(.001,.60)],mat('FFF0C0',.3,emit=.5),20);[tube([(x,2.55,2.6),(x+q*.34,2.55,2.66)],.014,mat('2E3A5A',.4),sp=0) for q in(-1,1)];[bush((x+q*.34,2.55,2.45),.20,420,.05,GR,int(x*3)+q+40) for q in(-1,1)];[flowers(ball_pts((x+q*.34,2.50,2.47),.22,40,5)[0],.045,3) for q in(-1,1)]
postbox(3.4,2.5);box((-8.6,2.9,.50),(.75,.20,.035),mat('B9793F',.5,.2,.15,7,'woodx',coat=.3),.01);box((-8.6,3.10,.80),(.75,.03,.16),mat('B9793F',.5,.2,.15,7,'woodx',coat=.3),.01);[box((-8.6+q*.6,2.95,.28),(.03,.18,.22),mat('2E3A5A',.4),.01) for q in(-1,1)]
pb=mat('D8262E',.35,.04,.05,12,coat=.5);box((-10.2,2.7,1.15),(.42,.42,1.15),pb,.03);box((-10.2,2.27,1.25),(.32,.01,.85),mat('BFE4F4',.1,spec=.8),0);[box((-10.2,2.265,.55+.28*i),(.33,.008,.012),pb,0) for i in range(6)];box((-10.2,2.26,2.16),(.34,.01,.07),mat('FFF3CC',.4,emit=.3),0)
obj([(-1.6+.85*math.cos(a)*(1+.15*math.sin(a*3)),-1.9+.42*math.sin(a)*(1+.12*math.cos(a*4)),-.0045) for a in np.linspace(0,2*math.pi,48,endpoint=False)],[tuple(range(48))],mat('A8DCF2',.04,0,0,spec=1.,coat=1.))
for x in(-6.,7.5):
    a,b=A(x,Y-.1,4.9),A(x+1.5,-7.0,4.9);L_=[a+(b-a)*t-A(0,0,.9*4*t*(1-t)) for t in np.linspace(0,1,35)];tube(L_,.012,wt,sp=0);d=(b-a)/np.linalg.norm(b-a)
    for q in range(1,34,2):p=L_[q];c=('F0668E','F6C445','2E9A94','FFFFFF','8A5AD8')[q//2%5];obj([p-d*.13,p+d*.13,p+A(0,0,-.30),p-d*.13+A(.01,0,0),p+d*.13+A(.01,0,0),p+A(.01,0,-.30)],[(0,2,1),(3,4,5)],mat(c,.8,.03,.05,30))
# the near side: a brick wall with a hedge, mostly behind the camera
bricks((0,-9.0,2.4),(26,.3,2.4),('D8A888','C89878','E0B498','CFA080'),seed=3);[bush((x,-8.2,.5),.75,1500,.06,GR,60+i,(1.3,.6,.9)) for i,x in enumerate(np.arange(-14,15,1.7))]
box((0,30,-.3),(70,26,.05),mat('62AE38',sc=.6,var=.25),0);[bush((x,24+2*(i%2),0.),6.5,1700,.42,GR,30+i,(1.5,.6,.9)) for i,x in enumerate((-34,-20,-6,8,22,36))]
CAMS=dict(sA=((1.0,-6.6,1.55),(.2,4.0,2.0)),         # the street, square on
 sE=((7.2,-6.6,1.55),(6.4,4.0,2.0)),sW=((-5.2,-6.6,1.55),(-6.0,4.0,2.0)),
 sB=((-8.6,-1.4,1.35),(6.5,1.9,1.55)),               # along the road, looking right
 sC=((9.6,-1.2,1.40),(-5.5,1.9,1.60)),               # along the road, looking left
 sU=((1.0,1.2,.55),(1.0,3.6,5.2)),                   # on the pavement, looking up
 sD=((1.4,-1.6,6.4),(1.2,1.6,0)),                    # from a height
 sP=((.9,-.7,1.15),(1.1,5.2,1.55)))                  # close on the pavement
go(CAMS)
