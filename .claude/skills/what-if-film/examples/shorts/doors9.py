"""Nan's landing, which has too many doors, and what is behind them.   doors9.py DIR cam.."""
import sys
from sets import *;from paint import *
reset();S=bpy.context.scene;wt=WH();K_=sys.argv[2]
def al(p,e,c='FFF0D8',s=1.4,rot=None):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=s;l.color=lin(c)[:3];o=bpy.data.objects.new('a',l);o.location=p;S.collection.objects.link(o)
    if rot:o.rotation_euler=[math.radians(q) for q in rot]
def txt(s,p,z,m,rot=(90,0,0),ex=.008):t=bpy.data.curves.new('t','FONT');t.body=s;t.size=z;t.align_x='CENTER';t.align_y='CENTER';t.extrude=ex;o=bpy.data.objects.new('t',t);S.collection.objects.link(o);o.location=p;o.rotation_euler=[math.radians(q) for q in rot];t.materials.append(m)
def sph(c,r,m,sq=(1,1,1),n=40):return lathe(c,[(r*math.sin(q),-r*math.cos(q)*sq[2]) for q in np.linspace(.01,math.pi-.01,24)],m,n,np.diag([sq[0],sq[1],1]),cap=0)
DC=('E2463E','F2B632','3E86D8','8A5AD8','3FA06A','F0668E','E8783A','2F9AA8')
if K_[1] in 'HJWK' and K_[0]=='d':   # the landing
    light((60,0,200),1.0,('CFE8F4','F4F4EA'),.55,2.,'FFE8C4');X=1.30;Y0,Y1=-3.,13.;M_=(Y0+Y1)/2;L_=(Y1-Y0)/2;wl=mat('F0A6B8',.85,.04,.10,5);st=mat('F6BECB',.85);wn=mat('F8EFE0',.5,.04,.08,10)
    DY=[-1.4+1.75*i for i in range(8)]
    for q in(-1,1):
        box((q*(X+.05),M_,1.7),(.05,L_,1.7),wl,0);[box((q*(X-.003),y,2.2),(.003,.06,1.2),st,0) for y in np.arange(Y0+.2,Y1,.35)];box((q*(X-.01),M_,.44),(.016,L_,.42),wn,.004);box((q*(X-.02),M_,.88),(.03,L_,.028),wt,.01);box((q*(X-.02),M_,.08),(.03,L_,.08),wt,.01)
        for i,y in enumerate(DY):
            c=DC[(i*3+(q>0)*4)%8];m=mat(c,.4,.10,.1,7,'woodz',coat=.45);x=q*(X-.03);box((x,y,1.04),(.03,.43,1.04),m,.01);[box((x-q*.032,y+p*.19,z),(.010,.13,h),mat(c,.4,.1,.1,7,'woodz',coat=.5),.018) for p in(-1,1) for z,h in((.55,.34),(1.45,.42))]
            [box((x-q*.01,y+p*.50,1.08),(.055,.075,1.14),wt,.014) for p in(-1,1)];box((x-q*.014,y,2.245),(.062,.62,.10),wt,.014);lathe((x-q*.03,y-.33,1.02),[(.02,0),(.05,.03),(.045,.07),(.001,.085)],mat('D9A441',.25,met=.7,spec=.8),20,Ry(-90*q),cap=0);lathe((x-q*.035,y,1.72),[(.001,0),(.10,0),(.10,.012)],mat('D9A441',.3,met=.6),26,Ry(-90*q),cap=0)
    boards(-1.4,1.4,Y0,Y1,('B9793F','A86A36','C98A4C'),seed=4);box((0,M_,.006),(.62,L_,.008),mat('3E5AB0',.95,.08,.4,70),0);[box((q*.54,M_,.010),(.035,L_,.008),mat('F6C445',.95),0) for q in(-1,1)];[box((0,y,.0145),(.20,.20,.002),mat('F6C445',.95),0,Rz(45)) for y in np.arange(Y0+.5,Y1,.9)]
    box((0,M_,3.4),(1.4,L_,.04),mat('FBF4E6',.8),0);box((0,Y1+.05,1.7),(1.4,.05,1.7),mat('F6BECB',.85),0);box((0,Y0-.05,1.7),(1.4,.05,1.7),wl,0)
    # the little white door at the end, with a glow round it
    box((0,Y1-.03,.86),(.36,.03,.86),mat('FFFFFF',.35,coat=.5,emit=.25),.02);[box((q*.44,Y1-.04,.90),(.07,.05,.96),mat('F6C445',.35,met=.5,coat=.3),.014) for q in(-1,1)];box((0,Y1-.045,1.845),(.54,.058,.08),mat('F6C445',.35,met=.5,coat=.3),.014);lathe((0,Y1-.07,1.36),[(.001,0),(.14,0),(.14,.01)],mat('3E86D8',.4),30,Rx(90),cap=0)
    sph((0,Y1-.09,1.43),.032,wt);box((0,Y1-.085,1.335),(.030,.006,.055),wt,.01);[box((q*.014,Y1-.085,1.26),(.010,.006,.035),wt,.004) for q in(-1,1)]
    for y in(-.5,3.,6.5,10.):tube([(0,y,3.4),(0,y,2.98)],.010,mat('2A2140'));lathe((0,y,2.74),[(.24,0),(.16,.18),(.04,.24)],mat('2F9AA8',.5,emit=.35),34,cap=0);sph((0,y,2.78),.07,mat('FFF4D0',.5,emit=5.));al((0,y,2.66),58)
    al((0,12.2,2.6),26,'FFFFFF',.8);[frame_(0,0,.1,.1,0,'E8B23A',('BFE0EC',[])) for _ in ()]
    # nan's things: a table with a vase, a cat picture
    for y,q in((.35,1),(5.6,-1)):box((q*(X-.18),y-.88+.9,.74),(.16,.20,.02),mat('8A5230',.45,.2,.1,7,coat=.3),.01) if 0 else None
if K_[0]=='w' and K_[1]=='S':   # under the sea
    light((20,0,-20),3.2,('1E7AC8','7AD8F0'),1.15,col='CFF4FF');sd=mat('F2DCA8',.9,.1,.5,6);gx=np.arange(-14,14.1,.35);gy=np.arange(-7,26,.35);f=lambda x,y:.16*math.sin(x*.9+y*.4)+.06*math.sin(y*3+x*.5)+max(0,(y-7)*.16)*abs(math.sin(x*.35+1));n=len(gx);obj([(x,y,f(x,y)) for y in gy for x in gx],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(gy)-1) for i in range(n-1)],sd,smooth=1)
    r=np.random.default_rng(3)
    for i in range(26):   # corals, fans and tubes
        x,y=r.uniform(-6,6),r.uniform(1.,11);
        if abs(x)<1.1 and y<5:x+=2.4*(1 if x>0 else -1)
        c=('F0507A','F6A03A','8A5AD8','F6D04A','3FC0B0','FF7A5A')[i%6];m=mat(c,.5,.1,.25,20,coat=.3);z=f(x,y);h=r.uniform(.5,1.7)
        if i%3==0:[tube([(x+.16*k-.3,y+.1*math.sin(k*2),z),(x+.2*k-.38,y,z+h*(.5+.5*r.random()))],.085*r.uniform(.8,1.2),m,sp=0) for k in range(5)]
        elif i%3==1:
            for k in range(7):a=math.radians(-60+20*k);tube([(x,y,z),(x+.35*h*math.sin(a),y,z+.55*h*math.cos(a)),(x+.75*h*math.sin(a*1.1),y+.05,z+h*math.cos(a))],[.07,.055,.03],m)
        else:sph((x,y,z+.2*h),.45*h,m,(1,1,.8));[sph((x+.45*h*math.cos(a)*math.cos(b_),y-.45*h*abs(math.sin(a))*math.cos(b_),z+.2*h+.36*h*math.sin(b_)),.05*h,mat('FFFFFF',.5),(1,1,1),10) for a in np.linspace(0,3.1,6) for b_ in(.2,.8)]
    for i in range(16):x,y=r.uniform(-7,7),r.uniform(2.5,12);x+=1.6*(1 if x>0 else -1);h=r.uniform(1.8,3.8);tube([(x+.18*math.sin(k*1.1+i),y,f(x,y)+h*k/6) for k in range(7)],.055,mat(('3FA06A','5FC080')[i%2],.6,.1,.2,10))
    [rb((x,y,z),h,.25,mat('5A7A9A',.85,.15,.5,4),Rz(a)) for x,y,z,h,a in((-4.6,7,.8,(1.3,1.,1.3),20),(4.9,8,.9,(1.5,1.1,1.5),-15),(-7,12,1.4,(2.,1.5,2.4),0),(6.6,14,1.2,(2.2,1.4,2.2),30))]
    box((2.6,4.2,.42),(.42,.28,.24),mat('8A5230',.5,.2,.2,7,'woodx'),.03);lathe((2.6,4.2,.64),[(.28,-.42),(.28,.42)],mat('9A5E34',.5,.2,.2,7,'woodx'),30,Ry(90));[box((2.6+q*.3,4.2,.66),(.035,.30,.30),mat('E8B23A',.3,met=.7),.01) for q in(-1,1)]
if K_[0]=='w' and K_[1]=='O':   # the moon, more or less
    light((62,0,40),4.6,('0A0630','241A6A'),.35,col='FFF6E0');gm=mat('B9B4D8',.9,.12,.5,4);r=np.random.default_rng(5);CR=[(r.uniform(-7,7),r.uniform(-3,16),r.uniform(.4,1.3)) for _ in range(22)];gx=np.arange(-16,16.1,.28);gy=np.arange(-6,24,.28)
    def f(x,y):
        z=.10*math.sin(x*.6)*math.cos(y*.5)-.006*(x*x+(y-2)**2)*.35
        for a,b,c in CR:d=math.hypot(x-a,y-b)/c;z+=(-.22*c*(1-d*d) if d<1 else .16*c*math.exp(-(d-1)*4)) if d<2.4 else 0
        return z
    n=len(gx);obj([(x,y,f(x,y)) for y in gy for x in gx],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(gy)-1) for i in range(n-1)],gm,smooth=1)
    sph((-5.5,34,13),6.,mat('3E8AE0',.5,.5,.1,2.2,emit=.12));[sph((-5.5+a,28.6+abs(a)*.3,13+b),q,mat('5FC080',.7),(1,.35,.8)) for a,b,q in((-1.8,1.6,1.7),(1.9,-.8,1.9),(-.4,-3.,1.2))]
    sph((9.5,40,20),3.2,mat('F2A84A',.5,.3,.1,3,emit=.15));lathe((9.5,40,20),[(4.2,-.03),(5.6,-.03),(5.6,.03),(4.2,.03)],mat('F6D8A0',.6,emit=.15),70,Rx(18)@Ry(20),cap=0)
    for _ in range(330):a=r.uniform(-1.3,1.3);b=r.uniform(-.05,1.2);R_=70;sph((R_*math.sin(a),R_*math.cos(a)*math.cos(b),R_*math.sin(b)+1),r.choice((.07,.11,.17,.28)),mat('FFF6E0',emit=3.),n=6)
    [rb((x,y,f(x,y)+.1),(h,h*.8,h*.6),h*.3,gm,Rz(x*50)) for x,y,h in((-2.6,3.5,.35),(3.1,5.,.5),(2.2,1.8,.2),(-4.,7,.7))];tube([(2.3,4.6,0),(2.3,4.6,1.9)],.025,wt,sp=0);box((2.68,4.6,1.66),(.36,.01,.22),mat('F0507A',.7),.004)
if K_[0]=='w' and K_[1]=='C':   # somebody's big day
    light((58,0,0),1.2,('CFE8F4','F4F4EA'),.75,2.,'FFE8C4');wl=mat('F4EBDC',.85,.05,.1,4);box((0,14.05,4),(5,.05,4),wl,0);[box((q*4.55,5,4),(.05,9.5,4),wl,0) for q in(-1,1)];box((0,5,8),(5,9.5,.05),mat('E8DCC8',.8),0);boards(-4.6,4.6,-4.5,14,('C8A070','BE9664','D2AC7C'),.3,seed=3);box((0,4.4,.008),(.75,9,.01),mat('D8324E',.95,.08,.4,60),0)
    oak=mat('9A5E34',.45,.2,.12,7,'woodx',coat=.35)
    for j in range(6):
        y=-.6+1.55*j
        for q in(-1,1):
            box((q*2.55,y,.46),(1.45,.24,.035),oak,.012);box((q*2.55,y+.26,.78),(1.45,.03,.36),oak,.014);box((q*1.10,y+.06,.56),(.045,.32,.56),mat('8A5230',.45,.2,.1,7,'woodz',coat=.35),.02);lathe((q*1.02,y+.02,.96),[(.001,-.02),(.09,.0),(.12,.08),(.06,.15),(.001,.16)],wt,14);[sph((q*1.0+.09*math.cos(a),y-.04+.07*math.sin(a),1.04+.05*(int(a*2)%2)),.055,mat(('F0668E','FFFFFF','F6C445')[int(a*3)%3],.7),n=10) for a in np.arange(0,6,.9)]
    [(tube([(q*3.9,y,0),(q*3.9,y,5.2)],.20,wt,sp=0),lathe((q*3.9,y,5.1),[(.20,0),(.34,.25),(.34,.32)],wt,24),lathe((q*3.9,y,0),[(.34,0),(.34,.14),(.22,.24)],wt,24)) for q in(-1,1) for y in(1,4.6,8.2,11.8)]
    GL_=('E2463E','F2B632','3E86D8','8A5AD8','3FA06A','F0668E','4FC0D8');r=np.random.default_rng(4)
    slab([(x*1.0,z) for x,z in arch(0,2.6,6.9,1.35,26)],13.86,13.98,wt,.03) if 0 else None
    for i in range(7):
        for j in range(11):
            x=-1.2+.4*i;z=2.7+.4*j
            if z>5.6 and math.hypot(x,z-5.6)>1.35:continue
            box((x,13.93,z),(.185,.02,.185),mat(GL_[(i*i+j*3+abs(i-3))%7],.2,0,0,spec=.4,emit=1.5),.004)
    a_=np.linspace(0,math.pi,24);tube([(1.48,13.9,2.45)]+[(1.48*math.cos(a),13.9,5.6+1.48*math.sin(a)) for a in a_]+[(-1.48,13.9,2.45)],.10,mat('D9A441',.35,met=.5),sp=0);box((0,13.85,2.42),(1.6,.12,.08),mat('D9A441',.35,met=.5),.02)
    box((0,11.9,.16),(3.2,1.6,.16),wl,.02);box((0,12.5,.80),(1.,.36,.48),mat('F6F1E4',.7),.02);box((0,12.5,1.30),(1.12,.44,.03),mat('D9A441',.35,met=.5),.01);a_=np.linspace(0,math.pi,18);tube([(1.25,11.0,.3)]+[(1.25*math.cos(a),11.0,2.0+1.1*math.sin(a)) for a in a_]+[(-1.25,11.0,.3)],.05,wt,sp=0);[sph((1.25*math.cos(a)+r.normal(0,.05),11.0-.05+r.normal(0,.05),2.0+1.1*math.sin(a)+r.normal(0,.05)),r.uniform(.07,.14),mat(('F0668E','FFFFFF','F8B8C8')[int(r.integers(3))],.7),n=10) for a in np.repeat(np.linspace(-.5,math.pi+.5,24),2)]
    [al((x,y,6.8),120,'FFF0D8',2.) for x,y in((0,0),(0,6),(0,11))]
if K_[0]=='w' and K_[1]=='D':   # sixty-six million years ago
    light((46,0,-30),4.2,('F2A05A','FFE0A8'),1.0,col='FFE8B8');gr=mat('7A9A48',.9,.2,.5,5);gx=np.arange(-16,16.1,.4);gy=np.arange(-6,34,.4);f=lambda x,y:.18*math.sin(x*.5+1)*math.cos(y*.4)+.05*math.sin(x*2+y);n=len(gx);obj([(x,y,f(x,y)) for y in gy for x in gx],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(gy)-1) for i in range(n-1)],gr,smooth=1);r=np.random.default_rng(7)
    def fern(x,y,s,c='5FA83A'):
        m=mat(c,.7,.15,.3,10)
        for k in range(9):
            a=k*.698+x;P=[A(x+s*t_*math.cos(a),y+s*t_*math.sin(a),f(x,y)+s*(1.15*t_-.95*t_*t_)+.05) for t_ in np.linspace(0,1,8)];V_=[];F_=[]
            for j,p in enumerate(P):w_=s*.16*math.sin(math.pi*(j+.6)/8.6);d=A(-math.sin(a),math.cos(a),0);V_+=[p-d*w_-A(0,0,.05*s),p,p+d*w_-A(0,0,.05*s)]
            for j in range(7):q=3*j;F_+=[(q,q+1,q+4,q+3),(q+1,q+2,q+5,q+4)]
            obj(V_,F_,m,smooth=1)
    for i in range(34):
        x,y=r.uniform(-8,8),r.uniform(-1,13)
        if abs(x)>1.5 or y>9:fern(x,y,r.uniform(.6,1.6),('5FA83A','78C04E','3F8A3A','9AC04A')[i%4])
    for x,y,h in((-4.2,5,5.6),(4.6,6.5,6.4),(-7,10,7),(7.4,12,7.5),(2.9,13,6),(-3.2,15,7)):
        P=[(x+.25*math.sin(k*.5),y,h*k/8) for k in range(9)];tube(P,[.26-.014*k for k in range(9)],mat('8A5A34',.9,.3,.9,5,'woodz'));t=A(*P[-1])
        for k in range(10):a=k*.628;Q=[t+A(1.9*u*math.cos(a),1.9*u*math.sin(a),.9*u-1.5*u*u) for u in np.linspace(0,1,8)];V_=[];F_=[];d=A(-math.sin(a),math.cos(a),0);[V_.extend([q-d*.30*math.sin(math.pi*(j+.7)/8.8)-A(0,0,.10),q,q+d*.30*math.sin(math.pi*(j+.7)/8.8)-A(0,0,.10)]) for j,q in enumerate(Q)];[F_.extend([(3*j,3*j+1,3*j+4,3*j+3),(3*j+1,3*j+2,3*j+5,3*j+4)]) for j in range(7)];obj(V_,F_,mat(('4F9A3A','6FB84A')[k%2],.7,.15,.3,10),smooth=1)
    vm=mat('7A4A5A',.9,.25,.8,3);lathe((6,46,-1),[(17,0),(11,7),(6,14),(3.6,18.5),(3.,19),(2.4,18)],vm,60);lathe((6,46,16.9),[(2.6,0),(.001,.1)],mat('FFB03A',emit=4.),30,cap=0);[tube([(6+a,46-3.7-b*.0,17.9),(6+a*1.7,46-6.4,13.),(6+a*2.3,46-10.,7.)],[.5,.45,.25],mat('FF6A1E',emit=3.)) for a,b in((-1.6,0),(.3,0),(1.9,0))];[sph((6+x_,46,z_),q,mat('F6E0D0',.9,emit=.15)) for x_,z_,q in((0,21.5,2.6),(1.8,24,3.2),(-.8,26.5,3.6),(2.8,29.5,4.2),(5.5,32,4.6))]
if K_[0]=='w' and K_[1]=='T':   # at last
    light((60,0,20),1.6,('CFE8F4','F4F4EA'),.9,2.,'FFF4E0');tl=mat('BFE6F0',.2,.03,0,coat=.6);r=np.random.default_rng(2);box((0,2.05,1.5),(1.5,.05,1.5),mat('FFFFFF',.6),0);[box((q*1.55,0,1.5),(.05,2.1,1.5),mat('FFFFFF',.6),0) for q in(-1,1)];box((0,0,3.0),(1.6,2.1,.05),mat('FBF6EA',.8),0)
    [box((-1.4+.2*i,1.995,.10+.2*j),(.092,.012,.092),mat(('BFE6F0','AEDCEA','D2F0F6')[int(r.integers(3))],.15,0,0,coat=.7),.006) for i in range(15) for j in range(7)];[box((q*1.495,-1.9+.2*i,.10+.2*j),(.012,.092,.092),mat(('BFE6F0','AEDCEA','D2F0F6')[int(r.integers(3))],.15,0,0,coat=.7),.006) for q in(-1,1) for i in range(20) for j in range(7)];[box((-1.4+.35*i,-1.8+.35*j,-.01),(.172,.172,.02),mat('FFFFFF' if (i+j)%2 else '3E86D8',.2,0,0,coat=.6),.004) for i in range(9) for j in range(12)]
    wc=mat('FFFFFF',.15,.01,0,coat=.9);box((0,1.80,.98),(.27,.12,.24),wc,.05);box((0,1.80,1.235),(.29,.14,.025),wc,.02);lathe((0,1.38,0),[(.17,0),(.15,.16),(.20,.34),(.25,.42)],wc,40,np.diag([1,1.15,1]),cap=0);lathe((0,1.38,.42),[(.16,0),(.26,0),(.27,.03),(.16,.035)],mat('F6C445',.3,coat=.6),44,np.diag([1,1.18,1]),cap=0);rb((0,1.70,.72),(.24,.025,.27),.02,mat('F6C445',.3,coat=.6),Rx(-8));tube([(.20,1.66,1.10),(.20,1.60,1.10)],.02,mat('D9A441',.25,met=.8),sp=0)
    lathe((.85,1.88,.85),[(.055,-.07),(.055,.07)],wt,26,Ry(90));box((.85,1.80,.72),(.065,.004,.10),wt);window(0,2.25,.36,.34,1.99,None,0,'round' if 0 else 'rect');plant((-1.1,1.6,0),.8,'F0668E',3);rb((0,.55,.02),(.42,.28,.02),.018,mat('F0668E',.95,.1,.5,80));al((0,.2,2.85),48,'FFF4E0',1.)
    lathe((1.15,1.35,0),[(.06,0),(.06,.03),(.02,.05),(.02,.30)],wt,20);rb((1.15,1.35,.36),(.06,.06,.08),.05,mat('F6C445',.8,.1,.5,60))
CAMS=dict(dH=((0,-2.6,1.55),(0,12,1.05)),dJ=((0,11.6,1.5),(0,-3,1.1)),dK=((0,4.4,1.45),(0,13,1.0)),dW=((-1.12,2.1,1.25),(1.3,2.1,1.12)),wS=((0,-3.4,1.35),(0,6,1.6)),wO=((0,-3.6,1.3),(0,8,2.5)),wC=((0,-3.8,1.5),(0,12,2.3)),wD=((0,-3.8,1.4),(.6,10,2.9)),wT=((0,-1.85,1.35),(0,2,1.05)))
go(CAMS)
