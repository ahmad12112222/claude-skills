"""Look frames for "You saved every hit": schoolframes.py OUT SCALE names"""
from midframes import *
F.clear()
NZ=np.random.default_rng(3)
def chalk(im,fig,s,amt=1.,extra=None,edge=1.):   # a drawing made of chalk dust hanging in the air: real line work of a posed figure
    e,tg,l=s.S.cam[:3],s.S.cam[3:6],s.S.cam[6];q=G.draw(fig,e,tg,l,ndc=s.N,rim=0,shadow=0,L=(0,-1,.2)).astype(np.float32);a=q[...,3]/255;lum=q[...,:3].max(-1)
    m=((lum<80)&(a>.6)).astype(np.uint8)*255;m=np.maximum(m,cv2.Canny(cv2.bilateralFilter(q[...,:3].astype(np.uint8),5,40,5),70,150));j=max(1,round(2.0*SC));m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*j+1,)*2)).astype(np.float32)/255;m=cv2.GaussianBlur(m,(0,0),1.*SC);S_=skia.Surface(W,H);c=S_.getCanvas();c.clear(0);c.scale(SC,SC)
    if extra:extra(c)
    m=np.maximum(m,S_.toarray(colorType=skia.kRGBA_8888_ColorType)[...,3]/255.);g=cv2.resize(NZ.random((H//2,W//2)).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR);g2=cv2.GaussianBlur(NZ.random((H,W)).astype(np.float32),(0,0),9*SC);g2=(g2-g2.min())/np.ptp(g2)
    k=m*np.clip((g-.10)*3.2,0,1)*np.clip(.70+g2*.7,0,1);far=cv2.GaussianBlur(m,(0,0),7*SC);dust_=((NZ.random((H//2,W//2))<.030).astype(np.float32));dust_=cv2.resize(dust_,(W,H),interpolation=cv2.INTER_NEAREST)*np.clip(far*5,0,1)*.75;glow=cv2.GaussianBlur(m,(0,0),12*SC)*.45;im=im*(1-cv2.GaussianBlur(a,(0,0),6*SC)[...,None]*.38)
    k=np.clip(k+dust_*(1-m),0,1)*amt;return im*(1-k[...,None])+k[...,None]*np.array([.97,.98,1.])+glow[...,None]*np.array([.5,.6,.9])*.5
def vig(im,k=.35,cx=960,cy=540):yy,xx=np.mgrid[:H,:W]/SC;d=np.hypot((xx-cx)/1150,(yy-cy)/760);return im*(1-k*np.clip(d-.35,0,1))[...,None]
def crowd(L):
    out=[]
    for i,x,y,t,m,p,g in L:out.append(Actor('x%d'%i,[(0,D(turn=t,**p))],[(0,m)],((0,*g),),seed=i,air=P(x,y),i=i))
    return out
IN=dict(sh=('2C2842','120E20'),tr=('4A4E66','282A44'))
hold=D(lx=-.10,ly=-.26,lz=.18,rx=.10,ry=-.26,rz=.18)
@fr('1_bully',.9)
def _():
    b=still('brock',.10,-.95,D(turn=4,lean=0,hp=4,lx=-.40,ly=.02,lz=.06,rx=.34,ry=-.14,rz=.34,lay=-.16,ray=.14,hr=5),'smirk',('fist','fist'),seed=1);d=still('dex',-.92,.05,D(turn=12,lx=-.20,rx=.12,ry=-.30,rz=.44,hr=-8,bend=6),'laugh',('relax','fist'),seed=2);g=still('gia',1.05,-.05,D(turn=-14,lx=-.26,ly=-.03,lz=.10,rx=.27,ry=-.02,rz=.10,hr=6),'sus',('fist','fist'),seed=3)
    c=[still(n,x,y,D(turn=tu,**p),m,g,seed=20+q) for q,(n,x,y,tu,m,p,g) in enumerate((
      ('lulu',-1.72,-.75,62,'scared',hold,('relax','relax')),('omari',-1.66,.95,50,'worry',D(lx=-.30,rx=.30),('relax','relax')),('amal',-1.72,2.0,56,'shock',D(rx=.10,ry=-.22,rz=.62,lx=-.26),('relax','open')),('kit',-1.62,3.2,40,'sus',{},('relax','relax')),('tobi',-1.55,4.6,30,'worry',{},('relax','relax')),
      ('priya',1.74,.75,-58,'scared',hold,('relax','relax')),('jay',1.62,1.75,-48,'worry',{},('relax','relax')),('sven',1.66,2.9,-40,'shock',{},('relax','relax')),('bex',1.58,4.1,-34,'sus',{},('relax','relax')),('lena',1.2,5.4,-14,'calm',{},('relax','relax')),
      ('juno',-.75,3.9,16,'worry',{},('relax','relax')),('zip',.62,4.6,-6,'calm',{},('relax','relax')),('remi',-.1,6.0,0,'smile',{},('relax','relax'))))]+crowd([(q,x,y,tu,'calm',{},('relax','relax')) for q,x,y,tu in((3,-1.3,6.4,20),(9,.9,7.2,-10),(12,-.5,8.0,180),(6,.35,8.8,5),(14,-1.1,9.6,15),(5,1.2,9.8,170))])
    return Shot('h_wide',c+[d,g,b],lambda t:(1.16,965,556,-1.5),seed=1,hk=.2,post=lambda im,t,s:vig(im,.35))
@fr('2_locker',.9)
def _():
    b=still('brock',1.18,3.88,D(turn=46,bend=16,lean=0,lx=-.10,ly=-.42,lz=.30,rx=.02,ry=-.44,rz=.30,hp=-4,law=0),'angry',('fist','fist'),seed=4);i=still('inky',1.62,3.42,D(turn=-60,hp=-4,lx=-.12,ly=-.22,lz=.34,rx=.12,ry=-.22,rz=.34,lap=30,rap=30,shr=.05),'scared',('claw','claw'),seed=5,z=.34,stage=1,dk=1.,**IN)
    return Shot('h_lock',[b,i],lambda t:(2.05,930,500,2.6),seed=4,hk=.2,post=lambda im,t,s:vig(im,.35))
@fr('3_hit',.9)
def _():
    b=still('brock',.93,3.97,D(turn=44,bend=14,tw=-14,lean=0,lt=-85,lx=.10,ly=-.47,lz=.42,rx=.40,ry=.06,rz=.20,hp=8,hr=-14,law=0),'angry',('fist','fist'),seed=6);i=still('inky',1.55,3.52,D(turn=-34,hr=20,ht=20,hp=-6,lean=0,lx=-.34,ly=-.14,lz=.24,rx=.32,rz=.14),'hurt',('claw','claw'),seed=7,stage=1,flow=1,**IN)
    def post(im,t,s):
        F_,hd=s.acts[1].B.at['head'];q=s.px(hd+F_@A(-.20,-.10,.15))
        def f(c):
            for n in range(26):
                an=n/26*6.283+.1*(n%3);d=V(math.cos(an),math.sin(an));r0=330+44*(n%3)
                if d[0]<-.25 and d[1]<.75:continue
                c.drawPath(taper([q+d*r0,q+d*(r0+210+130*((n*7)%4))],[3,13 if n%2 else 7]),fillp('FFFFFF'))
            st_=[(150 if n%2 else 68)*(1+.25*math.sin(n*2.3))*V(math.cos(n*.3927),math.sin(n*.3927))*.72 for n in range(16)];pp=poly([q+p for p in st_])
            for n in range(12):an=n*.9-1.2;d=V(math.cos(an),math.sin(an));p=q+d*(400+45*((n*5)%4));c.drawPath(ell(*p,9-(n%4)*1.6,9-(n%4)*1.6),fillp('241D38'))
        im=over(im,f);yy,xx=np.mgrid[:H,:W]/SC;return vig(im,.4)+(np.exp(-(np.hypot(xx-q[0],yy-q[1])/90)**2)*.45)[...,None]*np.array([1.,.92,.7])
    return Shot('h_lock',[b,i],lambda t:(2.35,905,455,-5),seed=6,hk=.2,post=post)
@fr('4_fact',.9)
def _():
    i=still('inky',-.62,-1.55,D(turn=36,ht=22,hp=-4,lx=-.17,ly=.10,lz=.04,rx=.17,ry=.10,rz=.04),'sus',seed=8,stage=2,**IN);bx_=still('bruna',.74,-1.05,D(turn=-74,bend=12,tw=24,lx=.10,ly=-.66,lz=.52,rx=.10,ry=-.24,rz=.44,lay=-.26,ray=.26,hp=4),'grit' if 0 else 'angry',('fist','fist'),seed=9)
    def pre(im,t,s):return im*np.array([.36,.38,.60])+.02
    def post(im,t,s):
        im=vig(im,.35);f=s.px((.20,-1.05,1.62))
        def ex(c):
            w=lambda a,b,k=7:c.drawLine(*a,*b,strk('FFFFFF',k))
            y=f[1]-150
            w((f[0]+150,y),(f[0]-40,y));w((f[0]-40,y),(f[0]-6,y-24));w((f[0]-40,y),(f[0]-6,y+24))
            T=skia.Font(skia.Typeface('DejaVu Sans',skia.FontStyle.Normal()),64);p=skia.Paint(Color=0xFFFFFFFF,AntiAlias=True);c.drawString('3,400 N',f[0]-90,y-46,T,p)
        return chalk(im,[bx_.at(t)],s,extra=ex)
    return Shot('h_wide',[i],lambda t:(1.50,985,590,1.),seed=8,hk=.2,pre=pre,post=post,rim=.2)
@fr('5_yard',.9)
def _():
    i=still('inky',0,.2,D(turn=8,lx=-.34,ly=-.06,lz=.50,rx=.34,ry=-.06,rz=.50,hp=-6),'smile',('open','open'),seed=12,stage=1,**IN);r=np.random.default_rng(8)
    B=[]
    for n in range(26):a=n/26*6.283+r.uniform(-.1,.1);d=r.uniform(.62,1.7);B.append(ball((d*math.cos(a)*1.5,.2-r.uniform(.0,.9),.95+d*math.sin(a)*.8),n*40))
    B=[b for b in B if min(float(x['v'][:,2].min()) for x in (b if isinstance(b,list) else [b]))>.02]
    def post(im,t,s):
        q=s.px((0,.2,1.0))
        def f(c):
            for n in range(30):an=n/30*6.283+.07;d=V(math.cos(an),math.sin(an));c.drawPath(taper([q+d*(430+60*(n%3)),q+d*(760+80*((n*7)%4))],[3,11 if n%2 else 6]),fillp('FFFFFF',.85))
        return vig(over(im,f),.25)
    return Shot('y_wide',[i],lambda t:(1.9,960,610,-3),props=lambda t:B,seed=12,hk=.2,post=post)
@fr('6_gym',.9)
def _():
    i=still('inky',-.55,.55,D(turn=20,lx=-.34,rx=.34,hp=-3,bend=-4),'calm',('fist','fist'),seed=13,stage=2,**IN);b=still('biglen',.50,.45,D(turn=-78,bend=20,hp=14,lx=.06,ly=-.30,lz=.18,rx=.0,ry=-.27,rz=.22),'shock',('fist','relax'),seed=14)
    q=[still('zip',1.35,.95,D(turn=-60,rx=.12,ry=-.26,rz=.32),'worry',('relax','relax'),seed=15),still('omari',2.05,1.35,D(turn=-60),'sus',('fist','fist'),seed=16),still('sven',2.75,1.75,D(turn=-60),'worry',('relax','relax'),seed=17),still('jay',-1.75,2.3,D(turn=40,lx=-.10,ly=-.25,lz=.50,rx=.10,ry=-.25,rz=.50),'shock',('claw','claw'),seed=18)]
    return Shot('h_gym',q+[b,i],lambda t:(1.45,1010,600,1.2),seed=13,hk=.2,post=lambda im,t,s:vig(im,.35))
@fr('7_car',.9)
def _():
    i=still('inky',-.55,-.9,D(turn=158,lx=-.36,rx=.36,law=-10,raw=14),'sus',('fist','fist'),seed=19,stage=3,**IN);C=car(.35,4.2,turn=-6,pitch=-2.)
    def post(im,t,s):
        L=[s.px((.35+x,2.35,.62)) for x in(-.58,.58)];yy,xx=np.mgrid[:H,:W]/SC;im=vig(im*np.array([.86,.84,.98]),.45)
        for q in L:
            d=np.hypot(xx-q[0],yy-q[1]);im=im+((np.exp(-(d/46)**2)*.85+np.exp(-(d/190)**2)*.20)*np.clip(1-s.a[...,0]*(xx<900)*.0,0,1))[...,None]*np.array([1.,.94,.72])+(np.exp(-((yy-q[1])/9)**2)*np.exp(-(np.abs(xx-q[0])/330))*.6)[...,None]*np.array([1.,.9,.7])
        return over(im,lambda c:streaks(c,t,*(L[0]+L[1])/2,n=40,a=.35,r0=560))
    return Shot('n_wide',[i],lambda t:(1.45,985,600,-3),props=lambda t:C if isinstance(C,list) else [C],seed=19,hk=.2,post=post,rim=.3)
@fr('8_site',.9)
def _():
    i=still('inky',-.35,-.6,D(turn=150,hp=-16,ht=-14,lx=-.40,ly=.02,lz=.05,rx=.40,ry=.02,rz=.05,law=-12,raw=12),'calm',('open','open'),seed=20,stage=3,k=1.1,**IN)
    m=still('moss',.62,-.15,D(turn=-34,hr=-8,rx=.29,ry=-.18,rz=.52,lx=-.27,ly=-.20,lz=.46),'shock',('open','open'),seed=21)
    def post(im,t,s):
        def f(c):
            r=np.random.default_rng(5)
            for n in range(26):x,y=r.uniform(900,1750),r.uniform(420,860);z=r.uniform(4,15);a=r.uniform(0,6);tr=poly([(x+z*math.cos(a+k*1.57),y+z*math.sin(a+k*1.57)*.8) for k in range(4)]);c.drawPath(tr,fillp(['C8B8B4','B8554A','E8DCDC'][n%3]));c.drawPath(tr,strk(INK,2.6))
        return vig(over(im,f),.25)
    return Shot('y_site',[m,i],lambda t:(1.18,985,565,-2),seed=20,hk=.2,post=post)
@fr('9_arena',.9)
def _():
    g=still('goliath',.75,6.0,D(turn=-8,bend=22,hp=-2,lx=-.88,ly=-.55,lz=.02,rx=.62,ry=-.66,rz=.70,lax=-.30,rax=.30),'calm',('fist','fist'),seed=10,k=2.05,z=1.0);i=still('inky',-1.35,3.6,D(turn=140,lx=-.38,rx=.38,lax=-.08,rax=.08),'calm',('fist','fist'),seed=11,stage=4,k=1.18,z=1.0,**IN)
    def pre(im,t,s):
        def f(c):
            for x0,x1,cl in((180,620,'FFF2C8'),(560,840,'C8D8FF'),(1380,1080,'FFF2C8'),(1760,1330,'C8D8FF')):
                for w,a in((1.,.10),(.6,.12)):c.drawPath(poly([(x0-26,-20),(x0+26,-20),(x1+210*w,1080),(x1-210*w,1080)]),fillp(cl,a))
        return over(im,f)
    def post(im,t,s):
        w=np.clip((im[...,0]-im[...,2]-.20)*4,0,1)*(im[...,0]>.74)*s.a[...,0];k=w[...,None];o=im*np.array([.94,.92,1.])+k*np.array([.35,.16,0.])
        for r,a in((14,.7),(60,.8),(170,.7)):o=o+cv2.GaussianBlur((k*np.array([1.,.50,.16])).astype(np.float32),(0,0),r*SC)*a
        def f(c):
            r=np.random.default_rng(4)
            for n in range(80):x,y=r.uniform(100,1850),r.uniform(60,1040);z=r.uniform(1.5,5);c.drawPath(ell(x,y,z,z*1.6,20),fillp(['FFB04A','FF7A2E','FFE08A'][n%3]))
        return vig(over(o,f),.45)
    return Shot('n_aren',[g,i],lambda t:(1.06,960,540,-2.),seed=10,hk=.2,pre=pre,post=post,rim=.24,rainy=False)
def flakes(n,seed,cols=('FFFFFF',),y=(0,1080),z=(3,11)):
    def f(c):
        r=np.random.default_rng(seed)
        for i in range(n):x,q,w=r.uniform(0,1920),r.uniform(*y),r.uniform(*z);c.drawPath(ell(x,q,w,w*.8),fillp(cols[i%len(cols)]))
    return f
@fr('10_mountain',.9)
def _():
    i=still('inky',-.55,.1,D(turn=150,hp=-10,lx=-.36,rx=.36,law=-10,raw=14),'calm',('fist','fist'),seed=30,stage=3,**IN)
    return Shot('y_mount',[i],lambda t:(1.16,1010,555,-2),seed=30,hk=.2,post=lambda im,t,s:vig(over(im,flakes(70,3)),.2))
@fr('11_flat',.9)
def _():
    n=still('nico',.52,-.35,D(turn=-52,hp=-10,lx=-.24,rx=.02,ry=-.40,rz=.36),'laugh',('relax','fist'),seed=31);i=still('inky',-.30,-.45,D(turn=52,hp=10,bend=8,rx=.30,lx=.02,ly=-.44,lz=.26),'smile',('fist','relax'),seed=32,stage=4,k=1.12,**IN)
    return Shot('h_flat',[n,i],lambda t:(1.42,960,600,0),seed=31,hk=.2,post=lambda im,t,s:vig(np.clip(im,0,1)**.80*np.array([1.05,1.,.95]),.22))
@fr('12_market',.9)
def _():
    d=still('dex10',-.55,.05,D(turn=50,hr=-14,bend=16,lx=.06,ly=-.48,lz=.40,rx=.16,ry=-.24,rz=.30),'angry',('fist','fist'),seed=33);i=still('inky',.42,.10,D(turn=30,hr=22,hp=6,lx=-.30,rx=.14,ry=-.40,rz=.22),'calm',('relax','point'),seed=34,stage=4,k=1.12,flow=1,**IN);c=[still(*a,seed=60+k) for k,a in enumerate((('lulu',1.55,1.6,D(turn=-40),'shock',R_),('omari',-1.5,2.2,D(turn=40),'worry',R_),('tobi',1.35,3.0,D(turn=-30),'laugh',R_)))]
    def post(im,t,s):
        F_,hd=s.acts[-1].B.at['head'];b=s.px(hd+A(0,0,-.35))
        def f(c):
            r=np.random.default_rng(2)
            for n in range(9):   # his fists are everywhere at once
                p=b+V(-150+r.uniform(-60,150),r.uniform(-190,190));
                for k in range(4):c.drawPath(taper([p+V(-250-40*k,(k-1.5)*16+r.uniform(-20,20)),p+V(-40,(k-1.5)*12)],[1,6]),fillp('F6F2FF',.8))
                z=r.uniform(26,44);sp=poly([p+(z if m%2 else z*.42)*V(math.cos(m*.524),math.sin(m*.524)) for m in range(12)]);c.drawPath(sp,fillp('FFE9A8'));c.drawPath(sp,strk(INK,4))
        return vig(over(im,f),.35)
    return Shot('n_mark',c+[d,i],lambda t:(1.42,960,590,-3),seed=33,hk=.2,post=post,rainy=False,rim=.2)
@fr('13_trains',.9)
def _():
    g=still('gia10',.52,-.45,D(turn=-30,lean=0,hr=6,hp=-4,lx=-.36,rx=.08,ry=-.34,rz=.30,law=-14,raw=14),'smirk',('fist','fist'),seed=35);i=still('inky',-.98,-.35,D(turn=38,lx=-.36,rx=.36),'calm',('fist','fist'),seed=36,stage=4,k=1.15,**IN)
    return Shot('n_train',[i,g],lambda t:(1.32,905,585,-2),seed=35,hk=.2,rim=.3,post=lambda im,t,s:vig(im,.35))
@fr('14_roof',.9)
def _():
    w=still('wren10',.62,-.35,D(turn=-46,hp=-10,lx=-.12,ly=-.26,lz=.18,rx=.08,ry=-.36,rz=.40),'worry',('relax','point'),seed=37);i=still('inky',-.40,-.25,D(turn=44,hp=12,lx=-.38,rx=.14,ry=-.32,rz=.24),'worry',('fist','open'),seed=38,stage=4,k=1.12,**IN)
    return Shot('d_roof',[w,i],lambda t:(1.30,960,580,0),seed=37,hk=.2,post=lambda im,t,s:vig(im,.25))
@fr('15_under',.9)
def _():
    g=still('goliath',.55,8.2,D(turn=0,bend=26,hp=-2,lx=-.86,ly=-.42,lz=.10,rx=.86,ry=-.46,rz=.12),'calm',('fist','fist'),seed=39,k=2.5);b=still('brock10',-.95,-.7,D(turn=150,lx=-.44,rx=.44),'smirk',('fist','fist'),seed=40);w=still('wren10',.95,-.85,D(turn=-26,hr=24,hp=-6,lx=-.10,ly=-.26,lz=.36,rx=.10,ry=-.26,rz=.36),'scared',('claw','claw'),seed=41)
    def post(im,t,s):
        yy,xx=np.mgrid[:H,:W]/SC;q=s.px((.55,8.2,3.0));k=(np.clip((im[...,0]-im[...,2]-.30)*3,0,1)*(im[...,0]>.42)*s.a[...,0]*(np.hypot(xx-q[0],(yy-q[1])*.8)<215))[...,None];o=im*np.array([.92,.88,1.])+k*np.array([.5,.22,0.])
        for r_,a in((12,.8),(60,.8),(180,.6)):o=o+cv2.GaussianBlur((k*np.array([1.,.42,.12])).astype(np.float32),(0,0),r_*SC)*a
        return vig(over(o,flakes(70,9,('FFB04A','FF7A2E'),z=(1.5,4))),.55)
    return Shot('n_under',[g,b,w],lambda t:(1.16,960,560,-2),seed=39,hk=.2,post=post,rainy=False,rim=.3)
R_=('relax','relax')
if __name__=='__main__':
    for n in sys.argv[4:]:
        f,t=F[n];s=f();im=s.frame(0);im=s.frame(t);cv2.imwrite(f'{OUT}/{n}.png',(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8));print(n,flush=True)
