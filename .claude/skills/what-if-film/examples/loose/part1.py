"""Part one of the film: the alley, that morning, the mayor.   part1.py OUT SCALE STEP shots.  The rescue itself is in chase.py."""
import chase as CH
from chase import *
import worlds_part1
import legends2,copy
from legends import Jizo
SH.clear()
DU.update(o1=3.0,o2=3.2,o3=4.2,o4=2.3,o5=4.1,o6=2.3,o7=4.2,o8=3.3,tt=2.0,n1=4.6,n2=2.0,n3=4.6,n4=5.9,n5=2.5,n6=3.7,n7=1.9,y1=3.9,y2=2.3,y3=1.9,y4=2.1,y5=1.3,y6=2.2,r0=4.0,r1=4.1,r2=4.0,r3=4.9,r4=1.5,r5=2.2,r6=1.8)
SETS.update(o1='yane',o2='roji',o3='ura',o4='ura',o5='ura',o6='ura',o7='ura',o8='ura',tt='ura',n1='asa',n2='asa',n3='asa',n4='asa',n5='kawa',n6='kawa',n7='kawa',y1='odori',y2='odori',y3='odori',y4='odori',y5='odori',y6='odori',r0='yakata',r1='faces',r2='faces',r3='faces',r4='faces',r5='yakata',r6='faces')
MUTE.update(ura=.36,asa=.62,odori=.80,faces=1.,yakata=1.)
ORDER='o1 o2 o3 o4 o5 o6 o7 o8 tt n1 n2 n3 n4 n5 n6 n7 y1 y2 y3 y4 y5 y6 r0 r1 r2 r3 r4 r5 r6'.split()
def boy(K,F,G_=((0,*R2),),k=1.02,**o):   # Inky before he lost the shoe
    a=Actor('inky',K,F,G_,stage=1,k=k,**OUTFIT,**o);a.b=dict(a.b);a.b.pop('footl',None);a.B.b=a.b;at0=a.at;a.at=lambda t,dt=1/30:[dict(q,vivid=1) for q in at0(t,dt)];return a
_Y=None
def yel(o,R=np.eye(3),k=1.,flop=0.,op=1.,shake=0.):   # the umbrella when it was only an umbrella: origin at the grip, z along the stick
    global _Y
    if _Y is None:
        q=lambda f,lo,hi,st,c,ln=.9:Part(f,lo,hi,st,['x'],c,ln);can=lambda p:elp(p,(0,0,.52),(.66,.66,.40))
        _Y=[q(lambda p:np.maximum(np.abs(can(p))-.008,.56+.035*np.abs(np.cos(4*np.arctan2(p[:,1],p[:,0])))-p[:,2]),(-.70,-.70,.48),(.70,.70,.95),.015,('FFC82E','C27E1C'),1.1),q(lambda p:np.minimum(cone(p,(0,0,-.12),(0,0,1.0),.011,.011),np.maximum(np.abs(np.hypot(p[:,0]-.045,p[:,2]+.12)-.045)-.013,np.maximum(p[:,2]+.12,np.abs(p[:,1])-.014))),(-.04,-.04,-.20),(.13,.04,1.04),.006,('8A5A3A','4A2E22'))]
        for a,b,z,w,l in((.6,.30,0,.030,.15),(.6,.30,1.57,.030,.15),(2.2,.42,.5,.030,.17),(3.6,.24,.2,.028,.14),(4.7,.44,.9,.030,.16),(5.6,.34,-.4,.028,.15)):
            c=np.array([math.cos(a)*b,math.sin(a)*b,0]);c[2]=.52+.40*math.sqrt(max(0,1-(b/.66)**2));n=np.array([c[0]/.66**2,c[1]/.66**2,(c[2]-.52)/.4**2]);n/=np.linalg.norm(n);u=np.cross(n,(0,0,1.));u/=np.linalg.norm(u);v=np.cross(n,u);u,v=u*math.cos(z)+v*math.sin(z),v*math.cos(z)-u*math.sin(z)
            _Y.append(q(lambda p,c=c,n=n,u=u,v=v:np.maximum(np.maximum(np.abs((p-c)@u)-l,np.abs((p-c)@v)-w),np.abs(can(p))-.016),tuple(c-l-.03),tuple(c+l+.03),.010,('EDEFF6','9AA2BC'),.7))
    out=[]
    for i,q in enumerate(_Y):
        d=put(q,np.eye(3),np.zeros(3),1.)
        if i!=1:
            v=d['v'].copy();an=np.arctan2(v[:,1],v[:,0]);r=np.hypot(v[:,0],v[:,1]);w=np.exp(-(((an+1.3+math.pi)%(2*math.pi)-math.pi)/.42)**2)*np.clip((r-.14)/.5,0,1)**1.3;v[:,2]-=w*flop*.50;v[:,:2]*=(1-w*flop*.42)[:,None]
            v[:,2]+=.012*shake*np.sin(an*3+r*9);v[:,:2]*=op;v[:,2]=.92-(.92-v[:,2])*(1+(1-op)*1.2);d['v']=v.astype(np.float32)
        out.append(dict(d,vivid=1,v=((d['v']*k)@np.asarray(R).T+np.asarray(o)).astype(np.float32),n=(d['n']@np.asarray(R).T).astype(np.float32),k=k,lines=[]))
    return out
FIST=np.array([.064,-.034,0])   # where a stick goes through a closed hand
def inhand(a,f,h='r'):   # umbrella standing in somebody's fist, the fingers closed round it.  f(t)-> dict(turn,lean,pitch,flop,op,shake,sl)
    Q=lambda t:dict(D(turn=0,lean=0,pitch=0,flop=0,op=1.,shake=0,sl=0.),**f(t));RR=lambda q:rz(q['turn'])@ry(q['lean'])@rx(q['pitch']);a0=a.air
    def air(p,t):p=a0(p,t) if a0 else p;return dict(p,**{h+'G':tuple(RR(Q(t))[:,2]) if not p.get('nogrip') else None})
    a.air=air
    def g(t):q=Q(t);R=RR(q);c,F=a.B.at['hands'][h];return yel(np.asarray(c)+np.asarray(F)@FIST*a.b['hk']*a.k-R@np.array([0,0,q['sl']]),R,1.05,q['flop'],q['op'],q['shake'])
    return g
def watch(L,pos):   # everybody turns to look at him
    for i,h in enumerate(L):
        def air(p,t,a0=h.air,i=i):
            p=a0(p,t);x,y=pos(t);return dict(p,turn=math.degrees(math.atan2(x-p['x'],p['y']-y))+7*math.sin(i*2.3),ht=p.get('ht',0)*.25)
        h.air=air
    return L
def march(n,x,y,v,seed,turn=0,F=None,**o):   # looking for somebody, in no hurry
    h=HO.get(n,());r=math.radians(turn);dx,dy=math.sin(r),-math.cos(r);u={q:((.28 if q=='r' else -.28),-.44,.18) for q,_ in h};s_=(-1)**seed
    return Hunter(n,[(0,D(turn=turn,ht=26*s_,hp=2)),(.9+.1*(seed%4),D(ht=-30*s_,tw=-10*s_),1.),(2.1+.1*(seed%3),D(ht=20*s_,tw=8*s_),1.)],[(0,F or ['stern','sus','angry','stern'][seed%4])],((0,'fist','fist'),),seed=130+seed,walk=(lambda t:D(ph=seed*.37+t*v*1.02,step=.36,run=0)) if v else None,air=lambda p,t:dict(p,x=x+dx*v*t,y=y+dy*v*t),hold=h,up=u,wob=1.2,**o)
def sweep(c,s,L,t):   # searchlights standing up out of the city
    for x,y,z,a,b,w,h,al in L:
        an=a+b*math.sin(t*1.1+x);d=np.array([math.sin(an),.25,math.cos(an)]);p=pj(s,(x,y,z));q=pj(s,np.array([x,y,z])+d*h)
        if p is None or q is None:continue
        p,q=p[0],q[0];n=V(-(q-p)[1],(q-p)[0]);n=n/(np.linalg.norm(n)+1e-6)
        for k,m in((1.,.5),(.5,.6)):c.drawPath(poly([p+n*4,q+n*w*k,q-n*w*k,p-n*4]),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([skia.Point(*map(float,p)),skia.Point(*map(float,q))],[skia.Color4f(.86,.93,1.,al*m).toColor(),skia.Color4f(.8,.9,1.,0).toColor()])))
def tipv(B_):return [q for q in tips(B_) if abs(q[0][0])<1.6]   # a torch round the corner can't be seen
def confetti(im,s,t,n=150,seed=0,k=1.):
    r=np.random.default_rng(seed);A0=r.random((n,6))
    def f(c):
        for a,b,z,u,v,w in A0:
            d=.35+1.5*z;x=(a*2300-150+60*math.sin(t*3+w*9)*d+t*70*(u-.5))%2250-150;y=(b*1300+t*(210+190*u)*d)%1300-110;h=(6+9*z)*k*d;an=t*(5+7*u)+w*6;q=abs(math.cos(an))*.9+.1;c.save();c.translate(x,y);c.rotate(math.degrees(an*.7));c.drawRect(skia.Rect.MakeLTRB(-h,-h*.55*q,h,h*.55*q),fillp(['C8364A','FFFFFF','F0C86A','3E5E92'][int(v*4)]));c.restore()
    return over(im,f)
def steam(im,s,L,t,al=.5):   # soft flat puffs out of the vents
    def f(c):
        for i,(x,y,z,k) in enumerate(L):
            for j in range(5):
                u=(t*.55+j/5+i*.37)%1;p=pj(s,(x+.25*math.sin(u*5+i),y+.1*j,z+u*1.5*k))
                if p is None or p[1]<.8:continue
                r=(.10+.34*u)*k*1200/p[1]*s.l/24;c.drawPath(ell(*p[0],r,r*.86),fillp('9CC0BE',al*.36*math.sin(math.pi*u)))
    return over(im,f)
VENT=[(1.35,7.2,2.6,1.),(-1.4,3.6,3.3,.9),(1.4,2.7,.3,1.1)]
_L={}
def box_(lo,hi,c,ln=.8):   # a plain block for things that move
    k=(tuple(lo),tuple(hi),c)
    if k not in _L:
        m=(np.array(lo)+hi)/2;h=(np.array(hi)-lo)/2;_L[k]=Part(lambda p:np.max(np.abs(p-m)-h,axis=1),tuple(m-h-.2),tuple(m+h+.2),max(h)/9,['x'],c,ln)
    return _L[k]
def train(x,y,z,n=5,R=np.eye(3)):
    o=[]
    for i in range(n):
        for lo,hi,c in(((0,-1.5,0),(9.2,1.5,3.2),('F2EEFA','9A98C8')),((-.05,-1.56,.5),(9.25,1.56,.95),('2AC08A','1A7A6A')),((.4,-1.6,1.4),(8.8,1.6,2.5),('FFF0B8','FFE08A'))):o.append(dict(put(box_(lo,hi,c),R,A(x,y,z)+R@A(i*9.7,0,0),1.),vivid=1))
    return o
def airship(x,y,z,t,k=1.):
    if 'a' not in _L:
        q=lambda f,lo,hi,st,c:Part(f,lo,hi,st,['x'],c,1.1)
        _L['a']=[q(lambda p:elp(p,(0,0,0),(9,3.2,3.2)),(-9.3,-3.5,-3.5),(9.3,3.5,3.5),.42,('F2EEF6','8A8AC8')),q(lambda p:np.maximum(elp(p,(0,0,0),(9.06,3.26,3.26)),np.abs(p[:,0]+5.2)-.9),(-7,-3.5,-3.5),(-3.4,3.5,3.5),.30,('E8384E','8A1E48')),q(lambda p:np.minimum(np.maximum(np.maximum(np.abs(p[:,1])-.16,np.abs(p[:,2])-3.6),np.abs(p[:,0]-7.6)-1.5),np.maximum(np.maximum(np.abs(p[:,2])-.16,np.abs(p[:,1])-3.6),np.abs(p[:,0]-7.6)-1.5)),(5.8,-3.9,-3.9),(9.4,3.9,3.9),.26,('E8384E','8A1E48')),q(lambda p:elp(p,(-.6,0,-3.7),(2.3,.9,.8)),(-3.2,-1.2,-4.8),(2,1.2,-2.7),.16,('FFE9A0','F2B84A'))]
    return [dict(put(p,rz(3*math.sin(t))@ry(2*math.sin(t*1.3)),A(x,y,z+.3*math.sin(t*1.7)),k),vivid=1) for p in _L['a']]
def birds(c,s,t,L):   # crows, in the way
    for x,y,z,v,f in L:
        p=pj(s,(x+v*t,y,z+.5*math.sin(t*2+f)));
        if p is None or p[1]<1:continue
        k=900/p[1]*s.l/24;w=math.sin(t*15+f);q=p[0];c.drawPath(spline([(q[0]-k,q[1]-k*.5*w),(q[0]-k*.4,q[1]-k*.28*w-k*.1),(q[0],q[1]),(q[0]+k*.4,q[1]-k*.28*w-k*.1),(q[0]+k,q[1]-k*.5*w),(q[0]+k*.35,q[1]+k*.02),(q[0],q[1]+k*.2),(q[0]-k*.35,q[1]+k*.02)]),fillp('0E1234'))
@shot
def o1(T):   # fourteen million people
    g=np.random.default_rng(5);L=[(g.uniform(-40,36),g.uniform(50,120),14,g.uniform(-.5,.5),.38,g.uniform(60,110),g.uniform(40,70),.20) for _ in range(6)];S_=[(g.uniform(-3,3),g.uniform(8,70),g.uniform(-1,1),g.uniform(3,7)) for _ in range(26)]
    BI=[(-9+1.5*i+g.uniform(-.6,.6),30+g.uniform(-3,3),41+g.uniform(-2,1.6),5.5,i*1.9) for i in range(7)];ST=[(-24+i*13+3.4,70+(i%3)*22,24.6,3.4) for i in range(6)]
    def cam(t):u=S01(t/T);return np.array([9-9*u,-10+17*t,43-6.5*u]),np.array([-1.5+1.2*u,72,23+1*u]),26.,-7+8*u
    def post(im,t,s):
        im=over(im,lambda c:(sweep(c,s,L,t),birds(c,s,t,BI)));return vig(steam(im,s,ST,t,.5),.35)
    return LCam('W_yane',[],cam,props=lambda t:train(-52+15*t,54.5,8.,5)+airship(25-3.6*t,88,40.5-.3*t,t,1.25),lights=lambda t:[(x+math.sin(t*2+y)*1.2,y-d*v*t,1.4,3.6,'FFE0A0') for x,y,d,v in S_][:18],post=post,seed=101,hk=.7)
@shot
def o2(T):   # every one of them
    N=[('cop',-1.0,6.0),('sumo',1.45,6.6),('chef',.25,7.6),('nurse',-2.3,7.8),('cabbie',2.7,8.4),('girl',-.55,9.3),('suit',1.5,9.9),('builder',-3.2,10.2),('cop2',.45,11.4),('tourist',3.2,11.8),('idol',-1.7,12.0),('rider',2.1,13.4),('omari',-2.8,14.2),('biglen',-.2,14.2),('kit',1.2,15.8),('amal',-1.6,16.4)];B_=[march(n,x,24+y,1.35,i) for i,(n,x,y) in enumerate(N)]
    return LCam('W_roji',B_,C((0,(-1.5,24.6,.42),(.2,32,1.65),25,-6),(T,(.75,22.3,.62),(-.1,30,1.62),27,4)),lights=LITE(B_,r=3.4),key=lambda t:((0,46,5.5),(0,28,.6),30,30,(.85,.92,1.10)),post=lambda im,t,s:fin(beams(im,s,tips(B_),k=1.05),t,s,.55),seed=102,hk=.9,rim=.5)
HX,HY=-1.12,6.05
def hide(K=(),F=((0,'scared'),),turn=0,G_=((0,'fist','fist'),),seed=0,**o):return hero([(0,D(turn=turn,hz=-.36,bend=16,hp=-10,lx=-.22,rx=.22,ly=-.24,ry=-.24,lz=-.06,rz=-.06,shr=.05,lay=.05,ray=-.10))]+list(K),list(F),G_,seed=seed,**dict(D(air=P(HX,HY),lively=1.5),**o))
@shot
def o3(T):   # police.  taxi drivers
    a=hide([(1.15,D(hz=-.54,bend=30,hp=6,shr=.10),3.),(2.0,D(hz=-.36,bend=14,hp=-10,shr=.05),1.4),(3.0,D(hz=-.46),2.)],seed=103)
    px=lambda t:3.2-3.1*S01(t/.8)-(max(0,t-1.75))*3.2;A1=Hunter('cop',[(0,D(turn=-90)),(.75,D(turn=172,bend=8,hp=-4),1.6),(1.7,D(turn=-90,bend=0),1.6)],[(0,'stern'),(.8,'sus')],((0,'fist','fist'),),seed=1,hold=(('r','torch'),),up=D(r=(.26,-.46,.26)),wob=.5,walk=lambda t:D(ph=(px(0)-px(t))*.95,step=.34 if t<.7 or t>1.75 else .02,run=0),air=lambda p,t:dict(p,x=px(t),y=-2.0))
    qx=lambda t:3.9-2.5*(t);A2=Hunter('cop2',[(0,D(turn=-90))],[(0,'angry')],((0,'fist','fist'),),seed=2,hold=(('r','baton'),),up=D(r=(.26,-.3,.2)),walk=lambda t:D(ph=t*2.2,step=.42,run=.4),air=lambda p,t:dict(p,x=qx(t),y=-3.3))
    B2=[Hunter(n,[(0,D(turn=90,hp=4))],[(0,f)],((0,'fist','fist'),),seed=5+i,hold=HO.get(n,()),up={q:(.28 if q=='r' else -.28,-.44,.26) for q,_ in HO.get(n,())},walk=lambda t,i=i:D(ph=.3*i+t*2.5,step=.44,run=.8),air=lambda p,t,i=i:dict(p,x=-3.4-1.25*i+(t-1.85)*3.7,y=-2.3-.5*(i%2))) for i,(n,f) in enumerate((('cabbie','angry'),('nurse','stern'),('chef','greedy'),('builder','angry')))]
    B_=[A1,A2]+B2;kx=lambda t:.55*math.sin((t-.7)*3.2)
    return LCam('W_ura',[a]+B_,C((0,(.62,8.9,1.05),(-.35,0,.95),25,-3),(T,(.46,8.2,.96),(-.30,0,.96),26,2)),lights=LITE(B_,r=2.6),key=lambda t:((px(t)-.05,-2.4 if 0 else -1.7,1.28),(-.6+kx(t),7,.45),13,18,tuple(np.array((1.5,1.35,.95))*S01((t-.65)/.2)*S01((1.85-t)/.2))),post=lambda im,t,s:fin(beams(steam(im,s,VENT,t),s,tipv(B_),k=1.),t,s,.6),seed=103,hk=.9,rim=.34)
@shot
def o4(T):   # she's looking for you
    gx=lambda t:2.3-2.45*S01(t/1.15)-1.9*max(0,t-1.95);g=Hunter('gran',[(0,D(turn=-90,bend=10,lx=-.10,ly=-.36,lz=.22)),(1.05,D(turn=-148,ht=-20,hp=-6),1.1),(1.95,D(turn=-90,ht=0,hp=6),2.2)],[(0,'stern'),(1.0,'sus'),(1.5,'angry'),(2.0,'stern')],((0,'fist','fist'),),seed=104,hold=(('r','pan'),),up=D(r=(.32,-.10,.40)),wob=.4,walk=lambda t:D(ph=(gx(0)-gx(t))*2.0,step=.20 if t<1.05 or t>1.95 else .01,run=0),air=lambda p,t:dict(p,x=gx(t),y=-1.55))
    return LCam('W_ura',[g],C((0,(.55,2.55,.62),(.1,-1.6,.74),30,-4),(T,(.28,1.55,.66),(-.02,-1.6,.86),33,3)),props=lambda t:[trolley(gx(t)-.42,-1.72,-90,(gx(0)-gx(t))*620,tilt=-3)],key=lambda t:((2.2,2.0,2.4),(0,-1.6,.7),26,12,(.55,.60,.56)),post=lambda im,t,s:fin(steam(im,s,VENT[2:],t,.35),t,s,.55),seed=104,hk=.8,rim=.36)
@shot
def o5(T):   # no money, no phone, one shoe
    a=hide([(0,D(bend=4,lx=-.20,rx=.20,ly=-.16,ry=-.16,lz=-.02,rz=-.02,hp=8)),(.45,D(lx=-.46,rx=.46,ly=-.26,ry=-.26,lz=.10,rz=.10,shr=.10,hr=8,hp=-2),2.6),(1.35,D(lx=-.16,rx=.16,ly=-.12,ry=-.12,lz=.0,rz=.0,shr=.02,hr=0,tw=-10),2.4),(1.85,D(lx=-.42,rx=.42,ly=-.24,ry=-.24,lz=.16,rz=.16,shr=.11,hr=-10,tw=0),2.6),(2.65,D(lx=-.26,rx=.26,ly=-.16,ry=-.16,lz=.10,rz=.10,hp=26,shr=.02,ht=-16),1.8)],[(0,'worry'),(.5,'sad'),(1.85,'worry'),(2.7,'sad')],80,((0,'fist','fist'),(.45,'open','open'),(1.3,'fist','fist'),(1.85,'open','open')),105,air=lambda p,t:dict(p,x=-1.02,y=6.25,lax=p.get('lax',0)-.02,rax=p.get('rax',0)+.02,lay=-.13,ray=-.15,lap=0 if t<2.85 else 11*abs(math.sin((t-2.85)*9)),laz=0.,law=-13,raw=13),lively=1.1)
    def cam(t):u=S01((t-2.45)/.42);return np.array([1.05-.30*u,5.75+.25*u,.98-.42*u]),np.array([-1.0+.18*u,6.22-.04*u,.92-.78*u]),29+13*u,-3+4*u
    return LCam('W_ura',[a],cam,key=lambda t:((1.1,4.9,2.5),(-1.05,6.2,.6),26,9,(.72,.80,.74)),post=lambda im,t,s:fin(steam(im,s,VENT[:1],t,.3),t,s,.55),seed=105,hk=.7,rim=.36)
@shot
def o6(T):   # the footsteps stop
    py=lambda t:-3.4+2.9*S01(t/1.0);c_=Hunter('cop',[(0,D(turn=180,hp=6)),(1.0,D(hp=2,bend=10,sq=.98),2.),(1.45,D(tw=20),1.)],[(0,'stern')],((0,'fist','fist'),),seed=106,hold=(('r','torch'),),up=D(r=(.26,-.44,.10)),wob=.6,walk=lambda t:D(ph=(py(t)-py(0))*1.02,step=.34 if t<.95 else .015,run=0),air=lambda p,t:dict(p,x=.35,y=py(t)))
    d_=Hunter('sumo',[(0,D(turn=180))],[(0,'stern')],((0,'fist','fist'),),seed=107,walk=lambda t:D(ph=(py(t)-py(0))*.9,step=.34 if t<.95 else .015,run=0),air=lambda p,t:dict(p,x=-.75,y=py(t)-1.5))
    def post(im,t,s):return fin(over(steam(beams(im,s,tips([c_]),k=1.1),s,VENT,t,.45),lambda c:[splash(c,s,(.35+.1*(-1)**i,py(q)+.3,.03),t-q,.8,8,i) for i,q in enumerate((.10,.42,.74,.98))]),t,s,.6)
    return LCam('W_ura',[c_,d_],C((0,(-.32,3.55,.16),(.1,-1,.52),25,4),(T,(-.22,3.25,.18),(.12,-1,.62),27,-2)),lights=LITE([c_],r=2.6),key=lambda t:((.55,py(t)+.4,1.1),(-.2,7,.2+.3*math.sin(t*2)),17,14,(1.2,1.08,.76)),post=post,seed=106,hk=.6,rim=.5)
def seam(K,F,x,y,turn,seed,**o):return Actor('slit',K,F,((0,'open','open'),),seed=seed,air=P(x,y),lively=.8,**o)
SEAMH=lambda b:b['Lt']+b['Ls']+.090*b['fk']
def aim(p,turn,b,w):   # hand numbers that put a fist at a point in the world
    r=math.radians(turn);c,s=math.cos(r),math.sin(r);d=np.array(w,float)-np.array([p[0],p[1],0.]);return c*d[0]+s*d[1],-s*d[0]+c*d[1],d[2]-SEAMH(b)
def mouth(a):F,h=a.B.at['head'];return np.asarray(h)+np.asarray(F)@np.array([0,-a.b['R']*a.k*1.02,a.b['R']*a.k*.62])
@shot
def o7(T):   # you hold your breath.  that isn't your hand
    a=hide([(0,D(turn=62,hz=-.40,bend=2,hp=4,ht=-26,lx=-.16,rx=.16,ly=-.20,ry=-.20,lz=-.10,rz=-.10,shr=.06)),(.62,D(sq=1.09,shr=.12,hp=-8,ht=-10),2.2),(2.0,D(sq=1.02,bend=-8,hp=0,ht=0,shr=.14),3.2),(3.1,D(ht=24),.8)],[(0,'scared'),(.62,D(name='grit',blush=.6) if 0 else 'grit'),(1.98,'shock'),(2.6,D(name='scared',ex=.8) if 0 else 'shock')],62,((0,'fist','fist'),),107,air=P(-1.05,6.2),lively=.7)
    w=seam([(0,D(turn=-150,bend=34,hz=-.30,hp=6))],[(0,'calm')],-.62,7.55,-150+0,108);bz=w.air
    def air(p,t):
        p=bz(p,t);u=E3_((t-1.45)/.55);m=mouth(a) if a.B.__dict__.get('at') else np.array([-1,6,1.]);tg=np.array([-.55,7.2,.55])*(1-u)+(m+np.array([.10,.16,-.022]))*u;x,y,z=aim((p['x'],p['y']),p['turn'],w.b,tg);return dict(p,lx=x,ly=y,lz=z,rx=.16,ry=.16,rz=-.55)
    w.air=air
    return LCam('W_ura',[a,w],C((0,(1.0,5.35,.98),(-1.0,6.18,1.02),40,-3),(1.4,(.85,5.4,.98),(-1.0,6.2,1.04),44,0),(T,(.60,5.46,1.04),(-1.0,6.26,1.15),43,4)),key=lambda t:((1.3,3.4,1.5),(-1.1,6.2+.9*math.sin(t*1.9-.6),.95),15,9,tuple(np.array((1.0,.92,.70))*(1-.75*S01((t-1.3)/.4)))),post=lambda im,t,s:fin(im,t,s,.7),seed=107,hk=.6,rim=.34)
@shot
def o8(T):   # we're on your side
    a=hide([(0,D(turn=14,hz=-.40,bend=0,hp=2,ht=20,lx=-.18,rx=.18,ly=-.18,ry=-.18,lz=-.12,rz=-.12,shr=.14)),(1.3,D(ht=26,hr=6,shr=.10),1.4)],[(0,'shock'),(1.4,'scared'),(2.4,'worry')],14,((0,'fist','fist'),),109,air=P(-.62,6.35),lively=.7)
    w=seam([(0,D(turn=-6,bend=30,hp=-6,hz=-.46,ht=-6)),(.9,D(bend=34,hr=12,ht=-16),.9),(2.2,D(hr=-8,ht=-6),.9)],[(0,'smile')],.02,7.0,-6,110,talk=[(.18,talk('slit',.32,3.1))]);bz=w.air
    def air(p,t):
        p=bz(p,t);m=mouth(a) if a.B.__dict__.get('at') else np.array([-.6,6,1.]);u=1-S01((t-1.25)/.5);q_=np.array(aim((p['x'],p['y']),p['turn'],w.b,m+np.array([-.02,-.07,.015])))*u+np.array([-.30,-.24,-.40+.03*math.sin(t*5)])*(1-u);x,y,z=q_;return dict(p,lx=x,ly=y,lz=z,rx=.10,ry=.20,rz=-.60)
    w.air=air
    return LCam('W_ura',[a,w],C((0,(.20,3.7,1.02),(-.30,6.7,1.20),33,4),(1.5,(.10,4.05,1.08),(-.20,6.7,1.28),36,1),(T,(.12,4.75,1.24),(-.02,6.9,1.42),43,-2)),key=lambda t:((1.2,3.6,1.9),(-.5,6.6,1.1),20,9,(.62,.66,.58)),post=lambda im,t,s:fin(im,t,s,.7),seed=108,hk=.6,rim=.40)
class Title:   # a black jacket, a zip, and what is under it
    acts=[]
    def __init__(s,T):s.T=T
    def frame(s,t):
        S=skia.Surface(W,H);c=S.getCanvas();c.clear(skia.Color(0x14,0x0C,0x1E));c.scale(W/1920,H/1080);z=-160+1500*S01((t-.10)/.62);op=lambda y:520*max(0,min(1,(z-y)/620))**.62*(1+.10*math.exp(-max(0,t-.7)*5)*math.sin(t*22))
        ys=np.linspace(-20,1100,60);L=[(960-op(y),y) for y in ys];R_=[(960+op(y),y) for y in ys[::-1]];p=poly(L+R_);c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);c.drawRect(skia.Rect.MakeWH(1920,1080),fillp('D8283E'))
        for i in range(26):a=i/26*6.283+t*.12;c.drawPath(poly([(960,540),(960+1500*math.cos(a),540+1500*math.sin(a)),(960+1500*math.cos(a+.11),540+1500*math.sin(a+.11))]),fillp('B81C36'))
        F=skia.Typeface('DejaVu Sans',skia.FontStyle.Bold());k=1+.035*t
        for i,(s_,y,h) in enumerate((('THE WHOLE CITY',400,96),('IS HUNTING',545,128),('YOU',745,220))):
            f=skia.Font(F,h);f.setScaleX(.86);w=f.measureText(s_);u=E3_((t-.34-.10*i)/.22);c.save();c.translate(960,y);c.scale(k*(1.5-.5*u),k*(1.5-.5*u));c.rotate(-3);al=min(1,u*2)
            for d,cl in((10,'14081A'),(0,'FFF6E8')):c.drawString(s_,-w/2+d*.6,d,f,strk('14081A',18,al));
            c.drawString(s_,-w/2,0,f,fillp('FFF6E8' if i<2 else 'FFD23E',al));c.restore()
        c.restore();c.drawPath(p,strk('3A2E4E',26));
        for sg,Q in((-1,L),(1,R_)):   # teeth
            Q=resamp(Q,130)
            for i in range(len(Q)-1):
                q=V(*Q[i]);d=V(*Q[i+1])-q;an=math.degrees(math.atan2(d[1],d[0]));c.save();c.translate(*q);c.rotate(an);c.drawRect(skia.Rect.MakeLTRB(-3,-13,4,13),fillp('E8C46A' if i%2 else 'C89A3E'));c.restore()
        y=min(1010,z);c.save();c.translate(960,y);rr_=skia.Rect.MakeLTRB(-34,-46,34,40);c.drawRoundRect(rr_,14,14,fillp('F2D27A'));c.drawRoundRect(rr_,14,14,strk('14081A',8));c.rotate(14*math.sin(t*13)*math.exp(-max(0,t-.7)*3));r2=skia.Rect.MakeLTRB(-15,30,15,130);c.drawRoundRect(r2,13,13,fillp('D8283E'));c.drawRoundRect(r2,13,13,strk('14081A',8));c.restore()
        return S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype(np.float32)/255
SH['tt']=Title
SIT=lambda a:-(a.b['Lt']+a.b['Ls'])+.13
FLAT=D(lax=-.075,rax=.08,lay=-.36,ray=-.40,lap=0,rap=0,laz=0.,raz=0.,law=-9,raw=9)   # knees up, both soles on the ground
@shot
def n1(T):   # nobody was looking for you
    a=boy([(0,D(turn=22,bend=16,hp=26,hr=16,lx=-.17,rx=.17,ly=-.33,ry=-.35,lz=-.33,rz=-.33)),(1.15,D(hp=-8,hr=0,sq=1.03),2.4),(1.55,D(lx=-.40,rx=.44,ly=.02,ry=.02,lz=.36,rz=.28,bend=-12,hp=-26,sq=1.10,shr=.10),1.3),(2.55,D(lx=-.18,rx=.18,ly=-.33,ry=-.35,lz=-.33,rz=-.33,bend=8,hp=4,sq=.97,shr=.0),1.6),(3.0,D(ht=36),1.1),(3.7,D(ht=-28,hp=8),1.1)],[(0,'closed'),(1.2,'shock'),(1.5,D(name='closed',mo=.9) if 0 else 'closed'),(2.6,'calm'),(3.7,'sad')],((0,'relax','relax'),(1.5,'fist','fist'),(2.6,'relax','relax')),seed=111,air=lambda p,t:dict(p,x=-2.45,y=15.7,hz=SIT(a)+p['hz'],**FLAT))
    return LCam('W_asa',[a],C((0,(1.9,9.4,2.3),(-2.6,17,1.25),24,-3),(1.6,(-.6,12.0,1.10),(-2.5,15.9,.80),29,0),(T,(-1.2,12.7,.92),(-2.45,15.8,.70),31,2)),post=lambda im,t,s:vig(hot(im,k=.4),.3),seed=111,hk=.6,rim=.30)
@shot
def n2(T):   # you own one thing
    h=.62;a=boy([(0,D(turn=10,hp=12,bend=10,rx=.12,ry=-.38,rz=.10,lx=-.02,ly=-.40,lz=.22)),(h-.14,D(sq=.90,bend=16,hz=-.05),2.6),(h,D(sq=1.10,bend=-6,hp=-24,rx=.45,ry=-.03,rz=.44,lx=-.42,ly=-.12,lz=.42,shr=.05),3.2),(h+.45,D(sq=1.,bend=-3,hp=-20,rz=.41),2.)],[(0,'calm'),(h,'wow'),(h+.5,'grin')],((0,'fist','fist'),(h,'open','fist')),seed=112,air=lambda p,t:dict(p,x=-1.7,y=15.0,z=.12*max(0,math.sin((t-h)*9)) if h<t<h+.35 else 0))
    op=lambda t:.16 if t<h else 1.+.10*math.exp(-(t-h)*7)*math.cos((t-h)*30)-(.84*max(0,1-(t-h)/.07));u=inhand(a,lambda t:D(op=op(t),lean=(-34 if t<h else 9+5*math.sin(t*5)*math.exp(-(t-h)*2)),pitch=(-46*(1-S01((t-h+.1)/.16))),shake=3*math.exp(-abs(t-h)*6),turn=40*S01((t-h)/.6)))
    def post(im,t,s):q=pj(s,np.asarray(a.B.at['hands']['r'][0])+[0,0,.8])[0];return vig(over(hot(im,k=.4),lambda c:burst(c,q,t-h,330,20,'FFF6D8',.24) if t>=h else None),.3)
    return LCam('W_asa',[a],C((0,(.45,11.4,1.0),(-1.7,15,1.12),28,3),(h,(.40,11.5,1.0),(-1.66,15,1.18),28,2),(T,(-.05,11.0,.86),(-1.62,15,1.42),27,-3)),props=lambda t:[u(t)],post=post,seed=112,hk=.7,rim=.32)
@shot
def n3(T):   # you fixed it anyway
    f1=1.95;f2=3.42;a=boy([(0,D(turn=16,hp=-22,ht=-20,rx=.45,ry=-.02,rz=.40,lx=-.26,ly=-.14,lz=.0)),(f1,D(hp=-8,sq=.95,shr=.07,ht=-14),2.8),(2.55,D(hp=-26,ht=-10,lx=-.02,ly=-.46,lz=.92,sq=1.04),1.6),(f2-.10,D(lz=.80),2.6),(f2,D(lz=1.02,sq=1.07),3.4),(f2+.32,D(lx=-.30,ly=-.12,lz=.02,hp=-18,ht=-12,sq=1.),1.8)],[(0,'smile'),(f1,'shock'),(2.5,'worry'),(f2+.05,'grin')],((0,'relax','fist'),(2.5,'open','fist'),(f2+.3,'relax','fist')),seed=113,air=P(-1.7,15.0))
    fl=lambda t:0 if t<f1 else (1-math.exp(-(t-f1)*9)*math.cos((t-f1)*17)) if t<f2 else math.exp(-(t-f2)*8)*math.cos((t-f2)*24)*.7;u=inhand(a,lambda t:D(turn=-30+34*min(t,f1),lean=(9+3*math.sin(t*2.2))*math.cos(math.radians(-30+34*min(t,f1))),pitch=(9+3*math.sin(t*2.2))*-math.sin(math.radians(-30+34*min(t,f1)))*-1,flop=fl(t),shake=2.2*(math.exp(-abs(t-f1)*5)+math.exp(-abs(t-f2)*5))))
    return LCam('W_asa',[a],C((0,(-1.30,12.45,1.12),(-1.62,15,1.58),29,-3),(1.8,(-1.42,12.5,1.12),(-1.62,15,1.55),30,0),(T,(-1.55,12.4,1.18),(-1.62,15,1.55),32,3)),props=lambda t:[u(t)],post=lambda im,t,s:vig(hot(im,k=.4),.3),seed=113,hk=.6,rim=.32)
@shot
def n4(T):   # none of them looked down
    X=-3.9;Y=13.9;a=boy([(0,D(turn=12,hp=-14,ht=30,bend=4,lx=-.17,rx=.38,ly=-.33,ry=-.20,lz=-.33,rz=-.37)),(1.1,D(ht=-34),1.3),(2.0,D(ht=34),1.4),(2.9,D(ht=-26,hp=-10),1.4),(3.9,D(ht=14,hp=-14),1.2),(4.75,D(hp=20,ht=0,bend=14),1.2)],[(0,'smile'),(1.6,'worry'),(3.0,'sad'),(4.8,'sad')],((0,'relax','fist'),),seed=114,air=lambda p,t:dict(p,x=X,y=Y,hz=SIT(a)+p['hz'],**FLAT))
    N=['suit','girl','nurse','sumo','cabbie','idol','chef','cop','rider','tourist','amal','omari','priya','kit','biglen','lulu'];B_=[]
    for i,n in enumerate(N):
        d=1 if i%2 else -1;y=(12.45,11.80,11.15,10.50)[i%4];v=(1.8,2.1,2.25,1.9)[i%4];x0=(-7.6-(i//2)*1.55 if d>0 else 1.6+(i//2)*1.45);B_.append(Hunter(n,[(0,D(turn=90*d,hp=4))],[(0,'calm')],((0,'relax','relax'),),seed=140+i,walk=lambda t,i=i,v=v:D(ph=i*.31+t*v*.95,step=.42,run=0),air=lambda p,t,x0=x0,y=y,v=v,d=d:dict(p,x=x0+d*v*t,y=y)))
    u=inhand(a,lambda t:D(op=.14,lean=10+2*math.sin(t*1.7),pitch=4))
    return LCam('W_asa',[a]+B_,C((0,(-2.9,8.0,.42),(-3.75,13.9,.86),29,2),(T,(-3.4,9.0,.46),(-3.86,13.9,.74),36,-2)),props=lambda t:[u(t)],post=lambda im,t,s:vig(hot(im,k=.4),.35),seed=114,hk=.6,rim=.30)
JX,JY=-3.6,9.0
def lean_(t0=None):return yel((JX-.30,JY-.02,.22),rz(30)@ry(20)@rx(-6),1.05)
def drops(im,s,t,p,n=7,seed=0):   # water running off something
    def f(c):
        for i in range(n):
            u=(t*1.7+i*.37)%1;a=pj(s,np.array(p)+[(i/(n-1)-.5)*.30,-.12,-.55*u*u]);
            if a is not None:r=5.5*(1-.4*u);c.drawPath(ell(a[0][0],a[0][1],r*.7,r*1.5),fillp('E6F0FF',.85*(1-u)))
    return over(im,f)
@shot
def n5(T):   # you know how that feels
    j=Jizo(JX,JY,0,30,1.05);a=boy([(0,D(turn=-14,hp=22,ht=-26,rx=.45,ry=-.02,rz=.38,bend=10,lx=-.24,lz=.0)),(1.2,D(hr=12,hp=26),1.0)],[(0,'calm'),(.8,'sad')],((0,'relax','fist'),),seed=115,air=P(-2.65,9.95));u=inhand(a,lambda t:D(lean=8+3*math.sin(t*2),pitch=7))
    return LCam('W_kawa',[a],C((0,(-2.75,5.95,.50),(-3.25,9.2,.86),29,3),(T,(-2.85,6.35,.52),(-3.3,9.2,.92),30,0)),props=lambda t:[j.at(t),u(t)],post=lambda im,t,s:fin(drops(im,s,t,(JX,JY,.86)),t,s),seed=115,hk=.6,rim=.26,blur=1.6,near=6.)
UP0=np.array([JX+.36,JY-.10,.23]);UR=lambda q:rz(0)@ry(8-28*q)@rx(6-12*q)   # where it ends up: standing by the statue, leaning over it
@shot
def n6(T):   # now you own nothing
    j=Jizo(JX,JY,0,30,1.05);h=1.05;w0=1.75;X,Y=-2.97,9.20;wx=lambda t:max(0,t-w0);Q=lambda t:S01((t-.22)/(h-.34));SL=.24
    a=boy([(0,D(turn=-22,bend=12,hp=20,hz=-.04,ht=-16,lx=-.26,ly=-.16,lz=.0)),(.25,D(turn=-43,ht=0,bend=30,hz=-.26,hp=10),1.5),(h+.12,D(bend=26,hp=16,hz=-.20),1.8),(1.42,D(bend=22,hz=-.14),1.6),(w0,D(turn=100,bend=12,hp=18,hz=0,lx=-.20,ly=-.10,shr=.10),1.4)],[(0,'smile'),(w0,'sad')],((0,'relax','fist'),(h+.04,'relax','open'),(1.5,'relax','relax')),seed=116,walk=lambda t:D(ph=.1+wx(t)*1.2,step=.30 if t>w0+.05 else .0,run=0))
    H=a.b['Lt']+a.b['Ls']+.090*a.b['fk']
    def air(p,t):   # the fist goes down with the stick, lets go, pats it, comes home
        p=dict(p,x=X+1.05*wx(t),y=Y+.75*wx(t));q=Q(t);R=UR(q);ax=R[:,2];r=math.radians(p['turn']);c,s=math.cos(r),math.sin(r)
        off=np.asarray(a.B.at['hands']['r'][1])@FIST*a.b['hk']*a.k if a.B.__dict__.get('at') else np.zeros(3)
        A0=np.array([c*.45+s*.03,s*.45-c*.03,.38+H])*a.k+np.array([X,Y,0]);g0=A0*(1-q)+(UP0+ax*SL)*q;w_=(g0-off-np.array([X,Y,0]))/a.k
        if t>h+.02:e=S01((t-h-.02)/.16);w_=w_+e*np.array([.10,.10,.10+.05*math.sin((t-h)*16)*(t<w0-.1)])
        l=np.array([c*w_[0]+s*w_[1],-s*w_[0]+c*w_[1],w_[2]-H]);b_=S01((t-w0+.12)/.3);l=l*(1-b_)+np.array([.20,-.10,.0])*b_
        return dict(p,rx=l[0],ry=l[1],rz=l[2],rG=tuple(ax) if t<h+.02 else None)
    a.air=air
    def um(t):
        if t>=h:e=math.exp(-(t-h)*6)*math.sin((t-h)*20);return yel(UP0,UR(1.)@ry(4*e),1.05)
        q=Q(t);R=UR(q);c,F=a.B.at['hands']['r'];o=np.asarray(c)+np.asarray(F)@FIST*a.b['hk']*a.k-R[:,2]*SL*q;b_=S01((t-h+.16)/.14);return yel(o*(1-b_)+UP0*b_,R,1.05)
    return LCam('W_kawa',[a],C((0,(-1.55,5.6,1.05),(-3.1,9.1,.88),28,-3),(1.6,(-1.7,5.5,.90),(-3.0,9.1,.86),28,0),(T,(-2.2,5.2,.62),(-2.35,9.4,.92),26,3)),props=lambda t:[j.at(t),um(t)],post=lambda im,t,s:fin(im,t,s),seed=116,hk=.6,rim=.26,blur=1.6,near=6.5)
@shot
def n7(T):   # it turns its head
    j=Jizo(JX,JY,0,8,1.05);h=.75;at0=j.at;a=boy([(0,D(turn=170,hp=20,shr=.10,bend=8,lx=-.18,rx=.18,ly=-.10,ry=-.10))],[(0,'sad')],seed=117,walk=lambda t:D(ph=t*1.2,step=.30,run=0),air=lambda p,t:dict(p,x=-1.6+.5*t,y=11.6+1.0*t))
    def st(t):
        o=at0(t);an=46*S01((t-h)/.55)+(1.2*math.sin(t*70) if h<t<h+.55 else 0);R=rz(an);c_=np.array([JX,JY,0.]);r=[]
        for q in o:
            z=q['v'][:,2].mean()
            if z>.50*1.05:q=dict(q,v=((q['v']-c_)@R.T+c_).astype(np.float32),n=(q['n']@R.T).astype(np.float32),lines=[((l-c_)@R.T+c_,m@R.T,w) for l,m,w in q['lines']])
            r.append(q)
        return r
    return LCam('W_kawa',[a],C((0,(-3.72,7.25,.60),(-3.45,9.2,.74),37,-2),(T,(-3.62,7.5,.60),(-3.45,9.2,.76),41,3)),props=lambda t:[st(t),yel(UP0,UR(1.),1.05)],post=lambda im,t,s:fin(im,t,s,.45),seed=117,hk=.5,rim=.26,blur=3.4,near=2.6)
# ------------------------------------------------------------ the mayor
FAN=['girl','chef','idol','kit','nurse','builder','lulu','sumo','cabbie','priya','rider','amal','tourist','omari','suit','biglen','bex','nico']
def fan(i,x,y,turn,v=1.):   # overjoyed
    n=FAN[i%len(FAN)];f0=2.6+.25*(i%3);ph=i*1.7
    return Hunter(n,[(0,D(turn=turn,hp=-10)),(.7+.1*(i%5),D(ht=(-1)**i*16,hr=6),1.6),(1.7+.1*(i%4),D(ht=(-1)**i*-14,hr=-6),1.6)],[(0,'laugh' if i%3 else 'smile'),(1.2+.1*(i%6),'smile' if i%3 else 'laugh')],((0,'open','open') if i%2 else (0,'fist','fist'),),seed=160+i,up=D(l=(-.34,-.16,.78),r=(.34,-.16,.78)) if i%4 else D(l=(-.12,-.38,.40),r=(.12,-.38,.40)),wob=2.2,air=lambda p,t:dict(p,x=x,y=y,z=.15*max(0,math.sin(t*f0*2+ph))*v,sq=p['sq']+.05*math.sin(t*f0*2+ph+.6)))
def mayor_(K,F,G_=((0,'fist','open'),),**o):return Actor('mayor',K,F,G_,**dict(D(lively=1.1),**o))
PAL.append(('2A2E44','10121E'));BLACKC=len(PAL)-1
@shot
def y1(T):   # everybody loves the mayor
    v=1.15;m=mayor_([(0,D(turn=-6,hp=-4,rx=.40,ry=-.12,rz=.86,lx=-.22,ly=-.16,lz=.0,shr=.0)),(1.5,D(ht=28,turn=8),1.2),(2.6,D(ht=-24,turn=-8,sq=1.03),1.2),(3.4,D(ht=0),1.2)],[(0,'smile'),(1.4,'laugh'),(2.9,'smile')],seed=121,walk=lambda t:D(ph=t*1.05,step=.36,run=0),air=lambda p,t:dict(p,x=0,y=13.6-v*t,rx=p['rx']+.17*math.sin(t*9.5),rz=p['rz']+.03*math.cos(t*19),ray=p['ray']))
    B_=watch([fan(i,(-1)**i*(3.15+.55*((i//2)%2)),6.6+1.05*(i//2)+.3*(i%3),(-1)**i*52) for i in range(16)],lambda t:(0,13.6-v*t))
    return LCam('W_odori',[m]+B_,C((0,(-1.6,4.4,3.2),(0,13,2.2),23,-5),(1.7,(-.7,5.4,.70),(0,12.2,1.65),26,0),(T,(.55,5.9,.62),(0,9.6,1.62),29,4)),props=lambda t:[auto(-.1,18.2,0,turn=0,roll=0,pitch=0,c=BLACKC,sp=0)],post=lambda im,t,s:vig(confetti(im,s,t,170,1),.25),seed=121,hk=.9,rim=.26,blur=1.3,near=11.)
@shot
def y2(T):   # every hand, every baby
    v=1.9;yy=lambda t:16-v*t;m=mayor_([(0,D(turn=62,hp=2,bend=6,lx=-.22,ly=-.1,lz=.0))],[(0,'laugh'),(1.7,'smile'),(2.6,'laugh')],((0,'open','open'),),seed=122,walk=lambda t:D(ph=t*1.6,step=.30,run=0),air=lambda p,t:dict(p,x=1.80,y=yy(t),turn=62+10*math.sin(t*6),rx=.16+.10*math.sin(t*7.2),ry=-.58-.06*math.cos(t*7.2),rz=.16+.10*math.sin(t*14.4),ht=18*math.sin(t*3.6)))
    B_=[fan(i,2.98+.6*(i%2),6.4+.72*i,-78+10*(i%3)) for i in range(15)]
    for i,b in enumerate(B_):
        if i%2==0:b.up=D(l=(-.12,-.56,.10),r=(.12,-.60,.12));b.wob=1.4
    watch(B_,lambda t:(1.80,yy(t)))
    return LCam('W_odori',[m]+B_,lambda t:(np.array([-.35+.3*S01(t/T),yy(t)-3.7+.25*t,1.18]),np.array([2.05,yy(t)+.15,1.40]),30.+3*t/T,-3+5*t/T),post=lambda im,t,s:vig(confetti(im,s,t,110,2),.25),seed=122,hk=1.2,rim=.26,blur=1.3,near=6.)
IX,IY=0.,7.2
def wet_(K,F,seed,**o):return boy([(0,D(turn=180,bend=9,hp=6,shr=.10,lx=-.18,rx=.18,ly=-.14,ry=-.14,lz=.02,rz=.02))]+list(K),F,((0,'fist','fist'),),seed=seed,**dict(D(air=P(IX,IY),lively=1.1),**o))
def hush(i,x,y,turn):   # the crowd, waiting to be told
    return Hunter(FAN[i%len(FAN)],[(0,D(turn=turn,hp=4,lx=-.12,rx=.12,ly=-.32,ry=-.32,lz=.12,rz=.12))],[(0,'smile')],((0,'fist','fist'),),seed=180+i,air=P(x,y),lively=.5)
@shot
def y3(T):   # he stops when he sees you
    h=.62;v=1.5;a=wet_([(.8,D(ht=0,hp=-12,shr=.13),1.6)],[(0,'worry')],123);ym=lambda t:12.6-v*min(t,h);m=mayor_([(0,D(turn=30,ht=20,rx=.40,ry=-.12,rz=.80,lx=-.22,lz=0)),(h,D(turn=8,ht=-4,rz=.72,sq=.97),2.6),(1.0,D(turn=0,ht=0,hr=10,hp=-2,rx=.26,ry=-.12,rz=.05,sq=1.),1.1)],[(0,'laugh'),(h,'calm'),(1.05,'smile')],seed=124,walk=lambda t:D(ph=ym(0)*.9-ym(t)*.9,step=.34 if t<h else .01,run=0),air=lambda p,t:dict(p,x=.2*(1-S01(t/h)),y=ym(t)))
    B_=watch([fan(i,(-1)**i*(3.15+.5*((i//2)%2)),8.4+1.2*(i//2),(-1)**i*60,.6) for i in range(12)],lambda t:(.1,ym(t)))
    return LCam('W_odori',[a,m]+B_,C((0,(.86,4.7,1.46),(.16,12,1.45),29,3),(T,(.78,5.1,1.40),(.16,12,1.45),35,-2)),post=lambda im,t,s:vig(confetti(im,s,t,60,3),.35),seed=123,hk=.7,rim=.28,blur=1.4,near=8.5)
def lean_in(t0,K,F,seed,**o):return mayor_([(0,D(turn=0,bend=30,hp=-16,hz=-.05,lx=-.26,ly=-.10,lz=.02,rx=.24,ry=-.30,rz=.10))]+K,F,((0,'relax','open'),),seed=seed,air=P(.0,8.32),**o)
@shot
def y4(T):   # who do you belong to
    a=wet_([(0,D(hp=-22)),(.9,D(ht=8,shr=.15),1.2)],[(0,'worry')],125);m=lean_in(0,[(.5,D(hr=9),1.1),(1.3,D(hr=-5,hp=-12,ry=-.36,rz=.16),1.2)],[(0,'smile'),(1.7,'smile')],126,talk=[(.15,talk('mayor2',.16,1.85))]);B_=watch([hush(i,(-1)**i*(1.5+.62*(i//2)),10.6+.35*(i%3)+.5*(i//4),(-1)**i*14) for i in range(10)],lambda t:(0,8.3))
    return LCam('W_odori',[a,m]+B_,C((0,(1.62,5.45,1.44),(.05,8.3,1.44),32,-5),(T,(1.50,5.7,1.42),(.04,8.3,1.48),37,-1)),post=lambda im,t,s:vig(confetti(im,s,t,34,4),.4),seed=125,hk=.6,rim=.28,blur=1.6,near=3.4)
@shot
def y5(T):   # nobody
    a=boy([(0,D(turn=180,hp=-12,bend=6,shr=.10,lx=-.20,rx=.20,ly=-.12,ry=-.12)),(.22,D(shr=.17,hp=-2,hr=8,lx=-.27,rx=.27,lz=.05,rz=.05),2.6),(.62,D(shr=.08,hp=16,hr=0),1.8)],[(0,'worry'),(.7,'sad')],((0,'relax','relax'),),talk=[(.12,talk('inky2',.40,1.12))],seed=127,air=P(IX,IY));B_=watch([hush(i+4,(-1)**i*(3.1+.55*(i//2%2)),6.4-1.15*(i//2),(-1)**i*70) for i in range(14)],lambda t:(0,8.6))
    return LCam('W_odori',[a]+B_,C((0,(-.42,9.55,1.42),(.02,7.2,1.30),32,2),(T,(-.32,9.4,1.40),(.02,7.2,1.36),34,0)),key=lambda t:((1.6,10.2,3.0),(0,7.2,1.1),22,9,(.30,.28,.24)),post=lambda im,t,s:vig(confetti(im,s,t,26,5),.4),seed=126,hk=.6,rim=.30,blur=2.2,near=3.6)
@shot
def y6(T):   # nobody would miss you, then
    m=lean_in(0,[(0,D(hp=-14)),(.9,D(hr=14,hp=-10,sq=1.02),.8)],[(0,'smile'),(1.45,'greedy')],128,talk=[(.12,talk('mayor2',3.36,4.86))]);B_=watch([hush(i,(-1)**i*(1.15+.56*(i//2)),9.8+.4*(i%3)+.5*(i//4),(-1)**i*8) for i in range(12)],lambda t:(0,8.0))
    return LCam('W_odori',[m]+B_,C((0,(.14,6.35,1.10),(.0,8.2,1.60),38,-3),(T,(.03,6.65,1.14),(.0,8.2,1.62),44,4)),key=lambda t:((0,6.6,.55),(0,8.3,1.5),30,7,tuple(np.array((.42,.30,.26))*S01((t-.6)/.8))),post=lambda im,t,s:vig(confetti(im,s,t,18,6)*np.array([1-.16*S01((t-.7)/.9),1-.24*S01((t-.7)/.9),1-.20*S01((t-.7)/.9)]),.45+.5*S01((t-.6)/.9)),seed=127,hk=.5,rim=.28,blur=2.2,near=2.6)
# ------------------------------------------------------------ the red room
@shot
def r0(T):   # the kindest thing anybody has ever done
    v=1.12;ym=lambda t:2.6+v*t
    a=boy([(0,D(turn=180,hp=-20,shr=.05,lx=-.16,rx=.16,ly=-.12,ry=-.12)),(1.3,D(ht=30,hp=-26),1.),(2.6,D(ht=-34,hp=-14),1.)],[(0,'wow')],((0,'relax','relax'),),seed=141,walk=lambda t:D(ph=.3+t*1.35,step=.27,run=0),air=lambda p,t:dict(p,x=-.50,y=ym(t)-.05))
    m=mayor_([(0,D(turn=180,hp=2,lx=-.20,ly=-.08,lz=.0)),(1.2,D(ht=-24),1.),(2.9,D(ht=10),1.)],[(0,'smile')],((0,'fist','open'),),seed=142,walk=lambda t:D(ph=t*1.0,step=.33,run=0))
    def air(p,t):
        p=dict(p,x=.18,y=ym(t));x,y,z=aim((p['x'],p['y']),180,m.b,(-.36,ym(t)+.02,1.30));return dict(p,rx=x,ry=y,rz=z)
    m.air=air
    return LCam('W_yakata',[a,m],C((0,(-3.6,-9.6,.75),(.7,10,7.4),24,-5),(T,(-1.5,-5.6,1.0),(.3,10,5.2),24,1)),props=lambda t:[auto(4.6,.2,0,turn=70,roll=0,pitch=0,c=BLACKC,sp=0)],key=lambda t:((3.2,-3.,2.6),(-.2,ym(t),1.0),24,16,(.40,.42,.50)),post=lambda im,t,s:fin(im,t,s,.5),seed=130,hk=.6,rim=.42)
@shot
def r1(T):   # his house is full of pictures
    a=boy([(0,D(turn=180,ht=34,hp=-22,shr=.06)),(1.3,D(ht=-38,hp=-30),.9),(2.6,D(ht=20,hp=-34,tw=8),.9)],[(0,'wow'),(2.0,'worry')],((0,'relax','relax'),),seed=131,walk=lambda t:D(ph=t*1.0,step=.27 if t<3.3 else .02,run=0),air=lambda p,t:dict(p,x=0,y=-7+.95*min(t,3.4)))
    return LCam('W_faces',[a],C((0,(1.2,-11.6,.55),(0,4,3.6),21,4),(2.,(.6,-11.8,2.6),(0,4,3.3),20,0),(T,(-.4,-12.6,5.6),(0,4,2.7),19,-3)),post=lambda im,t,s:fin(im,t,s,.45),seed=131,hk=.6,rim=.34)
@shot
def r2(T):   # it's warm
    X=-12.02;h=.72;tg=lambda t:(-12.72,.30+.0*t,1.36);a=boy([(0,D(turn=-90,hp=-8,ht=-6,lx=-.2,lz=.0)),(h,D(bend=5),1.2),(2.0,D(sq=.96,shr=.06,hp=-2),2.4),(2.95,D(bend=-14,sq=1.05,shr=.12,hp=-10,lx=-.36,ly=-.10,lz=.30),3.)],[(0,'calm'),(2.0,'worry'),(2.95,'shock')],((0,'relax','open'),),seed=132,air=lambda p,t:dict(p,x=X+.34*E3_((t-2.95)/.25),y=.10))
    b0=a.air
    def air(p,t):
        p=b0(p,t);u=S01((t-.30)/.45)*(1-E3_((t-2.95)/.16));x,y,z=aim((p['x'],p['y']),p['turn'],a.b,tg(t));q=(.24,-.16,.34) if t>2.6 else (.22,-.12,.02);return dict(p,rx=x*u+q[0]*(1-u),ry=y*u+q[1]*(1-u),rz=z*u+q[2]*(1-u))
    a.air=air;pu=lambda t:max(0,math.sin((t-1.0)*7.2))**4 if t>1.0 else 0
    return LCam('W_faces',[a],C((0,(-10.4,-2.7,1.55),(-12.25,.25,1.42),27,-3),(1.8,(-10.9,-2.3,1.48),(-12.35,.25,1.42),32,0),(T,(-11.0,-2.1,1.46),(-12.25,.25,1.42),32,4)),lights=lambda t:[(-12.3,.3,1.45,1.5+.35*pu(t),'FF5A4A')] if t>1.0 else [],post=lambda im,t,s:fin(im,t,s,.5),seed=132,hk=.5,rim=.34)
@shot
def r3(T):   # I'm bored of it
    m=Actor('mayor0',[(0,D(turn=196,hp=6,rx=.14,ry=-.34,rz=.40,lx=-.24,lz=.0,bend=2)),(.7,D(rx=.22,ry=-.46,rz=.62,sq=1.02),1.2),(1.9,D(turn=120,ht=-30),.7),(3.0,D(turn=40,ht=-34,rx=.34,ry=-.30,rz=.42,hp=-4),.65),(3.8,D(turn=16,ht=-12,hr=16),.9)],[(0,'calm')],((0,'relax','fist'),),seed=133,air=P(.25,7.3),lively=.7)
    a=boy([(0,D(turn=196,hp=-6,shr=.12,lx=-.22,rx=.22,ly=-.16,ry=-.16,lz=.12,rz=.12,ht=6)),(3.2,D(sq=1.06,shr=.17,bend=-10),2.4)],[(0,'scared')],((0,'fist','fist'),),seed=134,air=P(-.92,1.9),lively=1.3)
    return LCam('W_faces',[a,m],C((0,(-.05,-.35,1.52),(.05,7.4,1.62),29,2),(2.2,(.22,.6,1.50),(.18,7.3,1.62),34,0),(3.3,(.34,3.6,1.52),(.22,7.3,1.62),36,-1),(T,(.36,4.5,1.52),(.24,7.3,1.64),38,-3)),key=lambda t:((0,11.6,3.0),(0,6,1.2),34,12,(.85,.62,.34)),post=lambda im,t,s:fin(im,t,s,.6),seed=133,hk=.5,rim=.5)
@shot
def r4(T):   # there's a frame for you
    a=boy([(0,D(turn=168,hp=-4,shr=.10,ht=-10,lx=-.22,rx=.22,ly=-.16,ry=-.16,lz=.10,rz=.10)),(.42,D(ht=-22,sq=1.08,bend=-10,shr=.16,lx=-.42,rx=.42,lz=.44,rz=.44,hp=-10),3.2)],[(0,'worry'),(.42,'shock')],((0,'fist','fist'),(.42,'open','open')),talk=[(.10,talk('inky2',2.10,3.4))],seed=135,air=P(-.92,1.9))
    return LCam('W_faces',[a],jolt(C((0,(2.75,4.55,1.05),(-1.05,1.80,1.20),38,-4),(T,(2.15,4.15,1.05),(-1.00,1.84,1.20),42,3)),[(.44,.05)]),key=lambda t:((1.2,6.4,2.6),(-.92,1.9,1.1),20,9,(1.05,.92,.78)),post=lambda im,t,s:fin(im,t,s,.5),seed=134,hk=.7,rim=.34)
@shot
def r5(T):   # you leave through the window
    h=.22;G0=10.2;tl=1.71;z=lambda t:max(0.,8.0+2.2*(t-h)-.5*G0*(t-h)**2);y=lambda t:10.2-6.2*(min(t,tl)-h)-2.2*max(0,t-tl)
    a=boy([(0,D(turn=6,bend=26,hp=-20,lx=-.46,rx=.50,ly=-.40,ry=-.46,lz=.70,rz=.62)),(.75,D(bend=-6,lx=-.55,rx=.55,ly=.05,ry=.05,lz=.40,rz=.56,hp=4),1.8),(1.25,D(bend=20,hp=24),2.),(tl-.02,D(bend=44,hz=-.44,sq=.80,hp=-6,lx=-.55,rx=.55,ly=-.10,ry=-.10,lz=.10,rz=.10),4.),(tl+.16,D(bend=24,hz=-.10,sq=1.05,hp=-14,lx=-.3,rx=.3,lz=.1,rz=.1),2.2)],[(0,D(name='scared',eh=-1.)),(.6,'shock')],((0,'open','open'),),seed=136,air=lambda p,t:dict(p,x=.0+.5*(t-h),y=y(t),z=(z(t) if t>h else -30),**(dict(lean=p['lean']+14*math.sin(t*4),lax=-.18,rax=.20,lay=.42*math.sin(t*15),ray=-.42*math.sin(t*15),laz=.16,raz=.10,lap=-30,rap=-30) if t<tl-.03 else {})),lively=1.6)
    sh=[Shards((985,520),46,900,(8,46),7,h,900,1.6,('FF4A5A','FF8A8A','FFD0C8','B81C36','FFFFFF'),(110,110))]
    def cam(t):
        q=max(0,t-h);u=S01((t-h+.05)/.45);p=np.array([.5*q,y(max(t,h)),z(max(t,h))+.85]);return np.array([-3.4+1.0*t,-3.4-1.2*S01((t-.9)/.8),1.3]),np.array([0,10.5,8.6])*(1-u)+p*u,36.-8*S01((t-.7)/.9),4-6*t
    def post(im,t,s):
        q=pj(s,(0,10.5,8.6))[0]
        def f(c):
            if t>h+.07:   # the hole he left
                r=np.random.default_rng(4);P_=[pj(s,(1.62*math.cos(v)*(.62 if i%2 else 1.)*r.uniform(.85,1.),10.45,8.6+1.62*math.sin(v)*(.62 if i%2 else 1.)*r.uniform(.85,1.))) for i,v in enumerate(np.linspace(0,6.283,22,endpoint=False))]
                if all(z is not None for z in P_) and (a.B.at['head'][1][2]<6.2 or a.B.at['head'][1][0]>9 or 1):
                    o=poly([z[0] for z in P_]);hd=pj(s,np.asarray(a.B.at['head'][1]));c.save();
                    if hd is not None:c.clipPath(ell(*hd[0],1500/hd[1]*s.l/24,2300/hd[1]*s.l/24),skia.ClipOp.kDifference,True)
                    c.drawPath(o,fillp('3A0A20'));c.drawPath(o,strk('12163A',5));c.restore()
            [k(c,t) for k in sh];burst(c,q,t-h,300,22,'FFE0D8',.2) if 0<=t-h<.2 else None;splash(c,s,(.5*(tl-h),y(tl),.02),t-tl,1.7,16,3,.42)
        return vig(over(hot(im,k=.5),f),.35)
    return LCam('W_yakata',[a],jolt(cam,[(h,.12)]),post=post,seed=136,hk=1.0,rim=.42)
@shot
def r6(T):   # you leave a shoe
    import copy;b=boy([(0,D())],[(0,'calm')],seed=1);S_=[]
    for i,q in enumerate(b.b['foot']):   # an empty shoe: the ankle is cut open
        q=copy.copy(q);q.v=q.v.copy();kz=q.v[:,2].max()
        if i==0:TOP=kz*.36;q.v[:,2]=np.minimum(q.v[:,2],TOP);kr=np.abs(q.v[q.v[:,2]>TOP-1e-5]);RX=kr[:,0].max();yy=q.v[q.v[:,2]>TOP-1e-5][:,1];Y0,Y1=yy.min(),yy.max()
        S_.append(q)
    m=Actor('mayor0',[(0,D(turn=-14,hp=30,bend=6))],[(0,'calm')],((0,'relax','relax'),),seed=137,walk=lambda t:D(ph=.05+S01((t-.45)/.75)*.9,step=.30 if .45<t<1.2 else .01,run=0),air=lambda p,t:dict(p,x=.75,y=2.75-.95*S01((t-.45)/.75)))
    def shoe(t):r=26*math.exp(-t*2.6)*math.cos(t*13);return [put(q,rz(-58)@ry(r),A(0.,.55,.115+.0012*abs(r)),1.12) for q in S_]
    g=np.random.default_rng(3);SG=[(g.uniform(-1.3,1.6),g.uniform(-.5,2.4),g.uniform(.03,.11),g.uniform(0,6.28)) for _ in range(34)]
    def gl(im,t,s):
        def f(c):
            for x,y,r,an in SG:
                P_=[pj(s,(x+r*math.cos(an+q),y+r*math.sin(an+q)*1.2,.02)) for q in(0,1.9,4.1)]
                if all(p is not None for p in P_):o=poly([p[0] for p in P_]);c.drawPath(o,fillp('FF9AA4',.85));c.drawPath(o,strk('4A0E2A',2.2))
        def hole(c):
            r=26*math.exp(-t*2.6)*math.cos(t*13);M=rz(-58)@ry(r);o=A(0.,.55,.115+.0012*abs(r));E=lambda kx,ky,dz=0.,dy=0.,n=40:[pj(s,o+1.12*(M@np.array([RX*kx*math.cos(a),(Y0+Y1)/2+dy+(Y1-Y0)/2*ky*math.sin(a),TOP+dz])))[0] for a in np.linspace(0,2*math.pi,n,endpoint=False)]
            c.drawPath(poly(E(.97,.97)),fillp('F4F0FF'));c.drawPath(poly(E(.97,.97)),strk('17102A',5));c.drawPath(poly(E(.74,.78)),fillp('4A2038'));c.drawPath(poly(E(.74,.78)),strk('17102A',4));c.drawPath(poly(E(.62,.40,0.,(Y1-Y0)*.14)),fillp('7A2A44'))
            for i in range(3):
                y=Y0-.020-.024*i;z=TOP-.010-.0145*i;P_=[pj(s,o+1.12*(M@np.array([x,y+dy,z+.004*(1-abs(x)/.03)])))[0] for x,dy in((-.030,.006),(0,-.002),(.030,.006))];pb=skia.Path();pb.moveTo(*P_[0]);pb.lineTo(*P_[1]);pb.lineTo(*P_[2]);c.drawPath(pb,strk('17102A',15));c.drawPath(pb,strk('E4344E',8.5))
        return fin(over(over(im,f),hole),t,s,.55)
    return LCam('W_faces',[m],C((0,(-.72,-1.05,.34),(.08,.8,.24),34,-4),(T,(-.55,-.80,.30),(.14,.9,.30),36,2)),props=lambda t:[shoe(t)],pre=gl if 0 else None,post=gl,seed=137,hk=.5,rim=.34)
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
                im=f.frame(i/FPS) if n=='tt' else grade(rain(f.frame(i/FPS),n,i/FPS,1,1),n);(gc.collect(),TRIM(0)) if m%12==0 else None;cv2.imwrite(f'{OUT}/{n}_{i:03d}.jpg',(im[...,::-1]*255).clip(0,255).astype(np.uint8),[1,97]);m+=1
            print(n,m,round((time.time()-t0)/max(1,m),2),flush=True)
        except Exception as e:
            import traceback;print(n,'ERR',traceback.format_exc()[-600:],flush=True)
            if STEP==1:raise
