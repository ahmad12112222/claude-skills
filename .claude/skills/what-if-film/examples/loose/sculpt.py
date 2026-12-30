"""Bodies sculpted from muscles, not tubes.  Every part is a smooth solid (signed distance -> mesh) in its rest place.
Front is -y, up is +z, metres.  A part = verts, normals, bone weights, colours, plus crease lines that ride on the skin."""
import numpy as np
from skimage.measure import marching_cubes
A=lambda *v:np.array(v,np.float32)
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def cone(p,a,b,r0,r1):a,b=A(*a),A(*b);d=b-a;t=np.clip(((p-a)@d)/(d@d+1e-9),0,1);return np.linalg.norm(p-a-t[:,None]*d,axis=1)-(r0+(r1-r0)*t)
def elp(p,c,r,R=None):
    q=p-A(*c)
    if R is not None:q=q@R
    r=A(*r);k0=np.linalg.norm(q/r,axis=1);k1=np.linalg.norm(q/r/r,axis=1);return k0*(k0-1)/(k1+1e-9)
def bx(p,c,b,r):q=np.abs(p-A(*c))-(A(*b)-r);return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-r
def ry(a):a=np.radians(a);return np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]],np.float32)
def rx(a):a=np.radians(a);return np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]],np.float32)
def rz(a):a=np.radians(a);return np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]],np.float32)
def U(k,*d):
    o=d[0]
    for q in d[1:]:o=smin(o,q,k)
    return o
def loop(p,L,r):   # tapered lock of hair along points
    L=np.array(L,np.float32);n0=len(L)
    if n0>2:   # rounded, never angular
        u=np.linspace(0,n0-1,(n0-1)*3+1);i=np.minimum(u.astype(int),n0-2);f=(u-i)[:,None];g=lambda k:L[np.clip(k,0,n0-1)];a,b_,c,d=g(i-1),g(i),g(i+1),g(i+2);L=.5*(2*b_+(c-a)*f+(2*a-5*b_+4*c-d)*f*f+(3*b_-a-3*c+d)*f**3)
    n=len(L)-1;o=None
    for i in range(n):d=cone(p,L[i],L[i+1],np.interp(i/n,np.linspace(0,1,len(r)),r),np.interp((i+1)/n,np.linspace(0,1,len(r)),r));o=d if o is None else np.minimum(o,d)
    return o
def mesh(f,lo,hi,s):
    lo,hi=A(*lo),A(*hi);n=np.ceil((hi-lo)/s).astype(int)+1;g=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*s for i in range(3)],indexing='ij'),-1).reshape(-1,3).astype(np.float32);d=f(g).reshape(n);v,F,_,_=marching_cubes(d,0,spacing=(s,)*3);v=(v+lo).astype(np.float32);e=s*.7;N=np.stack([f(v+A(*(e*(i==j) for j in range(3))))-f(v-A(*(e*(i==j) for j in range(3)))) for i in range(3)],-1);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    t=np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]]);
    if ((t*N[F[:,0]]).sum(1)).mean()<0:F=F[:,::-1]
    return v,N.astype(np.float32),F.astype(np.int32)
def surf(f,o,d,far=.5):   # walk out from inside until the skin
    o,d=A(*o),A(*d);d=d/np.linalg.norm(d);t=np.linspace(0,far,240);v=f(o+t[:,None]*d);i=np.nonzero((v[:-1]<0)&(v[1:]>=0))[0];return o+d*(t[i[-1]] if len(i) else far*.1)
class Part:
    def __init__(s,f,lo,hi,st,bones,cols,line=1.,lines=(),face=None,gloss=0.,w=None):
        s.v,s.n,s.f=mesh(f,lo,hi,st);s.bones=bones;s.cols=cols;s.line=line;s.st=st;s.face=face;s.gloss=gloss;s.wf=w;s.w=w(s.v) if w else np.ones((len(s.v),1),np.float32);s.L=[]
        for pts,wd in lines:
            q=np.array([surf(f,*z) for z in pts]);m=np.linspace(0,len(q)-1,max(8,len(q)*5));q=np.stack([np.interp(m,np.arange(len(q)),q[:,i]) for i in range(3)],-1);k=np.array([1,2,3,2,1])/9.
            for i in range(3):q[2:-2,i]=np.convolve(q[:,i],k,'valid')
            s.L.append((q.astype(np.float32),s._w(q.astype(np.float32)),wd))
    def _w(s,p):return s.wf(p) if s.wf else np.ones((len(p),1),np.float32)
def two(axis,at,soft):   # smooth hand-over from one bone to the next along an axis
    def w(p):t=np.clip((p[:,axis]-at+soft)/(2*soft),0,1);t=t*t*(3-2*t);return np.stack([1-t,t],-1).astype(np.float32)
    return w
# ------------------------------------------------------------------ hands. wrist at 0, fingers along +x, palm faces -y.., thumb up (+z)
HP=dict(relax=([18,28,20],[24,34,24],[28,38,26],[32,40,28],(35,-18,20)),open=([2,4,2],[0,3,2],[2,4,2],[6,6,4],(62,-8,5)),flat=([0,2,2],[0,2,2],[0,2,2],[2,4,2],(14,-8,6)),fist=([86,98,55],[88,100,55],[88,100,55],[88,98,55],(20,-52,46)),point=([4,4,2],[84,100,55],[88,100,55],[88,98,55],(20,-50,46)),grip=([52,62,34],[56,64,36],[58,66,38],[60,68,40],(30,-58,30)),claw=([20,58,40],[18,60,42],[20,60,42],[26,58,40],(66,-24,34)))
def handf(kind,sp=1.):
    P=HP[kind];sg=[]
    for i,(z,L) in enumerate(((.026,.074),(.008,.082),(-.011,.076),(-.028,.060))):
        a=0.;p=A(.082-.004*abs(i-1),0,z);spr=[7,1,-5,-11][i]*(1 if kind in('open','claw') else .25)
        for j,(k,l) in enumerate(zip(P[i],(.46,.31,.23))):
            a+=k;ln=L*l;d=A(np.cos(np.radians(a))*np.cos(np.radians(spr)),-np.sin(np.radians(a)),np.sin(np.radians(spr))*abs(np.cos(np.radians(a))));q=p+d*ln;sg.append((p,q,[.0098,.0092,.0084][j],[.0092,.0084,.0074][j]));p=q
    up,inn,fl=P[4];p=A(.022,-.012,.026);a=np.radians(up);b=np.radians(inn);d=A(np.cos(a)*np.cos(b),np.sin(b),np.sin(a)*np.cos(b));q=p+d*.040;th=[(p,q,.0145,.0115)];a2=np.radians(up-fl);d=A(np.cos(a2)*np.cos(b*1.2),np.sin(b*1.2),np.sin(a2)*np.cos(b*1.2));q2=q+d*.032;th+=[(q,q2,.0112,.0104)];q3=q2+d*.022;th+=[(q2,q3,.0104,.0086)]
    if kind in('fist','point'):t_=[A(.020,-.010,.028),A(.050,-.036,.036),A(.076,-.050,.016),A(.081,-.050,-.006)];th=[(t_[0],t_[1],.0145,.0120),(t_[1],t_[2],.0118,.0108),(t_[2],t_[3],.0108,.0092)]   # thumb folded over the fingers
    def f(p):
        palm=U(.012,bx(p,(.045,.0,.0),(.044,.0145,.040),.0135),cone(p,(-.035,0,0),(.02,0,0),.0225,.021),elp(p,(.030,-.010,.020),(.030,.016,.020)));o=palm
        for i in range(4):
            d=U(.004,*[cone(p,*z) for z in sg[i*3:i*3+3]]);o=smin(o,d,.0042) if kind!='fist' else smin(o,d,.0030)
        return smin(o,U(.006,*[cone(p,*z) for z in th]),.007)
    return f
_HC={}
def handpart(kind,k,cols,line):
    if kind not in _HC:
        f=handf(kind);_HC[kind]=mesh(f,(-.05,-.10,-.07),(.20,.045,.125),.0030)
    v,n,F=_HC[kind];p=Part.__new__(Part);p.v,p.n,p.f=v*k,n,F;p.bones=['hand'];p.cols=cols;p.line=line;p.face=None;p.gloss=0;p.wf=None;p.w=np.ones((len(v),1),np.float32);p.L=[];return p
# ------------------------------------------------------------------ limbs, along +x from the joint. -y is front
def armf(b):
    m,Lu,Ll=b['m'],b['Lu'],b['Ll'];T=Lu+Ll
    def f(p):
        return U(.030,elp(p,(.035,0,.006),(.088*m**.5,.058*m,.062*m)),cone(p,(0,0,0),(Lu,0,0),.040*m,.032*m**.6),elp(p,(Lu*.52,-.018*m,0),(Lu*.36,.033*m,.036*m)),elp(p,(Lu*.48,.020*m,-.002),(Lu*.40,.032*m,.036*m)),cone(p,(Lu,0,0),(T,0,0),.033*m**.6,.0215),elp(p,(Lu+Ll*.27,.0,.0),(Ll*.33,.038*m**.8,.043*m**.8)))
    return f
def armpart(b,cols,line,cut=1):
    f0=armf(b);f=(lambda p:np.maximum(f0(p),(.075 if cut==1 else cut)-p[:,0])) if cut else f0;Lu,T=b['Lu'],b['Lu']+b['Ll'];g=lambda t,a:((t,0,0),(0,-np.cos(np.radians(a)),np.sin(np.radians(a))));L=[]
    if b['m']>1.05:L=[([g(.075,62),g(.105,30),g(.095,-5)],.8),([g(Lu*.42,-78),g(Lu*.62,-66),g(Lu*.82,-50)],.8),([g(Lu*.35,96),g(Lu*.6,84),g(Lu*.78,66)],.7),([g(Lu-.012,-34),g(Lu+.006,0),g(Lu-.004,30)],.8),([g(Lu+.05,46),g(Lu+.10,30),g(Lu+.16,24)],.7),([g(T-.055,-22),g(T-.02,-18)],.6)]
    else:L=[([g(Lu-.010,-30),g(Lu+.004,0),g(Lu-.004,28)],.7),([g(T-.055,-22),g(T-.02,-18)],.6)]
    return Part(f,(-.09,-.11,-.11),(T+.03,.11,.11),.0065,['ua','fa'],cols,line,L,w=two(0,Lu,.034))
def sleevef(b,to,w0,w1,fold=.0,seed=0):   # cloth round the arm, with an open cuff and drag folds
    Lu=b['Lu'];m=b['m']
    def f(p):
        t=np.clip(p[:,0]/to,0,1);r=np.hypot(p[:,1],p[:,2]);an=np.arctan2(p[:,2],-p[:,1]);R=w0+(w1-w0)*t+.006*m*np.exp(-((p[:,0]-.03)/.06)**2);R=R+fold*(np.sin(p[:,0]*58+2.2*np.sin(an+seed)+seed)*np.exp(-((p[:,0]-Lu)/.075)**2)*1.2+.55*np.sin(p[:,0]*44+3*np.cos(an)+seed)*(t>.0)*np.clip((p[:,0]-to+.13)/.13,0,1));o=r-R
        o=np.maximum(np.maximum(o,p[:,0]-to),-(p[:,0]-.012));return smin(o,elp(p,(.010,0,-.004),(.066,.056*m,.058*m)),.022)
    return f
def sleeve(b,to,w0,w1,cols,line,fold=.004,seed=0):
    f=sleevef(b,to,w0,w1,fold,seed);g=lambda t,a:((t,0,0),(0,-np.cos(np.radians(a)),np.sin(np.radians(a))));Lu=b['Lu'];L=[([g(.050,64),g(.085,38),g(.090,8)],.7)]
    if to>Lu+.05:L+=[([g(Lu-.030,-50),g(Lu-.004,-16),g(Lu-.020,22)],.9),([g(Lu+.028,-40),g(Lu+.012,-6),g(Lu+.030,30)],.8),([g(Lu*.55,70),g(Lu*.75,44)],.7),([g(to-.05,50),g(to-.028,12)],.7)]
    else:L+=[([g(to-.050,-46),g(to-.028,-10)],.7),([g(to-.012,-80),g(to-.012,-40),g(to-.012,0),g(to-.012,40),g(to-.012,80)],.55)]
    return Part(f,(-.09,-.13,-.13),(to+.012,.13,.13),.0070,['ua','fa'],cols,line,L,w=two(0,Lu,.036))
def legpart(b,cols,line,wd=(.080,.060,.056),to=1.,fold=.005,seed=0,cuff=None):   # along +x down the leg; -y front
    Lu,Ll=b['Lt'],b['Ls'];T=(Lu+Ll)*to
    def f(p):
        t=p[:,0];r=np.hypot(p[:,1]*(1.0),p[:,2]);an=np.arctan2(p[:,2],-p[:,1]);R=np.interp(t,[-.05,.06,Lu*.5,Lu,Lu+Ll*.35,T],[wd[0]*.97,wd[0],wd[0]*.90,wd[1],wd[1]*.98,wd[2]]);R=R+fold*(np.sin(t*62+2.0*np.sin(an+seed)+seed)*np.exp(-((t-Lu)/.07)**2)+1.15*np.sin(t*70+1.8*np.sin(an*1+1+seed))*np.clip((t-T+.13)/.13,0,1)+.6*np.sin(t*40+2.4*np.cos(an))*np.exp(-(t/.09)**2));o=r-R;o=np.maximum(o,t-T);return smin(np.maximum(o,-(t-.0)),elp(p,(.0,0,0),(.06,wd[0]*.95,wd[0]*.95)),.02)
    g=lambda t,a:((t,0,0),(0,-np.cos(np.radians(a)),np.sin(np.radians(a))));L=[([g(Lu-.040,-52),g(Lu-.018,-14),g(Lu-.034,30)],.9),([g(Lu+.034,-36),g(Lu+.018,0),g(Lu+.036,34)],.8),([g(.03,40),g(.075,10),g(.085,-20)],.8),([g(T-.090,-40),g(T-.068,0),g(T-.084,34)],.8),([g(T-.045,30),g(T-.032,-8)],.7),([g(.10,86),g(Lu*.6,88),g(Lu,88),g(Lu+Ll*.5,88),g(T-.02,88)],.5)]
    return Part(f,(-.085,-.13,-.13),(T+.012,.13,.13),.0080,['th','sh'],cols,line,L,w=two(0,Lu,.05))
def shoe(k,cols,line,kind='trainer'):   # ankle at 0, toe towards -y, sole at -.085
    def up(p):
        o=U(.03,elp(p,(0,-.105,-.052),(.047,.085,.036)),elp(p,(0,.030,-.040),(.040,.055,.048)),elp(p,(0,-.045,-.030),(.040,.075,.040)),cone(p,(0,.012,-.03),(0,.012,.040 if kind=='boot' else .012),.043,.046));return np.maximum(o,-(p[:,2]+.078))
    def so(p):o=np.minimum(elp(p,(0,-.105,-.07),(.052,.093,.10)),elp(p,(0,.03,-.07),(.046,.064,.10)));o=smin(o,elp(p,(0,-.04,-.07),(.045,.11,.10)),.03);return np.maximum(np.maximum(o,p[:,2]+.060),-(p[:,2]+.086))
    c=lambda x,y,z:((0,y,-.045),(x,0,z));L=[([c(.05*q,-.050-.016*i,.060) for q in(-.55,0,.55)],1.) for i in range(3)]+[([((0,-.10,-.05),(np.sin(a),-.75*np.cos(a),.55)) for a in np.linspace(-1.3,1.3,7)],.8)]
    a=Part(up,(-.07,-.22,-.095),(.07,.11,.09),.0055,['foot'],cols[0],line,L);b=Part(so,(-.07,-.22,-.095),(.07,.11,-.04),.0055,['foot'],cols[1],line*.8)
    for q in(a,b):q.v=q.v*k;q.L=[(l*k,w,z) for l,w,z in q.L]
    return[a,b]
# ------------------------------------------------------------------ trunk: hips at z=0, neck base at z=b['H']
def trunkf(b,grow=0.,hem=None,neck=.0,fold=0.):
    H,sw,m,be,hw=b['H'],b['sw'],b['m'],b['belly'],b['hw']
    def f(p):
        o=U(.055,elp(p,(0,0,H*.74),(sw*.80,.098*m**.4+be*.10,H*.30)),elp(p,(0,-.005-be*.25,H*.36),(hw*1.03+be*.30,.090+be*.62,H*.36)),elp(p,(0,0,-.01),(hw*1.30,.118+be*.35,.150)))
        o=U(.040,o,cone(p,(-sw*.84,.008,H*.875),(sw*.84,.008,H*.875),.050*m**.6,.050*m**.6),cone(p,(-sw*.44,.012,H*.965),(sw*.44,.012,H*.965),.040,.040));
        for s in(-1,1):o=smin(o,elp(p,(s*sw*.40,-.062*m**.4,H*.745),(sw*.40,.040*m,H*.15)),.028)
        if grow:o=o-grow
        if fold:
            an=np.arctan2(p[:,0],-p[:,1]);z=p[:,2];o=o-fold*(np.sin(z*60+2.6*np.abs(p[:,0])*9+1.2)*np.exp(-((z-H*.16)/.085)**2)+.8*np.sin(z*46-np.abs(p[:,0])*34)*np.exp(-((z-H*.62)/.07)**2)*np.clip(np.abs(p[:,0])/sw*1.6-.6,0,1))
        if hem is not None:o=np.maximum(o,-(p[:,2]-hem))
        return np.maximum(np.maximum(o,np.where(p[:,2]>H*.86,-(np.hypot(p[:,0],(p[:,1]+.004)*1.05)-.064-neck-.25*np.maximum(0,p[:,2]-H*.97)),-1.)),p[:,2]-H*1.06) if neck>-.5 else o
    return f
def trunk(b,cols,line,grow=.010,hem=-.10,fold=.005,lines=(),neck=.0,face=None):
    f=trunkf(b,grow,hem,neck,fold);H,sw=b['H'],b['sw'];k=lambda x,z,s=1:((x,0,z),(0,-s,0));L=[([k(-sw*.74,H*.70),k(-sw*.55,H*.655),k(-sw*.30,H*.66)],.8),([k(sw*.74,H*.70),k(sw*.55,H*.655),k(sw*.30,H*.66)],.8),([k(-sw*.62,H*.20),k(-sw*.35,H*.165),k(-sw*.10,H*.185)],.8),([k(sw*.60,H*.27),k(sw*.36,H*.225),k(sw*.12,H*.235)],.8),([k(sw*.55,H*.10),k(sw*.30,H*.08)],.7)];L+=[([k(x,z) for x,z in q],w) for q,w in lines]
    def w(p):
        z=p[:,2]/H;a=np.clip((z-.18)/.42,0,1);a=a*a*(3-2*a);return np.stack([1-a,a],-1).astype(np.float32)
    x=sw+.10+b['belly']*.3;return Part(f,(-x,-.26-b['belly'],hem-.02),(x,.24,H*1.15),.0058,['hips','chest'],cols,line,L,face=face,w=w)
def pelvis(b,cols,line,top=-.052):
    f=trunkf(b,.004 if top<0 else .013,-.13,-1.);return Part(lambda p:np.maximum(f(p),p[:,2]-top),(-.30,-.24-b['belly'],-.16),(.30,.22,.12),.009 if top<0 else .0065,['hips'],cols,line)
def neckp(b,cols,line,r=.054,name_=''):
    H=b['H'];n=b['neck']
    if name_!='inky':   # slim, leaning forward, tucked up behind the jaw so no lump shows beside it
        f=lambda p:U(.034,cone(p,(0,.022,H*.90),(0,.016,H+n+.045),r*1.22,r*.97),cone(p,(-b['sw']*.45,.012,H*.93),(b['sw']*.45,.012,H*.93),.036,.036))
        k=lambda x,z:((0,0,z),(x,-1,0));return Part(f,(-.24,-.12,H*.84),(.24,.13,H+n+.11),.0050,['chest','head'],cols,line,[([k(.42,H+n*.30),k(.26,H+n*.06),k(.12,H*.985)],.7),([k(-.42,H+n*.30),k(-.26,H+n*.06),k(-.12,H*.985)],.7)],w=two(2,H+n*.55,.045))
    f=lambda p:U(.03,cone(p,(0,.012,H*.90),(0,-.006,H+n+.03),r*1.12,r),cone(p,(-b['sw']*.45,.012,H*.93),(b['sw']*.45,.012,H*.93),.040,.040),*[cone(p,(s*.010,-r*.80,H*1.0),(s*.050,-.0,H+n+.02),.012,.012) for s in(-1,1)])
    k=lambda x,z:((0,0,z),(x,-1,0));return Part(f,(-.24,-.12,H*.84),(.24,.12,H+n+.07),.0055,['chest','head'],cols,line,[([k(.55,H+n*.72),k(.28,H+n*.34),k(.12,H*1.0)],.8),([k(-.55,H+n*.72),k(-.28,H+n*.34),k(-.12,H*1.0)],.8)],w=two(2,H+n*.6,.05))
def coatskirt(b,cols,line,L=.52):   # tails of a long coat, open at the front
    hw=b['hw']
    def f(p):
        z=p[:,2];t=np.clip(-z/L,0,1);an=np.arctan2(p[:,0],-p[:,1]);R=np.hypot(p[:,0]/(1.20+.0*t),p[:,1]/(.92));r0=hw*1.16+.022+t*.070+.010*t*np.sin(an*7);o=np.abs(R-r0)-.007;o=np.maximum(o,-(z+L));o=np.maximum(o,z-.05);gap=.02+.14*t;return np.maximum(o,(gap-np.abs(an))*r0)
    def w(p):t=np.clip(-p[:,2]/L,0,1)**1.2;return np.stack([1-t,t],-1).astype(np.float32)
    return Part(f,(-.38,-.32,-L-.01),(.38,.32,.06),.0075,['hips','skirt'],cols,line,[([((0,0,z),(x,-.2,0)) for z in(-.10,-.25,-L+.03)],.8) for x in(-1,1)],w=w)
# ------------------------------------------------------------------ heads. chin about z=0, top about .235, face to -y
def headf(q):
    j,ch,l,ns,fat=q.get('jaw',1.),q.get('chin',1.),q.get('long',1.),q.get('nose',1.),q.get('fat',0.)
    def f(p):
        o=U(.030,elp(p,(0,.018,.160*l),(.0755,.094,.080)),elp(p,(0,-.030,.105*l),(.060+fat*.01,.060,.072)));ja=U(.022,*[cone(p,(s*.052*j,.012,.066*l),(s*.018*ch,-.066,.016),.020+fat*.008,.017+fat*.004) for s in(-1,1)]);o=smin(o,ja,.030);o=smin(o,elp(p,(0,-.074,.017),(.020*ch,.017,.016)),.018)
        for s in(-1,1):o=smin(o,elp(p,(s*.044,-.058,.090*l),(.022,.018,.015)),.020);o=smin(o,cone(p,(s*.012,-.0865,.1325*l),(s*.050,-.066,.1345*l),.0085,.0070),.014)
        for s in(-1,1):e=elp(p,(s*.031,-.098,.1155*l),(.021,.020,.0125));o=-smin(-o,e,.010)
        o=smin(o,cone(p,(0,-.086,.128*l),(0,-.108-.010*ns,.083*l),.0078,.0098*ns),.007);o=smin(o,elp(p,(0,-.109-.011*ns,.0815*l),(.0115*ns,.0115,.0095)),.006);
        for s in(-1,1):o=smin(o,elp(p,(s*.0125*ns,-.099-.004*ns,.0775*l),(.0078,.0115,.0070)),.005)
        o=smin(o,elp(p,(0,-.090,.0545*l),(.024,.011,.0055)),.008);o=smin(o,elp(p,(0,-.087,.0435*l),(.020,.011,.0055)),.008)
        for s in(-1,1):o=smin(o,ear(p,s,l),.005)
        return o
    return f
def ear(p,s,l):e=elp(p,(s*.080,.020,.106*l),(.0085,.020,.032),rz(-18*s)@ry(8*s));return -smin(-e,elp(p,(s*.090,.012,.110*l),(.007,.011,.019)),.005)
def hairs(kind,l=1.):
    top=lambda p,g=.010:elp(p,(0,.022,.163*l),(.0755+g,.094+g,.082+g));front=lambda p,z=.176:np.maximum(top(p),-(p[:,2]+.75*np.maximum(0,p[:,1]*-1-.02)*0-(z*l)*(p[:,1]<-.02)-(.085*l+(-p[:,1])*1.05)*(p[:,1]>=-.02)))
    def cap(p,g,hl=.182,back=.055):   # hair line: high at the front, down behind the ears
        y=p[:,1];z=np.interp(y,[-.10,-.055,-.010,.022,.045,.10],[hl,hl-.004,.150,.118,back+.01,back])*l;return np.maximum(top(p,g),z-p[:,2])
    K=[]
    if kind=='swept':
        for i,x in enumerate(np.linspace(-.060,.060,9)):K.append(([(x*.95,-.078+abs(x)*.35,.196*l),(x*1.10,-.050,.246*l-abs(x)*.42),(x*1.18,.035,.256*l-abs(x)*.55),(x*1.12,.105,.215*l-abs(x)*.2),(x*.95,.128,.140*l)],[.012,.019,.020,.017,.006]))
        for s in(-1,1):K+=[([(s*.070,-.030,.165*l),(s*.086,.010,.170*l),(s*.084,.060,.140*l),(s*.066,.105,.100*l)],[.008,.014,.015,.005]),([(s*.073,-.022,.146*l),(s*.084,.008,.136*l),(s*.078,.052,.100*l),(s*.055,.090,.066*l)],[.006,.010,.012,.004])]
        return lambda p:U(.0045,cap(p,.008),*[loop(p,*k) for k in K])
    if kind=='tufts':
        for s in(-1,1):
            for i in range(5):a=i/4;K.append(([(s*.074,.004+.018*i,.140*l-.010*i),(s*(.094+.006*(i%2)),.014+.022*i,.150*l-.012*i),(s*(.104),.030+.024*i,.128*l-.014*i)],[.010,.015,.005]))
        K+=[([(x,-.030,.238*l),(x*1.3+.006,-.006,.258*l),(x*2.2+.014,.030,.262*l)],[.003,.005,.002]) for x in(-.012,.0,.012)];return lambda p:U(.004,np.maximum(cap(p,.004),p[:,2]-.140*l),*[loop(p,*k) for k in K])
    if kind=='short':
        for i,x in enumerate(np.linspace(-.056,.056,7)):K.append(([(x,-.060,.236*l-abs(x)*.5),(x*1.05+.008,-.088+abs(x)*.3,.222*l-abs(x)*.3),(x+.018,-.094+abs(x)*.35,.196*l)],[.016,.013,.003]))
        return lambda p:U(.005,cap(p,.013),*[loop(p,*k) for k in K])
    if kind=='bob':
        for s in(-1,1):
            for i in range(5):y=-.045+.032*i;K.append(([(s*.030,y*.6+.01,.250*l),(s*.086,y,.200*l),(s*.100,y+.004,.110*l),(s*.088,y-.006,.030*l)],[.012,.020,.022,.006]))
        K+=[([(x,-.03,.252*l),(x*1.2,-.078+abs(x)*.25,.222*l),(x*1.35+.008,-.094+abs(x)*.45,.176*l-abs(x)*.25)],[.012,.018,.004]) for x in np.linspace(-.05,.05,6)];return lambda p:U(.005,cap(p,.010),*[loop(p,*k) for k in K])
    if kind=='afro':
        r=np.random.default_rng(3);C=r.normal(size=(46,3));C/=np.linalg.norm(C,axis=1)[:,None];C=C[(C[:,2]>-.35)&~((C[:,1]<-.35)&(C[:,2]<.35))]*A(.108,.112,.104)+A(0,.030,.185*l);return lambda p:U(.012,cap(p,.02),*[np.linalg.norm(p-c,axis=1)-.030 for c in C])
    if kind=='bun':
        for i,x in enumerate(np.linspace(-.060,.060,8)):K.append(([(x*.95,-.074+abs(x)*.4,.190*l),(x*1.12,-.03,.246*l-abs(x)*.4),(x*.9,.050,.252*l-abs(x)*.4),(x*.3,.100,.232*l)],[.007,.012,.012,.008]))
        return lambda p:U(.004,cap(p,.007),elp(p,(0,.118,.250*l),(.046,.044,.044)),*[loop(p,*k) for k in K])
    if kind=='pony':
        for i,x in enumerate(np.linspace(-.060,.060,8)):K.append(([(x*.95,-.074+abs(x)*.4,.190*l),(x*1.12,-.03,.246*l-abs(x)*.4),(x*.9,.050,.240*l-abs(x)*.4),(x*.2,.110,.200*l)],[.007,.012,.012,.008]))
        K+=[([(x*.3,.108,.200*l),(x,.170,.195*l),(x*1.4,.190,.110*l),(x*.7,.170,.010*l)],[.012,.020,.020,.003]) for x in(-.020,0,.020)];return lambda p:U(.004,cap(p,.007),*[loop(p,*k) for k in K])
    if kind=='crop':return lambda p:cap(p,.006)
    if kind=='beanie':return lambda p:np.maximum(np.minimum(elp(p,(0,.026,.186*l),(.088,.106,.092)),np.maximum(elp(p,(0,.020,.176*l),(.0935,.112,.10)),np.abs(p[:,2]-.176*l+.25*p[:,1])-.020)),(.155*l-.25*p[:,1])-p[:,2])
    if kind=='cap':return lambda p:np.minimum(np.maximum(elp(p,(0,.020,.180*l),(.087,.104,.084)),(.170*l-.12*p[:,1])-p[:,2]),np.maximum(elp(p,(0,-.090,.172*l),(.070,.092,.030)),np.abs(p[:,2]-.186*l-.30*(p[:,1]+.09))-.0045))
def tache(l=1.):
    K=[([(s*.002,-.108,.0675*l),(s*.018,-.105,.0665*l),(s*.034,-.090,.0600*l),(s*.048,-.080,.0660*l)],[.0050,.0072,.0052,.0014]) for s in(-1,1)]+[([(s*.002,-.108,.0640*l),(s*.016,-.104,.0620*l),(s*.030,-.092,.0550*l)],[.0045,.0060,.0020]) for s in(-1,1)];return lambda p:U(.0022,*[loop(p,*k) for k in K])
def beard(q,l=1.):
    h=headf(q);K=[([(x*.6,-.078+abs(x)*.5,.020),(x*.75,-.090+abs(x)*.5,-.016),(x*.6,-.084+abs(x)*.4,-.046+abs(x)*.3)],[.012,.014,.003]) for x in np.linspace(-.052,.052,7)]
    def f(p):
        z=np.interp(np.abs(p[:,0]),[0,.022,.034,.060,.085],[.036,.040,.058,.082,.125])*l;o=np.maximum(np.maximum(h(p)-.010,p[:,2]-z),p[:,1]-.012);return U(.005,o,*[loop(p,*k) for k in K])
    return f

def glasses(l=1.):
    def f(p):
        o=None
        for s in(-1,1):
            q=p-A(s*.032,-.1065,.114*l);d=np.hypot(np.hypot(q[:,0],q[:,2])-.0245,q[:,1])-.0024;o=d if o is None else np.minimum(o,d);o=np.minimum(o,cone(p,(s*.0560,-.1055,.117*l),(s*.0835,.012,.121*l),.0022,.0022))
        return np.minimum(o,cone(p,(-.0085,-.1075,.118*l),(.0085,-.1075,.118*l),.0022,.0022))
    return f
