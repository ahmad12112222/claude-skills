"""Inky cut-outs with alpha for the jump: colour picture + direction picture, lit afterwards by moon().   fig.py W H SPP SHOT OUT THREADS "frames" """
import os,sys,math,random,json
XARG=sys.argv[1:8];W_,H_,SPP_,SHOT_,OUT_,TH_,FR=XARG;I=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,I);sys.path.insert(1,os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('TOON_SUN','(-.55,-.55,.62)');J_=os.path.dirname(os.path.abspath(__file__))
__file__=I+'/film_scene.py'
import filmshots as FS
FS.SHOTS['n0']=dict(set='void',f0=0,dur=2.,n=24);sys.argv=['film.py',W_,H_,SPP_,'n0',OUT_,TH_,'[]'];src=open(I+'/film_scene.py').read()
src=src.replace("HERE=os.path.dirname(os.path.abspath(__file__))",f"HERE='{I}'");src=src[:src.index("setup();N_=")];exec(src)
W_,H_,SPP_,SHOT_,OUT_,TH_,FR=XARG;I=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';W,H=int(W_),int(H_)
def shin_():
    a=src.find('def shinemat');return
_f=open(I+'/film_scene.py').read();exec(_f[_f.index("def shinemat()"):_f.index("SHN=shinemat()")])
class Flap:   # a piece of cloth: at(u)=where it is sewn on, then it streams along the wind in travelling waves
    def __init__(s,name,m,m2=None,nu=14,nv=30,th=.007,line=1.35):
        s.nu,s.nv,s.th=nu,nv,th;n=(nu+1)*(nv+1);a=lambda i,j,k=0:k*n+i*(nv+1)+j;f=[]
        for i in range(nu):
            for j in range(nv):f+=[(a(i,j),a(i+1,j),a(i+1,j+1),a(i,j+1)),(a(i,j,1),a(i,j+1,1),a(i+1,j+1,1),a(i+1,j,1))]
        for j in range(nv):f+=[(a(0,j),a(0,j+1),a(0,j+1,1),a(0,j,1)),(a(nu,j),a(nu,j,1),a(nu,j+1,1),a(nu,j+1))]
        for i in range(nu):f+=[(a(i,nv),a(i+1,nv),a(i+1,nv,1),a(i,nv,1)),(a(i,0),a(i,0,1),a(i+1,0,1),a(i+1,0))]
        s.o=obj(name,[(0,0,0)]*(2*n),f,m,LN*line);s.o.modifiers['line'].use_rim=False
        if m2:s.o.data.materials.append(m2);s.o.data.materials.append(INK);[setattr(s.o.data.polygons[q],'material_index',2) for q in range(1,nu*nv*2,2)]
    def set(s,at,wind,L,t,side,flare=.4,amp=.06,k=5.,sp=1,ph=0,hem=.05,curl=0,q0=None):   # sp whole number = loops with t in 0..1
        wn=V(wind).normalized();P=[];N=[]
        for i in range(s.nu+1):
            u=i/s.nu;p0=V(at(u));sd=V(side(u)).normalized();no=wn.cross(sd).normalized();l=L*(1+hem*math.sin(u*17+ph)+hem*.8*math.sin(u*41+ph*2));st=V(q0(u)).normalized() if q0 else wn
            row=[p0];d=l/s.nv
            for j in range(1,s.nv+1):
                v=j/s.nv;b=min(1,v*3.2);dr=(st*(1-b)+wn*b).normalized();a=k*v-math.tau*sp*t+ph+u*1.7;w=amp*k*(.25+v)*math.cos(a);w2=amp*.5*k*1.9*(v)*math.cos(k*1.9*v-math.tau*2*sp*t+ph*2+u*3.1);row.append(row[-1]+(dr+no*(w+w2)+sd*(flare*(u-.5)*2*(.35+.65*v))+no*curl*v).normalized()*d)
            P+=row
        n=s.nv+1
        for i in range(s.nu+1):
            for j in range(n):a=P[min(i+1,s.nu)*n+j]-P[max(i-1,0)*n+j];b=P[i*n+min(j+1,n-1)]-P[i*n+max(j-1,0)];q=a.cross(b);N.append(q.normalized() if q.length>1e-9 else V((0,0,1)))
        c=[];[c.extend(p+q*s.th*.5) for p,q in zip(P,N)];[c.extend(p-q*s.th*.5) for p,q in zip(P,N)];s.o.data.vertices.foreach_set('co',c);s.o.data.update()
CO=mat('coatx','2A2D48','14152A',None);CL=mat('coatl','3A4068','1C1F3C',None);SC_=mat('scx','E8413A','8E1C3A',None);SC2=mat('scx2','FF6A4E','B22A40',None)
def person(yaw,mood='calm',lw=1.,line=1.):
    inkyset('stand',yaw,mood,fit='street',lw=lw);g=globals()
    for k,(a,b) in dict(coat=('2A2D48','14152A'),pant=('23263F','111224'),trim=('3A4068','1C1F3C'),shoe=('2C2F4C','131428'),sole=('8C94BE','4A4F7C')).items():
        m=h.M.get(k)
        if m:
            for n in m.node_tree.nodes:
                if n.type=='MIX':n.inputs[6].default_value=lin(b);n.inputs[7].default_value=lin(a);break
    g['TA']=[Flap('tailL',CO,CL,nu=22,nv=34),Flap('tailR',CO,CL,nu=22,nv=34)];g['SF']=[Flap('sfA',SC_,SC2,nu=5,nv=34,th=.012),Flap('sfB',SC_,SC2,nu=5,nv=30,th=.012)];h.scarfring(SC_,.088,.040,.012);h.lines(lw);noshade(h)
    [setattr(f.o.modifiers['line'],'thickness',LN*1.3*lw) for f in TA+SF]
def coat(t,wind,L=.75,amp=.06,flare=.35,sl=.62,yaw=0,sp=1,spread=1.0,k=5.,back=.55):   # tails hang from the sides and the back, so the front of him stays clear
    M=h.B['hips'];R3=M.to_3x3();bk=(R3@V((0,0,-1))).normalized();wd=V(wind).normalized()+bk*back
    for f,x in zip(TA,(1,-1)):
        g=lambda u:math.radians(22-114*u)
        A=lambda u,x=x:M@V((x*.170*math.cos(g(u)),.045,.152*math.sin(g(u))))
        sd=lambda u,x=x:R3@V((x*math.sin(g(u))*-1,0,x*0+math.cos(g(u))))*-1 if 0 else R3@V((-x*math.sin(math.radians(20+70*u)),0,-math.cos(math.radians(20+70*u))))
        ou=lambda u,x=x:R3@V((x*math.cos(g(u))*1.2,-.45,math.sin(g(u))*1.2))
        w=wd+R3@V((x*.34*spread,0,0));f.set(A,w,L,t,sd,flare*-1 if 0 else flare,amp,k,sp,ph=0 if x>0 else 1.3,hem=.06,q0=ou)
    N_=h.B['neck'];R4=N_.to_3x3();b2=(R4@V((0,0,-1))).normalized()
    for f,x,l in zip(SF,(1,-1),(sl,sl*.76)):
        A=lambda u,x=x:N_@V((x*.055+(u-.5)*.11,.015,-.125));f.set(A,V(wind).normalized()*.72+b2*(back+.75)+R4@V((x*.22,0,0)),l,t,lambda u:R4@V((1,0,0)),.05,amp*1.25,6.6,sp,ph=2+x,hem=.02,q0=lambda u:b2)
def base(yaw=0,**k):return ps(h,yaw,**k)
dn=(0,-.2,-1)
ACT_={}
def shot(f):ACT_[f.__name__]=f;return f
def fallpose(t,yaw,k=1):   # loose, knees soft, arms carried by the air; t loops 0..1
    w=lambda a,p,n=1:a*math.sin(math.tau*(n*t+p));P=ps(h,yaw,z=.10,hip=(w(3,.1),-6+w(3,.3),w(2,.6)),chest=(w(4,.2),4+w(3,.4),w(3,.7)),head=(w(3,.35),10+w(2.5,.5),-5+w(3,.8)),
        L=((.40+w(.02,.3),-.10+w(.03,.1),1.02+w(.035,.25)),(.75,-.25,-.35+w(.2,.4)),(.6,.5,-.3)),R=((-.38+w(.02,.6),-.02+w(.03,.4),.93+w(.03,.55)),(-.7,-.2,-.6+w(.2,.7)),(-.6,.5,-.3)))
    for q,x,a in(('.L',1,.0),('.R',-1,.5)):P['foot'+q]=(rot(yaw)@V((x*.075,.10+.06*(x>0)+w(.025,a),.0))+V((0,0,.18+.05*(x<0)+w(.02,a+.2))),yaw+x*10,38+w(6,a),0)
    return P
def hairw(t,up=1):swing(26*up+7*math.sin(math.tau*t),6*math.sin(math.tau*t+1)) if 0 else swing((-18*up+6*math.sin(math.tau*2*t),4),(-62*up+16*math.sin(math.tau*2*t-1),6))
@shot
def calm():
    person(-10,'calm',.62)
    def f(i,t):
        P=fallpose(t,-10);h.gest('relax','relax');h.solve(P);coat(t,(.30,.45,1),.78,.060,.42,.66);hairw(t);h.set('calm',lid=.08);cam_=(.35,-6,2.05);camat(cam_,(.03,0,.99),3.8,-14)
    return 60,f
@shot
def tiny():
    person(150,'calm',1.5)
    def f(i,t):P=fallpose(t,150);h.solve(P);coat(t,(.10,.1,1),.82,.075,.5,.62);hairw(t);camat((0,-7,-1.9),(0,0,1.0),4.1,0)
    return 30,f
@shot
def back():
    person(196,'calm',.5)
    def f(i,t):P=fallpose(t,196);h.solve(P);coat(t,(-.25,-.15,1),.95,.055,.5,.66);hairw(t);camat((-.35,-4,2.35),(-.10,0,1.46),2.15,14)
    return 45,f
@shot
def wide():
    person(20,'focused' if 0 else 'determined',1.2)
    def f(i,t):
        P=fallpose(t,20);P=ps(h,20,base=P,L=((.16,-.20,1.05),(-.2,-.2,1),(1,.2,-.3)),R=((-.16,-.22,1.02),(.2,-.2,1),(-1,.2,-.3)));h.gest('fist','fist');h.solve(P);coat(t,(.05,.25,1),1.05,.045,.75,.7,spread=1.4);hairw(t);camat((0,-7,-1.6),(0,0,1.02),4.3,0)
    return 30,f
@shot
def fist():
    person(-8,'determined',.42)
    A=ps(h,-8,z=.10,chest=(6,10,0),head=(-4,12,-4),R=((-.16,-.26,1.02),(.3,-.2,.9),(-1,.2,-.4)),L=((.34,-.16,.92),(.3,-.6,.5),(1,.3,-.3)));B=ps(h,-8,z=.10,chest=(-8,14,-3),head=(6,15,6),R=((-.11,-.33,1.13),(.55,-.1,.85),(-1,.1,-.5)),L=((.30,-.52,1.24),(-.10,-.35,1),(1,.2,-.5)))
    def f(i,t):
        s=i/30;P=poses([(0,A),(.20,B,dict(d=.13,over=.14))],s);P['headR']=tuple(a+b for a,b in zip(P['headR'],(0,.6*math.sin(s*31),.6*math.sin(s*27))));h.gest('fist','fist');h.solve(P);coat(s*1.4,(.15,.5,1),.95,.05,.6,.6,spread=1.3);hairw(s*1.4,.8);h.set('calm' if s<.10 else 'determined',lid=.08) if s<.10 else h.set('determined',lid=1.25 if s<.3 else 1.);camat((.10,-4,1.2),(-.02,0,1.57),2.36-.10*ez(s/1.2),-5)
    return 56,f
@shot
def land():   # drop in, fist into the street, hold, then rise.  seen from behind
    Y=168;person(Y,'calm',.85);K=pose('kneel',Y,0,0);K.pop('g');D=fallpose(0,Y);D=shift(D,(0,0,2.2));D=ps(h,Y,base=D,R=((-.20,-.30,.80),(0,-.3,-1)),L=((.40,.12,1.30),(.6,.2,.6)));LO=cp(K);LO=shift(LO,(0,0,-.07),False);UP_=ps(h,Y,head=(0,0,0),L=((.24,-.02,.66),dn),R=((-.24,-.02,.66),dn))
    def f(i,t):
        s=i/30;c=.16;fall_=max(0,1-s/c)
        if s<c:P={k:v for k,v in poses([(0,D),(.03,K,dict(d=.12,ant=0,over=0))],s).items()};P=shift(P,(0,0,1.9*fall_**1.0))
        else:P=poses([(0,LO),(c+.01,K,dict(d=.18,ant=0,over=.25)),(1.55,UP_,dict(d=.62,ant=.10,over=.05,ta=.25))],s)
        h.gest('open','fist');h.solve(P);q=math.exp(-max(0,s-c)*2.6);w=(.0+.15*math.sin(s*3),.25+.5*q,-1+1.95*q) if s>=c else (0,.1,1);coat(s*1.3,w,.62,.035+.03*q,.35,.55,k=4,back=.12+.5*q);k=ring(s-c,3.6,11) if s>c else 0;swing((-30*k-8*fall_,4),(-70*k-30*fall_,6));camat((0,-7,1.0),(0,0,1.02),4.3,0)
    return 122,f
globals()['h']=None
N_,F_=ACT_[SHOT_]() ;OUTD=OUT_;os.makedirs(OUTD,exist_ok=True);SHN=shinemat();ids={id(q[0][0]) for q in hair}
for p in h.parts:p[0].pass_index=2 if id(p[0]) in ids else 1
k_=max((p for p in h.parts if id(p[0]) not in ids and p[0].data.materials and p[0].data.materials[0]==getattr(h,'FM',0)),key=lambda p:len(p[0].data.vertices));k_[0].pass_index=3
for f in TA+SF:f.o.pass_index=1
VL=bpy.context.view_layer;IS=S.render.image_settings
for i in(range(N_) if FR=='all' else eval(FR)):
    d=f'{OUTD}/{SHOT_}_{i:03d}'
    if os.path.exists(d+'_n.png'):continue
    F_(i,i/N_);[setattr(o,'hide_render',True) for o in C.objects if o.type=='MESH' and o.material_slots and o.material_slots[0].material==SHADOW]
    IS.file_format='PNG';IS.color_mode='RGBA';IS.color_depth='8';S.view_settings.view_transform='Standard';S.cycles.samples=SPP;VL.material_override=None;S.render.filepath=d+'_c.png';bpy.ops.render.render(write_still=True)
    md=[m for o in C.objects for m in o.modifiers if m.name=='line' and m.show_render];[setattr(m,'show_render',False) for m in md];VL.material_override=SHN;S.view_settings.view_transform='Raw';S.cycles.samples=2;S.render.filepath=d+'_n.png';bpy.ops.render.render(write_still=True);[setattr(m,'show_render',True) for m in md]
print('DONE',SHOT_)
