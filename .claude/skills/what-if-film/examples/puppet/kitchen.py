"""The kitchen, and what is behind the fridge.   kitchen.py DIR SPP cam:W:H ..   (K shut, O swung open, R the room, U looking up the shelves)"""
from sets import *;import time
reset();S=bpy.context.scene;light((52,0,-28),3.2,('CFE8F4','F6F2E6'),.95);wt=WH();oak=mat('B8793F',.45,.2,.12,7,'woodx',coat=.3);br=mat('C98A2E',.3,met=.7)
al=lambda p,e,c='FFF0D8',s=1.5:(lambda l,o:(setattr(l,'energy',e),setattr(l,'size',s),setattr(l,'color',lin(c)[:3]),setattr(o,'location',p),S.collection.objects.link(o)))(*(lambda l:(l,bpy.data.objects.new('a',l)))(bpy.data.lights.new('a','AREA')))
# floor in checks, tiled wall, cupboards
b=Batch(3)
for i in range(-9,10):
    for j in range(-9,8):b.box((.42*i,.42*j,-.02),(.206,.206,.02),('F4EEDC','7CC0B8')[(i+j)%2],None,.03)
b.done(mat('FFFFFF',.3,.03,.05,20,attr=1,coat=.4),bevel=.005,seg=1);Y=3.0;wl=mat('F6C9A8',.85,.04,.08,5)
fx=1.35;fw=.46;FH=1.86   # where the fridge lives: a hole in the wall behind it
box((fx-fw+.02-3.4,Y+.1,2.9),(3.4,.1,2.9),wl,0);box((fx+fw-.02+2.4,Y+.1,2.9),(2.4,.1,2.9),wl,0);box((fx,Y+.1,(FH-.04+5.8)/2),(fw-.02,.1,(5.8-FH+.04)/2),wl,0)
b=Batch(5)
for i in range(-24,5):
    for j in range(4):b.box((-1.05+.115*i*1.0,Y-.012,1.02+.115*j),(.054,.012,.054),('FBF7EC','BFE4E0','F2B8A0')[(i*3+j*5)%7%3],None,.03)
b.done(mat('FFFFFF',.2,.02,.02,20,attr=1,coat=.7),bevel=.004,seg=1)
cb=mat('3F9A94',.5,.05,.05,10,coat=.25);box((-1.55,Y-.31,.44),(2.35,.29,.42),cb,.012);box((-1.55,Y-.33,.90),(2.40,.33,.03),oak,.01);box((-1.55,Y-.30,.05),(2.33,.24,.05),mat('2A5A58',.8),0)
for i in range(5):x=-3.42+.94*i;box((x,Y-.615,.47),(.43,.012,.34),mat('4FACA4',.5,.05,.05,10,coat=.25),.012);box((x+.33,Y-.64,.66),(.012,.014,.07),br,.005)
for i in range(3):x=-3.3+.95*i;box((x,Y-.19,1.98),(.44,.18,.36),cb,.012);box((x,Y-.385,1.98),(.40,.012,.32),mat('4FACA4',.5,.05,.05,10,coat=.25),.012);box((x+.31,Y-.41,1.78),(.012,.014,.06),br,.005)
# cooker, kettle, toaster, biscuit tin, plants, window
box((-.05,Y-.32,.935),(.30,.27,.012),mat('2A2840',.3,coat=.6),.006);[lathe((-.05+p*.14,Y-.32+q*.12,.95),[(.09,0),(.08,.012),(.03,.012)],mat('4A4860',.4,met=.4),24,cap=0) for p in(-1,1) for q in(-1,1)];lathe((-.19,Y-.20,.965),[(.10,0),(.125,.05),(.11,.14),(.05,.19),(.001,.20)],mat('E2463E',.2,.02,0,coat=.9),32);tube([(-.29,Y-.20,1.10),(-.19,Y-.20,1.24),(-.09,Y-.20,1.10)],.012,mat('2A2140'));tube([(-.08,Y-.20,1.04),(.00,Y-.20,1.12)],.018,mat('E2463E',.2,coat=.9))
rb((-1.10,Y-.25,1.03),(.17,.10,.10),.04,mat('F2C14E',.25,coat=.8));[box((-1.10,Y-.25+q*.035,1.14),(.12,.012,.03),mat('D89A4A',.8),.006) for q in(-1,1)]
window(-2.05,1.62,.62,.46,Y,None,0);[box((-2.05+q*.72,Y-.05,1.66),(.13,.03,.62),mat('F6D04A',.9,.05,.1,40),.02) for q in(-1,1)] if 0 else 0;curtain(-2.86,-2.56,Y-.07,1.12,2.20,'F6D04A',2,30);curtain(-1.54,-1.24,Y-.07,1.12,2.20,'F6D04A',4,30);plant((3.05,2.5,0),1.25,'3E86D8',2)
lathe((-2.55,Y-.22,.93),[(.06,0),(.08,.10),(.07,.12)],mat('D8734A',.7),24);leaves(ball_pts((-2.55,Y-.22,1.12),.12,120,3)[0],ball_pts((-2.55,Y-.22,1.12),.12,120,3)[1],.05,GR,3)
table((-1.4,.55,0),.72,.46,.72);chair((-1.75,1.15,0),0,'F2C14E');chair((-1.05,1.15,0),0,'E8623E');chair((-2.42,.55,0),90,'3E86D8');mug((-1.65,.45,.742));mug((-1.15,.62,.742),'F0668E');lathe((-1.4,.62,.742),[(.13,0),(.17,.05),(.16,.055),(.11,.02)],mat('F6F3EC',.3,coat=.5),32);[lathe((-1.4+.06*math.cos(a),.62+.06*math.sin(a),.80),[(.045*math.sin(q),-.045*math.cos(q)) for q in np.linspace(.01,math.pi-.01,12)],mat(c,.35,coat=.6),18,cap=0) for a,c in((0,'E2463E'),(2.1,'7AC04A'),(4.2,'F6B02E'))]
tube([(-1.4,.55,2.9),(-1.4,.55,2.2)],.010,mat('2A2140'));lathe((-1.4,.55,1.98),[(.26,0),(.20,.12),(.05,.22)],mat('F2C14E',.5,emit=.3),36,cap=0)
# the fridge: big, cream, round-shouldered, covered in magnets
def fridge(ang):
    R=Rz(ang);H0=A(fx+fw,Y-.62,0);P=lambda x,y,z:H0+R@A(x,y,z);L=[];c=mat('F4ECD2',.22,.02,0,spec=.6,coat=.9);w=fw-.01
    v=(-w,.32,.93);L.append(rb(P(*v),(w,.31,.91),.09,c,R));L.append(rb(P(-w,-.015,1.45),(w-.012,.035,.36),.03,c,R));L.append(rb(P(-w,-.015,.55),(w-.012,.035,.50),.03,c,R))
    for z,h in((1.24,.09),(.86,.13)):L.append(box(P(-2*w+.10,-.075,z),(.014,.014,h),br,.006,R));L+=[box(P(-2*w+.10,-.055,z+q*h*.85),(.012,.02,.012),br,.003,R) for q in(-1,1)]
    L.append(box(P(-w,-.056,1.66),(.13,.004,.024),br,.004,R))
    for x,z,cl,k in((-.30,1.52,'E2463E',0),(-.55,1.40,'3E86D8',1),(-.24,1.24,'F6C445',2),(-.60,.80,'5AB45E',0),(-.34,.66,'F0668E',1)):L.append(box(P(x,-.058,z-.07),(.085,.003,.065),mat(('FBF7FF','FFF2C8','E8F4FF')[k],.8),0,R));L.append(lathe(P(x,-.062,z),[(.001,.014),(.022,.010),(.024,0)],mat(cl,.3,coat=.6),16,R@Rx(90),cap=0));L.append(box(P(x,-.062,z-.08),(.045,.002,.028),mat(cl,.8),0,R))
    return L
SH_=fridge(0);OP=fridge(-68)
# --- the secret room: through the hole, deep and tall
rm=mat('6A4A8A',.9,.06,.10,5);x0,x1,y0,y1,HT=fx-2.2,fx+2.2,Y+.2,Y+4.6,5.2
RM=[box((fx,y1,HT/2),(2.2,.05,HT/2),rm,0),box((x0,(y0+y1)/2,HT/2),(.05,2.2,HT/2),rm,0),box((x1,(y0+y1)/2,HT/2),(.05,2.2,HT/2),rm,0)];boards(x0,x1,y0-.1,y1,('8A5A34','7A4C2A','966640'),seed=6,z=-.012);cl_=mat('3A2A6A',.9);box((fx,(y0+y1)/2,HT+.05),(2.2,2.3,.05),cl_,0);rs=np.random.default_rng(3);[lathe((fx+rs.uniform(-2,2),y0+rs.uniform(.3,4.2),HT-.004),[(.001,0),(rs.uniform(.015,.04),0)],mat('FFE89A',.5,emit=2.2),5,Rx(180),cap=0) for _ in range(46)]
r=np.random.default_rng(11);PAL=('E2463E','3E86D8','F6C445','5AB45E','8A5AC8','F08A3A','F0668E','4AC0C8','F6F0E4')
def ball(p,q,c):lathe(p+A(0,0,q),[(q*math.sin(a),-q*math.cos(a)) for a in np.linspace(.01,math.pi-.01,14)],mat(c,.4,coat=.5),20,cap=0)
def thing(p,k):   # one lost thing
    c=PAL[int(r.integers(9))];d=PAL[int(r.integers(9))];g=mat('F2C14E',.2,.03,0,spec=.8,met=.6)
    if k==0:ball(p,r.uniform(.07,.11),c)
    elif k==1:lathe(p,[(.07,0),(.075,.02),(.02,.05),(.02,.10),(.07,.15),(.085,.25),(.075,.25)],g,22,cap=0);[tube([p+A(q*.075,0,.22),p+A(q*.125,0,.20),p+A(q*.07,0,.14)],.008,g) for q in(-1,1)]
    elif k==2:rb(p+A(0,0,.10),(.07,.06,.08),.05,mat(c,.9,.05,.2,40));ball(p+A(0,0,.16),.065,c);[ball(p+A(q*.055,0,.26),.022,c) for q in(-1,1)];[ball(p+A(q*.026,-.058,.215),.009,'1E1220') for q in(-1,1)]
    elif k==3:box(p+A(0,0,.09),(.10,.08,.09),mat(c,.7),.01);box(p+A(0,-.081,.09),(.018,.002,.09),mat(d,.7),0);box(p+A(0,0,.185),(.018,.08,.004),mat(d,.7),0)
    elif k==4:[box(p+A(-.07+.05*i,0,.10+.01*(i%2)),(.022,.07,.10+.01*(i%2)),mat(PAL[(i*4+int(p[2]*7))%9],.6),.004) for i in range(4)]
    elif k==5:lathe(p,[(.12,.0),(.12,.012),(.075,.02),(.07,.12),(.001,.13)],mat(c,.8,.04,.1,40),26);lathe(p,[(.074,.03),(.073,.055)],mat(d,.7),26,cap=0)
    elif k==6:lathe(p,[(.05,0),(.065,.04),(.05,.12),(.03,.15),(.035,.18)],mat(c,.3,coat=.7),24);leaves(ball_pts(p+A(0,0,.24),.07,60,3)[0],ball_pts(p+A(0,0,.24),.07,60,3)[1],.04,GR,2)
    elif k==7:[rb(p+A(q*.05,0,.045),(.035,.09,.04),.03,mat(c,.5,coat=.4)) for q in(-1,1)]
    else:lathe(p+A(0,0,.09),[(.001,-.02),(.085,-.02),(.085,.02),(.001,.02)],mat(d,.4,coat=.4),26,Rx(90),cap=0);lathe(p+A(0,-.022,.09),[(.001,0),(.066,0)],mat('FBF7FF',.5),26,Rx(90),cap=0);box(p+A(0,-.026,.115),(.005,.001,.028),mat('1E1220'),0);box(p+A(.016,-.026,.09),(.018,.001,.005),mat('1E1220'),0)
for lv in range(8):
    z=.22+.60*lv
    box((fx,y1-.24,z),(2.14,.20,.022),oak,.006);[box((q,(y0+y1)/2-.09,z+.0015),(.20,2.03,.0212),oak,.006) for q in(x0+.24,x1-.24)]
    x=fx-1.80
    while x<fx+1.85:thing(A(x,y1-.24,z+.022),int(r.integers(9)));x+=r.uniform(.24,.33)
    for q in(x0+.24,x1-.24):
        y=y0+.45
        while y<y1-.55:thing(A(q,y,z+.022),int(r.integers(9)));y+=r.uniform(.27,.36)
[box((fx-2.05+1.025*i,y1-.24,HT/2),(.022,.20,HT/2),oak,.006) for i in range(5)]
# the umbrellas, the wooden leg, a rug, a ladder, a lamp of its own
lathe((fx-1.35,Y+3.35,0),[(.16,0),(.20,.42),(.18,.42),(.15,.03)],mat('3E8FC4',.25,coat=.7),28);[(tube([(fx-1.35+.07*math.cos(i*1.05),Y+3.35+.07*math.sin(i*1.05),.1),(fx-1.35+.20*math.cos(i*1.05),Y+3.35+.16*math.sin(i*1.05),.92)],.028,mat(PAL[i],.7)),) for i in range(6)]
lg=mat('A86A38',.45,.2,.2,8,'woodz',coat=.4);tube([(fx+1.30,Y+3.30,.12),(fx+1.32,Y+3.35,.55),(fx+1.36,Y+3.42,1.02)],.062,lg,sp=0);rb((fx+1.25,Y+3.18,.055),(.065,.14,.050),.04,lg);[tube([(fx+1.36-.075,Y+3.42,z),(fx+1.36+.075,Y+3.42,z)],.016,br,sp=0) for z in(.92,.98)]
lathe((fx,Y+2.4,.003),[(.001,.008),(1.05,.008),(1.10,0)],mat('E2463E',.95,.06,.3,50),60);lathe((fx,Y+2.4,.006),[(.70,.008),(.86,.008)],mat('F6D04A',.95,.06,.3,50),60,cap=0)
[tube([(fx+.55+q*.20,Y+4.05-.0,0),(fx+.55+q*.20,Y+4.28,3.6)],.028,oak,sp=0) for q in(-1,1)];[tube([(fx+.35,Y+4.06+.0635*z,z),(fx+.75,Y+4.06+.0635*z,z)],.020,oak,sp=0) for z in np.arange(.3,3.5,.32)]
tube([(fx,Y+2.4,HT),(fx,Y+2.4,3.35)],.010,mat('2A2140'));lathe((fx,Y+2.4,3.10),[(.30,0),(.22,.14),(.05,.26)],mat('F2C14E',.5,emit=.8),36,cap=0);lathe((fx,Y+2.4,3.08),[(.09*math.sin(q),-.09*math.cos(q)) for q in np.linspace(.01,math.pi-.01,14)],mat('FFF4D0',.5,emit=5.),20,cap=0)
al((fx,Y+2.2,3.0),150,'FFD89A',1.2);al((fx,Y+2.4,4.9),70,'C8B0FF',1.6);al((fx,Y+1.0,2.0),26,'FFE0B0',.8);al((-1.2,.6,2.9),60)
CAMS=dict(K=((.15,-3.0,1.42),(.15,3.0,1.22),27,5.6,9),O=((fx-.25,-.55,1.42),(fx-.06,Y+1.5,1.22),29,3.7,7),R=((fx,Y+.42,1.35),(fx,y1,1.52),20,3.0,8),U=((fx,Y+.60,.62),(fx+.05,Y+4.0,3.25),18,3.6,8))
o=sys.argv[1];os.makedirs(o,exist_ok=True)
for q in sys.argv[3:]:k,w,h=q.split(':');[setattr(x,'hide_render',k!='K') for x in SH_];[setattr(x,'hide_render',k in'KRU') for x in OP];e,g,l,f,s=CAMS[k];t1=time.time();shoot(e,g,l,f'{o}/{k}.png',int(w),int(h),int(sys.argv[2]),f,s);print(k,round(time.time()-t1,1),flush=True)
