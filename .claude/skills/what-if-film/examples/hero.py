"""Hero v2: lofted clothes, hair, two-part shoes, posable hands. args as toon.py + argv[7]=look"""
from hero_toon import *
V=Vector;rad=math.radians;R=.25
PU=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'punch_shot.py')).read()
exec(PU[PU.index('def ease('):PU.index("SUNS=")]);exec(PU[PU.index('SUNS='):PU.index("SHADOW=")]);exec(PU[PU.index('ROOT='):PU.index('class Fighter')])
SHADOW=flat('shadow','8A86A8')
def loft(rings,u=28):   # rings: (y,rx,rz,cz) closed at both ends
    v=[];f=[];n=len(rings)
    for y,rx,rz,cz in rings:
        for j in range(u):a=2*math.pi*j/u;v.append((rx*math.cos(a),y,cz+rz*math.sin(a)))
    for i in range(n-1):
        for j in range(u):a=i*u+j;b=i*u+(j+1)%u;f.append((a,a+u,b+u,b))
    f.append(tuple(range(u)));f.append(tuple((n-1)*u+j for j in reversed(range(u))));return v,f
def smooth(keys,n=16):   # smooth profile through (y,rx,rz,cz)
    o=[]
    for i in range(n+1):
        s=i/n*(len(keys)-1);k=min(int(s),len(keys)-2);x=s-k;p=[keys[max(0,min(len(keys)-1,k+d))] for d in(-1,0,1,2)]
        o.append(tuple(.5*((2*b)+(c-a)*x+(2*a-5*b+4*c-d)*x*x+(3*b-a-3*c+d)*x**3) for a,b,c,d in zip(*p)))
    return o
def join(*g):
    v,f=[],[]
    for a,b in g:q=len(v);v+=list(a);f+=[tuple(q+e for e in k) for k in b]
    return v,f
def spike(p,d,r,l,bend,flatn=.55,up=None):   # curved tapering lock of hair
    d=V(d).normalized();x=d.cross(V(p)).normalized();n=x.cross(d);v=[];f=[];K_=8;U=10
    for i in range(K_+1):
        s=i/K_;c=V(p)+d*l*s+V(bend)*s*s;w=r*(1-s)**.75*(1 if i<K_ else 0)+.0006
        for j in range(U):a=2*math.pi*j/U;v.append(tuple(c+x*w*math.cos(a)+n*w*flatn*math.sin(a)))
    for i in range(K_):
        for j in range(U):a=i*U+j;b=i*U+(j+1)%U;f.append((a,b,b+U,a+U))
    return v,f
LOOK=dict(
 A=dict(skin=('F2CFAE','B98A93'),coat=('3F7F86','2A4C68'),trim=('F0A43C','A85F45'),pant=('3E4058','272942'),shoe=('E9E4DC','A29BB8'),sole=('C9483C','7E2E4A'),scarf=('E2483C','8E2A4C'),hair=('3A2A38','20182A'),head='hair'),
 B=dict(skin=('8E5A41','5A3547'),coat=('C2593B','7C3446'),trim=('F1E3CB','B09AA6'),pant=('4B5B6E','2F3850'),shoe=('3A3A50','232338'),sole=('F1E3CB','B09AA6'),scarf=('2F4A73','1F2C50'),hair=('241C26','15121E'),head='beanie'),
 C=dict(skin=('F4E3D7','AFA0C4'),coat=('41445C','282A42'),trim=('E2483C','8E2A4C'),pant=('2F3044','1E1F33'),shoe=('6B5A66','3C3650'),sole=('D8D2DC','9A93B0'),scarf=('E2483C','8E2A4C'),hair=('C9CBD8','8486A8'),head='hood'))
BO=['hips','chest','neck','head']+[a+s for s in('.L','.R') for a in('arm','fore','hand','thigh','shin','foot','toe')]
SHX,ARM,FORE,TH,SN=.178,.235,.215,.315,.285
JK=smooth([(-.105,.172,.128,.0),(-.02,.158,.118,.0),(.07,.150,.112,.002),(.16,.170,.124,.004),(.245,.172,.118,.0),(.300,.120,.092,-.006),(.330,.066,.062,-.010)],18)
def front(y):
    for a,b in zip(JK,JK[1:]):
        if a[0]<=y<=b[0]:x=(y-a[0])/(b[0]-a[0]);return a[1]+(b[1]-a[1])*x,a[2]+(b[2]-a[2])*x+a[3]
    return JK[-1][1],JK[-1][2]
def tip(o,K_=8,U=10):   # let the ink line thin out to nothing at the end of a lock
    g=o.vertex_groups.new(name='w')
    for i in range(K_+1):g.add([i*U+j for j in range(U)],min(1,(1-i/K_)*1.9),'REPLACE')
    if 'line' in o.modifiers:o.modifiers['line'].vertex_group='w';o.modifiers['line'].thickness_vertex_group=0
    return o
class Hero:
    def __init__(s,name,look):
        C_=LOOK[look];s.name=name;s.W=Matrix.Identity(4);s.NL=.085;s.G=1;s.SY=.245;s.ew=s.eh=1;s.parts=[];s.look=look;L=LN;s.L=L
        M={k:mat(name+k,v[0],v[1],None) for k,v in C_.items() if isinstance(v,tuple)};s.M=M;LNE=flat(name+'fold',C_['coat'][1]);LNP=flat(name+'foldp','1B1C30');TR=M['trim']
        def add(b,geo,m,loc=(0,0,0),r=(0,0,0),line=L,sh=True,tag=None):
            v,f=geo;o=obj(name+b,v,f,m,line);q=None
            if sh:
                q=bpy.data.objects.new('sh',o.data);C.objects.link(q)
                for i in range(len(o.data.materials)):q.material_slots[i].link='OBJECT';q.material_slots[i].material=SHADOW
            s.parts.append([o,b,Matrix.Translation(V(loc))@Euler(r).to_matrix().to_4x4(),q,tag]);return o
        s.add=add
        def strip(b,pts,w,m,taper=True):   # thin drawn line lying on a surface
            v=[];n=len(pts)
            for i,(p,sd) in enumerate(pts):k=w*(math.sin(math.pi*(i+.3)/(n-.4)) if taper else 1);v+=[tuple(V(p)+V(sd)*k),tuple(V(p)-V(sd)*k)]
            add(b,(v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)]),m,line=0,sh=False)
        def ring(b,y,r,a0,a1,sl,m,w=.0045):strip(b,[((r*math.cos(a),y+sl*math.sin(q*math.pi),r*math.sin(a)),(0,1,0)) for q in[i/10 for i in range(11)] for a in[a0+(a1-a0)*q]],w,m)
        # trousers, jacket
        add('hips',loft(smooth([(-.09,.085,.08,0),(-.05,.140,.112,0),(.02,.148,.112,0),(.09,.142,.106,0)],8)),M['pant'])
        add('chest',loft(JK),M['coat'])
        hem=[(y,rx*1.045,rz*1.05,c) for y,rx,rz,c in smooth([(-.112,.170,.126,0),(-.095,.172,.129,0),(-.068,.166,.125,0),(-.056,.163,.121,0)],6)];add('chest',loft(hem),TR)
        strip('chest',[((0,y,front(y)[1]+.004),(1,0,0)) for y in[-.05+.028*i for i in range(12)]],.0042,LNP,False)
        for x in(1,-1):
            def on(px,y):rx,rz=front(y);return (px,y,rz*math.sqrt(max(0,1-(px/rx)**2))+.004)
            strip('chest',[(on(x*(.055+.045*i/6),.005+.035*i/6),(.4*x,-1,0)) for i in range(7)],.0045,LNP)        # pockets
            strip('chest',[(on(x*(.128+.012*math.sin(i)),.10+.05*i/6),(1,0,0)) for i in range(7)],.0035,LNE)
            strip('chest',[(on(x*(.060+.05*i/6),-.035+.012*math.sin(i/2)),(0,1,0)) for i in range(7)],.0035,LNE)
        # limbs
        for q,x in(('.L',1),('.R',-1)):
            add('arm'+q,loft(smooth([(-.062,.025,.025,0),(-.045,.052,.054,0),(.0,.070,.070,0),(.10,.062,.064,0),(.20,.055,.058,0),(.250,.055,.056,0),(.275,.030,.03,0)],14)),M['coat'])
            add('fore'+q,loft(smooth([(-.045,.03,.03,0),(-.02,.054,.056,0),(.05,.056,.058,0),(.13,.050,.052,0),(.178,.050,.052,0),(.186,.044,.044,0)],12)),M['coat'])
            add('fore'+q,loft(smooth([(.158,.050,.052,0),(.166,.057,.058,0),(.190,.056,.057,0),(.198,.046,.046,0)],6)),TR)
            # stripe down the sleeve: his own mark
            strip('arm'+q,[((x*(.0735-.012*i/9),-.01+.23*i/9,.0),(0,0,1)) for i in range(10)],.012,TR,False)
            for y,a in((.20,.4),(.225,.9)):ring('arm'+q,y,.060,a,a+1.9,.012,LNE)
            ring('fore'+q,.02,.061,.5,2.5,-.010,LNE);ring('fore'+q,.125,.055,1.2,2.9,.010,LNE)
            add('thigh'+q,loft(smooth([(-.05,.055,.06,0),(.0,.086,.094,0),(.12,.080,.086,0),(.24,.066,.070,0),(.315,.064,.068,0),(.350,.03,.035,0)],14)),M['pant'])
            add('shin'+q,loft(smooth([(-.045,.03,.035,0),(-.01,.063,.067,0),(.08,.064,.070,-.008),(.18,.056,.060,-.004),(.250,.060,.063,0),(.264,.050,.052,0)],14)),M['pant'])
            for y,a in((.262,.3),(.285,.8)):ring('thigh'+q,y,.0725,a,a+1.9,.012,LNP)
            ring('shin'+q,.215,.0645,.2,2.2,.010,LNP);ring('shin'+q,.238,.066,1.0,3.0,-.008,LNP)
            # shoe: (forward, half width, height bottom..top) built flat, then tilted into the foot bone
            def shoe(rows):
                v=[];U=20
                for y,w,z0,z1 in rows:
                    for j in range(U):
                        a=2*math.pi*j/U;c,n_=math.cos(a),math.sin(a);v.append((w*math.copysign(abs(c)**.75,c),y,(z0+z1)/2+(z1-z0)/2*math.copysign(abs(n_)**.75,n_)))
                f=[(i*U+j,(i+1)*U+j,(i+1)*U+(j+1)%U,i*U+(j+1)%U) for i in range(len(rows)-1) for j in range(U)]+[tuple(range(U)),tuple((len(rows)-1)*U+j for j in reversed(range(U)))];return v,f
            T=(rad(19.2),0,0)
            add('foot'+q,shoe([(-.068,.022,-.060,-.030),(-.062,.042,-.070,.0),(-.035,.051,-.072,.030),(.01,.052,-.072,.028),(.05,.052,-.072,-.002),(.085,.056,-.072,-.018),(.105,.056,-.072,-.024),(.118,.050,-.068,-.030)]),M['shoe'],r=T)
            add('foot'+q,shoe([(-.076,.030,-.090,-.066),(-.066,.050,-.090,-.062),(.0,.056,-.090,-.062),(.10,.060,-.090,-.064),(.112,.058,-.088,-.066)]),M['sole'],r=T)
            add('toe'+q,shoe([(-.020,.050,.018,.062),(.0,.056,.018,.062),(.03,.057,.018,.056),(.058,.046,.018,.044),(.072,.022,.018,.030)]),M['shoe'])
            add('toe'+q,shoe([(-.012,.058,.0,.024),(.03,.061,.0,.024),(.062,.050,.0,.024),(.080,.024,.002,.020)]),M['sole'])
            strip('foot'+q,[((-.034+.068*i/6,.045+.0,.012+.0*i),(0,1,-.6)) for i in range(7)],.0035,LNP) if 0 else None
            # hands
            add('hand'+q,loft(smooth([(-.03,.022,.020,0),(.0,.030,.024,0),(.045,.040,.024,0),(.078,.040,.021,0),(.088,.030,.012,0)],8),18),M['skin'])
            for pose,c1,c2 in(('relax',22,38),('fist',88,95),('open',2,6)):
                for i in range(4):
                    l1,l2=.040+.004*(i in(1,2)),.036+.004*(i in(1,2));b0=V(((-.030+.020*i),.080,0))
                    k1,k2=rad(c1+(i*4 if pose=='relax' else 0)),rad(c1+c2);d1=V((0,math.cos(k1),-math.sin(k1)))
                    add('hand'+q,limb(l1,.0125,.0118,1,10,4),M['skin'],b0,(-k1,0,0),L*.62,tag=pose);add('hand'+q,limb(l2,.0118,.010,1,10,4),M['skin'],b0+d1*l1,(-k2,0,0),L*.62,tag=pose)
                    # small line across the knuckle
                tz={'relax':(-.5,0,x*.55),'fist':(-1.0,0,-x*.35),'open':(-.1,0,x*.95)}[pose]
                add('hand'+q,limb(.052,.015,.0115,1,10,4),M['skin'],(-x*.032,.018,-.008),tz,L*.62,tag=pose)
        add('neck',limb(.13,.052,.050,1,20,5),M['skin'],(0,-.03,0))
        # head, ears, face
        c=(0,R-.02,0);add('head',sph(R,64,32,c),M['skin'])
        if C_['head']!='hood':
            for x in(1,-1):add('head',sph(1,18,12,(0,0,0),(.022,.044,.034)),M['skin'],(x*.246,R-.035,-.012),(0,x*.25,0))
        E=s.eyes=[];s.brow=[]
        for x in(1,-1):
            E.append((s.face(x*.080,-.012,.023,.041),x));s.hi=getattr(s,'hi',[])+[s.face(x*.080+.008,.008,.0075,.011,0,flat(name+'w','FFFFFF'),.010)]
            s.brow.append((s.face(x*.082,.064,.036,.0085,x*.20,flat(name+'br',C_['hair'][1])),x))
        s.mouth=s.face(.0,-.100,.024,.005);s.mo=[s.face(.0,-.104,.03,.03,0,m_,l_) for m_,l_ in((BLACK,.0045),(flat(name+'in','5A1A2C'),.0060),(flat(name+'tg','C75A60'),.0072),(flat(name+'th','FFFFFF'),.0084))];s.talk=(0,0,0);s.gaze=(0,0);s.face(-.132,-.070,.028,.0048,.5,flat(name+'scar','C94A50'))
        s.hair(C_['head'],M,add)
        # collar ring and folded hood on the back
        v,f=[],[]
        for i in range(40):
            for j in range(14):
                a=2*math.pi*i/40;b=2*math.pi*j/14;r=.092+.040*math.cos(b);v.append((r*math.cos(a)*1.06,.020+.044*math.sin(b)+.010*math.sin(3*a),r*math.sin(a)));f.append((i*14+j,i*14+(j+1)%14,((i+1)%40)*14+(j+1)%14,((i+1)%40)*14+j))
        add('neck',(v,f),M['scarf'])
        s.gest('relax','relax')
    def face(s,px,py,sx,sy,rot=0,m=BLACK,lift=.004):
        z=math.sqrt(max(0,R*R-px*px-py*py));n=V((px,py,z)).normalized();X=V((0,1,0)).cross(n).normalized();o=s.add('head',sph(1,20,10,(0,0,0),(sx,sy,.004)),m,line=0,sh=False)
        s.parts[-1][2]=M4(V((0,R-.02,0))+n*(R+lift),Matrix((X,n.cross(X).normalized(),n)).transposed()@Matrix.Rotation(rot,3,'Z'));s.parts[-1].append(s.parts[-1][2].copy());return o
    def shell(s,r,hl,rows=16,cols=56,ymin=None):   # cap of the head sphere, cut along a smooth hairline hl(z,x)
        v=[];f=[]
        for j in range(cols):
            a=2*math.pi*j/cols;t=0
            while t<math.pi and math.cos(t)>hl(math.sin(t)*math.cos(a),abs(math.sin(t)*math.sin(a))):t+=.01
            for i in range(rows+1):q=t*i/rows;v.append((r*math.sin(q)*math.sin(a),R-.02+r*math.cos(q),r*math.sin(q)*math.cos(a)))
        for j in range(cols):
            for i in range(rows):a=j*(rows+1)+i;b=((j+1)%cols)*(rows+1)+i;f.append((a,a+1,b+1,b))
        return v,f
    def hair(s,kind,M,add):
        rnd=random.Random(5);O=V((0,R-.02,0));H=M['hair']
        def at(x,y,z,k=1.0):n=V((x,y,z)).normalized();return O+n*R*k,n
        if kind=='hair':
            add('head',s.shell(R*1.045,lambda z,x:-.02+.62*z-.10*x+(.0 if z>0 else .12*z)),H)
            for x,y,z,d,r,l,b in[(-.50,.72,.62,(-.55,-.50,.45),.050,.13,(0,-.03,0)),(-.22,.76,.70,(-.30,-.62,.50),.052,.14,(-.02,-.03,0)),(.06,.76,.72,(.22,-.60,.52),.052,.13,(.03,-.02,0)),(.32,.74,.66,(.50,-.52,.45),.052,.15,(.03,-.03,0)),(.58,.62,.55,(.60,-.62,.25),.045,.14,(.02,-.03,0)),(-.74,.46,.44,(-.35,-.85,.2),.040,.13,(0,-.02,0)),(.78,.40,.42,(.30,-.88,.2),.040,.13,(0,-.02,0))]:
                p,n=at(x,y,z,.99);tip(add('head',spike(p,d,r,l,b),H))
            for i in range(17):   # swept-back crown
                a=rad(-80+160*(i%6)/5+rnd.uniform(-9,9));e=[.93,.62,.25][i//6];zz=[-.10,-.62,-.92][i//6];p,n=at(math.sin(a)*.72,e,zz*math.cos(a)*1.0+.05,.95)
                tip(add('head',spike(p,n*.55+V((math.sin(a)*.3,.10,-.62)),.066,rnd.uniform(.14,.21),(0,-.035,-.01)),H))
        elif kind=='beanie':
            hl=lambda z,x:.42+.16*z
            for i in range(9):
                a=rad(-78+156*i/8);p,n=at(math.sin(a),.50,math.cos(a),.985);tip(add('head',spike(p,(math.sin(a)*.45+rnd.uniform(-.2,.2),-1,math.cos(a)*.35),.036,rnd.uniform(.065,.10),(rnd.uniform(-.02,.02),0,.0)),H))
            add('head',s.shell(R*1.02,lambda z,x:-.08+.75*z+.15*x),H)
            v,f=s.shell(R*1.075,hl);v=[(x,y+max(0,y-.33)*.35,z-max(0,y-.33)*.25) for x,y,z in v];add('head',(v,f),M['scarf'])
            t=[];g=[]
            for j in range(56):
                a=2*math.pi*j/56;q=0
                while math.cos(q)>hl(math.sin(q)*math.cos(a),0):q+=.01
                for k in range(10):b=2*math.pi*k/10;rr=R*1.085+.020*math.cos(b);y=R-.02+R*1.08*math.cos(q)+.034*math.sin(b);t.append((rr*math.sin(q)*math.sin(a),y,rr*math.sin(q)*math.cos(a)))
            for j in range(56):
                for k in range(10):g.append((j*10+k,((j+1)%56)*10+k,((j+1)%56)*10+(k+1)%10,j*10+(k+1)%10))
            add('head',(t,[tuple(reversed(x)) for x in g]),M['trim'])
        else:
            # hood: a shell around the head with an opening at the face, pointed at the back
            v=[];f=[];U,W_=48,14
            for i in range(W_+1):
                for j in range(U):
                    q=rad(52)+(math.pi-rad(52))*i/W_;a=2*math.pi*j/U;r=R*1.17;x=r*math.sin(q)*math.cos(a)*.97;y=r*math.sin(q)*math.sin(a)*1.03;z=r*math.cos(q)
                    if z<-.05:y+=.10*((-z-.05)/r)**1.5
                    v.append((x,R-.02+max(y,-.262)+.012,z*1.08))
            f=[(i*U+j,(i+1)*U+j,(i+1)*U+(j+1)%U,i*U+(j+1)%U) for i in range(W_) for j in range(U)];add('head',(v,[tuple(reversed(k)) for k in f]),M['coat'])
            t=[];g=[]
            for j in range(U):
                a=2*math.pi*j/U
                for k in range(10):b=2*math.pi*k/10;q=rad(52);r=R*1.17+.015*math.cos(b);t.append((r*math.sin(q)*math.cos(a)*.97,R-.02+max(r*math.sin(q)*math.sin(a)*1.03,-.262)+.012,(R*1.17*math.cos(q)+.016*math.sin(b))*1.08))
            g=[(j*10+k,((j+1)%U)*10+k,((j+1)%U)*10+(k+1)%10,j*10+(k+1)%10) for j in range(U) for k in range(10)];add('head',(t,g),M['trim'])
            for x,y,d,r,l in[(-.42,.70,(-.35,-.8,.35),.046,.13),(-.14,.74,(-.25,-.8,.4),.050,.15),(.14,.74,(.30,-.75,.4),.050,.13),(.42,.68,(.45,-.8,.3),.046,.14)]:
                p,n=at(x,y,.68,.99);tip(add('head',spike(p,d,r,l,(0,-.01,0)),H))
    def gest(s,l,r):
        for p in s.parts:
            if p[4]:on=p[4]==(l if p[1]=='hand.L' else r);p[0].hide_render=not on;p[3].hide_render=not on
    def express(s,lid=1,brow=0,mouth=1):
        for p in s.parts:
            if len(p)>5:
                o=p[0]
                G=Matrix.Translation((s.gaze[0]*.012,s.gaze[1]*.010,0))
                if any(o is e for e,_ in s.eyes):p[2]=p[5]@G@Matrix.Diagonal((s.ew,max(.12,lid)*s.eh,1,1))
                elif o in s.hi:o.hide_render=lid<.55;p[2]=p[5]@G
                elif any(o is e for e,_ in s.brow):x=[x for e,x in s.brow if e is o][0];p[2]=p[5]@Matrix.Translation((0,-.012*(1-min(1,lid)),0))@Matrix.Rotation(x*rad(brow),4,'Z')
                elif o in s.mo:
                    w,q,te=s.talk;i=s.mo.index(o);o.hide_render=q<=0 or (i==3 and not te) or (i==2 and q<.018);w,q=w/.03,q/.03
                    p[2]=p[5]@[Matrix.Diagonal((w+.17,q+.17,1,1)),Matrix.Diagonal((w,q,1,1)),Matrix.Translation((0,-q*.03*.55,0))@Matrix.Diagonal((w*.62,q*.40,1,1)),Matrix.Translation((0,q*.03*.62,0))@Matrix.Diagonal((w*.66,q*.26,1,1))][i]
                elif o is s.mouth:o.hide_render=s.talk[1]>0;p[2]=p[5]@Matrix.Diagonal((.75 if mouth>1.5 else 1,mouth,1,1))
    def shoulder(s,P,x):
        hr=rot(*P['hipR']);cr=rot(*P['chestR']);return P['pelvis']+hr@V((0,0,.155))+cr@V((x*SHX*s.G,.0,s.SY))
    def lines(s,f):   # keep the ink the same width on screen in wide shots and close-ups
        for p in s.parts:
            if 'line' in p[0].modifiers:s.t0=getattr(s,'t0',{});m=p[0].modifiers['line'];m.thickness=s.t0.setdefault(p[0].name,m.thickness)*f
    def solve(s,P):
        B={};hr=rot(*P['hipR']);cr=rot(*P['chestR']);p=P['pelvis'];mid=p+hr@V((0,0,.155));cu=cr@V((0,0,1));nk=mid+cu*.315;sq=P.get('sq',1)
        hd=nk+(cu*.6+V((0,0,.4))).normalized()*s.NL;HR=rot(*P['headR'])
        B['hips']=M4(p,hr@B0);B['chest']=M4(mid,cr@B0)@Matrix.Diagonal((1/math.sqrt(sq),sq,1/math.sqrt(sq),1));B['neck']=along(nk,hd,cr@V((0,-1,0)));B['head']=M4(hd,HR@B0);s.headc=hd+HR@V((0,0,R-.02))
        s.reach={}
        for q,x in(('.L',1),('.R',-1)):
            fr=cr@V((0,-1,0));sh=mid+cr@V((x*SHX*s.G,0,s.SY));el,wr,r=ik(sh,P['hand'+q],ARM,FORE,P['pole'+q]);s.reach['h'+q]=r
            B['arm'+q]=along(sh,el,fr);B['fore'+q]=along(el,wr,fr);hv=P.get('handD'+q,(wr-el).normalized());B['hand'+q]=along(wr,wr+hv,P.get('handN'+q,cr@V((x,0,0))))
            hf=hr@V((0,-1,0));hj=p+hr@V((x*.082,0,-.01));an,yaw,pit,toe=P['foot'+q];kn,an2,r=ik(hj,an,TH,SN,(rot(yaw)@V((x*.10,-1,.1)))*.6+hf*.4);s.reach['l'+q]=r
            B['thigh'+q]=along(hj,kn,hf);B['shin'+q]=along(kn,an2,hf);Rf=rot(yaw,pit);fd=Rf@V((0,-.944,-.328));B['foot'+q]=along(an2,an2+fd,Rf@V((0,-.328,.944)))
            ball=an2+Rf@V((0,-.105,-.090));Rt=rot(yaw,pit+toe);B['toe'+q]=M4(ball,Matrix((Rt@V((-1,0,0)),Rt@V((0,-1,0)),Rt@V((0,0,1)))).transposed())
        s.B=B
        for o in s.parts:
            m=s.W@B[o[1]]@o[2];place(o[0],m)
            if o[3]:place(o[3],PROJ@m)
def hang(h,P,x,sw=0,el=12,out_=.0):   # hand from arm angles, measured in the chest frame (0 = straight down)
    sh=h.shoulder(P,x);cr=rot(P['chestR'][0]);a=rad(sw);b=rad(sw+el);d=lambda t:cr@V((x*out_,-math.sin(t),-math.cos(t))).normalized();return sh+d(a)*ARM+d(b)*FORE*.995,d(b)
i_=PU[PU.index('def cloth('):PU.index("sc1=ribbon(")];exec(i_)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));C.objects.link(cam);S.camera=cam;cam.data.clip_end=500
def look(p,g,ln,ro=0):cam.data.lens=ln;cam.location=p;cam.rotation_euler=((V(g)-V(p)).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(rad(ro),3,'Z')).to_euler()
def scarf(h,sc,t,wind):
    M=h.B['neck'];cloth(sc[0],M,(.03,.02,-.115),(1,0,0),.62,.11,.15,t,0,wind,(0,-.3,-1));cloth(sc[1],M,(-.05,.02,-.115),(1,0,0),.46,.10,.13,t,2,wind+V((0,-.2,.1)),(0,-.3,-1))
