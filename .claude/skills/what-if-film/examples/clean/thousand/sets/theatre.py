"""The school play: a little stage, red curtains, painted hills.   theatre.py DIR W H SPP cams.."""
from skul import *
S=start();r=np.random.default_rng(8);RD=mat('B8242E',.85,.14,.3,6);RD2=mat('8E1626',.9,.1,.3,6);WB=mat('A86E3E',.45,.16,.14,5,'woodx',coat=.4);WL=mat('6A4A78',.9,.07,.12,20)
box((0,4.0,.45),(4.6,3.0,.45),WB,.02);[box((0,1.0+.0,.10+.18*i),(4.6,.02,.008),DK,0) for i in range(5)]
def drape(x0,x1,y,z0,z1,n,m,amp=.10):
    v=[];k=n*8
    for zz in(z0,(z0+z1)/2,z1):v+=[(x0+(x1-x0)*i/k,y+amp*math.sin(i/8*2*math.pi)*(1.1 if zz==z0 else .7),zz) for i in range(k+1)]
    obj(v,[(j*(k+1)+i,j*(k+1)+i+1,(j+1)*(k+1)+i+1,(j+1)*(k+1)+i) for j in range(2) for i in range(k)],m,smooth=1)
drape(-4.6,-2.75,1.25,.9,5.0,7,RD);drape(2.75,4.6,1.25,.9,5.0,7,RD);drape(-4.6,4.6,1.15,4.1,5.0,22,RD2,.09);[lathe((x,1.10,4.08),[(0,-.08),(.035,-.04),(.02,.02)],GOLD,10) for x in np.arange(-4.5,4.6,.25)]
box((0,1.0,5.3),(5.4,.2,.35),mat('D69A34',.5,.1,.1,8),.03);[box((q*5.0,1.0,2.7),(.4,.22,2.7),mat('D69A34',.5,.1,.1,8),.03) for q in(-1,1)];[box((q*9,1.0,3),(3.7,.2,3),WL,0) for q in(-1,1)];box((0,1.0,7),(12,.2,1.4),WL,0)
# painted scenery: hills, sky, cardboard trees
quadm=mat('8CC8E8',.9,.05,.08,8);box((0,6.85,2.9),(4.6,.05,2.4),quadm,0)
def flat(P,y,c,t=.03):n=len(P);v=[(x,y-t,z) for x,z in P]+[(x,y+t,z) for x,z in P];obj(v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat(c,.9,.10,.15,12))
flat([(-4.6,.9)]+[(x,2.25+.55*math.sin(x*.9+.4)) for x in np.linspace(-4.6,4.6,40)]+[(4.6,.9)],6.55,'7AB860');flat([(-4.6,.9)]+[(x,1.60+.35*math.sin(x*1.3+2)) for x in np.linspace(-4.6,4.6,40)]+[(4.6,.9)],6.2,'5A9E4A')
def ctree(x,y,h,c):flat([(x-.09,.9),(x+.09,.9),(x+.07,.9+h*.5),(x-.07,.9+h*.5)],y+.02,'7A4E34');flat([(x+h*.30*math.cos(t)*(1+.10*math.sin(7*t)),.9+h*.68+h*.34*math.sin(t)*(1+.10*math.sin(7*t))) for t in np.linspace(0,2*math.pi,60,endpoint=False)],y,c)
ctree(-2.35,4.6,2.3,'4E9A5E');ctree(-3.3,5.4,2.7,'3E8A56');ctree(3.25,5.5,2.5,'4E9A5E')
[lathe((a,6.45,4.35),[(0,-.02),(.36,-.02),(.36,.02),(0,.02)],mat('F6D46A',.8),30,Rx(90)) for a in(2.3,)];[lathe((x,1.12,.93),[(.07,0),(.09,.07),(.05,.12)],GOLD,16) for x in np.arange(-3.9,4,.65)]
# the hall, rows of chairs with an aisle
box((0,-6,-.03),(9,7.2,.03),mat('8A5A3A',.4,.14,.12,5,'woodx',coat=.4),0)
for j in range(6):
    for i in range(5):
        for q in(-1,1):x,y=q*(.75+.62*i),-.9-1.02*j;box((x,y,.44),(.24,.22,.025),mat('D8443A',.7,.06,.1,12),.015);box((x,y-.22,.78),(.24,.02,.26),mat('D8443A',.7,.06,.1,12),.015);[box((x+a,y+b,.21),(.014,.014,.21),DK,0) for a in(-.2,.2) for b in(-.19,.19)]
[box((q*9.1,-6,3),(.1,7.2,3),WL,0) for q in(-1,1)];box((0,-13.1,3),(9,.1,3),WL,0);box((0,-13.0,1.2),(1.1,.05,1.2),mat('2F7A74',.5,.1,.1,8,'woodz'),.01);[box((q*5,-12.95,3.4),(.9,.04,1.1),mat('2A3A70',.3,emit=.5),.01) for q in(-1,1)];box((0,-6,6.1),(9,7.2,.05),mat('4A3A5A',.9),0)
# the ladder and its lamp, at the side
for q in(-.28,.28):tube([(5.9+q,-1.3,0),(5.9+q*.7,-.75,3.9)],.035,mat('E8B03A',.5,coat=.4),sp=0)
[tube([(5.9-.27+.02*i*.3,-1.3+.55*i/11,3.9*i/11+.15),(5.9+.27-.02*i*.3,-1.3+.55*i/11,3.9*i/11+.15)],.022,mat('C88A2A',.5),sp=0) for i in range(11)]
def spot(x,y,z,tx,ty,tz,e,s=40,c='FFE8B8'):
    l=bpy.data.lights.new('s','SPOT');l.energy=e;l.spot_size=math.radians(s);l.spot_blend=.35;l.color=lin(c)[:3];l.shadow_soft_size=.25;o=bpy.data.objects.new('s',l);o.location=(x,y,z);d=Vector((tx-x,ty-y,tz-z));o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(o)
from mathutils import Vector
sunroom((60,0,0),0.0,.16);spot(5.9,-.6,4.4,0,4.2,1.4,2600,46);spot(-5.4,-4,5.6,0,4.6,2.2,1700,50,'FFD0A0');fill(0,3.6,4.9,130,3);fill(0,-6,5.8,130,7,'B8A8F0')
go(dict(T=((-.5,-7.6,2.25),(.15,4.2,2.15),30,None,8),M=((-.45,-1.9,1.95),(.35,4.6,1.95),29,None,8),A=((.6,5.9,2.25),(-.35,-7.0,1.15),25,None,8),L=((3.2,-3.4,3.0),(6.5,.2,3.55),33,None,8),F=((.25,1.05,1.55),(.35,5.6,1.62),30,2.6,2.6)))
