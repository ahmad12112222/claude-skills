"""Brock's punch: a moving test of the "saved every hit" look.  punch2.py OUT SCALE STEP shots"""
from cam3 import *;import subprocess
SH.clear();DU=dict(p1=2.8,p2=1.0,p3=3.1,p4=2.45,p5=.85,p6=.75,p7=1.25,p8=2.5,p9=1.15,pa=3.6)
IK,BR,LK=(1.55,3.42),(.60,4.05),(1.90,2.75)   # Inky, Brock, the dented locker
C=lambda *K:path(K)
DENT=lambda t:((2.2,2.86,1.02),.15)
P=lambda x,y:(lambda p,t:dict(p,x=x,y=y))
E_,F_=np.array([.69,-.72]),np.array([.72,.69]);pl=lambda s,d:np.array([-1.75,.15])+E_*s+F_*d   # the locker shots: s to the right of the picture, d away from it
IN=dict(sh=('2C2842','120E20'),tr=('4A4E66','282A44'));R2=('relax','relax');FF=('fist','fist')
HOLD=D(lx=-.10,ly=-.26,lz=.18,rx=.10,ry=-.26,rz=.18);UPS=D(lx=-.12,ly=-.24,lz=.40,rx=.12,ry=-.24,rz=.40)
def talk(k,a,b):   # mouth from the loudness of the real line
    f='vo2/%s.mp3'%k;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(x)//160;r=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1));r=np.convolve(r,np.ones(3)/3,'same');r/=np.percentile(r,95)
    def g(t):
        i=int((a+t)*100)
        if t<0 or t>b-a or i>=len(r):return None
        e=r[i];return None if e<.08 else 'M' if e<.24 else 'AEOEAAOE'[int(t*10.5)%8]
    return g
E3_=lambda u:1-(1-min(1,max(0,u)))**3
def vig(im,k=.3):yy,xx=np.mgrid[:H,:W]/SC;d=np.hypot((xx-960)/1150,(yy-540)/760);return im*(1-k*np.clip(d-.35,0,1))[...,None]
def inky(K,F,G_=((0,*R2),),stage=1,k=.94,**o):return Actor('inky',K,F,G_,stage=stage,k=k,**IN,**o)
def paper(c,t,n=9,seed=2,t0=0.,x=(300,1700),y=-60):   # homework coming down
    r=np.random.default_rng(seed);q=t-t0
    if q<0:return
    for i in range(n):
        X=r.uniform(*x);v=r.uniform(260,520);ph=r.uniform(0,6);yy=y-r.uniform(0,500)+v*q*1.6+v*q;xx=X+90*math.sin(q*3.4+ph);a=r.uniform(-40,40)+35*math.sin(q*3.4+ph+1.2);z=r.uniform(30,52);w=max(.22,abs(math.cos(q*4+ph)));p=poly(np.array([(-z*.75,-z*w),(z*.75,-z*w),(z*.75,z*w),(-z*.75,z*w)])@rot(a).T+np.array([xx,yy]));c.drawPath(p,fillp('FBF8FF' if i%3 else 'F6E8B8'));c.drawPath(p,strk(INK,3.2))
@shot
def p1(T):   # they walk, everybody else gets out of the way
    ty=lambda y:max(.10+.05*(y%1.3),(3.0-y)/1.52-.92);A_=[]
    L=[('lulu',-1,.55,'scared',HOLD),('omari',-1,1.75,'worry',{}),('amal',-1,2.9,'shock',UPS),('priya',1,1.05,'scared',HOLD),('jay',1,2.2,'worry',UPS),('sven',1,3.3,'shock',{}),('kit',-1,4.3,'sus',{}),('bex',1,4.6,'sus',{})]
    for i,(n,sd,y,e,p1_) in enumerate(L):
        t0=ty(y);x0,x1=sd*(.78+.12*(i%3)),sd*(1.62+.10*(i%2))
        def air(p,t,t0=t0,x0=x0,x1=x1,y=y):u=min(1,max(0,(t-t0)/.24));u=u*u*(3-2*u);return dict(p,x=x0+(x1-x0)*u,y=y,z=.10*math.sin(math.pi*u))
        A_.append(Actor(n,[(0,D(turn=-sd*70+30*(i%2),lx=-.12,ly=-.25,lz=.26,rx=.12,ry=-.27,rz=.24,bend=3)),(t0-.16,D(turn=sd*10+180*(0),hp=-8,shr=.03,ht=sd*20,sq=.95),2.),(t0,D(sq=1.04,lx=-.34,rx=.34,lz=.34,rz=.34,ly=-.16,ry=-.16,lean=-sd*9),2.),(t0+.26,dict(D(turn=-sd*52,sq=.98,lean=sd*3,lx=-.34,rx=.34,lz=0.,rz=0.,ly=-.06,ry=-.06,ht=0),**p1_),1.4),(t0+.8,D(ht=-sd*16,hp=5))],[(0,['laugh','smile','calm'][i%3]),(t0-.16,'shock'),(t0+.5,e)],((0,*R2),(t0,'open','open'),(t0+.35,*R2)),seed=20+i,air=air))
    w=lambda o,s:(lambda t:D(ph=t*1.62+o,step=.40*s));go=lambda x,y0:(lambda p,t:dict(p,x=x+.03*math.sin(t*5),y=y0-1.52*t))
    b=Actor('brock',[(0,D(turn=2,hp=5,lean=0,shr=.02)),(.9,D(hr=6,ht=-14),1.4),(1.6,D(hr=-4,ht=6,hp=8),1.4)],[(0,'smirk'),(1.55,D(n='smirk',bya=.8))],((0,*FF),),seed=1,walk=w(0,1.),air=go(0,3.0));d=Actor('dex',[(0,D(turn=6)),(.5,D(ht=34,hp=-10,bend=-5),1.8),(1.15,D(ht=-20,hp=2,bend=6),1.8)],[(0,'smirk'),(.45,'laugh'),(1.5,'smirk'),(1.9,'laugh')],((0,*R2),),seed=2,walk=w(.32,.98),air=go(-.80,3.75));g=Actor('gia',[(0,D(turn=-8,hr=5)),(1.0,D(ht=-26,hr=-5),1.5),(1.9,D(ht=8))],[(0,'sus')],((0,*R2),),seed=3,walk=w(.6,.95),air=go(.82,3.65))
    return Cam('h_walk',A_+[g,d,b],C((0,(-1.10,-2.0,1.66),(.05,2.6,1.20),23,3),(1.0,(-.72,-2.5,1.20),(0,1.3,1.15),24,1),(1.9,(.25,-3.0,.55),(0,.1,1.25),25,-3),(T,(.62,-3.45,.50),(-.05,-1.2,1.45),29,-5)),seed=1,hk=1.2,post=lambda im,t,s:vig(im,.25))
@shot
def p2(T):   # the shadow gets to him first
    a=inky([(0,D(turn=62,hp=8,rx=.12,ry=-.36,rz=.42,bend=6)),(.34,D(sq=1.05,shr=.04,hp=-4),2.),(.10,D(turn=-104,hp=-22,ht=-6,sq=.96,bend=-7,lx=-.10,ly=-.22,lz=.24,rx=.10,ry=-.24,rz=.24),1.7),(.80,D(hp=-26,hr=5))],[(0,'smile'),(.32,'shock'),(.62,'worry')],((0,'relax','open'),(.5,'claw','claw')),seed=4,air=P(*IK))
    def post(im,t,s):u=E3_((t-.22)/.22);xx=np.mgrid[:H,:W][1]/SC;m=np.clip((u*2350-150-xx)/90,0,1)[...,None];return vig(im*(1-m*np.array([.50,.48,.34])),.3)
    b=Actor('brock',[(0,D(turn=58,bend=4,hp=8)),(.42,D(bend=9,hp=16,shr=.03,ht=-6),1.8),(.80,D(hr=-5),1.4)],[(0,'stern'),(.5,'smirk')],((0,*FF),),seed=5,walk=lambda t:D(ph=t*1.62,step=.38) if t<.34 else None,air=lambda p,t:dict(p,x=BR[0]-.42*(1-min(1,t/.36)),y=BR[1]+1.15*(1-min(1,t/.36))))
    return Cam('h_side',[b,a],C((0,(-.55,1.15,1.70),(1.42,3.40,1.05),30,2),(.35,(-.40,1.25,1.40),(1.30,3.50,1.12),28,1),(T,(-.12,1.45,.88),(1.06,3.72,1.30),27,-4)),blur=2.,seed=2,hk=1.2,post=post)
@shot
def p3(T):   # over Inky's shoulder, round into Brock's face: Move, shrimp. This is MY locker.
    m=1.62
    a=Actor('brock',[(0,D(turn=54,hp=12,bend=6,shr=.02)),(.12,D(bend=13,hp=16,ht=-8,lean=-3),1.8),(.70,D(rx=.46,ry=-.34,rz=.46,rt=-40,hr=8,ht=10,bend=9),1.9),(1.12,D(rx=.62,ry=-.10,rz=.44,hr=-4),2.),(m-.10,D(bend=2,hp=2,shr=.05,rx=.34,ry=-.24,rz=.30),1.7),(m+.14,D(rx=.16,ry=-.20,rz=.34,bend=0),1.8),(m+.34,D(rx=.04,ry=-.27,rz=.30,rt=-20,bend=15,hp=12,sq=1.02,ht=-6),2.4),(m+.60,D(rx=.12,ry=-.36,rz=.32),1.5),(m+.80,D(bend=19,hr=-5,ht=6,rx=.04,ry=-.27,rz=.30),2.2),(2.7,D(rx=.30,ry=-.12,rz=.14,hp=8),1.4)],[(0,'smirk'),(.75,D(n='smirk',ba=12)),(m-.05,'stern'),(m+.42,'angry'),(2.65,'smirk')],((0,*FF),(.62,'fist','open'),(m-.05,*FF)),seed=5,talk=[(.05,talk('brock',.05,1.62)),(m,talk('brock',1.68,3.12))],air=P(*BR))
    i=inky([(0,D(turn=-123,hp=-16,shr=.05,sq=.95,lx=-.10,ly=-.22,lz=.24,rx=.10,ry=-.24,rz=.24)),(.14,D(sq=.92,hp=-20,bend=-6),2.),(.80,D(ht=10,sq=.95),1.5),(m+.36,D(bend=-10,sq=.92),2.)],[(0,'worry')],((0,'claw','claw'),),seed=4,air=P(*IK))
    return Cam('h_rev',[a,i],C((0,(1.86,2.38,1.66),(.98,3.85,1.36),26,3),(.8,(1.72,2.50,1.50),(.86,3.95,1.44),28,1),(m,(1.48,2.74,1.22),(.70,4.02,1.56),31,-1),(m+.45,(1.34,3.00,1.10),(.64,4.05,1.62),32,-4),(T,(1.24,3.12,1.12),(.62,4.05,1.69),32,-5)),blur=3,seed=3,hk=1.1,post=lambda im,t,s:vig(im,.32))
@shot
def p4(T):   # over Brock's shoulder, down onto Inky: It's got... my name on it
    a=inky([(0,D(turn=-128,hp=-20,shr=.05,sq=.95,lx=-.10,ly=-.22,lz=.24,rx=.10,ry=-.24,rz=.24)),(.20,D(sq=.92,hp=-6,ht=22),1.6),(.62,D(sq=.97,hp=6,ht=14,hr=8),1.5),(1.10,D(sq=1.03,ht=-6,hp=-16,shr=.02,lx=-.42,ly=.02,lz=.44,rx=.24,rz=.02,ry=-.08,lean=-4),2.),(1.85,D(hr=8,ht=-8,lx=-.36,lz=.40),1.5),(2.2,D(lx=-.26,lz=.05,ly=-.10,sq=1.,hr=-4),1.4)],[(0,'scared'),(.20,'worry'),(1.10,'sus'),(2.25,'worry')],((0,'claw','claw'),(1.0,'point','relax'),(2.15,*R2)),seed=6,talk=[(.05,talk('inky',.14,2.56))],air=P(*IK))
    b=Actor('brock',[(0,D(turn=56,bend=14,hp=14)),(.45,D(ht=8),1.4),(1.35,D(bend=6,hp=6,shr=.04,ht=-6),1.8),(2.0,D(ht=4),1.4)],[(0,'smirk'),(1.3,'stern')],((0,*FF),),seed=5,air=P(*BR))
    return Cam('h_over',[a,b],C((0,(.30,4.95,2.02),(1.35,3.55,1.12),25,-3),(.9,(.48,4.75,1.86),(1.44,3.50,1.22),27,-1),(1.5,(.80,4.46,1.52),(1.60,3.46,1.32),28,1),(T,(.92,4.36,1.38),(1.60,3.45,1.35),30,2)),blur=3,seed=4,hk=1.1,post=lambda im,t,s:vig(im,.28))
class Swap:   # one body until t0, another after it
    def __init__(s,a,b,t0,pop=0.):s.a,s.b2,s.t0,s.pop=a,b,t0,pop;s.on=a;s.b=a.b;s.ink=a.ink;s.k=a.k;s.B=a.B;s.k2=b.k
    def at(s,t):
        x=s.a.at(t);u=t-s.t0;s.b2.k=s.k2*(1+s.pop*math.exp(-max(0,u)*9)*math.cos(max(0,u)*34));y=s.b2.at(t);s.on=s.b2 if u>=0 else s.a;s.B=s.on.B;return y if u>=0 else x
@shot
def p5(T):   # nobody has ever answered back
    d=Actor('dex',[(0,D(turn=62,hp=-10,bend=-5)),(.24,D(hp=6,bend=5,sq=.97,ht=18),2.4),(.52,D(ht=-22,shr=.04),2.)],[(0,'laugh'),(.20,'shock'),(.55,'worry')],seed=7,air=P(-.30,4.55));g=Swap(Actor('gia',[(0,D(turn=40,hr=4)),(.24,D(hp=-10,sq=1.03,shr=.04),2.4),(.50,D(ht=24,hr=-6),1.8)],[(0,'sus'),(.22,'shock')],seed=8,air=P(.22,5.05)),Actor('gia_pop',[(0,D(turn=40,hr=4)),(.24,D(hp=-10,sq=1.03,shr=.04),2.4),(.50,D(ht=24,hr=-6),1.8)],[(0,'sus'),(.22,'shock')],seed=8,air=P(.22,5.05)),.22)
    def post(im,t,s):
        if .22<=t<.40:   # pop
            F9,hd=g.B.at['head'];q=s.px(hd+F9@A(0,-.15,.034));u=(t-.22)/.18
            def f(c):
                for i in range(9):an=i*.698;d_=V(math.cos(an),math.sin(an));c.drawPath(taper([q+d_*(50+90*u),q+d_*(95+150*u)],[3,9*(1-u)+2]),fillp('FF8AC0'))
            im=over(im,f)
        return vig(im,.3)
    return Cam('h_rev',[d,g],C((0,(1.75,3.05,1.55),(.35,4.9,1.50),30,-4),(.20,(1.45,3.30,1.50),(-.02,4.82,1.52),32,-1),(.36,(1.05,3.62,1.42),(-.04,4.82,1.54),33,2),(T,(.95,3.70,1.38),(-.04,4.82,1.55),34,3)),blur=3.5,seed=5,hk=1.2,post=post)
@shot
def p6(T):   # the smile goes, the arm goes back
    a=Actor('brock',[(0,D(turn=54,bend=10,hp=8)),(.14,D(bend=2,hp=0,hr=7,ht=-8),2.),(.34,D(turn=60,tw=38,lt=-85,lx=-.40,ly=.34,lz=.44,rx=.26,ry=-.34,rz=.34,bend=-6,hp=6,lay=.20,ray=-.14,hz=-.03,lean=-6),2.2),(.60,D(tw=44,hz=-.05,bend=-9),1.2)],[(0,'smirk'),(.15,'stern'),(.34,'angry')],((0,*FF),),seed=9,air=P(*BR))
    def post(im,t,s):return vig(over(im,lambda c:streaks(c,t,960,500,30,.35*E3_((t-.34)/.2),r0=680)) if t>.34 else im,.4)
    return Cam('h_rev',[a],C((0,(1.32,3.14,1.24),(.62,4.05,1.58),33,-3),(.30,(1.55,3.05,.80),(.60,4.05,1.40),30,3),(T,(1.66,2.95,.66),(.60,4.05,1.40),26,9)),blur=2.5,seed=6,hk=1.4,post=post)
HT=.15   # when it lands
@shot
def p7(T):
    c0,c1=np.array(IK),np.array(LK)
    def ia(p,t):
        u=min(1,max(0,(t-HT-.05)/.17));q=c0+(c1-c0)*u-np.array([.10,0])*math.sin(min(1,max(0,(t-HT-.24)/.35))*math.pi*.5);sl=min(1,max(0,(t-.62)/.4));return dict(p,x=q[0],y=q[1],z=.16*math.sin(math.pi*u)-.0*sl)
    b0=np.array([.80,3.98])
    def ba(p,t):q=b0+E_*.30*E3_((t-.06)/.14);return dict(p,x=q[0],y=q[1])
    b=Actor('brock',[(0,D(turn=41,tw=40,lx=-.36,ly=.34,lz=.50,rx=.24,ry=-.32,rz=.34,bend=-6,lt=-85,lay=.12,ray=-.16)),(.08,D(tw=-26,bend=17,lx=.10,ly=-.50,lz=.28,rx=.40,ry=.10,rz=.22,hp=8,hr=-10,lean=0,lay=-.18,ray=.16),3.4),(.42,D(tw=-34,lx=.18,ly=-.34,lz=.28,bend=20),1.6),(.78,D(tw=-6,bend=8,lx=-.24,ly=-.20,lz=.26,hr=4),1.6)],[(0,'angry'),(.05,'shout'),(.5,'angry'),(.8,'smirk')],((0,*FF),),seed=10,air=ba)
    i=inky([(0,D(turn=-92,lx=-.14,ly=-.22,lz=.26,rx=.14,ry=-.24,rz=.26,shr=.04)),(.08,D(hp=-6,bend=-5),2.),(HT,D(turn=-24,hr=30,ht=34,hp=-8,lean=16,sq=.92,lx=-.42,ly=-.34,lz=.40,rx=.34,ry=-.36,rz=.44,lay=-.20,raz=.12,rap=-20),3.6),(HT+.24,D(lean=-6,hr=-16,ht=-6,sq=.88,lx=-.36,ly=-.10,lz=.30,rx=.36,ry=-.10,rz=.30,lay=0,raz=0,rap=0,bend=-6),3.),(HT+.50,D(sq=.96,lean=2,hr=10,bend=12,hp=16,lx=-.26,lz=.02,rx=.26,rz=.02),1.6)],[(0,'scared'),(HT,'hurt'),(HT+.62,'hurt')],((0,'claw','claw'),(HT,'open','open'),(HT+.55,*R2)),seed=11,air=ia)
    i.flow=lambda t:(E3_((t-HT)/.06)*1.12,.14*E3_((t-HT-.3)/.5),0.) if t>=HT else 0
    def post(im,t,s):
        F9,hd=i.B.at['head'];q=s.px(hd+F9@A(-.20,-.10,.15));u=t-HT
        if u<0:return over(im,lambda c:streaks(c,t,*q,40,.5,r0=560))
        if u<1.9/30:   # two black and white frames
            l=im.mean(-1);k=(l>.42).astype(np.float32);k=k if u<.9/30 else 1-k;m=np.repeat(k[...,None],3,-1)
            def f(c):
                cl='000000' if u<.9/30 else 'FFFFFF'
                for n in range(34):an=n/34*6.283+.07*(n%3);d_=V(math.cos(an),math.sin(an));c.drawPath(taper([q+d_*(170+70*(n%4)),q+d_*1900],[5,46 if n%2 else 20]),fillp(cl))
            return over(m,f)
        def f(c):
            if u<.24:
                k=E3_(u/.24)
                for n in range(20):an=n/20*6.283;d_=V(math.cos(an),math.sin(an));c.drawPath(taper([q+d_*(210+420*k),q+d_*(330+620*k+90*(n%3))],[2,12*(1-k)+1]),fillp('FFFFFF'))
            for n in range(15):   # ink spray
                an=-2.95+n*.10;v=700+260*((n*5)%4);z=(8+5*(n%3))*max(0,1-u*1.1);p=q0[0]+V(-70,-30)+V(math.cos(an)*v*u,math.sin(an)*v*u+900*u*u)
                if z>1:c.drawPath(ell(*p,z,z*1.15),fillp('241D38'))
            paper(c,t,7,3,HT+.30)
        if 'v' not in q0:q0['v']=q
        q0[0]=q0['v'];im=over(im,f);w=s.px((*c1,.05));im=dust(im,[(w[0]+(n-3)*46,w[1]-20,50+10*(n%3),(n-3)*230,-60-30*(n%2),HT+.21,.62) for n in range(7)],t,('E8DCEC','BFB0D8','8E7EB6'))
        return vig(im,.3)
    q0={}
    pt=C((0,(-.55,2.35,1.05),(1.10,3.72,1.32),27,-7),(HT,(-.20,2.45,1.02),(1.25,3.62,1.30),30,-8),(HT+.12,(-.25,1.90,1.00),(1.45,3.30,1.24),23,3),(HT+.32,(.02,1.32,.92),(1.62,3.05,1.17),22,4),(.75,(.28,1.12,.90),(1.64,3.00,1.17),24,1),(T,(.52,1.16,.92),(1.70,2.90,1.19),27,-2))
    def cam(t):
        e,g,l,r=pt(t);j=0 if t<HT else .05*math.exp(-(t-HT)*9)*math.sin(t*70)+(.06*math.exp(-(t-HT-.22)*9)*math.sin(t*82) if t>HT+.22 else 0);return e+np.array([0,0,j]),g+np.array([j*.6,0,-j]),l,r+j*40
    return Cam('h_side',[b,i],cam,seed=7,hk=1.2,post=post,dent=lambda t:((2.2,2.86,1.02),.15*E3_((t-HT-.22)/.06)))
@shot
def p8(T):   # it should hurt
    a=inky([(0,D(turn=-14,hp=14,hr=10,bend=10,shr=.03,lx=-.24,rx=.24)),(.34,D(hr=3,hp=6),1.1),(.62,D(ht=-12,hr=-6,hp=-6),1.6),(1.00,D(ht=-2,hr=9,hp=4,lx=-.33,ly=-.12,lz=.46,le=-.3),1.7),(1.50,D(ht=-12,hr=-5,hp=-4,lx=-.30,lz=.0,ly=-.08,le=0),1.6),(2.0,D(ht=-4,hr=4,hp=8),1.5)],[(0,'hurt'),(.36,'worry'),(.62,'shock'),(1.05,'sus'),(1.75,D(name='sus') if 0 else 'shock'),(2.1,'sus')],((0,*R2),(.95,'open','relax'),(1.6,*R2)),stage=1,seed=12,air=P(*LK))
    a.flow=lambda t:(1.12*(1-E3_((t-.95)/.8)),min(1.,.14+max(0,t-.18)*.95+.03*math.sin(t*9)),max(0,min(1.,(t-1.15)/1.0)))
    def post(im,t,s):
        F9,hd=a.B.at['head'];q=s.px(hd+F9@A(-.13,-.17,.12));yy,xx=np.mgrid[:H,:W]/SC;k=(.10+.05*math.sin(t*11))*min(1,t*3)*np.exp(-(np.hypot(xx-q[0],yy-q[1])/210)**2);im=im*np.array([.90,.88,.98])+k[...,None]*np.array([.75,.55,1.]);return vig(over(im,lambda c:paper(c,t+.9,5,9,0.)),.4)
    return Cam('h_side',[a],C((0,(1.46,1.38,.92),(1.86,2.72,1.31),32,5),(.6,(1.20,1.45,1.05),(1.88,2.74,1.35),34,2),(1.4,(.82,1.62,1.22),(1.88,2.74,1.36),35,-1),(T,(.55,1.92,1.26),(1.86,2.72,1.33),34,-3)),blur=4,seed=8,hk=1.,post=post,dent=DENT)
@shot
def p9(T):   # into the arm, and the sleeve gets tight
    k0=.46;K=[(0,D(turn=-46,rx=.37,ry=-.13,rz=.20,rt=-60,hp=12,ht=14,lx=-.24)),(k0-.08,D(sq=.97),2.),(k0,D(sq=1.05,shr=.03,rx=.33,ry=-.13,rz=.42,hp=6),2.6),(k0+.22,D(sq=1.,shr=0),1.7)];F=[(0,'worry'),(k0,'shock'),(.95,'smile')];G_=((0,'relax','open'),(k0+.10,'relax','fist'))
    a=inky(K,F,G_,stage=1,seed=13,air=P(*LK));b=inky(K,F,G_,stage=2,k=.99,seed=13,air=P(*LK))
    w=Swap(a,b,k0,.07)
    def post(im,t,s):
        A9=[s.px(z) for z in s.acts[0].on.B.arms['r']];L=resamp(np.array([A9[0]+(A9[1]-A9[0])*.32,A9[1],A9[1]+(A9[2]-A9[1])*.86]),40);h_=min(1.,(t-.04)/.40);tl=max(0,min(1,(t-.34)/.34))
        def f(c):
            if h_-tl>.08:
                q=L[int(tl*39):max(int(tl*39)+3,int(h_*39))+1];q=q+np.stack([5*np.sin(np.arange(len(q))*.8+t*20)]*2,-1);c.drawPath(taper(q,[9,24,20,8]),fillp('241D38'));c.drawPath(spline(q[::2],False),strk('8E6AFF',11));c.drawPath(spline(q[::2],False),strk('E6DCFF',5))
            u=t-k0
            if 0<=u<.22:
                m=(A9[0]+A9[1])/2;k=u/.22
                for n in range(14):an=n/14*6.283;d_=V(math.cos(an),math.sin(an));c.drawPath(taper([m+d_*(150+190*k),m+d_*(230+260*k)],[2,11*(1-k)+1]),fillp('FFFFFF'))
        return vig(over(im,f),.3)
    pt=C((0,(.58,1.92,1.24),(1.80,2.62,1.24),34,-4),(k0-.04,(.72,1.84,1.16),(1.78,2.60,1.27),31,-2),(k0+.14,(.52,1.58,1.04),(1.82,2.66,1.30),28,3),(T,(.48,1.54,1.02),(1.84,2.68,1.27),30,1))
    def cam(t):e,g,l,r=pt(t);j=.02*math.exp(-(t-k0)*10)*math.sin(t*75) if t>k0 else 0;return e,g+np.array([0,j,j]),l,r+j*40
    return Cam('h_side',[w],cam,blur=3.5,seed=9,hk=.9,post=post,dent=DENT)
@shot
def pa(T):   # hits don't break you
    b=Actor('brock',[(0,D(turn=30,bend=20,lx=.02,ly=-.26,lz=.22,rx=.06,ry=-.26,rz=.22,hp=16)),(.18,D(bend=-6,hp=-10,lx=-.18,ly=-.40,lz=.52,rx=.36,rz=.04,ry=.02),2.4),(.31,D(lz=.24,ly=-.46,bend=12,hp=14),3.4),(.44,D(lz=.54,ly=-.38,bend=0),3.4),(.57,D(lz=.24,ly=-.46,bend=14),3.4),(.70,D(lz=.48,bend=4),3.),(.88,D(lx=-.02,ly=-.25,lz=.20,rx=.05,ry=-.24,rz=.14,bend=22,hp=18,le=-.2),1.9),(1.30,D(bend=2,hp=-8,sq=1.03,ht=14,shr=.03),2.2),(1.9,D(bend=-9,hp=-2,lx=-.16,ly=-.24,lz=.32,rx=.16,ry=-.24,rz=.32),1.6),(2.6,D(ht=-12,hr=5))],[(0,'shock'),(.2,'angry'),(.75,'worry'),(1.30,'shock'),(2.0,'worry'),(2.7,'scared')],((0,'claw',R2[0]),(.16,'open',R2[0]),(.86,'fist','claw'),(1.85,'open','open')),seed=14,air=lambda p,t:(lambda q:dict(p,x=q[0],y=q[1]))(np.array([.98-.16*E3_((t-1.85)/.35),3.95+.14*E3_((t-1.85)/.35)])))
    i=inky([(0,D(turn=-30,bend=16,hp=18,sq=.95,lx=-.26,rx=.26)),(.62,D(bend=0,hp=-4,sq=1.05,shr=.02),1.7),(.90,D(sq=1.,rx=.18,ry=-.34,rz=.38,rt=-50,hp=10,ht=-14),1.7),(1.62,D(rz=.42,hr=6),1.6),(2.15,D(turn=-88,rx=.36,ry=-.06,rz=.02,hp=-6,ht=0,lx=-.36,hr=0,shr=-.01),1.8),(2.75,D(hr=7,hp=-10,ht=-8),1.5)],[(0,'calm'),(.88,'sus'),(1.55,'smile'),(2.2,'calm'),(2.72,'smile')],((0,*R2),(.86,'relax','open'),(1.30,'relax','fist'),(2.1,*FF)),stage=2,k=.99,seed=15,air=P(1.86,2.86))
    d=Actor('dex',[(0,D(turn=30,**UPS)),(1.35,D(sq=1.05,hp=-8),2.),(1.7,D(bend=-6,ht=24),1.6)],[(0,'worry'),(1.35,'shock')],((0,'relax','open'),),seed=16,air=P(.35,5.25));g=Actor('gia_pop',[(0,D(turn=24)),(1.4,D(sq=1.04,hp=-6),2.),(1.8,D(ht=-20,hr=5),1.6)],[(0,'worry'),(1.4,'shock')],seed=17,air=P(.98,5.55))
    return Cam('h_side',[d,g,b,i],C((0,(-.75,2.10,1.55),(1.25,3.55,1.12),25,3),(.9,(-.35,1.62,1.40),(1.38,3.38,1.14),26,1),(1.9,(.22,1.15,1.10),(1.46,3.12,1.15),27,-1),(2.7,(.62,1.02,.88),(1.58,2.98,1.18),29,-3),(T,(.72,1.05,.84),(1.60,2.96,1.20),31,-4)),seed=10,hk=1.1,dent=DENT,blur=1.2,post=lambda im,t,s:vig(over(im,lambda c:paper(c,t+1.6,4,6,0.)),.3+.1*t/T))
if __name__=='__main__':
    for n in sys.argv[4:]:
        t0=time.time();T=DU[n];f=SH[n](T);N=round(T*FPS);m=0;k=max(1,STEP)
        for i in range(N):
            if STEP>1 and i%STEP:   # keep the springs honest while skipping pictures
                [a.at(i/FPS) for a in f.acts];continue
            im=f.frame(i/FPS);hm=max(m and hm or 0,f.hole);cv2.imwrite(f'{OUT}/{n}_{i:03d}.jpg',(im[...,::-1]*255).astype(np.uint8),[1,97]);m+=1
        print(n,m,'unseen',round(hm,3),round((time.time()-t0)/max(1,m),2),flush=True)
