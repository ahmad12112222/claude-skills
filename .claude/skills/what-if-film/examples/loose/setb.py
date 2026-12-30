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
HALL=NAME.startswith('h_');NIGHT=NAME.startswith('n_');WG,SGL,BG=(2.2,3.2,5.) if NIGHT else (.0,.0,.0)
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
def plate(x,y,z,r=.17):cyl(C_('F6F2FF'),(x,y,z),r*.62,.018,2,28,r);cyl(C_('9AB0E0'),(x,y,z+.0185),r*.95,.001,2,28,r*.95);cyl(C_('FFFFFF'),(x,y,z+.0200),r*.86,.001,2,28,r*.86)
def kitchen():   # warm, small, lived in.  table for two
    st=.022;W_='F4ECE4';box(C_('F2CC8E'),(-6,4.2,0),(6,4.3,4.4));[box(C_('EEC07C'),(x,4.192,1.30),(x+.16,4.21,4.4)) for x in np.arange(-6,6,.48)];box(C_('E2A868'),(-6,4.188,0),(6,4.21,1.24));[box(C_('C88A52'),(x,4.180,.16),(x+.02,4.20,1.24)) for x in np.arange(-6,6,.40)];relief(('wood','D8A878',0,1.9),(-6,-5,0),(1,0,0),(0,1,0),(0,0,1),12,9.2,.03,.02);box(C_(W_),(-6,4.10,0),(6,4.2,.16));box(C_('8A5A4E'),(-6,4.14,1.24),(6,4.2,1.30))
    cu='4E8FA0'
    for i in range(5):   # base units
        x=-4.4+i*.78;box(C_(cu),(x,3.45,.10),(x+.76,4.2,.90));box(C_('3A7084'),(x+.07,3.425,.20),(x+.69,3.46,.80));box(C_('F2C14E'),(x+.60,3.39,.50),(x+.64,3.43,.66))
    box(C_('2A2238'),(-4.4,3.55,0),(-.50,4.2,.10));box(('wood','C08858',0,1.4),(-4.45,3.38,.90),(-.46,4.2,.97));box(C_('C8D0E0'),(-3.5,3.55,.965),(-2.7,4.0,.975));cyl(C_('8A94B0'),(-3.1,4.05,.97),.025,.34);box(C_('8A94B0'),(-3.12,3.78,1.29),(-3.08,4.07,1.32))
    for i in range(3):   # wall cupboards and an open shelf
        x=-4.4+i*.70;box(C_(cu),(x,3.82,1.95),(x+.68,4.2,2.85));box(C_('3A7084'),(x+.07,3.80,2.04),(x+.61,3.83,2.76));box(C_('F2C14E'),(x+.53,3.77,2.08),(x+.57,3.81,2.22))
    for z in(1.95,2.42):
        box(('wood','C08858',0,1.4),(-2.15,3.86,z),(-.55,4.2,z+.05))
        for j in range(6):cyl(C_(['E2604A','F2C14E','F6F2FF','5EAA8E','8A5AB0','4A6AB8'][(j+int(z*7))%6]),(-2.0+j*.25,4.02,z+.05),.075,.15+.05*(j%3),2,14)
    [cyl(C_(c),(x,3.8,.97),r,h,2,16) for x,r,h,c in((-1.9,.11,.24,'E2604A'),(-1.62,.09,.18,'F2C14E'),(-.85,.13,.05,'C8D0E0'))];box(C_('D0D4E4'),(-1.35,3.70,.97),(-1.02,3.92,1.20));box(C_('C88A4E'),(-1.28,3.76,1.20),(-1.09,3.80,1.27))
    quad(('win5','FFFFFF',0,1),[(.05,4.10,1.35),(1.55,4.10,1.35),(1.55,4.10,2.75),(.05,4.10,2.75)])
    for a,b in(((-.05,3.98,1.27),(1.65,4.2,1.36)),((-.05,4.02,2.74),(1.65,4.2,2.85)),((-.05,4.02,1.3),(.06,4.2,2.8)),((1.54,4.02,1.3),(1.65,4.2,2.8)),((.77,4.05,1.3),(.83,4.12,2.8))):box(C_(W_),a,b)
    for x in(-.12,1.42):[box(C_(['E2604A','F6E9D2'][j%2]),(x+j*.05,3.93+.02*(j%2),1.25),(x+.05+j*.05,3.97+.02*(j%2),2.92)) for j in range(6)]
    [sph(C_(['5AA85E','4E9A56','F07A8A'][j%3]),(.35+j*.11,3.95,1.50+.05*(j%2)),.10,10) for j in range(5)];box(C_('A85A3E'),(.28,3.86,1.36),(.88,4.04,1.48))
    box(C_('F0EDF8'),(2.35,3.42,.05),(3.35,4.2,2.15));box(C_('B8B4D0'),(2.33,3.405,1.38),(3.37,3.43,1.41));[box(C_('8A94B0'),(2.45,3.35,z),(2.49,3.42,z+.36)) for z in(.92,1.50)]
    for x,z,w,h,c in((2.62,1.62,.22,.28,'F2C14E'),(2.95,1.72,.26,.20,'F6B0B8'),(2.72,1.02,.30,.22,'A8D8C0'),(3.08,.95,.18,.26,'F6F2FF')):box(C_(c),(x,3.395,z),(x+w,3.42,z+h));box(C_('E2364C'),(x+w/2-.02,3.38,z+h-.03),(x+w/2+.02,3.40,z+h+.01))
    cyl(C_('2C2440'),(1.98,4.12,2.62),.27,.06,1,40);cyl(C_('F2C14E'),(1.98,4.105,2.62),.255,.02,1,40);cyl(C_('FFFDF6'),(1.98,4.095,2.62),.215,.02,1,40)
    for i in range(12):a=i*math.pi/6;sph(C_('2C2440'),(1.98+.175*math.sin(a),4.085,2.62+.175*math.cos(a)),.016,8)
    for a,L,w in((7/12*2*math.pi,.10,.013),(.0,.155,.009)):d=np.array([math.sin(a),0,math.cos(a)]);p=np.array([1.98,4.075,2.62]);e=np.array([d[2],0,-d[0]])*w;quad(C_('2C2440'),[p-e,p+e,p+d*L+e*.4,p+d*L-e*.4])
    for x in(4.0,):box(C_('8A3E54'),(x,4.05,0),(x+1.1,4.15,2.35))
    cyl(C_('2C2440'),(0,1.35,2.55),.012,2.2);cyl(C_('E2604A'),(0,1.35,2.35),.30,.22,2,28,.07);sph(C_('FFF2C0',1.2),(0,1.35,2.36),.085,12)
    box(('wood','E0A468',0,1.5),(-1.35,.75,.70),(1.35,1.85,.76));box(C_('8A5236'),(-1.27,.83,.62),(1.27,1.77,.70));[box(C_('8A5236'),(x,y,0),(x+.08,y+.08,.64)) for x in(-1.25,1.17) for y in(.85,1.67)]
    plate(-.72,1.22,.76);plate(.72,1.22,.76)
    for s in(-1,1):
        x=s*.72
        for d,c in((-.25,'C8D0E0'),(.25,'C8D0E0')):box(C_(c),(x+d-.012,1.08,.762),(x+d+.012,1.36,.770))
        cyl(C_(['E2604A','3E8F8A'][s>0]),(x+s*.30,1.52,.76),.052,.11,2,18)
    cyl(C_('8A5236'),(0,1.40,.76),.20,.02,2,28);cyl(C_('F6B0B8'),(0,1.40,.78),.165,.12,2,32);cyl(C_('FFF6F0'),(0,1.40,.90),.172,.025,2,32,.165);[sph(C_('E2364C'),(.13*math.cos(a),1.40+.13*math.sin(a),.935),.020,8) for a in np.linspace(0,6.28,8,endpoint=False)];cyl(C_('5AC8FF'),(0,1.40,.92),.010,.10);sph(C_('FFD75E',1.4),(0,1.40,1.04),.018,8,(1,1,1.7))
    for x,c in((-.72,'E2604A'),(.72,'3E8F8A')):   # two chairs pushed back
        box(C_(c),(x-.24,.10,.42),(x+.24,.52,.47));[box(C_('8A5236'),(x+a,b,0),(x+a+.045,b+.045,.42)) for a in(-.23,.185) for b in(.11,.46)]
def frontdoor():   # number twelve, door open, warm hall behind
    st=.02;br=('brick','FFFFFF',0,2.1);W_='F4ECE4'
    relief(br,(-7,2,0),(1,0,0),(0,0,1),(0,-1,0),6.38,5.4,st,.085);relief(br,(.62,2,0),(1,0,0),(0,0,1),(0,-1,0),6.38,5.4,st,.085,(7.62,0));relief(br,(-.62,2,2.32),(1,0,0),(0,0,1),(0,-1,0),1.24,3.1,st,.085,(6.38,2.32));relief(('slab','FFFFFF',0,2.7),(-8,-6,0),(1,0,0),(0,1,0),(0,0,1),16,8,.03,.05)
    box(C_(W_),(-.80,1.84,0),(-.60,2.2,2.42));box(C_(W_),(.60,1.84,0),(.80,2.2,2.42));box(C_(W_),(-.92,1.78,2.40),(.92,2.2,2.60));box(C_('C8B8B4'),(-.95,1.30,0),(.95,2.1,.15));box(C_('8A5A3A'),(-.45,1.40,.15),(.45,1.78,.17))
    box(('wood','D8A878',0,1.6),(-1.4,2.0,.10),(1.4,6.4,.15));quad(C_('F6D49A',.80),[(-1.4,6.0,.15),(1.4,6.0,.15),(1.4,6.0,3.2),(-1.4,6.0,3.2)]);quad(C_('E8BC80',.70),[(-1.1,2.1,.15),(-1.1,6.0,.15),(-1.1,6.0,3.2),(-1.1,2.1,3.2)]);quad(C_('E8BC80',.70),[(1.1,6.0,.15),(1.1,2.1,.15),(1.1,2.1,3.2),(1.1,6.0,3.2)])
    box(C_('2E7A72'),(.56,2.05,.15),(.63,3.15,2.32));[box(C_('246058'),(.545,2.18+j*.50,z),(.565,2.55+j*.50,z+.75)) for j in(0,1) for z in(.35,1.35)];sph(C_('F2C14E',.6),(.52,3.02,1.15),.045,12)
    for x,z,w,h,c in((-.42,1.62,.34,.44,'5AA8C8'),(.05,1.74,.28,.34,'F07A8A')):box(C_('8A5236',.8),(x-.04,5.94,z-.04),(x+w+.04,5.98,z+h+.04));box(C_(c,.8),(x,5.92,z),(x+w,5.95,z+h))
    [box(C_('8A5236',.8),(-1.08,3.0+i*.34,.15+i*.19),(-.42,3.34+i*.34,.34+i*.19)) for i in range(8)]
    for x in(-2.65,2.65):
        quad(('win5' if x<0 else 'win6','FFFFFF',0,1),[(x-.8,1.90,1.0),(x+.8,1.90,1.0),(x+.8,1.90,2.55),(x-.8,1.90,2.55)])
        for a,b in(((x-.92,1.80,.86),(x+.92,2.1,1.0)),((x-.92,1.80,2.55),(x+.92,2.1,2.70)),((x-.92,1.84,.9),(x-.8,2.1,2.6)),((x+.8,1.84,.9),(x+.92,2.1,2.6)),((x-.03,1.86,1.),(x+.03,1.95,2.55))):box(C_(W_),a,b)
        box(C_('A85A3E'),(x-.7,1.55,.88),(x+.7,1.80,1.06));[sph(C_(['5AA85E','F07A8A','4E9A56','FFD75E'][j%4]),(x-.6+j*.13,1.66,1.12+.05*(j%2)),.11,10) for j in range(10)]
    cyl(C_('5A6A8A'),(-4.2,1.86,0),.07,5.4,2,12)
    for x in(-1.25,1.25):cyl(C_('C8694A'),(x,1.62,0),.17,.36,2,20,.22);[sph(C_(['4E9A56','5EAA5E'][j%2]),(x+.10*math.cos(j*1.3),1.62+.10*math.sin(j*1.3),.50+.10*j),.20-.02*j,12) for j in range(6)]
    box(C_('2C2440'),(1.02,1.70,1.92),(1.18,1.90,2.22));box(C_('FFE6A0',1.),(1.045,1.685,1.96),(1.155,1.75,2.17));box(C_('F2C14E'),(-1.12,1.90,1.62),(-.96,1.93,1.84))
def hallway():   # lockers down both sides, high windows on the left throwing hard bars of sun, a floor you can see yourself in
    A_,B_=('','F2E6D0',0,.001),('','B8C4D8',0,.001);y0,y1,X=-6.0,24.0,2.5
    for i in range(8):
        for j in range(47):x=-X+i*.64;y=y0+j*.64;quad(A_ if (i+j)%2 else B_,[(x,y,0),(min(x+.64,X),y,0),(min(x+.64,X),y+.64,0),(x,y+.64,0)],nid=7)
    lk=[('2E8FA6','23708A'),('F0B03E','CC8A2A')]
    for sd in(-1,1):
        x=sd*2.05;w=sd*X;box(C_('3A3458'),(x+sd*.04,y0,0),(w,y1,.12));box(C_('F6F0E4'),(w-sd*.02,y0,2.12),(w+sd*.0,y1,2.16))
        gaps=[(5.2,6.5),(13.6,14.9)] if sd>0 else [(9.4,10.7),(18.,19.3)]
        n=0;y=y0
        while y<y1-.4:
            g=[q for q in gaps if q[0]-.42<y<q[1]]
            if g:y=g[0][1];continue
            c,d=lk[0] if (n//8)%3!=2 else lk[1];a=(x,y,.12);box(C_(c),(x,y+.006,.12),(w,y+.414,2.08));box(C_(d),(x-sd*.012,y+.035,.17),(x,y+.385,2.03))
            for k in range(4):
                for z0 in(1.78,.30):box(C_('1E3A54' if c==lk[0][0] else '7A4A1E'),(x-sd*.016,y+.10,z0+k*.045),(x-sd*.010,y+.32,z0+k*.045+.016))
            box(C_('E8ECF8'),(x-sd*.040,y+.045,1.02),(x-sd*.010,y+.085,1.20));box(C_('FFF6E0'),(x-sd*.018,y+.15,1.56),(x-sd*.010,y+.27,1.62));n+=1;y+=.42
        for g0,g1 in gaps:   # classroom doors, set back, with a glass panel
            box(C_('E8DCC8'),(w-sd*.05,g0-.02,0),(w,g1,2.35));box(('wood','D89A5E',0,1.4),(w-sd*.10,g0+.12,0),(w-sd*.05,g1-.12,2.10));box(C_('A8DCF0'),(w-sd*.115,g0+.42,1.15),(w-sd*.10,g1-.42,1.85));box(C_('F2C14E'),(w-sd*.16,g0+.20,1.0),(w-sd*.10,g0+.30,1.06));box(C_('3A3458'),(w-sd*.12,g0+.12,.0),(w-sd*.10,g1-.12,.22))
        if sd>0:box(C_('F6E2B8'),(w,y0,2.12),(w+.12,y1,3.35));box(C_('E2604A'),(w-.015,y0,2.60),(w,y1,2.72))
        else:
            box(C_('F6E2B8'),(w-.12,y0,2.12),(w,y1,2.32));box(C_('F6E2B8'),(w-.12,y0,3.16),(w,y1,3.35))
            for y in np.arange(y0,y1,1.9):
                box(C_('F6E2B8'),(w-.12,y,2.32),(w,y+.42,3.16));box(C_('FFFFFF'),(w-.02,y+1.13,2.32),(w+.03,y+1.19,3.16));box(C_('FFFFFF'),(w-.02,y+.42,2.70),(w+.03,y+1.9,2.75));box(C_('FFFFFF'),(w-.02,y+.36,2.28),(w+.06,y+1.96,2.34))
    for j,(y,k,z,r) in enumerate(((1.2,0,2.20,0),(3.1,2,2.24,0),(8.6,1,2.2,0),(11.2,3,2.22,0),(16.8,0,2.2,0))):
        h=.72 if j else .84;quad((f'h_p{k}','FFFFFF',0,1),[(2.470,y+h*.75,z+.30),(2.470,y,z+.30),(2.470,y,z+.30+h),(2.470,y+h*.75,z+.30+h)])
    ce=C_('EDE6F4');box(ce,(-X-.2,y0,3.35),(X+.2,y1,3.45))
    for y in np.arange(y0+.6,y1,1.2):box(C_('C4B8D8'),(-X,y,3.335),(X,y+.02,3.351))
    for x in(-1.25,0,1.25):box(C_('C4B8D8'),(x,y0,3.335),(x+.02,y1,3.351))
    for y in np.arange(-3.,y1,3.6):box(C_('FFFFF4',5.),(-.62,y,3.30),(.62,y+1.15,3.345));box(C_('8A80A8'),(-.67,y-.04,3.31),(.67,y+1.19,3.349))
    box(C_('F6E2B8'),(-X,y1,0),(X,y1+.2,3.35));box(C_('8A3E54'),(-1.15,y1-.12,0),(1.15,y1,2.45))
    for a in(-1.02,.06):box(C_('FFF6D8',2.),(a,y1-.15,.25),(a+.96,y1-.12,2.28));[box(C_('8A3E54'),(a,y1-.17,z),(a+.96,y1-.14,z+.07)) for z in(1.0,1.65)]
    box(C_('3EB87A',1.6),(-.40,y1-.16,2.62),(.40,y1-.05,2.86))
    quad(('h_banner','FFFFFF',0,1),[(-1.75,6.9,2.48),(1.75,6.9,2.48),(1.75,6.9,3.13),(-1.75,6.9,3.13)]);[cyl(C_('3A3458'),(x,6.9,3.1),.012,.25,2,8) for x in(-1.7,1.7)]
    cyl(C_('3E4A78'),(-1.72,4.35,0),.21,.72,2,20,.25);cyl(C_('2A3258'),(-1.72,4.35,.72),.265,.08,2,20,.20)
    for x,y,a,c in((.9,2.6,.3,'FFFFFF'),(.5,3.3,1.1,'FFF2C0'),(-.8,5.2,.7,'FFFFFF'),(1.4,6.6,2.,'FFFFFF')):   # dropped homework
        u=np.array([math.cos(a),math.sin(a),0]);v=np.array([-u[1],u[0],0]);p=np.array([x,y,.006]);quad(C_(c),[p,p+u*.21,p+u*.21+v*.29,p+v*.29])
def ring(cx,cy,z,w,post=('E2364C','F6F2FF','3E6AB8','F6F2FF'),mat_='D8DCEC',ap='26305E'):
    box(C_(ap),(cx-w,cy-w,0),(cx+w,cy+w,z-.05));box(C_(mat_),(cx-w-.06,cy-w-.06,z-.05),(cx+w+.06,cy+w+.06,z));q=w-.30
    for (a,b),c in zip(((-q,-q),(q,-q),(q,q),(-q,q)),post):
        cyl(C_('8A94B0'),(cx+a,cy+b,z),.055,1.42,2,12)
        for k in(.42,.80,1.18):sph(C_(c),(cx+a*.985,cy+b*.985,z+k),.105,10,(1,1,1.1))
    for k,c in((.42,'F6F2FF'),(.80,'E2364C'),(1.18,'F6F2FF')):
        for a,b in(((-q,-q),(q,-q)),((q,-q),(q,q)),((q,q),(-q,q)),((-q,q),(-q,-q))):wire(C_(c),(cx+a[0],cy+a[1],z+k),(cx+b[0],cy+b[1],z+k),.03,.020,10)
def bag(x,y,z,c,h=1.05,r=.19):cyl(C_(c),(x,y,z),r,h,2,24);cyl(C_('F6F2FF'),(x,y,z+h*.62),r+.004,.10,2,24);sph(C_(c),(x,y,z),r,14,(1,1,.35));sph(C_(c),(x,y,z+h),r,14,(1,1,.30));[wire(C_('8A94B0'),(x+a,y,z+h),(x,y,z+h+.42),0,.012,3) for a in(-.13,.13)];wire(C_('8A94B0'),(x,y,z+h+.42),(x,y,4.3),0,.014,3)
def gym():   # old boxing club: brick, high windows, a ring, bags on chains
    F_=('wood','C89060',0,2.0);relief(F_,(-6,-6,0),(1,0,0),(0,1,0),(0,0,1),12,15,.05,.012);st=.03;br=('brick','E8B8A0',0,2.1)
    relief(br,(-6,8.5,0),(1,0,0),(0,0,1),(0,-1,0),12,4.6,st,.07);relief(br,(6,8.6,0),(0,-1,0),(0,0,1),(-1,0,0),14.6,4.6,st,.07)
    for y in np.arange(-6,8.6,2.6):   # left wall in pieces round tall windows
        relief(br,(-6,y,0),(0,1,0),(0,0,1),(1,0,0),2.6,1.7,st,.07,(y,0));relief(br,(-6,y,1.7),(0,1,0),(0,0,1),(1,0,0),.8,2.9,st,.07,(y,1.7));box(C_('3A3458'),(-6.05,y+1.66,1.7),(-5.94,y+1.74,4.4));[box(C_('3A3458'),(-6.05,y+.8,z),(-5.94,y+2.6,z+.06)) for z in(1.7,2.55,3.4,4.36)]
    box(C_('8E86A8'),(-6,8.40,0),(6,8.5,.22));box(C_('EDE6F4'),(-6.2,-6,4.6),(6.2,8.7,4.7));[box(C_('C4B8D8'),(-6,y,4.25),(6,y+.18,4.6)) for y in np.arange(-5,8.5,2.2)]
    ring(1.5,4.7,.75,2.5);[bag(x,y,.75,c) for x,y,c in((-4.6,5.6,'A8283E'),(-3.7,3.9,'2E3866'),(-4.7,2.2,'A8283E'))];[bag(4.9,y,.85,c) for y,c in((.9,'2E3866'),)]
    quad(('s_gym','FFFFFF',0,1),[(-1.7,8.36,3.25),(2.9,8.36,3.25),(2.9,8.36,4.2),(-1.7,8.36,4.2)]);[quad((f's_f{i%2}','FFFFFF',0,1),[(x,8.38,1.75),(x+.95,8.38,1.75),(x+.95,8.38,3.0),(x,8.38,3.0)]) for i,x in enumerate((-5.4,-4.1,3.6,4.8))]
    box(('wood','B8784A',0,1.5),(-5.5,7.4,.42),(-2.9,7.9,.50));[box(C_('3A3458'),(x,7.45,0),(x+.07,7.85,.42)) for x in(-5.3,-3.2)]
    for i,x in enumerate((-5.1,-4.5,-3.6)):sph(C_(['E2364C','3E6AB8','E2364C'][i]),(x,7.62,.62),.13,12,(1.2,1,.95))
    cyl(C_('8A94B0'),(-2.2,2.0,0),.17,.34,2,18,.20);box(C_('F6F2FF'),(-2.12,1.80,.33),(-1.95,2.2,.36))
def site():   # a tower block half knocked down, crane and ball, rubble
    relief(('slab','E8C8A0',0,5.5),(-40,-8,0),(1,0,0),(0,1,0),(0,0,1),80,46,.12,.30);r=np.random.default_rng(6);co='C8B8B4';WC=['F2C88A','A8C8D8','E89A84','C8DCA8','F0E0C0']
    for fl in range(9):   # the block, floors open like a doll's house where the ball has been
        z=fl*2.8;xe=11-max(0,fl-2)*1.45-(fl%2)*.7;box(C_('D8CCD0'),(-9,17,z),(xe,26,z+.32))
        x=-9;i=0
        while x<xe-1.2:
            op=x>xe-5.2-(fl%3)*.8;w=2.6
            if op:box(C_(WC[(fl*3+i)%5]),(x,21.8,z+.32),(min(x+w,xe),22,z+2.8));box(C_('B8A8B0'),(x,17.2,z+.32),(x+.16,22,z+2.8));[box(C_(c),(x+a,20.6,z+.32),(x+a+b,21.6,z+.32+h)) for a,b,h,c in(((.4,1.1,.8,'8A5AB0'),) if (i+fl)%2 else ((.7,.8,1.5,'8A5236'),)) if x+a+b<xe]
            else:box(('plaster','DCC8C0',0,3.6),(x,17,z+.32),(x+w,17.3,z+2.8));quad((f'win{4+(i+fl)%4}','FFFFFF',0,1),[(x+.6,16.95,z+1.0),(x+2.0,16.95,z+1.0),(x+2.0,16.95,z+2.4),(x+.6,16.95,z+2.4)])
            x+=w;i+=1
        [wire(C_('8A4A3A'),(xe-.2,17+j*1.7,z+.16),(xe+r.uniform(.4,1.1),17+j*1.7,z+r.uniform(-.5,.4)),0,.03,4) for j in range(5)]
    for i in range(150):   # rubble heap
        a=r.uniform(-4,15);y=r.uniform(9.5,16.5);h=max(.1,2.3*math.exp(-((a-8)/4.2)**2)*(y-8)/7);s_=r.uniform(.18,.75);z=r.uniform(0,h);c=np.array([a,y,z]);R=np.linalg.qr(r.normal(size=(3,3)))[0];q=np.array([[x,y_,z_] for x in(-1,1) for y_ in(-1,1) for z_ in(-1,1)])*np.array([1,.8,.5])*s_*.6@R.T+c
        add(C_([co,'D8CCD0','B8554A','A89AA8'][i%4]),q,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],np.zeros((8,2)))
    ye='F2B03E';box(C_('3A3458'),(-13.5,10.2,0),(-8.7,14.2,1.1));box(C_(ye),(-13,10.6,1.1),(-9.2,13.8,3.2));box(C_('A8DCF0'),(-10.8,10.52,1.9),(-9.4,10.62,3.0))   # crane
    A0,A1=np.array([-10.,12,3.]),np.array([1.6,13.2,17.])
    for d in((-.35,0),(.35,0),(0,.5)):wire(C_(ye),A0+[d[0],d[1],0],A1+[d[0]*.3,d[1]*.3,0],0,.085,3)
    for k in np.linspace(.04,.96,17):p=A0+(A1-A0)*k;q=A0+(A1-A0)*min(1,k+.055);wire(C_(ye),p+[-.35*(1-k*.7),0,0],q+[.35*(1-k*.7),0,0],0,.05,3);wire(C_(ye),p+[.35*(1-k*.7),0,0],q+[-.35*(1-k*.7),0,0],0,.05,3)
    wire(C_('3A3458'),A1,(3.2,12.4,6.2),0,.05,3);sph(C_('4A4666'),(3.2,12.4,5.2),1.05,26);cyl(C_('3A3458'),(3.2,12.4,6.1),.24,.35,2,14)
    for x in np.arange(-14,16,2.4):   # hoarding
        if -3<x<4:continue
        box(C_(['F2B03E','F6F2FF'][int(x*10)%2]),(x,8.3,0),(x+2.3,8.4,1.15));box(C_('3A3458'),(x+.1,8.25,0),(x+.2,8.45,1.4))
    for x,y in((-4.2,6.0),(4.6,6.6)):cyl(C_('F07A2E'),(x,y,0),.20,.62,2,18,.05);cyl(C_('F6F2FF'),(x,y,.22),.155,.12,2,18,.125)
    for i in range(9):x=-34+i*8.5;box(('plaster',WC[i%5],0,3.6),(x,44,0),(x+7,50,r.uniform(6,14)))
def arena():   # the big night: ring under hard lights, stands packed to the roof
    relief(('slab','8A7AC0',0,3.2),(-24,-9,0),(1,0,0),(0,1,0),(0,0,1),48,40,.08,.03);ring(0,6.2,1.0,4.6,('E2364C','F2C14E','3E6AB8','F2C14E'),'C8C4E4','3A1E5A');r=np.random.default_rng(9)
    quad(('s_aren','FFFFFF',1.6,1),[(-3.4,1.52,.12),(3.4,1.52,.12),(3.4,1.52,.86),(-3.4,1.52,.86)])
    SKC=['F2C8A8','DBA37C','9C6648','6E4434'];CC=['E2604A','F2C14E','3E8F8A','8A5AB0','F6F2FF','4A6AB8','F06AA8','5EAA5E']
    def fan(x,y,z,s=1.):c=CC[r.integers(8)];sph(C_(c),(x,y,z+.36),.27*s,8,(1,.75,1.35));sph(C_(SKC[r.integers(4)]),(x,y-.03,z+.90),.165*s,8);sph(C_(['2E2230','6A3E2A','EACB74','1C1626'][r.integers(4)]),(x,y+.035,z+.95),.170*s,8);[sph(C_(c),(x+q*.30,y-.05,z+.75+.18*k),.075,6,(1,1,1.7)) for q in(-1,1) for k in range(3)] if r.random()<.35 else None
    for i in range(11):
        z=.5+i*.72;y=15.+i*1.05;box(C_('4A3A7E'),(-24,y,0),(24,y+1.05,z));[fan(x+r.uniform(-.12,.12),y+.45,z) for x in np.arange(-19,19.5,.92) if r.random()<.93]
    for sd in(-1,1):
        for i in range(8):
            z=.5+i*.72;x=sd*(10.+i*1.05);box(C_('4A3A7E'),(x,-6,0),(x+sd*1.05,15,z));[fan(x+sd*.45,y+r.uniform(-.1,.1),z) for y in np.arange(0,15,1.0) if r.random()<.9]
    for y in(3.,9.2):box(C_('2A2448'),(-9,y,10.2),(9,y+.3,10.6));[cyl(C_('FFF6D8',95.),(x,y+.15,9.98),.46,.10,2,20) for x in np.arange(-7.5,8,2.5)]
    box(C_('1E1838'),(-3.6,14.3,8.2),(3.6,14.7,11.2));quad(('s_aren','FFFFFF',2.4,1),[(-3.4,14.28,9.0),(3.4,14.28,9.0),(3.4,14.28,10.3),(-3.4,14.28,10.3)])
    for x,c in((-8.6,'E2364C'),(8.6,'3E6AB8')):box(C_(c,1.5),(x-.12,13.9,1),(x+.12,14.1,9))
def field2(key,x0,x1,y0,y1,nx,ny,f,sc=6.):
    X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny));Z=f(X,Y);i=np.arange(nx*ny).reshape(ny,nx);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);add(key,np.stack([X,Y,Z],-1).reshape(-1,3),F,np.stack([X/sc,Y/sc],-1).reshape(-1,2))
def ridge(X,Y,seed,k):   # sharp folded rock
    r=np.random.default_rng(seed);z=0
    for o in range(5):
        a=r.uniform(0,3.14);f=k*1.9**o;u=(X*math.cos(a)+Y*math.sin(a))*f+r.uniform(0,9);v=(-X*math.sin(a)+Y*math.cos(a))*f*.8+r.uniform(0,9);z=z+(1-np.abs(np.sin(u+1.3*np.sin(v))))*.55**o
    return z
def mountain():   # snow ledge, rock teeth behind, a wave of snow coming down
    G0=lambda X,Y:-.02+.10*np.sin(X*.7)*np.sin(Y*.5)+.05*np.sin(X*1.9+Y)-np.clip(np.abs(X)-5,0,99)*.35;field2(C_('F2F6FF'),-26,26,-7,9,150,60,G0)
    def M(X,Y):
        h=0
        for cx,cy,H_,w in((-15,46,27,15),(3,56,40,20),(24,48,30,15),(-34,60,34,18),(44,62,36,19)):h=np.maximum(h,H_*np.clip(1-np.hypot(X-cx,(Y-cy)*.9)/w,0,1)**.92)
        return h*(.70+.24*ridge(X,Y,3,.16))-3.5+np.clip(Y-10,0,30)*.16
    X0,X1,Y0,Y1,nx,ny=-60,70,9,84,330,190;X,Y=np.meshgrid(np.linspace(X0,X1,nx),np.linspace(Y0,Y1,ny));Z=M(X,Y);i=np.arange(nx*ny).reshape(ny,nx);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);V=np.stack([X,Y,Z],-1).reshape(-1,3);q=V[F];n=np.cross(q[:,1]-q[:,0],q[:,3]-q[:,0]);n/=np.linalg.norm(n,axis=1)[:,None];rk=(n[:,2]<.40)
    for key,m in((C_('6E78A8'),rk),(C_('F4F8FF'),~rk)):
        f=F[m];u,inv=np.unique(f,return_inverse=True);add(key,V[u],inv.reshape(-1,4),np.zeros((len(u),2)),nid=5)
    r=np.random.default_rng(8)
    from skimage.measure import marching_cubes   # the avalanche: one boiling wall of snow, not separate balls
    S=[]
    for j in range(230):
        a=r.random()**.9;y=12.5+a*24;x=4.2+a*4.5+r.normal()*(6.4-3.4*a);S.append((x,y,-1.2+a*15+r.uniform(0,3.4)*(1.2-a),(2.3-1.1*a)*r.uniform(.6,1.)))
    big=list(S)
    for x,y,z,q in big:
        for _ in range(6):d=r.normal(size=3);d[1]=-abs(d[1]);d/=np.linalg.norm(d);S.append((x+d[0]*q*.86,y+d[1]*q*.86,z+d[2]*q*.86,q*r.uniform(.26,.44)))
    h=.17;lo=np.array([-13,8.,-2.5]);n=np.array([200,185,130]);F3=np.full(n,9.,np.float32)
    for x,y,z,q in S:
        c=(np.array([x,y,z])-lo)/h;R_=int(q/h)+4;a0=np.maximum((c-R_).astype(int),0);a1=np.minimum((c+R_+1).astype(int),n)
        if (a1<=a0).any():continue
        g=np.meshgrid(*[np.arange(a0[k],a1[k])*h+lo[k] for k in range(3)],indexing='ij');d=np.sqrt((g[0]-x)**2+(g[1]-y)**2+(g[2]-z)**2)-q;sl=tuple(slice(a0[k],a1[k]) for k in range(3));o=F3[sl];m=np.clip(.5+.5*(o-d)/.10,0,1);F3[sl]=o*(1-m)+d*m-.10*m*(1-m)
    v,f,_,_=marching_cubes(F3,0.,spacing=(h,)*3);v=v+lo;f3=np.concatenate([f,f[:,2:]],1);add(C_('FFFFFF'),v,f3,np.zeros((len(v),2)),nid=6)
    for j in range(60):x,y,z=r.uniform(-7,15),r.uniform(8,13),r.uniform(1.0,9);q=r.uniform(.05,.20);box(C_('FFFFFF'),(x,y,z),(x+q,y+q,z+q*.8))
    for x,y,s_ in((-4.6,4.,1.),(-6.1,6.4,1.3),(6.2,6.,1.1)):
        cyl(C_('6A4A44'),(x,y,-.2),.10*s_,1.0*s_,2,8);[(cyl(C_('2E6A6A'),(x,y,.35*s_+k*.52*s_),(.80-.19*k)*s_,.80*s_,2,12,.04),cyl(C_('FFFFFF'),(x,y,.72*s_+k*.52*s_),(.46-.11*k)*s_,.44*s_,2,12,.02)) for k in range(4)]
    cyl(C_('8A5236'),(-2.6,3.0,0),.055,1.5,2,8);box(('wood','D8A878',0,1.2),(-3.15,2.93,1.0),(-2.0,2.99,1.38));quad(('m_warn','FFFFFF',0,1),[(-3.1,2.92,1.03),(-2.05,2.92,1.03),(-2.05,2.92,1.35),(-3.1,2.92,1.35)])
def market():   # food stalls under paper lanterns
    relief(('cobble','FFFFFF',0,2.6),(-7,-7,0),(1,0,0),(0,1,0),(0,0,1),14,42,.035,.06);r=np.random.default_rng(12)
    for sd in(-1,1):
        for i in range(8):
            y=-2.6+i*3.5+(.9 if sd>0 else 0);x=sd*2.35;xo=sd*4.6;c1=['E2364C','2E8FA6','F0963C','8A5AB0','3E9A6A','D84A8A'][(i*2+(sd>0))%6]
            box(('wood','C08858',0,1.6),(x,y,0),(x+sd*.55,y+2.9,.98));box(C_('E8C89A'),(x-sd*.06,y-.04,.98),(x+sd*.62,y+2.94,1.05));[box(C_('8A5236'),(x+sd*a,y+b,0),(x+sd*(a+.08),y+b+.08,2.55)) for a in(0,2.1) for b in(0,2.82)]
            for k in range(8):   # striped awning
                a=y-.15+k*.40;cc=c1 if k%2 else 'F6F0E4';quad(C_(cc),[(x-sd*.60,a,2.18),(x-sd*.60,a+.40,2.18),(xo,a+.40,2.95),(xo,a,2.95)]);quad(C_(cc),[(x-sd*.60,a,2.0),(x-sd*.60,a+.40,2.0),(x-sd*.60,a+.40,2.2),(x-sd*.60,a,2.2)])
            box(C_('FFD08A',1.5),(xo-sd*.06,y,1.0),(xo,y+2.9,2.9));k=(i*2+(sd>0))%6;q=[(x-sd*.62,y+(.35 if sd>0 else 2.55),2.30),(x-sd*.62,y+(2.55 if sd>0 else .35),2.30),(x-sd*.62,y+(2.55 if sd>0 else .35),2.84),(x-sd*.62,y+(.35 if sd>0 else 2.55),2.84)];quad((f'm_s{k}','FFFFFF',2.1,1),[q[1],q[0],q[3],q[2]])
            sph(C_('FFF2C0',9.),(x+sd*.7,y+1.45,2.12),.10,10)
            for j in range(5):   # pots, bowls, piles of food
                a=y+.30+j*.55;u=(i+j)%4;xx=x+sd*.28
                if u==0:cyl(C_('8A94B0'),(xx,a,1.05),.20,.26,2,18);cyl(C_('F6E2B8'),(xx,a,1.31),.185,.01,2,18)
                elif u==1:cyl(C_('F6F2FF'),(xx,a,1.05),.10,.09,2,16,.17);sph(C_('F2C14E'),(xx,a,1.14),.13,10,(1,1,.5))
                elif u==2:[sph(C_(['E2604A','F0963C','7ABA5E'][(i+m)%3]),(xx+.09*math.cos(m*2.1),a+.09*math.sin(m*2.1),1.12+.09*(m//3)),.085,8) for m in range(5)]
                else:cyl(C_('C8925A'),(xx,a,1.05),.19,.16,2,20);cyl(C_('C8925A'),(xx,a,1.22),.19,.14,2,20)
            [cyl(C_(['E2364C','2E8FA6'][j%2]),(x-sd*.75,y+.7+j*1.2,0),.16,.50,2,14,.18) for j in range(2)]
        for i in range(9):h=r.uniform(6,11);y=-4+i*4.6;box(('brick','FFFFFF',0,2.8),(sd*4.7,y,0),(sd*9,y+4.5,h));[quad((f'win{(i+j)%8}','FFFFFF' if (i+j)%8<4 else '6A78B0',2.2 if (i+j)%8<4 else 0,1),[(sd*4.66,y+.6+j*1.5+(1.0 if sd<0 else 0),z),(sd*4.66,y+.6+j*1.5+(0 if sd<0 else 1.),z),(sd*4.66,y+.6+j*1.5+(0 if sd<0 else 1.),z+1.4),(sd*4.66,y+.6+j*1.5+(1. if sd<0 else 0),z+1.4)]) for j in range(3) for z in np.arange(3.3,h-1.5,2.3)]
    for i in range(9):
        y=-1.6+i*2.9;wire(C_('2A2440'),(-4.6,y,4.4),(4.6,y+.7,4.4),.55,.012,20)
        for j in range(6):k=(j+.5)/6;p=np.array([-4.6+9.2*k,y+.7*k,4.4-.55*4*k*(1-k)-.30]);c=['FF5A4A','FFB04A','FF7A8A'][(i+j)%3];sph(C_(c,2.6),p,.20,12,(1,1,.92));[cyl(C_('3A2036'),(p[0],p[1],p[2]+q),.085,.04,2,10) for q in(.165,-.205)]
    towers(70,18,13)
def trains():   # freight yard at night, one great red engine nose-on
    relief(('slab','8A86A8',0,1.6),(-14,-7,0),(1,0,0),(0,1,0),(0,0,1),28,50,.05,.06);r=np.random.default_rng(4)
    for cx in(-5.2,0.,5.2):
        [box(('wood','A88A78',0,1.2),(cx-1.25,y,.0),(cx+1.25,y+.26,.09)) for y in np.arange(-6,40,.62)];[(box(C_('B8C0D8'),(cx+a-.045,-6,.09),(cx+a+.045,42,.24)),box(C_('7A5A5A'),(cx+a-.09,-6,.09),(cx+a+.09,42,.12))) for a in(-.72,.72)]
    y=8.2;rd,cr='C8283E','F2D49A'   # engine
    box(C_(rd),(-1.55,y,1.05),(1.55,y+13,3.3));box(C_(cr),(-1.57,y-.02,1.95),(1.57,y+13.02,2.30));box(C_(rd),(-1.40,y+1.3,3.3),(1.40,y+4.6,4.35));box(C_('3A3458'),(-1.65,y-.25,.55),(1.65,y+13,1.05));box(C_('8A94B0'),(-1.0,y-.55,.62),(1.0,y-.2,.92));[cyl(C_('3A3458'),(x,y-.75,.78),.16,.5,1,14) for x in(-.95,.95)]
    [quad(C_('FFE6A8',2.2),[(x-.5,y+1.28,3.45),(x+.5,y+1.28,3.45),(x+.5,y+1.28,4.1),(x-.5,y+1.28,4.1)]) for x in(-.66,.66)];quad(('m_loco','FFFFFF',0,1),[(-1.2,y-.03,2.42),(1.2,y-.03,2.42),(1.2,y-.03,2.98),(-1.2,y-.03,2.98)])
    [cyl(C_('FFF6D8',14.),(x,y-.10,1.52),.20,.09,1,22) for x in(-1.05,1.05)];cyl(C_('FFF6D8',14.),(0,y+1.18,4.55),.20,.10,1,20);[box(C_('E8ECF8'),(x,y-.2,1.05),(x+.05,y-.15,2.0)) for x in(-.55,-.20,.20,.50)];[cyl(C_('2A2440'),(x,y+1.6+k*2.0,.10),.0,.0) for x in() for k in()]
    for k in range(5):[cyl(C_('4A4666'),(sx*.86-.08,y+1.0+k*2.6,.62),.40,.16,0,18) for sx in(-1,1)]
    CC=['2E8FA6','F0963C','8A5AB0','3E9A6A','D8503E','4A6AB8']
    for sd in(-1,1):
        for i in range(6):
            for z in range(1+(i+(sd>0))%2+1):
                c=CC[(i*2+z+(sd>0))%6];x=sd*5.2;yy=5.+i*6.2;box(C_(c),(x-1.2,yy,.9+z*2.4),(x+1.2,yy+5.9,3.2+z*2.4));[box(C_(c),(x-1.24,yy+q,1.0+z*2.4),(x+1.24,yy+q+.10,3.1+z*2.4)) for q in np.arange(.3,5.8,.62)];[box(C_(c),(x+q,yy-.05,1.0+z*2.4),(x+q+.10,yy,3.1+z*2.4)) for q in np.arange(-1.05,1.1,.40)]
            box(C_('3A3458'),(sd*5.2-1.2,5.+i*6.2,.45),(sd*5.2+1.2,10.9+i*6.2,.9))
    for y0 in(6.2,20.):   # signal gantry
        [box(C_('4A5080'),(x-.10,y0,0),(x+.10,y0+.2,6.2)) for x in(-7.6,7.6)];box(C_('4A5080'),(-7.7,y0,5.9),(7.7,y0+.2,6.2));[(box(C_('1E1A34'),(x-.18,y0-.15,4.7),(x+.18,y0+.02,5.85)),cyl(C_('FF4A4A',9.),(x,y0-.20,5.55),.115,.06,1,14),cyl(C_('2E6A4A'),(x,y0-.20,5.0),.115,.06,1,14)) for x in(-5.2,0.,5.2)]
    for x,yy in((-7.9,1.5),(7.9,3.),(-8,14),(8,17)):cyl(C_('4A5080'),(x,yy,0),.09,8.4,2,10);box(C_('FFF2D0',30.),(x-.5,yy-.25,8.3),(x+.5,yy+.25,8.42))
    towers(110,22,13)
def flat():   # his place: small, sunny and slowly being destroyed
    relief(('wood','D8A070',0,1.9),(-4,-5,0),(1,0,0),(0,1,0),(0,0,1),8,9,.04,.014);wl='E8B8A0';box(C_(wl),(1.75,4,0),(4,4.2,3.4));box(C_(wl),(-4,4,0),(-1.35,4.2,3.4));box(C_(wl),(-1.35,4,0),(1.75,4.2,.95));box(C_(wl),(-1.35,4,2.75),(1.75,4.2,3.4));box(C_('D89A88'),(3.9,-5,0),(4.1,4.2,3.4));W_='F6F0E4'
    box(C_(W_),(-4,3.93,0),(3.9,4,.18));[box(C_(W_),(x,3.9,.95),(x+.10,4.1,2.75)) for x in(-1.40,.15,1.70)];box(C_(W_),(-1.55,3.78,.86),(1.95,4.1,.96));box(C_(W_),(-1.45,3.9,2.72),(1.85,4.1,2.84));[box(C_('F2C14E'),(x+j*.11,3.80+.04*(j%2),.55),(x+j*.11+.10,3.86+.04*(j%2),2.98)) for x in(-1.95,1.85) for j in range(5)]
    for i in range(9):   # town outside
        x=-14+i*3.4;h=2.5+(i*37%5)*1.1;box(C_(['C8A0B8','A8A0D0','D8B0A8'][i%3]),(x,18,-6),(x+3.1,20,h));[quad(C_('FFF0C0'),[(x+.5+j*.9,17.9,z),(x+1.0+j*.9,17.9,z),(x+1.0+j*.9,17.9,z+.6),(x+.5+j*.9,17.9,z+.6)]) for j in range(3) for z in np.arange(-3,h-1,1.2)]
    # the bed, folded in the middle
    for s_,x in((1,-3.7),(-1,-1.75)):
        a=.33*s_;f=lambda u,z:(x+(u if s_>0 else -u)*math.cos(.33),0,z+(.62-u*math.sin(.33)))
        for y0,y1,z0,z1,c in((1.6,3.7,-.12,.0,'8A5236'),(1.65,3.65,.0,.22,'F6F2FF'),(1.62,3.1,.20,.28,'4A6AB8')):
            p=[f(0,z0),f(1.0,z0),f(1.0,z1),f(0,z1)];A_=[(q[0],y0,q[2]) for q in p];B_=[(q[0],y1,q[2]) for q in p];n=NID[0]+500+len(G);[quad(C_(c),k,nid=n) for k in(A_,B_[::-1],[A_[3],A_[2],B_[2],B_[3]],[A_[0],B_[0],B_[3],A_[3]],[A_[1],A_[2],B_[2],B_[1]])]
    box(C_('8A5236'),(-3.8,3.7,0),(-1.65,3.82,1.05));sph(C_('F6F2FF'),(-3.2,3.35,.78),.30,14,(1.2,.8,.45))
    box(C_('8A5A3A'),(2.35,3.3,0),(3.8,3.95,.95));box(('wood','C08858',0,1.3),(2.3,3.25,.95),(3.85,3.98,1.02));[box(C_('6E4428'),(x,3.28,z),(x+.62,3.31,z+.36)) for x in(2.44,3.12) for z in(.10,.52)];cyl(C_('E2604A'),(2.7,3.6,1.02),.13,.24,2,18);cyl(C_('F6F2FF'),(3.3,3.55,1.02),.07,.13,2,16)
    quad(('m_calm','FFFFFF',0,1),[(2.55,3.97,1.65),(3.45,3.97,1.65),(3.45,3.97,2.85),(2.55,3.97,2.85)])
    for i in range(9):   # floor caved under his favourite spot
        a=i*.698;r0,r1=.34,.62+.16*(i%2);w=.17;P=lambda r_,t:(1.05+r_*math.cos(t),1.75+r_*.9*math.sin(t));z=.012;quad(C_('5A3428'),[(*P(r0*.3,a),z),(*P(r1*.6,a+w),z),(*P(r1*1.35,a+.02),z),(*P(r1*.6,a-w),z)])
    for x,y,a in((1.6,2.6,.4),(.4,2.4,1.9),(1.5,1.1,2.7)):   # a chair in pieces
        u=np.array([math.cos(a),math.sin(a)]);[wire(C_('3E8F8A'),(x,y,.06+k*.05),(x+u[0]*.55+k*.1,y+u[1]*.55,.05+k*.12),0,.028,3) for k in range(2)]
    cyl(C_('3E8F8A'),(1.05,2.45,.02),.25,.05,2,20);box(C_('FFE8C0',22.),(-1.3,4.35,2.9),(1.7,4.45,3.3));box(C_('FFE8C0',16.),(-4.7,-.6,.9),(-4.6,1.3,2.7));sph(C_('FFF2C0',30.),(-.2,1.2,2.60),.11,12);cyl(C_('2C2440'),(-.2,1.2,2.9),.010,.6);cyl(C_('E2604A'),(-.2,1.2,2.62),.28,.22,2,24,.07)
    box(C_('F2ECE0'),(-4.2,-5,3.4),(4.1,4.2,3.5));box(C_('E0A890'),(-4.2,-5,0),(-4,-.6,3.4));box(C_('E0A890'),(-4.2,1.3,0),(-4,4.2,3.4));box(C_('E0A890'),(-4.2,-.6,0),(-4,1.3,.9));box(C_('E0A890'),(-4.2,-.6,2.7),(-4,1.3,3.4));[box(C_(W_),(-4.25,y,.9),(-3.95,y+.09,2.7)) for y in(-.62,.30,1.24)]
def under():   # under the stadium: concrete ribs, pipes, chains, and a gate the size of a house
    relief(('slab','9088B0',0,2.6),(-7,-7,0),(1,0,0),(0,1,0),(0,0,1),14,24,.05,.05);cc='7A74A0'
    for sd in(-1,1):
        box(('plaster',cc,0,3.6),(sd*6,-7,0),(sd*6.4,16,7.5))
        for y in np.arange(-3,15,3.4):box(('plaster','8A84B0',0,3.),(sd*5.2,y,0),(sd*6,y+.9,7.0));box(('plaster','8A84B0',0,3.),(min(sd*6,0),y,6.3),(max(sd*6,0),y+.9,7.2))
        for z,c in((4.3,'C8503A'),(4.75,'8A94B0'),(5.1,'3E8F8A')):cyl(C_(c),(sd*5.05,-6,z),.13,21,1,12);[cyl(C_(c),(sd*5.05,y,z),.18,.16,1,12) for y in np.arange(-3,14,2.3)]
    box(C_('4A4470'),(-6,-7,7.3),(6,16,7.6));Y=12.
    box(('plaster','8A84B0',0,3.),(-6,Y+1.4,0),(-3.5,Y+2,7.3));box(('plaster','8A84B0',0,3.),(3.5,Y+1.4,0),(6,Y+2,7.3));box(('plaster','8A84B0',0,3.),(-3.5,Y+1.4,6.0),(3.5,Y+2,7.3));box(C_('FF5A2A',1.3),(-3.5,Y+4.0,0),(3.5,Y+4.1,6.0))
    [cyl(C_('3A3458'),(x,Y+1.5,0),.10,6.0,2,12) for x in np.arange(-3.0,3.1,.75) if abs(x-.375)>.6];wire(C_('3A3458'),(.0,Y+1.5,0),(-.25,Y+.8,3.0),.0,.09,4);wire(C_('3A3458'),(.75,Y+1.5,0),(1.25,Y+.6,2.8),.0,.09,4);[box(C_('3A3458'),(-3.4,Y+1.42,z),(3.4,Y+1.58,z+.14)) for z in(5.0,)]
    quad(('m_warn','FFFFFF',1.0,1),[(-5.9,Y+1.36,2.6),(-3.9,Y+1.36,2.6),(-3.9,Y+1.36,3.35),(-5.9,Y+1.36,3.35)])
    for x in(-3.2,3.2):[ (sph(C_('5A5684'),(x+.03*(k%2),Y-1.0,7.2-k*.20),.10,8,(1,.5,1.2) if k%2 else (.5,1,1.2))) for k in range(17)]
    for sd in(-1,1):
        for y in(0.4,7.2):box(C_('FF4A3A',7.),(sd*5.12,y+.25,3.2),(sd*5.2,y+.65,3.45));box(C_('2A2440'),(sd*5.08,y+.2,3.45),(sd*5.2,y+.7,3.52))
    for y in(1.6,8.4):box(C_('FFF0D0',26.),(-.7,y,7.12),(.7,y+.3,7.22))
    box(C_('C8503A'),(-4.6,5.4,0),(-3.1,6.4,1.25));[box(C_('8A3A2E'),(-4.5,5.36,z),(-3.2,5.40,z+.24)) for z in(.15,.52,.90)];cyl(C_('F0963C'),(3.9,4.6,0),.36,1.05,2,20);cyl(C_('F0963C'),(4.5,5.4,0),.36,1.05,2,20);[box(C_('8A94B0'),(-4.5+k*.4,5.5,1.25),(-4.2+k*.4,5.9,1.33+.1*k)) for k in range(3)]
def rooftop():   # flat roof, water tank, washing, the whole town below
    relief(('slab','C8A8C0',0,2.6),(-8,-7,0),(1,0,0),(0,1,0),(0,0,1),16,13.6,.05,.03);p=('brick','FFFFFF',0,2.1);box(p,(-8,6.4,0),(8,6.75,.95));box(C_('F4ECE4'),(-8.1,6.32,.95),(8.1,6.85,1.08));box(p,(-8.3,-7,0),(-8,6.75,.95));box(p,(8,-7,0),(8.3,6.75,.95))
    for x,y in((-6.3,3.),(-4.7,3.),(-6.3,4.6),(-4.7,4.6)):box(C_('6A4A54'),(x-.07,y-.07,0),(x+.07,y+.07,1.9))
    cyl(('wood','C88A5A',0,1.4),(-5.5,3.8,1.9),1.15,2.0,2,26);[cyl(C_('4A4470'),(-5.5,3.8,z),1.17,.07,2,26) for z in(2.2,2.9,3.6)];cyl(C_('8A4A54'),(-5.5,3.8,3.9),1.32,.85,2,26,.05)
    box(p,(4.4,2.6,0),(7.6,5.4,2.9));box(C_('F4ECE4'),(4.3,2.5,2.9),(7.7,5.5,3.05));box(C_('2E8FA6'),(5.4,2.54,0),(6.5,2.62,2.2));sph(C_('F2C14E'),(5.55,2.50,1.05),.05,8);[box(C_('8A94B0'),(x,3.6,3.05),(x+.9,4.4,3.7)) for x in(4.8,6.3)]
    for x in(-2.9,3.2):cyl(C_('6A4A54'),(x,5.3,0),.05,2.4,2,8)
    wire(C_('F6F2FF'),(-2.9,5.3,2.3),(3.2,5.3,2.3),.18,.012,16)
    for i,(x,w,h,c) in enumerate(((-2.4,.55,.62,'E2604A'),(-1.6,.8,1.0,'F6F2FF'),(-.5,.45,.75,'3E8F8A'),(1.7,.85,1.05,'F2C14E'),(2.6,.4,.6,'8A5AB0'))):z=2.3-.18*4*((x+3)/6.1)*(1-(x+3)/6.1);quad(C_(c),[(x,5.28,z-h),(x+w,5.24,z-h),(x+w,5.3,z),(x,5.3,z)])
    G2={k:(list(v['V']),) for k,v in G.items()};n0={k:len(v['V']) for k,v in G.items()};roofs();towers(200,30,13)
    for k,v in G.items():   # everything after the roof sits far below
        for j in range(n0.get(k,0),len(v['V'])):v['V'][j]=v['V'][j]+np.array([0,26,-22],np.float32)
def bigb(s,y0,L,fl,tint,wall,k,x=12.,z0=0.,hole=None):   # one tall building on the avenue, s=-1 left, 1 right
    r=np.random.default_rng(900+k);fh=3.5;H0=5.2+fl*fh;X=x*s;D_=16;tr=['2E4A88','8A3A5A','2A3A90','A05A48','4A3490','7A2E60','206A78','6A4490'][k%8]
    box(('plaster' if wall else 'slab',tint,0,5.),(X,y0,0),(X+s*D_,y0+L,H0));nw=max(3,int(L/2.6));dy=L/nw
    for f in range(fl):
        z=5.2+f*fh+.8
        if hole and hole[0]<=f<hole[1]:continue
        box(C_(tr),(X-s*.18,y0,z-.42),(X,y0+L,z-.22))
        for i in range(nw):
            c=y0+dy*(i+.5);w=dy*.66;lit=r.random()<.50;t_=r.integers(0,4) if lit else r.integers(4,8);a,b=(c-w/2,c+w/2) if s>0 else (c+w/2,c-w/2);Q=X-s*.05
            quad((f'win{t_}','FFFFFF' if lit else '6A78B0',WG if lit else 0,1),[(Q,b,z),(Q,a,z),(Q,a,z+2.),(Q,b,z+2.)] if s>0 else [(Q,a,z),(Q,b,z),(Q,b,z+2.),(Q,a,z+2.)])
        for i in range(nw+1):box(C_(tr),(X-s*.26,y0+dy*i-.13,5.2+f*fh),(X,y0+dy*i+.13,5.2+f*fh+fh))
    # the front end that faces the crossing
    for f in range(fl):
        z=5.2+f*fh+.8
        for i in range(5):
            for Y,g in((y0-.05,1),(y0+L+.05,-1)):
                lit=r.random()<.45;c=X+s*(1.8+i*3.);t_=r.integers(0,4) if lit else r.integers(4,8);p=[(c-1.,Y,z),(c+1.,Y,z),(c+1.,Y,z+2.),(c-1.,Y,z+2.)];quad((f'win{t_}','FFFFFF' if lit else '6A78B0',WG if lit else 0,1),p if g>0 else p[::-1],((0,0),(1,0),(1,1),(0,1)) if g>0 else ((1,1),(0,1),(0,0),(1,0)))
    box(C_(tr),(X-s*.7,y0-.3,H0-.2),(X+s*D_,y0+L+.3,H0+.7))
    m=max(1,int(L/6));e=L/m   # shops along the pavement
    for i in range(m):
        a,b=y0+i*e+.5,y0+(i+1)*e-.5;Q=X-s*.12;u=(b-a)/5.4;p=[(Q,b,.7),(Q,a,.7),(Q,a,3.4),(Q,b,3.4)] if s>0 else [(Q,a,.7),(Q,b,.7),(Q,b,3.4),(Q,a,3.4)];quad((f'shop{(k+i)%4}','FFFFFF',WG*1.15,1),p,[(0,0),(u,0),(u,1),(0,1)])
        [box(C_('1E1836'),(X-s*.35,y_-.1,0),(X,y_+.1,3.6)) for y_ in(a,(a+b)/2,b)];box(C_(['C8405A','2E8F9A','D88A3A','6A4AB0'][(k+i)%4]),(X-s*1.5,a-.2,3.5),(X,b+.2,3.75));g=min(b-a,4.2);c=(a+b)/2;p=[(X-s*.4,c+g/2,3.95),(X-s*.4,c-g/2,3.95),(X-s*.4,c-g/2,4.85),(X-s*.4,c+g/2,4.85)] if s>0 else [(X-s*.4,c-g/2,3.95),(X-s*.4,c+g/2,3.95),(X-s*.4,c+g/2,4.85),(X-s*.4,c-g/2,4.85)];quad((f'sign{(k*3+i)%8}','FFFFFF',SGL,1),p)
    if k%2==0:   # neon standing out over the pavement, readable from both ends
        n_=(k//2)%4;Y=y0+1.2;xa,xb=sorted((X-s*.4,X-s*2.6));box(C_('1A1430'),(xa,Y,8.),(xb,Y+.35,19.));quad((f'neon{n_}','FFFFFF',SGL*1.1,1),[(xa+.05,Y-.02,8.1),(xb-.05,Y-.02,8.1),(xb-.05,Y-.02,18.9),(xa+.05,Y-.02,18.9)]);quad((f'neon{n_}','FFFFFF',SGL*1.1,1),[(xb-.05,Y+.37,8.1),(xa+.05,Y+.37,8.1),(xa+.05,Y+.37,18.9),(xb-.05,Y+.37,18.9)])
    if r.random()<.7:   # water tank and aerials
        cx,cy=X+s*5,y0+L/2;[cyl(C_('2A2440'),(cx+a,cy+b,H0+.6),.12,2.4,2,6) for a in(-1,1) for b in(-1,1)];cyl(('wood','C88A5A',0,2.),(cx,cy,H0+3.),1.7,3.4,2,18);cyl(C_('5A3040'),(cx,cy,H0+6.4),1.9,1.4,2,18,.1)
    cyl(C_('2A2A5A'),(X+s*9,y0+2,H0),.12,9,2,6);sph(C_('FF4A5A',6),(X+s*9,y0+2,H0+9),.3,8);return H0
def city(wreck=0):   # downtown at night: a wide wet avenue, a crossing, neon, one very big poster of Brock
    TT=['5FB4D0','F0806A','5A86E8','F2B85C','A878E0','E8688A','46B89A','D898E0'];k=0
    for s in(-1,1):
        for y0,L,fl in(((-34,17,8),(-16.6,18,12),(1.8,19,7),(44,18,14),(62.4,19,9),(82,20,16),(102.4,22,12)) if s<0 else ((-34,18,13),(-15.6,19,7),(3.8,17,10),(44,20,9),(64.4,17,15),(82,21,10),(103.4,20,18))):
            bigb(s,y0,L,fl,TT[(k*3)%8],k%2,k,hole=(3,6) if wreck and k in(2,10) else None);k+=1
    for a,b in((-60,130),):quad(('slab','54507A',0,6.),[(-8,a,0),(8,a,0),(8,b,0),(-8,b,0)],[(-8/6,a/6),(8/6,a/6),(8/6,b/6),(-8/6,b/6)])
    for s in(-1,1):
        quad(('slab','54507A',0,6.),[(8*s if s>0 else -60,21.6,0),(60 if s>0 else -8,21.6,0),(60 if s>0 else -8,43.4,0),(8*s if s>0 else -60,43.4,0)],[(0,0),(9,0),(9,3.6),(0,3.6)])
        for a,b in((-60,21),(44,130)):box(('slab','A8A0C8',0,3.),(s*8,a,0),(s*12.2,b,.20));box(C_('C8C0DC'),(s*7.8,a,0),(s*8.05,b,.23))
    ln=lambda x0,y0,x1,y1,c='F0ECFA':quad(('',c,0,.001),[(x0,y0,.012),(x1,y0,.012),(x1,y1,.012),(x0,y1,.012)])
    for y in np.arange(-50,128,6.):
        if not 17<y<46:ln(-.12,y,.12,y+3.,'FFD75A')
    for y0 in(17.2,44.4):[ln(x,y0,x+.7,y0+3.) for x in np.arange(-7.4,7.,1.45)]
    for y in(-22,-6,9,50,66,84):[lamp(s*8.6,y+(s>0)*4) for s in(-1,1)]
    for s,y in((-1,20.6),(1,44.2)):   # traffic lights on long arms
        cyl(C_('2A2440'),(s*8.7,y,0),.12,6.6,2,10);box(C_('2A2440'),(s*8.7,y-.08,6.3),(s*2.6,y+.08,6.5));[(box(C_('1A1430'),(s*q-.28,y-.2,5.1),(s*q+.28,y+.2,6.3)),[sph(C_(c,g),(s*q,y-.2,6.0-j*.38),.14,8) for j,(c,g) in enumerate((('FF4A5A',6),('5A4A2A',0),('2A5A3A',0)))]) for q in(3.,5.6)]
    # the poster
    X=11.2;box(C_('1A1430'),(X,46,13.2),(X+.5,61,22.2));quad(('billA','FFFFFF',1.5,1),[(X-.05,60.8,13.4),(X-.05,46.2,13.4),(X-.05,46.2,22.),(X-.05,60.8,22.)]);X=-11.2;box(C_('1A1430'),(X-.5,3,13.2),(X,17,21.2));quad(('billB','FFFFFF',1.5,1),[(X+.05,3.2,13.4),(X+.05,16.8,13.4),(X+.05,16.8,21.),(X+.05,3.2,21.)])
    CR=[(-5.4,-3,'E2A03A',1),(5.2,3,'C8405A',-1),(-5.2,12,'3E8FA8',1),(5.6,15,'E8E4F2',-1),(-2.4,28,'7A6AC0',1),(5,50,'E2A03A',-1),(-5.2,54,'5AA87A',1),(-5.4,70,'C8405A',1),(5.4,74,'3E8FA8',-1),(5.2,-12,'5A7AC0',-1),(-5.4,-18,'E8E4F2',1)]
    for i,(x,y,c,d) in enumerate(CR):
        if wreck and i%3==0:continue
        car(x,y,c,d,1.05)
    if wreck:
        r=np.random.default_rng(4)
        for i in range(150):   # what used to be the front of somebody's flat
            q=r.random();x=r.normal()*3+(-9 if i%2 else 9.5);y=(r.normal()*5+12) if i%2 else (r.normal()*6+54);z=r.uniform(.25,1.5)*(1.6 if i%9==0 else 1);w=r.uniform(.5,1.2,3)*z;p=np.array([x,y,z*.25]);R=np.linalg.qr(r.normal(size=(3,3)))[0];V=np.array([[a,b,c_] for a in(-1,1) for b in(-1,1) for c_ in(-1,1)])*w/2@R.T+p;add(C_(['7A6AA0','9A8AB0','5A4E80','B87A80'][i%4]),V,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],np.zeros((8,2)))
    quad(('','2C2858',0,.001),[(-260,-160,-.06),(260,-160,-.06),(260,260,-.06),(-260,260,-.06)])
    r=np.random.default_rng(31)
    for s in(-1,1):   # the rest of town, for the view from above
        for i in range(5):
            for y in(-70,-46,-22,2,50,74,98,122):
                if i==0 and False:continue
                x=s*(40+i*25);w=r.uniform(14,20);d=r.uniform(15,20);h=r.uniform(12,44);kk=int(r.integers(6));box((f'tower{kk}','FFFFFF',.9,30.),(x-w/2,y,0),(x+w/2,y+d,h));box(C_(['3A3478','4A3A78','2E3C78'][kk%3]),(x-w/2-.3,y-.3,h),(x+w/2+.3,y+d+.3,h+.7))
                if kk%2:cyl(C_('5A3A58'),(x,y+d/2,h+.7),1.8,4.2,2,12,1.7)
        for y in range(-60,140,9):[sph(C_('FFE6A8',7.),(s*(29.5+25*i),y,3.),.35,6) for i in range(4)]
    towers(136,30,12,9);[box(C_('2A2650'),(s*12,-60,0),(s*30,-34.4,30)) for s in(-1,1)]
def lounge():   # Brock's place: gold, purple, and pictures of Brock
    W_,Y0,Y1,Z=3.7,-3.0,3.4,2.95;wl=C_('7A5AB8')
    for s in(-1,1):quad(wl,[(s*W_,Y0,0),(s*W_,Y1,0),(s*W_,Y1,Z),(s*W_,Y0,Z)],[(0,0),(2,0),(2,1),(0,1)])
    for Y in(Y0,Y1):quad(wl,[(-W_,Y,0),(W_,Y,0),(W_,Y,Z),(-W_,Y,Z)],[(0,0),(2,0),(2,1),(0,1)])
    quad(('wood','B88A78',0,1.8),[(-W_,Y0,0),(W_,Y0,0),(W_,Y1,0),(-W_,Y1,0)],[(0,0),(4,0),(4,3.5),(0,3.5)]);quad(C_('4A3A7A'),[(-W_,Y0,Z),(W_,Y0,Z),(W_,Y1,Z),(-W_,Y1,Z)]);g=C_('E8B84A');box(C_('C84A6A'),(-1.9,-1.4,.0),(1.9,.7,.025));box(g,(-2.0,-1.5,.0),(2.0,.8,.015))
    for Y,s in((Y0,1),(Y1,-1)):box(g,(-W_,Y,2.72),(W_,Y+s*.06,2.80));box(C_('3A2A6A'),(-W_,Y,0),(W_,Y+s*.05,.16))
    # the sofa
    so=C_('3E2E8A');sd=C_('5A44B8');box(so,(-1.55,1.15,.12),(1.55,2.15,.46));box(so,(-1.55,1.95,.4),(1.55,2.35,1.12));[box(so,(a,1.10,.12),(b,2.3,.74)) for a,b in((-1.85,-1.5),(1.5,1.85))];[box(sd,(a+.03,1.12,.46),(a+.99,1.95,.60)) for a in(-1.5,-.5,.5)];[box(sd,(a+.03,1.82,.60),(a+.99,2.0,1.06)) for a in(-1.5,-.5,.5)];[box(g,(x,1.2,0),(x+.1,1.3,.12)) for x in(-1.7,1.6)];sph(C_('F2C14E'),(1.2,1.72,.80),.24,12,(1,.5,1));sph(C_('F06AA8'),(-1.22,1.72,.80),.24,12,(1,.5,1))
    # wall behind him
    box(g,(-1.35,3.30,1.35),(1.35,3.38,2.62));quad(('billA','FFFFFF',.55,1),[(-1.27,3.29,1.42),(1.27,3.29,1.42),(1.27,3.29,2.55),(-1.27,3.29,2.55)])
    for x in(-2.55,2.55):
        box(g,(x-.62,3.30,1.55),(x+.62,3.36,2.25));box(C_('1E1838'),(x-.55,3.28,1.62),(x+.55,3.31,2.18));cyl(C_('F6D06A'),(x,3.24,1.90),.20,.03,1,20);[cyl(C_('F6D06A'),(x+q,3.25,1.90),.11,.02,1,14) for q in(-.36,.36)];box(C_('A83A4A'),(x-.5,3.265,1.84),(x+.5,3.28,1.96))
        box(('wood','8A5A4A',0,1.),(x-.75,3.0,.95),(x+.75,3.38,1.02))
        for j,q in enumerate((-.5,-.1,.35)):h=.22+.08*(j%2);cyl(g,(x+q,3.18,1.02),.07,.05,2,12);cyl(g,(x+q,3.18,1.07),.02,h*.4,2,8);cyl(C_('F6D06A'),(x+q,3.18,1.07+h*.4),.05,h*.6,2,14,.11)
    cyl(C_('2A2050'),(-2.75,2.5,0),.16,.03,2,14);cyl(g,(-2.75,2.5,.03),.02,1.5,2,8);cyl(C_('FFE0A0',4.),(-2.75,2.5,1.5),.24,.34,2,18,.15);cyl(C_('2A2050'),(2.85,-2.6,0),.16,.03,2,14);cyl(g,(2.85,-2.6,.03),.02,1.5,2,8);cyl(C_('FFE0A0',4.),(2.85,-2.6,1.5),.24,.34,2,18,.15)
    # the telly wall
    box(C_('14102A'),(-1.42,-2.99,.86),(1.42,-2.90,2.46));quad(C_('8AB8FF',3.2),[(-1.34,-2.89,.94),(1.34,-2.89,.94),(1.34,-2.89,2.40),(-1.34,-2.89,2.40)]);box(('wood','8A5A4A',0,1.),(-1.6,-2.95,.12),(1.6,-2.45,.52));[box(C_('3A2A5A'),(x-.45,-2.46,.18),(x+.45,-2.44,.46)) for x in(-1.,0,1.)]
    for x in(-2.35,2.2):box(g,(x-.42,-2.99,1.3),(x+.42,-2.94,2.3));box(C_('D84A7A'),(x-.36,-2.95,1.36),(x+.36,-2.93,2.24));sph(C_('F6D06A'),(x,-2.92,1.9),.16,12,(1,.2,1));box(C_('F6D06A'),(x-.2,-2.93,1.45),(x+.2,-2.915,1.70))
    box(('wood','A86A4A',0,1.),(-.8,-.55,.34),(.8,.15,.42));[box(C_('2A2050'),(x,y,0),(x+.06,y+.06,.34)) for x in(-.74,.68) for y in(-.5,.04)];cyl(C_('F6F2FF'),(-.45,-.2,.42),.10,.12,2,16,.16);cyl(C_('E2364C'),(.4,-.25,.42),.045,.15,2,14)
    for i in range(4):   # window over the town
        pass
CAMC=dict(n_brA=((0,-2.55,1.45),(0,3,1.42),17,lounge),n_brB=((.55,3.1,1.75),(-.05,-3,1.45),19,lounge),n_cfwd=((0,-17,2.2),(0,20,11.4),14,city),n_cback=((0,58,2.2),(0,20,11.0),14,city),n_wfwd=((0,-17,2.2),(0,20,11.4),14,lambda:city(1)),n_wair=((-6,-58,64),(0,32,0),17,lambda:city(1)))
CAM=dict( y_mount=((-.9,-5.2,1.35),(1.6,14,5.2),23,mountain),n_mark=((.2,-4.6,1.45),(-.05,12,2.0),25,market),n_train=((-1.5,-4.4,1.2),(.25,14,3.0),24,trains),h_flat=((.1,-4.2,1.5),(-.10,4,1.42),25,flat),n_under=((-.8,-4.6,1.25),(.2,12,3.1),23,under),d_roof=((.3,-5.0,1.6),(-.1,14,2.1),25,rooftop),h_gym=((-.6,-4.6,1.55),(.1,8,1.75),27,gym),y_site=((-.6,-4.6,1.25),(.8,14,5.0),24,site),n_aren=((-.9,-1.9,1.85),(.35,14,3.9),23,arena),h_wide=((.25,-4.4,1.42),(-.10,12,1.50),25,hallway),h_lock=((-1.75,.15,1.42),(2.3,4.0,1.42),29,hallway),h_walk=((.10,-3.9,.95),(.0,12,1.75),17,hallway),h_side=((-1.75,.15,1.12),(2.3,4.0,1.42),17,hallway),h_over=((-.75,5.15,1.80),(2.2,2.55,1.10),17,hallway),h_rev=((1.86,1.05,1.05),(-1.0,5.2,1.72),17,hallway),h_low=((-1.0,-3.4,.50),(.55,8,1.95),25,hallway),h_back=((.7,9.0,1.5),(-.2,-6,1.45),32,hallway),y_kit=((.0,-3.1,1.72),(.0,4,1.55),29,kitchen),y_door=((-.25,-3.3,1.5),(.05,4,1.62),33,frontdoor),   # where, looking at, lens, set, clock
 y_wide=((.2,-6.4,1.65),(.0,4,2.15),30,yard),y_mid=((-2.8,-3.0,1.75),(-1.2,4,2.1),34,yard),y_win=((.35,.6,2.5),(.0,4,2.62),40,yard),y_back=((0,-3.5,1.6),(0,9,2.2),36,field),
 n_wide=((.6,-4.6,1.45),(-.25,14,2.5),27,lambda:street(0)),n_low=((-2.6,-3.6,.42),(1.4,12,2.1),25,lambda:street(0)),n_left=((2.6,3.2,1.65),(-7,9.6,2.35),32,lambda:street(6,6)),n_right=((-2.2,2.2,1.6),(7,10.5,2.4),34,lambda:street(6,6)),
 d_up=((.0,-5.0,.55),(-.1,14,6.6),23,lambda:street(0)),d_foot=((-2.9,-3.4,.75),(.6,4.6,.45),32,lambda:street(0,6)),d_face=((-1.2,5.2,5.6),(7,9.0,6.2),30,lambda:street(6,6)),d_sky=((0,-46,34),(0,60,17),32,roofs))
CAM.update(CAMC);loc,tgt,lens,build=CAM[NAME];T0=time.time();build()
for key,g in G.items():
    m=mat(key)[0];V=np.concatenate(g['V']);F=np.concatenate(g['F']);me=bpy.data.meshes.new('m');tri=F[:,2]==F[:,3];me.from_pydata(V.tolist(),[],[f[:3] if q else f for f,q in zip(F.tolist(),tri)]) if tri.any() else None
    if not tri.any():
        me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4));me.update(calc_edges=True)
        u=me.uv_layers.new(name='u');u.data.foreach_set('uv',np.concatenate(g['U']).ravel())
    a=me.attributes.new('nid','FLOAT','FACE');a.data.foreach_set('value',np.concatenate(g['I']));me.materials.append(m);o=bpy.data.objects.new('o',me);S.collection.objects.link(o);o.visible_shadow=o.visible_diffuse=not(HALL and key[1]in('EDE6F4','C4B8D8'));o['ground']=key[0] in('cobble','slab') and NIGHT or key[3]==.001
    if key[0] in('cobble','slab','brick','plaster','tiles'):me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
print('built',round(time.time()-T0,1),sum(len(m.polygons) for m in bpy.data.meshes),flush=True)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));S.collection.objects.link(cam);S.camera=cam;cam.data.lens=lens;cam.data.clip_end=900
def aim(l,t):cam.location=l;cam.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler();VL.update()
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bgn=w.node_tree.nodes['Background'];bgn.inputs[0].default_value=(*hexl('6A6AC8' if NIGHT else 'CFC4F0' if HALL else 'A8A0E8'),1);bgn.inputs[1].default_value=.42 if NIGHT else .34 if HALL else .62
sun=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN'));S.collection.objects.link(sun);sun.data.angle=.004;sun.data.energy=.55 if NIGHT else 3.6;sun.data.color=hexl('9AB0FF') if NIGHT else hexl('FFE2B0');az={'d':(-.30,-.62,.66),'n':(.5,-.6,.8),'y':(-.55,-.75,.70),'h':(-.80,-.30,.42)}[NAME[0]];sun.rotation_euler=Vector(az).to_track_quat('Z','Y').to_euler()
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
MIR=os.environ.get('MIR');RAW=dict(np.load(f'{P}/pl/{NAME}_raw.npz')) if MIR else None
if not MIR:aim(loc,tgt);c,l=beauty(W,SPP)
print('beauty',round(time.time()-T0,1),flush=True)
geo=[]
for k in(() if MIR else('id','pos','nrm')):VL.material_override=ov(k);geo.append(shoot(W*2,1,.05,emi=True))
VL.material_override=None;print('geo',round(time.time()-T0,1),flush=True)
rc=rl=np.zeros((2,2,3),np.float32)
if NIGHT or HALL:
    for o in S.objects:
        if o.get('ground'):o.hide_render=True
    aim((loc[0],loc[1],-loc[2]),(tgt[0],tgt[1],-tgt[2]));rc,rl=beauty(W//2,max(12,SPP//2));rc,rl=rc[::-1],rl[::-1]
if MIR:RAW.update(rc=rc.astype(np.float16),rl=rl.astype(np.float16));np.savez(f'{P}/pl/{NAME}_raw.npz',**RAW);print('MIRROR',round(time.time()-T0,1),flush=True);sys.exit()
np.savez(f'{P}/pl/{NAME}_raw.npz',c=c.astype(np.float16),l=l.astype(np.float16),i=geo[0][...,0].astype(np.float32),p=geo[1],n=geo[2].astype(np.float16),rc=rc.astype(np.float16),rl=rl.astype(np.float16),cam=np.array([*loc,*tgt,lens]));print('SET',NAME,round(time.time()-T0,1),flush=True)
