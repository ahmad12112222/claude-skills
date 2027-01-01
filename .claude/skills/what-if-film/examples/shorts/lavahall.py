"""The hall: ten metres of it, and the stairs at the end.   lavahall.py DIR cam.."""
from sets import *;from paint import *
reset();light((62,0,200),1.6,('CFE8F4','F4F4EA'),.55,2.,'FFE8C4');S=bpy.context.scene;wl=mat('4FA9A4',.85,.04,.10,5);wn=mat('F4EBDA',.5,.04,.08,10);wt=WH();X=1.35;Y0,Y1,YE=-4.,7.,11.
L_=(YE-Y0)/2;M_=(YE+Y0)/2;gold=mat('D9A441',.3,met=.6,spec=.8)
for q in(-1,1):
    box((q*(X+.05),M_,2.65),(.05,L_,2.65),wl,0);box((q*(X-.01),(Y0+Y1)/2,.50),(.02,(Y1-Y0)/2,.48),wn,.004);box((q*(X-.02),(Y0+Y1)/2,1.0),(.03,(Y1-Y0)/2,.03),wt,.01)
    [box((q*(X-.032),y,.52),(.008,.22,.30),mat('FBF4E6',.5),.012) for y in np.arange(Y0+.4,Y1,.62)];[box((q*(X-.004),y,2.3),(.003,.085,1.25),mat('62BCB6',.85),0) for y in np.arange(Y0+.2,Y1+3.9,.46)]
box((0,(Y0+Y1)/2+.2,4.0),(1.5,(Y1-Y0)/2+.2,.04),mat('FBF4E6',.8),0);box((0,9.3,5.2),(1.5,2.2,.04),mat('FBF4E6',.8),0);box((0,7.25,4.6),(1.5,.05,.62),mat('FBF4E6',.8),0);box((0,Y0-.05,2.),(1.5,.05,2.),wl,0);box((0,YE+.05,2.65),(1.5,.05,2.65),mat('F2C860',.85,.04,.1,5),0)
box((0,Y0+.02,1.12),(.60,.03,1.12),mat('E8B23A',.45,.12,.15,7,'woodz',coat=.3),.02);[box((q*.68,Y0+.04,1.16),(.07,.05,1.20),wt,.012) for q in(-1,1)];box((0,Y0+.04,2.36),(.76,.05,.08),wt,.012);[box((-.30+.20*i,Y0+.06,1.62+.24*j),(.092,.006,.112),mat(('F08A6A','F6D27A','8ED0E0','F4B0C8')[(i*2+j)%4],.2,0,0,spec=.4,emit=.95),.004) for i in range(4) for j in range(3)]
# the stairs, with a runner and a banister
oak=mat('B97A42',.45,.18,.12,7,'woodx',coat=.3);run=mat('D8433F',.95,.06,.3,60);run2=mat('F6C445',.95,.06,.3,60);n=12
for i in range(n):
    y=Y1+.30*i;z=.20*(i+1);box((0,y+.16,z/2),(X-.02,.165,z/2),oak if i%2==0 else mat('B07038',.45,.18,.12,7,'woodx',coat=.3),.008);box((0,y-.01,z-.02),(X-.02,.03,.022),oak,.012);box((0,y+.15,z+.006),(.62,.165,.008),run,.004);box((0,y-.045,z/2+z/2-.095),(.62,.008,.10),run,.003)
    [box((q*.56,y+.15,z+.012),(.035,.165,.008),run2,.003) for q in(-1,1)]
    [tube([(q*(X-.14),y+.15,z),(q*(X-.14),y+.15,z+.80)],.022,wt,sp=0) for q in(-1,1)]
for q in(-1,1):tube([(q*(X-.14),Y1+.0,1.02),(q*(X-.14),Y1+.30*n,1.02+.20*n)],.045,mat('7A4426',.35,.15,.1,7,'woody',coat=.5),sp=0);box((q*(X-.14),Y1-.06,.62),(.07,.07,.62),mat('7A4426',.4,.15,.1,7,'woodz',coat=.4),.015);lathe((q*(X-.14),Y1-.06,1.24),[(.05,0),(.085,.05),(.085,.10),(.001,.17)],gold,24)
# pictures, a shelf of coats, lamps
for y,q,w,h,c,pc in((-2.6,-1,.30,.38,'E8B23A','BFE0EC'),(-1.3,-1,.22,.27,'E8604C','F6D88A'),(.5,-1,.34,.28,'8A5230','F4C6D0'),(2.3,-1,.26,.34,'F4F1EA','F6D88A'),(4.3,-1,.36,.44,'E8B23A','9ACCE4'),(-2.0,1,.34,.42,'8A5230','F6D88A'),(.1,1,.24,.30,'E8B23A','BFE0EC'),(3.2,1,.38,.30,'E8604C','C8E6B8'),(5.4,1,.28,.36,'F4F1EA','F4C6D0')):
    x=q*(X-.02);box((x,y,2.0),(.022,w,h),mat(c,.4,coat=.3),.012);box((x-q*.018,y,2.0),(.010,w*.82,h*.84),mat(pc,.6),0);[lathe((x-q*.030,y+p*w*.34,2.0-h*.1+r_*.2),[(.001,0),(r_*h*.30,0)],mat(cc,.8),20,Ry(90),cap=0) for p,r_,cc in((-1,1.,'F4EEF8'),(1,1.25,'F4EEF8'))]
box((X-.05,1.7,1.85),(.022,.75,.06),mat('8A5230',.5,.2,.1,7,coat=.2),.01)
for i,(c,l) in enumerate((('E2463E',.78),('F6C445',.62),('8A5AD8',.86))):y=1.15+.50*i;rb((X-.15,y,1.78-l/2),(.085,.17,l/2),.07,mat(c,.9,.06,.25,30));[rb((X-.17,y+q*.19,1.72-l*.36),(.055,.050,l*.36),.045,mat(c,.9,.06,.25,30),Rx(q*6)) for q in(-1,1)]
for y in(-1.8,1.6,5.0):tube([(0,y,4.0),(0,y,3.25)],.012,mat('2A2140'));lathe((0,y,2.98),[(.30,0),(.20,.20),(.05,.28)],mat('F0668E',.5,emit=.5),34,cap=0);[lathe((0,y,3.02),[(.08*math.sin(q),-.08*math.cos(q)) for q in np.linspace(.01,math.pi-.01,14)],mat('FFF4D0',.5,emit=5.),20,cap=0)];l=bpy.data.lights.new('a','AREA');l.energy=34;l.size=.9;l.color=lin('FFE2B8')[:3];o=bpy.data.objects.new('a',l);o.location=(0,y,2.9);S.collection.objects.link(o)
l=bpy.data.lights.new('a','AREA');l.energy=150;l.size=1.6;l.color=lin('FFF0D0')[:3];o=bpy.data.objects.new('a',l);o.location=(0,8.2,3.9);S.collection.objects.link(o)
l=bpy.data.lights.new('a','AREA');l.energy=85;l.size=1.4;l.color=lin('FFF0D0')[:3];o=bpy.data.objects.new('a',l);o.location=(0,5.2,3.6);o.rotation_euler=(math.radians(52),0,0);S.collection.objects.link(o);l=bpy.data.lights.new('a','AREA');l.energy=60;l.size=1.;l.color=lin('FFF0D0')[:3];o=bpy.data.objects.new('a',l);o.location=(0,10.2,4.4);S.collection.objects.link(o)
box((0,(Y0+Y1)/2,.055),(X,(Y1-Y0)/2,.02),mat('FF6A10',.6,.3,0,3,emit=1.15),0)
go(dict(H=((0,-3.7,1.55),(0,7,1.05)),I=((0,1.2,1.5),(0,8.6,1.35)),J=((0,6.6,1.75),(0,-4,1.0)),K=((-.95,-1.2,.62),(.55,6.5,1.35)),T=((.25,4.2,1.15),(0,8.8,1.85))))
