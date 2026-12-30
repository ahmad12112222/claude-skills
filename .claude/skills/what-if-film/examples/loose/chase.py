"""First rescue: nobody, one billion yen, the whole street, a dead end, and an umbrella.   chase.py OUT SCALE STEP shots"""
import fight as FT
from fight import *;from hunters import *;import worlds_moods;from legends2 import Kasa,put,raw
import gc,ctypes;TRIM=ctypes.CDLL('libc.so.6').malloc_trim
SH.clear();G=film3.G;from rig import FACES as FACES_
DU=dict(m1=3.9,m2=3.1,m3=1.8,m4=2.5,m5=1.5,m6=1.7,m7=3.2,m8=1.3,m9=1.9,ma=1.4,mb=1.6,mc=1.0,md=3.9,me=3.2,mf=1.3,mg=1.45,mh=.95,mi=1.35,mj=3.0,mk=1.7,ml=3.2,mm=2.7)
SETS={'m1': 'kawa', 'm2': 'densha', 'm3': 'densha', 'm4': 'chika', 'm5': 'parking', 'm6': 'ichi', 'm7': 'kosaten', 'm8': 'roji', 'm9': 'roji', 'ma': 'roji', 'mb': 'roji', 'mc': 'roji', 'md': 'roji', 'me': 'roji', 'mf': 'roji', 'mg': 'roji', 'mh': 'roji', 'mi': 'roji', 'mj': 'yane', 'mk': 'yane', 'ml': 'yane', 'mm': 'kosaten'}
MUTE=dict(kawa=.30,densha=.42,chika=.42,parking=.62,ichi=.72,kosaten=.26,roji=.26,yane=1.)
WET=dict(kawa=(150,.30),kosaten=(110,.22),roji=(70,.16))
PAL.append(('FFC82E','B8741E'))
def talk(k,a,b):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','vo4/%s.mp3'%k,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(x)//160;r=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1));r=np.convolve(r,np.ones(3)/3,'same');r/=np.percentile(r[r>.01],92)
    def g(t):
        i=int((a+t)*100)
        if t<0 or t>b-a or i>=len(r):return None
        e=r[i];return None if e<.10 else 'M' if e<.24 else 'AEOEAAOE'[int(t*10.5)%8]
    return g
OUTFIT=dict(sh=('34304E','16122A'),tr=('5A6A9A','2E3660'))
def sock(fk,sk):   # the foot that lost its shoe: a white sports sock, two red stripes, one toe out of the end
    f=lambda p:U(.03,elp(p/fk,(0,.018,-.045),(.042,.054,.042)),elp(p/fk,(0,-.085,-.056),(.045,.088,.029)),cone(p/fk,(0,.012,-.03),(0,.012,.045),.040,.043))*fk
    P=lambda g,lo,hi,st,c,ln:Part(g,tuple(np.array(lo)*fk),tuple(np.array(hi)*fk),st,['foot'],c,ln);bd=lambda z:(lambda p:np.maximum(f(p)-.0035,np.abs(p[:,2]/fk-z)*fk-.0075))
    return [P(lambda p:np.maximum(f(p),-(p[:,2]/fk+.084)*fk),(-.08,-.20,-.10),(.08,.10,.14),.0050,('F6F3FC','A9A0C8'),1.2)]+[P(bd(z),(-.08,-.08,z-.03),(.08,.10,z+.03),.0045,('E2483E','8E2440'),.6) for z in(.004,.027)]+[P(lambda p:elp(p/fk,(.012,-.176,-.060),(.021,.024,.019))*fk,(-.03,-.22,-.10),(.05,-.13,-.02),.0035,sk,1.0)]
def hero(K,F,G_=((0,*R2),),k=1.02,**o):   # black tee, one shoe
    a=Actor('inky',K,F,G_,stage=1,k=k,**OUTFIT,**o)
    at0=a.at;a.at=lambda t,dt=1/30:[dict(q,vivid=1) for q in at0(t,dt)]
    if 'footl' not in a.b:a.b['footl']=sock(a.b['fk'],a.b['sk'])
    return a
_TX=None
def cab_(x,y,h=0.,turn=0,pitch=0,roll=0,sp=0):   # a proper city taxi: roof light, checks, mirrors, plates, a driver who has seen you
    global _TX
    if _TX is None:
        mx=lambda a,b,k:-smin(-a,-b,k);cb=lambda p,g:mx(mx(bx(p,(0,.30,1.10),(.66+g,1.20+g,.38+g),.20),(p[:,1]+.80)*-.70+(p[:,2]-.95)*.71-g,.10),(p[:,1]-1.38)*.84+(p[:,2]-.95)*.54-g,.10)
        def bd(p,g=0.):
            o=smin(U(.10,bx(p,(0,.05,.56),(.84,2.12,.24),.20),bx(p,(0,-1.25,.72),(.70,.95,.17),.16),bx(p,(0,1.45,.72),(.72,.75,.18),.16)),cb(p,0),.10)
            for w in(-1.30,1.32):o=-smin(-o,np.maximum(np.hypot(p[:,1]-w,p[:,2]-.34)-.42,.55-np.abs(p[:,0])),.02)
            return o-g
        P=lambda f,lo,hi,st,c,ln:Part(f,lo,hi,st,['x'],c,ln);S_=(-.98,-2.35,.2);E_=(.98,2.35,1.6);sg=lambda f:(lambda p:np.minimum(f(p*A(1,1,1)),f(p*A(-1,1,1))))
        def chk(p):   # two rows of squares along the doors
            z=p[:,2];q=.105;r=np.floor((z-.575)/.075);c=np.floor(p[:,1]/q+r);d=np.abs((p[:,1]/q+r)%1-.5)*q-.5*q+.002;on=(c%2==0);return np.maximum(np.maximum(bd(p,.012),np.maximum(np.abs(z-.650)-.075,np.maximum(np.abs(p[:,1]-.02)-.80,.6-np.abs(p[:,0])))),np.where(on,d,.02))
        kk=('2A2440','120E22');ch=('E8E6F6','8C88B4')
        _TX=[(P(chk,(-.98,-.95,.50),(.98,.95,.80),.012,kk,.0),None),(P(lambda p:np.maximum(np.maximum(bd(p,.010),np.abs(p[:,2]-.375)-.045),.5-np.abs(p[:,0])),S_,E_,.018,kk,.6),None),
        (P(lambda p:bx(p,(0,.10,1.515),(.30,.10,.022),.012),(-.36,-.04,1.46),(.36,.24,1.56),.010,kk,.8),None),(P(lambda p:bx(p,(0,.10,1.60),(.255,.075,.075),.028),(-.32,-.02,1.50),(.32,.22,1.72),.009,('FFF7D0','FFD866'),1.1),'sign'),
        (P(lambda p:bx(p,(0,.177,1.60),(.245,.004,.066),.003),(-.27,.16,1.51),(.27,.19,1.69),.006,('FFF7D0','FFD866'),.0),'back'),
        (P(sg(lambda p:np.minimum(elp(p,(.90,-.74,1.0),(.075,.050,.060)),cone(p,(.66,-.70,.95),(.88,-.73,.98),.018,.016))),(-1.02,-.85,.90),(1.02,-.64,1.09),.010,('FFC82E','B8741E'),.9),None),
        (P(sg(lambda p:np.minimum(bx(p,(.852,-.02,.80),(.016,.075,.013),.006),bx(p,(.845,.90,.80),(.016,.075,.013),.006))),(-.90,-.14,.75),(.90,1.02,.85),.007,ch,.5),None),
        (P(lambda p:np.minimum(bx(p,(0,-2.325,.42),(.21,.012,.062),.006),bx(p,(0,2.355,.42),(.21,.012,.062),.006)),(-.26,-2.36,.34),(.26,2.39,.50),.010,('F4FAF0','A9BBB0'),.8),'plate'),
        (P(lambda p:np.maximum(np.maximum(cb(p,.019),np.minimum(np.abs((p[:,1]+.95)*1.0-(p[:,0]*.35+.30)*1.)-.05,np.abs((p[:,1]+.95)-(p[:,0]*.35+.46))-.018)*.0-1.),np.maximum(np.abs(np.abs(p[:,0]*.8+(p[:,2]-1.17)*.9-.06)-.055)-.030,np.maximum(np.abs(p[:,2]-1.17)-.135,p[:,1]+.42))),(-.72,-1.02,.98),(.72,-.35,1.36),.010,('CFE4FF','9CC0F0'),.0),None),
        (P(sg(lambda p:np.maximum(cb(p,.017),np.maximum(np.maximum(np.abs(p[:,1]*.75-(p[:,2]-1.17)*.9-.20)-.045,np.abs(p[:,2]-1.17)-.12),.5-p[:,0]))),(-.72,-.2,1.0),(.72,.7,1.34),.010,('CFE4FF','9CC0F0'),.0),None),
        (P(lambda p:np.maximum(np.hypot((p[:,0]-.27)/.085,(p[:,2]-1.10)/.100)*.085-.085,np.maximum(cb(p,.018),p[:,1]+.45)),(.14,-1.0,.96),(.40,-.45,1.24),.009,('F2C8A8','BE8672'),.9),None),(P(lambda p:np.maximum(np.minimum(np.hypot((p[:,0]-.27)/.110,(p[:,2]-1.195)/.045)*.045-.045,np.minimum(np.hypot((p[:,0]-.27)/.085,(p[:,2]-1.155)/.016)*.016-.016,np.minimum(np.hypot(p[:,0]-.240,(p[:,2]-1.105)*.7)-.011,np.hypot(p[:,0]-.300,(p[:,2]-1.105)*.7)-.011))),np.maximum(cb(p,.023),p[:,1]+.42)),(.12,-1.0,1.04),(.42,-.40,1.27),.008,('2E3A6A','161C40'),.9),None),
        (P(lambda p:np.maximum(np.maximum(np.abs(p[:,0]+.30)-.10,np.abs(p[:,2]-1.075)-.034),np.maximum(cb(p,.021),p[:,1]+.42)),(-.44,-1.0,1.01),(-.16,-.45,1.14),.009,('FF5A4A','D8323A'),.8),None)]
        S=skia.Surface(520,190);c=S.getCanvas();c.clear(skia.Color(0,0,0,0));f=skia.Font(skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()),118);w=f.measureText('TAXI');c.drawString('TAXI',260-w/2,137,f,fillp('1E1838'));_TX.append(S.toarray(colorType=skia.kRGBA_8888_ColorType).copy())
        S=skia.Surface(430,140);c=S.getCanvas();c.clear(skia.Color(0,0,0,0));f=skia.Font(skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()),84);w=f.measureText('19-87');c.drawString('19-87',215-w/2,102,f,fillp('1E5A46'));_TX.append(S.toarray(colorType=skia.kRGBA_8888_ColorType).copy())
    out=auto(x,y,h,turn,pitch,roll,TAXI_,sp);R=(rz(turn)@ry(roll)@rx(pitch)).astype(np.float32);m=np.array([0,0,.8],np.float32);o=np.array([x,y,h+.8],np.float32)
    for p,k in _TX[:-2]:
        fc={'sign':(_TX[-2],(-.255,1.525,1.675,.06)),'back':(_TX[-2][:,::-1].copy(),(-.255,1.525,1.675,9.)),'plate':(_TX[-1],(-.21,.358,.482,0.))}.get(k);d=put(p,np.eye(3),np.zeros(3),1.,face=fc) if fc else put(p,np.eye(3),np.zeros(3),1.)
        out.append(dict(d,v=((d['v']-m)@R.T+o).astype(np.float32),n=(d['n']@R.T).astype(np.float32),lines=[]))
    return out
TAXI_=[i for i,q in enumerate(PAL) if q[0]=='FFC82E'][0]
class Brolly:   # the umbrella, alive.  pos(t) -> dict(x,y,z,turn,lean,pitch,k,sq,op,mo,ex,lid)
    def __init__(s,pos,talk=(),seed=0):s.pos=pos;s.talk=talk;s.v=None;Kasa(0,0,0);s.pz=None
    def __call__(s,t):
        q=D(x=0,y=0,z=0,turn=0,lean=0,pitch=0,k=1.12,sq=1.,op=1.,mo=.25,ex=0.,lid=0.,wag=0.,blow=0.);q.update(s.pos(t));m=q['mo']
        for a,f in s.talk:
            v=f(t-a)
            if v:m=dict(A=1.75,O=1.25,E=.85,M=.18)[v]
        R=rz(q['turn'])@ry(q['lean'])@rx(q['pitch']);o=A(q['x'],q['y'],q['z']);k=q['k'];sq=q['sq'];wx=1/math.sqrt(sq);op=q['op'];ks=Kasa(0,0,0,0,1.,0,q['ex'])
        base=ks.at(t);out=[];n=len(Kasa.b);u=t*7.
        for i,d in enumerate(base):
            P=d['part'];v=d['v'].copy();bt=i>n
            if i in(0,1,2,3,13) and op<1.05:r=op;v[:,:2]*=r;v[:,2]=1.22-(1.22-v[:,2])*(1+(1-op)*1.15)
            if i in(0,1,2,3,13):v[:,2]+=(v[:,0]**2+v[:,1]**2)*.10*math.sin(u*1.3)
            if i in(8,9):v[:,2]=.615+(v[:,2]-.615)*(.35+m);v[:,0]*=1+.10*m
            if i==7:v[:,2]=v[:,2]-q['lid']*.115;v[:,1]-=q['lid']*.02
            if i==10:
                e=np.clip((.60-v[:,2])/.28,0,1.3)+np.clip((-v[:,1]-.19)/.2,0,1)*.4;v[:,0]+=e*(.10*math.sin(u*1.7)+q['wag']);v[:,2]+=e*e*q['blow'];v[:,1]-=e*.05*math.sin(u*2.1)+(m>.9)*e*.05;v[:,2]-=.03*m
            if i==11 or bt:v[:,0]+=.05*math.sin(u)*np.clip(.5-v[:,2],0,.4)*q.get('sway',0)
            v=v*np.array([wx,wx,sq],np.float32);N=d['n'];out.append(dict(d,vivid=1,v=((v*k)@R.T+o).astype(np.float32),n=N@R.T,k=k,lines=[(((l*[wx,wx,sq])*k)@R.T+o,nn@R.T,w) for l,nn,w in d['lines']]))
        return out
def rain(im,n,t,k,al):   # fine streaks, near ones longer
    if n[:2] not in SETS or SETS[n[:2]] not in WET:return im
    r=np.random.default_rng(int(t*30+.5)*7+3);m,al=WET[SETS[n[:2]]]
    def f(c):
        for i in range(m):z=r.uniform(.35,1.)**1.5;x,y=r.uniform(-100,2000),r.uniform(-120,1080);L=150*z+30;c.drawLine(x,y,x-L*.16,y+L,strk('E4EBF6',1.0+1.5*z,al*(.5+z*.6)))
    return over(im,f)
def grade(im,n='m1'):   # every place keeps its own mood
    im=np.clip(im,0,1)**.86;l=im.mean(-1,keepdims=True);k=dict(yane=1.10,parking=1.04).get(SETS.get(n),1.0);im=np.clip(l+(im-l)*k,0,1);b=cv2.GaussianBlur(im.astype(np.float32),(0,0),1.3*max(SC,.5));return np.clip(im+(im-b)*.55,0,1)
def pj(s,p):
    q=s.M@np.array([p[0],p[1],p[2],1.]);return None if q[3]<.25 else (V((q[0]/q[3]+1)*960,(1-q[1]/q[3])*540),q[3])
def hid(s,b,p):   # somebody is standing in front of that light
    if not hasattr(b,'p'):return False
    e=s.e;d=p-e;L=np.linalg.norm(d[:2]);u=d[:2]/(L+1e-6);q=np.array([b.p['x'],b.p['y']])-e[:2];f=q@u
    if f<.3 or f>L-.35:return False
    z=e[2]+d[2]*f/L;top=b.B.at['head'][1][2]+.28 if hasattr(b.B,'at') else 1.6;return abs(q[0]*u[1]-q[1]*u[0])<b.b['sw']*1.15 and z<top
def beams(im,s,L,reach=6.,half=8.,cl=(1.,.90,.62),k=1.):   # light in wet air
    S=skia.Surface(W//2,H//2);c=S.getCanvas();c.clear(skia.ColorBLACK);c.scale(W/3840,H/2160);f=1200
    for p,d in L:
        a=pj(s,p)
        if a is None:continue
        if any(hid(s,b,p) for b in s.acts):continue
        a,z0=a;e=s.e-p;co=float(d@e/np.linalg.norm(e));r0=150/z0*s.l/24
        for r_,al in((3.2,.10),(1.7,.20),(.62,.70)):c.drawCircle(*a,r0*r_*(.35+.95*max(0,co)**2),skia.Paint(Color4f=skia.Color4f(*cl,al*k),AntiAlias=True,BlendMode=skia.BlendMode.kPlus,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,r0*r_*.16)))
        b=pj(s,p+d*reach)
        if b is None or co>.86:continue
        b,z1=b;w=reach*math.tan(math.radians(half))*f*s.l/24/z1;dv=b-a;n=np.array([-dv[1],dv[0]])/(np.linalg.norm(dv)+1e-6)
        for q,al in((1.,.16),(.62,.16)):c.drawPath(poly([a+n*r0*.5,b+n*w*q,b-n*w*q,a-n*r0*.5]),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([skia.Point(*map(float,a)),skia.Point(*map(float,b))],[skia.Color4f(*cl,al*k).toColor(),skia.Color4f(*cl,0).toColor()])))
    q=cv2.resize(S.makeImageSnapshot().toarray()[...,:3][...,::-1].astype(np.float32)/255,(W,H));return im+q*(1.05-im*.5)
def tips(A_):return [a.tip[h] for a in A_ for h,k in getattr(a,'hold',()) if k=='torch' and hasattr(a,'tip') and h in a.tip]
def splash(c,s,p,u,k=1.,n=9,seed=0,T=.34):   # water thrown up by a foot
    if not 0<=u<T:return
    a=pj(s,p)
    if a is None:return
    a,z=a;e=k*420/z*s.l/24;v=u/T;r=np.random.default_rng(seed)
    for i in range(n):
        an=-math.pi*(.06+.88*(i+.5)/n)+r.normal()*.10;sp=e*r.uniform(.6,1.25);x=a+V(math.cos(an)*1.25,math.sin(an))*sp*v+V(0,e*1.05*v*v);x0=a+V(math.cos(an)*1.25,math.sin(an))*sp*max(0,v-.22)+V(0,e*1.05*max(0,v-.22)**2);w=e*.034*(1-v)*r.uniform(.7,1.4)
        c.drawPath(taper([x0,(x0+x)/2,x],[.4,w*.75,w*.45]),fillp('E8F4FF' if i%3 else '9AC8FF',.92))
def feet(c,s,t,A_,k=1.):   # every footfall of the people named
    for j,a in enumerate(A_):
        if not a.walk:continue
        f0=a.walk(t)['ph'];rate=(a.walk(t+.01)['ph']-f0)/.01
        for o,sx in((0.,-1),(.5,1)):
            u=((f0+o)%1)/max(.1,rate);tt=t-u
            if tt<-.2:continue
            tt=max(0,tt)
            q=a.air(dict(P3),tt);r=math.radians(q['turn'] if q['turn'] else a.p['turn']);st=a.walk(tt).get('step',.34);x=q['x']+math.cos(r)*sx*.09+math.sin(r)*st*.8;y=q['y']+math.sin(r)*sx*.09-math.cos(r)*st*.8;splash(c,s,(x,y,.03),u,k,8,int(f0+o)*7+j)
HO=dict(cop=(('r','torch'),),cop2=(('r','baton'),),cabbie=(('r','torch'),),suit=(('r','phone'),),chef=(('r','fish'),),nurse=(('r','torch'),),girl=(('r','phone'),),rider=(('l','torch'),),idol=(('r','mega'),),builder=(('r','torch'),),tourist=(('r','net'),),gran=(('r','pan'),),kit=(('r','broom'),),biglen=(('l','torch'),))
UPS=dict(chef=D(r=(.34,-.18,.60)),suit=D(r=(.30,-.40,.46)),girl=D(r=(.24,-.36,.44)),sumo=D(l=(-.46,-.52,.34),r=(.46,-.52,.34)),tourist=D(r=(.38,-.24,.48)),gran=D(r=(.26,-.10,.44)),idol=D(r=(.20,-.30,.62)),rider=D(l=(-.24,-.42,.30)),biglen=D(l=(-.28,-.46,.36)))
FX=dict(cop='shout',cop2='angry',cabbie='greedy',suit='greedy',chef='laugh',sumo='stern',nurse='angry',girl='shout',rider='shout',idol='laugh',builder='angry',tourist='laugh',gran='angry',kit='shout',nico='laugh',biglen='shout',omari='shout',lulu='laugh',amal='shout',priya='shout',jay='laugh',bex='angry')
def chaser(n,x,y,v,seed,turn=0,run=True,face=None,weave=.22,ph=None,**o):   # runs along its own heading
    h=HO.get(n,());up=dict(UPS.get(n,{}));[up.setdefault(q,(.26 if q=='r' else -.26,-.42,.26)) for q,_ in h];r=math.radians(turn);dx,dy=math.sin(r),-math.cos(r);f=face or FX.get(n,'shout');rate=(2.5+.12*(seed%4))*(1.25 if n=='gran' else 1)*(.86 if n=='sumo' else 1);ph=seed*.37 if ph is None else ph
    def air(p,t):
        w=weave*math.sin(t*3.1+seed*1.3);return dict(p,x=x+dx*v*t+dy*w,y=y+dy*v*t-dx*w,turn=turn+5*math.cos(t*3.1+seed*1.3))
    return Hunter(n,[(0,D(turn=turn,hp=-6,lx=-.30,rx=.30,ly=-.2,ry=-.2,lz=.3,rz=.3))],[(0,f),(.6+.13*(seed%5),['shout','angry','greedy','laugh'][seed%4]),(1.3,f)],((0,'fist','fist') if n not in('sumo',) else (0,'claw','claw'),),seed=30+seed,walk=(lambda t:D(ph=ph+t*rate,step=.46 if n!='gran' else .30,run=1.)) if run else None,air=air,hold=h,up=up,lively=1.4,**o)
LITE=lambda A_,cl='F4E6C4',r=3.2,d=2.2:(lambda t:[(*(p+v*d),r,cl) for p,v in tips(A_)][:9])
fin=lambda im,t,s,k=.34:vig(hot(im,k=.8),k)
@shot
def m1(T):   # nobody looks at him
    W_=[('cop',2.9,8.4,0,1.25),('suit',-1.35,9.4,0,1.5),('nurse',1.5,-1.0,180,1.35),('girl',-2.5,.6,180,1.5),('chef',-3.4,12.,0,1.2),('tourist',3.6,2.6,180,1.2),('idol',.85,11.4,0,1.6),('builder',-.9,15,0,1.25),('sumo',4.2,14,0,1.1),('rider',2.2,17,0,1.5),('gran',-4.3,7.2,0,.9)];B_=[]
    for i,(n,x,y,tn,v) in enumerate(W_):
        dy=-math.cos(math.radians(tn));B_.append(Hunter(n,[(0,D(turn=tn,hp=10 if i%2 else 0))],[(0,'calm' if i%3 else 'tired')],((0,'relax','relax'),),seed=20+i,walk=lambda t,i=i,v=v:D(ph=i*.31+t*v*1.05,step=.40,run=0),air=(lambda p,t,x=x,y=y,dy=dy,v=v:dict(p,x=x,y=y+dy*v*t)),up=D(r=(.20,-.20,.36)),hold=(('r','brl%d'%(i%4)),),wob=.10))
    a=hero([(0,D(turn=4,hp=9,bend=6,hr=4,shr=.02)),(1.7,D(ht=26,hp=-8),1.2),(2.5,D(ht=-22,hp=-4),1.2),(3.2,D(ht=0,hp=12))],[(0,'sad'),(1.7,'worry'),(3.0,'sad')],seed=1,walk=lambda t:D(ph=.1+t*1.15,step=.27,run=0),air=lambda p,t:dict(p,x=.15,y=5.4-.80*t,hz=p['hz']-.05*max(0,math.sin((.1+t*1.15)*6.283)),lean=p['lean']+6*math.sin((.1+t*1.15)*6.283)))
    return LCam('W_kawa',[a]+B_,C((0,(-1.9,-2.9,5.2),(.2,7,3.4),22,-3),(1.4,(-1.1,-2.4,1.9),(.15,5.4,1.75),25,-1),(T,(.05,-.9,.92),(.15,3.0,1.30),29,2)),post=fin,seed=1,hk=.8,rim=.24,blur=1.3,near=9.)
@shot
def m2(T):   # every phone at once
    N=['girl','cabbie','nurse','suit','chef','idol','cop','builder'];X=[-1.75,-1.05,-.42,.24,.98,1.62,-.75,.62];Y=[6.0,6.25,5.9,6.2,6.05,5.85,7.2,7.3];B_=[]
    for i,n in enumerate(N):
        up=1.62+.07*i;B_.append(Hunter(n,[(0,D(turn=X[i]*-8,hp=2,rx=.12,ry=-.18,rz=-.05)),(.10+.05*i,D(rx=.10,ry=-.36,rz=.24,hp=20,sq=.98),2.),(up,D(hp=-6,sq=1.05,ht=[14,-10,8,0,-8,-14,10,-6][i],rz=.30),2.8),(up+.35,D(bend=9,hp=-6),1.6)],[(0,'calm'),(.25+.05*i,'sus'),(.9+.06*i,'shock'),(up,'greedy'),(up+.5,['greedy','laugh','smirk','greedy','laugh','greedy','stern','smirk'][i])],((0,'relax','fist'),),seed=50+i,hold=(('r','phone'),),air=P(X[i],Y[i])))
    def lt(t):
        o=[]
        for a in B_:
            if hasattr(a,'tip') and t>.12:p,_=a.tip['r'];o.append((p[0],p[1]-.05,p[2]+.10,.95,'9AF0FF'))
        return o
    return LCam('W_densha',B_,C((0,(-1.6,3.6,1.42),(-1.2,6.4,1.44),36,3),(1.6,(.10,3.5,1.40),(.10,6.4,1.46),34,0),(T,(.25,3.1,1.18),(.0,6.4,1.50),31,-3)),lights=lt,tk=1.1,key=lambda t:((-.2,4.3,.75),(0,6.2,1.45),52,9,tuple(np.array((.20,.40,.50))*S01((t-.12)/.12))),post=fin,seed=2,hk=.9,rim=.2,blur=2.2,near=5.)
@shot
def m3(T):   # um... hi?
    a=hero([(0,D(turn=0,ht=-34,hp=2,lx=-.24,rx=.24)),(.22,D(ht=30,sq=1.03),2.),(.55,D(ht=0,hp=-2,hr=-5,shr=.05,sq=.97,rx=.30,ry=-.28,rz=.42),2.),(1.0,D(rx=.36,rz=.50,hr=6),2.),(1.2,D(rx=.26,rz=.52,hr=3),2.),(1.4,D(rx=.36,rz=.50,hr=7,sq=.94,shr=.07),2.)],[(0,'worry'),(.5,'shock'),(.85,'smile'),(1.35,'worry')],((0,'relax','relax'),(.5,'relax','open')),talk=[(.10,talk('inky',.16,1.80))],seed=3,air=P(.15,4.))
    B_=[Hunter(n,[(0,D(turn=180,hp=-3))],[(0,'greedy')],((0,'fist','fist'),),seed=60+i,air=P(x,1.35-.1*(i%2))) for i,(n,x) in enumerate((('suit',-1.25),('cop',1.42)))]
    B_+=[Hunter(n,[(0,D(turn=0,hp=-2)),(.55+.05*i,D(sq=1.04,bend=5,ht=(-1)**i*10),2.4),(1.0+.05*i,D(sq=1.,bend=9),1.6)],[(0,'greedy'),(.7,['laugh','greedy','smirk','stern'][i%4])],((0,'fist','fist'),),seed=90+i,air=P(x,y)) for i,(n,x,y) in enumerate((('chef',-1.35,5.9),('nurse',1.35,6.0),('cabbie',-.75,7.0),('girl',.95,7.2),('builder',-1.7,8.0),('idol',1.75,8.2),('sumo',.15,8.9)))]
    return LCam('W_densha',[a]+B_,C((0,(.55,1.0,1.32),(.15,4.,1.36),36,3),(T,(.16,1.75,1.24),(.15,4.,1.38),36,-2)),post=fin,seed=3,hk=.9,rim=.26,blur=2.,near=4.4)
@shot
def m4(T):   # the whole street
    V0=6.4;L=[('cop',-1.0,3.4),('chef',1.25,3.9),('sumo',.15,5.4),('nurse',-2.3,4.6),('suit',2.5,5.0),('girl',-.75,6.6),('tourist',3.3,6.9),('builder',-3.2,6.9),('idol',1.45,7.4),('cabbie',-1.75,8.4),('rider',2.6,9.2),('cop2',.45,9.3),('kit',-3.5,10.2),('omari',-.6,11.2),('lulu',3.4,11.8),('biglen',1.2,12.4)]
    a=hero([(0,D(bend=6,hp=-8)),(1.0,D(ht=24,tw=10),1.6),(1.6,D(ht=0,tw=0),1.6)],[(0,'shock'),(.9,'scared'),(1.5,'scream' if 'scream' in FACES_ else 'shock')],((0,'open','open'),),seed=4,walk=lambda t:D(ph=t*3.1,step=.46,run=1.),air=lambda p,t:dict(p,x=.1+.35*math.sin(t*2.6),y=40-V0*t),lively=1.5)
    B_=[chaser(n,x,38.9+y,V0+.42+.12*math.sin(i*2.1),i) for i,(n,x,y) in enumerate(L)]
    def cam(t):y=40-V0*t;return np.array([.9-1.1*t,y-3.0+.35*math.sin(t*2),.62+.5*S01(t/T)]),np.array([.1,y+2.2,1.42]),25.+1.*t,4-5*t
    def post(im,t,s):im=beams(im,s,tips(B_),k=.8);im=over(im,lambda c:feet(c,s,t,[a]+B_[:5]));return fin(im,t,s)
    return LCam('W_chika',[a]+B_,cam,lights=LITE(B_),key=lambda t:((-1.,40-V0*t+5.0,2.2),(0,40-V0*t-3,.4),26,16,(.30,.32,.34)),post=post,seed=4,hk=1.7,rim=.26,blur=1.2,near=11.)
@shot
def m5(T):   # taxi
    V0=6.6;hit=.62
    def ip(p,t):
        z=0;u=(t-hit)/.52
        if 0<u<1:z=.98*math.sin(math.pi*min(1,u*1.0))**.62
        return dict(p,x=1.0,y=30-V0*t,z=z)
    a=hero([(0,D(bend=8,hp=-6)),(hit-.06,D(bend=-20,lean=16,lx=-.46,ly=.20,lz=.26,rx=.36,ry=-.10,rz=.62,hp=6,ht=-20),2.4),(hit+.50,D(bend=16,lean=0,hp=-6,ht=0),2.4)],[(0,'scared'),(hit-.1,'shock'),(hit+.6,'worry')],((0,'open','open'),),seed=5,walk=lambda t:D(ph=t*3.1,step=.46 if not hit<t<hit+.5 else .30,run=1.),air=ip,lively=1.4)
    B_=[chaser(n,x,30+y,V0+.1,i+3) for i,(n,x,y) in enumerate((('cop',2.4,2.9),('girl',.7,3.7),('chef',1.9,4.8),('sumo',.6,6.2),('nurse',2.7,6.4),('idol',1.5,7.6),('kit',.2,8.6)))]
    cy=30-V0*(hit+.25)
    def cs(t):u=E3_(t/.62);return -5.8+6.6*u
    def props(t):return [cab_(cs(t),cy,0,turn=90-10*S01(t/.6),roll=0,pitch=-3*math.exp(-abs(t-.55)*8),sp=t*900)]
    def post(im,t,s):
        im=beams(im,s,tips(B_),k=.7)
        def f(c):feet(c,s,t,[a]+B_[:3]) if t<.26 else None;[splash(c,s,(cs(t)+.5+1.0*q,cy-.9,.05),t-.18-.05*q,2.4,12,q,.5) for q in range(3)]
        return fin(over(im,f),t,s)
    return LCam('W_parking',[a]+B_,jolt(lambda t:(np.array([-4.3+.5*t,30-V0*t*.93-1.7,.95]),np.array([1.0,30-V0*t-.1+.5*t,1.12]),23.,-3+4*t),[(hit,.10)]),props=props,lights=lambda t:LITE(B_)(t)+[(cs(t)+3.4,cy,.5,2.2,'FFF0C0')],post=post,seed=5,hk=1.4,rim=.24,blur=1.5,near=8.)
@shot
def m6(T):   # grandma
    V0=6.6;gx=lambda t:-1.6+1.25*S01((t-.35)/.8);gy=lambda t:26.6-V0*t-2.9*S01(t/1.0)
    g=Hunter('gran',[(0,D(bend=14,hp=-10,lx=-.12,ly=-.36,lz=.24))],[(0,'angry'),(.35,'shout'),(1.25,'smirk')],((0,'fist','fist'),),seed=6,walk=lambda t:D(ph=t*3.7,step=.30,run=1.),air=lambda p,t:dict(p,x=gx(t),y=gy(t),turn=12*math.cos(t*2.6),lx=-.40,ly=-.14,lz=.26),hold=(('r','pan'),),up=D(r=(.34,-.12,.50)),talk=[(.42,talk('gran',2.56,3.63))],lively=1.6)
    B_=[chaser('cop',-.15,24.4,V0,1),chaser('cabbie',1.5,24.9,V0,2),chaser('suit',.75,26.2,V0,4),chaser('sumo',-.8,28.3,V0,3),chaser('nurse',1.95,27.4,V0,5),chaser('tourist',1.6,29.2,V0,7),chaser('rider',-1.7,29.4,V0,8)]
    B_[0].K=B_[0].K+[(.62,D(lean=24,tw=30,ht=-40),2.6),(1.2,D(lean=4,tw=0,ht=-20),2.)];B_[0].F=[(0,'shout'),(.55,'shock'),(1.2,'sus')]
    def props(t):r=math.radians(g.p['turn']);return [trolley(gx(t)-.44+.3*math.sin(r),gy(t)-.34,g.p['turn'],-t*2400,z=.05*abs(math.sin(t*17)),tilt=-6+5*math.sin(t*17))]
    def post(im,t,s):
        im=beams(im,s,tips(B_),k=.7)
        def f(c):feet(c,s,t,[g]+B_[:3]);[splash(c,s,(gx(t-.03*q)+(-1)**q*.2,gy(t-.03*q)-.7,.03),.05+.03*q,.7,6,int(t*30)+q) for q in range(4)]
        return fin(over(im,f),t,s)
    return LCam('W_ichi',[g]+B_,lambda t:(np.array([1.1-1.3*S01(t/T),26.6-V0*t-5.2,.50]),np.array([-.45+.1*t,26.6-V0*t-1.6,.98]),24+2*t,-5+7*t/T),props=props,lights=LITE(B_),post=post,seed=6,hk=1.7,rim=.26,blur=1.4,near=8.)
@shot
def m7(T):   # from above
    V0=5.2;L=[('cop',-.8,3.2),('chef',.9,3.6),('sumo',0,5.),('nurse',-1.9,4.6),('suit',1.9,5.2),('builder',-2.6,6.6),('cabbie',1.0,7.2),('rider',2.8,7.6),('cop2',-.9,8.4),('kit',.4,9.6)];M_=[('biglen',-1.5,1.),('girl',.4,.2),('tourist',1.9,1.4),('idol',-.4,-1.6),('nico',1.2,-2.4),('omari',-2.2,-2.),('lulu',2.6,-3.)]
    def ip(p,t):u=S01((t-1.75)/.8);y=31.6-V0*min(t,2.05)-V0*.45*max(0,min(t-2.05,.6));return dict(p,x=.1+.3*math.sin(t*2.4)+max(0,t-1.9)*4.6*u,y=max(15.9,y),turn=88*u)
    a=hero([(0,D(bend=8,hp=-6)),(.9,D(ht=30),1.5),(1.5,D(ht=-20,hp=-14),1.5),(1.8,D(ht=10))],[(0,'scared')],((0,'open','open'),),seed=7,walk=lambda t:D(ph=t*3.,step=.44,run=1.),air=ip)
    B_=[chaser(n,x,31.6+y,V0+.2,i) for i,(n,x,y) in enumerate(L)]+[chaser(n,x,3.2+y,V0*.72,i+11,turn=180) for i,(n,x,y) in enumerate(M_)]
    ap=B_
    def lt(t):return [(q.p['x']+1.4*math.sin(math.radians(q.p['turn'])),q.p['y']-1.4*math.cos(math.radians(q.p['turn'])),.9,2.5,'FFDF90' if i%3 else 'FFB870') for i,q in enumerate(ap[:15])]
    def post(im,t,s):return fin(beams(im,s,tips(B_),reach=5,half=11,k=.9),t,s,.4)
    def cam(t):q=ip(dict(P3),t);u=S01(t/T);y=q['y'];return np.array([3.2-4.6*u,y+6.6-3.2*u,10.6-1.6*u]),np.array([.25*q['x']+.2,y+1.0-1.6*u,.4]),23.+2*u,-11+22*u
    return LCam('W_kosaten',[a]+B_,cam,key=lambda t:((-2.6,ip(D(),t)['y']+3,19),(ip(D(),t)['x'],ip(D(),t)['y'],0),6.5,60,(.9,.8,.6)),lights=lt,tk=2.2,post=post,seed=7,hk=1.2,rim=.3)
@shot
def m8(T):   # dead end
    def ip(p,t):u=t/.72;x=8.9+8.3*(min(u,1)**.85 if u<1 else 1)+.55*E3_((t-.72)/.4);return dict(p,x=x,y=16.25-.3*S01(t/.7),turn=90)
    a=hero([(0,D(turn=90,bend=8,hp=-6)),(.70,D(bend=-24,sq=.90,hz=-.20,lx=-.52,ly=-.10,lz=.52,rx=.52,ry=-.1,rz=.56,lay=-.42,ray=-.22,lap=-22,hp=10),3.),(1.0,D(bend=-6,hz=-.04,sq=1.06,hp=-6,lx=-.30,rx=.30,ly=-.25,ry=-.25,lz=.44,rz=.44,lap=0,shr=.05),2.4)],[(0,'scared'),(.66,'shock')],((0,'open','open'),),seed=8,walk=lambda t:D(ph=t*3.1,step=.46,run=1.) if t<.70 else None,air=ip,lively=1.3)
    def post(im,t,s):
        def f(c):
            if t<.7:feet(c,s,t,[a],1.2)
            [splash(c,s,(17.3+.12*q,15.95+(-1)**q*.15,.03),t-.70-.05*q,1.7,11,q) for q in range(6)]
        return fin(over(im,f),t,s)
    return LCam('W_roji',[a],jolt(C((0,(19.75,15.6,.60),(14,16.0,1.1),20,6),(.7,(19.8,15.55,.72),(16.4,15.95,1.14),21,2),(T,(19.7,15.5,.95),(17.5,15.95,1.34),24,-5)),[(.76,.05)]),key=lambda t:((4,16.3,2.6),(18,15.9,1.),16,24,(1.,.76,.50)),post=post,seed=8,hk=1.2,rim=.28,blur=1.8,near=7.)
CR=[('cop',12.4,15.4,'stern'),('sumo',11.8,16.4,'stern'),('chef',11.5,17.0,'smirk'),('nurse',10.2,14.75,'angry'),('cabbie',9.6,15.7,'greedy'),('builder',9.3,17.1,'smirk'),('suit',9.0,14.8,'greedy'),('tourist',8.6,16.3,'laugh'),('girl',10.9,14.6,'smirk'),('rider',8.0,15.4,'stern')]
def gang(t0=None,x0=0.,F=None,N=10,v=1.0,K=None):   # they fill the alley and come on slowly
    o=[]
    for i,(n,x,y,f) in enumerate(CR[:N]):
        h=HO.get(n,());up=dict(UPS.get(n,{}));[up.setdefault(q,(.26 if q=='r' else -.26,-.42,.26)) for q,_ in h]
        o.append(Hunter(n,[(0,D(turn=90,hp=2,bend=3))]+(K(i) if K else []),F(i,f) if F else [(0,f)],((0,'fist','fist') if n!='sumo' else (0,'claw','claw'),),seed=70+i,walk=(lambda t,i=i:D(ph=i*.37+t*v*1.0,step=.30,run=0)) if v else None,air=lambda p,t,x=x,y=y,i=i:dict(p,x=x+x0+v*t*.62+(max(0,-3.4*(1-t/.55)) if t0 and t<.55 else 0),y=y),hold=h,up=up,wob=.5))
    return o
@shot
def m9(T):   # they fill the way out
    a=hero([(0,D(turn=-90,sq=.98,lx=-.28,rx=.28,ly=-.22,ry=-.22,lz=.38,rz=.38,shr=.05)),(.42,D(lx=-.16,rx=.16,ly=-.04,ry=-.04,lz=-.34,rz=-.34),2.),(.9,D(bend=-8,hx=0,hp=-4,sq=1.03),1.6)],[(0,'scared')],((0,'open','open'),),seed=9,air=P(16.6,15.15))
    B_=gang(1,-1.2,v=1.15)
    return LCam('W_roji',[a]+B_,C((0,(18.9,16.65,.80),(11,15.75,1.28),30,-4),(T,(17.9,16.6,.95),(11,15.75,1.30),36,3)),key=lambda t:((3.2,16.0,3.4),(16,15.9,.5),21,30,(1.25,.98,.62)),lights=LITE(B_,r=2.4),post=lambda im,t,s:fin(beams(im,s,tips(B_),k=1.15),t,s,.5),seed=9,hk=.9,rim=.34)
@shot
def ma(T):   # he's mine
    B_=gang(None,-1.8,v=0.,N=8,K=lambda i:[(.12,D(lean=(-1)**i*9,ht=[40,-30,-40,40][i%4],tw=(-1)**i*14),2.2)],F=lambda i,f:[(0,f),(.18+.03*i,'sus')])
    g=Hunter('gran',[(0,D(turn=78,bend=4,hp=-10,lx=-.16,ly=-.34,lz=.24)),(.34,D(sq=1.06,hp=-14),2.6),(.55,D(sq=1.,bend=9,hr=6),2.)],[(0,'angry'),(.16,'stern'),(1.0,'smirk')],((0,'fist','fist'),),seed=16,hold=(('r','pan'),),up=D(r=(.36,-.22,.62)),wob=.6,talk=[(.18,talk('gran',.16,1.12))],air=lambda p,t:dict(p,x=11.4+1.7*E3_(t/.32),y=15.95))
    return LCam('W_roji',[g]+B_,C((0,(16.0,15.3,.42),(12.6,15.95,.98),31,5),(T,(15.2,15.45,.50),(13.0,15.95,1.02),37,-3)),props=lambda t:[trolley(11.4+1.7*E3_(t/.32)+.34,15.42,96,-t*500*(t<.35),tilt=-3)],key=lambda t:((5.4,16.6,3.6),(14.5,15.8,.6),20,24,(1.2,.92,.58)),lights=lambda t:LITE(B_,r=2.2)(t)+[(15.4,15.0,1.3,3.6,'FFC27A')],post=lambda im,t,s:fin(beams(im,s,tips(B_),k=.8),t,s,.45),seed=10,hk=.9,rim=.30,blur=1.6,near=4.6)
Kx,Ky=18.5,15.2
@shot
def mb(T):   # something yellow
    a=hero([(0,D(turn=-90,bend=-6,sq=.96,hz=-.05,lx=-.40,rx=.40,ly=.02,ry=.02,lz=.16,rz=.16,shr=.06,hp=6,ht=-14)),(.5,D(hp=14,sq=.90,hz=-.12,lx=-.20,rx=.20,ly=-.30,ry=-.30,lz=.62,rz=.62,ht=0),2.),(1.05,D(hp=-24,lz=.44,rz=.44,sq=1.),2.)],[(0,'scared'),(.42,face('shock',eh=-1.) if 0 else D(name='scared',eh=-1.)),(1.1,'shock')],((0,'open','open'),),seed=11,air=P(20.0,16.5))
    B_=gang(None,1.2,v=.8,N=5)
    br=Brolly(lambda t:D(x=Kx,y=Ky,z=max(0,16*(1-((t-.75)/.85)**1.7)) if t>.75 else 30,op=.30,turn=t*500,sq=1.18,mo=.2,lid=1.))
    return LCam('W_roji',[a]+B_,C((0,(15.4,15.5,1.0),(20.4,16.05,1.25),25,3),(1.0,(15.8,15.4,.80),(20.3,16.0,1.35),25,0),(T,(15.9,15.4,.62),(19.8,15.9,1.95),23,-4)),props=lambda t:[br(t)],key=lambda t:((8.4,15.9,1.35),(21,15.9,1.75),22,24,(.62,.46,.28)),post=lambda im,t,s:fin(im,t,s,.5),seed=11,hk=.9,rim=.30)
@shot
def mc(T):   # it lands
    a=hero([(0,D(turn=-90,hp=-10,bend=-4,lx=-.24,rx=.24,ly=-.30,ry=-.30,lz=.56,rz=.56)),(.14,D(sq=1.10,bend=-18,hz=.02,lx=-.5,rx=.5,lz=.60,rz=.60,ly=-.1,ry=-.1),3.),(.5,D(sq=.98,bend=-4),2.)],[(0,'shock')],((0,'open','open'),),seed=12,air=lambda p,t:dict(p,x=20.0+.10*E3_((t-.12)/.2),y=16.5,z=.16*max(0,math.sin((t-.12)*9)) if .12<t<.47 else 0))
    h=.12;wob=lambda t:1-.42*math.exp(-(t-h)*6)*math.cos((t-h)*26) if t>h else 1.2
    br=Brolly(lambda t:D(x=Kx,y=Ky,z=max(0,(h-t)*30),op=.30 if t<h else min(1.12,.30+.82*E3_((t-h-.05)/.20)),sq=wob(t),turn=-90 if t>h else 180,lid=1.,mo=.15,wag=.1))
    def post(im,t,s):
        q=pj(s,(Kx,Ky,.5))[0]
        if h<=t<h+.066:return bang(im,q,t-h)
        im=smoke(im,s,ruin((Kx,Ky,.1),h,4,.40,3,.6,.35),t,('E6E4FF','B4ACE6','7E70C0'))
        def f(c):ringw(c,s,(Kx,Ky),t-h-.05,3.6,'EAF4FF',.45);[splash(c,s,(Kx+.32*math.cos(i*1.05),Ky+.32*math.sin(i*1.05),.03),t-h-.03-.012*i,2.6,12,i,.52) for i in range(6)];burst(c,q,t-h-.05,150,18,T=.2)
        return fin(over(im,f),t,s)
    return LCam('W_roji',[a],jolt(C((0,(15.9,16.0,.55),(19.4,15.85,1.25),23,-4),(T,(16.3,16.0,.80),(19.3,15.85,1.08),27,3)),[(h,.24)]),props=lambda t:[br(t)],key=lambda t:((8.4,15.9,1.35),(21,15.9,1.75),22,24,(.62,.46,.28)),post=post,seed=12,hk=1.,rim=.30)
@shot
def md(T):   # nineteen eighty-seven
    a=hero([(0,D(turn=-90,hp=2,lx=-.24,rx=.24,ly=-.22,ry=-.22,lz=.24,rz=.24,hx=0,law=-14,raw=14)),(.45,D(bend=-9,hp=-6,shr=.10,sq=1.03),2.4),(.95,D(bend=-6,hr=-8,ht=9,tw=-8,lz=.30,rz=.16),1.5),(1.75,D(bend=-10,hr=0,ht=0,tw=0,shr=.13,lz=.34,rz=.34),2.2),(2.5,D(bend=-3,hr=8,ht=-9,tw=8,shr=.05,lz=.14,rz=.28),1.6),(3.3,D(bend=5,hr=0,ht=0,hp=6),1.4)],[(0,'shock'),(1.0,'sus' if 'sus' in FACES_ else 'worry'),(1.7,'shock'),(2.7,'worry')],((0,'open','open'),),seed=13,air=P(20.0,16.35))
    def pos(t):
        hop=lambda a:.24*math.sin(math.pi*(t-a)/.22) if a<t<a+.22 else 0;z=hop(.42)+hop(1.05)+hop(1.42)+hop(2.72)+hop(3.3);sq=1+.10*math.sin(t*9)*math.exp(-(t%1.0)*2)+(.14 if z>.05 else -.06*(z==0 and t>.4));return D(x=Kx-.25,y=Ky,z=z,turn=-90+16*math.sin(t*2.6),lean=8*math.sin(t*4.1),pitch=-9+3*math.sin(t*5),sq=sq,lid=1-S01((t-.12)/.10) if t<1.9 else (.45 if 2.0<t<2.5 else 0.),ex=[0,-.9,.9,0][int(t*1.6)%4],mo=.3,wag=.15*math.sin(t*3),op=1.+.10*math.sin(t*8))
    br=Brolly(pos,[(.30,talk('kasa',.16,2.12)),(2.28,talk('kasa',2.72,4.36))])
    return LCam('W_roji',[a],C((0,(16.0,15.75,.92),(18.7,15.55,1.02),31,-3),(.4,(16.3,15.5,.82),(18.7,15.55,1.06),32,3),(2.2,(16.35,15.75,.95),(18.7,15.55,1.05),31,-2),(T,(16.35,15.35,.75),(18.7,15.55,1.08),33,4)),props=lambda t:[br(t)],key=lambda t:((9.4,16.6,2.3),(20,15.7,.9),20,22,(.62,.46,.28)),post=lambda im,t,s:fin(im,t,s,.42),seed=13,hk=1.,rim=.28,blur=1.4,near=3.)
@shot
def me(T):   # you used the good tape
    a=hero([(0,D(turn=-96,hp=-2,lx=-.22,rx=.22,ly=-.05,ry=-.05,lz=.10,rz=.10,shr=.04)),(1.1,D(bend=-6,hr=8),1.4),(1.9,D(bend=2,hr=-6,lz=.12,rz=.12),1.2)],[(0,'shock'),(1.6,'worry'),(2.4,'smile')],((0,'open','open'),),seed=14,air=P(19.55,15.55))
    B_=gang(None,1.6,v=0.,N=8,F=lambda i,f:[(0,'shock'),(1.2,'sus')])
    def pos(t):u=E3_((t-.02)/.28);l=S01((t-1.0)/.35)-.6*S01((t-2.3)/.5);return D(x=18.35+.22*l,y=15.75-.05*l,z=.20*math.sin(math.pi*min(1,t/.28)),turn=-90+(202)*u,lean=5*math.sin(t*3.4),pitch=-9+6*l,sq=1+.05*math.sin(t*7),lid=.0 if t<1.35 else .35,ex=.2,mo=.25,wag=.12*math.sin(t*4),op=1.+.05*math.sin(t*6))
    br=Brolly(pos,[(.25,talk('kasa',4.88,5.92)),(1.35,talk('kasa',6.32,8.24))])
    return LCam('W_roji',[a]+B_,C((0,(20.42,16.80,1.42),(18.3,15.55,.98),24,3),(1.2,(20.38,16.78,1.34),(18.4,15.5,1.0),25,0),(T,(20.3,16.72,1.25),(18.6,15.45,1.04),28,-3)),props=lambda t:[br(t)],key=lambda t:((9.4,16.6,2.6),(20,15.9,.8),20,22,(.62,.46,.28)),lights=lambda t:LITE(B_,r=2.2)(t)+[(20.4,15.0,1.7,2.2,'FFD8A0')],post=lambda im,t,s:fin(beams(im,s,tips(B_),k=.5),t,s,.42),seed=14,hk=.9,rim=.28,blur=1.6,near=3.6)
@shot
def mf(T):   # you can talk?!
    a=hero([(0,D(turn=-90,hp=0,lx=-.24,rx=.24,ly=-.2,ry=-.2,lz=.2,rz=.2)),(.16,D(sq=1.10,hp=-8,lx=-.42,rx=.36,lz=.55,rz=.40,ry=-.50,ly=-.1,bend=-10),3.),(.75,D(bend=10,rz=.36,ry=-.56,hp=-2,sq=1.02),2.6)],[(0,'smile'),(.08,'shock')],((0,'relax','relax'),(.12,'open','point')),talk=[(.08,talk('inky',3.20,4.36))],seed=15,air=lambda p,t:dict(p,x=20.0,y=16.4,z=.10*max(0,math.sin((t-.14)*12)) if .14<t<.40 else 0))
    return LCam('W_roji',[a],C((0,(17.8,15.9,1.25),(20,16.35,1.30),33,-3),(.2,(18.1,15.95,1.22),(20,16.35,1.36),34,2),(T,(18.2,16.1,1.20),(20,16.35,1.36),35,4)),key=lambda t:((9.4,16.6,2.3),(20,15.7,1.1),18,22,(.62,.46,.28)),post=lambda im,t,s:fin(im,t,s),seed=15,hk=1.2,rim=.28,blur=1.5,near=2.6)
@shot
def mg(T):   # BLAAAH
    B_=gang(None,.4,v=0.,N=0,K=lambda i:[(.34,D(bend=-16,sq=1.06,hp=-8),2.6)],F=lambda i,f:[(0,'sus'),(.3,'shock')])
    def pos(t):u=E3_((t-.16)/.26);return D(x=17.6-3.0*u,y=15.75,z=.85*math.sin(math.pi*min(1,max(0,(t-.12)/.42)))+.05*abs(math.sin(t*22)),turn=-90+3*math.sin(t*40),pitch=-10+8*u,lean=7*math.sin(t*9),k=1.12+.42*u,sq=.80 if t<.14 else 1.14,op=.8 if t<.14 else 1.16+.05*math.sin(t*44),mo=.3 if t<.18 else 2.3+.35*math.sin(t*38),wag=.8*math.sin(t*23),blow=.25,lid=0)
    br=Brolly(pos)
    def post(im,t,s):
        q=pj(s,br_c(t))[0]
        def f(c):
            r=np.random.default_rng(int(t*15))
            if t>.24:
                for i in range(46):an=i/46*6.283+r.uniform(-.05,.05);d=V(math.cos(an),math.sin(an)*.8);w=r.uniform(8,34);c.drawPath(taper([q+d*r.uniform(780,980),q+d*2100],[1,w]),fillp('17112A' if i%3 else 'FFE24A'))
        return fin(over(im,f),t,s,.5)
    br_c=lambda t:(pos(t)['x'],15.75,pos(t)['z']+.9)
    return LCam('W_roji',B_,jolt(C((0,(12.4,16.05,1.15),(17.6,15.75,1.0),22,3),(.35,(12.0,16.0,1.35),(15.5,15.75,1.25),22,-3),(T,(12.15,15.95,1.30),(14.6,15.75,1.45),23,4)),[(.30,.10),(.6,.05),(.9,.05)]),props=lambda t:[br(t)],key=lambda t:((10.4,15.2,.5),(16,15.8,1.6),32,18,(1.1,.86,.6)),post=post,seed=16,hk=1.6,rim=.30,blur=1.6,near=6.)
@shot
def mh(T):   # they scream back
    B_=gang(None,.4,v=0.,N=9,K=lambda i:[(.02+.02*i,D(bend=-20,sq=1.12,hp=-10,tw=(-1)**i*12,shr=.06,lx=-.5,lz=.6,ly=-.1),3.2)],F=lambda i,f:[(0,'shock'),(.5,'scared' if i%2 else 'shock')])
    for i,q in enumerate(B_):q0=q.air;q.up={k:(v[0]*1.6,-.12,.74) for k,v in q.up.items()};q.wob=2.4;q.air=(lambda q0,i:(lambda p,t:(lambda z:dict(z,z=.34*max(0,math.sin((t-.03*i)*8.5)) if t<.40+.03*i else 0,x=z['x']-1.1*E3_((t-.25)/.7)))(q0(p,t))))(q0,i);q.B0=1
    return LCam('W_roji',B_,jolt(C((0,(15.4,15.8,1.0),(11,15.8,1.25),29,-5),(T,(14.7,16.0,1.15),(10.4,15.8,1.25),31,5)),[(.05,.12),(.4,.06)]),key=lambda t:((15.6,15.4,.6),(10,15.9,1.6),34,16,(.55,.46,.28)),lights=LITE(B_,r=2.2),post=lambda im,t,s:fin(beams(im,s,tips(B_),k=.7),t,s,.45),seed=17,hk=1.6,rim=.26)
def hang(px,py,pz,sw=1.,seed=0,K=None,F=None,turn=0,**o):   # Inky dangling from the umbrella's leg by one hand
    a=hero(K or [(0,D(turn=turn,lx=-.55,ly=-.1,lz=.55,rx=.34,ry=-.12,rz=.90,lax=-.16,rax=.10,lay=.25,ray=-.25,laz=.05,raz=.16,lap=-30,rap=-40,lean=-14,hr=10))],F or [(0,'shock')],((0,'open','fist'),),seed=seed,air=lambda p,t:dict(p,x=px(t),y=py(t),z=pz(t),lay=.05+.40*math.sin(t*13),ray=.05-.40*math.sin(t*13),lx=-.56+.12*math.sin(t*15),lz=.50+.2*math.cos(t*15),lean=p['lean']+14*sw*math.sin(t*5.2),bend=p['bend']+8*math.sin(t*6.1)),lively=2.,wind=o.pop('wind',(0,0,-.6)),**o);return a
def over_hand(a,f):   # the umbrella sits wherever that hand is
    def pos(t):q=f(t);h=a.B.at['hands']['r'][0];k=q.get('k',1.12);R=rz(q.get('turn',0))@ry(q.get('lean',0))@rx(q.get('pitch',0));p=np.asarray(h)-R@np.array([0,0,.22*k]);return dict(q,x=p[0],y=p[1],z=p[2])
    return pos
from flyphys import Fly,cr
def ride(fl,turn=0,wag=1.2,k=1.12,mo=.9,**o):   # the umbrella on the end of that arm
    def pos(t):
        ln,pt,g=fl.umb(t,turn);op,sq=fl.flap(t);R=rz(turn)@ry(ln)@rx(pt);p=g-R@np.array([0,0,.22*k]);v=fl.st(t)[4];return dict(D(mo=mo(t) if callable(mo) else mo,wag=wag*.4*math.sin(t*12)-.05*v[0],blow=float(np.clip(-.035*v[2],-.5,.6)),lid=0.),x=p[0],y=p[1],z=p[2],turn=turn,lean=ln,pitch=pt,k=k,sq=sq,op=op,**{q:(z(t) if callable(z) else z) for q,z in o.items()})
    return pos
def dangle(turn,F,seed,K=None,**o):return hero(K or [(0,D(turn=turn,rx=.20,ry=-.04,rz=.93,lx=-.5,lz=.4,hr=6))],F,((0,'open','fist'),),seed=seed,lively=1.6,wind=o.pop('wind',(0,0,-.3)),**o)
def streaks(im,s,f,t,n=26,seed=0,al=.5):   # air rushing past, drawn along the real direction of travel
    g=f.st(t)[0];v=f.st(t)[4];sp=np.linalg.norm(v)
    if sp<5:return im
    a=pj(s,g);b=pj(s,g+v/sp*.5)
    if a is None or b is None:return im
    d=b[0]-a[0];L=np.linalg.norm(d)
    if L<4:return im
    d/=L;r=np.random.default_rng(seed+int(t*30)//2)
    def q(c):
        for i in range(n):
            x,y=r.uniform(0,1920),r.uniform(0,1080);l=r.uniform(60,260)*min(1.6,sp/14);w=r.uniform(1.2,3.6);p=V(x,y)
            if np.linalg.norm(p-a[0])<210:continue
            c.drawPath(taper([p,p-d*l*.5,p-d*l],[.3,w,.3]),fillp('EAF3FF',al*r.uniform(.4,1)))
    return over(im,q)
@shot
def mi(T):   # hold on
    t0=.62;X0=(19.9,15.8)
    a=hero([(0,D(turn=-80,hp=-4,lx=-.26,rx=.26,ly=-.24,ry=-.24,lz=.40,rz=.40)),(.18,D(rx=.30,ry=-.10,rz=.88,lean=-8,sq=1.05),3.2),(t0-.16,D(hz=-.20,sq=.86,hp=8),2.6),(t0,D(hz=0,sq=1.20,rx=.20,ry=-.04,rz=.95,hp=-10),4.)],[(0,'shock'),(.4,'worry'),(t0,'shock')],((0,'open','open'),(.2,'open','fist')),seed=18,air=P(*X0),lively=1.3)
    fl=Fly(a,cr([(t0,0,0,0),(t0+.16,.0,0,1.0),(t0+.42,-1.1,.35,7.0),(t0+.72,.5,-.3,15.5),(t0+1.05,-.8,.3,27),(t0+1.3,-.3,0,36)]),[t0+.02,t0+.48,t0+.88],t0=t0,T=T,kick=4.,f=2.6,z=.62,yaw=lambda t:-80+70*S01((t-t0)/.9))
    f0=lambda t:D(turn=-70,lean=6*math.sin(t*9),pitch=-4,sq=1.05-.24*S01((t-t0+.24)/.16),op=1.12-.55*S01((t-t0+.24)/.16),mo=.4,wag=.2,lid=0);ov=over_hand(a,f0);rd=ride(fl,-70,mo=1.1)
    def pos(t):
        if t<.20:u=t/.20;q=ov(t);return dict(q,x=16.8+(q['x']-16.8)*u,y=15.7+(q['y']-15.7)*u,z=q['z']*u+.9*math.sin(math.pi*u))
        return ov(t) if t<t0 or fl.S is None else rd(t)
    br=Brolly(pos,[(-.10,talk('kasa',12.12,12.85))]);gz=lambda t:fl.st(t-.05)[0][2]-1.6 if fl.S is not None and t>t0+.05 else 0.
    def cam(t):return np.array([16.3-.25*t,16.3,.62]),np.array([19.9,15.85,1.45+max(0,gz(t))*.97]),21.+2*S01((t-t0)/.5),-4+5*t
    def post(im,t,s):
        im=smoke(im,s,ruin((19.8,15.8,.1),t0,6,.6,5,.7,.5),t,('E6E4FF','B4ACE6','7E70C0'))
        def g(c):ringw(c,s,(19.8,15.8),t-t0,3.4,'EAF4FF',.4);[splash(c,s,(19.8+.3*math.cos(i),15.8+.3*math.sin(i),.03),t-t0-.01*i,2.4,11,i,.5) for i in range(6)]
        return fin(over(im,g),t,s)
    return LCam('W_roji',[a],jolt(cam,[(t0,.12)]),props=lambda t:[br(t)],key=lambda t:((9.4,16.6,2.3),(20,15.7,1.4),24,22,(.62,.46,.28)),post=post,seed=18,hk=1.2,rim=.30)
def wash(o,t,hit=9.,n=6,seed=0,dx=1.15):   # a line of washing, flapping
    out=[];C_L=['F6F2FF','FF8AB0','8AD0F0','FFD86A','A8E8B0','F6F2FF']
    return out
@shot
def mj(T):   # it can fly: up past the roofs, hangs for a moment, drops, catches
    a=dangle(20,[(0,'shock'),(.80,'worry'),(1.12,'shock'),(1.95,'scared'),(2.5,'shock')],19,talk=[(1.10,talk('inky',5.60,7.05))])
    fl=Fly(a,cr([(-.8,18.5,15,6),(-.15,18.4,16.5,16),(.16,18.2,18,24.5),(.52,17.0,20,35.0),(.95,15.6,21.5,38.2),(1.22,15.0,22.2,37.4),(1.52,14.4,23,33.8),(1.80,13.4,24,34.6),(2.25,10.6,25.5,38.4),(2.75,13.0,27,37.0),(3.2,16.6,28,40.6)]),[.10,1.62,2.02,2.72],T=T,kick=6.,yaw=lambda t:20+26*math.sin(t*2.2)-50*S01((t-1.9)/.6)+60*S01((t-2.5)/.6));br=Brolly(ride(fl,20,mo=lambda t:.5 if .8<t<1.25 else 1.3))
    def cam(t):
        lg=.012+.055*S01((t-.35)/.5);q=(fl.st(max(-.7,t-lg*.5))[0]+fl.st(max(-.7,t-lg*1.7))[0])/2;e=np.array([14.6-1.1*t,10.6+2.6*t,30.6+2.0*S01(t/1.)]);return e,np.array([q[0]*.8+2.9,q[1],q[2]-1.05]),28.+5*S01(t/.8),5*math.sin(t*2.)
    return LCam('W_yane',[a],cam,props=lambda t:[br(t)],post=lambda im,t,s:vig(hot(streaks(im,s,fl,t,18,19,.42),k=.55),.25),seed=19,hk=1.1,rim=.40)
@shot
def mk(T):   # through somebody's advert
    hit=.62;py=lambda t:62-19*t;px=lambda t:-2+.9*math.sin(t*5);pz=lambda t:31+.8*math.sin(t*6);sy=py(hit)
    a=dangle(0,[(0,'shock'),(.35,D(name='scared',eh=-1.)),(1.0,'shock')],20,talk=[(-.55,talk('inky',5.60,7.52))],wind=(0,.9,0))
    fl=Fly(a,cr([(-.8,1.5,77,34.6),(-.3,-.2,67.7,35.2),(.0,-2.4,62,33.6),(.30,-3.0,56.3,32.2),(hit+.05,-1.7,sy,32.8),(.95,-1.2,44,31.6),(1.35,-2.6,36.3,33.2),(1.75,-1.4,28.7,32.4)]),[-.2,.34,1.02,1.45],T=T,kick=5.,yaw=lambda t:16*math.sin(t*4.4)+(0 if t<hit else 300*(1-math.exp(-(t-hit)*2.2))*0));br=Brolly(ride(fl,0,mo=1.5,lid=lambda t:0 if t<.4 or t>1. else .8))
    sh=[Shards((960,560),70,2300,(26,150),q,hit,900,1.6,('FFF6DC','FF4A7A','FFD23E','F6F2FF','2AC0D8'),(260,170)) for q in(3,4)]
    def cam(t):g=(fl.st(t-.06)[0]+fl.st(t-.18)[0])/2;return np.array([1.6-2.2*t,py(t)-5.6,29.9+.5*t]),np.array([g[0]*.75+.35,py(t)+1.,g[2]-.95]),23.,-7+9*t
    def poster(t,s):   # the paper wall, seen from the back until they come through
        P_=[]
        for x,z in((-11,24),(8,24),(8,36.6),(-11,36.6)):
            q=pj(s,(x,sy,z))
            if q is None:return None
            P_.append(q[0])
        return P_
    def pre(im,t,s):return im
    def post(im,t,s):
        def f(c):
            if hit-.40<t<hit:
                q=poster(t,s)
                if q:
                    pass
            [z(c,t) for z in sh]
            if 0<=t-hit<.2:burst(c,(960,520),t-hit,240,20,T=.2)
        return vig(hot(over(im,f),k=.7),.25)
    def props(t):
        o=[br(t)]
        if .43<t<hit:o.append([sheet_(sy)])
        elif t>=hit:o.append([torn_(sy)])
        return o
    return LCam('W_yane',[a],jolt(cam,[(hit,.20)]),props=props,post=post,seed=20,hk=1.6,rim=.32)
_SH={}
def _wall(hole):
    import worlds_chase as WC;n,m=60,40;x=np.linspace(-7.5,7.5,n);z=np.linspace(26.2,36.8,m);X,Z=np.meshgrid(x,z);v=np.stack([X,np.zeros_like(X),Z],-1).reshape(-1,3).astype(np.float32);i,j=np.meshgrid(np.arange(m-1),np.arange(n-1),indexing='ij');i,j=i.ravel(),j.ravel();f=np.r_[np.c_[i*n+j,i*n+j+1,(i+1)*n+j+1],np.c_[i*n+j,(i+1)*n+j+1,(i+1)*n+j]]
    if hole:c=v[f].mean(1);a=np.arctan2(c[:,2]-32.2,c[:,0]+.5);r=np.hypot((c[:,0]+.5)*.9,c[:,2]-32.2);f=f[r>1.9+.55*np.sin(a*7)+.35*np.sin(a*13+1)]
    f=np.r_[f,f[:,::-1]+len(v)];v2=v+np.array([0,.05,0],np.float32);nn=np.r_[np.tile([0,-1,0],(len(v),1)),np.tile([0,1,0],(len(v),1))].astype(np.float32);p=raw(np.r_[v,v2],nn,f,['x'],('FFF6DC','C8A8C8'),1.2);p.face='p';S=skia.Surface(3750,2650);c=S.getCanvas();c.scale(2.5,2.5);c.clear(skia.Color4f(1,.96,.86,1));cx,cy=750,470
    [c.drawPath(poly([(cx,cy),(cx+1500*math.cos(a),cy+1500*math.sin(a)),(cx+1500*math.cos(a+.13),cy+1500*math.sin(a+.13))]),fillp('FFD23E')) for a in np.linspace(0,6.283,24,endpoint=False)];c.drawCircle(cx,cy,290,fillp('FF4A7A'));c.drawCircle(cx,cy,290,strk('17112A',16));WC.words(c,'元気モリモリ',750,120,130,'FFFFFF',ol='17112A');WC.words(c,'まんぷくラーメン',750,930,150,'E8203A',ol='FFFFFF');c.drawPath(poly([(530,440),(970,440),(880,640),(620,640)]),fillp('F6F2FF'));c.drawPath(poly([(530,440),(970,440),(880,640),(620,640)]),strk('17112A',14));[c.drawPath(spline([(600+i*70,430),(585+i*70,360),(615+i*70,300),(600+i*70,240)],False),strk('FFFFFF',18)) for i in range(5)]
    return p,(grab(S),(-7.5,26.2,36.8,.02))
def sheet_(y,h=0):
    if h not in _SH:_SH[h]=_wall(h)
    p,im=_SH[h];return put(p,np.eye(3,dtype=np.float32),A(-1.5,y,0),1.,face=im)
torn_=lambda y:sheet_(y,1)
@shot
def ml(T):   # it can't steer: right across the moon
    e=np.array([4.,-16.,7.]);d=np.array([-.10,1,.44]);d/=np.linalg.norm(d);kk=1.6;c0=e+d*36;ux=np.array([1,.1,0.]);uz=np.array([0,-.4,.92]);M_=lambda t,x,z:(t,*(c0+ux*x*.82+uz*(z*.82-.3)))
    K=[M_(-.8,17,-1.),M_(-.42,12.5,2.6),M_(-.08,8.4,1.4),M_(.32,5.6,3.4),M_(.72,3.2,1.4)];r=2.15   # a wobble, a full loop, a drop, a rescue
    K+=[M_(.72+.92*(i/8),2.0-1.6*i/8-r*math.sin(i/8*6.283)*-1*-1,3.6-r+(-r*math.cos(i/8*6.283))+1.9) for i in range(1,9)];K+=[M_(1.92,-1.4,-1.1),M_(2.20,-3.4,-1.7),M_(2.62,-5.6,2.4),M_(3.0,-8.6,3.6),M_(3.5,-13.5,1.6)]
    a=dangle(20,[(0,'shock'),(1.7,'scared'),(2.3,'shock')],21,k=kk,wind=(.3,0,0));fl=Fly(a,cr(K),[-.2,.36,.74,2.16,2.60],T=T,f=2.3,z=.7,kick=5.,k=kk,yaw=lambda t:35+40*math.sin(t*2.7));br=Brolly(ride(fl,20,k=1.75,mo=1.5))
    def post(im,t,s):   # a wobbly trail of where they have been
        def f(c):
            P_=[pj(s,fl.st(t-q)[0])[0] for q in np.linspace(.16,1.25,42)]
            for i in range(0,len(P_)-1,2):c.drawPath(taper([P_[i],P_[i+1]],[5*(1-i/42),5*(1-i/42)]),fillp('FFFFFF',.8*(1-i/42)))
        return vig(over(hot(im,k=.45),f),.32)
    def cam(t):u=S01(t/T);x=pj_x(fl,t,c0,ux);return e+ux*(.3-1.6*u),e+d*50+ux*(.3+.22*x-1.6*u)+uz*(.6+.5*math.sin(t*1.3)),50+5*u,-2+4*u
    return LCam('W_yane',[a],cam,props=lambda t:[br(t)],post=post,seed=21,hk=.45,rim=.42)
def pj_x(fl,t,c0,ux):return float((fl.st(t-.22)[0]-c0)@ux)
@shot
def mm(T):   # found you
    UM=dict(cop=D(r=(.24,-.40,.36)),sumo=D(l=(-.13,-.27,.79)),nurse=D(r=(.20,-.42,.44)),chef=D(r=(.24,-.36,.04)),cabbie=D(r=(.22,-.38,.46)),girl=D(r=(.14,-.34,.50)),builder=D(r=(.24,-.42,.30)),tourist=D(r=(.26,-.22,.36)),idol=D(r=(.16,-.30,.56)),rider=D(l=(-.20,-.42,.40)))
    g=Hunter('gran',[(0,D(turn=6,hp=-30,ht=-16,lx=-.18,ly=-.30,lz=.18)),(.45,D(ht=14),1.1),(.95,D(ht=0,hp=-22,lx=-.07,ly=-.30,lz=.68),2.2),(1.35,D(hp=-4,sq=1.04),2.4),(1.85,D(bend=6,hr=7,lx=-.18,lz=.22),2.)],[(0,'sus'),(.6,'stern'),(1.3,'sus'),(1.75,'smirk')],((0,'fist','fist'),),seed=22,hold=(('r','pan'),),up=D(r=(.34,-.12,.34)),wob=.5,talk=[(.62,talk('gran',4.75,6.27))],air=P(-.1,10.5),lively=1.2)
    X=[('cop',-1.35,12.0),('sumo',1.55,12.6),('nurse',-2.35,13.0),('chef',2.7,11.9),('cabbie',.75,13.6),('girl',-.75,13.8),('builder',-3.2,12.0),('tourist',-1.7,15),('idol',2.1,14.6),('rider',.1,15.6)];B_=[]
    for i,(n,x,y) in enumerate(X):B_.append(Hunter(n,[(0,D(turn=-x*6,hp=-26,ht=-14)),(.5,D(ht=14),1.2),(1.1+.05*i,D(ht=(-1)**i*10,hp=-20),1.2)],[(0,'shock'),(1.0+.08*i,['shock','sus','scared'][i%3])],((0,'fist','fist'),),seed=80+i,hold=HO.get(n,()),up=D(**{k:tuple(v) for k,v in UM.get(n,{}).items()}),wob=.9,air=P(x,y)))
    return LCam('W_kosaten',[g]+B_,C((0,(-.9,6.2,.55),(0,11.2,2.35),22,-3),(1.1,(-.35,7.0,.66),(-.05,10.9,1.55),26,0),(T,(-.12,8.1,.80),(-.08,10.5,1.10),33,2)),props=lambda t:[trolley(-.62,10.05,24,0,tilt=0)],lights=LITE(B_,r=2.2),post=lambda im,t,s:fin(beams(im,s,tips(B_),k=.8),t,s),seed=22,hk=.7,rim=.26,blur=1.8,near=4.6)
def quiet(a,t):   # move the springs on without drawing
    if a.ink or a.t is None:a.at(t);return
    while a.t<t-1e-6:a._go(1/30)
ORDER='m1 m2 m3 m4 m5 m6 m7 m8 m9 ma mb mc md me mf mg mh mi mj mk ml mm'.split()
if __name__=='__main__':
    G.c.gc_mode='auto'
    for n in sys.argv[4:]:
        t0=time.time();T=DU[n]
        try:
            G.mute=MUTE[SETS[n]];f=SH[n](T);N=round(T*FPS);m=0
            for i in range(N):
                if (STEP>1 and i%STEP) or os.path.exists(f'{OUT}/{n}_{i:03d}.jpg'):
                    for a in f.acts:quiet(a,i/FPS)
                    continue
                im=grade(rain(f.frame(i/FPS),n,i/FPS,1,1),n);(gc.collect(),TRIM(0)) if m%12==0 else None;cv2.imwrite(f'{OUT}/{n}_{i:03d}.jpg',(im[...,::-1]*255).clip(0,255).astype(np.uint8),[1,97]);m+=1
            print(n,m,round((time.time()-t0)/max(1,m),2),flush=True)
        except Exception as e:
            import traceback;print(n,'ERR',traceback.format_exc()[-700:],flush=True)
            if STEP==1:raise
