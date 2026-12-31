"""Eight outfits for the samurai film, cut and sewn over his own body.  outfits.py OUT SCALE 1 n n n"""
from ronin import *
PI=math.pi
def tri(nu,nv,close=False):
    i=np.arange(nu*nv).reshape(nu,nv);q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);return np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]).astype(np.int32)
class Tailor:
    def __init__(s,R,p,piv):s.R=np.asarray(R,float);s.p=np.asarray(p,float);s.piv=np.asarray(piv,float);s.out=[];s.kf=1.
    def grid(s,G,cols,line=1.2,flip=False,gloss=0.,ref=None,edge=None,crease=0):   # G (nu,nv,3) in his own space.  outside is away from ref (his middle, unless told)
        G_=G;G=G*s.kf;ref=None if ref is None else ref*s.kf;nu,nv=G.shape[:2];n=np.cross(np.gradient(G,axis=0),np.gradient(G,axis=1));n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9;o=G-(np.stack([G[...,0]*0,G[...,1]*0,G[...,2]],-1) if ref is None else ref);fl=(n*o).sum()<0;n=-n if fl else n
        W_=lambda x:((x-s.piv)@s.R.T+s.p).astype(np.float32);Nn=lambda x:(x@s.R.T).astype(np.float32);V=W_(G.reshape(-1,3));N=Nn(n.reshape(-1,3));T0=tri(nu,nv);P=PM(nu*nv,T0 if fl else T0[:,::-1].copy(),cols,line);P.v=V;P.n=N;P.gloss=gloss;L=[]
        ed=(line>.5) if edge is None else edge
        if ed:
            G0,G1=G[:,0],G[:,-1]
            for g,m in((G[0],n[0]),(G[-1],n[-1]),(G0,n[:,0]),(G1,n[:,-1])):
                if len(g)>2 and not (nv>30 and (g is G0 or g is G1) and np.linalg.norm(G[nu//2,0]-G[nu//2,-1])<.004) and np.linalg.norm(np.diff(g,axis=0),axis=1).sum()>.03:g2=g+m*.004;L.append((W_(g2),Nn(m),1.7*line))
        r=np.random.default_rng(nu*nv)
        for _ in range(crease):   # folds, drawn up from the hem
            k=int(r.integers(4,nv-4));a=int(nu*r.uniform(.45,.8));b=nu-1-int(r.integers(0,3));0 if b-a<3 else L.append((W_(G[a:b,k]+n[a:b,k]*.004),Nn(n[a:b,k]),1.0))
        s.out.append(dict(part=P,v=V,n=N,lines=L,k=1.,vivid=1));return G_
    def wrap(s,K,cols,a0=-PI/2,a1=1.5*PI,na=72,nz=40,fold=0.,fk=9,tear=0.,seed=0,line=1.2,sway=(0,0),crease=None):   # K: (z, half width, half depth, y shift) from top to bottom, round the body from angle a0 to a1; -90 deg is his front
        r=np.random.default_rng(seed);z=np.array([k[0] for k in K]);t=np.linspace(0,1,nz);tt=np.linspace(0,1,len(K));f=lambda j:np.interp(t,tt,[k[j] for k in K]);a=np.linspace(a0,a1,na);Z,RX_,RY_,CY=f(0),f(1),f(2),f(3);ph=r.uniform(0,6);w=t**1.6
        m=1+fold*w[:,None]*(np.cos(a*fk+ph)+.5*np.cos(a*fk*1.7+ph*2))[None];te=tear*np.interp(a,np.linspace(a0,a1,34),r.uniform(-1,1,34))*1.;G=np.zeros((nz,na,3));G[...,0]=np.cos(a)[None]*RX_[:,None]*m+sway[0]*(w**1.2)[:,None];G[...,1]=np.sin(a)[None]*RY_[:,None]*m+CY[:,None]+sway[1]*(w**1.2)[:,None];G[...,2]=Z[:,None]+te[None]*(t**6)[:,None];return s.grid(G,cols,line,crease=(8 if fold>.02 else 0) if crease is None else crease)
    def tube(s,P,r,cols,na=26,n=26,line=1.2,fold=0.,open_=0.):   # sleeve or leg along a path
        P=spl(P,8);T_=np.linspace(0,1,len(P));u=np.linspace(0,1,n);P=np.stack([np.interp(u,T_,P[:,i]) for i in range(3)],1);R_=np.interp(u,np.linspace(0,1,len(r)),r);d=np.gradient(P,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];x=np.cross(d,A(0,1,.02));x/=np.linalg.norm(x,axis=1)[:,None];y=np.cross(d,x);a=np.linspace(0,2*PI,na);m=1+fold*(u**1.4)[:,None]*np.cos(a*5+1)[None];return s.grid(P[:,None]+(x[:,None]*np.cos(a)[None,:,None]+y[:,None]*np.sin(a)[None,:,None])*(R_[:,None]*m)[...,None],cols,line,ref=P[:,None],crease=3 if fold>.04 else 0)
    def band(s,G,j0,j1,cols,off=.006,line=.8,axis=1):   # trim laid on an edge of a garment
        g=G[:,j0:j1] if axis==1 else G[j0:j1];n=np.cross(np.gradient(G,axis=0),np.gradient(G,axis=1));n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9;o=G-np.stack([G[...,0]*0,G[...,1]*0,G[...,2]],-1);n=n if (n*o).sum()>0 else -n;n=n[:,j0:j1] if axis==1 else n[j0:j1];return s.grid(g+n*off,cols,line)
BLK,WHT,BONE,IND,GRY,RED_,STRAW,BRN=('2C2740','120E20'),('F3EEE6','A99FBE'),('E6D7BC','A08A86'),('39406E','1B1D3E'),('6B6478','383248'),('E2263C','8A0F2E'),('D9B36C','8E6238'),('7A5238','43292A')
def dress(n,a,F):
    B=a.a.B;T=Tailor(a.R,a.p0,a.piv);kf=T.kf=a.k/1.02;AR={h:[np.asarray(q,float)/kf for q in B.arms[h][:3]] for h in('l','r')};ex=[]
    rec=lambda i,c:F[i].update(cols=c)
    TEE,JEAN,SL=(2,3),(1,7,8,13,19),(11,17);belt=(4,5,6)
    def hide(*ii):[F[i].update(hid=1) for i in ii]
    def sleeves(cols,r,to=1.,fold=.06,trim=None,line=1.2):
        for h in'lr':
            S_,E_,W_=AR[h];f=-1 if h=='l' else 1;S0=S_+A(-f*.035,0,.035);end=E_+(W_-E_)*(to-1)*1. if to>1 else S_+(E_-S_)*to;P=[S0,S_+A(f*.018,0,-.03),(S_+E_)/2+A(f*.012,0,0),E_,end] if to>1 else [S0,S_+A(f*.018,0,-.03),end]
            G=T.tube(P,r,cols,fold=fold,line=line)
            if trim:T.grid((lambda c:c+(G[-3:]-c)*1.05)(G[-3:].mean(1,keepdims=True)),trim,.9,ref=G[-3:].mean(1,keepdims=True))
    def hakama(cols,z1=.10,r=(.115,.135,.165,.19),stripe=None):
        hide(*JEAN);T.wrap([(.80,.165,.120,.0),(.70,.180,.135,0),(.60,.185,.140,0)],cols,fold=.03,nz=12)
        for f in(-1,1):T.tube([(f*.080,0,.72),(f*.092,0,.52),(f*.112,.004,.30),(f*.128,.008,z1)],r,cols,fold=.10,n=30,na=40)
    def sash(cols,z0=.735,z1=.83,tail=True,sd=1):
        hide(*belt);T.wrap([(z1,.190,.142,0),((z0+z1)/2,.200,.152,0),(z0,.197,.150,0)],cols,nz=8,line=1.)
        if tail:
            for k,(x,l) in enumerate(((.05,.30),(.085,.24))):g=np.zeros((14,5,3));u=np.linspace(0,1,14);g[...,0]=(sd*(x+.02*np.sin(u*3+k)))[:,None]+np.linspace(-.021,.021,5)[None];g[...,1]=(-.158-.030*u**.7)[:,None];g[...,2]=(z0+.03-l*u)[:,None];T.grid(g,cols,1.,flip=True)
    def vneck(cols,trim,z1=.70,rx=.186,ry=.137,flare=.0,lap=.30):   # crossed front: two halves, left over right
        G=T.wrap([(1.195,.075,.070,.0),(1.165,.150,.100,0),(1.09,.178,.124,0),(.95,.180,.130,0),(.80,.176,.130,0),(z1,rx+flare,ry+flare,0)],cols,fold=.03,nz=34)
        for f,o in((-1,.012),(1,.018)):   # collar bands
            g=np.zeros((18,4,3));u=np.linspace(0,1 if f>0 else .60,18);x0,x1=f*.066,-f*.052;xx=x0+(x1-x0)*u;zz=1.185-.36*u;yy=-(np.interp(u,[0,.25,.6,1],[.062,.112,.134,.134])+o);dr=nrm(A(x1-x0,0,-.36));pr=A(-dr[2],0,dr[0])*f;w=np.linspace(-.020,.020,4);g[...,0]=xx[:,None]+pr[0]*w[None];g[...,2]=zz[:,None]+pr[2]*w[None];g[...,1]=yy[:,None];T.grid(g,trim,1.,flip=f>0)
        return G
    def straps(h,cols,k0=.15,k1=1.):   # bandage round a forearm
        S_,E_,W_=AR[h]
        for i in range(7):u=k0+(k1-k0)*i/7;c=E_+(W_-E_)*u;d=(W_-E_)*(k1-k0)/7.6;T.tube([c,c+d*.5,c+d],(.047-.010*u,.049-.010*u,.046-.010*u),cols,n=6,line=.7)
    if n==1:   # the wanderer
        rec(2,BLK);rec(3,BLK);hakama(GRY,.20,(.105,.118,.128,.118));sash(RED_,tail=False)
        T.wrap([(1.205,.085,.080,0),(1.16,.200,.150,.0),(1.05,.262,.205,.01),(.90,.292,.235,.02),(.66,.322,.262,.03)],BRN,fold=.055,tear=.055,seed=4,na=110,nz=44);G=T.wrap([(1.235,.088,.086,0),(1.19,.150,.128,0),(1.155,.170,.135,0)],GRY,fold=.03,nz=10)
        H_=np.asarray(B.at['head'][1],float)/kf+A(0,0,.23*1.02);t_=math.radians(-9);u=np.linspace(0,1,20);aa=np.linspace(0,2*PI,72);g=np.zeros((20,72,3));rr=.012+.395*u;zz=.300-.205*u**.82;g[...,0]=rr[:,None]*np.cos(aa);g[...,1]=rr[:,None]*np.sin(aa);g[...,2]=zz[:,None]+.004*np.cos(aa*36)*u[:,None];g=g@rx(t_).T+H_+A(0,.01,-.03);T.grid(g,STRAW,1.5,ref=H_+A(0,0,-.3),edge=False);T.grid(g[-3:]+A(0,0,.004),BRN,1.,ref=H_+A(0,0,-.3))
    if n==2:   # street ronin: a long open coat over a white tee
        rec(2,WHT);rec(3,WHT);rec(11,WHT);rec(17,WHT);[rec(i,IND) for i in JEAN]
        G=T.wrap([(1.205,.098,.088,.012),(1.165,.176,.118,.006),(1.06,.203,.146,.006),(.90,.208,.158,.008),(.70,.226,.180,.012),(.42,.262,.220,.03)],BLK,a0=-PI/2+.62,a1=1.5*PI-.62,fold=.045,seed=2,na=90,nz=46,tear=.012);T.band(G,0,5,BONE);T.band(G,-5,None,BONE);T.band(G,-4,None,RED_,axis=0);sleeves(BLK,(.066,.074,.080,.092,.112),1.92,trim=BONE)
    if n==3:   # training gi
        vneck(WHT,BONE,.62,flare=.018);hide(*TEE);[rec(i,WHT) for i in SL];sleeves(WHT,(.066,.076,.082),1.02,fold=.05);[rec(i,WHT) for i in JEAN];hakama(WHT,.16,(.108,.122,.130,.118));sash(BLK);straps('l',BONE,.1);straps('r',BONE,.1)
    if n==4:   # hooded cloak
        rec(2,BLK);[rec(i,('3A3448','1B1628')) for i in JEAN];hide(*())
        T.wrap([(1.225,.105,.100,.02),(1.165,.205,.150,.01),(1.0,.250,.196,.015),(.70,.285,.232,.03),(.20,.335,.290,.06)],IND,a0=-PI/2+.30,a1=1.5*PI-.30,fold=.055,tear=.07,seed=7,na=120,nz=60);H_=np.asarray(B.at['head'][1],float)/kf+A(0,0,.23*1.02)
        el=np.linspace(-1.05,1.56,34);az=np.linspace(-PI/2+.98,1.5*PI-.98,60);g=np.zeros((34,60,3));R0=.292;c=np.cos(el)[:,None];g[...,0]=np.cos(az)*c*R0;g[...,1]=np.sin(az)*c*R0*1.05+.030;g[...,2]=np.sin(el)[:,None]*R0*1.05;top=el>1.02;g=g+H_;T.grid(g,IND,1.5,ref=H_);q=g+(g-H_)*.02;T.grid(q[:,:3],RED_,1.,ref=H_);T.grid(q[:,-3:],RED_,1.,ref=H_);T.wrap([(1.255,.10,.095,-.004),(1.20,.150,.125,-.004),(1.16,.155,.128,0)],IND,fold=.03,nz=10)
    if n==5:   # festival yukata with ink drops
        G=vneck(IND,WHT,.70);hide(*TEE);hide(*SL);sleeves(IND,(.068,.084,.096,.118,.150),1.72,fold=.05,trim=WHT);hide(*JEAN);S_=T.wrap([(.82,.176,.128,0),(.60,.186,.142,0),(.35,.184,.146,.004),(.13,.186,.150,.008)],IND,fold=.028,fk=7,nz=40,na=100);sash(RED_,.745,.85,tail=True)
        r=np.random.default_rng(2)
        for g_ in(S_,G):
            nz_,na_=g_.shape[:2]
            for _ in range(15 if g_ is S_ else 8):
                i,j=int(r.integers(4,nz_-5)),int(r.integers(2,na_-6));c=g_[i,j];nn=np.cross(g_[i+1,j]-c,g_[i,j+1]-c);nn=nn/np.linalg.norm(nn);nn=nn if nn[0]*c[0]+nn[1]*c[1]>0 else -nn;t1=nrm(g_[i,j+1]-c);t2=nrm(np.cross(nn,t1));t2=t2 if t2[2]>0 else -t2;aa=np.linspace(0,2*PI,18);w=.017*r.uniform(.8,1.25);rad=np.stack([np.zeros(18),np.full(18,1.)])[...,None];out=t1*np.cos(aa)[:,None]*w+t2*(np.sin(aa)+np.clip(np.sin(aa),0,1)**4*1.1)[:,None]*w;T.grid(c+nn*.006+rad*out,WHT,.0001,ref=c-nn*.1)
    if n==6:   # borrowed armour
        rec(2,BLK);hakama(('453E5C','1E1930'),.15,(.110,.125,.150,.150));sash(RED_,sd=-1);lac,lac2,cord=('2E2539','140E20'),('473A58','221932'),('E9DAC0','A08A86')
        for j in range(4):   # breastplate in laced rows
            z1=1.085-.060*j;T.wrap([(z1,.199,.146,0),(z1-.030,.204,.150,0),(z1-.056,.202,.149,0)],lac if j%2 else lac2,nz=6,line=1.);T.wrap([(z1-.052,.208,.155,0),(z1-.063,.208,.155,0)],cord,nz=3,line=.8)
        for h,mx in(('r',5),):
            S_,E_,W_=AR[h];f=1 if h=='r' else -1
            for j in range(mx):   # one big shoulder guard
                aa=np.linspace(-1.25,1.25,20);rr=.098+.011*j;z1=S_[2]+.055-.046*j;g=np.zeros((5,20,3));w=np.linspace(0,1,5);g[...,0]=f*(abs(S_[0])-.045+.008*j+(rr+.006*w)[:,None]*np.cos(aa));g[...,1]=S_[1]+(rr*1.12+.004*w)[:,None]*np.sin(aa);g[...,2]=(z1-.042*w)[:,None]
                T.grid(g,lac if j%2 else lac2,1.2,ref=A(f*(abs(S_[0])-.06),S_[1],z1));g2=g[-2:]*1.;g2[0,:,2]=z1-.036;g2[1,:,2]=z1-.045;g2[...,0]+=f*.004;T.grid(g2,cord,.8,ref=A(f*(abs(S_[0])-.06),S_[1],z1))
            for i in range(3):c0=E_+(W_-E_)*(.08+.29*i);c1=E_+(W_-E_)*(.34+.29*i);T.tube([c0,(c0+c1)/2,c1],(.056-.004*i,.058-.004*i,.052-.004*i),lac2 if i%2 else lac,n=6,line=1.)
        G=np.zeros((20,5,3));u=np.linspace(0,1,20);G[...,0]=(.150-.30*u)[:,None];G[...,2]=(1.175-.30*u)[:,None]+np.linspace(-.016,.016,5);G[...,1]=-(.112+.052*np.sin(u*PI))[:,None];T.grid(G,BRN,1.,flip=True);straps('l',WHT,.05)
    if n==7:   # bomber jacket, red lining
        rec(2,WHT);rec(3,WHT);[rec(i,('3A3448','1B1628')) for i in JEAN]
        G=T.wrap([(1.215,.100,.090,.010),(1.165,.166,.120,.004),(1.06,.192,.146,.004),(.92,.198,.156,.004),(.82,.194,.152,.004),(.775,.176,.136,.004)],BLK,a0=-PI/2+.36,a1=1.5*PI-.36,fold=.018,fk=6,seed=3,na=80,nz=40);T.band(G,0,4,RED_,.004);T.band(G,-4,None,RED_,.004);T.band(G,-5,None,GRY,axis=0);sleeves(BLK,(.064,.076,.076,.072,.052),1.86,fold=.03,trim=GRY,line=1.3);T.wrap([(1.245,.112,.102,.012),(1.205,.128,.112,.012),(1.175,.140,.112,.010)],GRY,a0=-PI/2+.5,a1=1.5*PI-.5,nz=8,na=50)
    if n==8:   # Hana's noodle shop
        rec(2,WHT);rec(3,WHT);rec(11,WHT);rec(17,WHT);[rec(i,('3A3448','1B1628')) for i in JEAN];g=np.zeros((30,30,3));u=np.linspace(0,1,30);w=np.interp(u,[0,.12,.32,.36,1],[.070,.080,.105,.158,.176]);x=np.linspace(-1,1,30);g[...,0]=w[:,None]*x;g[...,2]=(1.10-.68*u)[:,None]+.004*np.cos(x*9)*u[:,None];dd=np.interp(u,[0,.2,.45,1],[.118,.136,.142,.160]);g[...,1]=-(dd[:,None]*np.sqrt(np.clip(1-(g[...,0]/.215)**2,.05,1))+.012+.010*np.cos(x*8+1)*u[:,None]);T.grid(g,IND,1.2,flip=True)
        aa=np.linspace(0,2*PI,26);out=np.stack([np.cos(aa),np.zeros(26),np.sin(aa)],1);c=A(0,-.156,.98);T.grid(c+np.stack([np.zeros(26),np.full(26,1.)])[...,None]*out*.042,WHT,.6,edge=False);dq=np.stack([np.cos(aa),np.zeros(26),np.sin(aa)+np.clip(np.sin(aa),0,1)**4*.9],1);T.grid(c+A(0,-.004,-.006)+np.stack([np.zeros(26),np.full(26,1.)])[...,None]*dq*.019,('1A1426','1A1426'),.4,edge=False)
        H_=np.asarray(B.at['head'][1],float)/kf+A(0,0,.23*1.02);aa=np.linspace(0,2*PI,70);el=np.linspace(.42,.66,5);R0=.243;g=np.stack([np.stack([np.cos(aa)*math.cos(e)*R0,np.sin(aa)*math.cos(e)*R0,np.full(70,math.sin(e)*R0)],1) for e in el]);T.grid(g+H_,RED_,1.,ref=H_)
        for k in(-1,1):b=np.zeros((10,4,3));u=np.linspace(0,1,10);b[...,0]=(.03*k+.06*k*u)[:,None]+.0;b[...,2]=(.115-.10*u)[:,None]+np.linspace(-.018,.018,4);b[...,1]=(.215+.05*u)[:,None];T.grid(b+H_,RED_,1.,ref=H_)
        for h in'lr':S_,E_,W_=AR[h];T.tube([S_+(E_-S_)*.62,S_+(E_-S_)*.8,E_],(.070,.072,.070),WHT,n=8,line=1.)
    return [q for q in F if not q.get('hid')]+T.out,ex
NAMES={1:'WANDERER',2:'STREET RONIN',3:'TRAINING GI',4:'HOODED CLOAK',5:'YUKATA',6:'STOLEN ARMOUR',7:'BOMBER',8:'NOODLE SHOP'}
SCARFED={1:0,2:1,3:0,4:0,5:0,6:1,7:0,8:0}
def scene2(n):   # the chosen coat, on the night he comes
    import ronin
    g0=ronin.Free
    class F2(g0):
        def __init__(s,K,F,go,**o):
            super().__init__(K,F,go,**o);z=go(0);s.R=z[1];s.p0=z[0];b=s.at
            def at(tt):
                k=int(round(tt*30))
                if s.j is not None and k==s.j and hasattr(s,'_d'):return s._d
                F_=b(tt);s._d=dress(n,s,[dict(q) for q in F_])[0];return s._d
            s.at=at
    ronin.Free=F2;ronin.dusk()
def draw(n,cmf=None,turn=-107,t=.5,hero=(0,0,0)):
    g=math.radians(turn);a=Free([(0,D(CALM_,ht=-10,lx=-.25,rx=.25,ly=-.02,ry=-.02,lz=.02,rz=.02))],[(0,'bored')],lambda t:(A(*hero)+A(0,0,.95),aim(A(math.cos(g),math.sin(g),0))),seed=2,scarf=True if SCARFED[n] else 'wrap' if n in(3,) else False,wind=(9,4,1.5),lively=.06);a.p0=A(*hero)+A(0,0,.95);EX=[]
    at0=a.at
    def at(tt):
        F=[dict(q) for q in at0(tt)];q,e=dress(n,a,F);EX[:]=e;return q
    a.at=at;[at0(i/30) for i in range(int(t*30))];a.at(t)
    f=cam2([a],lambda tt:EX,cmf or (lambda tt:((-1.15,-4.3,.78),(.0,0,.93),43.5,-2)),(0,0,16),hk=0.);return (grade(f.frame(t))[...,::-1]*255).astype(np.uint8)
if __name__=='__main__':
    import traceback
    if sys.argv[4]=='scene':scene2(int(sys.argv[5]));sys.exit()
    for k in map(int,sys.argv[4:]):
        try:cv2.imwrite(f'{OUT}/o{k}.png',draw(k))
        except Exception:print('ERR',k,traceback.format_exc()[-900:],flush=True)
