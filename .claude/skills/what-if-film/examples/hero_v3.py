"""Hero v3: drawn face, new hair, fuller body, one bold outline all the way round."""
import os;os.environ.setdefault("TOON_SUN","(-.50,-.62,.60)")   # light from the side he faces
from hero_bw import *
import hero_face as FC
LT=('E9E7F0','A29DC6');MD=('8F8DA6','5B5880');DK=('34313F','1B1826')
LOOK3=dict(skin=W_,coat=LT,trim=MD,pant=MD,shoe=W_,sole=DK,scarf=DK,hair=('37334A','1B1825'),head='hood')
INKF=1.75      # outline weight compared with the old hero
HAIRS=['sweep','curtain','crop','wolf','slick','flame']
class Hero3(BW):
    def __init__(s,name,hair='sweep'):
        hero.LOOK['3']=LOOK3;s.hkind=hair;super().__init__(name,'3',1.0);s.kind='3'
        for p in list(s.parts):
            if len(p)>5:bpy.data.objects.remove(p[0]);s.parts.remove(p)   # old dot face
        s.eyes=[];s.brow=[];s.hi=[];s.mo=[];s.G=.90
        # no sleeve stripe or tiny fold ticks: clean flat shapes
        for p in list(s.parts):
            if 'line' not in p[0].modifiers and p[1][:4] in('arm.','fore','ches','thig','shin') and len(p[0].data.vertices)<60 and p[0].data.materials[0].name.startswith((name+'trim',name+'fold')):bpy.data.objects.remove(p[0]);p[3] and bpy.data.objects.remove(p[3]);s.parts.remove(p)
        s.head_uv()
        for p in s.parts:      # rounder limbs, bigger hands and shoes
            b=p[1]
            if b[:4] in('arm.','fore','thig','shin'):
                for v in p[0].data.vertices:v.co.x*=1.20;v.co.z*=1.20
            if b[:4] in('ches','pelv'):
                for v in p[0].data.vertices:v.co.x*=1.07;v.co.z*=1.12
            if b[:4]=='hand':
                for v in p[0].data.vertices:v.co*=1.12
                p[2]=Matrix.Translation(p[2].translation*.12)@p[2]
            if 'line' in p[0].modifiers:
                m=p[0].modifiers['line'];k=INKF*(.72 if b[:4]=='hand' and p[4] else 1);p[0].name[:1];m.thickness*=k
        s.set('calm')
    def dress(s,o):
        S_=math.sin;C_=math.cos;v,f=[],[]
        for i in range(48):
            for j in range(12):a=math.tau*i/48;b_=math.tau*j/12;q=.082+.038*C_(b_);v.append((q*C_(a)*1.05,.016+.043*S_(b_)+.009*S_(3*a),q*S_(a)));f.append((i*12+j,i*12+(j+1)%12,((i+1)%48)*12+(j+1)%12,((i+1)%48)*12+j))
        s.add('neck',(v,f),s.M['scarf'],line=LN);s.style(s.hkind)
    def head_uv(s):
        o=[p for p in s.parts if p[1]=='head'][0][0];me=o.data;uv=me.uv_layers.new(name='UV');vs=[V(v.co)-O for v in me.vertices]
        for g in me.polygons:
            q=[]
            for i in g.vertices:p=vs[i];q.append((math.degrees(math.atan2(p.x,p.z)),math.degrees(math.asin(max(-1,min(1,p.y/p.length))))))
            ok=all(abs(a)<61 and abs(b)<61 for a,b in q)
            for i,(a,b) in zip(g.loop_indices,q):uv.data[i].uv=((a+62)/124,(b+62)/124) if ok else (.004,.004)
        m=s.M['skin'].copy();s.FM=m;me.materials[0]=m;t=m.node_tree;n=t.nodes;e=[k for k in n if k.type=='EMISSION'][0];c=e.inputs[0].links[0].from_socket
        s.TX=n.new('ShaderNodeTexImage');s.TX.extension='CLIP';x=n.new('ShaderNodeMix');x.data_type='RGBA';t.links.new(s.TX.outputs[1],x.inputs[0]);t.links.new(c,x.inputs[6]);t.links.new(s.TX.outputs[0],x.inputs[7]);t.links.new(x.outputs[2],e.inputs[0])
    def set(s,ex,**kw):
        import os;f=f'{os.path.dirname(os.path.abspath(__file__))}/_tex/{ex}_{abs(hash(str(sorted(kw.items()))))%99999 if kw else 0}_{os.getpid()}.png'
        if not os.path.exists(f):os.makedirs(os.path.dirname(f),exist_ok=True);FC.face(ex,f,**kw)
        s.TX.image=bpy.data.images.load(f,check_existing=True)
    def express(s,*a,**k):pass
    def fat(s,p,d,r,l,b,fl=.62):   # broad, smooth lock: full in the middle, clean point
        d=V(d).normalized();x=d.cross(V(p)-O).normalized();n=x.cross(d);v=[];f=[];K=16;U=18
        for i in range(K+1):
            t=i/K;c=V(p)+d*l*t+V(b)*t*t;w=r*(math.sin(math.pi*min(1,.34+.66*t))**.8 if i<K else 0)+.0005
            for j in range(U):a=math.tau*j/U;v.append(tuple(c+x*w*math.cos(a)+n*w*fl*math.sin(a)))
        for i in range(K):
            for j in range(U):a=i*U+j;b_=i*U+(j+1)%U;f.append((a,b_,b_+U,a+U))
        return tip(s.add('head',(v,f),s.M['hair'],line=LN*.8),K,U)
    def style(s,k):
        H=s.M['hair'];cap=lambda hl,r=1.035:s.add('head',s.shell(R*r,hl,22,96),H,line=LN*.8)
        a=lambda x,y,z,q=.97:s.at(x,y,z,q)[0]
        if k=='flame':     # bald but for one flame of hair, like a candle
            for x,d,r,l,b in((0,(.10,1,-.10),.062,.215,(-.075,.0,-.03)),(-.12,(-.55,.95,-.1),.044,.130,(.02,.03,0)),(.13,(.70,.80,-.1),.046,.150,(-.01,.055,0))):s.fat(a(x,.97,-.06),d,r,l,b,.75)
        if k=='sweep':     # full smooth hair, one big fringe falling across a brow
            cap(lambda z,x:.40+.36*z if z>-.1 else .364+.62*(z+.1))
            for p,d,r,l,b in(((.42,.80,.52),(-.90,-.05,.52),.080,.290,(-.03,-.070,-.05)),((.36,.90,.25),(-.95,.10,.40),.090,.300,(-.06,-.085,-.03)),((.48,.74,.56),(.62,-.42,.36),.062,.150,(.01,-.060,-.05)),((.20,.96,-.1),(-.75,.35,-.35),.090,.250,(-.05,-.10,-.04)),((.55,.78,.0),(.75,.05,-.45),.080,.190,(.02,-.09,-.03)),((.1,.90,-.45),(.1,.2,-1),.10,.20,(0,-.10,.02))):s.fat(a(*p),d,r,l,b,.42)
        if k=='curtain':   # parted in the middle, two clean curtains
            cap(lambda z,x:.60+.20*z-.55*x*(z>0) if z>0 else .60+.85*z)
            for x in(-1,1):
                for p,d,r,l,b in(((.05*x,.90,.45),(x*.70,-.10,.62),.078,.250,(x*.035,-.150,-.060)),((.22*x,.93,.20),(x*.95,.0,.25),.085,.260,(x*.0,-.165,-.03)),((.5*x,.80,-.2),(x*.85,-.1,-.2),.080,.200,(0,-.13,-.0))):s.fat(a(*p),d,r,l,b,.42)
        if k=='crop':      # short, soft and messy
            cap(lambda z,x:.46+.24*z if z>-.1 else .436+.68*(z+.1))
            r_=random.Random(8)
            for i in range(9):q=rad(-72+144*i/8);s.fat(a(math.sin(q)*.78,.70,math.cos(q)*.72),(math.sin(q)*.4+r_.uniform(-.35,.45),-.55,math.cos(q)*.75),.050,r_.uniform(.085,.120),(r_.uniform(-.02,.02),-.01,-.02),.5)
            for i in range(11):q=rad(i/11*360);s.fat(a(math.sin(q)*.45,.93,math.cos(q)*.45-.05),(math.sin(q)*.8+.35,.75,math.cos(q)*.6-.3),.052,r_.uniform(.085,.125),(.01,-.03,-.01),.55)
        if k=='slick':     # combed straight back, clean forehead, one loose strand
            cap(lambda z,x:.56+.10*z-.10*x if z>-.1 else .55+.70*(z+.1))
            for x in(-.62,-.32,0,.32,.62):s.fat(a(x,.80,.50),(x*.55,.62,-.55),.066,.250,(x*.03,-.100,-.10),.5)
            for x in(-.5,0,.5):s.fat(a(x,.86,-.30),(x*.5,.18,-1),.075,.200,(0,-.12,.0),.5)
            s.fat(a(-.06,.84,.54),(-.40,-.15,.8),.022,.170,(-.02,-.13,-.04),.7)
        if k=='wolf':      # tied back tail and two loose strands
            cap(lambda z,x:.50+.22*z-.10*x if z>-.1 else .478+.62*(z+.1))
            s.add('head',sph(1,20,12,tuple(s.at(0,.62,-.86,1.05)[0]),(.034,.034,.030)),s.M['trim'],line=LN*.7)
            for d,l,b in(((0,.25,-1),.27,(0,-.24,-.02)),((-.25,.3,-1),.22,(-.02,-.17,-.02)),((.25,.35,-1),.22,(.02,-.15,-.02))):s.fat(s.at(0,.62,-.86,1.06)[0],d,.052,l,b,.8)
            for p,d,r,l,b in(((-.18,.86,.52),(-.45,-.35,.75),.034,.200,(-.02,-.13,-.03)),((.10,.88,.50),(.35,-.25,.8),.030,.160,(.03,-.10,-.03))):s.fat(a(*p),d,r,l,b,.6)
def stand(h,yaw=24,hyaw=None,l='relax',r='relax',px=0):
    P=dict(pelvis=V((px,0,.684)),hipR=(yaw,0,0),chestR=(yaw,1,0),headR=(yaw-6 if hyaw is None else hyaw,2,0));f=rot(yaw)
    for q,x in(('.L',1),('.R',-1)):P['hand'+q],P['handD'+q]=hang(h,P,x,4,16,.20);P['pole'+q]=f@V((x*.2,1,0));P['foot'+q]=(f@V((x*.110,.03*x,0))+V((px,0,.090)),yaw+x*12,0,0)
    h.gest(l,r);return P
def wind(h,sc,w):   # let the scarf settle
    scarf(h,sc,1.3,w)
if __name__=='__main__':
    S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';S.cycles.pixel_filter_type='BLACKMAN_HARRIS';S.cycles.filter_width=1.2
    SHADOW.node_tree.nodes['Emission'].inputs[0].default_value=lin('A7A4BC');mode=sys.argv[7];items=sys.argv[8].split(',')
    hk=sys.argv[9] if len(sys.argv)>9 else 'sweep';h=None
    for it in items:
        if mode=='hair' or h is None:
            if h:
                for p in h.parts:p[0].hide_render=True;p[3] and setattr(p[3],'hide_render',True)
                [setattr(o[0],'hide_render',True) for o in sc]
            h=Hero3('H'+it,it if mode=='hair' else hk);sc=[ribbon('a',5,18,h.M['scarf']),ribbon('b',5,16,h.M['scarf'])]
            for o in sc:o[0].modifiers['line'].thickness*=INKF
        yaw=24 if mode!='turn' else int(it);P=stand(h,yaw,yaw-(6 if mode!='turn' else 0));h.solve(P);[setattr(p[3],'hide_render',True) for p in h.parts if p[3]];[setattr(o[1],'hide_render',True) for o in sc if len(o)>1 and hasattr(o[1],'hide_render')];wind(h,sc,rot(yaw)@V((-1.0,.9,-.6)))
        if mode=='face':h.set(it)
        else:h.set('focused' if mode=='hair' else 'calm')
        c=h.headc.copy();h.lines(.66 if mode in('hair','face') else 1)
        if mode in('hair','face'):look(c+V((0,-3,.02)),c+V((0,0,.035 if mode=='hair' else -.005)),36*3/(.86 if mode=='hair' else .74));S.render.resolution_x=S.render.resolution_y=H
        else:look(V((0,-6,.88)),V((0,0,.88)),36*6/1.98);S.render.resolution_x,S.render.resolution_y=int(H*.62),H
        S.render.filepath=f'{out}/{it}.png';bpy.ops.render.render(write_still=True)
