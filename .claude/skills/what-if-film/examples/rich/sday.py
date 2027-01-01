"""Two places for the Mum film.   sday.py field|square DIR W H SPP"""
import sys;WH_=sys.argv[1];sys.argv=['x','x']+['1','1','1'] if 0 else sys.argv
from sets import *;import time
reset();S=bpy.context.scene;D,W,H,SP=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);os.makedirs(D,exist_ok=True);r=np.random.default_rng(3)
def bunting(a,b_,n,sag=.35):
    P=[A(*a)+(A(*b_)-A(*a))*i/24-A(0,0,sag*math.sin(math.pi*i/24)) for i in range(25)];tube(P,.008,mat('F4F1EA',.8),sp=0)
    for i in range(n):
        u=(i+.5)/n;c=A(*a)+(A(*b_)-A(*a))*u-A(0,0,sag*math.sin(math.pi*u));w_=np.linalg.norm(A(*b_)-A(*a))/n*.42;obj([c+A(-w_,0,0),c+A(w_,0,0),c+A(0,.01,-w_*2.3)],[(0,1,2)],mat(('E2463E','F6C445','3E86D8','5AB45E','F0668E')[i%5],.8,.05,.1,30))
IDP='def idpass'+open('cosy.py').read().split('def idpass')[1].split("if __name__")[0]
def area(p,t,e,s,c='FFF0DC'):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=s;l.color=lin(c)[:3];o=bpy.data.objects.new('a',l);o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
if WH_=='field':
    light((48,0,-38),4.6,('6FB6EA','D8EEF8'),.85,1.2,'FFE9C0');box((0,8,-.06),(30,30,.05),mat('5FA83A',.9,.25,.3,3),0);lawn(-5,5,-2.5,7,.07,dens=1300)
    for i in range(7):box((-4.2+1.4*i,2,.035),(.035,6,.03),mat('FBF7EE',.9,.05,.2,20),0)   # lanes
    for x,y,h,q in((-6.5,9,3.6,1),(-3.6,11,4.2,2),(3.9,10.5,3.9,3),(6.8,8.6,3.5,4),(.4,13,4.4,5),(-9,11,4.,6),(9.4,11,4.1,7)):tree((x,y,0),h,1.25,3200,q)
    fence(-9,9,7.6,.8)
    for x,c in((-3.1,'E2463E'),(3.2,'3E86D8')):   # striped tents
        for k in range(12):
            a,b_=2*math.pi*k/12,2*math.pi*(k+1)/12;R_=1.05;P=lambda a,z,q:A(x+q*math.cos(a),6.2+q*math.sin(a),z);m=mat(c if k%2 else 'FBF4E6',.85,.05,.1,20);obj([P(a,0,R_),P(b_,0,R_),P(b_,1.7,R_),P(a,1.7,R_)],[(0,1,2,3)],m);obj([P(a,1.66,R_*1.12),P(b_,1.66,R_*1.12),A(x,6.2,2.7)],[(0,1,2)],m)
    for x in(-4.6,0,4.6):box((x,5.2,1.35),(.035,.035,1.35),mat('F4F1EA',.6),.01)
    bunting((-4.6,5.2,2.65),(0,5.2,2.65),13);bunting((0,5.2,2.65),(4.6,5.2,2.65),13)
    table((-3.0,4.6,0),.7,.3,.72);[lathe((-3.4+.2*i,4.6,.74),[(.05,0),(.06,.12),(.05,.12)],mat('F6F0E4',.4),16) for i in range(5)]
    for k in sys.argv[6:]:
        if k=='field':shoot((0,-4.6,1.45),(0,4,1.35),30,f'{D}/field.png',W,H,SP,5.5,2.4)
        if k=='low':shoot((.4,-2.9,.16),(.1,4,.62),28,f'{D}/low.png',W,H,SP,2.0,1.6)   # down in the grass
        if k=='up':shoot((0,-3.,1.3),(.6,8,5.6),24,f'{D}/up.png',W,H,SP,12,5)   # the tops of the trees
        if k=='side':shoot((0,-5.2,1.15),(0,5,1.25),34,f'{D}/side.png',W,H,SP,5.5,1.6)
        if k=='egg':   # the egg, the spoon
            st=mat('B8BCC8',.34,.05,.03,30,met=.75);eg=mat('DDB490',.55,.24,.10,60,coat=.15);G=[]
            for i,(x,y) in enumerate(((0,0),(.34,.42),(.68,.84))):
                O=A(x-.02,-3.2+y,.92);n=40;B_=lathe(O,[(.001,-.004),(.020,-.002),(.030,.006),(.034,.016),(.033,.016),(.029,.008),(.019,.000),(.001,-.002)],st,n,np.diag([1.3,1.,1.]),cap=0);hd=tube([O+A(.040,0,.014),O+A(.075,0,.020),O+A(.16,0,.016),O+A(.30,0,.018)],.0062,st);e=lathe(O+A(0,0,.032),[(.0285*math.sin(a)*(1.-.10*math.cos(a)),-.036*math.cos(a)) for a in np.linspace(.01,math.pi-.01,30)],eg,40,cap=0)
                if i==0:G=[[B_],[hd],[e]]
            E0=((-.10,-3.62,1.00),(.045,-3.2,.94),62);shoot(*E0,f'{D}/egg.png',W,H,SP,.45,2.6);exec(IDP);idpass(G,*E0,f'{D}/egg_id.png',W,H)

else:
    light((60,0,-150),.55,('0E0A3A','3A2468'),.55,3.,'9AA8FF');m=mat('7A6A86',.55,.18,.3,5,coat=.25);b=Batch(3)
    for i in range(-16,17):
        for j in range(-5,18):b.box((.42*i+(.21 if j%2 else 0),.42*j,-.03),(.200,.200,.03),('8A7A92','76688A','94849A','6E6084')[(i*5+j*3)%4],None,.06)
    b.done(mat('FFFFFF',.42,.12,.25,8,attr=1,coat=.45),bevel=.012,seg=1)
    for x,w_,h,wl,rf,dr,sh,q in((-5.6,1.25,4.3,'C98A7A',('7A4A5A','8A5666'),'2F7A8A','4A8A7A',1),(-2.75,1.15,3.9,'D8B27A',('5A4A7A','6A5A8A'),'A8443E','8A5A9A',2),(2.9,1.15,4.1,'8FA8B8',('7A4A4A','8A5A5A'),'D8A03E','A8544A',4),(5.7,1.25,4.4,'B88AA0',('4A4A6A','5A5A7A'),'3E7A5A','C88A4A',5)):townhouse(x,7.,w_,h,wl,rf,dr,sh,q)
    # the cake shop in the middle
    box((0,8.2,2.1),(1.5,1.2,2.1),mat('E8A0A8',.85,.1,.3,5),.02);box((0,6.98,1.15),(1.05,.04,.75),mat('FFD88A',.4,emit=2.2),0);[box((q*.35,6.92,1.15),(.025,.03,.75),WH(),.004) for q in(-3,-1,1,3)];box((0,6.9,2.35),(1.3,.05,.20),mat('6A3A5A',.6),.02)
    shingles(-1.62,1.62,6.74,4.17,8.2,5.35,('6A4A6A','7A5A7A'),9);box((0,6.73,4.13),(1.66,.03,.07),WH());box((.9,8.2,5.2),(.18,.18,.55),mat('A85A4A',.85,.2,.3,9),.02)
    gl=mat('FFC86A',.4,emit=1.5);[box((x,6.992,z),(w_,.006,h_),gl,0) for x,z,w_,h_ in((-6.16,3.10,.30,.38),(-2.23,3.10,.30,.38),(2.38,3.10,.30,.38),(6.26,3.10,.30,.38),(-5.04,3.10,.30,.38))];window(-.62,3.1,.34,.42,7.,None,1,'rect',3);window(.62,3.1,.34,.42,7.,None,1,'rect',5)
    for i in range(12):obj([(-1.32+.22*i,6.95,2.12),(-1.10+.22*i,6.95,2.12),(-1.10+.22*i,6.15,1.80),(-1.32+.22*i,6.15,1.80)],[(0,1,2,3)],mat('F6F0E4' if i%2 else 'D8546A',.85));area((0,5.9,1.6),(0,3,0),55,1.4,'FFC878')
    for x,y in((-3.9,5.4),(3.9,5.4),(-5.8,2.2),(5.8,2.2)):
        lamppost(x,y,3.);l=bpy.data.lights.new('p','POINT');l.energy=95;l.color=lin('FFC070')[:3];l.shadow_soft_size=.18;o=bpy.data.objects.new('p',l);o.location=(x,y-.05,2.9);S.collection.objects.link(o)
    bunting((-3.9,5.4,2.8),(3.9,5.4,2.8),20,.5)
    shoot((0,-4.9,1.30),(0,5,1.95),27,f'{D}/square.png',W,H,SP,6.5,2.8)
print(WH_,'painted',flush=True)
