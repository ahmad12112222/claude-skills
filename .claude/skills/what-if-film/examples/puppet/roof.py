"""The roof at night: snow, a chimney, and the town with its lights on.   roof.py DIR SPP cam:W:H .."""
from sets import *;import time
reset();S=bpy.context.scene;light((52,0,38),1.15,('0E1640','2A3478'),.62,col='A8C0FF');SN=('8EA2D8','98ACE0','849AD0');sn=mat('B4C4EE',.6,.03,.14,16,spec=.3)
W_=7.0;yr=3.0;zr=3.2   # our slope runs up from y=-1.6 to the ridge at y=3
shingles(-W_,W_,-2.4,.0,yr,zr,('40568E','4A6098','384C82','546AA4'),5);r=np.random.default_rng(7);sl=zr/(yr+2.4)
for i in range(64):
    x=r.uniform(-W_,W_);y=r.uniform(-2.4,2.8);q=r.uniform(.28,.85);R_=Rx(math.degrees(math.atan(sl)))@Rz(r.uniform(0,90));o=lathe((0,0,0),[(q,0),(q*.90,.05),(q*.55,.085),(.001,.095)],sn,26,None);o.matrix_world=Matrix.Translation(Vector((x,y,(y+2.4)*sl+.035)))@Matrix(np.r_[np.c_[np.asarray(R_),[0,0,0]],[[0,0,0,1]]].tolist())@Matrix.Diagonal(Vector((1.35,r.uniform(.5,.8),1,1)))
for i in range(15):rb((-W_+i*1.0,yr,zr+.06),(.58,.26,.10),.09,sn,Rz(r.uniform(-4,4)),.05)
bricks((2.75,2.1,3.1),(.52,.44,1.25),seed=3);box((2.75,2.1,4.38),(.62,.54,.07),mat('8A94B8',.8,.1,.2,9),.02);[lathe((2.75+q*.24,2.1,4.44),[(.13,0),(.15,.06),(.12,.36),(.15,.40)],mat('B8603E',.8,.1,.2),24) for q in(-1,1)];rb((2.75,2.1,4.47),(.60,.52,.05),.05,sn)
tube([(-3.4,2.6,2.9),(-3.4,2.6,4.7)],.022,mat('3A4468',.4,met=.5),sp=0);[tube([(-3.4-.42+.02*i,2.6,4.1+.17*i),(-3.4+.42-.02*i,2.6,4.1+.17*i)],.012,mat('3A4468',.4,met=.5),sp=0) for i in range(4)]
# the town below and beyond, windows lit
GL=lambda:mat('FFD27A',.4,0,0,emit=3.4)
def dark(x,y,z,w,h,c,k):
    box((x,y,z+h/2),(w,1.4,h/2),mat(c,.9,.06,.1,5),.02);v=[(x-w-.2,y-1.6,z+h),(x+w+.2,y-1.6,z+h),(x+w+.2,y,z+h+1.5),(x-w-.2,y,z+h+1.5)];obj(v+[(a,b,d-.08) for a,b,d in v],[(0,1,2,3),(7,6,5,4),(0,4,5,1)],sn)
    for i in range(2):
        for j in range(2):
            if (i*2+j+k)%5!=3:box((x+(-.5+i)*w*1.05,y-1.42,z+h*(.30+.42*j)),(.34,.02,.42),GL(),.01);[box((x+(-.5+i)*w*1.05,y-1.45,z+h*(.30+.42*j)),q,mat('2A2F5A',.7),0) for q in((.02,.01,.42),(.34,.01,.02))]
cs=('5A4A86','3E5A8A','7A4A6A','3A6A7A','6A5A8A')
[dark(-19+4.7*i+r.uniform(-.4,.4),12+3.2*(i%2),-.1-.5*(i%3),2.0,4.3+.6*(i%3),cs[i%5],i) for i in range(9)];[dark(-25+5.2*i,23+2*(i%2),1.2,2.1,4.8+.7*(i%3),cs[(i+2)%5],i+3) for i in range(10)]
# clock tower, far off, lit from inside
st=mat('6A6490',.9,.08,.2,6);box((-7.6,20,3.4),(1.3,1.3,5.0),st,.03);lathe((-7.6,18.66,7.2),[(.001,0),(.92,0)],mat('FFF0B8',.4,emit=2.6),44,Rx(90),cap=0);[box((-7.6+a,18.6,7.2+b),(h_,.01,w),mat('1E1A48'),0,Ry(g)) for a,b,h_,w,g in((.10,.12,.03,.26,40),(-.2,.10,.03,.34,-62))];v=[(-7.6+p*1.5,20+q*1.5,8.4) for p,q in((-1,-1),(1,-1),(1,1),(-1,1))]+[(-7.6,20,10.7)];obj(v,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],sn)
# the mountain, lighter than it was
V_=[(13,80,30)];na=120;nr=36;ph=r.uniform(0,6.28,8);F_=[(0,1+i,1+(i+1)%na) for i in range(na)]
for j in range(1,nr):
    t=j/(nr-1)
    for i in range(na):a=2*math.pi*i/na;rg=sum(math.sin(a*k+ph[q%8]+.9*math.sin(t*5+q))*(.2/k**.55) for q,k in enumerate((3,5,8,13,21)));R=62*t*(1+rg*.6);V_.append((13+R*math.cos(a),80+R*math.sin(a)*.7,31*(1-t)**1.3*(1+rg*.9*math.sin(t*3.1))-3))
F_+=[(1+(j-1)*na+i,1+j*na+i,1+j*na+(i+1)%na,1+(j-1)*na+(i+1)%na) for j in range(1,nr-1) for i in range(na)];obj(V_,F_,mat('7C90CC',.8,.05,.4,1.2),smooth=1)
# moon and stars
lathe((-2.5,90,26),[(4.3*math.sin(q),-4.3*math.cos(q)) for q in np.linspace(.01,math.pi-.01,40)],mat('FFF4CC',.8,.10,.0,.5,emit=2.0),60,cap=0);rs=np.random.default_rng(11)
for _ in range(150):q=rs.uniform(.05,.20);lathe((rs.uniform(-75,75),96,rs.uniform(14,64)),[(.001,0),(q,0)],mat('FFF8DC',.5,emit=3.2),6,Rx(90),cap=0)
def al(p,e,c,s):l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=s;l.color=lin(c)[:3];o=bpy.data.objects.new('a',l);o.location=p;S.collection.objects.link(o);return o
o=al((-5,-4,6.5),190,'FFD9A0',3.);o.rotation_euler=(Vector((0,2,2))-Vector((-5,-4,6.5))).to_track_quat('-Z','Y').to_euler()
CAMS=dict(R=((0,-6.6,3.9),(0,3.2,3.75),28,9.4,11),S=((1.0,-5.2,3.9),(2.0,3.2,3.9),34,8.0,9))
o=sys.argv[1];os.makedirs(o,exist_ok=True)
for q in sys.argv[3:]:k,w,h_=q.split(':');e,g,l,fo,s=CAMS[k];t1=time.time();shoot(e,g,l,f'{o}/{k}.png',int(w),int(h_),int(sys.argv[2]),fo,s);print(k,round(time.time()-t1,1),flush=True)
