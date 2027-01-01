"""Things you could pick up.   exec'd inside cosy.py"""
def leather(c,gr=215.,rough=.36):
    k=('leather',c,gr)
    if k in _M_:return _M_[k]
    m=bpy.data.materials.new('le');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;p=N['Principled BSDF'];p.inputs['Roughness'].default_value=rough;p.inputs['Coat Weight'].default_value=.22;p.inputs['Coat Roughness'].default_value=.25;co=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=gr;L.new(co.outputs['Object'],v.inputs['Vector']);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=14;n.inputs['Detail'].default_value=6;L.new(co.outputs['Object'],n.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB');q=np.array(lin(c)[:3]);r.color_ramp.elements[0].color=(*(q*.72),1);r.color_ramp.elements[1].color=(*(np.clip(q*1.28,0,1)),1);r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.74;L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],p.inputs['Base Color'])
    s=N.new('ShaderNodeMapRange');s.inputs[2].default_value=.16;L.new(v.outputs['Distance'],s.inputs[0]);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.42;b.inputs['Distance'].default_value=.0012;L.new(s.outputs[0],b.inputs['Height']);L.new(b.outputs[0],p.inputs['Normal']);_M_[k]=m;return m
_M_={}
def glass(c='FFFFFF',a=1.):
    k=('glass',c)
    if k in _M_:return _M_[k]
    m=bpy.data.materials.new('gl');m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=lin(c);p.inputs['Roughness'].default_value=.02;p.inputs['Transmission Weight'].default_value=1.;p.inputs['IOR'].default_value=1.25;_M_[k]=m;return m
def torus(c,R_,r_,m,M=np.eye(3),n=36):P=[A(*c)+M@A(R_*math.cos(a),R_*math.sin(a),0) for a in np.linspace(0,2*math.pi,n)];return tube(P,r_,m,sp=0)
def handbag(p,rot=0.,op=0.,col='8E2638'):   # oxblood, old, looked after.  op: how far its mouth is open
    M=Rz(rot);O=A(*p);le=leather(col);ed=leather('5E1626');G=[];HW,HD,H,AR=.150,.064,.176,.040
    def sf(th,u):
        ct,st=math.cos(th),math.sin(th);e=.52;x=abs(ct)**e*(1 if ct>0 else -1);y=abs(st)**e*(1 if st>0 else -1);bulge=math.sin(math.pi*min(1,u*1.05))*.016;w_=HW*(.93+.10*math.sin(math.pi*u*.75))*(1-.16*u**3);d=HD*(1-.72*u**1.6)+bulge*.7;yy=y*d+(-1 if st<0 else 1)*op*.050*u**2.4*abs(st)**.35;return O+M@A(x*w_,yy,.006+u*(H+AR*(1-min(1,(x*1.02))**2) if abs(x)<1 else H))
    n,k=96,30;v=[sf(2*math.pi*i/n,j/k) for j in range(k+1) for i in range(n)];F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k) for i in range(n)]+[tuple(range(n))[::-1]];body=obj(v,F,le,smooth=1);G.append([body])
    if op>0:v=[O+(q-O)*A(.965,.955,1)-A(0,0,.004) for q in v];obj(v,[q[::-1] for q in F],mat('1A0A18',.9,0,0),smooth=1)
    fr=[tube([sf(s_*(math.pi*q/24),1.) for q in range(1,24)],.0052,BR,sp=0) for s_ in(1,-1)];G.append(fr)   # the brass mouth
    G.append([tube([sf(a,u) for u in np.linspace(.02,.98,16)],.0042,ed) for a in(.0001,math.pi-.0001)])
    st=Batch(1);path=[(-math.pi/2+1.02*q,u) for q,u in [(-1,z) for z in np.linspace(.90,.16,26)]+[(x,.16) for x in np.sign(np.linspace(-1,1,160))*abs(np.linspace(-1,1,160))**.6]+[(1,z) for z in np.linspace(.16,.90,26)]];P=np.array([sf(a,u) for a,u in path]);L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];P=np.stack([np.interp(np.linspace(0,L_[-1],118),L_,P[:,i]) for i in range(3)],1)
    for a,b_ in zip(P[::2],P[1::2]):
        d=b_-a;q=np.linalg.norm(d)+1e-9;X=d/q;n_=M@A(0,-1,0);Z=np.cross(X,n_);Z/=np.linalg.norm(Z)+1e-9;st.box((a+b_)/2+n_*.0015,(q*.42,.0011,.0014),'F0D29A',np.stack([X,np.cross(Z,X),Z],1))
    st.done(mat('FFFFFF',.8,.05,.1,60,attr=1))
    c0=sf(-math.pi/2,1.);c1=sf(math.pi/2,1.);cl=[]
    for c_,dx in((c0,-.011),(c1,.011)):cl.append(tube([c_,c_+M@A(dx*.5,0,.012)],.0042,BR,sp=0));q=c_+M@A(dx,0,.022);cl.append(lathe(q,[(.0135*math.sin(a),-.0135*math.cos(a)) for a in np.linspace(.01,math.pi-.01,18)],BR,28,cap=0))
    G.append(cl);rg=[];hd=[]
    for s_ in(-1,1):b_=sf(-math.pi/2+s_*.62,.90);rg.append(torus(b_+M@A(0,-.004,.020),.0115,.0026,BR,M@Rx(90)));rg.append(box(b_+M@A(0,-.003,.002),(.010,.0035,.010),BR,.002,M))
    a,b_=[sf(-math.pi/2+s_*.62,.90)+M@A(0,-.006,.030) for s_ in(-1,1)];mid=(a+b_)/2;hp=[a,a+(mid-a)*.10+A(0,0,.060),mid+(a-mid)*.45+A(0,0,.112),mid+A(0,0,.124),mid+(b_-mid)*.45+A(0,0,.112),b_+(mid-b_)*.10+A(0,0,.060),b_];hd.append(tube(hp,.0085,le));G.append(rg);G.append(hd)
    wr=Batch(2);Q=spl(hp);[wr.box(Q[i]+M@A(0,-.0088,0),(.0011,.0008,.0042),'F0D29A',M) for i in range(6,len(Q)-6,2)];wr.done(mat('FFFFFF',.8,attr=1))
    tg=sf(-math.pi/2,.44)+M@A(0,-.0035,0);G.append([box(tg,(.026,.0022,.010),BR,.003,M)]);[lathe(tg+M@A(q*.020,-.003,0),[(.001,.0016),(.0028,0)],IR,12,M@Rx(90),cap=0) for q in(-1,1)]
    # a charm on a little chain
    s0=sf(-math.pi/2+.62,.90)+M@A(.006,-.010,.008);[torus(s0+M@A(.002*(-1)**i,-.001-.0022*i,-.0065*i),.0042,.0011,BR,M@(Rx(90) if i%2 else Ry(90)),14) for i in range(7)];q=s0+M@A(0,-.021,-.062);R1,R2=.0185,.0085;G.append([slab_(q,M,[((R1 if i%2==0 else R2)*math.sin(i*math.pi/5),(R1 if i%2==0 else R2)*math.cos(i*math.pi/5)) for i in range(10)],.0035,BR)])
    for s_ in(-1,1):   # brass corners
        G.append([lathe(sf(-math.pi/2+s_*.93,.055)+M@A(0,.004,0),[(.016*math.sin(a),-.016*math.cos(a)) for a in np.linspace(.01,math.pi-.01,14)],BR,22,cap=0)])
    return G
def slab_(c,M,P,th,m):n=len(P);v=[A(*c)+M@A(x,y,z) for y in(-th,th) for x,z in P];return obj(v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,bevel=.0012)
def jam(p,c='A8142E',s=1.,cov='C8383A'):
    O=A(*p);R_=.036*s;h=.078*s;g=lathe(O,[(.001,0),(R_*.92,0),(R_,.006*s),(R_,h*.80),(R_*.86,h*.92),(R_*.86,h)],glass(),40,cap=0);lathe(O+A(0,0,.004*s),[(.001,0),(R_*.90,0),(R_*.93,.005),(R_*.93,h*.74),(.001,h*.745)],mat(c,.18,.25,.3,40,coat=.6),36)
    rf=[];n=72;v=[O+A(0,0,h+.010*s)];F=[]
    for j,(rr_,z) in enumerate(((.5,.0095),(.90,.008),(1.02,.002),(1.04,-.010),(1.24,-.024))):
        for i in range(n):a=2*math.pi*i/n;q=R_*rr_*(1+(.10*math.sin(a*11) if j==4 else .0))+0;v.append(O+A(q*math.cos(a),q*math.sin(a),h+z*s+(.004*s*math.sin(a*11+1) if j==4 else 0)))
    F=[(0,1+i,1+(i+1)%n) for i in range(n)];F+=[(1+j*n+i,1+(j+1)*n+i,1+(j+1)*n+(i+1)%n,1+j*n+(i+1)%n) for j in range(4) for i in range(n)];cv=obj(v,F,gingham('jamc%s'%cov,'FBF4E6',cov,95),smooth=1);so=cv.modifiers.new('s','SOLIDIFY');so.thickness=.0012;torus(O+A(0,0,h-.006*s),R_*1.05,.0019*s,mat('E8D2A0',.9,.1,.3,80))
    n=14;W_=.78;lab=[];v=[];
    for z in(h*.18,h*.62):
        for i in range(n+1):a=-math.pi/2-W_+2*W_*i/n;v.append(O+A(R_*1.012*math.cos(a),R_*1.012*math.sin(a),z))
    lb=obj(v,[(i,i+1,n+2+i,n+1+i) for i in range(n)],mat('F8EED6',.85,.04,.1,60),smooth=1);d=lambda x,z,q,c_,sx=1.:lathe(O+A(x,-R_*1.03+.0,z),[(.001,.0006),(q,0)],mat(c_,.6),22,Rx(90)@np.diag([sx,1.,1.]),cap=0);z0=h*.385;d(0,z0,.0085*s,'D8263A');d(0,z0-.0035*s,.0065*s,'D8263A',.8);[d(q*.0045*s,z0+.0085*s,.0038*s,'5E9A42',1.3) for q in(-1,0,1)];[d(x*s,z0+z*s,.0008*s,'F8E08A') for x,z in((-.003,.002),(.003,.001),(0,-.003),(-.002,-.006),(.0025,-.005))]
    return [[g],[cv],[lb]]
def toast(p,rot=0.,bite=1):   # lying on a plate, buttered, with jam
    M=Rz(rot);O=A(*p);out=[(-.050,-.050),(-.052,.020),(-.060,.034),(-.054,.052),(-.030,.060),(0,.062),(.030,.060),(.054,.052),(.060,.034),(.052,.020),(.050,-.050),(.0,-.053)];Q=np.array(spl([A(x,y,0) for x,y in out]+[A(*out[0],0)]))[:-1]
    if bite:Q=np.array([q if np.linalg.norm(q-A(.058,-.050,0))>.034 else A(.058,-.050,0)+(q-A(.058,-.050,0))/max(1e-6,np.linalg.norm(q-A(.058,-.050,0)))*.034*(1+.10*math.sin(q[0]*400)) for q in Q])
    def sl(sc,z0,z1,m,bv=.003):n=len(Q);v=[O+M@A(q[0]*sc,q[1]*sc,z) for z in(z0,z1) for q in Q];return obj(v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,bevel=bv)
    a=sl(1.,0,.0125,mat('A4622A',.85,.3,.5,60),.004);sl(.91,.0118,.0140,mat('E8B868',.9,.30,.7,90),.002);rr_=np.random.default_rng(3);K=[];
    for i in range(26):t_=2*math.pi*i/26;q=.033*(1+.20*math.sin(t_*3+1)+.10*math.sin(t_*5));K.append(A(q*1.05*math.cos(t_)-.008,q*math.sin(t_)+.008,0))
    n=26;v=[O+M@A(q[0]*sc,q[1]*sc,z) for sc,z in((1.,.0138),(.93,.0172),(.6,.0186)) for q in K]+[O+M@A(-.008,.008,.0188)];F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in(0,1) for i in range(n)]+[(2*n+i,2*n+(i+1)%n,3*n) for i in range(n)];j_=obj(v,F,mat('B0162E',.10,.25,.6,55,coat=1.),smooth=1,sub=1);return [[a],[j_]]
def dish(p,R_=.115):O=A(*p);g=lathe(O,[(.001,.006),(R_*.58,.006),(R_*.66,.010),(R_,.020),(R_*1.005,.0175),(R_*.66,.003),(R_*.5,0),(.001,0)],mat('FAF6EC',.14,.015,.01,20,coat=.9),72,cap=0);[lathe(O,[(R_*a,.0115+.0085*(a-.66)/.34+.0009),(R_*b_,.0115+.0085*(b_-.66)/.34+.0009)],mat('3E6EA8',.25,coat=.8),72,cap=0) for a,b_ in((.88,.95),(.74,.76))];return [[g]]
def cuppa(p,c='E9DCC0',rot=-40):
    O=A(*p);R_,h=.041,.088;sp=mat(c,.28,.10,.06,70,coat=.6);a=lathe(O,[(R_*.72,0),(R_*.90,.006),(R_,.022),(R_*1.0,h),(R_*.93,h+.001),(R_*.91,h-.004),(R_*.90,.02),(.001,.016)],sp,48,cap=1);b_=lathe(O,[(R_*1.004,h*.70),(R_*1.006,h*.90)],mat('5E8CA8',.28,coat=.6),48,cap=0);lathe(O+A(0,0,h*.80),[(.001,0),(R_*.92,0)],mat('A8642E',.04,.04,0,coat=1.),40,cap=0);M=Rz(rot);hd=tube([O+M@A(R_*.97,0,h*.82),O+M@A(R_*1.55,0,h*.84),O+M@A(R_*1.72,0,h*.50),O+M@A(R_*1.40,0,h*.20),O+M@A(R_*.93,0,h*.24)],.0062,sp);return [[a],[hd]]
def knife(p,rot=0.):M=Rz(rot);O=A(*p);P=[(-.085,-.007),(-.085,.007),(.0,.009),(.055,.009),(.078,.004),(.082,-.004),(.06,-.008),(0,-.008)];n=len(P);v=[O+M@A(x,y,z) for z in(.0,.0022) for x,y in P];a=obj(v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat('D8DCE4',.16,.03,.02,30,met=1.),bevel=.0008);h_=box(O+M@A(-.055,0,.005),(.045,.0085,.0055),mat('EBDCBE',.35,.1,.05,20,coat=.5),.0045,M,4);lathe(O+M@A(.045,.002,.0028),[(.016,0),(.012,.0025),(.001,.003)],mat('B0162E',.1,.2,.5,50,coat=1.),18,np.eye(3),cap=0);return [[a],[h_]]
def mat_cloth(x0,x1,y0,y1,z):
    n,k=60,40;v=[];rr_=np.random.default_rng(2)
    for j in range(k+1):
        for i in range(n+1):a,b_=i/n,j/k;e=min(a,1-a,b_,1-b_);v.append((x0+(x1-x0)*a,y0+(y1-y0)*b_,z+.0016+.0016*math.sin(a*9+b_*4)*math.sin(b_*7)*(e>.02)))
    o=obj(v,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(k) for i in range(n)],gingham('cloth','FBF3E0','7FA0C4',22),smooth=1);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.0025;return o
def crumbs(x,y,z,n,s=.05,sd=0):
    q=np.random.default_rng(sd);b=Batch(sd)
    for i in range(n):a=q.uniform(.0012,.0034);b.box((x+q.normal()*s,y+q.normal()*s*.7,z+a),(a,a*q.uniform(.6,1.2),a*.8),('C98A42','A4622A','E0B060')[i%3],Rz(q.uniform(0,90)))
    b.done(mat('FFFFFF',.9,.1,.1,60,attr=1),bevel=.0006,seg=1)
def breakfast(op=0.,jar_=1):   # all of it, on the table.  gives back the groups that get an outline
    Z=TZ;G=[];mat_cloth(.17,.66,-.34,-.02,Z);G+=dish((.40,-.18,Z+.003));G+=toast((.385,-.175,Z+.012),22) if not os.environ.get("NOTOAST") else [];G+=toast((.425,-.16,Z+.025),-38,0) if 0 else [];G+=jam((.16,.05,Z),'A8142E',1.15);G+=cuppa((.68,.02,Z));G+=knife((.53,-.22,Z+.004),68);crumbs(.47,-.22,Z+.004,26,.035,1);crumbs(.10,-.16,Z,14,.07,2);B=handbag((-.32,-.06,Z),9,op);return B,G
