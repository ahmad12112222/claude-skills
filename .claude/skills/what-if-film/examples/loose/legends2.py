"""Our own take: every legend has become the thing it haunts.  Each one wears a strip of the stone statue's red bib."""
from legends import *
import legends as _l
from legends import _flat,_curl,_mp
LEG.clear();GOLD=('F2C14E','A8702A');WH=('F6F4FF','A29CCC');BONE=('F0E8DA','9C90B4')
def T3(P,L=()):P.L=list(L);return P
def ball(c,r,cols,bn=['head'],line=.8,**k):return Part(lambda p:np.linalg.norm(p-A(*c),axis=1)-r,tuple(x-r*1.3 for x in c),tuple(x+r*1.3 for x in c),r/6.5,bn,cols,line,**k)
def tie(b,cols=RED):b['tie']=cols;return b
_TB=None
def band(s,k):   # the red strip on the left wrist
    global _TB
    if _TB is None:
        _TB=[tubes([([(0,math.sin(a)*.040,math.cos(a)*.040) for a in np.linspace(0,6.283,14)],[.017]*2,.35)],['x'],RED,.8,k=3,out=(0,0,0)),tubes([([(0,-.03,-.03),(.01,-.05,-.09),(-.01,-.04,-.16)],[.010,.016,.006],.3),([(0,-.03,-.03),(-.03,-.06,-.08),(-.05,-.05,-.13)],[.010,.015,.005],.3)],['x'],RED,.8)]
    sh,E,h=s.arms['l'];d=(h-E)/np.linalg.norm(h-E);y=np.cross(A(0,0,1),d);y/=np.linalg.norm(y)+1e-6;z=np.cross(d,y);R=np.stack([d,y,z],1);u=s.b.get('tier',1.)
    return [put(q,R,h-d*.055*k,k*u) for q in _TB]
_p1=Body.pose
def _pz(s,p,g=('relax','relax'),face=None,scale=1.,extra=None,sway=(0.,0.)):
    o=_p1(s,p,g,face,scale,extra,sway);return o+band(s,scale) if s.b.get('tie') else o
Body.pose=_pz
ZIPO=[1.]   # how far the zip is open
@legend
def slit():   # THE SEAMSTRESS.  Her smile is a zip.  Silver bob, pins, tape measure, tailor's shears
    co=('2E2A56','120E2C');sk=('F0E2EC','A088B8');si=('E4E6F6','9498C8');b0=D(m=.80,H=.52,sw=.185,hw=.120,neck=.085,Lu=.335,Ll=.325,Lt=.52,Ls=.52,hk=1.06);bb=dict(BASE,**b0);l=1.08
    def cp(c,n,H,k):   # a jacket still being made: chalk marks and tacking
        c.drawPath(poly([(-.055,n-.10),(.055,n-.10),(0,-H*.46)]),fillp('D8223A'))
        for s in(-1,1):p=poly([(s*.045,n-.07),(s*.135,n+.050),(s*.080,n+.080),(s*.110,n+.125),(s*.004,-H*.44)]);c.drawPath(p,fillp('F2C14E' if s>0 else '2E2A56'));c.drawPath(p,strk(INK,.0042))
        for P in([(.15,n),(.13,-H*.5),(.16,-.02)],[(-.15,n),(-.13,-H*.5),(-.16,-.02)],[(-.19,-H*.30),(0,-H*.26),(.19,-H*.30)]):
            q=resamp(P,34);[c.drawLine(*map(float,q[i]),*map(float,q[i+1]),strk('F6F4FF',.0036)) for i in range(0,33,2)]
        k([(0,-H*.44),(.004,.12)],.006)
    CP['slit']=cp
    def zipm(c,L,Y):
        x=np.linspace(-1,1,41);w=.071;my=Y(.030);cv=lambda u:my-.036*np.abs(u)**1.8;op=lambda u:.0195*ZIPO[0]*np.clip(1-(u/(.66+.10*max(0,ZIPO[0]-1)))**2,0,1)**.8;U_=[(u*w,cv(u)-op(u)*.55) for u in x];D_=[(u*w,cv(u)+op(u)) for u in x]
        c.drawPath(poly(U_+D_[::-1]),strk('4A3A8C',.0165));c.drawPath(poly(U_+D_[::-1]),strk(INK,.0085));c.drawPath(poly(U_+D_[::-1]),fillp('0A0612'))
        c.save();c.clipPath(poly(U_+D_[::-1]),skia.ClipOp.kIntersect,True);g=R_(6)
        for i in range(15):   # a mouth full of pins
            u=(i+.5)/15*1.24-.62;X=u*w;y=cv(u)+op(u)*.9 if i%2 else cv(u)-op(u)*.5;s=-1 if i%2 else 1;e=y+s*op(u)*g.uniform(.8,1.2);c.drawLine(X,y,X+g.uniform(-.002,.002),e,strk('DCE4FA',.0022));c.drawPath(ell(X,y+s*.0012,.0024,.0024),fillp(['D8223A','F2C14E','4AC8E8'][i%3]))
        c.restore()
        for i in range(27):   # brass teeth, both sides
            u=(i+.5)/27*2-1;X=u*w
            for y in(cv(u)-op(u)*.55-.0024,cv(u)+op(u)+.0024):r=skia.Rect.MakeLTRB(X-.0016,y-.0031,X+.0016,y+.0031);c.drawRect(r,fillp('FFD86A'));c.drawRect(r,strk('5A3018',.0007))
        px,py=.050,cv(.70);c.drawPath(ell(px,py,.0062,.0075),fillp('FFD86A'));c.drawPath(ell(px,py,.0062,.0075),strk(INK,.0016));r=skia.Rect.MakeLTRB(px-.0038,py+.006,px+.0038,py+.030);c.drawRoundRect(r,.003,.003,fillp('FFD86A'));c.drawRoundRect(r,.003,.003,strk(INK,.0016))
        for P in([(-.052,Y(.150)),(-.040,Y(.128)),(-.047,Y(.082)),(-.036,Y(.066))],):   # a mended seam down one eye
            L(P,.0028);q=resamp(P,9);[L([(q[i][0]-.0065,q[i][1]-.0015),(q[i][0]+.0065,q[i][1]+.0015)],.0020,1.,'D8223A') for i in range(1,8)]
        L([(.012,Y(.128)),(.034,Y(.140)),(.060,Y(.134))],.0040);L([(-.012,Y(.130)),(-.030,Y(.139)),(-.056,Y(.130))],.0040)
    g=R_(3);H_=[]
    for a in np.linspace(-178,178,31):
        fr=abs(a+18)<36;s=np.sign(a);H_.append(([skull(l,a*.4-14,82,1.05),skull(l,a*.95,46,1.17),skull(l,a,12,1.24)]+([] if fr else [(math.sin(math.radians(a))*.120,.02-math.cos(math.radians(a))*.122,.05),(math.sin(math.radians(a))*.108,.015-math.cos(math.radians(a))*.106,-.028+g.uniform(-.006,.006))]),[.010,.0165,.004] if fr else [.010,.0185,.0190,.0190,.006],.55))
    hs=[tubes(H_[i::1],['head'],si,.75) for i in(0,)];rs=tubes([([skull(l,20,80,1.10),skull(l,44,44,1.24),skull(l,58,10,1.30),(.108,-.050,.03),(.100,-.052,-.05)],[.008,.0150,.0150,.012,.001],.5)],['head'],RED,.75);cpH=Part(lambda p:cap(p,.012,l,.190),(-.11,-.11,.02),(.11,.15,.30),.005,['head'],si,.8)
    ndl=tubes([([(-.16,.05,.30),(.13,.02,.21)],[.0035,.0035]),([(-.10,.11,.33),(.05,-.01,.24)],[.003,.003])],['head'],('DCE4FA','7A86BC'),.6);nb_=[ball((-.165,.052,.302),.016,GOLD),ball((-.104,.113,.333),.014,('4AC8E8','1E6A9A'))]
    sk_=cloth([(.06,.156,.122),(-.16,.180,.150),(-.60,.150,.135),(-.66,.150,.135)],['hips','skirt'],co,.0,12,.0,3,1,sk_w(.66));hem=cloth([(-.63,.156,.141),(-.70,.162,.147)],['skirt'],RED,.5,24,.004,12,3,m=6);tp=tubes([([(-.10,-.085,.535),(-.095,-.150,.40),(-.10,-.150,.20),(-.085,-.16,.0),(-.10,-.17,-.16)],[.015]*5,.12),([(.10,-.085,.535),(.10,-.150,.42),(.11,-.150,.26),(.10,-.155,.10)],[.015]*4,.12),([(-.10,-.085,.535),(-.075,.03,.585),(0,.075,.595),(.075,.03,.585),(.10,-.085,.535)],[.015]*5,.2)],['chest'],('FFE07A','C08A2E'),.8);ps=[Part(lambda p:np.maximum(elp(p,(0,0,0),(.05,.05,.045)),-9),(-.07,-.07,-.06),(.07,.07,.06),.007,['x'],RED,.9)]
    pn=[ps[0]]+[tubes([([(x*.02,-.02,.02*z),(x*.06,-.05,.06*z+.03)],[.002,.002]) for x,z in((-1,.5),(0,1),(1,.6),(.5,-.2),(-.6,-.1))],['x'],('DCE4FA','7A86BC'),.4),Part(lambda p:np.minimum.reduce([np.linalg.norm(p-A(x*.06,-.05,.06*z+.03),axis=1)-.0085 for x,z in((-1,.5),(0,1),(1,.6),(.5,-.2),(-.6,-.1))]),(-.09,-.08,-.03),(.09,-.03,.12),.0035,['x'],GOLD,.5)]
    b=person('slit',sk,b0,co,q=D(ghost=D(eye='slitp',glow='FFF2B0',es=.98,mouth='none',seed=5,drip=0,cracks=0,brow=0,smudge='6A4A9A',mark=zipm),long=l,jaw=.84,chin=.74),hair_=[cpH]+hs+[rs,ndl]+nb_,leg_=bare_leg(bb,('3A2A5A','1A1236')),ft=shoe(.98,[RED,('4A0C22','2A0614')],.9),extra=[sk_,hem,tp],nr=.031);b['gh']=1.5;b['nail']=RED
    st=('DCE4FA','7A86BC');B=raw(*_flat([(0,-.022),(.10,-.040),(.50,-.044),(.86,-.004),(.10,.018),(0,.020)],.010),['x'],st,.9);hd=tubes([([(0,0,0),(-.10,0,.02),(-.16,0,.045)],[.015,.014,.014]),([(-.16,0,.045),(-.24,0,.105),(-.34,0,.100),(-.37,0,.035),(-.31,0,-.010),(-.22,0,.0),(-.16,0,.045)],[.016]*7)],['x'],GOLD,.9,out=(0,5,0));sc=Part(lambda p:np.maximum(np.linalg.norm(p,axis=1)-.024,np.abs(p[:,1])-.020),(-.03,-.03,-.03),(.03,.03,.03),.004,['x'],RED,.6)
    def post(s,k,p,g):
        sh,E,h=s.arms['l'];d=(h-E)/np.linalg.norm(h-E);o=[put(q,s.R0_,h-d*.06*k+A(0,0,.035)*k,k) for q in pn]
        if p.get('noprop'):return o
        h,F=s.at['hands']['r'];M=F@A(.075,-.03,0)*k+h;ax=np.array(p.get('sd',(.55,-.35,.80)),float);ax=s.R0_@(ax/np.linalg.norm(ax));sd=np.cross(ax,s.R0_@A(0,1,0));sd/=np.linalg.norm(sd);yy=np.cross(sd,ax);an=math.radians(p.get('cut',17));k=k*p.get('sz',1.);pv=M+ax*.30*k
        for q in(1,-1):a=ax*math.cos(an)+sd*math.sin(an)*q;z=np.cross(a,yy);R=np.stack([a,yy,z],1)@np.diag([1,1,q]).astype(float);o+=[_mp(put(B,R,pv+yy*.006*q*k,k),q),_mp(put(hd,R,pv,k),q)]
        return o+[put(sc,np.stack([ax,yy,np.cross(ax,yy)],1),pv,k)]
    b['post']=post;return tie(b)
@legend
def crawler():   # LAST TRAIN.  Half a station master.  A headlamp for a face, and rails for a spine
    co=('24407A','0E1A42');me=('8A94C0','3E4478');b0=D(m=1.02,H=.50,sw=.225,hw=.125,neck=.055,Lu=.37,Ll=.38,Lt=.30,Ls=.30,hk=1.20);bb=dict(BASE,**b0);l=1.02
    def cp(c,n,H,k):
        for s in(-1,1):p=poly([(s*.03,n-.08),(s*.10,n+.04),(s*.06,n+.10),(0,n+.12)]);c.drawPath(p,fillp('F2C14E'));c.drawPath(p,strk(INK,.004));[(c.drawPath(ell(s*.062,-H*z,.012,.012),fillp('FFD86A')),c.drawPath(ell(s*.062,-H*z,.012,.012),strk(INK,.003))) for z in(.66,.48,.30,.12)]
        k([(0,n+.1),(.003,.12)],.005);c.drawRect(skia.Rect.MakeLTRB(-.3,-H*.03,.3,H*.06),fillp('F2C14E'))
    CP['crawler']=cp
    lamp=[Part(lambda p:np.maximum(np.maximum(np.hypot(p[:,0],p[:,2]-.108)-.078,np.abs(p[:,1]+.090)-.040),-np.maximum(np.hypot(p[:,0],p[:,2]-.108)-.060,p[:,1]+.105)),(-.10,-.15,.01),(.10,-.03,.21),.0050,['head'],GOLD,1.1),Part(lambda p:elp(p,(0,-.100,.108),(.061,.020,.061)),(-.08,-.14,.03),(.08,-.06,.19),.0050,['head'],('FFFBD8','FFE89A'),.5,gloss=.0),Part(lambda p:np.maximum(np.minimum.reduce([np.abs(p[:,0]-x)-.0040 for x in(-.030,0,.030)]),np.maximum(np.hypot(p[:,0],p[:,2]-.108)-.070,np.abs(p[:,1]+.132)-.004)),(-.08,-.145,.03),(.08,-.12,.19),.0032,['head'],('2A2440','100C1E'),.4)]
    grl=Part(lambda p:np.maximum(U(.01,bx(p,(0,-.062,.006),(.058,.052,.030),.012)),-9),(-.08,-.13,-.04),(.08,.0,.05),.005,['head'],('1A1230','0A0612'),1.);tt=tubes([([(x*.86,-.108,.032),(x,-.128,.004),(x*1.12,-.150+abs(x)*.3,-.040)],[.0075,.0085,.0008]) for x in np.linspace(-.050,.050,9)],['head'],BONE,.8,k=4,out=(0,3,0))
    hat=[Part(lambda p:U(.006,np.maximum(np.hypot(p[:,0]/1.0,(p[:,1]-.020)/1.12)-.097,np.abs(p[:,2]-.205)-.024),elp(p,(0,.02,.245),(.130,.145,.030))),(-.16,-.16,.15),(.16,.20,.30),.0055,['head'],co,1.1),Part(lambda p:np.maximum(np.maximum(np.hypot(p[:,0]/1.0,(p[:,1]-.020)/1.12)-.101,np.abs(p[:,2]-.192)-.011),-9),(-.13,-.13,.17),(.13,.16,.22),.005,['head'],GOLD,.7),Part(lambda p:np.maximum(np.abs(elp(p,(0,-.055,.178),(.092,.092,.030)))-.004,np.maximum(p[:,2]-.186,p[:,1]+.055)),(-.12,-.17,.13),(.12,-.03,.21),.0045,['head'],('1A1630','0A0816'),1.),tubes([([(math.sin(a)*.028,-.128+.0*a,.246+math.cos(a)*.022) for a in np.linspace(0,6.283,10)],[.004,.004]),([(-.02,-.13,.232),(.02,-.13,.232)],[.004,.004])],['head'],GOLD,.6)]
    T=[]   # two rails and their sleepers, bent like a tail
    pth=lambda u:np.array([.10*math.sin(u*4.2),.04+.18*u,.02-.66*u]);R1=[pth(u) for u in np.linspace(0,1,9)]
    for s in(-1,1):T.append(([p+A(s*(.055-.022*i/8),0,0) for i,p in enumerate(R1)],[.014,.014,.012,.004]))
    SL=[([p-A(.095-.035*u,-.012,0),p+A(.095-.035*u,.012,0)],[.016,.016],.6) for u in np.linspace(.12,.92,9) for p in[pth(u)]]
    rg=cloth([(.06,.158,.126),(-.10,.172,.138),(-.26,.150,.130)],['hips','skirt'],co,.75,10,.012,6,9,sk_w(.36));sp=tubes([([(s*.03,.05,-.05),(s*.09,.10,-.22),(s*.05,.12,-.40)],[.006,.006,.001]) for s in(-1,1)],['hips','skirt'],RED,.5,w=sk_w(.5))
    b=person('crawler',('8E96BE','464C80'),b0,co,q=D(blank=1,long=l),hair_=lamp+[grl,tt]+hat,extra=[tubes(T,['hips','skirt'],me,.9,w=sk_w(.6),k=4),tubes(SL,['hips','skirt'],('9A6A4A','4E2E3A'),.8,w=sk_w(.6),k=2),rg,sp],leg_=lambda s:[],ft=[],arm_=lambda s:[sleeve(bb,.66,.064,.052,co,1.,.006,s),cuff(.60,.67,.056,.058,GOLD,s,.0,.37)],nr=.05);b['gh']=1.6;b['hs']=WH;return tie(b)
@legend
def toilet():   # NUMBER THREE.  Her face is the bathroom mirror, and her hair never stops running
    wa=('4AC0F0','1E62B0');w2=('B8F0FF','5AA8E0');b0=D(m=.74,H=.36,sw=.130,hw=.100,neck=.045,Lu=.215,Ll=.205,Lt=.30,Ls=.29,hk=.86,fk=.92,hdk=1.24);bb=dict(BASE,**b0);l=.92;co=('FFD23E','C07A2A');sk=('C8DCF2','6E88C4')
    def cp(c,n,H,k):   # a yellow raincoat, buttoned wrong
        k([(.012,n),(.0,-H*.5),(.014,.12)],.005)
        for i,z in enumerate((.80,.58,.36,.14)):r=skia.Rect.MakeLTRB(-.026,-H*z-.009,.026,-H*z+.009);c.drawRoundRect(r,.008,.008,fillp('D8223A'));c.drawRoundRect(r,.008,.008,strk(INK,.003))
        stains(c,H,5,'E89A2E',4,.8)
    CP['toilet']=cp;g=R_(9)
    cr=[(.012,.092)];SP=[(math.cos(a)*.085,.105+math.sin(a)*.105) for a in np.linspace(0,6.283,10)[:-1]+.2]
    def mk(c,L,Y):
        c.drawPaint(fillp('8AB4E8'));o=(.014,Y(.098));P=[(math.cos(a)*.115,Y(.112)+math.sin(a)*.135) for a in np.linspace(0,6.283,10)[:-1]+.25];cl=['A8D4F6','7AA6E0','C8ECFF','6A92D4','96C4F0','DCF6FF','80AEE6','B4E0FA','729CDA']
        for i in range(9):c.drawPath(poly([o,P[i],P[(i+1)%9]]),fillp(cl[i]))
        for s,dx,dy in((-1,-.003,.003),(1,.005,-.004)):   # what's looking back isn't in the room
            x,y=s*.034+dx,Y(.108)+dy;c.drawPath(ell(x,y,.0225,.0250),fillp('0A0612'));[c.drawPath(ell(x,y,r,r),fillp('FF4A5E',a)) for r,a in((.0125,.3),(.0085,.6))];c.drawPath(ell(x,y,.0052,.0052),fillp('FFFFFF'));c.drawPath(taper(resamp([(x-.006,y+.02),(x-.007,y+.04),(x-.005,y+.055)],8),[.006,.004,.0004]),fillp('0A0612'))
        M=spline([(-.036,Y(.046)),(0,Y(.032)),(.036,Y(.049)),(.022,Y(.014)),(0,Y(.008)),(-.024,Y(.016))],True,.8);c.drawPath(M,fillp('0A0612'));[c.drawPath(poly([(x-.004,Y(.034+.25*abs(x))),(x+.004,Y(.034+.25*abs(x))),(x,Y(.022))]),fillp('FFFFFF')) for x in np.linspace(-.024,.024,6)]
        for p in P:c.drawLine(*o,*p,strk('FFFFFF',.0030));c.drawLine(o[0]+.001,o[1]+.0015,p[0]+.001,p[1]+.0015,strk('2A3A7A',.0012))
        for r in(.030,.062):c.drawPath(poly([(o[0]+math.cos(a)*r*g.uniform(.8,1.2),o[1]+math.sin(a)*r*g.uniform(.8,1.2)) for a in np.linspace(0,6.283,10)[:-1]+.25]),strk('2A3A7A',.0011))
        c.drawPath(poly([(-.070,Y(.18)),(-.045,Y(.205)),(-.075,Y(.12)),(-.085,Y(.13))]),fillp('FFFFFF',.7))
    mir=Part(lambda p:np.maximum(elp(p,(0,-.080,.108),(.094,.30,.118)),np.abs(p[:,1]+.085)-.010),(-.11,-.11,-.02),(.11,-.06,.24),.0045,['head'],('A8D4F6','6A92D4'),.6,face='human');fr=tubes([([(math.sin(a)*.099,-.090,.108+math.cos(a)*.123) for a in np.linspace(0,6.283,20)],[.0125]*2)],['head'],GOLD,1.,k=3,out=(0,-5,.1))
    H_=[];Q=[]
    for i,a in enumerate(np.linspace(-150,150,20)):
        x=math.sin(math.radians(a));y=-math.cos(math.radians(a));lo=g.uniform(-.42,-.20);f=abs(a)<48
        if f:continue
        P=[skull(l,a*.4,84,1.08),skull(l,a,44,1.24),(x*.128,.02+y*.126,.10),(x*.135+.018*math.sin(i),.02+y*.13,-.05),(x*.14-.018*math.sin(i*1.7),.03+y*.13,lo*.6),(x*.145,.03+y*.13,lo)];(Q if i%3==1 else H_).append((P,[.012,.020,.021,.019,.017,.024 if i%2 else .003],.7))
    H_+=[([skull(l,a*.3,84,1.10),skull(l,a,58,1.26),(math.sin(math.radians(a))*.115,-.095,.205)],[.012,.019,.010],.6) for a in np.linspace(-60,60,6)]
    pud=[raw(*(lambda p:(p.v,p.n,p.f))(cloth([(.012,.02,.02),(.012,.30,.22),(.002,.42,.30)],['x'],wa,.0,9,.035,5,3,n=80,m=8)),['x'],wa,.6)]
    dr=Part(lambda p:np.minimum.reduce([elp(p,(x,y,z),(.013,.013,.021)) for x,y,z in((.22,-.05,.34),(-.21,-.06,.52),(-.27,.02,.22),(.25,.04,.68))]),(-.31,-.10,.17),(.29,.09,.73),.0052,['x'],w2,.7)
    sk_=cloth([(.03,.122,.104),(-.10,.170,.150),(-.22,.215,.195)],['hips','skirt'],co,.0,18,.004,6,2,sk_w(.30))
    b=person('toilet',sk,b0,co,q=D(ghost=D(eye='none',mouth='none',nose=0,cracks=0,hollow=0,mark=mk),long=l,jaw=.9,chin=.7,nose=.3),hair_=[mir,fr,Part(lambda p:cap(p,.018,l,.20),(-.12,-.12,.02),(.12,.16,.29),.0050,['head'],wa,.9),tubes(H_,['head'],wa,.8),tubes(Q,['head'],w2,.8)],arm_=lambda s:[sleeve(bb,.36,.056,.062,co,1.,.005,s)],leg_=bare_leg(bb,sk),ft=[Part(lambda p:np.maximum(U(.02,cone(p,(0,.012,-.03),(0,.012,.10),.046,.056),elp(p,(0,-.07,-.050),(.048,.095,.042)),elp(p,(0,.02,-.05),(.046,.06,.045))),-(p[:,2]+.080)),(-.07,-.19,-.09),(.07,.09,.17),.0055,['foot'],RED,1.)],extra=[sk_],nr=.026);b['gh']=1.15
    b['head']=b['head'][1:]
    b['post']=lambda s,k,p,g_:[put(q,s.R0_,s.root_*A(1,1,1),k) for q in pud+[dr]];return tie(b,WH)
@legend
def longneck():   # MRS NOSY.  Curlers, apron, slippers.  She doesn't need to come to the window
    co=('FF8AA8','A83E78');sk=('E8D8C8','9A7A96');b0=D(m=.98,H=.46,sw=.175,hw=.150,belly=.045,neck=1.02,Lu=.29,Ll=.27,Lt=.40,Ls=.38,hk=1.,hdk=1.08);bb=dict(BASE,**b0);l=1.02;H=.46
    def cp(c,n,H,k):
        c.drawPath(poly([(-.10,-H*.80),(.10,-H*.80),(.15,.16),(-.15,.16)]),fillp('F6F4FF'));c.drawPath(poly([(-.10,-H*.80),(.10,-H*.80),(.15,.16),(-.15,.16)]),strk(INK,.004));[c.drawPath(ell(x,y,.011,.011),fillp('4AC8B8')) for x in np.linspace(-.24,.24,9) for y in np.linspace(-H*1.1,.1,8) if abs(x)>.13+.0*y]
        r=skia.Rect.MakeLTRB(-.055,-H*.34,.055,-H*.10);c.drawRoundRect(r,.01,.01,fillp('4AC8B8'));c.drawRoundRect(r,.01,.01,strk(INK,.004));[c.drawLine(s*.045,-H*.80,s*.085,n-.05,strk(INK,.024)) for s in(-1,1)];[c.drawLine(s*.045,-H*.80,s*.085,n-.05,strk('F6F4FF',.017)) for s in(-1,1)]
    CP['longneck']=cp;N=b0['neck'];nz=H+N;P=[(0,.02,H*.90),(0,.015,H+.04),(.10,-.02,H+N*.20),(.16,.06,H+N*.42),(.0,.12,H+N*.58),(-.12,.03,H+N*.72),(-.07,-.01,H+N*.88),(0,.004,nz),(0,.012,nz+.05)]
    nk=tubes([(P,[.060,.042,.040,.040,.040,.040,.038,.036,.036])],['chest','head'],sk,1.1,sg=14,k=8,w=two(2,H+N*.72,.40),out=(0,5,0));cl=ball((0,0,0),.03,GOLD);Q=smooth(P[1:-1],8);rn=[]
    for i in range(6,len(Q)-3,5):
        d=Q[i+1]-Q[i];d/=np.linalg.norm(d);u=np.cross(d,A(0,1,0));u/=np.linalg.norm(u);v=np.cross(d,u);rn.append(([Q[i]+(u*math.cos(a)+v*math.sin(a))*.041 for a in np.linspace(.2,2.9,7)],[.0004,.0042,.0004]))
    fold=tubes(rn,['chest','head'],(sk[1],sk[1]),.0,k=3,w=two(2,H+N*.72,.40));C_=[];zt=lambda y:(.158+.083*math.sqrt(max(0,1-((y-.02)/.097)**2)))*l+.022
    for y,w_ in((-.062,.052),(.000,.060),(.062,.054)):C_.append(([A(-w_,y,zt(y)),A(w_,y,zt(y))],[.029,.029]))
    for s in(-1,1):
        for y in(-.030,.040):C_.append(([A(s*.092,y,.215*l),A(s*.104,y,.130*l)],[.027,.027]))
    cur=tubes(C_,['head'],('B07AE0','5A3A9A'),.9,k=3,sg=12);cr2=tubes([([a[0][0]+(a[0][1]-a[0][0])*u,a[0][0]+(a[0][1]-a[0][0])*(u+.14)],[a[1][0]*1.10]*2) for a in C_ for u in(-.02,.43,.88)],['head'],('F6D06A','B07A3A'),.6,k=2,sg=12)
    mk=lambda c,L,Y:[L([(-.030,Y(.158+.008*j)),(0,Y(.155+.008*j)),(.030,Y(.158+.008*j))],.0014,.6) for j in(0,1)]+[L([(s*.014,Y(.138)),(s*.034,Y(.156)),(s*.058,Y(.146))],.0046,1.,'8A3A5A') for s in(-1,1)]+[c.drawPath(ell(.030,Y(.052),.0030,.0030),fillp('4A2030'))]
    ks=cloth([(.05,.176,.150),(-.18,.200,.175),(-.44,.225,.200)],['hips','skirt'],co,.0,12,.008,7,3,sk_w(.44));ap=cloth([(.05,.180,.158),(-.18,.206,.184),(-.34,.222,.200)],['hips','skirt'],WH,.10,20,.006,7,3,sk_w(.44),gap=2.05)
    ap.v[:,:2]*=-1;ap.n[:,:2]*=-1
    b=person('longneck',sk,b0,co,q=D(ghost=D(eye='stare',iris='2AA88A',es=1.16,mouth='grin',open=.34,mw=.052,up=.020,teeth=19,gum='C0405A',seed=12,drip=0,cracks=0,brow=0,smudge='9A5AA0',mark=mk),long=l,jaw=.94,chin=.86,nose=1.7,cheek=1,gap=.98),hair_=[Part(lambda p:cap(p,.010,l,.188),(-.12,-.12,.02),(.12,.15,.29),.005,['head'],('B07AE0','5A3A9A'),.8),cur,cr2],arm_=lambda s:[armpart(bb,sk,.9,.12),sleeve(bb,.18,.060,.066,co,1.,.004,s)],leg_=bare_leg(bb,sk),ft=shoe(1.05,[('4AC8B8','1E6A7A'),WH],.9),extra=[ks,ap,nk,fold],nb=WH);b['body']=b['body'][1:];b['gh']=1.2;return tie(b)
@legend
def spider():   # GRANNY KNIT.  Eight knitting needles, one enormous ball of wool, and she's making you a jumper
    co=('3E9A7A','1A4A56');sk=('E4D8EC','8E7CB4');wo=('E8364E','8A1238');b0=D(m=.90,H=.44,sw=.175,hw=.135,belly=.03,neck=.050,Lu=.29,Ll=.28,Lt=.40,Ls=.40,hk=1.,hdk=1.14);l=.96
    def cp(c,n,H,k):
        for y in np.linspace(-H*1.15,.12,15):k([(x,y+(.012 if i%2 else 0)) for i,x in enumerate(np.linspace(-.28,.28,24))],.0030,'8AD8B0' if int(y*99)%2 else '1E5A5A')
        c.drawPath(poly([(-.05,n-.1),(.05,n-.1),(0,-H*.55)]),fillp('F6E9D2'));k([(-.052,n-.08),(0,-H*.53),(0,.12)],.005);k([(.052,n-.08),(0,-H*.53)],.005);[(c.drawPath(ell(.026,-H*z,.012,.012),fillp('F2C14E')),c.drawPath(ell(.026,-H*z,.012,.012),strk(INK,.003))) for z in(.40,.20,.02)]
    CP['spider']=cp;o_=np.array([0,.46,.06]);r_=.36;g=R_(4);T=[]
    for i in range(34):   # the ball: real wound strands
        ax=g.normal(size=3);ax/=np.linalg.norm(ax);ax=[A(.9,.2,.3),A(.2,.9,.4),A(-.5,.3,.9)][i//12]+ax*.25;ax/=np.linalg.norm(ax);u=np.cross(ax,A(.3,.1,1));u/=np.linalg.norm(u);v=np.cross(ax,u);of=((i%12)/11-.5)*1.5;rr=math.sqrt(max(.05,1-of*of))*r_*1.01;a0=g.uniform(0,6.28);T.append(([o_+ax*of*r_*1.01+(u*math.cos(a)+v*math.sin(a))*rr for a in np.linspace(a0,a0+5.2,16)],[.004,.027,.027,.027,.004]))
    wb=tubes(T,['hips'],wo,.65,k=3,sg=8,out=tuple(o_));core=Part(lambda p:np.linalg.norm(p-A(*o_),axis=1)-r_*.99,(-.40,.05,-.34),(.40,.87,.46),.014,['hips'],wo,1.1);N=[];J=[];Wt=[]
    for s in(-1,1):
        for i,(ay,fw,up) in enumerate(((.02,-.74,.62),(.14,-.24,.74),(.30,.34,.72),(.44,1.0,.60))):
            h=A(s*.16,ay+.10,.04);kn=A(s*(.58+.08*(i%2)),ay+fw*.55,up);tp=A(s*(.98+.10*(i%2)),ay+fw*1.16,-.72);N+=[([h,kn+(kn-h)*.10],[.021,.021]),([kn+(kn-tp)*.14,tp+(kn-tp)*.12,tp],[.021,.021,.001])];J.append(kn+(kn-tp)*.14);J.append(kn+(kn-h)*.10)
            d=(tp-kn);Wt+=[([kn+d*u+A(.03*math.cos(a),.03*math.sin(a),-.012*a) for a in np.linspace(0,12.5,20)],[.011,.011]) for u in(.02,)]
    nd=tubes(N,['hips'],('C8D4F4','6A78B4'),.9,k=4,out=(0,.2,-3));kb=Part(lambda p:np.minimum.reduce([np.linalg.norm(p-A(*q),axis=1)-.040 for q in J]),(-.85,-.6,.4),(.85,1.2,1.0),.0135,['hips'],GOLD,.9);wt=tubes(Wt,['hips'],wo,.6,k=3)
    H_=[([skull(l,a*.9,30,1.04),skull(l,a*.8,58,1.18),(math.sin(math.radians(a))*.03,.05,.262*l)],[.010,.0205,.014],.7) for a in np.linspace(-170,170,15)];bn_=[ball((0,.055,.292*l),.062,('C8B4F0','6A54B0'))];ne=tubes([([(-.15,.03,.34),(.15,.06,.25)],[.007,.007]),([(-.15,.08,.25),(.14,.04,.345)],[.007,.007])],['head'],('F2C14E','A8702A'),.8)
    def lens(c,L,Y):   # four pairs of spectacles in one
        for x,z,r in((-.036,.106,.026),(.036,.106,.026),(-.068,.140,.015),(.068,.140,.015),(-.022,.146,.0125),(.022,.146,.0125),(-.052,.170,.0095),(.052,.170,.0095)):c.drawPath(ell(x,Y(z),r,r),fillp('1A0A20'));[c.drawPath(ell(x,Y(z),r*q,r*q),fillp('9AFF6A',a)) for q,a in((.58,.25),(.40,.5),(.24,1.))];c.drawPath(ell(x,Y(z),r,r),strk('F2C14E',.0042));c.drawPath(ell(x,Y(z),r+.0022,r+.0022),strk(INK,.0014));c.drawPath(ell(x-r*.4,Y(z)-r*.45,r*.18,r*.18),fillp('FFFFFF'))
        [L([(s*.062,Y(.064)),(s*.052,Y(.044)),(s*.060,Y(.026))],.0022,.8) for s in(-1,1)];[L([(x,Y(.020)),(x*1.1,Y(.008))],.0016,.7) for x in(-.024,-.012,.0,.012,.024)]
    sh=cloth([(.52,.10,.09),(.44,.205,.150),(.26,.255,.200),(.16,.262,.210)],['chest'],('C8B4F0','6A54B0'),.40,22,.006,11,6,gap=.40);rb=cloth([(.06,.158,.130),(-.10,.20,.17),(-.24,.25,.23)],['hips','skirt'],('4A3A7A','1E1640'),.08,16,.010,9,6,sk_w(.4))
    b=person('spider',sk,b0,co,q=D(ghost=D(eye='none',mouth='grin',open=.42,mw=.046,up=.016,mz=.036,teeth=9,gum='A83E6A',seed=21,cracks=0,mark=lens),long=l,jaw=.96,chin=.80,nose=1.25,cheek=1),hair_=[Part(lambda p:cap(p,.008,l,.186),(-.12,-.12,.02),(.12,.15,.28),.005,['head'],('C8B4F0','6A54B0'),.8),tubes(H_,['head'],('C8B4F0','6A54B0'),.8),ne]+bn_,leg_=lambda s:[],ft=[],extra=[core,wb,nd,kb,wt,sh,rb],nr=.036,arm_=lambda s:[sleeve(dict(BASE,**b0),.50,.058,.052,co,1.,.006,s)]);b['gh']=1.4;return tie(b)
@legend
def redcloak():   # RED OR BLUE.  Two halves of two different men.  Pick one
    rd,bl=('E0203E','6E0A2E'),('2A6AE8','122A7E');b0=D(m=1.02,H=.60,sw=.205,hw=.130,neck=.075,Lu=.36,Ll=.35,Lt=.58,Ls=.58,hk=1.12);bb=dict(BASE,**b0);l=1.12
    def cp(c,n,H,k):
        c.drawRect(skia.Rect.MakeLTRB(-.3,-1,0,1),fillp('2A6AE8'));c.drawRect(skia.Rect.MakeLTRB(0,-1,.3,1),fillp('E0203E'));p=poly([(-.05,n-.1),(.05,n-.1),(0,-H*.5)]);c.drawPath(p,fillp('F6F4FF'));c.drawPath(p,strk(INK,.004));k([(0,-H*.5),(0,.12)],.006)
        for s,cl in((-1,'122A7E'),(1,'6E0A2E')):p=poly([(s*.05,n-.07),(s*.15,n+.07),(s*.004,-H*.46)]);c.drawPath(p,fillp(cl));c.drawPath(p,strk(INK,.004))
        for z in(.36,.20,.04):[(c.drawPath(ell(s*.040,-H*z,.012,.012),fillp('F2C14E')),c.drawPath(ell(s*.040,-H*z,.012,.012),strk(INK,.003))) for s in(-1,1)]
    CP['redcloak']=cp
    def split(c,L,Y):
        c.drawRect(skia.Rect.MakeLTRB(-.12,-.3,0,.1),fillp('CFE4FF'));c.drawRect(skia.Rect.MakeLTRB(0,-.3,.12,.1),fillp('FFE0DC'))
        c.drawPath(spline([(-.062,Y(.118)),(-.036,Y(.094)),(-.012,Y(.112)),(-.036,Y(.124))],True,.8),fillp('0A0612'));c.drawPath(ell(-.036,Y(.108),.0065,.0065),fillp('5AC8FF'));c.drawPath(spline([(-.036,Y(.09)),(-.027,Y(.060)),(-.036,Y(.048)),(-.045,Y(.060))],True,.8),fillp('2A6AE8'))   # one weeps
        c.drawPath(spline([(.010,Y(.100)),(.036,Y(.126)),(.066,Y(.106)),(.036,Y(.098))],True,.8),fillp('0A0612'));c.drawPath(ell(.038,Y(.109),.0065,.0065),fillp('FF4A5E'));c.drawPath(poly([(.036,Y(.150)),(.046,Y(.128)),(.036,Y(.066)),(.026,Y(.128))]),fillp('E0203E',.9));c.drawPath(ell(.038,Y(.109),.012,.0080),fillp('0A0612'));c.drawPath(ell(.038,Y(.109),.0060,.0060),fillp('FFD0D0'))   # one laughs
        M=poly([(0,Y(.030)),(0,Y(.016)),(-.030,Y(.010)),(-.056,Y(-.002)),(-.050,Y(.016)),(-.026,Y(.030))]);c.drawPath(M,fillp('0A1A4A'));M=poly([(0,Y(.030)),(.030,Y(.036)),(.066,Y(.070)),(.050,Y(.024)),(.026,Y(.006)),(0,Y(.004))]);c.drawPath(M,fillp('3A0414'))
        for i in range(7):x=.004+i*.0082;c.drawPath(poly([(x-.004,Y(.031+.55*max(0,x-.02))),(x+.004,Y(.031+.55*max(0,x-.018))),(x+.001,Y(.012+.55*max(0,x-.02)))]),fillp('FFF4E0'));c.drawPath(poly([(-x-.0035,Y(.013-.2*x)),(-x+.0035,Y(.013-.2*x)),(-x,Y(.025-.2*x))]),fillp('F4F8FF')) if i<5 else None
        q=[(.0,Y(.25))]+[((.0055 if i%2 else -.0055),Y(.235-.0215*i)) for i in range(12)];L(q,.0042)
        for i in range(6):z=.205-.037*i;L([(-.011,Y(z)),(.011,Y(z-.004))],.0034,1.,'F2C14E')
        for s in(-1,1):L([(s*.012,Y(.134)),(s*.034,Y(.146 if s<0 else .156)),(s*.062,Y(.126 if s<0 else .150))],.0046)
    def half(p,s):   # keep one side of a cloth
        c=p.v[p.f].mean(1);p.f=p.f[(c[:,0]*s)>-.002];return p
    wf=lambda p:(lambda a,t:np.stack([(1-t)*a,(1-t)*(1-a),t],-1).astype(np.float32))(np.clip(p[:,2]/.35,0,1),np.clip(-p[:,2]/1.,0,1)**1.2);pf=[(.625,.175,.130),(.57,.232,.170),(.40,.285,.200),(-.20,.340,.280),(-.98,.500,.440)]
    ck=[half(cloth(pf,['chest','hips','skirt'],c,.20,17,.030,9,7,wf,gap=1.05,n=170,m=26),s) for s,c in((-1,bl),(1,rd))];stk=cloth([(.640,.215,.160),(.615,.165,.125),(.57,.150,.115)],['chest'],GOLD,.0,8,.0,3,1,gap=1.15,m=8)
    hat=[];z0=.205*l
    for s,c in((-1,bl),(1,rd)):hat.append(Part(lambda p,s=s:np.maximum(U(.010,np.maximum(np.hypot(p[:,0],p[:,1]-.02)-.088-.05*np.clip(p[:,2]-z0,0,.3),np.abs(p[:,2]-z0-.13)-.13),np.maximum(np.hypot(p[:,0]/1.0,(p[:,1]-.02)/1.05)-.165,np.abs(p[:,2]-z0-.006+.35*np.abs(p[:,0])**1.5*0)-.010)),-s*p[:,0]),(-.20,-.19,z0-.05),(.20,.22,z0+.30),.0065,['head'],c,1.1))
    hb_=cloth([(z0+.062,.094,.094),(z0+.020,.094,.094)],['head'],GOLD,0,5,m=4,cy=.02)
    lg=[legpart(bb,bl,1.,(.080,.054,.046),.98,.005,0),legpart(bb,rd,1.,(.080,.054,.046),.98,.005,1.5)]
    b=person('redcloak',WH,b0,bl,q=D(ghost=D(eye='none',mouth='none',nose=1,cracks=0,hollow=0,mark=split),long=l,jaw=.82,chin=.72,nose=1.3),hair_=hat+[hb_],extra=ck+[stk],nr=.032);b['leg']=[[lg[0]],[lg[1]]];b['arm']=[[sleeve(bb,.66,.056,.046,c,1.,.006,s)] for s,c in((0,bl),(2,rd))];b['gh']=1.75;b['hs']=WH
    pr=[raw(*_curl(.13,.30,.3*i),['x'],c_,.9) for i,c_ in enumerate((('FF3A54','A01838'),('3EA0FF','1E4AA8')))]
    def post(s,k,p,g):return [] if p.get('noprop') else [put(pr[i],s.R0_@rz(-6+12*i),s.at['hands'][n][0]+(s.at['hands'][n][1]@A(.17,-.045,0)+A(0,0,-.13))*k,k) for i,n in enumerate(('r','l'))]
    b['post']=post;return tie(b,WH)
@legend
def doll():   # HAND-ME-DOWN.  Half her face is missing, and the hair is growing out of the hole
    po=('FFF4F2','B09AC8');co=('2A5AA8','12245E');hr=('C82A5A','5E0C3E');h2=('FF6A8A','A83060');b0=D(m=.72,H=.29,sw=.118,hw=.096,neck=.028,Lu=.170,Ll=.150,Lt=.21,Ls=.20,hk=.70,fk=.7,hdk=1.34);bb=dict(BASE,**b0);l=.88
    def cp(c,n,H,k):
        for x,z,r in((-.09,.62,.026),(.08,.30,.034),(-.06,.06,.022)):c.drawPath(ell(x,-H*z,r,r),fillp('FFD86A'));c.drawPath(ell(x+r*.4,-H*z-r*.25,r*.85,r*.85),fillp('2A5AA8'))
        for x,z in((.10,.75),(-.10,.30),(.02,.5),(.03,.02)):c.drawPath(poly([(x+math.cos(a)*(.012 if i%2 else .004),-H*z+math.sin(a)*(.012 if i%2 else .004)) for i,a in enumerate(np.linspace(0,6.283,9)[:-1])]),fillp('FFFFFF'))
        for s in(-1,1):p=poly([(s*.026,n-.09),(s*.066,n-.05),(-s*.034,-H*.30),(-s*.066,-H*.34)]);c.drawPath(p,fillp('FFD0DC'));c.drawPath(p,strk(INK,.004))
    CP['doll']=cp
    def mk(c,L,Y):
        g=R_(3);P=[(math.cos(a)*.040*g.uniform(.80,1.25)+.040,Y(.128)+math.sin(a)*.052*g.uniform(.80,1.2)) for a in np.linspace(0,6.283,13)[:-1]];M=poly(P);c.drawPath(M,strk('FFFFFF',.010));c.drawPath(M,strk(INK,.0034));c.drawPath(M,fillp('14081E'));[c.drawPath(ell(.036,Y(.116),r,r),fillp('FFB03E',a)) for r,a in((.020,.25),(.013,.4),(.0070,1.))];c.drawPath(ell(.036,Y(.116),.003,.003),fillp('FFFFFF'))
        for p in P[::2]:a=math.atan2(p[1]-Y(.128),p[0]-.04);L([p,(p[0]+.016*math.cos(a+.3),p[1]+.016*math.sin(a+.3)),(p[0]+.026*math.cos(a-.2),p[1]+.026*math.sin(a-.2))],.0022)
        x,y=-.036,Y(.104);c.drawPath(ell(x,y,.0215,.0235),fillp('FFFFFF'));c.drawPath(ell(x,y,.0150,.0180),fillp('3E8AD8'));c.drawPath(ell(x,y,.0085,.0110),fillp('0A0612'));c.drawPath(ell(x-.006,y-.008,.0048,.0055),fillp('FFFFFF'));L([(x-.024,y+.002),(x-.012,y-.022),(x+.010,y-.023),(x+.024,y-.004)],.0062);[L([(x-.018+.010*i,y-.016-.004*(i%3>0)),(x-.026+.012*i,y-.031-.004*(i%3>0))],.0024) for i in range(4)];c.drawPath(ell(-.050,Y(.066),.013,.009),fillp('FF7A9A',.6))
        c.drawPath(spline([(-.013,Y(.040)),(-.005,Y(.046)),(0,Y(.043)),(.005,Y(.046)),(.013,Y(.040)),(0,Y(.031))],True,.8),fillp('D8223A'));[c.drawLine(s*.019,Y(.040),s*.021,Y(-.02),strk(INK,.0022)) for s in(-1,1)]
    ks=cloth([(.04,.106,.092),(-.18,.140,.128),(-.40,.190,.175)],['hips','skirt'],co,.05,12,.008,5,3,sk_w(.4));obi=cloth([(.165,.108,.094),(.045,.112,.098)],['hips'],GOLD,0,5,m=6);g=R_(8);H_=[];Q=[]
    for i,a in enumerate(np.linspace(-172,172,26)):
        fr=abs(a)<58;x=math.sin(math.radians(a));y=-math.cos(math.radians(a));P=[skull(l,a*.5,84,1.06),skull(l,a,46,1.20),skull(l,a,24 if fr else 10,1.24)]
        if fr and a>8:continue
        if not fr:P+=[(x*.125,.02+y*.125,.02),(x*.112,.02+y*.112,-.055)]
        H_.append((P,[.011,.0185,.0165] if fr else [.011,.019,.020,.020,.016],.55))
    for i in range(20):   # out of the hole, over her shoulder and off across the floor
        o=np.array([.036+g.uniform(-.022,.022),-.074,(.140+g.uniform(-.028,.034))*l]);z0=-.60;x=.17+g.uniform(-.05,.07);y=-.15+g.uniform(-.07,.05);(Q if i%4==1 else H_).append(([o,o+A(.03,-.075,.030+g.uniform(0,.03)),(x*.95,-.16+g.uniform(-.03,.03),.05),(x*1.1+g.uniform(-.03,.03),y,-.30),(x*1.25,y*1.1,-.55),(x*1.3+g.uniform(0,.05),y*1.2,z0)],[.006,.0105,.0125,.0125,.0135,.012]))
    T=[];T2=[]
    for i in range(26):
        d=1.15+g.uniform(-.7,.9) if i<18 else g.uniform(3.2,5.6);P=[(.20+g.uniform(-.05,.06),-.17+g.uniform(-.05,.05),.03)];R=0
        for j in range(5):d+=g.uniform(-.75,.75);P.append((P[-1][0]+math.sin(d)*g.uniform(.09,.16),P[-1][1]-math.cos(d)*g.uniform(.04,.10),.016+(.03*(i%3==0) if j==3 else .10*(i%3==0) if j==4 else 0)))
        (T2 if i%4==1 else T).append((P,[.012,.014,.014,.013,.012,.010,.0006],.9))
    fl=[tubes(T,['x'],hr,.8,out=(0,0,-2)),tubes(T2,['x'],h2,.8,out=(0,0,-2))]
    b=person('doll',po,b0,co,q=D(ghost=D(eye='none',mouth='none',nose=0,cracks=0,hollow=0,mark=mk),long=l,jaw=1.02,chin=.84,nose=.4,cheek=1),extra=[ks,obi],nr=.024,leg_=lambda s:[],ft=[],arm_=lambda s:[armpart(bb,po,.8,.1),sleeve(bb,.24,.046,.048,co,1.,.004,s)],hair_=[Part(lambda p:np.maximum(cap(p,.007,l,.192),p[:,0]-.032-.6*np.clip(p[:,1]+.03,0,1)),(-.11,-.11,.02),(.12,.15,.27),.0048,['head'],hr,.8),tubes(H_,['head'],hr,.75),tubes(Q,['head'],h2,.75),Part(lambda p:np.minimum.reduce([elp(p,(-.088+.020*math.cos(i*1.2566),-.03,.205+.020*math.sin(i*1.2566)),(.016,.012,.016)) for i in range(5)]),(-.13,-.06,.16),(-.04,.0,.25),.0045,['head'],GOLD,.7)]);b['kim']=(co,.12,.20);b['tier']=.7
    b['post']=lambda s,k,p,g_:[put(q,s.R0_,s.root_*A(1,1,0),k) for q in fl];return tie(b)
@legend
def tall():   # THE LAMPLIGHTER.  Eight feet tall.  Her head's a paper lantern, and it's torn
    co=('3A2E6E','161036');sk=('B8A8D8','62509A');b0=D(m=.76,H=.76,sw=.185,hw=.118,neck=.150,Lu=.58,Ll=.62,Lt=.64,Ls=.64,hk=1.30,fk=1.05,hdk=1.65);bb=dict(BASE,**b0);l=1.
    def cp(c,n,H,k):
        [c.drawPath(ell(x,-H*z,.010,.010),fillp('FFB84A')) for x,z in((-.10,.8),(.08,.66),(-.05,.5),(.11,.42),(-.11,.3),(.03,.24),(-.03,.08),(.10,.12))];p=poly([(-.075,n-.12),(.075,n-.12),(0,-H*.62)]);c.drawPath(p,fillp('B8A8D8'));k([(-.078,n-.1),(0,-H*.60)],.006);k([(.078,n-.1),(0,-H*.60)],.006);k([(0,-H*.6),(0,.12)],.004)
    CP['tall']=cp
    pr=lambda z:.030+.085*np.sqrt(np.clip(1-((z-.125)/.150)**2,0,1))
    def lan(p):z=p[:,2];r=np.hypot(p[:,0],p[:,1]);return np.maximum(r-pr(z)-.0045*np.abs(np.sin(z*105)),np.abs(z-.125)-.128)
    mo=lambda p:np.maximum(np.abs(p[:,2]-.066-.9*p[:,0]**2*4-.006*np.sin(p[:,0]*150))-.024*np.clip(1-(p[:,0]/.092)**2,0,1)**.5,p[:,1]+.0);sh=Part(lambda p:np.maximum(np.maximum(lan(p),-(np.maximum(r_:=np.hypot(p[:,0],p[:,1])-pr(p[:,2])+.010,np.abs(p[:,2]-.125)-.118))),-mo(p)),(-.14,-.14,-.02),(.14,.14,.27),.0038,['head'],('FF6A4A','B02A4A'),1.1,face='human');sh.push=.02
    core=Part(lambda p:elp(p,(0,.01,.110),(.075,.075,.10)),(-.10,-.10,-.01),(.10,.11,.23),.0060,['head'],('FFE27A','FFC04A'),.0);T=[];g=R_(2)
    for i in range(9):x=(i/8*2-1)*.072;z=.066+3.6*x*x;y=-math.sqrt(max(.0001,pr(z)**2-x*x));h=.024*(1-(x/.092)**2)**.5;T.append(([(x,y,z+h+.004),(x*1.02,y-.010,z+h-.016-g.uniform(0,.016))],[.0095,.0008],.5));T.append(([(x+.007,y,z-h-.004),(x+.007,y-.008,z-h+.012+g.uniform(0,.012))],[.0085,.0008],.5))
    def mk(c,L,Y):
        for s in(-1,1):   # eyes burnt through the paper
            P=spline([(s*.012,Y(.146)),(s*.030,Y(.166)),(s*.062,Y(.182)),(s*.060,Y(.150)),(s*.036,Y(.138))],True,.75);c.drawPath(P,strk('3A0818',.009));c.drawPath(P,fillp('FFF2A0'));c.drawPath(ell(s*.037,Y(.156),.0052,.0070),fillp('3A0818'))
        for x0,z0,a in((-.05,.215,-1.2),(.07,.12,2.),(.0,.225,-1.9)):L([(x0,Y(z0)),(x0+.012*math.cos(a),Y(z0)-.012*math.sin(a)),(x0+.005,Y(z0)+.024)],.0026)
        for i in range(5):L([(-.03+.015*i,Y(.020)),(-.028+.015*i,Y(.006))],.003,1.,'3A0818')
    cps=[Part(lambda p,z=z,r=r:np.maximum(np.hypot(p[:,0],p[:,1])-r,np.abs(p[:,2]-z)-.013),(-.07,-.07,z-.02),(.07,.07,z+.02),.0045,['head'],('2A2440','100C1E'),1.) for z,r in((.258,.052),(-.006,.048))];hk_=tubes([([(0,0,.26),(0,0,.33),(.03,0,.37),(.06,0,.34)],[.008,.008,.007,.004])],['head'],GOLD,.9);ts=tubes([([(x*.4,-.02,-.02),(x,-.05,-.09),(x*1.2+.008,-.06,-.17)],[.005,.008,.0005]) for x in np.linspace(-.05,.05,6)],['head'],RED,.7)
    ks=cloth([(.06,.146,.116),(-.16,.150,.125),(-.70,.215,.200),(-1.20,.345,.33)],['hips','skirt'],co,.22,19,.020,9,12,sk_w(1.18),n=150,m=24);wb=cloth([(.16,.140,.110),(.03,.146,.116)],['hips'],('FFB84A','A85A2A'),0,5,m=4)
    lt=[tubes([([(0,0,.0),(0,0,-.16)],[.0035,.0035])],['x'],('2A2440','100C1E'),.5),Part(lambda p:elp(p,(0,0,-.24),(.062,.062,.080))-.003*np.abs(np.sin(p[:,2]*150)),(-.08,-.08,-.34),(.08,.08,-.14),.0050,['x'],('FFC85A','E8803A'),.9),Part(lambda p:np.maximum(np.hypot(p[:,0],p[:,1])-.034,np.minimum(np.abs(p[:,2]+.165),np.abs(p[:,2]+.315))-.008),(-.05,-.05,-.34),(.05,.05,-.14),.0045,['x'],('2A2440','100C1E'),.8)]
    b=person('tall',sk,b0,co,q=D(ghost=D(eye='none',mouth='none',nose=0,cracks=0,hollow=0,mark=mk),long=l),hair_=[core,sh,tubes(T,['head'],('FFF4D8','D89A6A'),.6,k=3,out=(0,3,0)),hk_,ts]+cps,extra=[ks,wb],nr=.030,leg_=bare_leg(bb,sk),arm_=lambda s:[armpart(bb,sk,.9,.3),sleeve(bb,.80,.050,.052,co,1.,.006,s),cuff(.78,1.04,.050,.115,co,s+2,.40,.58)]);b['head']=b['head'][1:];b['gh']=2.0
    b['post']=lambda s,k,p,g_:[put(q,s.R0_,s.at['hands']['r'][0]+s.at['hands']['r'][1]@A(.12,-.05,0)*k,k*1.25) for q in lt];return tie(b)
@legend
def kappa():   # MANHOLE.  Wears the street like a shell
    sk=('3EC89A','14606E');b0=D(m=1.25,H=.46,sw=.215,hw=.150,belly=.075,neck=.0,Lu=.36,Ll=.37,Lt=.28,Ls=.27,hk=1.28,fk=1.15,hdk=1.50);bb=dict(BASE,**b0);l=.84;ir=('8A8EB4','3E4070')
    def cp(c,n,H,k):
        c.drawPath(spline([(-.15,-H*.80),(0,-H*.86),(.15,-H*.80),(.19,-H*.4),(.14,.05),(-.14,.05),(-.19,-H*.4)],True,.8),fillp('D8F0B0'));[k([(-.16,-H*z),(0,-H*z+.014),(.16,-H*z)],.0040) for z in(.64,.44,.24,.04)]
        for x,z,r in((-.22,.8,.014),(.21,.7,.018),(-.23,.5,.018),(.22,.35,.012)):c.drawPath(ell(x,-H*z,r,r),fillp('1E8A8A'))
    CP['kappa']=cp;cz=.24;cy=.21
    def lid(p):   # cast-iron cover: rim, ring of drops, spokes
        x,z=p[:,0],p[:,2]-cz;r=np.hypot(x,z);a=np.arctan2(z,x);t=.030+.012*((np.abs(r-.33)<.026)|(np.abs(r-.20)<.012)|(r<.055)|((r>.20)&(r<.33)&(np.abs(((a*12/6.283)%1)-.5)<.16))|((r>.05)&(r<.20)&(np.abs(((a*8/6.283)%1)-.5)<.12)));return np.maximum(r-.365,np.abs(p[:,1]-cy)-t)
    sh=Part(lid,(-.40,cy-.06,cz-.40),(.40,cy+.06,cz+.40),.0085,['chest'],ir,1.2);st=tubes([([(s*.12,.04,.53),(s*.13,-.075,.47),(s*.17,-.13,.30),(s*.17,-.12,.12),(s*.16,.02,.02)],[.022]*5,.3) for s in(-1,1)],['chest'],('E8A02E','8A4A2A'),.9)
    def mk(c,L,Y):
        for s in(-1,1):   # eyes far apart, like something from the bottom
            x,y=s*.056,Y(.150);c.drawPath(ell(x,y,.0270,.0270),fillp('0A2030'));c.drawPath(ell(x,y,.0225,.0225),fillp('FFE84A'));c.drawPath(ell(x+.002,y,.0225*.95,.0050),fillp('0A0612'));c.drawPath(ell(x-.008,y-.010,.0045,.0040),fillp('FFFFFF'))
        for x,z,r in((-.02,.19,.008),(.022,.182,.006),(-.07,.10,.009),(.074,.105,.008),(0,.205,.006)):c.drawPath(ell(x,Y(z),r,r*.8),fillp('1E8A8A'))
    hd=lambda p:U(.03,elp(p,(0,.0,.130*l),(.118,.112,.092)),elp(p,(0,-.045,.060*l),(.112,.090,.052)));gob=lambda p:np.maximum(np.abs(p[:,2]-.044-.35*np.abs(p[:,0])**1.4)-.020*np.clip(1-(p[:,0]/.115)**2,0,1)**.5,p[:,1]+.0);H0=Part(lambda p:np.maximum(hd(p),-gob(p)),(-.15,-.17,-.03),(.15,.14,.24),.0050,['head'],sk,1.1,face='human');inn=Part(lambda p:hd(p)+.018,(-.13,-.15,-.01),(.13,.12,.21),.0065,['head'],('7A1A4A','2A0620'),.0);g=R_(4);T=[]
    for i in range(12):
        x=(i/11*2-1)*.098;z=.044+.35*abs(x)**1.4;y=-.045-.088*math.sqrt(max(.02,1-(x/.114)**2));h=.020*max(.1,1-(x/.115)**2)**.5;T.append(([(x,y+.006,z+h+.004),(x,y-.008,z+h-.018-g.uniform(0,.014))],[.0065,.0006]));T.append(([(x+.005,y+.006,z-h-.004),(x+.005,y-.008,z-h+.022+g.uniform(0,.016))],[.0070,.0006]))
    dish=Part(lambda p:np.maximum(np.maximum(np.hypot(p[:,0],p[:,1]-.01)-.082,np.abs(p[:,2]-.205)-.022),-np.maximum(np.hypot(p[:,0],p[:,1]-.01)-.068,.196-p[:,2])),(-.10,-.09,.17),(.10,.11,.24),.0042,['head'],ir,1.);wat=Part(lambda p:np.maximum(np.hypot(p[:,0],p[:,1]-.01)-.072,np.abs(p[:,2]-.212)-.005),(-.08,-.08,.20),(.08,.10,.225),.0045,['head'],('8AF0FF','3AA0E0'),.4,gloss=1.);wd=tubes([([(math.sin(a)*.070,.01-math.cos(a)*.070,.215),(math.sin(a)*.112,.01-math.cos(a)*.110,.185),(math.sin(a)*(.135),.01-math.cos(a)*.125,.10+g.uniform(-.04,.02)),(math.sin(a)*.150,.01-math.cos(a)*.13,.02+g.uniform(-.06,.03))],[.008,.017,.016,.001],.35) for a in np.linspace(1.5,4.8,13)],['head'],('2A7A4A','0E3A3E'),.8)
    b=person('kappa',sk,b0,sk,tr=sk,q=D(ghost=D(eye='none',mouth='none',nose=0,cracks=0,hollow=0,mark=mk),long=l),extra=[sh,st],hair_=[H0,inn,tubes(T,['head'],('F8F4E0','B0A0A8'),.6,k=3,out=(0,3,0)),dish,wat,wd],nr=.07,arm_=lambda s:[armpart(bb,sk,1.)],leg_=lambda s:[T3(legpart(bb,sk,1.,(.092,.064,.050),1.,.0,s))],ft=shoe(1.25,[sk,sk],.9));b['head']=b['head'][1:];b['gh']=1.5;b['tier']=1.3;return tie(b)
_eyes=_l.eyes
@legend
def eyes():   # NIGHT WATCHMAN.  Sees everything.  Wishes he didn't
    b=_eyes();return tie(b)
@legend
def mayor():return _l._mayor(0)
@legend
def mayor0():   # nothing under there but the dark
    b=_l._mayor(1);l=1.06;hf=headf(D(long=1.06,jaw=1.08,chin=1.12,nose=.2));sk=('F2C8A8','BE8672');cut=lambda p,g:np.maximum(np.hypot(p[:,0]/(.064+g),(p[:,2]-.108)/(.100+g))-1,-1)*.06
    shl=Part(lambda p:np.maximum(hf(p),-np.maximum(cut(p,0.),p[:,1]-.050)),(-.12,-.145,-.045),(.12,.13,.27),.0042,['head'],sk,1.1);shl.push=.02;inn=Part(lambda p:elp(p,(0,.035,.110),(.072,.045,.102)),(-.09,-.03,.0),(.09,.09,.23),.0060,['head'],('0E0826','06030F'),.0);g=R_(5);T=[]
    for i in range(20):a=i/20*6.283;x,z=math.sin(a)*.062,.108+math.cos(a)*.098;y=-.045-.03*abs(math.cos(a));T.append(([(x*1.02,y+.03,.108+(z-.108)*1.02),(x*.74,y+.022,.108+(z-.108)*g.uniform(.62,.76))],[.0095,.0008],.6))
    st=Part(lambda p:np.minimum.reduce([np.linalg.norm(p-A(x,-.018,z),axis=1)-r for x,z,r in((-.022,.125,.0062),(.022,.125,.0062))]),(-.04,-.04,.10),(.04,.01,.15),.0026,['head'],('FFFFFF','FFFFFF'),.0)
    nkb=Part(lambda p:elp(p,(0,.0,.030),(.056,.052,.060)),(-.07,-.07,-.04),(.07,.07,.10),.0055,['head'],('0E0826','06030F'),.0)
    b['head']=[shl,inn,nkb,tubes(T,['head'],('F4EEDC','A898A8'),.7,k=3,out=(0,.3,.1)),st]+b['head'][1:];return b
_bones=_l.bones
@legend
def bones():   # THE QUIET GIANT.  Grew up through the city and took some of it with him
    b=_bones();H=b['H'];po=('8A5A46','3E2636');T=[];W=[];g=R_(3)
    for s in(-1,1):
        base=A(s*.052,.02,.235);top=A(s*.20,.06,.56);T+=[([base,(base+top)/2+A(s*.02,0,.02),top],[.022,.019,.015])]
        for u,w in((.62,.085),(.82,.070)):c=base+(top-base)*u+A(s*.012,0,.01);d=A(.94,0,-s*.34);T.append(([c-d*w,c+d*w],[.0095,.0095]));W.append((c-d*w*.86,c+d*w*.86))
    wr=[]
    for i in range(2):
        for a,b_ in((0,1),(1,0)):p,q=W[i][a],W[i+2][b_];wr.append(([p,(p+q)/2-A(0,0,.10+.03*a),q],[.0032,.0032]))
    wr+=[([W[1][0],A(-.24,.06,.30),A(-.21,.05,.08)],[.0035,.0035]),([W[3][1],A(.27,.06,.34),A(.23,.04,.14)],[.0035,.0035])];ins=Part(lambda p:np.minimum.reduce([np.linalg.norm(p-(c+A(0,0,.014)),axis=1)-.012 for w in W for c in w]),(-.34,-.02,.30),(.34,.14,.66),.0052,['head'],('6AE0E8','2A7AA8'),.7)
    lt=[Part(lambda p,o=o,r=r:elp(p,o,(r,r,r*1.3))-.002*np.abs(np.sin(p[:,2]*170)),tuple(np.array(o)-r*1.6),tuple(np.array(o)+r*1.6),r/12,['chest'],('FFD05A','F0803A'),.8) for o,r in(((0,-.045,H*.27),.082),((-.115,-.03,H*.40),.044),((.112,-.03,H*.37),.050))]+[tubes([([(x,y,z),(x*.6,.02,H*.92)],[.003,.003]) for x,y,z in((0,-.045,H*.42),(-.115,-.03,H*.50),(.112,-.03,H*.47))],['chest'],('2A2440','100C1E'),.4)]
    mo=[elp_ for elp_ in()];ms=Part(lambda p:np.maximum(np.minimum.reduce([elp(p,c,r) for c,r in(((-.045,.045,.262),(.055,.07,.025)),((.055,.06,.258),(.045,.06,.022)),((.0,.12,.22),(.07,.04,.05)))]),-9),(-.12,-.05,.14),(.12,.18,.30),.0055,['head'],('6AB84A','2A6A4A'),.9);iv=tubes([([(x,y,.235),(x*1.35,y-.02,.17),(x*1.42+.01,y-.02,.05+g.uniform(-.05,.03))],[.008,.007,.0006]) for x,y in((-.075,.0),(-.070,.04),(.078,.02),(.070,.06),(-.06,.09))],['head'],('6AB84A','2A6A4A'),.7);ivb=tubes([([(s*.24,.0,H*.95),(s*.20,-.09,H*.80),(s*.15,-.12,H*.60),(s*.17,-.09,H*.38)],[.013,.011,.009,.0006]) for s in(-1,1)],['chest'],('6AB84A','2A6A4A'),.7)
    b['head'][4]=Part(lambda p:np.minimum(*[elp(p,(s*.035,-.075,.108),(.0150,.012,.0165)) for s in(-1,1)]),(-.06,-.10,.08),(.06,-.05,.14),.0035,['head'],('7AF4FF','7AF4FF'),.0);so=Part(lambda p:np.minimum(*[elp(p,(s*.035,-.082,.112),(.0262,.0165,.0242)) for s in(-1,1)]),(-.07,-.11,.08),(.07,-.05,.15),.0035,['head'],('1A1030','0A0612'),.0);b['head'][4].v[:,1]-=.022
    b['head']+=[so,tubes(T,['head'],po,1.,k=5,out=(0,5,0)),tubes(wr,['head'],('1E1A34','0A0814'),.3,k=8),ins,ms,iv];b['body']+=lt+[ivb];b['tie']=None
    for q in b['head']:q.v=q.v*A(1.10,1.04,.90)+A(0,0,.012)
    return b
# ---------------- LOST PROPERTY: a yellow umbrella somebody left on the bus
class Kasa(Kasa):
    b=None
    def __init__(s,x=0,y=0,z=0,turn=0,k=1.,lean=0,f=0.,drive=0):
        s.T=(x,y,z,turn,k,lean);s.ex=f
        if Kasa.b is None:
            ye=('FFD23E','C0722A');n=112;m=16;a=np.linspace(0,2*np.pi,n,endpoint=False);V=[]
            for q in(0,1):   # an open dome with eight scalloped ribs
                th=np.linspace(.02,1.42,m);sc=np.abs(np.cos(a*4));R=.56*np.sin(th)[:,None]*(1-.055*(1-sc)*np.sin(th)[:,None])-q*.008;Z=.80+.42*np.cos(th)[:,None]+.055*(1-sc)[None]*np.sin(th)[:,None]**3-q*.006;V.append(np.stack([R*np.sin(a),-R*np.cos(a),Z*np.ones(n)],-1).reshape(-1,3))
            i,j=np.meshgrid(np.arange(m-1),np.arange(n),indexing='ij');i,j=i.ravel(),j.ravel();j2=(j+1)%n;f_=np.r_[np.c_[i*n+j,(i+1)*n+j,(i+1)*n+j2],np.c_[i*n+j,(i+1)*n+j2,i*n+j2]];v=V[0];N=np.zeros_like(v);tt=np.cross(v[f_[:,1]]-v[f_[:,0]],v[f_[:,2]]-v[f_[:,0]]);[np.add.at(N,f_[:,k_],tt) for k_ in range(3)];N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
            if N[n*3:,2].mean()<0:N=-N;f_=f_[:,::-1]
            def pick(w):   # alternate panels
                pn=((a[j]*8/6.283+.0).astype(int))%2==w;ok=np.r_[pn,pn];g=f_[ok];return g
            ds=[raw(np.r_[v,V[1]],np.r_[N,-N],np.r_[pick(w),pick(w)[:,::-1]+n*m],['x'],c,1.,push=.014) for w,c in((0,ye),(1,('FF9A3E','B0482E')))]
            rb=[([(math.sin(b_)*.56*math.sin(t)*1.005,-math.cos(b_)*.56*math.sin(t)*1.005,.80+.42*math.cos(t)*1.004) for t in np.linspace(.05,1.44,7)],[.007,.007]) for b_ in np.arange(8)*.7854];tips=Part(lambda p:np.minimum.reduce([np.linalg.norm(p-A(math.sin(b_)*.560,-math.cos(b_)*.560,.852),axis=1)-.019 for b_ in np.arange(8)*.7854]),(-.60,-.60,.82),(.60,.60,.89),.0075,['x'],WH,.8);pk=Part(lambda p:cone(p,(0,0,1.20),(0,0,1.36),.022,.010),(-.04,-.04,1.17),(.04,.04,1.39),.005,['x'],WH,1.)
            skn=('F2C8D8','A86A9E');bo=Part(lambda p:U(.05,elp(p,(0,0,.74),(.20,.17,.20)),cone(p,(0,0,.60),(0,0,.36),.075,.036)),(-.24,-.21,.30),(.24,.20,.98),.0085,['x'],skn,1.1);eb=Part(lambda p:elp(p,(0,-.115,.80),(.118,.095,.112)),(-.15,-.24,.66),(.15,.0,.94),.0060,['x'],WH,1.1,face='e');ld=Part(lambda p:np.maximum(np.abs(elp(p,(0,-.112,.80),(.132,.110,.126)))-.006,-(p[:,2]-.845)),(-.16,-.25,.82),(.16,.02,.95),.0055,['x'],skn,1.)
            gp=lambda p:np.maximum(np.maximum(elp(p,(0,-.165,.615),(.125,.050,.052)),-9),-9);mo=Part(gp,(-.15,-.23,.55),(.15,-.10,.68),.0055,['x'],('3A0828','16040F'),1.1);g=R_(5);te=[([(x,-.212+x*x*2.2,.615+q*.046*max(0,1-(x/.125)**2)**.5),(x,-.222+x*x*2.2,.615+q*(.002+g.uniform(0,.014)))],[.0110,.0008]) for q in(-1,1) for x in np.linspace(-.095,.095,9)]
            tg=tubes([([(.02,-.19,.60),(.05,-.29,.59),(.10,-.34,.50),(.09,-.32,.38),(.13,-.37,.32)],[.036,.040,.036,.028,.004],.32)],['x'],('F0508A','9A1E5A'),1.);lg=tubes([([(0,0,.40),(.02,-.05,.28),(0,-.0,.12)],[.036,.036,.032])],['x'],skn,1.)
            bt=[Part(lambda p:np.maximum(U(.02,cone(p,(0,.012,-.03),(0,.012,.11),.050,.064),elp(p,(0,-.08,-.050),(.055,.110,.046)),elp(p,(0,.02,-.05),(.050,.066,.05))),-(p[:,2]+.080)),(-.08,-.22,-.09),(.08,.10,.19),.0058,['x'],RED,1.1),Part(lambda p:np.maximum(np.maximum(elp(p,(0,-.045,-.08),(.066,.165,.06)),p[:,2]+.062),-(p[:,2]+.088)),(-.09,-.24,-.10),(.09,.14,-.04),.0055,['x'],WH,1.)]
            hd=tubes([([(s*.17,-.02,.70),(s*.30,-.06,.60),(s*.36,-.20,.66)],[.022,.020,.015]) for s in(-1,1)]+[([(s*.36,-.20,.66),(s*(.36+.035*q),-.25,.70),(s*(.36+.06*q),-.27,.75)],[.012,.012,.003]) for s in(-1,1) for q in(-1,0,1)],['x'],skn,.9);Kasa.tg=Part(lambda p:np.maximum(bx(p,(0,0,.62),(.052,.006,.085),.006),-np.maximum(np.hypot(p[:,0],p[:,2]-.685)-.010,-9)),(-.07,-.03,.52),(.07,.03,.72),.0050,['x'],WH,.9,face='t');tag=[tubes([([(.396,-.396,.845),(.41,-.42,.77),(.40,-.42,.69)],[.003,.003])],['x'],RED,.4)];tp=tubes([([(math.sin(b_)*.56*math.sin(t)*1.015,-math.cos(b_)*.56*math.sin(t)*1.015,.80+.42*math.cos(t)*1.012) for b_,t in q],[.030,.030],.12) for q in([(.35,.85),(.55,1.05),(.72,1.22)],[(.30,1.10),(.52,1.03),(.80,.92)],[(-.75,.5),(-.5,.7),(-.3,.95)])],['x'],('C8D0E8','6A74A8'),.8)
            Kasa.b=ds+[tubes(rb,['x'],WH,.5,k=3,out=(0,0,.6)),tips,pk,bo,eb,ld,mo,tubes(te,['x'],('FFF8E8','B4A0B4'),.6,k=3),tg,lg,hd,tp]+tag;Kasa.bt=bt
    def at(s,t,dt=0):
        x,y,z,tn,k,le=s.T;R=rz(tn)@ry(le);o=A(x,y,z);S=skia.Surface(600,600);c=S.getCanvas();c.clear(skia.Color4f(0,0,0,0));c.scale(2000,2000);c.translate(.15,.95);X=.020*s.ex
        for i in range(12):a=i*.5236+.1;c.drawPath(taper(resamp([(math.cos(a)*.105,-.80+math.sin(a)*.100),(math.cos(a+.12)*.080,-.80+math.sin(a+.12)*.080),(math.cos(a)*.056,-.80+math.sin(a)*.056)],10),[.005,.0025,.0004]),fillp('E0385A'))
        c.drawPath(ell(X,-.80,.050,.050),fillp('2AB8C8'));c.drawPath(ell(X,-.80,.050,.050),strk('0E2A4A',.0075));[c.drawLine(X+math.cos(a)*.020,-.80+math.sin(a)*.020,X+math.cos(a)*.042,-.80+math.sin(a)*.042,strk('B8FFF4',.0028)) for a in np.linspace(0,6.283,15)];c.drawPath(ell(X,-.80,.020,.023),fillp('0A0612'));c.drawPath(ell(X-.018,-.822,.012,.011),fillp('FFFFFF'));e=(grab(S),(-.15,.65,.95,.0))
        S=skia.Surface(280,400);c=S.getCanvas();c.clear(skia.Color4f(0,0,0,0));c.scale(2000,2000);c.translate(.07,.72);tf=skia.Typeface('DejaVu Sans',skia.FontStyle.Bold())
        for i,w in enumerate(('LOST','1987')):(c.save(),c.scale(.001,.001),c.drawString(w,-41+6*i,-628+34*i,skia.Font(tf,29),fillp(['D8223A','1E1A34'][i])),c.restore())
        tg=(grab(S),(-.07,.52,.72,.0));o_=[]
        for q in Kasa.b:
            fc={}
            if q.face=='e':fc=dict(face=e)
            o_.append(put(q,R,o,k,**fc))
        o_.append(put(Kasa.tg,R,o+R@A(.40,-.42,0)*k,k,face=tg));return o_+[put(q,R,o+R@A(0,0,.085)*k,k) for q in Kasa.bt]
