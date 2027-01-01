"""The living room, lived in.   room3.py DIR W H SPP cams..   (first day home: balloons and bunting; S and F: four years later)"""
src=open('room.py').read();i=src.index("# the cot");j=src.index("for x,y,p,c in((-2.7");k=src.index("CAMS=dict(");exec(src[:i]+src[j:k])
S=bpy.context.scene;R_=np.random.default_rng(8)
# wallpaper: little sprigs
b=Batch(2)
for r,z in enumerate(np.arange(1.10,3.05,.27)):
    for c,x in enumerate(np.arange(-5.2,3.6,.34)):
        x=x+(.17 if r%2 else 0)
        if abs(x-WX)<WW+.55 and z<2.5:continue
        y=YW-.004
        for a,s_,cl in((70,.050,'C9BC7A'),(110,.050,'BDB070'),(90,.032,'E8935E')):
            d=A(math.cos(math.radians(a)),0,math.sin(math.radians(a)));n=A(-d[2],0,d[0]);o=A(x,y-.001*(cl=='E8935E'),z)+(d*.045 if cl=='E8935E' else 0);b.add([o,o+d*s_*.5+n*s_*.22,o+d*s_,o+d*s_*.5-n*s_*.22],[(0,3,2,1)],cl)
b.done(mat('FFFFFF',.9,0,0,20,attr=1))
gold=mat('D9A441',.3,met=.6,spec=.8);wood=mat('9A5E34',.45,.2,.12,7,'woodx',coat=.3);wt=WH()
# clock
lathe((1.62,YW-.004,2.18),[(.19,0),(.19,.03),(.165,.045),(.001,.045)],mat('C9572E',.4,coat=.4),44,Rx(90),cap=0);lathe((1.62,YW-.045,2.18),[(.150,0),(.001,.004)],mat('FBF6EA',.6),44,Rx(90),cap=0)
for a,l,w_ in((60,.09,.011),(-35,.125,.008)):box((1.62+math.sin(math.radians(a))*l*.5,YW-.055,2.18+math.cos(math.radians(a))*l*.5),(w_,.004,l*.5),mat('2A2140'),0,Ry(a))
[box((1.62+.128*math.sin(q*math.pi/6),YW-.052,2.18+.128*math.cos(q*math.pi/6)),(.005,.003,.012),mat('2A2140'),0,Ry(q*30)) for q in range(12)]
# a small chest with flowers, photos and a lamp-less lamp base
box((-.16,2.16,.36),(.42,.17,.30),wood,.02);[box((-.16,1.985,.24+.20*q),(.37,.012,.085),mat('B27244',.45,.2,.12,7,'woodx',coat=.3),.01) for q in range(2)];[lathe((-.16+p*.15,1.97,.24+.20*q),[(.016,0),(.02,.02),(.001,.028)],gold,16,Rx(90),cap=0) for p in(-1,1) for q in range(2)];box((-.16,2.16,.675),(.46,.19,.018),wood,.008)
lathe((-.36,2.14,.69),[(.045,0),(.075,.05),(.070,.12),(.035,.17),(.045,.20)],mat('3E8FC4',.25,.04,.03,20,coat=.7),30);flowers((-.36,2.14,.99),.15,.13,.12,60,3) if 0 else [tube([(-.36,2.14,.86),(-.36+.10*math.cos(q),2.14+.05*math.sin(q),1.02+.06*(int(q)%2)),(-.36+.15*math.cos(q),2.12+.07*math.sin(q),1.10+.08*(int(q)%2))],.006,mat('4A8A4A')) for q in range(6)]
for q in range(6):
    p=(-.36+.15*math.cos(q),2.10+.07*math.sin(q),1.11+.08*(q%2));[lathe(A(*p)+A(.030*math.cos(a),-.01,.030*math.sin(a)),[(.026,0),(.001,.012)],mat(('F0668E','F6C445','FFFFFF')[q%3],.7),10,Rx(90),cap=0) for a in np.arange(5)*1.2566];lathe(A(*p)+A(0,-.02,0),[(.016,0),(.001,.01)],mat('E8932E',.7),10,Rx(90),cap=0)
for x,w_,h_,c in((-.02,.085,.11,'E8B23A'),(.17,.07,.09,'E8604C')):box((x,2.12,.69+h_),(w_,.012,h_),mat(c,.4,coat=.3),.006,Rx(-8));box((x,2.105,.69+h_),(w_*.78,.006,h_*.80),mat('CFE4EC',.5),0,Rx(-8));lathe((x,2.093,.69+h_*.95),[(w_*.33,0),(.001,.003)],mat('F4EEF8'),20,Rx(82),cap=0)
# cushions, a throw, books on the arm
for x,z,a,c in((-2.42,.80,16,'F6C445'),(-1.12,.80,-14,'F0668E'),(-2.16,.74,-8,'F4F1EA')):rb((x,1.52,z),(.19,.075,.19),.07,mat(c,.9,.06,.25,60),Ry(a)@Rx(-14))
rb((-1.62,1.34,.565),(.24,.16,.020),.016,mat('2E8E8A',.95,.08,.4,70));[box((-2.88+.01*q,1.50,.655+.035*q),(.12,.09,.016),mat(c,.6),.006,Rz(8*q)) for q,c in enumerate(('E8604C','3E7FB8','F6E6C0'))]
box((-4.35,.2,2.),(.05,2.4,2.),wl,0);box((-4.29,.2,.46),(.02,2.4,.44),wn,.004);box((-4.28,.2,.92),(.045,2.4,.03),WH(),.01)
# toys: basket, blocks, ball, a small robot of boxes
lathe((2.98,.72,0),[(.20,0),(.25,.14),(.27,.30),(.25,.30),(.23,.15),(.18,.03)],mat('C89A56',.9,.15,.6,60),36);[rb((2.98+.10*math.cos(q*1.6),.72+.09*math.sin(q*1.6),.32+.03*(q%2)),(.075,.075,.075),.03,mat(c,.5,coat=.3),Rz(q*30)@Rx(q*17)) for q,c in enumerate(('E8604C','3E86D8','F6C445','4AA85E'))]
[(box((x,y,.075+z),(.072,.072,.072),mat(c,.5,.04,.05,20,coat=.3),.012,Rz(a))) for x,y,z,a,c in((2.42,.55,0,12,'E8604C'),(2.60,.62,0,-10,'3E86D8'),(2.50,.58,.148,30,'F6C445'))]
v=lathe((2.30,1.12,.13),[(.13*math.sin(q),-.13*math.cos(q)) for q in np.linspace(.01,math.pi-.01,18)],mat('F0668E',.35,coat=.6),36,cap=0);lathe((2.30,1.12,.13),[(.1315*math.sin(q),-.1315*math.cos(q)) for q in np.linspace(1.3,1.84,5)],mat('F4F1EA',.35,coat=.6),36,Ry(25),cap=0)
# on the telly: a little cactus and a dish
lathe((1.72,1.98,1.23),[(.05,0),(.065,.09),(.055,.09)],mat('D8734A',.8,.08,.2,30),22);rb((1.72,1.98,1.39),(.038,.038,.09),.036,mat('4A9A5A',.8,.1,.3,50));[box((3.0,YW-.03,.32),(.05,.008,.05),wt,.006),box((3.0,YW-.04,.32),(.012,.006,.006),mat('2A2140'),0)]
# foreground leaves, soft and close
plant((-2.62,-1.75,0),1.25,'3E7FB8',9)
PARTY=set(S.objects)
P0,P1_=A(-.80,YW-.16,2.62),A(2.30,YW-.16,2.62);L_=[P0+(P1_-P0)*t-A(0,0,.26*4*t*(1-t)) for t in np.linspace(0,1,29)];tube(L_,.007,mat('F4F1EA'),sp=0)
for q in range(1,28,2):p=L_[q];c=('F0668E','F6C445','2E9A94','FFFFFF','8A5AD8')[q//2%5];obj([p+A(-.085,0,0),p+A(.085,0,0),p+A(0,-.02,-.19),p+A(-.085,.006,0),p+A(.085,.006,0),p+A(0,-.014,-.19)],[(0,2,1),(3,4,5)],mat(c,.8,.03,.05,30))
for x,y,z,c in((-.92,2.05,2.10,'F0668E'),(-1.10,2.0,2.42,'F6C445'),(2.62,2.05,2.36,'2E9AC0'),(2.84,2.05,2.62,'F0668E'),(2.46,2.0,2.70,'FFFFFF')):lathe((x,y,z),[(.165*math.sin(q)*(1-.13*math.cos(q)),-.20*math.cos(q)) for q in np.linspace(.01,math.pi-.01,20)],mat(c,.18,.02,0,5,spec=.6,coat=.9),36,cap=0);tube([(x,y,z-.20),(x+.02,y,z-.6),(x-.02,y,z-1.0)],.004,mat('F4F1EA'))
PARTY=[o for o in S.objects if o not in PARTY]
bw=mat('BCE6FC',.05,.01,0,spec=.9,coat=1.)
nt=bw.node_tree;B_=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0];B_.inputs['Alpha'].default_value=.62;r=np.random.default_rng(3);gx=np.linspace(-3.0,3.1,90);gy=np.linspace(-3.9,1.95,90)
hf=lambda x,y:.030+.014*math.sin(x*3.1+y*1.3)*math.sin(y*2.3)+.010*math.sin(y*5.1+x*2);v=[(x,y,hf(x,y)) for y in gy for x in gx];n=len(gx);obj(v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(gy)-1) for i in range(n-1)],bw,smooth=1)
pr=[(.034*math.cos(a),.026*math.sin(a)) for a in np.linspace(0,math.pi/2,5)];k=9;dv=[];df=[]
for a,b in pr[:-1]:dv+=[(a*math.cos(q),a*math.sin(q),b) for q in np.arange(k)*2*math.pi/k]
dv.append((0,0,pr[-1][1]));m_=len(pr)-1
for i in range(m_-1):df+=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for j in range(k)]
df+=[((m_-1)*k+j,(m_-1)*k+(j+1)%k,m_*k) for j in range(k)];dv=np.array(dv);V_=[];F_=[]
for j,y in enumerate(np.arange(-3.85,1.90,.072)):
    for i,x in enumerate(np.arange(-2.95+(.041 if j%2 else 0),3.05,.082)):q=len(V_)*len(dv);V_.append(dv+A(x,y,hf(x,y)));F_+=[tuple(z+q for z in f) for f in df]
CAMS=dict(W0=((.06,-4.05,1.22),(.04,1.2,.96),32,4.9,9),T0=((.95,-1.75,1.32),(1.40,1.42,1.26),36,3.2,4.5),W=((.06,-4.05,1.22),(.04,1.2,.96),32,4.9,9),T=((.95,-1.75,1.32),(1.40,1.42,1.26),36,3.2,4.5),M=((.95,-2.55,1.36),(1.08,1.3,1.32),33,3.8,7),B=((.20,-1.35,1.00),(.10,1.6,.98),36,2.2,2.8),S=((-1.55,-1.9,1.02),(-1.75,1.5,.80),38,3.4,7),F=((.35,-2.7,.26),(-1.25,1.4,.62),30,3.6,9),N=((.16,.14,.70),(-.10,1.18,1.36),19,1.1,5.6))
if __name__=='__main__':
    o,w,h,sp=sys.argv[1],*(int(q) for q in sys.argv[2:5]);os.makedirs(o,exist_ok=True)
    for k in sys.argv[5:]:
        if 1:[setattr(q,'hide_render',True) for q in PARTY]
        e,g,l,f,s=CAMS[k];t1=time.time();shoot(e,g,l,f'{o}/{k}.png',w,h,sp,f,s);print(k,round(time.time()-t1,1),flush=True)
