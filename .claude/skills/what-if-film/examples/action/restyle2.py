"""Shot 1, animated properly.  restyle2.py OUT SCALE STEP r2 [frames]
wind-up -> swing -> he stops it with one hand -> the ground gives, the tower goes -> he shoves it up, flips on top, it slams down, he runs"""
import restyle as _r
from restyle import *
exec(inspect.getsource(fx.chips).replace(".uniform(.6,1.15,(8,3))",".uniform(.30,1.25,(8,3))"))
EASE=dict(l=lambda u:u,s=lambda u:u*u*(3-2*u),i=lambda u:u**2.6,o=lambda u:1-(1-u)**3,b=lambda u:1+2.4*(u-1)**3+1.4*(u-1)**2,q=lambda u:u**1.7,j=lambda u:u**2.05)
def kf(t,K):   # keys (time, value, how to arrive)
    if t<=K[0][0]:return K[0][1]
    for (a,x,*_),(b,y,*e) in zip(K,K[1:]):
        if t<=b:return x+(y-x)*EASE[e[0] if e else 's']((t-a)/(b-a))
    return K[-1][1]
ring_=lambda t,t0,am,f,d:am*math.exp(-(t-t0)*d)*math.sin((t-t0)*f) if t>t0 else 0.
HIT_=1.0;CUT1=.99;CUT2=2.20;UP_=2.60;LAND_=3.06
PALM=A(-.55,-13.33,2.055);HND=A(3.4,35.,13.2)
_n=A(0,0,1.)
for _ in range(4):_d=nrm(PALM+_n*2.3-HND);_n=blade(HND,_d)[0][:,1]
BD2=_d;REACH=np.linalg.norm(PALM+_n*2.3-HND)
class Dust2(Dust):   # thrown out hard, then hanging: drag decides how soon it stops
    def __init__(s,L):super().__init__([q[:9] for q in L]);s.dg=np.concatenate([np.full(q[1],q[9] if len(q)>9 else 1.3) for q in L]);s.R0=s.R
    def draw(s,im,t,cam,rg=(0,1e9)):   # fold the drag into the push, which the painter lets go of at 1.3
        R=s.R0.copy();u=np.maximum(t-R[:,4],0);k=((1-np.exp(-u*s.dg))/s.dg)/np.maximum((1-np.exp(-u*1.3))/1.3,1e-6);R[:,8:11]*=k[:,None];s.R=R;return super().draw(im,t,cam,rg)
def rim_dust(c,r0,n,t0,size,v,rise,sw,life,seed,skip=None,dg=4.5):
    r=np.random.default_rng(seed);L=[]
    for i in range(n):
        a=6.283*(i+r.uniform(-.4,.4))/n;d=A(math.cos(a),math.sin(a),0)
        if skip is not None and d@skip>.45:continue
        L.append((A(*c)+d*r0,1,t0,size,(.3,.3,.15),tuple(d*v+A(0,0,rise)),sw,life,seed*100+i,dg))
    return L
@shot('r2',3.6)
def r2(T):
    p0=A(-.62,-13.2,.95);h=HIT_
    HH={}   # how high his hand is, frame by frame: from the hit until the shove the sword simply rests on it
    def ang(t):
        if h-.001<=t<UP_:
            k=int(round(t*30));a.at(k/30) if k not in HH and k>(a.j if a.j is not None else -99) else 0
            if k in HH:return math.degrees((HH[k]-PALM[2]-.012)/REACH)
        return kf(t,[(0,72),(.50,112,'s'),(.70,117,'s'),(h-.034,0,'j'),(UP_,0),(UP_+.13,2.1,'o'),(LAND_,-2.35,'i'),(LAND_+.07,-1.9,'o'),(LAND_+.17,-2.35,'i')])
    def sw(t,lead=0.):
        a=math.radians(ang(t));ah=math.radians(kf(t+lead,[(0,72),(.50,106,'s'),(.64,108,'s'),(h-.07,0,'j')]) if t<h else 0.);sl=kf(t,[(0,.0),(h,0),(UP_,0),(UP_+.13,1.,'o'),(LAND_,-.3,'i')])
        return HND+A(-1.0,7,29)*max(0,math.sin(min(ah,math.pi/2)))+A(0,0,1.2*sl),nrm(BD2*math.cos(a)+A(0,.10,1)*math.sin(a))
    def top(m,t,up=2.30):H_,d=sw(t);B=blade(H_,d)[0];return H_+d*m+B[:,1]*up
    ML=REACH-3.;run=lambda t:ML-(t-LAND_-.13)*15.5 if t>LAND_+.13 else ML
    def go(t):
        if t<UP_:return p0
        if t<LAND_:u=(t-UP_)/(LAND_-UP_);q=top(ML,LAND_)+A(0,0,.93);return p0*(1-u)+q*u+A(0,0,1)*4*2.6*u*(1-u)+A(-2.5,-.9,0)*math.sin(math.pi*u)**.8
        return top(run(t),t)+A(0,0,.93)
    def frame(t):
        g=math.radians(kf(t,[(0,-107),(2.30,-107),(2.56,58,'s')]));f=A(math.cos(g),math.sin(g),0);u=A(0,0,1.)
        if t>=UP_:
            f=nrm(-BD2*A(1,1,0));q=math.radians(-360*EASE['s'](min(1,max(0,(t-UP_-.05)/(LAND_-UP_-.09)))));f,u=f*math.cos(q)+u*math.sin(q),u*math.cos(q)-f*math.sin(q)
        return aim(f,u)
    BL=D(CALM_,rx=.10,ry=-.10,rz=1.25,rap=88,shr=.08);wind_=lambda t:(4,1.5,0) if t<h-.05 else (-34*math.exp(-(t-h)*1.6)+5,-7*math.exp(-(t-h)*1.6)+1,9*math.exp(-(t-h)*2.2))
    K=[(0,D(CALM_,ht=-10,hp=4,hr=5)),(.34,D(CALM_,ht=-22,hp=-9,hr=-3,bend=-3),1.1),(.80,D(BL,ht=-16,hp=-4,rz=1.15),3.6),(h-.005,D(BL,hz=-.17,sq=.88,bend=7,hp=9,lx=-.30,ly=.05,rz=1.10),7.),(h+.13,D(BL,hz=-.03,sq=1.01,hp=-2,ht=-12,lx=-.20),2.8),
       (1.40,D(BL,hz=-.03,ht=2,hp=-5,hr=5,lx=-.20),1.7),(1.60,D(BL,hz=-.15,sq=.92,rz=1.10,bend=6,ht=-6,hp=5,hr=-4,lx=-.27),6.),(1.86,D(BL,hz=-.11,sq=.95,rz=1.14,ht=-20,hp=8,hr=-7,lx=-.25),1.6),(2.08,D(BL,hz=-.02,ht=-8,hp=5,hr=-5,lx=-.19),1.4),(2.28,D(BL,hz=-.30,sq=.90,bend=16,hp=-12,lx=-.34,ly=.26,lz=.0),2.4),(UP_-.03,D(BL,hz=.06,sq=1.16,bend=-6,hp=-22,lx=-.30,ly=.30,lz=-.1,rz=1.34),6.),
       (UP_+.09,TUCK,4.),(LAND_-.10,D(WIDE,lz=.6,rz=.6),4.),(LAND_,D(LANDC,hz=-.44,sq=.84),7.),(LAND_+.13,dict(RUN,hp=-14),3.4)]
    a=Free(K,[(0,'bored')],lambda t:(go(t),frame(t),(go(t+.02)-go(t)) if t>UP_ else A(0,0,1),1.10 if UP_+.02<t<LAND_-.12 else 1.),G_=((0,'fist','fist'),(.78,'fist','open'),(UP_+.05,'fist','fist')),seed=2,wind=wind_,lively=.18,walk=lambda t:D(ph=(t-LAND_)*5.0,step=.56,run=1.) if t>LAND_+.12 else None)
    at0=a.at
    def at_(t):   # his palm lies flat against the blade
        k=int(round(t*30));q=at0(t)
        if k in HH:return q
        HH[k]=float(a.hand['r'][2]);w=S01((t-.80)/.12)*(1-S01((t-UP_-.02)/.07))
        if w>.01:
            u=A(0,0,1.);f=nrm(-a.R[:,1]*A(1,1,0));e=np.cross(u,f);pv=a.hand['r']-u*.045;an=math.radians(80*w)
            for z in q:
                v=z['v'];d=v-pv;m=(np.linalg.norm(d,axis=1)<.24)&(d[:,2]>-.02)
                if not m.any():continue
                g=an*np.clip((d[m,2]+.02)/.05,0,1);Q=rodr(np.tile(-e,(m.sum(),1)),g);v=v.copy();v[m]=(np.einsum('nij,nj->ni',Q,d[m])+pv).astype(np.float32);z['v']=v;nn=z['n'].copy();nn[m]=np.einsum('nij,nj->ni',Q,nn[m]).astype(np.float32);z['n']=nn;z['lines']=[l for l in z['lines'] if not (np.linalg.norm(l[0].mean(0)-pv)<.2 and l[0].mean(0)[2]>pv[2])]
        return q
    a.at=at_
    # ---- the paving he stands on
    r=np.random.default_rng(12);S=Blk();RG=[]
    for i,(q0,q1,n) in enumerate(((.0,1.0,5),(1.0,2.2,8),(2.2,3.8,11),(3.8,6.2,14))):
        o=r.uniform(0,6);J=np.sort(r.uniform(-.22,.22,n))*0+r.uniform(-.24,.24,n)
        for k in range(n):
            a0,a1=[o+6.283*(k+z+J[(k+z)%n])/n for z in(0,1)]
            if a1<a0:a1+=6.283
            e=r.uniform(.93,1.07,4);Cr=[(max(q0,.02)*e[0],a0),(q1*.985*e[1],a0),(q1*.985*e[2],a1),(max(q0,.02)*e[3],a1)];Cr=[A(z*math.cos(w)+p0[0],z*math.sin(w)+p0[1],0) for z,w in Cr];S.add([[*(c-A(0,0,.62) for c in Cr),*(c-A(0,0,.02) for c in Cr)]],[CRM_,CR2,CR2,PL2,CRM_][int(r.integers(5))]);RG.append(i)
    S.done();RG=np.array(RG);oc=S.C-A(p0[0],p0[1],0);oc[:,2]=0;R_=np.linalg.norm(oc,axis=1);od=oc/R_[:,None];tilt=np.array([4,17,25,15])[RG]*r.uniform(.6,1.4,len(RG));out=np.array([.02,.18,.45,.5])[RG];hi=np.array([-.13,.10,.36,.12])[RG]*r.uniform(.6,1.5,len(RG));pop=np.array([.0,.55,1.35,.8])[RG]*r.uniform(.7,1.3,len(RG))
    nr=np.clip((od@nrm(A(-1.8,-3.1,0))-.05)/.5,0,1);pop*=1-.93*nr;hi=hi*(1-.9*nr);out=out*(1-.8*nr);tilt=tilt*(1-.75*nr)
    def paving(t):
        T_=S.C.copy();an=np.zeros(S.N)
        for t0,k in((h,1.),(LAND_,.35)):
            u=t-t0-R_*.018;on=u>0;e=np.clip(u/.16,0,1);e=1-(1-e)**3;air=np.maximum(0,pop*k*4*np.clip(u/.46,0,1)*(1-np.clip(u/.46,0,1)));T_+=od*(out*k*e*on)[:,None];T_[:,2]+=(hi*k*e+air)*on;an+=(tilt*k*e+air*16)*on
        return S.mesh(rodr(np.cross(np.tile([0,0,1.],(S.N,1)),od)*-1,np.radians(an)),T_)
    # ---- the tower that takes the shock
    TC=A(43.,38,-1);TB=belltower(tuple(TC),5.6,52,3).done();q=np.random.default_rng(8);zz=TB.C[:,2]+q.normal(size=TB.N)*1.3+2.2*np.sin(np.arctan2(TB.C[:,1]-38,TB.C[:,0]-43.)*2+1);m1=zz>7.5;m2=zz>25.;fd=nrm(A(.80,-.50,0));ax=np.cross(A(0,0,1),fd);T1=h+.20
    def tower(t):
        R=np.repeat(np.eye(3)[None],TB.N,0);P=TB.C.copy()
        if t>T1:
            a2=kf(t,[(T1,0),(T1+.20,1.6,'o'),(2.0,2.6),(3.4,34,'q')]);a1=kf(t,[(T1,0),(T1+.16,3.2,'o'),(T1+.45,2.6,'s'),(1.65,5.),(3.45,74,'q')]);dr=kf(t,[(T1,0),(T1+.10,.75,'i'),(T1+.18,.62,'o'),(3.45,1.7)]);R,P=topple(TB.C,P,R,TC+A(0,0,25)+fd*3.8,ax,math.radians(a2),m2);P[m2]-=A(0,0,kf(t,[(2.0,0),(3.4,3.4,'q')]));R,P=topple(TB.C,P,R,TC+A(0,0,7.5)+fd*4.6,ax,math.radians(a1),m1);P[m1]-=A(0,0,dr)
        return TB.mesh(R,P)
    ST=[chips(A(p0[0],p0[1],0)+A(.9,2.4,0),24,h+.01,12,3,.34,(CRM_,CR2,PLM),d=(.35,.9,1),cone=.42,spin=7.,away=True),chips(TC+A(0,0,9)+fd*3,16,T1+.12,10,5,1.5,(CRM_,CR2,CRM_),d=(.4,-.4,.35),cone=.7,spin=3.),chips(TC+A(0,0,26)+fd*3,16,2.15,7,6,1.5,(CRM_,CR2,PLM),d=(.5,-.3,.15),cone=.6,spin=2.6),chips(A(p0[0],p0[1]+1.,0),16,LAND_,10,9,.34,(CRM_,CR2,PLM),d=(.4,.6,1),cone=.5,spin=7.,away=True)]
    sk=nrm(A(-1.7,-3.,0));du=Dust2(rim_dust((p0[0],p0[1],.35),2.6,26,h+.01,1.25,30,4.5,.30,1.9,11,sk)+rim_dust((p0[0],p0[1],.5),3.6,20,h+.05,1.9,36,7.,.45,2.4,12,sk)+rim_dust((p0[0]+.4,p0[1],.4),1.6,22,LAND_,1.15,24,4.,.28,1.4,13)
        +[(TC+A(-1,-4,2.),16,T1,3.2,(8,4,1.),(-1,-5,7.),.8,3.2,3,2.),(TC+A(-2,-4,9),10,T1+.05,2.4,(5,3,1.6),(-3,-4.,1.),.7,1.5,4,2.4),(TC+A(1,-2,26),9,2.10,2.0,(4,3,1.6),(7,-4.,-9.),.7,1.3,5,1.2),(TC+A(14,-12,2),18,2.95,4.6,(14,8,1),(3,-4,8.),.8,3.,6,2.)])
    def bl(t):
        H_,d=sw(t);lb=kf(t,[(0,-8),(.52,-25,'s'),(.72,-27,'s'),(h-.04,27,'i'),(h+.10,20,'o'),(h+.32,23.5),(UP_-.02,24),(UP_+.15,11,'o'),(LAND_,24,'i'),(LAND_+.15,21,'o')]);yw=kf(t,[(0,-6),(.50,-27,'s'),(.72,-29,'s'),(h-.05,15,'i'),(h+.2,10,'o'),(UP_,10),(UP_+.15,2,'o'),(LAND_,11,'i')]);hd=kf(t,[(0,14),(.5,30),(.78,34),(h+.03,-4,'i'),(h+.24,12,'o'),(UP_,10),(UP_+.12,-12,'o'),(LAND_+.1,14)])
        la=kf(t,[(0,4),(.6,30,'s'),(.76,32,'s'),(h+.02,-46,'i'),(h+.30,-22,'o'),(UP_,-20),(UP_+.16,-44,'o'),(LAND_+.1,-14)])
        return giant(t,blade(H_,d),turn=0,ra=(tuple(H_+A(0,.4,1)),(1,.2,-.5),grip(-d)),lua=(la,10,0),lfa=(-14-abs(la)*.6,0,0),body=(lb,0,yw),head=(hd,0,-yw*.6),**{k:v for k,v in FIST.items() if k[0]=='r'}).meshes()+still(*(() if t<CUT1 else ('b','d','e')))+[tower(t),paving(t)]+[z(t) for z in ST]
    def cm(t):
        if t<CUT1:return C((0,(-72,-4,1.4),(4,20,31.),15.2,-3),(.70,(-70,-4.4,1.4),(4,20,33.),15.4,-3),(CUT1,(-66,-5.4,1.4),(4,9,20.),17.5,1))(t)
        if t<CUT2:return C((CUT1,(-2.50,-16.4,.44),(-.30,-12.6,1.88),23.,-6),(h+.10,(-2.75,-16.95,.40),(-.24,-12.6,1.78),20.5,-8),(h+.36,(-2.48,-16.35,.46),(-.26,-12.6,1.84),22.5,-5),(CUT2,(-2.30,-16.1,.52),(-.28,-12.6,1.84),23.6,-3))(t)
        z=go(max(CUT2,t-LIN(.0,.03,(t-UP_)/.4)));w=S01((t-UP_)/.15);k=S01((t-UP_)/(LAND_-UP_));z=A(z[0],z[1],LIN(1.15,z[2]+.15,w))
        e=C((CUT2,(-5.6,-4.9,-.45),(0,0,0),25.,2),(UP_,(-5.3,-4.6,-.50),(0,0,0),26.,3),(LAND_,(-5.0,-4.4,-1.2),(0,0,0),23.,-2),(T,(-4.7,-3.3,-.7),(0,0,0),24.,-3))(t);p=np.array([p0[0]*(1-k)+z[0]*k,z[1],z[2]]);return p+np.array(e[0],float)*A(1,1,1),p+A(.35,.5,LIN(.55,.05,w)),e[2],e[3]
    c=quake(cm,[(h,.12,9.),(1.60,.02,8.),(LAND_,.07,9.),(3.42,.035,7.)],0.)
    def smear(im,t,s):   # the blade leaves the air scratched behind it
        w=abs(ang(t)-ang(t-1/30))
        if w<1.2 or t>LAND_+.02:return im
        r=np.random.default_rng(int(t*30))
        def f(cv_):
            for i in range(46):
                m=r.uniform(14,55);e=r.uniform(-2.2,2.2);k=r.uniform(.5,1.7)/30;P=[P2(s,top(m,t-k*z,e)) for z in(1.,.66,.33,.0)]
                if any(z is None or z[1]<.8 or abs(z[0]).max()>6000 for z in P):continue
                wd=min(26,r.uniform(.05,.30)*s.l/36*1920/P[-1][1]);cv_.drawPath(taper([z[0] for z in P],[.3,wd*.5,wd,wd*.6]),fillp('F6E3BE' if r.random()<.6 else INKB,.95))
        return over(im,f)
    def pre(im,t,s):return du.draw(smear(im,t,s),t,s)
    def post(im,t,s):
        k=int(round((t-h)*30))
        if k in(0,1):return impact(im,s,P2(s,PALM)[0],k,3)
        if 2<=k<5:im=zoom(im,s,t,P2(s,PALM)[0],.9-.2*(k-2),46,560,1)
        k2=int(round((t-LAND_)*30))
        if 0<=k2<3:im=zoom(im,s,t,P2(s,top(ML,t))[0],.7-.2*k2,34,420,4)
        return grade(im)
    return cam2([a],bl,c,(4,14,78),hk=.10,pre=pre,post=post,key=lambda t:(tuple(p0+A(-3.6,-2.6,2.2)),tuple(p0),34,14,(.10,.07,.04)))
if __name__=='__main__':
    import traceback
    n=sys.argv[4];st=int(sys.argv[3]);L=[int(q) for q in sys.argv[5].split(',')] if len(sys.argv)>5 else None;f=SH[n](DU[n]);N_=round(DU[n]*30)
    try:
        for i in range(N_):
            p=f'{OUT}/{n}_{i:03d}.jpg'
            if (i in L if L is not None else i%st==0) and not os.path.exists(p):im=f.frame(i/30);cv2.imwrite(p,(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8),[1,95])
            else:[z.at(i/30) for z in f.acts]
    except Exception:print('ERR',traceback.format_exc()[-1500:],flush=True)
