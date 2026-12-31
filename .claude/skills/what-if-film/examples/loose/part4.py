"""Part four of the film: the desert of lost things, the one who walks through it, and the giant who told him why.   part4.py OUT SCALE STEP shots"""
import part3 as P3
from part3 import *
import worlds_part4 as W4
from worlds_part4 import hfl,hfv
from chase import over_hand,streaks
from part1 import inhand
SH.clear()
DU.clear();DU.update(e1=2.3,e2=3.95,e3=2.4,e4=2.0,e5=2.5,e6=2.6,e7=3.6,e8=2.35,e9=1.3,ea=1.5,eb=2.1,ec=2.9,ed=2.5,ee=1.9,ef=3.4,eg=1.8,eh=2.6,ei=2.7,ej=1.4,ek=1.7,el=1.7,em=1.9,en=1.3,eo=2.0,ep=2.5,eq=1.5,er=3.4,es=2.5,et=4.7,
 f1=3.0,f2=3.0,f3=2.9,f4=1.9,f5=1.7,f6=2.6,f7=3.3,g1=2.1,g2=3.1,g3=1.9,g4=3.0,g5=2.2,g6=1.2,g7=1.05,g8=1.7,g9=2.1,h1=2.4,h2=2.2,h3=3.2,h4=2.6,h5=2.8,h6=2.9,h7=1.9,h8=2.7,h9=2.0,ha=2.6)
SETS.clear();SETS.update({k:'lost' for k in 'e1 e2 e3 e4 e5 e6 e7 e8 e9 ea eb ec ed ee eh ei'.split()},ef='yoru',eg='yoru',em='yoru',**{k:'shinda' for k in 'ej ek el en eo ep eq'.split()},**{k:'shizuka' for k in 'er es et f1'.split()},**{k:'valley' for k in 'f2 f3 f4 f5 f6 f7 h1 h2 h3 h4 h5 h6 h7'.split()},**{k:'mukashi' for k in 'g1 g2 g3 g4 g5 g6 g7 g8 g9'.split()},h8='oka',h9='oka',ha='oka')
MUTE.update(lost=1.,yoru=.80,shinda=.42,shizuka=.55,valley=1.,mukashi=1.,oka=1.)
ORDER='e1 e2 e3 e4 e5 e6 e7 e8 e9 ea eb ec ed ee ef eg eh ei ej ek el em en eo ep eq er es et f1 f2 f3 f4 f5 f6 f7 g1 g2 g3 g4 g5 g6 g7 g8 g9 h1 h2 h3 h4 h5 h6 h7 h8 h9 ha'.split()
def talk(k,a,b):
    subprocess.run=lambda c,**o:P2._run([q.replace('vo4/','vo8/') if isinstance(q,str) else q for q in c],**o)
    try:return CH.talk(k,a,b)
    finally:subprocess.run=P2._run
SUN=lambda t:((-6,-3,6),(0,3,.8),34,20,(.62,.50,.40))
fine=lambda im,t,s:vig(hot(im,k=.35),.30)
def xp(y):return 1.2*math.sin(y*.13)
def fade(cam,f):   # how much colour people have left, moment by moment
    def c(t):G.mute=f(t);return cam(t)
    return c
def onsand(h):
    a0=h.air
    def air(p,t):q=a0(p,t);return dict(q,z=q.get('z',0)+hfl(q['x'],q['y'])+.10)
    h.air=air;return h
# ---- things people lost
CASE=lambda:parts('case',lambda:[B((0,0,.20),(.72,.46,.20),('E8304A','8A1238'),1.2,.03,.028),B((0,-.47,.20),(.09,.02,.15),('6A3A2A','3A1C1C'),.7,0,.02),many([((s*.50,0,.20),(.055,.475,.212)) for s in(-1,1)],('6A3A2A','3A1C1C'),.026,.8)])
LID=lambda:parts('lid',lambda:[B((0,-.46,.055),(.72,.46,.055),('E8304A','8A1238'),1.2,.03,.028),many([((s*.50,-.46,.055),(.055,.475,.064)) for s in(-1,1)],('6A3A2A','3A1C1C'),.022,.8),B((.12,-.40,.112),(.17,.11,.006),('FFF0C8','C0A078'),.7,0,.012),B((-.22,-.55,.112),(.12,.12,.006),('5AD0D8','2A7A8A'),.7,0,.012)])
def case(o,op=0.,R=EYE,k=1.):return place3(CASE(),o,R,k)+place3(LID(),np.asarray(o,float)+R@A(0,.46,.40)*k,R@rx(-op),k)
BR=('D89A54','8E5630')
def bear(o,R=EYE,k=1.,arm=0.,nod=0.):   # arm 0 at its sides, 1 over its eyes
    b=parts('bearb',lambda:[Part(lambda p:U(.02,elp(p,(0,0,.17),(.135,.115,.155)),*[elp(p,(s*.085,-.105,.055),(.058,.105,.058)) for s in(-1,1)]),(-.2,-.26,-.02),(.2,.15,.36),.0075,['x'],BR,1.1),Part(lambda p:elp(p,(0,-.075,.17),(.075,.052,.095)),(-.1,-.15,.05),(.1,.0,.29),.006,['x'],('F6D8A8','B88A6A'),.6)])
    h=parts('bearh',lambda:[Part(lambda p:U(.012,elp(p,(0,0,.11),(.128,.112,.112)),*[elp(p,(s*.098,.0,.205),(.046,.028,.046)) for s in(-1,1)]),(-.17,-.14,-.03),(.17,.14,.27),.0070,['x'],BR,1.1),Part(lambda p:elp(p,(0,-.10,.075),(.056,.042,.042)),(-.08,-.17,.01),(.08,-.03,.13),.005,['x'],('F6D8A8','B88A6A'),.7),Part(lambda p:np.minimum(np.minimum(elp(p,(-.050,-.102,.128),(.021,.013,.023)),elp(p,(.050,-.102,.128),(.021,.013,.023))),elp(p,(0,-.140,.092),(.018,.012,.012))),(-.09,-.17,.07),(.09,-.07,.17),.0036,['x'],('1A1230','0A0618'),.4)])
    m=parts('beara',lambda:[Part(lambda p:cone(p,(0,0,0),(0,0,-.145),.044,.050),(-.07,-.07,-.22),(.07,.07,.07),.0065,['x'],BR,1.1)])
    o=np.asarray(o,float);H_=R@rx(nod);out=place3(b,o,R,k)+place3(h,o+R@A(0,0,.30)*k,H_,k)
    for s in(-1,1):
        d=A(s*.50,-.20,-.84)*(1-arm)+A(-s*.30,-.66,.72)*arm;d/=np.linalg.norm(d);u=np.cross(A(0,-1,.2),-d);u/=np.linalg.norm(u);M=np.stack([u,np.cross(-d,u),-d],1);out+=place3(m,o+R@A(s*.120,-.03,.262)*k,R@M,k*(1+.25*arm))
    return out
PAPER=lambda c,n:parts('pap'+n,lambda:[Part(lambda p:np.maximum(np.maximum(np.abs(p[:,0])-.13,np.abs(p[:,2])-.17),np.abs(p[:,1]-.012*np.sin(p[:,2]*16))-.0045),(-.15,-.04,-.19),(.15,.04,.19),.0075,['x'],c,.9)])
def viv(a):   # he keeps his colour.  he took it from somebody
    at0=a.at;a.at=lambda t,dt=1/30:[dict(q,vivid=1) for q in at0(t,dt)];return a
ASH=lambda i:PAPER(*((('F0ECF4','9E98B0'),'g') if i%2 else (('C8C4D6','7C7890'),'h')))
SHEET=lambda i:PAPER(*((('F0304A','8A1232'),'r') if i%2 else (('3A8AF0','183E9A'),'b')))
# ================================================================ THE DESERT
@shot
def e1(T):   # somebody has left a suitcase
    op=.72;c0=A(.15,1.6,.02);a=sunk(kid([(0,D(turn=10,bend=20,lx=-.2,rx=.2,ly=-.2,ry=-.2,lz=.2,rz=.2)),(op,D(bend=-14,hp=-20,lx=-.55,rx=.55,ly=-.2,ry=-.2,lz=.62,rz=.62),3.),(op+.42,D(hz=-.43,bend=22,hp=14,lx=-.34,rx=.34,ly=.12,ry=.12,lz=-.30,rz=-.30,lax=-.12,rax=.12,lay=-.42,ray=-.42,lap=40,rap=40,sq=.94),2.4),(1.75,D(hp=-14,ht=16,sq=1.),1.6)],[(0,'closed'),(op,'shock'),(op+.45,'hurt'),(1.75,'sus')],((0,'open','open'),),seed=401,air=lambda p,t:dict(p,x=.15-.40*S01((t-op)/.45),y=1.6-1.62*S01((t-op)/.45),z=-2.2 if t<op else -.62+.64*S01((t-op)/.45)+3.6*max(0,(lambda u:u*(1-u))(min(1,(t-op)/.45))))),-.03)
    def props(t):
        q=min(t,op);w=math.sin(t*46)*(.3+q)*(t<op);u=E3_((t-op)/.16);return case(c0+A(0,0,.05*abs(math.sin(t*23))*(t<op)),8*abs(math.sin(t*31))*(t<op)+112*u+swing(t-op-.14,14,16,5),ry(w*2.2)@rz(-6+w*2),1.12)
    def post(im,t,s):
        im=smoke(im,s,sum([[((.15+x,1.55,.5),.34,x*2.2,2.2,op+.03*i,.55)] for i,x in enumerate((-.4,-.15,.1,.35,.5,-.55))],[]),t,('F2FAFF','A8D4F4','5A9AD8'))
        def f(c):
            for i in range(16):splash(c,s,(.15+.10*(i%5-2),1.35-.10*(i%3),.42),t-op-.028*i,5.2-.12*i,13,i,.55)
            ringw(c,s,(-.25,-.05),t-op-.44,1.7,'EAF6FF',.4);[splash(c,s,(-.25,-.05,.03),t-op-.44,3.0,14,40+q,.45) for q in(0,1)]
        return fine(over(im,f),t,s)
    return LCam('W_lost',[a],jolt(C((0,(-1.15,-2.1,.50),(.12,1.5,.42),30,5),(op,(-1.0,-2.3,.55),(.15,1.4,.62),29,3),(op+.18,(-.9,-2.9,.80),(.1,1.0,1.15),24,-3),(T,(-.75,-2.9,.90),(-.20,.2,.62),27,1)),[(op,.12),(op+.44,.07)]),props=props,key=SUN,post=post,seed=401,hk=.9,rim=.2)
@shot
def e2(T):   # everything anyone ever lost
    a=kid([(0,D(turn=150,hz=-.02,bend=8,ht=20,lx=-.22,rx=.22)),(.5,D(turn=176,ht=-30,hp=-8),1.5),(1.3,D(ht=26,hp=-14),1.2),(2.3,D(ht=-8,hp=-22,lx=-.34,rx=.34,lz=.10,rz=.10),1.2)],[(0,'wow')],((0,'open','open'),),seed=402,walk=lambda t:D(ph=.3+t*.9,step=.16 if t<2.1 else .0,run=0),air=lambda p,t:dict(p,x=.02,y=.0+.55*min(t,2.1),z=.0))
    fall=[(-3.2,8,9,.0),(2.6,10,12,1.),(-1.,14,15,2.),(5.5,15,11,3.),(-6.5,12,13,4.)]
    def props(t):
        o=[]
        for i,(x,y,z,p) in enumerate(fall):u=max(.0,z-1.5*t);o.append(place3(yelsoft(i),(x+.7*math.sin(t*1.3+p),y,u),ry(12*math.sin(t*1.5+p))@rz(t*24+40*i),1.7))
        return o
    return LCam('W_lost',[a],C((0,(.55,-1.9,1.05),(.02,2.,1.10),30,-4),(.7,(.45,-2.7,1.35),(.0,3.,1.35),26,-2),(2.4,(-.35,-5.4,4.4),(.1,9.,2.1),22,1),(T,(-.6,-6.1,5.4),(.2,11.,2.0),21,2)),props=props,key=SUN,post=fine,seed=402,hk=.6,rim=.25)
_SF={}
def yelsoft(i):   # somebody's umbrella, on its way down
    c=[('E8304A','8A1238'),('2A9AD8','144E8A'),('8A4AC8','44207A'),('2AA87A','12604A'),('FF7AA8','A83468')][i%5]
    def mk():
        can=lambda p:elp(p,(0,0,.52),(.66,.66,.40));return [Part(lambda p:np.maximum(np.abs(can(p))-.010,.56+.035*np.abs(np.cos(4*np.arctan2(p[:,1],p[:,0])))-p[:,2]),(-.70,-.70,.48),(.70,.70,.95),.020,['x'],c,1.),Part(lambda p:np.minimum(cone(p,(0,0,-.12),(0,0,1.0),.012,.012),np.maximum(np.abs(np.hypot(p[:,0]-.045,p[:,2]+.12)-.045)-.014,np.maximum(p[:,2]+.12,np.abs(p[:,1])-.014))),(-.04,-.04,-.20),(.13,.04,1.04),.008,['x'],('8A5A3A','4A2E22'),.7)]
    return parts('soft%d'%(i%5),mk)
@shot
def e3(T):   # nobody ever came for any of it
    a=kid([(0,D(turn=-16,bend=14,hp=26,lx=-.15,rx=.15,ly=-.34,ry=-.34,lz=.10,rz=.10)),(1.0,D(hr=10,hp=30,lz=.13,rz=.13),1.),(1.6,D(hp=22,ht=-8,hr=-6,lz=.20,rz=.20,ly=-.28,ry=-.28),1.3)],[(0,'sus'),(.55,'worry'),(1.5,'sad')],((0,'open','open'),),seed=403,air=P(xp(3)*0-.1,2.4))
    def props(t):
        if 'hands' not in a.B.__dict__.get('at',{}):return []
        h=a.B.at['hands'];m=(np.asarray(h['l'][0])+np.asarray(h['r'][0]))/2;R=rz(-16+180)@rx(12);return [bear(m+A(-.01,-.05,-.20),rz(-16)@rx(-6),.92,.0,8*math.sin(t*2.1)),place3(TAG(),m+A(.19,-.14,.0),rz(-16)@ry(8*math.sin(t*3)),1.)]
    return LCam('W_lost',[a],C((0,(-.95,-.35,1.10),(-.10,2.3,1.14),38,4),(T,(-.40,-.20,1.18),(-.08,2.3,1.20),43,-1)),props=props,key=lambda t:((-2.6,-1.5,3.4),(-.1,2.4,1.),24,9,(.66,.56,.44)),post=fine,seed=403,hk=.4,rim=.3,blur=1.4,near=3.4)
TAG=lambda:parts('tag4',lambda:[Part(lambda p:np.maximum(bx(p,(0,0,-.09),(.050,.004,.080),.004),-(np.hypot(p[:,0],p[:,2]+.03)-.009)),(-.07,-.02,-.19),(.07,.02,.01),.0045,['x'],('FFF6E0','B8A08A'),.9),many([((0,-.006,-.075-.026*i),(.034,.004,.0055)) for i in range(4)],('D8223A','8A1230'),.0045,.1)])
@shot
def e4(T):   # somebody he knows
    a=kid([(0,D(turn=24,bend=-4,ht=-16,lx=-.2,rx=.2)),(.40,D(bend=-14,hp=-10,lx=-.34,rx=.34,lz=.42,rz=.42,ly=-.2,ry=-.2),2.6),(1.05,D(bend=2,turn=30,lz=.02,rz=.02,ht=-20),1.4)],[(0,'sad'),(.35,'shock'),(.85,'grin'),(1.45,'worry')],((0,'open','open'),),seed=404,air=P(-.45,2.7))
    def pos(t):
        h=.36;u=min(1,t/h);d=max(0,t-h);z=4.2*(1-u*u)+.55*max(0,(lambda v:4*v*(1-v))((t-.62)/.34) if .62<t<.96 else 0);return D(x=.50,y=2.1,z=z,turn=(-60 if t<.80 else -60+80*S01((t-.80)/.2)) if t<1.4 else 20+158*S01((t-1.4)/.22),sq=1+(.35*(1-u) if d==0 else -.30*math.exp(-d*9)*math.cos(d*26)),op=1.+.15*E3_((t-1.45)/.2),mo=1.2 if .4<t<1.3 else .3,wag=.12,ex=0)
    return LCam('W_lost',[a],jolt(C((0,(-.25,-1.5,1.05),(.0,2.4,1.20),28,-3),(1.35,(.0,-1.6,1.05),(.05,2.4,1.10),29,1),(T,(.1,-1.5,1.0),(.10,2.4,1.12),31,2)),[(.36,.06)]),props=lambda t,b=[None]:(b.__setitem__(0,b[0] or Brolly(pos)),b[0](t))[1],key=SUN,post=lambda im,t,s:fine(smoke(im,s,ruin((.5,2.,.05),.36,5,.28,4,.6,.5),t,('FFE8C8','E8B088','B8746A')),t,s),seed=404,hk=.7,rim=.25)
E5=[('cop',-3.7,9.2),('chef',-2.9,10.6),('sumo',-5.4,11.4),('girl',3.9,8.8),('cabbie',5.1,9.8),('suit',6.3,8.6),('gran',3.2,10.4),('rider',7.4,9.8),('tourist',4.6,11.6),('biglen',8.6,11.),('kit',-4.2,12.4),('omari',6.6,12.),('lulu',2.6,12.4)]
@shot
def e5(T):   # over the dunes
    B_=[]
    for i,(n,x,y) in enumerate(E5):
        h=chaser(n,x,y,0.,i,turn=-8*x/9,run=False);a0=h.air
        def air(p,t,a0=a0,i=i,x=x):q=a0(p,t);u=S01((t-.10-.07*(i*5%17))/.34);r=max(0,t-1.55-.02*i);y_=q['y']-3.6*r;return dict(q,y=y_,z=hfl(q['x'],y_)+1.75-3.4*(1-u)-.35*min(r,2))
        h.air=air;h.walk=lambda t,i=i:D(ph=i*.37+max(0,t-1.55)*2.8,step=.44 if t>1.55 else .0,run=1.);B_.append(h)
    a=kid([(0,D(turn=180,lx=-.24,rx=.24,bend=2)),(.8,D(bend=-8,hp=-10,lx=-.34,rx=.34,lz=.16,rz=.16),2.),(1.7,D(turn=172,ht=20),2.)],[(0,'shock')],((0,'open','open'),),seed=405,air=P(-.5,2.6))
    br=Brolly(lambda t:D(x=.45,y=2.7,turn=176,sq=1+.05*math.sin(t*13),op=1.05,mo=.3))
    return LCam('W_lost',[a]+B_,C((0,(-.35,-1.1,.95),(0,9,2.75),25,-3),(1.4,(-.15,-1.2,1.),(0,9,2.75),24,0),(T,(.0,-1.5,1.05),(0,9,2.6),23,3)),props=lambda t:br(t),lights=LITE(B_,r=3.4),key=SUN,post=lambda im,t,s:vig(over(beams(hot(im,k=.4),s,tipv2(B_,s),k=.8),lambda c:None),.34),seed=405,hk=.7,rim=.35)
def redb(K,x,y,seed,F=((0,'calm'),),G_=((0,'open','open'),),**o):return Actor('redcloak',[(0,D(turn=6,lx=-.40,rx=.40,ly=-.36,ry=-.36,lz=.34,rz=.44,hp=8,hr=6))]+K,F,G_,seed=seed,air=o.pop('air',None) or P(x,y),lively=o.pop('lively',.8),**o)
def dolly(K,x,y,seed,talk_=(),**o):return Actor('doll',[(0,D(turn=-8,hr=10,lx=-.13,rx=.12,ly=-.14,ry=-.10,lz=.08,rz=.02))]+K,[(0,'calm')],((0,'relax','relax'),),talk=talk_,seed=seed,air=o.pop('air',None) or P(x,y),lively=.7,**o)
def watch_(K,x,y,seed,talk_=(),**o):return Actor('eyes',[(0,D(turn=6,lx=-.36,rx=.36,ly=-.34,ry=-.34,lz=.42,rz=.42,hp=6,lt=90,rt=90))]+K,[(0,'calm')],((0,'open','open'),),talk=talk_,seed=seed,air=o.pop('air',None) or P(x,y),lively=.6,**o)
@shot
def e6(T):   # he isn't on his own
    tt=(.12,.52,.92,1.32)
    def step_(x,y,t0,s):return lambda p,t:dict(p,x=x+s*1.9*(1-E3_((t-t0)/.24)),y=y,z=.30*max(0,(lambda v:4*v*(1-v))(min(1,max(0,(t-t0)/.24))))-(6 if t<t0-.02 else 0))
    a=kid([(0,D(turn=0,bend=4,lx=-.22,rx=.22,ht=0))]+[q for i,h in enumerate((-34,34,-26,20)) for q in((tt[i]+.05,D(ht=h,hp=-8,sq=1.02),3.),)]+[(1.85,D(ht=0,hp=4,lx=-.26,rx=.26,ly=-.20,ry=-.20,lz=.22,rz=.22),1.8)],[(0,'worry'),(tt[0],'shock'),(1.2,'wow'),(1.85,'smirk')],((0,'open','open'),(1.85,'fist','fist')),seed=406,air=P(.0,1.55))
    L=[redb([(tt[0],D(lx=-.44,rx=.44,lz=.40,rz=.50),2.)],-1.95,2.6,411,air=step_(-1.95,2.6,tt[0],-1)),watch_([(tt[1],D(lz=.50,rz=.50),2.)],1.02,3.5,412,air=step_(1.02,3.5,tt[1],1)),hers([(0,D(turn=-10,rx=.34,ry=-.26,rz=.16,lx=-.24,ly=-.30,lz=.30,hr=14,hp=8,ht=-6,bend=6))],[(0,'smile')],0,0,413,ex=lambda p,t:step_(2.05,2.5,tt[2],1)(p,t)),dolly([],.98,1.35,414,air=step_(.98,1.05,tt[3],1))]
    br=Brolly(lambda t:D(x=-.80,y=1.15,turn=6,op=1.05,sq=1+.05*math.sin(t*12),mo=.6 if t<1.8 else 1.4,k=.92,lid=.35))
    return LCam('W_lost',[a]+L,jolt(C((0,(.45,-2.2,.40),(.15,2.,1.08),26,-5),(T,(.10,-2.5,.34),(.20,2.,1.14),27,3)),[(q+.2,.05) for q in tt]),props=lambda t:br(t),key=SUN,post=lambda im,t,s:fine(smoke(im,s,sum([ruin((x,y,.05),q+.2,4,.26,i,.6,.5) for i,(q,x,y) in enumerate(zip(tt,(-1.95,1.02,2.05,1.0),(2.2,3.4,2.4,1.0)))],[]),t,('FFE8C8','E8B088','B8746A')),t,s),seed=406,hk=.7,rim=.30)
H1='tourist';H2='cop'
@shot
def e7(T):   # a question of paper
    r=redb([(0,D(turn=0,lx=-.24,rx=.24,ly=-.2,ry=-.2,lz=.05,rz=.05,hp=2,bend=2)),(.20,D(rx=.46,ry=-.62,rz=.40,hr=-12,ht=-10,bend=10),1.8),(1.45,D(lx=-.46,ly=-.62,lz=.40,hr=12,ht=10),1.8),(2.7,D(hr=0,ht=0,bend=22,hp=-10,rz=.34,lz=.34),1.3)],0,2.5,421)
    B_=[Hunter(H1,[(0,D(turn=172)),(1.0,D(ht=10,bend=-6),1.5),(2.6,D(bend=-12,hp=-6),2.)],[(0,'worry')],((0,'fist','open'),),seed=422,hold=HO.get(H1,()),up=UPS.get(H1,{}),air=P(.98,.55)),Hunter(H2,[(0,D(turn=196)),(1.4,D(ht=-12,bend=-6),1.5)],[(0,'worry')],((0,'fist','open'),),seed=423,hold=HO.get(H2,()),up=UPS.get(H2,{}),air=P(-1.02,.75))]
    return LCam('W_lost',[r]+B_,C((0,(.05,-1.7,1.75),(.0,2.5,1.35),27,3),(1.6,(-.05,-1.2,1.62),(.0,2.5,1.36),30,0),(T,(-.02,-.35,1.50),(.0,2.5,1.40),33,-3)),key=lambda t:((-3.,-2.5,5.),(0,3.,1.),26,12,(.66,.54,.44)),post=fine,seed=407,hk=.6,rim=.3,blur=.9,near=6.)
def offer(t,k=1.,dy=0.):   # the two rolls, held out from below
    w=.02*math.sin(t*3);return [place3(PAPER(('F0304A','8A1232'),'r'),A(-.36+w,.42+dy,1.12+.04*math.sin(t*2.3)),rz(14)@rx(-16)@ry(-8),1.05),place3(PAPER(('3A8AF0','183E9A'),'b'),A(.38+w,.42+dy,1.12+.04*math.sin(t*2.3+2)),rz(-14)@rx(-16)@ry(8),1.05)]
@shot
def e8(T):   # sorry, just to check
    h=Hunter(H1,[(0,D(turn=0,hp=16,ht=-22)),(.55,D(ht=22),2.),(1.05,D(ht=-20,hp=12,shr=.02),2.),(1.75,D(ht=0,hp=-6,shr=.04,hr=10),1.6)],[(0,'worry'),(1.0,'sus'),(1.75,'smile')],((0,'fist','open'),),talk=[(.10,talk('hunt1',.16,2.12))],seed=424,air=P(0,1.0),lively=1.1)
    return LCam('W_lost',[h],face_cam(h,(.10,-1.35,.02),.02,36,44,2,-3,T),props=lambda t:offer(t),key=lambda t:((-2.,-2.,3.4),(0,1.,1.5),22,9,(.70,.58,.46)),post=fine,seed=408,hk=.5,rim=.3,blur=1.4,near=3.2)
def ted(T,cover,seed,t1):   # the only witness
    def props(t):
        u=E3_((t-t1)/.12) if cover else 0;q=swing(t-t1,9,34,4) if not cover else 0;return [case(A(.0,2.0,0),0,rz(8),1.15),bear(A(.02,1.95,.50),rz(10+q)@rx(-3),1.35,u,(10*u if cover else 0)+q*.6)]
    def post(im,t,s):
        k=max(0,1-(t-t1)/.9)*(t>t1);C_=np.array([1.,.32,.38] if not cover else [.30,.52,1.],np.float32);return vig(hot(im,k=.3)*(1-.45*k)+C_*im.mean(-1,keepdims=True)*.62*k,.42)
    return LCam('W_lost',[],jolt(C((0,(-.35,-.55,.86),(.02,1.9,.86),44,3),(T,(-.10,-.30,.88),(.02,1.9,.90),50,-3)),[(t1+.12*i,.05) for i in range(5 if cover else 3)]),props=props,key=lambda t:((-2.,-1.4,3.2),(0,2.,.6),24,9,(.70,.58,.46)),post=post,seed=seed,hk=.5,rim=.2,blur=1.4,near=3.2)
@shot
def e9(T):return ted(T,0,409,.10)
@shot
def ea(T):   # he has made up his mind
    h=Hunter(H2,[(0,D(turn=4,hp=-8,bend=-10,lx=-.36,rx=.36,ly=-.42,ry=-.42,lz=.50,rz=.50)),(.55,D(ht=26,bend=6,hp=8,lz=.62,rz=.62),3.),(1.0,D(ht=-20,hp=-10,lz=.48,rz=.48),3.)],[(0,'shock'),(.5,'scared')],((0,'open','open'),),talk=[(.0,talk('hunt2',.40,1.70))],seed=425,air=P(0,1.0),lively=1.9)
    return LCam('W_lost',[h],jolt(face_cam(h,(-.10,-1.42,-.05),.06,35,40,-5,4,T),[(.02,.05),(.72,.05)]),props=lambda t:offer(t),key=lambda t:((2.,-2.,3.4),(0,1.,1.5),22,9,(.70,.58,.46)),post=fine,seed=410,hk=1.,rim=.3,blur=1.4,near=3.2)
@shot
def eb(T):return ted(T,1,411,.12)
HR_=('D82E5E','6A0E40');GY=('A8A4B8','5E5A74')
@shot
def ec(T):   # she only wants to play
    d=dolly([(1.5,D(hr=20,ht=-10,hp=4),1.2),(2.05,D(hr=20,lx=-.20,rx=.18,ly=-.24,ry=-.24,lz=.24,rz=.24),2.)],.10,2.2,431,[(.15,talk('doll',.16,1.84))])
    L=Lines(26,26,7,HR_,.7,vivid=1);g=np.random.default_rng(4);Q=[(g.uniform(-1,1),g.uniform(.6,2.4),g.uniform(0,6.),g.uniform(.4,1.)) for _ in range(26)]
    def props(t):
        o=np.empty((26,26,3));u=np.linspace(0,1,26);gr=.35+1.05*S01((t-.2)/2.4)
        for i,(x,l,p,v) in enumerate(Q):
            s=u*l*gr*1.6;a=x*1.7+.35*np.sin(u*5+p+t*2.2*v);o[i,:,0]=.28+np.sin(x*1.5)*s+.10*np.sin(u*9+p+t*3)*u;o[i,:,1]=2.10-np.cos(x*1.3)*s*.95;o[i,:,2]=.03+.10*np.abs(np.sin(u*6+p-t*2.6))*u*(1.3-u)+.10*np.maximum(0,u-.80)*(1+np.sin(t*4+p))
        return [L(o,np.linspace(.040,.004,26))]
    return LCam('W_lost',[d],C((0,(-.75,-.75,.42),(.12,2.1,.62),36,-7),(T,(-.30,-.55,.52),(.12,2.1,.70),40,4)),props=props,key=lambda t:((-2.4,-1.5,3.4),(0,2.,.6),24,9,(.66,.54,.46)),post=lambda im,t,s:vig(hot(im,k=.3),.48),seed=412,hk=.5,rim=.3,blur=1.1,near=3.6)
class Tide:   # a sea of hair, one crest, coming this way
    nx,nu=90,30
    def __init__(s,cols=HR_,w=13.,flat=0):
        s.w=w;s.flat=flat;s.g=np.random.default_rng(5);i,j=np.meshgrid(np.arange(s.nu-1),np.arange(s.nx-1),indexing='ij');i,j=i.ravel(),j.ravel();a,b,c,d=i*s.nx+j,i*s.nx+j+1,(i+1)*s.nx+j+1,(i+1)*s.nx+j;F=np.r_[np.c_[a,b,c],np.c_[a,c,d]];F=F[:,::-1] if flat else F;F=np.r_[F,F[:,::-1]+s.nx*s.nu];v,n=s.mesh(0,0,1);s.part=raw(v,n,F,['x'],cols,1.);s.L=Lines(90,24,5,('FF6A8E','B0305E'),.45,vivid=1);s.L2=Lines(90,24,5,('9A1848','54082E'),.45,vivid=1);s.q=[(s.g.uniform(-.98,.98),s.g.uniform(0,6.3),s.g.uniform(.6,1.4)) for _ in range(180)]
    def pt(s,x,u,yf,t,h):   # u 0 far back -> 1 the lip
        H_=h*(1+.17*np.sin(x*.62+t*2.1)+.09*np.sin(x*1.3-t*3.)+.025*np.sin(x*3.1+t*5))
        if s.flat:y=yf+11*(1-u);return y,s.top(x,y,t,h)*np.clip((1-u)/.10,0,1)**.5-.1
        b=np.clip(u/.62,0,1);c=np.clip((u-.62)/.38,0,1);y=yf+7.5*(1-b)**1.1-c*1.0*np.sin(c*2.3)*1.15+.5*np.sin(x*.7+t);z=H_*(b*b*(3-2*b))*(1-c**1.7*.92)+.05*np.sin(u*30+x*5);return y,np.maximum(z,-.05)
    def top(s,x,y,t,h):return h*(1+.17*np.sin(x*.62+t*2.1+y*.5)+.10*np.sin(x*1.3-t*3.+y*.8)+.05*np.sin(y*2.1+t*4))
    def mesh(s,yf,t,h):
        x=np.linspace(-s.w,s.w,s.nx);u=np.linspace(0,1,s.nu);U_,X=np.meshgrid(u,x,indexing='ij');Y,Z=s.pt(X,U_,yf,t,h);X=X+.12*np.sin(U_*9+X*3+t*4);P_=np.stack([X,Y,Z],-1);N=np.cross(np.gradient(P_,axis=1),np.gradient(P_,axis=0));N/=np.linalg.norm(N,axis=2)[...,None]+1e-9;N*=np.where(N[...,2:3].mean()<0,-1,1);v=P_.reshape(-1,3);n=N.reshape(-1,3);return np.r_[v,v-n*.03].astype(np.float32),np.r_[n,-n].astype(np.float32)
    def __call__(s,yf,t,h=2.6,x0=0.):
        v,n=s.mesh(yf,t,h);v[:,0]+=x0;L=[]
        for k in range(-90,91):
            x=k/90*s.w*.98;u=np.linspace(.12,.98,20);xx=x+.16*np.sin(u*7+k+t*2);y,z=s.pt(xx,u,yf,t,h);L.append((np.stack([xx+x0,y-.012,z+.018],-1),np.tile([0,-.6,.8],(20,1)),.6+.5*(k%3==0)))
        o=np.empty((180,24,3));u=np.linspace(0,1.,24)
        for i,(q,p,l) in enumerate(s.q):x=q*s.w*.96+.45*np.sin(u*4+p+t*2.4)*u;v_=.10+.90*u*min(1,l);y,z=s.pt(x,v_,yf,t,h);o[i,:,0]=x+x0;o[i,:,1]=y-.03-.12*np.maximum(0,u-.7)*np.sin(t*5+p);o[i,:,2]=z+.05+(.12 if not s.flat else .05)*np.maximum(0,u-.6)*(1+np.sin(t*4+p))
        r=np.linspace(.085,.012,24);return [dict(put(s.part,EYE,ZERO,1.),v=v,n=n,lines=L,vivid=1),s.L(o[:90],r),s.L2(o[90:],r)]
@shot
def ed(T):   # the tide comes in
    B_=[onsand(chaser(n,x,y,4.6,i,turn=0,face=['shock','scared','shout'][i%3])) for i,(n,x,y) in enumerate((('cop',-1.5,10.6),('chef',.9,11.6),('nurse',-.3,13.),('cabbie',1.9,13.6),('sumo',-2.4,14.2),('girl',.5,15.),('suit',2.9,16.),('kit',-1.,16.4),('biglen',-3.3,17),('idol',1.4,17.6)))];W_=Tide()
    def air_(h):
        a0=h.air
        def air(p,t):
            q=a0(p,t);yf=24-9.6*t;c=S01((q['y']+1.2-yf)/1.6)
            return dict(q,z=q['z']+c*1.15*(1+.2*math.sin(t*8+q['x'])),lean=30*c*math.sin(t*7+q['x']),lz=.3+.4*c,rz=.3+.4*c,y=q['y']-c*.35)
        h.air=air;return h
    B_=[air_(h) for h in B_]
    def post(im,t,s):return vig(hot(im,k=.4),.36)
    return LCam('W_lost',B_,jolt(C((0,(-.5,.2,1.0),(.0,14,2.2),25,-4),(T,(.4,-3.2,1.2),(.0,9,2.0),23,5)),[(.3*i,.05) for i in range(1,8)]),props=lambda t:W_(24-9.6*t,t,3.0),lights=LITE(B_,r=3.),key=lambda t:((-7,-4,8),(0,8,1.),36,24,(.60,.48,.40)),post=post,seed=413,hk=1.4,rim=.34)
@shot
def ee(T):   # everyone out
    W_=Tide(w=11.,flat=1);bob=lambda x,t,y=3.2:float(W_.top(x,y,t,1.5))
    def fl(n,x,y,i):return Hunter(n,[(0,D(turn=14*math.sin(i*2),bend=-6,lx=-.44,rx=.44,ly=-.2,ry=-.2,lz=.56,rz=.56))]+[(.12+.22*q,D(ht=(26 if q%2 else -26),lz=.50+.16*(q%2),rz=.66-.16*(q%2)),3.) for q in range(8)],[(0,'shout'),(.7+.1*i,'scared')],((0,'open','open'),),seed=440+i,lively=1.7,air=lambda p,t:dict(p,x=x+.2*math.sin(t*3+i),y=y,z=bob(x,t,y)-.80+.12*math.sin(t*9+i),lean=16*math.sin(t*5+i)))
    g=Hunter('gran',[(0,D(turn=-26,hz=-.22,bend=10,rx=.42,ry=-.20,rz=.10,lx=-.2,ly=-.3,lz=.2))]+[(.0+.30*q,D(rx=.52,ry=(-.50 if q%2 else .12),rz=(.30 if q%2 else -.12),tw=(-18 if q%2 else 18)),2.6) for q in range(7)],[(0,'angry'),(1.,'stern')],((0,'fist','fist'),),seed=450,hold=(('r','pan'),),up=D(),wob=.0,lively=1.2,air=lambda p,t:dict(p,x=.55-.35*t,y=3.2,z=bob(.55-.35*t,t)-.06))
    B_=[g,fl('cop',-1.35,4.0,0),fl('sumo',2.35,4.6,1),fl('chef',-2.7,5.0,2),fl('suit',.9,5.4,3),fl('nurse',-.6,5.6,4)]
    return LCam('W_lost',B_,C((0,(-.6,-1.6,2.1),(.2,4.,2.45),27,-7),(T,(.3,-1.8,2.3),(-.1,4.,2.5),26,8)),props=lambda t:W_(1.2,t,1.50)+[case(A(.55-.35*t,3.25,bob(.55-.35*t,t)-.32),0,rz(-26)@ry(9*math.sin(t*4))@rx(7*math.sin(t*5)),1.05)],key=lambda t:((-5,-4,7),(0,4,2.),32,16,(.62,.50,.42)),post=fine,seed=414,hk=1.3,rim=.34)
def bigeye(c,x,y,r,op,lx=0.,ly=0.,al=1.):   # one eye, open by op
    if op<=.03:c.drawPath(taper(resamp([V(x-r*1.5,y),V(x,y+r*.42),V(x+r*1.5,y)],14),[1,r*.10+1,1]),fillp('1A0E36',al));return
    P_=[V(x-r*1.6,y+r*.06)]+[V(x+r*1.6*q,y-r*.98*op*(1-q*q)**.8) for q in(-.7,-.35,0,.35,.7)]+[V(x+r*1.6,y-r*.04)]+[V(x+r*1.6*q,y+r*.80*op*(1-q*q)**.8) for q in(.7,.35,0,-.35,-.7)];p=spline(P_,True,.55);c.drawPath(p,fillp('FFF6DC',al));c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);X,Y=x+lx*r*.5,y+ly*r*.3
    c.drawCircle(X,Y,r*.74,fillp('F2A81E',al));c.drawCircle(X,Y,r*.74,strk('7A3A0A',max(1.5,r*.07),al));[c.drawLine(X+math.cos(a)*r*.34,Y+math.sin(a)*r*.34,X+math.cos(a)*r*.66,Y+math.sin(a)*r*.66,strk('A85A12',max(1,r*.035),al)) for a in np.linspace(0,6.283,17)];c.drawPath(ell(X,Y,r*.17,r*.58),fillp('140A22',al));c.drawCircle(X-r*.24,Y-r*.26,r*.13,fillp('FFFFFF',al));c.drawRect(skia.Rect.MakeLTRB(x-r*2,y-r*1.2,x+r*2,y-r*(.98*op-.30)),fillp('2A1450',.32*al));c.restore();c.drawPath(p,strk('140A30',max(2.,r*.10),al))
SKY=[(-.50,.33,1.5),(-.30,.46,2.1),(-.12,.30,1.2),(.06,.50,2.6),(.24,.34,1.5),(.42,.47,1.9),(.56,.30,1.2),(-.66,.50,1.7),(.70,.46,1.6),(-.40,.20,.85),(.15,.24,.8),(.34,.20,.75),(-.20,.62,1.4),(.30,.64,1.5),(-.02,.38,.7),(-.57,.18,.6),(.50,.17,.6)]
def skyeyes(im,s,f,look=None):   # behind everything in the world, in front of nothing.  f(i)-> how open
    def g(c):
        for i,(a,e,r) in enumerate(SKY):
            q=pj(s,(s.e[0]+300*math.sin(a)*math.cos(e),s.e[1]+300*math.cos(a)*math.cos(e),s.e[2]+300*math.sin(e)))
            if q:l=look(i) if look else (0,.6);bigeye(c,q[0][0],q[0][1],r*34*s.l/24,f(i),*l)
    o=over(im,g);m=np.clip((s.dep-200)/50,0,1).astype(np.float32)[...,None];return im*(1-m)+o*m
@shot
def ef(T):   # the night watchman
    w=watch_([(0,D(turn=0,lx=-.12,rx=.12,ly=-.30,ry=-.30,lz=.10,rz=.10,hp=18)),(1.72,D(lx=-.46,rx=.46,ly=-.30,ry=-.30,lz=.52,rz=.52,hp=-6,bend=-6),3.)],0,4.2,461,[(.10,talk('eyes',.32,3.12))]);on=1.72;g=np.random.default_rng(8);E_=[(g.uniform(260,1660),g.uniform(120,960),g.uniform(16,50),.12+1.45*g.random()**.8) for _ in range(30)]
    def pre(im,t,s):
        if t<on:return im*np.array([.10,.09,.16],np.float32)
        return skyeyes(im*(1+.7*max(0,1-(t-on)/.25)),s,lambda i:min(1.,E3_((t-on-.018*i)/.12))*(1-.94*(abs((t*1.3+i*.37)%2.6-.1)<.05)),lambda i:(.5*math.sin(t*2+i),.7))
    def post(im,t,s):
        if t>=on:return vig(im,.45)
        a=s.a[...,0:1];im=im*(1-a)+a*np.array([.030,.024,.065],np.float32)
        return over(im,lambda c:[bigeye(c,x,y,r,E3_((t-t0)/.10)*(1-.95*(abs(t-t0-.55)<.05)),.7*math.sin(t*5+x),.3*math.cos(t*4+y)) for x,y,r,t0 in E_ if t>t0])
    return LCam('W_yoru',[w],jolt(C((0,(.0,.2,1.55),(.0,4.2,1.50),40,0),(on-.01,(.0,.7,1.52),(.0,4.2,1.50),42,-2),(on,(.40,1.35,.62),(.0,4.2,1.50),25,-6),(T,(-.30,1.05,.58),(.0,4.2,1.58),25,4)),[(on,.10)]),key=lambda t:((-3,-2,6),(0,4.2,1.),26,10,(1.0,.92,.80) if t>=on else (.02,.02,.04)),pre=pre,post=post,seed=415,hk=.6,rim=.4)
@shot
def eg(T):   # nobody moves
    N=[('cop',-2.4,6.),('chef',-1.,5.2),('girl',.35,6.2),('sumo',1.7,5.4),('cabbie',2.9,6.6),('nurse',-3.6,7.4),('suit',-.4,8.),('biglen',1.2,8.6),('rider',4.3,8.4),('kit',-1.9,9.6)];B_=[]
    for i,(n,x,y) in enumerate(N):
        s_=(-1)**i;h=Hunter(n,[(0,D(turn=8*s_,step=.4,hp=-20,bend=-4,lx=-.30,rx=.30,ly=-.30*s_,ry=.30*s_,lz=.30,rz=.30,lay=-.22*s_,ray=.22*s_)),(.9+.02*i,D(ht=20*s_,hp=-26),1.4)],[(0,'scared' if i%3 else 'shock')],((0,'fist','fist'),),seed=470+i,hold=HO.get(n,()),up=UPS.get(n,{}),lively=.3,air=lambda p,t,x=x,y=y,i=i:dict(p,x=x+.012*math.sin(t*62+i),y=y,z=0));B_.append(onsand(h))
    def pre(im,t,s):
        im=skyeyes(im,s,lambda i:1.-.95*(abs(t-.9-.03*i)<.05),lambda i:(.75*math.sin(1.2+t*3.4+i*.2),.8));sw=lambda i:N[i%10][1]+1.3*math.sin(t*3+i)
        return spotl(im,s,[((a*42,46,30),(sw(i),N[i%10][2],.0),1.1) for i,a in enumerate((-.9,-.5,-.1,.35,.7,1.))],.50)
    return LCam('W_yoru',B_,C((0,(-1.5,.2,.62),(.0,7.,1.95),22,-6),(T,(.6,-.1,.70),(.3,7.,2.0),22,4)),key=lambda t:((0,-1,9),(.2,6.5,0),30,14,(1.0,.92,.72)),pre=pre,post=lambda im,t,s:vig(im,.44),seed=416,hk=.5,rim=.42)
@shot
def eh(T):   # for four minutes, it works
    B_=[]
    for i,(n,x,y) in enumerate((('cop',-3.,8.),('suit',-1.4,9.4),('chef',.2,8.2),('nurse',1.9,9.),('sumo',3.6,8.6),('girl',-4.6,10.),('cabbie',5.4,10.4),('builder',2.8,11.4),('tourist',-2.2,11.8),('idol',.8,12.2),('rider',-6.2,12.6),('biglen',7.2,12.6))):B_.append(onsand(chaser(n,x,y,3.4,i,turn=180-7*x,face='scared')))
    jp=lambda t:.42*abs(math.sin((t+.05)*7.2));a=kid([(0,D(turn=160,lx=-.40,rx=.40,lz=.85,rz=.85,ly=-.05,ry=-.05,hp=-14))]+[(.2+.44*q,D(turn=160 if q%2 else 196,ht=(-20 if q%2 else 20),lz=.70+.2*(q%2),rz=.90-.2*(q%2)),2.6) for q in range(6)]+[(1.75,D(turn=24,ht=10,hp=-6,lz=.8,rz=.8),2.4)],[(0,'laugh'),(1.75,'laugh')],((0,'fist','fist'),),seed=417,air=lambda p,t:dict(p,x=-.55,y=1.7,z=jp(t)))
    br=Brolly(lambda t:D(x=.55,y=1.8,z=.5*abs(math.sin(t*7.2+1.2)),turn=170+t*430,sq=1+.14*math.sin(t*14.4),op=1.05,mo=1.4,sway=1.))
    return LCam('W_lost',[a]+B_,C((0,(.1,-2.2,.80),(0,7,1.75),25,-3),(T,(-.2,-2.7,1.0),(0,7,1.70),24,3)),props=lambda t:br(t),lights=LITE(B_,r=2.6),key=SUN,post=fine,seed=417,hk=.8,rim=.28)
def two(name,f):   # the same place in another state, wherever f(depth,t) says so
    def pre(im,t,s):
        w2=cam3.set3(name);w2.V,w2.lens,w2.t,w2.L,w2.key,w2.hole=s.S.V,s.S.lens,t,s.S.L,s.S.key,0.;w2.spot();i2,_=w2.draw(s.M,None,0,s.e);m=np.clip(f(s.dep,t),0,1);m=(np.floor(m*4+.5)/4)[...,None].astype(np.float32);return im*(1-m)+i2*m
    return pre
@shot
def ei(T):   # and then somebody walks through it
    my=lambda t:16.5-3.05*t;m=mayor_([(0,D(turn=0,lx=-.17,rx=.17,ly=.02,ry=-.02,lz=.02,rz=.02,hp=2)),(1.6,D(hr=5,ht=8),1.)],[(0,'smile')],((0,'relax','fist'),),seed=481,walk=lambda t:D(ph=.1+t*1.72,step=.30,run=0),air=lambda p,t:dict(p,x=xp(my(t)),y=my(t),z=.0),lively=.4,k=1.06)
    a=kid([(0,D(turn=180,lx=-.36,rx=.36,lz=.6,rz=.6)),(.55,D(lx=-.24,rx=.24,lz=.02,rz=.02,bend=4),1.8)],[(0,'shock')],((0,'open','open'),),seed=482,air=P(-1.25,2.0))
    L=[redb([(0,D(turn=180))],-2.25,5.4,483),hers([(0,D(turn=184,rx=.34,ry=-.26,rz=.10,lx=-.2,lz=.1))],[(0,'smile')],2.5,5.0,484)]
    br=Brolly(lambda t:D(x=1.45,y=2.2,turn=180,op=1.05-.14*S01((t-.9)/.3),sq=1-.10*S01((t-.9)/.3)))
    f=LCam('W_lost',[viv(m),a]+L,C((0,(.15,-2.6,1.55),(.45,12,1.9),26,0),(T,(.20,-1.5,1.45),(.45,9,1.55),30,0)),props=lambda t:br(t),key=lambda t:((-6,-3,8),(0,5,.8),36,24,(.60,.50,.42)),pre=two('W_shinda',lambda d,t:(d-(my(t)+1.5))/2.6+.5),post=lambda im,t,s:vig(im,.30+.25*S01(t/T)),seed=418,hk=.3,rim=.25);f.also=[m,a]+L;return f
@shot
def ej(T):   # where he puts his feet
    my=lambda t:3.9-1.72*t;m=mayor_([(0,D(turn=0,lx=-.17,rx=.17,ly=.02,ry=-.02))],[(0,'smile')],((0,'relax','relax'),),seed=485,walk=lambda t:D(ph=.12+t*1.05,step=.34,run=0),air=lambda p,t:dict(p,x=0,y=my(t)),lively=.2)
    n=64;L1,L2=Lines(n,16,6,HR_,.7,vivid=1),Lines(n,16,6,GY,.7);g=np.random.default_rng(3);Q=[(g.uniform(-2.3,2.3),g.uniform(-1.6,4.4),g.uniform(-.9,.9),g.uniform(.5,1.2),g.uniform(0,6)) for _ in range(n)]
    def props(t):
        u=np.linspace(0,1,16);a_=np.zeros((n,16,3));b_=np.zeros((n,16,3));a_[...,2]=b_[...,2]=-9;a_[...,1]+=u*.01;b_[...,1]+=u*.01
        for i,(x,y,d,l,p) in enumerate(Q):
            dead=y>my(t)-.75-.25*math.sin(p);w=.12*np.sin(u*7+p+(0 if dead else t*3));P_=np.stack([x+np.sin(d)*u*l+w*np.cos(d),y-np.cos(d)*u*l+w*np.sin(d),.03+(0*u if dead else .07*np.abs(np.sin(u*5+p+t*3)))],-1);(b_ if dead else a_)[i]=P_
        return [L1(a_,np.linspace(.040,.008,16)),L2(b_,np.linspace(.034,.006,16))]
    def pre(im,t,s):return two('W_lost',lambda d,t:((my(t)+1.15)-d)/.9+.5)(im,t,s)
    f=LCam('W_shinda',[viv(m)],C((0,(-.75,-1.4,.24),(.0,3.2,.34),34,-5),(T,(-.62,-2.25,.20),(.0,1.9,.78),27,-2)),props=props,key=lambda t:((-3,-2,4.),(0,2,.2),26,10,(.56,.54,.56)),pre=pre,post=lambda im,t,s:vig(im,.45),seed=419,hk=.3,rim=.2);return f
@shot
def ek(T):   # red, or blue
    go=.74;r=redb([(0,D(turn=0,lx=-.44,ly=-.52,lz=.36,rx=.44,ry=-.52,rz=.36,bend=8)),(.38,D(hp=20,bend=14,lz=.16,rz=.16,hr=0),1.4)],0,3.2,486,air=lambda p,t:dict(p,x=0,y=3.2,z=0 if t<go else -9));m=mayor_([(0,D(turn=180,lx=-.17,rx=.17,ly=.02,ry=-.02)),(.10,D(rx=.30,ry=-.52,rz=.42),2.)],[(0,'smile')],((0,'relax','point'),),seed=487,air=P(1.05,.95),lively=.4)
    g=np.random.default_rng(6);S_=[(g.uniform(-.42,.42),g.uniform(-.2,.2),g.uniform(.2,1.95),g.uniform(-1.3,1.3),g.uniform(-.7,.7),g.uniform(0,360),g.uniform(-420,420)) for _ in range(34)]
    def props(t):
        if t<go:return []
        u=t-go;return [place3(ASH(int(x<0)),(x+dx*u*1.2,3.1+y+dy*u,max(.03,z+.9*u-2.6*u*u+.06*math.sin(u*14+a0))),rz(a0+w*u)@rx(w*.8*u if z+.9*u-2.6*u*u>.03 else 88)@ry(40*math.sin(u*9+a0)),1.) for x,y,z,dx,dy,a0,w in S_]
    return LCam('W_shinda',[r,viv(m)],fade(jolt(C((0,(-.65,-1.8,1.30),(.05,3.1,1.25),29,2),(T,(-.45,-1.5,1.15),(.05,3.1,1.0),31,-2)),[(go,.04)]),lambda t:1-.90*S01((t-.22)/.42)),props=props,key=lambda t:((-3,-2,5.),(0,3,1.),26,11,(.62,.60,.62)),post=lambda im,t,s:vig(im,.42),seed=420,hk=.4,rim=.25)
@shot
def el(T):   # the light in the hole
    off=.86;d=dolly([(0,D(hr=8,ht=0,hp=-2)),(.50,D(hr=-6,hp=6),1.2),(off,D(hr=34,hp=34,lx=-.12,rx=.12,lz=-.08,rz=-.08),1.5)],.0,2.2,488)
    def post(im,t,s):
        F,h=d.B.at['head'];p=np.asarray(h)+np.asarray(F)@A(.036,-.085,.115)
        q=pj(s,p);k=1-S01((t-off+.5)/.12)*(1-.8*(abs(t-off+.28)<.04))
        if q:yy,xx=np.mgrid[:H,:W]/SC;r=300/q[1]*s.l/24;w=np.clip((im[...,0]-im[...,2]-.10)*5,0,1)*(np.hypot(xx-q[0][0],yy-q[0][1])<r);im=im*(1-(w*(1-k)*.90)[...,None])
        return vig(im,.48)
    return LCam('W_shinda',[d],fade(face_cam(d,(.10,-1.25,.02),-.03,38,43,4,-3,T),lambda t:1-.94*S01((t-.10)/.6)),key=lambda t:((-2,-1.5,3.),(0,2.2,.6),24,8,(.64,.62,.64)),post=post,seed=421,hk=.3,rim=.3,blur=1.4,near=2.4)
@shot
def em(T):   # one by one
    cl=lambda i:.10+.082*((i*7)%17)
    w=watch_([(0,D(turn=172,lx=-.42,rx=.42,ly=-.30,ry=-.30,lz=.46,rz=.46,hp=-14)),(.75,D(hz=-.20,bend=14,hp=10,lz=.10,rz=.10),1.2),(1.35,D(hz=-.40,bend=26,hp=30,lx=-.24,rx=.24,lz=-.10,rz=-.10),1.4)],0,5.2,489)
    def pre(im,t,s):k=1-.62*S01(t/1.6);return skyeyes(im*np.array([k,k,k*.96+.04],np.float32),s,lambda i:1-S01((t-cl(i))/.10),lambda i:(.2*math.sin(i),.8))
    return LCam('W_yoru',[w],fade(C((0,(.25,-1.0,.75),(.0,6.,3.2),20,2),(T,(.0,.2,.70),(.0,6.,2.7),21,0)),lambda t:.85-.7*S01(t/1.5)),key=lambda t:((0,1,8),(0,5.2,.5),26,9,tuple(q*(1-.72*S01(t/1.6)) for q in(1.,.92,.75))),pre=pre,post=lambda im,t,s:vig(im,.5),seed=422,hk=.3,rim=.4)
@shot
def en(T):   # she tried
    ht=.62;m=mayor_([(0,D(turn=-62,lx=-.17,rx=.17,ly=.02,ry=-.02)),(.34,D(lx=-.62,ly=-.22,lz=.46,ht=6),3.)],[(0,'smile'),(.5,'smirk')],((0,'open','relax'),),seed=490,air=P(.75,3.0),lively=.3)
    w=hers([(0,D(turn=66,rx=.44,ry=-.36,rz=.66,lx=-.4,ly=.1,lz=.4,bend=14,hp=-8,lay=.4,ray=-.4)),(ht-.12,D(rx=.42,ry=-.66,rz=.22,bend=26),4.)],[(0,'smile')],0,0,491,ex=lambda p,t:dict(p,x=-3.6+3.35*min(1,t/ht)-0*t,y=3.05,z=.95*math.sin(math.pi*min(1,t/ht)*.92)+.05,sd=(.55,-.55,.62)))
    def post(im,t,s):
        im=vig(streaks(im,s,lambda t:(np.array([-3.6+5.4*t,3.,1.]),),t,18,3,.4) if 0 else im,.4);u=t-ht
        if 0<=u<.066:return np.clip(np.repeat((np.abs(im.mean(-1,keepdims=True)-.42)>.20).astype(np.float32),3,2),0,1)
        if u>=.066:im=im*max(0,1-(u-.066)/.16)+.0
        return im
    return LCam('W_shinda',[viv(m),w],jolt(C((0,(-1.6,-1.3,.9),(-1.2,3.,1.4),24,-8),(ht,(-.7,-1.0,1.0),(.1,3.,1.45),28,4),(T,(-.7,-1.0,1.0),(.1,3.,1.45),29,4)),[(ht,.12)]),key=lambda t:((-3,-2,5.),(0,3,1.),28,11,(.66,.64,.66)),post=post,seed=423,hk=.9,rim=.3)
BIGS=lambda s:parts('bigs%d'%s,lambda:[Part(lambda p:np.maximum(cone(p,(s*.012,0,.02),(s*.004,0,-.98),.062,.004),np.abs(p[:,1]-s*.010)-.009),(-.09,-.04,-1.02),(.09,.04,.10),.0065,['x'],('E8ECFA','8088B8'),1.1),Part(lambda p:np.minimum(cone(p,(0,0,.0),(-s*.05,0,.20),.026,.022),np.hypot(np.hypot((p[:,0]+s*.115)/1.,(p[:,2]-.33)/1.25)-.090,p[:,1])-.022),(-.26,-.04,-.05),(.26,.04,.50),.0065,['x'],('F2B82E','A8641E'),1.1),Part(lambda p:np.hypot(np.hypot(p[:,0],p[:,2]),np.maximum(np.abs(p[:,1])-.02,0))-.026,(-.05,-.06,-.05),(.05,.06,.05),.005,['x'],('E8304A','8A1238'),.8)])
@shot
def eo(T):   # what's left
    L=Lines(1,40,6,RED,.6,vivid=1)
    def props(t):
        u=np.linspace(0,1,40);x=.05+u*1.9+.0*u;z=.62+.16*np.sin(u*7-t*5.5)*u+.10*np.sin(u*13-t*8)*u-.18*u+.30*u*u;return [place3(BIGS(1),(0,2.2,.80),rz(14)@ry(9),1.),place3(BIGS(-1),(0,2.2,.80),rz(14)@ry(-7),1.),L(np.stack([x,2.2+.35*np.sin(u*5-t*4)*u,z+.18],-1)[None],np.linspace(.016,.006,40))]
    return LCam('W_shinda',[],C((0,(-1.05,-.9,.35),(.25,2.2,.62),32,-3),(T,(-.70,-.6,.40),(.30,2.2,.66),34,2)),props=props,key=lambda t:((-3,-1.5,3.6),(0,2.2,.4),26,8,(.70,.68,.70)),post=lambda im,t,s:vig(im*min(1,t/.12+.2),.5),seed=424,hk=.3,rim=.2,blur=1.3,near=3.4)
@shot
def ep(T):   # one left
    go=1.62;m=mayor_([(0,D(turn=-28,bend=8,hp=14,lx=-.17,rx=.17,ly=.02,ry=-.02)),(.45,D(bend=20,hp=8,hr=0,rx=.24,ry=-.72,rz=.20),1.1),(go,D(bend=6,hp=-16,rx=.4,ry=-.4,rz=.5),3.)],[(0,'smile'),(go,'sus' if 0 else 'stern')],((0,'relax','relax'),(.45,'relax','claw')),seed=492,air=P(1.42,3.7),k=1.12,lively=.4)
    a=kid([(0,D(turn=172,bend=-4,lx=-.2,rx=.2)),(.55,D(bend=-12,lx=-.3,rx=.3,lz=.2,rz=.2,ht=-14),2.),(1.05,D(lx=-.34,ly=-.5,lz=.4,rx=.30,ry=-.45,rz=.30,bend=6),2.6)],[(0,'scared'),(1.0,'shout')],((0,'open','open'),),seed=493,talk=[(1.0,talk('inky5',4.45,5.06))],air=P(-.95,1.6))
    br=Brolly(lambda t:D(x=.22,y=2.15,turn=180,op=.92+.02*math.sin(t*40)+.62*E3_((t-go)/.14),sq=.95+.03*math.sin(t*38)+.35*E3_((t-go)/.12),k=1.15,mo=.3 if t<go else 1.6,z=.0))
    def post(im,t,s):
        u=t-go;im=smoke(im,s,sum([ruin((x,3.0,.1),go,5,.42,i,.9,1.) for i,x in enumerate((-1.4,-.4,.6,1.6))],[]),t,('ECEAF4','B8B4CC','7E7A9A')) if u>0 else im
        if u>0:im=rush(im,u,34,3,.6,(1080,560));im=np.clip(im+.5*max(0,1-u/.12),0,1)
        return vig(im,.42)
    return LCam('W_shinda',[viv(m),a],jolt(C((0,(.0,-1.5,.95),(-.05,4.0,1.42),28,3),(1.5,(.05,-1.2,.90),(-.02,4.0,1.42),31,5),(T,(-.1,-2.1,.9),(.0,4.0,1.3),24,-4)),[(go,.14)]),props=lambda t:br(t),key=lambda t:((-3.4,-1.5,5.),(0,3,1.),28,10,(.64,.62,.66)),post=post,seed=425,hk=.6,rim=.3)
@shot
def eq(T):   # last gust
    px=lambda t:A(-1.0+3.4*t,6+7.5*t,3.4+9.0*t-2.0*t*t);a=kid([(0,D(turn=-30,rx=.16,ry=-.06,rz=.97,lx=-.42,ly=.05,lz=.15,bend=-10,lay=.35,ray=.5,lap=-30,rap=-30,hr=6)),(.5,D(turn=20,lay=.5,ray=.3),1.8),(1.0,D(turn=-14,lay=.3,ray=.5,ht=-16),1.8)],[(0,'shock'),(.8,'scared')],((0,'open','fist'),),seed=494,air=lambda p,t:dict(p,x=px(t)[0],y=px(t)[1],z=px(t)[2],lean=-14+10*math.sin(t*5)))
    br=Brolly(over_hand(a,lambda t:D(turn=-20+30*math.sin(t*3),lean=-10+8*math.sin(t*5),op=1.22,sq=1.05,mo=1.5,k=1.12)))
    def cam(t):p=px(t);return p+A(-.9-.3*t,-3.3,-1.5+.5*t),p+A(.10,0,1.20),23,-10+12*t
    return LCam('W_shinda',[a],cam,props=lambda t:br(t) if a.B.__dict__.get('at') else [],key=lambda t:(tuple(px(t)+A(-3,-4,4)),tuple(px(t)+A(0,0,1)),24,10,(.70,.68,.72)),post=lambda im,t,s:vig(rush(im,t,30,5,.55,(960,620)),.36),seed=426,hk=1.2,rim=.35)
KN=D(turn=0,hz=-.40,bend=14,hp=24,lx=-.22,rx=.16,ly=-.34,ry=-.34,lz=.02,rz=.02,lay=-.10,ray=.34,rap=-50)
def wet(im,t,s,k=.45,n=150):
    r=np.random.default_rng(int(t*30+.5)*7+3)
    def f(c):
        for _ in range(n):z=r.uniform(.35,1.)**1.5;x,y=r.uniform(-100,2000),r.uniform(-120,1080);L_=150*z+30;c.drawLine(x,y,x-L_*.12,y+L_,strk('EEF4FF',1.0+1.5*z,k*(.4+z*.6)))
        for _ in range(26):   # rings where it lands
            p=(r.uniform(-4,4),r.uniform(.2,9),.02);q=pj(s,p)
            if q:c.drawPath(ell(q[0][0],q[0][1],90/q[1]*s.l/24,30/q[1]*s.l/24),strk('EEF4FF',1.6,k*.8))
    return vig(over(im,f),.42)
def lap(op,lid,mo=.2,k=1.0,x=.0,y=2.0):   # the umbrella lying across his knees
    return lambda t:D(x=x-.60+.0*t,y=y-.60,z=.27+.010*math.sin(t*3),turn=0,lean=80,pitch=-10,op=op(t),lid=lid(t),mo=mo,sq=1.,k=k,wag=.02)
@shot
def er(T):   # good tape, though
    a=kid([(0,D(KN,hp=20,turn=6)),(1.3,D(hp=26,hr=8),1.),(2.7,D(hp=30,hr=4),1.)],[(0,'worry'),(1.3,'sad')],((0,'open','open'),),seed=495,air=P(0,2.0),lively=.7)
    br=Brolly(lap(lambda t:.92-.10*S01(t/2.),lambda t:.45+.10*math.sin(t*4)+.55*S01((t-2.65)/.45),.15,x=.12,y=1.72),[(.55,talk('kasa2',.24,2.02))])
    return LCam('W_shizuka',[a],C((0,(-.35,-1.75,1.30),(.14,1.8,.74),36,-4),(T,(-.20,-1.35,1.25),(.12,1.8,.76),39,0)),props=lambda t:br(t),key=lambda t:((-2.4,-1.2,3.4),(0,2,.6),26,9,(.66,.70,.82)),post=lambda im,t,s:wet(im,t,s),seed=427,hk=.35,rim=.35,blur=1.4,near=3.)
@shot
def es(T):   # no
    a=kid([(0,D(KN,turn=-14,hp=22,lz=-.16,rz=-.18,lx=-.20,rx=.20,ly=-.26,ry=-.26)),(.30,D(hp=10,ht=8,shr=.10,lz=-.10,rz=-.12),2.2),(.86,D(hp=16,ht=-8),2.2),(1.42,D(hp=40,hr=0,ht=0,shr=.14),1.2)],[(0,'sad'),(.28,'cry'),(1.4,'cry')],((0,'fist','fist'),),seed=496,talk=[(.20,talk('inky5',5.70,7.68))],air=P(0,2.0),lively=.9)
    br=Brolly(lap(lambda t:.80-.52*S01((t-.2)/1.8),lambda t:1.,.05,x=.42,k=.92))
    return LCam('W_shizuka',[a],face_cam(a,(.40,-1.55,.10),.05,35,39,3,-2,T),key=lambda t:((2.2,-1.4,3.2),(0,2,.9),24,8,(.66,.70,.84)),post=lambda im,t,s:wet(im,t,s,.4,120),seed=428,hk=.35,rim=.4,blur=1.6,near=2.8)
@shot
def et(T):   # the same picture as this morning
    a=kid([(0,D(KN,turn=8,hz=-.40,hp=26,rx=.36,ry=-.26,rz=.20,lx=-.16,ly=-.30,lz=-.06)),(2.4,D(hp=36,shr=.06),.8)],[(0,'sad')],((0,'relax','fist'),),seed=497,air=P(0,3.0),lively=.6)
    g=inhand(a,lambda t:D(turn=0,lean=-17+1.5*math.sin(t*2.2),pitch=-4,flop=.8,op=.92,shake=.5,sl=-.12))
    return LCam('W_shizuka',[a],C((0,(.5,-1.4,1.0),(.05,3.,.95),30,1),(T,(1.1,-5.6,2.9),(.0,5.,1.55),24,0)),props=lambda t:g(t) if a.B.__dict__.get('at') else [],key=lambda t:((-2.5,.0,5.),(0,3,.4),24,8,(.72,.76,.90)),post=lambda im,t,s:wet(im,t,s,.5,190),seed=429,hk=.25,rim=.35)
# ================================================================ THE VALLEY
MOONK=lambda x=0.,y=3.,k=1.:(lambda t:((3.5,-3.5,7.),(x,y,.9),30,18,(.50*k,.60*k,.66*k)))
val=lambda im,t,s:vig(hot(im,k=.5),.34)
GK=12.5
def giant(K,seed,x=0.,y=46.,z=-7.,talk_=(),turn=0,k=GK,**o):   # as tall as the sky
    zf=z if callable(z) else (lambda t:z)
    def air(p,t):
        d=0.
        for a,f in talk_:
            v=f(t-a)
            if v:d={'A':1.,'O':.8,'E':.6,'M':.15}[v]
        s_=o_.get('d',0.);o_['d']=s_+(d-s_)*.35;return dict(p,x=x,y=y,z=zf(t),hp=p['hp']-5.5*o_['d'],hz=p['hz']+.010*o_['d'])
    o_={};return Actor('bones',[(0,D(turn=turn,bend=10,hp=12,hr=2,lx=-.56,rx=.56,ly=-.20,ry=-.20,lz=.10,rz=.10,lax=-.1,rax=.1))]+K,[(0,'calm')],((0,'claw','claw'),),seed=seed,air=air,k=k,lively=.45,sp=.62,**o)
BONE=('F0E8DA','9C90B4')
FB=lambda:parts('fing',lambda:[Part(lambda p:np.minimum.reduce([U(.10,cone(p,(0,a+.25,0),(0,b-.25,0),r*.80,r*.80),elp(p,(0,a+.18,0),(r*1.12,.34,r*1.05)),elp(p,(0,b-.18,0),(r*1.12,.34,r*1.05))) for a,b,r in((0,2.1,.30),(2.2,4.9,.36),(5.0,8.6,.42))]),(-.55,-.35,-.55),(.55,8.9,.55),.040,['x'],BONE,1.25),Part(lambda p:np.maximum(elp(p,(0,-.10,.10),(.26,.42,.20)),-(p[:,2]-.02)),(-.35,-.60,-.10),(.35,.40,.40),.025,['x'],('D8CCBE','7E7298'),.9),many([((.20*math.sin(i*2.3),.9+i*.78,.33),(.05+.03*(i%2),.16,.025)) for i in range(9)],('5AC86A','2A7A4A'),.018,.5)])
def finger(o,yaw=0.,pitch=0.,k=1.):return place3(FB(),o,rz(yaw)@rx(pitch),k)
def pit(a,o,yaw=0.):   # sitting on it
    return a
SIT=D(hz=-.41,bend=2,hp=-4,lx=-.26,rx=.26,ly=-.02,ry=-.02,lz=-.02,rz=-.02,lax=-.05,rax=.05,lay=-.46,ray=-.46,laz=-.18,raz=-.18)
JB=lambda:parts('jzb',lambda:[Part(lambda p:U(.02,np.maximum(np.hypot(p[:,0],p[:,1])-.24,np.abs(p[:,2]-.05)-.05),cone(p,(0,0,.1),(0,0,.50),.175,.145),elp(p,(0,0,.70),(.165,.165,.17)),elp(p,(.13,-.11,.33),(.050,.055,.05)),elp(p,(-.13,-.11,.33),(.050,.055,.05))),(-.28,-.28,-.02),(.28,.28,.90),.0085,['x'],('C4C0D2','726C94'),1.1),Part(lambda p:np.minimum.reduce([np.linalg.norm((p-A(s*.055,-.150,.715))*A(1,1,2.6),axis=1)-.024 for s in(-1,1)]+[np.linalg.norm((p-A(0,-.158,.650))*A(1,1,3.),axis=1)-.022]),(-.10,-.20,.62),(.10,-.10,.75),.0042,['x'],('3A3454','1E1A34'),.3)])
BIB=lambda:parts('jzr',lambda:[Part(lambda p:np.maximum(np.abs(elp(p,(0,-.02,.40),(.205,.205,.20)))-.010,np.maximum(p[:,2]-.54,.34+.10*np.abs(p[:,0])*3-.05-p[:,2]+.0)),(-.24,-.26,.24),(.24,.22,.60),.0075,['x'],('E8304A','8A1238'),1.)])
def jiz(x,y,turn=0,k=1.,z=0.,bib=1):return place3(JB(),(x,y,z),rz(turn),k)+(place3(BIB(),(x,y,z),rz(turn),k) if bib else [])
TAPE=lambda:parts('tape',lambda:[Part(lambda p:np.maximum(np.maximum(np.abs(p[:,0])-.016,np.abs(p[:,2]+.05-.0*p[:,0])-.075),np.abs(p[:,1]-.02*np.sin(p[:,2]*30))-.0045),(-.04,-.05,-.15),(.04,.05,.05),.0050,['x'],('FFD23E','C0722A'),.9)])
SM5=(-1.12,1.55)   # the smallest one
def smallest(t,wind=1.):R=ry(18*math.sin(t*3.1)*wind)@rx(-14+9*math.sin(t*4.3));return jiz(*SM5,24,.62)+[dict(q,vivid=1) for q in place3(TAPE(),(SM5[0]+.13*.62+.045,SM5[1]-.175*.62,.335*.62),rz(24)@R,.85)]
@shot
def f1(T):   # he keeps walking.  somebody puts the lights on
    y=lambda t:.6+.92*t;a=kid([(0,D(turn=172,bend=6,hp=18,lx=-.17,rx=.20,ry=-.10,rz=.02)),(1.7,D(hp=-6,ht=22),1.4),(2.35,D(ht=-20,hp=-12),1.5)],[(0,'sad'),(1.7,'sus')],((0,'relax','fist'),),seed=501,walk=lambda t:D(ph=t*1.15,step=.20,run=0),air=lambda p,t:dict(p,x=.05,y=y(t)))
    g=inhand(a,lambda t:D(turn=0,lean=12,pitch=158,op=.24,sl=.30));fr=lambda t:1.5+26*max(0,t-1.35)**1.5
    f=LCam('W_shizuka',[a],fade(C((0,(-.9,-2.3,1.3),(.1,3.,1.35),25,-2),(1.4,(-.7,-1.9,1.35),(.1,4.,1.8),24,0),(T,(-.45,-1.7,1.45),(.2,6.,2.5),22,1)),lambda t:.55+.45*S01((t-1.4)/.7)),props=lambda t:g(t) if a.B.__dict__.get('at') else [],key=lambda t:((-2.5,-.5,5.),(0,y(t),.6),24,12,(.62,.66,.78)),pre=two('W_valley',lambda d,t:(fr(t)-d)/3.+.5 if t>1.35 else np.zeros_like(d)),post=lambda im,t,s:vig(hot(im,k=.4*S01((t-1.5)/.8)),.4) if t>1.7 else wet(im,t,s,.42*(1-S01((t-1.1)/.6)),120),seed=431,hk=.4,rim=.32);return f
@shot
def f2(T):   # a mountain lifts its head
    ri=lambda t:-31.+9.*S01((t-.25)/.5)+17.5*S01((t-.95)/1.25);w=giant([(0,D(hp=52,bend=40,hr=-6)),(1.25,D(hp=8,bend=10,hr=0),.9)],511,x=1.0,y=62,z=lambda t:2.4*ri(t)-13,k=34.)
    a=kid([(0,D(turn=180,lx=-.18,rx=.18)),(.55,D(bend=-6,lx=-.26,rx=.26),2.),(1.3,D(bend=-14,hp=-20,lx=-.32,rx=.32,ly=.05,ry=.05,lz=.05,rz=.05),1.2)],[(0,'shock')],((0,'open','open'),),seed=512,air=lambda p,t:dict(p,x=-.55,y=3.4-.5*S01((t-1.3)/.6)))
    return LCam('W_valley',[w,a],jolt(C((0,(.3,-2.2,1.25),(.9,14,3.6),23,2),(.9,(.2,-2.3,1.15),(.9,14,4.4),22,0),(T,(-.2,-3.2,.95),(.8,14,6.6),17.5,-3)),[(.25+.3*i,.05) for i in range(8)]),key=MOONK(),post=val,seed=432,hk=.8,rim=.35)
@shot
def f3(T):   # he hides his face
    w=giant([(0,D(hp=16,hr=8,lx=-.50,rx=.50)),(.55,D(hp=24,hr=-4,lx=-.115,rx=.115,ly=-.40,ry=-.40,lz=.60,rz=.60,lt=0,rt=0),2.0),(1.5,D(hr=10,ht=-14,hp=28),1.2)],513,x=0,y=60,z=-30.,k=33.)
    a=kid([(0,D(turn=180,bend=-10,hp=-18,lx=-.24,rx=.24))],[(0,'wow')],((0,'open','open'),),seed=514,air=P(-.9,3.))
    return LCam('W_valley',[w,a],C((0,(.2,-2.8,1.0),(.1,60,21.),23,-3),(T,(.05,-1.8,1.05),(.05,60,21.),27,3)),key=MOONK(),post=lambda im,t,s:val(im,t,s),seed=433,hk=.5,rim=.4)
@shot
def f4(T):   # you don't scream
    a=kid([(0,D(turn=6,hp=-22,bend=-6,lx=-.20,rx=.20)),(.75,D(ht=16,hp=-18),1.1),(1.2,D(rx=.30,ry=-.24,rz=.62),1.5)],[(0,'wow'),(.7,'worry'),(1.15,'smile')],((0,'open','open'),),seed=515,air=P(0,2.4))
    return LCam('W_valley',[a],C((0,(.55,-.15,1.75),(.02,2.3,1.24),40,3),(T,(.35,-.05,1.72),(.05,2.3,1.27),43,-1)),key=lambda t:((2.4,-1.,4.6),(0,2.4,1.),24,9,(.62,.70,.76)),post=val,seed=434,hk=.4,rim=.4,blur=1.3,near=3.2)
@shot
def f5(T):   # one hand comes down
    w=giant([(0,D(hp=26,hr=8,ht=-10,lx=-.115,rx=.115,ly=-.40,ry=-.40,lz=.60,rz=.60,lt=0,rt=0)),(.42,D(rx=.24,rz=.42,ry=-.36,hr=-6,hp=20),1.6),(.98,D(lx=-.30,lz=.30,rx=.36,rz=.22,hr=-12,ht=8,hp=14),1.5)],516,x=0,y=46,z=-6.2)
    def cam(t):
        w.at(t) if 0 else None;u=t/T;return A(-3.2+2.*u,20,13.8),A(.0,46,16.2-.5*u),31+3*u,-4+5*u
    return LCam('W_valley',[w],cam,key=lambda t:((10,10,30),(0,46,14),40,40,(.50,.58,.64)),post=val,seed=435,hk=.8,rim=.45)
@shot
def f6(T):   # and puts one finger on the path
    ln=.46;fz=lambda t:.46+7.5*(1-E3_(t/ln));u_=lambda t:S01((t-1.05)/.42)
    a=kid([(0,D(turn=150,bend=-14,lx=-.36,rx=.36,lz=.3,rz=.3)),(.85,D(turn=170,bend=12,hp=10,lx=-.2,rx=.2,lz=.05,rz=.05),1.8),(1.05,D(bend=20,lz=.55,rz=.55,ly=-.4,ry=-.4,sq=.92),2.6),(1.30,D(SIT,turn=14,sq=1.04),2.4),(1.75,D(sq=1.,hp=-16,ht=10),1.4)],[(0,'shock'),(.8,'sus'),(1.4,'smile')],((0,'open','open'),),seed=517,air=lambda p,t:dict(p,x=-.65+.67*u_(t),y=2.1+.75*u_(t),z=.40*u_(t)+.75*u_(t)*(1-u_(t))*4*.45+(.0 if t<1.9 else .75*S01((t-1.9)/.7))))
    return LCam('W_valley',[a],jolt(C((0,(-1.5,-2.2,1.05),(.1,4.,1.55),25,-4),(ln,(-1.4,-2.0,.95),(.05,3.4,1.10),27,0),(T,(-.9,-1.9,1.25),(.05,3.4,1.55),29,3)),[(ln,.13)]),props=lambda t:finger((.02,2.1,fz(t)+(.0 if t<1.9 else .75*S01((t-1.9)/.7))),-62,-7),key=MOONK(0,3.),post=lambda im,t,s:val(smoke(im,s,ruin((0,2.6,.05),ln,9,.55,6,1.,.8),t,('C8F0DC','7AB8AC','3E7A88')),t,s),seed=436,hk=.8,rim=.32)
def aloft(K,F,seed,yaw=0.,talk_=(),G_=((0,'relax','relax'),),z=15.6,x=1.6,y=33.,turn=0,**o):   # sitting on the end of a finger, level with his face
    b=lambda t:.10*math.sin(t*1.3);a=kid([(0,dict(SIT,turn=turn))]+K,F,G_,seed=seed,talk=talk_,air=lambda p,t:dict(p,x=x,y=y+.72,z=z-.05+b(t)),**o);return a,lambda t:finger((x,y,z+b(t)),yaw,-7)
@shot
def f7(T):   # long time ago
    w=giant([(0,D(hp=6,hr=6,lx=-.52,rx=.30,ry=-.55,rz=.30)),(1.2,D(hr=-6,ht=-6),.8)],518,x=-1.5,y=46,z=-6.2,talk_=[(.55,talk('giant',.46,4.02))]);a,fi=aloft([(0,D(ht=-34,hp=-4)),(1.6,D(ht=-28,hp=-8),1.)],[(0,'calm'),(1.6,'worry')],519,yaw=-32,x=2.6,y=32.4)
    def post(im,t,s):   # the dark runs in like ink
        im=val(im,t,s);u=(t-2.35)/.95
        if u<=0:return im
        def f(c):
            r=np.random.default_rng(5)
            for i in range(34):
                q=r.uniform(0,.55);x,y=(r.uniform(-100,2020),r.choice([-40,1120])) if i%3 else (r.choice([-40,1960]),r.uniform(0,1080));k=max(0,u-q)*r.uniform(700,1500);pts=[V(x+math.cos(a)*k*(1+.22*math.sin(a*5+i)+.12*math.sin(a*9+i*2)),y+math.sin(a)*k*(1+.22*math.sin(a*4+i))) for a in np.linspace(0,6.283,26)[:-1]]
                if k>2:c.drawPath(spline(pts,True,.6),fillp('16100F'))
        return over(im,f)
    return LCam('W_valley',[w,a],C((0,(1.5,23.0,17.4),(.9,40,16.2),27,2),(T,(1.2,24.0,17.1),(1.0,40,16.2),29,-2)),props=lambda t:fi(t),key=lambda t:((12,18,28),(0,40,14),40,40,(.52,.60,.66)),post=post,seed=437,hk=.5,rim=.45)
# ================================================================ A LONG TIME AGO, IN INK
PAP=np.array([.965,.915,.812],np.float32);INKB=np.array([.085,.062,.066],np.float32);REDS=np.array([.86,.105,.135],np.float32);_SU={}
def sumi(dark=0.,sun=1.):   # everything becomes brushwork: paper, two washes, ink, and one red
    dk=dark if callable(dark) else (lambda t:dark)
    def post(im,t,s):
        n=int(t*9)
        if (H,W) not in _SU:
            g=np.random.default_rng(1);f=lambda k:cv2.resize(g.normal(size=(max(2,H//k),max(2,W//k))).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);yy,xx=np.mgrid[:H,:W].astype(np.float32);sc=max(1,int(round(6*SC)));_SU[(H,W)]=(f(sc),f(sc*5),f(sc*26),f(max(1,sc//5)),xx,yy,[f(sc*3) for _ in range(8)])
        a,b,c_,gr,xx,yy,Q=_SU[(H,W)];red=np.clip((im[...,0]-im[...,1]-.30)*5,0,1)*(1-s.a[...,0]);dx=(Q[n%4]*1.6+b*1.2)*SC*1.5;dy=(Q[4+n%4]*1.6+a*.5)*SC*1.5;im=cv2.remap(im.astype(np.float32),xx+dx,yy+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);red=cv2.remap(red.astype(np.float32),xx+dx,yy+dy,cv2.INTER_LINEAR)
        L=(im*np.array([.30,.55,.15],np.float32)).sum(-1);d=dk(t);r=np.hypot((xx/W-.5)*1.25,(yy/H-.42)*1.1);L=np.where((s.a[...,0]>.5)&(L>.52),L+.5*d,L);L=L-d*(.20+.50*r+.05*c_)+.035*c_*(L<.8)+.030*b;st=lambda e,w:np.clip((L-e)/w+.5,0,1)[...,None]
        wash=st(.16,.05)*.30+st(.40,.10)*.34+st(.66,.12)*.36;o=INKB+(PAP-INKB)*wash;k=(red*sun)[...,None];o=o*(1-k)+(REDS*(1-.55*d))*k;o=o*(1+.020*gr[...,None]+.018*a[...,None]);e=np.clip((r-.60)/.24+.10*c_+.10*b,0,1)[...,None];return np.clip(o*(1-e*.50),0,1)
    return post
_IK={}
def inkd(a,keep=0.):   # a person brushed in solid ink
    at0=a.at
    def at(t,dt=1/30):
        o=[]
        for q in at0(t,dt):
            p=q['part']
            if id(p) not in _IK:
                import copy;n=copy.copy(p);n.cols=('2C2422','120D0E');n.face=None;n.flat=1;_IK[id(p)]=(p,n)
            o.append(dict(q,part=_IK[id(p)][1],face=None,vivid=1))
        return o
    a.at=at;return a
def folk_(x,y,turn,seed,v=0.,k=.86,K=(),G_=((0,'fist','fist'),),gone=None,air=None,step=.30):   # straw hats going home
    r=math.radians(turn);a=Actor('eyes',[(0,D(turn=turn,lx=-.14,rx=.14,ly=-.16,ry=-.16,lz=.02,rz=.02,bend=8,hp=6))]+list(K),[(0,'calm')],G_,seed=seed,k=k,walk=(lambda t:D(ph=seed*.31+t*v*1.05,step=step if v else 0,run=1. if v>2 else 0)),lively=.8,air=air or (lambda p,t:dict(p,x=x+math.sin(r)*v*t,y=y-math.cos(r)*v*t,z=-9 if gone and t>gone else 0)));return inkd(a)
class Thing:   # what was in it.  pos(t)->(x,y,z,turn,lean,tilt), hands(t)->two points
    def __init__(s,pos,hands,smile=lambda t:0.,k=1.):s.pos=pos;s.h=hands;s.sm=smile;s.k=k;s.L=Lines(2,26,10,('2C2422','120D0E'),1.1,vivid=1);s.F=Lines(10,12,7,('2C2422','120D0E'),.9,vivid=1);s.H=Lines(26,16,6,('2C2422','120D0E'),.5,vivid=1)
    def __call__(s,t):
        x,y,z,tn,ln,ti=s.pos(t);R=rz(tn)@rx(ln);o=A(x,y,z);k=s.k;u=np.linspace(0,1,16)
        b=parts('thg',lambda:[Part(lambda p:U(.12,np.hypot(p[:,0],p[:,1]*1.15)-np.interp(p[:,2],[0,.8,2.,2.9,3.3,3.55],[1.05,.80,.58,.50,.26,.05])+np.where(p[:,2]>3.4,(p[:,2]-3.4),0)*1.2+np.where(p[:,2]<.0,-p[:,2],0),elp(p,(0,-.08,3.62),(.34,.34,.46)))*.8,(-1.25,-1.15,-.05),(1.25,1.15,4.2),.035,['x'],('2C2422','120D0E'),1.2)])
        fc=parts('thf',lambda:[Part(lambda p:elp(p,(0,0,0),(.225,.10,.315)),(-.28,-.14,-.36),(.28,.14,.36),.012,['x'],('FFFFFF','F0E6D2'),1.3)]);sm=parts('ths',lambda:[Part(lambda p:np.maximum(np.maximum(elp(p,(0,-.092,-.02),(.17,.03,.16)),-(elp(p,(0,-.092,.06),(.20,.06,.17)))),-9),(-.2,-.14,-.22),(.2,-.04,.05),.006,['x'],('2C2422','120D0E'),.2)])
        H_=o+R@A(0,-.36,3.62)*k;Rf=R@ry(ti);out=place3(b,o,R,k,vivid=1)+place3(fc,H_,Rf,k,vivid=1)
        if s.sm(t)>.02:out+=place3(sm,H_+Rf@A(0,-.020,0)*k,Rf@np.diag([s.sm(t),1,1]),k,vivid=1)
        P=np.zeros((2,26,3));Q=np.zeros((10,12,3))
        for i,(h,sd) in enumerate(zip(s.h(t),(-1,1))):
            a=o+R@A(sd*.42,-.05,2.85)*k;h=np.asarray(h,float);m=(a+h)/2+R@A(sd*.75,.15,.55)*k;P[i]=bez([a,(a*.6+m*.4)+R@A(sd*.2,0,.2)*k,m,(m+h)/2+A(0,0,.10),h],26);d=P[i][-1]-P[i][-4];d/=np.linalg.norm(d)+1e-9;sx=np.cross(d,(0,0,1.));sx/=np.linalg.norm(sx)+1e-9;up=np.cross(sx,d)
            for j in range(5):a_=(j-2)*.34+.05*math.sin(t*5+j);v=d*math.cos(a_)+sx*math.sin(a_);w=np.linspace(0,1,12)[:,None];Q[i*5+j]=h-d*.05+v*w*.52*k*(1-.12*abs(j-2))+up*(np.sin(w*2.4)*.10-w*w*.22)*k
        out+=[s.L(P,np.linspace(.105,.060,26)*k),s.F(Q,np.linspace(.050,.006,12)*k)];g=np.random.default_rng(2);E=np.zeros((26,16,3))
        for i in range(26):a_=g.uniform(0,6.28);r0=1.0*g.uniform(.9,1.05);w=.18*np.sin(u*6+t*4+i);E[i]=o+(R@np.stack([np.cos(a_)*(r0+u*g.uniform(.3,.9))+w*u,np.sin(a_)*(r0+u*g.uniform(.3,.9))*.85,.42*(1-u)+.03],1).T).T*k
        return out+[s.H(E,np.linspace(.06,.004,16)*k)]
INKK=lambda t:((-4,-2,7.),(0,8,1.),40,30,(.0,.0,.0))
HATP=lambda:parts('hatp',lambda:[Part(lambda p:np.maximum(np.abs(p[:,2]-.17+np.hypot(p[:,0],p[:,1])*.62)-.014,np.hypot(p[:,0],p[:,1])-.27),(-.31,-.31,-.05),(.31,.31,.22),.010,['x'],('2C2422','120D0E'),1.)])
def hatfall(x,y,z0,t0,s=1):   # what's left of somebody
    def f(t):
        u=t-t0
        if u<0:return []
        tf=math.sqrt(2*z0/9.);z=max(0,z0-4.5*u*u);r=max(0,u-tf);sp=34*math.exp(-r*3)*math.cos(r*22);return place3(HATP(),(x+s*(.25*min(u,tf)+.55*(1-math.exp(-r*2.2))),y-.1,z+.05+.12*math.exp(-r*3)*abs(math.sin(r*11))),rz(50*u)@rx(sp if r>0 else 60*u),1.,vivid=1)
    return f
@shot
def g1(T):   # city very dark
    B_=[folk_(x,y,tn,i,v) for i,(x,y,tn,v) in enumerate(((-.9,3.,8,1.1),(1.,5.5,-6,1.0),(-.3,8.,174,1.2),(1.5,9.,176,1.1),(-1.6,11.5,2,1.),(.5,14,0,1.1),(-.9,17,178,1.),(1.2,21,0,1.)))]
    return LCam('W_mukashi',B_,C((0,(-.7,-4.6,.75),(.5,20,4.6),25,-3),(T,(.1,-2.6,.95),(.7,20,4.4),25,2)),key=INKK,post=sumi(lambda t:-.10+1.05*S01((t-.5)/1.5)),seed=440,hk=.6,rim=.0)
@shot
def g2(T):   # something in it
    go=2.02;v=folk_(.55,5.0,14,3,0,K=[(1.5,D(turn=-20,hp=-26,bend=-8),1.6)],gone=go);L_=parts('lnt',lambda:[Part(lambda p:elp(p,(0,0,0),(.11,.11,.15)),(-.14,-.14,-.18),(.14,.14,.18),.009,['x'],('FFFFFF','F4E8D0'),1.2),many([((0,0,z),(.055,.055,.014)) for z in(-.145,.145)],('2C2422','120D0E'),.010,.6)])
    ln=lambda t:20*S01((t-.3)/1.3);R_=lambda t:S01((t-1.45)/.5)
    th=Thing(lambda t:(-1.35+.25*S01(t/1.6),7.1-.5*S01(t/1.6),0,18+8*S01(t),ln(t),18*S01((t-.6)/1.)),lambda t:(A(-1.9,5.6,2.2)*(1-R_(t))+A(.10,4.8,1.05)*R_(t),A(.6,6.2,3.4)*(1-R_(t))+A(1.05,4.9,1.45)*R_(t)),k=.92);hf_=hatfall(.55,5.0,1.45,go)
    def props(t):return th(t)+hf_(t)+(place3(L_,(.82,4.72,.78 if t<go else max(.12,.78-4.5*(t-go)**2)),rz(0)@ry(0 if t<go else min(88,400*(t-go))),1.,vivid=1))
    return LCam('W_mukashi',[v],jolt(C((0,(.9,-.8,.75),(-.35,6.5,1.95),24,3),(go,(.7,-.2,.65),(-.25,6.5,1.80),26,-3),(T,(.75,.0,.55),(-.1,6.2,1.60),27,-4)),[(go,.09)]),props=props,key=INKK,post=sumi(.62),seed=441,hk=.5,rim=.0)
@shot
def g3(T):   # people nobody would miss
    X=(-1.65,-.60,.50,1.60);go=(.30,.70,1.05,1.36);B_=[folk_(x,5.2+.25*(i%2),[10,-6,8,-12][i],10+i,0,k=[.86,.78,.90,.62][i],K=[(go[i]-.35,D(ht=30*(-1)**i,hp=-10),2.4)],gone=go[i]) for i,x in enumerate(X)];H_=[hatfall(x,5.2,[1.45,1.30,1.5,1.0][i],go[i],(-1)**i) for i,x in enumerate(X)]
    def post(im,t,s):
        im=sumi(.55)(im,t,s)
        def f(c):
            for i,x in enumerate(X):   # each one goes like a blot
                u=(t-go[i])/.30;q=pj(s,(x,5.2,.9))
                if q and 0<=u<1:
                    r=np.random.default_rng(i);k=300/q[1]*s.l/24
                    for j in range(15):a=j/15*6.283+r.uniform(-.2,.2);R0,R1=k*(.2+1.1*u**.5)*r.uniform(.7,1.2),k*(.7+1.7*u**.5)*r.uniform(.6,1.2);p=lambda R:q[0]+V(math.cos(a),math.sin(a))*R;c.drawPath(taper([p(R0),p((R0+R1)/2),p(R1)],[k*.05*(1-u),k*.11*(1-u),1]),fillp('17100F'))
        return over(im,f)
    return LCam('W_mukashi',B_,C((0,(-.5,-.2,1.0),(-.1,5.2,.85),28,0),(T,(.4,.0,.85),(.1,5.2,.65),30,0)),props=lambda t:sum([h(t) for h in H_],[]),key=INKK,post=post,seed=442,hk=.4,rim=.0)
@shot
def g4(T):   # not scared of us
    th=Thing(lambda t:(.7,17.-.9*S01((t-1.7)/.7),0,0,6-6*S01((t-1.7)/.5),24*S01((t-1.15)/.35)-34*S01((t-2.1)/.3)),lambda t:(A(-1.0,16.2,1.5+.1*math.sin(t*3)),A(2.4,16.2,1.5+.1*math.sin(t*3+1))),smile=lambda t:S01((t-1.75)/.35),k=1.5)
    K_=lambda t0,**d:[(t0,D(**d),2.4)]
    w1=tall(K_(.35,bend=18,hp=-14,lx=-.62,rx=.62,lz=.55,rz=.55),451,x=-1.75,y=4.4);w1.K=[(0,D(turn=176,bend=10))]+w1.K[1:];w2=hers([(0,D(turn=176,rx=.34,ry=-.26,rz=.16,lx=-.24,lz=.1))]+K_(.55,rx=.44,rz=.60,bend=12,hp=-10),[(0,'smile')],1.75,4.0,452);w3=dolly([(0,D(turn=182))]+K_(.5,hp=-10),.55,2.7,453)
    def ps(t):j=max(0,(lambda v:4*v*(1-v))((t-.45)/.3)) if .45<t<.75 else 0;return D(x=-.55,y=2.9,z=.4*j,turn=178,op=1.05+.1*S01((t-.6)/.1),mo=1.6 if .5<t<1.3 else .4,sq=1+.08*math.sin(t*14)-.18*S01((t-1.9)/.3))
    br=Brolly(ps)
    return LCam('W_mukashi',[w1,w2,w3],C((0,(.3,-1.6,1.15),(.35,14,3.2),25,-2),(1.6,(.35,-1.1,1.2),(.45,14,3.4),28,0),(T,(.4,.4,1.45),(.6,14,3.9),40,0)),props=lambda t:th(t)+br(t),key=INKK,post=sumi(.40),seed=443,hk=.5,rim=.0)
@shot
def g5(T):   # so we scare them
    B_=[folk_(x,y,tn,i,5.2,K=[(0,D(lx=-.42,rx=.42,lz=.80,rz=.80,ly=-.2,ry=-.2,bend=-8,hp=-10))],G_=((0,'open','open'),),step=.5) for i,(x,y,tn) in enumerate(((-.8,7.6,-3),(.7,8.6,3),(-.1,10.,0),(1.4,10.8,2),(-1.5,11.6,-3)))]
    j=lambda t,t0:max(0,(lambda v:4*v*(1-v))((t-t0)/.36)) if t0<t<t0+.36 else 0
    w1=tall([(.0,D(turn=0,bend=34,hp=-20,lx=-.66,rx=.66,ly=-.5,ry=-.5,lz=.60,rz=.60))],454,x=-1.3,y=14.,air=lambda p,t:dict(p,x=-1.2+.3*math.sin(t*6),y=14.6-4.6*t,z=.3*abs(math.sin(t*9))));w2=hers([(0,D(turn=0,rx=.46,ry=-.5,rz=.62,lx=-.46,ly=-.5,lz=.62,bend=16,hp=-10))],[(0,'smile')],0,0,455,ex=lambda p,t:dict(p,x=1.7,y=13.4-4.7*t,z=.35*abs(math.sin(t*8+1))))
    br=Brolly(lambda t:D(x=.15,y=12.4-4.6*t,z=1.0*abs(math.sin(t*7.5)),turn=t*200,op=1.15,mo=1.7,sq=1+.2*math.sin(t*15),k=1.5))
    im_=streakk=lambda im,t,s:rush(sumi(.12)(im,t,s),t,16,4,.0,(960,480))
    return LCam('W_mukashi',B_+[w1,w2],jolt(C((0,(-.3,-1.8,.42),(.1,9,2.2),24,-6),(T,(.3,-3.4,.40),(.1,7,1.9),22,6)),[(.25*i,.05) for i in range(9)]),props=lambda t:br(t),key=INKK,post=sumi(.10),seed=444,hk=1.1,rim=.0)
DR=lambda:parts('shoji',lambda:[B((0,0,1.05),(.62,.020,1.05),('FFF8E6','D8CCB0'),1.2,0,.018),many([((x,-.03,1.05),(.018,.012,1.05)) for x in(-.60,-.2,.2,.60)]+[((0,-.03,z),(.62,.012,.018)) for z in(.02,.45,.88,1.31,1.74,2.08)],('2C2422','120D0E'),.014,.6)])
FRM=lambda:parts('shofr',lambda:[many([((s*1.42,0,1.25),(.12,.10,1.25)) for s in(-1,1)]+[((0,0,2.40),(1.54,.12,.13)),((0,0,.03),(1.54,.14,.05))],('3A302A','1A1412'),.030,1.2),B((0,.9,1.2),(1.45,.03,1.2),('4A3E36','2A221E'),.6,0,.05)])
def room(t,sh,x=0.,y=4.):   # sh: 0 open 1 shut
    return place3(FRM(),(x,y,0),EYE,1.,vivid=1)+sum([place3(DR(),(x+s*(.66+.98*(1-sh)),y-.02-.05*(s>0),.08),EYE,1.,vivid=1) for s in(-1,1)],[])
@shot
def g6(T):   # home before dark
    sh=lambda t:E3_((t-.50)/.13);v=folk_(0,0,150,5,1.,K=[(.36,D(turn=14,lx=-.40,rx=.40,lz=.30,rz=.30,ly=-.36,ry=-.36,bend=14),3.)],air=lambda p,t:dict(p,x=1.5-1.5*S01(t/.34),y=2.4+2.15*S01(t/.34),z=0),step=.4)
    return LCam('W_mukashi',[v],jolt(C((0,(-.8,-1.1,1.2),(.0,4.,1.25),27,-2),(T,(-.5,-.6,1.2),(.0,4.,1.22),30,1)),[(.63,.10)]),props=lambda t:room(t,sh(t)),key=INKK,post=sumi(.22),seed=445,hk=.6,rim=.0)
@shot
def g7(T):   # doors locked
    go=.34;z=lambda t:1.05+.42*(1-min(1,(max(0,t-go+.12)/.12)**2));P_=parts('bolt',lambda:[Part(lambda p:bx(p,(0,0,0),(1.15,.055,.075),.02),(-1.2,-.09,-.11),(1.2,.09,.11),.016,['x'],('4A3E36','241C18'),1.2),many([((s*.62,.0,-.06),(.09,.12,.035)) for s in(-1,1)]+[((s*.62,-.10,.02),(.09,.022,.10)) for s in(-1,1)],('2C2422','120D0E'),.014,1.)])
    def props(t):return room(t,1.)+[place3([P_[0]],(0,3.78,z(t)+.03*max(0,math.sin((t-go)*40))*math.exp(-max(0,t-go)*12)*(t>go)),ry(3*math.exp(-max(0,t-go)*9)*(t>go)+(-7 if t<go else 0)),1.,vivid=1),place3([P_[1]],(0,3.78,1.05),EYE,1.,vivid=1)]
    return LCam('W_mukashi',[],jolt(C((0,(-.55,1.5,1.35),(.05,3.9,1.12),38,-4),(T,(-.35,1.7,1.25),(.05,3.9,1.08),42,2)),[(go,.09)]),props=props,key=INKK,post=sumi(.30),seed=446,hk=.4,rim=.0)
@shot
def g8(T):   # children safe
    FT=parts('futon',lambda:[Part(lambda p:U(.10,bx(p,(0,.0,.13),(.62,1.0,.09),.08),elp(p,(0,.05,.24),(.40,.75,.18))),(-.8,-1.15,-.02),(.8,1.15,.50),.024,['x'],('F4EAD2','B8A888'),1.2),Part(lambda p:bx(p,(0,-1.18,.13),(.30,.15,.06),.05),(-.38,-1.38,.02),(.38,-.98,.24),.014,['x'],('FFFFFF','D8CCB4'),1.),Part(lambda p:elp(p,(0,-1.10,.29),(.150,.135,.125)),(-.2,-1.28,.12),(.2,-.93,.45),.010,['x'],('FFF4E4','C8B69A'),1.1),Part(lambda p:np.maximum(elp(p,(0,-1.115,.315),(.168,.150,.142)),-(elp(p,(0,-.93,.24),(.15,.16,.15)))),(-.2,-1.30,.14),(.2,-.9,.48),.009,['x'],('2C2422','120D0E'),.8),many([((s*.055,-.965,.300),(.028,.012,.005)) for s in(-1,1)],('2C2422','120D0E'),.005,.2)])
    br=Brolly(lambda t:D(x=.05,y=6.0,z=.55+.05*math.sin(t*3),turn=180+8*math.sin(t*2),k=1.25,op=1.05,mo=.2,lid=.3))
    def props(t):
        W2=many([((x,4.2,1.35),(.03,.03,.72)) for x in(-1.0,-.5,0,.5,1.0)]+[((0,4.2,z),(1.04,.03,.03)) for z in(.62,1.35,2.08)],('2C2422','120D0E'),.022,1.) if 0 else None
        wn=parts('mado',lambda:[many([((x,4.2,1.35),(.028,.03,.75)) for x in(-1.0,-.5,0,.5,1.0)]+[((0,4.2,z),(1.04,.03,.03)) for z in(.62,1.35,2.08)],('2C2422','120D0E'),.020,1.),many([((s*2.15,4.25,1.6),(1.12,.04,1.6)) for s in(-1,1)]+[((0,4.25,.29),(1.1,.04,.29)),((0,4.25,2.72),(1.1,.04,.60))],('8A7C6A','4A4038'),.035,.8)])
        fl=parts('tatami',lambda:[B((0,1.5,-.005),(3.4,2.8,.012),('D8CAA4','A89878'),.6,0,.05)]+[many([((x,1.5,.012),(.04,2.8,.006)) for x in(-2.2,-.75,.75,2.2)],('4A4038','2A221E'),.010,.4)])
        o=A(-.15,2.6,.02+.0);return [dict(q,vivid=1) for q in br(t)]+place3(wn+fl,ZERO,EYE,1.,vivid=1)+place3(FT,o,rz(-24),1.,vivid=1)
    return LCam('W_mukashi',[],C((0,(.7,-1.5,1.65),(-.05,3.3,.95),29,2),(T,(.45,-1.1,1.55),(-.05,3.1,.80),31,0)),props=props,key=INKK,post=sumi(.10),seed=447,hk=.35,rim=.0)
@shot
def g9(T):   # four hundred years
    go=1.12;th=Thing(lambda t:(0,6.4,0,0,3*math.sin(t*2),9*math.sin(t*1.6)),lambda t:(A(-1.0,5.9,1.1+.1*math.sin(t*2)),A(1.0,5.9,1.1+.1*math.sin(t*2+2))),smile=lambda t:1.,k=1.0);m=mayor_([(0,D(turn=0,lx=-.17,rx=.17,ly=.02,ry=-.02))],[(0,'smile')],((0,'relax','relax'),),seed=456,air=lambda p,t:dict(p,x=0,y=6.4,z=-9 if t<go else 0),k=1.75,lively=.3)
    def post(im,t,s):
        o=sumi(lambda t:.50-.25*S01((t-go)/.5))(im,t,s)
        if go<=t<go+.066:return 1-o
        return o
    return LCam('W_mukashi',[m],C((0,(0,-1.6,.8),(0,6.4,2.05),27,0),(T,(0,.0,1.0),(0,6.4,2.15),33,0)),props=lambda t:th(t) if t<go else [],key=INKK,post=post,seed=448,hk=.2,rim=.0)
# ================================================================ THE CURFEW
@shot
def h1(T):   # everyone thought they were the monsters
    w=giant([(0,D(hp=10,hr=-6,lx=-.52,rx=.30,ry=-.55,rz=.30)),(.9,D(hp=30,hr=6,ht=8),.8)],521,x=-1.5,y=46,z=-6.2);a,fi=aloft([(0,D(ht=-40,hp=0)),(1.1,D(ht=-10,hp=18),1.)],[(0,'worry'),(1.1,'sad')],522,yaw=-32,x=2.6,y=32.4)
    return LCam('W_valley',[w,a],C((0,(-1.6,23.4,18.2),(1.0,40,15.6),25,-3),(T,(-.6,24.2,17.6),(1.0,40,15.9),27,1)),props=lambda t:fi(t),key=lambda t:((12,18,28),(0,40,14),40,40,(.52,.60,.66)),post=val,seed=449,hk=.5,rim=.45)
def chalk(c,P,u,w=9,al=.95,r=None,cl='FFFFFF'):   # a white line drawing itself
    P=resamp(P,60);n=max(2,int(60*min(1,max(0,u))))
    if u>0:c.drawPath(spline([p+V(r.normal(),r.normal())*1.0 for p in P[:n:3]]+[P[n-1]],False,.5),strk(cl,w,al))
def icons(c,cx,cy,k,t,al=1.):   # the ones who fell, in chalk, over the hills
    r=np.random.default_rng(int(t*8));Q=lambda L,ox,oy:[V(cx+(ox+x)*k,cy+(oy+y)*k) for x,y in L];arc=lambda x,y,rx_,ry_,a,b,n=14:[(x+rx_*math.cos(q),y+ry_*math.sin(q)) for q in np.linspace(a,b,n)];g=lambda i:(t-.10-.10*i)/.45
    S_=[(0,-3.7,.35,[arc(0,0,.62,.52,math.pi,2*math.pi),[(-.62,0),(-.42,.10),(-.21,0),(0,.10),(.21,0),(.42,.10),(.62,0)],[(0,0),(0,.75),(.12,.88),(.24,.76)],arc(0,.28,.11,.09,0,6.283)]),   # umbrella
        (1,-2.25,-.35,[[(-.34,.86),(.22,-.72)],[(.34,.86),(-.22,-.72)],arc(-.42,1.02,.17,.17,0,6.283),arc(.42,1.02,.17,.17,0,6.283)]),   # scissors
        (2,-.75,-.70,[arc(0,0,.40,.50,0,6.283),[(-.55,-.42),(0,-.95),(.55,-.42)],[(0,.5),(0,1.5)],[(-.5,.9),(0,.62),(.5,.9)],arc(0,.02,.17,.20,0,6.283)]),   # lamp
        (3,.75,-.62,[arc(0,-.28,.33,.34,0,6.283),[(-.12,.06),(-.30,.5),(.12,.8),(-.16,1.15),(.26,1.5)],[(.12,.04),(-.06,.46),(.38,.80),(.10,1.12),(.52,1.42)]]),   # neck
        (4,2.25,-.35,[[(-.62,.62),(-.62,-.30),(.30,-.30),(.62,.10),(.62,.62),(-.62,.62)],arc(-.3,.78,.14,.14,0,6.283),arc(.3,.78,.14,.14,0,6.283),arc(.30,.16,.13,.13,0,6.283),[(-.44,-.02),(-.06,-.02),(-.06,.24),(-.44,.24),(-.44,-.02)]]),   # train
        (5,3.7,.35,[arc(0,0,.60,.34,math.pi,2*math.pi),arc(0,0,.60,.34,0,math.pi),arc(0,0,.20,.24,0,6.283),[(-.42,-.36),(-.52,-.56)],[(0,-.42),(0,-.66)],[(.42,-.36),(.52,-.56)]])]   # eye
    for i,ox,oy,L in S_:[chalk(c,Q(p,ox,oy),g(i)-.12*j,max(3,k*.045),al,r) for j,p in enumerate(L)]
@shot
def h2(T):   # they were the curfew
    a,fi=aloft([(0,D(turn=180,hp=-8,lx=-.24,rx=.24)),(.6,D(hp=-22,ht=10),1.)],[(0,'sad')],523,yaw=-150,x=0.,y=33.,z=15.6,turn=180)
    def pre(im,t,s):
        im=im*np.array([.62,.66,.78],np.float32);al=1-S01((t-T+.25)/.25);glow=over(np.zeros_like(im),lambda c:icons(c,960,330,176,t,al));gl=cv2.GaussianBlur(glow,(0,0),12*SC);m=np.clip((s.dep-60)/40,0,1)[...,None].astype(np.float32);return im+(np.clip(glow+gl*.55*np.array([.7,.95,1.],np.float32),0,1)*(1-im*.4))*np.maximum(m,.0)
    return LCam('W_valley',[a],C((0,(.55,26.6,16.6),(.1,40,20.4),25,2),(T,(.25,25.6,16.4),(.1,40,20.9),24,-1)),props=lambda t:fi(t),key=lambda t:((8,24,26),(0,33,16),30,12,(.56,.66,.76)),pre=pre,post=val,seed=450,hk=.4,rim=.45)
@shot
def h3(T):   # why me?
    a,fi=aloft([(0,D(ht=10,hp=8)),(.35,D(ht=-14,hp=-8,lx=-.12,rx=.12,ly=-.32,ry=-.32,lz=.06,rz=.06),1.6),(1.55,D(hp=16,hr=-6,lx=-.24,rx=.24,ly=-.20,ry=-.20,lz=-.22,rz=-.22),1.3)],[(0,'sad'),(.3,'worry'),(1.6,'sad')],524,yaw=-32,x=2.6,y=32.4,talk_=[(.35,talk('inky5',.24,1.10)),(1.95-.35,talk('inky5',1.98,2.94))],G_=((0,'open','open'),))
    return LCam('W_valley',[a],face_cam(a,(-.35,-2.0,.14),-.10,29,34,-3,2,T),props=lambda t:fi(t),key=lambda t:((6,26,22),(2.6,33,16.4),26,9,(.62,.70,.78)),post=val,seed=451,hk=.4,rim=.45,blur=1.5,near=3.4)
@shot
def h4(T):   # the giant points at the smallest one
    d=.95;z=lambda t:.92+7.*(1-E3_((t-.15)/.55))+.03*math.sin(t*4);a=kid([(0,D(turn=40,bend=4,ht=14,hp=6,lx=-.2,rx=.2)),(1.0,D(turn=62,bend=16,hp=20,ht=10),1.5),(1.75,D(hz=-.30,bend=26,hp=22,lx=-.18,rx=.24,ry=-.42,rz=.02,lay=-.1,ray=.3,rap=-40),1.6)],[(0,'sus'),(1.2,'worry'),(2.0,'wow')],((0,'relax','open'),),seed=525,air=lambda p,t:dict(p,x=.30-.62*S01((t-.9)/.6),y=2.35-.45*S01((t-.9)/.6)),walk=lambda t:D(ph=t*1.6,step=.16 if .9<t<1.5 else 0,run=0))
    return LCam('W_valley',[a],jolt(C((0,(.7,-1.6,.75),(-.65,2.3,1.05),28,3),(T,(.25,-1.0,.55),(-.75,2.0,.72),33,-2)),[(.68,.04)]),props=lambda t:finger((SM5[0]+.26,SM5[1]+.05,z(t)-.36),-30,50,.55)+smallest(t)+jiz(-1.95,1.2,20)+jiz(-1.95,.2,30),key=lambda t:((3.,-2.,5.),(-.7,2.,.5),26,10,(.58,.66,.72)),post=val,seed=452,hk=.4,rim=.32)
COIN=lambda:parts('coin',lambda:[Part(lambda p:np.maximum(np.maximum(np.hypot(p[:,0],p[:,1])-.045,np.abs(p[:,2])-.007),-(np.hypot(p[:,0],p[:,1])-.012)),(-.06,-.06,-.02),(.06,.06,.02),.0045,['x'],('F2C14E','A8702A'),.7)])
@shot
def h5(T):   # for money.  for luck
    g=np.random.default_rng(9);X=[-1.95+.98*i for i in range(6)];CN=[(X[i]+g.normal()*.17,2.45+g.uniform(-.28,.05),g.uniform(.02,.05),g.uniform(-25,25),g.uniform(-25,25)) for i in range(6) for _ in range(13)];fallc=[(X[i%6]+g.uniform(-.2,.2),2.25+g.uniform(-.15,.1),.10+.21*i) for i in range(12)]
    CH_=parts('charm',lambda:[B((0,0,.10),(.055,.022,.085),('E8304A','8A1238'),1.,.01,.010),many([((0,-.026,.10),(.022,.004,.05))],('F2C14E','A8702A'),.005,.3)]);CB=parts('charmb',lambda:[B((0,0,.10),(.055,.022,.085),('3A8AF0','183E9A'),1.,.01,.010),many([((0,-.026,.10),(.022,.004,.05))],('FFFFFF','B0A8C8'),.005,.3)])
    def props(t):
        o=[]
        for i,x in enumerate(X):o+=jiz(x,2.75,4*math.sin(i*2),[1.,.92,1.05,.96,1.02,.9][i]);o+=place3(CH_ if i%2 else CB,(x+.24,2.42,.0),rz(20-40*(i%2))@rx(14),1.15)
        for x,y,z,a,b in CN:o+=place3(COIN(),(x,y,z),rx(a)@ry(b),1.)
        for x,y,t0 in fallc:
            u=t-t0
            if u>0:o+=place3(COIN(),(x,y,max(.03,1.6-4.9*u*u)+.12*abs(math.sin(max(0,u-.57)*14))*math.exp(-max(0,u-.57)*6)),rx(720*u if u<.57 else 12)@ry(300*u if u<.57 else 5),1.)
        return o
    return LCam('W_valley',[],C((0,(-.95,.30,.62),(-.62,2.7,.46),31,3),(T,(.75,.25,.60),(.75,2.7,.46),32,-3)),props=props,key=lambda t:((1.,-2.,5.),(.5,2.7,.3),30,10,(.62,.66,.64)),post=val,seed=453,hk=.3,rim=.28,blur=1.2,near=3.6)
@shot
def h6(T):   # you brought umbrella
    a=kid([(0,D(turn=-22,hz=-.34,bend=26,hp=16,lx=-.16,rx=.16,ly=-.3,ry=-.3,lz=-.02,rz=-.02,lay=-.1,ray=.3,rap=-40)),(1.35,D(hp=2,bend=16),1.6)],[(0,'worry'),(1.0,'wow'),(2.05,'cry')],((0,'open','open'),),seed=526,air=P(-.15,2.55))
    def props(t):return smallest(t,1.1)
    return LCam('W_valley',[a],C((0,(-1.95,-.25,.62),(-.72,1.9,.58),30,5),(1.0,(-1.80,-.10,.62),(-.70,1.9,.62),31,3),(1.75,(-1.05,.15,.72),(-.35,2.3,.80),36,-1),(T,(-.95,.25,.78),(-.24,2.4,.92),40,0)),props=props,key=lambda t:((1.6,-1.5,4.),(-.6,2.,.4),24,8,(.66,.72,.76)),post=val,seed=454,hk=.35,rim=.35)
@shot
def h7(T):   # a strip of red cloth
    a=kid([(0,D(turn=10,hp=26,ht=22,lx=-.10,ly=-.40,lz=.32,rx=.18,ry=-.12)),(.65,D(rx=.03,ry=-.42,rz=.30),1.8),(1.25,D(hp=4,ht=-8),1.4)],[(0,'sad'),(.7,'worry'),(1.25,'grit' if 0 else 'smirk')],((0,'fist','open'),(.8,'fist','fist')),seed=527,air=P(.1,2.4))
    return LCam('W_valley',[a],C((0,(-.55,.25,1.20),(.04,2.3,1.17),36,-3),(1.15,(-.45,.30,1.22),(.06,2.3,1.19),38,0),(T,(-.25,.35,1.28),(.08,2.3,1.22),40,2)),key=lambda t:((2.4,-1.5,4.2),(0,2.4,1.),24,8,(.64,.70,.76)),post=val,seed=455,hk=.35,rim=.42,blur=1.4,near=3.)
def sirens(im,s,t):   # what's waiting down there
    def f(c):
        for i in range(26):
            r=np.random.default_rng(i);q=pj(s,(r.uniform(-170,170),r.uniform(110,400),-46))
            if q and (t*3+i*.37)%1<.55:c.drawCircle(*q[0],1500/q[1]*s.l/24,fillp(['FF3A4A','4A9AFF'][i%2],.85))
    o=over(im,f);im=im+(o-im)*np.clip((s.dep-70)/20,0,1)[...,None];return spotl(im,s,[((x,y,-44),(x+60*math.sin(t*w+p),y+20,70),7.) for x,y,w,p in((-120,220,.9,0),(-40,170,1.2,2),(70,200,1.,4),(140,260,.8,1),(10,330,1.1,3))],.45)
@shot
def h8(T):   # you've been running all night
    a=kid([(0,D(turn=-10,hp=14,lx=-.19,rx=.19)),(1.1,D(hp=4,ht=16),1.)],[(0,'sad'),(1.2,'calm')],((0,'relax','fist'),),seed=531,air=P(0,1.2),wind=(.7,-.2,.1))
    return LCam('W_oka',[a],C((0,(1.2,-5.2,2.7),(.4,9,.35),33,2),(T,(.8,-4.4,3.1),(.35,9,.10),33,0)),key=lambda t:((-3,-3.5,5.5),(0,1.5,.8),28,12,(.62,.56,.66)),pre=lambda im,t,s:sirens(im,s,t),post=val,seed=456,hk=.4,rim=.42)
@shot
def h9(T):   # you turn round
    a=kid([(0,D(turn=-10,hp=6,ht=16,lx=-.19,rx=.19)),(.40,D(turn=178,ht=0,hp=2,lx=-.24,rx=.24,ly=-.02,ry=-.02),2.2),(1.0,D(lx=-.26,rx=.26,lz=.08,rz=.08,bend=2),1.4)],[(0,'calm'),(.4,'stern' if 0 else 'smirk')],((0,'relax','relax'),(.8,'fist','fist')),seed=532,air=P(0,1.2),wind=(.7,-.2,.1))
    return LCam('W_oka',[a],C((0,(.6,-1.9,1.35),(-.05,3,1.10),29,1),(.75,(.35,-1.9,1.10),(-.05,5,1.15),28,-2),(T,(.0,-2.6,.85),(0,8,1.45),24,0)),key=lambda t:((-3,-3.5,5.5),(0,1.5,.8),28,12,(.62,.56,.66)),pre=lambda im,t,s:sirens(im,s,t),post=val,seed=457,hk=.4,rim=.42)
@shot
def ha(T):   # and he isn't alone up here
    w=giant([(0,D(turn=180,hp=24,bend=26)),(.75,D(hp=4,bend=8,lx=-.6,rx=.6,lz=.18,rz=.18),1.2)],533,x=21.,y=-50,z=lambda t:-46+27*S01((t-.45)/1.2),k=22.)
    a=kid([(0,D(turn=180,hp=10,lx=-.24,rx=.24)),(.5,D(hp=-4),1.6)],[(0,'smirk'),(.5,'grit' if 0 else 'angry'),(1.5,'smirk')],((0,'fist','fist'),),seed=534,air=P(-.35,1.4),wind=(.7,.2,.1))
    return LCam('W_oka',[w,a],jolt(C((0,(-.55,3.9,1.15),(-.25,1.2,1.28),40,-3),(.7,(-.50,4.3,1.05),(-.05,1.,1.40),34,-1),(T,(-.85,4.4,.70),(.55,-6,3.7),25,2)),[(.6+.3*i,.04) for i in range(5)]),key=lambda t:((2.2,5.,3.6),(-.3,1.4,1.1),30,16,(.80,.72,.80)),post=val,seed=458,hk=.5,rim=.45)
if __name__=='__main__':
    G.c.gc_mode='auto'
    for n in sys.argv[4:]:
        t0=time.time();T=DU[n]
        try:
            G.mute=MUTE[SETS[n]];f=SH[n](T);N=round(T*FPS);m=0
            for i in range(N):
                if (STEP>1 and i%STEP) or os.path.exists(f'{OUT}/{n}_{i:03d}.jpg'):
                    for a in getattr(f,'also',f.acts):quiet(a,i/FPS)
                    continue
                im=grade(f.frame(i/FPS),n);(gc.collect(),TRIM(0)) if m%12==0 else None;cv2.imwrite(f'{OUT}/{n}_{i:03d}.jpg',(im[...,::-1]*255).clip(0,255).astype(np.uint8),[1,97]);m+=1
            print(n,m,round((time.time()-t0)/max(1,m),2),flush=True)
        except Exception as e:
            import traceback;print(n,'ERR',traceback.format_exc()[-700:],flush=True)
            if STEP==1:raise
