"""Shared by every room in Hobbleton School: glazed green tiles below, cream above, old wood, big windows, a street outside."""
import sys;from sets import *
reset()
def start():
    return bpy.context.scene
GOLD=mat('D69A34',.34,.16,.12,14,coat=.5);CRW=mat('F3E3C4',.9,.07,.12,24);CR=mat('FBF2DE',.75,.05,.08,20);WD=mat('7A452C',.45,.16,.14,5,'woodz',coat=.3);WX=mat('9A5E36',.42,.16,.14,5,'woodx',coat=.35);OAK=mat('D2A062',.5,.14,.12,5,'woodx',coat=.2);DK=mat('4A2A40',.6,.1,.1,12)
def texm(f):
    m=bpy.data.materials.new('p');m.use_nodes=True;t=m.node_tree;p=t.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=.6;i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(os.path.abspath(f));t.links.new(i.outputs[0],p.inputs['Base Color']);return m
def quad(v,m):o=obj(v,[(0,1,2,3)],m);u=o.data.uv_layers.new();[setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];return o
def tiles(x0,x1,y,z0,z1,ax='x',face=-1,cols=('2F8A78','3A9A86','287A6C','45A892'),s=.20,hh=.10,seed=1):   # a wall of glazed brick tiles, each a little different
    r=np.random.default_rng(seed);b=Batch(seed);n=int(round((x1-x0)/s));k=int(round((z1-z0)/hh))
    for j in range(k):
        for i in range(-1,n+1):
            a=x0+(i+.5*(j%2))*s;c0,c1=max(x0,a+.006),min(x1,a+s-.006)
            if c1-c0<.02:continue
            c=((c0+c1)/2,z0+(j+.5)*hh);hx=(c1-c0)/2
            p=(c[0],y+face*.012,c[1]) if ax=='x' else (y+face*.012,c[0],c[1]);h=(hx,.014,hh/2-.005) if ax=='x' else (.014,hx,hh/2-.005);b.box(p,h,cols[r.integers(len(cols))],None,.05)
    o=b.done(mat('FFFFFF',.16,.06,.05,20,attr=1,coat=.8),bevel=.004,seg=1);m=mat('D8C8A4',.9)
    box(((x0+x1)/2,y+face*.002,(z0+z1)/2) if ax=='x' else (y+face*.002,(x0+x1)/2,(z0+z1)/2),((x1-x0)/2,.006,(z1-z0)/2) if ax=='x' else (.006,(x1-x0)/2,(z1-z0)/2),m,0);return o
def checker(x0,x1,y0,y1,s=.55,c=('EADFC6','7FB8A4'),seed=3,diag=0):
    b=Batch(seed);nx,ny=int((x1-x0)/s)+1,int((y1-y0)/s)+1
    for i in range(nx):
        for j in range(ny):x,y=x0+(i+.5)*s,y0+(j+.5)*s;b.add([(x-s/2+.004,y-s/2+.004,0),(x+s/2-.004,y-s/2+.004,0),(x+s/2-.004,y+s/2-.004,0),(x-s/2+.004,y+s/2-.004,0)],[(0,1,2,3)],c[(i+j)%2],.03)
    b.done(mat('FFFFFF',.14,.05,.03,6,attr=1,coat=.7));box(((x0+x1)/2,(y0+y1)/2,-.03),((x1-x0)/2+.3,(y1-y0)/2+.3,.027),mat('8A7A62',.8),0)
def blob(c,R,col,sq=(1,1,.92),sd=0):
    q=np.random.default_rng(sd);n,k=40,22;K=q.normal(size=(60,3));K/=np.linalg.norm(K,axis=1)[:,None];v=[]
    for j in range(k+1):
        for i in range(n):a,t=2*math.pi*i/n,math.pi*j/k;d=A(math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t));mm=np.max(K@d);v.append(A(*c)+A(*sq)*d*R*(.90+.16*max(0,(mm-.86)/.14)**.6))
    obj(v,[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(k) for i in range(n)],mat(col,.95,.42,1.,40),smooth=1)
def tree(x,y,z=0,h=3.2,s=1.,sd=0,cols=('6CBB4E','84CC5E','58A844')):
    tube([(x,y,z-.1),(x+.05*s,y,z+h*.4),(x,y,z+h*.7)],[.15*s,.11*s,.08*s],mat('7A4E34',.9));[blob((x+a*s,y+b*.1*s,z+h*.82+b*s),R*s,cols[(k+sd)%3],sd=sd*5+k) for k,(a,b,R) in enumerate(((0,.45,.85),(-.72,.06,.60),(.72,.10,.62),(.1,.95,.55)))]
def street(y,x0,x1,z=0,seed=1,face=1,step=3.3):   # a terrace of painted houses with shutters and shops
    r=np.random.default_rng(seed)
    for i,x in enumerate(np.arange(x0,x1,step)):
        h=5.2+.8*(i%3);c=('F2CFA0','EFA98C','C8DCCB','F6E4BC','F0BE9C','D8C4E0')[(i+seed)%6];box((x,y+face*.6,z+h/2),(step/2-.02,.6,h/2),mat(c,.9,.06,.1,18),0);f=y-.0*face;q=-face
        rf=mat(('C8583E','8A5A6A','D26A48')[i%3],.9,.25,.6,14);obj([(x-step/2-.1,y-face*.22,z+h-.05),(x+step/2+.1,y-face*.22,z+h-.05),(x+step/2+.1,y+face*1.0,z+h+1.3),(x-step/2-.1,y+face*1.0,z+h+1.3)],[(0,1,2,3)],rf);box((x,y-face*.06,z+h-.10),(step/2,.10,.07),CR,0)
        sc=('3E8A7A','C8503E','4A6AA8','8A5A9A')[(i+1)%4]
        for a in(-.85,.0,.85):
            for zz in(2.5,4.0):
                if zz<h-.9:box((x+a,y-face*.02,z+zz),(.24,.03,.44),mat('6AA0C0',.2,coat=.6),0);[box((x+a+k*.36,y-face*.05,z+zz),(.10,.03,.46),mat(sc,.8),0) for k in(-1,1)];box((x+a,y-face*.08,z+zz-.50),(.36,.07,.04),CR,0)
        box((x,y-face*.03,z+.95),(step/2-.25,.03,.80),mat('5A7A8A',.15,coat=.7),0);box((x,y-face*.06,z+.16),(step/2-.15,.06,.16),mat(sc,.7),0);st=mat(sc,.85)
        for k in range(8):w=(step-.3)/8;a0=x-step/2+.15+k*w;obj([(a0,y-face*.05,z+2.0),(a0+w,y-face*.05,z+2.0),(a0+w,y-face*.75,z+1.62),(a0,y-face*.75,z+1.62)],[(0,1,2,3)],st if k%2 else CR);obj([(a0,y-face*.75,z+1.62),(a0+w,y-face*.75,z+1.62),(a0+w/2,y-face*.75,z+1.46)],[(0,1,2)],st if k%2 else CR)
def car(x,y,c,rot=0,z=0):
    M=Rz(rot);P=lambda *q:A(x,y,z)+M@A(*q);rb(P(0,0,.52),(1.45,.62,.26),.16,mat(c,.25,.05,.03,10,coat=.9),M);rb(P(-.10,0,.98),(.82,.54,.30),.18,mat('2A3A50',.1,coat=.9),M);rb(P(-.10,0,1.25),(.70,.50,.06),.05,mat(c,.25,coat=.9),M)
    for a in(-.88,.88):
        for b in(-.60,.60):lathe(P(a,b,.30),[(0,-.10),(.28,-.10),(.30,-.06),(.30,.06),(.28,.10),(0,.10)],mat('2A2434',.7),24,M@Rx(90));lathe(P(a,b*1.02,.30),[(0,-.10),(.15,-.10),(.15,.10),(0,.10)],mat('D8DCE8',.3,coat=.5),18,M@Rx(90))
    for b in(-.42,.42):lathe(P(1.44,b,.58),[(0,-.03),(.10,-.02),(.10,.02),(0,.03)],mat('FFF4CC',.3,emit=.6),16,M@Ry(90))
def coat(x,y,z,c,sc=None,ax='x',face=-1):   # somebody's coat on a hook
    o=(lambda a,b,zz:(x+a,y+face*b,zz)) if ax=='x' else (lambda a,b,zz:(y+face*b,x+a,zz));lathe(o(0,.06,z+.06),[(0,-.03),(.022,-.02),(.022,.02),(0,.03)],GOLD,12);P=[]
    pr=[(.05,.05,.03),(.13,.08,-.03),(.15,.10,-.20),(.16,.11,-.45),(.19,.12,-.72),(.17,.11,-.76)]
    v=[];n=14
    for w,d,zz in pr:v+=[o(w*math.cos(t),.075+d*.6*max(-.5,math.sin(t))*.8,z+zz) for t in np.linspace(0,2*math.pi,n,endpoint=False)]
    obj(v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pr)-1) for j in range(n)],mat(c,.95,.12,.3,16),smooth=1)
    if sc:tube([o(-.05,.14,z+.01),o(0,.17,z-.10),o(.03,.17,z-.42)],[.035,.04,.045],mat(sc,.95,.2,.5,24))
def satchel(p,c,rot=0):M=Rz(rot);P=lambda *q:A(*p)+M@A(*q);rb(P(0,0,.17),(.17,.09,.17),.05,mat(c,.8,.1,.2,14),M);rb(P(0,-.08,.11),(.12,.035,.08),.03,mat(c,.8,.1,.2,14),M);[box(P(q,-.085,.22),(.018,.012,.10),mat('E8B03A',.5),.004,M) for q in(-.07,.07)]
def lampg(x,y,z,c='2F8A78'):tube([(x,y,z),(x,y,z-.55)],.010,DK,sp=0);lathe((x,y,z-.80),[(.26,0),(.20,.12),(.07,.22),(.04,.27)],mat(c,.35,coat=.6),30,cap=0);lathe((x,y,z-.80),[(.0,.0),(.10,.03),(.10,.10),(0,.13)],mat('FFF0C0',.5,emit=3.2),18)
def clock(x,y,z,R=.22,ax='x',face=-1,t=(8,55)):
    rt=Rx(90) if ax=='x' else Ry(90);lathe((x,y,z),[(0,-.03),(R,-.03),(R,.03),(0,.03)],mat('7A2E3A',.4,coat=.5),40,rt);d=A(0,face*.034,0) if ax=='x' else A(face*.034,0,0);lathe(A(x,y,z)+d*1.05,[(0,-.003),(R*.86,-.003),(R*.86,.003),(0,.003)],mat('FBF6E8',.5),40,rt)
    u=A(1,0,0) if ax=='x' else A(0,1,0)
    for L,a,w in((R*.45,(t[0]%12+t[1]/60)*30,.014),(R*.70,t[1]*6,.010)):e=u*math.sin(math.radians(a))*L*(-face if ax=='x' else face)*(1 if ax!='x' else 1)+A(0,0,math.cos(math.radians(a))*L);tube([A(x,y,z)+d*1.25,A(x,y,z)+d*1.25+e],w,DK,sp=0)
def plantp(x,y,h=1.2,pot='C8703E',sd=1):plant((x,y,0),h,pot,sd)
def sunroom(sun=(52,0,-34),p=8.5,am=1.5,col='FFE2AE'):light(sun,p,('6CC0F4','EAF6FC'),am,1.0,col)
def fill(x,y,z,e,s=5,c='FFF2E0'):l=bpy.data.lights.new('f','AREA');l.energy=e;l.size=s;l.color=lin(c)[:3];o=bpy.data.objects.new('f',l);o.location=(x,y,z);bpy.context.scene.collection.objects.link(o)
ENDW=[]
def endwall(f):   # the wall behind the camera: only there when somebody looks at it
    n0=set(bpy.data.objects);f();ENDW.extend(o for o in bpy.data.objects if o not in n0)
def go(CAMS):
    D,W,H,SP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);os.makedirs(D,exist_ok=True)
    for k in sys.argv[5:]:
        for o in ENDW:o.hide_render=k!='K'
        e,g,l,f,ap=CAMS[k];shoot(e,g,l,f'{D}/{k}.png',W,H,SP,f,ap);print(k,'painted',flush=True)
