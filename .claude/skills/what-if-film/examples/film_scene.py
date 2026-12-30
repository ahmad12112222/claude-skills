"""Animated scenes for the adapt film.  args: W H SPP SHOTNAME OUT THREADS ["frames"]   (12 drawings a second)"""
import os,sys,re,math,random,time
NAME=sys.argv[4];FR=sys.argv[7] if len(sys.argv)>7 else 'all';HERE=os.path.dirname(os.path.abspath(__file__))
import filmshots as FS
SPEC=FS.SHOTS[NAME];SET=SPEC['set']
sys.argv[4]=('c_' if SET in('roof','sunset') else 'x_')+NAME
if SET=='roof':os.environ['CITYTIME']='night'
if SET=='sunset':os.environ['CITYTIME']='sunset'
_A=open(os.path.join(HERE,'look_frames.py')).read();_S=open(os.path.join(HERE,'school.py')).read()
_h=_A[:_A.index("if SHOT=='cast':")]
# remember every pose so it can be played with later
_h=_h.replace("e.W=Matrix.Translation(V(pos))@Matrix.Diagonal((k,k,k,1));e.solve(P);","e.P0=dict(P);e.pos=V(pos);e.kk=k;e.yaw=yaw;e.W=Matrix.Translation(V(pos))@Matrix.Diagonal((k,k,k,1));e.solve(P);")
_h=_h.replace("    h.solve(P);sc and scarf(h,sc,1.3,V(wind));h.lines(lw)","    h.P0=dict(P);h.solve(P);sc and scarf(h,sc,1.3,V(wind));h.lines(lw)")
assert 'e.P0' in _h and 'h.P0' in _h
exec(_h)
import peers
exec(_S[_S.index("from PIL import ImageDraw as ID_"):_S.index("if SHOT=='sc_gym':")].replace("def seat(","def seat("))
R2=random.Random(12)
def block(src,name,end):   # the scenery part of an existing look frame, without its people
    i=src.index(f"if SHOT=='{name}':")+len(f"if SHOT=='{name}':");return src[i:src.index(end,i)]
def run(code):
    L=[l[4:] for l in code.split('\n')];exec('\n'.join(L),globals())
def setup():
    global near,TT
    if SET=='gym':run(block(_S,'sc_gym',"    def throw"));M.update(foc=.32,specks=0,dust=.25,shaft=1,shaftc='FFE8B8',hz=('D8C0B0','C8A08C'),fog='F0D8B8')
    if SET=='canteen':run(block(_S,'sc_canteen',"    inkyset('seat'").replace("for x in(-.1,5.7):bar","for x in(5.7,):bar"));M.update(foc=.45,specks=0,dust=.2,shaft=1,shaftc='FFE8B8',hz=('E8C8A0','D8A890'),fog='F6DDB0')
    if SET=='front':run(block(_S,'sc_front',"    def walk"));M.update(foc=.18,specks=0,dust=0,shaft=1,shaftc='FFF4D0',haze=.10,hz=('C8E8F4','E8E8D8'),fog='D8F0F4')
    if SET=='under':run(block(_A,'ice',"    inkyset('fall'"));M.update(foc=.3,specks=0,hz=('2E80A8','123A6A'),shaftc='CFF6FF',fog='3E90B4',dust=.8)
    if SET=='lab':run(block(_A,'lab',"    inkyset('stand'"));M.update(foc=.4,specks=0,hz=('2E6A74','1E4A5C'),shaftc='BFFCEC',fog='4AA0A0')
    if SET=='sunset':
        run(block(_A,'sunset',"    inkyset('sit'").replace("box('lg',(-6,-.35,-.6),(8,.55,.0),TRIM,.02)","pass"));M.update(foc=.7,specks=0,hz=('F0905E','A85A7E'),shaftc='FFE2A0',fog='F0A070',dust=.7)
    if SET=='roof':M.update(specks=0,foc=0,rain=60,shaft=0,haze=.36)
    if SET=='flat':
        a,b,c=SPEC['bg'];wall(9,flat('bw',a));[ns(obj('dg',[(-9+i*2.6,8.8,-2),(-7.9+i*2.6,8.8,-2),(-5.4+i*2.6,8.8,8),(-6.5+i*2.6,8.8,8)],[(0,1,2,3)],flat('d%d'%i,b))) for i in range(7)];M.update(foc=.9,specks=0,dust=.35,shaft=1,shaftc=c,hz=(b,a),fog=b)
    if SET=='fire':
        wall(14,flat('bw','3A1626'));plane(0,mat('fl','5A2E3E','2A1426',None))
        for i in range(26):
            x=-15+i*1.25+R2.uniform(-.3,.3);v,f=sph(1,24,14,(x,13,R2.uniform(1.0,5.0)),(R2.uniform(1.2,2.4),.4,R2.uniform(1,2.2)));ns(obj('sm',v,f,flat('sm%d'%(i%3),('54202C','6A2A30','843A32')[i%3])))
        M.update(foc=.25,specks=0,hz=('7A3E4E','8A4A5A'),shaft=0,fog='C86A4A')
    if SET=='lake':lake()
    if SET=='room':room()
def lake():
    dusk=SPEC.get('dusk');c0=('F6D8C8','C8B4D8','8E9CD0','5A6CB0') if dusk else ('EAF6FC','CDE8F6','9CCBEA','6AA6DA')
    g=grad('dsk',[(0,c0[0]),(.49,c0[0]),(.54,c0[1]),(.64,c0[2]),(1,c0[3])],10,0,0);m_=g.data.materials[0];bpy.data.objects.remove(g);v,f=sph(260,48,30);ns(obj('sky',v,f,m_))
    ice=mat('ice','CFEAF6' if not dusk else 'C4C8EA','86AEDC' if not dusk else '7C80BE',None);plane(0,ice,-80,80,-20,26);sn=mat('snw','FBFDFF' if not dusk else 'F4E6F0','B4C4EC' if not dusk else 'A89CCE',None)
    lt=flat('sk1','E8F7FD' if not dusk else 'DCDCF6');dk_=flat('sk2','A6D0EA' if not dusk else 'A2A6DA')
    for i in range(34):   # skate marks and pale patches
        x,y=R2.uniform(-12,12),R2.uniform(-4,20);a=R2.uniform(-.35,.35);l_=R2.uniform(.8,3.2);w=R2.uniform(.008,.020)*(1+max(0,y)*.12);d=V((math.cos(a),math.sin(a),0));n=V((-d.y,d.x,0))*w;p=V((x,y,.003));quad([tuple(p-n),tuple(p+d*l_-n),tuple(p+d*l_+n),tuple(p+n)],lt if i%3 else dk_)
    for i in range(12):x,y=R2.uniform(-14,14),R2.uniform(1,22);a_=R2.uniform(1,2.6);quad([(x+a_*1.7*math.cos(t),y+a_*.55*math.sin(t),.002) for t in[math.tau*j/28 for j in range(28)]],lt)
    for i in range(30):x=-34+i*2.35+R2.uniform(-.6,.6);v,f=sph(1,28,14,(x,26+R2.uniform(-1,1.5),-.2),(R2.uniform(1.8,3.2),1.6,R2.uniform(.7,1.5)));obj('bank',v,f,sn,.04)
    hl=flat('hill','B8CCE8' if not dusk else '9C92C6');[ns(obj('hl',*(lambda v,f:(v,f))(*sph(1,30,16,(x,90,-4),(s*1.7,5,s*.62))),hl)) for x,s in((-60,26),(-22,20),(20,30),(62,24),(100,30))]
    tr=mat('fir','3E7A74' if not dusk else '3C4C7C','234E62' if not dusk else '262C5A',None);tk=mat('tk','6A4A48','3C2A42',None)
    for i in range(26):
        x=-33+i*2.65+R2.uniform(-.8,.8);y=28+R2.uniform(0,5);h_=R2.uniform(3.2,6.0);bar((x,y,0),(x,y,1.0),.16,tk,.03)
        for j in range(3):z=.8+j*h_*.26;cyl(x,y,h_*(.30-.075*j),z,z+h_*.40,tr,.035,.02,18);cyl(x,y-.05,h_*(.17-.045*j),z+h_*.17,z+h_*.405,sn,.0,.02,18)
    for x,c in((-11.5,'C8584E'),(8.8,'D8A04A'),(17.5,'5A7AB0')):   # houses with lit windows
        w=mat('hs'+c,c,peers.people._c.darker(c,'8C78B0'),None);box('ho',(x-1.7,26.4,0),(x+1.7,29,2.4),w,.04);v=[(x-2,26.1,2.4),(x+2,26.1,2.4),(x,26.1,4.1),(x-2,29.2,2.4),(x+2,29.2,2.4),(x,29.2,4.1)];obj('rf',v,[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)],sn,.04,False);[quad([(x+a,26.3,.9),(x+a+.8,26.3,.9),(x+a+.8,26.3,1.8),(x+a,26.3,1.8)],flat('win','FFE08A')) for a in(-1.2,.4)]
    M.update(foc=.30,specks=0,dust=.1,rain=0,shaft=1,shaftc='FFF4E0' if not dusk else 'FFD0B0',haze=.12,hz=('DCECF6','DCECF6') if not dusk else ('D8B8D0','C0A8D8'),fog='E4F2FA' if not dusk else 'D8BCD8')
def hole(cx,cy,r,seed=2,grow=1):   # broken ice: dark water, thick pale rim, tilted slabs, cracks running out.  returns the parts so it can open
    r2=random.Random(seed);n=13;q=[(r*(.86+.28*r2.random()),math.tau*i/n+r2.uniform(-.1,.1)) for i in range(n)];wt,w2,rim,ln=flat('wat','1E4E86'),flat('wa2','2E6EA6'),flat('rim','F6FCFF'),flat('ckk','3F78B4');P=lambda k,z:[(cx+a*k*math.cos(b),cy+a*k*.62*math.sin(b),z) for a,b in q]
    o=[quad(P(1.16,.006),rim),quad(P(1.0,.009),wt),quad([(x,y+.10*r,z) for x,y,z in P(.72,.011)],w2)];ck=[]
    for i in range(12):
        a=math.tau*i/12+.2;p=V((cx+r*1.05*math.cos(a),cy+r*.65*math.sin(a),.007));L=[]
        for j in range(5):
            a+=r2.uniform(-.5,.5);e_=p+V((math.cos(a),math.sin(a)*.62,0))*r2.uniform(.3,.9)*r;u=e_-p;nn=V((-u.y,u.x,0)).normalized()*.034*(1-j/5.5);L.append(quad([tuple(p+nn),tuple(p-nn),tuple(e_-nn*.8),tuple(e_+nn*.8)],ln));p=e_
        ck.append(L)
    im=mat('slab','F2FBFF','86B2DE',None);sl=[]
    for i in range(8):
        a=math.tau*i/8+.3;p=V((cx+r*1.10*math.cos(a),cy+r*.70*math.sin(a),.015));w=r*r2.uniform(.13,.24);v=[(w*c*r2.uniform(.8,1.1),w*s_*.7,z) for z in(0,.07) for c,s_ in((-1,-.8),(.9,-1),(1.1,.7),(-.2,1.1),(-1.1,.5))];ob=obj('slb',v,[(4,3,2,1,0),(5,6,7,8,9)]+[(k,(k+1)%5,5+(k+1)%5,5+k) for k in range(5)],im,.012,False);ob.matrix_world=Matrix.Translation(p)@Matrix.Rotation(r2.uniform(-.3,.3),4,'X')@Matrix.Rotation(r2.uniform(-.3,.3),4,'Y')@Matrix.Rotation(r2.uniform(0,6),4,'Z');sl.append(ob)
    return o,ck,sl
def show(o,on):o.hide_render=not on
def openhole(H_,ck,op):   # ck = how far the cracks have run (0..1), op = is it open
    for L in H_[1]:[show(q,i<ck*5) for i,q in enumerate(L)]
    [show(q,op) for q in H_[0]+H_[2]]
def room():
    fl=mat('fl','8A6A8C','43335E',None);plane(0,fl);wall(3.4,flat('bw','43508E'));[quad([(-9+i*.62,3.38,0),(-9+i*.62+.31,3.38,0),(-9+i*.62+.31,3.38,6),(-9+i*.62,3.38,6)],flat('st','4A5898')) for i in range(30)];box('sk',(-9,3.3,0),(9,3.4,.16),mat('skt','6A74B0','363C72',None),.01)
    fr=mat('fr','D8D4F0','8A84BC',None);box('wf',(.55,3.25,1.15),(2.25,3.38,2.75),fr,.02);quad([(.65,3.24,1.25),(2.15,3.24,1.25),(2.15,3.24,2.65),(.65,3.24,2.65)],flat('ns','16204E'));quad([(1.72+.19*math.cos(a),3.23,2.25+.19*math.sin(a)) for a in[math.tau*i/40 for i in range(40)]],flat('mo','FFF6D0'));[quad([(x-.012,3.23,z),(x,3.23,z-.012),(x+.012,3.23,z),(x,3.23,z+.012)],flat('sr','FFFFFF')) for x,z in((.8,2.4),(1.0,1.9),(1.25,2.5),(1.9,1.7),(1.45,1.8))];[box('wm',a,b,fr) for a,b in(((1.37,3.18,1.25),(1.43,3.24,2.65)),((.65,3.18,1.93),(2.15,3.24,1.98)))]
    for x in(.30,2.32):
        for i in range(4):cyl(x+.07*i,3.12,.055,.9,2.95,mat('cu','C8584E','70304E',None),.008,1,12)
    wd=mat('wd','A8704E','5C3A48',None);box('bd',(-3.2,1.6,0),(-1.1,3.2,.42),wd,.02);box('mt',(-3.2,1.55,.42),(-1.08,3.2,.66),mat('mt','F4ECF8','A8A0D0',None),.02);box('bl',(-3.2,1.5,.44),(-1.6,3.22,.74),mat('bl','F28C3A','A4463E',None),.02);box('hb',(-1.12,1.55,0),(-.98,3.25,1.15),wd,.02)
    box('nt',(-.80,2.5,0),(-.25,3.1,.55),wd,.02);cyl(-.52,2.8,.05,.55,.82,wd,.01);cyl(-.52,2.8,.21,.80,1.10,flat('lp','FFE2A0'),.012,.62)
    def rk(c):
        def d_(d,w,h_):d.rectangle([0,0,w,h_],fill=rgbm('26306A'));d.polygon([(w*.5,h_*.14),(w*.66,h_*.42),(w*.66,h_*.72),(w*.34,h_*.72),(w*.34,h_*.42)],fill='#F4F0E8');d.ellipse([w*.42,h_*.36,w*.58,h_*.48],fill='#5AB0E0');d.polygon([(w*.4,h_*.72),(w*.6,h_*.72),(w*.5,h_*.93)],fill='#FF9A3A')
        return d_
    pic('pst',-2.5,-1.6,1.55,2.75,3.36,rk(0));q=quad([(-1.7,-.2,.004),(1.7,-.2,.004),(1.9,1.4,.004),(-1.9,1.4,.004)],mat('rug','4AA09A','28586E',None));q.visible_shadow=False
    M.update(foc=.45,specks=0,dust=.35,shaft=1,shaftc='FFD890',hz=('3A4688','4A5298'),fog='5A66A8')
# ------------------------------------------------ acting helpers
UP=V((0,0,1))
def cp(P):return {k:(v.copy() if hasattr(v,'copy') else v) for k,v in P.items()}
def shift(P,v,feet=True):
    v=V(v);P['pelvis']=P['pelvis']+v
    for q in('.L','.R'):
        P['hand'+q]=P['hand'+q]+v
        if feet:a,*b=P['foot'+q];P['foot'+q]=(a+v,*b)
    return P
def hrot(P,y=0,p=0,r=0):a,b,c=P['headR'];P['headR']=(a+y,b+p,c+r);return P
def hand(P,q,yaw,p,d,pole,n=None,o=(0,0,0)):   # put a hand somewhere, in the body's own directions
    f=rot(yaw);P['hand'+q]=f@V(p)+V(o);P['handD'+q]=(f@V(d)).normalized();P['pole'+q]=f@V(pole)
    if n:P['handN'+q]=(f@V(n)).normalized()
    return P
def breathe(P,t,ph=0,a=1):
    b=.0045*a*math.sin(t*2.1+ph);P['pelvis']=P['pelvis']+V((0,0,b*.5));y,p,r=P['chestR'];P['chestR']=(y,p+b*150,r)
    for q in('.L','.R'):P['hand'+q]=P['hand'+q]+V((0,0,b*1.4))
    return hrot(P,.8*math.sin(t*.9+ph),.9*math.sin(t*1.5+ph+1),0)
def walkp(h_,P,yaw,ph,o=(0,0,0),A=.19,arm=20,lean=3):   # ph in steps-cycles; body travels 4*A per cycle
    f=rot(yaw);o=V(o);P['pelvis']=o+V((0,0,.655+.014*math.cos(ph*4*math.pi)));P['hipR']=(yaw+5*math.sin(ph*math.tau),lean,0);P['chestR']=(yaw-7*math.sin(ph*math.tau),lean+2,0);y,p,r=P['headR'];P['headR']=(y,p+1.5*math.cos(ph*4*math.pi),r)
    for q,x,d in(('.L',1,0),('.R',-1,.5)):
        u=(ph+d)%1
        if u<.5:y_=-A+4*A*u;z=0;pt=-10+20*min(1,u*6) if u<.17 else (0 if u<.36 else (u-.36)/.14*30)
        else:v=(u-.5)*2;e_=v*v*(3-2*v);y_=A-2*A*e_;z=.10*math.sin(math.pi*v);pt=30-42*e_
        P['foot'+q]=(f@V((x*.075,y_,0))+o+V((0,0,.092+z+max(0,pt)*.0011)),yaw+x*6,pt,0)
        P['hand'+q],P['handD'+q]=hang(h_,P,x,-arm*math.cos(u*math.tau),16+6*(-math.cos(u*math.tau)),.13);P['pole'+q]=f@V((x*.2,1,0))
    return P
ez=lambda x:(lambda u:u*u*(3-2*u))(max(0,min(1,x)))
out_=lambda x:1-(1-max(0,min(1,x)))**3
lp=lambda a,b,u:a+(b-a)*u
blinkat=lambda t,*T:any(0<=t-q<.17 for q in T)
def put(e,P):e.solve(P)
def ink(P,mood,wind=(1,.4,-.3),sw=((0,0),(0,0)),t=0,**kw):h.solve(P);sc and scarf(h,sc,1.3+t,V(wind));swing(*sw);h.set(mood,**kw)
def sway(t,a=1,ph=0):return ((3*a*math.sin(t*2.0+ph),2*a*math.sin(t*1.4+ph)),(9*a*math.sin(t*2.0+ph-.9),5*a*math.sin(t*1.4+ph-.9)))
exec(open(os.path.join(HERE,'filmacts.py')).read())
FPS=int(os.environ.get('FPS','12'));_old=dict(ACTS);exec(open(os.path.join(HERE,'move.py')).read());exec(open(os.path.join(HERE,'filmacts2.py')).read())   # snappy movement replaces the older acting where it exists
setup();N_=max(2,round(SPEC['dur']*FPS));D_=SPEC['dur'];near=8;act=ACTS[NAME]()   # the act builds its people and gives back frame(t,u)
# ------------------------------------------------ render
j=_src.index(LN_+' passes');exec(_src[j:_src.index("if __name__=='__main__':",j)])
for o in C.objects:o.color=(0,0,0,1)
if h:
    for n in {p[0].name for p in h.parts}|{o[0].name for o in (sc or [])}:bpy.data.objects[n].color=(1,0,0,1)
for e in A_E:
    for p in e.parts:p[0].color=(1,0,0,1)
for o in globals().get('HOT',[]):o.color=(1,0,0,1)
HID=[o for o in C.objects if o.type=='MESH' and o.material_slots and o.material_slots[0].material==SHADOW]
frames_=range(N_) if FR=='all' else eval(FR);act(0,0);bpy.context.view_layer.update();GR=grid(near)
import json
import intro_mix as mixa,ink_shine as shine   # SHINE=0 off, 1 clean glow, 2 glossy (his permanent look), 3 full shine for power moments
def shinemat():   # camera-side normal of Inky only: red = right, green = up, blue = 1 head, .66 hair, .33 body and clothes
    m=bpy.data.materials.new('shn');m.use_nodes=True;n=m.node_tree.nodes;n.clear();L=m.node_tree.links.new;N=n.new
    g=N('ShaderNodeNewGeometry');v=N('ShaderNodeVectorTransform');v.vector_type='NORMAL';v.convert_from='WORLD';v.convert_to='CAMERA';L(g.outputs['Normal'],v.inputs[0]);sp=N('ShaderNodeSeparateXYZ');L(v.outputs[0],sp.inputs[0]);i=N('ShaderNodeObjectInfo');c=N('ShaderNodeCombineColor')
    def ma(op,a,b):
        q=N('ShaderNodeMath');q.operation=op
        for k,x in enumerate((a,b)):
            if isinstance(x,(int,float)):q.inputs[k].default_value=x
            else:L(x,q.inputs[k])
        return q.outputs[0]
    on=ma('GREATER_THAN',i.outputs['Object Index'],.5)
    for k in(0,1):L(ma('MULTIPLY',ma('ADD',ma('MULTIPLY',sp.outputs[k],.5),.5),on),c.inputs[k])
    L(ma('DIVIDE',i.outputs['Object Index'],3.0),c.inputs[2]);e=N('ShaderNodeEmission');o=N('ShaderNodeOutputMaterial');L(c.outputs[0],e.inputs[0]);L(e.outputs[0],o.inputs[0]);return m
SHN=shinemat()
if h is not None:
    hs_=set(id(q[0][0]) for q in hair)
    for p in h.parts:p[0].pass_index=2 if id(p[0]) in hs_ else 1
    k_=max((p for p in h.parts if id(p[0]) not in hs_ and p[0].data.materials and p[0].data.materials[0]==getattr(h,'FM',0)),key=lambda p:len(p[0].data.vertices),default=None);k_ and setattr(k_[0],'pass_index',3)
for i in frames_:
    dst=f'{out}/{NAME}_{i:03d}.png'
    if os.path.exists(dst):continue
    t0=time.time();t=i/FPS;act(t,i/(N_-1))
    for o in HID:o.hide_render=True
    bpy.context.view_layer.update();json.dump([list(proj(p)[:2]) for p in GR],open(dst[:-4]+'.json','w'));b0=[proj(p) for p in grid(30)];foc_=FOCUS() if 'FOCUS' in globals() and FOCUS else (h.headc if h else None);hc=proj(foc_) if foc_ is not None else (W/2,H/2,near)
    meta=dict(t=204+i*12//FPS,b0=b0,b1=b0,flash=0,ring=[],c=hc,near=near,**M)
    IS.file_format='PNG';IS.color_mode='RGB';IS.color_depth='8';S.view_settings.view_transform='Standard';S.cycles.samples=SPP;VL.material_override=None;S.render.filepath=f'{out}/tmp_{PID}_f.png';bpy.ops.render.render(write_still=True);F_=np.asarray(Image.open(S.render.filepath).convert('RGB'))
    VL.material_override=dep;D=exr('d',2);md=[m for o in C.objects if not o.hide_render for m in o.modifiers if m.name=='line' and m.show_render]
    for m in md:m.show_render=False
    VL.material_override=clay;L_=exr('l',2);VL.material_override=face_;L_[...,1:]=exr('n',2)[...,1:];VL.material_override=SHN;X_=exr('x',2);VL.material_override=None
    for m in md:m.show_render=True
    f_=f'{out}/tmp_{PID}.npz';np.savez(f_,flat=F_,d=D[...,:2],l=L_,x=X_,meta=np.array(meta,dtype=object));os.environ.get('KEEP') and np.savez(dst[:-4]+'_raw.npz',flat=F_,d=D[...,:2],l=L_,x=X_,meta=np.array(meta,dtype=object));mixa.paint(f_,dst+f'.{PID}.png');SH_=int(os.environ.get('SHINE','2'));o_=np.asarray(Image.open(dst+f'.{PID}.png').convert('RGB')).astype(np.float32)/255 if SH_ and X_[...,2].max()>.1 else None;o_ is not None and Image.fromarray((shine.shine(o_,X_.astype(np.float32),np.clip((D[...,1].astype(np.float32)-.2)/.25,0,1),SH_,dim={1:.10,2:.18,3:.30}[SH_])*255+.5).astype('u1')).save(dst+f'.{PID}.png');os.replace(dst+f'.{PID}.png',dst);print('F',NAME,i,round(time.time()-t0,1),flush=True)
print('DONE',NAME)
