"""The driveway, with the car side-on.   drive.py DIR SPP cam:W:H .."""
from sets import *;import time
reset();light((50,0,-30),4.7,('7FC6E8','D8F0F8'),1.05);house1(-2.6)
lawn(-9,9,-4.4,3.0,.11,lambda x,y:-.75<y<1.75 and x>-1.2 or(abs(x+2.45)<.55 and y>-3),dens=1100);slabs(-2.45,-2.2,2.35,-3.4,8,z=.09)
box((4.0,.5,.0),(5.3,1.25,.035),mat('C9C0B6',.9,.16,.35,6),.01);[box((-.6+1.5*i,.5,.036),(.012,1.25,.002),mat('9A928C'),0) for i in range(7)]
car((1.7,.55,.035),0);tree((6.6,4.2,0),3.6,1.3,6000,1);tree((-7.6,4.2,0),3.4,1.2,5200,4,('5FA83A','78C04E','4C8E30'));fence(1.0,9.5,2.55,.9);townhouse(4.4,7.6,2.0,4.1,'8CC0D8',TILE,'B8323E','F4F1EA',2);townhouse(9.2,8.2,1.8,3.6,'B8D8A8',SLATE,'E8623E','F4F1EA',5);townhouse(-9.6,8.2,1.8,3.9,'F2D48A',PLUM,'3A6FB0','5A7AA8',3)
[bush((x,2.9,.4),.60,1500,.055,GR,20+i,(1.2,.8,.9)) for i,x in enumerate((1.4,2.4,3.4,4.4,5.4))];r=np.random.default_rng(3);P=np.c_[r.uniform(1.0,6,900),r.uniform(2.25,2.45,900),r.random(900)*.35];leaves(P,np.tile(A(0,-.5,.8),(900,1)),.05,GR,3);flowers(P[:420]+A(0,-.03,.05),.045,5)
box((0,40,-.12),(80,60,.05),mat('62AE38',sc=.6,var=.25),0);[bush((x,34+3*(i%2),-1.5),7.5,1800,.42,GR,30+i,(1.5,.6,.62)) for i,x in enumerate((-32,-19,-6,8,21,34))]
CAMS=dict(A=((1.0,-5.4,1.30),(1.0,1.2,1.02),28,5.9,10),Z=((1.72,-2.25,1.22),(1.72,.6,1.08),38,2.2,8))
o=sys.argv[1];os.makedirs(o,exist_ok=True)
for q in sys.argv[3:]:k,w,h=q.split(':');e,g,l,f,s=CAMS[k];t1=time.time();shoot(e,g,l,f'{o}/{k}.png',int(w),int(h),int(sys.argv[2]),f,s);print(k,round(time.time()-t1,1),flush=True)
