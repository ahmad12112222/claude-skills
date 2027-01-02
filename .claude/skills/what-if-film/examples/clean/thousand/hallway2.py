"""Inside the front door: the first stone, the coats, everybody arriving.   corridor runs along y.   hallway.py DIR W H SPP cams.."""
from skul import *
S=start();r=np.random.default_rng(6);X=2.3;Y0,Y1,HT=-5.,13.,3.5
checker(-X,X,Y0,Y1,.46,('F0E6CE','8CC4B0'))
# left wall (x=-X): tiles, coats, and the stone.   right wall: windows on the street
tiles(Y0,-1.55,-X,0,1.2,'y',1,seed=1);tiles(.35,Y1,-X,0,1.2,'y',1,seed=2);tiles(-1.55,.35,-X,0,.30,'y',1,seed=3)
box((-X-.1,4,HT/2),(.1,9,HT/2),CRW,0);[box((-X+.03,(a+b)/2,1.24),(.035,(b-a)/2,.04),mat('7A2E3A',.4,.1,.1,10,coat=.5),.008) for a,b in((Y0,-1.55),(.35,Y1))];box((-X+.02,4,.07),(.03,9,.07),DK,.008)
# the stone: older than the building, let into the wall in an arch, with a handprint
st=mat('B8AE98',.95,.30,.9,5);st2=mat('D8CBB0',.9,.15,.5,8);box((-X+.05,-.60,1.05),(.10,.62,.52),st,.03)
for k in range(9):a=math.radians(180*k/8);box((-X+.05,-.60-math.cos(a)*.86,1.62+math.sin(a)*.62),(.11,.13,.13),st2,.03,Rx(90-180*k/8 if 0 else 0))
for q in(-1,1):[box((-X+.05,-.60+q*.86,.42+.30*j),(.11,.13,.14),st2,.03) for j in range(4)]
box((-X+.04,-.60,1.85),(.05,.70,.28),mat('8A3340',.9,.1,.15,20),0);box((-X+.05,-.60,.38),(.14,.95,.07),st2,.02)
m=bpy.data.objects;hp=[( .0,.0,.115),(-.085,.17,.036),(-.030,.20,.038),(.028,.195,.037),(.082,.155,.031),(.118,-.005,.040)]   # palm, four fingers, thumb; the little one bends
hm=mat('5E5446',1.,.2,.6,9);yy,zz=-.60,1.02;K=1.55;ball=lambda y,z,q:lathe((-X+.150,yy+y*K,zz+z*K),[(0,-.002),(q*K,-.002),(q*K,.0025),(0,.0025)],hm,24,Ry(90))
def fin(P,q):P=[A(-X+.150,yy+a*K,zz+b*K) for a,b in P];v=[]; [box((p0+p1)/2,(.0025,q*K,np.linalg.norm(p1-p0)/2),hm,0,Rx(-math.degrees(math.atan2((p1-p0)[1],(p1-p0)[2])))) for p0,p1 in zip(P,P[1:])];[lathe(p,[(0,-.002),(q*K,-.002),(q*K,.0025),(0,.0025)],hm,20,Ry(90)) for p in P]
box((-X+.16,-.60,.66),(.01,.30,.06),GOLD,.006)
for a in(-1.42,.22):lathe((-X+.45,a,0),[(.13,0),(.13,.02),(.04,.04),(.02,.07),(.02,.78),(.04,.80),(.04,.86),(0,.90)],GOLD,24)
P=[A(-X+.45,-1.42+1.64*u,.78-.18*math.sin(math.pi*u)) for u in np.linspace(0,1,12)];tube(P,.020,mat('B8242E',.8,.1,.2,30))
# coats and bags on the left, all the way down
cc=('D8443A','3E7AC0','E8A83A','4E9A5E','8A5AB0','F0788A','2F8A8A','E8783A');box((-X+.04,3.0,1.72),(.03,2.3,.06),OAK,.01);[coat(1.0+.52*i,-X+.02,1.72,cc[(i*3)%8],cc[(i*5+2)%8] if i%3==0 else None,'y',1) for i in range(9)];box((-X+.22,3.0,.42),(.20,2.3,.03),OAK,.01);[box((-X+.22,.9+1.4*i,.20),(.16,.03,.20),DK,.006) for i in range(4)];[satchel((-X+.24,1.1+.62*i,.45),cc[(i*3+1)%8],90) for i in range(7)]
box((-X+.03,7.3,1.9),(.03,1.3,.55),OAK,.01);box((-X+.05,7.3,1.9),(.02,1.22,.47),mat('3E7A5E',.95,.1,.2,30),0);[box((-X+.075,6.3+.34*(i%6)+r.uniform(-.03,.03),1.66+.44*(i//6)),(.003,.13,.17),mat(('FBF6E8','F6D46A','F7A8B4','A8D8F0','C8E8A8')[r.integers(5)],.9),0) for i in range(12)]
for i in range(6):box((-X+.18,9.4+.46*i,.95),(.17,.215,.95),mat(('E8A83A','D8644A','3E8AA8')[i%3],.45,.06,.05,10,coat=.4),.012)
# right wall: sill, windows, the street
WZ=(1.05,2.95);box((X+.1,4,.52),(.1,9,.52),CRW,0);tiles(Y0,Y1,X,0,.90,'y',-1,seed=4);box((X-.06,4,1.02),(.16,9,.035),OAK,.01);box((X+.1,4,3.25),(.1,9,.28),CRW,0);box((X-.02,4,.07),(.03,9,.07),DK,.008)
for y in np.arange(Y0,Y1+.1,2.25):box((X+.05,y,2.0),(.14,.14,1.0),CR,.02)
for y in np.arange(Y0+1.125,Y1,2.25):box((X+.06,y,2.0),(.03,.02,1.0),CR,.004);box((X+.06,y,2.35),(.03,1.0,.02),CR,.004)
[plant((X-.10,y,1.05),.45,p,s) for y,p,s in((1.1,'D8644A',3),(4.0,'3E7AC0',4),(8.3,'E8A83A',6))]
box((X+5,14,-.06),(4.9,46,.05),mat('D8C8B0',.9,.1,.2,9),0);box((X+6.6,14,-.03),(1.5,44,.03),mat('8A8494',.9,.1,.2,9),0)
def turn(f):   # build facing y, then swing it round to run along the corridor
    n0=set(bpy.data.objects);f();new=[o for o in bpy.data.objects if o not in n0]
    for o in new:o.matrix_world=Matrix.Rotation(math.radians(-90),4,'Z')@o.matrix_world
turn(lambda:street(10.6,-62,14,0,2,1));[tree(X+4.0,y,0,3.0,1.0,i) for i,y in enumerate((-2.5,2.0,6.5,11.,16.,22.,29.))];[car(X+6.2,y,c,90) for y,c in((-1.0,'D8443A'),(3.4,'F2C24A'),(8.2,'3E8AC0'),(14.,'F4F0E8'),(20.,'D8443A'),(26.,'4E9A5E'))]
# the far end: double doors under a fan window, and the front end behind us
box((0,Y1+.1,HT/2),(X,.1,HT/2),CRW,0);box((0,Y1-.03,1.15),(.95,.05,1.15),mat('2F6A7A',.45,.1,.1,8,'woodz',coat=.4),.01);[box((q*.47,Y1-.09,1.45),(.30,.02,.50),mat('CFEAF6',.3,emit=.9),.01) for q in(-1,1)];box((0,Y1-.10,1.15),(.02,.02,1.13),DK,0);clock(0,Y1-.12,2.75,.24)
# ceiling, beams, lamps
box((0,4,HT+.06),(X+.2,9.2,.06),mat('FBF0DA',.9,.04,.05,20),0);[box((0,y,HT-.10),(X,.09,.10),WX,.012) for y in np.arange(Y0+.6,Y1,1.8)];[lampg(0,y,HT,('2F8A78','D8644A','E8A83A')[i%3]) for i,y in enumerate(np.arange(Y0+1.5,Y1,3.6))]
def pos(y,z,c,f):   # a framed picture on the left wall
    box((-X+.03,y,z),(.03,.34,.44),c,.01);quad([(-X+.065,y+.29,z-.39),(-X+.065,y-.29,z-.39),(-X+.065,y-.29,z+.39),(-X+.065,y+.29,z+.39)],texm(f))
pos(1.25,2.45,WX,'../th/lady.png');pos(2.3,2.45,GOLD,'../th/godfrey.png');pos(4.6,2.45,WX,'../th/fruit.png');pos(-2.6,1.95,GOLD,'../th/boy.png') if 0 else None
sunroom((50,0,62),6.6,1.15);fill(0,1.5,3.3,150,4);fill(0,8,3.3,130,4)
CAMS=dict(A=((1.25,-4.3,1.45),(-.55,3.2,1.20),25,None,8),S=((.75,-1.65,1.18),(-2.1,-.35,1.10),29,None,8),H=((-1.25,-.72,1.10),(-2.2,-.60,1.04),40,None,9),B=((-1.5,-3.4,1.32),(1.2,3.5,1.30),30,2.4,2.2),C=((-1.6,1.9,1.30),(.9,-3.9,1.20),27,None,8),W=((1.35,-1.2,1.30),(-1.9,1.7,1.45),38,2.2,2.0))
go(CAMS)
