"""Hero v4: one baby hair on a bare head, layered outfits with drawn folds, half-lit head with bounce light, action poses."""
import os
import os;os.environ.setdefault("TOON_SUN","(-.80,-.40,.45)")
import hero_v3 as hero3
from hero_v3 import *
tau=math.tau;sn,cs=math.sin,math.cos
SK=('E9E5F4','9388A8');INKH=('2A2636','15121E')
def under(m,c1='8F86BC',t1=-.74,f1=.60):   # soft shade under the chin (no yellow bounce light: it read as a painted stripe)
    t=m.node_tree;n=t.nodes;e=[k for k in n if k.type=='EMISSION'][0];g=n.new('ShaderNodeNewGeometry');x=n.new('ShaderNodeSeparateXYZ');t.links.new(g.outputs['Normal'],x.inputs[0]);cur=e.inputs[0].links[0].from_socket;im=[k for k in n if k.type=='TEX_IMAGE']
    for c,th,f in((c1,t1,f1),):
        l=n.new('ShaderNodeMath');l.operation='LESS_THAN';l.inputs[1].default_value=th;t.links.new(x.outputs[2],l.inputs[0]);k=n.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=f;t.links.new(l.outputs[0],k.inputs[0])
        if im:   # never tint the drawn eyes and mouth
            v=n.new('ShaderNodeMath');v.operation='SUBTRACT';v.inputs[0].default_value=1;t.links.new(im[0].outputs['Alpha'],v.inputs[1]);w=n.new('ShaderNodeMath');w.operation='MULTIPLY';t.links.new(k.outputs[0],w.inputs[0]);t.links.new(v.outputs[0],w.inputs[1]);k=w
        q=n.new('ShaderNodeMix');q.data_type='RGBA';t.links.new(k.outputs[0],q.inputs[0]);t.links.new(cur,q.inputs[6]);q.inputs[7].default_value=lin(c);cur=q.outputs[2]
    t.links.new(cur,e.inputs[0]);return m
def roundlight(m):   # light the head as a perfect ball, so the shadow edge is one clean curve
    t=m.node_tree;n=t.nodes;c=n.new('ShaderNodeTexCoord');a=n.new('ShaderNodeVectorMath');a.operation='SUBTRACT';a.inputs[1].default_value=O;t.links.new(c.outputs['Object'],a.inputs[0]);v=n.new('ShaderNodeVectorTransform');v.vector_type='NORMAL';v.convert_from='OBJECT';v.convert_to='WORLD';t.links.new(a.outputs[0],v.inputs[0]);z=n.new('ShaderNodeVectorMath');z.operation='NORMALIZE';t.links.new(v.outputs[0],z.inputs[0])
    for q in [l.to_socket for l in t.links if l.from_node.type=='NEW_GEOMETRY' and l.from_socket.name=='Normal']:t.links.new(z.outputs[0],q)
BABY=['flick','twins','trio','bolt','loop','droop','wave','spring']
#            coat              trim              trousers          shoe              sole              accent
FITS=dict(
 wander=(('E6E2EC','9890B0'),('4A4658','2A2638'),('3A3648','211D2E'),('5A5468','332E42'),('1F1B29','14111C'),('D8344A','7E1F48')),
 street=(('3B3749','211D2F'),('F2EFF6','A69FC0'),('4C4860','2C283E'),('F2EFF6','A69FC0'),('19A7A0','11607A'),('19A7A0','11607A')),
 fighter=(('F2EFF6','A69FC0'),('2B2738','171421'),('F2EFF6','A69FC0'),('2B2738','171421'),('E9E5F0','9F98B8'),('F07A2E','9A3A44')),
 patch=(('A7A2B8','66607F'),('8B859F','544E6C'),('3F3B50','241F33'),('E6E2EC','9890B0'),('2B2738','171421'),('3FAF6C','22665F')),
 coat=(('2F2B3D','191522'),('F2EFF6','A69FC0'),('55506A','322D45'),('24202F','14111C'),('6A647E','3E3954'),('A33BD0','56208C')),
 raider=(('6C6780','3D3853'),('2B2738','171421'),('3A3648','211D2E'),('4A4658','2A2638'),('1F1B29','14111C'),('2F8BE6','214A9C')))
FITS['shadow']=(('2F2B3D','191522'),('E6E2EC','9890B0'),('3A3648','211D2E'),('24202F','14111C'),('4A4658','2A2638'),('D8344A','7E1F48'))   # the fighter's cut in black
class Hero4(Hero3):
    def fit_shadow(s):s.fit_fighter()
    def __init__(s,name,hair='flick',fit='wander'):
        c,tr,p,sh,so,ac=FITS[fit];ac=tuple(os.environ['AC'].split(',')) if os.environ.get('AC') else ac;so=ac if fit=='street' else so;hero3.LOOK3=dict(skin=SK,coat=c,trim=tr,pant=p,shoe=sh,sole=so,scarf=ac,hair=INKH,head='hood')
        super().__init__(name,hair);s.fit=fit;roundlight(s.FM);under(s.FM);M=s.M;by=s.by={}
        for q in s.parts:by.setdefault(q[1],[]).append(q)
        s.ac=M['scarf'];s.fold=lambda c:mat(name+'fd'+c[1],c[1],c[1],None);s.fc=s.fold(c);s.fp=s.fold(p);s.fr=[];s.strand(hair);getattr(s,'fit_'+fit)()
        [p[0].modifiers['line'].__setattr__('thickness',LN*1.35) for p in s.parts if 'line' in p[0].modifiers and p[1]!='head' and p[1][:4]!='hand' and p[0].name in s.fr]
    def dress(s,o):pass
    # ---- drawing on the body: every body part is a stack of rings, so cloth can follow it exactly
    def surf(s,b,y,a,off=0,i=0):
        o=s.by[b][i][0];v=o.data.vertices;U=28;n=len(v)//U;R_=getattr(s,'rc',{});s.rc=R_;k=(b,i,o.name)
        if k not in R_:R_[k]=[[V(v[r*U+j].co) for j in range(U)] for r in range(n)]
        g=R_[k];r=0
        while r<n-2 and g[r+1][0].y<y:r+=1
        t=max(0,min(1,(y-g[r][0].y)/((g[r+1][0].y-g[r][0].y) or 1)));f=(a/tau*U)%U;j=int(f);w=f-j;q=lambda r:g[r][j].lerp(g[r][(j+1)%U],w)
        p=q(r).lerp(q(r+1),t);d=V((p.x,0,p.z));d=d.normalized() if d.length>1e-6 else V((0,0,1));return V((p.x,y,p.z))+d*off
    def sheet(s,b,fn,nu,nv,m,line=1.0,th=.007,sh=True):
        g=[[V(fn(i/nu,j/nv)) for i in range(nu+1)] for j in range(nv+1)];c=g[nv//2][nu//2];n=(g[nv//2][min(nu,nu//2+1)]-c).cross(g[min(nv,nv//2+1)][nu//2]-c)
        if n.dot(V((c.x,0,c.z)))<0:g=[r[::-1] for r in g]
        o=s.cloth(b,lambda u,v:g[round(v*nv)][round(u*nu)],nu,nv,m,line=LN*line) if line else s.add(b,([tuple(p) for r in g for p in r],[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]),m,line=0,sh=False);line and s.fr.append(o.name);return o
    def folds(s,b,L,m,off=.0035):   # soft-edged dark leaf shapes: (y, angle deg, length, width, slant)
        for y,a,l,w,sl in L:s.sheet(b,lambda u,v:s.surf(b,y+l*(u-.5)+0*v,rad(a+sl*(u-.5)+w*(v-.5)*sn(math.pi*min(1,u*.96+.02))**.8*(1-.35*u)),off),12,3,m,0)
    def band(s,b,y0,y1,m,off=.006,a0=0,a1=360,line=.9,zig=0,n=9,flare=0):
        e=lambda u:zig*(abs(((u*n)%1)-.5)*2-.5)*(1+.5*sn(u*n*2.3)) if zig else 0
        return s.sheet(b,lambda u,v:s.surf(b,(y0+e(u) if v==0 else y0+(y1-y0)*v),rad(a0+(a1-a0)*u),off+flare*(1-v)),56 if a1-a0>200 else 20,3,m,line)
    def mats(s,b,m,i=0):s.by[b][i][0].data.materials[0]=m
    def drop(s,b,*i):
        for j in i:
            if j<len(s.by[b]):p=s.by[b][j];bpy.data.objects.remove(p[0]);p[3] and bpy.data.objects.remove(p[3]);s.parts.remove(p)
        s.by[b]=[p for j,p in enumerate(s.by[b]) if j not in i]
    def thin(s,b,k,i=0):
        for v in s.by[b][i][0].data.vertices:v.co.x*=k;v.co.z*=k
        getattr(s,'rc',{}).clear()
    def bare(s,b,k=.78):
        s.mats(b,s.M['skin']);s.thin(b,k)
        for p in [p for p in s.parts if p[1]==b and p[0].data.materials[0] in(s.fc,s.fp)]:bpy.data.objects.remove(p[0]);p[3] and bpy.data.objects.remove(p[3]);s.parts.remove(p)
    def hem(s,q,y=.17,m=None,zig=.030):   # trousers torn off above the ankle, leg showing below
        rows=[[s.surf('shin'+q,y_,a/28*tau) for a in range(29)] for y_ in(-.03,.02,.07,.12,y)];m=m or s.M['pant'];s.bare('shin'+q,.70)
        e=lambda u:zig*(abs(((u*7)%1)-.5)*2-.5)*(1+.6*sn(u*23))
        def fn(u,v):
            i=v*4;k=min(3,int(i));f=u*28;j=min(27,int(f));w=f-j;p=rows[k][j].lerp(rows[k][j+1],w).lerp(rows[k+1][j].lerp(rows[k+1][j+1],w),i-k);d=V((p.x,0,p.z)).normalized();return p+d*(.004+.010*v)+V((0,e(u) if v==1 else 0,0))
        s.sheet('shin'+q,fn,56,4,m,1.0);s.drop('shin'+q,*range(1,len(s.by['shin'+q])))
    def wraps(s,b,y0,y1,n,m,line=.7):
        for i in range(n):
            y=y0+(y1-y0)*(i+.5)/n;h_=(y1-y0)/n*.62;t=.012*(1 if i%2 else -1);s.sheet(b,lambda u,v:s.surf(b,y+h_*(v-.5)*2*.62+t*sn(u*tau),u*tau,.006+.004*sn(v*math.pi)),30,2,m,line)
    def scarfring(s,m,r0=.082,r1=.038,y=.016):
        v,f=[],[]
        for i in range(48):
            for j in range(12):a=tau*i/48;b_=tau*j/12;q=r0+r1*cs(b_);v.append((q*cs(a)*1.05,y+.043*sn(b_)+.009*sn(3*a),q*sn(a)));f.append((i*12+j,i*12+(j+1)%12,((i+1)%48)*12+(j+1)%12,((i+1)%48)*12+j))
        s.add('neck',(v,f),m,line=LN*1.3)
    def base(s,ch=1):
        if ch:s.folds('chest',[(.20,52,.10,26,-20),(.215,128,.10,26,20),(.02,40,.10,22,28),(-.02,140,.09,24,-28),(.05,72,.07,12,20),(.10,215,.12,18,10),(.08,320,.12,18,-10)],s.fc)
        for q,x in(('.L',1),('.R',-1)):
            s.folds('arm'+q,[(.03,90,.09,60,40),(.20,70,.07,70,-30),(.21,250,.06,60,30)],s.fc);s.folds('fore'+q,[(.03,90,.07,66,30),(.10,250,.07,50,30)],s.fc)
            s.folds('thigh'+q,[(.06,100-x*30,.13,34,x*36),(.27,90,.05,80,26),(.25,250,.06,60,20)],s.fp);s.folds('shin'+q,[(.03,80,.06,70,-26),(.18,95,.06,70,30)],s.fp)
    # ---- the single baby hair, eight ways
    def strand(s,k):
        import hair5
        if k in hair5.STYLES:return hair5.style(s,k)
        top=O+V((0,R*.985,-.01));H=s.M['hair']
        def tube(P,r0,r1,sm=8,prof=None,m=None,ln=.7):
            Q=[]
            if sm:
                for i in range(len(P)-1):
                    g=[V(P[max(0,min(len(P)-1,i+d))]) for d in(-1,0,1,2)]
                    for j in range(sm):t=j/sm;a,b,c,d=g;Q.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
                Q.append(V(P[-1]))
            else:
                for a,b in zip(P,P[1:]):Q+=[V(a).lerp(V(b),j/3) for j in range(3)]
                Q.append(V(P[-1]))
            v=[];n=len(Q);pr=None
            for i,p in enumerate(Q):
                d=(Q[min(n-1,i+1)]-Q[max(0,i-1)]).normalized();x=d.cross(V((0,0,1)) if pr is None else pr);x=x.normalized() if x.length>1e-4 else V((1,0,0));z=x.cross(d);pr=z;t=i/(n-1);r=r0+(r1-r0)*t if t<.999 else .0008;r=max(.0008,prof(t)) if prof else r*(1.25-.25*min(1,t*8))
                for j in range(12):a=tau*j/12;v.append(tuple(top+p+x*r*cs(a)+z*r*sn(a)))
            f=[(i*12+j,i*12+(j+1)%12,(i+1)*12+(j+1)%12,(i+1)*12+j) for i in range(n-1) for j in range(12)]
            me=(V(v[1])-V(v[0])).cross(V(v[12])-V(v[0]))   # keep faces looking outwards
            if me.dot(V(v[0])-(top+Q[0]))<0:f=[q[::-1] for q in f]
            s.add('head',(v,f),m or H,line=LN*ln)
        red=mat(s.name+'th','E23A4C','8A1E48',None) if k=='thread' else None
        if k=='ember':   # a wick: the tip burns, brighter with his mood
            tube([(0,-.03,0),(.012,.050,0),(-.004,.100,0),(-.034,.135,0),(-.030,.170,0)],.0125,.0065)
            bz=float(os.environ.get('BURN','1'));fl=lambda q,o,m,l,x=0:s.add('head',([(top.x-.030+x+bz*q*a_*(.5+.5/bz**.5 if bz>1 else 1),top.y+.160+bz*(q*b_+o),top.z+q*c_) for a_,b_,c_ in F0[0]],F0[1]),m,line=l,sh=False)
            F0=([(sn(p)*cs(a)*.30*(1-.35*max(0,cs(p)))+.10*max(0,cs(p))**2,(cs(p)+1)*.62*(1 if p>.02 else 1.12),sn(p)*sn(a)*.30) for p in[math.pi*i/14 for i in range(15)] for a in[tau*j/20 for j in range(20)]],[(i*20+j,i*20+(j+1)%20,(i+1)*20+(j+1)%20,(i+1)*20+j) for i in range(14) for j in range(20)])
            fl(.085,-.012,flat(s.name+'e1','F4662E'),LN*.8);F0=([(x,y,z+.42) for x,y,z in F0[0]],F0[1]);fl(.050,-.004,flat(s.name+'e2','FFC94A'),0,.001);F0=([(x,y,z+.70) for x,y,z in F0[0]],F0[1]);fl(.026,.003,flat(s.name+'e3','FFF6D2'),0,.001)
        if k=='thread':   # one hair tied with a scrap of red thread
            tube([(0,-.03,0),(.004,.050,0),(-.004,.100,0),(-.040,.160,0),(-.095,.175,0),(-.120,.145,0)],.0120,.0045)
            for y in(.052,.064,.076):tube([(.0165*cs(a),y+.004*sn(a),.0165*sn(a)) for a in[tau*i/14 for i in range(15)]],.0058,.0058,2,lambda q:.0058,red,.45)
            tube([(.010,.066,.014),(.045,.085,.020),(.075,.062,.022),(.100,.070,.020)],.0058,.0040,8,None,red,.45);tube([(.010,.062,.014),(.038,.050,.020),(.055,.020,.024),(.080,.010,.024)],.0058,.0040,8,None,red,.45)
        if k=='drop':   # a thin hair bent over by one heavy ink drop
            tube([(0,-.03,0),(.004,.060,0),(-.020,.120,0),(-.072,.136,0),(-.106,.104,0)],.0115,.0050)
            s.add('head',([(top.x-.108+.027*sn(p)*cs(a)*(1-.45*max(0,cs(p))),top.y+.062+.027*cs(p)*(1.75 if cs(p)>0 else 1),top.z+.027*sn(p)*sn(a)*(1-.45*max(0,cs(p)))) for p in[math.pi*i/14 for i in range(15)] for a in[tau*j/20 for j in range(20)]],[(i*20+j,i*20+(j+1)%20,(i+1)*20+(j+1)%20,(i+1)*20+j) for i in range(14) for j in range(20)]),H,line=LN*.7)
        if k=='snap':tube([(0,-.03,0),(.010,.062,0),(-.004,.128,0)],.0125,.0085);tube([(-.004,.126,0),(.052,.118,0),(.084,.074,0),(.088,.030,0)],.0090,.0035)
        if k=='pulse':tube([(0,-.03,0),(0,.050,0),(.030,.050,0),(.048,.090,0),(.070,-.004+.030,0),(.100,.150,0),(.128,.050,0),(.180,.050,0)],.0100,.0045,0,lambda q:.0105-.0045*q)
        if k=='brush':   # a paintbrush: thin hair, full tip dipped in red
            Q_=[(0,-.03,0),(.010,.040,0),(.006,.085,0),(-.012,.120,0)];tube(Q_,.0095,.0075,8,lambda q:.0095-.002*q)
            B_=[(-.010,.112,0),(-.026,.148,0),(-.056,.186,0),(-.104,.214,0)];w=lambda q:.0008+.0235*sn(math.pi*min(1,.12+.88*q))**.85;tube(B_,0,0,10,w);tube([(-.034,.160,0),(-.056,.186,0),(-.080,.202,0),(-.106,.2155,0)],0,0,10,lambda q:.0012+1.06*w(.44+.56*q),mat(s.name+'dp','E23A4C','8A1E48',None))
        if k=='moon':tube([(.010,-.03,0),(.050,.030,0),(.062,.085,0),(.036,.136,0),(-.016,.156,0),(-.062,.142,0)],0,0,10,lambda q:.0008+.0215*sn(math.pi*(.10+.90*q))**.9)
        if k=='esse':tube([(0,-.03,0),(-.004,.022,0),(.030,.040,0),(.052,.066,0),(.034,.094,0),(-.012,.108,0),(-.040,.134,0),(-.024,.168,0),(.020,.178,0),(.050,.166,0)],.0125,.0055,10)
        if k=='flick':tube([(0,-.03,0),(.004,.045,0),(-.022,.095,.004),(-.075,.118,.010),(-.125,.098,.012),(-.150,.118,.010)],.0125,.004)
        if k=='twins':tube([(.004,-.03,0),(.016,.05,0),(.055,.105,.0),(.115,.118,0),(.150,.090,.0)],.0115,.0045);tube([(-.004,-.03,0),(-.014,.04,0),(-.046,.082,.0),(-.092,.090,0),(-.118,.066,.0)],.0105,.0045)
        if k=='trio':
            for x,h_ in((-.085,.085),(.0,.135),(.085,.085)):tube([(x*.12,-.03,0),(x*.35,h_*.5,0),(x*.95,h_,.01),(x*1.35+.012*(x==0),h_*1.02+.02*(x==0),.02)],.0110,.0040)
        if k=='bolt':tube([(0,-.03,0),(.020,.055,0),(-.048,.066,0),(-.012,.130,0),(-.078,.140,0),(-.052,.205,0)],.0135,.004,0)
        if k=='loop':tube([(0,-.03,0),(.012,.045,0),(.052,.098,.010),(.040,.150,.014),(-.008,.150,.006),(-.018,.098,-.012),(.040,.070,-.020),(.110,.092,-.010),(.150,.135,0)],.0120,.004)
        if k=='droop':tube([(0,-.03,0),(-.006,.055,.02),(-.018,.080,.085),(-.036,.040,.165),(-.052,-.040,.214),(-.050,-.095,.238),(-.026,-.125,.250)],.0125,.0040)
        if k=='wave':s.fat(tuple(top+V((.02,-.01,0))),(.25,1,.0),.042,.185,(-.150,-.020,.02),.55)
        if k=='spring':tube([(0,-.03,0)]+[(.030*sn(i*tau/6)*(1-.03*i),.012+.0098*i,.030*cs(i*tau/6)*(1-.03*i)) for i in range(20)]+[(.004,.215,0)],.0095,.0045,5)
    # ---- outfits
    def fit_wander(s):
        M=s.M;ac=s.ac;s.base();s.scarfring(ac,.088,.044);dk=M['trim'];s.ribbons=2
        # half cape over one shoulder
        def cp(u,v):a=rad(268-152*u);y=.292-.44*v-.05*sn(u*math.pi)*v-(.030*(abs(((u*6)%1)-.5)*2-.4)*(v==1));q=.070+.150*min(1,v*2.4)**.7+.045*v+.010*sn(u*25)*v;return V((q*cs(a)*1.18-.022,y,q*sn(a)*.94))
        s.sheet('chest',cp,60,12,ac,1.2)
        s.sheet('chest',lambda u,v:s.surf('chest',.27-.33*u+.018*(v-.5)*2,rad(60+66*u),.010),16,2,dk,1)          # strap
        s.band('hips',.020,.062,dk,.014,line=1.1);s.sheet('hips',lambda u,v:s.surf('hips',.012+.058*v,rad(80+20*u),.022),4,3,flat(s.name+'bk','E9D8A6'),1)
        for a in(28,142):s.sheet('hips',lambda u,v:s.surf('hips',-.060+.080*v,rad(a-13+26*u),.030+.012*sn(v*math.pi)),6,5,dk,1.1);s.sheet('hips',lambda u,v:s.surf('hips',-.012+.036*v,rad(a-14+28*u),.046),6,2,M['pant'],1)
        for q in('.L','.R'):s.hem(q,.150);s.wraps('fore'+q,.055,.175,5,M['shoe'])
    def fit_street(s):
        M=s.M;ac=s.ac;s.base();w=M['trim'];tee=s.fold(FITS['street'][1])
        s.sheet('chest',lambda u,v:s.surf('chest',-.108+.405*v,rad(66+48*u-0*v),.004),10,14,w,0)
        for y,l in((.10,.10),(-.02,.09)):s.sheet('chest',lambda u,v:s.surf('chest',y+l*(u-.5),rad(82+22*u+10*(v-.5)*sn(math.pi*u)),.006),8,2,tee,0)
        s.sheet('chest',lambda u,v:s.surf('chest',.085+.052*(1-abs(2*u-1))*(v-.5)*2,rad(79+22*u),.0075),10,2,ac,0)     # mark on the tee
        for e,a in((66,56),(114,124)):s.sheet('chest',lambda u,v:s.surf('chest',-.118+.425*v,rad(e+(a-e)*u),.016),4,14,M['coat'],1.1)
        v,f=sph(1,32,16,(0,.268,-.105),(.150,.070,.088));s.fr.append(s.add('chest',(v,f),M['coat'],line=LN*1.3).name)
        v,f=[],[]
        for i in range(48):
            for j in range(12):a=tau*i/48;b_=tau*j/12;q=.096+.030*cs(b_);v.append((q*cs(a)*1.06,.004+.036*sn(b_)-.050*max(0,sn(a))**2,q*sn(a)));f.append((i*12+j,i*12+(j+1)%12,((i+1)%48)*12+(j+1)%12,((i+1)%48)*12+j))
        s.add('neck',(v,f),M['coat'],line=LN*1.3)
        for a in(72,108):s.sheet('chest',lambda u,v:s.surf('chest',.135+.125*v,rad(a+3.2*(u-.5)),.022),2,6,w,.5);
        for q,x in(('.L',1),('.R',-1)):
            for y in(.075,.112):s.band('arm'+q,y,y+.022,ac,.006,line=.6)
            c=0 if x>0 else 180
            s.sheet('thigh'+q,lambda u,v:s.surf('thigh'+q,-.02+.33*v,rad(c-13+26*u),.005),3,10,ac,0);s.sheet('shin'+q,lambda u,v:s.surf('shin'+q,.0+.24*v,rad(c-13+26*u),.005),3,8,ac,0)
            s.band('shin'+q,.205,.250,M['coat'],.008,line=.9)
    def fit_fighter(s):
        M=s.M;ac=s.ac;s.base();s.drop('chest',1);dk=M['trim']
        s.sheet('chest',lambda u,v:s.surf('chest',.300-.165*(1-abs(2*u-1))*v,rad(62+56*u),.004),14,4,M['skin'],0)
        for x in(-1,1):s.sheet('chest',lambda u,v:s.surf('chest',.305-.330*u+.024*(v-.5)*2,rad(90-x*(34-62*u)),.012+.007*(x>0)),18,2,ac,1.1)
        def sk(u,v):a=rad(90+360*u);q=1+.30*v+.03*sn(u*tau*8)*v;p=s.surf('hips',.075,a);return V((p.x*q*1.05,.075-.185*v-(.014*(abs(((u*11)%1)-.5)*2-.5)*(v==1)),p.z*q*1.08))
        s.sheet('hips',sk,64,6,M['coat'],1.1);s.band('hips',.055,.105,dk,.016,line=1.2)
        s.fr.append(s.add('hips',sph(1,16,10,(0,.078,.142),(.032,.026,.020)),dk,line=LN).name)
        for a,l in((-.05,.27),(.06,.22)):s.sheet('hips',lambda u,v:V((a*v*1.3+.017*(2*u-1)*(1+.4*v),.075-l*v,.146+.030*v+.010*sn(v*7))),2,8,dk,1.1)
        for q in('.L','.R'):
            s.drop('fore'+q,1);s.bare('fore'+q,.74);s.band('arm'+q,.165,.262,M['coat'],.010,line=1.2,zig=0,flare=0);s.wraps('fore'+q,.040,.185,6,ac);s.hem(q,.165,zig=.02)
    def fit_patch(s):
        M=s.M;ac=s.ac;s.base();lt=mat(s.name+'lt','E6E2EC','9890B0',None);vi=mat(s.name+'vi','8E6BD6','4E3A90',None);st=flat(s.name+'st','F6F2FA')
        for y in(-.03,.10,.225):s.band('chest',y,y+.045,lt,.004,line=0)
        for q in('.L','.R'):
            for y in(.0,.10,.20):s.band('arm'+q,y,y+.036,lt,.004,line=0)
            s.band('fore'+q,.06,.092,lt,.004,line=0)
        def pa(b,y,a,h_,w,m,r=0):
            s.sheet(b,lambda u,v:s.surf(b,y+h_*(v-.5)+r*(u-.5),rad(a+w*(u-.5)),.009),6,4,m,.9)
            for i in range(5):
                k=(i+.5)/5
                for vv in(0,1):s.sheet(b,lambda u,v:s.surf(b,y+h_*(vv-.5)+r*(k-.5)+.013*(v-.5)*2,rad(a+w*(k-.5)+1.6*(u-.5)),.0175),1,2,st,0)
        pa('chest',.055,62,.085,30,ac,.02);pa('chest',.165,122,.065,26,vi,-.02);pa('thigh.L',.17,80,.085,72,ac,.02);pa('thigh.R',.24,100,.07,66,vi,-.02);pa('arm.L',.17,60,.06,60,vi)
        for y,r0 in((-.012,.090),(.022,.080)):s.scarfring(M['trim'],r0,.024,y)
        v=[];s.band('chest',-.125,-.070,M['trim'],.012,line=1.1);[s.sheet('chest',lambda u,v:s.surf('chest',-.122+.048*v,rad(i*18+2*(u-.5)),.021),1,2,s.fc,0) for i in range(20)]
        for q in('.L','.R'):s.hem(q,.185)
    def fit_coat(s):
        M=s.M;ac=s.ac;w=M['trim'];s.base();gd=flat(s.name+'gd','E9D8A6')
        s.sheet('chest',lambda u,v:s.surf('chest',.302-.215*(1-abs(2*u-1))*v,rad(66+48*u),.004),12,5,w,0);s.sheet('chest',lambda u,v:s.surf('chest',.29-.17*v,rad(90+(4+5*v)*(2*u-1)),.009),2,4,ac,.8)
        for x in(-1,1):   # wide lapels
            s.sheet('chest',lambda u,v:s.surf('chest',.302-.225*v,rad(90-x*((24-22*v)+(26*sn(math.pi*min(1,.25+v*.75))**.8)*u)),.012+.006*u),5,10,ac,1.1)
            for y in(.06,.0,-.06):s.add('chest',sph(.0125,12,8,tuple(s.surf('chest',y,rad(90-x*22),.012)),(1,1,.6)),gd,line=LN*.6,sh=False)
            c=V((x*.178*s.G/1.0*.90,.262,0));s.fr.append(s.add('chest',sph(1,18,10,tuple(c),(.074,.024,.070)),w,line=LN).name)
        for x in(-1,1):   # tails: outside dark, lining bright
            def tl(u,v,k=0):a=rad(80-172*u);q=1.12+.72*v+.05*sn(u*11)*v;p=s.surf('hips',.06,rad(90));return V((x*(.150*s.G*q*cs(a)+.006),.085-.60*v-.020*sn(u*9+x)*v,.126*s.G*q*sn(a)*1.18-.05*v*v-k*0))
            s.sheet('hips',tl,20,14,M['coat'],1.2)
            s.sheet('hips',lambda u,v:V(tl(.0+.14*u,v))+V((x*.002,0,.008)),3,14,ac,0)
        s.sheet('neck',lambda u,v:(lambda a,q:V((q*cs(a)*1.10,-.060+.165*v,q*sn(a)*1.05)))(rad(50-280*u),.100+.058*v),50,8,M['coat'],1.2)
        s.band('chest',-.112,-.075,w,.012,line=1);
        for q in('.L','.R'):s.band('fore'+q,.120,.182,ac,.010,line=1.1)
    def fit_raider(s):
        M=s.M;ac=s.ac;dk=M['trim'];s.base();sk=M['skin']
        s.sheet('chest',lambda u,v:s.surf('chest',.302-(.20*(1-abs(2*u-1))+.018*sn(u*31))*v,rad(60+60*u),.004),24,4,sk,0)
        for a,b in((52,132),(128,48)):s.sheet('chest',lambda u,v:s.surf('chest',.27-.35*u+.017*(v-.5)*2,rad(a+(b-a)*u),.011+.006*(a>90)),16,2,dk,1.0)
        s.fr.append(s.add('chest',sph(.030,20,10,tuple(s.surf('chest',.095,rad(90),.014)),(1,1,.5)),ac,line=LN).name)
        for q,x in(('.L',1),('.R',-1)):
            s.drop('fore'+q,1);s.bare('fore'+q,.76);s.bare('arm'+q,.78)
        for i in range(3):   # layered shoulder guard
            v,f=sph(1,28,14,(.0,.018+.040*i,.0),(.104-.010*i,.050,.100-.010*i));s.fr.append(s.add('arm.L',(v,f),[ac,dk,ac][i],line=LN*1.2).name)
        s.wraps('fore.L',.02,.185,6,mat(s.name+'wp','EDE9F4','9F98B8',None));s.wraps('arm.R',.12,.235,4,mat(s.name+'wp2','EDE9F4','9F98B8',None))
        s.band('hips',.030,.075,dk,.014,line=1.1);s.sheet('hips',lambda u,v:s.surf('hips',.022+.062*v,rad(79+22*u),.022),4,3,ac,1)
        for q,x in(('.L',1),('.R',-1)):
            c=20 if x>0 else 160;s.sheet('thigh'+q,lambda u,v:s.surf('thigh'+q,.12+.10*v,rad(c-38+76*u),.016+.012*sn(v*math.pi)),8,5,M['pant'],1.0);s.sheet('thigh'+q,lambda u,v:s.surf('thigh'+q,.105+.034*v,rad(c-40+80*u),.032),8,2,M['coat'],.9);s.hem(q,.16)
            s.band('thigh'+q,.262,.300,dk,.010,line=.9)
        s.scarfring(ac,.074,.028,.0);s.ribbons=1
# ---- action poses. Body space: x = his left, y = behind him, z = up
def pose(k,yaw=28,px=0,py=0):
    f=rot(yaw);T=V((px,py,0));B=lambda x,y,z:f@V((x,y,z))+T;P={}
    def go(pel,hip,ch,hd,hl,hr,fl,fr,pl=(.4,.6,-.3),pr=(-.4,.6,-.3),g=('relax','relax'),dl=None,dr=None,nl=None,nr=None):
        P.update(pelvis=B(*pel),hipR=(yaw+hip[0],hip[1],hip[2]),chestR=(yaw+ch[0],ch[1],ch[2]),headR=(yaw+hd[0],hd[1],hd[2]));P.update({'hand.L':B(*hl),'hand.R':B(*hr),'pole.L':f@V(pl),'pole.R':f@V(pr)})
        for q,(x,y,z,a,b,c) in(('.L',fl),('.R',fr)):P['foot'+q]=(B(x,y,z),yaw+a,b,c)
        for q,v in(('handD.L',dl),('handD.R',dr),('handN.L',nl),('handN.R',nr)):
            if v:P[q]=(f@V(v)).normalized()
        P['g']=g;return P
    if k=='stance':return go((0,.02,.47),(0,8,0),(12,10,0),(-14,2,0),(.30,-.34,.76),(-.30,.10,1.18),(.40,-.16,.09,24,0,0),(-.38,.20,.09,-44,0,0),(.5,.3,-.5),(-.8,.3,.2),('open','open'),(.05,-.9,.35),(.1,-.5,.8))
    if k=='kneel':return go((0,.06,.33),(0,26,0),(6,50,4),(-6,16,0),(.24,-.24,.42),(-.22,-.42,.13),(.17,-.20,.09,12,0,0),(-.13,.34,.115,-6,52,-50),(.6,.2,.3),(-.7,.2,.2),('fist','open'),None,(-.15,-.8,-.25),None,(0,0,1))
    if k=='brace':return go((0,.03,.56),(0,0,0),(0,-6,0),(0,-16,0),(.24,-.04,1.33),(-.24,-.04,1.33),(.26,-.10,.09,24,0,0),(-.26,.14,.09,-26,0,0),(.9,-.2,-.1),(-.9,-.2,-.1),('open','open'),(.35,.5,.35),(-.35,.5,.35),(0,-.3,1),(0,-.3,1))
    if k=='sprint':return go((0,0,.67),(-8,14,0),(14,26,0),(-10,8,0),(.30,.26,.80),(-.10,-.44,1.02),(.09,-.36,.36,0,-14,0),(-.09,.44,.44,0,66,0),(.3,.7,-.2),(-.4,.2,-.8),('fist','fist'))
    if k=='leap':return go((0,0,1.02),(-16,10,0),(34,22,0),(-30,8,0),(.36,.06,1.26),(-.02,-.66,1.28),(.12,-.22,.68,0,10,0),(-.12,.38,.70,0,60,0),(.7,.6,-.1),(-.4,.2,-.6),('fist','fist'))
    if k=='fall':return go((0,0,.92),(0,-52,0),(0,-66,6),(0,-40,8),(.42,-.02,1.32),(-.40,.02,1.36),(.24,-.52,1.20,10,-30,0),(-.14,-.42,.86,-10,-20,0),(.7,.2,-.4),(-.7,.2,-.4),('open','open'))
    if k=='sit':return go((0,.05,.13),(0,-8,0),(0,8,0),(-4,16,0),(.19,-.30,.46),(-.25,.16,.09),(.15,-.34,.09,8,0,0),(-.13,-.56,.075,-10,-50,0),(.8,.0,.2),(-.6,.6,.3),('relax','open'),(.0,-.75,-.6),(-.3,.8,-.1),None,(0,0,1))
    if k=='palm':return go((0,-.02,.56),(-12,6,0),(-26,8,0),(-14,2,0),(.30,.12,.74),(-.10,-.52,1.00),(.22,.24,.09,40,0,0),(-.16,-.28,.09,0,0,0),(.4,.7,-.2),(-.6,.1,-.6),('fist','open'),None,(0,-.25,1),None,(0,1,.2))
    if k=='hand':return go((0,0,.68),(0,0,0),(4,4,0),(10,20,0),(.12,-.36,.96),(-.27,.0,.65),(.11,.0,.09,12,0,0),(-.11,.02,.09,-12,0,0),(.6,.3,-.5),(-.4,.6,-.3),('open','relax'),(-.25,-.55,.35),None,(.1,-.3,-.9))
    if k=='guard':return go((0,.02,.60),(-20,4,0),(-24,10,0),(16,4,0),(.12,-.32,1.04),(-.10,-.24,.98),(.16,-.22,.09,-6,0,0),(-.16,.24,.09,-40,0,0),(.6,-.1,-.7),(-.6,-.1,-.7),('fist','fist'),(-.1,-.2,1),(.1,-.2,1))
    if k=='stand':
        return dict(pelvis=V((px,py,.684)),g=('relax','relax'))
POSES=['stance','kneel','brace','sprint','leap','fall','sit','palm','hand','guard']
def setp(h,sc,k,yaw=28,wind=(1.0,.8,-.45),lw=1,px=0,py=0):
    if k=='stand':P=stand(h,yaw,yaw-4,px=px)
    else:P=pose(k,yaw,px,py);h.gest(*P.pop('g'))
    h.solve(P);[setattr(p[3],'hide_render',True) for p in h.parts if p[3]];[setattr(o,'hide_render',True) for o in C.objects if o.type=='MESH' and o.material_slots and o.material_slots[0].material==SHADOW]
    if sc:wind_=V(wind);scarf(h,sc,1.3,wind_)
    h.lines(lw);return P
def mk(name,hair,fit):
    h=Hero4(name,hair,fit);n=getattr(h,'ribbons',0);sc=[ribbon(name+'a',5,18,h.M['scarf']),ribbon(name+'b',5,16,h.M['scarf'])] if n else None
    if sc:
        for o in sc:o[0].modifiers['line'].thickness*=1.5
    return h,sc
def hide(h,sc):
    for p in h.parts:p[0].hide_render=True;p[3] and setattr(p[3],'hide_render',True)
    sc and [setattr(o[0],'hide_render',True) for o in sc]
if __name__=='__main__':
    S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';S.cycles.pixel_filter_type='BLACKMAN_HARRIS';S.cycles.filter_width=1.2
    mode=sys.argv[7];items=sys.argv[8].split(',');hk=sys.argv[9] if len(sys.argv)>9 else 'flick';fk=sys.argv[10] if len(sys.argv)>10 else 'wander';h=None
    for it in items:
        if mode in('hair','fit') or h is None:
            h and hide(h,sc);h,sc=mk('H'+it,it if mode=='hair' else hk,it if mode=='fit' else fk)
        S.render.resolution_x=S.render.resolution_y=H
        big=not it in BABY and (it if mode=='hair' else hk) in __import__('hair5').STYLES
        if mode in('hair','face'):
            setp(h,sc,'stand',float(os.environ.get('YAW','22')),lw=.72);h.set(it if mode=='face' else 'deadpan');c=h.headc;look(c+V((0,-3,.02)),c+V((0,0,float(os.environ.get('OFF','.130')) if big else .095 if mode=='hair' else .15 if hk=='ember' else .035)),36*3/(float(os.environ.get('ZOOM','1.30')) if big else 1.0 if mode=='hair' else 1.12 if hk=='ember' else .90))
        elif mode=='fit':
            for tag,y in(('a',26),('b',206)):
                setp(h,sc,'stand',y,lw=1 if tag=='a' else 1);h.set('calm');UP=float(os.environ.get('UP','0'));look(V((0,-6,.90+UP)),V((0,0,.90+UP)),36*6/(2.02+2*UP));S.render.resolution_x=int(H*.62);S.render.filepath=f'{out}/{it}_{tag}.png';bpy.ops.render.render(write_still=True)
            continue
        else:
            setp(h,sc,it,{'fall':70,'sprint':62,'leap':52,'kneel':40,'sit':44,'palm':50}.get(it,28));h.set({'stance':'determined','kneel':'exhausted','brace':'hurt','sprint':'focused','leap':'shout','fall':'scared','sit':'sad','palm':'power','hand':'worried','guard':'angry'}[it]);c=h.B['chest'].translation;look(V((c.x,-7,.95)),V((c.x,0,max(.80,c.z-.02))),36*7/2.1)
        S.render.filepath=f'{out}/{it}.png';bpy.ops.render.render(write_still=True)
