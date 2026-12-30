"""Buildings with characters of their own.  Never one box repeated.
  town(w,cells)            a night city seen from above: tiled houses, bath houses, glass towers, drums, pagodas, gardens, stacked cabins, a giant cat ...
  rooftop(w,L,dep,z,k)     something to do on every flat roof
  house(w,k,L)             a street front, eight kinds, front at y=0 facing -y, x 0..L (place() it)
  skyline(y,x0,x1,seed,..) far silhouettes that aren't rectangles"""
from worlds_chase import *
LIT=['FFD27A','FFE6B0','FFB45A','FF8FB8','8AEAF0','C8FFB0']
def kroof(key,x0,x1,y0,y1,z,h,ov=.7,up=.30,wall=None,under='2A2448'):   # a tiled roof: hollow slopes, corners that lift.  ridge runs along the longer side
    lx,ly=x1-x0,y1-y0;al=lx>=ly;L,D_=(lx,ly) if al else (ly,lx);n,m=9,5;U=np.linspace(-1,1,n);V=np.linspace(0,1,m);cx,cy=(x0+x1)/2,(y0+y1)/2
    f=lambda u,q:(u*(L/2+ov),q) if al else (q,u*(L/2+ov))
    for s in(-1,1):
        P=[];T=[]
        for v in V:
            for u in U:a,b=f(u*(1-.03*v),s*(1-v)*(D_/2+ov));P.append((cx+a,cy+b,z+h*v**1.28+up*h*abs(u)**4*(1-v)**1.5));T.append(((u+1)*(L/2+ov)/1.9,v*(D_/2)/1.9))
        i=np.arange(n*m).reshape(m,n);mesh_(key,P,np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4),None,np.array(T));E_=[P[q] for q in range(n)];mesh_(C_(under),E_+[(p[0],p[1],p[2]-.22) for p in E_],[[q,q+1,n+q+1,n+q] for q in range(n-1)])
    a,b=f(-.97,0),f(.97,0);pipe(C_(under),[(cx+a[0],cy+a[1],z+h+.16),(cx,cy,z+h+.06),(cx+b[0],cy+b[1],z+h+.16)],.15,6,3)
    if wall:
        for u in(-1,1):p=[f(u*(L/2)/(L/2+ov),q) for q in(-D_/2,D_/2,0)];mesh_(C_(wall),[(cx+p[0][0],cy+p[0][1],z-.02),(cx+p[1][0],cy+p[1][1],z-.02),(cx+p[2][0],cy+p[2][1],z+h*.96)],[[0,1,2,2]])
def tiles(n,c,d):   # roof tiles
    return tex(f'rt{n}',160,160,lambda k:[(rr(k,i*32+2,j*40+2,28,44,[c,d][(i*3+j*5)%7==0],12,3,'1A1638')) for j in range(4) for i in range(5)],c)
def face(k,dark=0):   # one wall of a building, 4 windows by 4 floors.  twelve ways of living
    g=RG(900+k);W_=['C4705A','E2C49A','4E6E9E','E8E0EC','6E9A84','8A5A8A','D89A58','5A5E9A','B8586A','7AA4B4','D8B0A8','4A4A7A'][k%12];sh=(lambda h:'%02X%02X%02X'%tuple(int(v*255*z) for v,z in zip(hx(h),(.30,.31,.52) if dark else (.60,.60,.84))));ed='1A1638';wl=sh(W_);tr=sh(['F2E2D0','8A5A3A','C8D8F0','6A5A8A','F0E8C8','F2C86A'][k%6])
    def f(c):
        st=k%12
        if st in(0,8):[rr(c,i*25+(12 if j%2 else 0)-12,j*12.5,24,11,wl,0,1.1,sh('8A4A44')) for j in range(32) for i in range(18) if g.random()<.5]
        if st in(1,6):[c.drawPath(spline([(g.uniform(0,400),y),(g.uniform(0,400),y+14),(g.uniform(0,400),y+4)],False),strk(sh('B89A78'),1.6)) for y in range(20,400,70)]
        for j in range(4):
            y=j*100
            if st in(2,7,11):c.drawRect(skia.Rect.MakeXYWH(0,y+88,400,12),fillp(tr))
            if st in(1,3,5,10):c.drawRect(skia.Rect.MakeXYWH(0,y+92,400,5),fillp(tr))
            for i in range(4):
                x=i*100;on=g.random()<.62;cl=LIT[g.choice(6,p=[.36,.26,.18,.08,.08,.04])] if on else sh(['3A4478','2E3668','4A5488'][g.integers(3)]);col2=sh(['F2E2D0','FF9AB8','8AD0E8'][g.integers(3)])
                def wn(X,Y,w_,h_,r=0,bars=1):
                    rr(c,X,Y,w_,h_,cl,r,4,ed)
                    c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X+2,Y+2,w_-4,h_-4),r,r));q=g.random()
                    if on:
                        if q<.30:[c.drawPath(spline([(X+(0 if s<0 else w_),Y),(X+w_/2+s*w_*.12,Y),(X+w_/2+s*w_*.36,Y+h_),(X+(0 if s<0 else w_),Y+h_)]),fillp(col2,.85)) for s in(-1,1)]
                        elif q<.55:c.drawCircle(X+w_*.55,Y+h_*.48,h_*.15,fillp('3A2448'));c.drawPath(ell(X+w_*.55,Y+h_*.98,h_*.28,h_*.36),fillp('3A2448'))
                        elif q<.68:[c.drawPath(ell(X+w_*(.3+.14*p),Y+h_*(.72-.1*(p%2)),4,13,(p-1)*25),fillp('3E8A5A')) for p in range(4)];rr(c,X+w_*.32,Y+h_*.78,w_*.34,h_*.3,'C8603A',0,2)
                        elif q<.76:c.drawPath(ell(X+w_*.5,Y+h_*.86,11,10),fillp('2A2040'));c.drawCircle(X+w_*.5+8,Y+h_*.70,7,fillp('2A2040'));c.drawPath(poly([(X+w_*.5+3,Y+h_*.66),(X+w_*.5+4,Y+h_*.52),(X+w_*.5+9,Y+h_*.62),(X+w_*.5+13,Y+h_*.52),(X+w_*.5+14,Y+h_*.68)]),fillp('2A2040'))
                    else:c.drawPath(poly([(X,Y+h_*.7),(X+w_*.7,Y),(X+w_,Y),(X,Y+h_)]),fillp('FFFFFF',.10))
                    c.restore()
                    if bars:c.drawLine(X+w_/2,Y,X+w_/2,Y+h_,strk(ed,2.6));c.drawLine(X,Y+h_*.45,X+w_,Y+h_*.45,strk(ed,2.6))
                if st in(0,5):wn(x+24,y+18,52,60);rr(c,x+16,y+78,68,9,tr,0,2.4,ed);rr(c,x+18,y+9,64,8,tr,0,2.4,ed)
                elif st==1:wn(x+20,y+20,60,54);[rr(c,x+s,y+18,12,58,sh('3E8A7A'),0,2.4,ed) for s in(6,82)];rr(c,x+18,y+76,64,12,sh('A8603A'),0,2.4,ed);[c.drawCircle(x+25+q*11,y+74,6,fillp(sh(['FF7A9A','FFD25A','FFFFFF'][(q+i)%3]))) for q in range(6)]
                elif st==2:wn(x+2,y+14,96,64)
                elif st in(3,10):c.drawPath(spline([(x+24,y+84),(x+24,y+36),(x+50,y+10),(x+76,y+36),(x+76,y+84)]),strk(tr,14));wn(x+27,y+18,46,66,22)
                elif st==4:   # balconies with washing
                    wn(x+16,y+12,68,72);rr(c,x+4,y+58,92,34,tr,0,3,ed);[c.drawLine(x+12+q*11,y+60,x+12+q*11,y+90,strk(ed,2)) for q in range(8)]
                    if g.random()<.6:[rr(c,x+14+q*19,y+30,15,26,sh(['FF8AB0','8AD0F0','FFFFFF','FFD86A'][g.integers(4)]),0,2,ed) for q in range(4)]
                elif st==6:   # paper screens
                    rr(c,x+8,y+16,84,64,cl,0,4,ed);[c.drawLine(x+8+q*14,y+16,x+8+q*14,y+80,strk(sh('8A5A3A'),3)) for q in range(1,6)];[c.drawLine(x+8,y+16+q*21,x+92,y+16+q*21,strk(sh('8A5A3A'),3)) for q in range(1,3)]
                elif st==7:[wn(x+8+q*30,y+10,24,74,0,0) for q in range(3)]
                elif st==8:wn(x+28,y+12,44,70);rr(c,x+20,y+80,60,8,tr,0,2.4,ed)
                elif st==9:wn(x+18,y+18,64,64,32,1);
                else:wn(x+6,y+10,40,74,0,0);wn(x+54,y+10,40,74,0,0)
    return tex(f'fc{k%12}{dark}',400,400,f,wl)
_F={}
def F_(k,d):
    k%=12
    if (k,d) not in _F:_F[k,d]=face(k,d)
    return _F[k,d]
def walls(k,x0,y0,x1,y1,z0,z1,g=1.,sz=2.7):   # windows all round.  the sides away from the moon are the dark painting
    for p,q,d in(((x0,y0),(x1,y0),0),((x1,y0),(x1,y1),1),((x1,y1),(x0,y1),1),((x0,y1),(x0,y0),0)):
        L=math.hypot(q[0]-p[0],q[1]-p[1]);u=max(1,round(L/sz))/4;v=max(1,round((z1-z0)/sz))/4;quad(T_(F_(k,d),'FFFFFF',g),[(*p,z0),(*q,z0),(*q,z1),(*p,z1)],[(0,0),(u,0),(u,v),(0,v)])
def tree(x,y,z,k=1.,c=('3E9A6A','2E7A5A'),n=3,s=0):
    pipe(C_('5A3A3A'),[(x,y,z),(x+.08*k,y,z+.8*k),(x,y,z+1.5*k)],[.14*k,.09*k],6,2);[ball(C_(c[i%len(c)]),(x+.55*k*math.cos(i*2.1+s),y+.55*k*math.sin(i*2.1+s),z+(1.7+.35*(i%2))*k),.72*k,(1,1,.82),7) for i in range(n)]
PINK=('FF9AC0','F27AA8','FFB8D0')
def tank(x,y,z,k=1.):cyl(T_('wood','B8784E',0,1),(x,y,z+.9*k),.95*k,1.7*k,n=12);cyl(C_('6A3A5A'),(x,y,z+2.6*k),1.1*k,.75*k,.1,12);[box(C_('4A3A6A'),(x+a*k-.06,y+b*k-.06,z),(x+a*k+.06,y+b*k+.06,z+.95*k)) for a in(-.6,.6) for b in(-.6,.6)]
def strings(x0,x1,y0,y1,z,g):   # lanterns zigzagging over a roof
    P_=[(x0 if i%2 else x1,y0+(y1-y0)*i/4,z) for i in range(5)];[pipe(C_('3A3060'),[(p[0],p[1],z-2.1),p],.05,5,1) for p in P_]
    for a,b in zip(P_[:-1],P_[1:]):
        wire(C_('1A1638'),a,b,.35,.02,8)
        for u in(.18,.39,.61,.82):q=np.array(a)*(1-u)+np.array(b)*u;ball(C_(['FFD27A','FF7A5A','FF9AC0'][int(u*10)%3],2.6),(q[0],q[1],q[2]-.35*4*u*(1-u)-.16),.17,(1,1,1.15),6)
def rooftop(w,L,dep,z,k,x0=0.,y0=0.):   # fills the flat roof x0..x0+L, y0..y0+dep
    g=RG(3000+k);x1,y1=x0+L,y0+dep;cx,cy=(x0+x1)/2,(y0+y1)/2;m=k%8;fl=lambda c,a=.35,h=.05:box(C_(c),(x0+a,y0+a,z),(x1-a,y1-a,z+h))
    if m==0:   # garden
        fl('4E9A5E');box(C_('C8B08A'),(cx-.5,y0+.4,z+.05),(cx+.5,y1-.4,z+.08));[tree(x0+.9+(L-1.8)*g.random(),y0+1+(dep-2)*((i+.5)/5),z,.62+.3*g.random(),PINK if k%3==0 else ('3E9A6A','2E7A5A'),3,i) for i in range(5)];box(C_('F2D27A',1.6),(x0+.8,y0+.6,z+.1),(x0+1.1,y0+.9,z+.5))
    elif m==1:   # washing
        fl('8A6A9A')
        for q in range(3):
            y=y0+dep*(.22+.26*q);[pipe(C_('D8D0F0'),[(x,y,z),(x,y,z+1.7)],.04,5,1) for x in(x0+.6,x1-.6)];wire(C_('D8D0F0'),(x0+.6,y,z+1.65),(x1-.6,y,z+1.65),.1,.012,6);n=max(2,int((L-1.4)/.75));[quad(C_(['FFFFFF','FF8AB0','8AD0F0','FFD86A','9AE0B0'][g.integers(5)]),[(x0+.7+i*.75,y,z+.75),(x0+1.3+i*.75,y+.06,z+.75),(x0+1.3+i*.75,y,z+1.6),(x0+.7+i*.75,y,z+1.6)]) for i in range(n)]
    elif m==2:   # beer garden
        fl('A8704E');strings(x0+.5,x1-.5,y0+.6,y1-.6,z+2.3,g);[(cyl(C_('F2E2D0'),(x,y,z),.42,.62,n=10),[ball(C_(c),(x+.62*math.cos(a),y+.62*math.sin(a),z+.62),.17,n=5) or cyl(C_(c),(x+.62*math.cos(a),y+.62*math.sin(a),z),.18,.5,.13,8) for a,c in((.4,'C8506A'),(2.6,'5AA0C8'),(4.4,'F2C86A'))]) for x in np.linspace(x0+1.2,x1-1.2,max(2,int(L/2.6))) for y in(y0+dep*.3,y0+dep*.7)]
    elif m==3:   # a pitch with lines
        fl('3A8AA8',.3,.05);a,b,c_,d=x0+.8,y0+.9,x1-.8,y1-.9;[box(C_('FFFFFF'),p,q) for p,q in(((a,b,z+.05),(c_,b+.1,z+.07)),((a,d-.1,z+.05),(c_,d,z+.07)),((a,b,z+.05),(a+.1,d,z+.07)),((c_-.1,b,z+.05),(c_,d,z+.07)),((a,cy-.05,z+.05),(c_,cy+.05,z+.07)))];[pipe(C_('F2C86A'),[(x,y,z),(x,y,z+3.4)],.05,5,1) for x in(x0+.3,x1-.3) for y in(y0+.3,y1-.3)];[box(C_('FFF6D8',2.8),(x-.22,y-.12,z+3.3),(x+.22,y+.12,z+3.6)) for x in(x0+.3,x1-.3) for y in(y0+.3,y1-.3)]
    elif m==4:kroof(T_(tiles(k%4,['3E6E9A','9A4A5A','4A8A7A','6A5A9A'][k%4],['4E7EAA','AA5A6A','5A9A8A','7A6AAA'][k%4]),'FFFFFF',0),x0,x1,y0,y1,z-.05,min(L,dep)*.42,.55,.32,'E8D8C8')
    elif m==5:   # tank, hutch, sun panels
        fl('6A7AA8');tank(x0+1.4,y0+2.2,z,.9);box(C_('E2C49A'),(x1-2.2,y1-3,z),(x1-.6,y1-1,z+2.2));quad(C_('FFD27A',1.8),[(x1-1.7,y1-3.02,z+.1),(x1-1.1,y1-3.02,z+.1),(x1-1.1,y1-3.02,z+1.8),(x1-1.7,y1-3.02,z+1.8)]);[obox(C_('2E4A9A'),(x0+1.2+q*1.3,cy+1.6,z+.6),(1.1,1.6,.06),0,24) for q in range(max(1,int((L-2)/1.4)))]
    elif m==6:   # pool
        fl('E8E0EC');box(C_('FFFFFF'),(x0+.75,y0+1.15,z+.05),(x1-.75,y1-1.55,z+.08));box(C_('3AB4D4',1.),(x0+1,y0+1.4,z+.06),(x1-1,y1-1.8,z+.10));[box(C_('8AE8F4',1.2),(x0+1+(L-2)*q-.04,y0+1.6,z+.10),(x0+1+(L-2)*q+.04,y1-2.,z+.12)) for q in(.25,.5,.75)];[pipe(C_(cc,1.),[(px+.5*math.cos(q),py+.5*math.sin(q),z+.18) for q in np.linspace(0,6.2832,11)],.17,6,1) for cc,px,py in(('FF7A9A',cx-1,cy-.6),('FFD25A',cx+1.2,cy+1.1))];[cyl(C_('4AC8E4',1.),(cx+u*2.,cy+v*2.4,z+.095),.3,.012,n=8) for u in(-1,0,1) for v in(-1,1)];[obox(C_(['FF7A9A','FFD25A'][i%2]),(x0+.6,y0+1.8+i*1.4,z+.25),(.55,1.1,.08),0,14) for i in range(max(1,int((dep-4)/1.4)))];[pipe(C_('FFFFFF'),[(x1-.5,y,z),(x1-.5,y,z+1.9)],.035,5,1) or cyl(C_(c),(x1-.5,y,z+1.7),.8,.35,.04,10) for y,c in((y0+2,'FF7A9A'),(y1-2.4,'FFD25A'))]
    else:   # glass house, lit green
        fl('8A7A9A');a,b,c_,d=x0+.8,y0+1.2,x1-.8,y1-1.2;box(C_('9AF0C0',1.15),(a,b,z),(c_,d,z+1.6));kroof(C_('C8FFE0',1.2),a,c_,b,d,z+1.6,1.1,.05,0,'9AF0C0','4A8A7A');[box(C_('3E7A6A'),(x-.04,b-.03,z),(x+.04,d+.03,z+1.62)) for x in np.linspace(a,c_,5)];[tree(x0+.55+q*(L-1.1),y0+.6,z,.4) for q in(0,1)]
def cat(x,y,z,k=1.):   # the giant beckoning cat
    B=lambda c,p,r,sq=(1,1,1),n=11,g=0.:ball(C_(c,g),(x+p[0]*k,y+p[1]*k,z+p[2]*k),r*k,sq,n)
    B('FFF6EC',(0,0,1.7),1.75,(1,.86,1.05));B('FFF6EC',(0,-.15,4.1),1.45,(1.12,.92,.92),13);[cyl(C_('FFF6EC'),(x+s*.95*k,y-.1*k,z+4.8*k),.52*k,1.0*k,.03,8) or cyl(C_('FF7A9A'),(x+s*.95*k,y-.42*k,z+4.9*k),.28*k,.62*k,.02,8) for s in(-1,1)];cyl(C_('E8304A'),(x,y-.05*k,z+2.75*k),1.2*k,.36*k,1.25*k,14);B('FFD23E',(0,-1.32,2.7),.34,(1,.8,1));[B('1A1638',(s*.55,-1.36,4.28),.20,(1,.5,1.3),7) for s in(-1,1)];B('FF7A9A',(0,-1.52,3.95),.13,(1.2,.6,.8),6);[pipe(C_('1A1638'),[(x+s*.55*k,y-1.45*k,z+(3.85-.12*q)*k),(x+s*1.5*k,y-1.25*k,z+(3.95-.25*q)*k)],.035*k,5,1) for s in(-1,1) for q in(0,1)]
    pipe(C_('FFF6EC'),[(x+1.35*k,y-.2*k,z+2.3*k),(x+2.0*k,y-.6*k,z+3.6*k),(x+1.95*k,y-.85*k,z+5.2*k)],[.55*k,.5*k,.55*k],10,4);B('FFF6EC',(1.95,-.9,5.3),.62);pipe(C_('FFF6EC'),[(x-1.2*k,y-.5*k,z+2.2*k),(x-.8*k,y-1.4*k,z+1.6*k)],[.5*k,.46*k],9,3);cyl(C_('F2C14E'),(x-.1*k,y-1.62*k,z+.6*k),.05,1.5*k,.05,6);turned(lambda:cyl(C_('F2C14E',1.3),(0,0,0),.85*k,.2*k,n=16),Rz(0,90),(x-.1*k,y-1.5*k,z+1.35*k))
def octo(x,y,z,k=1.):   # a very pleased octopus
    ball(C_('E8404A'),(x,y,z+1.9*k),1.6*k,(1,1,1.05),12);[pipe(C_('E8404A'),[(x+1.0*k*math.cos(a),y+1.0*k*math.sin(a),z+1.0*k),(x+2.0*k*math.cos(a),y+2.0*k*math.sin(a),z+.3*k),(x+2.7*k*math.cos(a+.2),y+2.7*k*math.sin(a+.2),z+.8*k)],[.42*k,.34*k,.14*k],8,4) for a in np.arange(0,6.28,.785)];[ball(C_('FFFFFF'),(x+s*.6*k,y-1.4*k,z+2.2*k),.36*k,(1,.6,1.1),8) or ball(C_('1A1638'),(x+s*.6*k,y-1.62*k,z+2.2*k),.18*k,(1,.6,1.1),6) for s in(-1,1)];cyl(C_('FFFFFF'),(x,y,z+3.1*k),1.0*k,.35*k,.9*k,12);ball(C_('F8F0F0'),(x,y,z+3.5*k),1.05*k,(1,1,.4),9)
def cell(w,k,x,y,a,b,far=0,SG=None,S=None):   # one plot, half sizes a,b.  every kind has its own outline
    g=RG(5000+k);m=S if S is not None else int(g.choice(13,p=[.16,.13,.11,.06,.06,.05,.02,.08,.09,.06,.05,.06,.07]));fk=int(g.integers(12));RT=lambda:T_(tiles(int(g.integers(5)),*[('3E6E9A','5E8EBA'),('A84A4A','C86A5A'),('4A8A7A','6AAA9A'),('6A5A9A','8A7ABA'),('C88A4A','E0A86A')][int(g.integers(5))]),'FFFFFF',0) if 0 else tl_(int(g.integers(5)))
    if m==0:   # four old houses, all leaning on each other
        for i,(u,v) in enumerate(((-.5,-.5),(.5,-.5),(-.5,.5),(.5,.5))):
            p,q=a*g.uniform(.40,.50),b*g.uniform(.38,.48);X,Y=x+u*a,y+v*b;h=g.uniform(3.2,8.5);wk=[6,1,3,0,8,4][int(g.integers(6))];walls(wk,X-p,Y-q,X+p,Y+q,0,h,1.);kroof(RT(),X-p,X+p,Y-q,Y+q,h,min(p,q)*1.05,.5,.34,['E8D8C8','D8A88A','B8C8D8'][i%3])
        if g.random()<.6:tree(x,y,0,1.7,PINK if k%2 else ('3E9A6A','2E7A5A'),4)
    elif m==1:   # brick flats with a life on the roof
        h=g.uniform(9,20);walls(fk,x-a,y-b,x+a,y+b,0,h);box(C_(['E2C49A','F2E2D0','8A5A6A'][k%3]),(x-a-.18,y-b-.18,h),(x+a+.18,y+b+.18,h+.5));rooftop(w,2*a,2*b,h+.5,k,x-a,y-b)
    elif m==2:   # glass, tall, cut at an angle
        h=g.uniform(24,44);c=[('4AB0D8','2A6AA8'),('B08AF0','5A4AA8'),('5AD0B8','2A7A8A'),('F09AB8','8A4A8A')][k%4];A_,B_=a*.72,b*.72;t=tex(f'gl{k%4}',240,240,lambda q:[(rr(q,i*40+2,j*30+2,36,26,('FFE9B0' if (i*7+j*5+i*j)%6==0 else ('FFFFFF' if (i*3+j*7)%23==0 else [c[0],c[0],c[1]][(i+j*2)%3])),0,2,c[1])) for i in range(6) for j in range(8)],c[1]);cut=g.uniform(3,8)
        V=[(x-A_,y-B_,0),(x+A_,y-B_,0),(x+A_,y+B_,0),(x-A_,y+B_,0),(x-A_,y-B_,h),(x+A_,y-B_,h+cut),(x+A_,y+B_,h+cut),(x-A_,y+B_,h)]
        for (p,q,r_,s_),tn in(((0,1,5,4),'FFFFFF'),((1,2,6,5),'8A84B8'),((2,3,7,6),'8A84B8'),((3,0,4,7),'E0E4FF')):quad(T_(t,tn,1.),[V[p],V[q],V[r_],V[s_]],[(0,0),(1.2,0),(1.2,V[r_][2]/9),(0,V[s_][2]/9)])
        quad(C_(c[0],1.3),[V[4],V[5],V[6],V[7]]);[pipe(C_('FFFFFF',2.),[V[p],V[p+4]],.10,5,1) for p in(0,1,3)];pipe(C_('D8D0F0'),[(x+A_*.6,y,h+cut-.5),(x+A_*.6,y,h+cut+6)],.09,5,1);ball(C_('FF3A4A',3.),(x+A_*.6,y,h+cut+6.2),.32,n=6)
    elif m==3:   # a drum with rings of light
        h=g.uniform(15,30);r=min(a,b)*.92;n=18;q=np.linspace(0,2*math.pi,n+1);mesh_(T_(F_(fk,0),'FFFFFF',1.),[(x+r*math.cos(z),y+r*math.sin(z),Z) for Z in(0,h) for z in q],[[i,i+1,n+2+i,n+1+i] for i in range(n)],None,np.array([(i/n*3,Z) for Z in(0,round(h/2.7)/4) for i in range(n+1)]));[cyl(C_(['FF8AB0','8AEAF0','FFD27A'][k%3],2.2),(x,y,z),r+.12,.35,n=n,cap=0) for z in np.arange(3,h+.1,(h-3)/3)];cyl(C_('F2E2D0'),(x,y,h),r+.5,.5,n=n);cyl(C_('4AC8C0'),(x,y,h+.5),r*.8,r*.6,.2,n);ball(C_('FFD23E',1.4),(x,y,h+.6+r*.62),.5,n=7)
    elif m==4:   # the bath house: chimney, steam, one enormous roof
        h=6.5;walls(6,x-a,y-b*.7,x+a,y+b,0,h);kroof(tl_(k%5),x-a,x+a,y-b*.7,y+b,h,4.2,1.0,.34,'F2E2D0');box(C_('8A4A3A'),(x-1.8,y-b*.7-1.2,0),(x+1.8,y-b*.7,3.4));kroof(tl_((k+1)%5),x-1.8,x+1.8,y-b*.7-1.4,y-b*.7+1,3.4,1.5,.5,.4);[quad(C_('2A6AC8'),[(x-1.5+i*.78,y-b*.7-1.24,1.5),(x-.8+i*.78,y-b*.7-1.24,1.5),(x-.8+i*.78,y-b*.7-1.24,2.9),(x-1.5+i*.78,y-b*.7-1.24,2.9)]) for i in range(4)];cx=x+a*.72;cy=y+b*.6;cyl(C_('F2E2D0'),(cx,cy,0),.95,24,.62,14);[cyl(C_('C8404A'),(cx,cy,z),.80,1.3,.77,14,0) for z in(19.6,22)];card(T_(tex('yu',100,140,lambda c:words(c,'ゆ',50,70,86,'FFFFFF'),'C8404A'),'FFFFFF',1.6),(cx,cy-1.05,14),1.9,2.7)
    elif m==5:   # small pagoda
        n=int(g.integers(3,6));z=0
        for i in range(n):r=min(a,b)*(.72-.10*i);walls(6,x-r,y-r,x+r,y+r,z,z+3.1,1.1,2.2);box(C_('D8404A'),(x-r-.1,y-r-.1,z+2.7),(x+r+.1,y+r+.1,z+3.1));kroof(tl_(2+k%2),x-r,x+r,y-r-.02,y+r,z+3.1,1.5,1.2,.55);z+=4.2
        pipe(C_('F2C14E'),[(x,y,z),(x,y,z+4)],[.18,.04],7,1);[tree(x+u*a*.85,y+v*b*.85,0,1.3,PINK,3,k) for u,v in((-1,-1),(1,-1),(1,1))]
    elif m==6:   # something enormous on the roof
        h=g.uniform(10,17);walls(fk,x-a,y-b,x+a,y+b,0,h);box(C_('F2C86A'),(x-a-.2,y-b-.2,h),(x+a+.2,y+b+.2,h+.6));(octo if k%3 else cat)(x,y,h+.6,1.3)
        [ball(C_(['FFD27A','FF7A5A'][i%2],3.),(x-a+2*a*i/9,y-b-.3,h+.3),.2,n=5) for i in range(10)]
    elif m==7:   # cabins somebody kept adding
        n=int(g.integers(4,9))
        for f in range(n):
            for i,(u,v) in enumerate(((-.5,-.5),(.5,-.5),(-.5,.5),(.5,.5))):
                if f>n-3 and g.random()<.45:continue
                j=g.uniform(-.7,.7,2);X,Y,Z=x+u*a*.95+j[0],y+v*b*.95+j[1],f*3.05;c=['E8D8C8','F2A86A','6AB8C0','E87A8A','F2D27A','8A8AD0'][int(g.integers(6))];s=a*.44;box(C_(c),(X-s,Y-s,Z),(X+s,Y+s,Z+2.85));on=g.random()<.65
                for p,yw in(((X,Y-s-.05,Z+1.45),0),((X-s-.05,Y,Z+1.45),-90)):turned(lambda:(cyl(C_('2A2448'),(0,0,0),1.02,.06,n=14),cyl(C_('FFD98A' if on else '4A5A98',1.8 if on else 0),(0,0,.06),.82,.03,n=14)),Rz(yw,90),p)
        rooftop(w,a*1.5,b*1.5,n*3.05,k+1,x-a*.75,y-b*.75) if g.random()<.7 else tank(x,y,(n-1)*3.05,1.1)
    elif m==8:   # a garden and its gate
        box(C_('3E8A5A'),(x-a-.8,y-b-.8,0),(x+a+.8,y+b+.8,.25));cyl(C_('5AC8E8',1.1),(x+a*.3,y+b*.2,.25),a*.42,.03,n=16);[tree(x+(a)*g.uniform(-1,1),y+b*g.uniform(-.5,1),.2,g.uniform(1.2,2.1),PINK if g.random()<.65 else ('3E9A6A','2E7A5A'),4,i) for i in range(9)];[cyl(C_('E8303E'),(x+s*1.8,y-b*.8,.2),.28,4.6,.24,10) for s in(-1,1)];box(C_('E8303E'),(x-2.2,y-b*.8-.2,3.6),(x+2.2,y-b*.8+.2,3.95));obox(C_('2A2448'),(x,y-b*.8,5.0),(5.8,.7,.42));obox(C_('E8303E'),(x,y-b*.8,4.68),(5.3,.5,.3));[lantern((x+s*(1.2+q*1.3),y-b*.8-1.2+q*2,1.6),.34,'FFB45A',1.2,string=.2) for s in(-1,1) for q in range(3)]
    elif m==9:   # stepped tower with a clock
        z=0;r=.96
        for i,h in enumerate((10,8,6,4)):A_,B_=a*r,b*r;walls(fk,x-A_,y-B_,x+A_,y+B_,z,z+h);z+=h;box(C_('F2E2D0'),(x-A_-.25,y-B_-.25,z),(x+A_+.25,y+B_+.25,z+.5));[cyl(C_('F2C86A'),(x+s*A_*.92,y-B_*.92,z+.5),.24,1.2,.05,6) for s in(-1,1)];z+=.4;r*=.72
        turned(lambda:(cyl(C_('FFE9B0',2.),(0,0,0),1.35,.12,n=18),box(C_('2A2448'),(-.07,-.05,.12),(.07,.95,.18)),box(C_('2A2448'),(-.05,-.07,.12),(.7,.07,.18))),Rz(0,90),(x,y-b*r/.72-.1,z-2.6));cyl(C_('3E8A8A'),(x,y,z),a*r*1.35,4.5,.1,8);ball(C_('FF3A4A',3.),(x,y,z+4.7),.3,n=6)
    elif m==10:   # cinema: a curve, bulbs, a searchlight colour
        h=9;walls(5,x-a,y-b*.6,x+a,y+b,0,h);cyl(C_('F2A03E'),(x,y-b*.6,0),a*.72,h+2.5,n=20);[cyl(C_(['FF5A8A','FFE08A'][i%2],2.4),(x,y-b*.6,2.6+i*1.5),a*.72+.1,.4,n=20,cap=0) for i in range(6)];t=tex('kino',240,90,lambda c:(rr(c,4,4,232,82,'E8304A',8,6),words(c,'映画',120,45,62,'FFF6D8')));box(C_('2A2448'),(x-3.4,y-b*.6-a*.72-.2,h+2.4),(x+3.4,y-b*.6-a*.72+.2,h+5.1));card(T_(t,'FFFFFF',2.),(x,y-b*.6-a*.72-.24,h+3.75),6.4,2.4);rooftop(w,2*a,b*1.2,h,5,x-a,y-b*.2)
    elif m==11:   # market hall under one long glass roof
        h=4.5;walls(1,x-a,y-b,x+a,y+b,0,h);kroof(C_('FFD98A',1.25),x-a,x+a,y-b,y+b,h,2.6,.3,.0,'FFE9B0','8A4A3A');[box(C_('8A4A3A'),(x-a-.2,yy-.07,h),(x+a+.2,yy+.07,h+.3)) for yy in(y-b,y+b)];[quad(C_(['E8504A','FFF2D8','3E8AA8'][i%3]),[(x-a+i*2*a/9,y-b-1.6,2.6),(x-a+(i+1)*2*a/9,y-b-1.6,2.6),(x-a+(i+1)*2*a/9,y-b,3.5),(x-a+i*2*a/9,y-b,3.5)]) for i in range(9)]
    else:   # twin flats joined by a bridge of washing
        for s in(-1,1):h=g.uniform(13,24);X=x+s*a*.58;p=a*.36;walls(fk+s,X-p,y-b,X+p,y+b,0,h);box(C_('F2E2D0'),(X-p-.15,y-b-.15,h),(X+p+.15,y+b+.15,h+.4));rooftop(w,2*p,2*b,h+.4,k+s*3+4,X-p,y-b)
        [(wire(C_('D8D0F0'),(x-a*.22,y+v*b,z),(x+a*.22,y+v*b,z+.3),.25,.02,8),[quad(C_(['FFFFFF','FF8AB0','8AD0F0','FFD86A'][(i+int(z))%4]),[(x-a*.18+i*a*.13,y+v*b,z-1.),(x-a*.08+i*a*.13,y+v*b,z-1.),(x-a*.08+i*a*.13,y+v*b,z-.05),(x-a*.18+i*a*.13,y+v*b,z-.05)]) for i in range(3)]) for z in(5,8,11) for v in(-.8,0)]
_T={}
def tl_(i):
    i%=5;c=[('3E6E9A','5E8EBA'),('A84A4A','C86A5A'),('4A8A7A','6AAA9A'),('6A5A9A','8A7ABA'),('C88A4A','E0A86A')][i]
    if i not in _T:_T[i]=tiles(i,*c)
    return T_(_T[i],'FFFFFF',0)
def town(w,g,SG=None,MU=None):   # everything past the street
    asp=C_('3A3E78');quad(asp,[(-160,-60,-.03),(160,-60,-.03),(160,84,-.03),(-160,84,-.03)]);quad(asp,[(-160,95,-.03),(160,95,-.03),(160,260,-.03),(-160,260,-.03)])
    # the canal, with red bridges and lantern boats
    quad(C_('2A5AA8',-2.),[(-160,84,0),(160,84,0),(160,95,0),(-160,95,0)]);[box(C_('B8A8C8'),(-160,y,0),(160,y+.6,1.)) for y in(83.6,95)]
    for x in(-45.5,-19.5,19.5,45.5):
        P_=[(x,83+u*13.4,.6+2.6*math.sin(math.pi*u)) for u in np.linspace(0,1,9)];[box(C_('D8404A'),(x-1.7,p[1]-.1,p[2]-.2),(x+1.7,q[1]+.1,q[2]+.05)) for p,q in zip(P_[:-1],P_[1:])];[pipe(C_('E8505A'),[(x+s*1.7,p[1],p[2]+1.1) for p in P_],.12,6,2) for s in(-1,1)];[ball(C_('FFD27A',3.),(x+s*1.7,p[1],p[2]+1.45),.26,n=6) for s in(-1,1) for p in P_[::2]]
    for x,y in((-31,88.6),(-9,91),(10,87.5),(30,91.5),(-58,90),(58,88)):ball(C_('8A4A3A'),(x,y,.35),1.0,(2.6,.9,.6),9);box(C_('FFD98A',1.8),(x-1.2,y-.5,.7),(x+1.2,y+.5,1.5));kroof(tl_(1),x-1.3,x+1.3,y-.55,y+.55,1.5,.7,.2,.3);[ball(C_('FF6A4A',2.6),(x+s*1.9,y,1.4),.24,n=6) for s in(-1,1)]
    # the wheel at the fair
    X,Y,Z,R=-40,108,24,17.;[pipe(C_(c,2.2),[(X+q*math.cos(t),Y,Z+q*math.sin(t)) for t in np.linspace(0,6.2832,25)],.22,6,2) for q,c in((R,'FF9AC0'),(R*.62,'8AEAF0'))];[pipe(C_('E8E0F8'),[(X,Y,Z),(X+R*math.cos(t),Y,Z+R*math.sin(t))],.10,5,1) for t in np.arange(0,6.28,.3927)];ball(C_('FFD23E',2.),(X,Y,Z),1.3,n=9);[pipe(C_('D8C8F0'),[(X,Y+s,Z),(X+u*9,Y+s*2.4,0)],.35,7,1) for s in(-1,1) for u in(-1,1)]
    for i,t in enumerate(np.arange(0,6.28,.3927)):p=(X+R*math.cos(t),Y-.2,Z+R*math.sin(t)-1.4);ball(C_(['FF5A6A','FFD25A','5AC8E8','8AE09A'][i%4]),p,1.15,(1,.9,1),8);box(C_('FFF2C8',2.),(p[0]-.8,p[1]-1.08,p[2]-.1),(p[0]+.8,p[1]-.9,p[2]+.55))
    # plots
    n=0
    for i in range(-11,12):
        for j in range(-3,18):
            x,y=i*13+g.uniform(-.7,.7),j*12.5+g.uniform(-.7,.7)+3;n+=1
            if abs(x)<25 and y<62 or abs(x)<11 or abs(y-4)<9 or 76<y<102 and abs(x)<200 and 77<y<101 or (abs(x+40)<17 and 100<y<116):continue
            S=None
            if abs(x)<34 and 62<y<76:S=[0,8,4,7,9][n%5]
            elif abs(x)<34 and 101<y<116:S=[5,4,8,0,10][n%5]
            if (i,j)==(2,8):S=6;n=9999
            cell(w,n,x,y,g.uniform(4.5,5.3),g.uniform(4.2,5.0),0,SG,S)
    # the streets between: warm lamps, crossings
    for i in range(-11,12):
        for y in np.arange(-34,220,7.):
            x=i*13+6.5
            if abs(x)<25 and y<62 or 82<y<97:continue
            ball(C_('FFD08A',3.),(x+1.1*(1 if int(y)%2 else -1),y,3.4),.24,n=5);quad(C_('8A6A8A'),[(x-1.2,y-1.6,-.01),(x+1.2,y-1.6,-.01),(x+1.2,y+1.6,-.01),(x-1.2,y+1.6,-.01)])
def shape(P,y,c,g=0.):q=np.array(P,float);n=len(q);mesh_(C_(c,g),[(a,y,b) for a,b in P],[[0,i,i+1,i+1] for i in range(1,n-1)])
def skyline(y,x0,x1,seed,cols,lit='FFE6B0',hi=(10,34),dens=.16,dk=None,gap=.0):   # towers, domes, gables, chimneys, cranes: nothing twice in a row
    g=RG(seed);x=x0;last=-1;tr=np.linspace(0,1,9)
    while x<x1:
        w_=g.uniform(4.5,11);h=g.uniform(*hi);m=int(g.integers(9));m=(m+1)%9 if m==last else m;last=m;c=cols[int(g.integers(len(cols)))];yy=y+g.uniform(0,9);X0,X1=x,x+w_;cx=(X0+X1)/2;q=lambda a,b,z0,z1,cl=c,d=0.,gl=0.:quad(C_(cl,gl),[(a,yy-d,z0),(b,yy-d,z0),(b,yy-d,z1),(a,yy-d,z1)])
        if m==0:q(X0,X1,0,h);q(X0+w_*.2,X1-w_*.2,h,h+3);pipe(C_(c),[(cx,yy,h+3),(cx,yy,h+9)],.12,5,1)
        elif m==1:q(X0,X1,0,h);shape([(X0-.6,h),(X1+.6,h),(cx,h+w_*.55)],yy,c)
        elif m==2:q(X0,X1,0,h);shape([(cx+w_*.5*math.cos(a),h+w_*.42*math.sin(a)) for a in np.linspace(0,math.pi,11)],yy,c);pipe(C_(c),[(cx,yy,h+w_*.4),(cx,yy,h+w_*.4+4)],.12,5,1)
        elif m==3:z=0;[(q(cx-w_*.5*r,cx+w_*.5*r,h*a,h*b)) for r,a,b in((1,0,.5),(.74,.5,.78),(.46,.78,1.))];shape([(cx-w_*.2,h),(cx+w_*.2,h),(cx,h+6)],yy,c)
        elif m==4:q(X0,X1,0,h*.55);q(X1-w_*.32,X1-w_*.12,h*.5,h*1.25);q(X1-w_*.36,X1-w_*.08,h*1.25,h*1.25+.8);shape([(X0-.5,h*.55),(X1+.3,h*.55),(X1-w_*.3,h*.55+2.4),(X0+w_*.25,h*.55+2.4)],yy,c)
        elif m==5:shape([(X0,0),(X1,0),(X1,h+w_*.7),(X0,h)],yy,c)
        elif m==6:   # crane
            q(X0,X1,0,h*.6);[q(X0+w_*.15,X0+w_*.15+.35,h*.6,h*1.4)];pipe(C_(c),[(X0-2,yy,h*1.35),(X1+4,yy,h*1.4)],.16,5,1);pipe(C_(c),[(X0+w_*.15,yy,h*1.55),(X1+3.6,yy,h*1.4)],.07,5,1);pipe(C_(c),[(X1+2,yy,h*1.4),(X1+2,yy,h*1.05)],.05,5,1)
        elif m==7:   # pagoda
            z=0
            for i in range(5):r=w_*(.5-.06*i);q(cx-r*.7,cx+r*.7,z,z+h/6);shape([(cx-r*1.15,z+h/6+.5),(cx-r*.8,z+h/6),(cx+r*.8,z+h/6),(cx+r*1.15,z+h/6+.5),(cx+r*.6,z+h/6+1.2),(cx-r*.6,z+h/6+1.2)],yy,c);z+=h/6+1.
            pipe(C_(c),[(cx,yy,z),(cx,yy,z+4)],.14,5,1)
        else:q(X0,X1,0,h);q(X0+w_*.15,X0+w_*.4,h+1.,h+3.6);shape([(X0+w_*.1,h+3.6),(X0+w_*.45,h+3.6),(X0+w_*.275,h+5.)],yy,c);[q(X0+w_*z,X0+w_*z+.25,h,h+1.1) for z in(.17,.36)]
        T=h*(.55 if m in(4,6) else 1.) if m!=7 else 0;nx=max(1,int((w_-1)/1.5))
        for i in range(nx):
            for z in np.arange(1.6,T-1.6,2.3):
                r=g.random()
                if m==3 and (z>T*.46 or 0):continue
                if r<dens:q(X0+.7+i*1.5,X0+1.5+i*1.5,z,z+1.2,lit,.05,1.5)
                elif dk and r<.62:q(X0+.7+i*1.5,X0+1.5+i*1.5,z,z+1.2,dk,.05)
        x+=w_+gap*g.random()+.3
# ------------------------------------------------------------------ fronts for a street in daylight
DAY=('9AC8E8','B8DCF0','7AB0D8')
def day(n,st,wl,tr,ac):   # windows by day, people leaning out of some of them.  2 x 2
    g=RG(n)
    def f(c):
        for j in range(2):
            for i in range(2):
                x,y=i*150,j*150;o=g.random();a='4A3E5E'
                def W(X,Y,w_,h_,r=0):
                    rr(c,X-7,Y-7,w_+14,h_+14,tr,r+5 if r else 0,4,a);rr(c,X,Y,w_,h_,DAY[g.integers(3)],r,4,a);c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X+2,Y+2,w_-4,h_-4),r,r));c.drawPath(poly([(X,Y+h_*.75),(X+w_*.75,Y),(X+w_,Y),(X,Y+h_)]),fillp('FFFFFF',.35))
                    if o<.42:   # somebody waving
                        c.drawRect(skia.Rect.MakeXYWH(X,Y,w_,h_),fillp('5A4A6A'));sk=['F2C8A0','C88A60','8A5A40'][g.integers(3)];sh=['E8506A','F2C04A','4AA0C8','6AB87A'][g.integers(4)];q=X+w_*.45;c.drawPath(ell(q,Y+h_*1.02,w_*.34,h_*.36),fillp(sh));c.drawPath(spline([(q+w_*.2,Y+h_*.82),(q+w_*.38,Y+h_*.55),(q+w_*.30,Y+h_*.25)],False),strk(sk,12));c.drawCircle(q,Y+h_*.45,h_*.17,fillp(sk));c.drawPath(ell(q,Y+h_*.34,h_*.19,h_*.12),fillp(['3A2A3A','8A4A2A','E8E0E8'][g.integers(3)]));c.drawPath(spline([(q-8,Y+h_*.49),(q,Y+h_*.55),(q+8,Y+h_*.49)],False),strk('4A2A3A',3.4));[c.drawCircle(q+s*6,Y+h_*.43,2.4,fillp('2A1A2A')) for s in(-1,1)]
                    elif o<.74:[c.drawPath(spline([(X+(0 if s<0 else w_),Y),(X+w_/2+s*w_*.10,Y),(X+w_/2+s*w_*.38,Y+h_),(X+(0 if s<0 else w_),Y+h_)]),fillp(ac,.9)) for s in(-1,1)]
                    c.restore();rr(c,X,Y,w_,h_,'FFFFFF',r,0) if 0 else None
                    if o>=.42:c.drawLine(X+w_/2,Y,X+w_/2,Y+h_,strk(tr,6));c.drawLine(X,Y+h_*.45,X+w_,Y+h_*.45,strk(tr,6))
                if st==0:W(x+42,y+30,66,86,33)
                elif st==1:W(x+38,y+34,74,76);[rr(c,x+s,y+28,22,88,ac,3,4,a) for s in(8,120)]
                elif st==2:W(x+30,y+24,90,96)
                elif st==3:W(x+44,y+22,62,100);c.drawPath(poly([(x+34,y+18),(x+75,y+0),(x+116,y+18)]),fillp(tr))
                elif st==4:W(x+35,y+35,80,80,40)
                rr(c,x+26,y+122,98,13,'A8603E',2,4,a);[c.drawCircle(x+34+q*12,y+119-(q%2)*4,8,fillp(['FF7A9A','FFD25A','FFFFFF','FF9A5A'][(q+i+j+n)%4])) for q in range(8)]
    return tex(f'dy{n}',300,300,f,wl)
def shopday(k):   # the ground floor
    nm,bg,ac=[('パン','F2C87A','C8603A'),('花','F2A8C0','3E9A6A'),('おもちゃ','6AC0E0','F2C04A'),('本','5A8A6A','F2E2C0'),('床屋','F6F2F0','D8404A'),('お茶','8AB87A','6A4A3A'),('時計','6A6AA8','F2D27A'),('ケーキ','F2B8D8','B84A7A')][k%8]
    def f(c):
        g=RG(k);a='4A3E5E';c.drawRect(skia.Rect.MakeWH(400,220),fillp(ac));rr(c,14,14,240,176,DAY[1],0,6,a);rr(c,274,14,110,206,bg,0,6,a);rr(c,290,34,78,100,DAY[0],0,5,a);c.drawCircle(284,130,7,fillp('F2D27A'));[rr(c,18,y,232,6,'FFF6E8',0,2,a) for y in(76,132)]
        for y0 in(74,130,188):
            for i in range(7):
                x=36+i*32;q=['E8506A','F2C04A','4AA0C8','6AB87A','F2A86A','B87AC8'][int(g.integers(6))]
                if k%8==1:c.drawLine(x,y0,x,y0-22,strk('3E8A5A',4));[c.drawCircle(x+7*math.cos(t),y0-28+7*math.sin(t),6,fillp(q)) for t in np.arange(0,6.28,1.25)];c.drawCircle(x,y0-28,5,fillp('FFE9A0'))
                elif k%8 in(3,):[rr(c,x-13+p*9,y0-36+p*3,8,36-p*3,['E8506A','F2C04A','4AA0C8','6AB87A'][int(g.integers(4))],0,2,a) for p in range(3)]
                elif k%8==6:c.drawCircle(x,y0-17,13,fillp('FFFFFF'));c.drawCircle(x,y0-17,13,strk(q,5));c.drawLine(x,y0-17,x,y0-26,strk(a,2.6));c.drawLine(x,y0-17,x+6,y0-15,strk(a,2.6))
                elif k%8 in(0,7):c.drawPath(ell(x,y0-11,14,11),fillp('E0A05A' if k%8==0 else q));c.drawPath(ell(x-3,y0-15,7,4),fillp('FFFFFF',.6))
                else:rr(c,x-10,y0-26,20,26,q,5,2.6,a);c.drawCircle(x,y0-31,6,fillp(q))
    return tex(f'sd{k%8}',400,220,f),nm,bg,ac
def house(w,k,L):   # eight kinds of front
    m=k%8;g=RG(700+k);a='4A3E5E';sh,nm,bg,ac=shopday(k*3+1);fl=[3,2,3,3,2,4,1,2][m];H0=3.5;H=H0+fl*2.9;wl=['F6E6C8','FFF4E6','F29A7E','C8624E','7CC4BC','F2CC6A','A8764E','F6B4C8'][m];tr=['D8A850','8A5236','FFF4E6','FFF4E6','3E5E92','FFFFFF','6A4232','FFFFFF'][m];cu=['C8364A','3E9A6A','4AA0C8','F2C86A','F2A03E','D85A6A','3E5E92','8A5AB8'][m];st=[0,1,3,3,2,0,2,1][m]
    t=day(40+m,st,wl,tr,cu);nx=max(1,round(L/2.3));box(T_('brick',wl,0,2.1) if m==3 else C_(wl),(0,.02,0),(L,9,H));quad(T_(t),[(0,0,H0),(L,0,H0),(L,0,H),(0,0,H)],[(0,0),(nx/2,0),(nx/2,fl/2),(0,fl/2)])
    quad(T_(sh),[(.15,-.03,.05),(L-.15,-.03,.05),(L-.15,-.03,2.75),(.15,-.03,2.75)]);box(C_(ac),(0,-.30,2.75),(L,.05,3.5));T2=tex(f'nm{k*3%24}',200,50,lambda c:words(c,nm,100,25,36,'FFFFFF' if ac not in('F2E2C0','F2C04A','F2D27A') else a),ac);card(T_(T2),(L/2,-.33,3.12),min(L-.4,3.),.72)
    if m!=6:n=max(5,int(L/.5));c2=[('E8505A','FFF6E8'),('3E9A6A','FFF6E8'),('F2B03E','FFF6E8'),('4A7AB8','FFF6E8')][k%4];[(quad(C_(c2[i%2]),[(L*i/n,-1.25,2.35),(L*(i+1)/n,-1.25,2.35),(L*(i+1)/n,-.05,2.95),(L*i/n,-.05,2.95)]),quad(C_(c2[i%2]),[(L*i/n,-1.26,2.1),(L*(i+1)/n,-1.26,2.1),(L*(i+1)/n,-1.25,2.35),(L*i/n,-1.25,2.35)])) for i in range(n)]
    [box(C_(tr),(-.02,-.10,z-.10),(L+.02,.05,z+.08)) for z in np.arange(H0+2.9,H-.1,2.9)]
    if m==0:   # the theatre
        [cyl(C_('FFFFFF'),(x,-.45,3.5),.24,H-3.5,.2,12) for x in(.35,L-.35)];box(C_('F2D27A'),(-.2,-.9,H),(L+.2,9,H+.5));c0=L/2;P_=[(c0+L*.44*math.cos(q),-.3,H+.5+L*.26*math.sin(q)) for q in np.linspace(0,math.pi,13)];mesh_(C_('C8364A'),[(c0,-.3,H+.5)]+P_,[[0,i+1,i+2,i+2] for i in range(12)]);pipe(C_('F2D27A'),P_,.15,7,2);[ball(C_('FFF2C0',2.),p,.13,n=6) for p in P_];ball(C_('FFF6E8'),(c0-.45,-.42,H+.5+L*.11),.42,(1,.3,1.2),9);ball(C_('F2D27A'),(c0+.45,-.42,H+.45+L*.11),.42,(1,.3,1.2),9)
    elif m==1:   # timbered, steep red roof
        [obox(C_(tr),(x,-.04,H0+1.45+f*2.9),(.14,.08,3.),0,0,an) for f in range(fl) for x,an in((.12,0),(L-.12,0))];q=H+L*.62;mesh_(C_('FFF4E6'),[(0,0,H),(L,0,H),(L/2,0,q)],[[0,1,2,2]]);[mesh_(tl_(1),[(e,-.7,H-.35),(e,9,H-.35),(L/2,9,q+.12),(L/2,-.7,q+.12)],[[0,1,2,3]],None,np.array([(0,0),(5,0),(5,2),(0,2)])) for e in(-.55,L+.55)];[pipe(C_(tr),[(e,-.72,H-.35),(L/2,-.72,q+.12)],.12,6,1) for e in(-.55,L+.55)];box(C_(tr),(.3,-.05,H-.05),(L-.3,.02,H+.12));turned(lambda:(cyl(C_(tr),(0,0,0),.62,.06,n=16),cyl(C_('B8DCF0'),(0,0,.06),.48,.03,n=16)),Rz(0,90),(L/2,0,H+L*.22));box(C_('B85A4A'),(L*.74,3,H),(L*.74+.7,3.7,q+.6))
    elif m==2:   # a round bay and a copper dome
        r=L*.26;cyl(C_(wl),(L/2,0,3.5),r,H-3.5+.8,n=20);[box(C_('FFF4E6'),(L/2+r*math.cos(q)-.34,r*math.sin(q)-.12-.02,z),(L/2+r*math.cos(q)+.34,r*math.sin(q)+.02,z+1.75)) or box(C_('9AC8E8'),(L/2+r*math.cos(q)-.26,r*math.sin(q)-.16,z+.1),(L/2+r*math.cos(q)+.26,r*math.sin(q)-.1,z+1.65)) for q in(-1.57-.62,-1.57,-1.57+.62) for z in np.arange(4.1,H-1,2.9)];cyl(C_('FFF4E6'),(L/2,0,H+.7),r+.25,.3,n=20);ball(C_('5AB89A'),(L/2,0,H+1.),r*1.02,(1,1,1.1),12);cyl(C_('F2D27A'),(L/2,0,H+r*1.1+.9),.2,1.5,.02,8);box(C_('FFF4E6'),(-.1,-.15,H),(L+.1,9,H+.4));box(C_('5A7AA8'),(.1,.6,H+.4),(L-.1,9,H+1.3))
    elif m==3:   # stepped brick gable
        n=4
        for i in range(n):e=L*.5*i/n*.92;box(T_('brick',wl,0,2.1),(e,0,H+i*.62),(L-e,.6,H+(i+1)*.62));box(C_('FFF4E6'),(e-.08,-.08,H+(i+1)*.62-.06),(L-e+.08,.68,H+(i+1)*.62+.08))
        quad(C_('9AC8E8'),[(L/2-.4,-.02,H+.4),(L/2+.4,-.02,H+.4),(L/2+.4,-.02,H+1.5),(L/2-.4,-.02,H+1.5)]);kroof(tl_(0),0,L,.6,9,H,1.9,.1,0);pipe(C_('3E3A5E'),[(L*.8,0,5.4),(L*.8,-1.3,5.5)],.05,6,1);card(T_(tex(f'sg{k%8}',80,80,lambda c:(c.drawCircle(40,40,36,fillp(bg)),c.drawCircle(40,40,36,strk(a,5)),words(c,nm[0],40,40,40,a)),wl if 0 else bg),'FFFFFF'),(L*.8,-1.0,4.9),.9,.9,-90)
    elif m==4:   # slate roof with little windows in it
        V=[(0,-.15,H),(L,-.15,H),(L-.5,1.6,H+2.7),(.5,1.6,H+2.7),(L-.5,8,H+2.7),(.5,8,H+2.7)];mesh_(tl_(3),V[:4],[[0,1,2,3]],None,np.array([(0,0),(3,0),(3,1.5),(0,1.5)]));mesh_(C_('6A5A9A'),[V[3],V[2],V[4],V[5]],[[0,1,2,3]]);box(C_('FFFFFF'),(-.15,-.4,H-.1),(L+.15,.1,H+.16))
        for x in(np.linspace(L*.25,L*.75,2) if L>4.5 else [L/2]):box(C_('FFF4E6'),(x-.55,-.05,H+.4),(x+.55,1.6,H+1.75));quad(C_('9AC8E8'),[(x-.36,-.08,H+.55),(x+.36,-.08,H+.55),(x+.36,-.08,H+1.6),(x-.36,-.08,H+1.6)]);mesh_(C_('3E5E92'),[(x-.75,-.2,H+1.7),(x+.75,-.2,H+1.7),(x,-.2,H+2.4),(x-.75,1.6,H+1.7),(x+.75,1.6,H+1.7),(x,1.6,H+2.4)],[[0,1,2,2],[0,2,5,3],[1,4,5,2]])
        [pipe(C_('3E5E92'),[(x,-.8,H0+.95),(x,-.8,H0+.1)],.02,4,1) for x in np.arange(.5,L-.4,.28)];pipe(C_('3E5E92'),[(.4,-.8,H0+.95),(L-.4,-.8,H0+.95)],.05,6,1);box(C_('FFFFFF'),(.3,-.9,H0-.05),(L-.3,0,H0+.08));[ball(C_(['FF7A9A','FFD25A','FFFFFF'][q%3]),(.6+q*.45,-.95,H0+.92),.2,n=6) for q in range(int((L-1)/.45))]
    elif m==5:   # the clock tower
        c0=L/2;r=min(L*.36,1.9);box(C_('F8DC92'),(c0-r,-.35,H),(c0+r,2*r-.35,H+4.4));box(C_('FFFFFF'),(c0-r-.2,-.55,H+4.3),(c0+r+.2,2*r-.15,H+4.7));q=H+4.7;[mesh_(C_(c),v,[[0,1,2,2]]) for c,v in(('D85A6A',[(c0-r-.3,-.65,q),(c0+r+.3,-.65,q),(c0,r-.35,q+4)]),('B8485A',[(c0+r+.3,-.65,q),(c0+r+.3,2*r,q),(c0,r-.35,q+4)]),('B8485A',[(c0-r-.3,2*r,q),(c0-r-.3,-.65,q),(c0,r-.35,q+4)]))];turned(lambda:(cyl(C_('F2D27A'),(0,0,0),1.25,.08,n=20),cyl(C_('FFFFFF'),(0,0,.08),1.06,.04,n=20),box(C_(a),(-.05,-.05,.13),(.05,.82,.17)),box(C_(a),(-.05,-.05,.13),(.6,.05,.17))),Rz(0,90),(c0,-.36,H+2.4));box(C_('FFFFFF'),(-.15,-.2,H),(L+.15,9,H+.35));ball(C_('F2D27A'),(c0,r-.35,q+4.1),.22,n=7)
    elif m==6:   # the old tea house
        kroof(tl_(0),0,L,-.3,8.5,H,2.3,.9,.34,'F2E2D0');V=[(-.4,-1.6,3.35),(L+.4,-1.6,3.35),(L+.4,0,4.2),(-.4,0,4.2)];mesh_(tl_(0),V,[[0,1,2,3]],None,np.array([(0,0),(3,0),(3,1),(0,1)]));[quad(C_('3E5E92'),[(.4+i*(L-.8)/4+.04,-.5,1.7),(.4+(i+1)*(L-.8)/4-.04,-.5,1.7),(.4+(i+1)*(L-.8)/4-.04,-.5,2.7),(.4+i*(L-.8)/4+.04,-.5,2.7)]) for i in range(4)];[lantern((x,-1.3,2.75),.26,'E8504A',1.25,g=1.3,string=.3) for x in(.3,L-.3)]
    else:   # pink, a balcony, balloons
        box(C_('FFFFFF'),(-.15,-.35,H-.1),(L+.15,9,H+.35));P_=[(L*u,-.2,H+.35+.9*abs(math.sin(u*math.pi*2.5))) for u in np.linspace(0,1,21)];mesh_(C_('F6B4C8'),P_+[(p[0],-.2,H+.3) for p in P_],[[i,i+1,22+i,21+i] for i in range(20)]);pipe(C_('FFFFFF'),P_,.09,6,1);box(C_('FFFFFF'),(L*.18,-1.1,H0-.05),(L*.82,0,H0+.12));[pipe(C_('FFFFFF'),[(x,-1.05,H0),(x,-1.05,H0+.95)],.04,5,1) for x in np.linspace(L*.2,L*.8,8)];pipe(C_('FFFFFF'),[(L*.18,-1.05,H0+.95),(L*.82,-1.05,H0+.95)],.06,6,1);B0=np.array((L*.8,-1.1,H0+.9));[(ball(C_(c),B0+np.array(p),.36,(1,1,1.18),9),pipe(C_('FFFFFF'),[B0,B0+np.array(p)*.9],.012,4,1)) for c,p in(('E8505A',(0,-.1,1.9)),('F2C04A',(.45,-.2,1.6)),('5AB0D8',(-.42,-.1,1.55)),('8A6AC8',(.2,-.3,1.25)))]
