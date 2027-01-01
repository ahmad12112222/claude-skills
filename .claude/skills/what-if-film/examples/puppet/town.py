"""Hollow Hill in the snow: the square, the clock tower, the mountain.   town.py DIR SPP cam:W:H .."""
from sets import *;import time
reset();S=bpy.context.scene;light((36,0,-52),3.1,('8FC0E8','DDE8F6'),.92,col='FFE6C8') if 'col' in light.__code__.co_varnames else light((36,0,-52),3.1,('8FC0E8','DDE8F6'),.92)
SN=('DCE6F6','E6EDFA','D2DEF2','E0E9F8');sn=mat('DCE6F7',.60,.03,.16,16,spec=.30);wt=WH();oak=mat('9A5E34',.5,.2,.15,7,'woodx',coat=.2);ir=mat('2E3A5A',.4,.05,.05,12,coat=.3)
def snowcap(c,h,r=.05):rb(c,h,min(r,min(h)*.95),sn)
# snow on the ground, soft and lumpy, smooth in the middle
gx=np.arange(-26,26.1,.35);gy=np.arange(-18,16.1,.35);f=lambda x,y:.10*math.sin(x*.55+1.3)*math.cos(y*.42)+.05*math.sin(x*1.7+y*1.1)+.03*math.sin(x*3.1-y*2.3);h=lambda x,y:f(x,y)*(.25+.75*min(1,max(0,(abs(x)-3.0)/4)))+.0
v=[(x,y,h(x,y)) for y in gy for x in gx];n=len(gx);obj(v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(gy)-1) for i in range(n-1)],sn,smooth=1);box((0,60,-1.2),(200,46,.3),sn,0)
# the mountain
r=np.random.default_rng(8);na,nr=150,44;ph=r.uniform(0,6.28,8)
def peak(dz,sd,m,MX=17,Hh=44,amp=1.):
    V_=[(MX,80,Hh+dz)];p2=np.random.default_rng(sd).uniform(0,6.28,16);K_=(3,5,8,13,21,34)
    for j in range(1,nr):
        t=j/(nr-1)
        for i in range(na):
            a=2*math.pi*i/na;rg=sum(math.sin(a*k+ph[q%8]+.9*math.sin(t*5+q))*(.20/k**.55) for q,k in enumerate(K_));lo=sum(math.sin(a*k+p2[q]+t*(7+3*q))*(.5/(q+1)) for q,k in enumerate((9,17,29,43)));R=64*t*(1+rg*.6);V_.append((MX+R*math.cos(a),80+R*math.sin(a)*.70,(Hh+2)*(1-t)**1.30*(1+rg*.9*math.sin(t*3.1))+dz+amp*lo*min(1,t*4)*(1-t)*2.0-1.0))
    obj(V_,[(0,1+i,1+(i+1)%na) for i in range(na)]+[(1+(j-1)*na+i,1+j*na+i,1+j*na+(i+1)%na,1+(j-1)*na+(i+1)%na) for j in range(1,nr-1) for i in range(na)],m,smooth=1)
peak(0,3,mat('E0E9F8',.7,.04,.5,1.2));peak(-.75,9,mat('66749A',.9,.15,.6,1.5),amp=1.5)
# and the part everybody is worried about: a great shelf of snow leaning out over the town
from scipy.interpolate import splprep,splev
def cornice(pts,size,seed,n=260):   # what the wind really builds: a wave of packed snow on the slope, curling out over nothing
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
    def surf(x,y):h=S.ray_cast(dg,Vector((x,y,90)),Vector((0,0,-1)));return h[1].z if h[0] else 0.
    
    def find(x,z):
        for y in np.arange(38,79.5,.25):
            if surf(x,y)>=z:return y
        return 79.5
    zs_=[z for _,z in pts];pts=[(x,find(x,z)) for x,z in pts];q=np.random.default_rng(seed);ph_=q.uniform(0,6.28,12);nf=lambda a,k0=1.:sum(math.sin(a*w*k0+ph_[m])*g for m,(w,g) in enumerate(((7,.34),(13,.24),(23,.15),(41,.09),(73,.05))));V_=[];px,py=[np.interp(np.linspace(0,1,n),np.linspace(0,1,len(pts)),np.convolve(np.pad([p[m] for p in pts],1,mode='edge'),[0,1,0],'valid')) for m in(0,1)];g=np.hanning(81);g/=g.sum();px,py=[np.convolve(np.pad(v,40,mode='reflect',reflect_type='odd'),g,'valid') for v in(px,py)];LIP=[]
    from scipy.ndimage import gaussian_filter1d as gf,maximum_filter1d as mf
    KK=[size*(.05+.95*(lambda q:q*q*(3-2*q))(min(1,a/.20,(1-a)/.20)))*(1+.26*nf(a)) for a in np.linspace(0,1,n)];OF=(3.2,2.,.9,0.,-.15);SF=np.array([[surf(px[i],py[i]+o*KK[i]) for o in OF] for i in range(n)]);ax_=np.linspace(0,1,n);zc=np.polyval(np.polyfit(ax_,np.interp(ax_,np.linspace(0,1,len(zs_)),zs_),4),ax_);py=np.polyval(np.polyfit(ax_,py,3),ax_);py=py-np.percentile(py-np.array([find(px[i],zc[i]) for i in range(0,n,4)]).repeat(4)[:n],72);g_=float(np.median((SF[:,0]-SF[:,3])/(3.2*np.array(KK))));SF=np.array([[zc[i]+o*KK[i]*min(g_,1.05) for o in OF] for i in range(n)])
    for i in range(n):
        a=i/(n-1);tp=min(1,a/.20,(1-a)/.20);tp=tp*tp*(3-2*tp);k=size*(.05+.95*tp)*(1+.26*nf(a));ov=1+.34*nf(a+3.1,1.3);x,y=px[i],py[i];z0=SF[i][3]
        prof=np.array([(y+3.2*k,SF[i][0]-.15),(y+2.*k,SF[i][1]+.30*k),(y+.9*k,SF[i][2]+.66*k),(y-.1*k,z0+.92*k),(y-.95*k*ov,z0+.70*k),(y-1.55*k*ov,z0+.22*k),(y-1.66*k*ov,z0-.16*k),(y-1.42*k*ov,z0-.40*k),(y-1.0*k*ov,z0-.38*k),(y-.62*k,z0-.52*k),(y-.15*k,SF[i][4]-.75*k),(y+.5*k,SF[i][4]-1.1*k)]);tck,_=splprep((prof+np.random.default_rng(3).normal(0,1e-4,prof.shape)).T,s=0);P=np.array(splev(np.linspace(0,1,40),tck)).T;LIP.append((x,P[22][0],P[22][1],k*tp))
        for m,(yy,zz) in enumerate(P):V_.append((x+.06*math.sin(m*.5+a*31)*k,yy,zz+(.05*math.sin(m*1.15+nf(a+.4)*5)+.022*math.sin(a*190+m*.35))*tp*k))
    m_=40;obj(V_,[(i*m_+j,(i+1)*m_+j,(i+1)*m_+j+1,i*m_+j+1) for i in range(n-1) for j in range(m_-1)],sn2,smooth=1);return LIP
sn2=mat('EDF2FC',.62,.035,.55,2.2,spec=.35);ic=mat('CFE2FA',.12,.02,.2,8,spec=.9);ck=np.random.default_rng(17)
LP=cornice(((1.,31.5),(5,35.),(9.5,37.6),(14,39.),(18.5,39.2),(23,37.8),(28,35.),(33.,31.)),3.5,5)
for i in range(70):   # ice under the lip
    x,y,z,k=LP[int(ck.integers(len(LP)))];L=ck.uniform(.12,.42)*k;lathe((x,y+.12*k,z-L+.05*k),[(.002,0),(.045*k,L*.55),(.075*k,L)],ic,8) if k>.5 else 0
def fir(x,y,s,seed=0):
    tube([(x,y,0),(x,y,.5*s)],.10*s,mat('6E4A30',.9))
    for k in range(5):z=.35*s+.52*s*k;q=(.95-.17*k)*s;lathe((x,y,z),[(q,0),(q*.55,.34*s),(.06,.86*s)],mat(('2F6B52','3A7A5C')[k%2],.9,.12,.5,14),14);lathe((x,y,z+.07*s),[(q*.98,0),(q*.70,.20*s),(q*.40,.42*s),(.04,.82*s)],sn,14,Rz(13*k))
[fir(x,y,s,i) for i,(x,y,s) in enumerate(((-15.5,7,1.5),(-13.6,10,1.9),(14.6,7.5,1.6),(16.8,10.5,2.0),(-3.9,13.5,1.5),(3.9,13.8,1.6),(-19,4,1.7),(19.5,5,1.6)))];[fir(r.uniform(-34,34),r.uniform(22,34),r.uniform(1.4,2.4)) for _ in range(34)]
# houses round the square with snow on their roofs
H_=[(-11.3,8.2,2.1,4.3,'E8826A','2F6FA8','F4F1EA',2,None),(-6.6,8.8,2.1,3.9,'F2C860','B8323E','2F7A5E',5,None),(6.6,8.8,2.1,4.2,'7CC4B8','E8A03A','F4F1EA',4,None),(11.3,8.2,2.1,4.0,'C8A0D8','2F7A5E','F4F1EA',7,None)]
for x,y,w,hh,wl,dr,sh,sd,bk in H_:townhouse(x,y,w,hh,wl,SN,dr,sh,sd,bk);snowcap((x,y-.34,hh+.02),(w+.22,.16,.085),.07);[tube([(x+q,y-.45,hh-.03),(x+q,y-.45,hh-.03-L)],.022,mat('D8ECFA',.05,spec=.9)) for q,L in zip(np.arange(-w,w,.27),r.uniform(.08,.34,40))]
# the clock tower: stone, a clock, and a bell in the arch under it
st=mat('E4D6BE',.85,.12,.30,7);s2=mat('C8B698',.85,.12,.3,7);tx,ty=0,9.6;box((tx,ty,2.1),(1.45,1.45,2.1),st,.03);[box((tx+p*1.40,ty-1.40,.22+.42*i),(.16 if i%2 else .24,.10,.19),s2,.02) for i in range(10) for p in(-1,1)];box((tx,ty,4.28),(1.62,1.62,.11),s2,.03);snowcap((tx,ty-1.50,4.43),(1.58,.14,.07))
[box((tx+p*1.075,ty+q*1.075,5.15),(.255,.255,.80),st,.03) for p in(-1,1) for q in(-1,1)];box((tx,ty+1.3,5.1),(.9,.03,.8),mat('3A4A7A',.9),0);box((tx,ty,6.03),(1.372,1.372,.13),st,.02);a_=np.linspace(0,math.pi,15);obj([(tx+.82*math.cos(q),ty-1.348,5.10+.80*math.sin(q)) for q in a_]+[(tx+(1.0 if math.cos(q)>0 else -1.0),ty-1.348,5.98) for q in a_],[(i,i+1,i+16,i+15) for i in range(14)],st)
box((tx,ty,6.95),(1.38,1.38,.82),st,.03);box((tx,ty,7.84),(1.58,1.58,.10),s2,.03);lathe((tx,ty-1.40,6.95),[(.72,0),(.80,.03),(.80,.09),(.70,.11)],mat('C98A2E',.3,met=.7),56,Rx(90),cap=0);lathe((tx,ty-1.42,6.95),[(.001,.0),(.70,.0)],mat('FFFBEE',.4,emit=.28),56,Rx(90),cap=0)
for i in range(12):a=i*math.pi/6;box((tx+.58*math.sin(a),ty-1.435,6.95+.58*math.cos(a)),(.022 if i%3 else .034,.006,.065),mat('2A2140'),0,Ry(math.degrees(a)))
v=[(tx+p*1.66,ty+q*1.66,7.92) for p,q in((-1,-1),(1,-1),(1,1),(-1,1))]+[(tx,ty,10.2)];obj(v,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],sn);tube([(tx,ty,10.1),(tx,ty,10.9)],.03,mat('C98A2E',.3,met=.7));lathe((tx,ty,10.82),[(.10*math.sin(q),-.10*math.cos(q)) for q in np.linspace(.01,math.pi-.01,12)],mat('F2C14E',.2,met=.8),18,cap=0)
frontdoor(tx,ty-1.46,.44,1.9,'8A3A2A',1);[box((tx,ty-1.7-.24*i,.14-.07*i),(.8+.12*i,.24,.045),s2,.015) for i in range(2)];window(tx,3.15,.26,.36,ty-1.46,None,0,'arch')
# (the bell itself swings, so it is drawn with the people)
# left: a bench and the postbox.  right: the founder's empty plinth and the pond.  a cafe table
bx,by=-7.2,2.6;[box((bx,by-.20+.13*i,.47),(.95,.055,.02),oak,.008) for i in range(4)];[box((bx,by+.30+.03*i,.62+.15*i),(.95,.02,.055),oak,.008) for i in range(3)];[(box((bx+q*.80,by,.24),(.03,.26,.03),ir,.01),box((bx+q*.80,by-.20,.23),(.03,.03,.23),ir,.01),box((bx+q*.80,by+.28,.50),(.03,.03,.50),ir,.01)) for q in(-1,1)];snowcap((bx+.62,by,.525),(.30,.24,.045))
px,py=-4.9,3.0;rd=mat('D8262E',.25,.02,0,coat=.9);lathe((px,py,0),[(.30,0),(.30,.10),(.25,.12),(.25,1.22),(.31,1.25),(.31,1.33),(.27,1.37),(.18,1.47),(.001,1.52)],rd,44);box((px,py-.25,1.05),(.13,.012,.022),mat('1E1220'),.003);box((px,py-.245,.78),(.10,.010,.13),mat('FBF7EC',.6),.004);lathe((px,py,1.36),[(.27,0),(.25,.07),(.14,.17),(.001,.21)],sn,30)
qx,qy=7.0,3.2;box((qx,qy,.16),(.80,.80,.16),s2,.03);box((qx,qy,.72),(.56,.56,.44),st,.03);box((qx,qy,1.20),(.66,.66,.07),s2,.02);box((qx,qy-.565,.76),(.30,.01,.13),mat('C98A2E',.3,met=.7),.006)
cx,cy=9.6,2.2;lathe((cx,cy,0),[(.26,0),(.26,.03),(.035,.05),(.035,.72)],ir,24);lathe((cx,cy,.72),[(.46,0),(.46,.03),(.001,.032)],wt,44);lathe((cx,cy,.752),[(.40,0),(.34,.04),(.001,.05)],sn,40);[chair((cx+q*.85,cy+.1,0),90*q,'E2463E') for q in(-1,1)]
def lampp(x,y):tube([(x,y,0),(x,y,2.5)],.045,ir);lathe((x,y,0),[(.14,0),(.12,.20),(.05,.28)],ir,20);lathe((x,y,2.5),[(.06,0),(.15,.10),(.19,.42),(.17,.44)],mat('FFE9A8',.4,emit=1.6),22);lathe((x,y,2.94),[(.24,0),(.10,.14),(.001,.20)],ir,22);lathe((x,y,2.98),[(.22,0),(.10,.13),(.001,.19)],sn,22)
[lampp(x,y) for x,y in((-3.4,6.6),(3.4,6.6),(-9.4,3.6),(9.2,4.4))]
# the frozen pond
pd=[(3.9+1.9*math.cos(a)*(1+.10*math.sin(a*3)),-.6+1.0*math.sin(a)*(1+.08*math.cos(a*4))) for a in np.linspace(0,2*math.pi,60,endpoint=False)];obj([(x,y,.075) for x,y in pd],[tuple(range(60))],mat('A8D8F0',.06,.02,0,spec=.9,coat=1.));[rb((x+.10*math.cos(i),y,.06),(.16,.10,.07),.06,sn,Rz(i*37)) for i,(x,y) in enumerate(pd[::2])]
# a scarecrow's patch, far left
for j in range(3):rb((-13.2,1.0+.8*j,.05),(1.7,.20,.10),.09,mat('6A4A34',.95,.2,.5,12));[leaves(*ball_pts((-14.6+.47*i,1.0+.8*j,.24),.15,90,i+j),.07,GR,i) for i in range(7)]
fence(-15.4,-11.0,3.4,.85,'D8B080')
# the red car in the square, for somebody to stand on; and, out of the way, the car park afterwards
A0=set(S.objects);car((-.2,2.3,.02),8);CAR=[o for o in S.objects if o not in A0]
X=60.;snowcap((X,8,.0),(16,12,.10),.08);ms=np.random.default_rng(21);[rb((X+ms.uniform(-6.5,6.5)*(1-.0*i),7+ms.uniform(-1.5,3.5),ms.uniform(.2,1.0)),(ms.uniform(1.2,2.4),ms.uniform(1.,1.8),ms.uniform(.7,1.7)),.65,sn,Rz(ms.uniform(0,90))@Rx(ms.uniform(-14,14)),.16) for i in range(26)]
for cx_,cy_,cz_,ya,ro,cl in((X-4.6,4.3,-.35,28,18,'3E86D8'),(X+4.9,4.1,-.25,200,-24,'F2B632'),(X+.3,4.9,-.95,95,8,'3FA06A')):
    A1=set(S.objects);car((0,0,0),0,cl);R_=Matrix.Translation(Vector((cx_,cy_,cz_)))@Matrix.Rotation(math.radians(ya),4,'Z')@Matrix.Rotation(math.radians(ro),4,'X')
    for o in [q for q in S.objects if q not in A1]:o.matrix_world=R_@o.matrix_world
[(tube([(X+a,b_,.8),(X+a+.06,b_-.05,2.6+.2*i)],.016,ir),lathe((X+a+.06,b_-.05,2.6+.2*i),[(.03*math.sin(q),-.03*math.cos(q)) for q in np.linspace(.01,math.pi-.01,8)],mat('E2263C',.3),10,cap=0)) for i,(a,b_) in enumerate(((-2.6,5.2),(2.2,5.0),(3.4,5.8)))]
tube([(X-7.4,3.6,0),(X-7.4,3.6,3.4)],.07,ir);box((X-7.4,3.52,3.0),(.95,.04,.62),mat('2F6FC0',.4,coat=.4),.05)
for s_,z_,h_ in(('P',3.10,.72),('CAR PARK',2.56,.26)):tt=bpy.data.curves.new('t','FONT');tt.body=s_;tt.size=h_;tt.align_x='CENTER';tt.align_y='CENTER';tt.extrude=.008;o=bpy.data.objects.new('t',tt);S.collection.objects.link(o);o.location=(X-7.4,3.46,z_);o.rotation_euler=(math.pi/2,0,0);tt.materials.append(mat('FBF7FF',.5))
[fir(X+x,14,s_,i) for i,(x,s_) in enumerate(((-11,2.2),(-7,1.9),(7.5,2.1),(11,2.4),(1,2.0)))]
CAMS=dict(K=((-.3,-6.0,1.15),(-.1,4.5,2.35),27,8.3,11),Y=((X-1.3,-7.4,2.2),(X-1.3,6,1.95),25,12,11),W=((0,-14.5,2.5),(0,8,3.9),25,20,16),G=((0,-6.4,1.20),(0,6,2.55),26,7.5,11),T=((-.9,-.6,1.2),(.3,9.3,5.5),27,10,11),B=((-6.3,-2.9,1.35),(-6.3,4,1.32),29,5.9,9),Q=((7.9,-2.6,1.45),(7.9,4.2,1.72),29,5.8,9),F=((-13.2,-3.2,1.3),(-13.2,3.4,1.35),29,5.0,9),M=((4,-6,2.2),(15,60,20),33,60,16),C=((0,1.9,5.2),(0,9.6,6.15),38,6.2,9))
o=sys.argv[1];os.makedirs(o,exist_ok=True)
for q in sys.argv[3:]:k,w,h_=q.split(':');[setattr(z_,'hide_render',k!='K') for z_ in CAR];e,g,l,fo,s=CAMS[k];t1=time.time();shoot(e,g,l,f'{o}/{k}.png',int(w),int(h_),int(sys.argv[2]),fo,s);print(k,round(time.time()-t1,1),flush=True)
