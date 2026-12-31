"""ACTION KIT.  Everything hard is made of real blocks, so anything can be hit, cracked, toppled or blown apart, and it is lit, inked,
shadowed and mirrored with the rest of the world.  Blocks: corners (N,8,3).  A Rig puts blocks on bones.  Break() throws them."""
import sys,world as _w,city3
city3.EF=city3.EF.replace('m/80.','m/420.').replace('m<70.','m<330.').replace('1.4-m/40.','1.4-m/170.').replace('m<42.','m<210.').replace('step(float(k),w*.6)','step(float(k),w*clamp(1.-m/300.,.34,1.)*.75)')
_w.SF=_w.SF.replace("vec2 p=r.xy/(e+.28)*1.5;float n=fb(p*vec2(1.0,1.6)+vec2(1.7,.4)+mp.y);c=mix(c,mix(c,cc,.55),smoothstep(.50,.512,n)*mp.z*cv);c=mix(c,cc,smoothstep(.60,.612,n)*mp.z*.9*cv);",
 """float az=atan(r.y,r.x);vec2 p=vec2(az*1.9+mp.y,e*7.5+.16*sin(az*2.+1.));float n=fb(p*vec2(1.,1.5)+vec2(1.7,.4));float lo=smoothstep(.62,.10,e);c=mix(c,mix(c,cc,.42),smoothstep(.47,.482,n)*mp.z*lo);c=mix(c,cc,smoothstep(.57,.582,n)*mp.z*.85*lo);
 float n2=fb(vec2(az*5.+mp.y*2.,e*52.)+4.);c=mix(c,mix(cc,vec3(1.,.98,.86),.75),smoothstep(.655,.668,n2)*smoothstep(.0,.05,e)*smoothstep(.50,.16,e)*mp.z);c=mix(c,s2*.75,smoothstep(.66,.672,fb(vec2(az*3.+9.,e*34.)))*smoothstep(.12,.4,e)*.6);""")
from part3 import *
import live,cam3
live.persp=lambda l,a,n=.12,f=1400.:gl3.persp(l,a,n,f)
FI=np.array([[0,1,2,3],[7,6,5,4],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]])   # corners: bottom ring 0-3, top ring 4-7
CRM_,CR2,PLM,PL2,SCA,GLD_,DRK,EYE_,WIN=('FFF1DE',0.),('E9D2C4',0.),('4A3576',0.),('6E55A2',0.),('FF2B40',0.),('FFC44E',0.),('241A40',0.),('FF3044',2.),('FFE08A',2.)
rot=lambda a:np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
class Blk:
    """a pile of blocks: P corners, col colour keys, gid ink groups (blocks sharing one are drawn as one solid thing)"""
    n_=[100.]
    def __init__(s):s.P=[];s.col=[];s.g=[]
    def add(s,P,col,g=None):
        P=np.asarray(P,float).reshape(-1,8,3)
        for p in P:
            if g is None:Blk.n_[0]+=1.
            s.P.append(p);s.col.append(col);s.g.append(Blk.n_[0] if g is None else g)
        return s
    def new(s):Blk.n_[0]+=1.;return Blk.n_[0]
    def box(s,c,h,col,g=None,yaw=0.,tap=1.,shx=0.,shy=0.):   # centre, half sizes; tap narrows the top
        x,y,z=h;q=np.array([(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x*tap+shx,-y*tap+shy,z),(x*tap+shx,-y*tap+shy,z),(x*tap+shx,y*tap+shy,z),(-x*tap+shx,y*tap+shy,z)],float);return s.add(q@rot(math.radians(yaw)).T+np.array(c,float),col,g)
    def ring(s,c,n,r0,r1,z0,z1,col,g=None,a0=0.,ri=.55,up=0.,sub=1,fl=0.,sq=1.):   # n-sided wall or roof: outer radius r0 at the bottom, r1 at the top; up lifts the corners
        Q=[];N=n*sub;c=np.array(c,float)
        def pt(k,r,z,lift):   # along straight sides, corners lifted
            i=k//sub;f=(k%sub)/sub;a,b=[a0+2*math.pi*(i+j)/n for j in(0,1)];p=np.array([math.cos(a),math.sin(a)])*(1-f)+np.array([math.cos(b),math.sin(b)])*f;e=abs(2*f-1)**2.2 if sub>1 else 1.;return np.array([p[0]*r,p[1]*r*sq,z+lift*e])
        for k in range(N):
            l=up;o0,o1=pt(k,r0*(1+fl*0),z0,l),pt(k+1,r0,z0,l);u0,u1=pt(k,r1,z1,l*.12),pt(k+1,r1,z1,l*.12);i0,i1=pt(k,r0*ri,z0 if up==0 else z0+(z1-z0)*.45,0),pt(k+1,r0*ri,z0 if up==0 else z0+(z1-z0)*.45,0);j0,j1=pt(k,min(r1,r0)*ri*.98,z1,0),pt(k+1,min(r1,r0)*ri*.98,z1,0);Q.append([i0,o0,o1,i1,j0,u0,u1,j1])
        return s.add(np.array(Q)+c,col,g)
    def done(s):s.P=np.array(s.P);s.C=s.P.mean(1);s.g=np.array(s.g);s.N=len(s.P);K=sorted(set(s.col));s.K=K;s.ci=np.array([K.index(c) for c in s.col]);s.r=np.linalg.norm(s.P-s.C[:,None],axis=-1).max(1);return s
    def mesh(s,R=None,T=None,keep=None,own=None,k=1.):   # -> [(colour, vertex data)].  own: blocks that are loose get their own ink
        P=s.P-s.C[:,None]
        if R is not None:P=np.einsum('nij,nkj->nki',R,P)
        P=P*(k[:,None,None] if isinstance(k,np.ndarray) else k)+(s.C if T is None else T)[:,None];g=s.g if own is None else np.where(own,s.g*0+np.arange(s.N)*1.7+7000.,s.g);out=[]
        for i,c in enumerate(s.K):
            m=s.ci==i
            if keep is not None:m=m&keep
            if not m.any():continue
            out.append((c,quads_(P[m],g[m])))
        return out
def quads_(P,g):
    q=P[:,FI].reshape(-1,4,3);n=np.cross(q[:,2]-q[:,0],q[:,3]-q[:,1]);L=np.linalg.norm(n,axis=1)[:,None];n=n/(L+1e-12);ce=np.repeat(P.mean(1),6,0);f=((q.mean(1)-ce)*n).sum(1)<0;n[f]*=-1;t=[0,1,2,0,2,3];a=np.zeros((len(q)*6,9),'f4');a[:,:3]=q[:,t].reshape(-1,3);a[:,3:6]=np.repeat(n,6,0);a[:,8]=np.repeat(np.repeat(g,6),6);return a
def rodr(ax,an):   # many turns at once
    ax=ax/(np.linalg.norm(ax,axis=1)[:,None]+1e-9);c,s=np.cos(an)[:,None,None],np.sin(an)[:,None,None];x,y,z=ax.T;o=x*0;K=np.stack([np.stack([o,-z,y],-1),np.stack([z,o,-x],-1),np.stack([-y,x,o],-1)],1);return np.eye(3)[None]*c+K*s+ax[:,:,None]*ax[:,None,:]*(1-c)
GRAV=26.
class Burst_:   # blocks thrown from a blow.  hit point, moment, push direction, power, reach
    def __init__(s,N,C,p,t0,d,pw=22.,rad=8.,seed=0,up=8.,spin=9.,lag=.012,m=None):
        r=np.random.default_rng(seed);v=C-np.array(p,float);L=np.linalg.norm(v,axis=1);s.m=(L<rad) if m is None else m;s.t0=t0+L*lag;f=np.clip(1.25-L/max(rad,1e-3),.25,1.);d=np.array(d,float);s.v=(d*pw*r.uniform(.5,1.25,(N,1))+v/(L[:,None]+.5)*pw*.62*r.uniform(.4,1.3,(N,1))+r.normal(size=(N,3))*pw*.14)*f[:,None];s.v[:,2]+=up*r.uniform(.3,1.4,N)*f;s.ax=r.normal(size=(N,3));s.w=r.normal(size=N)*spin
    def at(s,t,C,R,T,floor=-1.5):
        u=np.maximum(0,t-s.t0)*s.m;dr=(1-np.exp(-u*1.1))/1.1;D_=s.v*dr[:,None];D_[:,2]-=.5*GRAV*u*u;T=T+D_;z=T[:,2]<floor;T[z,2]=floor-2.;return np.einsum('nij,njk->nik',rodr(s.ax,s.w*u),R),T,s.m&(u>0)
def topple(C,T,R,hinge,ax,an,m):   # everything above the break goes over as one piece
    Q=rodr(np.array([ax],float),np.array([an]))[0];h=np.array(hinge,float);T=T.copy();R=R.copy();T[m]=(T[m]-h)@Q.T+h;R[m]=Q@R[m];return R,T
# ---------------------------------------------------------------- THE DROWNED CITY
def pagoda(c,w,h,n=4,tiers=5,seed=0,b=None,lod=0,a0=None):   # white tower, dark swept roofs, red rails
    r=np.random.default_rng(seed);b=b or Blk();x,y,z=c;a0=(math.pi/n if a0 is None else a0);H_=h/(tiers+.75);sb=1 if lod else 2;z0=z
    for i in range(tiers):
        k=1-.085*i;R=w*k;u=H_*(1.06-.05*i);bw=u*.70
        for j in range(1 if lod else 2):b.ring((x,y,0),n,R*(1-.012*j),R*(.985-.012*j),z0+bw*j/(1 if lod else 2),z0+bw*(j+1)/(1 if lod else 2),CRM_,a0=a0,ri=.5)
        if not lod:
            b.ring((x,y,0),n,R*1.09,R*1.09,z0+bw*.30,z0+bw*.36,SCA,a0=a0,ri=.86);g=b.new()
            for q in range(n):   # windows
                a=a0+math.pi*2*(q+.5)/n;ap=R*math.cos(math.pi/n)*1.004
                for e in((-.42,.0,.42) if n<=6 else(0,)):
                    p=np.array([math.cos(a),math.sin(a)])*ap+np.array([-math.sin(a),math.cos(a)])*e*R*math.sin(math.pi/n)*1.25;b.box((x+p[0],y+p[1],z0+bw*.62),(R*.10,R*.03,bw*.17),WIN if r.random()<.22 else DRK,g,yaw=math.degrees(a)+90)
        b.ring((x,y,0),n,R*1.42,R*.80,z0+bw*.96,z0+u*1.02,PLM if i%2==0 else PL2,a0=a0,ri=.52,up=u*.24,sub=sb);z0+=u
    b.ring((x,y,0),n,w*.16,w*.10,z0-H_*.1,z0+H_*.42,GLD_,a0=a0,ri=.05);b.ring((x,y,0),n,w*.09,w*.005,z0+H_*.42,z0+H_*1.25,GLD_,a0=a0,ri=.05);return b
def belltower(c,w,h,seed=0,b=None,lod=0):   # round, tapering, an open belfry and a pointed hood
    b=b or Blk();x,y,z=c;n=8 if lod else 12;L=3 if lod else 9;hb=h*.70
    for i in range(L):
        f0,f1=i/L,(i+1)/L;q=lambda f:w*(1-.34*f**.8);b.ring((x,y,0),n,q(f0),q(f1),z+hb*f0,z+hb*f1,CRM_ if i%3 else CR2,ri=.45)
        if not lod and i%2:
            g=b.new()
            for k in range(0,n,2):a=2*math.pi*(k+.5)/n;R=q((f0+f1)/2)*1.0;b.box((x+math.cos(a)*R,y+math.sin(a)*R,z+hb*(f0+f1)/2),(w*.09,w*.05,hb/L*.24),DRK if (k+i+seed)%5 else WIN,g,yaw=math.degrees(a)+90)
    r1=w*.66;b.ring((x,y,0),n,r1*1.42,r1*1.42,z+hb,z+hb+h*.018,PLM,ri=.3);b.ring((x,y,0),n,r1*1.30,r1*1.30,z+hb+h*.018,z+hb+h*.05,SCA,ri=.9)
    for k in range(6):a=2*math.pi*k/6;b.box((x+math.cos(a)*r1*1.02,y+math.sin(a)*r1*1.02,z+hb+h*.075),(w*.07,w*.07,h*.062),CRM_)
    b.ring((x,y,0),n,r1*.50,r1*.20,z+hb+h*.045,z+hb+h*.12,GLD_,ri=.2);b.ring((x,y,0),n,r1*1.62,r1*.70,z+hb+h*.13,z+hb+h*.19,PLM,ri=.4,up=0);b.ring((x,y,0),n,r1*.72,r1*.02,z+hb+h*.19,z+h,PL2,ri=.2);return b
def skyline(seed=3,n=150,r0=95,r1=520,keep=lambda x,y:True,b=None):
    r=np.random.default_rng(seed);b=b or Blk();P=[]
    for i in range(n*6):
        if len(P)>=n:break
        a=r.uniform(0,6.283);d=r0+(r1-r0)*r.random()**.85;x,y=d*math.cos(a),d*math.sin(a);w=r.uniform(3.4,6.8)*(1+d/700)
        if not keep(x,y) or any((x-p[0])**2+(y-p[1])**2<(p[2]*2.7+w*2.7)**2 for p in P):continue
        P.append((x,y,w));h=w*r.uniform(5.,9.5);lod=1 if d>175 else 0
        (belltower((x,y,-1.),w,h,i,b,lod) if r.random()<.46 else pagoda((x,y,-1.),w,h,4 if r.random()<.6 else 8,int(r.integers(4,7)),i,b,lod,a0=r.uniform(0,1.5)))
    return b
def lowtown(seed,n,r0,r1,b,keep=lambda x,y:True):   # drowned rooftops just clear of the water
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(0,6.283);d=r.uniform(r0,r1);x,y=d*math.cos(a),d*math.sin(a);w=r.uniform(2.6,6.);l=w*r.uniform(1.,1.9);yw=r.uniform(0,180)
        if not keep(x,y):continue
        h=r.uniform(.3,2.6);b.box((x,y,h/2-.6),(w*.82,l*.82,h/2+.6),CRM_,yaw=yw);b.box((x,y,h+w*.24),(w*1.12,l*1.10,w*.24),PLM if i%3 else PL2,yaw=yw,tap=.18);b.box((x,y,h+w*.50),(w*.24,l*.30,w*.05),SCA,yaw=yw)
    return b
@world
def mizuto(w):   # the drowned city at dawn
    w.sky=('F2FFD8','17B3A6','07304F');w.cloud=('9CF5D2',1.);w.stars=0.;w.sun=(-.62,-.42,.36);w.shade,w.light=(.33,.27,.62),(1.10,1.03,.97);w.fog=(110,760,.62,'2CB9AE');w.fig=((1.,.99,1.02),(.56,.50,.96));w.box=(0,0,170);w.lup=(-.62,-.42,.55)
    quad(('','0E6F7C',-2.,0),[(-1300,-1300,0),(1300,-1300,0),(1300,1300,0),(-1300,1300,0)])
STAT={}
class AWorld(live.World2):
    """a place that can also draw whatever is moving this frame.  dyn = [(colour key, vertices)]"""
    def __init__(s,name):
        super().__init__(name);s.dyn=[];s.sta=[];c=film3.G.c
        for (h,g),a in STAT.get(name,lambda:[])():s.sta.append(s.up(h,g,a))
    def up(s,h,g,a):c=film3.G.c;bf=c.buffer(a.tobytes());return (c.vertex_array(s.pr,[(bf,'3f 3f 2f 1f','v','n','q','i')]),None,hx(h),g),(bf,g),c.vertex_array(film3.G.d,[(bf,'3f 24x','v')])
    def frame(s,L):   # L: list of mesh() outputs
        D_={}
        for m in L:
            for k,a in m:D_.setdefault(k,[]).append(a)
        for _,(b,_g),_v in s.dyn:b.release()
        s.dyn=[s.up(h,g,np.concatenate(a)) for (h,g),a in D_.items()];su=np.array(s.sun,float);su/=np.linalg.norm(su);x,y,r=s.box;ce=np.array([x,y,20.]);s.m1=ortho(r,.1,r*5)@look(ce+su*r*2.4,ce);c=film3.G.c
        if not hasattr(s,'f1'):s.f1=c.framebuffer(depth_attachment=s.s1)
        s.f1.use();s.f1.clear(depth=1.);c.enable(moderngl.DEPTH_TEST);c.disable(moderngl.CULL_FACE);u4(film3.G.d,'M',s.m1)
        for q in s.sta+s.dyn:
            if q[1][1]<=0:q[2].render()
    def go(s,f,M,B,fo,ey,mir):
        o=s.B;s.B=o+[q[0] for q in s.sta+s.dyn]
        try:super().go(f,M,B,fo,ey,mir)
        finally:s.B=o
u4=live.u4;_AW={}
_o3=cam3.set3
cam3.set3=lambda n:(_AW.get(n) or _AW.setdefault(n,AWorld(n[2:]))) if n[2:] in STAT else _o3(n)
class ACam(LCam):
    """blocks(t) -> list of meshes.  box(t) -> where the big shadow map looks (x,y,radius)"""
    def __init__(s,*a,blocks=None,box=None,**k):s.bl=blocks;s.bx=box;super().__init__(*a,**k)
    def frame(s,t):
        if s.bx:s.S.box=s.bx(t) if callable(s.bx) else s.bx
        s.S.frame(s.bl(t) if s.bl else []);return super().frame(t)
_near=lambda x,y:x*x+y*y>95**2
def _stat():return lowtown(7,46,70,260,skyline(3,130,100,560),_near).done().mesh()
STAT['mizuto']=_stat
if __name__=='__main__':
    import time
    T_=pagoda((14,38,-1),6,52,4,5,1).done();B_=belltower((-16,44,-1),5.5,50,2).done()
    f=ACam('W_mizuto',[],lambda t:((0,-22,5.),(0,30,17),21,0),blocks=lambda t:[T_.mesh(),B_.mesh()],box=(0,60,190),hk=0.)
    for i in range(2):t0=time.time();im=f.frame(0.);print('frame',round(time.time()-t0,2))
    cv2.imwrite('z.png',(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8))
