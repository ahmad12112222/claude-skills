"""Next door: Duke's garden.   yard.py DIR SPP cam:W:H .."""
from sets import *;import time
reset();light((52,0,-30),4.7,('7FC6E8','DCF2F8'),1.05);YF=3.0
lawn(-9,13,-4.6,2.9,.10,lambda x,y:(abs(y+.55-.10*math.sin(x*1.3))<.34) or (abs(x-1.55)<.75 and .9<y<2.6),dens=1100)
box((2,-.55,.004),(11.5,.36,.012),mat('D9C08A',.95,.22,.6,18),0);[lathe((x_,-.55+.30*q_*(1+.2*math.sin(x_*3)),.0),[(.001,0),(.07,.0),(.06,.035),(.001,.045)],mat(('B9B4B0','C9C3BC','A8A3A2')[int(x_*7)%3],.9,.2,.4,8),9) for x_ in np.arange(-8.6,12.6,.33) for q_ in(-1,1)]
# picket fence with a gate side, climbing flowers
fence(-9.2,13.2,YF,.98,'F4F1EA')
for x0,s_ in((-6.6,2),(4.4,5),(8.9,8)):
    r=np.random.default_rng(s_);P=np.c_[r.normal(x0,.62,420),np.full(420,YF-.10)+r.normal(0,.05,420),np.abs(r.normal(.55,.36,420))];leaves(P,np.tile(A(0,-1,.3),(len(P),1)),.075,GR,s_);flowers(P[:70]+A(0,-.06,.02),.060,s_)
# the kennel
red=mat('D8453A',.6,.12,.25,8,'woodz',coat=.2);wh=WH();kx,ky=1.55,1.75
for i in range(7):box((kx-.62+.207*i,ky-.60,.52),(.100,.03,.50),red,.008)
for q in(-1,1):[box((kx+q*.72,ky-.50+.20*i,.52),(.03,.098,.50),red,.008) for i in range(6)]
v=[(kx-.74,ky-.62,1.0),(kx+.74,ky-.62,1.0),(kx,ky-.62,1.62),(kx-.74,ky-.57,1.0),(kx+.74,ky-.57,1.0),(kx,ky-.57,1.62)];obj(v,[(0,1,2),(5,4,3)],red)
for q in(-1,1):
    a=math.atan2(.70,.80);[box((kx+q*(.46+.0),ky-.72+.001+.0,1.33),(.001,.001,.001),red)]
    for r in range(6):
        for c in range(7):u=(r+.5)/6;x=kx+q*(.92*(1-u));z=.88+.80*u;box((x,ky-.70+.235*c+.05*(r%2),z+.03),(.115,.112,.018),mat(('5A7AA8','6C8CBA','4C6A98','7C9AC4')[(r*3+c*5)%4],.7,.10,.2,14),.012,Ry(q*41))
box((kx,ky-.02,1.70),(.06,.86,.045),wh,.012);lathe((kx,ky-.645,.46),[(.001,0),(.30,0)],mat('1E1220',1.),40,Rx(90),cap=0);tube([(kx+.30*math.cos(a),ky-.65,.46+.30*math.sin(a)) for a in np.linspace(0,2*math.pi,40)],.035,wh,sp=0);box((kx,ky-.65,.17),(.27,.012,.17),mat('1E1220',1.),0);[tube([(kx+q*.30,ky-.65,.02),(kx+q*.30,ky-.65,.46)],.035,wh,sp=0) for q in(-1,1)]
# his name over the door, bone-shaped sign
sg=mat('F6E6C0',.6,.05,.1,12,coat=.2);box((kx,ky-.665,1.16),(.27,.018,.085),sg,.012);[lathe((kx+q*.27,ky-.683,1.16+p*.055),[(.001,-.018),(.068,-.018),(.068,.018),(.001,.018)],sg,20,Rx(90),cap=0) for q in(-1,1) for p in(-1,1)]
c_=bpy.data.curves.new('t','FONT');c_.body='DUKE';c_.size=.15;c_.align_x='CENTER';c_.align_y='CENTER';c_.extrude=.006;o_=bpy.data.objects.new('t',c_);bpy.context.scene.collection.objects.link(o_);o_.location=(kx,ky-.695,1.155);o_.rotation_euler=(math.pi/2,0,0);c_.materials.append(mat('7A2E1C',.6))
# bowl, bones, chewed ball, chewed slipper, water
lathe((2.75,.75,.0),[(.20,0),(.17,.10),(.15,.105),(.13,.05),(.001,.045)],mat('3E86D8',.25,coat=.8),36,cap=0);lathe((2.75,.75,.085),[(.14,0),(.001,.002)],mat('8FD0E8',.05,spec=.8),30,cap=0)
for x,y,a in((.45,.55,30),(3.3,.35,-40),(-.7,.25,75)):
    R=Rz(a);tube([A(x,y,.10)+R@A(-.10,0,0),A(x,y,.10)+R@A(.10,0,0)],.024,mat('FBF4E4',.5),sp=0);[lathe(A(x,y,.10)+R@A(p*.115,q*.028,0),[(.001,-.034),(.030,-.015),(.030,.015),(.001,.034)],mat('FBF4E4',.5),14,cap=0) for p in(-1,1) for q in(-1,1)]
lathe((-.15,1.15,.14),[(.13*math.sin(q),-.13*math.cos(q)) for q in np.linspace(.01,math.pi-.01,18)],mat('F6C63A',.5,coat=.4),32,cap=0)
# the climbing tree: a thick trunk, one low branch, a big head of leaves
bk=mat('7A5236',.95,.20,.8,9,'woodz');tx,ty=-2.75,1.55
tube([(tx,ty,-.1),(tx+.05,ty,.9),(tx-.04,ty,1.8),(tx+.08,ty,3.0)],.23,bk);tube([(tx,ty,1.55),(tx+.55,ty-.12,1.86),(tx+1.15,ty-.20,1.98),(tx+1.75,ty-.22,2.10)],.105,bk);tube([(tx,ty,2.0),(tx-.6,ty,2.5),(tx-1.0,ty,3.1)],.10,bk);[tube([(tx,ty,.25),(tx+.36*math.cos(a),ty+.30*math.sin(a),-.02)],.10,bk) for a in(.3,2.7,3.9,5.4)]
[bush((tx+x,ty+y,z),R,int(5200*R),.085,GR,60+i) for i,(x,y,z,R) in enumerate(((0,.2,3.85,1.25),(-1.15,.2,3.35,.85),(1.15,.15,3.35,.80),(1.95,-.1,2.62,.42)))]
# a washing line, a shed, a barrow of flowers, the house next door
[tube([(x,2.35,0),(x,2.35,1.95)],.035,wh,sp=0) for x in(4.6,8.4)];L=[(4.6+3.8*t,2.35,1.90-.16*4*t*(1-t)) for t in np.linspace(0,1,24)];tube(L,.008,mat('F4F1EA'),sp=0)
for t,w_,h_,cl in((.14,.24,.52,'F6C445'),(.32,.20,.40,'F0668E'),(.50,.30,.60,'5AB8C8'),(.70,.17,.62,'4A5A9A'),(.86,.22,.44,'F4F1EA')):
    x=4.6+3.8*t;z=1.90-.16*4*t*(1-t);n=9;v=[(x-w_+2*w_*i/n,2.35+.035*math.sin(i*1.9)*(k/4),z-h_*k/4) for k in range(5) for i in range(n+1)];o=obj(v,[(k*(n+1)+i,k*(n+1)+i+1,(k+1)*(n+1)+i+1,(k+1)*(n+1)+i) for k in range(4) for i in range(n)],mat(cl,.9,.05,.2,40),smooth=1);m_=o.modifiers.new('s','SOLIDIFY');m_.thickness=.012;[box((x+q*w_*.7,2.34,z+.01),(.010,.012,.035),mat('C89A5E'),.003) for q in(-1,1)]
townhouse(-7.0,7.6,2.1,3.9,'9ED0C0',TILE,'E8623E','F4F1EA',2);townhouse(-1.4,8.4,2.0,3.5,'F6D88A',SLATE,'3A6FB0','F4F1EA',4);townhouse(4.6,7.9,2.2,4.2,'F2A9A0',MOSS,'2F6FA8','F4F1EA',6);townhouse(10.6,8.2,2.2,3.7,'B9C8F0',PLUM,'B8323E','F4F1EA',8);tree((2.1,6.0,0),3.6,1.2,5600,3);tree((8.0,6.4,0),3.2,1.1,5200,5,('5FA83A','78C04E','4C8E30'))
[bush((x,3.7,.45),.72,1500,.06,GR,80+i,(1.2,.8,.9)) for i,x in enumerate((-5.0,-3.7,.4,3.2,6.6,11.4))];box((0,40,-.12),(90,60,.05),mat('62AE38',sc=.6,var=.25),0);[bush((x,34+3*(i%2),-1.5),7.5,2200,.42,GR,30+i,(1.5,.6,.62)) for i,x in enumerate((-32,-19,-6,8,21,34))]
CAMS=dict(K=((-.35,-5.9,1.45),(-.35,1.3,1.22),30,7.0,9),D=((1.15,-2.1,.78),(1.62,1.4,.66),36,3.2,5.6),P=((2.0,-7.0,1.55),(2.0,1.5,1.12),17,8.0,11),U=((-2.0,-2.9,1.25),(-1.95,1.4,2.35),32,4.4,7))
o=sys.argv[1];os.makedirs(o,exist_ok=True)
for q in sys.argv[3:]:k,w,h=q.split(':');e,g,l,f,s=CAMS[k];t1=time.time();shoot(e,g,l,f'{o}/{k}.png',int(w),int(h),int(sys.argv[2]),f,s);print(k,round(time.time()-t1,1),flush=True)
