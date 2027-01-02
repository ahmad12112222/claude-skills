"""The same hill, three schools.   hill.py viking|plague|france DIR W H SPP"""
import sys;from sets import *
ER=sys.argv[1];reset();S=bpy.context.scene;D,W,H,SP=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);os.makedirs(D,exist_ok=True);r=np.random.default_rng(4)
G=dict(viking=('6FAE46','5C9A3A'),plague=('7E8A4C','6A7640'),france=('7CB84E','66A23E'))[ER];gr=mat(G[0],.95,.30,.55,40);TH=mat('D2A650',.95,.35,.9,26);WD=mat('7A4A2C',.8,.2,.3,6,'woodz');ST=mat('B8AE9E',.9,.25,.6,5);RF=mat('A8442E',.9,.25,.6,14)
def hillz(x,y):return .9*np.exp(-((x-1.5)**2/30+(y-7)**2/26))-.0
n=46;X,Y_=np.linspace(-16,16,n),np.linspace(-5,20,n);v=[(x,y,hillz(x,y)) for y in Y_ for x in X];obj(v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],gr,smooth=1)
pa=[];[pa.append((c+A(0,0,0))) for c in ()]
P=[A(-.3+1.6*math.sin(u*2.2),-5+12*u,0) for u in np.linspace(0,1,24)];vv=[];[vv.extend([p+A(-.55-.2*u,0,hillz(p[0]-.55,p[1])+.03),p+A(.55+.2*u,0,hillz(p[0]+.55,p[1])+.03)]) for u,p in zip(np.linspace(1,0,24),P)];obj(vv,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(23)],mat('C89E68',.95,.2,.4,12),smooth=1)
def blob(c,R,col,sq=(1,1,.92),sd=0):
    q=np.random.default_rng(sd);n,k=40,22;K=q.normal(size=(60,3));K/=np.linalg.norm(K,axis=1)[:,None];v=[]
    for j in range(k+1):
        for i in range(n):a,t=2*math.pi*i/n,math.pi*j/k;d=A(math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t));m=np.max(K@d);v.append(A(*c)+A(*sq)*d*R*(.90+.16*max(0,(m-.86)/.14)**.6))
    obj(v,[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(k) for i in range(n)],mat(col,.95,.42,1.,40),smooth=1)
def tree(x,y,h,s,sd):
    z=hillz(x,y);tube([(x,y,z-.1),(x+.05*s,y,z+h*.4),(x,y,z+h*.66)],[.17*s,.13*s,.09*s],WD)
    if ER=='plague':[tube([(x,y,z+h*.5),(x+q*.5*s,y,z+h*.8),(x+q*(.7+.2*k)*s,y,z+h*(1.0+.12*k))],[.07*s,.05*s,.02*s],WD) for q in(-1,1) for k in(0,1)];return
    for dx,dz,R in((0,.45,.85),(-.7,.1,.6),(.7,.14,.62),(.1,.9,.55)):blob((x+dx*s,y+dz*.1,z+h*.8+dz*s),R*s,('4E8A3C','5A9A42','447C36')[sd%3],sd=sd)
for a in((-6.2,5.2,3.0,1.2,1),(7.4,6.4,3.2,1.3,2),(-9.5,9.5,3.4,1.5,3),(10.8,11,3.6,1.5,4)):tree(*a)
x,y=2.2,7.4;z=hillz(x,y)
if ER=='viking':   # a thatched hut, the sea, and a very long boat
    box((x,y,z+.75),(1.7,1.2,.85),mat('C8A878',.95,.25,.7,7),.05);[box((x+q,y-1.21,z+.75),(.06,.04,.85),WD,.01) for q in(-1.7,-.6,.6,1.7)];obj([(x-2.2,y-1.7,z+1.45),(x+2.2,y-1.7,z+1.45),(x+1.7,y,z+3.2),(x-1.7,y,z+3.2)],[(0,1,2,3)],TH);obj([(x+2.2,y-1.7,z+1.45),(x+2.2,y+1.7,z+1.45),(x+1.7,y,z+3.2)],[(0,1,2)],TH);obj([(x-2.2,y-1.7,z+1.45),(x-2.2,y+1.7,z+1.45),(x-1.7,y,z+3.2)],[(0,1,2)],TH);tube([(x-1.9,y,z+3.2),(x+1.9,y,z+3.2)],.13,mat('A87A30',.95,.3,.8,20),sp=0);box((x,y-1.22,z+.55),(.36,.04,.62),mat('4A2C1E',.9),.02)
    box((0,46,-.35),(60,26,.05),mat('2F86A8',.18,.1,.2,3,coat=.6),0)
    bx,by,bz=-4.2,21,-.25;P=[];n=26
    for i in range(n+1):u=i/n;w=.85*math.sin(math.pi*min(1,max(0,u)))**.5;s_=2.3*abs(2*u-1)**3.4;xx=bx-4.6+9.2*u;P+=[(xx,by-w,bz+1.0+s_),(xx,by-w*.55,bz+.1+s_*.9),(xx,by+w*.55,bz+.1+s_*.9),(xx,by+w,bz+1.0+s_)]
    obj(P,[(4*i+k,4*i+k+1,4*i+k+5,4*i+k+4) for i in range(n) for k in range(3)],mat('8A4E2A',.6,.2,.3,5,'woodx'),smooth=1);tube([(bx,by,bz),(bx,by,bz+6)],.10,WD,sp=0);
    for k in range(6):obj([(bx-2.2+.733*k,by-.1,bz+5.3),(bx-2.2+.733*(k+1),by-.1,bz+5.3),(bx-2.3+.767*(k+1),by-.6,bz+2.0),(bx-2.3+.767*k,by-.6,bz+2.0)],[(0,1,2,3)],mat(('D8443A','F4E8D0')[k%2],.9,.1,.1,10))
    [lathe((bx-3+.86*i,by-.95,bz+1.0),[(0,-.06),(.34,-.03),(.36,0)],mat(('E8B03A','3E7AB0','D8443A')[i%3],.5),20,Rx(90)) for i in range(8)]
if ER=='plague':   # a stone schoolroom, a bell, and a red cross on the door
    box((x,y,z+1.0),(1.8,1.3,1.1),ST,.04);obj([(x-2.1,y-1.6,z+2.0),(x+2.1,y-1.6,z+2.0),(x+2.1,y,z+3.5),(x-2.1,y,z+3.5)],[(0,1,2,3)],mat('5A5468',.9,.3,.7,12));obj([(x+1.8,y-1.3,z+2.1),(x+1.8,y+1.3,z+2.1),(x+1.8,y,z+3.4)],[(0,1,2)],ST);box((x,y-1.33,z+.72),(.42,.05,.80),WD,.02);[box((x,y-1.40,z+.85),h,mat('C8242E',.9),0) for h in((.05,.01,.34),(.24,.01,.05))];[box((x+q,y-1.33,z+1.25),(.26,.05,.34),mat('2A2A3E',.4),.01) for q in(-1.1,1.1)];box((x-1.2,y-.2,z+3.3),(.32,.32,.6),ST,.02);lathe((x-1.2,y-.55,z+3.15),[(.16,0),(.11,.12),(.09,.24),(.01,.28)],mat('C8902E',.3,met=.3),20)
    for i in range(5):a,b_=-3.2+.9*i+.3*(i%2),3.4+1.1*(i%3);zz=hillz(a,b_);box((a,b_,zz+.28),(.20,.05,.32),ST,.05)
if ER=='france':   # a grand school with flags that weren't there yesterday
    wl=mat('EFD9AE',.9,.1,.2,12);CR=mat('FBF2DE',.8);box((x,y,z+1.5),(2.9,1.3,1.6),wl,.02);box((x,y-.05,z+3.15),(3.05,1.4,.09),CR,.02);obj([(x-3,y-1.4,z+3.2),(x+3,y-1.4,z+3.2),(x+2.5,y-.1,z+4.4),(x-2.5,y-.1,z+4.4)],[(0,1,2,3)],mat('4A5A7E',.9,.25,.6,14))
    for q in(-2.2,-1.3,1.3,2.2):
        for zz in(.95,2.25):box((x+q,y-1.33,z+zz),(.27,.03,.42),mat('3E6A8E',.2,coat=.5),.01);box((x+q,y-1.35,z+zz-.47),(.35,.05,.04),CR,.01)
    for q in(-.62,-.22,.22,.62):lathe((x+q,y-1.62,z-.05),[(.10,0),(.08,.08),(.07,2.5),(.11,2.62)],CR,20)
    obj([(x-.9,y-1.8,z+2.6),(x+.9,y-1.8,z+2.6),(x,y-1.8,z+3.2)],[(0,1,2)],CR);box((x,y-1.34,z+.85),(.34,.04,.95),mat('2E5A8A',.5),.02)
    for fx,fy in((-3.1,5.6),(5.5,5.0)):
        zz=hillz(fx,fy);tube([(fx,fy,zz),(fx,fy,zz+3.9)],.045,mat('E8B03A',.4),sp=0)
        for k,c in enumerate(('2E4EA8','FBF7F0','D8343E')):
            q=[];[q.extend([(fx+.05+.42*(k+u),fy-.10*math.sin((k+u)*2.4),zz+3.85),(fx+.05+.42*(k+u),fy-.10*math.sin((k+u)*2.4+.3),zz+2.95)]) for u in np.linspace(0,1,6)];obj(q,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(5)],mat(c,.9,.05,.1,20),smooth=1)
# a little desk outside, where the lesson was
def desk(dx,dy):z0=hillz(dx,dy);box((dx,dy,z0+.66),(.42,.26,.025),WD,.008);[box((dx+a,dy+b_,z0+.32),(.03,.03,.33),WD,.006) for a in(-.36,.36) for b_ in(-.2,.2)]
light(*dict(viking=((58,0,-48),6.5,('4E9AE0','D8EEF8'),.95,.9,'FFE0A8'),plague=((66,0,40),2.6,('5E6A4A','B8B880'),.75,5.,'E8E0A0'),france=((54,0,-42),6.8,('5AA8E8','F2E2C8'),.95,.9,'FFDDA0'))[ER])
shoot((-1.6,-4.6,1.35),(.9,6.5,1.55),27,f'{D}/{ER}.png',W,H,SP,None,8);print(ER,'painted',flush=True)
