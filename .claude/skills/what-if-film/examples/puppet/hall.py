"""The hall.  All of it is bubble wrap.   hall.py DIR SPP cam:W:H .."""
from sets import *;import time
reset();light((62,0,200),2.2,('CFE8F4','F4F4EA'),.9,2.,'FFE8C4');S=bpy.context.scene;wl=mat('7CC0A8',.85,.04,.10,5);wn=mat('F4EBDA',.5,.04,.08,10);wt=WH();X0,Y0,Y1=1.25,-3.8,6.2
box((-X0-.05,1.2,1.45),(.05,5.1,1.5),wl,0);RW=[box((X0+.05,1.2,1.45),(.05,5.1,1.5),wl,0)];box((0,Y1+.05,1.45),(1.4,.05,1.5),mat('8CCAB4',.85,.04,.1,5),0);box((0,1.2,2.95),(1.4,5.1,.04),mat('FBF4E6',.8),0)
def wain(x,q,L):
    L.append(box((x,1.2,.46),(.02,5.0,.44),wn,.004));L.append(box((x+q*.01,1.2,.92),(.03,5.0,.03),wt,.01));L.append(box((x+q*.01,1.2,.07),(.03,5.0,.07),wt,.01));L+= [box((x+q*.02,y,.47),(.008,.19,.29),mat('FBF4E6',.5),.012) for y in np.arange(-3.4,6.1,.52)]
wain(-X0+.02,1,[]);wain(X0-.02,-1,RW)
for x,q,LL in((-X0,1,None),(X0,-1,RW)):   # stripes
    for y in np.arange(-3.7,6.2,.40):
        o=box((x+q*.004,y,1.95),(.003,.075,1.0),mat('94D2BC',.85),0);LL.append(o) if LL is not None else 0
bricks_=0;boards(-1.3,1.3,Y0,Y1,seed=4)
# the front door, with coloured glass and the sun behind it
gl=lambda c:mat(c,.2,0,0,spec=.4,emit=.95);box((0,Y1-.02,1.12),(.58,.03,1.12),mat('E8B23A',.45,.12,.15,7,'woodz',coat=.3),.02);[box((q*.66,Y1-.04,1.16),(.07,.05,1.20),wt,.012) for q in(-1,1)];box((0,Y1-.04,2.36),(.74,.05,.08),wt,.012)
[box((-.30+.20*i,Y1-.06,1.62+.24*j),(.092,.006,.112),gl(('F08A6A','F6D27A','8ED0E0','F4B0C8')[(i*2+j)%4]),.004) for i in range(4) for j in range(3)];[box((q*.26,Y1-.06,.62),(.19,.012,.36),mat('F2C45A',.45,.12,.15,7,'woodz',coat=.3),.02) for q in(-1,1)];lathe((.46,Y1-.07,1.02),[(.02,0),(.05,.03),(.04,.07),(.001,.08)],mat('C98A2E',.25,met=.7,spec=.8),20,Rx(90),cap=0);box((0,Y1-.065,1.18),(.13,.01,.03),mat('C98A2E',.3,met=.7,spec=.8),.006)
for i,z in enumerate((2.62,)):[box((-.45+.30*k,Y1-.03,z),(.13,.008,.11),gl(('8ED0E0','F6D27A')[k%2]),.004) for k in range(4)]
# hooks and coats, shoes, umbrella stand, pictures, a mirror
box((-X0+.03,1.7,1.72),(.022,.85,.06),mat('8A5230',.5,.2,.1,7,coat=.2),.01)
for i,(c,l) in enumerate((('E2463E',.78),('F6C445',.62),('3E6AB8',.86),('C98A4C',.80))):
    y=1.06+.42*i;lathe((-X0+.06,y,1.72),[(.012,0),(.02,.06),(.001,.075)],mat('D9A441',.3,met=.6),12,Ry(90),cap=0);rb((-X0+.13,y,1.66-l/2),(.085,.155,l/2),.07,mat(c,.9,.06,.25,30));[rb((-X0+.15,y+q*.17,1.60-l*.36),(.055,.050,l*.36),.045,mat(c,.9,.06,.25,30),Rx(q*6)) for q in(-1,1)]
for i,(c,y) in enumerate((('E2263C',.98),('F6F3FA',1.16),('5A3E30',1.50),('5A3E30',1.70),('4AA85E',2.10),('4AA85E',2.28))):rb((-X0+.20,y,.055),(.115,.050,.050),.045,mat(c,.5,coat=.4))
for y,w,h,c,sc in((-1.6,.22,.28,'E8B23A',('BFE0EC',[([(-1,-1),(1,-1),(1,-.1),(0,.3),(-1,-.2)],'6DB36A')])),(-.75,.17,.21,'E8604C',None),(.10,.20,.25,'8A5230',None)):
    box((-X0+.02,y,1.80),(.02,w,h),mat(c,.4,coat=.3),.012);box((-X0+.036,y,1.80),(.008,w*.80,h*.82),mat(('BFE0EC','F6D88A','F4C6D0')[int(abs(y*3))%3],.6),0);[lathe((-X0+.046,y+q*.05,1.80+p),[(.001,0),(r_,0)],mat(cc,.8),18,Ry(90),cap=0) for q,p,r_,cc in((-1,.02,.055,'F4EEF8'),(1,-.02,.062,'F4EEF8'))]
lathe((-X0+.22,-2.5,0),[(.10,0),(.13,.45),(.115,.45),(.09,.03)],mat('3E8FC4',.25,coat=.7),28);[tube([(-X0+.20+.05*q,-2.5+.04*q,.1),(-X0+.16+.10*q,-2.5-.05*q,.92)],.022,mat(c,.7)) for q,c in((-1,'E2463E'),(1,'4AA85E'))]
# at the far end: a little table, and the biscuits
TB=[];wd=mat('9A5E34',.45,.2,.12,7,'woody',coat=.3);TB.append(box((.80,5.30,.74),(.30,.34,.025),wd,.012));TB+=[box((.80+p*.25,5.30+q*.28,.37),(.025,.025,.36),wd,.008) for p in(-1,1) for q in(-1,1)]
TB+=[lathe((.80,5.30,.765),[(.10,0),(.165,.03),(.175,.17),(.13,.27),(.13,.30)],mat('F4EEE0',.2,.02,.02,12,coat=.8),40),lathe((.80,5.30,1.065),[(.15,0),(.145,.035),(.05,.07),(.035,.10),(.055,.135),(.001,.16)],mat('3E86D8',.25,coat=.8),36)];[TB.append(lathe((.80+.176*math.sin(a),5.30-.176*math.cos(a),.90),[(.001,.012),(.062,.010),(.066,0)],mat('D89A4A',.8,.2,.4,30),20,Rz(math.degrees(a))@Rx(90),cap=0)) for a in(-.55,.15)]
# the ceiling light
tube([(0,1.4,2.95),(0,1.4,2.55)],.010,mat('2A2140'));lathe((0,1.4,2.32),[(.24,0),(.16,.18),(.05,.24)],mat('F0668E',.5,emit=.35),34,cap=0);[lathe((0,1.4,2.36),[(.07*math.sin(q),-.07*math.cos(q)) for q in np.linspace(.01,math.pi-.01,14)],mat('FFF4D0',.5,emit=4.),20,cap=0)]
# and the floor
bw=mat('BCE6FC',.05,.01,0,spec=.9,coat=1.)
nt=bw.node_tree;B_=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0];B_.inputs['Alpha'].default_value=.62;r=np.random.default_rng(3);nx,ny=128,520;gx=np.linspace(-X0+.02,X0-.02,nx//4);gy=np.linspace(-3.3,6.0,ny//4)
hf=lambda x,y:.030+.014*math.sin(x*3.1+y*1.3)*math.sin(y*2.3)+.010*math.sin(y*5.1+x*2);v=[(x,y,hf(x,y)) for y in gy for x in gx];n=len(gx);obj(v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(gy)-1) for i in range(n-1)],bw,smooth=1)
pr=[(.034*math.cos(a),.026*math.sin(a)) for a in np.linspace(0,math.pi/2,5)];k=9;dv=[];df=[]
for a,b in pr[:-1]:dv+=[(a*math.cos(q),a*math.sin(q),b) for q in np.arange(k)*2*math.pi/k]
dv.append((0,0,pr[-1][1]));m_=len(pr)-1
for i in range(m_-1):df+=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for j in range(k)]
df+=[((m_-1)*k+j,(m_-1)*k+(j+1)%k,m_*k) for j in range(k)];dv=np.array(dv);V_=[];F_=[]
for j,y in enumerate(np.arange(-3.25,5.95,.072)):
    for i,x in enumerate(np.arange(-X0+.05+(.041 if j%2 else 0),X0-.04,.082)):q=len(V_)*len(dv);V_.append(dv+A(x,y,hf(x,y)));F_+=[tuple(z+q for z in f) for f in df]
obj(np.concatenate(V_),F_,bw,smooth=1)
lathe((-.55,-2.75,.24),[(.20,-.42),(.20,.42)],bw,40,Ry(90));lathe((-.55,-2.75,.24),[(.05,-.43),(.05,.43)],mat('B98A5A',.9),20,Ry(90))
for x,y,p,c,z in((0,4.6,74,'FFDC9A',2.8),(0,1.0,58,'FFF0D8',2.85),(0,-2.4,60,'F0F6FF',2.8)):l=bpy.data.lights.new('a','AREA');l.energy=p;l.size=1.3;l.color=lin(c)[:3];o=bpy.data.objects.new('a',l);o.location=(x,y,z);S.collection.objects.link(o)
FL=[]
CAMS=dict(H=((0,-3.55,1.28),(0,3.0,.92),25,5.0,9),L=((.30,-2.3,.17),(-.02,3.0,.40),27,2.2,7),X=((5.4,1.35,1.12),(-1.2,1.35,1.02),31,6.2,11),J=((-.10,3.2,1.12),(.62,5.4,.95),36,2.2,4.5))
o=sys.argv[1];os.makedirs(o,exist_ok=True)
for q in sys.argv[3:]:
    k,w,h=q.split(':')
    if k=='X':[setattr(z,'hide_render',True) for z in RW+TB];l=bpy.data.lights.new('b','AREA');l.energy=90;l.size=3;o2=bpy.data.objects.new('b',l);o2.location=(3.4,1.4,3.4);o2.rotation_euler=(0,math.radians(50),0);S.collection.objects.link(o2)
    e,g,l,f,s=CAMS[k];t1=time.time();shoot(e,g,l,f'{o}/{k}.png',int(w),int(h),int(sys.argv[2]),f,s);print(k,round(time.time()-t1,1),flush=True)
    if k=='X':[setattr(z,'hide_render',False) for z in RW+TB];o2.hide_render=True
