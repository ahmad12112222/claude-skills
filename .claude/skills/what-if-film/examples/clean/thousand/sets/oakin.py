"""The field, the oak, and the hole under it.  A thousand years ago, and now.   oak.py DIR W H SPP cams..   (cams starting with N are now)"""
from skul import *
NOW=sys.argv[5][0]=='N';S=start();r=np.random.default_rng(12);G=mat('8AC858' if not NOW else '7AB852',.95,.30,.5,60);BK=mat('7A5238',.95,.30,.9,7)
v=[];n=60
for j in range(n+1):
    for i in range(n+1):x=-15+30*i/n;y=-6+30*j/n;z=.16*math.sin(x*.5)+.14*math.sin(y*.4+1)+.55*math.exp(-((x-.6)**2+(y-3.2)**2)/5.5);v.append((x,y,z))
obj(v,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],G,smooth=1)
tube([(.6,3.4,.2),(.55,3.4,1.4),(.7,3.5,2.6),(.9,3.6,3.8)],[.78,.56,.48,.36],BK,20,2);[tube([(.65,3.45,2.2+.4*k),(.65+q*1.1,3.4,3.1+.4*k),(.65+q*2.0,3.3,3.7+.5*k)],[.26,.18,.10],BK,12,2) for q,k in((-1,0),(1,.3),(-1,1.2),(1,1.5))]
for a in np.linspace(0,2*math.pi,9,endpoint=False):x,y=math.cos(a),math.sin(a);tube([(.6+.5*x,3.4+.5*y,.75),(.6+1.1*x,3.4+1.05*y,.42),(.6+1.9*x,3.4+1.8*y,.12)],[.20,.14,.05],BK,10,2) if not(-2.3<a-2*math.pi*(a>math.pi)<-.9) else None
# the hole: two big roots and the dark between them
tube([(.05,2.75,1.15),(-.28,2.35,.85),(-.50,1.95,.25)],[.20,.17,.12],BK,14,2);tube([(1.1,2.75,1.15),(1.42,2.3,.82),(1.62,1.9,.22)],[.20,.17,.12],BK,14,2);tube([(-.02,2.55,1.20),(.58,2.38,1.36),(1.18,2.55,1.18)],[.17,.19,.17],BK,14,2)
w=[(.57+.66*math.cos(t),2.32+.10*abs(math.cos(t)),.62+.66*math.sin(t)) for t in np.linspace(0,2*math.pi,30,endpoint=False)];obj(w,[tuple(range(30))],mat('1A0E1E',1.))
L=('5EA044','6CB24E','528E3C') if not NOW else ('C8963A','D8A844','B4823A');[blob((.7+x,3.5+y,z),R,L[k%3],sd=k) for k,(x,y,z,R) in enumerate(((0,0,5.4,1.7),(-1.7,-.2,4.6,1.35),(1.9,-.1,4.8,1.45),(-.9,.6,5.9,1.25),(1.1,.5,6.1,1.3),(-2.5,.3,3.8,.95),(2.9,.2,4.0,1.0)))]
b=Batch(9)
for _ in range(900):x,y=r.uniform(-7,8),r.uniform(-3.8,7);h=r.uniform(.06,.15);z=.16*math.sin(x*.5)+.14*math.sin(y*.4+1)+.55*math.exp(-((x-.6)**2+(y-3.2)**2)/5.5);a=r.uniform(-.05,.05);b.add([(x-.016,y,z),(x+.016,y,z),(x+a,y+r.uniform(-.03,.03),z+h)],[(0,1,2)],('8AD05A','6CB846','9EDC6A')[r.integers(3)],.05)
b.done(mat('FFFFFF',.9,attr=1))
if not NOW:
    for k,(x,y,R,c) in enumerate(((-11,30,9,'7ABE5A'),(4,36,12,'6CAE56'),(18,32,9,'82C462'))):lathe((x,y,-3.),[(R*math.cos(t),R*.62*math.sin(t)) for t in np.linspace(0,1.57,16)],mat(c,.95,.15,.4,10),40)
    for i in range(26):x,y=r.uniform(-6,7),r.uniform(-2.5,6);lathe((x,y,.16*math.sin(x*.5)+.14*math.sin(y*.4+1)+.12+.5*math.exp(-((x-.6)**2+(y-3.2)**2)/5.5)),[(0,-.02),(.06,0),(0,.05)],mat(('F0587A','F6D04A','FFFFFF','8A7AE8')[i%4],.8),8)
    [tree(x,y,0,3.2,1.2,i) for i,(x,y) in enumerate(((-9,14),(-6.5,17),(9,15),(11.5,12)))];box((-7.2,19,1.0),(1.5,1.,1.0),mat('E0CCA4',.9),.02);obj([(-9.1,17.8,1.9),(-5.3,17.8,1.9),(-5.3,19,3.5),(-9.1,19,3.5)],[(0,1,2,3)],mat('D8B060',.95,.3,.9,16));light((56,0,-38),6.0,('7AC4F0','F4F6E8'),1.1,1.0,'FFE6B0')
else:
    box((0,14,-.02),(20,6.5,.22),mat('6A6678',.9,.10,.3,10),0)
    for j in range(2):[car(-12+2.3*i,10.2+3.0*j,('D8443A','F4F0E8','3E7AC0','E8B03A','4E9A5E')[(i*2+j)%5],90,.2) for i in range(11)]
    for x in(-8,0.5,9):tube([(x,8.6,.1),(x,8.6,4.2),(x,8.2,4.4)],.06,DK,sp=0);lathe((x,8.1,4.35),[(0,0),(.18,.02),(.1,.1)],mat('FFE8B0',.4,emit=4),16)
    for x in np.arange(-14,15,1.1):box((x,7.6,.45),(.05,.04,.45),mat('D8D0C0',.8),.01)
    box((0,7.6,.72),(14.5,.03,.05),mat('D8D0C0',.8),.01);street(21,-26,26,0,3,1);light((60,0,-48),4.8,('8AA0D8','FFD0A0'),1.0,1.1,'FFC890')
C=dict(I=((-1.1,4.2,.95),(-5.2,13.5,1.35),27,None,8),W=((-3.4,-5.4,1.55),(.7,3.6,2.35),25,None,8),H=((-.25,-1.5,1.05),(.62,2.6,.80),36,None,8),F=((3.5,-3.2,1.5),(-4.5,8.5,1.3),27,None,8));go({**C,**{'N'+k:v for k,v in C.items()}})
