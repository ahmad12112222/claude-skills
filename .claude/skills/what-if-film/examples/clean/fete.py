"""Sports day, seen the way a person would stand and look at it: at an angle, houses behind, big soft trees.   fete.py DIR W H SPP cams.."""
import sys;from sets import *
reset();S=bpy.context.scene;D,W,H,SP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);os.makedirs(D,exist_ok=True);r=np.random.default_rng(5)
light((64,0,-58),6.2,('5FA6E8','D6ECF6'),.95,.9,'FFD294')
gr=mat('6DAE45',.95,.30,.55,46);box((0,8,-.06),(34,34,.05),gr,0);b=Batch(4)
for i in range(900):x,y=r.uniform(-9,9),r.uniform(-4,11);b.add([(x-.012,y,0),(x+.012,y,0),(x+r.uniform(-.02,.02),y,.05*r.uniform(.5,1.2))],[(0,1,2)],('5C9C3A','7CBC50')[i%2],.1)
b.done(mat('FFFFFF',.9,attr=1))
pa=mat('C9A98A',.9,.16,.25,7);box((-5.6,6,-.035),(1.5,22,.04),pa,0)
ln=mat('FAF6EC',.95,.06,.1,30)
for i in range(6):box((-2.6+1.25*i,3.2,-.004),(.032,7.2,.004),ln,0)
box((.5,-3.9,-.004),(3.2,.032,.004),ln,0)
def blob(c,R,col,sq=(1,1,.92),sd=0):   # a smooth, packed, slightly knobbly ball of leaves
    q=np.random.default_rng(sd);n,k=64,34;K=q.normal(size=(90,3));K/=np.linalg.norm(K,axis=1)[:,None];v=[];F=[]
    for j in range(k+1):
        for i in range(n):a,t=2*math.pi*i/n,math.pi*j/k;d=A(math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t));m=np.max(K@d);v.append(A(*c)+A(*sq)*d*R*(.90+.16*max(0,(m-.86)/.14)**.6))
    F=[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(k) for i in range(n)];obj(v,F,mat(col,.95,.42,1.0,52),smooth=1)
def tree2(x,y,h=3.6,s=1.,sd=0,cols=('4E8A3C','5A9A42','447C36')):
    tr=mat('7A4E34',.9,.22,.5,8,'woodz');tube([(x,y,-.05),(x+.05*s,y,h*.35),(x-.03*s,y,h*.62)],[.17*s,.13*s,.10*s],tr);[tube([(x,y,h*.50),(x+q*.34*s,y,h*.66),(x+q*.6*s,y,h*.80)],[.08*s,.06*s,.04*s],tr) for q in(-1,1)]
    q=np.random.default_rng(sd)
    for i,(dx,dy,dz,R) in enumerate(((0,0,.45,.82),(-.72,.05,.10,.60),(.74,.0,.14,.62),(.05,-.48,.06,.56),(-.38,.1,.82,.52),(.42,.1,.84,.52),(0,.5,.3,.6))):blob((x+dx*s,y+dy*s,h*.80+dz*s),R*s*q.uniform(.94,1.06),cols[i%3],sd=sd*7+i)
for x,y,h,s_,q in((-7.9,3.2,3.5,1.25,1),(-7.7,8.4,3.9,1.35,2),(-3.3,12.6,3.4,1.2,3),(1.2,13.4,3.9,1.3,4),(5.6,11.4,3.3,1.15,5),(8.8,8.2,3.8,1.3,6),(8.6,2.6,3.3,1.2,7)):tree2(x,y,h,s_,q)
fence(-3.9,7.2,9.6,.75);fence(-1.5,9.6,-3.95,.75,ax='y')
for x,y,w_,h,wl,rf,dr,sh,q in((-9.6,17.,1.5,5.2,'E8C49A',('B8583E','C86A48','A84C38'),'2F7A8A','5A8A7A',1),(-6.2,17.4,1.5,4.8,'D89A7E',('7A5A5A','8A6A66'),'A8443E','F1E6D2',2),(-2.9,17.,1.4,5.4,'F0DDB6',('B8583E','A84C38'),'3E7A5A','8A5A9A',3),(.5,17.6,1.6,4.7,'C8886E',('6A5A6A','7A6A78'),'D8A03E','5A7AA0',4),(4.1,17.,1.5,5.2,'EBCFA0',('B8583E','C86A48'),'5A3E7A','4A8A6A',5),(7.6,17.4,1.5,4.9,'D8A486',('7A5A5A','6A4A4A'),'2F7A8A','C88A4A',6),(11.,17.,1.5,5.3,'F0DDB6',('B8583E','A84C38'),'A8443E','5A8A7A',7)):townhouse(x,y,w_,h,wl,rf,dr,sh,q)
def stall(x,y,c,rot=0):   # a cake stall with a striped roof
    M=Rz(rot);P=lambda a,b_,z:A(x,y,0)+M@A(a,b_,z);w1=mat('FBF4E6',.85,.05,.1,20);cm=mat(c,.85,.05,.1,20);[tube([P(a,b_,0),P(a,b_,2.2 if b_>0 else 1.9)],.03,mat('F6F0E4',.7),sp=0) for a in(-1.1,1.1) for b_ in(-.5,.5)]
    for i in range(10):
        a0,a1=-1.25+.25*i,-1.25+.25*(i+1);m=cm if i%2 else w1;obj([P(a0,-.72,1.82),P(a1,-.72,1.82),P(a1,.1,2.45),P(a0,.1,2.45)],[(0,1,2,3)],m);obj([P(a0,.1,2.45),P(a1,.1,2.45),P(a1,.72,2.15),P(a0,.72,2.15)],[(0,1,2,3)],m);obj([P(a0,-.72,1.82),P(a1,-.72,1.82),P(a1,-.74,1.64),P((a0+a1)/2,-.74,1.58),P(a0,-.74,1.64)],[(0,1,2,3,4)],m)
    box(P(0,-.35,.45),(1.1,.28,.45),mat('E8D2A8',.7,.15,.2,6,'woodx'),.01,M);box(P(0,-.36,.92),(1.18,.34,.03),mat('B97A3E',.5,.2,.2,6,'woodx',coat=.2),.01,M)
    for i in range(5):lathe(P(-.85+.42*i,-.36,.95),[(.12,0),(.13,.01),(.02,.01),(.02,.05),(.13,.055),(.13,.06)],mat('FAF6EC',.3,coat=.6),24);lathe(P(-.85+.42*i,-.36,1.01),[(.10,0),(.105,.03),(.09,.09),(.001,.11)],mat(('F0668E','8A5A3A','F2D27A','C8485A','E8DCC8')[i],.5,.05,.1,20,coat=.3),24)
stall(-4.1,5.4,'E2463E',-14);stall(5.1,6.6,'3E86D8',16)
def bunting(a,b_,n,sag=.4):
    P=[A(*a)+(A(*b_)-A(*a))*i/24-A(0,0,sag*math.sin(math.pi*i/24)) for i in range(25)];tube(P,.008,mat('F4F1EA',.8),sp=0)
    for i in range(n):u=(i+.5)/n;c=A(*a)+(A(*b_)-A(*a))*u-A(0,0,sag*math.sin(math.pi*u));d=(A(*b_)-A(*a))/n*.40;obj([c-d,c+d,c+A(0,0,-np.linalg.norm(d)*2.2)],[(0,1,2)],mat(('E2463E','F6C445','3E86D8','5AB45E','F0668E')[i%5],.8,.05,.1,30))
for p in((-4.3,2.2),(-.2,8.6),(6.8,3.0)):tube([(*p,0),(*p,3.1)],.04,mat('F4F1EA',.6),sp=0)
bunting((-4.3,2.2,3.05),(-.2,8.6,3.05),20);bunting((-.2,8.6,3.05),(6.8,3.0,3.05),22)
CAMS=dict(A=((3.3,-5.4,1.62),(-.9,3.2,1.12),27,None,8),B=((-3.4,-5.0,1.35),(1.9,3.5,1.20),29,5.0,6),C=((1.9,-4.9,.62),(-1.2,3.5,1.55),24,None,8),K=((2.2,-4.2,1.35),(-1.6,4.5,1.45),40,2.6,2.2),J=((-2.3,-4.3,1.35),(1.9,4.5,1.42),40,2.6,2.2))
for k in sys.argv[5:]:e,g,l,f,ap=CAMS[k];shoot(e,g,l,f'{D}/{k}.png',W,H,SP,f,ap);print(k,'painted',flush=True)
