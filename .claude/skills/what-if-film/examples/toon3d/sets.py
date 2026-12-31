from kit import *
def arch(x,z0,z1,w,n=18):   # upright shape with a round top
    a=np.linspace(0,math.pi,n);return [(x+w,z0)]+[(x+w*math.cos(t),z1-w+w*math.sin(t)) for t in a]+[(x-w,z0)]
def rect(x,z,w,h):return [(x-w,z-h),(x+w,z-h),(x+w,z+h),(x-w,z+h)]
def circ(x,z,r,n=36):return [(x+r*math.cos(a),z+r*math.sin(a)) for a in np.linspace(0,2*math.pi,n,endpoint=False)]
def slab(P,y0,y1,m,bevel=.012,**k):   # a cut-out shape with thickness, front at y0
    n=len(P);v=[(x,y0,z) for x,z in P]+[(x,y1,z) for x,z in P];return obj(v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],m,bevel=bevel,**k)
WH=lambda:mat('F4F1EA',.5,.05,.05);GLASS=lambda:mat('9DB9C6',.10,.05,0,spec=.6);STR=lambda:mat('DDEBF0',.3,0,0)
def pane(P,y):
    slab(P,y,y+.02,GLASS(),0);x=np.array(P);c=x.mean(0);w,h=np.ptp(x[:,0])/2,np.ptp(x[:,1])/2
    for o,k in((-.30,.075),(-.08,.03),(.38,.06)):   # light on the glass, two slanting strokes
        q=[(c[0]+w*(o-.16)-w*k,c[1]-h*.62),(c[0]+w*(o-.16)+w*k,c[1]-h*.62),(c[0]+w*(o+.16)+w*k,c[1]+h*.62),(c[0]+w*(o+.16)-w*k,c[1]+h*.62)];slab(q,y-.004,y,STR(),0)
def window(x,z,w,h,y,shut='2F7A5E',box_=1,kind='rect',seed=0,cross=1,frame=None):
    m=frame or WH();P=(lambda q:rect(x,z,w+q,h+q)) if kind=='rect' else (lambda q:circ(x,z,w+q)) if kind=='round' else (lambda q:arch(x,z-h-q,z+h+q,w+q))
    slab(P(.075),y-.05,y+.03,m);pane(P(0),y-.062)
    if cross:box((x,y-.075,z),(.018,.014,h),m,.004);box((x,y-.072,z+(.0 if kind!='arch' else -.1)),(w,.014,.018),m,.004)
    if kind=='rect' or kind=='arch':box((x,y-.10,z-h-.10),(w+.13,.10,.032),m)
    if shut:
        for q in(-1,1):
            cx=x+q*(w+.075+.20);sm=mat(shut,.5,.10,.10,14,'woodz');box((cx,y-.03,z),(.185,.022,h+.06),sm,.008);[box((cx,y-.058,z-h+.10+j*(2*h-.10)/8),(.135,.014,.016),sm,.005) for j in range(8)]
    if box_:
        wm=mat('A8622E',.55,.16,.2,10,'woodx');zb=z-h-.24;box((x,y-.24,zb),(w+.10,.12,.10),wm,.014);r=np.random.default_rng(seed);n=int(420*(w+.1));P_=np.c_[r.uniform(x-w-.10,x+w+.10,n),r.uniform(y-.35,y-.13,n),zb+.08+.20*r.random(n)**.7];leaves(P_,np.tile(A(0,-.5,.8),(n,1)),.040,GR,seed);k=n//2;flowers(P_[:k]+A(0,-.03,.05),.032,seed+1)
def shingles(x0,x1,ye,ze,yr,zr,cols,seed=0,w=.27,ex=.21,skip=None):   # roof from the eaves (ye,ze) to the ridge (yr,zr), tile by tile
    b=Batch(seed);L=math.hypot(yr-ye,zr-ze);an=math.degrees(math.atan2(zr-ze,yr-ye));n=int(L/ex)+1;r=b.r
    for i in range(n):
        d=i*ex;o=(i%2)*w/2;x=x0-o
        while x<x1:
            ww=w*r.uniform(.92,1.08);u0,u1=max(x,x0),min(x+ww,x1);c=(u0+u1)/2;t=d+.13;hw=(u1-u0)/2-.006
            if hw>.02 and t<L+.05 and not(skip and skip(c,ye+t*math.cos(math.radians(an)))):b.box((c,ye+t*math.cos(math.radians(an)),ze+t*math.sin(math.radians(an))+.03),(hw,.145,.017),cols[r.integers(len(cols))],Rx(an-4.5)@Rz(r.normal()*.7),.05)
            x+=ww
    b.done(mat('FFFFFF',.7,.12,.25,18,attr=1),bevel=.006,seg=1);nrm=A(0,-math.sin(math.radians(an)),math.cos(math.radians(an)));R=Rx(an);box(((x0+x1)/2,(ye+yr)/2,(ze+zr)/2-.03),((x1-x0)/2,L/2,.03),mat('3A3444'),0,R)
def bricks(c,h,cols=('B4553E','C4664A','9E4634','D07A58'),seed=0,face='xy'):   # a stack of real bricks round a core
    x,y,z=c;a,d,t=h;box(c,(a-.02,d-.02,t),mat('CFC0AC'),0);b=Batch(seed);bh,bw=.075,.22;n=int(2*t/(bh+.014))
    for i in range(n):
        zz=z-t+(i+.5)*(bh+.014);o=(i%2)*bw/2
        for s_ in(-1,1):
            q=x-a-o
            while q<x+a:u0,u1=max(q,x-a),min(q+bw-.014,x+a);(b.box(((u0+u1)/2,y+s_*(d-.01),zz),((u1-u0)/2,.02,bh/2),cols[b.r.integers(len(cols))],None,.07) if u1-u0>.03 else 0);q+=bw
            q=y-d-o
            while q<y+d:u0,u1=max(q,y-d),min(q+bw-.014,y+d);(b.box((x+s_*(a-.01),(u0+u1)/2,zz),(.02,(u1-u0)/2,bh/2),cols[b.r.integers(len(cols))],None,.07) if u1-u0>.03 else 0);q+=bw
    b.done(mat('FFFFFF',.8,.15,.3,24,attr=1),bevel=.006,seg=1)
SLATE=('4F6C9E','5C7AAE','43608F','6886B8');TILE=('C4603C','D4744A','B25236','DE8558');PLUM=('8A4668','9A5276','7A3C5C','A86084');MOSS=('5E8A5A','6E9A66','4F7A4E','7CA874')
def quoin(x,y,z1,s_,m):[box((x+s_*(.0 if i%2 else -.03),y-.015,.14+.27*i),(.16 if i%2 else .11,.05,.125),m,.012) for i in range(int(z1/.27))]
def frontdoor(x,y,w,h,col,ar=1,out=1):
    slab(arch(x,0,h+.12,w+.12) if ar else rect(x,h/2+.06,w+.12,h/2+.06),y-.06,y+.03,WH(),.014);d=slab(arch(x,.02,h,w) if ar else rect(x,h/2,w,h/2-.01),y-.10,y-.02,mat(col,.42,.08,.10,12,'woodz'),.012);E=[d]
    [box((x+q*w*.5,y-.108,h*.27),(w*.36,.012,h*.17),mat(col,.42,.08,.1,12,'woodz'),.012) for q in(-1,1)];slab(circ(x,h*.70,w*.44),y-.125,y-.09,WH(),.01);pane(circ(x,h*.70,w*.34),y-.135);box((x,y-.142,h*.70),(.014,.01,w*.34),WH(),.003);box((x,y-.139,h*.70),(w*.34,.01,.014),WH(),.003)
    g=mat('E8B23A',.25,.05,0,spec=.8,met=.7);box((x,y-.118,h*.47),(.12,.014,.032),g,.008);lathe((x+w*.76,y-.10,h*.46),[(.012,0),(.012,.045),(.040,.055),(.046,.085),(.030,.110),(.001,.115)],g,24,Rx(90));edge(E,.010)
def slabs(x0,x1,y0,y1,n,col=('B9B4B0','C9C3BC','A8A3A2'),seed=0,z=.012):   # crazy paving
    r=np.random.default_rng(seed)
    for i in range(n):
        t=(i+.5)/n;c=A(x0+(x1-x0)*t+r.normal()*.05,y0+(y1-y0)*t,0);k=int(r.integers(6,8));a=np.sort(r.uniform(0,2*math.pi/k*.35,k)+np.arange(k)*2*math.pi/k);v=[(c[0]+.46*math.cos(q)*r.uniform(.9,1.1),c[1]+.27*math.sin(q)*r.uniform(.9,1.1)) for q in a];m=len(v);obj([(x,y,0) for x,y in v]+[(x,y,z+.03) for x,y in v],[tuple(range(m,2*m))]+[(j,(j+1)%m,(j+1)%m+m,j+m) for j in range(m)],mat(col[i%3],.85,.18,.35,12),bevel=.012)
def house1(X=0,Y=3.2,seed=1):   # the family's house
    wl=mat('EFB9A4',.85,.10,.35,5);W=3.35;H=2.75;box((X,Y+1.6,H/2),(W,1.6,H/2),wl,.02);[quoin(X+q*W,Y,H,-q,mat('EFE4D4',.8,.10,.3,10)) for q in(-1,1)];box((X,Y-.02,.12),(W+.03,.05,.12),mat('B8AFA8',.85,.18,.4,9),.015)
    yr=Y+1.6;ze=H-.06;zr=H+1.75;dx=1.75
    shingles(X-W-.28,X+W+.28,Y-.42,ze,yr,zr,SLATE,seed,skip=lambda x,y:abs(x-(X-dx))<.60 and Y-.02<y<Y+.55+(.62-abs(x-(X-dx)))*.75);[obj([(X+q*W,Y,H-.05),(X+q*W,yr*2-Y,H-.05),(X+q*W,yr,zr-.12),(X+q*(W-.05),Y,H-.05),(X+q*(W-.05),yr*2-Y,H-.05),(X+q*(W-.05),yr,zr-.12)],[(0,1,2),(5,4,3)],wl) for q in(-1,1)];box((X,yr,zr+.02),(W+.30,.09,.05),mat('43608F',.7,.1,.2),.03);box((X,Y-.44,ze-.045),(W+.30,.035,.075),WH());box((X,Y-.20,ze-.10),(W+.28,.24,.02),WH(),.004)
    # a little window in the roof
    D=X-dx;box((D,Y+.62,H+.52),(.56,.62,.50),wl,.01);window(D,H+.64,.24,.24,Y,None,0,'round')
    for q in(-1,1):   # both sides of its roof, from the peak down past the wall
        R=Ry(q*37.5);b=Batch(5+q);pk=A(D,0,H+1.475);b2=pk+R@A(q*.42,0,-.02);box((b2[0],Y+.46,b2[2]),(.42,.60,.022),mat('F4F1EA',.5),.004,R)
        for j in range(4):
            for i in range(5):o=(.12 if j%2 else 0);u0,u1=max(Y-.14,Y-.14+.25*i-o),min(Y+1.06,Y-.14+.25*(i+1)-o);c=pk+R@A(q*(.11+.215*j),0,.022);b.box((c[0],(u0+u1)/2,c[2]),(.125,(u1-u0)/2-.006,.017),SLATE[b.r.integers(4)],R@Ry(q*-4),.06)
        b.done(mat('FFFFFF',.7,.12,.25,18,attr=1),bevel=.006,seg=1)
    box((D,Y+.46,H+1.50),(.045,.62,.035),mat('43608F',.7,.1,.2),.02)
    slab([(D-.56,H+1.0),(D+.56,H+1.0),(D,H+1.43)],Y+.0,Y+.5,wl,.004);bricks((X+1.75,yr+.05,zr+.35),(.30,.25,.75),seed=3);box((X+1.75,yr+.05,zr+1.13),(.36,.31,.05),mat('CFC0AC',.8),.015);[lathe((X+1.75+q*.13,yr+.05,zr+1.17),[(.075,0),(.085,.05),(.070,.26),(.085,.28)],mat('C4603C',.8,.1,.2),20) for q in(-1,1)]
    frontdoor(X+.15,Y,.46,2.02,'F0B02E');[box((X+.15,Y-.30-.24*i,.17-.11*i),(.86+.10*i,.26,.055),mat('B4AEA8',.85,.18,.4,8),.018) for i in range(2)]
    shingles(X-.75,X+1.05,Y-.80,2.30,Y,2.62,SLATE,9,ex=.17);[tube([(X+.15+q*.78,Y-.02,1.92),(X+.15+q*.78,Y-.40,2.10),(X+.15+q*.78,Y-.72,2.30)],.028,mat('7A4A2A',.6,.15,.2,10,'woodz')) for q in(-1,1)]
    window(X-1.85,1.50,.50,.50,Y,seed=2);window(X+2.15,1.50,.46,.50,Y,seed=4)
    r=np.random.default_rng(7);P=[]   # climbing leaves
    for x0,x1,z1,n in((X-.92,X-.50,2.3,900),(X+W-.30,X+W+.05,2.6,900)):u=r.random(n);P.append(np.c_[(x0+x1)/2+(x1-x0)*(.55-.30*u)*np.sin(u*9+x0)*.55+r.normal(size=n)*.10,Y-.05-.07*r.random(n),u**.9*z1])
    P=np.concatenate(P);leaves(P,np.tile(A(0,-1,.35),(len(P),1)),.055,GR,8,.55)
    for a,b in((X-W,X-.85),(X+1.15,X+W)):n=int(700*(b-a));P=np.c_[r.uniform(a,b,n),Y-.16-.26*r.random(n),.30*r.random(n)**.8+.02];leaves(P,np.tile(A(0,-.5,.8),(n,1)),.045,GR,11,.8);flowers(P[:n//2]+A(0,-.03,.05),.036,12)
def table(c,L=.62,W_=.42,H=.72,col='A86A38',rot=0):
    m=mat(col,.45,.20,.18,7,'woodx',coat=.15);X,Y,Z=c;[box((X,Y+(-1.5+j)*W_/2.02,Z+H),(L,W_/4.05-.002,.022),m,.007) for j in range(4)];[box((X+p*(L-.09),Y+q*(W_-.08),Z+H/2-.01),(.035,.035,H/2-.01),mat(col,.5,.2,.18,7,'woodz'),.008) for p in(-1,1) for q in(-1,1)];box((X,Y-W_+.06,Z+H-.075),(L-.10,.014,.05),m,.006);box((X,Y+W_-.06,Z+H-.075),(L-.10,.014,.05),m,.006)
def chair(c,rot=0,col='E8623E',H=.45):
    R=Rz(rot);c=A(*c);B_=lambda p,h,k='woodz',t=0:box(c+R@A(*p),h,mat(col,.5,.13,.15,12,k),.010,R@Rx(t));B_((0,0,H),(.21,.20,.020),'woodx');[B_((p*.175,q*.165,H/2),(.021,.021,H/2)) for p in(-1,1) for q in(-1,1)];[B_((p*.175,.195,H+.25),(.021,.018,.27),t=-5) for p in(-1,1)];[B_((0,.185+.022*j,H+.16+.145*j),(.165,.012,.040),'woodx',-5) for j in range(3)]
def mug(c,col='4FA8B8',R=.040,H=.085,out=1):
    o=[lathe(c,[(R*.86,0),(R,.006),(R,H),(R*.86,H),(R*.82,.012)],mat(col,.25,.04,0,coat=.5),32,cap=1),tube([A(*c)+A(R*.92,0,H*.80),A(*c)+A(R*1.75,0,H*.74),A(*c)+A(R*1.75,0,H*.30),A(*c)+A(R*.92,0,H*.22)],.0075,mat(col,.25,.04,0,coat=.5))];lathe(A(*c)+A(0,0,H-.012),[(.001,0),(R*.88,.001)],mat('5A3420',.2),24,cap=0);return o
def rbox(p,c,h,r):q=np.abs(p-A(*c))-(A(*h)-r);return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-r
def car(pos,yaw,col='D8452E',st=.024):   # a small round family car
    R=Rz(yaw);P=A(*pos);W_=lambda v:np.asarray(v,float)@R.T+P;ob=lambda f,lo,hi,m,s=st,**k:(lambda v,F,N:obj(W_(v),F,m,smooth=1))(*sdf(f,lo,hi,s))
    ax=(-.92,.96);cyl=lambda p,x,r:np.hypot(p[:,0]-x,p[:,2]-.31)-r
    cab=lambda p,g=0.:rbox(p*A(1,1,1)+A(.0,0,0)-np.c_[np.clip(p[:,2]-.75,0,1)*-.0,p[:,1]*0,p[:,1]*0],(-.22,0,1.00),(.86-.0+g,.60+g,.42+g),.26)
    tp=lambda p:np.c_[p[:,0]*(1+.55*np.clip(p[:,2]-.80,0,1)),p[:,1]*(1+.28*np.clip(p[:,2]-.80,0,1)),p[:,2]]
    low=lambda p:U(.10,rbox(p,(0,0,.56),(1.52,.70,.27),.22),*[elp(p,(x,q*.55,.50),(.50,.21,.34)) for x in ax for q in(-1,1)])
    body=lambda p:np.maximum(U(.09,low(p),cab(tp(p))),np.maximum(-np.minimum(*[cyl(p,x,.355) for x in ax]),-(np.abs(p[:,1])-.0)+.0-10*0) if 0 else -np.minimum(*[np.maximum(cyl(p,x,.355),.42-np.abs(p[:,1])) for x in ax]))
    paint=mat(col,.28,.02,0,spec=.5,coat=.9);o=[ob(body,(-1.7,-.9,.15),(1.7,.9,1.6),paint)];dk=mat('2A3348',.08,.05,0,spec=.7,coat=.6);ch=mat('E4E6EA',.18,.02,0,spec=.8,met=.85);bl=mat('26232E',.8,.1,.1)
    g=lambda p:cab(tp(p),.010);side=lambda p,a,b:np.maximum.reduce([g(p),a-p[:,0],p[:,0]-b,.93-p[:,2]+0*p[:,0],p[:,2]-1.27,.30-np.abs(p[:,1])]);rd=.0
    [ob(lambda p,a=a,b=b:side(p,a,b),(-1.2,-.75,.85),(.9,.75,1.35),dk,.016) for a,b in((-.74,-.24),(-.17,.31))];ob(lambda p:np.maximum.reduce([g(p),.93-p[:,2],p[:,2]-1.28,np.abs(p[:,1])-.42,.18-p[:,0]]),(.1,-.6,.85),(.9,.6,1.35),dk,.016);ob(lambda p:np.maximum.reduce([g(p),.95-p[:,2],p[:,2]-1.26,np.abs(p[:,1])-.36,p[:,0]+.70]),(-1.3,-.6,.85),(-.6,.6,1.35),dk,.016)
    wh=[]
    for x in ax:
        for q in(-1,1):
            c=W_((x,q*.60,.31));T=R@Rx(-90*q);wh.append(lathe(c,[(.20,-.09),(.285,-.085),(.310,-.055),(.310,.055),(.285,.085),(.20,.09)],bl,44,T));lathe(c,[(.001,.10),(.05,.115),(.06,.095),(.17,.080),(.200,.095),(.205,.06)],ch,36,T,cap=0);[box(c+T@A(.115*math.cos(a),.115*math.sin(a),.088),(.012,.012,.006),bl,.004,T) for a in np.arange(5)*1.2566]
    for q in(-1,1):
        c=W_((1.50,q*.46,.66));F=R@Ry(90);lathe(c,[(.135,-.06),(.140,.02),(.120,.045)],ch,32,F,cap=0);lathe(c,[(.118,.03),(.085,.065),(.04,.082),(.001,.086)],mat('FFF3CC',.15,.02,0,emit=.55),32,F,cap=0);lathe(W_((-1.50,q*.50,.66)),[(.075,-.03),(.075,.02),(.05,.045),(.001,.05)],mat('D8202E',.2,0,0,emit=.25),24,R@Ry(-90),cap=0);box(W_((1.49,q*.44,.44)),(.02,.055,.025),mat('F6A02E',.2,emit=.2),.01,R)
        box(W_((-.12,q*.716,.80)),(.075,.014,.014),ch,.006,R);tube([W_((.46,q*.62,.92)),W_((.48,q*.74,.98))],.014,ch,sp=0);(lambda v,F,N:obj(W_(v),F,paint,smooth=1))(*sdf(lambda p:elp(p,(.47,q*.80,1.02),(.045,.075,.060)),(.38,q*.80-.1,.93),(.56,q*.80+.1,1.11),.010))
        # door seams
        yb=lambda x,z:(lambda s_:q*s_[np.nonzero(body(np.array([(x,q*k,z) for k in s_]))<0)[0][-1]])(np.linspace(.3,.9,160));L=[(-.80,.90),(-.80,.52),(-.62,.36),(.28,.34),(.42,.46),(.44,.90)];Z=np.concatenate([np.linspace(a,b,7) for a,b in zip(np.array(L),np.array(L)[1:])]);v,f=tubev([W_((x,yb(x,z)+q*.001,z)) for x,z in Z],.0055,7);obj(v,f,flatm(NAVY));Z=np.linspace(A(-.20,.36),A(-.20,.90),12);v,f=tubev([W_((x,yb(x,z)+q*.001,z)) for x,z in Z],.0055,7);obj(v,f,flatm(NAVY))
    for x,s_ in((1.53,1),(-1.53,-1)):o.append(tube([W_((x-s_*.22,-.70,.40)),W_((x,-.52,.40)),W_((x+s_*.035,0,.40)),W_((x,.52,.40)),W_((x-s_*.22,.70,.40))],.045,ch,14));box(W_((x+s_*.095,0,.42)),(.012,.21,.055),mat('FBF6E6' if s_>0 else 'F6C63A',.5),.006,R)
    [box(W_((1.505,0,.57+.045*j)),(.016,.19-.02*j,.010),ch,.004,R) for j in range(3)];t=bpy.data.curves.new('t','FONT');t.body='NNJ 1';t.size=.095;t.align_x='CENTER';t.align_y='CENTER';t.materials.append(bl);k=bpy.data.objects.new('t',t);bpy.context.scene.collection.objects.link(k);M_=np.eye(4);M_[:3,:3]=R@Rz(90)@Rx(90);M_[:3,3]=W_((1.640,0,.42));k.matrix_world=Matrix(M_.tolist());edge(o+wh,.017);return o
def tree(c,h=3.4,r=1.1,n=5200,seed=0,cols=GR,s=.085):
    X,Y,Z=c;tube([(X,Y,0),(X+.06,Y,h*.35),(X-.04,Y,h*.66),(X+.02,Y,h*.86)],[.15,.11,.09,.05],mat('6E4A30',.85,.2,.6,10,'woodz'))
    for i,(dx,dy,dz,q) in enumerate(((0,0,.30,1.),(-.70,.1,-.12,.72),(.72,.0,-.05,.74),(.1,-.45,-.05,.70),(0,.1,.95,.66))):bush((X+dx*r,Y+dy*r,h+dz*r),r*q,int(n*q*q/2.6),s,cols,seed+i)
def fence(x0,x1,y,h=.62,col='F4F1EA',ax='x'):
    m=mat(col,.55,.08,.12,12,'woodz');L=x1-x0;n=int(L/.17);P=lambda t,yy:(x0+t,y+yy) if ax=='x' else (y+yy,x0+t);k=lambda a,b,c:(a,b,c) if ax=='x' else (b,a,c)
    for i in range(n):a,b_=P(.17*i+.08,0);b=Batch();b.box((a,b_,h/2),k(.05,.012,h/2),'FFFFFF');obj(np.concatenate(b.v),b.f,m,bevel=.006);a,b_=P(.17*i+.08,0);o=[(a-.05,b_-.012,h),(a+.05,b_-.012,h),(a,b_-.012,h+.07),(a-.05,b_+.012,h),(a+.05,b_+.012,h),(a,b_+.012,h+.07)] if ax=='x' else [(a-.012,b_-.05,h),(a-.012,b_+.05,h),(a-.012,b_,h+.07),(a+.012,b_-.05,h),(a+.012,b_+.05,h),(a+.012,b_,h+.07)];obj(o,[(0,1,2),(5,4,3),(0,2,5,3),(2,1,4,5)],m)
    [box((*P(L/2,.022),z),k(L/2,.012,.030),m,.006) for z in(h*.32,h*.72)]
def townhouse(x,y,w,h,wall,roof,door,shut,seed=0,brick=None,gable=0,lite=1,kind='rect'):   # neighbours, each to their own
    if brick:bricks((x,y+1.2,h/2),(w,1.2,h/2),brick,seed)
    else:box((x,y+1.2,h/2),(w,1.2,h/2),mat(wall,.85,.10,.3,5),.02)
    cr=mat('EFE4D4',.8,.10,.3,10);[quoin(x+q*w,y,h,-q,cr) for q in(-1,1)];zr=h+1.25;shingles(x-w-.16,x+w+.16,y-.26,h-.03,y+1.2,zr,roof,seed);[obj([(x+q*w,y,h-.04),(x+q*w,y+2.4,h-.04),(x+q*w,y+1.2,zr-.1)],[(0,1,2)],mat(wall,.85)) for q in(-1,1)];box((x,y-.27,h-.07),(w+.18,.03,.07),WH());box((x,y-.02,.10),(w+.02,.04,.10),mat('B8AFA8',.85,.18,.4,9))
    dx=-w*.45 if seed%2 else w*.45;frontdoor(x+dx,y,.40,1.88,door,seed%2);box((x+dx,y-.26,.05),(.62,.24,.05),mat('B4AEA8',.85,.18,.4,8));window(x-dx,1.32,.40,.46,y,shut,1,kind,seed)
    if h>3.4:box((x,y-.03,2.42),(w+.02,.04,.05),WH());[window(x+q*w*.45,3.10,.34,.42,y,None,1,'arch' if kind!='rect' else 'rect',seed+3+q) for q in(-1,1)]

def rb(c,h,r,m,R=None,s=.022):   # a soft cushion of a box
    v,F,N=sdf(lambda p:rbox(p,(0,0,0),h,r),-A(*h)-.05,A(*h)+.05,s);v=v if R is None else v@np.asarray(R).T;return obj(v+A(*c),F,m,smooth=1)
def sofa(c,w=1.05,col='4C74C8',rot=0):
    R=Rz(rot);c=A(*c);m=mat(col,.85,.10,.30,55,spec=.15);P=lambda p,h,r:rb(c+R@A(*p),h,r,m,R);P((0,0,.24),(w,.42,.13),.05);P((0,.34,.60),(w,.15,.36),.10);[P((q*w/2,-.05,.43),(w/2-.012,.38,.10),.07) for q in(-1,1)];[P((q*w/2,.20,.72),(w/2-.02,.10,.24),.09) for q in(-1,1)]
    for q in(-1,1):P((q*(w+.10),-.02,.36),(.12,.44,.25),.08);lathe(c+R@A(q*(w+.10),.42,.62),[(.001,-.0),(.13,.0),(.16,.03),(.165,.10),(.165,.80),(.16,.87),(.13,.90),(.001,.90)],m,30,R@Rx(90),cap=0)
    [lathe(c+R@A(p*(w-.05),q*.32,0),[(.028,0),(.045,.12)],mat('6A4028',.5,.15,.1,10,'woodz'),16) for p in(-1,1) for q in(-1,1)]
def curtain(x0,x1,y,z0,z1,col,seed=0,n=60):
    u=np.linspace(0,1,n);X=x0+(x1-x0)*u;Y=y+.045*np.sin(u*(x1-x0)*42+seed)+.012*np.sin(u*(x1-x0)*90);Z=np.linspace(z0,z1,8);v=[(X[i]+(.5-u[i])*.05*(1-(k/7))*.6,Y[i]*1.+(y-Y[i])*.25*(k/7),z) for k,z in enumerate(Z) for i in range(n)];o=obj(v,[(k*n+i,k*n+i+1,(k+1)*n+i+1,(k+1)*n+i) for k in range(7) for i in range(n-1)],mat(col,.85,.06,.12,40,spec=.1),smooth=1);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.012
def boards(x0,x1,y0,y1,cols=('B9793F','A86A36','C98A4C','9C6232','BE8246'),w=.17,seed=0,z=0):
    b=Batch(seed);r=b.r;x=x0
    while x<x1:
        y=y0-r.uniform(0,1.6)
        while y<y1:l=r.uniform(1.4,2.4);b.box((x+w/2,y+l/2,z-.02),(w/2-.003,l/2-.003,.02),cols[r.integers(len(cols))],None,.05);y+=l
        x+=w
    b.done(mat('FFFFFF',.38,.22,.10,7,'woody',attr=1,coat=.25),bevel=.004,seg=1)
def plant(c,h=1.2,pot='D8734A',seed=0):
    c=A(*c);lathe(c,[(.14,0),(.19,.26),(.205,.26),(.21,.32),(.18,.32),(.17,.28)],mat(pot,.75,.12,.2,16),36);lathe(c+A(0,0,.27),[(.17,0),(.001,.01)],mat('4A3024',.95,.3,.5,30),24,cap=0);r=np.random.default_rng(seed);tube([c+A(0,0,.28),c+A(.02,0,h*.5),c+A(0,0,h*.8)],.022,mat('6E4A30',.8));P,d=ball_pts(c+A(0,0,.32+h*.55),1.,1500,seed,(.27,.27,h*.50));k=1.15-.55*np.clip((P[:,2]-c[2]-.3)/h,0,1);P[:,:2]=c[:2]+(P[:,:2]-c[:2])*k[:,None];leaves(P,d,.055,GR,seed,.7)
def frame_(x,z,w,h,y,col,pic,kind='rect'):
    f=(lambda q:rect(x,z,w+q,h+q)) if kind=='rect' else (lambda q:circ(x,z,w+q)) if kind=='round' else (lambda q:arch(x,z-h-q,z+h+q,w+q));slab(f(.035),y-.035,y,mat(col,.4,.12,.08,10,'woodx',coat=.2),.008);slab(f(0),y-.040,y-.02,mat(pic[0],.7),0)
    for P,cc in pic[1]:slab([(x+a*w,z+b*h) for a,b in P],y-.043,y-.03,mat(cc,.7),0)
def lampshade(c,R=.30,h=.34,col='FFE3A0',on=1.6,tilt=0):lathe(c,[(R,0),(R*.56,h)],mat(col,.8,.03,.05,30,emit=on),44,Rx(tilt),cap=0);[lathe(A(*c)+Rx(tilt)@A(0,0,z),[(r,0),(r+.008,.006),(r,.014)],mat('D89A2E',.4),44,Rx(tilt),cap=0) for r,z in((R,-.005),(R*.56,h-.01))]
def lamppost(x,y,h=3.0):
    m=mat('2A2C38',.45,.05,.1,10,spec=.6);lathe((x,y,0),[(.13,0),(.13,.10),(.07,.16),(.055,.5),(.045,h-.5),(.06,h-.45),(.05,h-.4)],m,28);lathe((x,y,h-.40),[(.09,0),(.15,.34),(.001,.34)],mat('F6EFD8',.3,emit=.25),6,cap=0,smooth=0);lathe((x,y,h-.07),[(.20,0),(.03,.16),(.03,.20),(.001,.23)],m,6,cap=0,smooth=0)
def postbox(x,y):
    m=mat('D8242E',.3,.03,.03,10,spec=.6,coat=.5);k=mat('26232E',.6);E=[lathe((x,y,0),[(.24,0),(.24,.12),(.215,.13),(.215,1.12),(.25,1.14),(.25,1.20),(.20,1.28),(.001,1.33)],m,40,cap=0)];lathe((x,y,0),[(.246,0),(.246,.11)],k,40);box((x,y-.215,1.0),(.10,.012,.018),k,.004);box((x,y-.212,.78),(.075,.008,.09),mat('F6F1E4',.6),.004);edge(E,.012)
