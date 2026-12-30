"""Part two of the film: Lantern Lane and Number Three.   part2.py OUT SCALE STEP shots"""
import chase as CH
from chase import *
from part1 import boy,seam,aim,mouth,march,watch,beams,steam,tipv
import part1 as P1,worlds_part2,legends2,copy
from legends2 import Body,ZIPO,RED
from legends import Jizo
from sculpt import shoe
SH.clear()
DU.clear();DU.update(a1=2.6,a2=3.6,a3=2.0,a4=1.2,a5=3.2,a6=3.8,a7=2.0,a8=1.5,a9=1.5,aa=2.6,ab=1.4,ac=1.6,ap=3.1,ad=2.8,ae=2.6,af=2.2,ag=3.4,ah=3.2,ai=3.5,aj=1.8,ak=2.9,al=4.7,am=3.2,
 b1=3.3,b2=1.9,b3=2.0,b4=1.3,b5=4.4,b6=2.8,b7=2.2,b8=2.4,b9=2.8,ba=3.0,bb=2.0,bc=1.8,bd=4.4)
SETS.clear();SETS.update({k:'rokuji' for k in 'a1 a2 a3 a4 a5 a6 a7 a8 a9 aa ab ac ap ad ae af ag ah'.split()},**{k:'kurai' for k in 'ai aj ak al am'.split()},**{k:'benjo' for k in 'b1 b2 b3 b4'.split()},**{k:'mizu' for k in 'b5 b6 b7 b8 b9 ba bb bc'.split()},bd='zoo')
MUTE.update(rokuji=1.,kurai=.78,benjo=.80,mizu=1.,zoo=1.)
ORDER='a1 a2 a3 a4 a5 a6 a7 a8 a9 aa ab ac ap ad ae af ag ah ai aj ak al am b1 b2 b3 b4 b5 b6 b7 b8 b9 ba bb bc bd'.split()
_run=subprocess.run
def talk(k,a,b):   # same mouth, this part's voices
    subprocess.run=lambda c,**o:_run([q.replace('vo4/','vo6/') if isinstance(q,str) else q for q in c],**o)
    try:return CH.talk(k,a,b)
    finally:subprocess.run=_run
def kid(K,F,G_=((0,*R2),),tie=True,k=1.02,**o):   # Inky after the Seamstress: one red shoe, one red strip
    a=boy(K,F,G_,k,**o);a.b['footl']=shoe(a.b['fk'],[RED,('F6F4FF','A29CCC')],1.)
    if tie:a.b['tie']=RED
    a.B.b=a.b;return a
class DCam(LCam):   # dark(t): 0 lit, 1 pitch black.  People follow the light in the street
    def __init__(s,*a,dark=None,dimfig=((.42,.50,.86),(.17,.20,.44)),**k):s.dark=dark;s.df=dimfig;super().__init__(*a,**k)
    def frame(s,t):
        k0=s.S.fig;d=s.dark(t) if s.dark else 0.;s.S.fig=tuple(tuple(a*(1-d)+b*d for a,b in zip(p,q)) for p,q in zip(k0,s.df))
        try:return super().frame(t)
        finally:s.S.fig=k0
def zipo(f):   # the zip follows a function of time
    def g(p,t):ZIPO[0]=f(t);return p
    return g
def ztalk(L,base=.8,k=1.5):
    def f(t):
        for a,g in L:
            v=g(t-a)
            if v:return base+k*dict(A=1.,O=.8,E=.55,M=.1)[v]
        return base
    return f
def hers(K,F,x,y,seed,zf=None,sz=1.28,G_=((0,'open','fist'),),**o):   # the Seamstress, shears and all.  x,y may be functions of time
    X=x if callable(x) else (lambda t:x);Y=y if callable(y) else (lambda t:y);ex=o.pop('ex',None)
    def air(p,t):
        ZIPO[0]=zf(t) if zf else .8;p=dict(p,x=X(t),y=Y(t),sz=sz);return ex(p,t) if ex else p
    return Actor('slit',K,F,G_,seed=seed,air=air,lively=o.pop('lively',.9),**o)
JZ=Jizo(2.12,9.6,-60) if 0 else None
WARM=(.62,.44,.26)
def lit(t,x=0.,y=5.,k=1.):return ((x+1.6,y+5.5,4.2),(x,y,.9),24,16,tuple(k*q for q in(.78,.60,.50)))
def flame(im,s,p,k=1.,t=0.,core=True):   # a small live flame at a point in the world, with its glow
    a=pj(s,p)
    if a is None:return im
    q,z=a;r=k*420/z*s.l/24;S=skia.Surface(W//2,H//2);c=S.getCanvas();c.clear(skia.ColorBLACK);c.scale(W/3840,H/2160)
    for m,al in((9.,.10),(4.6,.17),(2.2,.30)):c.drawCircle(*q,r*m*(.26+.02*math.sin(t*23)),skia.Paint(Color4f=skia.Color4f(1.,.62,.24,al),AntiAlias=True,BlendMode=skia.BlendMode.kPlus,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,max(1.,r*m*.10))))
    g=cv2.resize(S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3],(W,H)).astype(np.float32)/255;im=1-(1-im)*(1-g*.9)
    if not core:return im
    def f(c):
        w=math.sin(t*17)*.10+math.sin(t*29)*.05
        for n,cl in((1.,'FF7A2A'),(.68,'FFC23E'),(.38,'FFF6D0')):
            h=r*.52*n*(1+.08*math.sin(t*21+n));b=r*.17*n;c.drawPath(spline([q+V(0,r*.10),q+V(-b,r*.02),q+V(-b*.75,-h*.42),q+V(w*r*.4*n,-h),q+V(b*.8,-h*.40),q+V(b,r*.02)],True,.8),fillp(cl))
    return over(im,f)
_J=None
def jar(p,R=np.eye(3),k=1.):   # a jam jar with a brass lid and wire handle
    global _J
    if _J is None:
        q=lambda f,lo,hi,st,c,ln=.8:Part(f,lo,hi,st,['x'],c,ln);rg=lambda z,r,w:(lambda p:np.hypot(np.hypot(p[:,0],p[:,1])-r,p[:,2]-z)-w)
        _J=[q(lambda p:np.maximum(np.hypot(p[:,0],p[:,1])-.078,np.abs(p[:,2]-.008)-.010),(-.10,-.10,-.02),(.10,.10,.03),.0045,('9AD8E8','4A8AB0')),q(lambda p:np.maximum(np.hypot(p[:,0],p[:,1])-.074,np.abs(p[:,2]-.188)-.016),(-.10,-.10,.16),(.10,.10,.22),.0045,('F2C14E','A8702A')),q(lambda p:np.minimum(rg(.050,.080,.0045)(p),rg(.150,.080,.0045)(p)),(-.10,-.10,.03),(.10,.10,.17),.0035,('CFF2FF','7AB8D8'),.5),q(lambda p:np.maximum(np.minimum(np.abs(np.hypot(p[:,0]+.0,p[:,1])-.080)+0*p[:,0],9)-.004,np.minimum.reduce([np.hypot(p[:,0]-.080*math.cos(a),p[:,1]-.080*math.sin(a)) for a in np.linspace(0,6.283,7)[:-1]])-.006)+np.maximum(0,np.abs(p[:,2]-.10)-.085),(-.10,-.10,.0),(.10,.10,.20),.0035,('CFF2FF','7AB8D8'),.5),
            q(lambda p:np.maximum(np.hypot(np.hypot(p[:,0],p[:,2]-.20)-.082,p[:,1])-.005,.20-p[:,2]),(-.10,-.02,.19),(.10,.02,.30),.0035,('F2C14E','A8702A'),.6)]
    return [put(q,R,np.asarray(p,float),k) for q in _J]
def crowd(L,mk,seed=0,F=None,K=None,lively=1.,**o):   # L: (who,x,y,turn).  mk(i,t)->(dx,dy,dz)
    B_=[]
    for i,(n,x,y,tn) in enumerate(L):
        h=HO.get(n,());u=dict(UPS.get(n,{}));[u.setdefault(q,(.26 if q=='r' else -.26,-.42,.26)) for q,_ in h];wf=o.get('walk')
        B_.append(Hunter(n,[(0,D(turn=tn))]+(K(i) if K else []),F(i) if F else [(0,FX.get(n,'angry'))],((0,'fist','fist') if n!='sumo' else (0,'claw','claw'),),seed=seed+i,hold=h,up=u,wob=o.get('wob',.6),walk=(lambda t,i=i:wf(i,t)) if wf else None,lively=lively,air=lambda p,t,i=i,x=x,y=y:(lambda m:dict(p,x=x+m[0],y=y+m[1],z=m[2]))(mk(i,t) if mk else (0,0,0))))
    return B_
MOB=[('cop',-.55,9.3),('sumo',.95,9.9),('gran',.15,8.7),('chef',-1.5,9.8),('nurse',1.95,9.2),('cabbie',.30,10.9),('girl',-1.05,11.0),('builder',1.75,11.2),('suit',-1.95,11.5),('idol',-.35,12.1),('tourist',1.0,12.4),('rider',-1.35,12.8)]
# ------------------------------------------------------------------ the lane
@shot
def a1(T):   # they arrive
    h=.55;yy=lambda t:3.4+7.5*(1-min(1,t/h))-1.5*E3_((t-h)/.7);zz=lambda t:max(0,6.8*(1-(min(1,t/h))**1.6))+(.34*max(0,math.sin((t-h)*math.pi/.34)) if h<t<h+.34 else 0)
    a=hero([(0,D(turn=10,bend=30,lx=-.55,rx=.50,ly=-.35,ry=-.30,lz=.62,rz=.70,lap=30,rap=20)),(h-.02,D(bend=34,hz=-.36,sq=.80,lx=-.34,rx=.34,ly=-.34,ry=-.34,lz=-.20,rz=-.20,lap=0,rap=0,hp=-10),5.),(h+.42,D(bend=26,hz=-.30,sq=1.,hp=-6),2.4),(h+.95,D(bend=8,hz=-.02,hp=-4,ht=-24,lx=-.24,rx=.24,ly=-.1,ry=-.1,lz=.06,rz=.06),1.5),(h+1.5,D(ht=26,hp=-14),1.5)],[(0,'shock'),(h-.05,D(name='hurt')),(h+.5,'worry'),(h+1.1,'wow')],((0,'open','open'),),seed=201,air=lambda p,t:dict(p,x=.15,y=yy(t),z=zz(t),lean=p['lean']+(18*math.sin(t*15) if t<h else 0)),lively=1.6,wind=(0,.4,.5))
    def pos(t):
        if t<h:return D(x=.15,y=yy(t)+.15,z=zz(t)+1.45,turn=20+900*t,lean=26*math.sin(t*15),op=.7+.3*math.sin(t*36),mo=1.6,ex=0)
        u=t-h;z=1.45*max(0,1-u/.36)+.55*max(0,math.sin((u-.36)*math.pi/.36))*(.36<u<.72)+.16*max(0,math.sin((u-.72)*math.pi/.22))*(.72<u<.94);x=.15+1.15*E3_(u/.75);return D(x=x,y=yy(t)+.2+.5*E3_(u/.75),z=z,turn=20+380*E3_(u/.95),lean=18*math.exp(-u*3)*math.sin(u*16),sq=1-.22*math.exp(-abs(u-.94)*9),op=1.,mo=.3,lid=.0 if u>1.1 else 1.,ex=.8*math.sin(t*3))
    br=Brolly(pos)
    def post(im,t,s):
        im=smoke(im,s,ruin((.15,3.2,.05),h,6,.55,3,.7,.5),t,('F2D8F4','C89AD8','8A5AB0'))
        def f(c):ringw(c,s,(.15,3.3),t-h,3.0,'FFE6FF',.45);[splash(c,s,(.15+.3*math.cos(i),3.3+.3*math.sin(i),.03),t-h-.01*i,2.2,12,i,.5) for i in range(6)];splash(c,s,(1.0,3.0,.03),t-h-.38,1.6,10,8,.4)
        return vig(over(hot(im,k=.5),f),.35)
    return LCam('W_rokuji',[a],jolt(C((0,(1.5,-1.6,.55),(0,7,3.3),20,-6),(h,(1.35,-1.3,.55),(.1,3.6,.85),22,-3),(T,(.9,-.75,.72),(.25,3.2,1.15),24,2)),[(h,.14)]),props=lambda t:[br(t)],key=lambda t:lit(t,.1,2.6),post=post,seed=201,hk=1.1,rim=.36)
@shot
def a2(T):   # another side to this city
    a=hero([(0,D(turn=150,hp=-14,ht=20,lx=-.22,rx=.22,ly=-.05,ry=-.05,lz=.04,rz=.04)),(.9,D(turn=205,ht=-24,hp=-20,sq=1.03),1.1),(1.9,D(turn=150,ht=22,hp=-26),1.1),(2.8,D(turn=120,ht=-6,hp=-8,sq=1.),1.4)],[(0,'wow'),(2.7,'worry')],((0,'open','open'),),seed=202,air=P(.1,1.9),walk=None)
    br=Brolly(lambda t:D(x=1.05,y=2.5,z=.10*abs(math.sin(t*4.2)),turn=170+22*math.sin(t*1.3),lean=5*math.sin(t*3),lid=.3 if t<2.2 else 0,mo=.3,ex=.7*math.sin(t*2)))
    def cam(t):u=S01(t/T);an=math.radians(-24+58*u);return np.array([.2+2.9*math.sin(an),1.9-3.9*math.cos(an),.46+.35*u]),np.array([.15,6.2,2.2+.35*u]),20.5+1.5*u,-5+9*u
    return LCam('W_rokuji',[a],cam,props=lambda t:[br(t)],key=lambda t:lit(t,.1,2.),post=lambda im,t,s:vig(steam(hot(im,k=.5),s,[(-1.9,5.,.2,1.2),(1.9,9.,.2,1.3)],t,.3),.35),seed=202,hk=.6,rim=.36)
@shot
def a3(T):   # they found the way in
    a=hero([(0,D(turn=180,bend=2,lx=-.24,rx=.24,ly=-.12,ry=-.12,lz=.06,rz=.06)),(.40,D(sq=1.06,bend=-12,lx=-.42,rx=.42,ly=.05,ry=.05,lz=.34,rz=.34,shr=.06,hz=-.02),3.),(1.1,D(bend=8,hz=-.06,ht=40),2.)],[(0,'worry'),(.3,'shock')],((0,'open','open'),),seed=203,air=lambda p,t:dict(p,x=-.75-.35*S01((t-1.0)/.8),y=3.6-.25*E3_((t-.4)/.5)))
    L=[('cop',-.55,15.5),('gran',.25,14.7),('sumo',1.0,16.4),('nurse',1.8,15.3),('chef',-1.4,16.2),('cabbie',.25,17.4),('girl',1.65,17.8),('builder',-.75,18.2),('suit',-1.75,18.0),('rider',.9,19.2)]
    B_=[chaser(n,x,y,3.7,i+3,weave=.05) for i,(n,x,y) in enumerate(L)]
    return LCam('W_rokuji',[a]+B_,C((0,(.25,.1,1.0),(-.05,12,1.30),25,4),(T,(.30,.55,.80),(-.10,11,1.40),28,-4)),lights=LITE(B_,r=2.6),key=lambda t:lit(t,-.4,3.6),post=lambda im,t,s:vig(over(beams(hot(im,k=.4),s,tips(B_),k=.8),lambda c:feet(c,s,t,B_[:4])),.4),seed=203,hk=1.3,rim=.34)
@shot
def a4(T):   # a long white hand
    g=.50;X=lambda t:-1.32-.10*S01(t/.45)-1.9*max(0,(t-g-.12))**1.30*3.9
    a=hero([(0,D(turn=150,bend=-4,lx=-.26,rx=.26,ly=-.1,ry=-.1,lz=.2,rz=.2,ht=-10)),(g,D(sq=1.07,bend=-10,shr=.08,lx=-.40,rx=.40,ly=.05,ry=.05,lz=.20,rz=.24),3.4),(g+.16,D(lean=-26,lx=-.24,rx=.16,ly=-.34,ry=-.30,lz=.26,rz=.36,turn=150),3.4)],[(0,'scared'),(g,'shock')],((0,'open','open'),),seed=204,air=lambda p,t:dict(p,x=X(t),y=4.62,z=.10*S01((t-g-.1)/.2)))
    w=hers([(0,D(turn=90,bend=-4,hz=-.10,hp=0))],[(0,'calm')],lambda t:-2.85-1.5*max(0,t-g-.16)**1.2,4.80,205,G_=((0,'open','open'),),ex=None)
    a1_=w.air
    def air(p,t):
        p=a1_(p,t);u=E3_((t-g+.24)/.24);hd=mouth(a) if a.B.__dict__.get('at') else np.array([-1.7,4.6,1.1]);tg=np.array([-2.62,4.8,1.0])*(1-u)+(hd+np.array([-.02,.05,-.015]))*u;x,y,z=aim((p['x'],p['y']),p['turn'],w.b,tg);return dict(p,lx=x,ly=y,lz=z,noprop=1,rx=.10,ry=.10,rz=-.2)
    w.air=air
    return LCam('W_rokuji',[a,w],jolt(C((0,(.75,6.2,1.12),(-1.60,4.65,1.02),30,3),(T,(.35,6.05,1.04),(-1.78,4.65,1.02),32,-4)),[(g,.07)]),key=lambda t:((1.6,8.5,2.6),(-1.9,4.6,.9),20,12,WARM),post=lambda im,t,s:vig(hot(im,k=.4),.5),seed=204,hk=1.,rim=.36,blur=1.2,near=3.2)
@shot
def a5(T):   # scissors taller than you
    X=lambda t:-2.95+2.55*S01(t/1.5);Y=lambda t:4.72+1.15*S01((t-.3)/1.4)
    w=hers([(0,D(turn=90,bend=22,hp=-8)),(.7,D(turn=120,bend=8),1.6),(1.35,D(turn=178,bend=0,hp=0,ht=10),1.8),(2.2,D(ht=-8,bend=-3),1.4)],[(0,'smirk')],X,Y,206,walk=lambda t:D(ph=.1+(X(t)-X(0))*.62,step=.34 if t<1.5 else .02,run=0),ex=lambda p,t:dict(p,rx=.34,ry=-.24,rz=.10+.12*S01((t-1.3)/.3),lx=-.24,ly=-.02,lz=-.10,sd=(.10-.12*S01((t-1.3)/.3),-.16,1.),cut=6+22*S01((t-1.55)/.12)-14*S01((t-1.95)/.09)))
    a=hero([(0,D(turn=120,hz=-.10,bend=14,lx=-.14,rx=.14,ly=-.28,ry=-.28,lz=.14,rz=.14,shr=.06)),(1.7,D(hp=-20,ht=-10,bend=2,hz=-.02),1.5)],[(0,'scared'),(1.55,'shock'),(2.4,'wow')],((0,'fist','fist'),),seed=207,air=lambda p,t:dict(p,x=-2.75+1.30*S01((t-.45)/1.3),y=4.75+.25*S01((t-.9)/.8)),walk=lambda t:D(ph=S01((t-.45)/1.3)*2.4,step=.24 if .45<t<1.75 else .01,run=0))
    return LCam('W_rokuji',[w,a],C((0,(1.35,8.35,.55),(-1.7,4.8,1.05),25,-6),(1.5,(1.1,9.5,.42),(-.75,5.3,1.30),23,-2),(T,(1.0,9.3,.36),(-.72,5.5,1.40),23,4)),key=lambda t:((1.9,10.5,3.4),(-.6,5.4,1.),26,15,(.74,.58,.50)),post=lambda im,t,s:vig(hot(im,k=.4),.42),seed=205,hk=.7,rim=.38,blur=1.1,near=4.2)
def face_cam(a,off,tz,l0,l1,r0=0,r1=0,T=2.,push=.0,dx=0.):   # frame a face wherever it is
    st={}
    def cam(t):
        a.at(t);F,h=a.B.at['head'];h=np.asarray(h)
        if 'h' not in st:st['h']=h.copy()
        st['h']=st['h']*.86+h*.14;u=S01(t/T);g=st['h']+np.array([dx,0,tz]);return g+np.array(off)*(1-push*u),g,l0+(l1-l0)*u,r0+(r1-r0)*u
    return cam
@shot
def a6(T):   # her smile is a zip
    w=hers([(0,D(turn=180,ht=-30,hp=6)),(.35,D(ht=-10,hp=0),1.4),(2.2,D(hr=9,ht=-6),1.),(3.1,D(hr=-4,ht=3),1.2)],[(0,'smirk')],-.4,5.9,208,zf=lambda t:.55+.75*S01((t-1.95)/.5)+.10*math.sin(t*5),ex=lambda p,t:dict(p,rx=.44,ry=-.20,rz=.02,sd=(.30,-.1,1.),cut=8))
    def post(im,t,s):
        def f(c):   # one glint runs along the pins
            u=(t-2.35)/.55
            if 0<u<1 and w.B.__dict__.get('at'):
                F,h=w.B.at['head'];a=pj(s,np.asarray(h)+np.asarray(F)@np.array([-.055+.11*u,-.13,.045]))
                if a:q,z=a;r=60*math.sin(math.pi*u);[c.drawPath(poly([q+V(math.cos(b)*r,math.sin(b)*r),q+V(-math.sin(b)*r*.09,math.cos(b)*r*.09),q-V(math.cos(b)*r,math.sin(b)*r),q-V(-math.sin(b)*r*.09,math.cos(b)*r*.09)]),fillp('FFFFFF')) for b in(.2,.2+math.pi/2)]
        return vig(over(im,f),.45)
    return LCam('W_rokuji',[w],face_cam(w,(.62,1.66,-.05),.075,50,96,3,-4,T,.10),key=lambda t:((1.7,9.6,2.7),(-.4,5.8,1.9),16,12,(.62,.48,.44)),post=post,seed=206,hk=.35,rim=.34,blur=2.2,near=2.4)
@shot
def a7(T):   # do I look pretty?
    g=talk('slit2',.20,1.72);w=hers([(0,D(turn=180,bend=2)),(.35,D(bend=10,hr=12,hp=-4,ht=-8),1.6),(1.5,D(hr=14,bend=12),1.2)],[(0,'smile')],-.1,5.9,209,zf=ztalk([(.16,g)],.7,1.5),ex=lambda p,t:dict(p,lx=-.16,ly=-.30,lz=.40,rx=.42,ry=-.14,rz=.02,sd=(.24,-.10,1.),cut=6))
    B_=crowd([('cop',-.95,8.4,0),('gran',1.15,8.2,0),('sumo',-1.75,9.0,0)],None,210,F=lambda i:[(0,'shock')])
    return LCam('W_rokuji',[w]+B_,C((0,(.75,10.2,1.10),(-.02,5.9,1.48),35,4),(T,(.60,9.7,1.00),(-.02,5.9,1.58),39,-3)),lights=LITE(B_,r=2.2),key=lambda t:((.9,10.2,1.5),(-.1,5.9,1.2),18,14,(.84,.70,.56)),post=lambda im,t,s:vig(hot(im,k=.3),.45),seed=207,hk=.8,rim=.36,blur=1.2,near=6.)
@shot
def a8(T):   # nobody answers
    L=[(n,x,y+.2,0) for n,x,y in MOB[:10]]
    B_=crowd(L,None,220,F=lambda i:[(0,'shock' if i%3 else 'scared' if 'scared' in legends2.__dict__ else 'worry'),(.7,'worry' if i%2 else 'shock')],K=lambda i:[(.55+.05*i,D(ht=(18 if i%2 else -18),hp=2),1.2),(1.0+.04*i,D(ht=0,bend=-5),1.6)],wob=.3)
    return LCam('W_rokuji',B_,C((0,(.75,6.1,1.15),(.1,10,1.28),32,-3),(T,(-.10,6.5,1.15),(.1,10,1.28),33,3)),lights=LITE(B_,r=1.5),key=lambda t:((.2,4.6,2.7),(.1,9.8,1.),26,18,(.50,.40,.42)),post=lambda im,t,s:vig(beams(hot(im,k=.3),s,tips(B_),k=.35),.42),seed=208,hk=.5,rim=.32)
@shot
def a9(T):   # she unzips
    o=.42;w=hers([(0,D(turn=180,hr=10,bend=10)),(o-.06,D(bend=-6,hp=8,sq=1.02),3.),(o+.10,D(bend=22,hp=-14,hr=-8,sq=1.05),4.)],[(0,'smirk')],-.1,5.9,230,zf=lambda t:.7+2.5*E3_((t-o)/.30)+.16*math.sin(t*40)*(t>o+.2),ex=lambda p,t:dict(p,lx=-.34,ly=-.34,lz=.30+.36*E3_((t-o)/.2),rx=.42,ry=-.26,rz=.20,sd=(.55,-.30,.9),cut=6+34*E3_((t-o)/.14)-28*S01((t-o-.55)/.07)),lively=1.4)
    def post(im,t,s):
        def f(c):
            if t<o:return
            r=np.random.default_rng(int(t*15));q=V(960,520)
            for i in range(34):an=r.uniform(0,6.283);d=q+V(math.cos(an)*1.5,math.sin(an))*r.uniform(610,800);e=q+V(math.cos(an)*1.5,math.sin(an))*1200;n=V(-math.sin(an),math.cos(an))*r.uniform(8,24);c.drawPath(poly([d,e+n,e-n]),fillp('16082E' if i%2 else 'D8223A',.9))
        return vig(over(im,f),.5)
    return LCam('W_rokuji',[w],jolt(face_cam(w,(-.16,1.55,-.30),.03,38,45,-6,8,T,.16),[(o+.02,.05),(o+.58,.04)]),key=lambda t:((.4,8.8,.7),(-.1,5.9,2.0),18,12,(.90,.46,.40)),post=post,seed=209,hk=.9,rim=.40,blur=1.6,near=2.6)
@shot
def aa(T):   # everybody answers
    B_=[];r=np.random.default_rng(4)
    for i,(n,x,y) in enumerate(MOB[:11]):
        tt=.10+.03*i;y0=y-.9;v=4.6+.10*(i%4);tn=180
        h=HO.get(n,());u=dict(UPS.get(n,{}));[u.setdefault(q,(.30 if q=='r' else -.30,-.10,.70)) for q,_ in h]
        B_.append(Hunter(n,[(0,D(turn=6,bend=-12,shr=.06,lx=-.42,rx=.42,ly=-.10,ry=-.10,lz=.62,rz=.62)),(tt+.22,D(turn=tn,bend=14,lx=-.30,rx=.30,ly=-.34,ry=-.34,lz=.72,rz=.72),2.8)],[(0,'shock'),(.6,'laugh' if 0 else 'shock')],((0,'open','open') if not h else (0,'fist','fist'),),seed=240+i,hold=h,up=u,wob=2.2,lively=1.8,walk=lambda t,i=i,tt=tt,n=n:D(ph=.31*i+max(0,t-tt)*(3.1 if n!='gran' else 4.2),step=.02 if t<tt+.10 else (.50 if n!='gran' else .32),run=1.),air=lambda p,t,x=x,y0=y0,v=v,tt=tt,i=i:dict(p,x=x,y=y0+v*max(0,t-tt-.12)**1.12,z=.34*max(0,math.sin((t-.02*i)*math.pi/.26)) if t<.26+.02*i else 0)))
    w=hers([(0,D(turn=180,bend=18,hp=-8)),(1.1,D(bend=0,hp=0,hr=8),1.4)],[(0,'smirk')],.95,4.6,252,zf=lambda t:3.0-2.0*S01((t-1.0)/.5),ex=lambda p,t:dict(p,rx=.40,ry=-.20,rz=.10,sd=(.2,-.1,1.),cut=18,lx=-.22,lz=-.05))
    fish=[(Hunter,)] if 0 else None
    return LCam('W_rokuji',B_+[w],jolt(C((0,(-1.1,2.4,.55),(.15,9.5,1.25),23,5),(1.0,(-.9,3.6,.60),(.15,12,1.2),25,0),(T,(-.4,8.2,.75),(.05,18,1.2),27,-3)),[(.05,.10)]),lights=LITE(B_,r=2.4),key=lambda t:((0,3.4,2.2),(0,11,.8),30,20,(.66,.52,.62)),post=lambda im,t,s:vig(over(beams(hot(im,k=.4),s,tips(B_),k=.5),lambda c:feet(c,s,t,B_[:5],1.2)),.38),seed=210,hk=1.4,rim=.34)
@shot
def ab(T):   # rude
    g=talk('slit2',3.24,3.95);w=hers([(0,D(turn=180)),(.10,D(turn=292,tw=14,ht=24,hr=8,hp=2),2.2),(.95,D(hr=-4,hp=-6),1.8)],[(0,'smirk')],-.1,5.9,253,zf=ztalk([(.34,g)],.7,1.7),ex=lambda p,t:dict(p,rx=.40,ry=-.16,rz=.04,sd=(.34,-.1,1.),cut=6,lx=-.30,ly=-.04,lz=.02))
    a=hero([(0,D(turn=-150,hz=-.06,bend=10,lx=-.12,rx=.12,ly=-.28,ry=-.28,lz=.30,rz=.30,shr=.06))],[(0,'shock'),(.8,'worry')],((0,'fist','fist'),),seed=254,air=P(1.05,5.15))
    return LCam('W_rokuji',[w,a],C((0,(-1.75,2.9,1.35),(.25,5.7,1.40),33,-3),(T,(-1.60,3.1,1.32),(.25,5.7,1.42),35,2)),key=lambda t:((-2.2,1.8,3.1),(0,5.7,1.3),22,14,(.72,.58,.52)),post=lambda im,t,s:vig(hot(im,k=.3),.4),seed=211,hk=.6,rim=.36,blur=1.0,near=4.)
@shot
def ac(T):   # she looks at your foot
    a=hero([(0,D(turn=-10,lx=-.2,rx=.2,lz=.0,rz=.0,hp=8)),(.6,D(hp=20,ht=-10),1.6)],[(0,'worry')],((0,'relax','relax'),),seed=255,air=P(-.20,3.6),lively=.6)
    w=hers([(0,D(turn=46,bend=8,hp=6)),(.25,D(bend=46,hz=-.50,hp=4,hr=-10),1.3),(1.1,D(hr=12,ht=-6),1.6)],[(0,'smirk')],-1.10,4.25,256,ex=lambda p,t:dict(p,noprop=1,lx=-.16,ly=-.36,lz=.12-.62*S01((t-.25)/.4),rx=.16,ry=-.36,rz=.12-.62*S01((t-.25)/.4)),G_=((0,'open','open'),))
    return LCam('W_rokuji',[a,w],C((0,(.95,-.10,.62),(-.52,3.85,.86),28,3),(T,(.70,.15,.50),(-.55,3.9,.80),29,-3)),key=lambda t:((1.7,.8,2.),(-.4,3.8,.3),20,10,(.74,.60,.50)),post=lambda im,t,s:vig(hot(im,k=.3),.4),seed=212,hk=.4,rim=.34)
@shot
def ap(T):   # four seconds later, you have a new shoe
    d=1.05;old=hero([(0,D(turn=-6,lx=-.4,rx=.4,ly=-.2,ry=-.2,lz=.3,rz=.3,bend=-6))],[(0,'shock')],((0,'open','open'),),seed=257,air=P(0,3.6),lively=2.);
    new=kid([(0,D(turn=-6,bend=8,hp=20)),(d+.15,D(sq=1.05,bend=14,hp=26,lx=-.30,rx=.30,ly=-.2,ry=-.2,lz=.2,rz=.2),3.),(d+.7,D(bend=-4,hp=-6,sq=1.02,lx=-.32,rx=.32,lz=.42,rz=.42),2.4),(d+1.3,D(bend=8,hp=16,ht=8),1.6)],[(0,'shock'),(d+.35,'wow'),(d+1.2,'grin')],((0,'open','open'),(d+.7,'fist','fist')),tie=False,seed=258,air=lambda p,t:(lambda k:dict(p,x=0,y=3.6,lap=26*k*(1+.4*math.sin(t*16)),lay=p.get('lay',0)-.10*k,laz=.06*k))(S01((t-d-.2)/.2)*(1-S01((t-d-1.35)/.25))))
    w=hers([(0,D(turn=50,bend=44,hz=-.55,hp=6)),(d+.1,D(bend=6,hz=0,hr=8,turn=34,hp=10),2.4)],[(0,'smirk')],-1.15,4.35,259,ex=lambda p,t:dict(p,noprop=1,**(dict(lx=-.10+.22*math.sin(t*61),ly=-.52,lz=-.66+.12*math.cos(t*53),rx=.10+.22*math.cos(t*47),ry=-.52,rz=-.64+.12*math.sin(t*67)) if t<d else dict(lx=-.14,ly=-.20,lz=.10,rx=.14,ry=-.20,rz=.10))),lively=1.4,G_=((0,'fist','fist'),(d,'open','open')))
    def post(im,t,s):
        q=pj(s,(-.14,3.45,.10))[0]
        def f(c):
            if t<d:   # needles, thread, a great deal of arm
                r=np.random.default_rng(int(t*30));
                for i in range(15):
                    an=r.uniform(0,6.283);p=q+V(math.cos(an),math.sin(an)*.7)*r.uniform(20,150);u=V(math.cos(an+1.3),math.sin(an+1.3))*r.uniform(60,190);n=V(-u[1],u[0])/np.linalg.norm(u);m=p+u*.5+n*r.uniform(-70,70);c.drawPath(taper(resamp([p,m,p+u],14),[1,6,1]),fillp(['FFFFFF','D8223A','F2C14E'][i%3],.92))
                [c.drawPath(ell(*(q+V(r.uniform(-190,190),r.uniform(-120,60))),4,4),fillp('FFF2B0')) for _ in range(12)]
            else:burst(c,q,t-d,170,18,'FFF2C0',.17);[(lambda u,p:c.drawPath(poly([p+V(0,-16*u),p+V(4*u,0),p+V(0,16*u),p+V(-4*u,0)]),fillp('FFFFFF')))(math.sin(math.pi*min(1,max(0,(t-d-.2-.12*i)/.45))),q+V(*[(-120,-70),(95,-110),(140,10),(-90,30)][i])) for i in range(4)]
        return vig(over(im,f),.36)
    c_=LCam('W_rokuji',[old,w],C((0,(.42,1.35,.40),(-.28,3.7,.30),42,-3),(d,(.40,1.45,.38),(-.26,3.7,.30),44,-1),(d+.17,(.46,-.10,.66),(-.16,3.7,.88),27,2),(T,(.40,.10,.66),(-.16,3.7,.86),28,3)),key=lambda t:((1.8,.4,2.4),(-.1,3.7,.6),22,12,(.74,.60,.50)),post=post,seed=213,hk=.6,rim=.36)
    c_.acts=[old,w];f0=c_.frame
    def fr(t):c_.acts=[old,w] if t<d else [new,w];return f0(t)
    c_.frame=fr;c_.also=[old,new,w];return c_
@shot
def ad(T):   # a strip of red cloth
    a=kid([(0,D(turn=-142,hp=8,rx=.20,ry=-.05,rz=-.05)),(.45,D(hp=-18,ht=6),1.5),(1.9,D(hr=-8,hp=-20),1.)],[(0,'worry'),(1.0,'sad' if 0 else 'worry')],((0,'relax','relax'),),seed=260,talk=[(.52,talk('inky3',.26,1.86))],air=lambda p,t:dict(p,x=.42,y=3.7,lx=-.10,ly=-.42,lz=.30+.02*math.sin(t*3)))
    w=hers([(0,D(turn=56,bend=20,hz=-.26,hp=8)),(1.0,D(hp=-2,hr=6),1.3),(2.1,D(hr=-6),1.2)],[(0,'smile')],-.62,4.42,261,G_=((0,'open','open'),))
    b0=w.air
    def air(p,t):
        p=b0(p,t);h=np.asarray(a.B.at['hands']['l'][0]) if a.B.__dict__.get('at') else np.array([-.1,3.7,1.]);pl=math.exp(-((t-.35)/.16)**2)*.16;o={}
        for q,sx in(('l',-1),('r',1)):
            x,y,z=aim((p['x'],p['y']),p['turn'],w.b,h+np.array([-.10+.05*sx-pl*.5,.07+sx*(.05+pl),.05+.02*math.sin(t*9*sx)-.12*S01((t-1.3)/.5)]));o.update({q+'x':x,q+'y':y,q+'z':z})
        return dict(p,noprop=1,**o)
    w.air=air
    return LCam('W_rokuji',[a,w],C((0,(-.05,6.55,1.22),(-.02,4.0,1.12),31,3),(T,(.10,6.35,1.16),(.02,4.0,1.14),32,-3)),key=lambda t:((1.3,7.6,2.4),(.1,3.9,1.),18,12,(.72,.58,.50)),post=lambda im,t,s:vig(hot(im,k=.3),.4),seed=214,hk=.5,rim=.36,blur=1.3,near=3.0)
@shot
def ae(T):   # somebody asked us to
    g=talk('slit2',5.70,7.70);w=hers([(0,D(turn=40,bend=8,hp=12,ht=-4)),(.9,D(hr=6,hp=6),1.),(1.9,D(turn=52,ht=16,hp=2,bend=4),1.3)],[(0,'smile')],-.62,4.42,262,zf=ztalk([(.22,g)],.7,1.5),ex=lambda p,t:dict(p,noprop=1,lx=-.10,ly=-.24,lz=.10,rx=.12,ry=-.24,rz=.08),G_=((0,'open','open'),),lively=.7)
    j=Jizo(1.75,7.1,-120) if 0 else None
    a=kid([(0,D(turn=-125,hp=-20))],[(0,'worry')],seed=263,air=P(.52,3.35))
    return LCam('W_rokuji',[w,a],face_cam(w,(.72,-1.85,-.10),-.02,44,52,-3,3,T,.06,.0),key=lambda t:((1.9,1.3,2.8),(-.6,4.4,1.8),16,11,(.72,.56,.50)),post=lambda im,t,s:vig(hot(im,k=.3),.42),seed=215,hk=.45,rim=.36,blur=1.8,near=2.8)
@shot
def af(T):   # torches.  dozens
    N=['cop','cabbie','nurse','builder','rider','biglen','cop2','suit','chef','gran','sumo','girl','kit','idol','tourist','omari','amal','jay'];B_=[];LN=(-1.75,-1.05,-.35,.35,1.05,1.75)
    for i,n in enumerate(N):x=LN[(i*5)%6];y=14.0+1.45*(i//6)*1.15+.35*(i%3);B_.append(march(n,x,y,1.5,i))
    ex=[(LN[i%6]+.2*math.sin(i*3),20+i*.9,1.35+.1*math.sin(i*5)) for i in range(18)]
    a=kid([(0,D(turn=180)),(.5,D(bend=-8,sq=1.04,lx=-.3,rx=.3),2.)],[(0,'worry')],((0,'fist','fist'),),seed=264,air=P(.55,3.9));w=hers([(0,D(turn=160)),(.35,D(turn=180),1.8)],[(0,'smirk')],-.55,4.1,265,ex=lambda p,t:dict(p,rx=.40,ry=-.1,rz=.10,sd=(.2,-.1,1.),cut=8+16*S01((t-.9)/.1)))
    br=Brolly(lambda t:D(x=1.35,y=3.6,z=.12*abs(math.sin(t*7)),turn=170,lean=5*math.sin(t*9),mo=.5,ex=0))
    def post(im,t,s):
        L=tips(B_)+[(np.array([x+.06*math.sin(t*5+x),y-1.5*t,z]),np.array([.12*math.sin(t*2+y),-.99,.02])) for x,y,z in ex];return vig(beams(hot(im,k=.3),s,L,k=.75),.42)
    return LCam('W_rokuji',B_+[a,w],C((0,(.35,.2,1.75),(0,14,1.35),33,2),(T,(.10,1.0,1.55),(0,14,1.45),36,-2)),props=lambda t:[br(t)],lights=LITE(B_,r=2.6),key=lambda t:lit(t,0,4.),post=post,seed=216,hk=.8,rim=.34)
KT=1.86
@shot
def ag(T):   # this one doesn't talk
    m=Actor('tall',[(0,D(turn=180,bend=88,hz=-.80,hp=30,lx=-.25,rx=.25,ly=-.40,ry=-.40,lz=-.5,rz=-.5)),(.35,D(bend=52,hz=-.45,hr=14,hp=10),.75),(1.15,D(bend=18,hz=-.10,hr=-10,hp=-4),.75),(1.9,D(bend=0,hz=0,hr=0,hp=6,lx=-.42,rx=.40,ly=-.10,ry=-.16,lz=-.20,rz=-.05),.9),(2.6,D(hr=9,bend=6,hp=12),1.)],[(0,'calm')],((0,'open','fist'),),k=KT,seed=266,air=P(0,5.4),lively=.7)
    a=kid([(0,D(turn=10,hp=-10)),(.9,D(turn=0,hp=-40,bend=-10,sq=1.04,lx=-.32,rx=.32),1.2)],[(0,'worry'),(.8,'wow')],((0,'open','open'),),seed=267,air=P(1.35,4.0) if 0 else P(1.30,6.7));a.K=[(0,D(turn=150,hp=-6)),(.9,D(turn=20,hp=-44,bend=-12,sq=1.04),1.2)]
    return LCam('W_rokuji',[m,a],C((0,(-.9,11.4,.50),(.1,5.5,1.15),22,-5),(1.6,(-.7,11.9,.36),(.1,5.5,2.05),20.5,-1),(T,(-.45,12.3,.34),(.1,5.5,2.35),20,3)),lights=lambda t:[(0,6.3,1.6+2.6*S01(t/2.),4.2,'FFB45A')],key=lambda t:((1.7,13.,2.4),(0,5.4,2.4),30,18,(.70,.54,.46)),post=lambda im,t,s:vig(hot(im,k=.7),.42),seed=217,hk=.6,rim=.38)
@shot
def ah(T):   # he just breathes in
    b=1.50;E=2.75;m=Actor('tall',[(0,D(turn=180,bend=4,hp=6,lx=-.44,rx=.42,ly=-.1,ry=-.1,lz=-.2,rz=-.1)),(.5,D(bend=-14,hp=-14,sq=1.02,shr=.06),1.),(b,D(bend=-20,hp=-20,sq=1.07,shr=.12,lx=-.62,rx=.60,ly=.10,ry=.10,lz=.0,rz=.05),1.2),(E,D(bend=10,hp=10,sq=.99),1.8)],[(0,'calm')],((0,'open','fist'),),k=KT,seed=268,air=P(0,5.4),lively=.6)
    fr=lambda t:46*(1-S01((t-b)/(E-b)))**1.25;w2=None
    def pre(im,t,s):
        if t<b-.02:return im
        w2=cam3.set3('W_kurai');w2.V,w2.lens,w2.t,w2.L,w2.key,w2.hole=s.S.V,s.S.lens,t,[(0,0,-500,.1,'000000')],None,0.;w2.spot();i2,_=w2.draw(s.M,None,0,s.e);R_=fr(t);m_=np.clip((s.dep-R_)/1.6+.5,0,1);m_=(np.floor(m_*3+.5)/3)[...,None];return im*(1-m_)+i2*m_
    def post(im,t,s):
        F,h=m.B.at['head'];mo=np.asarray(h)+np.asarray(F)@np.array([0,-.12,.07])*KT*1.65;q0=pj(s,mo)
        def f(c):
            r=np.random.default_rng(9)
            for i in range(54):   # every lantern lets go of its light and it goes to him
                sd=-1 if i%2 else 1;y=r.uniform(7,30);t1=b-.25+(1-min(1,(y-5)/32))*(E-b)*.86+r.uniform(-.05,.1);u=(t-t1)/.62
                if not 0<u<1:continue
                p0=np.array([sd*r.uniform(1.2,2.2),y,r.uniform(1.8,4.)]);L=[]
                for k in range(9):
                    v=min(1,max(0,u-.030*k))**1.7;p=p0*(1-v)+mo*v+np.array([sd*.5*math.sin(v*5),0,.6*math.sin(math.pi*v)])*(1-v);a=pj(s,p)
                    if a:L.append(a[0])
                if len(L)>3:c.drawPath(taper(resamp(L[::-1],14),[1,10,18]),fillp('FFC04A',.95));c.drawPath(ell(*L[0],11,11),fillp('FFF6D0'))
        im=over(im,f)
        if q0 is not None:im=flame(im,s,mo,3.4*S01((t-b+.2)/.5)*(1-S01((t-E)/.14))+.01,t,False)
        return vig(im,.45)
    return DCam('W_rokuji',[m],C((0,(-1.5,10.6,1.3),(.1,5.6,3.1),21,4),(1.4,(-1.1,11.6,1.0),(.05,6.,2.8),19.5,0),(T,(-.8,12.4,.9),(0,6.,2.6),18.5,-3)),dark=lambda t:S01((t-b-.4)/(E-b-.4)),lights=lambda t:[(0,6.4,4.2,4.8*(1-S01((t-E)/.12))+.02,'FFB45A')],key=lambda t:((1.7,13.,2.4),(0,5.4,2.4),30,18,tuple(q*(1-S01((t-E+.3)/.3)) for q in(.70,.54,.46))),pre=pre,post=post,seed=218,hk=.7,rim=.36)

# ------------------------------------------------------------------ the lane with nobody's light on
NL=[(0,0,-500,.1,'000000')]
def scatter(n,seed,y0=9.,y1=16.):r=np.random.default_rng(seed);return [(r.uniform(-1.8,1.8),r.uniform(y0,y1),r.uniform(1.1,1.7),r.uniform(0,6.3),r.uniform(2,4)) for _ in range(n)]
@shot
def ai(T):   # two hundred people being brave
    L=[('cop',-.75,8.9,20),('sumo',.75,9.6,-16),('gran',.05,8.35,0),('nurse',1.55,8.9,-34),('chef',-1.6,9.7,36),('cabbie',-.10,10.3,160),('builder',1.75,10.6,200),('girl',-1.15,10.9,-150),('suit',.65,11.3,30),('rider',-1.8,11.8,60),('omari',1.3,12.2,-40)]
    B_=crowd(L,lambda i,t:(-.10*(i in(1,)) *S01(t/1.),0,.05*abs(math.sin(t*23+i))*(i==1)),270,F=lambda i:[(0,'worry'),(1.2+.1*i,'shock' if i%2 else 'worry'),(2.3,'shock')],K=lambda i:[(0,D(turn=L[i][3],shr=.07,bend=4)),(.7+.12*i,D(ht=(-1)**i*30,tw=(-1)**i*10),1.4),(1.7+.09*i,D(ht=(-1)**(i+1)*26),1.4),(2.45,D(ht=0,turn=0,bend=-8,sq=1.03),2.4)],wob=1.5,lively=1.6)
    fl=lambda t:.25+.75*(1-(1.35<t<1.45)-(1.55<t<1.62)-(t>2.2 and t<2.28))
    def key(t):q=B_[0].tip.get('r') if hasattr(B_[0],'tip') else None;return ((-.3,6.5,.55),(.2,9.4,1.2),12,20,tuple(k*fl(t) for k in(.95,.86,.66)))
    return LCam('W_kurai',B_,C((0,(-.55,5.7,.95),(.05,9.6,1.20),28,-3),(T,(.45,5.8,.92),(.05,9.6,1.22),29,4)),lights=LITE(B_,r=2.6),key=key,post=lambda im,t,s:vig(beams(im,s,tips(B_),k=.85),.65),seed=219,hk=.8,rim=.34)
def tall(K,seed,x=0.,y=5.4,**o):return Actor('tall',K,[(0,'calm')],((0,'open',o.pop('rh','fist')),),k=KT,seed=seed,air=o.pop('air',None) or P(x,y),lively=.7,**o)
def lglow(im,s,m,t,k=1.,z=.10):F,h=m.B.at['head'];return flame(im,s,np.asarray(h)+np.asarray(F)@np.array([0,0,z])*KT*1.65,4.2*k*(1+.04*math.sin(t*19)),t,False)
@shot
def aj(T):   # one light comes on.  it's his face
    on=lambda t:(S01((t-.22)/.05)*(1-S01((t-.34)/.04)))*.7+S01((t-.52)/.06)
    m=tall([(0,D(turn=180,bend=30,hp=16,hr=8,hz=-.2)),(.6,D(bend=26,hp=2,hr=-8),1.6),(1.2,D(hr=6,bend=34),1.2)],271)
    return DCam('W_kurai',[m],face_cam(m,(.55,3.7,-.45),.14,36,42,-6,5,T,.10),dark=lambda t:1-.88*on(t),lights=lambda t:[(0,6.2,3.6,.05+4.6*on(t),'FFA04A'),(0,3.4,2.5,.05+3.*on(t),'FF7A3A')],key=lambda t:((.5,8.6,2.2),(0,5.8,3.3),12,20,tuple(on(t)*k for k in(1.05,.72,.40))),post=lambda im,t,s:vig(lglow(im,s,m,t,.62*on(t)+.01),.6),seed=220,hk=.9,rim=.40)
@shot
def ak(T):   # two hundred people leaving
    m=tall([(0,D(turn=180,bend=26,hp=14,lx=-.7,rx=.7,ly=-.2,ry=-.2,lz=.25,rz=.25)),(1.3,D(bend=16,hr=9,hp=8),1.),(2.2,D(hr=-6),1.)],272,rh='open',walk=lambda t:D(ph=t*.62,step=.42,run=0),air=lambda p,t:dict(p,x=.15,y=4.9+3.7*t));LN=[-1.55,-.95,-.35,.25,.85,1.45]
    L=[('cop',1,9.4),('sumo',4,9.9),('gran',3,11.3),('nurse',5,10.6),('chef',0,10.4),('cabbie',2,9.0),('girl',1,10.9),('builder',5,9.0),('suit',0,8.9),('rider',4,8.6)];B_=[];V0=4.3
    for i,(n,l,y) in enumerate(L):
        h=HO.get(n,());u=dict(UPS.get(n,{}));[u.setdefault(q,(.30 if q=='r' else -.30,-.26,.62)) for q,_ in h]
        B_.append(Hunter(n,[(0,D(turn=180,bend=10,lx=-.32,rx=.32,ly=-.3,ry=-.3,lz=.62,rz=.62)),(.8+.13*i,D(ht=(-1)**i*70,tw=(-1)**i*20),2.),(1.2+.13*i,D(ht=0,tw=0),2.)],[(0,'shock'),(1.5+.1*i,'worry' if i%3 else 'shock')],((0,'open','open') if not h else (0,'fist','fist'),),seed=280+i,hold=h,up=u,wob=2.2,lively=1.8,walk=lambda t,i=i,n=n:D(ph=.31*i+t*(3.0 if n!='gran' else 4.2),step=.50 if n!='gran' else .32,run=1.),air=lambda p,t,x=LN[l],y=y,i=i:dict(p,x=x+.06*math.sin(t*4+i),y=y+V0*t+.35*math.sin(t*1.7+i))))
    def cam(t):u=t/T;return np.array([.75-1.1*u,15.0+V0*t,.55+.10*u]),np.array([.10-.1*u,8.4+V0*t*.98,2.05]),20.5,-4+8*u
    return DCam('W_kurai',[m]+B_,cam,dark=lambda t:.42,lights=lambda t:LITE(B_,r=2.4)(t)[:8]+[(0,6.0+3.7*t,3.8,5.0,'FFA04A')],key=lambda t:((.5,14.9+V0*t,1.1),(0,9.5+V0*t,1.1),30,16,(.92,.80,.60)),post=lambda im,t,s:vig(over(lglow(beams(im,s,tips(B_),k=.6),s,m,t,1.1),lambda c:feet(c,s,t,B_[:4])),.5),seed=221,hk=1.3,rim=.40)
def heldjar(a,h='l',k=1.,on=True):   # the jar hanging from somebody's fist by its wire
    st={}
    def f(t):
        c,F=a.B.at['hands'][h];c=np.asarray(c)+np.asarray(F)@np.array([.055,-.02,0])*a.b['hk']*a.k;sw=9*math.sin(t*5.1+1);p=c-ry(sw)@np.array([0,0,.275*k]);st['p']=p+ry(sw)@np.array([0,0,.045*k]);return jar(p,ry(sw),k)
    f.st=st;return f
@shot
def al(T):   # the lane is found now.  he stays behind, to hold it
    G0=2.05;m=tall([(0,D(turn=180,bend=6,hp=6,lx=-.5,rx=.5,ly=-.1,ry=-.1,lz=-.1,rz=-.1)),(G0,D(bend=-6,hp=4,sq=1.02),1.4),(G0+.30,D(lx=-1.10,rx=1.10,ly=-.16,ry=-.16,lz=.40,rz=.40,bend=8,hz=-.10,sq=.98),2.2),(3.6,D(bend=12,hz=-.16),1.)],273,y=7.4,rh='open')
    a=kid([(0,D(turn=170,hp=-10)),(2.6,D(turn=165,hp=-22),1.),(3.7,D(turn=190),1.)],[(0,'worry')],seed=274,air=P(.30,3.1));w=hers([(0,D(turn=165)),(2.9,D(turn=150,ht=10),1.)],[(0,'smirk')],-.85,3.5,275,ex=lambda p,t:dict(p,rx=.36,ry=-.10,rz=.02,sd=(.16,-.1,1.),cut=6))
    br=Brolly(lambda t:D(x=1.35,y=3.7,z=.10*abs(math.sin(t*5)),turn=170,lean=6*math.sin(t*4),mo=.3,lid=.2));X=scatter(22,8,17,34)
    def post(im,t,s):return vig(lglow(beams(im,s,[(np.array([x,y-.55*t,z+.05*math.sin(t*6+a)]),np.array([.22*math.sin(t*b*.4+a),-.97,.0])) for x,y,z,a,b in X],k=.55),s,m,t,.7),.55)
    return DCam('W_kurai',[m,a,w],jolt(C((0,(.35,-1.3,1.25),(.1,7,2.0),25,-3),(2.0,(.20,-1.0,.95),(.05,7,2.15),25,0),(T,(-.05,-.2,.70),(0,7,2.35),24,3)),[(G0+.42,.05)]),dark=lambda t:.42,props=lambda t:[br(t)],lights=lambda t:[(0,8.2,4.2,5.6,'FFA04A'),(0,6.2,3.4,4.4,'FF7A3A')],key=lambda t:((0,12.5,3.4),(0,5.,1.6),40,22,(.95,.62,.34)),post=post,seed=222,hk=.6,rim=.44)
@shot
def am(T):   # a small flame in a jar
    a=kid([(0,D(turn=196,hp=-26,lx=-.18,rx=.18,ly=-.30,ry=-.30,lz=.10,rz=.10)),(.95,D(hp=-6,lx=-.10,rx=.10,ly=-.40,ry=-.40,lz=.17,rz=.17),1.8),(2.05,D(hp=-24,hr=7),1.1)],[(0,'wow'),(1.35,'smile'),(2.25,'worry')],((0,'open','open'),),seed=276,air=P(.05,3.1),lively=.6)
    m=tall([(0,D(turn=40,bend=44,hz=-.40,hp=6,rx=.34,ry=.05,rz=-.30)),(1.8,D(bend=32,hz=-.30,hr=8,hp=12),.8)],277,x=-1.75,y=4.95);b0=m.air;jp={}
    def air(p,t):
        p=b0(p,t);u=S01((t-.05)/.85)-S01((t-1.45)/.9);g=np.array([-.95,4.35,1.9])*(1-u)+np.array([-.12,3.78,1.62])*u;o=np.array([p['x'],p['y'],0]);x,y,z=aim((p['x'],p['y']),p['turn'],m.b,o+(g-o)/KT);return dict(p,lx=x,ly=y,lz=z)
    m.air=air
    def J(t):
        h=np.asarray(m.B.at['hands']['l'][0]);l,r=[np.asarray(a.B.at['hands'][q][0]) for q in 'lr'];c=(l+r)/2+np.array([.0,.03,-.02]);u=S01((t-.95)/.22);p=(h-np.array([0,0,.37]))*(1-u)+c*u;jp['p']=p;return p
    return DCam('W_kurai',[a,m],C((0,(1.15,6.1,1.10),(-.22,3.55,1.26),27,3),(T,(.85,5.55,1.06),(-.12,3.4,1.18),32,-3)),dark=lambda t:.40,props=lambda t:[jar(J(t),np.eye(3),1.05)],lights=lambda t:[(*(jp.get('p',np.array([0,3.6,1.2]))+np.array([0,.1,.1])),2.4,'FFB45A'),(-1.2,4.6,3.2,3.0,'FF8A3A')],key=lambda t:((.9,5.4,1.1),(0,3.1,1.35),24,11,(1.45,1.08,.66)),post=lambda im,t,s:vig(flame(im,s,jp['p']+np.array([0,0,.055]),1.1,t),.55),seed=223,hk=.4,rim=.44)
# ------------------------------------------------------------------ number three
def bxp(c,s,cols,ln=1.,st=None):return Part(lambda p:np.max(np.abs(p-A(*c))-A(*s),axis=1),tuple(np.array(c)-s-.03),tuple(np.array(c)+s+.03),st or max(.012,min(s)*.6),['x'],cols,ln)
_DR={}
def slab(k,x,y,z,yaw=0.,pitch=0.):   # a door that moves: 'toi' green, 'cub' mustard, 'red' hers.  Hinge at the origin edge
    if k not in _DR:
        w,h,c1,c2=dict(toi=(1.18,2.14,('5A7A76','34504E'),('D8E0D0','8A9A90')),cub=(1.00,1.92,('D8B45A','9A7A3A'),('9A7A3A','5A4420')),red=(1.24,2.42,('D8223A','8A1034'),('FFD86A','A8702A')))[k]
        g=lambda f,lo,hi,c,ln:Part(f,lo,hi,.016,['x'],c,ln);_DR[k]=[g(lambda p:np.maximum(np.maximum(np.abs(p[:,0]-w/2)-w/2,np.abs(p[:,2]-h/2)-h/2),np.abs(p[:,1])-.030),(-.05,-.06,-.05),(w+.05,.06,h+.05),c1,1.),g(lambda p:np.minimum(np.linalg.norm(p-A(w*.88,-.06,h*.48),axis=1),np.linalg.norm(p-A(w*.88,.06,h*.48),axis=1))-.042,(w*.88-.08,-.13,h*.48-.08),(w*.88+.08,.13,h*.48+.08),c2,.8)]+[g(lambda p,a=a,b=b:np.maximum(np.maximum(np.abs(p[:,0]-w/2)-w*.34,np.abs(p[:,2]-(a+b)/2*h)-(b-a)/2*h),np.abs(p[:,1])-.040),(w*.1,-.07,a*h-.05),(w*.9,.07,b*h+.05),(c1[0],c1[1]),.8) for a,b in((.07,.44),(.54,.93))]
    R=rz(yaw)@rx(pitch);return [put(q,R,np.array([x,y,z],float),1.) for q in _DR[k]]
CUT=dict(l=(-.26,-.42,.26),r=(.26,-.42,.26))
@shot
def b1(T):   # arrested, in a toilet
    k=.62;an=lambda t:0 if t<k else 108*E3_((t-k)/.22)-16*math.exp(-(t-k-.2)*4)*math.sin((t-k-.2)*14)*(t>k+.2)
    X=[('cop2',.12,-4.75),('cop',-.62,-5.6),('nurse',.55,-6.1),('suit',-.25,-6.9),('gran',.35,-7.4)]
    def mk(i,t):u=max(0,t-k-.10-.09*i);d=[2.3,3.0,3.1,2.7,3.6][i]*S01(u/(.95+.12*i));return ([-.05,-.95,1.35,.25,.55][i]*S01((u-.15)/.7),d,0)
    B_=crowd([(n,x,y,180) for n,x,y in X],mk,290,F=lambda i:[(0,'angry'),(k+.9,'sus'),(k+1.7,'stern')],K=lambda i:[(.38,D(bend=-14,raz=.62,ray=-.52,rap=30) if i==0 else D(),2.6),(k+.16,D(bend=6,raz=0,ray=0,rap=0) if i==0 else D(),2.6),(k+1.0+.08*i,D(ht=(-1)**i*34),1.3),(k+1.7+.06*i,D(ht=(-1)**(i+1)*22),1.3)],walk=lambda i,t:D(ph=.2*i+mk(i,t)[1]*.85,step=.34 if k+.1+.09*i<t<k+1.05+.2*i else .01,run=0))
    def post(im,t,s):return vig(beams(im,s,tips(B_) if t>k+.05 else [],k=.8),.5)
    return LCam('W_benjo',B_,jolt(C((0,(1.9,1.3,.60),(0,-4.2,1.30),25,4),(k,(1.75,1.15,.60),(0,-4.2,1.25),25,2),(T,(1.2,1.75,.85),(-.05,-2.4,1.15),25,-4)),[(k,.12)]),props=lambda t:[slab('toi',-.59,-4.16,0,an(t) if t>=k else 0)],lights=LITE(B_,r=2.4),key=lambda t:((1.,.6,2.7),(0,-3.4,.9),30,14,(.52,.62,.50)),post=post,seed=231,hk=1.,rim=.32)
CX,CY=2.475,3.92
@shot
def b2(T):   # the only place left to hide
    kn=[.35,.55,.75,1.30,1.45,1.60];sh=lambda t:sum(math.exp(-(t-q)*16)*math.sin((t-q)*70)*(t>q) for q in kn)
    a=kid([(0,D(turn=180,bend=-10,hp=-14,lx=-.34,rx=.34,ly=.12,ry=.12,lz=.16,rz=.16,lax=-.06,rax=.06,shr=.06)),(1.2,D(ht=34,hp=-20),2.)],[(0,'scared'),(.36,'shock'),(1.0,'scared')],((0,'open','open'),),seed=300,air=lambda p,t:dict(p,x=CX,y=2.80+.02*sh(t),bend=p['bend']+4*sh(t)))
    jr=np.array([CX+.10,4.22,.915])
    return LCam('W_benjo',[a],jolt(C((0,(CX-.45,4.32,2.30),(CX+.02,2.75,1.02),20,-6),(T,(CX-.25,4.25,2.10),(CX+.02,2.75,1.08),21,5)),[(q,.035) for q in kn]),props=lambda t:[slab('cub',1.98,2.45+.02*sh(t),.18,0),jar(jr,np.eye(3),.9)],lights=lambda t:[(CX,4.0,1.3,2.4,'FFB45A')],key=lambda t:((CX-.3,4.1,2.6),(CX,2.8,1.),20,8,(1.0,.98,.80)),post=lambda im,t,s:vig(flame(im,s,jr+np.array([0,0,.05]),1.,t),.5),seed=232,hk=.7,rim=.36)
def three(K,F_,x,y,seed,tk=(),k=1.,ex=None,**o):   # she hardly moves.  Her head tips when she talks
    X=x if callable(x) else (lambda t:x);Y=y if callable(y) else (lambda t:y)
    def air(p,t):
        p=dict(p,x=X(t),y=Y(t))
        for a,g in tk:
            v=g(t-a)
            if v:p['hp']=p.get('hp',0)-dict(A=7,O=5,E=3,M=0)[v];p['sq']=p.get('sq',1)*(1+dict(A=.022,O=.018,E=.01,M=0)[v])
        return ex(p,t) if ex else p
    return Actor('toilet',K,[(0,'calm')],o.pop('G_',((0,'relax','relax'),)),seed=seed,air=air,k=k,lively=.6,**o)
@shot
def b3(T):   # hold your nose
    g=talk('three',.10,1.50);h=.22;zz=lambda t:-1.6*(t<h)-.95*(t>=h)+1.05*E3_((t-h)/.34)-.10*S01((t-h-.34)/.2)
    w=three([(0,D(turn=0,bend=0,hp=20,lx=-.12,rx=.12,ly=-.1,ry=-.1,lz=.0,rz=.0)),(h+.35,D(hp=-6,lx=-.26,rx=.26,ly=-.18,ry=-.18,lz=.12,rz=.12,hr=8),1.8),(1.55,D(rx=.05,ry=-.30,rz=.47,hr=-8),2.6)],None,CX,CY-.03,301,[(.62,g)],k=.80,ex=lambda p,t:dict(p,z=zz(t)),G_=((0,'open','open'),(1.55,'open','fist')))
    w.b=dict(w.b,post=lambda s,k,p,g_:[]);w.B.b=w.b
    def post(im,t,s):
        def f(c):
            for i in range(7):splash(c,s,(CX+.17*math.cos(i*.9),CY-.06+.17*math.sin(i*.9),.42),t-h-.012*i,1.15,11,i,.46)
            r=np.random.default_rng(3)
            for i in range(10):
                an=r.uniform(-2.6,-.5);u=(t-h-.45-.09*i)
                if u>0:p=pj(s,(CX+.20*math.cos(an),CY-.06+.22*math.sin(an),max(.02,.42-3.*u*u)));p and c.drawPath(ell(*p[0],7,12),fillp('BFE8FF',.9))
        return vig(over(im,f),.5)
    return LCam('W_benjo',[w],jolt(C((0,(CX-.30,2.55,1.12),(CX,CY,.70),23,-4),(T,(CX-.20,2.55,1.08),(CX,CY,.88),26,4)),[(h+.05,.05)]),props=lambda t:[jar((CX+.13,4.22,.915),np.eye(3),.9)],lights=lambda t:[(CX,4.0,1.3,2.2,'FFB45A'),(CX,3.6,.7,1.8,'8AE8FF')],key=lambda t:((CX-.9,2.4,2.4),(CX,CY,.9),20,8,(.60,.70,.66)),post=post,seed=233,hk=.7,rim=.38)
@shot
def b4(T):   # and down
    a=kid([(0,D(turn=0,lx=-.5,rx=.5,lz=.75,rz=.75,lax=-.14,rax=.14,lap=30,rap=30))],[(0,'shock'),(.6,D(name='hurt'))],((0,'open','open'),),seed=302,air=lambda p,t:dict(p,x=0,y=0,z=40.,lay=.3*math.sin(t*19),ray=-.3*math.sin(t*19)),lively=2.2)
    def cam(t):   # he is the one going round
        u=t/T;an=7.4*u**1.35;d=3.2+26*u**2.1;q=1.05*(1-u)**.8;return np.array([.9*math.sin(an*.8),-d,40.75+q*math.cos(an)*d*.16]),np.array([q*math.sin(an)*d*.17,0,40.75+q*math.cos(an)*d*.17]),30.,math.degrees(an)*.95
    def pre(im,t,s):
        def f(c):
            c.drawPaint(fillp('0E3E66'));o=V(960,540);sp=t*9.5
            for k,cl in enumerate(('2A7AB0','3E9AD0','7AD0F0','1A5A90','DFF8FF','2E8AC0','0A2A4E')):
                P1_=[];P2_=[];wd=[.62,.5,.2,.45,.09,.35,.3][k]
                for q in np.linspace(0,1,60):r=1250*(1-q)**1.55+26;b=q*8.2+sp+k*.8976;P1_.append(o+V(math.cos(b)*r,math.sin(b)*r*.86));P2_.append(o+V(math.cos(b+wd)*r,math.sin(b+wd)*r*.86))
                p=poly(P1_+P2_[::-1]);c.drawPath(p,fillp(cl))
            c.drawPath(ell(960,540,42,36),fillp('04101E'))
            r=np.random.default_rng(int(t*30));[c.drawPath(ell(960+math.cos(a)*q,540+math.sin(a)*q*.86,5+q*.016,5+q*.016),fillp('F2FCFF')) for a,q in zip(r.uniform(0,6.28,26),r.uniform(90,900,26))]
        return over(np.zeros_like(im),f)
    return LCam('W_mizu',[a],cam,pre=pre,key=lambda t:((2,-3,43),(0,0,40.8),40,30,(.8,.95,1.05)),post=lambda im,t,s:vig(im,.6),seed=234,hk=.3,rim=.4)
_DK=None
def duck(x,y,z=0.,turn=0.,k=1.15,tilt=0.,ht=0.):
    global _DK
    if _DK is None:
        q=lambda f,lo,hi,st,c,ln=.9:Part(f,lo,hi,st,['x'],c,ln);Y_=('FFD23E','D8862A')
        _DK=([q(lambda p:np.maximum(U(.04,elp(p,(0,.02,.075),(.145,.200,.120)),elp(p,(0,.20,.15),(.05,.08,.06))),-p[:,2]-.02),(-.18,-.24,-.04),(.18,.32,.26),.0095,Y_)]+[q(lambda p,s=s:elp(p,(s*.125,.05,.10),(.040,.110,.060)),(s*.125-.06,-.09,.02),(s*.125+.06,.19,.19),.0085,Y_)for s in(-1,1)],
             [q(lambda p:np.linalg.norm(p-A(0,-.13,.285),axis=1)-.108,(-.13,-.26,.15),(.13,.0,.42),.0085,Y_),q(lambda p:np.maximum(elp(p,(0,-.250,.265),(.062,.062,.026)),-9),(-.09,-.33,.22),(.09,-.17,.31),.0065,('FF7A2A','B83E1A'))]+[q(lambda p,s=s:np.linalg.norm(p-A(s*.052,-.214,.318),axis=1)-.0185,(s*.052-.03,-.245,.285),(s*.052+.03,-.18,.35),.005,('1A1030','1A1030'),.0) for s in(-1,1)])
    R=rz(turn)@ry(tilt);R2_=rz(turn+ht)@ry(tilt);o=np.array([x,y,z],float);return [put(q,R,o,k) for q in _DK[0]]+[put(q,R2_,o,k) for q in _DK[1]]
wave=lambda t,s:.025*math.sin(t*3.1+s)-.01
def rings(c,s,L,t,cl='CFF8FF'):   # slow rings round whoever is standing in the water
    for x,y,sd in L:
        for j in range(2):
            u=(t*.8+j*.5+sd)%1;P_=[pj(s,(x+(.16+.42*u)*math.cos(a),y+(.16+.42*u)*math.sin(a),.012)) for a in np.linspace(0,6.283,24)]
            if all(P_):c.drawPath(spline([p[0] for p in P_],True),strk(cl,3.2*(1-u),.75*(1-u)))
@shot
def b5(T):   # every toilet door in the city opens here
    h=.95;Y0=3.6;a=kid([(0,D(turn=0,bend=-20,lx=-.5,rx=.5,lz=.7,rz=.7,lap=30,rap=30)),(h-.03,D(bend=34,hz=-.34,sq=.82,lx=-.34,rx=.34,ly=-.3,ry=-.3,lz=.0,rz=.0,lap=0,rap=0),5.),(h+.45,D(bend=4,hz=0,sq=1.02,hp=-10),2.2),(h+1.0,D(ht=30,hp=-12,turn=160),1.4),(h+1.9,D(ht=-34,turn=190),1.2),(h+2.7,D(ht=10),1.2)],[(0,D(name='hurt')),(h+.4,'shock'),(h+1.4,'wow')],((0,'open','open'),),seed=303,air=lambda p,t:dict(p,x=-.45,y=Y0,z=max(0,4.3*(1-(t/h)**2)) if t<h else .3*max(0,math.sin((t-h)*math.pi/.3))*(t<h+.3)),lively=1.5)
    w=three([(0,D(turn=10,hp=0)),(h+.6,D(ht=-14,hr=8),1.2),(h+1.7,D(turn=172,ht=0,hr=0),1.5)],None,.55,lambda t:5.3+.95*max(0,t-h-2.2),304,walk=lambda t:D(ph=max(0,t-h-2.2)*1.6,step=.22 if t>h+2.2 else .01,run=0))
    DD=[(-1.3,2.0,40,1),(1.5,3.0,-60,2),(-1.6,5.6,80,3),(.2,6.9,200,4),(-1.2,8.6,20,5),(1.7,8.2,-120,6),(-.5,11.,60,7),(1.2,11.8,10,8)]
    def cam(t):u=E3_(t/1.5);v=S01((t-1.2)/(T-1.2));return np.array([.9*(1-u)-.15*v,-1.7+.9*u+.5*v,2.6-1.55*u+.10*v]),np.array([0,7.5,2.1+.10*v]),16.5+1.5*v,-168*(1-u)+4*v-2
    def post(im,t,s):
        def f(c):
            ringw(c,s,(-.45,Y0),t-h,2.6,'DFFBFF',.6);[splash(c,s,(-.45+.3*math.cos(i),Y0+.3*math.sin(i),.03),t-h-.01*i,2.4,12,i,.55) for i in range(6)];rings(c,s,[(.55,w.p['y'],.2)]+([(-.45,Y0,.6)] if t>h+.7 else []),t)
        return vig(over(im,f),.35)
    return LCam('W_mizu',[a,w],jolt(cam,[(h,.08)]),props=lambda t:[duck(x+.05*math.sin(t+s),y,wave(t,s),q+8*math.sin(t*.9+s),1.15,4*math.sin(t*2+s)) for x,y,q,s in DD],key=lambda t:((0,.4,3.6),(0,5,.4),30,20,(.55,.66,.72)),post=post,seed=235,hk=.6,rim=.36)
def three_walks(v=.85,y0=6.2):return lambda t:y0+v*t
@shot
def b6(T):   # sixty years
    y=lambda t:8.0+.80*t;w=three([(0,D(turn=180,hp=4)),(1.1,D(ht=22),1.),(2.0,D(ht=0),1.)],None,.40,y,305,walk=lambda t:D(ph=t*1.45,step=.24,run=0),ex=lambda p,t:dict(p,lx=-.16,ly=-.06,lz=-.12,rx=.16,ry=-.06,rz=-.12))
    a=kid([(0,D(turn=180,hp=-8,ht=26)),(1.0,D(ht=-28,hp=-16),1.2),(2.0,D(ht=16,hp=-4),1.2)],[(0,'wow'),(1.6,'worry')],((0,'fist','relax'),),seed=306,walk=lambda t:D(ph=.3+t*1.30,step=.30,run=0),air=lambda p,t:dict(p,x=-.62,y=y(t)-1.0,lx=-.30,ly=-.26,lz=.16));J=heldjar(a)
    DD=[(-1.5,9.6,120,1),(1.55,8.6,-40,2),(1.2,6.0,30,3),(-1.4,6.6,-160,4),(.1,5.0,10,5),(1.6,11.3,-90,6),(-1.7,4.2,60,7)]
    return LCam('W_mizu',[a,w],lambda t:(np.array([.75-.35*t/T,y(t)+3.0,.62+.12*t/T]),np.array([-.08,y(t)-.6,.98]),26+1.5*t/T,-4+7*t/T),props=lambda t:[J(t)]+[duck(x,yy,wave(t,s),q+6*math.sin(t+s),1.15,4*math.sin(t*2+s)) for x,yy,q,s in DD],lights=lambda t:[(-.9,y(t)-1.2,1.1,2.0,'FFB45A')],key=lambda t:((1.6,y(t)+3.6,3.2),(0,y(t),.8),30,14,(.60,.70,.76)),post=lambda im,t,s:vig(flame(over(im,lambda c:rings(c,s,[(.40,y(t),.2),(-.62,y(t)-1.,.6)],t)),s,J.st['p'],.95,t),.4),seed=236,hk=.8,rim=.36,blur=.9,near=5.)
@shot
def b7(T):   # where do the ducks come from?
    a=kid([(0,D(turn=58,hp=20,bend=10)),(.25,D(bend=34,hz=-.16,hp=18,rx=.26,ry=-.38,rz=-.12),1.4),(1.25,D(bend=6,hz=0,hp=-4,turn=104,rx=.20,ry=-.34,rz=.24),1.8)],[(0,'sus'),(1.2,'worry')],((0,'fist','relax'),(1.1,'fist','point')),seed=307,talk=[(.18,talk('inky3',3.38,5.30))],air=lambda p,t:dict(p,x=-.62,y=9.6,lx=-.28,ly=-.20,lz=.14));J=heldjar(a)
    w=three([(0,D(turn=180)),(1.55,D(ht=-20),1.)],None,.75,12.3,308)
    dx=lambda t:.28-.42*(1-E3_(t/.5));bp=lambda t:.03*math.exp(-abs(t-.35)*8)
    return LCam('W_mizu',[a,w],C((0,(1.35,7.55,.34),(-.18,9.75,.66),27,3),(T,(1.15,7.35,.40),(-.22,9.8,.76),27,-3)),props=lambda t:[J(t),duck(dx(t)-.02,9.05+bp(t),wave(t,1),-62+8*math.sin(t*2),1.2,5*math.sin(t*2.4),-18*S01((t-1.)/.3)),duck(1.7,11.3,wave(t,2),-120,1.15,3*math.sin(t*2)),duck(-1.6,11.6,wave(t,3),60,1.15,3*math.sin(t*2+1))],lights=lambda t:[(-.9,9.4,1.0,2.0,'FFB45A')],key=lambda t:((1.9,6.8,2.8),(-.3,9.6,.7),20,12,(.62,.70,.74)),post=lambda im,t,s:vig(flame(over(im,lambda c:rings(c,s,[(-.62,9.6,.6),(.75,12.3,.1)],t)),s,J.st['p'],.95,t),.42),seed=237,hk=.6,rim=.36,blur=1.0,near=3.6)
@shot
def b8(T):   # we don't talk about the ducks
    g=talk('three',2.72,4.68);w=three([(0,D(turn=180)),(.12,D(turn=16,hp=4),1.9),(1.7,D(hr=10,hp=8),1.2)],None,.10,11.6,309,[(.34,g)])
    r=np.random.default_rng(12);DD=[(sx*r.uniform(.55,2.2),11.0+r.uniform(-.6,3.6),r.uniform(0,6)) for i in range(13) for sx in((-1)**i,)]
    def props(t):
        o=[]
        for i,(x,y,s) in enumerate(DD):   # one after another they all turn round
            e=cp(t);an=math.degrees(math.atan2(e[0]-x,-(e[1]-y)));u=E3_((t-.95-.045*i)/.16);o.append(duck(x,y,wave(t,s),an+(170*(1-u) if i%2 else -150*(1-u)),1.15,3*math.sin(t*2+s)*(1-u)))
        return o
    cm=C((0,(-.40,8.1,.86),(.08,11.6,.86),28,-2),(T,(-.25,8.7,.80),(.06,11.6,.84),32,2));cp=lambda t:cm(t)[0]
    return LCam('W_mizu',[w],cm,props=props,key=lambda t:((-1.4,8.0,3.2),(0,11.7,.7),30,12,(.62,.72,.78)),post=lambda im,t,s:vig(over(im,lambda c:rings(c,s,[(.10,11.6,.2)],t)),.5),seed=238,hk=.35,rim=.36)
WX,WY=.10,14.2
@shot
def b9(T):   # he looks.  everyone does that
    g=talk('three',5.86,7.10);w=three([(0,D(turn=12,hp=-8)),(1.35,D(hr=-8,hp=-2),1.1)],None,WX,WY,310,[(1.50,g)])
    a=kid([(0,D(turn=162,hz=-.05,bend=12,hp=12)),(.45,D(bend=24,hz=-.10,hr=14,rx=.16,ry=-.34,rz=.30),1.2),(1.02,D(bend=-18,hz=0,hr=0,sq=1.05,lx=-.34,rx=.36,ly=-.12,ry=-.18,lz=.36,rz=.50),3.6),(1.8,D(bend=4,sq=1.,lz=.1,rz=.1,hp=0),1.6)],[(0,'sus'),(.7,'wow'),(1.0,'shock'),(2.1,'guilty')],((0,'relax','point'),(1.0,'open','open')),seed=311,air=lambda p,t:dict(p,x=WX-.10,y=WY-.98-.50*E3_((t-1.02)/.35)))
    return LCam('W_mizu',[a,w],C((0,(2.35,13.35,.92),(.02,13.66,.92),22,3),(1.0,(2.30,13.40,.92),(.02,13.62,.98),20.5,1),(T,(2.45,13.25,.90),(.02,13.50,.98),20,-3)),props=lambda t:[duck(-1.3,14.9,wave(t,1),-20,1.15),duck(1.5,16.2,wave(t,2),30,1.15)],key=lambda t:((2.5,12.2,2.8),(0,13.7,.8),24,12,(.62,.72,.78)),post=lambda im,t,s:vig(over(im,lambda c:rings(c,s,[(WX,WY,.2),(WX-.1,a.p['y'],.6)],t)),.42),seed=239,hk=.6,rim=.36,blur=1.,near=3.2)
@shot
def ba(T):   # mirrors only show what's there
    g=talk('three',8.02,10.25);w=three([(0,D(turn=6,hp=-4)),(1.6,D(hr=10,hp=2),1.),(2.5,D(hr=4,ht=-14),1.2)],None,WX,WY,312,[(.34,g)])
    def post(im,t,s):   # something passes across the glass that isn't in the corridor
        u=(t-1.75)/.75
        if 0<u<1 and w.B.__dict__.get('at'):
            F,h=w.B.at['head'];F=np.asarray(F);h=np.asarray(h);Q=lambda x,z:pj(s,h+F@np.array([x,-.105,z])*w.b['hdk'])
            P_=[Q(.088*math.sin(q),.108+.110*math.cos(q)) for q in np.linspace(0,6.283,26)];x=-.17+.34*u;E=[Q(x+.036*math.sin(q),.118+.052*math.cos(q)) for q in np.linspace(0,6.283,20)];B2=[Q(x-.075,-.02),Q(x-.058,.045),Q(x,.070),Q(x+.058,.045),Q(x+.075,-.02)]
            if all(P_) and all(E) and all(B2):
                def f(c):c.save();c.clipPath(poly([p[0] for p in P_]),skia.ClipOp.kIntersect,True);c.drawPath(poly([p[0] for p in B2]),fillp('1E2A5A',.92));c.drawPath(poly([p[0] for p in E]),fillp('FFF6F0',.95));c.drawPath(poly([p[0] for p in E]),strk('1E2A5A',4));c.restore()
                im=over(im,f)
        return vig(im,.5)
    return LCam('W_mizu',[w],face_cam(w,(-.22,-1.75,-.04),.09,40,62,3,-4,T,.10),key=lambda t:((-1.2,12.2,2.4),(0,14.2,1.1),16,12,(.62,.72,.80)),post=post,seed=240,hk=.4,rim=.36,blur=1.6,near=2.6)
@shot
def bb(T):   # they followed him down
    h=(.62,.80);X=[(-.55,17.0),(.62,17.6)];zz=lambda i,t:max(0,4.4-.5*22*max(0,t-.14-.16*i)**2);L=[('cop2',*X[0],0),('cop',*X[1],0)]
    B_=crowd(L,lambda i,t:(0,0,zz(i,t) if t<h[i] else .28*max(0,math.sin((t-h[i])*math.pi/.3))*(t<h[i]+.3)),320,F=lambda i:[(0,'shock'),(h[i]+.55,'angry')],K=lambda i:[(0,D(lx=-.5,rx=.5,lz=.7,rz=.7,lap=30,rap=30,bend=-10)),(h[i]-.03,D(bend=40,hz=-.40,sq=.84,lz=0,rz=0,lap=0,rap=0),5.),(h[i]+.42,D(bend=2,hz=0,sq=1.02),2.2)],wob=1.4,lively=1.6)
    a=kid([(0,D(turn=180,hp=-30)),(h[0],D(bend=-14,sq=1.05,shr=.08,lx=-.4,rx=.4,lz=.4,rz=.4),3.)],[(0,'shock')],((0,'open','open'),),seed=322,air=P(-.95,14.2));w=three([(0,D(turn=180)),(1.1,D(hr=8),1.)],None,.75,14.4,323)
    def post(im,t,s):
        def f(c):
            for i in(0,1):ringw(c,s,X[i],t-h[i],2.8,'DFFBFF',.55);[splash(c,s,(X[i][0]+.3*math.cos(q),X[i][1]+.3*math.sin(q),.03),t-h[i]-.01*q,2.6,13,q+i,.55) for q in range(6)]
            rings(c,s,[(.75,14.4,.2),(-.95,14.2,.6)],t)
        return vig(over(im,f),.42)
    return LCam('W_mizu',B_+[a,w],jolt(C((0,(.05,11.2,.55),(0,17.5,2.6),21,-5),(.7,(.05,11.3,.55),(0,17.5,1.55),22,-2),(T,(.05,11.2,.62),(0,17.5,1.25),22.5,3)),[(h[0],.08),(h[1],.08)]),props=lambda t:[duck(1.6,15.6,wave(t,1),200,1.15)],lights=lambda t:LITE(B_,r=2.2)(t),key=lambda t:((0,12,3.4),(0,17.4,.8),34,16,(.62,.70,.76)),post=post,seed=241,hk=.9,rim=.34)
@shot
def bc(T):   # she opens a door.  it's under them
    o=.62;X=[(-.42,17.1),(.48,17.35)];fall=lambda t:max(0,t-o-.16)
    B_=crowd([('cop2',*X[0],0),('cop',*X[1],0)],lambda i,t:(0,0,(lambda z:z if z>-2. else -60.)(.10*S01((t-o)/.12)-.5*17*fall(t-.05*i)**2)),330,F=lambda i:[(0,'angry'),(o,'shock')],K=lambda i:[(o+.02,D(lx=-.45,rx=.45,lz=.75,rz=.75,sq=1.06,bend=-6),3.4)],wob=1.4,lively=1.5)
    w=three([(0,D(turn=172)),(.30,D(rx=.18,ry=-.38,rz=.14),2.8),(o+.55,D(rx=.16,ry=-.10,rz=-.10,hr=8),1.4)],None,.95,14.9,331,G_=((0,'relax','point'),));an=lambda t:-100*E3_((t-o)/.22)+8*math.exp(-(t-o-.2)*5)*math.sin((t-o-.2)*16)*(t>o+.2)
    CR_=[(-.95,16.35),(1.0,16.35),(1.0,18.25),(-.95,18.25)]
    def hole(im,t,s):
        if t<o+.02:return im
        P_=[pj(s,(x,y,.012)) for x,y in CR_]
        if not all(P_):return im
        q=[p[0] for p in P_]
        def f(c):p=poly(q);c.drawPath(p,fillp('F6F2E8'));c.drawPath(p,strk('F6F2E8',26));ce=sum(q)/4;p2=poly([ce+(z-ce)*.93 for z in q]);c.drawPath(p2,fillp('140A2E'));c.drawPath(poly([ce+(z-ce)*(.93 if i<2 else .60) for i,z in enumerate(q)]),fillp('2A4A9A'));c.drawPath(p2,strk('1A0E34',5))
        return over(im,f)
    def red(t):   # her door, lying flat, swinging up
        a=max(0.,-an(t));R=rx(-90+a) if 0 else np.eye(3);return [put(q,rz(0)@rx(-90+a)@np.diag([1.55,1.,.80]),np.array([-.95,18.25,.03]),1.) for q in (slab('red',0,0,0) and _DR['red'])] if t>.02 else []
    return LCam('W_mizu',B_+[w],jolt(C((0,(-.55,12.7,2.55),(.15,17.0,.55),22,4),(T,(-.35,12.9,2.80),(.15,17.1,.40),23,-3)),[(o+.03,.06)]),props=lambda t:[red(t)],pre=hole,key=lambda t:((-1,13,3.6),(0,17,.3),34,16,(.62,.70,.76)),post=lambda im,t,s:vig(over(im,lambda c:(rings(c,s,[(.95,14.9,.2)],t),ringw(c,s,(0,17.2),t-o,2.6,'DFFBFF',.5))),.42),seed=242,hk=.6,rim=.34)
_PG=None
def penguin(x,y,turn=0.,k=1.,hop=0.,tilt=0.,ht=0.,flap=0.):
    global _PG
    if _PG is None:
        q=lambda f,lo,hi,st,c,ln=1.:Part(f,lo,hi,st,['x'],c,ln);N_=('2A3468','141A3E');W_=('FFFFFF','A8BCE0')
        _PG=dict(body=[q(lambda p:elp(p,(0,0,.30),(.165,.150,.290)),(-.20,-.19,-.02),(.20,.19,.62),.011,N_),q(lambda p:np.maximum(elp(p,(0,-.035,.270),(.135,.128,.245)),p[:,1]+.02),(-.17,-.19,.0),(.17,.02,.54),.010,W_,.6)]+[q(lambda p,s=s:elp(p,(s*.075,-.075,.012),(.062,.095,.022)),(s*.075-.08,-.19,-.02),(s*.075+.08,.04,.05),.008,('FFA02E','B85A1A'),.8) for s in(-1,1)],
            head=[q(lambda p:np.linalg.norm((p-A(0,-.01,.625))*A(1,1,1.02),axis=1)-.132,(-.16,-.17,.47),(.16,.15,.78),.009,N_),q(lambda p:np.maximum(np.minimum(elp(p,(-.055,-.035,.625),(.070,.112,.082)),elp(p,(.055,-.035,.625),(.070,.112,.082))),p[:,1]+.055),(-.15,-.17,.52),(.15,-.03,.73),.0075,W_,.5),q(lambda p:elp(p,(0,-.165,.605),(.036,.075,.022)),(-.05,-.26,.57),(.05,-.08,.64),.0065,('FFA02E','B85A1A'),.8)]+[q(lambda p,s=s:np.linalg.norm(p-A(s*.055,-.128,.650),axis=1)-.0175,(s*.055-.03,-.16,.62),(s*.055+.03,-.10,.68),.0048,('12102A','12102A'),.0) for s in(-1,1)],
            fin=[q(lambda p:elp(p,(0,0,-.13),(.020,.060,.150)),(-.04,-.08,-.30),(.04,.08,.04),.0085,N_,.8)])
    R=rz(turn)@ry(tilt);o=np.array([x,y,hop+.16],float)*np.array([1,1,1.])+np.array([0,0,.02]);H=rz(turn+ht)@ry(tilt);return [put(q,R,o,k) for q in _PG['body']]+[put(q,H,o,k) for q in _PG['head']]+[put(_PG['fin'][0],R@ry(s*(-14-flap)),o+R@np.array([s*.165,.0,.44])*k,k) for s in(-1,1)]
@shot
def bd(T):   # they come out in a zoo
    PG=worlds_part2.PENG;h0=.30;X=[('cop2',-.25,6.2,0),('cop',.28,6.5,0)]
    def mk(i,t):   # out of the door at a run, then the ice
        u=max(0,t-h0-.18*i);d=3.3*u if u<.62 else 2.05+1.25*(1-math.exp(-(u-.62)*2.2));return ([-1.0,1.05][i]*S01(u/1.2),-d,.16+.42*max(0,math.sin((u-.62)*math.pi/.36))*(.62<u<.98))
    fall=lambda i:h0+.18*i+.62
    B_=crowd(X,mk,340,F=lambda i:[(0,'angry'),(fall(i),'shock'),(fall(i)+1.3,'sus'),(3.2,'shock')],K=lambda i:[(fall(i),D(bend=-46,lx=-.55,rx=.55,ly=-.3,ry=-.3,lz=.7,rz=.7,lay=-.55,ray=-.62,laz=.45,raz=.50,lap=24,rap=24),4.),(fall(i)+.34,D(bend=-6,hz=-.86,lx=-.34,rx=.34,ly=.10,ry=.10,lz=-.80,rz=-.80,lay=-.74,ray=-.78,laz=.03,raz=.03,lap=38,rap=38,sq=.94),4.),(fall(i)+1.2,D(ht=(-1)**i*36,sq=1.),1.4),(3.0,D(ht=(-1)**(i+1)*30),1.6)],walk=lambda i,t:D(ph=.3*i+(t-h0)*2.9,step=.46 if h0+.18*i<t<fall(i) else .0,run=1. if t<fall(i) else 0),wob=.8,lively=1.3)
    for i,b in enumerate(B_):
        def air(p,t,a0=b.air,i=i):p=a0(p,t);u=S01((t-fall(i)-.12)/.25);return dict(p,rz=min(p['rz'],p['rz']*(1-u)-.62*u),ry=p['ry']+.12*u,lz=p['lz']*(1-u)-.62*u,ly=p['ly']*(1-u)+.12*u)
        b.air=air
    def props(t):
        o=[]
        for i,(x,y,q,k) in enumerate(PG):
            tx,ty=(-1.2,3.0) if x<0 else (1.3,3.2);an=math.degrees(math.atan2(tx-x,-(ty-y)));st=1.55+.055*i;u=E3_((t-st)/.18);hp=.16*max(0,math.sin((t-st)*math.pi/.24))*(st<t<st+.24)+.09*max(0,math.sin((t-h0-.02*i)*math.pi/.2))*(h0<t-.02*i<h0+.2);sh=S01((t-2.55)/1.4)*.30;dx,dy=(tx-x),(ty-y);L=math.hypot(dx,dy)+1e-6;wd=7*math.sin(t*11+i)*(2.55<t<3.95);o.append(penguin(x+dx/L*sh,y+dy/L*sh,q*(1-u)+an*u,k*1.05,hp,wd+2*math.sin(t*2+i)*(1-u),18*math.sin(t*1.7+i)*(1-u)+(20 if i%3==0 else 0)*S01((t-3.3)/.2),30*max(0,math.sin((t-st)*13))*(st<t<st+.5)))
        return o
    return LCam('W_zoo',B_,jolt(C((0,(-.9,-2.6,1.00),(.10,6,1.70),24,-3),(1.3,(-.55,-2.1,.80),(.05,4.6,1.15),25,0),(T,(.10,-1.2,.74),(.02,3.6,.98),24,2)),[(h0,.05),(fall(0)+.34,.06),(fall(1)+.34,.06)]),props=props,key=lambda t:((-2.4,-3.0,4.2),(0,4,.4),40,20,(.60,.66,.74)),post=lambda im,t,s:vig(beams(im,s,tips(B_),k=.4) if t<fall(0) else im,.38),seed=243,hk=.7,rim=.34)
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
