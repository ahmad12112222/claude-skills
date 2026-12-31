"""CLIP ONE: THE LAMP.   one.py plate DIR SAMPLES p1 p2..  |  one.py people DIR k n step threads [scale]  |  finish in one_end.py"""
import os as _o,sys as _s
if len(_s.argv)>2 and _s.argv[1:3]==["people","cf1"] and not _o.path.exists("GO"):_s.exit("held")
import sys,re,subprocess,os,math
exec(open('clip.py').read().split("def dad(t,lh")[0].split("import cv2\n")[1].replace("K_=1.08","K_=1.05")) if 0 else None
from sets import *
import time
FPS=25;K_=1.05;W,H=int(1920*K_),int(1080*K_)
def back(x,o=1.3):x=min(1,max(0,x));return 1+(o+1)*(x-1)**3+o*(x-1)**2
def key(t,L):
    v=np.asarray(L[0][1],float)
    for T,q,d in L[1:]:
        if t>=T:v=v+(np.asarray(q,float)-v)*back((t-T)/max(d,.01))
    return v
_e={}
def env(f):
    if f not in _e:x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/{f}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(x)//160;r=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1));r=np.convolve(r,np.ones(4)/4,'same');_e[f]=r/np.percentile(r[r>.01],90)
    return _e[f]
def say(f,a,b,mc=.6,at=0.,off=.0):   # (voice, from, to) starting at `at` seconds into the shot
    def g(t):
        t=t-at
        if not 0<=t<b-a:return (0.,1.,mc)
        r=env(f);e=float(r[min(int((a+t)*100),len(r)-1)]);j=int(t*9);return (min(1.05,e*(.85,.6,.95,.75)[j%4]),(1.05,.72,1.15,.85,1.0,.62)[j%6],mc)
    return g
KEYS=lambda v:isinstance(v,list) and v and isinstance(v[0],tuple) and len(v[0])==3
def val(v,t,vec=0):
    if callable(v):return v(t)
    if KEYS(v):q=key(t,v);return tuple(q) if q.ndim else float(q)
    if isinstance(v,list):   # (time, word) pairs: hold until the next
        r=v[0][1]
        for a,b in v:r=b if t>=a else r
        return r
    return v
def who(t,o,pos,turn,H_,face={},pose={},seed=0,bl=(),**k):   # somebody alive: breathes, sways, blinks
    n=lambda f,s:math.sin(t*f+seed*1.7+s);F={q:val(v,t) for q,v in face.items()};P={q:val(v,t) for q,v in pose.items()}
    if any(0<=t-q<.19 for q in bl) and not isinstance(F.get('eyes'),str) :F['eyes']=-9 if any(.03<=t-q<.15 for q in bl) else F.get('eyes',.4)
    a=Person.AGES[o.get('age','man')];b=.0022*n(3.0,0);P['hip']=tuple(A(*P.get('hip',(0,0,a['hz'])))+A(0,0,b));g=o.get('build',1.);T=a['nz']-a['hz'];kt=T/.28;sz=a['nz']-.044*kt;hx=a['sh']*g+a['arm']*.5+.004
    for h,s_ in(('lh',-1),('rh',1)):P[h]=tuple(A(*P.get(h,(s_*hx,-.022,sz-a['arm']*1.90)))+A(0,0,b*1.4))
    P['yaw']=P.get('yaw',0)+1.3*n(1.6,0);P['pitch']=P.get('pitch',0)+.9*n(2.2,1);P['roll']=P.get('roll',0)+.8*n(1.3,2);o=dict(o,**k)
    if o.get('hair')=='drop':o['sway']=val(o.get('sway',0.),t)+.06*n(2.6,.5)
    return Person(val(pos,t),val(turn,t),H_,line=.0062+.0032*(1.74-H_),**o,face=F,pose=P)
CX,CY=.15,.30;BABY=dict(INKU,age='baby',topc='E2263C',logo='F6F3FA');BC=dict(D='4A2C20',M='3C1C38',G='A9A4BC',P='3A2018')
def cot(hold=0):
    S=bpy.context.scene;a=set(S.objects);cx,cy=CX,CY;cw=mat('F4F1EA',.4,.05,.05,10,coat=.2);[box((cx+p*.46,cy+q*.27,.42),(.026,.026,.42),cw,.008) for p in(-1,1) for q in(-1,1)];[box((cx,cy+q*.27,z),(.46,.018,.026),cw,.008) for q in(-1,1) for z in(.36,.74)];[box((cx+p*.46,cy,z),(.018,.27,.026),cw,.008) for p in(-1,1) for z in(.36,.74)];[box((cx-.40+.08*i,cy+q*.27,.55),(.010,.010,.18),cw,.003) for i in range(11) for q in(-1,1)];[box((cx+p*.46,cy-.20+.08*i,.55),(.010,.010,.18),cw,.003) for i in range(6) for p in(-1,1)];rb((cx,cy,.43),(.43,.24,.06),.05,mat('F6EAD2',.9,.05,.2,50));rb((cx,cy-.02,.49),(.42,.23,.035),.03,mat('F2C14E',.9,.08,.3,50))
    if hold:
        for o in S.objects:
            if o not in a:o.is_holdout=True
def baby(t,**k):k.setdefault('pos',(CX+.02,CY+.03,.50));return who(t,BABY,k.pop('pos'),k.pop('turn',6),.60,seed=3,**k)
LP=(1.40,1.42,0)
def shade(c,tilt=0,ry=0,on=1):
    pr=[(.47,0),(.27,.60)];a=np.linspace(0,2*math.pi,56,endpoint=False);R=Ry(ry)@Rx(tilt);Z=np.linspace(0,1,9);v=np.array([[((.47-.20*z)*math.cos(q),(.47-.20*z)*math.sin(q),.60*z) for q in a] for z in Z]).reshape(-1,3);N=v*A(1,1,0);N/=np.linalg.norm(N,axis=1)[:,None];N[:,2]=.3;N/=np.linalg.norm(N,axis=1)[:,None];f=[(i*56+j,i*56+(j+1)%56,(i+1)*56+(j+1)%56,(i+1)*56+j) for i in range(8) for j in range(56)]
    W_=lambda q:q@R.T+A(*c);obj(W_(v),f,toon('FFE9A8','E9B964',cut=-.1),smooth=1,toonish=1);h=obj(W_(v+N*.0125),f,linem(),smooth=1,toonish=1);h.visible_shadow=False
    for z,w in((0,.0),(1,.0)):q=np.array([((.47-.20*z)*1.004*math.cos(b),(.47-.20*z)*1.004*math.sin(b),.60*z) for b in np.linspace(0,2*math.pi,57)]);v2,f2=tubev(W_(q),.013,8);obj(v2,f2,flatm('C98A2E' if z==0 else NAVY),toonish=1)
def lamp(t,pose={},face=None,dx=0,dz=0,tilt=0,ry=0,cover=1,**k):
    p=who(t,DAD,A(*LP)+A(dx,0,0),-4,1.74,face or dict(eyes='shut',mouth='flat',bc=BC['D']),dict(dict(lf=(-.046,0,0),rf=(.046,0,0),lh=(-.150,-.012,.372),rh=(.150,-.012,.372)),**pose),seed=9,**k);h=p.w(p.hc)
    if cover:shade(h+A(0,0,-.15+val(dz,t)),val(tilt,t),val(ry,t)+val(pose.get('roll',0),t)*1.)
    return h
MP,LEP,GP,PP=(-.62,1.02,0),(-1.42,.78,0),(.24,1.32,0),(.98,.42,0)
mum=lambda t,**k:who(t,MUM,k.pop('pos',MP),k.pop('turn',22),1.66,dict(dict(lash=1,bc=BC['M'],eyes='happy',mouth='smile'),**k.pop('face',{})),k.pop('pose',{}),seed=1,**k)
len_=lambda t,**k:who(t,LEN,k.pop('pos',LEP),k.pop('turn',38),1.72,dict(dict(bc=BC['G'],eyes='happy',mouth='smile'),**k.pop('face',{})),k.pop('pose',{}),seed=2,**k)
gran=lambda t,**k:who(t,GRAN,k.pop('pos',GP),k.pop('turn',-2),1.50,dict(dict(bc=BC['G'],lash=1,eyes=.5,mouth='smile'),**k.pop('face',{})),k.pop('pose',{}),seed=4,**k)
pip=lambda t,**k:who(t,PIP,k.pop('pos',PP),k.pop('turn',-44),1.02,dict(dict(bc=BC['P'],eyes=.7,mouth='smile'),**k.pop('face',{})),k.pop('pose',{}),seed=5,**k)
CL=dict(lh=(-.050,-.125,.50),rh=(.050,-.125,.50),le=(-1,.2,-.7),re=(1,.2,-.7),lhk='fist',rhk='fist')   # hands clasped
BP,NP,SP_=(-2.10,.70,0),(-1.03,.22,0),(-.24,1.62,0)
bee=lambda t,**k:who(t,BEE,k.pop('pos',BP),k.pop('turn',52),1.66,dict(dict(bc='2A1820',lash=1,eyes=.7,mouth='smile',look=(.4,-.1)),**k.pop('face',{})),k.pop('pose',{}),seed=6,**k)
nico=lambda t,**k:who(t,NICO,k.pop('pos',NP),k.pop('turn',58),1.06,dict(dict(bc='A84420',eyes=.9,mouth='smile',look=(.4,.1)),**k.pop('face',{})),k.pop('pose',{}),seed=7,**k)
stan=lambda t,**k:who(t,STAN,k.pop('pos',SP_),k.pop('turn',12),1.70,dict(dict(bc='77708C',eyes=.4,mouth='smile',look=(.2,-.3)),**k.pop('face',{})),k.pop('pose',{}),seed=8,**k)
def fam(t,c=0):
    bee(t,face=dict(mouth='laugh',eyes='happy'),pose=dict(rhk='open',rh=[(0,(.20,-.06,.60),0),(.2,(.235,-.06,.60),.12),(.36,(.19,-.06,.62),.12),(.52,(.235,-.06,.60),.12),(.68,(.19,-.06,.62),.12),(.84,(.235,-.06,.60),.12)],re=(1,.3,-.6)));nico(t,pose=dict(hip=[(0,(0,0,.262),0),(.5,(0,0,.300),.10),(.62,(0,0,.262),.12)],lhk='open',lh=(-.19,-.06,.42),le=(-1,.3,-.5)),face=dict(mouth='laugh'));stan(t,pose=dict(pitch=8))
    mum(t,face=dict(mouth='laugh'),pose=dict(CL,pitch=[(0,12,0),(.3,16,.4),(1.1,10,.4)],lean=5));len_(t,pose=dict(pitch=12,lean=6));gran(t,face=dict(look=(0,-.5)),pose=dict(pitch=14,lean=4));pip(t,face=dict(look=(-.3,-.1)))
# ------------------------------------------------------------------ the shots
def a1(t):fam(t);baby(t,face=dict(eyes=.9,mouth='flat',look=(0,.1)),bl=(.9,));lamp(t)
def a2(t):baby(t,face=dict(eyes=[(0,.95,0),(.95,.5,.2)],mouth='flat',look=[(0,(-.7,.3),0),(.42,(.7,.3),.12),(.95,(0,.1),.12)],brow=[(0,.6,0),(.95,0,.2)]),pose=dict(yaw=[(0,-16,0),(.40,18,.28),(.93,0,.28)],pitch=-6),sway=[(0,0,0),(.44,-.6,.14),(.62,.4,.2),(.95,-.4,.14),(1.1,0,.25)],bl=(.38,.92))
def a3(t):baby(t,turn=-20,face=dict(eyes=.5,mouth='flat',look=(-.2,0)),pose=dict(yaw=[(0,0,0),(.55,40,.40)]),sway=[(0,0,0),(.58,-.7,.15),(.8,.4,.25)],bl=(.45,));lamp(t,pose=dict(roll=[(0,0,0),(.95,-5,.35)]),dx=0)
def a4(t):
    L=lambda x,h:[(0,h[0],0),(x,h[1],.42)]
    mum(t,pos=(-.10,1.14,0),turn=4,face=dict(mouth=[(0,'smile'),(.5,'laugh')],eyes=[(0,'wide'),(.6,'happy')],look=(0,-.3)),pose=dict(CL,lean=L(.05,(2,17)),pitch=L(.05,(8,20))));len_(t,pos=(-.72,1.05,0),turn=26,face=dict(eyes='happy',mouth=[(0,'smile'),(1.0,'laugh')]),pose=dict(lean=L(.25,(2,16)),pitch=L(.25,(4,18))));gran(t,pos=(.58,1.12,0),turn=-20,face=dict(eyes=[(0,'wide'),(1.1,.5)],mouth='smile',look=(-.1,-.4)),pose=dict(lean=L(.15,(2,16)),pitch=L(.15,(6,18))))
def a5(t):pip(t,turn=-20,face=dict(eyes=[(0,1.,0),(.8,.6,.2)],mouth=[(0,'smile'),(.35,'laugh'),(1.05,'smile')],look=(-.4,-.1),brow=.5),pose=dict(rhk='open',rh=[(0,(.18,-.05,.42),0),(.18,(.205,-.06,.62),.26),(.42,(.235,-.06,.60),.14),(.58,(.185,-.06,.62),.14),(.74,(.235,-.06,.60),.14),(.9,(.195,-.06,.60),.2)],re=(1,.3,-.6),roll=[(0,0,0),(.2,8,.3)]),bl=(1.12,))
def a6(t):bee(t,face=dict(mouth=[(0,'smile'),(1.2,'laugh')]));len_(t,turn=14,face=dict(eyes=[(0,'happy'),(.62,'wide'),(1.5,'happy')],mouth=say('len',.18,2.41,1.,.05),brow=[(0,.6,0),(.6,1.1,.2)],look=(.4,-.2)),pose=dict(rh=[(0,(.10,-.12,.50),0),(1.15,(.092,-.190,.800),.24)],re=(1,.1,-.25),rhk=[(0,'fist'),(1.15,'point')],roll=[(0,-5,0),(.6,5,.35)],pitch=[(0,8,0),(.6,2,.3),(1.08,15,.26)]))
def a7(t):stan(t,face=dict(eyes=[(0,.4,0),(1.2,.7,.2)]));gran(t,face=dict(eyes=[(0,.5,0),(.1,.25,.2),(1.45,.55,.2)],brow=[(0,0,0),(1.2,.8,.25)],mouth=say('gran',.24,2.15,-.2,.04),look=[(0,(0,-.5),0),(.55,(0,-.5),.1),(1.18,(-.75,.1),.12)]),pose=dict(CL,yaw=[(0,0,0),(1.15,-24,.3)],pitch=[(0,14,0),(.5,17,.2),(1.15,4,.3)]))
def a8(t):bee(t,face=dict(eyes='happy',mouth='laugh'),pose=dict(pitch=[(0,-6,0),(.2,4,.12),(.36,-6,.12),(.52,4,.12),(.7,-4,.12)]));len_(t,turn=14,face=dict(eyes=[(0,.9,0),(.25,.5,.2)],brow=[(0,.6,0),(.25,.9,.2)],ang=[(0,0,0),(.25,-22,.2)],mouth=[(0,'smile'),(.22,(0.,.8,-1.2))],look=[(0,(.5,0),0),(.4,(0,-.6),.12)]),pose=dict(rh=(.092,-.190,.800),re=(1,.1,-.25),rhk='point',pitch=[(0,15,0),(.4,20,.3)]))
def a9(t):baby(t,face=dict(eyes=[(0,.45,0),(.72,.62,.15)],mouth='flat',look=[(0,(-.2,.2),0),(.66,(.95,.0),.14)]),pose=dict(yaw=[(0,-6,0),(.78,24,.35)]),sway=[(0,0,0),(.82,-.6,.14),(1.0,.3,.2)],bl=(.60,))
def b1(t):lamp(t,pose=dict(roll=[(0,0,0),(.9,3,.4)]))
def b2(t):baby(t,face=dict(eyes=[(0,.6,0),(.15,.12,.3)],brow=[(0,.2,0),(.15,-.4,.3)],ang=[(0,0,0),(.15,12,.3)],mouth='flat',look=(.6,.05)),pose=dict(yaw=[(0,16,0),(.9,20,.3)],roll=[(0,0,0),(.15,11,.45),(.85,-9,.4)]),sway=[(0,0,0),(.2,.5,.2),(.9,-.7,.2),(1.1,0,.2)])
def b3(t):lamp(t,pose=dict(rfp=[(0,0,0),(1.05,22,.10),(1.17,0,.08),(1.32,22,.10),(1.44,0,.08),(1.60,22,.10),(1.72,0,.08)]))
def b4(t):baby(t,face=dict(eyes=[(0,.6,0),(.05,.8,.1)] if t<.18 else 'happy',mouth=[(0,'smile'),(.18,'laugh')],brow=.6),pose=dict(yaw=16,pitch=[(0,0,0),(.18,-12,.16),(.36,-4,.12),(.50,-12,.12),(.66,-4,.12),(.8,-10,.12)],lh=[(0,(-.16,-.03,.26),0),(.16,(-.22,-.06,.52),.2)],rh=[(0,(.16,-.03,.26),0),(.16,(.22,-.06,.52),.2)],lhk='open',rhk='open',le=(-1,.2,-.4),re=(1,.2,-.4)),sway=[(0,0,0),(.2,-.7,.1),(.36,.4,.12),(.52,-.6,.12),(.7,.3,.12)])
def b5(t):q=.0035*math.sin(t*46)*(t>.10)*math.exp(-max(0,t-.6)*2);lamp(t,pose=dict(hip=[(0,(0,0,.372),0),(.06,(0,0,.392),.09),(.16,(0,0,.372),.12)],roll=[(0,3,0),(.08,0,.1)],lh=[(0,(-.150,-.012,.372),0),(.07,(-.128,-.004,.366),.1)],rh=[(0,(.150,-.012,.372),0),(.07,(.128,-.004,.366),.1)]),dx=q*4,dz=[(0,0,0),(.06,.05,.08),(.15,0,.12)])
def b6(t):pip(t,turn=-40,face=dict(eyes=[(0,.6,0),(.1,.95,.2)],brow=[(0,0,0),(.1,.8,.2)],mouth=say('pip',.24,1.80,.3,.05),look=[(0,(-.4,0),0),(1.25,(.8,.2),.12)]),pose=dict(yaw=[(0,0,0),(1.28,46,.3)],roll=[(0,0,0),(.1,-9,.35)],rh=[(0,(.10,-.05,.30),0),(.12,(-.02,-.155,.36),.25)],rhk='point',re=(1,.2,-.6)),bl=(1.22,))
def b7(t):
    q=lambda a,b:[(0,a,0),(.22,b,.34)];bee(t,face=dict(eyes='wide',mouth='oh',look=(.7,0)),pose=dict(yaw=q(0,30)));nico(t,face=dict(eyes='wide',mouth='oh',look=(.7,.2)),pose=dict(yaw=q(0,26),pitch=q(0,-8)));stan(t,face=dict(eyes=.6,mouth='flat',look=(.7,0)),pose=dict(yaw=q(0,52)));mum(t,face=dict(eyes='wide',mouth='flat',look=(.6,0)),pose=dict(CL,yaw=q(0,38),pitch=q(12,0)));len_(t,face=dict(eyes='wide',mouth='flat',look=(.6,0)),pose=dict(yaw=q(0,28),pitch=q(10,-2)));gran(t,face=dict(eyes=.6,mouth='flat',look=(.7,0)),pose=dict(yaw=q(0,52),pitch=q(12,-4)));pip(t,turn=q(-44,38),face=dict(eyes=.4,mouth='flat',look=(.5,.4)),pose=dict(pitch=q(0,-16)));baby(t,face=dict(eyes='happy',mouth='smile'),pose=dict(yaw=22));lamp(t)
def b8(t):bee(t,face=dict(eyes=.3,mouth='flat',look=(.7,.1)));len_(t,turn=14,face=dict(eyes=[(0,.9,0),(.5,.45,.2)],brow=.5,mouth=say('len',3.92,4.95,1.,.10),look=(.5,.1)),pose=dict(yaw=7,pitch=[(0,0,0),(.12,9,.18),(.40,-3,.2),(.72,9,.18),(.95,0,.2)],lh=(-.06,-.125,.50),le=(-1,.2,-.6),lhk='fist'))
def b9(t):pip(t,turn=12,face=dict(eyes=[(0,.55,0),(.5,.12,.25)],brow=[(0,.2,0),(.5,-.4,.25)],ang=[(0,0,0),(.5,14,.25)],mouth=say('pip',3.44,5.20,-.3,.04),look=(.4,.5)),pose=dict(yaw=5,pitch=-11,roll=[(0,0,0),(.5,9,.4)],rh=(.045,-.125,.45),re=(1,.2,-.6),rhk='fist'))
def c1(t):q=.010*math.sin(t*52);lamp(t,pose=dict(lk=(-.1+q*30,-1,0),rk=(.1-q*30,-1,0),hip=(q*.35,0,.366)))
def c2(t):mum(t,turn=4,face=dict(eyes=[(0,.9,0),(.20,.18,.25)],brow=[(0,.3,0),(.20,-.5,.25)],ang=[(0,0,0),(.2,18,.25)],mouth=say('mum',.20,.96,-.8,.34),look=[(0,(.2,.2),0),(.16,(.85,.1),.12)]),pose=dict(yaw=[(0,2,0),(.16,15,.3)],pitch=[(0,0,0),(.2,8,.3)],lh=(-.12,-.055,.43),rh=(.12,-.055,.43),le=(-1,.6,0),re=(1,.6,0),lhk='fist',rhk='fist'))
M2=(.70,1.16,0);
def loc(p,turn,H_,w):return tuple((A(*w)-A(*p))@Rz(turn)/H_)
def c3(t):   # off comes the shade, up, over and down into her arms
    gran(t,face=dict(eyes=[(0,.4,0),(.5,.9,.2)],mouth='flat',look=(.7,.1)),pose=dict(yaw=40));stan(t,face=dict(eyes=[(0,.4,0),(.55,.9,.2)],mouth='flat',look=(.7,.1)),pose=dict(yaw=40));baby(t,face=dict(eyes=[(0,.9),(.5,'happy')],mouth=[(0,'smile'),(.5,'laugh')]),pose=dict(yaw=22))
    h=lamp(t,face=dict(eyes=[(0,'shut'),(.46,'wide')],mouth='flat',bc=BC['D'],look=(-.2,0)),cover=0,pose=dict(roll=[(0,0,0),(.32,-7,.10),(.44,0,.3)],pitch=[(0,0,0),(.32,-5,.1),(.5,0,.3)]));u=min(1,max(0,(t-.32)/.24));u=u*u*(3-2*u);a0=h+A(0,0,-.15);a1=A(.60,.62,.42);c=a0+(a1-a0)*u+A(0,0,.62*math.sin(math.pi*u)**.8);tw=(t<.32)*1.5*math.sin(t*40)*(t>.06)
    turn=float(key(t,[(0,46,0),(.34,10,.3)]));k=1-u;rw=c+A(-.40*k+.36*u,-.24*k-.10*u,.10+.24*u);lw=c+A(-.42*k-.36*u,.10*k-.10*u,.10+.24*u);mum(t,pos=M2,turn=turn,face=dict(eyes=[(0,.25,0),(.5,.1,.2)],ang=18,brow=-.4,mouth='flat',look=[(0,(.4,.3),0),(.5,(.9,.1),.12)]),pose=dict(yaw=[(0,4,0),(.45,20,.3)],lean=[(0,3,0),(.32,-6,.12),(.5,0,.25)],rh=loc(M2,turn,1.66,rw),lh=loc(M2,turn,1.66,lw),re=(1,.2,-.5),le=(-1,.2,-.5),rhk='fist',lhk='fist'));shade(c,0,tw-14*math.sin(math.pi*u))
def c4(t):lamp(t,face=dict(eyes=[(0,.98,0),(.62,.55,.2)],brow=[(0,1.,0),(.62,.4,.2)],mouth=say('dad10',1.48,2.12,-.2,.30),look=[(0,(-.75,0),0),(.16,(0,0),.1),(.70,(-.75,0),.12)],bc=BC['D']),cover=0,pose=dict(roll=[(0,0,0),(.62,-3,.3)]))
def c5(t):mum(t,pos=M2,turn=5,face=dict(eyes=[(0,.3,0),(.5,.6,.2)],brow=[(0,-.3,0),(.5,.6,.25)],ang=[(0,14,0),(.5,-4,.25)],mouth=say('mum',2.26,3.82,-.4,.05),look=(.7,.1)),pose=dict(yaw=12,roll=[(0,0,0),(.5,-8,.35)],pitch=[(0,2,0),(.9,8,.2)],lh=(-.12,-.055,.43),le=(-1,.6,0),lhk='fist',rhk='open',rh=[(0,(.14,-.10,.42),0),(.1,(.205,-.13,.60),.25),(.9,(.215,-.12,.55),.2)],re=(1,.3,-.7)),bl=(1.45,))
def c6(t):lamp(t,face=dict(eyes=[(0,.6,0),(.1,.45,.2)],brow=[(0,.2,0),(.1,.7,.2)],mouth=say('dad10',3.55,4.47,.5,.07),look=(-.65,.05),bc=BC['D']),cover=0,pose=dict(yaw=-14,pitch=[(0,0,0),(.45,7,.15),(.65,0,.2)]))
def c7(t):mum(t,pos=M2,turn=5,face=dict(eyes=[(0,.55,0),(.1,1.0,.2)],brow=[(0,.4,0),(.1,1.1,.2)],mouth=say('mum',4.69,5.58,-.6,.07),look=(.7,.1)),pose=dict(yaw=12,roll=-8,rhk='open',lhk='open',rh=[(0,(.16,-.09,.44),0),(.08,(.225,-.10,.55),.22)],lh=[(0,(-.16,-.06,.44),0),(.08,(-.225,-.09,.55),.22)],re=(1,.3,-.8),le=(-1,.3,-.8)))
def c8(t):lamp(t,face=dict(eyes=[(0,.45,0),(.2,.62,.2)],brow=[(0,.5,0),(.2,.9,.2)],mouth=say('dad10',5.81,6.76,1.,.08) if t<1.05 else 'smile',look=[(0,(-.6,.0),0),(.75,(.1,.15),.15)],bc=BC['D']),cover=0,pose=dict(yaw=[(0,-14,0),(.7,3,.3)],pitch=[(0,0,0),(.2,-9,.3)]))
def c9(t):
    bee(t,face=dict(eyes='happy',mouth='laugh',look=(.6,0)),pose=dict(yaw=20,pitch=[(0,0,0),(.2,-8,.14),(.4,2,.14),(.6,-8,.14),(.8,2,.14)]));nico(t,face=dict(eyes='happy',mouth='laugh'),pose=dict(yaw=18,lhk='open',lh=[(0,(-.19,-.06,.42),0),(.1,(-.21,-.05,.54),.2)],le=(-1,.3,-.5)));stan(t,face=dict(eyes=.15,mouth='flat',look=(.7,0)),pose=dict(yaw=44,roll=[(0,0,0),(.8,-6,.3)]))
    mum(t,pos=M2,turn=36,face=dict(eyes=[(0,.2,0),(.75,.02,.2)],brow=0,mouth='flat',look=(.5,0)),pose=dict(rh=(.13,-.06,.42),lh=(-.13,-.06,.42),re=(1,.6,0),le=(-1,.6,0),rhk='fist',lhk='fist',yaw=8));len_(t,face=dict(eyes='wide',mouth='oh',look=(.6,0)),pose=dict(yaw=26));gran(t,face=dict(eyes=.25,mouth='flat',look=(.7,0)),pose=dict(yaw=46,roll=[(0,0,0),(.6,6,.4)]));pip(t,turn=36,face=dict(eyes=.35,mouth='smirk',look=(.5,.5)),pose=dict(pitch=-14));baby(t,face=dict(eyes='happy',mouth='laugh'),pose=dict(yaw=14,pitch=[(0,-4,0),(.2,-12,.14),(.38,-3,.12),(.54,-12,.12),(.72,-3,.12),(.9,-10,.14)],lhk='open',rhk='open',lh=[(0,(-.20,-.06,.50),0),(.2,(-.10,-.12,.50),.10),(.34,(-.20,-.06,.52),.1),(.5,(-.10,-.12,.50),.1),(.64,(-.20,-.06,.52),.1),(.8,(-.10,-.12,.50),.1),(.95,(-.20,-.06,.52),.1)],rh=[(0,(.20,-.06,.50),0),(.2,(.10,-.12,.50),.10),(.34,(.20,-.06,.52),.1),(.5,(.10,-.12,.50),.1),(.64,(.20,-.06,.52),.1),(.8,(.10,-.12,.50),.1),(.95,(.20,-.06,.52),.1)],le=(-1,.2,-.5),re=(1,.2,-.5)))
    lamp(t,face=dict(eyes='happy',mouth='smile',bc=BC['D'],brow=.8),cover=0,pose=dict(yaw=-6,pitch=-4))
PL=dict(P1=((.06,-4.05,1.22),(.04,1.2,.96),32,4.9,9),P2=((.26,-1.10,1.02),(.17,.33,.86),44,1.42,2.8),P3=((-.55,-.95,1.06),(.62,.9,1.02),30,1.5,2.8),P4=((.16,.14,.70),(-.10,1.18,1.36),19,1.1,5.6),P5=((-1.12,-1.25,1.46),(-1.40,.78,1.40),46,2.0,2.8),P6=((.36,-.80,1.28),(.24,1.32,1.20),46,2.1,2.8),P7=((.95,-1.75,1.32),(1.40,1.42,1.26),36,3.2,4.),P8=((1.02,-.55,.62),(1.38,1.42,.26),42,2.0,2.8),P9=((.52,-1.10,.92),(.98,.42,.82),44,1.55,2.8),P10=((-.42,-1.00,1.42),(-.60,1.02,1.36),46,2.0,2.8),P11=((.95,-2.55,1.36),(1.08,1.3,1.32),33,3.8,5.6),P12=((1.10,-.92,1.50),(1.40,1.42,1.45),46,2.3,2.8),P13=((.46,-.92,1.44),(.72,1.16,1.36),46,2.1,2.8))
SH=dict(a1=(1.80,'P1',a1,1.,1.07),a2=(1.48,'P2',a2,1.,1.03),a3=(1.52,'P3',a3,1.,1.05),a4=(1.92,'P4',a4,1.,1.06),a5=(1.44,'P9',a5,1.,1.),a6=(2.36,'P5',a6,1.,1.05),a7=(2.04,'P6',a7,1.,1.04),a8=(.92,'P5',a8,1.05,1.05),a9=(1.32,'P2',a9,1.,1.05),b1=(1.28,'P7',b1,1.,1.09),b2=(1.40,'P2',b2,1.06,1.10),b3=(2.00,'P8',b3,1.,1.05),b4=(1.04,'P2',b4,1.05,1.05),b5=(1.60,'P7',b5,1.09,1.09),b6=(1.68,'P9',b6,1.,1.04),b7=(1.20,'P1',b7,1.05,1.05),b8=(1.28,'P5',b8,1.02,1.02),b9=(1.20,'P9',b9,1.04,1.12),c1=(.84,'P8',c1,1.05,1.08),c2=(1.28,'P10',c2,1.,1.10),c3=(1.28,'P11',c3,1.,1.02),c4=(1.12,'P12',c4,1.03,1.03),c5=(1.72,'P13',c5,1.,1.04),c6=(1.12,'P12',c6,1.03,1.05),c7=(1.12,'P13',c7,1.04,1.04),c8=(1.32,'P12',c8,1.05,1.09),c9=(1.64,'P1',c9,1.08,1.))
ORDER=list(SH);NO_COT=('P4',)
def cam(e,g,l):S=bpy.context.scene;c=bpy.data.cameras.new('c');c.lens=l;o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=e;o.rotation_euler=(Vector(g)-Vector(e)).to_track_quat('-Z','Y').to_euler();S.camera=o
if __name__=='__main__':
    m,out=sys.argv[1:3];os.makedirs(out,exist_ok=True)
    if m=='plate':
        src=open('room.py').read();i=src.index("# the cot");j=src.index("for x,y,p,c in((-2.7");k=src.index("CAMS=dict(");exec(src[:i].replace("from sets import *\n","")+src[j:k]);S=bpy.context.scene;EM=os.environ.get('EMPTY');(0 if EM else cot())
        for n in sys.argv[4:]:
            e,g,l,fo,fs=PL[n];sh=next(q for q in SH if SH[q][1]==n);a=set(S.objects);(0 if EM else SH[sh][2](SH[sh][0]*.5));new=[o for o in S.objects if o not in a]
            for o in new:o.visible_camera=False
            t1=time.time();q=float(os.environ.get('Q','1'));shoot(e,g,l,f'{out}/{n}.png',int(W*q),int(H*q),int(sys.argv[3]),fo,fs);print(n,round(time.time()-t1,1),flush=True);[bpy.data.objects.remove(o) for o in new]
    else:
        k,N_,st,th=(int(q) for q in sys.argv[3:7]);sc=float(sys.argv[7]) if len(sys.argv)>7 else 1.;only=sys.argv[8].split(',') if len(sys.argv)>8 else ORDER;reset();S=bpy.context.scene;r=S.render;r.engine='CYCLES';S.cycles.samples=10;S.cycles.use_denoising=False;S.cycles.use_adaptive_sampling=False;S.cycles.max_bounces=1;S.cycles.transparent_max_bounces=16;r.film_transparent=True;S.view_settings.view_transform='Standard';r.image_settings.color_mode='RGBA';r.image_settings.compression=60;r.resolution_x,r.resolution_y=int(W*sc),int(H*sc);r.threads_mode='FIXED';r.threads=th
        cot(1);CT=[o for o in S.objects if o.is_holdout];J=[(n,i) for n in ORDER if n in only for i in range(st//2 if st>1 else 0,round(SH[n][0]*FPS),st)];cn=None
        for n,i in J[k::N_]:
            p=f'{out}/{n}_{i:03d}.png'
            if os.path.exists(p):continue
            if cn!=n:cam(*PL[SH[n][1]][:3]);cn=n;[setattr(o,'hide_render',SH[n][1] in NO_COT) for o in CT]
            a=set(S.objects)
            try:SH[n][2](i/FPS)
            except Exception as e:import traceback;print('ERR',n,i,traceback.format_exc()[-500:],flush=True);continue
            r.filepath=p;bpy.ops.render.render(write_still=True);new=[o for o in S.objects if o not in a];ms=[o.data for o in new];[bpy.data.objects.remove(o) for o in new];[bpy.data.meshes.remove(q) for q in ms if q.users==0]
        print('done',k,flush=True)
