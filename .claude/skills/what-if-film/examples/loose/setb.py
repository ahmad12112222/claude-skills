"""Sets in 3D with real raised stone, brick and plaster.  setb.py NAME W SAMPLES THREADS -> pl/NAME.npz (picture, mirror picture, wet map, depth)"""
import bpy,sys,os,math,numpy as np,cv2,time
from mathutils import Vector
NAME,W,SPP,TH=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);H=W*9//16;RD=np.random.default_rng(11)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU';S.render.threads_mode='FIXED';S.render.threads=TH;S.cycles.max_bounces=3;S.cycles.diffuse_bounces=2;S.view_settings.view_transform='Raw';S.render.use_persistent_data=True;S.cycles.pixel_filter_type='BLACKMAN_HARRIS'
VL=bpy.context.view_layer;P=os.path.dirname(os.path.abspath(__file__))
lin=lambda c:np.where(np.asarray(c)<=.04045,np.asarray(c)/12.92,((np.asarray(c)+.055)/1.055)**2.4);hexl=lambda h:tuple(lin([int(h[i:i+2],16)/255 for i in(0,2,4)]))
HM={};MATS={};G={};NID=[0]
def hmap(n):
    if n not in HM:HM[n]=cv2.imread(f'{P}/tex/{n}_h.png',-1).astype(np.float32)/65535
    return HM[n]
def samp(n,u,v,sc):h=hmap(n);N=h.shape[0];return cv2.remap(h,((u/sc)%1*N).astype(np.float32),(((-v/sc)%1)*N).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def mat(key):   # key = (texture or '', tint, glow, metres per tile)
    if key in MATS:return MATS[key]
    tx,tint,glow,sc=key;m=bpy.data.materials.new(str(key));m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');E=t.nodes.new('ShaderNodeEmission');D=t.nodes.new('ShaderNodeBsdfDiffuse');D.inputs[0].default_value=(.8,.8,.8,1);src=None
    if tx:
        i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(f'{P}/tex/{tx}.png',check_existing=True);x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;t.links.new(i.outputs[0],x.inputs[6]);x.inputs[7].default_value=(*hexl(tint),1);src=x.outputs[2];t.links.new(src,E.inputs[0])
    else:E.inputs[0].default_value=(*hexl(tint),1)
    L=t.nodes.new('ShaderNodeEmission');L.inputs[1].default_value=glow
    if src:t.links.new(src,L.inputs[0])
    else:L.inputs[0].default_value=(*hexl(tint),1)
    MATS[key]=(m,o,E,D,L,glow);return MATS[key]
def add(key,V,F,UV,nid=None):
    g=G.setdefault(key,dict(V=[],F=[],U=[],I=[],n=0));V=np.asarray(V,np.float32);F=np.asarray(F,np.int32);g['V'].append(V);g['F'].append(F+g['n']);g['U'].append(np.asarray(UV,np.float32)[F.reshape(-1)]);NID[0]+=1;g['I'].append(np.full(len(F),((nid or NID[0])*.6180339)%1,np.float32));g['n']+=len(V)
def quad(key,p,uv=((0,0),(1,0),(1,1),(0,1)),nid=None):add(key,p,[[0,1,2,3]],uv,nid)
def box(key,a,b,sc=None):
    (x0,y0,z0),(x1,y1,z1)=np.minimum(a,b),np.maximum(a,b);s=key[3] or 1;NID[0]+=1;n=NID[0]
    for p,u in(([(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],(0,2)),([(x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1)],(0,2)),([(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],(1,2)),([(x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1)],(1,2)),([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],(0,1)),([(x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0)],(0,1))):quad(key,p,[(q[u[0]]/s,q[u[1]]/s) for q in p],n)
def relief(key,o,ux,uy,nr,lu,lv,step,dep,off=(0,0)):   # a surface pushed in and out by its height map
    nu,nv=max(2,int(lu/step)+1),max(2,int(lv/step)+1);u=np.linspace(0,lu,nu);v=np.linspace(0,lv,nv);U,V_=np.meshgrid(u,v);h=samp(key[0],U+off[0],V_+off[1],key[3]);X=np.asarray(o,float)+U[...,None]*np.asarray(ux)+V_[...,None]*np.asarray(uy)+((h-.5)*dep)[...,None]*np.asarray(nr);i=np.arange(nu*nv).reshape(nv,nu);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);add(key,X.reshape(-1,3),F,np.stack([(U+off[0])/key[3],(V_+off[1])/key[3]],-1).reshape(-1,2))
def cyl(key,c,r,h,ax=2,n=20,r2=None):
    a=np.linspace(0,2*math.pi,n,endpoint=False);r2=r if r2 is None else r2;R=[];
    for z,q in((0,r),(h,r2)):
        for t in a:
            p=[q*math.cos(t),q*math.sin(t)];v=[0,0,0];v[ax]=z;v[(ax+1)%3]=p[0];v[(ax+2)%3]=p[1];R.append(np.array(c)+v)
    F=[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)];uv=[(0,0)]*(2*n);add(key,R,F,uv);R2=R+[np.array(c)+np.eye(3)[ax]*h,np.array(c)];uv=[(0,0)]*(2*n+2)
    add(key,R2,[[n+i,n+(i+1)%n,2*n,2*n] for i in range(n)]+[[(i+1)%n,i,2*n+1,2*n+1] for i in range(n)],uv)
def sph(key,c,r,n=16,sq=(1,1,1)):
    a=np.linspace(0,math.pi,n);b=np.linspace(0,2*math.pi,2*n);A,B=np.meshgrid(a,b,indexing='ij');X=np.stack([np.sin(A)*np.cos(B)*sq[0],np.sin(A)*np.sin(B)*sq[1],np.cos(A)*sq[2]],-1)*r+np.array(c);i=np.arange(A.size).reshape(A.shape);F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4);add(key,X.reshape(-1,3),F,np.zeros((A.size,2)))
def wire(key,a,b,sag=.4,w=.014,n=22,bulbs=0,cols=('FF5A5A','5AC8FF','7AFF9A','FFD75E','FF8AE0')):
    a,b=np.array(a,float),np.array(b,float);t=np.linspace(0,1,n)[:,None];L=a+(b-a)*t;L[:,2]-=sag*4*(t*(1-t))[:,0]
    for p,q in zip(L[:-1],L[1:]):d=np.array([0,0,w]);e=np.cross(q-p,d);e=e/(np.linalg.norm(e)+1e-9)*w;quad(key,[p-d,q-d,q+d,p+d]);quad(key,[p-e,q-e,q+e,p+e])
    for i in range(bulbs):k=(i+.5)/bulbs;p=a+(b-a)*k;p[2]-=sag*4*k*(1-k)+.10;sph(('',cols[i%len(cols)],BG,0),p,.075,8,(1,1,1.35))
C_=lambda h,g=0.:('',h,g,0)
NIGHT=NAME.startswith('n_');WG,SGL,BG=(2.2,3.2,5.) if NIGHT else (.0,.0,.0)
def facade(s,y0,L,fl,wall,tint,near,shops=True,k=0,fx=7.0,fh=3.1):   # one house. s=-1 left side of the street, 1 right side
    x=s*fx;H0=3.7+fl*fh;n=(-s,0,0);r=np.random.default_rng(300+k);st=.030 if near<9 else .06 if near<22 else .14;tr=['F4ECE4','E6D8CC','C8B8B4','5A4A5E'][r.integers(4)]
    oy=y0 if s>0 else y0+L;uy=1 if s>0 else -1
    relief((wall,tint,0,{'brick':2.1,'plaster':3.6}[wall]),(x,y0,0),(0,1,0),(0,0,1),n,L,H0,st,.085 if wall=='brick' else .060,(k*1.7,k*.9));box(C_('2A2238'),(x+s*.12,y0,0),(x+s*9,y0+L,H0-.1))
    for z,d,h in((3.45,.20,.16),(H0-.10,.42,.22),(H0-.42,.26,.18)):box(C_(tr),(x-s*d,y0,z),(x+s*.1,y0+L,z+h))
    if k%2==0:
        for q in np.arange(y0+.2,y0+L-.1,.55):box(C_(tr),(x-s*.34,q,H0-.30),(x,q+.20,H0-.10))
    relief(('tiles','FFFFFF',0,2.4),(x-s*.45,y0,H0+.10),(0,1,0),(s*.80,0,.60),(-s*.6,0,.8),L,4.2,.10 if near<20 else .3,.12)
    nw=max(2,int(L/2.0));w=.98;dy=L/nw;sh=r.random()<.6;shc=['3E7A5E','4A6AA8','A84E46','6A5A8A'][r.integers(4)]
    for f in range(fl):
        z=3.7+f*fh+.55;hh=1.65
        for i in range(nw):
            c=y0+dy*(i+.5);lit=r.random()<(.55 if NIGHT else .0);t=r.integers(0,4) if lit else r.integers(4,8);X=x-s*.075;a,b=(c-w/2,c+w/2) if s>0 else (c+w/2,c-w/2)
            quad((f'win{t}','FFFFFF' if lit or not NIGHT else '6A78B0',WG if lit else 0,1),[(X,a,z),(X,b,z),(X,b,z+hh),(X,a,z+hh)] if s<0 else [(X,b,z),(X,a,z),(X,a,z+hh),(X,b,z+hh)])
            for q0,q1,z0,z1 in((-w/2-.09,-w/2,z-.06,z+hh+.06),(w/2,w/2+.09,z-.06,z+hh+.06),(-w/2-.09,w/2+.09,z+hh,z+hh+.10)):box(C_(tr),(x-s*.15,c+q0,z0),(x,c+q1,z1))
            box(C_(tr),(x-s*.26,c-w/2-.16,z-.14),(x,c+w/2+.16,z-.02))
            if r.random()<.4:box(C_(tr),(x-s*.24,c-w/2-.20,z+hh+.12),(x,c+w/2+.20,z+hh+.24))
            if sh:
                for d in(-1,1):
                    e=c+d*(w/2+.32);box(C_(shc),(x-s*.13,e-.21,z-.02),(x-s*.05,e+.21,z+hh+.02))
                    if near<16:[box(C_(shc),(x-s*.155,e-.16,z+.10+j*.19),(x-s*.13,e+.16,z+.17+j*.19)) for j in range(8)]
            u=r.random()
            if u<.26 and near<30:   # balcony
                box(C_(tr),(x-s*.95,c-.95,z-.30),(x,c+.95,z-.16));ir=C_('2C2440')
                for zz in(z+.62,z-.08):box(ir,(x-s*.95,c-.95,zz),(x-s*.90,c+.95,zz+.045));[box(ir,(x-s*.95,c+d*.95-.02,zz),(x,c+d*.95+.02,zz+.045)) for d in(-1,1)]
                for q in np.linspace(-.93,.93,12 if near<18 else 7):box(ir,(x-s*.94,c+q-.012,z-.16),(x-s*.915,c+q+.012,z+.64))
                [sph(C_(['4E9A56','E8604E','F2B84A'][j%3]),(x-s*.80,c-.6+j*.24,z+.02+.05*(j%2)),.15,8) for j in range(6)]
            elif u<.55 and near<30:
                box(C_('A85A3E'),(x-s*.34,c-.45,z-.02),(x-s*.10,c+.45,z+.17));[sph(C_(['5AA85E','4E9A56','F07A8A','FFD75E'][j%4]),(x-s*.24,c-.38+j*.11,z+.24+.05*(j%2)),.105,8) for j in range(8)]
    # ground floor: shop window, door, awning, sign
    dw=1.15;a,b=(y0+.45,y0+L-dw-.75);X=x-s*.10;q=lambda key,y_,y1,z0,z1,X:quad(key,[(X,y_,z0),(X,y1,z0),(X,y1,z1),(X,y_,z1)] if s<0 else [(X,y1,z0),(X,y_,z0),(X,y_,z1),(X,y1,z1)],[(0,0),((y1-y_)/5.4 if key[0][:4]=='shop' else 1,0),((y1-y_)/5.4 if key[0][:4]=='shop' else 1,1),(0,1)])
    fr=['3A2A4E','2E5A5A','7A3A3E','C8A45A'][k%4];q((f'shop{k%4}','FFFFFF' if NIGHT else 'D8D8E8',WG*1.15,1),a,b,.62,2.75,X)
    for y_ in np.linspace(a,b,4):box(C_(fr),(x-s*.22,y_-.055,.50),(x,y_+.055,2.88))
    box(C_(fr),(x-s*.26,a-.10,.36),(x,b+.10,.62));box(C_(fr),(x-s*.24,a-.10,2.75),(x,b+.10,2.92));box(C_('8A8098'),(x-s*.16,y0,0),(x,y0+L,.36))
    q((f'door{k%4}','FFFFFF',0,1),b+.42,b+.42+dw,.16,2.65,X);[box(C_(tr),(x-s*.20,b+.42+e-.06,.0),(x,b+.42+e+.06,2.80)) for e in(0,dw)];box(C_(tr),(x-s*.24,b+.30,2.65),(x,b+.55+dw,2.84));box(C_('8A8098'),(x-s*.55,b+.30,0),(x,b+.55+dw,.16))
    if k%3!=1:   # striped awning
        ac=['D8503E','3E8F8A','E0A03A','6A5AB0'][k%4];m=int((b-a+.4)/.42);e=(b-a+.4)/m
        for i in range(m):
            y_=a-.2+i*e;cc=C_(ac if i%2 else 'F6F0EA');quad(cc,[(x-s*.10,y_,3.35),(x-s*.10,y_+e,3.35),(x-s*1.25,y_+e,2.72),(x-s*1.25,y_,2.72)],nid=5000+k);quad(cc,[(x-s*1.25,y_,2.72),(x-s*1.25,y_+e,2.72),(x-s*1.25,y_+e,2.50),(x-s*1.25,y_+e/2,2.44)],nid=6000+k)
    sk=(f'sign{k%8}','FFFFFF',SGL,1)
    if k%3==1:box(C_('1E1830'),(x-s*.26,a+.2,2.98),(x,a+3.1,3.42+.32));q(sk,a+.25,a+3.05,3.0,3.72,x-s*.275)
    else:   # hanging sign that faces along the street
        y_=y0+L-.35;box(C_('1E1830'),(x-s*1.75,y_-.07,3.62),(x-s*.25,y_+.07,4.12));xx=sorted((x-s*1.72,x-s*.28));quad(sk,[(xx[0],y_-.085,3.65),(xx[1],y_-.085,3.65),(xx[1],y_-.085,4.09),(xx[0],y_-.085,4.09)]);box(C_('1E1830'),(x-s*1.0,y_-.02,4.12),(x-s*.96,y_+.02,4.4))
    return H0
def lamp(x,y,s=1):
    k=C_('2A2440');cyl(k,(x,y,0),.13,.5,2,14,.08);cyl(k,(x,y,.5),.05,4.0,2,10);cyl(k,(x,y,4.5),.14,.08,2,14,.20);cyl(C_('FFE6A8' if NIGHT else 'F6F0E0',9. if NIGHT else 0),(x,y,4.58),.17,.42,2,14,.22);cyl(k,(x,y,5.0),.27,.16,2,14,.03)
def car(x,y,c,d=1,s=1.):   # rounded old saloon, long side along y
    pr=[(-2.15,.42),(-2.2,.62),(-2.1,.84),(-1.6,.95),(-1.15,1.00),(-.72,1.38),(-.30,1.52),(.35,1.52),(.80,1.36),(1.15,1.02),(1.8,.94),(2.12,.80),(2.2,.60),(2.12,.40)]
    pr=np.array(pr);t=np.linspace(0,len(pr)-1,60);from numpy import interp;from_=np.arange(len(pr));Y=interp(t,from_,pr[:,0]);Z=interp(t,from_,pr[:,1]);kz=np.ones(7)/7;Y[3:-3]=np.convolve(Y,kz,'valid');Z[3:-3]=np.convolve(Z,kz,'valid')
    xs=[(-.86,.0),(-.84,.55),(-.76,.85),(-.55,1.),(0,1.03),(.55,1.),(.76,.85),(.84,.55),(.86,.0)];V=[]
    for q,z in zip(Y,Z):
        nar=1-.20*np.clip((z-1.0)/.5,0,1)
        for u,w in xs:V.append((x+u*nar*s,y+d*q*s,(.36+(z-.36)*w)*s))
    m=len(xs);F=[[i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j] for i in range(59) for j in range(m-1)];add(C_(c),V,F,np.zeros((len(V),2)));kk=C_('17142A')
    for sx in(-1,1):
        for w in(-1.32,1.35):cyl(kk,(x+sx*.74*s-(.12*s if sx<0 else 0)+(.0),y+d*w*s,.33*s),.33*s,.14*s,0,22);cyl(C_('D8D4E4'),(x+sx*(.89)*s-.01,y+d*w*s,.33*s),.17*s,.02*s*sx,0,16)
        X=x+sx*.70*s
        for a,b in((-.92,-.12),(-.02,.78)):
            p=[(x+sx*.835*s,y+d*a*s,1.0*s),(x+sx*.835*s,y+d*b*s,1.0*s),(x+sx*.73*s,y+d*(b*.80+.02)*s,1.36*s),(x+sx*.73*s,y+d*(a*.72)*s,1.36*s)];quad(C_('9AC4E0' if not NIGHT else '4A5A9A'),p)
        box(C_('E8E4F2'),(x+sx*.845*s,y-1.9*s,.66*s),(x+sx*.875*s,y+1.9*s,.70*s))
        sph(C_('FFF4C8',6. if NIGHT else 0),(x+sx*.58*s,y+d*2.14*s,.66*s),.13*s,10);box(C_('FF4A4A',2. if NIGHT else 0),(x+sx*.70*s,y-d*2.17*s,.60*s),(x+sx*.50*s,y-d*2.22*s,.74*s))
    [box(C_('E8E4F2'),(x-.84*s,y+d*q*s-.05,.38*s),(x+.84*s,y+d*q*s+.05,.50*s)) for q in(-2.2,2.2)]
def towers(y,n=26,dx=15,seed=5,zb=0):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=(i-n/2)*dx+r.uniform(-4,4);w=r.uniform(9,15);h=r.uniform(26,88);yy=y+r.uniform(0,60);k=int(r.integers(6));key=(f'tower{k}','FFFFFF',.9 if NIGHT else 0,1)
        def side(a,b,z0,z1,wd):u=wd/10;v=(z1-z0)/36;quad(key,[(*a,z0),(*b,z0),(*b,z1),(*a,z1)],[(0,0),(round(u*10)/10,0),(round(u*10)/10,v),(0,v)])
        for q,z0,z1 in((1,zb,h*.7),(.72,h*.7,h)) if i%3==0 else ((1,zb,h),):
            a=w/2*q;side((x-a,yy-a),(x+a,yy-a),z0,z1,w);side((x+a,yy-a),(x+a,yy+a),z0,z1,w);side((x-a,yy+a),(x-a,yy-a),z0,z1,w);box(C_('2A2A5A' if NIGHT else '8A94C0'),(x-a-.3,yy-a-.3,z1),(x+a+.3,yy+a+.3,z1+.8))
        cyl(C_('3A3A6A'),(x,yy,h),.25,7,2,6);sph(C_('FF4A5A',6 if NIGHT else 0),(x,yy,h+7),.5,8)
def street(cx=0,n=9):
    WL=[('plaster','F2C88A'),('brick','FFFFFF'),('plaster','E89A84'),('plaster','A8C8D8'),('plaster','F0E0C0'),('brick','E8C0B0'),('plaster','C8A8D0'),('plaster','E8B070')];k=0
    for s in(-1,1):
        y=-9.
        for i in range(n):
            L=[8.2,6.6,9.4,7.4][(i+(s>0))%4];w=WL[(k*3+(s>0))%8];near=abs(y+L/2-cx)-L/2;H_=facade(s,y,L,[3,4,3,5][(i*3+(s>0))%4],*w,max(0,near),k=k+(s>0)*2);y+=L+.02;k+=1
    # road: raised cobbles, tram rails, kerbs and slabs.  finest close to the lens
    for y0,y1,st in((-6,9,.020),(9,22,.045),(22,72,.2)):
        relief(('cobble','FFFFFF',0,1.9),(-4.6,y0,0),(1,0,0),(0,1,0),(0,0,1),9.2,y1-y0,st,.075,(0,y0))
        for s in(-1,1):relief(('slab','FFFFFF',0,2.7),(-7 if s<0 else 4.85,y0,.15),(1,0,0),(0,1,0),(0,0,1),2.15,y1-y0,max(st,.03),.040,(s*1.3,y0));box(C_('A8A0B4'),(s*4.6,y0,-.1),(s*4.87,y1,.175))
    for x in(-.85,.85):box(C_('4A4660'),(x-.10,-6,-.05),(x+.10,72,.035));box(C_('B8B4CC'),(x-.055,-6,0),(x+.055,72,.046))
    for y in(4,14,25,38,52):[lamp(s*5.15,y+(s>0)*3.2) for s in(-1,1)]
    for i,y in enumerate((3.5,9,15,22,30,40)):wire(C_('17142A'),(-7,y,7.2+i%2*.5),(7,y+1.6,7.4),1.0,bulbs=17)
    [wire(C_('17142A'),(x,-6,6.6),(x,72,6.6),.0,.010,8) for x in(-.85,.85)]
    for x,y,c,d in((-3.55,13.5,'3E8FA8',-1),(3.6,19.5,'D8604E',1),(-3.55,26,'E8B84A',-1),(3.55,33,'7A6AC0',1)):car(x,y,c,d)
    for s,y in((-1,8.2),(1,11.6)):
        cyl(C_('3E6A5A'),(s*5.6,y,.15),.30,.95,2,16,.34);cyl(C_('2E4E46'),(s*5.6,y,1.1),.38,.10,2,16,.30)
    for s,y in((1,5.2),(-1,17)):[box(('wood','D8A878',0,1.6),(s*6.55,y,.55+0*j),(s*6.0,y+1.7,.63)) for j in(0,)];box(('wood','D8A878',0,1.6),(s*6.62,y,.80),(s*6.55,y+1.7,1.25));[box(C_('2A2440'),(s*6.6,y+q,.15),(s*6.05,y+q+.07,.56)) for q in(.15,1.45)]
    towers(105)
def yard():   # school wall of real brick, the famous window, a painted goal, a bin, a fence with trees behind
    st=.022;relief(('brick','FFFFFF',0,2.1),(-9,4,0),(1,0,0),(0,0,1),(0,-1,0),18,8.2,st,.085);relief(('slab','FFFFFF',0,2.7),(-14,-7,0),(1,0,0),(0,1,0),(0,0,1),30,11,.035,.05);box(C_('8A8098'),(-9,3.8,0),(9,4,.42));box(C_('F4ECE4'),(-9.1,3.72,5.0),(9.1,4,5.3))
    for i,x in enumerate((-6.6,-3.3,3.3,6.6,0)):
        for z,h in((1.55,2.1),(5.9,1.9)):
            t=[4,5,6,4,5][i];quad((f'win{t}','FFFFFF',0,1),[(x-.85,3.88,z),(x+.85,3.88,z),(x+.85,3.88,z+h),(x-.85,3.88,z+h)])
            for a,b,c,d in((-1.0,-.85,z-.1,z+h+.1),(.85,1.0,z-.1,z+h+.1),(-1.0,1.0,z+h,z+h+.18),(-1.12,1.12,z-.2,z-.03)):box(C_('F4ECE4'),(x+a,3.72,c),(x+b,4,d))
    for x in(-1.7,1.7):cyl(C_('5A6A8A'),(x,3.8,0),.07,8,2,10);[box(C_('5A6A8A'),(x-.11,3.72,z),(x+.11,3.9,z+.08)) for z in(1.2,3.4,6)]
    p=C_('F6F2EA');[box(p,(x-.05,3.90,.42),(x+.05,3.935,1.2)) for x in()]
    cyl(C_('3E8F6A'),(4.9,3.2,0),.36,1.0,2,18,.40);cyl(C_('2E6A50'),(4.9,3.2,1.0),.44,.10,2,18,.34);box(('wood','D8A878',0,1.6),(-6.4,2.9,.50),(-3.9,3.4,.58));[box(C_('3A3450'),(x,2.95,0),(x+.08,3.35,.5)) for x in(-6.2,-4.2)]
    [sph(C_(c),(x,3.62,.62),.34,12,(1.2,.8,1)) for x,c in((-8.4,'4E9A56'),(-7.7,'5EAA5E'),(7.6,'4E9A56'),(8.3,'5EAA5E'))]
    for x0,x1 in((-14,-9),(9,16)):
        for x in np.arange(x0,x1,.42):box(C_('3E6A8A'),(x,3.9,0),(x+.09,4,2.1))
        [box(C_('3E6A8A'),(x0,3.88,z),(x1,4,z+.09)) for z in(.35,1.8)]
    trees()
def trees():
    r=np.random.default_rng(4)
    for i in range(16):
        x,y=r.uniform(-26,26),r.uniform(9,24);cyl(C_('6A4A44'),(x,y,0),.28,3,2,10,.2);[sph(C_(['4E9A56','5EAA5E','3E8A52','7ABA5E'][j%4]),(x+r.uniform(-1.4,1.4),y+r.uniform(-.6,.6),3.6+r.uniform(0,2)),r.uniform(1.1,1.7),14) for j in range(6)]
def field():   # the other side of the yard, behind Inky
    box(C_('7ABA5E'),(-40,9.2,-.2),(40,60,-.02));relief(('slab','FFFFFF',0,2.7),(-14,-4,0),(1,0,0),(0,1,0),(0,0,1),28,13,.04,.05);[box(C_('3E6A8A'),(x,9,0),(x+.09,9.1,2.1)) for x in np.arange(-15,15,.42)];[box(C_('3E6A8A'),(-15,8.98,z),(15,9.12,z+.09)) for z in(.35,1.8)];trees()
    r=np.random.default_rng(8)
    for i in range(9):x=-22+i*5.4;h=r.uniform(6,12);facade(-1,0,.1,0,'brick','FFFFFF',99) if 0 else box((['plaster','brick'][i%2],['F2C88A','FFFFFF','E89A84','A8C8D8'][i%4],0,3.6),(x,30,0),(x+5.2,36,h));box(C_('B8553F'),(x-.2,29.7,h),(x+5.4,36,h+.5));[quad((f'win{4+(j+i)%4}','FFFFFF',0,1),[(x+.5+j*1.5,29.95,z),(x+1.5+j*1.5,29.95,z),(x+1.5+j*1.5,29.95,z+1.4),(x+.5+j*1.5,29.95,z+1.4)]) for j in range(3) for z in np.arange(1.4,h-1.6,2.6)]
def roofs():   # over the town
    WL=['F2C88A','FFFFFF','E89A84','A8C8D8','F0E0C0','C8A8D0','E8B070'];r=np.random.default_rng(21);k=0
    for iy in range(16):
        for ix in range(-15,16):
            x,y=ix*11.5+(3 if ix>=0 else -3),iy*13;h=r.uniform(8,17);w=9.6;d=8.5;t=WL[k%7];key=('plaster' if k%3 else 'brick',t,0,3.6);k+=1
            if abs(ix)<1 and iy<14 and ix==0:continue
            box(key,(x,y,0),(x+w,y+d,h));a=2.3;f=('tiles','FFFFFF',0,2.4)
            quad(f,[(x-.4,y-.4,h),(x+w+.4,y-.4,h),(x+w+.4,y+d/2,h+a),(x-.4,y+d/2,h+a)],[(0,0),(w/2.4,0),(w/2.4,2),(0,2)]);quad(f,[(x+w+.4,y+d+.4,h),(x-.4,y+d+.4,h),(x-.4,y+d/2,h+a),(x+w+.4,y+d/2,h+a)],[(0,0),(w/2.4,0),(w/2.4,2),(0,2)]);box(C_('9A5A4E'),(x+w*.7,y+d*.3,h+.6),(x+w*.7+.8,y+d*.3+.8,h+a+1.1))
            for j in range(5):
                for z in np.arange(1.6,h-1.4,2.9):quad((f'win{4+(j+k)%4}','FFFFFF',0,1),[(x+.6+j*1.8,y-.06,z),(x+1.7+j*1.8,y-.06,z),(x+1.7+j*1.8,y-.06,z+1.7),(x+.6+j*1.8,y-.06,z+1.7)])
    relief(('cobble','C8C0D0',0,9),(-190,-20,0),(1,0,0),(0,1,0),(0,0,1),380,260,4,.0);towers(225,34,14)
CAM=dict(   # where, looking at, lens, set, clock
 y_wide=((.2,-6.4,1.65),(.0,4,2.15),30,yard),y_mid=((-2.8,-3.0,1.75),(-1.2,4,2.1),34,yard),y_win=((.35,.6,2.5),(.0,4,2.62),40,yard),y_back=((0,-3.5,1.6),(0,9,2.2),36,field),
 n_wide=((.6,-4.6,1.45),(-.25,14,2.5),27,lambda:street(0)),n_low=((-2.6,-3.6,.42),(1.4,12,2.1),25,lambda:street(0)),n_left=((2.6,3.2,1.65),(-7,9.6,2.35),32,lambda:street(6,6)),n_right=((-2.2,2.2,1.6),(7,10.5,2.4),34,lambda:street(6,6)),
 d_up=((.0,-5.0,.55),(-.1,14,6.6),23,lambda:street(0)),d_foot=((-2.9,-3.4,.75),(.6,4.6,.45),32,lambda:street(0,6)),d_face=((-1.2,5.2,5.6),(7,9.0,6.2),30,lambda:street(6,6)),d_sky=((0,-46,34),(0,60,17),32,roofs))
loc,tgt,lens,build=CAM[NAME];T0=time.time();build()
for key,g in G.items():
    m=mat(key)[0];V=np.concatenate(g['V']);F=np.concatenate(g['F']);me=bpy.data.meshes.new('m');tri=F[:,2]==F[:,3];me.from_pydata(V.tolist(),[],[f[:3] if q else f for f,q in zip(F.tolist(),tri)]) if tri.any() else None
    if not tri.any():
        me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4));me.update(calc_edges=True)
        u=me.uv_layers.new(name='u');u.data.foreach_set('uv',np.concatenate(g['U']).ravel())
    a=me.attributes.new('nid','FLOAT','FACE');a.data.foreach_set('value',np.concatenate(g['I']));me.materials.append(m);o=bpy.data.objects.new('o',me);S.collection.objects.link(o);o['ground']=key[0] in('cobble','slab') and NIGHT
    if key[0] in('cobble','slab','brick','plaster','tiles'):me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
print('built',round(time.time()-T0,1),sum(len(m.polygons) for m in bpy.data.meshes),flush=True)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));S.collection.objects.link(cam);S.camera=cam;cam.data.lens=lens;cam.data.clip_end=900
def aim(l,t):cam.location=l;cam.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler();VL.update()
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bgn=w.node_tree.nodes['Background'];bgn.inputs[0].default_value=(*hexl('6A6AC8' if NIGHT else 'A8A0E8'),1);bgn.inputs[1].default_value=.42 if NIGHT else .62
sun=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN'));S.collection.objects.link(sun);sun.data.angle=.004;sun.data.energy=.55 if NIGHT else 3.6;sun.data.color=hexl('9AB0FF') if NIGHT else hexl('FFE2B0');az={'d':(-.30,-.62,.66),'n':(.5,-.6,.8),'y':(-.55,-.75,.70)}[NAME[0]];sun.rotation_euler=Vector(az).to_track_quat('Z','Y').to_euler()
def ov(kind):
    m=bpy.data.materials.new(kind);m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');g=t.nodes.new('ShaderNodeNewGeometry')
    if kind=='id':a=t.nodes.new('ShaderNodeAttribute');a.attribute_name='nid';t.links.new(a.outputs['Fac'],e.inputs[0])
    else:t.links.new(g.outputs['Position' if kind=='pos' else 'True Normal'],e.inputs[0])
    t.links.new(e.outputs[0],o.inputs[0]);return m
def shoot(w_,spp,flt=1.5,dn=False,emi=False):
    I=S.render.image_settings;S.render.resolution_x=w_;S.render.resolution_y=w_*9//16;S.render.resolution_percentage=100;S.cycles.samples=spp;S.cycles.use_denoising=dn;S.cycles.filter_width=flt;S.cycles.use_adaptive_sampling=False;I.file_format='OPEN_EXR';I.color_mode='RGB';I.color_depth='32';f=f'{P}/pl/_{NAME}.exr';S.render.filepath=f;b=bgn.inputs[1].default_value
    if emi:bgn.inputs[1].default_value=0
    bpy.ops.render.render(write_still=True);bgn.inputs[1].default_value=b;import OpenEXR,Imath;q=OpenEXR.InputFile(f);d=q.header()['dataWindow'];W_,H_=d.max.x+1,d.max.y+1;r=np.stack([np.frombuffer(q.channel(k,Imath.PixelType(Imath.PixelType.FLOAT)),np.float32).reshape(H_,W_) for k in q.header()['channels'] if k[-1] in 'RGB'],-1)[...,::-1];os.remove(f);return r   # channels come B,G,R
def link(mode):
    for m,o,E,D,L,g in MATS.values():m.node_tree.links.new((E if mode=='col' else (L if g else D)).outputs[0],o.inputs[0])
def beauty(w_,spp):link('col');c=shoot(w_,8,1.5,emi=True);link('lit');l=shoot(w_,spp,1.5,True);return c,l
aim(loc,tgt);c,l=beauty(W,SPP);print('beauty',round(time.time()-T0,1),flush=True)
geo=[]
for k in('id','pos','nrm'):VL.material_override=ov(k);geo.append(shoot(W*2,1,.05,emi=True))
VL.material_override=None;print('geo',round(time.time()-T0,1),flush=True)
rc=rl=np.zeros((2,2,3),np.float32)
if NIGHT:
    for o in S.objects:
        if o.get('ground'):o.hide_render=True
    aim((loc[0],loc[1],-loc[2]),(tgt[0],tgt[1],-tgt[2]));rc,rl=beauty(W//2,max(12,SPP//2));rc,rl=rc[::-1],rl[::-1]
np.savez(f'{P}/pl/{NAME}_raw.npz',c=c.astype(np.float16),l=l.astype(np.float16),i=geo[0][...,0].astype(np.float32),p=geo[1],n=geo[2].astype(np.float16),rc=rc.astype(np.float16),rl=rl.astype(np.float16),cam=np.array([*loc,*tgt,lens]));print('SET',NAME,round(time.time()-T0,1),flush=True)
