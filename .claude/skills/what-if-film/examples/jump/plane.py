"""Cargo plane, drawn from any side with alpha.  plane.py VIEW OUT W H"""
import sys,os,math
V_,O_,WW,HH=sys.argv[1:5];I=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,I)
os.environ['TOON_SUN']={'under':'(.75,.1,-.35)','rear':'(0,.6,.6)','top':'(0,0,1)'}[V_];sys.argv=['x',WW,HH,'8','[]','/tmp','4'];import toon;from toon import *
V=Vector;dk=mat('pl','4A5488','1C2350',None,th=.0);d2=mat('pl2','5A66A0','232B5C',None);wn=flat('wn','0C1030');hot=flat('hot','FF9A4A');ht2=flat('ht2','C8502A');ht3=flat('ht3','5A1E2A');yl=flat('yl','FFD27A')
def tube(P,m,line,n=40,sy=1.):   # P: (y, r, zoff)
    import numpy as np
    if len(P)>6:
        a=np.array(P,float);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1))];q=np.linspace(0,k[-1],60);from scipy.interpolate import PchipInterpolator as I_;P=[tuple(x) for x in I_(k,a)(q)]
    v=[];f=[]
    for y,r,z in P:v+=[(r*math.cos(math.tau*j/n),y,z+r*sy*math.sin(math.tau*j/n)) for j in range(n)]
    for i in range(len(P)-1):f+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for j in range(n)]
    return obj('t',v,f,m,line)
def wing(rt,tp,c0,c1,th,m,line):   # root, tip points with chord along y
    v=[]
    for p,c,t in((rt,c0,th),(tp,c1,th*.35)):
        x,y,z=p;v+=[(x,y-c*.5,z),(x,y-c*.15,z+t),(x,y+c*.5,z+t*.1),(x,y-c*.1,z-t*.7)]
    return obj('w',v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],m,line,False)
L=.035   # nose at -y
tube([(-6.6,.02,-.15),(-6.45,.32,-.13),(-6.1,.62,-.08),(-5.4,.90,0),(-4.2,1.0,0),(2.6,1.0,0),(4.2,.80,.18),(5.6,.42,.45),(6.6,.12,.62)],dk,L)
for x in(-1,1):
    wing((x*.6,-1.0,.92),(x*7.4,.9,.55),2.5,.9,.16,dk,L);wing((x*.05,6.4,3.1),(x*2.7,7.1,3.05),1.5,.7,.09,dk,L)
    for q in(2.7,4.7):
        y=-1.55+(q-.6)*.28;z=.38;tube([(y-1.0,.30,z),(y-.95,.40,z),(y-.2,.42,z),(y+.7,.26,z),(y+.72,.02,z)],d2,L*.9,28);tube([(y-1.02,.29,z),(y-1.0,.02,z)],wn,0,24);obj('py',[(x*0+q0,y+a,z+b) for q0 in(-.05,.05) for a,b in((-.3,.3),(.8,.3),(1.1,.55),(.2,.62))],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3)],dk,L*.6,False)
        for o in list(C.objects)[-3:]:o.location.x+=x*q
    tube([(-1.6,.02,-.8),(-1.3,.36,-.8),(.6,.36,-.8),(1.1,.02,-.8)],d2,L*.8,24).location.x=x*.75
obj('fin',[(a,b,c) for a in(-.09,.09) for b,c in((3.9,.8),(6.3,.8),(7.3,3.15),(6.1,3.15))],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],dk,L,False)
for a in(-.42,-.14,.14,.42):obj('wi',[(math.sin(a-.11)*.70,-5.98-.18*0,.34),(math.sin(a+.11)*.70,-5.98,.34),(math.sin(a+.11)*.62,-5.7,.62),(math.sin(a-.11)*.62,-5.7,.62)],[(0,1,2,3)],wn)
def look_(p,g,w,roll=0):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);C.objects.link(o);S.camera=o;d=(V(g)-V(p));q=d.to_track_quat('-Z','Y');o.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler();o.location=p;c.sensor_width=36;c.lens=36*d.length/w
S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
if V_=='top':
    for o in C.objects:
        for m in o.data.materials:pass
    look_((0,0,60),(0,.3,0),26,math.radians(90))
if V_=='under':look_((1.2,-14,-22),(0,0,0),19,0)
if V_=='rear':   # open ramp glowing
    # the hold: warm box set in the tail
    def q(p,m,ln=0):return obj('h',p,[(0,1,2,3)],m,ln,False)
    y=6.9;q([(-.86,y,-.86),(.86,y,-.86),(.80,y,.62),(-.80,y,.62)],flat('fr','121735'));y-=-.02;q([(-.72,y,-.74),(.72,y,-.74),(.66,y,.50),(-.66,y,.50)],ht2);y+=.02
    q([(-.40,y,-.40),(.40,y,-.40),(.38,y,.24),(-.38,y,.24)],hot);q([(-.72,y,-.74),(.72,y,-.74),(.40,y,-.40),(-.40,y,-.40)],flat('fl','8A3420'));q([(-.18,y+.02,-.30),(.18,y+.02,-.30),(.18,y+.02,.16),(-.18,y+.02,.16)],yl)
    for x in(-1,1):q([(x*.58,y+.02,-.6),(x*.54,y+.02,-.6),(x*.50,y+.02,.40),(x*.54,y+.02,.40)],ht3);q([(x*.28,y+.03,-.44),(x*.48,y+.03,-.50),(x*.48,y+.03,-.22),(x*.28,y+.03,-.20)],ht3)
    q([(-.80,y,-.86),(.80,y,-.86),(.95,y+1.2,-1.25),(-.95,y+1.2,-1.25)],flat('rp','3A2438'),L);[q([(x,y+1.0,-1.17),(x+.14,y+1.0,-1.17),(x+.2,y+1.2,-1.24),(x+.06,y+1.2,-1.24)],flat('ye','E8B63A')) for x in(-.9,-.55,-.2,.15,.5)]
    look_((0,70,3.4),(0,0,.95),17.5)
S.cycles.samples=16;S.render.image_settings.color_depth='8';S.render.filepath=O_;bpy.ops.render.render(write_still=True)
