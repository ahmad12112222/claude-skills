"""The other side of the city, for WHAT IF THE WHOLE CITY WAS HUNTING YOU.  Every legend's street has bent itself round its legend."""
from world import *
RG=lambda s:np.random.default_rng(s)
def shoji(n,cl,sil=0):   # paper windows; now and then somebody's watching
    def f(c):
        c.drawRect(skia.Rect.MakeWH(200,200),fillp(cl))
        if sil==1:c.drawCircle(100,120,42,fillp('3A1430'));c.drawPath(poly([(40,200),(62,158),(138,158),(160,200)]),fillp('3A1430'));[c.drawCircle(100+s*17,116,6,fillp('FFF6C0')) for s in(-1,1)]
        if sil==2:[(c.drawPath(ell(x,y,17,11),fillp('FFFFFF')),c.drawPath(ell(x,y,17,11),strk('3A1430',3)),c.drawCircle(x,y,6,fillp('3A1430'))) for x,y in((50,60),(140,50),(96,110),(44,150),(152,148))]
        for x in range(0,201,50):c.drawLine(x,0,x,200,strk('4A2238',7))
        for y in range(0,201,40):c.drawLine(0,y,200,y,strk('4A2238',5))
        c.drawRect(skia.Rect.MakeWH(200,200),strk('4A2238',16))
    return tex(n,200,200,f)
def sign(n,s,bg,cl,vert=True):
    L=len(s);w,h=(100,100*L*1.02+30) if vert else (100*L+30,130)
    return tex(n,w,h,lambda c:(c.drawRoundRect(skia.Rect.MakeLTRB(5,5,w-5,h-5),10,10,strk(cl,5)),words(c,s,w/2,62 if vert else h/2,84,cl,vert=vert)),bg),w/h
@world
def lane(w):   # LANTERN LANE.  Houses lean in to listen
    g=RG(5);w.sky=('FF6A8A','5A2AA8','140E4A');w.cloud=('8A3AB0',.9);w.moon=((.02,1,.52),.17,'FFE9B8');w.shade,w.light=(.52,.42,.92),(.80,.72,1.18);w.sun=(.3,-.7,.6);w.fog=(16,70,.75,'5A2A9A');w.mist=(.0,1.5,1.3,.55,'C86AC8');w.fig=((.98,.90,1.04),(.66,.56,1.06))
    P=[shoji('sj0','FFD27A'),shoji('sj1','FFB45A',1),shoji('sj2','FFE0A0',2),shoji('sj3','FF9A6A',1)];S=[sign('s0','ラーメン','D8203A','FFF2D0'),sign('s1','酒','F6E9D0','C81E3A'),sign('s2','占い','4A2AA8','8AF0FF'),sign('s3','薬','1E8A6A','E8FFD0'),sign('s4','写真','1A1A3A','FF7AC0'),sign('s5','鍵','F2A81E','2A1030')]
    quad(T_('cobble','B0A0DC',-1.,1),[(-6,-14,0),(6,-14,0),(6,60,0),(-6,60,0)],[(-2,-5),(2,-5),(2,20),(-2,20)]);W_=['2E6A7A','8A3A5A','5A3A7A','B0503E','2A4A8A','A8743A','3E7A5A','7A2A3E'];RF=['2A2A5A','4A1E4A','1E3A5A'];k=0
    for s in(-1,1):
        y=-7. if s<0 else -8.5
        while y<44:
            L=g.uniform(3.0,4.6);x=2.7+g.uniform(-.15,.25);z=0;ju=0.;fl=3+(k%3==0)
            for f in range(fl):
                h=2.7 if f==0 else g.uniform(2.0,2.5);a=x-ju;c=W_[(k*3+f*2)%8];ya,yb=y+g.uniform(0,.2),y+L-g.uniform(.05,.25);tl=g.uniform(-2.5,2.5) if f else 0
                def room():
                    box(T_('wood',c,0,1.6),(0,-(yb-ya)/2,0),(s*5,(yb-ya)/2,h));X=-s*.03;m=max(1,int((yb-ya)/1.5))
                    for q in np.arange(-(yb-ya)/2,(yb-ya)/2+.01,(yb-ya)/m):box(C_('2A1430'),(-s*.09,q-.07,0),(s*.02,q+.07,h))
                    for zz in(.0,h-.14):box(C_('2A1430'),(-s*.10,-(yb-ya)/2,zz),(0,(yb-ya)/2,zz+.16))
                    if f:
                        for i in range(m):
                            cy=-(yb-ya)/2+(i+.5)*(yb-ya)/m;ww=.52;lit=g.random()<.72;p=[(X*2,cy+s*ww,.55),(X*2,cy-s*ww,.55),(X*2,cy-s*ww,h-.45),(X*2,cy+s*ww,h-.45)];quad(T_(P[g.choice([0,0,0,1,1,2,3])],'FFFFFF' if lit else '4A4A8A',2. if lit else 0),p[::-1] if 0 else p)
                            if g.random()<.4:box(C_('3A1A3A'),(-s*.42,cy-.62,.32),(0,cy+.62,.40));[box(C_('5A2A4A'),(-s*.42,cy+e-.02,.40),(-s*.38,cy+e+.02,.86)) for e in np.linspace(-.6,.6,7)];box(C_('5A2A4A'),(-s*.44,cy-.64,.84),(-s*.36,cy+.64,.90))
                turned(room,Rz(0,tl,0),(s*a,(ya+yb)/2,z));z+=h
                if f==0:   # shop front: warm mouth, cloth over the door
                    m=(ya+yb)/2;quad(C_('FFB85A',2.),[(s*(a-.04),ya+.4,.1),(s*(a-.04),yb-.4,.1),(s*(a-.04),yb-.4,2.2),(s*(a-.04),ya+.4,2.2)]);[box(C_('4A2238'),(s*(a-.12),q-.05,.05),(s*a,q+.05,2.3)) for q in np.linspace(ya+.4,yb-.4,5)];nc=['D8203A','2A5AB8','2A8A6A','E8902A'][k%4]
                    for i in range(5):q=ya+.45+i*(yb-ya-.9)/5;d=(yb-ya-.9)/5-.05;b=.10*math.sin(i*2+k);quad(C_(nc),[(s*(a-.20),q,2.25),(s*(a-.20),q+d,2.25),(s*(a-.20-abs(b)-.1),q+d,1.45+b),(s*(a-.20-abs(b)-.1),q,1.45+b)]);cy=q+d/2;quad(C_('FFF2D8'),[(s*(a-.30),cy-.12,1.75),(s*(a-.30),cy+.12,1.75),(s*(a-.29),cy+.12,1.98),(s*(a-.29),cy-.12,1.98)])
                    w.lamp((s*(a-.9),m,1.3),'FF9A3A',4.2);sx,asp=S[(k*5)%6];hh=min(2.6,.62/asp);yy=ya+.35;card(T_(sx,'FFFFFF',2.4),(s*(a-.62),yy-.05,3.0+hh/2),hh*asp,hh);box(C_('2A1430'),(s*(a-.62)-hh*asp/2-.05,yy-.04,2.95),(s*(a-.62)+hh*asp/2+.05,yy+.12,3.05+hh));pipe(C_('2A1430'),[(s*(a-.6),yy+.05,3.1+hh),(s*(a+.2),yy+.05,3.1+hh)],.03,6);w.lamp((s*(a-1.0),yy-.7,3.4),['FF4A5A','FFD0A0','8A5AFF','5AE8A0','FF6AC8','FFC04A'][(k*5)%6],3.2)
                # eaves: tiles curling up at the ends
                rf=C_(RF[k%3]);n=9;o_=.75+.12*f;V=[];ed=np.linspace(ya-.25,yb+.25,n);cu=.34*np.abs(np.linspace(-1,1,n))**3
                for i in range(n):V+=[(s*(a+.5),ed[i],z+.36+cu[i]*.6),(s*(a-o_),ed[i],z-.14+cu[i]),(s*(a-o_),ed[i],z-.26+cu[i])]
                mesh_(rf,V,[[3*i+a_,3*i+3+a_,3*i+4+a_,3*i+1+a_] for i in range(n-1) for a_ in(0,1)])
                for i in range(n):pipe(rf,[(s*(a+.4),ed[i],z+.36+cu[i]*.6),(s*(a-o_-.02),ed[i],z-.13+cu[i])],.045,7,3)
                if f==fl-1:obox(rf,(s*(a+2.2),(ya+yb)/2,z+.9),(5,yb-ya+.4,.2),0,0,-s*24)
                for q in np.linspace(ya+.3,yb-.3,3 if f==0 else 2):
                    if g.random()<.85:r=g.uniform(.13,.22);lantern((s*(a-o_+.05),q,z-.62),r,['FF5A3A','FF8A3A','FFC25A','FF4A5A'][g.integers(4)],1.25,string=.22)
                ju+=g.uniform(.12,.34)
            k+=1;y+=L
    for i in range(13):   # strings across
        y=.5+i*2.5;z=5.0+.8*math.sin(i*1.9)+i*.05;a=(-2.6,y+g.uniform(-1,1),z);b=(2.6,y+g.uniform(-1,1),z+g.uniform(-.6,.6));wire(C_('1A0E2A'),a,b,.6,.012)
        for u in(.18,.38,.62,.82):p=np.array(a)*(1-u)+np.array(b)*u;p[2]-=.6*4*u*(1-u)+.34;lantern(p,.19+.05*(i%2),['FF5A3A','FFB04A','FF4A6A','FFE09A'][(i+int(u*9))%4],1.2,string=.12)
        if i%2:w.lamp((0,y,z-1.2),'FF7A3A',5.)
    # drinks machine
    vm=tex('vend',120,190,lambda c:(c.drawRoundRect(skia.Rect.MakeLTRB(8,8,112,120),5,5,fillp('EAF8FF')),[(c.drawRoundRect(skia.Rect.MakeXYWH(14+i*16.5,14+j*35,11,24),3,3,fillp(['E8304A','2AB87A','F2A81E','3A7AE8','8A4AD8','FF7AB0'][(i*2+j)%6])),c.drawRect(skia.Rect.MakeXYWH(14+i*16.5,40+j*35,11,3),fillp('4A5A8A'))) for i in range(6) for j in range(3)],c.drawRect(skia.Rect.MakeLTRB(20,150,100,176),fillp('16204A')),words(c,'？',60,135,18,'FFFFFF')),'2A6AE0')
    box(C_('1E4AB0'),(-2.35,1.3,.05),(-1.62,2.1,2.0));card(T_(vm,'FFFFFF',2.),(-1.985,1.285,1.03),.72,1.92);w.lamp((-1.9,.5,1.2),'5AB8FF',3.2)
    def gate(y,k,red='E0283A',z=0,x=0):   # red gate
        for s in(-1,1):cyl(C_(red),(x+s*2.0*k,y,z),.20*k,4.4*k,.16*k,18);cyl(C_('241430'),(x+s*2.0*k,y,z),.25*k,.5*k,.24*k,18)
        box(C_(red),(x-2.5*k,y-.14*k,z+3.4*k),(x+2.5*k,y+.14*k,z+3.68*k));n=11;V=[];X=np.linspace(-3.0,3.0,n)*k+x
        for i,xx in enumerate(X):c=.32*k*(abs(i/(n-1)*2-1)**2.4);V+=[(xx,y-.24*k,z+4.4*k+c),(xx,y-.24*k,z+4.78*k+c),(xx,y+.24*k,z+4.78*k+c),(xx,y+.24*k,z+4.4*k+c)]
        F=[[4*i+a,4*i+4+a,4*i+4+(a+1)%4,4*i+(a+1)%4] for i in range(n-1) for a in range(4)]+[[0,1,2,3],[4*n-4,4*n-3,4*n-2,4*n-1]];mesh_(C_(red),V,F);V=[(a,b,c+.40*k) if j%4 in(0,3) else (a,b,c+.16*k) for j,(a,b,c) in enumerate(V)];mesh_(C_('241430'),V,F);box(C_('F2C14E'),(x-.32*k,y-.2*k,z+3.66*k),(x+.32*k,y-.1*k,z+4.4*k))
    w.gate=gate;gate(46,1.5);[box(T_('slab','9A8AC8',0,2),(-4,48+i*.6,0),(4,49+i*.6,.28*(i+1))) for i in range(16)];gate(56,1.4,z=4.2);[lantern((s*2.4,45.5,2.2),.42,'FFC25A',1.2,string=.8) for s in(-1,1)]
@world
def washroom(w):   # BETWEEN DOORS.  Where Number Three lives.  Every door is the same door
    g=RG(9);w.sky=('0A2A4A','0A2A4A','0A2A4A');w.stars=0;w.cloud=('0A2A4A',0);w.shade,w.light=(.56,.74,.98),(.86,1.02,1.14);w.sun=(-.4,-.5,.75);w.fog=(12,64,.95,'0E3E66');w.fig=((.92,1.02,1.08),(.56,.74,1.06));w.mist=(.0,.9,.7,.5,'6AD0E8')
    def dr(open_=0):
        def f(c):
            c.drawRect(skia.Rect.MakeWH(100,210),fillp('E0283E'));[c.drawRoundRect(skia.Rect.MakeLTRB(14,a,86,b),4,4,strk('8A0E2E',5)) for a,b in((44,108),(120,196))];c.drawCircle(84,112,6,fillp('FFD86A'));c.drawCircle(50,24,14,fillp('FFF6E0'));words(c,'3',50,24,22,'2A1030',skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()))
            for i in range(5):c.drawPath(taper(resamp([(12+19*i,0),(13+19*i,30+20*(i%3))],8),[4,2,.5]),fillp('B01432'))
        return f
    d0=tex('door3',100,210,dr());r_=RG(4)
    sq=tex('sqt',400,400,lambda c:[c.drawRoundRect(skia.Rect.MakeXYWH(i*50+2,j*50+2,46,46),5,5,fillp(['FFFFFF','EAF6F6','DCEEF0','FFFFFF','C8E4E8'][r_.integers(5)])) for i in range(8) for j in range(8)],'6A9AA8')
    ti=T_(sq,'5AD0C8',0,1.4);dk=T_(sq,'3A9AB8',0,1.4);hw,ht,L=2.7,4.6,66
    quad(C_('0E4A6E',-2.),[(-hw,-10,0),(hw,-10,0),(hw,L,0),(-hw,L,0)])
    for s in(-1,1):quad(ti,[(s*hw,-10,-.5),(s*hw,L,-.5),(s*hw,L,ht),(s*hw,-10,ht)],[(0,0),(48,0),(48,3.2),(0,3.2)])
    quad(dk,[(-hw,-10,ht),(hw,-10,ht),(hw,L,ht),(-hw,L,ht)],[(0,0),(3.4,0),(3.4,48),(0,48)]);k=0
    for s in(-1,1):
        for i in range(24):
            y=-5+i*2.05+(.5 if s>0 else 0);x=s*hw;op=[0,0,75,0,0,30,0,110,0,0,52,0][(i*5+(s>0)*3)%12]
            box(C_('F6F2E8'),(x-s*.14,y-.72,-.3),(x,y-.60,2.62));box(C_('F6F2E8'),(x-s*.14,y+.60,-.3),(x,y+.72,2.62));box(C_('F6F2E8'),(x-s*.14,y-.72,2.52),(x,y+.72,2.66))
            if op:quad(C_('BFFFF6' if i%3 else 'FFF0B8',2.),[(x-s*.02,y-.6,0),(x-s*.02,y+.6,0),(x-s*.02,y+.6,2.52),(x-s*.02,y-.6,2.52)]);w.lamp((x-s*.7,y,1.4),'8AFFF0' if i%3 else 'FFD88A',4.) if i<12 else None
            a=math.radians(op);hx_=x-s*.08;p=(hx_,y+.6);q=(hx_-s*1.2*math.sin(a),y+.6-1.2*math.cos(a));m=((p[0]+q[0])/2,(p[1]+q[1])/2,1.28);ang=math.degrees(math.atan2(q[1]-p[1],q[0]-p[0]));turned(lambda:(box(C_('A81430'),(-.6,-.03,-1.2),(.6,.03,1.22)),quad(T_(d0),[(-.6,-.035,-1.2),(.6,-.035,-1.2),(.6,-.035,1.22),(-.6,-.035,1.22)]),quad(T_(d0),[(.6,.035,-1.2),(-.6,.035,-1.2),(-.6,.035,1.22),(.6,.035,1.22)])),Rz(ang),m)
    for i in range(9):   # and the ceiling has them too
        y=1+i*5.2;box(C_('F6F2E8'),(-.78,y-1.5,ht-.12),(.78,y+1.2,ht));turned(lambda:(box(C_('A81430'),(-.6,-.03,-1.2),(.6,.03,1.22)),quad(T_(d0),[(-.6,-.035,-1.2),(.6,-.035,-1.2),(.6,-.035,1.22),(-.6,-.035,1.22)])),Rz(0,[90,58,90,40,90,70,90,50,90][i]),(0,y+(0 if i%2==0 else .3),ht-.16-(0 if i%2==0 else .62)))
        for s in(-1,1):box(C_('F0FFFF',2.6),(s*1.5-.08,y-1.2,ht-.16),(s*1.5+.08,y+1.2,ht-.05));w.lamp((s*1.5,y,ht-.9),'9AF0FF',4.4) if i<6 else None
    for i in range(12):   # pipes, taps running
        y=-3+i*4.1;s=-1 if i%2 else 1;x=s*(hw-.05);cz=1.05;yy=y+1.03+(.5 if s>0 else 0)
        pipe(C_('F2C14E'),[(x,yy,3.2),(x-s*.3,yy,3.2),(x-s*.42,yy,2.95)],.055,10);pipe(C_('9AF4FF',1.),[(x-s*.42,yy,2.95),(x-s*.44,yy,1.5),(x-s*.45,yy,0)],[.04,.05,.07],8);[pipe(C_('E8FFFF',1.),[(x-s*.45+math.cos(a)*r,yy+math.sin(a)*r,.02) for a in np.linspace(0,6.28,14)],.012,4,3) for r in(.18,.34,.52)]
    for x,y,a in(() if getattr(w,'noducks',0) else ((-1.1,1.2,30),(1.5,3.4,-50),(-.4,6.0,100),(1.0,8.5,10),(-1.6,4.4,-20),(.3,11,60))):   # nobody knows where the ducks come from
        turned(lambda:(ball(C_('FFD23E'),(0,0,.08),.17,(.85,1.2,.72)),ball(C_('FFD23E'),(0,-.13,.27),.105),pipe(C_('FF7A2A'),[(0,-.20,.26),(0,-.30,.25)],[.045,.01],8),ball(C_('FFD23E'),(0,.20,.14),.06,(.7,1,1)),*[ball(C_('1A1030'),(s*.075,-.19,.30),.022) for s in(-1,1)]),Rz(a),(x,y,0),1.15)
    box(C_('F6F2E8'),(-1.9,L-6,0),(1.9,L-5.8,4.2));card(T_(d0,'FFFFFF',1.),(0,L-6.1,2.0),3.0,4.2);w.lamp((0,L-9,2),'FF5A5A',9)
@world
def station(w):   # THE LAST STATION.  The line runs out over a sea that isn't on the map
    g=RG(3);w.sky=('5AE0C8','2A6AB0','0E1450');w.cloud=('4AA8D0',.95);w.moon=((.33,1,.30),.21,'F4FFE0');w.shade,w.light=(.52,.66,1.02),(.92,1.06,1.16);w.sun=(.1,-.45,.75);w.fog=(40,240,.70,'4AB8C0');w.fig=((.92,1.0,1.06),(.56,.66,1.08))
    quad(C_('1E6A8A',-2.),[(-260,-20,0),(260,-20,0),(260,420,0),(-260,420,0)]);wd=T_('wood','C88A5A',0,1.5);pz=.55
    for i in range(46):y=-6+i*.62;box(T_('wood',['C88A5A','B87A52','D89A66'][i%3],0,1.5),(-3.6,y,pz-.12),(1.05,y+.58,pz))
    [box(C_('5A3440'),(x-.12,y-.12,-1),(x+.12,y+.12,pz-.1)) for x in(-3.4,-1.2,.85) for y in np.arange(-5,22,3)];box(C_('F2C14E'),(.60,-6,pz),(.84,22.5,pz+.012))
    pth=lambda u:np.array([2.6+0*u if u<30 else 2.6-(u-30)**2*.0052,u,.42])   # the rails, bending away
    U_=np.concatenate([np.arange(-10,30,2.),np.arange(30,190,5.)])
    for s in(-1,1):P=[pth(u) for u in U_];d=[np.array([1,0,0])]*len(P);pipe(C_('E8F4FF'),[p+np.array([s*.55,0,.10]) for p in P],.055,6,2)
    for u in np.arange(-8,170,.95 if 1 else 1):
        p=pth(u);dx=(pth(u+.5)-pth(u))*2;a=math.degrees(math.atan2(dx[1],dx[0]))-90;obox(C_('7A4A4A'),p,(1.7,.24,.12),a)
        if int(u*10)%57<10:[obox(C_('4A2E44'),p+np.array([s*.6,0,-.7]),(.14,.14,1.4),a) for s in(-1,1)]
    # shelter
    for y in(4.6,8.3,12.0):
        for x in(-3.1,-.7):cyl(C_('2A7A7A'),(x,y,pz),.09,3.0,n=12);cyl(C_('1A4A5A'),(x,y,pz),.16,.3,n=12)
        pipe(C_('2A7A7A'),[(-.7,y,pz+2.6),(-.2,y,pz+2.95),(.6,y,pz+3.02)],.06,8)
    n=9;ed=np.linspace(3.2,13.2,n);cu=.5*np.abs(np.linspace(-1,1,n))**3;V=[]
    for i in range(n):V+=[(-3.9,ed[i],pz+3.0+cu[i]),(-1.9,ed[i],pz+3.9+cu[i]*.6),(.95,ed[i],pz+3.0+cu[i]),(.95,ed[i],pz+2.86+cu[i]),(-3.9,ed[i],pz+2.86+cu[i])]
    mesh_(C_('B8304A'),V,[[5*i+a,5*i+5+a,5*i+5+(a+1)%5,5*i+(a+1)%5] for i in range(n-1) for a in range(5)]+[[0,1,2,3],[0,3,4,4]]);[pipe(C_('8A1E3E'),[(-3.9,q,pz+3.02),(-1.9,q,pz+3.92),(.95,q,pz+3.02)],.05,7,1) for q in np.linspace(3.4,13,21)]
    nm=tex('stn',300,130,lambda c:(c.drawRect(skia.Rect.MakeLTRB(0,92,300,112),fillp('2A8A8A')),c.drawPath(poly([(140,92),(160,92),(150,112)]),fillp('D8203A')),words(c,'きさらぎ' if 0 else 'おわり',150,46,58,'1A1A3A'),words(c,'THE END OF THE LINE',150,80,15,'1A1A3A',skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()))),'FFFFFF')
    for x in(-3.35,-1.75):cyl(C_('1A4A5A'),(x,2.1,pz),.05,2.0,n=10)
    box(C_('1A4A5A'),(-3.5,2.06,pz+1.05),(-1.6,2.16,pz+1.95));card(T_(nm,'FFFFFF',1.4),(-2.55,2.04,pz+1.5),1.8,.80)
    ck=tex('clock',200,200,lambda c:(c.drawCircle(100,100,96,fillp('FFF6D8')),c.drawCircle(100,100,92,strk('1A1A3A',9)),[c.drawLine(100+math.cos(a)*78,100+math.sin(a)*78,100+math.cos(a)*(66 if i%3 else 56),100+math.sin(a)*(66 if i%3 else 56),strk('1A1A3A',7)) for i,a in enumerate(np.linspace(0,6.283,13)[:-1])],c.drawLine(100,100,100,42,strk('1A1A3A',8)),c.drawLine(100,100,86,44,strk('1A1A3A',11)),c.drawLine(100,100,128,150,strk('D8203A',4))),'1A4A5A');box(C_('1A4A5A'),(-.45,3.1,pz+2.05),(.35,3.26,pz+2.85));card(T_(ck,'FFFFFF',1.6),(-.05,3.08,pz+2.45),.74,.74);pipe(C_('1A4A5A'),[(-.05,3.18,pz+2.85),(-.05,3.4,pz+3.3)],.03,6)
    for y in(2.2,7.5,12.5,18):lantern((.62,y,pz+2.35),.20,'FFD67A',1.25,string=.45);w.lamp((.4,y,pz+2.0),'FFC25A',4.6)
    for y in(5.2,9.4):box(T_('wood','E0A06A',0,1),(-3.2,y,pz+.42),(-1.5,y+.5,pz+.50));box(T_('wood','E0A06A',0,1),(-3.2,y+.48,pz+.5),(-1.5,y+.55,pz+1.0));[box(C_('1A4A5A'),(x,y+.05,pz),(x+.08,y+.45,pz+.42)) for x in(-3.1,-1.7)]
    def coach(p,a,c,tilt=0,front=0):
        def f():
            box(C_(c),(-1.0,-3.5,.35),(1.0,3.5,2.35));box(C_('F6F2E0'),(-1.02,-3.5,1.0),(1.02,3.5,1.12));V=[(x,yy,z) for yy in(-3.6,3.6) for x,z in((-1.05,2.32),(-.8,2.62),(0,2.74),(.8,2.62),(1.05,2.32))];mesh_(C_('1A1A4A'),V,[[i,i+1,i+6,i+5] for i in range(4)]+[[0,1,2,3],[0,3,4,4],[5,6,7,8],[5,8,9,9]])
            for s in(-1,1):
                for q in np.linspace(-2.9,2.9,7):quad(C_('FFE08A',2.4),[(s*1.03,q-.32,1.3),(s*1.03,q+.32,1.3),(s*1.03,q+.32,2.05),(s*1.03,q-.32,2.05)]);quad(C_('3A1A3A',1.),[(s*1.035,q-.12,1.3),(s*1.035,q+.12,1.3),(s*1.035,q+.09,1.72),(s*1.035,q-.09,1.72)]);ball(C_('3A1A3A',1.),(s*1.035,q,1.74),.11,(.1,1,1),8)
            if front:[ball(C_('FFFBD0',6.),(x,-3.52,.95),.17,(1,.4,1),10) for x in(-.62,.62)];quad(C_('FFE08A',2.4),[(-.8,-3.51,1.35),(.8,-3.51,1.35),(.8,-3.51,2.1),(-.8,-3.51,2.1)])
            [cyl(C_('14143A'),(x,yy,.0),.3,.35,n=12) for x in(-.5,.5) for yy in(-2.4,2.4)]
        turned(f,Rz(a,tilt),p)
    for i in range(6):u=46+i*7.4;p=pth(u);d=pth(u+1)-p;coach(p+np.array([0,0,.1]),math.degrees(math.atan2(d[1],d[0]))-90,'C8283E',front=i==0)
    P=[(4+14*math.cos(a)+a*2.2,120+0*a+8*math.sin(a*.5),18+15*math.sin(a)) for a in np.linspace(-1.57,7.85,40)]   # a second line, looping the loop
    for s in(-1,1):pipe(C_('9AE8F0'),[np.array(p)+[0,s*.7,0] for p in P],.12,6,3)
    Q=spl(P,4);[pipe(C_('4A8AB0'),[q-[0,.9,0],q+[0,.9,0]],.10,5,1) for q in Q[::2]]
    for i in range(5):
        j=62+i*9;q=Q[j];d=Q[j+1]-Q[j-1];coach(q+np.array([0,0,0]),-90,'F2A83E',0) if 0 else turned(lambda:(box(C_('F2A83E'),(-3,-1,.2),(3,1,2.2)),[quad(C_('FFF2B0',2.4),[(x-.35,-1.03,1.0),(x+.35,-1.03,1.0),(x+.35,-1.03,1.8),(x-.35,-1.03,1.8)]) for x in np.linspace(-2.2,2.2,4)]),Rz(0,0,-math.degrees(math.atan2(d[2],d[0]))),q,1.1)
    for x,y,k in((-34,95,1.2),(-60,140,2.),(48,170,2.2),(-18,190,1.4)):   # hats of drowned hills, with gates
        ball(C_('2A5A7A'),(x,y,-2*k),9*k,(1.5,1,.62),16);[ball(C_(['2A7A6A','1E6A62'][i%2]),(x+g.uniform(-8,8)*k,y-3*k+g.uniform(-2,2),2.6*k+g.uniform(0,1.4)*k),1.5*k,(1,1,.9),8) for i in range(9)]
    for i,(x,y,k) in enumerate(((-9,26,1.),(-13,40,1.1),(-19,58,1.3))):
        for s in(-1,1):cyl(C_('E8344A'),(x+s*2*k,y,-1),.2*k,5.4*k,.16*k,14)
        box(C_('E8344A'),(x-2.5*k,y-.14,3.4*k),(x+2.5*k,y+.14,3.7*k));box(C_('E8344A'),(x-3*k,y-.24,4.4*k),(x+3*k,y+.24,4.75*k));box(C_('1A1A3A'),(x-3.1*k,y-.3,4.75*k),(x+3.1*k,y+.3,4.98*k))

@world
def lost(w):   # LOST PROPERTY.  Everything anybody ever left on a train, washed up in one place
    g=RG(21);w.sky=('FFC46A','FF6A7A','5A2A8A');w.cloud=('FFE0A0',1.);w.stars=.4;w.moon=((-.32,1,.30),.13,'FFF6D0');w.shade,w.light=(.78,.58,.86),(1.22,1.06,.94);w.sun=(-.62,.10,.62);w.fog=(26,150,.75,'FF9A7A');w.fig=((1.06,.98,.92),(.82,.62,.92));CO=['E8304A','2A7AD8','F2B81E','2AA87A','8A4AC8','FF7AA8','F6E9D0','2A3A6A','FF8A3A','5AD0D8']
    hf=lambda x,y:(lambda q:(3.6+.035*max(0,y))*(1-math.exp(-q/5.5))*(1+.16*math.sin(y*.31+x*.2)))(max(0.,abs(x-1.2*math.sin(y*.13))-2.6))+(max(0,y-26)*.30 if y>26 else 0)
    X=np.linspace(-46,46,93);Y=np.linspace(-9,95,90);V=[(x,y,hf(x,y)-.08) for y in Y for x in X];i=np.arange(len(V)).reshape(len(Y),len(X));N=[(hf(x-.3,y)-hf(x+.3,y),hf(x,y-.3)-hf(x,y+.3),.6) for y in Y for x in X];N=np.array(N);N/=np.linalg.norm(N,axis=1)[:,None];mesh_(C_('D8906A'),V,np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4),N)
    def brolly(op=1):
        c=CO[g.integers(10)];pipe(C_('5A3040'),[(0,0,-.55),(0,0,.52)],.018,6);pipe(C_('F2C14E'),[(0,0,-.55),(0,.02,-.66),(0,.10,-.68),(0,.13,-.58)],.025,6)
        if op:
            m=8;a=np.linspace(0,2*math.pi,m*2+1);R_=[(.0,.50),(.32,.42),(.60,.18)];V=[(rr*(1 if i%2==0 or j<2 else .86)*math.cos(q),rr*(1 if i%2==0 or j<2 else .86)*math.sin(q),z+(.06 if j==2 and i%2 else 0)) for j,(rr,z) in enumerate(R_) for i,q in enumerate(a)];n=len(a);F=[[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(2) for i in range(n-1)]
            k2=CO[g.integers(10)];mesh_(C_(c),V,[f for q,f in enumerate(F) if (q//2)%2==0]);mesh_(C_(k2),V,[f for q,f in enumerate(F) if (q//2)%2])
        else:cyl(C_(c),(0,0,-.3),.07,.75,.015,10)
    def case():
        c=CO[g.integers(10)];a,b,d=g.uniform(.35,.6),g.uniform(.16,.24),g.uniform(.24,.40);box(C_(c),(-a,-b,-d),(a,b,d));[box(C_('6A3A2A'),(x*a-.04,-b-.012,-d-.01),(x*a+.04,b+.012,d+.01)) for x in(-.55,.55)];pipe(C_('3A2030'),[(-.13,0,d),(-.10,0,d+.11),(.10,0,d+.11),(.13,0,d)],.022,6)
        for i in range(2):card(C_(CO[g.integers(10)]),(g.uniform(-a*.3,a*.3),-b-.014,g.uniform(-d*.5,d*.5)),.16,.11,0,0,g.uniform(-30,30))
    def shoe():c=CO[g.integers(10)];ball(C_(c),(0,-.10,.06),.13,(.75,1.35,.6),9);cyl(C_(c),(0,.08,.03),.085,.19,.095,10,0);box(C_('F6F2FF'),(-.085,-.28,-.03),(.085,.17,.01))
    def hat():c=CO[g.integers(10)];cyl(C_(c),(0,0,0),.26,.025,n=16);cyl(C_(c),(0,0,.02),.15,.18,.13,14);cyl(C_('2A1A3A'),(0,0,.03),.155,.045,.153,14)
    def book():c=CO[g.integers(10)];box(C_(c),(-.16,-.22,-.05),(.16,.22,.05));box(C_('FFF6E0'),(-.14,-.225,-.035),(.17,.225,.035))
    def bear():
        c=['C88A4A','E8B06A','F0A0B8'][g.integers(3)];ball(C_(c),(0,0,.16),.17,n=9);ball(C_(c),(0,-.03,.40),.13,n=9);[ball(C_(c),(s_*.10,0,.51),.05,n=6) for s_ in(-1,1)];[ball(C_('1A1030'),(s_*.045,-.15,.42),.018,n=5) for s_ in(-1,1)];[ball(C_(c),(s_*.16,-.06,.20),.06,(1,1,1.4),6) for s_ in(-1,1)];[ball(C_(c),(s_*.10,-.14,.05),.07,(1,1.5,1),6) for s_ in(-1,1)]
    def pos():
        y=-3+52*g.random()**1.25;x=(2.9+16*g.random()**1.6)*(1 if g.random()<.5 else -1)+1.2*math.sin(y*.13);return x,y
    for i in range(900):
        x,y=pos();z=hf(x,y);f=[lambda:brolly(1),case,shoe,hat,book,bear,lambda:brolly(0)][g.choice(7,p=[.22,.30,.12,.10,.12,.06,.08])];big=1+.04*max(0,y);turned(f,Rz(g.uniform(0,360) if f is not bear else g.uniform(-40,40),g.uniform(-38,38),g.uniform(-30,30)),(x,y,z+.16*big),big*g.uniform(.9,1.35))
    for x,y,k,t_ in((-3.5,5.5,1.9,(-18,14)),(3.7,8.,2.4,(14,-12)),(-5.5,13,3.4,(-10,8)),(6.5,17,4.4,(12,-8)),(-1.8,27,4.0,(-8,0)),(4,31,5.2,(-6,8))):turned(lambda:brolly(1),Rz(g.uniform(0,90),*t_),(x,y,hf(x,y)+k*.55),k)
    # stairs of suitcases to nowhere, and a door at the top
    for i in range(20):y=24+i*1.0;x=1.2*math.sin(y*.13);z=hf(x,y);turned(case,Rz(g.uniform(-8,8)),(x,y,max(z,.1)+.3+i*.10),2.1)
    y=45;x=1.2*math.sin(y*.13);z=hf(x,y)+2.9
    box(C_('F6E9D0'),(x-1.5,y,z),(x+1.5,y+.3,z+4.8));box(C_('FFFBE0',4.6),(x-1.15,y-.03,z),(x+1.15,y,z+4.4));obox(C_('2A7AA8'),(x-1.75,y-.95,z+2.2),(.12,2.1,4.4),-28)
    # clocks and brollies drifting down
    for i in range(16):turned(lambda:brolly(1),Rz(g.uniform(0,360),g.uniform(-14,14),g.uniform(-14,14)),(g.uniform(-9,9),g.uniform(9,34),g.uniform(6,14)),g.uniform(1.2,2.2))
    for a,b in(((-11,20,9),(9,16,8.4)),((-14,34,15),(14,32,13))):wire(C_('4A2238'),a,b,1.4,.02);[turned(shoe,Rz(g.uniform(0,360),60),(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u-1.4*4*u*(1-u)-.25),1.6) for u in np.linspace(.08,.92,13)]
    PY=np.linspace(-9,27,30);mesh_(C_('F2C08A'),[(1.2*math.sin(y*.13)+e*1.9,y,.012) for y in PY for e in(-1,1)],[[2*i,2*i+1,2*i+3,2*i+2] for i in range(29)]);[card(T_(tex('tag%d'%i,60,90,lambda c,i=i:(c.drawCircle(30,14,6,fillp('8A5A4A')),words(c,'LOST',30,42,17,'D8203A',skia.Typeface('DejaVu Sans',skia.FontStyle.Bold())),words(c,str(1961+i*13),30,66,17,'2A1A3A',skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()))),'FFF6E0')),(g.uniform(-2.2,2.2),1+i*2.2,.02),.42,.62,g.uniform(-40,40),-89) for i in range(6)]
    [w.lamp((x_,y_,z_),'FFC46A',7) for x_,y_,z_ in((0,42,16),(-4,6,2.4),(4.5,9,3))]
@world
def valley(w):   # THE LONG WIRES.  Where the giant sleeps.  A village has been hanging off the poles for so long nobody remembers the ground
    g=RG(8);w.sky=('9AF0C8','2A8A9A','101A4A');w.cloud=('5AC0B0',.8);w.moon=((.16,1,.40),.20,'FFFDE0');w.shade,w.light=(.52,.62,1.0),(.98,1.08,1.10);w.sun=(.30,-.52,.72);w.fog=(24,120,.80,'5AC8B8');w.mist=(-1.,5.5,2.4,.75,'9AF0D8');w.fig=((.94,1.02,1.04),(.58,.68,1.06))
    hf=lambda x,y:.05*(abs(x)>1.6)*max(0,abs(x)-1.6)**1.45*(1+.10*math.sin(y*.10+x*.12))+.12*math.sin(y*.35)*(abs(x)>1.6)
    X=np.linspace(-60,60,81);Y=np.linspace(-9,150,70);V=[(x,y,hf(x,y)-.03) for y in Y for x in X];i=np.arange(len(V)).reshape(len(Y),len(X));N=np.array([(hf(x-.3,y)-hf(x+.3,y),hf(x,y-.3)-hf(x,y+.3),.6) for y in Y for x in X]);N/=np.linalg.norm(N,axis=1)[:,None];mesh_(C_('2E8A6A'),V,np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4),N);quad(C_('D8B88A'),[(-1.5,-9,0),(1.5,-9,0),(1.2,60,0),(-1.2,60,0)])
    P=[]
    for r_ in range(13):
        for s in(-1,1):
            y=-1+r_*6.5+g.uniform(-1.4,1.4)+(3 if s>0 else 0);x=s*(4.0+r_*.5+g.uniform(0,1.6));h=g.uniform(9,14)+r_*.55;tl=g.uniform(-.09,.09);t_=(x+tl*h,y,h);pipe(C_('7A4A3A'),[(x,y,-.5),(x+tl*h*.4,y,h*.5),t_],[.26,.21,.16],10,5);A=[]
            for q,zz in((1.35,h-.5),(1.1,h-1.5)):
                box(C_('5A3440'),(t_[0]-q,y-.09,zz-.09),(t_[0]+q,y+.09,zz+.09))
                for u in(-1,-.5,.5,1):cyl(C_('5AC8FF'),(t_[0]+u*q*.92,y,zz+.09),.075,.2,.05,10);A.append((t_[0]+u*q*.92,y,zz+.28))
            P.append((s,y,A,t_));[pipe(C_('7A4A3A'),[(x+tl*z_-.3,y,z_),(x+tl*z_+.3,y,z_)],.03,6) for z_ in np.arange(1.4,h-2.4,.55)]
            if r_<7:   # a house hung on the pole
                z=g.uniform(3.6,6.8);c=['E86A4A','F2C14E','E8E0D0','D84A6A','4A8AC8'][(r_*2+(s>0))%5];xx=x+tl*z-s*.95;L=1.7
                def ho():
                    box(T_('wood',c,0,1.4),(-.85,-.95,0),(.85,.95,1.7));n=7;ed=np.linspace(-1.25,1.25,n);cu=.35*np.abs(np.linspace(-1,1,n))**3;V=[]
                    for q in range(n):V+=[(-1.3,ed[q],1.62+cu[q]),(0,ed[q],2.5+cu[q]*.6),(1.3,ed[q],1.62+cu[q]),(1.3,ed[q],1.5+cu[q]),(-1.3,ed[q],1.5+cu[q])]
                    mesh_(C_('2A3A6A'),V,[[5*q+a,5*q+5+a,5*q+5+(a+1)%5,5*q+(a+1)%5] for q in range(n-1) for a in range(5)]+[[0,1,2,3],[0,3,4,4],[5*n-5,5*n-4,5*n-3,5*n-2],[5*n-5,5*n-2,5*n-1,5*n-1]])
                    quad(C_('FFE08A',2.4),[(-.45,-.97,.5),(.45,-.97,.5),(.45,-.97,1.3),(-.45,-.97,1.3)]);[box(C_('3A1A3A'),(e-.03,-1.0,.45),(e+.03,-.95,1.35)) for e in(-.45,0,.45)];box(C_('3A1A3A'),(-.48,-1.0,.86),(.48,-.95,.92));quad(C_('FFE08A',2.4),[(-s*.87,-.5,.5),(-s*.87,.5,.5),(-s*.87,.5,1.3),(-s*.87,-.5,1.3)]);box(C_('5A3440'),(-1.1,-1.35,-.14),(1.1,1.2,0));[box(C_('5A3440'),(e-.03,-1.35,0),(e+.03,-1.29,.5)) for e in np.linspace(-1.05,1.05,7)];box(C_('5A3440'),(-1.1,-1.37,.46),(1.1,-1.28,.54));lantern((-s*.95,-1.2,1.1),.16,'FF8A4A',1.2,string=.3)
                turned(ho,Rz(g.uniform(-8,8),0,g.uniform(-5,5)),(xx,y-.2,z));w.lamp((xx,y-2,z+.8),'FFC25A',5);pipe(C_('C8A06A'),[(xx-.2,y-1.3,z),(xx-.24,y-1.5,z*.5),(xx-.1,y-1.4,.1)],.02,5);pipe(C_('C8A06A'),[(xx+.2,y-1.3,z),(xx+.16,y-1.5,z*.5),(xx+.3,y-1.4,.1)],.02,5);[pipe(C_('C8A06A'),[(xx-.22,y-1.42,q),(xx+.2,y-1.42,q)],.022,5,2) for q in np.arange(.3,z,.34)]
    for s in(-1,1):
        L=[p for p in P if p[0]==s]
        for a,b in zip(L[:-1],L[1:]):[wire(C_('14143A'),p,q,g.uniform(.5,1.0),.018,14) for p,q in zip(a[2],b[2])]
    R=[p for p in P if p[0]>0];Lf=[p for p in P if p[0]<0]
    for i in range(7):
        a,b=Lf[i][2][3],R[i][2][0];wire(C_('14143A'),a,b,1.1,.02,20)
        for k,u in enumerate(np.linspace(.16,.84,7)):   # washing, lanterns, and crows
            if i<5 and .30<u<.80:continue
            p=np.array(a)*(1-u)+np.array(b)*u;p[2]-=1.1*4*u*(1-u)
            if (k+i)%3==0:lantern(p-[0,0,.5],.24,['FF8A4A','FFD67A','FF5A6A'][k%3],1.2,string=.2)
            elif (k+i)%3==1:c=['F6F2FF','FF7AA8','F2C14E','5AC8FF'][(k+i)%4];quad(C_(c),[p+[-.38,0,-.9],p+[.38,.05,-.86],p+[.36,0,0],p+[-.36,0,0]]);quad(C_(c),[p+[-.62,0,-.45],p+[-.36,0,-.4],p+[-.36,0,0],p+[-.55,0,-.02]]);quad(C_(c),[p+[.36,0,-.4],p+[.62,0,-.45],p+[.55,0,-.02],p+[.36,0,0]])
            else:ball(C_('14102E'),p+[0,0,.14],.13,(.8,1.2,1.1),8);ball(C_('14102E'),p+[0,-.10,.30],.085,n=7);pipe(C_('F2A83E'),[p+[0,-.17,.30],p+[0,-.27,.27]],[.035,.004],6)
    for i in range(420):   # tall grass by the path
        s=1 if i%2 else -1;y=-3+34*g.random()**1.3;x=s*(1.55+3.2*g.random()**1.6);h=g.uniform(.35,.95);z=hf(x,y);b_=g.uniform(-.3,.3);pipe(C_(['4AC88A','2EA87A','8AE08A'][i%3]),[(x,y,z-.05),(x+b_*.3,y,z+h*.6),(x+b_,y,z+h)],[.035,.028,.003],4,3)
    for x,y,k in((-24,70,1.),(-48,95,1.6),(34,88,1.5),(58,120,2.2),(8,140,2.)):cyl(C_('2A7A8A'),(x,y,-2),20*k,17*k,.5,9,0)
    [turned(lambda:(cyl(C_('B8B4C8'),(0,0,0),.20,.5,.17,14),ball(C_('B8B4C8'),(0,0,.66),.17,n=10),cyl(C_('E8304A'),(0,0,.36),.22,.15,.17,14)),Rz(0),(s*1.95,y,0),1.) for s,y in((-1,2.6),(-1,4.0),(-1,5.4),(1,3.3),(1,4.7),(1,6.1),(-1,7.),(1,7.8))]
@world
def faces(w):   # THE MAYOR'S PRIVATE ROOM.  Every smile he has ever worn
    g=RG(31);w.sky=('2A0A2A','2A0A2A','2A0A2A');w.stars=0;w.cloud=('2A0A2A',0);w.shade,w.light=(.50,.34,.62),(.88,.70,.92);w.sun=(-.2,-.5,.8);w.fog=(14,60,.9,'4A0E3A');w.fig=((1.04,.92,.98),(.66,.44,.84));R=13.
    quad(C_('7A1230',-2.),[(-R,-R-6,0),(R,-R-6,0),(R,R+22,0),(-R,R+22,0)]);quad(C_('E8203E'),[(-1.5,-19,.012),(1.5,-19,.012),(1.5,13.5,.012),(-1.5,13.5,.012)]);[quad(C_('F2C14E'),[(s*1.5-.09,-19,.013),(s*1.5+.09,-19,.013),(s*1.5+.09,13.5,.013),(s*1.5-.09,13.5,.013)]) for s in(-1,1)]
    SK=['F2C8A0','C88A5A','8A5638','FFE0C8','E0A880','6A4030','F6D0B0','B87848'];HR=['1A1420','6A3A20','D8B05A','C8C8D8','8A2A20','2A2A3A']
    def fc(i):
        r=RG(100+i)
        def f(c):
            c.drawRect(skia.Rect.MakeWH(100,130),fillp(['3A1238','4A1230','2A1040','521228'][i%4]));q=r.uniform(.9,1.1);sk=SK[r.integers(8)];d_=''.join('%02X'%int(int(sk[j:j+2],16)*.72) for j in(0,2,4));P=[(50-29*q,48),(50-27*q,76),(50-14,100),(50,107),(50+14,100),(50+27*q,76),(50+29*q,48),(50+22*q,25),(50,17),(50-22*q,25)];o=skia.Path();o.addPoly([skia.Point(*p) for p in resamp(P+[P[0]],40)] if 0 else [skia.Point(*p) for p in P],True)
            p_=skia.Paint(AntiAlias=True,Color=skia.Color(*bytes.fromhex(sk)),PathEffect=skia.CornerPathEffect.Make(22));c.drawPath(o,p_);c.save();c.clipPath(o,skia.ClipOp.kIntersect,True);c.drawRect(skia.Rect.MakeLTRB(60,10,100,120),fillp(d_));c.restore();p_=skia.Paint(AntiAlias=True,Color=skia.Color(*bytes.fromhex('17112A')),PathEffect=skia.CornerPathEffect.Make(22),Style=skia.Paint.kStroke_Style,StrokeWidth=4);c.drawPath(o,p_)
            for s in(-1,1):c.drawPath(ell(50+s*12.5,57,7.5,4.8),fillp('17112A'));c.drawPath(taper(resamp([(50+s*5,47),(50+s*13,43-3*(i%2)),(50+s*22,48)],10),[3,4,1]),fillp(HR[r.integers(6)]))
            c.drawPath(taper(resamp([(50,60),(47,72),(51,74)],8),[1,2.4,1]),fillp('17112A'));m=skia.Path();m.moveTo(33,82);m.quadTo(50,90,67,82);m.quadTo(62,99,50,99);m.quadTo(38,99,33,82);m.close();c.drawPath(m,fillp('FFFDF4'));c.drawPath(m,strk('17112A',3));[c.drawLine(x,84,x,98,strk('17112A',1.2)) for x in(42,50,58)]
            c.drawRect(skia.Rect.MakeWH(100,130),strk('F2C14E',9));c.drawRect(skia.Rect.MakeLTRB(6,6,94,124),strk('8A4A1A',2.5))
        return tex('mfc%d'%i,100,130,f)
    FC=[fc(i) for i in range(28)];H_=13.5;m=34   # round wall of framed faces, floor to dark
    for i in range(m):
        a=math.radians(-62+304*i/(m-1));a2=math.radians(-62+304*(i+1)/(m-1));c_=lambda q,r=R:(r*math.cos(q),r*math.sin(q))
        if math.cos((a+a2)/2)*R<2.2 and math.cos((a+a2)/2)*R>-2.2 and math.sin(a)>0:pass
        x0,y0=c_(a);x1,y1=c_(a2);quad(C_('5A1238'),[(x0,y0,0),(x1,y1,0),(x1,y1,H_+6),(x0,y0,H_+6)]);xm,ym=c_((a+a2)/2,R-.10);yw=math.degrees((a+a2)/2)-90
        box_=lambda z,h,c:turned(lambda:box(C_(c),(-1.02,-.16,-h/2),(1.02,.16,h/2)),Rz(yw),(xm,ym,z))
        box_(.35,.7,'2A0E2A');box_(.78,.12,'F2C14E')
        for j in range(8):
            z=1.75+j*1.62
            if abs(xm)<2.4 and ym>0 and z<6.4:continue
            for e in(-.5,.5):
                k=(i*7+j*11+int(e>0)*3)%28;turned(lambda:(box(C_('F2C14E'),(-.45,-.03,-.62),(.45,.05,.62)),card(T_(FC[k]),(0,-.04,0),.88,1.2)),Rz(yw,g.uniform(-3,3),0),(xm-.98*e*math.sin((a+a2)/2)*-1*-1,ym+.98*e*math.cos((a+a2)/2),z))
        for j in range(2):turned(lambda:box(C_('F2C14E'),(-1.05,-.35,-.05),(1.05,.1,.05)),Rz(yw),(xm,ym,4.18+j*4.86))
    # the desk, the one empty frame and what he keeps in it
    box(C_('F2C14E'),(-1.9,12.2,0),(1.9,12.6,6.1));box(C_('FFE8B0',2.2),(-1.6,12.15,.0),(1.6,12.2,5.8));E_=tex('empt',100,180,lambda c:(c.drawRect(skia.Rect.MakeWH(100,180),fillp('12061E')),c.drawPath(ell(50,74,30,42),strk('F2C14E',3)),words(c,'？',50,74,46,'E8203E')));card(T_(E_),(0,12.12,2.9),3.2,5.76);[lantern((s*2.7,11.2,4.6),.42,'FF4A4A',1.3,string=1.2) for s in(-1,1)]
    box(T_('wood','8A3A3A',0,1.6),(-1.8,8.6,0),(1.8,9.7,.95));box(C_('F2C14E'),(-1.95,8.5,.95),(1.95,9.8,1.06));[box(C_('5A1A2A'),(x-.45,8.57,.2),(x+.45,8.62,.8)) for x in(-1.1,0,1.1)]
    for i,x in enumerate((-1.45,-.75,.75,1.45)):   # wig stands with tomorrow's faces
        cyl(C_('F2C14E'),(x,9.1,1.06),.13,.05);cyl(C_('F2C14E'),(x,9.1,1.1),.03,.3);turned(lambda:card(T_(tex('mk%d'%i,100,130,lambda c,i=i:(c.drawRect(skia.Rect.MakeWH(100,130),fillp('5A1238')),words(c,'？',50,60,60,'FFE8B0')))),(0,0,0),.4,.52),Rz(0),(x,9.05,1.66)) if 0 else ball(C_(SK[i*2]),(x,9.1,1.58),.2,(.85,.5,1.2),12);[ball(C_('14061E'),(x+s*.07,9.0,1.62),.035,n=6) for s in(-1,1)];pipe(C_('14061E'),[(x-.08,8.99,1.48),(x,8.98,1.45),(x+.08,8.99,1.48)],.012,5)
    for s in(-1,1):
        for y in(-1.5,2.5,6.5):cyl(C_('F2C14E'),(s*3.4,y,0),.3,.12);cyl(C_('F2C14E'),(s*3.4,y,.1),.05,1.6,n=10);[cyl(C_('FFF2E0'),(s*3.4+q*.24,y,1.72),.05,.34,n=8) for q in(-1,0,1)];pipe(C_('F2C14E'),[(s*3.4-.26,y,1.7),(s*3.4,y,1.5),(s*3.4+.26,y,1.7)],.035,6);[ball(C_('FFC23E',4.6),(s*3.4+q*.24,y,2.17),.055,(1,1,1.9),7) for q in(-1,0,1)];w.lamp((s*3.4,y,2.3),'FF9A4A',5.4)
    for y,z in((3,8.2),):   # chandelier of hands
        cyl(C_('F2C14E'),(0,y,z),.9,.14);pipe(C_('F2C14E'),[(0,y,z),(0,y,z+12)],.05,6)
        for i in range(10):a=i*.628;x_,y_=math.cos(a),math.sin(a);pipe(C_('F2C14E'),[(x_*.8,y+y_*.8,z),(x_*1.5,y+y_*1.5,z-.3),(x_*1.8,y+y_*1.8,z+.2)],.05,6);ball(C_('FFC23E',4.6),(x_*1.8,y+y_*1.8,z+.42),.12,(1,1,1.6),7)
        w.lamp((0,y,z-.6),'FFA05A',9)
    for a_ in np.linspace(.2,2.95,7):w.lamp((math.cos(a_)*(R-1.6),math.sin(a_)*(R-1.6),5.2),'FF6A7A',5.5)
