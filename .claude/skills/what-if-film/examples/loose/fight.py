"""The last fight, downtown at night.  fight.py OUT SCALE STEP shots"""
from cam3 import *;from city3 import *;import subprocess
from film3 import cracks3
SH.clear();DU=dict(c1=2.3,c2=1.1,c3=1.7,c4=1.3,c5=1.25,c6=2.1,c7=1.35,c8=1.5,c9=.8,ca=1.5,cb=1.3,cc=.95,cd=1.45,ce=1.75,cf=1.05,cg=1.25,ch=1.5,ci=1.25,cj=5.3,ck=1.2,cl=1.0,cm=1.5,cn=1.9,co=2.4,cp=3.4)
KG=7.4;IN=dict(sh=('2C2842','120E20'),tr=('4A4E66','282A44'));R2=('relax','relax');FF=('fist','fist');E3_=lambda u:1-(1-min(1,max(0,u)))**3;P=lambda x,y,z=0.:(lambda p,t:dict(p,x=x,y=y,z=z))
S01=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)));C=lambda *K:path(K)
def talk(k,a,b):
    f='vo3/%s.mp3'%k;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(x)//160;r=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1));r=np.convolve(r,np.ones(3)/3,'same');r/=np.percentile(r[r>.01],92)
    def g(t):
        i=int((a+t)*100)
        if t<0 or t>b-a or i>=len(r):return None
        e=r[i];return None if e<.10 else 'M' if e<.24 else 'AEOEAAOE'[int(t*10.5)%8]
    return g
def inky(K,F,G_=((0,*FF),),stage=4,k=1.14,**o):return Actor('inky',K,F,G_,stage=stage,k=k,**IN,**o)
def gol(K,F=((0,'calm'),),**o):return Actor('goliath',K,F,((0,*FF),),k=KG,sp=o.pop('sp',.85),lively=1.4,**o)
def vig(im,k=.35):yy,xx=np.mgrid[:H,:W]/SC;d=np.hypot((xx-960)/1150,(yy-540)/760);return im*(1-.45*k*np.clip(d-.35,0,1))[...,None]
def hot(im,a=None,k=1.):   # furnace, eyes, fires and windows spill light
    w=np.clip((im[...,0]-im[...,2]-.45)*5,0,1)*(im[...,0]>.90);w=w[...,None];o=im+w*np.array([.10,.04,0.])*k
    sm=cv2.resize((w*np.array([1.,.52,.18])).astype(np.float32),(W//4,H//4),interpolation=cv2.INTER_AREA)
    for r,a_ in((4,.22),(18,.20)):o=o+cv2.resize(cv2.GaussianBlur(sm,(0,0),r*SC),(W,H))*a_*k
    return o
def grade(im):   # bright, clean and full of colour
    im=np.clip(im,0,1)**.80;l=im.mean(-1,keepdims=True);im=np.clip(l+(im-l)*1.20,0,1)
    b=cv2.GaussianBlur(im.astype(np.float32),(0,0),1.3*max(SC,.5));return np.clip(im+(im-b)*.55,0,1)
def aura(im,s,k,cl=(.72,.55,1.),core=(1.,.95,1.)):   # white-hot edge and a glow round him
    if k<=0 or not hasattr(s,'a'):return im
    a=cv2.resize(s.a[...,0],(W//2,H//2),interpolation=cv2.INTER_AREA);o=im
    for r,q in((5,.9),(18,.75),(52,.6)):
        g=cv2.resize(cv2.GaussianBlur(a,(0,0),r*SC),(W,H))[...,None];o=o+g*(1-s.a)*q*k*np.array(cl)
    e=np.clip(s.a[...,0]-cv2.GaussianBlur(s.a[...,0],(0,0),5*SC),0,1)[...,None]*2.2*k;return o*(1-np.clip(e,0,1))+np.array(core)*np.clip(e,0,1)
def bang(im,q,u,n=36):   # two frames, black and white
    l=im.mean(-1);k=(l>.34).astype(np.float32);k=k if u<.9/30 else 1-k;cl='000000' if u<.9/30 else 'FFFFFF'
    def f(c):
        for i in range(n):an=i/n*6.283+.07*(i%3);d_=V(math.cos(an),math.sin(an));c.drawPath(taper([q+d_*(180+80*(i%4)),q+d_*2100],[5,50 if i%2 else 22]),fillp(cl))
    return over(np.repeat(k[...,None],3,-1),f)
def burst(c,q,u,r=300,n=22,cl='FFFFFF',T=.26):
    if 0<=u<T:
        k=E3_(u/T)
        for i in range(n):an=i/n*6.283+.1*(i%3);d_=V(math.cos(an),math.sin(an));c.drawPath(taper([q+d_*r*(.6+1.3*k),q+d_*r*(1.1+2.2*k+.4*(i%3))],[2,15*(1-k)+1]),fillp(cl))
def ringw(c,s,o,u,R=30,cl='FFFFFF',T=.6,z=.1):   # a flat ring racing over the ground
    if not 0<=u<T:return
    k=E3_(u/T);r=R*k+.2;w=max(.02,R*.05*(1-k));Q=[]
    for sg in(1,-1):
        L=[]
        for a in np.linspace(0,6.283,70):
            p=s.M@np.array([o[0]+(r+sg*w)*math.cos(a),o[1]+(r+sg*w)*math.sin(a),z,1.])
            if p[3]<.3:p=None
            L.append(None if p is None else ((p[0]/p[3]+1)*960,(1-p[1]/p[3])*540))
        Q.append(L)
    for i in range(69):
        q=[Q[0][i],Q[0][i+1],Q[1][i+1],Q[1][i]]
        if all(v is not None for v in q):c.drawPath(poly(q),fillp(cl,.85*(1-k*.7)))
def sparks(c,t,n=70,seed=4,up=160):   # embers everywhere
    r=np.random.default_rng(seed)
    for i in range(n):
        x=(r.uniform(-100,2020)+60*math.sin(t*2+i)+t*r.uniform(-120,120))%2020-50;y=(r.uniform(0,1100)-t*up*r.uniform(.5,1.8))%1120-20;z=r.uniform(1.6,5.4);c.drawPath(ell(x,y,z,z*1.5),fillp(['FFB04A','FF7A2E','FFE08A'][i%3]))
SM=('E6CCF2','BC9EDC','8468BC')   # smoke at night
def smoke(im,s,L,t,cols=SM):   # L: (world point, size in metres, vx, vy metres, born, life)
    P_=[]
    for p,r,vx,vy,b,l in L:
        w=s.M@np.array([*p,1.])
        if w[3]<.6:continue
        k=1200/w[3];P_.append(((w[0]/w[3]+1)*960,(1-w[1]/w[3])*540,min(620,r*k),vx*k,-vy*k,b,l))
    if not P_:return im
    r=np.random.default_rng(len(P_));Q=[]   # each cloud is a heap of small billows, low and wide, thinner at the edges
    for x,y,R,vx,vy,b,l in P_:
        for i in range(6):a=r.uniform(0,6.283);q=r.uniform(.2,1.)**.6;Q.append((x+math.cos(a)*R*q*1.1,y-abs(math.sin(a))*R*q*.75,R*r.uniform(.26,.50),vx*r.uniform(.5,1.4),vy*r.uniform(.0,.30),b+r.uniform(0,.08),l*r.uniform(.45,.85)))
        for i in range(4):Q.append((x+(i-1.5)*R*.75,y+R*.10,R*r.uniform(.34,.46),vx*r.uniform(.6,1.3),-20.,b+r.uniform(0,.05),l*r.uniform(.6,.9)))
    return dust(im,Q,t,cols,line='1C1640',amt=1.)
def ruin(o,t0,n=9,r=3.,seed=0,l=1.6,up=3.):q=np.random.default_rng(seed);return [((o[0]+q.normal()*r*.5,o[1]+q.normal()*r*.4,o[2]+q.uniform(0,.4)*r),q.uniform(.5,1.)*r,q.normal()*r*1.3,q.uniform(.1,1.)*up,t0+q.uniform(0,.12),l*q.uniform(.7,1.)) for _ in range(n)]
def squash(L,z):return [dict(q,v=q['v']*np.array([1,1,z],np.float32)) for q in L]
PAL=[('E2A03A','9A5A2E'),('C8405A','7A2048'),('3E8FA8','24506E'),('F4F1FA','A9A1CC'),('5AA87A','2E6A56')]
def auto(x,y,h=0.,turn=0,pitch=0,roll=0,c=0,sp=0):   # car that can tumble round its own middle
    L=car(0,0,0,0,0,wheel=sp);R=(rz(turn)@ry(roll)@rx(pitch)).astype(np.float32);m=np.array([0,0,.8],np.float32);o=np.array([x,y,h+.8],np.float32);out=[]
    for i,q in enumerate(L):q=dict(q,v=((q['v']-m)@R.T+o).astype(np.float32),n=q['n']@R.T,lines=[((l-m)@R.T+o,nn@R.T,w) for l,nn,w in q['lines']]);out.append(dict(q,cols=PAL[c]) if i==0 else out.append(q) or q) if i==0 else out.append(q)
    return [q for q in out if q]
def runner(n,x,y,v,seed,f='shock',turn=0,arms=None):
    a=arms or D(lx=-.30,ly=-.16,lz=.34+.12*(seed%3),rx=.30,ry=-.16,rz=.34+.1*(seed%2));ph=seed*.37
    return Actor(n,[(0,D(turn=turn,hp=-4,**({} if seed%2 else a)))],[(0,f),(.5,['shock','scared','shock'][seed%3])],((0,'open','open'),),seed=30+seed,walk=lambda t:D(ph=ph+t*(2.35+.1*(seed%3)),step=.44,run=1.),air=lambda p,t:dict(p,x=x+.22*math.sin(t*3+seed)+(x*.02*t),y=y-v*t))
CROWD=['omari','lulu','moss','amal','sven','priya','biglen','kit','jay','bex']
shake=lambda t,t0,k=.12,d=7.:k*math.exp(-(t-t0)*d)*math.sin(t*73) if t>=t0 else 0.
def jolt(pt,L):   # camera path plus hits: (time, strength)
    def f(t):
        e,g,l,r=pt(t);j=sum(shake(t,a,k) for a,k in L);j2=sum(shake(t+.013,a,k) for a,k in L);return e+np.array([j*.4,0,j2]),g+np.array([j2,0,-j*1.4]),l,r+j*14
    return f
@shot
def c1(T):   # everybody runs; it comes round after them
    A_=[runner(n,[-3.2,2.6,-1.1,4.4,.8,-4.6][i],[4.0,5.4,7.4,8.6,10.4,11.5][i],6.2+.35*(i%3),i) for i,n in enumerate(CROWD[:6])]+[runner(CROWD[6+i],[2.0,-2.4][i],[1.2,12.6][i],6.6,7+i) for i in range(2)]
    g=gol([(0,D(turn=-6,bend=14,hp=-6,lx=-.62,ly=-.30,lz=.10,rx=.62,ry=-.34,rz=.10)),(1.05,D(bend=4,hp=-16,lx=-.72,rx=.72,lz=.34,rz=.40,ly=-.40,ry=-.40),1.4)],seed=2,walk=lambda t:D(ph=t*.82+.1,step=.30),air=lambda p,t:dict(p,x=.8,y=39-7.5*t))
    st=[.47,1.08,1.69]
    def post(im,t,s):
        im=hot(im);return vig(over(im,lambda c:(sparks(c,t),streaks(c,t,960,430,22,.25,r0=700))),.4)
    return Cam('n_cfwd',A_,jolt(C((0,(.6,-1.5,.75),(.1,14,4.2),19,-4),(1.1,(-.5,-7.2,.65),(.2,12,5.2),20,2),(T,(-1.1,-13.4,.8),(.5,12,6.6),22,-3)),[(x,.10) for x in st]),post=post,seed=1,hk=2.2,back=[g],occ=lambda t:25+3*t,props=lambda t:[auto(-3.4,15,0,14,0,0,1)])
@shot
def c2(T):   # the foot comes down on a taxi
    h=.40
    g=gol([(0,D(turn=0,bend=12,lx=-.6,rx=.6,lz=.2,rz=.2,lay=-.16,laz=.42,lap=-18,hx=.05)),(h-.17,D(laz=0.,lay=-.16,lap=0,bend=20,hx=-.05,hz=-.04),3.2)],seed=3,air=P(.4,11.0));tx=.4-.115*KG
    def props(t):
        q=auto(tx,9.6,0,80,0,0,0);k=1-.74*E3_((t-h)/.06);q=squash(q,k) if t>h else q;return [q]+(rocks((tx,9.4,.3),16,9,t,2,(.08,.42),h,14.) if t>h else [])
    def post(im,t,s):
        im=hot(im)
        if t>h:im=over(im,lambda c:(cracks3(s,c,(tx,9.2),t-h,11,6.,3),ringw(c,s,(tx,9.4),t-h,16)));im=smoke(im,s,ruin((tx-1.5,9.4,.2),h,7,1.6,5,1.4,1.)+ruin((tx+2.4,9.6,.2),h,7,1.6,6,1.4,1.),t);SG(over,im,t,s,tx,h)
        return vig(over(im,lambda c:sparks(c,t,40)),.4)
    return Cam('n_cfwd',[g],jolt(C((0,(-3.6,1.6,.55),(-.4,10,3.4),20,5),(h,(-3.3,2.6,.42),(-.4,10,2.2),23,-2),(T,(-3.9,.6,.50),(-.2,10,3.6),21,-6)),[(h,.42)]),props=props,post=post,seed=2,hk=1.6)
def SG(*a):pass
@shot
def c3(T):   # through Brock's own face
    h=.52;o=(10.9,53,17.5)
    g=gol([(0,D(turn=30,bend=4,tw=-34,rx=.34,ry=.40,rz=.62,lx=-.5,lz=.2)),(h-.12,D(tw=40,bend=16,lean=8,rx=.62,ry=-.86,rz=.86,hp=6),3.2),(h+.3,D(tw=52,rx=.2,ry=-.9,rz=.5),1.2)],seed=4,air=P(2.2,47))
    A_=[runner(CROWD[4+i],[-5.6,-2.2,1.6][i],[33,35,34][i],6.4,3+i) for i in range(3)]
    def post(im,t,s):
        im=hot(im);q=s.px(o);u=t-h
        if u>=0:
            if u<1.9/30:return bang(im,q,u,28)
            im=over(im,lambda c:burst(c,q,u,190));im=smoke(im,s,ruin(o,h,14,4.6,7,2.,1.)+ruin((9,51,3),h+.35,9,4.5,8,2.,2.),t);im=over(im,lambda c:shd(c,t))
        return vig(over(im,lambda c:sparks(c,t,50)),.35)
    shd=Shards((1230,330),60,1500,(16,86),5,h+.06,1500,.8,('5A28BE','E63C78','FFD75A','FFFFFF','2A2448'),(120,80))
    return Cam('n_cfwd',A_,jolt(C((0,(-5.2,19,1.4),(6.0,50,13.5),24,-3),(h,(-4.6,20,1.3),(7.2,51,14.5),27,3),(T,(-5.8,17,1.2),(5.8,50,11),23,6)),[(h,.5),(h+.45,.2)]),post=post,seed=3,hk=1.6,back=[g,lambda t:rocks((9.5,52,16),22,13,t,5,(.3,1.5),h+.05,12.)],occ=20)
@shot
def c4(T):   # a car, straight at us
    def props(t):
        u=t/.92;q=np.array([1.0-1.6*u,27-39.5*u,8.2*math.sin(min(1.2,u*.93+.12)*math.pi*.86)+1.0]);return [auto(*q[:2],q[2]-.8,30+260*t,420*t,60*t,2)] if t<.95 else []
    g=gol([(0,D(turn=0,tw=-20,bend=10,rx=.3,ry=.2,rz=.9,lx=-.6,lz=.1)),(.02,D(tw=30,bend=26,ry=-.9,rz=.7),3.),(.7,D(tw=0,bend=2,hp=-14,lx=-.7,rx=.7,lz=.5,rz=.5,ry=-.4),1.3)],seed=5,air=P(1.5,33))
    def post(im,t,s):
        im=hot(im);u=t-.94
        if u>0:im=smoke(im,s,ruin((-.8,-16.6,.5),.94,7,2.,9,.9,.6),t)
        return vig(over(im,lambda c:(sparks(c,t,50),streaks(c,t,960,470,34,.45*min(1,t*3),r0=560),shd(c,t))),.35)
    shd=Shards((960,1050),36,1700,(14,60),8,.94,1200,1.)
    return Cam('n_cfwd',[],jolt(C((0,(.2,-9,2.0),(1.,20,7.),22,2),(.55,(.1,-9.6,1.7),(.6,16,7.5),21,-3),(.86,(.5,-11.2,.45),(-.2,2,5.5),20,-12),(T,(1.0,-12.,.40),(.9,12,5.0),21,-5)),[(.93,.4)]),post=post,seed=4,hk=2.,back=[g],occ=26,props=props)
TV=np.array([(-1.34,-2.89,2.40),(1.34,-2.89,2.40),(1.34,-2.89,.94),(-1.34,-2.89,.94)])
def news(im,s,t,src,cap,a=1.):   # what's on the telly: our own fight, as the news sees it
    f=cv2.imread(src)
    if f is None:f=np.full((1080,1920,3),90,np.uint8)
    f=cv2.resize(f,(1280,720)).astype(np.float32)[...,::-1]/255
    def g(c):
        c.scale(1.5,1.5);c.drawRect(skia.Rect(0,560,1280,660),fillp('D8203A'));c.drawRect(skia.Rect(0,660,1280,720),fillp('FFFFFF'));ft=lambda z:skia.Font(skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()),z);c.drawString(cap,40,632,ft(64),fillp('FFFFFF'));x=1280-(t*170)%2600;c.drawString('STAY INDOORS  •  STAY AWAY FROM DOWNTOWN  •  STAY INDOORS  •  STAY AWAY FROM DOWNTOWN',x,706,ft(40),fillp('2A2040'));c.drawRoundRect(skia.Rect(40,36,220,112),12,12,fillp('D8203A'));c.drawString('LIVE',62,94,ft(54),fillp('FFFFFF'))
    f=over(cv2.resize(f,(1920,1080)),g);Q=np.array([s.px(p) for p in TV],np.float32);M_=cv2.getPerspectiveTransform(np.array([(1920,0),(0,0),(0,1080),(1920,1080)],np.float32),Q*SC);w=cv2.warpPerspective(f.astype(np.float32),M_,(W,H),flags=cv2.INTER_AREA);m=cv2.warpPerspective(np.ones((1080,1920),np.float32),M_,(W,H))[...,None];lit=im*(1-m)+w*m
    g_=cv2.resize(cv2.GaussianBlur(cv2.resize((w*m).astype(np.float32),(W//4,H//4)),(0,0),26*SC),(W,H));return lit+g_*.35*(1-m)
flick=lambda t:.84+.16*(noise(t*9,77)>0)*(.6+.4*math.sin(t*41))
@shot
def c5(T):   # at home, on the sofa
    b=Actor('brock10',[(0,D(turn=180,hz=-.30,bend=-2,lx=-.30,ly=-.16,lz=.24,rx=.30,ry=-.16,rz=.24)),(.35,D(hz=-.02,bend=14,lx=-.42,rx=.42,lz=.52,rz=.52,shr=.05),2.4),(.8,D(hr=5,bend=18),1.4)],[(0,'shock')],((0,'open','open'),),seed=6,air=P(-.35,1.05))
    return Cam('n_brB',[b],C((0,(.95,3.0,1.62),(-.15,-2.9,1.55),26,2),(.45,(.88,2.9,1.70),(-.12,-2.9,1.62),28,0),(T,(.80,2.72,1.74),(-.05,-2.9,1.66),31,-1)),pre=lambda im,t,s:news(im,s,t,NEWS[0],'MONSTER ATTACKS CITY'),post=lambda im,t,s:vig(im,.5),seed=5,hk=1.2)
NEWS=['tv1.jpg','tv2.jpg','tv3.jpg']
@shot
def c6(T):   # That's not what I built you for!
    b=Actor('brock10',[(0,D(turn=0,bend=12,lx=-.42,rx=.42,lz=.50,rz=.50,ly=-.2,ry=-.2,shr=.05)),(.16,D(ht=-22,hp=6),2.4),(.40,D(ht=20),2.4),(.62,D(ht=-10,hp=-4,lx=-.12,rx=.12,lz=.86,rz=.86,ly=-.10,ry=-.10),2.),(1.02,D(ht=0,bend=22,hp=-6,lx=-.36,ly=-.40,lz=.34,rx=.34,ry=-.62,rz=.48),2.2),(1.55,D(rx=.44,rz=.62,ry=-.55,bend=16),2.2),(1.85,D(rx=.30,rz=.40,ry=-.64,bend=26),2.4)],[(0,'shock'),(.6,'scared'),(1.0,'angry'),(1.95,'worry')],((0,'open','open'),(.98,'open','point')),seed=7,talk=[(0,talk('brock',.14,1.08)),(.95,talk('brock',1.46,3.2))],air=P(-.05,.95))
    def post(im,t,s):k=flick(t);return vig(im*np.array([.80,.92,1.18])*k+im*(1-k)*.8,.45)
    return Cam('n_brA',[b],C((0,(.5,-1.5,1.35),(-.05,1.6,1.62),30,-3),(.95,(.25,-1.15,1.25),(-.05,1.6,1.70),32,0),(T,(-.05,-.75,1.20),(-.05,1.6,1.76),32,5)),post=post,seed=6,hk=1.6,blur=1.5)
@shot
def c7(T):   # Everybody runs
    i=inky([(0,D(turn=180,lx=-.36,rx=.36,law=-12,raw=12)),],[(0,'calm')],seed=8,walk=lambda t:D(ph=t*1.35,step=.36),air=lambda p,t:dict(p,x=.0,y=-6.6+1.9*t))
    A_=[runner(CROWD[(i+5)%10],[-1.9,1.7,-3.3,3.1,-1.2][i],[-1.5,.4,2.6,4.4,6.6][i],7.2,i+3) for i in range(5)];g=gol([(0,D(turn=4,bend=8,lx=-.7,rx=.7,lz=.3,rz=.34,ly=-.35,ry=-.35,hp=-10))],seed=9,walk=lambda t:D(ph=t*.8,step=.26),air=lambda p,t:dict(p,x=1.4,y=41-5*t))
    return Cam('n_cfwd',[i]+A_,C((0,(-.9,-10.2,.7),(.35,8,3.2),22,-3),(T,(-.45,-8.0,.75),(.3,10,4.1),24,1)),post=lambda im,t,s:vig(over(hot(im),lambda c:sparks(c,t,60)),.42),seed=7,hk=1.5,back=[g],occ=30)
@shot
def c8(T):   # You don't.
    i=inky([(0,D(turn=-6,hp=14,lx=-.36,rx=.36,law=-12,raw=12)),(.30,D(hp=2,ht=10),1.6),(.62,D(hr=-12,hp=-2),2.),(.86,D(hr=12),2.),(1.08,D(hr=0,hp=-4,ht=0,shr=-.01,rx=.30,ry=-.20,rz=.30),1.8)],[(0,'calm'),(.60,'sus'),(1.05,'smirk')],((0,*R2),(1.0,'relax','fist')),seed=10,walk=lambda t:D(ph=t*1.35,step=.34),air=lambda p,t:dict(p,x=0,y=9-1.9*t))
    A_=[runner(CROWD[j],[1.15,-1.3][j],[7.2,5.6][j],-6.4,j+4,turn=180) for j in range(2)]
    def post(im,t,s):k=.5+.5*noise(t*5,3);return vig(over(hot(im)*np.array([1.06+.06*k,.98,.94]),lambda c:sparks(c,t,60,9)),.45)
    return Cam('n_cback',[i]+A_,C((0,(.7,5.2,1.25),(.05,9,1.62),30,3),(T,(.25,3.6,1.25),(.0,7.,1.72),37,-2)),post=post,seed=8,hk=1.2,blur=2.6)
@shot
def c9(T):   # here comes the fist
    g=gol([(0,D(turn=0,tw=-40,bend=-8,lean=-6,rx=.42,ry=.46,rz=.74,lx=-.44,ly=-.5,lz=.4,hp=6)),(.20,D(tw=-46,rz=.84),1.),(.36,D(tw=30,bend=34,rx=.05,ry=-1.02,rz=-.06,hz=-.06,hp=16),3.4)],seed=11,air=P(.6,12.4))
    return Cam('n_cfwd',[g],jolt(C((0,(-.5,-1.6,1.5),(.7,12,12.4),21,-6),(.36,(-.4,-1.8,1.4),(.8,12,11.),22,3),(T,(-.4,-2.2,1.2),(.4,8,5.),20,9)),[(.02,.06)]),post=lambda im,t,s:vig(over(hot(im),lambda c:(sparks(c,t,50),streaks(c,t,1000,430,60,.25+.7*S01((t-.3)/.2),r0=500))),.4),seed=9,hk=1.8)
KN=D(tw=30,bend=52,rx=0.,ry=-.95,rz=-.69,lx=-.62,ly=-.2,lz=.1,hz=-.34,hp=-20,lax=-.30,rax=.30,lay=-.3,ray=.4);HC=.10   # down on it with all its weight
@shot
def ca(T):   # and stops it.  With one hand
    o=(0.,3.0)
    g=gol([(0,dict(KN,turn=0,tw=20,bend=30,ry=-.9,rz=-.35,hz=-.2)),(HC,KN,3.4),(HC+.2,D(tw=26,bend=48,hr=6),1.6)],seed=11,air=P(.5,12.85))
    i=inky([(0,D(turn=172,lx=-.36,lz=.0,rx=.12,ry=-.44,rz=.62,sq=1.02)),(HC,D(sq=.86,hz=-.10,rx=.10,ry=-.42,rz=.66,bend=8,lax=-.24,rax=.24),3.6),(HC+.25,D(sq=1.,hz=-.03),1.8)],[(0,'calm')],((0,'fist','open'),),seed=12,air=P(*o))
    def post(im,t,s):
        im=hot(im);q=s.px((0,3.3,2.2));u=t-HC
        if 0<=u<1.9/30:return bang(im,q,u,44)
        if u>=0:
            im=over(im,lambda c:(cracks3(s,c,o,u,15,11.,7),ringw(c,s,o,u,40),ringw(c,s,o,u-.09,40),burst(c,q,u,260)))
            im=smoke(im,s,ruin((-4.6,7.4,.1),HC,7,1.1,12,1.2,.8)+ruin((5.2,7.6,.1),HC,7,1.1,13,1.2,.8),t)
            im=over(im,lambda c:(L1(c,t),L2(c,t)))
        return vig(over(im,lambda c:sparks(c,t,60)),.38)
    L1=Shards((250,420),46,1300,(12,58),3,HC+.05,1300,.5,spread=(160,260));L2=Shards((1700,420),46,1300,(12,58),4,HC+.05,1300,.5,spread=(160,260))
    return Cam('n_cfwd',[g,i],jolt(C((0,(-3.4,-1.9,1.1),(.5,5.2,3.6),23,7),(HC+.06,(-3.3,-1.8,.9),(.5,5.,3.6),23,7),(HC+.5,(-3.0,-2.8,.75),(.5,5.4,4.2),21,0),(T,(-1.7,-2.4,.8),(.35,5.4,4.0),23,-5)),[(HC,.7)]),post=post,seed=10,hk=1.4,props=lambda t:rocks((0,3,.1),26,9,t,6,(.06,.34),HC,13.))
@shot
def cb(T):   # Is that it?
    g=gol([(0,dict(KN,turn=0))],seed=11,air=P(.5,12.85))
    i=inky([(0,D(turn=20,rx=.34,ry=.30,rz=.86,lx=-.34,hp=-10,bend=2)),(.10,D(ht=14,hp=4),1.6),(.75,D(hr=8,ht=-4),1.6),(1.0,D(hp=-6,shr=.02,rz=.84),1.8)],[(0,'calm'),(.08,'sus'),(.80,'smirk')],((0,'relax','open'),),seed=13,talk=[(.12,talk('inky',.06,.90))],air=P(0,3.0))
    return Cam('n_cback',[g,i],C((0,(1.15,.35,1.35),(.18,3.0,1.72),28,-5),(T,(.70,.75,1.42),(.10,3.0,1.80),31,3)),post=lambda im,t,s:vig(over(hot(im),lambda c:sparks(c,t,50,12)),.45),seed=11,hk=1.1,blur=2.2)
@shot
def cc(T):   # My turn
    h=.42;gy=lambda t:12.85+15*E3_((t-h)/.5)
    g=gol([(0,dict(KN,turn=0)),(h,D(tw=-30,bend=-26,rx=.70,ry=-.2,rz=.9,lx=-.8,lz=.8,hp=-24,lean=-8,hz=0),3.)],seed=11,air=lambda p,t:dict(p,x=.5,y=gy(t)))
    i=inky([(0,D(turn=180,rx=.12,ry=-.40,rz=.62,hz=-.03,lax=-.24,rax=.24)),(.12,D(hz=-.20,bend=18,ry=-.20,rz=.50,sq=.93),1.8),(h-.06,D(hz=.03,bend=-4,ry=-.56,rz=.60,lx=-.40,ly=.3,sq=1.08,lay=-.24,ray=.26),3.6)],[(0,'smirk')],((0,'fist','open'),),seed=14,air=P(0,3.0))
    def post(im,t,s):
        im=hot(im);q=s.px((.2,4.,2.4));u=t-h
        if 0<=u<1.9/30:return bang(im,q,u,40)
        if u>0:im=over(im,lambda c:(ringw(c,s,(0,4),u,26),burst(c,q,u,260)));im=smoke(im,s,[((.5+sg*2.6,13+3.*j,.1),1.2,sg*2,.5,h+.06*j,.8) for sg in(-1,1) for j in range(5)],t)
        return vig(over(im,lambda c:(sparks(c,t,50),streaks(c,t,960,430,34,.5*(u>0)*max(0,1-u*2)))),.4)
    return Cam('n_cfwd',[g,i],jolt(C((0,(1.8,-1.6,.8),(.1,6,2.9),26,4),(h,(1.5,-1.3,.7),(.1,6,2.9),28,6),(T,(1.2,-2.4,.8),(.3,12,5.0),22,-3)),[(h,.45)]),post=post,seed=12,hk=1.5)
@shot
def cd(T):   # he runs, he jumps
    k=.72;y=lambda t:-6+15.5*min(t,k)+13*max(0,t-k);z=lambda t:0 if t<k else 17*(t-k)-9*(t-k)**2
    i=inky([(0,D(turn=180,bend=12,hp=-14)),(k-.10,D(hz=-.16,bend=26,lx=-.30,ly=.3,rx=.30,ry=.3),2.4),(k+.02,D(hz=0,bend=6,hp=-26,lx=-.40,ly=.1,lz=.2,rx=.22,ry=.30,rz=.62,lay=-.12,laz=.34,lap=-30,ray=.30,raz=.08,rap=-60,sq=1.1,tw=-26),3.)],[(0,'angry')],seed=15,walk=lambda t:D(ph=t*3.3,step=.50,run=1.) if t<k-.08 else None,air=lambda p,t:dict(p,x=-.3,y=y(t),z=z(t)))
    g=gol([(0,D(turn=2,bend=-10,lx=-.8,rx=.8,lz=.6,rz=.6,hp=-10)),(.3,D(bend=16,hp=6,lx=-.6,ly=-.5,lz=.5,rx=.6,ry=-.5,rz=.5),1.4),(.95,D(tw=-34,rx=.4,ry=.4,rz=.8,bend=4),1.8)],seed=16,air=P(.8,27))
    def post(im,t,s):
        im=hot(im);L=[((-.3,y(q),.05),.28,0,.2,q,.35) for q in np.arange(.04,k,.09)]+ruin((-.3,y(k),.1),k,6,.7,14,.8,.5);im=smoke(im,s,L,t);im=over(im,lambda c:(ringw(c,s,(-.3,y(k)),t-k,14),cracks3(s,c,(-.3,y(k)),t-k,10,5.,9) if t>k else None))
        im=aura(im,s,.35);return vig(over(im,lambda c:(sparks(c,t,50),streaks(c,t,960,450,56,.62,r0=520))),.4)
    pt=lambda t:(lambda yy,zz,u:(np.array([-1.5+.7*u,yy-3.6-1.1*u,.7+zz*.62]),np.array([.0,yy+4,1.6+zz*1.02+1.4*u]),21.,-5+13*u))(y(max(0,t-.05)),z(max(0,t-.05)),S01(t/T))
    return Cam('n_cfwd',[i],jolt(pt,[(k,.22)]),post=post,seed=13,hk=2.,back=[g],occ=12)
@shot
def ce(T):   # fists the size of cars, and he's never where they land
    KP=[(0,(-3.6,17.,13.)),(.22,(3.2,17.6,15.5)),(.52,(-3.4,18.4,12.6)),(.80,(4.2,17.4,11.4)),(1.10,(.4,17.2,17.2)),(1.42,(.9,19.0,15.6))];h=[.27,.57,.86,1.16]
    def pos(t):
        a=KP[0][1]
        for (t0,p),(t1,q) in zip(KP[:-1],KP[1:]):
            if t>=t0:u=E3_((t-t0)/.20);a=np.array(p)+(np.array(q)-np.array(p))*(u if t0>0 or 1 else 0)
        return np.array(a)
    F=[]
    g=gol([(0,D(turn=0,tw=-30,rx=.34,ry=.2,rz=.7,lx=-.4,ly=-.5,lz=.6)),(.12,D(tw=34,rx=-.1,ry=-.92,rz=.62,lx=-.5,ly=.2),3.2),(.42,D(tw=-34,lx=.12,ly=-.92,lz=.56,rx=.5,ry=.2,rz=.6),3.2),(.72,D(tw=34,rx=.0,ry=-.92,rz=.36,lx=-.5,ly=.2,lz=.6),3.2),(1.02,D(tw=0,lx=-.20,ly=-.75,lz=1.0,rx=.20,ry=-.75,rz=1.0,bend=-4),2.8),(1.16,D(bend=30,lz=.2,rz=.2,ly=-.9,ry=-.9),3.4)],seed=17,air=P(.4,22))
    i=inky([(0,D(turn=170,lay=-.1,laz=.2,ray=.2,lx=-.42,rx=.42,lz=.3,rz=.3))]+[(a+.0,D(turn=170+[0,360,360,720,720][j],lean=[30,-34,30,-20,0][j],bend=[10,-14,20,-20,14][j],laz=[.3,.1,.34,.2,.1][j],raz=[.1,.34,.1,.3,.3][j],lx=-.44,rx=.44,lz=[.5,.1,.6,.4,.2][j],rz=[.1,.6,.2,.5,.66][j]),3.) for j,(a,_) in enumerate(KP[:5])],[(0,'grin'),(.5,'smirk'),(1.1,'angry')],seed=18,k=1.9,air=lambda p,t:(lambda q:dict(p,x=q[0],y=q[1],z=q[2]-1.6))(pos(t)))
    def post(im,t,s):
        im=hot(im)
        def f(c):
            Q=[s.px(pos(max(0,t-d*.016))) for d in range(6,-1,-1)]   # one clean streak where he just was
            if np.hypot(*(Q[0]-Q[-1]))>40:c.drawPath(taper(resamp(np.array(Q),14),[3,64]),fillp('F6F2FF',.62))
            for w in h:burst(c,s.px(pos(w-.1)),t-w,150,16,'FFE6B0')
            sparks(c,t,50);streaks(c,t,960,480,44,.35,r0=620)
        return vig(aura(over(im,f),s,.3),.36)
    pt=C((0,(-7.5,9.5,11.5),(.3,20,13.4),21,-10),(.45,(-3.0,8.2,10.2),(.4,20,13.6),20,-2),(.95,(3.4,8.6,12.6),(.3,20,13.2),20,7),(T,(6.4,10.2,15.2),(.4,20,14.0),23,12))
    return Cam('n_wfwd',[i],jolt(pt,[(x,.35) for x in h]),post=post,seed=14,hk=1.8,back=[g],occ=6)
@shot
def cf(T):   # right on the chin
    h=.22
    g=gol([(0,D(turn=-8,bend=30,hp=10,lx=-.4,ly=-.7,lz=.2,rx=.4,ry=-.7,rz=.2)),(h,D(bend=-30,hp=-52,hr=16,ht=20,lx=-.8,rx=.8,lz=.8,rz=.9,ly=.1,ry=.1,sq=1.03),3.8)],seed=19,air=lambda p,t:dict(p,x=.4,y=22+5*E3_((t-h)/.6),z=1.6*math.sin(min(1,max(0,(t-h)/.8))*math.pi)))
    z=lambda t:9.6+5.4*E3_(t/.24)+1.2*max(0,t-h)
    i=inky([(0,D(turn=165,bend=26,rx=.2,ry=-.1,rz=.0,lx=-.4,lz=.5,lay=-.2,laz=.3)),(h-.08,D(bend=-16,tw=-20,rx=.16,ry=-.40,rz=.98,lx=-.34,lz=.0,ly=.1,laz=.0,sq=1.12,ray=.2,raz=.25),3.8)],[(0,'angry'),(h,'shout')],seed=20,k=2.0,air=lambda p,t:dict(p,x=.1,y=18.2+.6*E3_(t/.3),z=z(t)))
    def post(im,t,s):
        im=hot(im);q=s.px((.2,19.2,z(h)+2.2));u=t-h
        if 0<=u<1.9/30:return bang(im,q,u,46)
        def f(c):
            burst(c,q,u,340,26);sparks(c,t,40)
            if 0<u<.5:
                for n in range(9):an=-2.5+n*.24;v=900+200*(n%3);w=26*(1-u);p=q+V(math.cos(an)*v*u,math.sin(an)*v*u+900*u*u);c.drawPath(poly([p+V(w*math.cos(a+u*20+n),w*math.sin(a+u*20+n)*1.6) for a in(0,2.1,4.2)]),fillp('F2ECF8'));c.drawPath(poly([p+V(w*math.cos(a+u*20+n),w*math.sin(a+u*20+n)*1.6) for a in(0,2.1,4.2)]),strk('1C1640',4))
            streaks(c,t,*q,50,.6*max(0,1-u*1.2) if u>0 else .8,r0=480)
        return vig(aura(over(im,f),s,.5),.36)
    return Cam('n_wfwd',[i],jolt(C((0,(-4.4,11.4,10.6),(.2,20,14.2),23,9),(h,(-4.1,11.8,10.8),(.2,20,15.4),25,8),(h+.14,(-4.9,10.2,10.),(.4,21,16.),21,-4),(T,(-5.6,8.6,9.4),(.5,22,16.4),21,-9)),[(h,.8)]),post=post,seed=15,hk=1.4,back=[g],occ=5)
@shot
def cg(T):   # down the whole avenue
    h=.24
    g=gol([(0,D(turn=6,bend=-34,hp=-30,lx=-.8,rx=.8,lz=.8,rz=.8,lay=-.3,laz=.3,raz=.1,hz=.1)),(h,D(bend=-20,hz=-.62,hp=10,lay=-.62,ray=-.60,laz=.10,raz=.12,lap=-60,rap=-60,lx=-.7,rx=.7,lz=.1,rz=.1),3.)],seed=21,air=lambda p,t:dict(p,x=.4,y=33+9*t+16*E3_((t-h)/.9),z=5*(1-min(1,t/h)**2)))
    gy=lambda t:33+9*t+16*E3_((t-h)/.9)
    def post(im,t,s):
        im=hot(im)
        if t>h:im=over(im,lambda c:(ringw(c,s,(.4,38),t-h,34),cracks3(s,c,(.4,36),t-h,12,10.,4)))
        L=ruin((-6,38,.1),h,6,2.2,15,1.4,1.)+ruin((7,39,.1),h,6,2.2,16,1.4,1.)+[((sg*6.5,gy(q),.1),1.9,sg*4,1.,q,.9) for q in np.arange(h,T,.10) for sg in(-1,1)]
        im=smoke(im,s,L,t);return vig(over(im,lambda c:(sparks(c,t,60),streaks(c,t,960,430,30,.4*max(0,1-t)))),.38)
    return Cam('n_wfwd',[],jolt(C((0,(-3.,10,4.6),(.4,34,7.4),24,-7),(h,(-2.4,11,2.6),(.4,36,5.2),24,2),(T,(-1.0,17,1.6),(.4,50,4.4),26,4)),[(h,.7),(h+.3,.25)]),post=post,seed=16,hk=1.8,back=[g,lambda t:rocks((.4,36,.3),30,15,t,8,(.15,.60),h,12.)],occ=16)
@shot
def ch(T):   # everyone's stopped running
    A_=[Actor('nico',[(0,D(turn=4,hp=-14,lx=-.2,rx=.2,ly=-.2,ry=-.2,lz=.3,rz=.3)),(.28,D(z=0,sq=1.06,rx=.26,rz=.86,ry=-.05,lx=-.26,lz=.80,ly=-.05,hp=-20),2.4),(.62,D(rz=.6,lz=.5,sq=.95),2.4),(.86,D(rz=.90,lz=.86,sq=1.07),2.4)],[(0,'shock'),(.26,'laugh')],((0,*FF),),seed=22,air=lambda p,t:dict(p,x=.05,y=47.2,z=.22*abs(math.sin(max(0,t-.3)*6.2)))),
        Actor('wren10',[(0,D(turn=14,hp=-14,lx=-.10,ly=-.26,lz=.40,rx=.10,ry=-.26,rz=.40)),(.55,D(shr=-.02,hp=-10),1.3)],[(0,'scared'),(.5,'smile')],((0,'claw','claw'),),seed=23,air=P(-.95,47.9)),
        Actor('dex10',[(0,D(turn=-12,hp=-18,lx=-.12,ly=-.2,lz=.92,rx=.12,ry=-.2,rz=.92)),(.7,D(rx=.45,lx=-.45,lz=.6,rz=.6),2.)],[(0,'shock'),(.75,'laugh')],((0,'open','open'),),seed=24,air=P(1.05,48.1)),
        Actor('gia10',[(0,D(turn=-22,hp=-14,bend=-3)),(.9,D(hr=5),1.4)],[(0,'shock'),(.85,'smirk')],((0,*R2),),seed=25,air=P(2.05,48.8)),
        Actor('moss',[(0,D(turn=22,hp=-14,rx=.30,ry=-.15,rz=.86)),(.8,D(rz=.6),2.)],[(0,'shock')],((0,'relax','open'),),seed=26,air=P(-2.1,48.8))]
    return Cam('n_cback',A_,C((0,(-1.6,43.9,1.0),(-.1,47.6,1.42),26,-4),(T,(.9,43.7,.95),(.1,47.6,1.48),28,3)),post=lambda im,t,s:vig(over(hot(im)*np.array([1.08,.99,.93]),lambda c:sparks(c,t,60,14)),.4),seed=17,hk=1.3,blur=2.)
@shot
def ci(T):   # it gets up.  And it's angry
    g=gol([(0,D(turn=4,bend=44,hz=-.55,hp=30,lx=-.5,ly=-.6,lz=-.35,rx=.5,ry=-.6,rz=-.35,lay=-.4,ray=.3)),(.18,D(bend=20,hz=-.1,hp=0,lz=.0,rz=.0,lay=0,ray=0),1.5),(.55,D(bend=-14,hz=0,hp=-22,lx=-.85,rx=.85,ly=-.3,ry=-.3,lz=.62,rz=.62,sq=1.05),2.4)],seed=27,air=P(.4,45))
    def post(im,t,s):
        k=1+2.4*S01((t-.45)/.5);im=hot(im,k=k);q=s.px((.4,43,9.6))
        def f(c):
            sparks(c,t*2.4,110,15,300)
            if t>.5:
                for j in range(3):
                    u=(t-.5-j*.14)/.4
                    if 0<u<1:c.drawPath(ell(*q,900*u,620*u),strk('FFD08A',16*(1-u),.8*(1-u)))
                streaks(c,t,*q,40,.5,'FFE0A8',r0=520)
        return vig(over(im,f),.42)
    return Cam('n_wfwd',[],jolt(C((0,(1.6,28,1.0),(.4,45,5.6),24,5),(.5,(1.5,29.5,.9),(.4,45,8.8),24,0),(T,(1.2,31,.8),(.4,45,10.4),24,-4)),[(.55,.12),(.7,.14),(.85,.14),(1.0,.14)]),post=post,seed=18,hk=1.8,back=[g],occ=15)
def cracks_on(c,s,b,k,t,seed=0):   # light getting out along his arms and chest
    a=b.B.arms;F9,hd=b.B.at['head'];sh=(a['l'][0]+a['r'][0])/2;L=[]
    for q in('l','r'):L.append([a[q][0],a[q][1],a[q][2]])
    L.append([sh+np.array([-.1,-.12,.02]),sh+np.array([.02,-.16,-.18]),sh+np.array([-.06,-.15,-.40])]);L.append([sh+np.array([.12,-.12,.0]),sh+np.array([.05,-.16,-.22]),sh+np.array([.12,-.14,-.36])]);r=np.random.default_rng(seed)
    for j,l in enumerate(L):
        p=resamp(np.array([s.px(v) for v in l]),16);d=np.gradient(p,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-6;N=np.c_[-d[:,1],d[:,0]];z=np.linalg.norm(s.px(sh+np.array([0,0,.1]))-s.px(sh));p=p+N*(r.normal(size=16)*z*.17)[:,None];m=max(2,int(16*min(1,k*1.15)));p=p[:m];f=.8+.2*math.sin(t*30+j)
        for w,cl,al in((z*.34,'8A5AFF',.35),(z*.17,'D8C4FF',.8),(z*.075,'FFFFFF',1.)):c.drawPath(taper(p,[w*f]*(m-1)+[1]),fillp(cl,al))
        for h in range(2,m-1,3):e=p[h]+N[h]*z*r.choice([-1,1])*.55+d[h]*z*.3;c.drawPath(taper([p[h],e],[z*.10*f,1]),fillp('F0E8FF'))
@shot
def cj(T):   # Ten years of hits.  You've never used all of them.  Not once.  Until now.
    n0=4.42
    i=inky([(0,D(turn=0,hp=10,lx=-.36,rx=.36,law=-14,raw=14,lax=-.18,rax=.18)),(1.5,D(hp=18,ht=8),1.),(2.3,D(rx=.26,ry=-.30,rz=.30,rt=-40,hp=22,ht=-12),1.5),(3.4,D(rz=.36,hp=16),1.),(n0-.12,D(sq=.93,hz=-.08,hp=24,lx=-.40,rx=.40,rz=.08,ry=-.1,bend=10),1.8),(n0+.10,D(sq=1.08,hz=0,hp=-10,bend=-8,lx=-.50,rx=.50,lz=.16,rz=.16,ly=-.05,ry=-.05,shr=.03),3.)],[(0,'calm'),(2.2,'sus'),(3.6,'eyesshut' if 0 else 'calm'),(n0,'angry')],((0,*R2),(2.3,'relax','open'),(3.2,*FF)),seed=28,air=lambda p,t:dict(p,x=0,y=8.,z=.10*S01((t-2.)/2.)))
    kk=lambda t:.10+.32*S01(t/1.6)+.34*S01((t-1.9)/1.8)+(.8*E3_((t-n0)/.12) if t>n0 else 0)
    def props(t):   # small stones leave the ground
        o=[];r=np.random.default_rng(3)
        for j in range(16):
            t0=1.2+r.uniform(0,2.2);u=t-t0;x,y=r.uniform(-2.6,2.6),8+r.uniform(-1.4,3.);z=r.uniform(.04,.17);v=r.uniform(.25,.7);w=r.uniform(-90,90)
            if u>0:h=v*u*(1-.3*math.exp(-u*3))+(9*(t-n0) if t>n0 else 0);o.append([put(rock(j%6),rz(w*t)@rx(w*1.3*t),(x*(1+(max(0,t-n0))*2),y,h+z*.4),z)])
        return o
    def post(im,t,s):
        k=kk(t)
        if n0<=t<n0+1.9/30:return bang(im,s.px((0,8,1.4)),t-n0,50)
        im=aura(im,s,k*.95);im=over(im,lambda c:cracks_on(c,s,i,k/.8,t));g=over(np.zeros_like(im),lambda c:cracks_on(c,s,i,k/.8,t));im=im+cv2.GaussianBlur(g.astype(np.float32),(0,0),14*SC)*.9
        def f(c):
            r=np.random.default_rng(8)
            for j in range(60):x=r.uniform(200,1720);y=(1100-(t*r.uniform(60,340)+r.uniform(0,1100)))%1140-20;z=r.uniform(1.5,5)*(.6+k);c.drawPath(ell(x,y,z,z*2.2),fillp(['FFFFFF','C8B0FF','8A6AFF'][j%3],.9))
            if t>n0:streaks(c,t,960,560,60,.75,'F0E8FF',r0=480);ringw(c,s,(0,8),t-n0,18,'E8DCFF')
        return vig(over(im,f),.55)
    pt=C((0,(1.9,4.3,.75),(0,8,1.30),25,4),(1.8,(.9,4.9,1.15),(0,8,1.50),30,1),(3.3,(-.35,5.5,1.45),(0,8,1.66),36,-1),(n0-.05,(-.65,5.7,1.45),(0,8,1.66),37,-2),(n0+.12,(-.5,4.0,.9),(0,8,1.55),24,4),(T,(-.3,3.4,.8),(0,8,1.7),23,7))
    return Cam('n_cback',[i],jolt(pt,[(n0,.30)]+[(n0+.12*j,.06) for j in range(1,8)]),props=props,post=post,pre=lambda im,t,s:im*(1-.50*S01(t/3.2)*(1 if t<n0 else .25)),seed=19,hk=.9,blur=lambda t:2.6 if t<n0 else 1.4)
@shot
def ck(T):   # the road can't hold him
    k=.40;y=lambda t:8+34*max(0,t-k);z=lambda t:max(0,t-k)*9.5
    i=inky([(0,D(turn=180,hz=-.24,bend=30,hp=-22,lx=-.34,ly=.34,lz=.2,rx=.30,ry=.30,rz=.3,lax=-.2,rax=.2,lay=-.22,ray=.3,rap=-34)),(k-.06,D(hz=0,bend=36,hp=-46,rx=.20,ry=.40,rz=.5,lx=-.30,ly=-.5,lz=.6,lay=.4,ray=.6,laz=.3,raz=.1,lap=-70,rap=-80,sq=1.12),3.6)],[(0,'angry')],seed=29,air=lambda p,t:dict(p,x=0,y=y(t),z=z(t)))
    g=gol([(0,D(turn=0,bend=10,lx=-.8,rx=.8,lz=.5,rz=.5,ly=-.4,ry=-.4)),(.45,D(tw=-36,rx=.4,ry=.4,rz=.7,lx=-.4,ly=-.6),1.8)],seed=30,air=P(.3,45))
    def post(im,t,s):
        im=hot(im,k=1.6);u=t-k;im=aura(im,s,1.1)
        if 0<=u<.9/30:return bang(im,s.px((0,8,.6)),0,50)
        if u>0:im=over(im,lambda c:(cracks3(s,c,(0,8),u,18,14.,11),ringw(c,s,(0,8),u,44,'F0E8FF'),ringw(c,s,(0,8),u-.08,44,'C8B0FF')));im=smoke(im,s,ruin((-3.4,9,.1),k,6,1.1,19,1.,1.2)+ruin((3.4,9.4,.1),k,6,1.1,20,1.,1.2),t)
        def f(c):
            if u>0:
                a,b=s.px((0,8.5,.8)),s.px((0,y(t),z(t)+1.));c.drawPath(taper([a,(a+b)/2,b],[4,16,34]),fillp('C8B0FF',.6));c.drawPath(taper([a,(a+b)/2,b],[2,7,16]),fillp('FFFFFF',.9))
            sparks(c,t,50);streaks(c,t,1000,400,60,.4+.4*(u>0),r0=480)
        return vig(over(im,f),.4)
    return Cam('n_wfwd',[i],jolt(C((0,(2.2,3.6,.6),(-.1,12,1.9),27,-5),(k,(2.0,3.9,.5),(0,13,2.2),28,-7),(T,(1.4,3.4,.6),(.2,30,8.2),24,6)),[(k,.7)]),post=post,seed=20,hk=1.4,back=[g],occ=26,props=lambda t:rocks((0,9.2,.1),34,11,t,12,(.05,.24),k,12.))
@shot
def cl(T):   # everything he's got
    h=.34;c_=np.array([.3,41.4,9.4]);p_=lambda t:np.array([-1.6,28.5,6.8])+(c_-np.array([-1.6,28.5,6.8])+np.array([0,-1.1,-1.1]))*min(1,(t/h))**1.6
    i=inky([(0,D(turn=180,bend=40,hp=-46,rx=.20,ry=.40,rz=.5,lx=-.30,ly=-.5,lz=.6,lay=.4,ray=.6,laz=.3,raz=.1,lap=-70,rap=-80,tw=30)),(h-.12,D(tw=-34,rx=.06,ry=-.66,rz=.60,lx=-.36,ly=.3,lz=.3),4.)],[(0,'shout')],seed=31,k=1.5,air=lambda p,t:(lambda q:dict(p,x=q[0],y=q[1],z=q[2]-1.2))(p_(t)))
    g=gol([(0,D(turn=0,tw=-30,rx=.4,ry=.4,rz=.7,lx=-.4,ly=-.6,bend=6)),(h,D(tw=0,bend=36,hp=22,hy=.30,lx=-.6,rx=.6,ly=-.8,ry=-.8,lz=.4,rz=.4),4.)],seed=32,air=lambda p,t:dict(p,x=.3,y=45+3*E3_((t-h)/.3)))
    def post(im,t,s):
        im=hot(im,k=1.6);q=s.px(c_);u=t-h;im=aura(im,s,1.2)
        if 0<=u<1.9/30:return bang(im,q,u,60)
        def f(c):
            a,b=s.px((0,20,6.)),s.px(p_(t)-np.array([0,1.4,0]));c.drawPath(taper([a,(a+b)/2,b],[4,40,90]),fillp('B89CFF',.5));c.drawPath(taper([a,(a+b)/2,b],[2,18,44]),fillp('FFFFFF',.85))
            if u>0:
                r=np.random.default_rng(7);k=S01(u/.55)
                for n in range(26):an=r.uniform(0,6.283);w=r.uniform(.02,.07)*(.4+k);c.drawPath(poly([q,q+2200*V(math.cos(an-w),math.sin(an-w)),q+2200*V(math.cos(an+w),math.sin(an+w))]),fillp('FFF6E0',.55*k+.2))
                c.drawPath(ell(*q,80+460*k*k,80+460*k*k),fillp('FFFFFF',.9))
            streaks(c,t,*q,70,.8,r0=420)
        im=over(im,f);return vig(im+max(0,(u-.52)/.12)*np.ones(3) if u>.52 else im,.3)
    return Cam('n_wfwd',[i],jolt(C((0,(-5.5,20,4.2),(.2,42,9.4),25,-6),(h,(-4.6,24,5.2),(.3,42,9.6),27,5),(T,(-5.2,22,4.8),(.3,43,9.8),23,10)),[(h,.9),(h+.2,.5),(h+.4,.5)]),post=post,seed=21,hk=1.6,back=[g],occ=8)
@shot
def cm(T):   # and from up here you can see how much that was
    o=(.3,44.,1.)
    def post(im,t,s):
        im=hot(im);q=s.px(o);u=t-.06;k=E3_(u/1.2);top=s.px((.3,44,70))
        def f(c):
            for w,cl,a in((150,'B89CFF',.35),(86,'E8DCFF',.7),(40,'FFFFFF',1.)):w=w*(1.2-.6*S01(u/1.3));c.drawPath(poly([q+V(-w,0),q+V(w,0),V(q[0]+w*1.5,-60),V(q[0]-w*1.5,-60)]),fillp(cl,a*(1-S01((u-.9)/.5))))
            for j,(R,cl) in enumerate(((120,'FFFFFF'),(110,'D8C4FF'),(90,'FFFFFF'))):ringw(c,s,o,u-.11*j,R,cl,1.3,26 if j else 1.)
            c.drawPath(ell(*q,240*(1-k)+30,150*(1-k)+20),fillp('FFFFFF',.95*(1-S01(u/1.1))));sparks(c,t,60,18);streaks(c,t,*q,40,.4*max(0,1-u),r0=560)
        im=smoke(im,s,[((o[0]+math.cos(a)*7,o[1]+math.sin(a)*7,1.),4.6,math.cos(a)*30,math.sin(a)*4+1,.10,1.4) for a in np.linspace(0,6.283,16,endpoint=False)],t);im=over(im,f);fl=max(0,1-t/.16);return vig(im*(1-fl)+fl,.35)
    return Cam('n_wair',[],jolt(C((0,(-4,-50,58),(.3,38,2),23,4),(T,(3,-57,65),(.3,36,2),19,-5)),[(.05,.9),(.2,.6),(.4,.4),(.6,.3)]),post=post,seed=22,hk=1.5)
@shot
def cn(T):   # quiet
    i=inky([(0,D(turn=176,bend=14,hp=14,lx=-.36,rx=.36,law=-14,raw=14,lax=-.18,rax=.18)),(.7,D(bend=2,hp=2,shr=.02),.9),(1.2,D(shr=-.01,hr=5),1.)],[(0,'calm')],((0,*FF),(.9,*R2)),seed=33,air=P(0,33.))
    def props(t):
        o=[];r=np.random.default_rng(12)
        for j in range(26):
            x,y=r.normal()*5,42+r.normal()*5;z0=r.uniform(4,26);h=max(0,z0-6*t-4.9*t*t);z=r.uniform(.12,.50);o.append([put(rock(j%6),rz(j*40+(90*t if h>0 else 0))@rx(j*31+(120*t if h>0 else 0)),(x,y,h+z*.3),z,cols=[('4A4666','1E1A34'),('7E7A9E','3A3660'),('A02A34','4A1030')][j%3])])
        return o
    def post(im,t,s):
        im=hot(im);im=aura(im,s,.5*(1-S01(t/1.4)));return vig(over(im,lambda c:sparks(c,t,90,19,90)),.42)
    return Cam('n_wfwd',[i],C((0,(-1.1,28.9,.6),(.25,38,2.0),27,-3),(T,(-.4,27.2,1.5),(.15,38,2.5),25,0)),post=post,pre=lambda im,t,s:smoke(im,s,ruin((-6,46,.1),-.5,7,2.6,21,3.2,1.)+ruin((7,47,.1),-.5,7,2.6,22,3.2,1.),t),seed=23,hk=.8,props=props)
@shot
def co(T):   # the whole street
    N=[('nico',-.2,45.7,'laugh'),('wren10',-1.2,46.4,'smile'),('dex10',.95,46.5,'laugh'),('gia10',1.95,47.2,'smirk'),('moss',-2.2,47.3,'laugh'),('biglen',2.9,48.4,'laugh')];A_=[]
    for j,(n,x,y,f) in enumerate(N):
        a=.10*j;up=D(rx=.26,rz=.92,ry=-.05,lx=-.26,lz=.88,ly=-.05) if n!='gia10' else D(rx=.30,ry=-.2,rz=.5);A_.append(Actor(n,[(0,D(turn=-x*7,hp=-4,lx=-.2,rx=.2,ly=-.2,ry=-.2,lz=.3,rz=.3)),(.30+a,dict(up,sq=1.05),2.6),(.72+a,D(rz=.66,lz=.62,sq=.96),2.4),(1.0+a,dict(up,sq=1.06),2.6),(1.42+a,D(rz=.7,lz=.6),2.4),(1.7+a,dict(up,sq=1.05),2.6)],[(0,'shock'),(.28+a,f)],((0,*FF),),seed=40+j,air=lambda p,t,x=x,y=y,a=a:dict(p,x=x,y=y,z=.30*abs(math.sin(max(0,t-.3-a)*5.4)))))
    return Cam('n_cback',A_,C((0,(-2.6,40.4,.8),(0,46.8,1.40),25,-4),(T,(2.4,40.0,1.5),(0,46.8,1.45),25,3)),post=lambda im,t,s:vig(over(hot(im),lambda c:sparks(c,t,60,21)),.35),seed=24,hk=1.5,blur=1.2)
@shot
def cp(T):   # Is that... locker boy?
    b=Actor('brock10',[(0,D(turn=0,bend=4,lx=-.16,ly=-.34,lz=.26,rx=.16,ry=-.34,rz=.26)),(.45,D(bend=16,hp=-6,ht=8),1.5),(1.35,D(bend=22,ht=-8,hr=6,hp=-10),1.3),(2.1,D(bend=0,hp=-8,sq=1.03,lx=-.40,rx=.40,lz=.12,rz=.12,ly=-.15,ry=-.15,hr=0,ht=0,shr=.04),2.4),(2.9,D(hr=-6,hp=-2),1.3)],[(0,'shock'),(.4,'sus'),(1.4,'worry'),(2.1,'shock'),(2.8,'scared')],((0,'claw','claw'),(2.05,'open','open')),seed=34,talk=[(.30,talk('brock',4.7,5.15)),(1.0,talk('brock',5.98,7.76))],air=P(-.05,.95))
    def post(im,t,s):
        k=flick(t);im=im*np.array([.80,.92,1.18])*k+im*(1-k)*.8
        if t>2.1:im=over(im,lambda c:pc(c,t))
        return vig(im,.48)
    pc=Shards((960,760),40,520,(10,22),6,2.1,1500,0.,('FFF2C8','F6E0A0','FFFFFF'),(110,30))
    return Cam('n_brA',[b],C((0,(-.55,-1.4,1.40),(-.05,1.6,1.66),29,2),(1.9,(-.10,-.7,1.42),(-.05,1.6,1.76),33,0),(T,(.05,-.45,1.44),(-.05,1.6,1.78),34,-3)),post=post,seed=25,hk=1.1,blur=1.5)
ORDER='c1 c2 c3 c4 c7 c8 c9 ca cb cc cd ce cf cg ch ci cj ck cl cm cn co'.split()
if __name__=='__main__':
    G.c.gc_mode='auto'   # let go of old buffers, or a long render eats all the memory
    for n in sys.argv[4:]:
        t0=time.time();T=DU[n];f=SH[n](T);N=round(T*FPS);m=0;hm=0
        for i in range(N):
            if (STEP>1 and i%STEP) or os.path.exists(f'{OUT}/{n}_{i:03d}.jpg'):
                [a.at(i/FPS) for a in f.acts+[b for b in f.back if not callable(b)]];continue
            im=grade(f.frame(i/FPS));hm=max(hm,f.S.hole);cv2.imwrite(f'{OUT}/{n}_{i:03d}.jpg',(im[...,::-1]*255).clip(0,255).astype(np.uint8),[1,97]);m+=1
        print(n,m,'unseen',round(hm,3),round((time.time()-t0)/max(1,m),2),flush=True)
