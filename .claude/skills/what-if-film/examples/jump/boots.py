"""Close shots of the boots: walking down the cargo hold, and the jump seen from behind.  boots.py W H SPP LAYER OUT THREADS "frames"   layers: walk (legs) hold (scenery) launch (legs from behind) ramp"""
import sys,os,math,random
A=sys.argv[1:8];I=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,I);LAY=A[3]
os.environ['TOON_SUN']={'walk':'(.45,-.45,.6)','hold':'(.3,-.5,.8)','launch':'(.5,-.3,.75)','ramp':'(.3,-.2,.9)'}[LAY];sys.argv=['x',A[0],A[1],A[2],'[]','/tmp',A[5]];from toon import *
V=Vector;R=random.Random(4);K=.010;TR=Matrix.Translation
bk=mat('bk','34384F','14162A',None);bk2=mat('bk2','454A66','1C1F36',None);so=mat('so','50567A','23263F',None);st=mat('st','C9D2EE','6A74A6',None);pn=mat('pn','2B2F47','14162A',None);co=mat('co','2A2D48','121428',None);ln2=flat('ln2','0C0E1E')
def loft(rings,m,line,n=26):
    v=[p for r in rings for p in r];k=len(rings[0]);f=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(rings)-1) for j in range(k)]+[tuple(range(k))[::-1],tuple((len(rings)-1)*k+j for j in range(k))]
    return obj('l',v,f,m,line)
def ring(cx,cz,rx,ry,tilt=0,n=28,cy=0):return [(cx+rx*math.cos(a)*math.cos(tilt),cy+ry*math.sin(a),cz+rx*math.cos(a)*math.sin(tilt)) for a in[math.tau*j/n for j in range(n)]]
def solep(k=1,n=40):   # footprint, toe at +x
    o=[]
    for j in range(n):
        a=math.tau*j/n;c,s=math.cos(a),math.sin(a);x=.165*c+.055;y=.062*s*(1+.24*c)*(1-.10*math.exp(-((x+.02)/.05)**2));o.append((.055+(x-.055)*k,y*k))
    return o
def boot():   # local: ankle at 0, floor at z=-.115
    P=[];ad=lambda o:(P.append(o),o)[1]
    for z0,z1,k,m in((-.115,-.080,1.03,so),(-.082,-.062,1.06,bk2)):S_=solep(k);n=len(S_);ad(obj('s',[(x,y,z0) for x,y in S_]+[(x,y,z1) for x,y in S_],[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],m,K,False))
    for i in range(8):   # tread
        x=-.095+i*.044
        if i in(2,):continue
        for y in(-1,1):ad(obj('tr',[(x+a,y*.012+y*b,-.124+c) for c in(0,.012) for a,b in((-.013,0),(.015,0),(.011,.040),(-.017,.040))],[(0,1,2,3)[::y],(4,5,6,7)[::-y],(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],so,K*.5,False))
    toe=[ring(.055+dx,-.062+h,rx,ry) for dx,h,rx,ry in((0,0,.165,.064),(0,.018,.166,.068),(-.004,.036,.158,.066),(-.016,.052,.138,.060),(-.034,.066,.108,.052),(-.050,.078,.080,.045))];ad(loft(toe,bk,K))
    ad(loft([ring(-.018+.010*q,-.045+.040*q,.082-.012*min(q,3)+.004*max(0,q-3),.058-.004*min(q,2)+.003*max(0,q-3),-.10) for q in range(7)],bk,K))
    v,f=sph(1,26,14,(.142,0,-.050),(.076,.063,.046));ad(obj('cap',[(a,b,max(c,-.062)) for a,b,c in v],f,bk2,K*.8))
    for i in range(5):   # laces across the front, side to side
        x,z=.118-.021*i,.012+.026*i-.004*(i<1);x-=.010*(i>2);q=[(x+.010*math.cos(a)*0+.0,.046*math.sin(b),z+.012*math.cos(b)) for b in[math.radians(-86+172*j/8) for j in range(9)] for a in(0,)]
        for j in range(8):p0,p1=V(q[j]),V(q[j+1]);bar_(p0+V((.012,0,.004)),p1+V((.012,0,.004)),.0050,st,P)
    for s in(-1,1):
        for q in range(2):p=V((.050,.0,.128));bar_(p,p+V((.035+.02*q,s*(.035+.01*q),-.045-.02*q)),.0042,st,P)
    for z in(.045,.085):   # straps with buckles, both sides
        ad(loft([ring(-.008+.25*(z+w-.045),z+w,.082,.062,-.10) for w in(-.013,.013)],bk2,K*.6))
        for s in(-1,1):
            c=V((-.018+.2*(z-.045),s*.066,z))
            for a,b in(((-.018,-.017),(.018,-.017)),((.018,-.017),(.018,.017)),((.018,.017),(-.018,.017)),((-.018,.017),(-.018,-.017)),((-.0,-.012),(-.0,.012))):bar_(c+V((a[0],0,a[1])),c+V((b[0],0,b[1])),.0036,st,P)
    ad(loft([ring(.030-.002,.165+w,.082,.066,-.12) for w in(0,.022)],bk2,K*.8))
    return P
def bar_(a,b,r,m,P,ln=.004):
    d=(b-a);q=d.to_track_quat('Z','Y').to_matrix();n=8;v=[tuple(a+q@V((r*math.cos(t),r*math.sin(t),z))) for z in(-r*.4,d.length+r*.4) for t in[math.tau*j/n for j in range(n)]];P.append(obj('b',v,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],m,ln))
class Tube:   # trouser leg rebuilt every drawing, with folds
    def __init__(s,m,n=30,k=26):s.n,s.k=n,k;s.o=obj('leg',[(0,0,0)]*(n*k),[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)],m,K*1.15)
    def set(s,pts,rad_,ph=0,fl=1):   # smooth path through points
        c=[]
        for i in range(s.k):
            u=i/(s.k-1);a,b,d=pts;p=a*(1-u)**2+b*2*u*(1-u)+d*u*u;p=p*.35+(a.lerp(b,u*2) if u<.5 else b.lerp(d,u*2-1))*.65;t=((b-a)*(1-u)+(d-b)*u).normalized();q=t.cross(V((0,1,0))).normalized();w=V((0,1,0));r=rad_(u)
            for j in range(s.n):
                th=math.tau*j/s.n;f=1+fl*(.085*math.sin(u*44+th*2+ph)*math.exp(-((u-.84)/.17)**2)+.07*math.sin(u*34-th*3+ph)*math.exp(-((u-.48)/.13)**2)+.035*math.sin(th*4+u*9+ph));c.extend(p+q*(r*f*math.cos(th))+w*(r*.86*f*math.sin(th)))
        s.o.data.vertices.foreach_set('co',c);s.o.data.update()
def ik(hip,ank,l1=.47,l2=.47,fwd=1):
    d=ank-hip;L=min(d.length,l1+l2-.004);a=math.acos(max(-1,min(1,(l1*l1+L*L-l2*l2)/(2*l1*L))));dr=d.normalized();n=V((dr.z,0,-dr.x))*-1*fwd;return hip+dr*(l1*math.cos(a))+n*(l1*math.sin(a))
class Cloth:
    def __init__(s,m,nu=30,nv=12):s.nu,s.nv=nu,nv;a=lambda i,j:i*nv+j;s.o=obj('co',[(0,0,0)]*(nu*nv),[(a(i,j),a(i+1,j),a(i+1,j+1),a(i,j+1)) for i in range(nu-1) for j in range(nv-1)],m,K*1.2);s.o.modifiers['line'].thickness=K*1.2
    def set(s,fn):s.o.data.vertices.foreach_set('co',[q for i in range(s.nu) for j in range(s.nv) for q in fn(i/(s.nu-1),j/(s.nv-1))]);s.o.data.update()
def cam(p,g,w,roll=0):
    for o in [o for o in C.objects if o.type=='CAMERA']:bpy.data.objects.remove(o)
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);C.objects.link(o);S.camera=o;d=V(g)-V(p);q=d.to_track_quat('-Z','Y');o.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler();o.location=p;c.sensor_width=36;c.lens=36*d.length/w
def quad(p,m,ln=0):return obj('q',p,[tuple(range(len(p)))],m,ln,False)
def box(a,b,m,ln=K):x0,y0,z0=a;x1,y1,z1=b;return obj('bx',[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,ln,False)
ez=lambda x:(lambda u:u*u*(3-2*u))(max(0,min(1,x)))
# walking: x grows towards the open ramp (edge at 0); last step plants at the edge
SP=.92;CY=1.12;T_END=3.55;stride=SP*CY   # one full cycle covers `stride`
def gait(t,ph):   # ankle x,z,pitch for a foot; planted half of the time
    u=(t/CY+ph);n=math.floor(u);q=u-n;x0=(n)*stride+X0
    if q<.60:   # stance
        x=x0;p=0;z=0
        if q<.10:p=18*(1-q/.10)
        if q>.38:p=-46*ez((q-.38)/.22)*1.0;h=math.sin(math.radians(-p))*.17;z=h;x=x0+.17*(1-math.cos(math.radians(-p)))
        return x,z,p
    v=(q-.60)/.40;e=ez(v);x=x0+.05+(stride-.05)*e;z=.115*(1-v)*1.0*(1-e)+.10*math.sin(math.pi*v);p=-46*(1-ez(v*1.6))+18*ez((v-.45)/.5)+(-10*math.sin(math.pi*v));return x,z,p
X0=-3.52
def legs(t):
    hx=X0+.32*0+SP*t+.38;bob=.018*math.cos(t/CY*4*math.pi);o=[]
    for s,ph in((-1,0.),(1,.5)):
        x,z,p=gait(t,ph);o.append((s,V((x,s*.10,z+.115+.009)),p,V((hx,s*.085,.985+bob))))
    return hx,o
def orient(P,m):
    for o in P:o.matrix_world=m
if LAY in('hold','ramp'):   # join everything that shares a material and has no outline, so each drawing starts faster
    G={}
    for o in list(C.objects):
        if o.type=='MESH' and not o.modifiers:G.setdefault(o.data.materials[0],[]).append(o)
    for m,L_ in G.items():
        v=[];f=[]
        for o in L_:n=len(v);v+=[tuple(o.matrix_world@p.co) for p in o.data.vertices];f+=[tuple(n+q for q in p.vertices) for p in o.data.polygons];bpy.data.objects.remove(o)
        obj('jn',v,f,m,0,False)
S.render.film_transparent=True;IS=S.render.image_settings;IS.color_mode='RGBA';IS.color_depth='8';IS.compression=15
D=A[4];os.makedirs(D,exist_ok=True)
def camw(t):hx=X0+SP*t+.38;x=min(hx+.12,-.42+.10*t*0);return x
if LAY=='walk':
    B=[boot(),boot()];LG=[Tube(pn),Tube(pn)];CT=Cloth(co);N=120
    def F(i):
        t=i/30;hx,L=legs(t)
        for b,g,(s,an,p,hip) in zip(B,LG,L):
            M=TR(an)@Matrix.Rotation(math.radians(-s*3),4,'Z')@Matrix.Rotation(math.radians(p*-1),4,'Y');M=TR(an)@Matrix.Rotation(math.radians(-p),4,'Y') if 1 else M;orient(b,M);top=M@V((.012,0,.135));kn=ik(hip,top,.44,.43);g.set((hip,kn,top),lambda u:.125-.020*u-.022*ez((u-.5)/.5)+.012*math.exp(-((u-.93)/.05)**2),s*1.3)
        w=lambda a,p,f=1:a*math.sin(t*5.6*f+p)
        CT.set(lambda u,v:(hx-.30+.44*u-(.10+.10*(1-u))*v+w(.030*v,u*5+v*2)-.05*v*v, -.235+.05*math.sin(u*9+1)*(.4+v)+w(.018*v,u*7,1.3), 1.14-.50*v-.035*math.sin(u*14)*v-w(.012*v,u*8)))
        c=camw(t);cam((c-.05,-4.6,.66),(c,0,.375),1.72)
if LAY=='hold':
    N=120;fl=mat('fl','5C64A4','2C3268',None,th=.1);f2=flat('f2','7C86C8');f3=flat('f3','2A2F62');wl=flat('wl','2B305E');wb=mat('wb','414882','20254E',None);w3=flat('w3','20244C');ye=flat('ye','F2C02E');bl=flat('bl','17182E');cr=mat('cr','4A5090','262B58',None);rd=mat('rd','A8503A','5C2A34',None)
    quad([(-9,-3,0),(0,-3,0),(0,3.2,0),(-9,3.2,0)],fl);box((-9,-3,-.10),(0,3.2,-.004),wb)
    for i in range(12):quad([(-9+i*.8,-3,.001),(-9+i*.8+.012,-3,.001),(-9+i*.8+.012,3.2,.001),(-9+i*.8,3.2,.001)],f3)
    for y in(-.9,.55,2.0):quad([(-9,y,.001),(0,y,.001),(0,y+.012,.001),(-9,y+.012,.001)],f3)
    for i in range(110):   # diamond plate
        for j in range(26):
            x=-8.9+i*.078+(j%2)*.039;y=-1.5+j*.145
            if x>-.42:continue
            a=.7 if(i+j)%2 else -.7;c,s_=math.cos(a)*.022,math.sin(a)*.022;n=(-s_*.22,c*.22);quad([(x-c-n[0],y-s_-n[1],.002),(x+c-n[0],y+s_-n[1],.002),(x+c+n[0],y+s_+n[1],.002),(x-c+n[0],y-s_+n[1],.002)],f2)
    quad([(-.40,-3,.003),(0,-3,.003),(0,3.2,.003),(-.40,3.2,.003)],ye)   # hazard strip at the edge
    for i in range(40):y=-3+i*.32;quad([(-.33,y,.004),(-.07,y+.13,.004),(-.07,y+.28,.004),(-.33,y+.15,.004)],bl)
    quad([(-9,3.2,0),(-.05,3.2,0),(-.05,3.2,3),(-9,3.2,3)],wl)
    for i in range(13):x=-8.8+i*.70;box((x,3.0,0),(x+.10,3.2,3),wb);i<12 and quad([(x+.16,3.19,.75),(x+.62,3.19,.75),(x+.62,3.19,1.45),(x+.16,3.19,1.45)],w3);i<12 and obj('br',[(x+.12,3.15,.1),(x+.18,3.15,.1),(x+.66,3.15,.7),(x+.60,3.15,.7)],[(0,1,2,3)],wb,K*.6,False)
    for z in(.72,1.5):box((-9,2.95,z),(-.05,3.1,z+.05),wb)
    for q in range(3):   # cables
        for i in range(60):x=-9+i*.15;a=lambda x:1.22+.09*q-.07*abs(math.sin(x*2.24));L_=[];bar_(V((x,2.9,a(x))),V((x+.15,2.9,a(x+.15))),.012,w3,L_,0)
    for x,y,a,b,h,m in((-5.4,2.2,.7,.5,.62,cr),(-4.75,2.35,.42,.4,.40,cr),(-3.1,2.3,.55,.4,.34,rd),(-1.75,2.25,.52,.36,.32,rd),(-2.35,2.4,.34,.3,.66,cr),(-6.6,2.2,.6,.4,.5,rd)):
        box((x,y,0),(x+a,y+b,h),m);box((x+a*.2,y-.012,0),(x+a*.27,y,h),bl,0);box((x+a*.73,y-.012,0),(x+a*.80,y,h),bl,0);box((x-.01,y-.02,h*.62),(x+a+.01,y+b,h*.70),wb,K*.5);[quad([(x+a*k,y-.03,h*.56),(x+a*k+.05,y-.03,h*.56),(x+a*k+.05,y-.03,h*.72),(x+a*k,y-.03,h*.72)],flat('lt','D8DDF4')) for k in(.3,.62)]
        if m==rd:L_=[];[bar_(V((x+a*.36,y+.1,h)),V((x+a*.36,y+.1,h+.07)),.012,bl,L_),bar_(V((x+a*.36,y+.1,h+.07)),V((x+a*.64,y+.1,h+.07)),.012,bl,L_),bar_(V((x+a*.64,y+.1,h+.07)),V((x+a*.64,y+.1,h)),.012,bl,L_)]
    box((-.11,2.7,0),(.02,3.25,3),wb)   # door post
    for i in range(12):z=-.1+i*.26;quad([(-.112,2.695,z),(.022,2.695,z+.13),(.022,2.695,z+.26),(-.112,2.695,z+.13)],ye if i%1==0 else bl)
    for i in range(46):   # chain near the camera
        x=-7.4+i*.092;y=-.50+.07*math.sin(i*.35);tilt=i%2;L_=[];M=TR((x,y,.022))@Matrix.Rotation(.35*math.cos(i*.35)+.0,4,'Z')@Matrix.Rotation(1.35*tilt,4,'X')
        n,m_=16,8;v=[];[v.append(M@V(((.050+.013*math.cos(b))*math.cos(a)*1.25,(.026+.013*math.cos(b))*math.sin(a),.013*math.sin(b)))) for a in[math.tau*k/n for k in range(n)] for b in[math.tau*k/m_ for k in range(m_)]];obj('ch',[tuple(p) for p in v],[(p*m_+q,((p+1)%n)*m_+q,((p+1)%n)*m_+(q+1)%m_,p*m_+(q+1)%m_) for p in range(n) for q in range(m_)],st if 0 else cr,K*.55)
    for i in range(40):x,y=R.uniform(-7,-.5),R.uniform(-1.3,1.6);r=R.uniform(.008,.018);v,f=sph(1,8,6,(x,y,r),(r*1.4,r,r));obj('bolt',v,f,st,K*.4)
    def F(i):t=i/30;c=camw(t);cam((c-.05,-4.6,.66),(c,0,.375),1.72)
if LAY=='launch':
    B=[boot(),boot()];LG=[Tube(pn),Tube(pn)];N=26
    def F(i):
        t=i/30;c=ez(t/.24)*(1-ez((t-.30)/.10));up=max(0,t-.34);z=5.2*up*up+1.6*up;pit=-62*ez((t-.26)/.16)
        for b,g,s in zip(B,LG,(-1,1)):
            an=V((-.34*0+.35*up*1.4,s*(.30+.04*up),.124+math.sin(math.radians(-pit))*.17*(1 if up<=0 else 1)+z));M=TR(an)@Matrix.Rotation(math.radians(s*9),4,'Z')@Matrix.Rotation(math.radians(-pit),4,'Y');orient(b,M);top=M@V((.012,0,.135));hip=V((.02-.05*c,s*.15,.95-.20*c+z+.05*ez((t-.26)/.12)));kn=ik(hip,top,.44,.43);g.set((hip,kn,top),lambda u:.135-.02*u-.012*ez((u-.5)/.5)+.012*math.exp(-((u-.93)/.05)**2),s*1.3)
        cam((-2.1,-.05,.15),(0,-.05,.285),1.42)
if LAY=='ramp':
    N=1;fl=mat('fl','343A70','1A1E44',None);f3=flat('f3','14173A');ye=flat('ye','F2C02E');bl=flat('bl','17182E')
    quad([(-3,-3,0),(.45,-3,0),(.45,3,0),(-3,3,0)],fl)
    for y in[-3+.42*i for i in range(15)]:quad([(-3,y,.001),(.45,y,.001),(.45,y+.02,.001),(-3,y+.02,.001)],f3)
    for i in range(24):
        for j in range(30):x,y=-2.1+i*.10,-1.5+j*.1+(i%2)*.05;quad([(x,y,.002),(x+.03,y+.006,.002),(x+.03,y+.016,.002),(x,y+.010,.002)],flat('f2','4A5290')) if x<.2 else 0
    quad([(.27,-3,.003),(.45,-3,.003),(.45,3,.003),(.27,3,.003)],ye);[quad([(.29,-3+i*.3,.004),(.43,-3+i*.3+.10,.004),(.43,-3+i*.3+.24,.004),(.29,-3+i*.3+.14,.004)],bl) for i in range(20)]
    def F(i):cam((-2.1,-.05,.15),(0,-.05,.285),1.42)
S.view_settings.view_transform='Standard'
for i in(range(N) if A[6]=='all' else eval(A[6])):
    d=f'{D}/{LAY}_{i:03d}_c.png'
    if os.path.exists(d):continue
    F(i);S.render.filepath=d;bpy.ops.render.render(write_still=True)
print('DONE')
