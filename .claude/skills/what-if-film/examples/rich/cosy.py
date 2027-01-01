"""A kitchen somebody really lives in.   cosy.py DIR W H SPP cams..
Sun comes through a tall window on the left that we never see, and lies across everything in panes."""
from sets import *;import time
reset();S=bpy.context.scene;r=np.random.default_rng(4)
import bpy as _b
def sunny(d,e=5.2,col='FFDDA8',ang=.9):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=math.radians(ang);l.color=lin(col)[:3];o=bpy.data.objects.new('s',l);o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
def area(p,t,e,s,c='FFF0DC'):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=s;l.color=lin(c)[:3];o=bpy.data.objects.new('a',l);o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=lin('DCE8F2');w.node_tree.nodes['Background'].inputs[1].default_value=.75
sunny((1.,.78,-.40),9.5);area((-1.2,-3.6,2.5),(0,1.5,1.),105,2.6);area((2.6,-.5,2.5),(1.5,2.2,1.),34,1.5,'FFE2B8')
PL=mat('EAD9B4',.92,.07,.22,7);WD=mat('B97A3E',.5,.26,.22,6,'woodz',coat=.12);OAK=mat('BE8348',.42,.28,.20,6,'woodx',coat=.22);DK=mat('7A4A26',.5,.26,.2,6,'woody',coat=.15);SG=mat('7FA287',.5,.05,.06,12,coat=.15);SGD=mat('6E9277',.5,.05,.06,12,coat=.15);BR=mat('D09A3A',.25,.05,.02,20,met=.9);CP=mat('C96A3E',.22,.06,.03,16,met=.9);CR=mat('F1E8D2',.28,.03,.02,20,coat=.5);IR=mat('2C2A34',.5,.05,.05,20,met=.4);WHT=mat('F6F1E4',.25,.02,.01,20,coat=.6)
Y=2.6;XL,XR,HT=-2.9,3.1,2.62
# floor: big warm tiles with dark joints, each a little different
box((0,-.6,-.06),(3.4,3.6,.04),mat('8A7458',.9),0);b=Batch(3)
for i in range(-8,9):
    for j in range(-9,8):b.box((.40*i+(.2 if 0 else 0),.40*j,-.012),(.194,.194,.014),('E6D6B8','DCC8A4','E9DBC2','D8C29C')[(i*7+j*3)%4],None,.05)
b.done(mat('FFFFFF',.38,.06,.10,9,attr=1,coat=.25),bevel=.006,seg=2)
# back wall with a hole for the window over the sink; the left wall with two tall openings for the sun
wx,wz,ww,wh_=-1.15,1.60,.52,.46
def wall(x0,x1,z0,z1,m,y=Y,t=.10):box(((x0+x1)/2,y+t,(z0+z1)/2),((x1-x0)/2,t,(z1-z0)/2),m,0)
wall(XL,wx-ww,0,HT,PL);wall(wx+ww,XR,0,HT,PL);wall(wx-ww,wx+ww,0,wz-wh_,PL);wall(wx-ww,wx+ww,wz+wh_,HT,PL)
for y0,y1,z0,z1 in((-4.2,-2.0,0,HT),(-.9,-.55,0,HT),(.55,2.7,0,HT),(-2.0,-.9,0,.55),(-2.0,-.9,2.25,HT),(-.55,.55,0,.55),(-.55,.55,2.25,HT)):box((XL-.1,(y0+y1)/2,(z0+z1)/2),(.1,(y1-y0)/2,(z1-z0)/2),PL,0)
for yc,hw in((-1.45,.55),(0,.55)):[box((XL-.1,yc+q*hw*.0,1.4),(.02,.022,.85),WHT,0) for q in(0,)];[box((XL-.1,yc,z),(.02,hw,.02),WHT,0) for z in(1.05,1.55)]
box((XR+.1,-.6,HT/2),(.1,3.4,HT/2),PL,0);box((0,-.6,HT+.06),(3.3,3.4,.06),mat('F0E6CE',.9,.05,.1,6),0);[box((x,-.6,HT-.08),(.075,3.2,.085),DK,.014) for x in(-2.35,-1.45,-.55,.35,1.25,2.15)]
# panelling to waist height where there are no cupboards
def panel(x0,x1,y=Y):
    n=int((x1-x0)/.115);b=Batch(5)
    for i in range(n):b.box((x0+.115*(i+.5),y-.014,.50),(.0545,.014,.50),('C08246','B67A3E','C88C50','AE7236')[(i*5)%4],None,.05)
    b.done(mat('FFFFFF',.5,.22,.2,5,'woodz',attr=1,coat=.12),bevel=.006,seg=2);box(((x0+x1)/2,y-.028,1.015),((x1-x0)/2,.03,.022),OAK,.008);box(((x0+x1)/2,y-.022,.05),((x1-x0)/2,.022,.05),OAK,.006)
panel(1.62,XR);panel(XL,-2.45)
# cupboards: framed doors with a sunk middle, wooden knobs
def door(x,z,w_,h,y,m=SG):
    box((x,y,z),(w_,.011,h),m,.004);[box((x+q*(w_-.035),y-.014,z),(.035,.008,h),m,.004) for q in(-1,1)];[box((x,y-.0135,z+q*(h-.035)),(w_-.071,.0075,.035),m,.003) for q in(-1,1)]
def knob(x,z,y):lathe((x,y,z),[(.001,.030),(.017,.026),(.020,.016),(.010,.006),(.010,0)],DK,18,Rx(90),cap=0)
x0,x1=-2.42,1.58;cy=Y-.30
box(((x0+x1)/2,cy+.02,.46),((x1-x0)/2,.27,.38),SGD,.004);box(((x0+x1)/2,cy+.03,.04),((x1-x0)/2,.23,.04),mat('4A5A4C',.8),0)
for xa,xb in((x0-.02,-1.58),(-.74,-.02),(.64,x1+.02)):box(((xa+xb)/2,cy-.01,.875),((xb-xa)/2,.32,.022),OAK,.008)
for x,hw in((-2.18,.21),(-1.76,.20),(-1.36,.20),(-.94,.20),(-.56,.17),(-.20,.17)):door(x,.38,hw-.008,.26,cy-.262);knob(x+hw-.06,.50,cy-.285)
for x in(-2.18,-1.76,-.56,-.20):door(x,.745,.20 if x<-1 else .165,.075,cy-.262);knob(x,.745,cy-.285)
for x in(.87,1.31):[door(x,z,.205,.105,cy-.262) or knob(x,z,cy-.285) for z in(.22,.46,.70)]
# a white butler sink, a brass tap, a gingham skirt under it
rb((wx,cy-.05,.80),(.40,.27,.13),.03,WHT);box((wx,cy-.05,.926),(.35,.215,.012),mat('B9B4A6',.4),.02);box((wx,cy-.05,.935),(.345,.21,.002),mat('8E8A80',.3,coat=.5),0);tube([(wx,Y-.07,.93),(wx,Y-.07,1.22),(wx,Y-.16,1.30),(wx,Y-.25,1.24),(wx,Y-.25,1.19)],.013,BR);[lathe((wx+q*.12,Y-.07,.93),[(.022,0),(.018,.05),(.03,.055),(.03,.065),(.001,.07)],BR,18) for q in(-1,1)]
# splashback: hand-made tiles
b=Batch(8)
for i in range(int((x1-x0)/.105)):
    for j in range(5):
        x=x0+.105*(i+.5);z=.955+.105*j
        if abs(x-wx)<ww+.05 and z>wz-wh_-.03:continue
        b.box((x,Y-.010,z),(.049,.010,.049),('F4EDDA','EFE4CC','F8F2E4','E8DCC0','DDE4D2')[(i*3+j*7+i*j)%5],None,.035)
b.done(mat('FFFFFF',.22,.05,.16,16,attr=1,coat=.7),bevel=.006,seg=2)
# the window: a white frame, panes, a deep sill with herbs, check curtains, and a garden gone soft
[box((wx+q*(ww-.02),Y+.02,wz),(.03,.05,wh_),WHT,.006) for q in(-1,1)];[box((wx,Y+.02,wz+q*(wh_-.02)),(ww,.05,.03),WHT,.006) for q in(-1,1)];box((wx,Y+.02,wz),(.018,.03,wh_),WHT,.004);box((wx,Y+.02,wz+.08),(ww,.03,.016),WHT,.004);box((wx,Y-.07,wz-wh_-.01),(ww+.09,.10,.022),OAK,.008)
box((wx,Y+6.,1.2),(6.,.05,3.2),mat('BFE2F4',1.,0,0,emit=1.5),0);bush((wx-1.5,Y+4,.8),1.1,1600,.10,seed=2);bush((wx+.9,Y+3.6,.7),.9,1400,.10,seed=5);bush((wx+2.6,Y+4.6,1.2),1.3,1600,.11,seed=7);box((wx,Y+4,-.2),(6,3.,.1),mat('7DB84E',.9,.2,.2,4,emit=.35),0);area((wx,Y+1.4,3.2),(wx,Y+4,.8),160,2.5,'FFF4D8')
def gingham(nm,c1,c2,k):
    m=bpy.data.materials.new(nm);m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;p=N['Principled BSDF'];p.inputs['Roughness'].default_value=.9;co=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(co.outputs['Object'],s.inputs[0])
    def st(o):
        a=N.new('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=k;L.new(s.outputs[o],a.inputs[0]);f=N.new('ShaderNodeMath');f.operation='FRACT';L.new(a.outputs[0],f.inputs[0]);g=N.new('ShaderNodeMath');g.operation='GREATER_THAN';g.inputs[1].default_value=.5;L.new(f.outputs[0],g.inputs[0]);return g.outputs[0]
    a=N.new('ShaderNodeMath');a.operation='ADD';L.new(st(0),a.inputs[0]);L.new(st(2 if nm!='cloth' else 1),a.inputs[1]);d=N.new('ShaderNodeMath');d.operation='DIVIDE';d.inputs[1].default_value=2;L.new(a.outputs[0],d.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(d.outputs[0],x.inputs[0]);x.inputs[6].default_value=lin(c1);x.inputs[7].default_value=lin(c2)
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=160;q=N.new('ShaderNodeBump');q.inputs['Strength'].default_value=.25;q.inputs['Distance'].default_value=.002;L.new(n.outputs[0],q.inputs['Height']);L.new(q.outputs[0],p.inputs['Normal']);L.new(x.outputs[2],p.inputs['Base Color']);return m
GG=gingham('curt','F8F3E6','8FB79A',16)
def drape(x0,x1,y,z0,z1,m,f=6,dp=.022,pin=0.):
    n,k=90,22;v=[];F=[]
    for j in range(k+1):
        u=j/k;z=z1+(z0-z1)*u
        for i in range(n+1):q=i/n;xx=x0+(x1-x0)*q;xx+=pin*(math.sin(math.pi*u)**1.5)*(1 if pin>0 else 1)*(q if pin>0 else 1-q);v.append((xx,y-dp*(.35+.65*u)*math.sin(q*f*2*math.pi+.6*math.sin(u*3)),z+.012*math.sin(q*f*2*math.pi)*(j==k)))
    for j in range(k):F+=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for i in range(n)]
    o=obj(v,F,m,smooth=1);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.004;return o
drape(wx-ww-.10,wx-ww+.20,Y-.06,wz-wh_+.02,wz+wh_+.12,GG,4);drape(wx+ww-.20,wx+ww+.10,Y-.06,wz-wh_+.02,wz+wh_+.12,GG,4);drape(wx-ww-.12,wx+ww+.12,Y-.085,wz+wh_-.10,wz+wh_+.13,GG,11,.018);tube([(wx-ww-.18,Y-.08,wz+wh_+.14),(wx+ww+.18,Y-.08,wz+wh_+.14)],.012,BR,sp=0);drape(wx-.38,wx+.38,cy-.28,.10,.66,GG,9,.020)
def pot(x,y,z,c='C8683E',h=.10,l=.10,n=170,sd=0):lathe((x,y,z),[(.045,0),(.062,h*.86),(.070,h*.86),(.070,h),(.058,h)],mat(c,.8,.1,.12,20),26);P,d=ball_pts((x,y,z+h+l*.55),l,n,sd,(1,1,.9));leaves(P,d,.042,GR,sd)
pot(wx-.32,Y-.09,wz-wh_+.012,sd=1);pot(wx-.08,Y-.09,wz-wh_+.012,'E6DCC6',.085,.075,sd=4);pot(wx+.30,Y-.09,wz-wh_+.012,'7FA2A8',.09,.085,sd=8)
# the cooker, cream enamel, with its hood, a kettle and something in a pan
kx=.31;rb((kx,cy-.02,.45),(.32,.30,.44),.02,CR);box((kx,cy-.03,.905),(.33,.32,.016),IR,.006);box((kx,cy-.327,.42),(.27,.012,.21),CR,.012);box((kx,cy-.342,.43),(.19,.006,.11),mat('241C28',.12,coat=.9),.01);tube([(kx-.24,cy-.345,.61),(kx-.24,cy-.385,.61),(kx+.24,cy-.385,.61),(kx+.24,cy-.345,.61)],.011,BR,sp=0);[lathe((kx-.24+.12*i,cy-.325,.80),[(.001,.034),(.022,.032),(.026,.010),(.026,0)],mat('D9C9A4' if i else 'B8442E',.35,coat=.5),20,Rx(90),cap=0) for i in range(5)];box((kx,cy-.34,.13),(.27,.010,.055),CR,.01)
[lathe((kx+p*.15,cy+q*.13,.921),[(.085,0),(.085,.010),(.06,.014),(.03,.014)],IR,24,cap=0) for p in(-1,1) for q in(-1,1)]
def kettle(p,c):
    lathe(p,[(.085,0),(.118,.03),(.122,.07),(.098,.125),(.05,.155),(.046,.16),(.001,.165)],mat(c,.16,.03,.02,20,coat=.9),40);lathe(A(*p)+A(0,0,.165),[(.016,0),(.020,.014),(.001,.028)],DK,18);tube([A(*p)+A(-.095,0,.13),A(*p)+A(-.075,0,.25),A(*p)+A(.075,0,.25),A(*p)+A(.095,0,.13)],.010,DK);tube([A(*p)+A(.10,0,.06),A(*p)+A(.155,0,.10),A(*p)+A(.175,0,.155)],.020,mat(c,.16,.03,.02,20,coat=.9))
kettle((kx+.15,cy+.13,.935),'5E9C9A');lathe((kx-.15,cy-.13,.935),[(.085,0),(.105,.012),(.118,.042),(.112,.042),(.095,.014),(.001,.012)],IR,36);tube([(kx-.22,cy-.20,.968),(kx-.36,cy-.36,.985)],.013,DK,sp=0);lathe((kx-.15,cy-.13,.952),[(.085,.0),(.075,.006),(.001,.007)],mat('FBF7EE',.4,.03,.2,30,coat=.4),24);lathe((kx-.16,cy-.135,.956),[(.030,0),(.024,.016),(.001,.021)],mat('F6A81E',.25,coat=.8),20)
v=[];hw,hd=.40,.30
H1=[(-hw,Y-2*hd,1.66),(hw,Y-2*hd,1.66),(hw,Y,1.66),(-hw,Y,1.66),(-.15,Y-.28,2.18),(.15,Y-.28,2.18),(.15,Y,2.18),(-.15,Y,2.18)];obj([(a+kx,b_,c_) for a,b_,c_ in H1],BXF,PL,bevel=.02);box((kx,Y-.14,2.4),(.15,.14,.24),PL,.01);box((kx,Y-hd,1.63),(hw+.02,hd+.02,.035),OAK,.01)
# an open shelf: plates standing up, jars, cups on hooks; a rail of copper pans
sx0,sx1=.80,1.56;[box(((sx0+sx1)/2,Y-.12,z),((sx1-sx0)/2,.12,.016),OAK,.006) for z in(1.52,1.90)];[box((x,Y-.10,z-.05),(.014,.09,.04),DK,.006) for x in(sx0+.06,sx1-.06) for z in(1.52,1.90)]
def plate(p,R_,c='F8F3E8',e='5A82B8',tl=12):M=Rx(90-tl);lathe(p,[(.001,.0),(R_*.55,.0),(R_*.64,.010),(R_,.020),(R_,.014),(R_*.62,.004)],mat(c,.18,.02,.01,20,coat=.8),40,M,cap=0);lathe(A(*p)+M@A(0,0,.0125),[(R_*.90,.0045),(R_*.97,.0065)],mat(e,.3,coat=.6),40,M,cap=0)
[plate((sx0+.13+.165*i,Y-.06,1.642),.100,e=('5A82B8','B8603E','6E9A72','C99A3A')[i%4]) for i in range(5)]
def jar(x,y,z,c,h=.12,R_=.042,lid='C99A3A'):lathe((x,y,z),[(R_*.94,0),(R_,.008),(R_,h*.80),(R_*.84,h*.90),(R_*.84,h)],mat(c,.10,.10,.04,24,coat=.9),26);lathe((x,y,z+h*.93),[(R_*.92,0),(R_*.92,h*.15),(.001,h*.16)],mat(lid,.4,coat=.3,met=.4),26);box((x,y-R_-.0005,z+h*.42),(R_*.62,.002,h*.20),mat('F6ECD2',.8),0)
[jar(sx0+.09+.115*i,Y-.11,1.916,c,.125+.02*(i%2)) for i,c in enumerate(('E0A24A','9A4A2E','D8C79A','6A3A5A','C8B04A','A8562E','DCCB9E'))]
[mug((sx0+.12+.15*i,Y-.20,1.40),c) for i,c in enumerate(('5E9C9A','D8735A','EBDDBE','8AA86A','C9866A'))]
tube([(-.58,Y-.05,1.60),(-.02,Y-.05,1.60)],.009,BR,sp=0)
for i,(R_,dx) in enumerate(((.085,-.50),(.072,-.33),(.060,-.18),(.050,-.06))):
    z=1.60-.20-R_;lathe((dx,Y-.035,z),[(.001,.0),(R_*.94,.0),(R_,-.008),(R_,-.055),(R_*.95,-.055),(R_*.9,-.008)],CP,34,Rx(-90),cap=0);tube([(dx,Y-.055,z+R_),(dx,Y-.055,z+R_+.17)],.008,BR,sp=0);tube([(dx,Y-.055,z+R_+.16),(dx,Y-.06,z+R_+.205),(dx,Y-.035,z+R_+.20)],.004,IR)
# on the worktop: bread bin, board with a loaf, oil, spoons in a pot, toaster, cloth over the oven rail
rb((-2.10,Y-.20,1.02),(.20,.13,.12),.05,CR);box((-2.10,Y-.335,1.06),(.06,.004,.010),BR,.003);box((-.50,Y-.13,1.06),(.13,.014,.17),OAK,.02,Rx(-8));box((-.38,Y-.10,1.03),(.10,.012,.14),DK,.02,Rx(-10))
lathe((-.15,Y-.17,.897),[(.05,0),(.062,.03),(.058,.13),(.062,.15),(.054,.15)],mat('D8C9A6',.4,.06,.1,16,coat=.5),30);[tube([(-.15+.02*q,Y-.17+.012*q,.95),(-.15+.055*q,Y-.17+.02*q,1.16+.03*(q%2))],.006,OAK,sp=0) or lathe((-.15+.057*q,Y-.17+.02*q,1.19+.03*(q%2)),[(.001,-.032),(.020,-.01),(.022,.01),(.001,.034)],OAK,14,cap=0) for q in(-2,-1,0,1,2)]
lathe((-.62,Y-.22,.897),[(.032,0),(.034,.10),(.014,.15),(.013,.20),(.016,.205),(.001,.215)],mat('7A8C2E',.08,.05,.02,20,coat=1.),24);lathe((-.70,Y-.16,.897),[(.026,0),(.028,.07),(.016,.10),(.018,.12),(.001,.125)],mat('E8DCC6',.3,coat=.5),22);rb((.92,Y-.20,.975),(.13,.085,.078),.03,mat('B9483A',.18,.03,.02,20,coat=.9));[box((.92,Y-.20+q*.032,1.056),(.095,.012,.018),mat('C98A42',.85,.2,.3,30),.006) for q in(-1,1)]
rb((1.34,Y-.22,.905),(.15,.10,.010),.008,OAK);rb((1.33,Y-.22,.965),(.115,.058,.050),.045,mat('B9733A',.7,.25,.35,18));[box((1.27+.05*i,Y-.252,1.005),(.006,.040,.006),mat('E8C890',.9),.004,Rz(28)) for i in range(4)];drape(kx-.13,kx+.10,cy-.392,.34,.615,gingham('tow','F8F3E6','C8604A',20),2,.010)
# right: a dresser with more china, a clock, pictures, a plant, a lamp over the table
dx=2.42;box((dx,Y-.22,.44),(.56,.21,.44),OAK,.012);[door(dx+q*.27,.40,.25,.33,Y-.44,mat('C88C50',.5,.22,.2,5,'woodz',coat=.12)) for q in(-1,1)];[knob(dx+q*.06,.45,Y-.465) for q in(-1,1)];box((dx,Y-.24,.90),(.60,.24,.022),OAK,.008);[box((dx+q*.54,Y-.11,1.44),(.022,.11,.53),OAK,.006) for q in(-1,1)];[box((dx,Y-.11,z),(.54,.11,.014),OAK,.004) for z in(1.24,1.56)];box((dx,Y-.12,1.97),(.60,.14,.03),OAK,.01);box((dx,Y-.012,1.44),(.54,.010,.53),DK,0)
[plate((dx-.42+.21*i,Y-.05,1.372),.108,e=('B8603E','5A82B8','6E9A72','C99A3A','5A82B8')[i]) for i in range(5)];[plate((dx-.42+.21*i,Y-.05,1.70),.115,e=('6E9A72','C99A3A','B8603E','5A82B8','B8603E')[i]) for i in range(5)];[mug((dx-.40+.2*i,Y-.20,.922),c) for i,c in enumerate(('D8735A','5E9C9A','EBDDBE'))];lathe((dx+.34,Y-.22,.922),[(.05,0),(.085,.06),(.07,.14),(.035,.19),(.045,.22)],mat('5E8CA8',.18,.05,.03,14,coat=.9),34);P,d=ball_pts((dx+.34,Y-.22,1.20),.10,60,3);flowers(P,.045,4);leaves(P,d,.04,GR,3)
def clock(x,z,R_):lathe((x,Y-.03,z),[(R_,0),(R_,.03),(R_*.90,.036),(R_*.88,.022)],DK,48,Rx(90),cap=0);lathe((x,Y-.045,z),[(.001,0),(R_*.9,0)],mat('FBF5E6',.5),48,Rx(90),cap=0);[box((x+R_*.74*math.sin(a),Y-.050,z+R_*.74*math.cos(a)),(.004,.002,.014),IR,0,Ry(math.degrees(a))) for a in np.arange(12)*math.pi/6];box((x+.022,Y-.053,z+.018),(.005,.002,.036),IR,0,Ry(52));box((x-.012,Y-.055,z+.045),(.0035,.002,.058),IR,0,Ry(-14))
clock(1.18,2.20,.13)

def pic(x,z,w_,h,c,sky,hill,sun='F6E2A0'):   # a small framed picture with hills in it
    box((x,Y-.016,z),(w_,.014,h),mat(c,.5,.2,.2,6,'woodx',coat=.2),.008);box((x,Y-.033,z),(w_-.018,.002,h-.018),mat('F6EFDC',.8),0);box((x,Y-.036,z),(w_-.034,.002,h-.034),mat(sky,.8),0);lathe((x+w_*.3,Y-.039,z+h*.30),[(.001,0),(.014,0)],mat(sun,.8),20,Rx(90),cap=0)
    obj([(x+(w_-.034)*a,Y-.041,z-(h-.034)+(h-.034)*b_) for a,b_ in((-1,0),(1,0),(1,.55),(.5,.95),(.05,.55),(-.5,.85),(-1,.45))],[tuple(range(7))],mat(hill,.8))
pic(1.83,1.72,.085,.11,'8A5A30','A8D0DC','7FA06A');pic(1.83,1.43,.085,.085,'C99A3A','F2C89A','B8704A');plant((2.82,1.7,0),1.15,'C8683E',5)
tube([(.1,.25,HT),(.1,.25,2.06)],.006,IR,sp=0);lathe((.1,.25,1.86),[(.21,0),(.205,.012),(.13,.13),(.045,.20),(.03,.22)],mat('6E9277',.35,.04,.03,20,coat=.5),44,cap=0);lathe((.1,.25,1.90),[(.001,-.035),(.032,0),(.02,.045)],mat('FFE9B8',.5,emit=5.),20,cap=0)
# the table, close to us: thick planks, used for years
TZ=.74
def bigtable():
    b=Batch(9)
    for i in range(6):b.box((.05,-.33+.172*i+.0,TZ-.022),(1.02,.0845,.022),('B8783C','C48548','AE6E34','BF7F42','B47238','C88A4E')[i],None,.03)
    b.done(mat('FFFFFF',.38,.34,.26,5.5,'woodx',attr=1,coat=.30),bevel=.007,seg=3);box((.05,.10,TZ-.085),(.94,.42,.045),DK,.006);[lathe((.05+p*.92,.10+q*.42,0),[(.030,0),(.040,.10),(.034,.20),(.046,.34),(.040,.52),(.050,.60),(.050,.69)],DK,24) for p in(-1,1) for q in(-1,1)]
_b0=set(S.objects)
if 'notable' not in sys.argv:bigtable()
FRONT=[o for o in S.objects if o not in _b0]
def chairw(p,rot):chair(p,rot,'A8672E')
if 'notable' not in sys.argv:chairw((-1.28,.15,0),90);chairw((.62,.80,0),0)
exec(open('stuff.py').read())
OP_=float(os.environ.get('OPEN','0'));BAG,BRK=breakfast(OP_)
D=sys.argv[1];W,H,SP=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);os.makedirs(D,exist_ok=True)
CAMS=dict(T1=((-.68,-.80,.985),(-.245,-.05,.862),42,.82,2.6),T2=((.06,-1.05,.985),(.04,-.03,.815),40,1.0,2.6),T3=((-.40,-.60,1.16),(-.315,-.055,.925),50,.59,3.2),T4=((.60,-.62,1.02),(.36,-.13,.77),44,.55,2.8),W=((.15,-3.05,1.52),(.02,2.2,1.06),25,None,8),M=((.55,.35,1.45),(.02,2.6,1.46),30,1.0,1.2),I=((-.25,1.9,1.30),(.9,-3.,1.2),30,1.0,1.2),R=((-.6,-.9,1.42),(2.0,2.6,1.36),32,1.2,1.4),L=((.9,-.7,1.42),(-1.6,2.6,1.42),32,1.2,1.4))
def idpass(groups,eye,tgt,lens,out,W,H):   # which thing is where, in flat colours, twice the size, for drawing outlines and for standing people behind things
    keep={o:[m for m in o.data.materials] for o in S.objects if o.type=='MESH'};blk=flatm('000000');G={o:i for i,g in enumerate(groups) for o in g}
    for o in keep:
        o.data.materials.clear();i=G.get(o);o.data.materials.append(blk if i is None else flatm('%02X%02X%02X'%(60+(i*53)%190,60+(i*97)%190,60+(i*151)%190)))
    wd=S.world;S.world=bpy.data.worlds.new('b');S.world.use_nodes=True;S.world.node_tree.nodes['Background'].inputs[1].default_value=0;dn=S.cycles.use_denoising;shoot(eye,tgt,lens,out,W,H,1);S.world=wd
    for o,M in keep.items():o.data.materials.clear();[o.data.materials.append(m) for m in M]
if __name__=='__main__':
    for k in sys.argv[5:]:
        if k in CAMS:t=time.time();e,g,l,f,ap=CAMS[k];shoot(e,g,l,f'{D}/{k}.png',W,H,SP,f,ap);idpass([FRONT]+BAG+BRK,e,g,l,f'{D}/{k}_id.png',W,H);print(k,'painted',round(time.time()-t),flush=True)
