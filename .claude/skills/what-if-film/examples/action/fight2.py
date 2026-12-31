"""The fight after the first blow, inked.  fight2.py OUT SCALE STEP shot[:frames] ...      times are the finished film's times"""
from inkport import *
from inkport import _cam,_z
from restyle2 import kf,EASE,Dust2,rim_dust
import opening as op
INKCR=('FF9A3C','FFF3D0')
S_=open('opening.py').read();S_=S_[S_.index("@shot('s2'"):S_.index("ORDER='s1")]
def s_(a,b,n=1):
    global S_
    assert S_.count(a)==n,(S_.count(a),a[:80]);S_=S_.replace(a,b)
# ---- what used to be spikes of water is dust; what used to be confetti is stone
s_("[(n,z) for n,z in S_]" if "[(n,z) for n,z in S_]" in S_ else "S_=[('c',28.),('f',21.),('g',30.),('a',34.)]","S_=[('c',28.),('f',21.),('a',34.)]")
s_("chips(X0,230,.02,115,150,.95,(CRM_,CR2,PLM,SCA),d=(0,1,.05),cone=.30),chips(X0,90,.06,60,151,1.3","chips(X0,64,.02,105,150,2.1,(CRM_,CR2,PLM,PL2),d=(0,1,.05),cone=.30,spin=5.),chips(X0,34,.06,56,151,2.9")
s_("chips(swat(tm,T0),90,tm,40,k+8,.9,d=(1,-.5,.25),cone=.55)","chips(swat(tm,T0),30,tm,34,k+8,1.9,d=(1,-.5,.25),cone=.5,spin=5.)")
s_("pw,13.,ord(n),12,8,.008)","pw*.8,9.5,ord(n),9,5,.008)")
s_("chips((x,46,8),60,tm,36,170+i,1.1,","chips((x,46,8),30,tm,30,170+i,2.2,");s_("chips(BB[n][1],60,BB[n][2],30,180+i,.9,","chips(BB[n][1],26,BB[n][2],22,180+i,1.9,")
s_("chips(PC+A(0,1,0),150,0.,50,90,.36,(CRM_,CR2,PLM,SCA)","chips(PC+A(0,1,0),70,0.,46,90,.66,(CRM_,CR2,PLM,PL2)")
s_("[(0,'bored'),(.14,D(look=1) if 0 else 'smirk')]","'bored'")
s_("((42,2.2,CREAM),(42,.9,'FF2B40'),(.3,1.5,CREAM))","((42,1.5,CREAM),(.3,1.1,CREAM))")
s_("CREAM if i%2==0 else 'FF2B40',brk=.06","CREAM,brk=.10");s_("1.7*(1-u)**1.2","1.0*(1-u)**1.2")
s_("cols=('FF2B40','FFF6D8')","cols=INKCR");s_("(1.,.45,.35),1.3,rays=5","(1.,.62,.28),1.3,rays=5")
# ---- faces: he stays himself until the very end, and then only his eyes give him away
s_("[(0,'bored'),(.48,'shock'),(1.35,'worry')]","[(0,'bored'),(.52,'calm'),(1.45,'worry')]")
# ---- closer to him
s_("(0,(3.5,20.6,41.0),(3,27,42.0),22,5),(.6,(3.1,21.4,41.3),(3,27,41.95),24,0),(T,(3,21.4,41.4),(3,27,41.95),24,0)","(0,(3.7,21.4,40.7),(3,27,41.75),24,6),(.55,(3.2,22.0,41.0),(3,27,41.6),27,1),(T,(3,21.8,41.2),(3,27,41.7),26,0)")
s_("(0,(3.5,22.6,41.2),(3,27,42.1),21,5),(.25,(3.4,20.4,41.0),(3,26,42.3),21,1),(T,(2.4,19.4,41.3),(3,24,42.2),25,-8)","(0,(3.5,22.9,41.0),(3,27,42.0),22,5),(.25,(3.4,21.2,40.7),(3,26,42.2),23,1),(T,(2.5,20.2,41.0),(3,24,42.1),28,-8)")
def near3(off0,off1,look,lens,r0,r1):   # stay with him through the kick; the rock falls away beneath
    def mk(r,f,ac,a):
        def cm(t):
            q=a.go(max(0,t-.018 if t>ac else t))[0];u=min(1,t/.5);w=S01((t-ac)/.12);o=A(*off0)*(1-u)+A(*off1)*u;return q+o,q+A(*look)*w+A(0,0,-.55*(1-w)),lens,r0+(r1-r0)*u
        return cm
    return mk
import re as _re
S_=_re.sub(r"def s8\(T\):return .*","def s8(T):return stair('s8',0,T,A(.42,-.25,.9),A(-3,-4,4),1,near3((-2.0,-4.0,.1),(-1.0,-3.7,-1.5),(-.3,.2,.5),23.,-13,7))",S_)
S_=_re.sub(r"def s9\(T\):return .*","def s9(T):return stair('s9',1,T,A(-.55,-.2,.8),A(4,-3,2),-1,near3((2.3,-3.5,-.3),(1.0,-3.5,-1.6),(.3,.2,.5),23.,14,-8))",S_)
S_=_re.sub(r"def s10\(T\):return .*","def s10(T):return stair('s10',2,T,A(.1,-.25,.96),A(0,-2,-4),1,near3((1.4,-3.6,-.5),(.5,-2.6,-2.6),(0,.4,.7),22.,8,-4),up=True)",S_)
NOW=['',0.,[]];HITS={'s5':(.31,.55),'s8':(.228,),'s9':(.2,),'s10':(.2,),'s11':(.5667,),'s14':(0.,),'s16':(.44,),'s18':(0.,),'s19':(.83,),'s20':(.23,)}
def zoom(im,s,t,q,k=1.,*a,**o):   # lines only for four frames after something lands
    return _z(im,s,t,q,k*.85,*a,**o) if any(h-.001<=t<h+.135 for h in HITS.get(NOW[0],())) else im
_im=fx.impact
def impact(im,s,q,u,seed=0,**k):
    k.pop('red',None)
    if k.get('subj') is not None:   # big shapes stay solid: only their outline is scratched in
        z=k.pop('subj').astype(np.float32);e=cv2.dilate(z,np.ones((max(3,int(9*SC)),)*2))-cv2.erode(z,np.ones((max(3,int(9*SC)),)*2));wh=(u%2==0)!=bool(k.get('inv'));s2=type('S',(),{'a':np.zeros((H,W,1),np.float32)})();o=_im(im*0+.5,s2,q,u,seed,**k);d=np.array([.05,.03,.12]);b=(d if wh else np.ones(3));o=o*(1-(z*.0)[...,None]);m=(z>.5)&(e<.5);o[m]=o[m]*.18+(b*.82);o[e>.5]=1-b*.95;return o.astype(np.float32)
    return _im(im,s,q,u,seed,**k)
_fl=fx.flare
def flare(im,s,p,k=1.,cl=None,r=1.,rays=6,seed=0):return _fl(im,s,p,k,(1.,.66,.30),r,rays,seed)
trail=lambda im,*a,**k:im;dash=lambda im,*a,**k:im;look_=lambda im,k=1.:grade(im);GATES=lambda:[]
_st=op.still
still=lambda *n:_st(*[k for k in n if k!='g'])
class Plume:   # same words as before, but it rolls
    def __init__(s,p,n=60,t0=0.,sp=16.,d=(0,0,1),cone=.7,size=1.,L=3.,line=(0,0,0),cols=None,life=.9,seed=0,g=26.,run=0.):
        r=np.random.default_rng(seed);m=int(np.clip(n//7,3,26));d=nrm(d);I=[]
        for i in range(m):
            f=(i+r.random())/m;v=nrm(d+r.normal(size=3)*cone*.7*A(1,1,.4));v[2]=abs(v[2]);I.append((A(*p)+A(*line)*f+r.normal(size=3)*size*A(.8,.8,.2),1,t0+run*f,size*1.15+L*.16,(size*.4,size*.4,.2),tuple(v*sp*.75),.55,life*2.0+.5,int(seed*50+i),2.6))
        NOW[2]+=I
    def mesh(s,t):return []
EXTRA={};LUP={'s2':(-.70,.10,.50),'s6':(.62,.62,.46),'s7':(-.45,-.60,.62),'s8':(-.55,-.75,.36),'s9':(-.40,-.80,.42),'s10':(-.40,-.80,.42),'s14':(-.55,-.75,.34),'s16':(-.42,.80,.42),'s23':(-.80,.42,.42),'s20':(-.80,-.52,.31),'s22':(-.62,-.66,.44)}
LIGHT={'s22':lambda t:[(-.5,-.2,3.4,6.5,'FF9A4C'),(.3,1.1,1.6,3.0,'FFB468'),(-1.35,3.0,2.9,4.2,'FFB45C'),(1.30,2.5,3.2,4.2,'FFB45C')],'s23':lambda t:[(-1.35,3.0,2.9,4.,'FFB45C')]}
def cam(a,bl,c,bx=(0,40,170),**k):
    n=NOW[0];p0=k.get('pre');k['pre']=None
    du=Dust2(NOW[2]+EXTRA.get(n,[])) if NOW[2]+EXTRA.get(n,[]) else None
    def pre(im,t,s):im=du.draw(im,t,s) if du else im;return p0(im,t,s) if p0 else im
    k['pre']=pre;k['lights']=LIGHT.get(n);f=_cam(a,bl,c,bx,**k);o=f.frame
    def fr(t):
        NOW[1]=t;f.S.lup=LUP.get(n,(-.80,-.53,.31));return o(t)
    f.frame=fr;return f
RATE={'s5':.72,'s6':.72,'s12':.80,'s18':.82,'s19':.50,'s20':.92,'s22':.86,'s23':.9,'s11':.88,'s16':.80,'s7':.92}   # big things take their time
SH={};DU={}
def shot(n,T):
    def d(f):SH[n]=f;DU[n]=T;return f
    return d
exec(compile(S_,'shots','exec'))
@shot('s17',.96)
def s17(T):   # the punch: in, it lands, the door holds for a breath, and goes
    hit=7/30;go_=.50;c0=DOOR+A(0,-1.02,-.36)
    def p(t):
        if t<hit:u=t/hit;return DOOR+A(-.25,-6.2,1.9)*(1-u**1.7)+(c0-DOOR)*u**1.7
        return c0+A(0,.10*(1-math.exp(-(t-hit)*20)),0) if t<go_ else c0+A(0,.10+2.6*E3((t-go_)/.5),-.1)
    a=Free([(0,COIL),(hit-.10,dict(COIL,tw=-58),4.),(hit-.035,HIT,9.),(go_+.02,dict(HIT,bend=22),2.)],[(0,'bored')],lambda t:(p(t),aim((.10,1,-.12 if t<hit else 0)),(p(t+.02)-p(t)) if t<hit else A(0,1,0),1.16 if t<hit-.02 else (.90 if t<hit+.10 else 1.)),seed=28,wind=lambda t:(0,-16,2) if t<go_ else (0,-34,8),lively=.1)
    giant(0,None,turn=0);R,C_=KP.place('body');m=HOLE(C_)&(C_[:,1]<DOOR[1]+3.);B_=Burst_(len(C_),C_,DOOR+A(0,-2.4,0),go_,(0,1,0),34,9.,3,2,8,.006,m=m);rr=np.linalg.norm((C_-DOOR)*A(1,0,1),axis=1);cs=[chips(DOOR+A(0,-.6,-.3),26,hit,13,130,.30,(CRM_,CR2,PLM),d=(.7,-1,.3),cone=.6),chips(DOOR+A(.6,0,0),30,go_,22,131,.55,(CR2,CRM_,PLM),d=(.75,-.55,.45),cone=.5,spin=6.)]
    def fx(t):
        def f(n,C0,R,T_):
            if n!='body':return None
            T_=T_.copy();dn=np.clip((t-hit)/.07,0,1);T_[:,1]+=np.where(C_[:,1]<DOOR[1]+3.,.62*dn*np.exp(-rr*.55)+.05*(hit<t<go_)*np.sin(rr*9+t*150)*np.exp(-rr*.3),0);z=B_.at(t,None,R,T_,-99);return z[0],z[1],z[2],None
        return f
    rec=lambda t:kf(t,[(0,-4),(hit,-6),(hit+.10,6,'o'),(go_,9),(go_+.30,-16,'o')])
    def bl(t):return giant(t,None,turn=0,body=(0,0,0),head=(rec(t)*1.6,0,0),lua=(-20-rec(t)*2,20,0),rua=(-20-rec(t)*2,-20,0)).meshes(fx(t),hide=('lha','rha','lfi','rfi','lth','rth'))+[f(t) for f in cs]
    def cm(t):
        w=S01((t-hit+.1)/.12);q=p(t);e=C((0,(-4.4,-3.2,.55),(0,0,0),25,-10),(hit,(-3.5,-3.1,.35),(0,0,0),28,-5),(go_,(-3.0,-2.9,.25),(0,0,0),31,-3),(T,(-3.6,-4.4,.5),(0,0,0),25,4))(t);b=q*(1-w)+c0*w;return b+A(*e[0]),q*(1-w)*1+(c0+A(.1,.35,.12))*w,e[2],e[3]
    def post(im,t,s):
        k=int(round((t-hit)*30));q=P2(s,DOOR+A(.05,-.42,-.05))[0]
        if k in(0,1):return impact(im,s,q,k,140,n=96)
        if k>1 and t<go_+.03:im=over(im,lambda c_:fracture(c_,s,DOOR+A(0,-.44+.45*0,-.1),A(1,0,0),A(0,0,1),S01((t-hit)/.24),8,w=.013,n=9,L=4.6))
        if 2<=k<5 or 0<=t-go_<.13:im=_z(im,s,t,q,.9,64,360,141,.6,w=1.4)
        return look_(im)
    NOW[2]+=[(DOOR+A(1.2,-.9,-.9),7,hit+.02,.55,(.8,.4,.6),(5,-6,2.),.35,.8,3,4.),(DOOR+A(2.6,-.6,-1.6),12,go_,1.3,(1.6,.8,1.6),(13,-7,2.),.5,1.6,4,3.),(DOOR+A(-1.,2.5,2.6),8,go_+.04,1.2,(1.6,.8,.8),(-5,12,9.),.5,1.6,5,3.)]
    return cam([a],bl,quake(cm,[(hit,.10,9),(go_,.09,7)],0.),(0,45,60),post=post)
def make(n):NOW[0]=n;NOW[2]=[];f=SH[n](DU[n]);return f,RATE.get(n,1.)
def count(n):return round(DU[n]/RATE.get(n,1.)*30)
ORD=['s%d'%i for i in range(2,24)]
if __name__=='__main__':
    import traceback
    for q in sys.argv[4:]:
        n,_,fr=q.partition(':')
        try:
            f,rt=make(n);N_=count(n);L=set(int(z) for z in fr.split(',')) if fr else set(range(0,N_,int(sys.argv[3])))
            for i in range(N_):
                p=f'{OUT}/{n}_{i:03d}.jpg'
                if i in L and not os.path.exists(p):im=f.frame(i/30*rt);cv2.imwrite(p,(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8),[1,95])
                else:[z.at(i/30*rt) for z in f.acts]
        except Exception:print('ERR',n,traceback.format_exc()[-700:],flush=True)
