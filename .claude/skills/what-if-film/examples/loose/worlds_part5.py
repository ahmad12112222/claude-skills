"""Part five: the biggest crossing in the city, four ways.  Every screen on; every screen off; the road turned to a mirror; and the morning after."""
from worlds_part4 import *
import worlds_part1 as W1
import worlds_town as WT
from worlds_town import walls,rooftop,F_,tank,skyline
CX=(0.,0.);RW=10.5   # half the width of a road
ON=[1.]   # is the electricity on?
def gl(x):return x*ON[0]
def scr(n,f,w=360,h=220,bg='F4F6FA'):return tex('sc'+n,w,h,f,bg)
def signv(n,s,bg,cl):   # a tall hanging sign
    return tex('sv'+n,60,44*len(s)+16,lambda c:(c.drawRect(skia.Rect.MakeWH(60,44*len(s)+16),fillp(bg)),words(c,list(s),30,30,36,cl,None,True),c.drawRect(skia.Rect.MakeWH(60,44*len(s)+16),strk(cl,4))),bg)
def _want(c):   # HAVE YOU SEEN THIS BOY, forty feet wide
    c.drawRect(skia.Rect.MakeWH(360,220),fillp('F4F6FA'));c.drawRect(skia.Rect.MakeWH(360,40),fillp('E0203A'));words(c,'さがしています',180,20,28,'FFFFFF');c.drawCircle(84,130,50,fillp('FFFFFF'));c.drawCircle(84,130,50,strk(INKC,6));[c.drawPath(ell(84+s*18,128,6,11),fillp(INKC)) for s in(-1,1)];c.drawPath(spline([(72,82),(62,54),(88,46),(108,64)],False),strk(INKC,8));c.drawPath(ell(111,74,9,12),fillp(INKC));c.drawPath(taper(resamp([(70,152),(84,148),(98,152)],8),[2,4,2]),fillp(INKC));words(c,'10億円',250,110,52,'E0203A');words(c,'夜明けまで',250,170,30,INKC)
BLANK=[0]
def _x(w,mode):
    on=mode=='on';ON[0]=1. if mode in('on','day') and mode!='day' else 0.;g=RG(55);day=mode=='day'
    wet=dict(on=T_('asphalt','3A4260',-1.),off=T_('asphalt','20264A',-1.),mirror=C_('0C1026',-2.),day=T_('asphalt','8A7A9C',-1.))[mode]
    quad(wet,[(-90,-90,0),(90,-90,0),(90,120,0),(-90,120,0)],[(-38,-38),(38,-38),(38,50),(-38,50)])
    if mode!='mirror':
        P=C_(dict(on='E6ECF8',off='6A74B0',day='FFF6EC')[mode]);wh=lambda c0,u,v,a,b,l:quad(P,[(c0[0]+u[0]*p+v[0]*q,c0[1]+u[1]*p+v[1]*q,.006) for p,q in((a,-l),(b,-l),(b,l),(a,l))])
        for a in(0,90,180,270):   # one crossing on each side
            r=math.radians(a);u=np.array([math.cos(r),math.sin(r)]);v=np.array([-u[1],u[0]]);[wh(v*(RW+2.6),u,v,q,q+.55,2.1) for q in np.arange(-RW+.6,RW-.6,1.15)]
        for a in(45,135):   # and two straight through the middle
            r=math.radians(a);u=np.array([math.cos(r),math.sin(r)]);v=np.array([-u[1],u[0]]);[wh((0,0),u,v,q,q+.55,2.1) for q in np.arange(-13.2,13.,1.15) if a==45 or abs(q)>2.6]
    pv=dict(on='7A84A8',off='343C70',mirror='2A3060',day='D8C0C8')[mode];cb=dict(on='B8C2DC',off='4A548E',mirror='3A4280',day='FFE8DC')[mode]
    for sx in(-1,1):
        for sy in(-1,1):
            x0,x1=sorted((sx*(RW+.3),sx*80));y0,y1=sorted((sy*(RW+.3),sy*80));box(C_(pv),(x0,y0,0),(x1,y1,.14));box(C_(cb),(x0-.08,y0-.08,0),(x1+.08,y1+.08,.11))
            cx,cy=sx*(RW+.9),sy*(RW+.9);pipe(C_('3A4064'),[(cx,cy,0),(cx,cy,6.4),(cx-sx*3.2,cy,6.9)],[.15,.12,.08],9);obox(C_('1A1E3A'),(cx-sx*3.0,cy-sy*.1,6.45),(1.5,.3,.55));[ball(C_(['E83848','F2B81E','3AC88A'][q] if q==0 or not on else '2A3052',gl(3.) if q==0 else 0.),(cx-sx*(3.0+.45*(1-q)),cy-sy*.26,6.45),.17,(1,.5,1),8) for q in range(3)]
            obox(C_('F6FAFF',gl(1.6)),(cx+sx*.3,cy-sy*.12,3.1),(.5,.3,.9))
            if on:w.lamp((cx-sx*1.5,cy-sy*1.5,5.2),'BFD4FF',9.)
            if day:0
            [cyl(C_(cb),(cx+sx*q,cy-sy*.4,.14),.08,.85,n=8) for q in(2.2,3.6,5.)];[cyl(C_(cb),(cx-sx*.4,cy+sy*q,.14),.08,.85,n=8) for q in(2.2,3.6,5.)]
    # ---- the four corners.  Every one of them is shouting something
    k=0
    def tower(x0,x1,y0,y1,h,k,z0=0.):walls(k,x0,y0,x1,y1,z0,h,gl(1.05) if on else 0.,3.);box(C_('4A527E' if not day else 'C8A8B8'),(x0-.25,y0-.25,h),(x1+.25,y1+.25,h+.8))
    def shops(p,q,yaw,k):   # a row of real shops along a wall: window, door, name, blind, and somebody's bicycle
        p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);n=max(1,int(L/3.7));u=(q-p)/L;R=Rz(yaw);o=R@np.array([0,-1.,0]);o=o[:2]
        for i in range(n):
            m=p+u*(L*(i+.5)/n);W_=L/n-.25;sh,nm,bg,ac=WT.shopday(k*3+i);c3=lambda d,z:(m[0]+o[0]*d,m[1]+o[1]*d,z);card(T_(sh,'FFFFFF',gl(1.55) if on else 0.),c3(.06,1.62),W_,2.95,yaw);box_=lambda c,d,z,b,h,t_:obox(c,c3(d,z),(b,t_,h),yaw);box_(C_(ac),.16,3.62,W_+.1,.95,.34)
            t2=tex('nm5%d'%((k*3+i)%8),220,60,lambda c,nm=nm,ac=ac:words(c,nm,110,30,44,'FFFFFF' if ac not in('F2E2C0','F2C04A','F2D27A') else '3A2A4A'),ac);card(T_(t2,'FFFFFF',gl(1.3) if on else 0.),c3(.35,3.62),min(W_-.3,3.1),.82,yaw)
            cl=[('E8505A','FFF6E8'),('3E9A6A','FFF6E8'),('F2B03E','FFF6E8'),('4A7AB8','FFF6E8')][(k+i)%4];m7=8;a=np.array([m[0],m[1]])
            for z in range(m7):   # striped blind
                e=lambda f,d,h:(a[0]+u[0]*(W_*(f-.5))+o[0]*d,a[1]+u[1]*(W_*(f-.5))+o[1]*d,h);V=[e(z/m7,1.35,2.65),e((z+1)/m7,1.35,2.65),e((z+1)/m7,.10,3.2),e(z/m7,.10,3.2)];quad(C_(cl[z%2]),V if yaw in(0,) or 1 else V[::-1]);quad(C_(cl[z%2]),[e(z/m7,1.36,2.42),e((z+1)/m7,1.36,2.42),e((z+1)/m7,1.35,2.65),e(z/m7,1.35,2.65)])
            if on and i%2==0:w.lamp((*c3(1.9,2.2)[:2],2.2),['FFE2B0','CFE4FF','FFC0D8'][(i+k)%3],4.8)
            if mode!='mirror':
                b=(k*5+i)%6
                if b==0:place(w,lambda:bike(['C84A4A','4A8AB8','3E9A7A'][i%3]),yaw+8,c3(1.0,.14))
                elif b==1:obox(C_(['D83A4A','3A6AC8'][k%2]),c3(.75,1.1),(1.05,.8,1.95),yaw);card(C_('E8FAFF',2.2 if on else .0),c3(1.17,1.35),.8,1.0,yaw)
                elif b==2:[(cyl(C_('B8603E'),(c3(.7,.14)[0]+u[0]*d,c3(.7,.14)[1]+u[1]*d,.14),.24,.42,.30,9),ball(C_(['4E9A5E','3E8A72'][z%2]),(c3(.7,.14)[0]+u[0]*d,c3(.7,.14)[1]+u[1]*d,.92),.36,(1,1,1.1),7)) for z,d in enumerate((-1.1,-.3,.5))]
                elif b==3:obox(C_('F6F2E4'),c3(1.6,.62),(.7,.08,.95),yaw,-14);obox(C_('C8384A'),c3(1.66,.80),(.5,.03,.30),yaw,-14)
                elif b==4:[obox(T_('wood','B8784E',0,1),(c3(.9,.34)[0]+u[0]*d,c3(.9,.34)[1]+u[1]*d,.34+z*.42),(.62,.5,.38),yaw) for d,z in((-.8,0),(-.1,0),(-.45,1))]
    SG=[('カラオケ','E0203A','FFFFFF'),('薬','F4F6FA','E0203A'),('本','1A2A5A','FFFFFF'),('ラーメン','F2B81E','1A1638'),('麻雀','2A7A5A','FFFFFF'),('ホテル','F4F6FA','2A3A8A'),('居酒屋','C8321E','FFE8B0'),('歯科','3AA8C8','FFFFFF')]
    for sx in(-1,1):
        for sy in(-1,1):
            a=RW+4.4;H_=[26,34,22,30][k];x0,x1=sorted((sx*a,sx*(a+15)));y0,y1=sorted((sy*a,sy*(a+13)));tower(x0,x1,y0,y1,H_,[7,2,11,4][k],4.2);box(C_('39406A' if not day else 'C09AAA'),(x0,y0,0),(x1,y1,4.2));fy=y0 if sy>0 else y1;fx=x0 if sx>0 else x1;shops((x0,fy),(x1,fy),0 if sy>0 else 180,k);shops((fx,y0),(fx,y1),-90 if sx>0 else 90,k+4);rooftop(w,15,13,H_+.8,[3,6,0,5][k],x0,y0) if mode!='mirror' else 0
            for j in range(4):   # signs up the corner
                s,b,c=SG[(k*3+j)%8];h=.62*len(s)*1.5;z=7.5+j*4.6
                if z+h/2<H_:turned(lambda:(box(C_('1A1E3A'),(-.62,-.12,-h/2-.1),(.62,.12,h/2+.1)),card(T_(signv(str((k*3+j)%8),s,b,c),'FFFFFF',gl(1.25)),(0,-.14 if sy>0 else 0,0),1.1,h),turned(lambda:card(T_(signv(str((k*3+j)%8),s,b,c),'FFFFFF',gl(1.25)),(0,0,0),1.1,h),Rz(180),(0,.14,0))),Rz(0),(sx*(a+(1.4 if j%2 else 13.4)),fy-sy*.75,z))
            if on:w.lamp((sx*(a+1),fy-sy*1.5,8),['FF6A7A','6AA8FF','5AE0B0','FFC84A'][k],9.)
            for i in range(3):   # and the road going back from it, never the same thing twice
                for ax in(0,1):
                    d=a+15+2+i*12.5;h=g.uniform(12,30)+i*4;kk=int(g.integers(12));u0,u1=sorted((sx*d,sx*(d+10.5))) if ax==0 else sorted((sx*a,sx*(a+11)));v0,v1=sorted((sy*a,sy*(a+11))) if ax==0 else sorted((sy*(d-2),sy*(d+8.5)));tower(u0,u1,v0,v1,h,kk);[tank(u0+3,v0+4,h+.8,1.)] if i%2 else 0
            if mode!='mirror':   # trees with lights in, along the kerb
                for q in(5.5,12.,19.,27.):WT.tree(sx*(RW+2.6),sy*(RW+q),.14,.95,('3E9A6A','2E7A5A') if not day else ('F2A8B8','E88AA0'),4,q);[ball(C_('FFE8A8',gl(3.6)),(sx*(RW+2.6)+.8*math.cos(b*2.4+q),sy*(RW+q)+.8*math.sin(b*2.4+q),1.9+.25*(b%3)),.07,(1,1,1),5) for b in range(6)] if on else 0
            k+=1
    for i,x in enumerate((-26.,-13.5,-1.5,10.,22.)):h=[24,34,28,40,22][i];tower(x,x+11.2,-104.+3*(i%2),-92.+3*(i%2),h,[3,8,1,6,10][i]);[tank(x+4,-98.,h+.8,1.3)] if i%2 else box(C_('5A6290' if not day else 'D8B4C0'),(x+2,-101,h+.8),(x+8,-95,h+5.))
    # ---- two faces of the same man, looking down on everybody
    for sx in(-1,1):
        a=RW+4.4;x=sx*(a+6.8);y=a-.35;z=17.5;box(C_('14182E'),(x-6.3,y-.1,z-8.6),(x+6.3,y+.4,z+8.6))
        card(T_(mayor(),'FFFFFF' if on else '3A427A',1.06 if on else 0.) if not day and not BLANK[0] else C_('3A3A6A') if day else C_('DCE6FF',1.02),(x,y-.16,z),11.6,16.2)
        if on:w.lamp((x,y-4,12),'F4F0FF',15.)
    x=RW+4.05;turned(lambda:(box(C_('14182E'),(-7.4,-.1,-4.7),(7.4,.4,4.7)),card(T_(scr('want',_want),'FFFFFF' if on or day else '2A3060',gl(1.12)),(0,-.16,0),14,8.6)),Rz(-90),(-x+.0,-RW-11.5,13.)) if 0 else 0
    for sx,yy in((-1,-22.),(1,-24.)):turned(lambda:(box(C_('14182E'),(-6.4,-.1,-4.1),(6.4,.4,4.1)),card(T_(scr('want',_want),'FFFFFF' if on else '2A3060',gl(1.12)) if not day else C_('3A3A6A'),(0,-.16,0),12,7.4)),Rz(90 if sx<0 else -90),(sx*(RW+4.0),yy,10.5))
    # ---- the railway across the end, and a gap in the city behind it
    yv=44.;c1='4A5488' if not day else 'D0A8B4';box(C_(c1),(-90,yv-3,7.),(90,yv+3,8.4));box(C_('5E68A0' if not day else 'F0C8C8'),(-90,yv-3.2,8.4),(90,yv-2.9,9.3));[box(C_('3A4274' if not day else 'B08AA0'),(q-.9,yv-2.2,0),(q+.9,yv+2.2,7.)) for q in(-60,-46,-32,-18,18,32,46,60)];[box(C_('C8D0E8'),(-90,yv+q-.08,8.4),(90,yv+q+.08,8.6)) for q in(-1.2,1.2)]
    for q in range(-84,85,14):pipe(C_('2A3060' if not day else '8A6A88'),[(q,yv+2.6,8.4),(q,yv+2.6,14.6),(q,yv-1.5,14.9)],.13,6,1)
    wire(C_('1A1E3A'),(-90,yv,14.2),(90,yv,14.2),.0,.04,4)
    cA,cB,cC=dict(on=('5A66A2','3E4880','8A96D0'),off=('262E60','1C2350','343E78'),mirror=('222A5C','182048','303A72'),day=('E0B4BC','B88898','F6D4CC'))[mode]
    for x0,x1 in((-13.,13.),(18.,32.),(32.,46.),(46.,60.),(-32.,-18.),(-46.,-32.),(-60.,-46.)):   # arches
        n=15;X=np.linspace(x0,x1,n);zc=lambda x:2.6+4.4*math.sqrt(max(0,1-((2*x-x0-x1)/(x1-x0))**2));[quad(C_(cA),[(a,yv-3.05,zc(a)),(b,yv-3.05,zc(b)),(b,yv-3.05,7.05),(a,yv-3.05,7.05)]) for a,b in zip(X[:-1],X[1:])];pipe(C_(cC),[(x,yv-3.1,zc(x)) for x in X],.16,6,1);[quad(C_(cB),[(a,yv-3.05,zc(a)),(a,yv+3,zc(a)),(b,yv+3,zc(b)),(b,yv-3.05,zc(b))]) for a,b in zip(X[:-1],X[1:])]
        if abs(x0)>14 and on:quad(C_('FFD08A',1.5),[(x0+2,yv-2.4,.3),(x1-2,yv-2.4,.3),(x1-2,yv-2.4,3.0),(x0+2,yv-2.4,3.0)]);w.lamp(((x0+x1)/2,yv-5,2.),'FFC27A',7.)
    for q in np.arange(-88,89,2.2):box(C_(cC),(q-.10,yv-3.32,7.1),(q+.10,yv-3.05,9.25))
    box(C_(cC),(-90,yv-3.36,9.2),(90,yv-2.8,9.42));box(C_(cB),(-90,yv-3.34,7.0),(90,yv-3.0,7.22))
    for q in np.arange(-42,43,7.):ball(C_('FFF0C8',gl(3.8)),(q,yv-3.2,9.75),.20,(1,1,1),7);pipe(C_(cB),[(q,yv-3.2,9.4),(q,yv-3.2,9.7)],.05,5,1)
    box(C_('E8C83A' if on or day else '3A3A60'),(-3.4,yv-3.5,7.35),(3.4,yv-3.36,8.75));card(T_(tex('low',220,50,lambda c:(c.drawRect(skia.Rect.MakeWH(220,50),fillp('F2C83A')),[c.drawPath(poly([(x,50),(x+10,50),(x+30,0),(x+20,0)]),fillp('2A2440')) for x in(-10,12,188,210)],words(c,'高さ 4.5m',110,26,30,'2A2440'))),'FFFFFF',gl(.9) if on else 0.),(0,yv-3.56,8.05),6.4,1.25)
    CL=dict(on=['2E3666','3A4278','283058'],off=['1A2050','222A5E','161B44'],mirror=['181E4A','20275A','141840'],day=['D8A0B8','C48EB0','E8B4BC'])[mode]
    skyline(74,-110,-22,3,CL,'FFE6B0' if on else CL[1],(18,46),.20 if on else 0.);skyline(74,22,112,5,CL,'FFE6B0' if on else CL[1],(18,46),.20 if on else 0.);skyline(80,-24,24,9,CL,'FFE6B0' if on else CL[1],(5,11),.14 if on else 0.);skyline(130,-160,160,11,[CL[1],CL[0]],'FFD27A' if on else CL[0],(14,40),.14 if on else 0.)
    ON[0]=1.
def _dark(c):   # nobody's home in any of the windows
    c=np.asarray(c,float)
    if c.ndim==1:return c
    m=c.max(-1,keepdims=True);k=np.clip((m-.50)*5,0,1)*np.clip((m-c.min(-1,keepdims=True)-.10)*8+(m>.86),0,1);return np.clip(c*(1-k)+np.array([.10,.13,.30])*k,0,1)
def _morn(c):   # night paint seen by the first sun
    c=np.asarray(c,float)
    if c.ndim==1:return c
    m=c.max(-1,keepdims=True);k=np.clip((m-.62)*5,0,1);d=np.clip(c*.92+np.array([.96,.78,.72])*.24,0,1);return d*(1-k)+np.array([.99,.90,.84])*k
def litter(w):   # what fourteen million people leave behind
    g=RG(71);wt=scr('want',_want)
    for i in range(46):
        x,y=g.uniform(-9.5,9.5),g.uniform(-9,34);a=g.uniform(0,6.28);s_=g.uniform(.30,.46);u=np.array([math.cos(a),math.sin(a)])*s_;v=np.array([-u[1],u[0]])*.66;z=.016+.002*(i%5)
        if math.hypot(x,y-1.5)<1.6:continue
        quad(T_(wt,'FFFFFF',0.) if i%3 else C_(['F6F2E4','F2C04A','E8505A'][i%9//3]),[(x-u[0]-v[0],y-u[1]-v[1],z),(x+u[0]-v[0],y+u[1]-v[1],z+.03),(x+u[0]+v[0],y+u[1]+v[1],z),(x-u[0]+v[0],y-u[1]+v[1],z+.05)])
    for i in range(9):x,y=g.uniform(-9,9),g.uniform(4,28);obox(C_('2A2E4E'),(x,y,.07),(.34,.09,.09),g.uniform(0,180))
@world
def kessen(w):   # EVERY SCREEN ON.  Blue-black and white and one red.  Nowhere in it to stand that isn't lit
    w.sky=('3A3F86','1E2360','0C0F34');w.stars=.6;w.cloud=('4A4C96',.8);w.moon=((.03,1,.36),.12,'F4F2FF');w.shade,w.light=(.52,.54,.92),(.98,1.0,1.26);w.sun=(-.35,.45,.72);w.fog=(50,230,.62,'343A86');w.fig=((.98,.99,1.10),(.56,.56,.92));w.box=(0,5,46);_x(w,'on');w.pal=drained(.72,(.96,.98,1.08),.98)
@world
def yamiyo(w):   # EVERY LIGHT OUT.  The sky comes back
    w.sky=('2A3480','141B58','060A2C');w.stars=1.;w.cloud=('26307A',.35);w.moon=((.03,1,.36),.12,'DCE6FF');w.shade,w.light=(.40,.42,.80),(.74,.80,1.22);w.sun=(-.20,.62,.60);w.fog=(40,200,.62,'1C2468');w.fig=((.80,.86,1.12),(.38,.40,.76));w.box=(0,5,46);w.pal=_dark;_x(w,'off')
@world
def kagami(w):   # THE ROAD IS A MIRROR.  And mirrors only show what's there
    w.sky=('2A3480','141B58','060A2C');w.stars=1.;w.cloud=('26307A',.35);w.moon=((.03,1,.36),.12,'DCE6FF');w.shade,w.light=(.40,.42,.80),(.74,.80,1.22);w.sun=(-.20,.62,.60);w.fog=(40,200,.62,'1C2468');w.fig=((.84,.90,1.14),(.42,.44,.80));w.box=(0,5,46);w.pal=_dark;_x(w,'mirror')
@world
def yoake(w):   # THE SAME, WITH THE SUN COMING.  Rose and gold, everything wet, shadows a street long
    w.sky=('FFD890','FF9A8E','7A78C8');w.stars=.0;w.cloud=('FFC8A8',.25);w.moon=None;w.shade,w.light=(.66,.56,.82),(1.34,1.12,.88);w.sun=(.62,.52,.44);w.fog=(60,260,.55,'FFC2A0');w.fig=((1.12,1.03,.95),(.84,.70,.90));w.box=(0,5,46);w.pal=_morn;_x(w,'day');a=np.linspace(0,2*math.pi,49);mesh_(C_('FFF8DC',4.6),[(0,160,24)]+[(19*math.cos(q),160,24+19*math.sin(q)) for q in a],[[0,i+1,i+2,0] for i in range(48)]);litter(w)
@world
def karappo(w):   # THE RED ROOM, when they've all gone
    o=WLG.tex
    def t(n,W_,H_,f,*a):
        if n[:3]=='mfc' and n[3:].isdigit():return o('mfce',100,130,lambda c:(c.drawRect(skia.Rect.MakeWH(100,130),fillp('1C0820')),c.drawRect(skia.Rect.MakeWH(100,130),strk('F2C14E',9)),c.drawRect(skia.Rect.MakeLTRB(6,6,94,124),strk('8A4A1A',2.5))),*a)
        return o(n,W_,H_,f,*a)
    WLG.tex=t
    try:WLG.faces(w)
    finally:WLG.tex=o
UC=['E8304A','2A7AD8','F2B81E','2AA87A','8A4AC8','FF7AA8','F6F2E8','2A3A6A','FF8A3A','5AD0D8']
def umbrella(g,c=None):   # open, point up, handle at the origin
    a_=c or UC[g.integers(10)];b_=UC[g.integers(10)] if g.random()<.45 else a_;pipe(C_('5A3040'),[(0,0,-.55),(0,0,.52)],.018,6);pipe(C_('F2C14E'),[(0,0,-.55),(0,.02,-.66),(0,.10,-.68),(0,.13,-.58)],.025,6)
    m=8;a=np.linspace(0,2*math.pi,m*2+1);R_=[(.0,.50),(.32,.42),(.60,.18)];V=[(rr*(1 if i%2==0 or j<2 else .86)*math.cos(q),rr*(1 if i%2==0 or j<2 else .86)*math.sin(q),z+(.06 if j==2 and i%2 else 0)) for j,(rr,z) in enumerate(R_) for i,q in enumerate(a)];n=len(a);F=[[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(2) for i in range(n-1)]
    mesh_(C_(a_),V,[f for q,f in enumerate(F) if (q//2)%2==0]);mesh_(C_(b_),V,[f for q,f in enumerate(F) if (q//2)%2]);pipe(C_('F2E2C8'),[(0,0,.50),(0,0,.62)],.022,5)
from part1 import JX,JY
@world
def kasaharu(w):   # RIVERSIDE, AFTER THE RAIN.  A hundred umbrellas and one small dry statue
    W1.asa(w);g=RG(100)
    for i in range(118):
        r=.95+3.6*math.sqrt(g.random());a=g.uniform(0,6.283);x,y=JX+r*math.cos(a)*1.15,JY+r*math.sin(a)*1.0
        if y<JY-.55 and abs(x-JX)<.75+.35*(JY-y):continue   # somebody left a path to it
        tl=g.uniform(4,24);turned(lambda:umbrella(g),Rz(math.degrees(a)+90+g.uniform(-30,30),-tl),(x,y,.30+g.uniform(0,.10)+.0*r),g.uniform(.92,1.25))
if __name__=='__main__':
    import sys
    G.mute=1.
    MC=dict(kessen=((0,-30,15),(0,8,4),22),kessen2=((-3,-9,1.5),(1,20,7),20),kessen3=((9,-7,3.),(-6,-14,5.),20),yamiyo=((0,-22,9),(0,12,6),22),kagami=((0,-12,1.6),(0,20,5),22),yoake=((-2,-24,9),(0,14,5),22),karappo=((0,-6,2.),(0,9,4.),20),kasaharu=((JX-.6,JY-4.6,2.5),(JX,JY+.6,.55),30))
    for n in sys.argv[4:]:
        e,g_,l=MC[n];s=LCam('W_'+n.rstrip('23'),[],lambda t:(e,g_,l,0),hk=0);im=s.frame(.5);cv2.imwrite(f'{sys.argv[1]}/{n}.jpg',np.uint8(im[...,::-1]*255))
@world
def akari(w):   # EVERY LIGHT BACK ON, and nobody up on the screens
    BLANK[0]=1
    try:kessen(w)
    finally:BLANK[0]=0
