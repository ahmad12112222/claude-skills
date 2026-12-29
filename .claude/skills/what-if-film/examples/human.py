"""Side characters: human heads with painted faces, textured skin, hair and cloth. The hero alone keeps the ball head."""
from hero import *
import hero,os
from facepaint import Paint,GIRL,MAN
def texture(m,sc=(1,1,1),scale=9,lo=.90,hi=1.05,th=(.42,.58),fine=.03):   # painterly patches plus fine grain on any toon material
    t=m.node_tree;n=t.nodes;L=t.links.new;e=[k for k in n if k.type=='EMISSION'][0];src=e.inputs[0].links[0].from_socket
    c=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=sc;L(c.outputs['Object'],mp.inputs[0])
    def nz(s,a,b,x0,x1,d=2):
        q=n.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=s;q.inputs['Detail'].default_value=d;L(mp.outputs[0],q.inputs['Vector'])
        r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=x0;r.inputs[2].default_value=x1;r.inputs[3].default_value=a;r.inputs[4].default_value=b;L(q.outputs['Fac'] if 'Fac' in q.outputs else q.outputs[0],r.inputs[0]);return r.outputs[0]
    k=n.new('ShaderNodeMath');k.operation='MULTIPLY';L(nz(scale,lo,hi,*th),k.inputs[0]);L(nz(scale*11,1-fine,1+fine,.3,.7),k.inputs[1])
    v=n.new('ShaderNodeVectorMath');v.operation='SCALE';L(src,v.inputs[0]);L(k.outputs[0],v.inputs['Scale']);L(v.outputs[0],e.inputs[0]);return m
def skinmat(name,tint):   # painted face, darkened and cooled on the side away from the light
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;n=t.nodes;n.clear();L=t.links.new
    im=n.new('ShaderNodeTexImage');im.extension='EXTEND';uv=n.new('ShaderNodeUVMap');uv.uv_map='UV';L(uv.outputs[0],im.inputs[0]);g=n.new('ShaderNodeNewGeometry');d=n.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';L(g.outputs['Normal'],d.inputs[0]);d.inputs[1].default_value=SUN
    gt=n.new('ShaderNodeMath');gt.operation='GREATER_THAN';L(d.outputs['Value'],gt.inputs[0]);gt.inputs[1].default_value=.10
    mu=n.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;L(im.outputs[0],mu.inputs[6]);mu.inputs[7].default_value=lin(tint)
    x=n.new('ShaderNodeMix');x.data_type='RGBA';L(gt.outputs[0],x.inputs[0]);L(mu.outputs[2],x.inputs[6]);L(im.outputs[0],x.inputs[7]);e=n.new('ShaderNodeEmission');L(x.outputs[2],e.inputs[0]);o=n.new('ShaderNodeOutputMaterial');L(e.outputs[0],o.inputs[0]);return m,im
hero.LOOK.update(
 GIRL=dict(skin=('E9B894','A5707C'),coat=('4F7B5A','2C4A52'),trim=('EADFC8','A897A6'),pant=('5B4A5E','382F48'),shoe=('8A5340','4E3042'),sole=('EADFC8','A897A6'),scarf=('C96F3E','7F3B4A'),hair=('7A3B2A','482132'),head='none',face=GIRL,kind='girl',girth=.80,tint='B08AA6'),
 MAN=dict(skin=('A9714F','6B4250'),coat=('5E4A48','37293A'),trim=('B08A5C','6F4E4E'),pant=('4A4C5C','2C2D42'),shoe=('3A3038','221B2A'),sole=('6B5A58','3D3242'),scarf=('8C3B38','552338'),hair=('A19DA8','65607A'),head='none',face=MAN,kind='man',girth=1.0,tint='A38AAE'))
HP=smooth([(-.012,.012,.050,.012),(-.008,.030,.074,-.002),(.008,.044,.092,.030),(.030,.056,.094,.058),(.055,.066,.092,.078),(.090,.075,.091,.092),(.128,.081,.089,.103),(.160,.083,.093,.108),(.200,.081,.088,.106),(.235,.068,.068,.088),(.258,.044,.040,.056),(.268,.010,.010,.012)],72)
def bump(x,y):   # nose, sockets, lips and chin pushed out of the face
    g=lambda d,s:math.exp(-(d/s)**2);n=0
    if .070<y<.142:
        t=(.142-y)/.058;h_=.0225*min(1,t)**1.15 if y>.084 else .0225*max(0,(y-.070)/.014)**.8;n=h_*g(x,.0085+.0065*min(1,t))
    return n-.0050*(g(x-.034,.017)+g(x+.034,.017))*g(y-.128,.011)+.0030*g(y-.053,.010)*g(x,.022)+.0040*g(y-.010,.014)*g(x,.022)+.0030*g(y-.150,.010)*g(abs(x)-.03,.022)
def hpt(y,a,off=0,beard=0):
    for p,q in zip(HP,HP[1:]):
        if p[0]<=y<=q[0]:k=(y-p[0])/((q[0]-p[0]) or 1);w,zf,zb=[p[i]+(q[i]-p[i])*k for i in(1,2,3)];break
    else:w,zf,zb=HP[0][1:] if y<HP[0][0] else HP[-1][1:]
    c,s=math.cos(a),math.sin(a);e=lambda v,k:math.copysign(abs(v)**k,v);x=(w+off)*e(c,.90);z=((zf if s>0 else zb)+off)*e(s,.90)
    if s>0 and not off:z+=bump(x,y)
    if beard and y<.075:
        k=min(1,(.075-y)/.03)*.010*(1 if s>-.2 else max(0,1+(s+.2)*3));x+=k*c;z+=k*max(0,s)*1.5
    return V((x,y,z))
class Human(Hero):
    def __init__(s,name,look,k=1.13):
        C_=LOOK[look];super().__init__(name,look);s.NL=.100;s.k=k;keep=[]
        for p in s.parts:
            if p[1]=='head':
                bpy.data.objects.remove(p[0]);p[3] and bpy.data.objects.remove(p[3])
            else:keep.append(p)
        s.parts=keep;s.G=C_['girth'];M=s.M;F_=C_['face'];s.kind=C_['kind'];L=LN*.62;hk=1.17/k
        for p in s.parts:   # slimmer or broader build
            g=s.G*(.90 if p[1] in('neck','chest','hips') else .92)
            if p[1][:4] in('ches','hips','arm.','fore','thig','shin','neck'):
                for q in p[0].data.vertices:q.co.x*=g;q.co.z*=g
            elif p[1][:4]=='hand':
                for q in p[0].data.vertices:q.co*=.90
                p[2]=Matrix.Translation(p[2].translation*-.10)@p[2]
        s.G*=.92
        for q in('coat','trim','pant','scarf','shoe'):texture(M[q],scale=11,lo=.91,hi=1.05)
        texture(M['skin'],scale=16,lo=.93,hi=1.04);H=texture(M['hair'],(1,.10,1),scale=62,lo=.72,hi=1.34,th=(.36,.66),fine=.05)
        nm=texture(mat(name+'neckm',C_['skin'][1],C_['skin'][1],None),scale=14)
        for p in s.parts:
            if p[1]=='neck' and p[0].data.materials[0]==M['skin']:p[0].data.materials[0]=nm
        SM,s.tex=skinmat(name+'face',C_['tint']);s.paint=Paint(F_);s.cache={}
        def sc(g):return [tuple(c*hk for c in p) for p in g[0]],g[1]
        def add(geo,m,line=L,sh=True):return s.add('head',sc(geo),m,line=line,sh=sh)
        # head
        U=112;v=[];f=[];uv=[];be='beard' in F_
        for y,*_ in HP:
            for j in range(U):
                a=2*math.pi*j/U;p=hpt(y,a,0,be);v.append(tuple(p));uv.append(((p.x+.1)/.2,((p.y if p.z>-.035 or not be else .15)+.02)/.30) if p.z>-.035 else (.5,.93 if not be else .7))
        n=len(HP);f=[(i*U+j,(i+1)*U+j,(i+1)*U+(j+1)%U,i*U+(j+1)%U) for i in range(n-1) for j in range(U)]+[tuple(range(U)),tuple((n-1)*U+j for j in reversed(range(U)))]
        o=add((v,f),SM,L*1.25);l=o.data.uv_layers.new(name='UV');[setattr(l.data[i],'uv',uv[lp.vertex_index]) for i,lp in enumerate(o.data.loops)]
        for x in(1,-1):
            add(sph(1,18,12,(x*.084,.116,-.012),(.010,.030,.019)),M['skin'])
            c=[V((x*(.0955-.0010*abs(i-5)),.116+.021*math.sin(-1.9+i*.42),-.012+.013*math.cos(-1.9+i*.42))) for i in range(11)];add(([tuple(p+V((0,.0011*e,.0011*e))) for p in c for e in(1,-1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(10)]),nm,0,False)
        def cap(hl,off,m):   # hair shell over the skull down to a hairline given by angle
            v=[];U=80;R_=18
            for j in range(U):
                a=2*math.pi*j/U;y0=hl(a)
                for i in range(R_+1):y=.268-(.268-y0)*(i/R_)**1.6;q=hpt(y,a,off)+V((0,off*.9*(1-i/R_),0));v.append(tuple(q) if i else (0,.268+off*1.05,-.004))
            add((v,[(j*(R_+1)+i,((j+1)%U)*(R_+1)+i,((j+1)%U)*(R_+1)+i+1,j*(R_+1)+i+1) for j in range(U) for i in range(R_)]),m)
        r=random.Random(7)
        def lock(p,d,rd,l,b,fl=.45):return tip(add(spike(p,d,rd,l,b,fl),H))
        if s.kind=='girl':
            cap(lambda a:.205+.012*math.cos(a) if math.sin(a)>.25 else (.205-(.25-math.sin(a))*1.5 if math.sin(a)>.14 else .045+.075*max(0,min(1,(math.sin(a)+.45)/.59))**2),.013,H)
            P0=V((-.030,.262,.050))        # side parting, fringe swept across the forehead
            for dx,l,rd,b in((.16,.112,.026,(.012,-.050,.016)),(.42,.122,.027,(.014,-.052,.014)),(.75,.128,.027,(.010,-.060,.004)),(1.15,.135,.026,(.0,-.075,-.012))):
                d=V((dx,-.52,.52)).normalized();lock(P0+V((.012*dx,0,.004)),d,rd,l,b)
            for dx,l,b in((-.55,.100,(-.004,-.05,.0)),(-.95,.105,(.0,-.07,-.018))):lock(P0,V((dx,-.55,.38)).normalized(),.026,l,b)
            for x in(1,-1):lock(V((x*.079,.215,.036)),(x*.13,-1,.10),.021,.185,(x*.006,0,-.012),.6);lock(V((x*.074,.222,.052)),(x*.22,-1,.06),.018,.115,(x*.004,0,-.02),.6);lock(V((x*.087,.165,.008)),(x*.06,-1,0),.014,.105,(x*.010,0,-.01),.6)
            for i in range(9):
                a=rad(180+22+136*i/8);p=hpt(.066,a,.010);lock(p,(math.cos(a)*.10,-1,math.sin(a)*.12),.022,r.uniform(.045,.075),(0,0,.012),.5)
            for i in range(7):lock(V((r.uniform(-.015,.015),.225,-.118)),(r.uniform(-.22,.22),-.10+r.uniform(-.1,.2),-.75),.036,r.uniform(.22,.31),(r.uniform(-.03,.05),-.20,.13),.8)
            add(sph(1,18,10,(0,.222,-.120),(.026,.026,.016)),M['scarf'])
            cl=flat(name+'clip','F2C14E');add(sph(1,16,8,(.066,.214,.064),(.017,.0055,.006)),cl)
        else:
            cap(lambda a:.222+.008*math.cos(3*a) if math.sin(a)>.35 else (.222-(.35-math.sin(a))*.24 if math.sin(a)>-.0 else .055+.05*max(0,1+math.sin(a)*4)),.008,H)
            for i in range(20):
                a=rad(20+140*(i%10)/9+r.uniform(-4,4));y=.225 if i<10 else .250;p=hpt(y,a,.002);lock(p,V((math.cos(a)*.35,.62 if i<10 else .30,-.55)),.021,r.uniform(.062,.090),(0,-.028,-.03),.5)
            for i in range(15):
                a=rad(12+156*i/14);p=hpt(.012+.022*abs(i-7)/7,a,.0,1);lock(p-V((0,-.004,.006)),V((math.cos(a)*.35,-1,math.sin(a)*.30)),.017,r.uniform(.034,.052)*(1.25-abs(i-7)/12),(0,-.004,-.006),.7)
        s.face_({})
        s.gest('relax','relax')
    def face_(s,a):   # swap in the painted face for this expression, painted once and reused
        k='_'.join(f'{q}{a[q]}' for q in sorted(a)) or 'base'
        if k not in s.cache:
            import facepaint,hashlib;h_=hashlib.md5((s.kind+k+open(facepaint.__file__).read()).encode()).hexdigest()[:12];os.makedirs('tex',exist_ok=True);p=f'tex/{h_}.png'
            if not os.path.exists(p):t=f'tex/{h_}.{os.getpid()}.png';s.paint.draw(**a).save(t);os.replace(t,p)
            s.cache[k]=bpy.data.images.load(os.path.abspath(p))
        s.tex.image=s.cache[k]
    def place_at(s,p):s.W=Matrix.Translation(V(p))@Matrix.Diagonal((s.k,s.k,s.k,1))
