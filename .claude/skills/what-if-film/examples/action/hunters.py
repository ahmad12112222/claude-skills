"""Everybody who wants a billion yen.  People with hats, things in their hands and torches that really light the street."""
from live import *
import folk
from folk import PEOPLE,_v
D=dict;A_=np.array
import pickle,actor,os as _os
BD='bodies'   # where sculpted bodies are kept
_b0=actor.build
def _bc(name,**o):   # sculpting somebody takes seconds, so keep them on disk
    f=f'{BD}/{name}_{abs(hash(str(sorted(o.items())))) if 0 else "".join(c for c in str(sorted(o.items())) if c.isalnum())[:60]}.pk';_os.makedirs(BD,exist_ok=True)
    if _os.path.exists(f):
        try:return pickle.load(open(f,'rb'))
        except Exception:pass
    b=_b0(name,**o)
    for q in _parts(b,set()):q.wf=None
    try:pickle.dump(b,open(f+str(_os.getpid()),'wb'));_os.replace(f+str(_os.getpid()),f)
    except Exception as e:print('nocache',name,repr(e)[:120])
    return b
actor.build=_bc
def _parts(o,seen):
    if id(o) in seen:return
    seen.add(id(o))
    if hasattr(o,'bones'):yield o
    elif isinstance(o,dict):
        for v in o.values():yield from _parts(v,seen)
    elif isinstance(o,(list,tuple)):
        for v in o:yield from _parts(v,seen)
WHT=('F6F2FF','A8A0CC');NVY=('2E3A7A','161C48');GLD=('F2C14E','A8702A');BLK=('2A2440','120E20');RED_=('E2364C','8A1F40')
PEOPLE.update(
 cop=_v('sven',b=D(m=1.02,H=.54,sw=.196,Lt=.50,Ls=.48),q=D(gl=None,long=1.08,tache=1,old=1,bw=1.2),sk='tan',hr=BLK,hair='slick',top=NVY,chest='guard',c=D(),tr=NVY,shoe=[BLK,BLK]),
 cop2=_v('lena',b=D(H=.48),q=D(hoop=None),hr=BLK,hair='bob',top=NVY,chest='guard',c=D(),tr=NVY,shoe=[BLK,BLK]),
 cabbie=_v('moss',b=D(m=1.12,H=.52,belly=.075),q=D(beard=None,hat=None,hat2=None,tache=1,gl=('2C2240','17112A')),sk='peach',hr=('8A8498','565070'),hair='slick',top=('3E6A5A','1E3E3A'),chest='blazer',c=D(c3='F6F2FF',c4='345A4C'),tr=BLK,shoe=[BLK,BLK]),
 suit=_v('dex',b=D(m=.92,H=.51,sw=.176),q=D(hat=None,hat2=None,freck=0,gl=('2C2240','17112A'),band=RED_,bag=.9,long=1.06),sk='peach',hr=BLK,hair='slick',top=('4A4A78','25254A'),chest='blazer',c=D(c3='F6F2FF',c4='3E3E68'),tr=('4A4A78','25254A'),shoe=[BLK,BLK]),
 chef=_v('omari',b=D(m=1.24,H=.50,belly=.08),q=D(phones=None,tache=1,band=('3E6AC8','20387A')),sk='tan',hr=BLK,hair='buzz',top=WHT,chest='apron',c=D(c3='2E5AA8',c4='F6F2FF'),tr=NVY,shoe=[WHT,WHT]),
 sumo=_v('rocco',b=D(m=2.05,H=.60,sw=.315,hw=.245,belly=.17,Lt=.42,Ls=.40,hk=1.32,fk=1.24,neck=.030),q=D(scar=0,stub=None,fat=1.3,long=.95,blush=1),sk='peach',hr=BLK,hair='bun',top=('5AA8C8','2A5A8A'),chest='robe',long=1,belt=0,c=D(c3='F6F2FF',c4='F6F2FF',lap='F6F2FF'),tr=('5AA8C8','2A5A8A'),shoe=[('C88A4A','7A4A2A'),('8A5A3A','4A2E22')]),
 nurse=_v('mara',b=D(H=.47),sk='pale',hr=('E87A9A','A03E68'),top=('A8F0DC','4EA898'),chest='cardi',c=D(c3='F6F2FF',c4='E2364C'),tr=('A8F0DC','4EA898'),shoe=[WHT,WHT]),
 girl=_v('wren',b=D(H=.42),q=D(gl=None),sk='pale',hr=('3A2A3A','1A121E'),hair='pony',top=('F6F2FF','A8A0CC'),chest='blazer',c=D(c3='E2364C',c4='2E3A7A'),tr=NVY,shoe=[BLK,WHT]),
 rider=_v('jay',b=D(m=1.0),sk='tan',hr=BLK,hair='messy',top=('2AB88A','146A5A'),slv=('2AB88A','146A5A'),chest='zip',c=D(c3='F2C14E'),tr=BLK,shoe=[WHT,('2AB88A','146A5A')]),
 idol=_v('lulu',b=D(H=.44,Lt=.40),hr=('B47AFF','6A3AB8'),top=('FF7AC0','B03E88'),chest='dung',c=D(c3='F6F2FF',c4='FF5AA8'),tr=WHT,shoe=[('FF7AC0','B03E88'),WHT]),
 builder=_v('moss',q=D(hat=None,hat2=None),hair='buzz'),
 tourist=_v('sven',b=D(m=1.15,H=.53,belly=.06),q=D(gl=('17112A','0C0814'),rosy=.8),sk='peach',hair='messy',hr=('E8B06A','A8702A'),top=('FF8A3E','B84A2E'),chest='tee',short=1,c=D(c3='FFF23E'),tr=('D8C8A0','8A7A68'),shoe=[('8A5A3A','4A2E22'),WHT]),
 gran=_v('nan',b=D(m=.86,H=.33,sw=.128,hw=.120,belly=.02,neck=.030,Lu=.19,Ll=.175,Lt=.215,Ls=.205,hk=.92,fk=.86,hdk=1.16),nr=.030,q=D(gl=('E8B03C','A8702A'),hoop=None,old=3,long=.94,es=.98,bw=1.3),sk='peach',top=('9A5AB8','5A2E7E'),chest='apron',c=D(c3='FFF6E0',c4='E2364C'),tr=('6A5AA0','3A2E68'),shoe=[RED_,WHT]),
)
def _hat(kind,l):
    q=lambda f,lo,hi,c,ln=.9:Part(f,lo,hi,.0042,['head'],c,ln)
    top=lambda p,g=0.:elp(p,(0,.024,.165*l),(.090+g,.108+g,.095+g))
    if kind in('cop','cab'):
        c=NVY if kind=='cop' else WHT;return[q(lambda p:np.maximum(np.minimum(elp(p,(0,.018,.262*l),(.135,.140,.036)),np.maximum(elp(p,(0,.022,.215*l),(.098,.116,.09)),p[:,2]-.262*l)),.200*l-p[:,2]),(-.16,-.17,.17),(.16,.19,.33),c),q(lambda p:np.maximum(elp(p,(0,.022,.205*l),(.103,.121,.10)),np.abs(p[:,2]-.212*l)-.013),(-.13,-.13,.16),(.13,.17,.25),GLD if kind=='cop' else BLK,.7),q(lambda p:np.maximum(elp(p,(0,-.100,.188*l),(.082,.062,.012)),p[:,1]+.045),(-.11,-.19,.15),(.11,-.02,.22),BLK),q(lambda p:np.linalg.norm((p-A(0,-.122,.250*l))*A(1,.6,1),axis=1)-.018,(-.04,-.17,.20),(.04,-.08,.30),GLD,.7)]
    if kind=='helm':return[q(lambda p:np.maximum(np.maximum(top(p,.022),-top(p,.010)),.158*l-p[:,2]),(-.14,-.14,.13),(.14,.17,.32),('F2C83E','B07A24')),q(lambda p:np.maximum(elp(p,(0,-.02,.168*l),(.135,.165,.014)),-top(p,.006)),(-.16,-.21,.13),(.16,.17,.21),('F2C83E','B07A24')),q(lambda p:np.maximum(np.abs(p[:,0])-.014,np.maximum(top(p,.032),.17*l-p[:,2])),(-.03,-.14,.15),(.03,.18,.33),('F6D86A','B8862E'),.6)]
    if kind=='ride':return[q(lambda p:np.maximum(np.maximum(top(p,.030),-elp(p,(0,-.10,.125*l),(.078,.10,.062))),.075*l-p[:,2]),(-.15,-.15,.05),(.15,.18,.33),('F6F2FF','A8A0CC')),q(lambda p:np.maximum(np.abs(p[:,0])-.018,np.maximum(top(p,.036),.16*l-p[:,2])),(-.03,-.16,.14),(.03,.19,.34),('2AB88A','146A5A'),.6)]
    if kind=='chef':return[q(lambda p:np.maximum(elp(p,(0,.018,.245*l),(.102,.108,.062)),.19*l-p[:,2]),(-.13,-.13,.16),(.13,.16,.34),WHT)]
    if kind=='nurse':return[q(lambda p:np.maximum(elp(p,(0,-.015,.268*l),(.075,.050,.036)),.235*l-p[:,2]),(-.1,-.1,.2),(.1,.07,.33),WHT),q(lambda p:np.maximum(np.minimum(bx(p,(0,-.058,.262*l),(.020,.012,.006),.001),bx(p,(0,-.058,.262*l),(.006,.012,.020),.001)),-9),(-.04,-.08,.21),(.04,-.03,.30),RED_,.4)]
    if kind=='bucket':return[q(lambda p:np.maximum(elp(p,(0,.024,.200*l),(.103,.120,.090)),.196*l-p[:,2]),(-.13,-.13,.16),(.13,.17,.32),WHT),q(lambda p:np.maximum(elp(p,(0,.022,.196*l),(.155,.175,.014)),-top(p,-.004)),(-.18,-.18,.16),(.18,.22,.24),WHT)]
    if kind=='tail':return[q(lambda p:np.minimum(cone(p,(.095,.03,.205*l),(.150,.06,.075*l),.012,.017),cone(p,(.095,.03,.205*l),(.115,.09,.095*l),.012,.016)),(.06,-.01,.04),(.19,.13,.25),RED_)]
    if kind=='scarf':return[q(lambda p:np.maximum(np.maximum(elp(p,(0,.030,.150*l),(.104,.118,.130)),-elp(p,(0,-.075,.105*l),(.080,.10,.098))),.02-p[:,2]),(-.13,-.12,.0),(.13,.18,.32),('F2F0FF','A8A0CC')),q(lambda p:np.minimum(cone(p,(0,-.055,.004),(-.05,-.10,-.035),.014,.018),cone(p,(0,-.055,.004),(.05,-.10,-.035),.014,.018)),(-.09,-.14,-.07),(.09,-.03,.04),('F2F0FF','A8A0CC'))]
HAT=dict(cop='cop',cop2='cop',cabbie='cab',builder='helm',rider='ride',chef='chef',nurse='nurse',tourist='bucket',suit='tail',gran='scarf')
_PR={}
def prop(kind):   # things to hold: x runs out of the fist, z is up
    if kind not in _PR:
        q=lambda f,lo,hi,st,c,ln=.9:Part(f,lo,hi,st,['x'],c,ln);T=.075
        if kind=='torch':P=[q(lambda p:np.minimum(cone(p,(T,-.09,0),(T,.10,0),.020,.020),cone(p,(T,-.09,0),(T,-.16,0),.021,.040)),(.02,-.20,-.05),(.14,.13,.05),.005,BLK),q(lambda p:elp(p,(T,-.165,0),(.036,.010,.036)),(.02,-.19,-.05),(.14,-.14,.05),.004,('FFFFFF','FFF2B8'),.5)]
        elif kind=='pan':P=[q(lambda p:cone(p,(T,0,-.07),(T,0,.17),.016,.014),(.03,-.04,-.10),(.12,.04,.20),.005,('8A4A3A','4A2434')),q(lambda p:np.maximum(np.maximum(np.hypot(p[:,0]-T,p[:,2]-.33)-.165,np.abs(p[:,1])-.030),-np.maximum(np.hypot(p[:,0]-T,p[:,2]-.33)-.145,-p[:,1]-.016)),(-.13,-.06,.14),(.28,.06,.52),.006,('4A4A6E','20203E'),1.1)]
        elif kind=='net':P=[q(lambda p:cone(p,(T,0,-.35),(T,0,.75),.014,.012),(.03,-.04,-.40),(.12,.04,.80),.006,('C88A4A','7A4A2A')),q(lambda p:np.abs(np.hypot(np.hypot(p[:,0]-T,p[:,1])-.21,p[:,2]-.78))-.012,(-.17,-.25,.74),(.32,.25,.82),.006,('F6F2FF','A8A0CC')),q(lambda p:np.maximum(np.abs(np.hypot(np.hypot(p[:,0]-T,p[:,1]),(p[:,2]-.78)*.8)-.20)-.005,p[:,2]-.78),(-.15,-.23,.50),(.30,.23,.80),.007,('8AE0F0','3A8AB8'),.6)]
        elif kind=='fish':P=[q(lambda p:np.minimum(elp(p,(T,-.05,.0),(.075,.36,.095)),np.maximum(bx(p,(T,.36,0),(.014,.09,.13),.01),-bx(p,(T,.46,0),(.05,.05,.05),.01))),(-.03,-.46,-.16),(.18,.50,.16),.008,('8AB8E0','3A5A9A'),1.1),q(lambda p:np.minimum(*[np.linalg.norm(p-A(T+s*.060,-.29,.02),axis=1)-.022 for s in(-1,1)]),(-.02,-.33,-.03),(.17,-.24,.07),.005,WHT,.6)]
        elif kind=='broom':P=[q(lambda p:cone(p,(T,0,-.5),(T,0,.6),.014,.014),(.03,-.04,-.54),(.12,.04,.64),.006,('C88A4A','7A4A2A')),q(lambda p:np.maximum(cone(p,(T,0,.55),(T,0,.95),.03,.11)*.7,np.abs(p[:,1])-.045),(-.10,-.08,.5),(.25,.08,1.05),.008,('F2C14E','A8702A'))]
        elif kind=='phone':P=[q(lambda p:bx(p,(T,-.015,.06),(.040,.009,.078),.008),(.02,-.04,-.04),(.13,.01,.16),.004,BLK),q(lambda p:bx(p,(T,.0,.06),(.034,.004,.068),.004),(.02,-.02,-.03),(.13,.02,.15),.004,('EAFBFF','BFEFFF'),.4)]
        elif kind=='mega':P=[q(lambda p:np.minimum(cone(p,(T,.05,.08),(T,-.20,.10),.030,.105),cone(p,(T,0,-.03),(T,0,.08),.018,.018)),(-.05,-.34,-.06),(.20,.12,.23),.006,('F6F2FF','A8A0CC')),q(lambda p:np.maximum(np.abs(np.hypot(p[:,0]-T,p[:,2]-.10)-.102)-.010,np.abs(p[:,1]+.225)-.014),(-.05,-.26,-.04),(.20,-.19,.24),.005,RED_)]
        elif kind[:3]=='brl':cc={'0':('3A3E4A','1C1E28'),'1':('8A93A2','565E70'),'2':('5A6474','343C4C'),'3':('D4DAE2','8E98AA')}[kind[3]];P=[q(lambda p:np.minimum(cone(p,(T,0,-.16),(T,0,.92),.010,.010),cone(p,(T,0,-.16),(T+.05,0,-.20),.014,.014)),(.03,-.04,-.24),(.16,.04,.95),.006,('2A2C36','14151C'),.7),q(lambda p:np.maximum(np.abs(elp(p,(T,0,.46),(.60,.60,.42)))-.007,.50+.035*np.abs(np.cos(4*np.arctan2(p[:,1],p[:,0]-T)))-p[:,2]),(-.56,-.64,.44),(.72,.64,.94),.016,cc,1.)]
        elif kind=='baton':P=[q(lambda p:cone(p,(T,0,-.06),(T,0,.42),.017,.019),(.03,-.04,-.10),(.12,.04,.46),.005,('FF5A3A','FF3A3A'),.8)]
        _PR[kind]=P
    return _PR[kind]
_TR=None
def trolley(x,y,turn,spin,z=0.,tilt=0.,k=.80):   # grandma's shopping trolley, tartan, leeks out of the top
    global _TR
    if _TR is None:
        q=lambda f,lo,hi,st,c,ln=1.:Part(f,lo,hi,st,['x'],c,ln)
        _TR=[q(lambda p:bx(p,(0,0,.44),(.17,.13,.25),.03),(-.22,-.18,.15),(.22,.18,.72),.007,('D8304A','861E42')),*[q(lambda p,z0=z0:np.maximum(bx(p,(0,0,.44),(.174,.134,.25),.03),np.abs(p[:,2]-z0)-.018),(-.22,-.18,z0-.05),(.22,.18,z0+.05),.006,('F2C14E','A8702A'),.6) for z0 in(.32,.52)],q(lambda p:np.maximum(bx(p,(0,0,.44),(.174,.134,.252),.03),np.abs(p[:,0])-.022),(-.05,-.18,.16),(.05,.18,.72),.006,('2E3A7A','161C48'),.6),
             q(lambda p:np.minimum.reduce([cone(p,(s*.12,.13,.10),(s*.12,.24,1.0),.011,.011) for s in(-1,1)]+[cone(p,(-.12,.24,1.0),(.12,.24,1.0),.016,.016)]),(-.16,.09,.06),(.16,.28,1.04),.006,('B8C0D8','6A74A0'),.8),q(lambda p:np.minimum.reduce([cone(p,(x_,-.02,.62),(x_*1.5,-.05,.92),.018,.016) for x_ in(-.07,-.02,.04)]),(-.16,-.10,.6),(.12,.04,.96),.006,('F2FFE0','8AC86A'),.7),q(lambda p:np.minimum.reduce([np.maximum(cone(p,(x_*1.5,-.05,.90),(x_*2.4,-.09,1.12),.018,.05),np.abs(p[:,1]+.07)-.03) for x_ in(-.07,-.02,.04)]),(-.26,-.14,.86),(.18,.0,1.18),.007,('4AB85A','1E6A4A'),.8)]
        _TR+=[q(lambda p:np.maximum(np.maximum(np.hypot(p[:,1],p[:,2])-.095,np.abs(p[:,0])-.022),-9),(-.04,-.11,-.11),(.04,.11,.11),.006,BLK),q(lambda p:np.maximum(np.minimum(np.abs(p[:,1])-.012,np.abs(p[:,2])-.012),np.maximum(np.hypot(p[:,1],p[:,2])-.07,np.abs(p[:,0])-.028)),(-.04,-.09,-.09),(.04,.09,.09),.006,GLD,.6)]
    R=rz(turn)@rx(tilt);o=A(x,y,z);L=[put(p,R,o,k) for p in _TR[:-2]]
    for s in(-1,1):L+=[put(p,R@rx(spin),o+R@A(s*.19,.10,.10)*k,k) for p in _TR[-2:]]
    return L
class Hunter(Actor):
    """hold=(('l','torch'),...) ; raise_=(hand,(x,y,z)) keeps an arm up while the legs run"""
    def __init__(s,n,*a,hold=(),up=None,wob=1.,**k):
        super().__init__(n,*a,**k);s.hold=hold;s.up=up or {};s.wob=wob
        if n in HAT and not s.b.get('_hat'):s.b['_hat']=1;s.b['head']=s.b['head']+_hat(HAT[n],s.b['q'].get('long',1.))
        a0=s.air
        def air(p,t):
            p=a0(p,t) if a0 else p
            for h,(x,y,z) in s.up.items():w=t*9+s.seed*1.7;p=dict(p,**{h+'x':x+.03*math.sin(w)*s.wob,h+'y':y+.05*math.cos(w*1.1)*s.wob,h+'z':z+.07*math.sin(w*.97+1)*s.wob,h+'e':0.})
            return p
        s.air=air
    def at(s,t,dt=1/30):
        f=list(super().at(t,dt));s.tip={}
        for h,k in s.hold:
            c,F=s.B.at['hands'][h];F=np.asarray(F,float);d=F[:,0];R=F
            if np.linalg.det(R)<0:R=R@np.diag([1,1,-1.])
            u=np.array([0,0,1.]) if k not in('torch','fish','mega') else None
            r=math.radians(s.p['turn']+s.p.get('hturn',0)*.5);fw=np.array([math.sin(r),-math.cos(r),0]);sd=np.array([math.cos(r),math.sin(r),0])   # props stay upright, facing where they run
            tl=math.radians({'pan':-24,'net':-20,'broom':-28,'baton':-18}.get(k,0)+10*math.sin(t*9+s.seed));up=np.array([0,0,1.]);f2=fw*math.cos(tl)+up*math.sin(tl);u2=up*math.cos(tl)-fw*math.sin(tl);R=np.stack([sd,-f2,u2],1)
            o=c+d*.075*s.b['hk']-R@A(.075,0,0);f+=[put(q,R,o,1.) for q in prop(k)];s.tip[h]=(o+R@A(.075,-.17,0),f2)
        return f
