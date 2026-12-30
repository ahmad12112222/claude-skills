"""Our Japanese urban legends.  Folklore ideas, our own designs.  Hair, claws, ribs and rags are swept tubes and sheets, so edges stay razor sharp."""
from gl3 import *
import actor as _A,folk,cast3,pose3
from actor import *
from folk import *
from cast3 import BASE,SKN,neckband,collar
from props import put
R_=lambda s:np.random.default_rng(s)
# ------------------------------------------------ swept tubes
def smooth(P,k=6):
    L=np.array(P,np.float32);n0=len(L)
    if n0<3:u=np.linspace(0,1,k+1)[:,None];return L[0]+(L[1]-L[0])*u
    u=np.linspace(0,n0-1,(n0-1)*k+1);i=np.minimum(u.astype(int),n0-2);f=(u-i)[:,None];g=lambda j:L[np.clip(j,0,n0-1)];a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
def raw(v,n,F,bones,cols,line=1.,w=None,push=.02,gloss=0.,st=.01,face=None):
    p=Part.__new__(Part);p.v,p.n,p.f=np.asarray(v,np.float32),np.asarray(n,np.float32),np.asarray(F,np.int32);p.bones=bones;p.cols=cols;p.line=line;p.st=st;p.face=face;p.gloss=gloss;p.wf=w;p.w=w(p.v) if w else np.ones((len(p.v),1),np.float32);p.push=push;p.L=[];return p
def tubes(T,bones,cols,line=1.,flat=1.,sg=9,k=6,w=None,push=.02,gloss=0.,out=None):   # T: (points, radii[, flat])
    V=[];N=[];F=[];o=0;a=np.linspace(0,2*np.pi,sg,endpoint=False);ca,sa=np.cos(a),np.sin(a)
    for q in T:
        P=smooth(q[0],k);fl=q[2] if len(q)>2 else flat;m=len(P);r=np.maximum(np.interp(np.linspace(0,1,m),np.linspace(0,1,len(q[1])),q[1]),.0004);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-9
        c=np.array(out if out is not None else (0,.02,0),np.float32);u=P-c;u[:,2]*=.25;u=u-t*(u*t).sum(1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]+1e-9
        for i in range(1,m):   # no flips
            if u[i]@u[i-1]<0:u[i]*=-1
        s=np.cross(t,u);v=P[:,None]+(s[:,None]*ca[None,:,None]+u[:,None]*sa[None,:,None]*fl)*r[:,None,None];n=s[:,None]*ca[None,:,None]*fl+u[:,None]*sa[None,:,None];n/=np.linalg.norm(n,axis=2)[...,None]+1e-9
        i,j=np.meshgrid(np.arange(m-1),np.arange(sg),indexing='ij');i,j=i.ravel(),j.ravel();j2=(j+1)%sg;A_,B_,C_,D_=o+i*sg+j,o+i*sg+j2,o+(i+1)*sg+j2,o+(i+1)*sg+j
        f=np.r_[np.c_[A_,B_,C_],np.c_[A_,C_,D_]];tt=np.cross(v.reshape(-1,3)[f[0][1]-o]-v.reshape(-1,3)[f[0][0]-o],v.reshape(-1,3)[f[0][2]-o]-v.reshape(-1,3)[f[0][0]-o])
        if tt@n.reshape(-1,3)[f[0][0]-o]<0:f=f[:,::-1]
        e0,e1=o+m*sg,o+m*sg+1;V+=[v.reshape(-1,3),P[:1],P[-1:]];N+=[n.reshape(-1,3),-t[:1],t[-1:]];jj=np.arange(sg);j3=(jj+1)%sg;g0=np.c_[np.full(sg,e0),o+j3,o+jj];g1=np.c_[np.full(sg,e1),o+(m-1)*sg+jj,o+(m-1)*sg+j3]
        F+=[f,g0,g1,g0[:,::-1],g1[:,::-1]];o+=m*sg+2
    return raw(np.concatenate(V),np.concatenate(N),np.concatenate(F),bones,cols,line,w,push,gloss,.006)
def cloth(prof,bones,cols,jag=.0,nj=17,fold=.0,nf=9,seed=0,w=None,line=1.,gap=0.,n=108,m=16,tw=0.,cy=0.,th=.006):   # prof: (z, rx, ry) top to hem
    r=R_(seed);pr=np.array(prof,float);t=np.linspace(0,1,m);h=np.interp(np.arange(n)/n*nj%nj,np.arange(nj+1),np.r_[(z:=r.uniform(.0,1.,nj)),z[0]]);h=np.abs(((np.arange(n)/n*nj)%1)-.5)*2*.6+h*.4
    a=np.linspace(0,2*np.pi,n,endpoint=False) if not gap else np.linspace(0,2*np.pi,n);pt=np.linspace(0,1,len(pr));V=[]
    for q in(0,1):
        T=t[:,None]*(1-jag*h[None]*t[:,None]**3);Z=np.interp(T,pt,pr[:,0]);X=np.interp(T,pt,pr[:,1]);Y=np.interp(T,pt,pr[:,2]);f=fold*T**1.3*(np.sin(a*nf+seed+tw*T)+.4*np.sin(a*(nf*2+1)+2*seed));X=X+f-q*th;Y=Y+f-q*th;G=(gap*T**.8 if gap else 0*T);aa=G+(1-G/np.pi)*a[None];V.append(np.stack([X*np.sin(aa),cy-Y*np.cos(aa),Z],-1).reshape(-1,3))
    i,j=np.meshgrid(np.arange(m-1),np.arange(n),indexing='ij');i,j=i.ravel(),j.ravel()
    if gap:ok=j<n-1;i,j=i[ok],j[ok]
    j2=(j+1)%n;A_,B_,C_,D_=i*n+j,i*n+j2,(i+1)*n+j2,(i+1)*n+j;f=np.r_[np.c_[A_,B_,C_],np.c_[A_,C_,D_]];v=V[0];N=np.zeros_like(v);tt=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);[np.add.at(N,f[:,k],tt) for k in range(3)];N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    if (N[:,:2]*(v[:,:2]-[0,cy])).sum()<0:N=-N;f=f[:,::-1]
    g=f[:,::-1]+len(v);e=(m-1)*n+np.arange(n);e2=(m-1)*n+(np.arange(n)+1)%n;rim=np.r_[np.c_[e,e2,e2+len(v)],np.c_[e,e2+len(v),e+len(v)]] if not gap else np.r_[np.c_[e,e2,e2+len(v)][:-1],np.c_[e,e2+len(v),e+len(v)][:-1]]
    return raw(np.r_[v,V[1]],np.r_[N,-N],np.r_[f,g,rim,rim[:,::-1]],bones,cols,line,w,.012)
sk_w=lambda L:(lambda p:(lambda t:np.stack([1-t,t],-1).astype(np.float32))(np.clip(-p[:,2]/L,0,1)**1.2))
# ------------------------------------------------ hair
HB=('1E1A34','0A0814');HS=('4A4AA0','262658')
def ghosthair(l=1.,z1=-.55,front=5,seed=0,wide=1.,n=30,cols=HB,sh=HS,bones=('head',),part=0.,veil=0.,r=.0135,w=None):   # hangs in separate heavy strands; a few cross the face
    g=R_(seed);S=lambda az,el,k=1.:skull(l,az,el,k);T=[];Q=[]
    for i in range(n):
        a=62+i*(236/(n-1));a=a if a<180 else a-360;lo=z1*g.uniform(.72,1.);x,y=np.sin(np.radians(a)),-np.cos(np.radians(a));y0=.02;f=1 if abs(a)>95 else .86;j=g.uniform(-.008,.008)
        P=[S(a*.35+part*30,82,1.04),S(a*.92,46,1.13),S(a,8,1.19),(x*.116*wide*f+j,y0+y*.120+.004,.02*l),(x*.128*wide*f+j*2,y0+y*.125+.004,.35*lo),(x*(.128+g.uniform(-.014,.016))*wide+j*3,y0+y*.118,lo)]
        (Q if i%4==1 else T).append((P,[.010,r*1.25,r*1.35,r*1.25,r,.0006],.62))
    for i in range(front):   # the ones that hang over the face
        u=(i+.5)/front*2-1;a=u*(54 if not veil else 60)+g.uniform(-4,4);lo=g.uniform(-.10,.035) if not veil else z1*g.uniform(.3,.5);x=np.sin(np.radians(a))
        P=[S(part*20+a*.3,80,1.04),S(a*.9,44,1.12),S(a,14,1.20),(x*.098,-.112*np.cos(np.radians(a))**.6-.006,.085*l),(x*.092+g.uniform(-.01,.01),-.118*np.cos(np.radians(a))**.5,(.085*l+lo)/2),(x*.088,-.112,lo)]
        (Q if i%3==1 else T).append((P,[.008,.0125,.0118,.0092,.0075,.0004],.55))
    cp=Part(lambda p:cap(p,.006,l,.192),(-.10,-.10,.02),(.10,.14,.30*l),.0050,['head'],cols,.8)
    return [cp,tubes(T,list(bones),cols,.75,w=w),tubes(Q,list(bones),sh,.75,w=w)]
# ------------------------------------------------ the painted horror
def ghosttex(q,f):
    l=q.get('long',1.);g=q['ghost'];S,c=canvas(1100,1430,-.10,-.02,.24);R=R_(g.get('seed',1));sd=q['sk'][1];lo=g.get('ln','1C1230');L=lambda P,w,a=1.,cl=lo:c.drawPath(taper(resamp(P,24),[w*.2,w,w*.8,w*.1]),fillp(cl,a));Y=lambda z:-z*l
    for s in((-1,1) if g.get('hollow',1) else ()):   # hollow cheeks, sunken temples
        c.drawPath(spline([(s*.074,Y(.092)),(s*.050,Y(.080)),(s*.038,Y(.052)),(s*.046,Y(.030)),(s*.072,Y(.040))],True,.8),fillp(sd,.75));c.drawPath(spline([(s*.080,Y(.170)),(s*.058,Y(.150)),(s*.066,Y(.122)),(s*.084,Y(.118))],True,.8),fillp(sd,.6))
    for i in range(g.get('cracks',5)):   # dry cracks
        x,z,a=[(-.050,.165,1.9),(.030,.185,2.5),(.056,.070,-.8),(-.030,.030,.9),(.012,.012,2.9),(-.060,.085,.3),(.045,.150,1.1)][i%7];P=[(x,Y(z))]
        for j in range(5):a+=R.uniform(-.8,.8);P.append((P[-1][0]+.0085*math.cos(a),P[-1][1]+.0085*math.sin(a)))
        L(P,.0016,.75);L([P[2],(P[2][0]+.009*math.cos(a+1.4),P[2][1]+.009*math.sin(a+1.4))],.0011,.6)
    ey=g.get('eye','dot');es=g.get('es',1.);gap=.0345*q.get('gap',1.);z0=.1045;glow=g.get('glow','FFFFFF')
    if ey!='none':
        for s in(-1,1):
            cx,cy=s*gap,Y(z0);B=[];n=16
            for i in range(n):a=i/n*6.283;r=1+R.uniform(-.10,.13);B.append((cx+math.cos(a)*.0265*es*r,cy+math.sin(a)*.0215*es*r*(1.12 if math.sin(a)>0 else .95)-s*math.cos(a)*.0035*g.get('tilt',1.)))
            c.drawPath(spline([(cx+(x-cx)*1.24,cy+(y-cy)*1.24) for x,y in B],True,.9),fillp(g.get('smudge','3A2A58'),.55));c.drawPath(spline(B,True,.9),fillp('0A0612'))
            for i in range(g.get('drip',5)):   # black runs down the cheeks
                x=cx+(-.014+.0075*i+R.uniform(-.002,.002))*es;y=cy+.015*es;h=R.uniform(.012,.052);c.drawPath(taper(resamp([(x,y),(x+R.uniform(-.0015,.0015),y+h*.5),(x+R.uniform(-.002,.002),y+h)],14),[.0042,.0026,.0030,.0004]),fillp('0A0612',.95))
            px,py=cx+.004*f['ex'],cy+.003*f['ey']
            if ey=='dot':
                for r,a in((.0125,.16),(.0088,.30)):c.drawPath(ell(px,py,r*es,r*es),fillp(glow,a))
                c.drawPath(ell(px,py,.0050*es,.0050*es),fillp(glow))
            elif ey=='stare':   # wide white eye, pin-prick pupil
                w=.0190*es;h=.0128*es*(1-.4*f['sq']);c.drawPath(spline([(cx-w,cy+.002*s*0),(cx-w*.5,cy-h),(cx+w*.4,cy-h),(cx+w,cy),(cx+w*.4,cy+h*.9),(cx-w*.5,cy+h*.9)],True,.9),fillp('FFFDF4'));[c.drawPath(taper(resamp([(cx+a*w*.95,cy+b*h*.6),(cx+a*w*.45,cy+b*h*.3)],8),[.0012,.0002]),fillp('D8203A')) for a,b in((-1,-.4),(-1,.6),(1,.5),(1,-.5),(.4,1.3),(-.4,1.3))];c.drawPath(ell(px,py,.0046*es,.0046*es),fillp(g.get('iris','0A0612')));c.drawPath(ell(px,py,.0024*es,.0024*es),fillp('0A0612'))
            elif ey=='slitp':
                w=.0195*es;h=.0120*es;c.drawPath(spline([(cx-w,cy+s*.004),(cx,cy-h),(cx+w,cy-s*.004),(cx,cy+h)],True,.8),fillp(glow));c.drawPath(ell(px,py,.0022,h*.92),fillp('0A0612'))
            if g.get('brow',1):L([(s*.010,cy-.0200*es),(s*.028,cy-.0285*es),(s*.056,cy-.0370*es)],.0042);L([(s*.0060,cy-.012),(s*.0045,cy-.030)],.0018);L([(s*.0115,cy-.034),(s*.0085,cy-.046)],.0012,.7)
    for x,z,r in g.get('extra',()):   # more eyes
        c.drawPath(ell(x,Y(z),r*1.35,r*1.2),fillp('0A0612'));c.drawPath(ell(x,Y(z),r*.92,r*.82),fillp(glow));c.drawPath(ell(x,Y(z),r*.30,r*.42),fillp('0A0612'))
    if g.get('nose',1):
        for s in(-1,1):c.drawPath(ell(s*.0056,Y(.0640),.0036,.0019,s*24),fillp(lo));L([(s*.0135,Y(.076)),(s*.0150,Y(.068)),(s*.0100,Y(.063))],.0016,.8)
    m=g.get('mouth','slit');mo=f['mo']*.5+g.get('open',.45)
    if m in('slit','grin'):
        w=g.get('mw',.062);h=.030*mo+.004;up=g.get('up',.030);my=Y(g.get('mz',.030));n=g.get('teeth',15);x=np.linspace(-1,1,33);curve=lambda x:my-up*np.abs(x)**1.9;tp=np.stack([x*w,curve(x)-.35*h*(1-x**2)**.8],1);bt=np.stack([x*w,curve(x)+.85*h*(1-x**2)**.7+.0006],1);rg=[(a+R.uniform(-.0008,.0008),b+R.uniform(-.0022,.0010)) for a,b in tp]+[(a+R.uniform(-.0008,.0008),b+R.uniform(-.0010,.0022)) for a,b in bt[::-1]];M=poly(rg)
        c.drawPath(M,strk(g.get('gum','A0182E'),.0085));c.drawPath(M,strk('3A0818',.0030));c.drawPath(M,fillp('12040E'))
        c.save();c.clipPath(M,skia.ClipOp.kIntersect,True);c.drawPath(ell(0,my+h*.9,w*.42,h*.42),fillp('8A1C38'))
        for k,E_ in((0,tp),(1,bt)):
            for i in range(n):
                u=(i+.5*(1+k*.9))/n*2-1
                if abs(u)>.97:continue
                X=u*w;yb=np.interp(u,x,E_[:,1]);tw=w/n*1.05;ln=h*R.uniform(.55,.98)*(1-.45*abs(u))*(1 if k==0 else -.8);P=poly([(X-tw,yb-(.003 if k==0 else -.003)),(X+tw,yb-(.003 if k==0 else -.003)),(X+tw*R.uniform(-.3,.3),yb+ln)]);c.drawPath(P,fillp('F4EEDC'));c.drawPath(P,strk('4A2A3A',.0011));c.drawPath(poly([(X+tw*.2,yb-.003),(X+tw,yb-.003),(X+tw*.05,yb+ln*.9)]),fillp('B4A69C',.8))
        c.restore();c.drawPath(M,strk('12040E',.0017))
        for s in(-1,1):   # where the skin gave way
            ex,ez=s*w,curve(1.);L([(ex-s*.004,ez+.002),(ex+s*.006,ez-.005),(ex+s*.010,ez-.015)],.0024,.95,'5A1026')
            for i in range(g.get('stitch',0)):u=.55+.12*i;X=s*u*w;yy=curve(u);L([(X-.002,yy-.009),(X+.002,yy+.010)],.0018,1.,'12040E')
    elif m=='hole':   # a long silent scream
        h=.034+.02*f['mo'];my=Y(.040);P=[(0+math.cos(a)*.0165*(1+R.uniform(-.08,.08)),my+h*.35+math.sin(a)*h*(1+R.uniform(-.05,.05))) for a in np.linspace(0,6.283,18,endpoint=False)];M=spline(P,True,.9);c.drawPath(M,strk(g.get('gum','6A2038'),.0060));c.drawPath(M,fillp('0A0612'));[c.drawPath(poly([(X-.0026,my-h*.52),(X+.0026,my-h*.52),(X,my-h*.52+.013)]),fillp('F4EEDC')) for X in(-.009,-.0035,.0035,.009)]
    elif m=='tiny':
        my=Y(.036);c.drawPath(spline([(-.010,my-.001),(-.004,my-.005),(0,my-.003),(.004,my-.005),(.010,my-.001),(0,my+.007)],True,.8),fillp(g.get('gum','C81E3A')));L([(-.011,my-.001),(0,my+.0008),(.011,my-.001)],.0018)
    elif m=='stitched':
        my=Y(.034);L([(-.034,my-.004),(0,my+.003),(.034,my-.004)],.0034);[L([(x,my-.009),(x+.002,my+.010)],.0022) for x in np.linspace(-.028,.028,7)]
    if g.get('mark'):g['mark'](c,L,Y)
    return grab(S),(-.10,-.02,.24,.02)
_ft=folk.facetex
def _face(q,f):return ghosttex(q,f) if q.get('ghost') else (np.zeros((8,8,4),np.uint8),(-.10,-.02,.24,.02)) if q.get('blank') else _ft(q,f)
_A.humantex=_face
# ------------------------------------------------ chests
_cp=_A.chestpaint;CP={}
def _chest(kind,H,q):
    if kind not in CP:return _cp(kind,H,q)
    x0,z0,z1=-.30,-.14,H+.10;S,c=canvas(1000,int(1000*(z1-z0)/.6),x0,z0,z1);n=-(H*.955);k=lambda P,w=.0036,cl=INK:c.drawPath(taper(resamp(P,20),[w*.5,w,w,w*.3]),fillp(cl));CP[kind](c,n,H,k);return grab(S),(x0,z0,z1,.02)
_A.chestpaint=_chest
def stains(c,H,seed,cl,n=7,a=.8):
    r=R_(seed)
    for i in range(n):
        x,z,s=r.uniform(-.20,.20),r.uniform(-.02,H*.9),r.uniform(.012,.040);c.drawPath(spline([(x+math.cos(t)*s*r.uniform(.5,1.2),-z+math.sin(t)*s*r.uniform(.5,1.4)) for t in np.linspace(0,6.283,11,endpoint=False)],True,.9),fillp(cl,a))
# ------------------------------------------------ bony hands: long fingers, black nails
_FG=dict(claw=((8,34,38),(4,40,40),(6,42,40),(12,42,36)),open=((0,8,10),(0,6,8),(2,8,10),(6,10,12)),relax=((14,30,26),(20,34,28),(24,38,28),(28,42,30)),grip=((58,66,40),(62,68,40),(64,70,42),(66,72,44)),point=((0,6,6),(78,90,50),(80,92,50),(82,92,50)))
_GH={}
def ghosthand(kind,k,cols,L=1.45,nail=('2A2038','0E0A18')):
    key=(kind,k,cols,L)
    if key not in _GH:
        kd=kind if kind in _FG else dict(fist='grip',flat='open').get(kind,'relax');T=[];NL=[]
        for i,(z,ln) in enumerate(((.026,.074),(.008,.082),(-.011,.076),(-.028,.062))):
            a=0.;p=A(.076,0,z);P=[A(.030,0,z*.75),p];sp=[9,2,-6,-14][i]*(1 if kd in('open','claw') else .3)
            for bnd,f in zip(_FG[kd][i],(.44,.33,.27)):a+=bnd;d=A(np.cos(np.radians(a))*np.cos(np.radians(sp)),-np.sin(np.radians(a)),np.sin(np.radians(sp)));p=p+d*ln*L*f;P.append(p)
            T.append((P,[.0105,.0112,.0080,.0088,.0066,.0072,.0050]));NL.append(([p-d*.010,p+d*.012,p+d*.034+A(0,-.005,0)],[.0062,.0056,.0003],.55))
        th=[A(.012,-.006,.020),A(.036,-.016,.050),A(.066,-.030,.066 if kd!='grip' else .040),A(.092,-.050,.066 if kd!='grip' else .018)];T.append((th,[.0130,.0100,.0092,.0060]));d=th[-1]-th[-2];d/=np.linalg.norm(d);NL.append(([th[-1]-d*.008,th[-1]+d*.014,th[-1]+d*.032],[.0066,.0056,.0003],.55))
        pm=Part(lambda p:U(.010,bx(p,(.045,.0,.0),(.040,.0115,.036),.0110),cone(p,(-.045,0,0),(.02,0,0),.0165,.0175),elp(p,(.028,-.006,.020),(.026,.013,.017))),(-.07,-.04,-.05),(.10,.03,.06),.0040,['hand'],cols,.8)
        a,b=tubes(T,['hand'],cols,.8,k=5),tubes(NL,['hand'],nail,.6,k=5);m=raw(np.r_[pm.v,a.v],np.r_[pm.n,a.n],np.r_[pm.f,a.f+len(pm.v)],['hand'],cols,.8);
        for q in(m,b):q.v=q.v*k
        _GH[key]=(m,b)
    return _GH[key]
_hand=Body.hand
def hand_(s,kind):return ghosthand(kind,s.b['hk'],s.b['hs'],s.b['gh'])[0] if s.b.get('gh') else _hand(s,kind)
Body.hand=hand_
_pose=Body.pose
def pose_(s,p,g=('relax','relax'),face=None,scale=1.,extra=None,sway=(0.,0.)):
    out=_pose(s,p,g,face,scale,extra,sway)
    if s.b.get('gh'):
        for n,(h,F) in s.at['hands'].items():
            nl=ghosthand(g[0] if n=='l' else g[1],s.b['hk'],s.b['hs'],s.b['gh'])[1];M=F@np.diag([1,1,1. if n=='r' else -1]).astype(np.float32);q=put(nl,M,h,scale)
            q['mir']=n=='l';out.append(q)
    if s.b.get('kim'):out+=kimono(s,scale)
    if s.b.get('post'):out+=s.b['post'](s,scale,p,g)
    if s.b.get('hide'):out=[q for q in out if q['part'] not in s.b['hide']]
    return out
Body.pose=pose_
# ------------------------------------------------ who they are
PALE=('E4E2F2','8E8ABC');GREY=('B8BCD6','666A9C');ASH=('CFC8DC','7A6E9E')
def person(name,sk,b,cloth_,tr=('2A2A46','12122A'),q=None,hair_=None,arm_=None,leg_=None,ft=None,nr=.034,tg=.012,extra=(),line=1.,nb=None,hem=-.085,arms='long',bare=False):
    b=dict(BASE,**b);b['q']=dict(D(long=1.08,jaw=.86,chin=.80,nose=.85,look=name),**(q or {}));P=[neckp(b,sk,.9,nr),pelvis(b,tr,.9),trunk(b,cloth_,1.,tg,hem,.006,face=name if name in CP else None)]
    if nb:P.append(neckband(b,nb,.013,.066))
    w=b['m']**.6;ar=arm_ or (lambda s:[sleeve(b,b['Lu']+b['Ll']-.03,.056*w,.050*w,cloth_,1.,.006,s)]);lg=leg_ or (lambda s:[legpart(b,tr,1.,(.082*w,.056*w,.050*w),.98,.005,s)])
    l=b['q']['long'];q_=b['q'];q_.update(sk=sk,hr=HB);b['tq']=q_
    if q_.get('blank'):hd=[Part(lambda p:U(.05,elp(p,(0,.012,.150*l),(.080,.100,.092)),elp(p,(0,-.018,.062*l),(.060,.072,.070))),(-.12,-.145,-.045),(.12,.13,.26*l),.0042,['head'],sk,1.,face='human')]
    else:hd=[Part(headf(q_),(-.12,-.145,-.045),(.12,.13,.26*l),.0042,['head'],sk,1.,face='human')]
    hd[0].push=.045;hd+=hair_ or []
    b.update(sk=sk,body=P+list(extra),arm=[ar(0),ar(2)],leg=[lg(0),lg(1.5)],foot=ft if ft is not None else shoe(1.0,[('2A2440','100C1E'),('1A1630','0A0816')],.9),head=hd,hs=sk,name=name,line=line);return b
def bare_leg(b_,sk):
    def f(s):p=legpart(b_,sk,.9,(.060,.036,.026),1.0,.0,s);p.L=[];return [p]
    return f
def rags(b,z,cols,seed,bones=['ua','fa']):pass
def cuff(x0,x1,r0,r1,cols,seed,jag=.6,Lu=.28):   # torn sleeve end, along the arm
    c=cloth([(0,r0,r0),(-(x1-x0),r1,r1)],['ua','fa'],cols,jag,7,.004,5,seed,m=10,n=56);v=c.v.copy();n=c.n.copy();c.v=np.stack([x0-v[:,2],v[:,1],v[:,0]],1);c.n=np.stack([-n[:,2],n[:,1],n[:,0]],1);c.f=c.f[:,::-1] if np.linalg.det(np.array([[0,0,-1],[0,1,0],[1,0,0]]))<0 else c.f;c.w=two(0,Lu,.036)(c.v);return c
LEG={}
def legend(f):LEG[f.__name__]=f;return f
def _bld(name,**o):return LEG[name](**o) if name in LEG else _b0(name,**o)
_b0=_A.build;_A.build=_bld
RED=('D8223A','7A1030')
@legend
def slit():   # she asks if she's pretty.  Mask hanging off one ear, garden shears as tall as she is
    co=('5A3A8C','2A1A52')
    def cp(c,n,H,k):
        c.drawPath(poly([(-.055,n-.10),(.055,n-.10),(0,-H*.42)]),fillp('EDE6F6'));k([(-.060,n-.08),(-.03,-H*.62),(0,-H*.40),(.004,.12)],.0052);k([(.060,n-.08),(.03,-H*.62),(0,-H*.40)],.0052)
        for s in(-1,1):p=poly([(s*.050,n-.06),(s*.125,n+.055),(s*.085,n+.075),(s*.095,n+.115),(s*.004,-H*.42)]);c.drawPath(p,fillp('3E2668'));c.drawPath(p,strk(INK,.0042))
        [(c.drawPath(ell(.040,-H*z,.0105,.0105),fillp('F2C14E')),c.drawPath(ell(.040,-H*z,.0105,.0105),strk(INK,.003))) for z in(.34,.18,.02)];stains(c,H,3,'2A1A52',6,.9)
    CP['slit']=cp;b0=D(m=.80,H=.52,sw=.180,hw=.122,neck=.082,Lu=.335,Ll=.325,Lt=.50,Ls=.50,hk=1.06);bb=dict(BASE,**b0)
    ck=cloth([(.06,.158,.118),(-.20,.185,.150),(-.72,.265,.235)],['hips','skirt'],co,.24,15,.014,8,4,sk_w(.72),gap=.34)
    blt=cloth([(.085,.146,.116),(.035,.148,.118)],['hips'],RED,0,5,m=4)
    mask=raw(*(lambda p:(p.v,p.n,p.f))(Part(lambda p:np.maximum(np.abs(elp(p,(0,-.030,.035),(.062,.074,.050)))-.0022,p[:,1]+.055),(-.08,-.12,-.03),(.08,0,.10),.0035,['head'],PALE,.9)),['head'],('F4F6FF','A6B0DC'),.9);R=ry(62)@rz(-30);mask.v=(mask.v@R.T+A(.070,-.020,.010)).astype(np.float32);mask.n=(mask.n@R.T).astype(np.float32)
    cord=tubes([([(.086,-.01,.115),(.100,-.03,.08),(.104,-.045,.045)],[.0022,.0022])],['head'],('F4F6FF','A6B0DC'),.4)
    b=person('slit',PALE,b0,co,q=D(ghost=D(eye='stare',iris='D8203A',open=.62,mw=.066,up=.040,stitch=2,seed=5,drip=4),long=1.10),hair_=ghosthair(1.10,-.62,4,11,part=.5)+[mask,cord],leg_=bare_leg(bb,PALE),ft=shoe(.98,[RED,('4A0C22','2A0614')],.9),extra=[ck,blt],nr=.031);b['gh']=1.55
    st=('DCE4FA','7A86BC')
    def blade(s):return raw(*_flat([(0,-.022),(.10,-.034),(.60,-.028),(.98,.004),(.10,.016),(0,.018)],.009),['x'],st,.9)
    B=blade(1);hd=tubes([([(0,0,0),(-.10,0,.02),(-.20,0,.055)],[.014,.013,.013]),([(-.20,0,.055),(-.27,0,.11),(-.36,0,.105),(-.385,0,.04),(-.33,0,-.005),(-.24,0,.005),(-.20,0,.055)],[.014]*7)],['x'],RED,.9,out=(0,5,0));sc=Part(lambda p:np.maximum(np.linalg.norm(p,axis=1)-.022,np.abs(p[:,1])-.018),(-.03,-.03,-.03),(.03,.03,.03),.004,['x'],('F2C14E','A8702A'),.6)
    def post(s,k,p,g):
        if p.get('noprop'):return []
        h,F=s.at['hands']['r'];h2=s.at['hands']['l'][0];M=F@A(.075,-.03,0)*k+h;ax=np.array(p.get('sd',(.10,-.35,.95)),float);ax=s.R0_@(ax/np.linalg.norm(ax));sd=np.cross(ax,s.R0_@A(0,1,0));sd/=np.linalg.norm(sd);yy=np.cross(sd,ax);o=[];ang=math.radians(p.get('cut',15))
        pv=M+ax*.33*k
        for q in(1,-1):
            a=ax*math.cos(ang)+sd*math.sin(ang)*q;z=np.cross(a,yy);R=np.stack([a,yy,z],1)@np.diag([1,1,q]).astype(float);o+=[_mp(put(B,R,pv+yy*.006*q*k,k),q),_mp(put(hd,R,pv,k),q)]
        return o+[put(sc,np.stack([ax,yy,np.cross(ax,yy)],1),pv,k)]
    b['post']=post;return b
def _mp(q,s):
    if s<0:q['mir']=True
    return q
def _flat(P,th):   # a flat blade: outline in x,z with thickness in y
    P=np.array(P,np.float32);n=len(P);c=P.mean(0);v=[];nn=[];f=[]
    for s in(-1,1):o=len(v);v+=[(x,s*th*.25,z) for x,z in P]+[(c[0],s*th,c[1])];nn+=[(0,s,0)]*(n+1);f+=[(o+n,o+i,o+(i+1)%n) if s>0 else (o+n,o+(i+1)%n,o+i) for i in range(n)]
    f+=[(i,(i+1)%n,n+1+(i+1)%n) for i in range(n)]+[(i,n+1+(i+1)%n,n+1+i) for i in range(n)]
    f=np.array(f);return np.array(v,np.float32),np.array(nn,np.float32),np.r_[f,f[-2*n:,::-1]]
@legend
def crawler():   # cut off below the ribs and still faster than a motorbike.  Railway jacket, spine trailing
    co=('E8822E','8A3A2A')
    def cp(c,n,H,k):
        c.drawRect(skia.Rect.MakeLTRB(-.3,-H*.60,.3,-H*.46),fillp('E8FF9A'));c.drawRect(skia.Rect.MakeLTRB(-.3,-H*.56,.3,-H*.50),fillp('C8D0E8'));[c.drawRect(skia.Rect.MakeLTRB(s*.10-.022,-H*1.2,s*.10+.022,-H*.60),fillp('E8FF9A')) for s in(-1,1)];k([(0,n-.05),(.004,-H*.5),(0,.12)],.006);stains(c,H,8,'4A1A2A',10,.85)
    CP['crawler']=cp;b0=D(m=.92,H=.50,sw=.205,hw=.120,neck=.070,Lu=.36,Ll=.36,Lt=.30,Ls=.30,hk=1.14)
    bn=('EFE8DC','9A8CA8');sp=[([(0,.02,.05),(0,.03,-.10),(.02,.05,-.24),(-.02,.08,-.38),(.03,.12,-.50)],[.020,.020,.017,.012,.004])]+[([(-.034+.0*i,.03+.012*i,-.03-.052*i),(0,.015+.012*i,-.03-.052*i),(.034,.03+.012*i,-.03-.052*i)],[.004,.013-.0009*i,.004]) for i in range(8)]
    rg=cloth([(.06,.152,.118),(-.12,.165,.130),(-.36,.12,.10)],['hips','skirt'],co,.75,11,.014,6,9,sk_w(.36));ih=cloth([(.05,.13,.10),(-.10,.12,.09),(-.30,.05,.05)],['hips','skirt'],('8A1C38','3E0A20'),.8,9,.014,7,3,sk_w(.3))
    b=person('crawler',GREY,b0,co,q=D(ghost=D(eye='dot',glow='FFF6B0',open=.85,mw=.064,up=.032,seed=9,drip=6,cracks=7),long=1.06),hair_=ghosthair(1.06,-.34,5,23,wide=1.1,n=26),extra=[tubes(sp,['hips','skirt'],bn,.9,w=sk_w(.5)),rg,ih],nb=('E8FF9A','8AA850'),arm_=lambda s:[armpart(dict(BASE,**b0),GREY,.9,.2),sleeve(dict(BASE,**b0),.40,.062,.062,co,1.,.006,s),cuff(.38,.52,.060,.066,co,s+3,.7,.36)],leg_=lambda s:[],ft=[]);b['gh']=1.7;return b
@legend
def toilet():   # knock three times.  A little girl who never went home
    co=('D8223A','7A1030')
    def cp(c,n,H,k):
        c.drawPaint(fillp('F6F4FF'));p=poly([(-.30,.16),(-.30,-H*.30),(-.085,-H*.40),(-.070,-H*.74),(.070,-H*.74),(.085,-H*.40),(.30,-H*.30),(.30,.16)]);c.drawPath(p,fillp('D8223A'));c.drawPath(p,strk(INK,.0042))
        for s in(-1,1):t=poly([(s*.045,-H*.72),(s*.074,-H*.72),(s*.100,n-.06),(s*.070,n-.06)]);c.drawPath(t,fillp('D8223A'));c.drawPath(t,strk(INK,.0036));c.drawPath(ell(s*.058,-H*.69,.009,.009),fillp('F2C14E'))
        stains(c,H,5,'7A1030',5,.8)
    CP['toilet']=cp;b0=D(m=.72,H=.36,sw=.130,hw=.100,neck=.048,Lu=.215,Ll=.205,Lt=.30,Ls=.29,hk=.84,fk=.86,hdk=1.18);bb=dict(BASE,**b0);l=.92
    def bob(p):e=elp(p,(0,.018,.150*l),(.108,.124,.112));o=np.maximum(np.minimum(e,np.maximum(np.maximum(np.hypot(p[:,0],(p[:,1]-.020)/1.14)-.110,p[:,2]-.150*l),-.012*l-p[:,2])),-np.maximum(np.maximum(np.abs(p[:,0])-.072,p[:,1]+.010),p[:,2]-.168*l));return o
    g=R_(4);F=[([(x*.8,-.070,.245*l),(x,-.108,.195*l),(x*1.02,-.116,(.128+g.uniform(-.010,.012))*l)],[.010,.0145,.0012],.5) for x in np.linspace(-.066,.066,8)]+[([(s*.094,-.03+.05*i,.10),(s*.106,-.03+.05*i,.03),(s*.100,-.03+.05*i,-.065+g.uniform(0,.03))],[.014,.018,.001],.6) for s in(-1,1) for i in range(3)]
    sk_=cloth([(.03,.112,.092),(-.10,.165,.145),(-.27,.225,.205)],['hips','skirt'],co,.10,18,.010,14,2,sk_w(.30))
    b=person('toilet',PALE,b0,('F6F4FF','9A96CC'),q=D(ghost=D(eye='dot',glow='FF4A5E',es=1.12,open=.30,mw=.050,up=.034,mz=.026,teeth=11,seed=3,drip=3,cracks=3,brow=0),long=l,jaw=.92,chin=.78,nose=.6,cheek=1),hair_=[Part(bob,(-.13,-.13,-.03),(.13,.17,.29),.0048,['head'],HB,1.),tubes(F,['head'],HB,.7)],arm_=lambda s:[armpart(bb,PALE,.9,.10),sleeve(bb,.12,.052,.062,('F6F4FF','9A96CC'),1.,.004,s)],leg_=bare_leg(bb,PALE),ft=shoe(.86,[('2A2440','100C1E'),('1A1630','0A0816')],.9),extra=[sk_],nr=.026,nb=('D8223A','7A1030'));b['gh']=1.15;return b
@legend
def longneck():   # by day a tea-shop lady.  By night her head goes looking for you
    co=('1E8A86','0E4058');ob=('F2B23E','A85A2A')
    def cp(c,n,H,k):
        for x,z,r in((-.17,.55,.045),(.19,.30,.052),(-.20,.10,.050),(.10,.72,.036),(.02,.16,.03)):   # big chrysanthemums
            for i in range(10):a=i*.628;c.drawPath(ell(x+math.cos(a)*r*.6,-H*z+math.sin(a)*r*.6,r*.42,r*.19,math.degrees(a)),fillp('FF8AA8'))
            c.drawPath(ell(x,-H*z,r*.28,r*.28),fillp('F2C14E'))
        for s,cl in((-1,'F6F4FF'),(1,'F6F4FF')):p=poly([(s*.030,n-.09),(s*.075,n-.05),(-s*.040,-H*.30),(-s*.075,-H*.34)]);c.drawPath(p,fillp(cl));c.drawPath(p,strk(INK,.004))
    CP['longneck']=cp;b0=D(m=.82,H=.50,sw=.172,hw=.128,neck=.070,Lu=.30,Ll=.28,Lt=.42,Ls=.42,hk=1.0);bb=dict(BASE,**b0)
    ks=cloth([(.06,.150,.122),(-.30,.175,.150),(-.86,.205,.190)],['hips','skirt'],co,.05,12,.007,5,3,sk_w(.86));obi=cloth([(.255,.142,.118),(.16,.150,.128),(.045,.152,.128)],['hips'],ob,0,5,m=8);oc=cloth([(.170,.156,.134),(.140,.157,.135)],['hips'],RED,0,5,m=4)
    sl=lambda s:[armpart(bb,PALE,.9,.2),sleeve(bb,.40,.060,.062,co,1.,.006,s)]
    l=1.05;g=R_(2);S=lambda a,e,k=1.:skull(l,a,e,k);H_=[Part(lambda p:U(.018,cap(p,.008,l,.196),elp(p,(0,.045,.285*l),(.060,.058,.046)),elp(p,(-.078,.03,.155*l),(.034,.060,.052)),elp(p,(.078,.03,.155*l),(.034,.060,.052))),(-.14,-.12,.02),(.14,.17,.36),.0050,['head'],HB,1.),tubes([([S(a,40,1.10),S(a*1.2,10,1.20),(s*.098,-.05,.02),(s*.090+g.uniform(-.02,.02),-.055,-.12-.06*i)],[.004,.007,.006,.0004],.6) for s in(-1,1) for i,a in enumerate((s*50,s*62,s*74))],['head'],HB,.6),tubes([([(-.15,.05,.31),(.15,.03,.285)],[.0046,.0040])],['head'],('F2C14E','A8702A'),.6),Part(lambda p:np.minimum(np.linalg.norm(p-A(.150,.03,.285),axis=1)-.018,np.linalg.norm(p-A(-.150,.05,.31),axis=1)-.014),(-.18,0,.25),(.18,.08,.33),.004,['head'],RED,.7)]
    b=person('longneck',PALE,b0,co,q=D(ghost=D(eye='slitp',glow='FFD84A',open=.38,mw=.058,up=.030,seed=12,drip=3,cracks=2,brow=0,mark=lambda c,L,Y:[c.drawPath(ell(s*.030,Y(.158),.0085,.0055),fillp('1C1230',.85)) for s in(-1,1)]),long=l),hair_=H_,arm_=sl,leg_=lambda s:[],ft=[],extra=[ks,obi,oc],nr=.030);b['gh']=1.35;b['kim']=(co,.20,.34);return b
_KM={}
def kimono(s,k):   # wide sleeves that hang straight down from the forearm, whatever the arm does
    co,ln,dr=s.b['kim'];o=[]
    if (co,ln,dr) not in _KM:_KM[co,ln,dr]=Part(lambda q:bx(q,(-ln/2+.01,0,-dr/2+.035),(ln/2+.02,.034,dr/2+.035),.030)-.006*np.sin(q[:,0]*46+q[:,2]*6)*np.clip(-q[:,2]/dr,0,1),(-ln-.06,-.08,-dr-.05),(.07,.08,.12),.0060,['x'],co,1.)
    P=_KM[co,ln,dr]
    for n in('l','r'):
        sh,E,h=s.arms[n];d=(h-E)/np.linalg.norm(h-E);z=A(0,0,1)-d*d[2]
        if np.linalg.norm(z)<.35:z=z+A(0,.6,0)
        z=z-d*(z@d);z/=np.linalg.norm(z);y=np.cross(z,d);o.append(put(P,np.stack([d,y,z],1),h-d*.045*k,k))
    return o
@legend
def spider():   # eight legs folded under a wedding robe
    co=('C81E3A','5E0C2C')
    def cp(c,n,H,k):
        for i in range(9):a=-math.pi/2+(i-4)*.36;c.drawLine(0,-H*.62,math.cos(a)*.5,-H*.62+math.sin(a)*.5,strk('FFD0D8',.0030))
        for r in(.05,.10,.155,.215,.28):k([(math.cos(-math.pi/2+(i-4)*.36)*r,-H*.62+math.sin(-math.pi/2+(i-4)*.36)*r*(1-.10*(i%2))) for i in range(9)],.0030,'FFD0D8')
        for s in(-1,1):p=poly([(s*.030,n-.09),(s*.075,n-.05),(-s*.040,-H*.30),(-s*.075,-H*.34)]);c.drawPath(p,fillp('1E1A34'));c.drawPath(p,strk(INK,.004))
    CP['spider']=cp;b0=D(m=.84,H=.52,sw=.180,hw=.125,neck=.080,Lu=.32,Ll=.31,Lt=.40,Ls=.40,hk=1.05);bk=('2C2448','0E0A1E');ab=Part(lambda p:U(.05,elp(p,(0,.42,-.02),(.30,.40,.27)),elp(p,(0,.06,-.06),(.17,.18,.15))),(-.38,-.18,-.36),(.38,.90,.32),.0110,['hips'],bk,1.2)
    mk=raw(*(lambda p:(p.v,p.n,p.f))(Part(lambda p:np.maximum(np.abs(elp(p,(0,.42,-.02),(.306,.406,.276)))-.003,np.minimum(np.hypot(p[:,0]/1.,(p[:,1]-.50)/1.5)-.075-.05*np.abs(np.sin(p[:,1]*16)),-p[:,2]*0+9)),(-.36,-.02,.05),(.36,.86,.32),.0085,['hips'],RED,.7)),['hips'],RED,.7);T=[];J=[]
    for s in(-1,1):
        for i,(ay,fw,up) in enumerate(((-.05,-.72,.55),(.06,-.24,.66),(.16,.36,.64),(.26,.98,.52))):
            h=A(s*.13,ay,-.06);kn=A(s*(.52+.08*(i%2)),ay+fw*.55,up*.75);an=A(s*(.88+.06*(i%3)),ay+fw,-.20);tp=A(s*(1.0+.08*(i%2)),ay+fw*1.18,-.80);T+=[([h,(h+kn)/2+A(0,0,.05),kn],[.042,.046,.030]),([kn,(kn+an)/2+A(s*.03,0,.02),an],[.032,.036,.022]),([an,(an+tp)/2,tp],[.024,.019,.001])]
            J+=[([kn-A(s*.02,0,.03),kn+A(s*.02,0,.01)],[.034,.036]),([an-A(0,0,-.03),an+A(0,0,-.03)],[.026,.024])]
            for q in range(6):u=q/6+.08;p0=kn+(an-kn)*u;T.append(([p0,p0+A(s*.045,0,.040)],[.005,.0004]))
    rb=cloth([(.06,.150,.120),(-.10,.19,.16),(-.26,.26,.24)],['hips','skirt'],co,.35,13,.016,8,6,sk_w(.4))
    b=person('spider',PALE,b0,co,q=D(ghost=D(eye='dot',glow='FF3A4E',es=.86,open=.66,mw=.056,up=.026,seed=21,drip=2,cracks=3,brow=0,extra=((-.016,.150,.0068),(.016,.150,.0068),(-.044,.143,.0058),(.044,.143,.0058),(-.030,.172,.0046),(.030,.172,.0046))),long=1.08,gap=.95),hair_=ghosthair(1.08,-.50,0,31,part=0,n=26),leg_=lambda s:[],ft=[],extra=[ab,mk,tubes(T,['hips'],bk,1.,k=5,out=(0,.2,-3)),tubes(J,['hips'],RED,.7,k=3,out=(0,.2,-3)),rb],nr=.031,arm_=lambda s:[armpart(dict(BASE,**b0),PALE,.9,.2),sleeve(dict(BASE,**b0),.42,.060,.075,co,1.,.006,s),cuff(.40,.60,.074,.105,co,s+1,.5,.32)]);b['gh']=1.8;return b
@legend
def redcloak():   # "Red paper, or blue?"  There's no right answer
    co=('C01832','560A28');wh=('F6F2E8','A89EC0')
    def cp(c,n,H,k):c.drawPaint(fillp('1A1630'));k([(-.02,n),(0,-H*.4),(0,.12)],.004,'3E3660');stains(c,H,2,'0A0816',4)
    CP['redcloak']=cp;b0=D(m=1.10,H=.60,sw=.215,hw=.140,neck=.070,Lu=.36,Ll=.35,Lt=.54,Ls=.54,hk=1.12);l=1.10
    ck=cloth([(.62,.10,.10),(.55,.215,.150),(.38,.262,.185),(-.20,.300,.250),(-1.02,.420,.380)],['chest','hips','skirt'],co,.16,19,.026,9,7,lambda p:(lambda a,t:np.stack([(1-t)*a,(1-t)*(1-a),t],-1).astype(np.float32))(np.clip(p[:,2]/.35,0,1),np.clip(-p[:,2]/1.,0,1)**1.2),gap=.62,n=150,m=26);
    hood=Part(lambda p:np.maximum(U(.05,elp(p,(0,.030,.170),(.135,.150,.150)),cone(p,(0,.10,.27),(0,.21,.36),.07,.012),elp(p,(0,.04,.0),(.150,.130,.10))),-elp(p,(0,-.120,.125),(.090,.16,.125))),(-.19,-.17,-.12),(.19,.27,.42),.0068,['head'],co,1.2)
    def mask(c,L,Y):
        for s in(-1,1):
            c.drawPath(spline([(s*.012,Y(.098)),(s*.034,Y(.116)),(s*.058,Y(.126)),(s*.052,Y(.104)),(s*.030,Y(.094))],True,.8),fillp('0A0612'));c.drawPath(ell(s*.036,Y(.108),.0046,.0046),fillp('FF3A4E'));c.drawPath(spline([(s*.010,Y(.132)),(s*.034,Y(.152)),(s*.064,Y(.160)),(s*.036,Y(.144))],True,.8),fillp('1C1230'));c.drawPath(spline([(s*.050,Y(.078)),(s*.066,Y(.070)),(s*.056,Y(.040)),(s*.047,Y(.058))],True,.8),fillp('D8223A'));L([(s*.036,Y(.094)),(s*.038,Y(.066)),(s*.036,Y(.030))],.0048,1.,'D8223A')
        c.drawPath(spline([(-.046,Y(.052)),(-.024,Y(.036)),(0,Y(.033)),(.024,Y(.036)),(.046,Y(.052)),(.026,Y(.020)),(0,Y(.013)),(-.026,Y(.020))],True,.8),fillp('0A0612'));[c.drawPath(poly([(x-.0040,Y(.036+.18*abs(x))),(x+.0040,Y(.036+.18*abs(x))),(x,Y(.019+.25*abs(x)))]),fillp('F4EEDC')) for x in np.linspace(-.032,.032,8)];L([(.018,Y(.222)),(.010,Y(.190)),(.020,Y(.165)),(.012,Y(.140))],.0024)
    b=person('redcloak',wh,b0,('2A2446','100C22'),q=D(ghost=D(eye='none',mouth='none',nose=0,cracks=2,mark=mask),long=l,jaw=.80,chin=.70,nose=.7),hair_=[hood],extra=[ck,cloth([(.625,.105,.105),(.585,.150,.130)],['chest'],('F2C14E','A8702A'),0,5,m=4)],nr=.03,arm_=lambda s:[sleeve(dict(BASE,**b0),.66,.056,.046,('2A2446','100C22'),1.,.006,s)]);b['gh']=1.75;b['hs']=GREY
    pr=[raw(*_curl(.11,.24,.3*i),['x'],c_,.8) for i,c_ in enumerate((('FF3A4E','A01838'),('3E9AFF','1E4AA8')))]
    def post(s,k,p,g):
        if p.get('noprop'):return []
        return [put(pr[i],s.R0_@rz(-6+12*i),s.at['hands'][n][0]+(s.at['hands'][n][1]@A(.17,-.045,0)+A(0,0,-.10))*k,k) for i,n in enumerate(('r','l'))]
    b['post']=post;return b
def _curl(w,h,ph):   # a hanging sheet of paper
    n,m=9,16;V=np.array([[((j/(n-1)-.5)*w,.016*math.sin(i*.42+ph)+.012*(j/(n-1)-.5)**2*4,h*(.5-i/(m-1))) for j in range(n)] for i in range(m)],np.float32).reshape(-1,3);F=[]
    for i in range(m-1):
        for j in range(n-1):a,b,c,d=i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j;F+=[(a,b,c),(a,c,d)]
    F=np.array(F);return np.r_[V,V+A(0,.004,0)],np.r_[np.tile(A(0,-1,0),(len(V),1)),np.tile(A(0,1,0),(len(V),1))],np.r_[F,F[:,::-1],F+len(V),F[:,::-1]+len(V)]
@legend
def doll():   # her hair grows an inch a night
    co=('F6F2FF','A096CC')
    def cp(c,n,H,k):
        for x,z in((-.12,.7),(.13,.5),(-.09,.2),(.10,.12)):[c.drawPath(ell(x+math.cos(i*1.2566)*.014,-H*z+math.sin(i*1.2566)*.014,.010,.010),fillp('D8223A')) for i in range(5)]
        for s in(-1,1):p=poly([(s*.026,n-.09),(s*.062,n-.05),(-s*.034,-H*.30),(-s*.062,-H*.34)]);c.drawPath(p,fillp('D8223A'));c.drawPath(p,strk(INK,.004))
    CP['doll']=cp;b0=D(m=.70,H=.29,sw=.115,hw=.094,neck=.030,Lu=.170,Ll=.150,Lt=.21,Ls=.20,hk=.70,fk=.7,hdk=1.22);bb=dict(BASE,**b0);l=.90;ks=cloth([(.04,.104,.090),(-.20,.130,.118),(-.40,.165,.150)],['hips','skirt'],co,.06,12,.006,5,3,sk_w(.4));obi=cloth([(.160,.104,.090),(.045,.108,.094)],['hips'],RED,0,5,m=6)
    b=person('doll',('FBF6FF','A8A2D0'),b0,co,q=D(ghost=D(eye='stare',iris='3A0A18',es=1.05,mouth='tiny',seed=6,drip=0,cracks=6,brow=0,smudge='6A5A9A',nose=0),long=l,jaw=.98,chin=.82,nose=.5,cheek=1),extra=[ks,obi],nr=.024,leg_=lambda s:[],ft=[],arm_=lambda s:[armpart(bb,('FBF6FF','A8A2D0'),.8,.1),sleeve(bb,.24,.046,.048,co,1.,.004,s)],hair_=ghosthair(l,-.52,0,41,wide=1.05,n=24)+[tubes([([(x*.8,-.066,.245*l),(x,-.108,.200*l),(x*1.02,-.114,.146*l)],[.010,.0155,.0110],.5) for x in np.linspace(-.070,.070,9)],['head'],HB,.7)]);b['gh']=1.0;b['kim']=(co,.12,.20)
    g=R_(8);T=[];Q=[]
    for i in range(30):   # and it has a mind of its own
        a=1.2+i/29*3.9;r=.17;x,y=math.sin(a),-math.cos(a);P=[(x*.12,.02+y*.12,.40),(x*r,.02+y*r,.12),(x*(r+.10),.02+y*(r+.10),.018)];d=a+g.uniform(-.3,.3);R=r+.10
        for j in range(4):d+=g.uniform(-.5,.5);R+=g.uniform(.10,.17);P.append((math.sin(d)*R,.02-math.cos(d)*R*.8,.016+(.0 if j<3 or i%4 else .22)));
        (Q if i%4==1 else T).append((P,[.012,.015,.015,.013,.012,.010,.0006],.8))
    fl=[tubes(T,['x'],HB,.8,out=(0,0,-2)),tubes(Q,['x'],HS,.8,out=(0,0,-2))]
    b['post']=lambda s,k,p,g_:[put(q,s.R0_,s.root_*A(1,1,0),k) for q in fl];return b
@legend
def tall():   # eight feet of mourning.  A black veil, and arms that reach the ground
    co=('2E2A4C','100C22')
    def cp(c,n,H,k):
        [k([(x,n+.02),(x*1.1,-H*.5),(x*.9,.1)],.0026,'5A548A') for x in(-.12,-.07,.07,.12)];[(c.drawPath(ell(0,-H*z,.008,.008),fillp('E4E2F2'))) for z in(.86,.74,.62,.50,.38)]
    CP['tall']=cp;b0=D(m=.78,H=.74,sw=.190,hw=.122,neck=.120,Lu=.56,Ll=.60,Lt=.62,Ls=.62,hk=1.30,fk=1.05,hdk=1.02);bb=dict(BASE,**b0);l=1.20
    ks=cloth([(.06,.148,.118),(-.16,.150,.125),(-.70,.235,.215),(-1.18,.345,.32)],['hips','skirt'],co,.20,17,.020,9,12,sk_w(1.18),n=140,m=24);wb=cloth([(.10,.142,.112),(.03,.146,.116)],['hips'],('5A54A0','2A2658'),0,5,m=4)
    veil=cloth([(.318,.030,.040),(.300,.110,.125),(.17,.150,.172),(-.02,.170,.180),(-.44,.235,.200)],['head'],('3E3A66','1A1636'),.30,15,.012,11,5,gap=.95,n=140,m=22,cy=.02);hat=Part(lambda p:U(.012,elp(p,(0,.02,.325),(.115,.130,.034)),elp(p,(0,.03,.355),(.070,.080,.050))),(-.15,-.14,.28),(.15,.18,.42),.0055,['head'],co,1.);fl=Part(lambda p:np.minimum.reduce([elp(p,(.085+.026*math.cos(i*1.2566),-.075,.352+.026*math.sin(i*1.2566)),(.020,.014,.020)) for i in range(5)]),(.02,-.11,.29),(.15,-.04,.41),.0045,['head'],RED,.8)
    b=person('tall',PALE,b0,co,q=D(ghost=D(eye='dot',glow='FFFFFF',es=1.22,mouth='hole',seed=14,drip=6,cracks=5,brow=0),long=l,jaw=.82,chin=.72),hair_=ghosthair(l,-.86,0,51,wide=.92,n=22)+[veil,hat,fl],extra=[ks,wb],nr=.030,leg_=bare_leg(bb,PALE),arm_=lambda s:[armpart(bb,PALE,.9,.3),sleeve(bb,.86,.052,.046,co,1.,.006,s),cuff(.84,1.02,.046,.085,co,s+2,.45,.56)]);b['gh']=2.1;return b
@legend
def kappa():   # the thing under the canal bridge
    sk=('4EB87A','1E6A6A');sh=('7A6A3A','3A2E34')
    def cp(c,n,H,k):
        c.drawPath(spline([(-.13,-H*.82),(0,-H*.90),(.13,-H*.82),(.15,-H*.4),(.10,.02),(-.10,.02),(-.15,-H*.4)],True,.8),fillp('E8E49A'));[k([(-.13,-H*z),(0,-H*z+.012),(.13,-H*z)],.0036) for z in(.68,.50,.32,.14)];stains(c,H,4,'2A8A6A',4,.6)
    CP['kappa']=cp;b0=D(m=1.02,H=.46,sw=.190,hw=.130,belly=.05,neck=.040,Lu=.32,Ll=.32,Lt=.33,Ls=.32,hk=1.15,fk=1.0,hdk=1.18);bb=dict(BASE,**b0);l=.96
    shell=Part(lambda p:np.maximum(elp(p,(0,.10,.24),(.235,.150,.290)),-(p[:,1]-.075))-.004*np.cos(p[:,0]*40)*np.cos(p[:,2]*34),(-.28,.05,-.08),(.28,.29,.56),.0085,['chest'],sh,1.2,[([((x*s,.06,z),(0,1,0)) for x,z in((.0,.44),(.10,.36),(.10,.16),(.0,.06))],1.) for s in(-1,1)]+[([((s*.10,.06,z),(s*.7*j,1,0)) for j in(0,.6,1.2)],.9) for s in(-1,1) for z in(.36,.16)])
    beak=Part(lambda p:np.maximum(U(.010,elp(p,(0,-.105,.060),(.052,.075,.024)),elp(p,(0,-.150,.052),(.024,.040,.020))),-bx(p,(0,-.17,.050),(.07,.07,.0022),.001)),(-.08,-.21,.01),(.08,-.02,.10),.0036,['head'],('F2B23E','A85A2A'),1.)
    dish=Part(lambda p:np.maximum(elp(p,(0,.02,.240),(.078,.085,.026)),-elp(p,(0,.02,.268),(.064,.070,.026))),(-.10,-.08,.20),(.10,.12,.28),.0040,['head'],('F6F2E8','A89EC0'),.9);wat=Part(lambda p:elp(p,(0,.02,.250),(.062,.068,.007)),(-.08,-.06,.23),(.08,.10,.27),.0040,['head'],('7AE0FF','3A8AD8'),.5,gloss=1.)
    g=R_(3);hr=[([(math.sin(a)*.070,.02-math.cos(a)*.078,.232),(math.sin(a)*.112,.02-math.cos(a)*.122,.205),(math.sin(a)*(.128+g.uniform(0,.02)),.02-math.cos(a)*.135,.150-g.uniform(0,.05)*(abs(math.sin(a/2))+.2))],[.009,.0135,.0006],.55) for a in np.linspace(0,6.283,24,endpoint=False)]
    b=person('kappa',sk,b0,sk,tr=sk,q=D(ghost=D(eye='slitp',glow='FFE84A',es=1.22,mouth='none',seed=2,drip=0,cracks=0,nose=0,smudge='0E3A4A',ln='0C2A34',mark=lambda c,L,Y:[c.drawPath(ell(x,Y(z),r,r*.8),fillp('2A8A6A')) for x,z,r in((-.055,.15,.007),(.06,.145,.006),(-.02,.165,.005),(.058,.07,.006),(-.06,.065,.007))]),long=l,jaw=1.05,chin=.9,nose=.3,fat=.5),extra=[shell],hair_=[beak,dish,wat,tubes(hr,['head'],('1E3A4A','0A1826'),.8)],nr=.05,arm_=lambda s:[armpart(bb,sk,1.)],leg_=lambda s:[legpart(bb,sk,1.,(.078,.050,.040),1.,.0,s)],ft=shoe(1.1,[sk,sk],.9));b['gh']=1.35;return b
@legend
def eyes():   # a priest who saw too much.  Now he sees everything
    co=('3A5AB8','1A2A6A');sk=('D8CCE8','8474B0')
    def eye_(c,x,y,r,a=0,ir='E8A02E'):
        c.save();c.translate(x,y);c.rotate(a);c.drawPath(spline([(-r*1.35,0),(0,-r*.95),(r*1.35,0),(0,r*.95)],True,.7),fillp('1A1230'));c.drawPath(spline([(-r*1.1,0),(0,-r*.72),(r*1.1,0),(0,r*.72)],True,.7),fillp('FFFDF4'));c.drawPath(ell(0,0,r*.55,r*.60),fillp(ir));c.drawPath(ell(0,0,r*.22,r*.42),fillp('0A0612'));c.restore()
    def cp(c,n,H,k):
        c.drawPath(poly([(-.14,n-.10),(.14,n-.10),(.03,-H*.22),(-.03,-H*.22)]),fillp('D8CCE8'));g=R_(4)
        for x,z,r,a in((0,.80,.036,0),(-.055,.70,.024,20),(.060,.68,.026,-24),(0,.55,.030,6),(-.03,.42,.018,0),(.035,.42,.016,30)):eye_(c,x,-H*z,r,a)
        for s in(-1,1):k([(s*.145,n-.08),(s*.07,-H*.55),(s*.02,-H*.20)],.008)
    CP['eyes']=cp;b0=D(m=1.06,H=.54,sw=.205,hw=.135,neck=.060,Lu=.32,Ll=.31,Lt=.45,Ls=.45,hk=1.10);bb=dict(BASE,**b0);l=1.08
    def mk(c,L,Y):
        c.drawRect(skia.Rect.MakeLTRB(-.12,Y(.124),.12,Y(.084)),fillp('F4F0FF'));[L([(-.10,Y(z)),(0,Y(z-.003)),(.10,Y(z+.002))],.0016) for z in(.124,.110,.097,.084)];[c.drawPath(ell(s*.034,Y(.104),.010,.007),fillp('3A2A58',.6)) for s in(-1,1)]
        eye_(c,0,Y(.158),.0200);[eye_(c,x,Y(z),r,a) for x,z,r,a in((-.046,.060,.0100,20),(.048,.062,.0110,-18),(-.050,.160,.0100,-20),(.052,.158,.0090,24))]
    beads=tubes([([(math.sin(a)*.17,-.05-.12*max(0,math.cos(a)),.50-.20*max(0,math.cos(a))) for a in np.linspace(-2.2,2.2,12)],[.006]*2)],['chest'],('5A2A3A','2A1020'),.6);bd=Part(lambda p:np.minimum.reduce([np.linalg.norm(p-A(math.sin(a)*.17,-.05-.13*max(0,math.cos(a)),.50-.22*max(0,math.cos(a))),axis=1)-.0205 for a in np.linspace(-1.9,1.9,17)]),(-.22,-.23,.22),(.22,.06,.56),.0058,['chest'],RED,.8)
    ks=cloth([(.06,.160,.128),(-.30,.205,.175),(-.80,.275,.245)],['hips','skirt'],co,.26,15,.014,7,5,sk_w(.8));hat=raw(*(lambda p:(p.v,p.n,p.f))(cloth([(.345,.004,.004),(.225,.215,.215)],['head'],('D8B06A','8A5A3A'),.0,30,.003,24,2,n=140,m=10)),['head'],('D8B06A','8A5A3A'),1.1)
    b=person('eyes',sk,b0,co,q=D(ghost=D(eye='none',mouth='stitched',seed=2,cracks=2,mark=mk),long=l,jaw=.95,chin=.9),hair_=[hat],extra=[ks,bd],nr=.038,arm_=lambda s:[armpart(bb,sk,.9,.2),sleeve(bb,.34,.066,.080,co,1.,.006,s)],leg_=bare_leg(bb,sk),ft=shoe(1.,[('8A5A3A','4A2A2A'),('5A3A2A','2A1620')],.9));b['gh']=1.45;b['kim']=(co,.20,.30)
    S=skia.Surface(400,400);cc=S.getCanvas();cc.clear(skia.Color4f(0,0,0,0));cc.translate(200,200);cc.scale(200,200);eye_(cc,0,0,.60);im=grab(S);eb=Part(lambda p:elp(p,(0,0,0),(.034,.020,.028)),(-.05,-.04,-.04),(.05,.04,.04),.0040,['x'],sk,.7,face='e')
    def post(s,k,p,g):   # one in each palm
        o=[]
        for n,(h,F) in s.at['hands'].items():
            sx=1 if n=='r' else -1;R=np.stack([F[:,2],F[:,1],-F[:,0]],1);R=R if np.linalg.det(R)>0 else np.stack([-F[:,2],F[:,1],-F[:,0]],1);o.append(put(eb,R,h+F@A(.048,-.006,0)*k,k,face=(im,(-.038,-.038,.038,.0))))
        return o
    b['post']=post;return b
SUIT=('26306A','10143A')
def zc(x,y):return (.158+.083*math.sqrt(max(.02,1-(x/.084)**2-((y-.02)/.105)**2)))*1.06
def _mayor(blank):
    def cp(c,n,H,k):
        c.drawPath(poly([(-.060,n-.10),(.060,n-.10),(.050,n+.02),(0,-H*.42),(-.050,n+.02)]),fillp('F6F4FF'));t=poly([(-.014,n-.03),(.014,n-.03),(.012,n+.004),(.026,-H*.50),(0,-H*.42),(-.026,-H*.50),(-.012,n+.004)]);c.drawPath(t,fillp('D8223A'));c.drawPath(t,strk(INK,.0034))
        for s in(-1,1):p=poly([(s*.055,n-.08),(s*.115,n+.050),(s*.078,n+.066),(s*.088,n+.100),(s*.003,-H*.40)]);c.drawPath(p,fillp('344088'));c.drawPath(p,strk(INK,.0042))
        k([(0,-H*.40),(.004,.12)],.005);s_=poly([(-.30,n+.02),(-.30,n-.075),(.30,-H*.18),(.30,-H*.0)]);c.drawPath(s_,fillp('F6F2E8'));c.drawPath(s_,strk(INK,.0040))
        for a in(.12,.88):c.drawLine(-.30,n-.075+.095*a,.30,-H*.18+H*.18*a,strk('D8223A',.0060))
        for i in range(9):a=i*.698;c.drawPath(ell(-.115+math.cos(a)*.020,-H*.70+math.sin(a)*.020,.013,.013),fillp('D8223A'))
        c.drawPath(ell(-.115,-H*.70,.016,.016),fillp('F2C14E'));c.drawPath(ell(-.115,-H*.70,.016,.016),strk(INK,.003))
    CP['mayor']=CP['mayor0']=cp;nm='mayor0' if blank else 'mayor';b0=D(m=1.08,H=.56,sw=.208,hw=.138,neck=.060,Lu=.31,Ll=.285,Lt=.47,Ls=.455,hk=1.06,hdk=1.03);sk=('F2C8A8','BE8672');hr=('D8DCF0','8A90BE');q0=D(long=1.06,jaw=1.08,chin=1.12,nose=1.0,iris='3E6AC0',iris2='A0D0FF',bw=1.2,brow='8A90BE',old=1,es=.98,rosy=.3);bb=dict(BASE,**b0)
    b=person(nm,('FAF0EC','B4A0C0') if blank else sk,b0,SUIT,tr=('1E2656','0C1030'),q=dict(q0,**(D(blank=1) if blank else {})),hair_=[Part(lambda p:cap(p,.005,1.06,.196),(-.11,-.11,.02),(.11,.14,.30),.0048,['head'],hr,.8)]+[tubes([([(-.052,y,zc(-.052,y)-.004),(-.018,y-.010,zc(-.018,y)+.012),(.030,y-.006,zc(.030,y)+.012),(.068,y+.004,zc(.068,y)+.004),(.090,y+.012,.150)],[.006,.0165,.0165,.0145,.004],.55) for j,y in enumerate(np.linspace(-.060,.100,9)) if j%2==q]+[([(-.052,y,zc(-.052,y)-.002),(-.076,y,.200),(-.090,y+.006,.150)],[.006,.0140,.004],.55) for j,y in enumerate(np.linspace(-.050,.095,8)) if j%2==q],['head'],c,.6) for q,c in((0,hr),(1,('B4BCE0','7078A8')))],nr=.044,tg=.018);b['q'].update(sk=sk,hr=hr);b['hs']=('F6F4FF','A6A2D0')
    b['body']+=[collar(b,('F6F4FF','A6A2D0'),.020,.86)]
    if blank:   # his face, in his hand
        hf=headf(q0);m=Part(lambda p:np.maximum(np.abs(hf(p)+.004)-.0040,np.maximum(p[:,1]+.028,np.hypot(p[:,0]/.070,(p[:,2]-.112)/.104)*.07-.070)),(-.10,-.15,-.03),(.10,.0,.25),.0040,['x'],sk,1.,face='human');m.push=.02;tx=_ft(b['q'],dict(hface('laugh'),shut=0.,lid=.05,sq=.2))
        def post(s,k,p,g):
            h,F=s.at['hands']['r'];R=s.R0_@rz(p.get('fz',-20))@ry(p.get('fy',14))@rx(p.get('fx',-8));return [put(m,R,h+F@A(.09,-.05,0)*k-R@A(.06,-.05,.05)*k,k,face=tx)]
        b['post']=post
    return b
LEG['mayor']=lambda:_mayor(0);LEG['mayor0']=lambda:_mayor(1)
@legend
def bones():   # taller than the flats, and shy about it
    bn=('F0E8DA','9C90B4');dk=('3A2E50','161024');b0=D(m=1.,H=.60,sw=.255,hw=.150,neck=.095,Lu=.42,Ll=.42,Lt=.52,Ls=.50,hk=1.5,fk=1.2,hdk=1.42);b=dict(BASE,**b0);b['q']=D(sk=bn,hr=bn,blank=1);H=b['H']
    sk_=lambda p:np.maximum(np.maximum(U(.022,elp(p,(0,.030,.165),(.092,.112,.092)),elp(p,(0,-.045,.100),(.070,.060,.050)),elp(p,(0,-.062,.062),(.046,.044,.030)),cone(p,(-.068,-.045,.094),(-.080,.03,.088),.013,.009),cone(p,(.068,-.045,.094),(.080,.03,.088),.013,.009),cone(p,(-.058,-.082,.138),(.058,-.082,.138),.013,.013)),-np.minimum(*[elp(p,(s*.035,-.112,.112),(.0245,.060,.0225)) for s in(-1,1)])),-np.minimum(cone(p,(0,-.12,.086),(.007,-.12,.066),.0055,.0075),cone(p,(0,-.12,.086),(-.007,-.12,.066),.0055,.0075)))
    jw=lambda p:U(.012,*[cone(p,(s*.066,.010,.070),(s*.056,-.010,-.010),.012,.015) for s in(-1,1)],*[cone(p,(s*.056,-.010,-.012),(s*.018,-.082,-.034),.015,.017) for s in(-1,1)],cone(p,(-.020,-.084,-.034),(.020,-.084,-.034),.018,.018))
    g=R_(5);tt=[([(x,-.100+.9*x*x*6,.052),(x*1.02,-.106+.9*x*x*6,.012-g.uniform(0,.014))],[.0062,.0050,.0016]) for x in np.linspace(-.042,.042,8)]+[([(x,-.092+.9*x*x*6,-.024),(x,-.100+.9*x*x*6,.008+g.uniform(0,.010))],[.0060,.0048,.0016]) for x in np.linspace(-.038,.038,7)]
    hd=[Part(lambda p:elp(p,(0,-.01,.095),(.060,.058,.055)),(-.08,-.08,.02),(.08,.07,.17),.0050,['head'],('1A1024','0A0612'),.2),Part(sk_,(-.12,-.16,.02),(.12,.17,.28),.0040,['head'],bn,1.3,[([((0,0,.2),(math.sin(a)*.4+.25,-.7+a*.2,.9-a*.25)) for a in np.linspace(0,1.7,6)],1.)]),Part(jw,(-.10,-.13,-.07),(.10,.05,.10),.0042,['head'],bn,1.2),tubes(tt,['head'],('FFF8E0','B4A6A8'),.8,k=4,out=(0,3,0)),Part(lambda p:np.minimum(*[np.linalg.norm(p-A(s*.035,-.072,.110),axis=1)-.0098 for s in(-1,1)]),(-.06,-.10,.08),(.06,-.05,.14),.0035,['head'],('FF5A4A','FF5A4A'),.0)]
    T=[]   # ribs
    for i in range(9):
        z=H*.92-.043*i;w=.115+.105*math.sin(min(1,(i+1)/6)*1.57)-.012*max(0,i-6);dn=.030+.012*i;ln=1. if i<7 else .62
        for s in(-1,1):T.append(([(s*.018,.105,z),(s*w*.75,.120,z+.012),(s*w,.02,z-dn*.5),(s*w*.80,-.095,z-dn*1.1),(s*(.030 if ln==1 else w*.5),-.125 if ln==1 else -.120,z-dn*(1.0 if ln==1 else 1.3))],[.015,.0165,.0160,.0150,.0125 if ln==1 else .005]))
    T+=[([(0,-.120,H*.90),(0,-.134,H*.62),(0,-.118,H*.46)],[.026,.021,.006],.6)]+[([(s*.02,-.115,H*.93),(s*.12,-.110,H*.965),(s*.27,-.02,H*.92)],[.017,.013,.019]) for s in(-1,1)]
    V=[([(0,.085,-.02+.047*i),(0,.085,.014+.047*i)],[.030,.027]) for i in range(int(H/.047)+3)]+[([(s*.052,.105,-.003+.047*i),(0,.098,.0+.047*i)],[.004,.012]) for i in range(int(H/.047)) for s in(-1,1)]+[([(0,.12,-.003+.047*i),(0,.165,-.014+.047*i)],[.012,.003]) for i in range(int(H/.047)+1)]
    wv=lambda p:(lambda a:np.stack([1-a,a],-1).astype(np.float32))(np.clip((p[:,2]/H-.10)/.40,0,1))
    sc=[Part(lambda p,s=s:np.maximum(np.abs(elp(p,(s*.165,.10,H*.80),(.075,.05,.125)))-.007,.10-p[:,1]),(s*.165-.09,.05,H*.80-.15),(s*.165+.09,.18,H*.80+.15),.0060,['chest'],bn,1.) for s in(-1,1)]
    pv=Part(lambda p:U(.02,*[np.maximum(np.abs(elp(p,(s*.085,.03,.02),(.090,.075,.095)))-.012,-(p[:,1]+.03)) for s in(-1,1)],cone(p,(-.05,-.05,-.055),(.05,-.05,-.055),.016,.016),elp(p,(0,.085,.0),(.045,.03,.075))),(-.20,-.09,-.10),(.20,.14,.14),.0068,['hips'],bn,1.1)
    LB=lambda x0,x1,r,k0=1.,k1=1.:lambda p:U(.016,cone(p,(x0,0,0),(x1,0,0),r,r*.92),elp(p,(x0+.014,.0,.016),(.030*k0,.026*k0,.026*k0)),elp(p,(x0+.014,.0,-.016),(.030*k0,.026*k0,.026*k0)),elp(p,(x1-.014,0,.017),(.028*k1,.026*k1,.025*k1)),elp(p,(x1-.014,0,-.017),(.028*k1,.026*k1,.025*k1)))
    Lu,T_=b['Lu'],b['Lu']+b['Ll'];lt,LT=b['Lt'],b['Lt']+b['Ls'];pr=lambda f,a,c,bn_:Part(f,(a-.05,-.07,-.07),(c+.05,.07,.07),.0055,bn_,bn,1.15)
    ar=[pr(LB(0,Lu-.012,.0175,1.4),0,Lu,['ua']),pr(lambda p:np.minimum(cone(p,(Lu+.016,.010,.014),(T_,0,.018),.0140,.0165),cone(p,(Lu+.016,-.004,-.016),(T_,0,-.012),.0165,.0120)),Lu,T_,['fa'])];lg=[pr(LB(0,lt-.014,.0235,1.5,1.5),0,lt,['th']),pr(lambda p:np.minimum(LB(lt+.014,LT,.0205,1.4,1.1)(p),cone(p,(lt+.04,.03,.030),(LT-.02,.01,.026),.0085,.0085)),lt,LT,['sh'])]
    ft=[tubes([([(0,.05,-.055),(0,.0,-.015),(x*.5,-.07,-.040),(x,-.13,-.066),(x*1.15,-.21,-.076)],[.020,.022,.012,.0125,.006]) for x in(-.040,-.020,0,.020,.040)],['foot'],bn,1.)]
    b.update(sk=bn,body=[tubes(T,['chest'],bn,1.2,k=7,sg=10),tubes(V,['hips','chest'],bn,1.,w=wv,k=3,out=(0,-1,0)),pv]+sc,arm=[ar,ar],leg=[lg,lg],foot=ft,head=hd,hs=bn,name='bones',line=1.3)
    fr=[]
    for kd in('claw','open','relax'):pass
    b['gh']=1.55;b['bony']=1;return b
# root and turn, for the things that aren't on bones
_p0=Body.pose
def pose_r(s,p,g=('relax','relax'),face=None,scale=1.,extra=None,sway=(0.,0.)):s.R0_=rz(p['turn']);s.root_=A(p['x'],p['y'],p['z']);return _p0(s,p,g,face,scale,extra,sway)
Body.pose=pose_r
# ------------------------------------------------ the umbrella: one eye, one leg, no licence
class Kasa:
    b=None
    def __init__(s,x=0,y=0,z=0,turn=0,k=1.,lean=0,f=0.,drive=0):
        s.T=(x,y,z,turn,k,lean);s.ex=f;s.drive=drive
        if Kasa.b is None:
            pa=('C8324A','6A1238');bam=('D8B06A','8A5A3A');bd=cloth([(1.30,.010,.010),(1.18,.085,.085),(.86,.205,.205),(.40,.345,.345)],['x'],pa,.10,14,0,1,3,n=140,m=26,th=.010);an=np.linspace(0,2*np.pi,14,endpoint=False)+.0
            r=[([(math.sin(a)*rr*1.012,-math.cos(a)*rr*1.012,z) for z,rr in((1.30,.012),(1.18,.088),(.86,.208),(.42,.342))],[.007,.007,.006,.007]) for a in an];tp=Part(lambda p:U(.01,cone(p,(0,0,1.26),(0,0,1.42),.030,.020),elp(p,(0,0,1.33),(.045,.045,.02))),(-.07,-.07,1.2),(.07,.07,1.46),.006,['x'],bam,1.)
            eb=Part(lambda p:elp(p,(0,-.150,.86),(.112,.105,.118)),(-.14,-.28,.72),(.14,-.02,1.0),.0065,['x'],('FFFDF4','B4B0DC'),1.2,face='e');ld=Part(lambda p:np.maximum(np.abs(elp(p,(0,-.150,.86),(.128,.122,.134)))-.006,-(p[:,2]-.905-.12*np.abs(p[:,0]))),(-.16,-.30,.85),(.16,-.01,1.02),.0060,['x'],pa,1.1)
            mo=Part(lambda p:np.maximum(elp(p,(0,-.245,.585),(.160,.075,.072)),-9),(-.18,-.34,.49),(.18,-.15,.68),.0065,['x'],('1A0816','0A0410'),1.1);g=R_(3);te=[([(x,-.300+.9*x*x*3.2,.585+s*.062*(1-(x/.165)**2)**.5),(x*.98,-.318+.9*x*x*3.2,.585+s*(.004+g.uniform(0,.018)))],[.0150,.0110,.0010]) for s in(-1,1) for x in np.linspace(-.120,.120,7)]
            tg=tubes([([(0,-.26,.55),(.01,-.38,.55),(.04,-.45,.45),(.02,-.43,.28),(.07,-.47,.16),(.10,-.52,.13)],[.050,.052,.046,.040,.032,.004],.32)],['x'],('F0508A','9A1E5A'),1.);lg=tubes([([(0,0,.62),(0,-.02,.36),(0,-.01,.14)],[.050,.046,.032])],['x'],('D8CCE8','8474B0'),1.);ft=shoe(1.35,[('D8CCE8','8474B0'),('8A5A3A','4A2A2A')],1.)
            ge=Part(lambda p:np.minimum(bx(p,(0,-.05,.055),(.062,.150,.014),.008),np.minimum(bx(p,(0,-.12,.025),(.056,.016,.028),.004),bx(p,(0,.02,.025),(.056,.016,.028),.004))),(-.08,-.22,-.01),(.08,.12,.09),.006,['x'],('8A5A3A','4A2A2A'),1.);am=lambda s:tubes([([(s*.24,-.02,.62),(s*.40,-.08,.60),(s*.44,-.22,.72)],[.018,.017,.013])]+[([(s*.44,-.22,.72),(s*.44+a*.02,-.28,.76),(s*.44+a*.045,-.30,.72+.07)],[.010,.010,.002]) for a in(-1,0,1)],['x'],('D8CCE8','8474B0'),.9)
            pc=tubes([([(math.sin(a)*rr*1.02,-math.cos(a)*rr*1.02,z) for a in np.linspace(a0,a0+.40,3)],[.004,.05,.004],.12) for a0,z,rr in((1.0,.62,.28),(2.6,.95,.18),(4.6,.7,.255))],['x'],('F2D8A0','A88A8A'),.8)
            Kasa.b=[bd,tubes(r,['x'],('F2D8A0','A8788A'),.6,k=5),tp,eb,ld,mo,tubes(te,['x'],('F4EEDC','A898A8'),.7,k=4),tg,lg,am(-1),am(1),pc];Kasa.g=[ge];Kasa.ft=ft
    def tex(s):
        S=skia.Surface(700,700);c=S.getCanvas();c.clear(skia.Color4f(0,0,0,0));c.scale(2500,2500);c.translate(.14,1.0);x=.018*s.ex
        for i in range(12):a=i*.5236+.1;c.drawPath(taper(resamp([(math.cos(a)*.105,-.86+math.sin(a)*.110),(math.cos(a+.12)*.080,-.86+math.sin(a+.12)*.084),(math.cos(a)*.060,-.86+math.sin(a)*.062)],10),[.005,.0025,.0004]),fillp('D8223A'))
        c.drawPath(ell(x,-.858,.046,.048),fillp('F2A82E'));c.drawPath(ell(x,-.858,.046,.048),strk('1A0816',.0075));[c.drawLine(x+math.cos(a)*.018,-.858+math.sin(a)*.018,x+math.cos(a)*.040,-.858+math.sin(a)*.042,strk('A8501E',.003)) for a in np.linspace(0,6.283,16)];c.drawPath(ell(x,-.858,.019,.022),fillp('0A0612'));c.drawPath(ell(x-.017,-.878,.011,.010),fillp('FFFFFF'));return grab(S),(-.14,.72,1.0,.0)
    def at(s,t,dt=0):
        x,y,z,tn,k,le=s.T;R=rz(tn)@ry(le);o=A(x,y,z);tx=s.tex();L=[put(q,R,o,k,**(dict(face=tx) if q.face=='e' else {})) for q in Kasa.b];return L+[put(q,R,o,k) for q in Kasa.g]+[put(q,R,o+R@A(0,-.0,.172)*k,k) for q in Kasa.ft]
class Jizo:   # the little stone one you gave your umbrella to
    b=None
    def __init__(s,x=0,y=0,z=0,turn=0,k=1.):
        s.T=(x,y,z,turn,k)
        if Jizo.b is None:
            st=('A8AEC8','5E6494');bo=lambda p:U(.03,elp(p,(0,0,.24),(.150,.120,.26)),elp(p,(0,0,.06),(.17,.14,.08)));hd=lambda p:U(.012,elp(p,(0,-.01,.60),(.125,.118,.135)),*[elp(p,(s*.125,.0,.585),(.018,.024,.045)) for s in(-1,1)],elp(p,(0,-.125,.575),(.014,.014,.018)));hn=lambda p:U(.015,cone(p,(-.11,-.10,.26),(-.004,-.150,.33),.030,.024),cone(p,(.11,-.10,.26),(.004,-.150,.33),.030,.024),cone(p,(0,-.155,.32),(0,-.150,.40),.026,.014))
            Jizo.b=[Part(lambda p:np.minimum(bx(p,(0,0,-.03),(.21,.19,.05),.015),bx(p,(0,0,.01),(.17,.15,.04),.012)),(-.24,-.22,-.10),(.24,.22,.07),.008,['x'],('8A90B4','4A5080'),1.1),Part(bo,(-.20,-.17,-.02),(.20,.17,.53),.0075,['x'],st,1.1),Part(hd,(-.16,-.16,.44),(.16,.14,.76),.0058,['x'],st,1.1,face='j'),Part(hn,(-.16,-.20,.20),(.16,-.05,.43),.0060,['x'],st,1.),cloth([(.485,.085,.085),(.42,.150,.150),(.30,.180,.178)],['x'],RED,.06,14,.006,9,2),Part(lambda p:np.maximum(elp(p,(0,0,.64),(.138,.132,.130)),.655-.10*p[:,1]-p[:,2]),(-.17,-.17,.60),(.17,.17,.80),.006,['x'],RED,1.),tubes([([(-.10,-.09,.02),(-.12,-.12,.05),(-.09,-.13,.12)],[.035,.03,.01],.5),([(.12,-.04,.0),(.15,-.08,.07),(.13,-.09,.14)],[.03,.03,.008],.5)],['x'],('5EA85A','2A6A5A'),.7)]
    def at(s,t,dt=0):
        x,y,z,tn,k=s.T;S=skia.Surface(600,600);c=S.getCanvas();c.clear(skia.Color4f(0,0,0,0));c.scale(2000,2000);c.translate(.15,.75);q=lambda P,w:c.drawPath(taper(resamp(P,16),[w*.4,w,w,w*.4]),fillp('2A2A4A'))
        for a in(-1,1):q([(a*.020,-.592),(a*.045,-.584),(a*.075,-.596)],.007);q([(a*.022,-.632),(a*.046,-.644),(a*.076,-.634)],.004)
        q([(-.024,-.532),(0,-.526),(.024,-.534)],.006);q([(.06,-.66),(.05,-.62),(.066,-.58)],.003);f=(grab(S),(-.15,.45,.75,.0));return [put(p,rz(tn),A(x,y,z),k,**(dict(face=f) if p.face=='j' else {})) for p in Jizo.b]
