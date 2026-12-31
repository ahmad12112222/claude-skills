"""Behind the house: the garden, the washing line, and the bedroom window upstairs.   back.py DIR SPP cam:W:H .."""
from sets import *;import time
reset();S=bpy.context.scene;light((50,0,-32),4.6,('7FC6E8','DCF2F8'),1.05);Y=3.2;wl=mat('EFB9A4',.85,.10,.35,5);wx,wz,ww,wh_=.95,3.55,.56,.56
lawn(-8,9,-4.8,2.7,.10,lambda x,y:abs(x+2.35)<.62 and y>-1.5,dens=1100);slabs(-2.3,-2.4,2.5,-1.4,5,z=.03)
W_=4.1;H=5.0   # the wall, with a hole where the window is
box(((wx-ww-W_)/2,Y+.1,H/2),((wx-ww+W_)/2,.1,H/2),wl,0);box(((wx+ww+W_)/2,Y+.1,H/2),((W_-wx-ww)/2,.1,H/2),wl,0);box((wx,Y+.1,(wz-wh_)/2),(ww,.1,(wz-wh_)/2),wl,0);box((wx,Y+.1,(wz+wh_+H)/2),(ww,.1,(H-wz-wh_)/2),wl,0)
[quoin(q*W_,Y,H,-q,mat('EFE4D4',.8,.10,.3,10)) for q in(-1,1)];shingles(-W_-.3,W_+.3,Y-.40,H-.02,Y+1.8,H+1.9,SLATE,3);gm=WH()
tube([(-W_-.3,Y-.46,H-.06),(W_+.3,Y-.46,H-.06)],.075,gm,sp=0);tube([(-3.35,Y-.42,H-.10),(-3.35,Y-.10,H-.45),(-3.35,Y-.10,.1)],.05,gm)
frontdoor(-2.35,Y,.44,2.0,'3A9AA0',1);window(1.6,1.45,.70,.50,Y,'2F7A5E',1,seed=3);window(-2.2,3.62,.40,.46,Y,'2F7A5E',1,seed=6);window(3.05,3.55,.34,.46,Y,None,1,'arch',seed=8)
[box((wx+q*(ww+.05),Y-.02,wz),(.05,.05,wh_+.10),gm,.01) for q in(-1,1)];box((wx,Y-.024,wz+wh_+.052),(ww+.106,.052,.052),gm,.01);box((wx,Y-.10,wz-wh_-.04),(ww+.20,.16,.04),gm,.012)
for q in(-1,1):   # both halves of the window folded right back
    sm=gm;cx=wx+q*(ww+.40);[box((cx+p*.27,Y-.05,wz),(.035,.02,wh_),sm,.006) for p in(-1,1)];[box((cx,Y-.053,wz+p*wh_*.94),(.306,.022,.036),sm,.006) for p in(-1,0,1)];slab(rect(cx,wz,.25,wh_*.92),Y-.045,Y-.03,GLASS(),0)
# the bedroom: wallpaper, a shelf, and the famous chest of drawers
ry=Y+1.9;wp=mat('8FC4E8',.85);box((wx,ry,wz),(1.7,.03,1.2),wp,0);[box((wx+q*1.6,Y+1.12,wz),(.03,.85,1.2),wp,0) for q in(-1,1)];box((wx,Y+1.12,wz+1.1),(1.7,.85,.03),mat('FBF4E6',.8),0);[box((wx-1.5+.30*i,ry-.035,wz),(.05,.004,1.2),mat('A8D4F0',.85),0) for i in range(11)]
cw=mat('F2C45A',.5,.12,.12,8,'woodx',coat=.2);cy=Y+.92;dz=wz-.30;box((wx,cy+.30,dz-.40),(.46,.30,.62),cw,.02);box((wx,cy+.30,dz+.245),(.50,.34,.025),mat('FBF4E6',.4,coat=.3),.01)
DR=[];kn=mat('E2263C',.3,coat=.7)
def drawer(z,out,L=None):
    o=[box((wx,cy-.02-out,z),(.42,.022,.125),mat('F8D47E',.5,.10,.10,8,'woodx',coat=.2),.012)]+[lathe((wx+q*.2,cy-.04-out,z),[(.018,0),(.018,.02),(.036,.035),(.034,.055),(.001,.062)],kn,18,Rx(90),cap=0) for q in(-1,1)]
    if out:o+=[box((wx+q*.40,cy-out/2,z),(.015,out/2,.10),cw,.004) for q in(-1,1)]+[box((wx,cy-out/2,z-.10),(.40,out/2,.01),cw,0),box((wx,cy+.0,z),(.39,.004,.10),mat('5A3A1E',.9),0)]
    if L is not None:L+=o
OP=[];CL=[];drawer(dz+.09,.34,OP);drawer(dz+.09,0,CL);[drawer(dz+.09-.275*i,0) for i in(1,2)]
lathe((wx+.30,cy+.28,dz+.27),[(.10,0),(.11,.02),(.03,.05),(.022,.18)],mat('3E86D8',.4,coat=.5),24,cap=0);lathe((wx+.30,cy+.28,dz+.44),[(.15,0),(.08,.16)],mat('FFF0B8',.6,emit=.9),28,cap=0);lathe((wx-.28,cy+.26,dz+.40),[(.12*math.sin(q),-.12*math.cos(q)) for q in np.linspace(.01,math.pi-.01,16)],mat('5AB45E',.5,coat=.4),24,cap=0)
box((wx-.95,ry-.12,wz+.25),(.42,.12,.02),mat('9A5E34',.5,.2,.1,7,'woodx'),.008);[box((wx-1.25+.085*i,ry-.12,wz+.27+.11+.02*(i%3)),(.034,.08,.11+.02*(i%3)),mat(('E2463E','3E86D8','F6C445','5AB45E','8A5AC8')[i%5],.6),.006) for i in range(8)]
l=bpy.data.lights.new('a','AREA');l.energy=46;l.size=1.;l.color=lin('FFE8C0')[:3];o=bpy.data.objects.new('a',l);o.location=(wx,Y+.7,wz+.95);S.collection.objects.link(o)
# washing line, basket, a shed corner, pots
wd=mat('F4F1EA',.6);[tube([(x,.95,0),(x,.95,1.95)],.035,wd,sp=0) for x in(-7.2,-3.3)];L=[(-7.2+3.9*t,.95,1.90-.14*4*t*(1-t)) for t in np.linspace(0,1,24)];tube(L,.008,wd,sp=0)
for t,w_,h_,cl in((.12,.26,.62,'F6C445'),(.34,.22,.44,'F0668E'),(.56,.32,.66,'5AB8C8'),(.80,.20,.54,'E8623E')):
    x=-7.2+3.9*t;z=1.90-.14*4*t*(1-t);n=9;v=[(x-w_+2*w_*i/n,.95+.035*math.sin(i*1.9)*(k/4),z-h_*k/4) for k in range(5) for i in range(n+1)];o=obj(v,[(k*(n+1)+i,k*(n+1)+i+1,(k+1)*(n+1)+i+1,(k+1)*(n+1)+i) for k in range(4) for i in range(n)],mat(cl,.9,.05,.2,40),smooth=1);m_=o.modifiers.new('s','SOLIDIFY');m_.thickness=.012
tree((6.9,3.9,0),3.6,1.3,5600,4);tree((-7.4,4.4,0),3.4,1.2,5000,7,('5FA83A','78C04E','4C8E30'));fence(-9,-4.1,3.4,1.0);fence(4.1,10,3.4,1.0);townhouse(8.0,8.4,2.0,3.9,'9ED0C0',TILE,'E8623E','F4F1EA',2);townhouse(-8.4,8.6,2.0,3.7,'F6D88A',PLUM,'3A6FB0','F4F1EA',4)
r=np.random.default_rng(5)
for a,b in((-1.6,.5),(.6,4.0)):n=int(560*(b-a));P=np.c_[r.uniform(a,b,n),Y-.18-.28*r.random(n),.32*r.random(n)**.8+.02];leaves(P,np.tile(A(0,-.5,.8),(n,1)),.05,GR,11,.8);flowers(P[:n//2]+A(0,-.03,.05),.040,12)
box((0,40,-.12),(80,60,.05),mat('62AE38',sc=.6,var=.25),0);[bush((x,34+3*(i%2),-1.5),7.5,1800,.42,GR,30+i,(1.5,.6,.62)) for i,x in enumerate((-32,-19,-6,8,21,34))]
CAMS=dict(B=((-.4,-7.6,1.35),(-.4,3.0,2.32),25,9.5,11),N=((wx,-.55,wz+1.25),(wx,cy,wz-.06),38,4.4,9),M=((wx,-.55,wz+1.25),(wx,cy,wz-.06),38,4.4,9),G=((-1.6,-3.0,4.7),(-1.2,Y-.5,4.95),40,6.0,9))
o_=sys.argv[1];os.makedirs(o_,exist_ok=True)
for q in sys.argv[3:]:
    k,w,h=q.split(':');[setattr(x,'hide_render',k=='M') for x in OP];[setattr(x,'hide_render',k!='M') for x in CL];e,g,l,f,s=CAMS[k];t1=time.time();shoot(e,g,l,f'{o_}/{k}.png',int(w),int(h),int(sys.argv[2]),f,s);print(k,round(time.time()-t1,1),flush=True)
