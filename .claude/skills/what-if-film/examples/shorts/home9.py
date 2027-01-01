"""Places for the fly and for the sixty seconds.   home9.py DIR cam.."""
import sys;K_=sys.argv[2];_o=open
def src_(f,cut='CAMS=dict('):t=_o(f).read();return t[:t.index(cut)]
if K_[0]=='k':
    KS_=src_('kitchen.py')
    if K_=='kN':L_=KS_.split('\n');L_=[l for l in L_ if not l.startswith('table((-1.4,.55,0)')];assert len(L_)==KS_.count('\n');KS_='\n'.join(L_)   # nothing in front of the sink
    exec(KS_);[setattr(x,'hide_render',True) or setattr(x,'hide_viewport',True) for x in OP]
elif K_[0]=='b':exec(src_('back.py'));[setattr(x,'hide_render',True) or setattr(x,'hide_viewport',True) for x in OP]
elif K_[0]=='s':exec(src_('street9.py'))
elif K_[0]=='r':
    src=_o('room4.py').read();src=src[:src.index("bw=mat('BCE6FC'")].replace("plant((-2.62,-1.75,0),1.25,'3E7FB8',9)",'');RS=_o('room.py').read().replace("emit=.45","emit=.05").replace("mat('BFE4F4'","mat('5A86A8'")
    if K_=='rR':RS=RS.replace("light((56,0,28),2.6,('A8D8F0','E4F4FA'),1.0,2.,'FFE8C4')","light((40,0,28),1.5,('141044','4A3A8A'),.75,2.,'C8C8FF')")
    def open(f,*a):
        import io
        return io.StringIO(RS) if f=='room.py' else _o(f,*a)
    exec(src);open=_o;[setattr(q,'hide_render',True) or setattr(q,'hide_viewport',True) for q in PARTY]
    def al(p,e,c='FFE2B8',s=1.6):l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=s;l.color=lin(c)[:3];o=bpy.data.objects.new('a',l);o.location=p;bpy.context.scene.collection.objects.link(o)
    table((.35,.35,0),.66,.40,.42,'A86A38');rb((2.75,-.55,.34),(.46,.46,.30),.12,mat('E8553C',.9,.05,.2,40));rb((3.15,-.55,.65),(.14,.48,.61),.12,mat('E8553C',.9,.05,.2,40));[rb((2.78,-.55+q*.47,.42),(.42,.11,.36),.09,mat('D8452E',.9,.05,.2,40)) for q in(-1,1)]
    if K_!='rR':
        box((-.4,-5.2,2.),(4.6,.05,2.),wl,0);box((-.4,-1,4.0),(4.6,4.2,.03),mat('FBF2DE',.8),0);[al((x,y,3.9),40) for x,y in((-1.8,-.6),(1.6,-.4),(0,-3.2))]
    else:   # afterwards
        import bmesh
        r=np.random.default_rng(9);cut=lambda x,y:1.5+.55*math.sin(x*1.7+1)+.3*math.sin(x*4.1+y)+.2*math.sin(y*3+2)
        for o in list(S.objects):
            if o.type!='MESH':continue
            w=[o.matrix_world@Vector(c) for c in o.bound_box];z0=min(c[2] for c in w);z1=max(c[2] for c in w);cx=sum(c[0] for c in w)/8;cy=sum(c[1] for c in w)/8
            if z0>cut(cx,cy)+.15 and cy<3.2:o.hide_render=True;o.hide_viewport=True
            elif z1>2.9 and z0<1.2 and cy<3.2 and max(c[2]-0 for c in w)<4.6:   # walls are bitten off
                me=o.data;wm=o.matrix_world
                n=24;xa=min(c[0] for c in w);xb=max(c[0] for c in w);ya=min(c[1] for c in w);yb=max(c[1] for c in w);o.hide_render=True;o.hide_viewport=True;al_x=(xb-xa)>(yb-ya);L0,L1=(xa,xb) if al_x else (ya,yb)
                V_=[];F_=[]
                for i in range(n):
                    a,b_=L0+(L1-L0)*i/n,L0+(L1-L0)*(i+1)/n;h=cut((a+b_)/2,ya) if al_x else cut(xa,(a+b_)/2);h=max(.2,round(h/.16)*.16+.08*(i%2));c_=((a+b_)/2,(ya+yb)/2) if al_x else ((xa+xb)/2,(a+b_)/2);box((c_[0],c_[1],max(z0,0)+(h-max(z0,0))/2),((b_-a)/2,(yb-ya)/2,(h-max(z0,0))/2) if al_x else ((xb-xa)/2,(b_-a)/2,(h-max(z0,0))/2),mat('C8603E',.9,.15,.4,8) if i%5==0 else wl,.01)
        cl=('C8603E','E4D6BE','F4DDB2','8A5230')
        for i in range(190):
            x=r.uniform(-4.2,3.6);y=r.uniform(-3.6,2.2);s=r.uniform(.04,.20);box((x,y,s*.5),(s,s*r.uniform(.5,1),s*.5),mat(cl[int(r.integers(4))],.9,.15,.4,8),.01,Rz(r.uniform(0,90))@Rx(r.uniform(-25,25)))
        [box((x,y,z),(.07,1.6,.07),mat('8A5230',.8,.2,.3,7,'woody'),.01,Rz(a)@Rx(b_)) for x,y,z,a,b_ in((-2.6,-.4,.9,30,28),(2.4,.4,1.,-40,32),(.9,-2.,.25,70,6))]
        for _ in range(300):a=r.uniform(-1.4,1.4);b_=r.uniform(.1,1.35);R_=60;s=float(r.choice((.06,.09,.14,.22)));o=lathe((R_*math.sin(a),R_*math.cos(a)*math.cos(b_),R_*math.sin(b_)),[(s*math.sin(q),-s*math.cos(q)) for q in np.linspace(.05,3.09,6)],mat('FFF6E0',emit=3.),6,cap=0)
        lathe((13,46,30),[(4.2*math.sin(q),-4.2*math.cos(q)) for q in np.linspace(.01,3.13,30)],mat('FFF2C8',.9,.06,.3,2,emit=1.1),48,cap=0);[al((x,y,3.2),e,c) for x,y,e,c in((-1.5,-2.,60,'FFD8A0'),(1.8,-1.6,50,'C8C8FF'))]
elif K_=='fH':   # a very small house, made of other people's things.  one unit here is a centimetre
    from sets import *
    reset();S=bpy.context.scene;light((58,0,24),1.6,('F6C890','FFE8C8'),.75,2.,'FFE0A8');wl=mat('E8C890',.85,.10,.3,3);r=np.random.default_rng(4)
    def al(p,e,c='FFD8A0',s=1.2):l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=s;l.color=lin(c)[:3];o=bpy.data.objects.new('a',l);o.location=p;S.collection.objects.link(o)
    def sph(c,r_,m,n=30):return lathe(c,[(r_*math.sin(q),-r_*math.cos(q)) for q in np.linspace(.01,math.pi-.01,20)],m,n,cap=0)
    box((0,0,-.1),(4,4,.1),mat('B9793F',.6,.3,.3,3,'woody'),0);box((0,3.05,2.),(4,.05,2.2),wl,0);[box((q*2.7,0,2.),(.05,3.1,2.2),wl,0) for q in(-1,1)];box((0,0,4.1),(3,3.2,.05),wl,0)
    [box((x,3.0,2.),(.05,.012,2.2),mat('D8B478',.85),0) for x in np.arange(-2.6,2.7,.34)]
    # a matchbox bed
    box((1.45,2.1,.30),(1.0,.62,.30),mat('E2463E',.6,.05,.1,8),.03);box((1.45,1.47,.30),(.96,.012,.24),mat('F6C445',.6),0);rb((1.45,2.1,.66),(.92,.54,.14),.10,mat('FFFFFF',.9,.05,.2,20));rb((1.20,2.05,.76),(.66,.58,.12),.10,mat('3E86D8',.9,.05,.3,14));rb((2.1,2.1,.82),(.24,.40,.12),.10,mat('FFF6E6',.9));box((2.42,2.1,.75),(.04,.62,.75),mat('E2463E',.6),.03)
    # stamp on the wall, a button clock, a spool table, a bottle top rug, a thimble chair
    box((-.55,2.98,2.25),(.52,.02,.62),mat('FFF6E6',.8),0);box((-.55,2.95,2.25),(.42,.02,.52),mat('8AC8E8',.7),0);sph((-.55,2.94,2.35),.20,mat('E2463E',.6));box((-.55,2.93,1.95),(.30,.02,.10),mat('3FA06A',.7),0)
    lathe((1.2,2.97,2.9),[(.36,0),(.36,.05),(.30,.07),(.001,.05)],mat('8A5AD8',.3,coat=.7),40,Rx(90),cap=0);[lathe((1.2+.11*p,2.88,2.9+.11*q),[(.045,0),(.045,.02)],mat('3A2A5A',.5),14,Rx(90)) for p in(-1,1) for q in(-1,1)]
    lathe((-.35,.95,0),[(.62,0),(.62,.12),(.34,.20),(.34,.72),(.62,.80),(.62,.92),(.001,.92)],mat('D8A868',.6,.2,.2,6),48);[lathe((-.35,.95,.24+.06*i),[(.40,0),(.43,.03),(.40,.06)],mat('F0507A',.6),40,cap=0) for i in range(7)]
    lathe((-1.75,1.2,0),[(.40,0),(.46,.66),(.43,.70),(.40,.66),(.36,.05)],mat('C8CCD8',.25,met=.8,bump=.6,sc=26),40);lathe((.4,-.6,.0),[(1.1,0),(1.1,.03),(1.0,.05),(.001,.04)],mat('3FA06A',.5,met=.3,coat=.4),60);[box((.4+1.12*math.cos(a),-.6+1.12*math.sin(a),.03),(.07,.05,.04),mat('3FA06A',.5,met=.3),.01,Rz(math.degrees(a))) for a in np.arange(0,6.28,.262)]
    # a birthday candle for a lamp, a pin for a coat hook, a round window
    lathe((-2.25,2.5,0),[(.13,0),(.13,1.35),(.02,1.38),(.02,1.5)],mat('F6C445',.5),24);[tube([(-2.25+.135*math.cos(a+z*3),2.5+.135*math.sin(a+z*3),z) for z in np.linspace(0,1.33,24)],.022,mat('FFFFFF',.5)) for a in(0,3.14)];lathe((-2.25,2.5,1.5),[(.001,0),(.10,.10),(.11,.2),(.001,.48)],mat('FFC84A',emit=6.),20,cap=0);al((-2.1,2.2,1.9),14,'FFB860',.5)
    tube([(.55,3.0,1.75),(.55,2.55,1.80)],.03,mat('C8CCD8',.2,met=.9),sp=0);sph((.55,2.50,1.81),.10,mat('E2463E',.3,coat=.8))
    lathe((-1.75,2.99,2.3),[(.55,-.02),(.55,.05),(.45,.06),(.45,-.02)],mat('8A5230',.5),44,Rx(90),cap=0);lathe((-1.75,2.98,2.3),[(.001,0),(.46,0)],mat('2A2A7E',.4,emit=.5),40,Rx(90),cap=0);[sph((-1.75+p,2.95,2.3+q),s,mat('FFF6C8',emit=3.),8) for p,q,s in((-.2,.15,.03),(.1,.28,.02),(.25,-.1,.03),(-.05,-.2,.02),(-.3,-.1,.02))];box((-1.75,2.93,2.3),(.45,.01,.02),mat('8A5230',.5),0);box((-1.75,2.93,2.3),(.02,.01,.45),mat('8A5230',.5),0)
    [al((x,y,3.9),26,'FFE0B0') for x,y in((0,.5),(0,-1.5))]
elif K_[0]=='g':   # a football pitch
    from sets import *
    reset();S=bpy.context.scene;light((44,0,-36),4.4,('6FC0EC','DDF1FA'),1.0);wt=WH();r=np.random.default_rng(4)
    [box((-26+4*i,0,-.05),(2,30,.05),mat(('5FAE3E','6FBE4A')[i%2],.9,.12,.5,14),0) for i in range(14)];ln=mat('F8F8F2',.8);[box(c,h,ln,0) for c,h in(((0,8,.002),(18,.06,.003)),((-7,4.,.002),(.06,4,.003)),((7,4.,.002),(.06,4,.003)),((0,0,.002),(7,.06,.003)),((-3,6.6,.002),(.06,1.4,.003)),((3,6.6,.002),(.06,1.4,.003)),((0,5.2,.002),(3,.06,.003)))]
    [tube([(x,8,0),(x,8,2.5)],.06,wt,sp=0) for x in(-3.2,3.2)];tube([(-3.26,8,2.5),(3.26,8,2.5)],.06,wt,sp=0);[tube([(x,8,2.5),(x,9.3,1.9),(x,9.5,0)],.03,wt,sp=0) for x in(-3.2,3.2)]
    nm=mat('F4F4FA',.8);[tube([(x,8.0,2.48),(x,9.25,1.92),(x,9.48,.02)],.007,nm,sp=0) for x in np.arange(-3.1,3.2,.22)];[tube([(-3.2,8+1.25*t_,2.5-.58*t_),(3.2,8+1.25*t_,2.5-.58*t_)],.007,nm,sp=0) for t_ in np.linspace(0,1,7)];[tube([(-3.2,9.27+.2*(1-z/1.9),z),(3.2,9.27+.2*(1-z/1.9),z)],.007,nm,sp=0) for z in np.arange(.1,1.9,.22)]
    # a little stand with flags, boards, trees
    for j in range(5):box((0,14.5+.8*j,.35+.42*j),(13,.4,.35+.42*j),mat(('3E6AD8','3560C8')[j%2],.7),.02)
    for j in range(5):
        for x in np.arange(-12.4,12.5,.62):
            if r.random()<.86:
                c=('E2463E','F6C445','3FA06A','F0668E','8A5AD8','4FC0B8','FFFFFF')[int(r.integers(7))];z=.72+.84*j;y=14.35+.8*j;rb((x+r.uniform(-.1,.1),y,z+.26),(.17,.12,.26),.11,mat(c,.9));lathe((x,y,z+.66),[(.15*math.sin(q),-.15*math.cos(q)) for q in np.linspace(.02,3.12,10)],mat('F6EEF8',.8),14,cap=0);lathe((x,y+.02,z+.70),[(.16*math.sin(q),-.16*math.cos(q)) for q in np.linspace(1.5,3.12,7)],mat(('3A2A2A','E8A03A','8A4A2A','2A2442')[int(r.integers(4))],.8),14,cap=0)
    [box((-12+3*i,13.5,.42),(1.45,.05,.42),mat(('E2463E','F6C445','3FA06A','8A5AD8')[i%4],.5,coat=.3),.02) for i in range(9)];[(tube([(x,18.6,3),(x,18.6,6.4)],.05,wt,sp=0),obj([(x,18.6,6.3),(x+1.3,18.6,6.0),(x+1.3,18.6,5.4),(x,18.6,5.6)],[(0,1,2,3)],mat(c,.8))) for x,c in((-10,'E2463E'),(-3.5,'F6C445'),(3.5,'E2463E'),(10,'F6C445'))]
    box((0,60,-.3),(90,40,.05),mat('62AE38',sc=.6,var=.25),0);[bush((x,30+2*(i%2),1.),6.,1700,.42,GR,30+i,(1.5,.6,.9)) for i,x in enumerate((-34,-20,-6,8,22,36))];[tree((x,20,0),4.4,1.5,3000,i) for i,x in enumerate((-16.5,16.5))]
    rb((-9,16,8.5),(.1,.1,.1),.05,wt)
from paint import *
fx_=globals().get('fx',0)
CAMS=dict(rA=((.10,-4.0,1.55),(-.10,1.6,1.15)),rB=((-3.3,-2.6,.55),(1.9,1.7,1.35)),rC=((.2,-2.6,3.55),(-.1,.9,.1)),rR=((.10,-4.3,1.55),(-.10,1.6,1.75)),
 kK=((.0,-3.4,1.45),(-.1,3.0,1.30)),kS=((-2.6,.55,1.35),(-2.1,3.0,1.15)),kN=((-2.0,-.55,1.35),(-2.15,3.0,1.25)),kL=((1.9,-1.6,.55),(-1.9,2.6,1.35)),bW=((-5.2,-4.6,1.25),(-5.0,3.0,1.75)),
 sR=((-13.,4.6,8.2),(9,6.2,6.2)),sQ=((14.5,2.2,7.6),(-9,6.4,6.6)),fH=((0,-2.9,1.35),(0,2.6,1.35)),gF=((0,-5.6,1.35),(0,8,1.75)),gG=((3.9,11.5,1.5),(-.6,2,1.05)))
go(CAMS)
