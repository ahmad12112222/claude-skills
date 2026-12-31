"""School: the classroom both ways round, and the photo in the playground.   school.py DIR SPP cam:W:H .."""
from sets import *;import time
reset();S=bpy.context.scene;light((48,0,-35),4.2,('8FCCE8','E4F2F4'),1.0);wt=WH();oak=mat('C08A4C',.45,.2,.12,7,'woodx',coat=.3)
al=lambda p,e,c='FFF4E0',s=1.8:(lambda l,o:(setattr(l,'energy',e),setattr(l,'size',s),setattr(l,'color',lin(c)[:3]),setattr(o,'location',p),S.collection.objects.link(o)))(*(lambda l:(l,bpy.data.objects.new('a',l)))(bpy.data.lights.new('a','AREA')))
def txt(s,p,z,col,rot=(math.pi/2,0,0),ex=.004):t=bpy.data.curves.new('t','FONT');t.body=s;t.size=z;t.align_x='CENTER';t.align_y='CENTER';t.extrude=ex;o=bpy.data.objects.new('t',t);S.collection.objects.link(o);o.location=p;o.rotation_euler=rot;t.materials.append(mat(col,.6))
# classroom: x -3.6..3.6, y -3.6 (back wall) .. 3.6 (board)
boards(-3.7,3.7,-3.7,3.7,('D8B078','CCA068','E0BC88'),seed=5);w1=mat('A6E0CC',.85,.04,.08,5);w2=mat('FADF9A',.85,.04,.08,5);BW=[box((0,-3.7,1.5),(3.7,.05,1.5),w2,0)];FW=[box((0,3.7,1.5),(3.7,.05,1.5),w1,0)]
box((-3.75,0,1.5),(.05,3.7,1.5),w1,0);box((3.75,0,.45),(.05,3.7,.45),w1,0);box((3.75,0,2.72),(.05,3.7,.30),w1,0);[box((3.75,y,1.65),(.05,.18,.80),w1,0) for y in(-3.5,-1.2,1.2,3.5)];[(box((3.72,y,1.65),(.03,.02,.80),wt),box((3.72,y,1.65),(.03,1.0,.02),wt)) for y in(-2.35,0,2.35)];box((3.68,0,.88),(.10,3.6,.03),wt);box((0,0,3.02),(3.7,3.7,.04),mat('FBF8F0',.8),0)
[FW.append(o) for o in(box((0,3.62,1.62),(1.75,.03,.62),mat('2F6A50',.7,.08,.03,4),.01),box((0,3.60,2.27),(1.83,.05,.04),oak,.01),box((0,3.60,.97),(1.83,.07,.04),oak,.01),box((-1.79,3.60,1.62),(.04,.05,.62),oak,.01),box((1.79,3.60,1.62),(.04,.05,.62),oak,.01))]
txt('REGISTER',(-.55,3.585,1.98),.24,'F4F8F0');[box((-1.45+.0,3.585,1.70-.14*i),(.03,.002,.03),mat('F6C445',.7),0) for i in range(4)];[box((-.75+.02*i,3.585,1.70-.14*i),(.55-.07*(i%3),.002,.012),mat('DCEEE4',.8),0) for i in range(4)];lathe((1.05,3.585,1.55),[(.001,0),(.30,0)],mat('F6C445',.8),30,Rx(90),cap=0)
# the clock, the globe, teacher's desk
lathe((2.6,3.63,2.30),[(.001,0),(.24,0),(.26,.03),(.24,.05)],wt,36,Rx(90),cap=0);[box((2.6+.09*math.sin(a),3.56,2.30+.09*math.cos(a)),(.010,.006,.09*k),mat('2A2140'),0,Ry(math.degrees(a))) for a,k in((.6,1.),(2.4,.8))]
box((-2.35,2.35,.74),(.75,.36,.03),oak,.012);box((-2.35,2.05,.40),(.70,.02,.34),oak,.01);[box((-2.35+q*.70,2.35,.37),(.03,.32,.37),oak,.008) for q in(-1,1)];lathe((-1.95,2.35,.77),[(.10,0),(.03,.03),(.02,.12)],mat('C98A2E',.3,met=.7),24);lathe((-1.95,2.35,1.03),[(.15*math.sin(q),-.15*math.cos(q)) for q in np.linspace(.01,math.pi-.01,20)],mat('4A9AD8',.35,.2,0,5,coat=.5),32,cap=0);[box((-2.7,2.35,.79+.035*i),(.14,.10,.016),mat(c,.6),.004) for i,c in enumerate(('E2463E','F6C445','3E86D8'))];lathe((-2.30,2.25,.835),[(.055*math.sin(q),-.06*math.cos(q)) for q in np.linspace(.01,math.pi-.01,14)],mat('E2263C',.25,coat=.8),20,cap=0)
# desks: three rows of three, facing the board
for j,y in enumerate((1.05,-.45,-1.95)):
    for i,x in enumerate((-1.75,0,1.75)):
        box((x,y,.62),(.58,.27,.025),mat('E0B070',.4,.15,.1,7,'woodx',coat=.35),.012);box((x,y,.52),(.54,.24,.07),mat('4AA0C8',.6),.01);[tube([(x+p*.50,y+q*.20,0),(x+p*.50,y+q*.20,.60)],.018,mat('5A6070',.35,met=.7),sp=0) for p in(-1,1) for q in(-1,1)]
        box((x-.18,y,.652),(.15,.11,.008),mat(('FBF7FF','F6E8B0')[(i+j)%2],.7),.002,Rz(6*(i-1)));tube([(x+.14,y-.08,.655),(x+.20,y+.10,.655)],.008,mat(('E2263C','F6C445','3FA06A')[(i*2+j)%3],.5),sp=0)
# back wall: drawings, coats, a shelf
for i in range(8):BW.append(box((-2.7+.76*i,-3.63,1.95+.06*(i%2)),(.28,.008,.21),mat(('FBF7FF','FFF2C8','E8F4FF')[i%3],.8),.002,Ry(3*(i%3-1))));BW.append(lathe((-2.75+.76*i,-3.612,1.95+.06*(i%2)),[(.001,0),(.10,0)],mat(('F6C445','E2463E','4A9AD8','3FA06A','F08AA8')[i%5],.8),20,Rx(-90),cap=0));BW.append(box((-2.58+.76*i,-3.614,1.83+.06*(i%2)),(.07,.004,.05),mat(('3FA06A','4A9AD8','F08A3A')[i%3],.8),0))
BW.append(box((0,-3.45,.86),(3.0,.18,.03),oak,.01));r=np.random.default_rng(4);x=-2.9
while x<2.8:w=r.uniform(.022,.05);h=r.uniform(.12,.20);BW.append(box((x+w,-3.45,.89+h),(w,.11,h),mat(('E2463E','3E86D8','F6C445','5AB45E','8A5AC8','F08A3A')[r.integers(6)],.6),.004));x+=2*w+.004 if r.random()>.07 else .35
[al((x,y,2.9),88) for x in(-1.6,1.6) for y in(-1.8,1.6)]
# playground at x=40: brick school front, steps, benches in three tiers
X=40.;bricks((X,3.6,2.3),(6.6,.25,2.3),('C4664A','B4553E','D07A58','BC5E44'),seed=6);box((X,3.30,.25),(6.7,.10,.25),mat('E8DCC8',.8,.1,.3,9),.01);box((X,3.30,3.42),(6.7,.08,.07),wt,.01)
[window(X+x,2.25,.62,.72,3.33,None,0,'arch',seed=i,cross=1) for i,x in enumerate((-4.9,-3.1,3.1,4.9))];frontdoor(X,3.32,.62,2.35,'2F6FA8',1);box((X,3.18,3.95),(1.75,.06,.26),mat('2F6FA8',.5,coat=.3),.02);txt('HOLLOW HILL SCHOOL',(X,3.11,3.95),.24,'FBF7E8')
box((X,-1.5,-.05),(12,6,.05),mat('8E94A4',.95,.12,.4,14),0);[box((X-2.3+4.6*q,-2.6,.002),(.03,2.2,.002),mat('F6D84A',.8),0) for q in(0,1)];lathe((X,-2.6,.003),[(.9,0),(.96,0)],mat('F4F1EA',.8),60,cap=0)
for j,(y,z) in enumerate(((1.15,.30),(1.75,.62),(2.35,.94))):box((X,y,z-.03),(2.75,.24,.03),oak,.01);[box((X+q*2.6,y,z/2-.03),(.03,.20,z/2),oak,.008) for q in(-1,0,1)]
tree((X-6.4,2.0,0),3.5,1.2,4600,2);tree((X+6.5,2.2,0),3.4,1.2,4600,9,('5FA83A','78C04E','4C8E30'));[bush((X+x,3.0,.30),.42,900,.05,GR,40+i) for i,x in enumerate((-5.6,-4.4,4.4,5.6))]
CAMS=dict(T=((.35,-1.45,1.28),(-.35,3.5,1.38),27,4.6,9),D=((.25,3.25,1.62),(0,-1.4,.86),24,3.4,8),O=((X,-6.2,1.55),(X,2.0,1.62),30,7.8,11))
o=sys.argv[1];os.makedirs(o,exist_ok=True)
for q in sys.argv[3:]:k,w,h=q.split(':');e,g,l,f,s=CAMS[k];t1=time.time();shoot(e,g,l,f'{o}/{k}.png',int(w),int(h),int(sys.argv[2]),f,s);print(k,round(time.time()-t1,1),flush=True)
