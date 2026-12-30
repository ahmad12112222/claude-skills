"""People of the lie film as cut-outs.   act.py SHOT OUT THREADS "frames|all" [W H SPP]
Shots are mostly data: who stands where, a list of (time, pose) and (time, face).  See shots.py."""
import os,sys,math,random,json
AX=sys.argv[1:];AS_,AO_,TH=AX[:3];AF_=AX[3] if len(AX)>3 else 'all';WW,HH,SPN=(AX[4:7] if len(AX)>6 else ('1920','1080','4'))
D_LIE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D_LIE);J=os.path.join(D_LIE,'..','jump','fig.py');src=open(J).read();__file__=J
sys.argv=['fig',WW,HH,SPN,'x',AO_,TH,'[]'];exec(src[:src.index("CO=mat('coatx'")])
G0_=set(globals());import cast5,timeline as TL
W,H=int(WW),int(HH);SPP=int(SPN)
import hero_v4 as _h4
FIT_=dict(coat=('F4B73C','A8643C'),trim=('2E3A66','1A2144'),pant=('3C4A78','222B50'),shoe=('E8503E','8E2A3A'),sole=('F6F3FB','ACA6C6'),ac=('E8503E','8E2A3A'))   # his clothes for this film: mustard jacket, navy trousers, red stripes
_h4.FITS['street']=tuple(FIT_[k] for k in('coat','trim','pant','shoe','sole','ac'))
_h4.Hero4.folds=lambda *a,**k:None   # no dark patches on his clothes
dn=(0,-.2,-1);F0=(0,0,0)
# ------------------------------------------------ faces: one word works for him and for everybody else
FACE=dict(calm={},smile=dict(mood=1.2,by=.3),happy=dict(mood=1.5,vis='E',by=.6),laugh=dict(mood=1.7,vis='A',by=.9,lid=.45),sad=dict(mood=-1.2,by=.4,lid=.75,gy=-.5),worried=dict(mood=-1.0,by=1.2,lid=1.15),scared=dict(mood=-1.4,vis='O',by=1.5,lid=1.35),
 shocked=dict(mood=-.6,vis='O',by=1.7,lid=1.35),angry=dict(mood=-1.0,brow=1.3,lid=.8),shout=dict(mood=-.6,vis='A',brow=.8,lid=1.1),suspicious=dict(mood=-.3,brow=.7,lid=.55,by=-.2),smirk=dict(mood=1.2,brow=.3,lid=.62),greedy=dict(mood=1.8,vis='E',brow=.5,lid=1.15),deadpan=dict(mood=-.3,lid=.6),
 up=dict(gy=1,lid=1.2,by=.8,vis='rest'),awe=dict(gy=.9,lid=1.35,by=1.4,vis='O'),down=dict(gy=-1.3,lid=.6,mood=-.3),cry=dict(mood=-1.7,vis='E',by=1.1,lid=.5),kind=dict(mood=1.0,by=.7,lid=.8),closed=dict(lid=.05,mood=.5),stern=dict(mood=-.9,brow=.9,lid=.75))
INKY=dict(happy='smile',up=('calm',dict(gy=3.5,lid=1.0)),awe='awe',down=('sad',dict(gy=-4.5,lid=.62,ba=-9)),lie=('worried',dict(gy=-4.5,lid=.62,mouth='flat2')),kind=('calm',dict(lid=.85,mouth='smile',ba=-6,by=20)),stern='focused',cry='crying',closed=('peace',{}),greedy='smirk',forced=('worried',dict(mouth='smile',by=23)))
MTALK=dict(rest=None,E='o2',A='laugh',O='o')
def envl(k,i):   # how wide the mouth is, 25 times a second, from the voice itself
    f=os.path.join(D_LIE,'vo','env.json');return json.load(open(f))[f'{k}{i}']
class Act:
    def __init__(s,who,pos=(0,0),yaw=0,K=None,M=None,T=(),k=1,lw=1.,pz='calm',G=None,ph=None,live=1,KK=None,PS=None,J=(),fix=None,W=None,base=None,z=0,sit=0):
        s.who=who;s.yaw=yaw;s.T=T;s.live=live;s.J=J;s.fix=fix;s.WK=W;s.KG=KK;s.PS=PS;s.pos=V((pos[0],pos[1],z));s.ph=ph if ph is not None else (hash(who)%7 if 0 else sum(map(ord,who))%7)*.9;s.G=G or [(0,'relax','relax')];s.M=M or [(0,'calm')]
        if who=='INKY':
            inkyset('stand',yaw,'calm',fit='street',lw=lw);s.e=h;s.kk=k;noshade(h);h.lines(lw);h.P0=dict(h.PP) if hasattr(h,'PP') else None;s.HY=globals()['HY']
            P=stand(h,yaw,yaw-4);s.e.P0=dict(P);short(s.WK[0][1] if s.WK else 0)
        else:s.e=side(who,(pos[0],pos[1],z),yaw,scale=k,lw=lw,pz=pz);s.kk=CAST[who]['k']*k;s.e.lines(lw)
        s.k=s.kk;e=s.e;s.KY=[]
        if sit:base=seatpose(e,yaw,sit)
        for q in(K or [(0,{})]):
            t,d,*o=q;P=react(e,yaw,d) if isinstance(d,str) else d if 'pelvis' in d else ps(e,yaw,base,**d);s.KY.append((t,P,*o))
        for k_ in {k for _,P,*_ in s.KY for k in P}:
            v0=next(P[k_] for _,P,*_ in s.KY if k_ in P);[P.setdefault(k_,v0) for _,P,*_ in s.KY]
        s.at0=s.pos.copy()
    def __call__(s,t,add=None):
        P=poses(s.KY,t) if len(s.KY)>1 else cp(s.KY[0][1])
        if s.live:P=alive(P,t,s.ph) if s.live==1 else breathe(P,t,s.ph,s.live)
        for j in s.J:
            if j[0]=='hop':P=hop(P,t-j[1],*(j[2:] or (.12,.34)))
        if s.fix:P=s.fix(s,P,t) or P
        g=[q for q in s.G if q[0]<=t][-1];s.e.gest(*g[1:3]);s.P=P;pos=s.pos;kk=s.kk*(poses1(s.KG,t) if s.KG else 1);pos=V(poses1([(q[0],V(q[1])) for q in s.PS],t)) if s.PS else pos
        s.e.W=Matrix.Translation(pos)@Matrix.Diagonal((kk,kk,kk,1));s.WK and s.who=='INKY' and short(poses1(s.WK,t));s.e.solve(P);m=[q for q in s.M if q[0]<=t][-1];kw=dict(m[2]) if len(m)>2 else {};v=None
        for q in s.T:
            t0,name,i=q[:3];E_=envl(name,i);n=int((t-t0)*25)
            if 0<=n<len(E_):a=E_[n];v='rest' if a<.16 else 'E' if a<.42 else 'A' if (n//3)%2 or a>.8 else 'O'
        blink=(t+s.ph)%3.3<.09 and t>.3
        if s.who=='INKY':
            swing(*s.hair(t));f=INKY.get(m[1],m[1]);f,kk_=f if isinstance(f,tuple) else (f,{});kk_=dict(kk_,**kw)
            if v and v!='rest':kk_['mouth']=MTALK[v]
            if blink and 'closed' not in kk_ and f not in('laugh','scream','hurt','happytears'):kk_['closed']=3
            s.e.set(f,**kk_)
        else:
            f=dict(FACE.get(m[1],{}));f.update(kw)
            if v:f['vis']=v
            if blink:f['lid']=.05
            s.e.face_(f)
        return P
    def hair(s,t):
        ev=[(q[0],q[1]) for q in getattr(s,'JH',())]+[(q[0]+.03,1. if i%2 else -1.) for i,q in enumerate(s.KY[1:])];a=sum(k*ring(t-e,4.5,13) for e,k in ev);b=sum(k*ring(t-e-.05,3.8,11) for e,k in ev);return((3*a+1.5*math.sin(t*1.7),9*a),(6*b+3*math.sin(t*1.7-.9),30*b))
def poses1(K,t):   # a number that snaps from value to value
    v=K[0][1]
    for (a,b),(c,d) in zip(K,K[1:]):v+=(d-b)*snap(t-c,.12,.25,.0)
    return v
def seatpose(e,yaw,z):   # on something z high (in his own scale)
    f=rot(yaw);P=cp(e.P0);P['pelvis']=V((0,0,z+.09));P['hipR']=(yaw,-4,0);P['chestR']=(yaw,6,0);P['headR']=(yaw,2,0)
    for q,s_ in(('.L',1),('.R',-1)):P['foot'+q]=(f@V((s_*.10,-.36,.09)),yaw+s_*6,0,0);P['hand'+q]=f@V((s_*.13,-.24,z+.22));P['handD'+q]=f@V((-s_*.2,-1,-.2)).normalized();P['pole'+q]=f@V((s_*1,.4,-.3))
    return P
ANK={}
def short(a):   # a = how many times too small his clothes are: the trouser legs and sleeves ride up, bare white shows
    e=h;SKN=flatskin()
    if not ANK:
        for q in('.L','.R'):
            for b in('shin','fore'):
                ANK[b+q]=[(p,p[2].copy()) for p in e.parts if p[1]==b+q];L_=.29 if b=='shin' else .24;r=(.038,.034) if b=='shin' else (.034,.029);e.add(b+q,limb(L_,*r,1,20,8),SKN,line=LN*.9);n=e.parts[-1];n[0].name='ank'+b+q;ANK['s'+b+q]=n
                g=n[2].copy() if hasattr(n[2],'copy') else Matrix.Identity(4);ys=[c[1] for c in n[0].bound_box];zs=[c[2] for c in n[0].bound_box]
                n[2]=(Matrix.Rotation(rad(-90),4,'X') if max(zs)-min(zs)>max(ys)-min(ys) else Matrix.Identity(4))@g
                mx=max((n[2]@V(c)).y for c in n[0].bound_box);mn=min((n[2]@V(c)).y for c in n[0].bound_box)
                if mx<.1:n[2]=Matrix.Rotation(rad(180),4,'X')@n[2]
    for k,v in ANK.items():
        if k[0]=='s' and k[1:5] in('shin','fore'):v[0].hide_render=a<.02;[setattr(m,'show_render',a>=.02) for m in v[0].modifiers];continue
        c=1-a*(.95 if k[:4]=='shin' else .60)
        for p,m0 in v:p[2]=Matrix.Diagonal((1,c,1,1))@m0
def flatskin():
    m=bpy.data.materials.get('anksk')
    return m or mat('anksk','FAF9FD','B6AED2',None)
# ------------------------------------------------ things people hold
class Prop:
    def __init__(s,*o):s.o=[q for q in o if q];s.m=[q.matrix_world.copy() for q in s.o]
    def at(s,M):
        for o,m in zip(s.o,s.m):o.matrix_world=M@m
    def show(s,on):
        for o in s.o:o.hide_render=not on
def palm(a,q,d=.07):return a.e.W@(a.P['hand'+q]+a.P['handD'+q]*d)
def held(a,q,d=.07,R=None):   # a matrix at the hand: y along the fingers, z out of the palm
    p=palm(a,q,d);y=V(a.P['handD'+q]).normalized();z=V(a.P.get('handN'+q,(0,-1,0)));z=(z-y*z.dot(y));z=z.normalized() if z.length>.05 else y.orthogonal().normalized();x=y.cross(z);M=Matrix((x,y,z)).transposed().to_4x4();M.translation=p;return M
_ss=open(os.path.join(D_LIE,'sets.py')).read();exec(_ss[_ss.index("def dk("):_ss.index("def fg(")]);exec(_ss[_ss.index("def car("):_ss.index("def words(")])
def hems(a,x):   # trouser legs of anybody else ride up
    e=a.e
    if not hasattr(e,'hm'):
        e.hm=[(p,p[2].copy()) for p in e.parts if p[1][:4]=='shin']
        for q in('.L','.R'):e.add('shin'+q,limb(.30,.040,.036,1,20,8),e.M['skin'],line=LN*.9)
    for p,m0 in e.hm:p[2]=Matrix.Diagonal((1,1-x*.95,1,1))@m0
def paint_all(a,m):
    for p in a.e.parts:
        for sl in p[0].material_slots:sl.material=m
def onback(e,yaw,o=(0,0,0)):   # on his back, seen from above: arms and legs loose
    P=cp(e.P0);o=V(o);P['pelvis']=V((0,0,.30))+o;P['hipR']=(0,-90,0);P['chestR']=(0,-90,0);P['headR']=(0,-90,0)
    for q,s_ in(('.L',1),('.R',-1)):P['foot'+q]=(V((s_*.20,-.66,.26))+o,s_*18,-60,0);P['hand'+q]=V((s_*.50,.40,.28))+o;P['handD'+q]=V((s_*.9,.45,0)).normalized();P['pole'+q]=V((s_*.3,-1,-.2));P['handN'+q]=V((0,0,1))
    return P
def picq(nm,w,h_,draw,res=500):   # a drawn sheet of paper, centred, facing -y
    W2,H2=int(w*res),int(h_*res);im=Image.new('RGB',(W2,H2));draw(ID_.Draw(im),W2,H2);p=f'{AO_}/{AS_}_{nm}_{os.getpid()}.png';im.save(p);m=bpy.data.materials.new(nm);m.use_nodes=True;m.use_backface_culling=False;t=m.node_tree;t.nodes.clear();i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(p);e=t.nodes.new('ShaderNodeEmission');t.links.new(i.outputs[0],e.inputs[0]);o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0])
    q=obj(nm,[(-w/2,0,-h_/2),(w/2,0,-h_/2),(w/2,0,h_/2),(-w/2,0,h_/2)],[(0,1,2,3)],m);l=q.data.uv_layers.new(name='UV');[setattr(l.data[k],'uv',u) for k,u in enumerate(((0,0),(1,0),(1,1),(0,1)))];b=obj(nm+'b',[(-w/2-.006,.004,-h_/2-.006),(w/2+.006,.004,-h_/2-.006),(w/2+.006,.004,h_/2+.006),(-w/2-.006,.004,h_/2+.006)],[(0,1,2,3)],INK);return [q,b]
def mic(s_=1):return Prop(*[cyl(0,0,.022*s_,-.16*s_,.02*s_,mat('mch','3A3A4E','1C1C2C',None),.006,1.25),ball(0,0,.055*s_,.042*s_,mat('mcb','B8BED0','62688A',None),.007),cyl(0,0,.031*s_,.012*s_,.026*s_,mat('mcg','F2C14E','A8683E',None),.004)])
def can(s_=1):   # a drink that does not exist
    b=mat('cn','E23B6E','8A1E5A',None);t=mat('cnt','E4E6F2','8C90B4',None);w=flat('cnw','FFF4D8');r=.036*s_;return Prop(cyl(0,0,r,-.065*s_,.055*s_,b,.007),cyl(0,0,r*.86,.055*s_,.066*s_,t,.005),cyl(0,0,r*.86,-.074*s_,-.065*s_,t,.005,1.1),*[ns(obj('fz',[(r*1.03*math.sin(a+d),-r*1.03*math.cos(a+d),z*s_) for d,z in((-.35,z0),(.35,z0+.012),(.35,z0+.030),(-.35,z0+.018))],[(0,1,2,3)],w)) for a in(0,2.1,4.2) for z0 in(-.035,.0)])
import ast as _a
if os.environ.get('COLL'):print('COLLIDE',[n for f_ in('act.py','shots.py') for q_ in _a.parse(open(os.path.join(D_LIE,f_)).read()).body for n in ([q_.name] if hasattr(q_,'name') else [x.id for x in getattr(q_,'targets',[]) if hasattr(x,'id')]) if n in G0_])
exec(open(os.path.join(D_LIE,'shots.py')).read())
def run_shot():
    global C_JSON
    q=SHOTS[AS_];f,camd=q['f']();n=round(q['dur']*q['fps'])+1;VL=bpy.context.view_layer;IS=S.render.image_settings;os.makedirs(AO_,exist_ok=True)
    camat(*camd);json.dump(dict(loc=list(cam.location),rot=list(cam.rotation_euler),lens=cam.data.lens),open(f'{AO_}/{AS_}.json','w'))
    if AF_=='cam':return
    IS.file_format='PNG';IS.color_mode='RGBA';IS.color_depth='8';S.render.film_transparent=True
    if h is not None:
        ids={id(q[0][0]) for q in hair}
        for p in h.parts:p[0].pass_index=2 if id(p[0]) in ids else 1
        k_=max((p for p in h.parts if id(p[0]) not in ids and p[0].data.materials and p[0].data.materials[0]==getattr(h,'FM',0)),key=lambda p:len(p[0].data.vertices));k_[0].pass_index=3
        SHN=shinemat()
    for i in(range(n) if AF_=='all' else eval(AF_.replace('N_',str(n)))):
        d=f'{AO_}/{AS_}_{i:04d}'
        if i<0 or i>=n or os.path.exists(d+'_s.png'):continue
        t=i/q['fps'];f(t);VL.update()
        for e in ([h] if h is not None else [])+A_E:
            ov=[(k,round(v,2)) for k,v in e.reach.items() if v>1.02]
            if ov:print('REACH',AS_,i,getattr(e,'kind','INKY'),ov)
        [setattr(o,'hide_render',True) for o in C.objects if o.type=='MESH' and o.material_slots and o.material_slots[0].material==SHADOW]
        S.view_settings.view_transform='Standard';S.cycles.samples=SPP;VL.material_override=None;S.render.filepath=d+'_c.png';bpy.ops.render.render(write_still=True)
        if h is not None and not q.get('noink'):
            md=[m for o in C.objects for m in o.modifiers if m.name=='line' and m.show_render];[setattr(m,'show_render',False) for m in md];VL.material_override=SHN;S.view_settings.view_transform='Raw';S.cycles.samples=2;S.render.filepath=d+'_n.png';bpy.ops.render.render(write_still=True);[setattr(m,'show_render',True) for m in md]
        shadow(d+'_s.png',q.get('sun'))
import cv2,numpy as np
_MC={}
def shadow(path,sun=None):   # soft contact shadow: every part pressed on the floor along the light
    im=np.zeros((H//2,W//2),np.uint8);cm=cam.matrix_world.inverted();CM=np.array(cm);f=cam.data.lens/36*W/2;sx,sy=sun or (.75,.42);z0=0
    for e in ([h] if h is not None else [])+A_E:
        fz=getattr(e,'floor',0)
        for p_ in e.parts:
            o=p_[0]
            if o.hide_render or not o.data.polygons or o.name.startswith('ank'):continue
            if h is not None and e is h and o.pass_index==2:continue
            me=o.data;n=len(me.vertices);co=np.empty(n*3,np.float32);me.vertices.foreach_get('co',co);co=np.c_[co.reshape(-1,3),np.ones(n,np.float32)]
            if o.name not in _MC:me.calc_loop_triangles();tr=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',tr);_MC[o.name]=tr.reshape(-1,3)
            p=co@np.array(o.matrix_world).T;zz=p[:,2]-fz;p[:,0]+=zz*sx;p[:,1]+=zz*sy;p[:,2]=fz;p=p@CM.T;z=np.maximum(-p[:,2],.05);x=np.c_[W/4+f*p[:,0]/z,H/4-f*p[:,1]/z];x=np.clip(x,-4000,8000)
            for q in (x[_MC[o.name]]*16).astype(np.int32):cv2.fillConvexPoly(im,q,255,cv2.LINE_8,4)
    cv2.imwrite(path,cv2.GaussianBlur(im,(0,0),.8))
run_shot();print('DONE',AS_)
