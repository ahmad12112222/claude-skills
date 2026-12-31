"""Part three: a block of flats that can see everything, the river under the streets, a building site at night, and a railway in the sky."""
from worlds_part2 import *
from worlds_part2 import _tree
import worlds_town as WT
from worlds_town import kroof,cell,skyline,tank,tree,tl_
from sculpt import Part,elp,U as SU
FL=2.8
def bay(n,g,lit,c):   # one flat: a door, a window, somebody's life.  5.2 x 2.6 m
    def f(k):
        k.drawRect(skia.Rect.MakeWH(520,260),fillp(['D8DCCB','D2D6D4','DCD2C4','CFD8CC'][n%4]));k.drawRect(skia.Rect.MakeLTRB(0,232,520,260),fillp('9AA096'))
        dc=['3E7A72','A84A42','4A5A8E','B87A3A','6A4A7A','2E5E4A'][n%6];rr(k,44,40,96,196,dc,2,5);rr(k,56,54,72,60,'E8E2C8' if lit else '56607A',2,3);k.drawCircle(130,146,5,fillp('F2D27A'));rr(k,70,150,44,10,'2A2440',2,2);rr(k,156,96,30,38,'F6F2E4',2,3);words(k,f'{n%7+1}{"ABCDE"[n%5]}',171,113,20,'2A2440',BO);rr(k,156,60,30,22,'8A8E9A',2,3)
        w0='FFD98A' if lit else '39466A';rr(k,232,52,236,148,'F2EEE2',2,6);rr(k,242,62,216,128,w0,0,3);cu=['E87A6A','7AB8A0','F2F0E0','8A8AC8','F2C86A'][g.integers(5)]
        if lit:
            m=n%6
            if m==0:k.drawPath(ell(330,150,24,30),fillp('6A3A4A'));k.drawPath(poly([(292,190),(306,168),(354,168),(368,190)]),fillp('6A3A4A'))
            elif m==1:rr(k,300,120,90,62,'2A3A6A',3,4);rr(k,306,126,78,50,'BFEFFF',0,0)
            elif m==2:[k.drawRect(skia.Rect.MakeLTRB(250+i*17,184-g.uniform(30,66),263+i*17,186),fillp(['C84A4A','4A7AB8','F2F0E0','5AA06A'][g.integers(4)])) for i in range(11)]
            elif m==3:k.drawPath(ell(350,170,40,18),fillp('5A4A3A'));k.drawPath(poly([(318,164),(322,140),(336,156)]),fillp('5A4A3A'));k.drawPath(poly([(352,154),(366,138),(368,162)]),fillp('5A4A3A'))
            elif m==4:[k.drawPath(ell(270+i*32,172-(i%3)*8,13,22),fillp('4E9A5E')) for i in range(6)]
            else:k.drawLine(350,62,350,96,strk('5A4A3A',4));k.drawPath(poly([(318,116),(336,92),(364,92),(382,116)]),fillp('F28A4A'))
        k.drawRect(skia.Rect.MakeLTRB(242,62,242+g.uniform(26,74),190),fillp(cu));k.drawRect(skia.Rect.MakeLTRB(458-g.uniform(26,74),62,458,190),fillp(cu));k.drawLine(350,62,350,190,strk('F2EEE2',6));k.drawRect(skia.Rect.MakeLTRB(242,62,458,190),strk(INKC,3));[k.drawLine(196+q,8,196+q,232,strk('A8ACA4',5)) for q in(0,)]
    return tex('bay%d%d%d'%(n,int(lit),c),520,260,f)
def washing(x0,x1,y,z,g,n=5):   # things pegged on a pole
    pipe(C_('B8C0C8'),[(x0,y,z),(x1,y,z)],.028,6,1);x=x0+.12
    while x<x1-.45:
        w_=g.uniform(.34,.62);h=g.uniform(.5,.95);c=['F6F4EE','E86A5A','6AA8C8','F2C86A','8AC8A0','F6F4EE','B88AC8'][g.integers(7)]
        if g.random()<.35:   # a shirt
            mesh_(C_(c),[(x,y,z),(x+w_,y,z),(x+w_+.12,y,z-.24),(x+w_-.04,y,z-.28),(x+w_-.04,y+.03,z-h*.8),(x+.04,y+.03,z-h*.8),(x+.04,y,z-.28),(x-.12,y,z-.24)],[[0,1,6,7],[1,2,3,6],[6,3,4,5],[0,6,7,7]])
        else:quad(C_(c),[(x,y+.02,z-h),(x+w_,y+.05,z-h),(x+w_,y,z),(x,y,z)])
        x+=w_+g.uniform(.08,.3)
def stairs(x0,y0,n,wd=1.5,run=3.8):   # an outside stair, zigzag, open to the street
    for f in range(n):
        s=1 if f%2==0 else -1;a=x0 if s>0 else x0+run
        for i in range(11):x=a+s*run*(i+.5)/11;z=FL*(f+(i+1)/11);box(C_('8A929A'),(x-.20,y0-wd,z-.10),(x+.20,y0,z))
        b=a+s*run;pipe(C_('B84A3E'),[(a,y0-wd,FL*f+1.0),(b,y0-wd,FL*(f+1)+1.0)],.045,6,1);pipe(C_('5E666E'),[(a,y0-wd,FL*f-.08),(b,y0-wd,FL*(f+1)-.08)],.09,6,1);[pipe(C_('B84A3E'),[(a+s*run*u,y0-wd,FL*(f+u)),(a+s*run*u,y0-wd,FL*(f+u)+1.)],.025,5,1) for u in np.linspace(0,1,8)]
        box(C_('9AA2A8'),(b-(.15 if s>0 else 1.35),y0-wd*2,FL*(f+1)-.14),(b+(1.35 if s>0 else .15),y0,FL*(f+1)));q=b+s*1.3;pipe(C_('B84A3E'),[(q,y0-wd*2,FL*(f+1)+1.),(q,y0,FL*(f+1)+1.)],.045,6,1)
    for x in(x0-1.3,x0+run+1.3):
        for y in(y0,):box(C_('5E666E'),(x-.08,y-.08,0),(x+.08,y+.08,FL*n+1.))
WINS=dict(nosy=(5.6,14.95,1.30,1.45),six=(10.7,12.75,1.35,1.40))   # x middle, z bottom, width, height of the two windows that really open
@world
def danchi(w):   # THE FLATS.  Seven floors of thin walls
    g=RG(33);w.sky=('5A6E8A','2E3558','10132E');w.cloud=('56648A',.85);w.stars=.7;w.moon=((-.42,-1,.40),.15,'D8E8FF');w.shade,w.light=(.36,.42,.66),(.86,.92,1.04);w.sun=(-.42,-.80,.58);w.fog=(45,200,.62,'4A5680');w.fig=((.97,.99,1.05),(.52,.56,.82));w.box=(1,-3,26)
    H=FL*7;wl='C9CDBE';quad(C_('5E6470',-1.),[(-60,-12.4,0),(60,-12.4,0),(60,-3.9,0),(-60,-3.9,0)]);box(C_('9A9CA0'),(-60,-3.9,-.1),(60,0,.12));box(C_('9A9CA0'),(-60,-15,-.1),(60,-12.4,.12))
    for x in np.arange(-56,56,3.2):box(C_('E8E4D8'),(x,-8.2,.0),(x+1.6,-8.05,.012))
    # left half: corridors along the front
    for f in range(7):
        z=FL*f;box(C_('AEB4AC'),(-13.4,-1.55,z-.18),(3.2,0,z))
        for i in range(3):
            x=-12.6+i*5.27;lit=g.random()<.55;q=int(g.integers(60))+f*7+i;quad(T_(bay(q%12,g,lit,i%2),'FFFFFF',0),[(x,.0,z),(x+5.27,.0,z),(x+5.27,.0,z+FL-.18),(x,.0,z+FL-.18)])
            if lit:quad(C_('FFD98A',1.7),[(x+2.52,-.012,z+.80),(x+3.45,-.012,z+.80),(x+3.45,-.012,z+1.9),(x+2.52,-.012,z+1.9)]) if q%6 not in(0,1,3) else 0
            m=(f*3+i)%6
            if m==0:washing(x+1.8,x+4.8,-1.30,z+2.25,g)
            elif m==1:[(cyl(C_('B8603E'),(x+2.6+j*.42,-.30,z),.13,.24,.17,9),ball(C_(['4E9A5E','3E8A72'][j%2]),(x+2.6+j*.42,-.30,z+.44),.21,(1,1,1.15),7)) for j in range(4)]
            elif m==2:place(w,lambda:bike(['C84A4A','4A8AB8','3E9A7A'][f%3]),84,(x+3.2,-.42,z))
            elif m==3:obox(C_(['E8A0A8','A8C8E8','F2E0B0'][f%3]),(x+3.4,-1.62,z+.72),(1.5,.16,.95));obox(C_('FFFFFF'),(x+3.4,-1.53,z+1.13),(1.52,.40,.12))
            elif m==4:acu(x+3.6,-.28,z);box(C_('B87A4A'),(x+2.2,-.55,z),(x+2.75,-.10,z+.42))
            else:washing(x+.4,x+4.2,-1.30,z+2.25,g);cyl(C_('4A6A9A'),(x+1.7,-.3,z),.12,.5,.14,9)
        box(C_(wl),(-13.4,-1.62,z),(3.2,-1.50,z+.95));box(C_('8A9298'),(-13.4,-1.66,z+.95),(3.2,-1.46,z+1.02));box(C_('A84A3E') if f==5 else C_('8E9A92'),(-13.4,-1.63,z+.30),(3.2,-1.62,z+.42))
        for x in(-7.4,-2.1):box(C_('B8BEB4'),(x-.12,-1.6,z),(x+.12,-1.3,z+FL-.18))
        ball(C_('FFF2C8',4.5),(-10,-.8,z+FL-.30),.11,(1.4,1,.5),8);ball(C_('FFF2C8',4.5),(.4,-.8,z+FL-.30),.11,(1.4,1,.5),8)
        if f in(2,4,5):w.lamp((-10,-1.,z+2.3),'FFDFA0',3.6);w.lamp((.4,-1.,z+2.3),'FFDFA0',3.6)
    # right half: plain wall, windows straight onto the drop
    ho=list(WINS.values());xs=np.unique(np.r_[3.2,14.2,[v for h in ho for v in(h[0]-h[2]/2,h[0]+h[2]/2)]]);zs=np.unique(np.r_[0,H,[v for h in ho for v in(h[1],h[1]+h[3])]])
    for a,b in zip(xs[:-1],xs[1:]):
        for c,d in zip(zs[:-1],zs[1:]):
            if any(abs((a+b)/2-h[0])<h[2]/2 and h[1]<(c+d)/2<h[1]+h[3] for h in ho):continue
            quad(T_('plaster','D6DACB',0,1.),[(a,0,c),(b,0,c),(b,0,d),(a,0,d)],[(a/5,c/5),(b/5,c/5),(b/5,d/5),(a/5,d/5)])
    for k,(x,z,ww,hh) in WINS.items():
        x0,x1=x-ww/2,x+ww/2;c='F2B86A' if k=='six' else '7A9A8A';G_=1.25 if k=='six' else .0
        quad(C_(c,G_),[(x0-.6,1.5,z-.7),(x1+.6,1.5,z-.7),(x1+.6,1.5,z+hh+.5),(x0-.6,1.5,z+hh+.5)]);[quad(C_('D89A5A' if k=='six' else '4E6E66',G_*.9),[(q,0,z-.7),(q,1.5,z-.7),(q,1.5,z+hh+.5),(q,0,z+hh+.5)]) for q in(x0-.6,x1+.6)];quad(C_('B87A4A' if k=='six' else '3E524E',G_*.8),[(x0-.6,0,z-.7),(x1+.6,0,z-.7),(x1+.6,1.5,z-.7),(x0-.6,1.5,z-.7)]);quad(C_('E8C08A' if k=='six' else '5E7E72',G_),[(x0-.6,0,z+hh+.5),(x1+.6,0,z+hh+.5),(x1+.6,1.5,z+hh+.5),(x0-.6,1.5,z+hh+.5)])
        for p,q in(((x0-.10,z-.10),(x1+.10,z)),((x0-.10,z+hh),(x1+.10,z+hh+.10)),((x0-.10,z),(x0,z+hh)),((x1,z),(x1+.10,z+hh))):box(C_('F2F0E4'),(p[0],-.10,p[1]),(q[0],.12,q[1]))
        box(C_('E2E0D2'),(x0-.2,-.26,z-.16),(x1+.2,.0,z-.09))
        if k=='six':[(rr_:=0) or box(C_(cc,1.),(xx,1.46,z+hh*.45),(xx+.34,1.49,z+hh*.45+.42)) for xx,cc in((x-.45,'C84A4A'),(x+.12,'4A7AB8'))]
    for f in range(7):
        for i,x in enumerate((5.6,8.15,10.7,13.0)):
            z=FL*f+.95
            if any(abs(x-h[0])<1.2 and abs(z+.7-h[1]-h[3]/2)<1.6 for h in ho):continue
            lit=g.random()<.42;q=int(g.integers(12));ww=1.25 if i<3 else 1.0;box(C_('F2F0E4'),(x-ww/2-.1,-.09,z-.1),(x+ww/2+.1,.02,z+1.45));a=.52;quad(T_(bay(q,g,lit,2),'FFFFFF',1.35 if lit else 0),[(x-ww/2,-.10,z),(x+ww/2,-.10,z),(x+ww/2,-.10,z+1.35),(x-ww/2,-.10,z+1.35)],[(.468,.27),(.878,.27),(.878,.76),(.468,.76)])
            m=(f*5+i*3)%7
            if m==0:acu(x+.1,-.30,z-.95)
            elif m==1:washing(x-.85,x+.85,-.75,z+.9,g);[pipe(C_('8A9298'),[(x+s*.8,0,z+.9),(x+s*.8,-.78,z+.9)],.02,5,1) for s in(-1,1)]
            elif m==2:box(C_('B8603E'),(x-.6,-.40,z-.34),(x+.6,-.12,z-.10));[ball(C_(['4E9A5E','E86A7A','F2C86A'][j%3]),(x-.45+.22*j,-.27,z-.02),.13,n=6) for j in range(5)]
            elif m==3:n=8;[quad(C_(['C84A4A','F2EEE0'][j%2]),[(x-.8+1.6*j/n,-.85,z+1.3),(x-.8+1.6*(j+1)/n,-.85,z+1.3),(x-.8+1.6*(j+1)/n,-.02,z+1.72),(x-.8+1.6*j/n,-.02,z+1.72)]) for j in range(n)]
            elif m==4:turned(lambda:(ball(C_('E8ECF0'),(0,0,0),.34,(1,.28,1),10),pipe(C_('8A9298'),[(0,0,0),(0,-.32,.06)],.02,5,1)),Rz(-30,20),(x+.75,-.45,z+.1))
    pipe(C_('8E9AA0'),[(3.45,-.10,0),(3.45,-.10,H)],.07,8,1);pipe(C_('8E9AA0'),[(13.9,-.10,0),(13.9,-.10,H)],.07,8,1);box(C_('C2C6B8'),(-13.4,.02,0),(-13.38,9,H));box(C_('B8BCB0'),(14.2,0,0),(14.22,9,H));box(C_('8A9094'),(-13.4,.0,H-.02),(14.2,9,H))
    box(C_('D8DCCE'),(-13.6,-.25,H-.1),(14.4,.10,H+.75));box(C_('A84A3E'),(-13.6,-.27,H+.30),(14.4,-.25,H+.44));nm=tex('dan',120,120,lambda c:(c.drawCircle(60,60,54,fillp('A84A3E')),words(c,'7',60,60,90,'F6F2E4',BO)),'D6DACB');card(T_(nm,'FFFFFF',0),(13.1,-.14,H-1.0),1.4,1.4)
    stairs(-13.1,-1.62,7,1.35,3.6)
    for x,y in((-9,5),(-4.6,6)):tank(x,y,H,1.05)
    for x,h in((-11.5,3.4),(0,4.2),(7,3.2),(12.6,3.8)):pipe(C_('4A5060'),[(x,3,H),(x,3,H+h)],.035,5,1);[pipe(C_('4A5060'),[(x-.5+.05*j,3,H+h-.25*j),(x+.5-.05*j,3,H+h-.25*j)],.018,5,1) for j in range(4)]
    box(C_('C2C6B8'),(2,4,H),(5,7,H+2.6));box(C_('8A9094'),(1.8,3.8,H+2.6),(5.2,7.2,H+2.8))
    lampost(w,-5.5,-4.4,-1);lampost(w,4.4,-4.4,-1);box(C_('D8483E'),(12.4,-1.2,.12),(13.5,-.35,2.1));quad(C_('E8FBFF',2.),[(12.5,-1.22,.75),(13.4,-1.22,.75),(13.4,-1.22,1.95),(12.5,-1.22,1.95)]);w.lamp((13,-2.2,1.4),'BFEFFF',4.);[ball(C_(cc,1.4),(12.66+.24*(j%4),-1.25,1.05+.42*(j//4)),.075,(1,.5,1.5),6) for j,cc in enumerate(['E8505A','F2C86A','5AB88A','E88ABA']*2)]
    place(w,lambda:bike('C84A4A'),70,(1.,-2.4,.12));place(w,lambda:bike('4A8AB8'),76,(1.9,-2.4,.12));[cyl(C_('6A8A9A'),(6.8+q*.8,-.7,.12),.30,.8,.33,12) for q in(0,1)]
    # the other side of the road
    for i,x in enumerate(range(-38,46,13)):
        if x==1:continue
        cell(w,900+i,x+.5,-21,5.4,4.6,0,None,[0,3,0,7,0,8,0][i%7])
    walls_=WT.walls;walls_(4,-4.2,-26,7.4,-16,0,14.4,1.);box(C_('A8A498'),(-4.6,-26.4,14.4),(7.8,-15.6,14.9));tank(5.6,-24,14.9,1.);box(C_('8E8A9A'),(-4.6,-15.75,14.9),(7.8,-15.6,15.35))
    skyline(-62,-130,130,5,['3A456A','343E62','424C74'],'E8D8A8',(8,19),.10);skyline(62,-130,130,8,['3A456A','343E62','424C74'],'E8D8A8',(20,46),.10)
    w.pal=drained(.80,(.97,1.,1.04),1.)
@world
def mizo(w):   # NINE STREETS DOWN.  The river everybody forgot.  Somebody has made it nice
    g=RG(41);w.sky=('0E2A3A','0A1C2E','061222');w.stars=0;w.cloud=('0E2A3A',0.);w.shade,w.light=(.34,.52,.62),(.46,.64,.72);w.sun=(.1,-.2,1);w.fog=(12,62,.92,'0E4450');w.fig=((.84,.98,1.0),(.36,.54,.68))
    br=tex('sewer',320,320,lambda c:[(rr(c,((j%2)*.5+i-.5)*80+3,j*40+3,74,34,['4E8A86','3E7678','5E9A8E','468082'][(i*5+j*3+i*j)%4],5,3,'16343E')) for j in range(8) for i in range(5)],'16343E')
    R=3.3;A_=np.radians(np.linspace(-12,192,19));Y=np.arange(-8,86,2.);V=[(R*math.cos(a),y,.9+R*math.sin(a)*.92) for y in Y for a in A_];n=len(A_);i=np.arange(len(V)).reshape(len(Y),n);N=[(-math.cos(a),0,-math.sin(a)) for y in Y for a in A_];mesh_(T_(br,'FFFFFF',0),V,np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4),N,[(j/18*3.4,y/3.) for y in Y for j in range(n)])
    quad(C_('0E6A72',-2.),[(-3.4,-9,0),(3.4,-9,0),(3.4,90,0),(-3.4,90,0)]);nm=['BAKER ST','FISH ST','OLD ST','MOON ST','TEA ST','FOX ST','SALT ST','BELL ST','CROW ST']
    for s in(-1,1):box(T_('slab','6AA098',0,1.4),(s*3.4 if s<0 else 2.15,-9,-.4),(-2.15 if s<0 else 3.4,90,.30));pipe(C_('E8803E'),[(s*2.95,-9,2.0),(s*2.95,90,2.0)],.13,9,1);[cyl(C_('B8522E'),(s*2.95,y,1.86),.19,.28,n=10) for y in np.arange(-6,88,5.)];pipe(C_('4AC0A8'),[(s*2.6,-9,3.0),(s*2.6,90,3.0)],.07,7,1)
    for j,y in enumerate(np.arange(1.,82,8.)):   # each street has a grate, a name and its own colour of light
        cl=['FFC86A','8AE8F0','FF9A7A','FFE08A','A8F0B0','FFB0D0'][j%6];pipe(C_('2E6468'),[(3.2*math.cos(a),y,.9+3.2*math.sin(a)*.92) for a in np.linspace(0,math.pi,13)],.16,7,2);z=3.86
        quad(C_(cl,4.),[(-.55,y+1.6,z),(.55,y+1.6,z),(.55,y+2.7,z),(-.55,y+2.7,z)]);[box(C_('1E3A42'),(-.6,y+1.62+.18*q,z-.05),(.6,y+1.69+.18*q,z-.01)) for q in range(7)];w.lamp((0,y+2.1,2.6),cl,5.4)
        t=tex('st%d'%j,220,70,lambda c,j=j:(c.drawRoundRect(skia.Rect.MakeLTRB(3,3,217,67),8,8,strk('FFFFFF',5)),words(c,nm[j%9],110,35,36,'FFFFFF',BO)),['2E6AB8','B83E4A','2E8A6A','8A4AA8'][j%4]);box(C_('F2F0E4'),(-1.02,y-.17,2.92),(1.02,y-.11,3.60));card(T_(t,'FFFFFF',1.15),(0,y-.19,3.26),1.96,.62)
        sd=1 if j%2 else -1;yy=y+4.6   # somebody lives here
        cyl(C_('0A2028'),(sd*3.0,yy,1.25),.01,.01);turned(lambda:(cyl(C_('0A1E28'),(0,0,0),.72,.10,n=18),pipe(C_('6AA098'),[(.78*math.cos(a),.78*math.sin(a),.06) for a in np.linspace(0,6.283,19)],.12,7,1)),Rz(90 if sd>0 else -90)@Rz(0,90),(sd*2.95,yy,1.35))
        for q in range(4):x=sd*(2.35+.3*(q%2));h=.18+.10*q;cyl(C_('F2EAD0'),(x,yy+1.5+q*.32,.30),.035,h,n=6);ball(C_(['4AF0C8','FF9ACB','8AE0FF'][j%3],1.9),(x,yy+1.5+q*.32,.30+h),.12,(1,1,.62),8)
        if j%3==1:lantern((sd*2.3,yy+.3,2.55),.20,'FF9A4A',1.2,string=.6)
        if j%3==2:box(C_('B87A4A'),(sd*2.75-.3,yy-.9,.30),(sd*2.75+.3,yy-.2,.62));[pipe(C_('5AB84A'),[(sd*2.75-.22,yy-.78+q*.12,.66),(sd*2.75+.22,yy-.76+q*.12,.68)],.05,7,2) for q in range(5)]
def digger(w):   # a yellow one, asleep.  arm towards -y
    ye=C_('F2B02E');dk=C_('2A2438');[box(dk,(s*1.05-.32,-1.6,0),(s*1.05+.32,1.6,.75)) for s in(-1,1)];[cyl_x(dk,(s*1.05,y,.38),.40,.70) for s in(-1,1) for y in(-1.55,1.55)];box(ye,(-1.15,-1.0,.85),(1.15,1.7,1.7));box(ye,(-1.1,-1.1,1.7),(.05,.55,3.0));box(C_('9AD0E0'),(-1.02,-1.13,1.95),(-.05,-1.10,2.85));box(C_('9AD0E0'),(-1.13,-.95,1.95),(-1.10,.45,2.85));box(dk,(.3,.8,1.7),(1.1,1.7,2.2));pipe(ye,[(.6,-.9,1.6),(.6,-2.6,3.6),(.6,-4.3,3.2)],[.26,.30,.20],8,5);pipe(ye,[(.6,-4.3,3.3),(.6,-4.9,1.2)],[.20,.15],8,2);mesh_(dk,[(.0,-5.1,1.3),(1.2,-5.1,1.3),(1.2,-4.5,.4),(.0,-4.5,.4),(.0,-4.3,1.2),(1.2,-4.3,1.2)],[[0,1,2,3],[3,2,5,4],[0,3,4,4],[1,2,5,5]])
def cyl_x(k,c,r,h):turned(lambda:cyl(k,(0,0,-h/2),r,h,n=16),Rz(90)@Rz(0,90),c)
@world
def genba(w):   # BUILDING SITE, NIGHT SHIFT.  White floodlight, violet dark, red steel
    g=RG(52);w.sky=('5A3E7A','2A1E52','0C0A24');w.cloud=('5A4482',.9);w.stars=.4;w.moon=((.55,1,.62),.09,'FFE8C8');w.shade,w.light=(.46,.42,.72),(1.0,.97,.95);w.sun=(-.45,-.50,.74);w.fog=(26,110,.80,'4A3A70');w.fig=((1.02,.99,.98),(.56,.50,.82));w.box=(0,8,22)
    quad(C_('A8A0A4',-1.),[(-40,-20,0),(40,-20,0),(40,60,0),(-40,60,0)]);red='C8483A';dk='8A2A34'
    def beam(p,q,s=.34,c=red):   # an I-beam between two points
        p,q=np.array(p,float),np.array(q,float);d=q-p;L=np.linalg.norm(d);d/=L;u=np.array([0,0,1.]) if abs(d[2])<.9 else np.array([0,1.,0]);sd=np.cross(d,u);sd/=np.linalg.norm(sd);u=np.cross(sd,d);R_=np.stack([sd,d,u],1);turned(lambda:(box(C_(c),(-s/2,0,s*.38),(s/2,L,s/2)),box(C_(c),(-s/2,0,-s/2),(s/2,L,-s*.38)),box(C_(dk),(-s*.08,0,-s*.38),(s*.08,L,s*.38))),R_,p)
    X=(-8.5,-2.9,2.9,8.5);Y=(3.5,9.8,16.2)
    for x in X:
        for y in Y:
            if abs(x)<5 and y<12:continue
            beam((x,y,0),(x,y,13.5));box(C_('9A94A0'),(x-.4,y-.4,0),(x+.4,y+.4,.25))
    for z in(6.2,12.4):
        for y in Y:
            if z<7 and y<4:continue
            beam((-9.5,y,z),(9.5,y,z))
        for x in X:beam((x,2.6 if z>7 else 8.8,z),(x,17,z),.30)
    [beam((-8.5,16.2,a),(-2.9,16.2,b),.16) for a,b in((.3,6.),(6.4,12.2))];box(C_('B8A890'),(2.9,9.8,6.42),(9.2,16.2,6.55));box(C_('B8A890'),(-9.2,9.8,12.6),(-2.9,16.2,12.75))
    # scaffold and blue sheets at the back
    for x in np.arange(-15,15.1,2.5):[pipe(C_('B8C0D0'),[(x,y,0),(x,y,11)],.045,6,1) for y in(19,20.2)]
    for z in(2.2,4.4,6.6,8.8):[pipe(C_('B8C0D0'),[(-15,y,z),(15,y,z)],.045,6,1) for y in(19,20.2)];box(T_('wood','C89A6A',0,1),(-15,19.1,z-.08),(15,20.1,z))
    for i,x in enumerate(np.arange(-15,15,3.)):quad(C_(['3E7AC8','3570B8','4886D0'][i%3]),[(x,20.3,.4+(i%3)*.3),(x+2.95,20.35,.4),(x+2.95,20.3,10.6),(x,20.3,10.8-(i%2)*.4)])
    # hoarding with his face on it
    po=mayor()
    for s in(-1,1):
        box(C_('F2F0EA'),(s*15-.08,-8,0),(s*15+.08,19,2.9));box(C_('E8A02E'),(s*15-.1,-8,2.6),(s*15+.1,19,2.9))
        for y in(1,6,11,16):quad(T_(po,'FFFFFF',0),[(s*14.88,y+s*.85,.35),(s*14.88,y-s*.85,.35),(s*14.88,y-s*.85,2.5),(s*14.88,y+s*.85,2.5)])
    for x,y in((-10.5,1.),(10.5,1.),(-6.2,17.6),(6.2,17.6)):   # floodlights
        [pipe(C_('4A4460'),[(x,y,3.9),(x+.7*math.cos(a),y+.7*math.sin(a),0)],.05,6,1) for a in(.3,2.4,4.5)];d=np.array([-x*.7,6-y,-3.]);a=math.degrees(math.atan2(d[1],d[0]))-90
        for q in(-.55,.55):turned(lambda q=q:(box(C_('F2C02E'),(q-.42,-.16,-.32),(q+.42,.10,.32)),quad(C_('FFFFF0',6.),[(q-.35,.11,-.25),(q+.35,.11,-.25),(q+.35,.11,.25),(q-.35,.11,.25)])),Rz(a,-22),(x,y,4.2))
        w.lamp((x*.72,y+(6-y)*.35,3.),'FFF2D8',7.5)
    place(w,lambda:digger(w),38,(-10.6,11.6,0));[turned(lambda j=j:(cyl(C_('B8B2B0'),(0,0,-1.3),.62,2.6,n=18,cap=0),cyl(C_('5A5468'),(0,0,-1.28),.46,2.56,n=18)),Rz(20)@Rz(0,90),(9.6+(j%3)*1.28-(.64 if j>2 else 0)*-1,13.4,.62+(1.10 if j>2 else 0))) for j in range(5)]
    for i,(x,y) in enumerate(((-4.4,1.8),(4.6,1.4),(-5.6,8.8),(5.8,9.2),(-1.9,12.6),(2.6,13.0))):cone(x,y)
    for i in range(7):box(T_('wood','D8A86A',0,1),(5.4,1.8+i*.02,.02+i*.13),(9.4,3.0+i*.02,.13+i*.13))
    for y in(-3.,):[(box(C_('F2C02E'),(x,y-.04,.75),(x+1.5,y+.04,1.0)),*[box(C_('2A2438'),(x+.2+.45*q,y-.05,.75),(x+.38+.45*q,y+.05,1.0)) for q in range(3)],[pipe(C_('8A8498'),[(x+q,y,0),(x+q,y,1.05)],.03,5,1) for q in(.1,1.4)]) for x in(-9,-7,6,8)]
    # the crane
    for s,t in((-.7,-.7),(.7,-.7),(.7,.7),(-.7,.7)):pipe(C_('F2C02E'),[(15.5+s,24+t,0),(15.5+s,24+t,34)],.10,6,1)
    for i in range(16):a=i*2.1;[pipe(C_('F2C02E'),[(15.5-.7*q,23.3,a),(15.5+.7*q,23.3,a+2.1)],.05,5,1) for q in(1 if i%2 else -1,)]
    [pipe(C_('F2C02E'),[(24,24,34+z),(-16,20,34+z)],.12,6,1) for z in(0,1.3)];[pipe(C_('F2C02E'),[(24-i*2,24-.2*i,34+(i%2)*1.3),(22-i*2,23.8-.2*i,34+((i+1)%2)*1.3)],.05,5,1) for i in range(20)];ball(C_('FF4A3A',4.),(-16,20,35.8),.22,n=6);pipe(C_('E8E4F0'),[(-6,21,34),(-6,21,20)],.05,5,1);box(C_('F2C02E'),(-6.3,20.8,19.2),(-5.7,21.2,20))
    box(C_('F2F0EA'),(-15,-9.1,0),(15,-9.,2.9));box(C_('E8A02E'),(-15,-9.12,2.6),(15,-8.98,2.9));[quad(T_(po,'FFFFFF',0),[(x+.85,-8.96,.35),(x-.85,-8.96,.35),(x-.85,-8.96,2.5),(x+.85,-8.96,2.5)]) for x in(-12,-6,6,12)];[box(C_('C8483A'),(x-.12,-9.2,0),(x+.12,-8.9,3.6)) for x in(-3,3)];box(C_('C8483A'),(-3.2,-9.2,3.4),(3.2,-8.9,3.8))
    [cell(w,1200+i,x,-20-3*(i%2),5.2,4.6,0,None,[0,4,7,0,8,3][i%6]) for i,x in enumerate(range(-32,34,13))];skyline(-48,-110,110,23,['4A3C72','42356A','54447E'],'FFDFA8',(12,38),.13)
    skyline(66,-110,110,17,['4A3C72','42356A','54447E'],'FFDFA8',(16,48),.13);[skyline_side(s,g) for s in(-1,1)]
def skyline_side(s,g):
    for i in range(7):y=-10+i*12+g.uniform(-2,2);h=g.uniform(9,26);x=s*g.uniform(28,36);c=['4A3C72','42356A','54447E'][i%3];box(C_(c),(x-4,y-4.5,0),(x+4,y+4.5,h));kroof(tl_(i),x-4,x+4,y-4.5,y+4.5,h,3.,.5,.3) if i%2 else tank(x,y,h,1.1);[quad(C_('FFDFA8',1.6),[(x-s*4.05,y-3+q*1.6,z),(x-s*4.05,y-2.2+q*1.6,z),(x-s*4.05,y-2.2+q*1.6,z+1.2),(x-s*4.05,y-3+q*1.6,z+1.2)]) for q in range(4) for z in np.arange(2,h-2,2.6) if g.random()<.3]
# ------------------------------------------------------------------ the railway that isn't there
def _path():
    P=[(0,y,.42) for y in np.arange(-40,30,2.)]
    for u in np.linspace(0,1,40)[1:]:q=u*u*(3-2*u);P.append((3.5*math.sin(u*3.1),30+92*u,.42+27*q))
    R=15.;y0=122+8;z0=27.42;P+=[(3.5*math.sin(3.1),y,z0) for y in(124,126,128)]
    for a in np.linspace(0,2*math.pi,72)[1:]:P.append((.15+7*a/6.283,y0+R*math.sin(a),z0+R*(1-math.cos(a))))
    for u in np.linspace(0,1,56)[1:]:q=u*u*(3-2*u);P.append((7.15+9*math.sin(u*math.pi)*1.+0*u,y0+4+128*u,z0+(1.0-z0)*q))
    P+=[(7.15,y0+132+q,1.0) for q in np.arange(3,260,3.)]
    return np.array(P,float)
_K=_path();_K=np.array([[np.convolve(np.pad(_K[:,j],3,'edge'),np.ones(7)/7,'valid')[i] for j in range(3)] for i in range(len(_K))])
_Q=np.r_[0,np.cumsum(np.linalg.norm(np.diff(_K,axis=0),axis=1))];SEA0=70.   # length along the line; the ramp starts near s=70
TS=np.arange(0,_Q[-1],.5);TP=np.stack([np.interp(TS,_Q,_K[:,j]) for j in range(3)],1)
for _ in range(3):TP=np.stack([np.convolve(np.pad(TP[:,j],4,'edge'),np.ones(9)/9,'valid') for j in range(3)],1)
TT=np.gradient(TP,axis=0);TT/=np.linalg.norm(TT,axis=1)[:,None];TU=np.zeros_like(TT);_u=np.array([0,0,1.])
for i in range(len(TT)):
    _u=_u-TT[i]*(_u@TT[i]);_u/=np.linalg.norm(_u);TU[i]=_u
    if TT[i][2]**2<.5 and _u[2]>0:q=np.array([0,0,1.])-TT[i]*TT[i][2];q/=np.linalg.norm(q);_u=_u*.92+q*.08
LOOP=(float(TS[np.argmax(TP[:,2]>27.3)]),float(TS[np.argmax((TP[:,1]>136)&(TS>_Q[60]+100))]))
def TR(s):   # -> point on the line, and axes: right, forward, up.  before 0 it runs straight back to the station
    if s<0:p,R=TR(0.);return p+R[:,1]*s,R
    i=min(max(s/.5,0),len(TS)-1.001);k=int(i);f=i-k;p=TP[k]*(1-f)+TP[k+1]*f;t=TT[k]*(1-f)+TT[k+1]*f;t=t/np.linalg.norm(t);u=TU[k]*(1-f)+TU[k+1]*f;u=u-t*(u@t);u/=np.linalg.norm(u);return p,np.stack([np.cross(t,u),t,u],1)
_CL={}
def cloudshape(k):   # one heap of cloud, all one skin, flat underneath
    if k not in _CL:
        g=RG(700+k);C=[]
        for i in range(11):a=g.uniform(-1,1);C.append((a*1.25,g.uniform(-.42,.42),.10+.55*(1-abs(a))*g.uniform(.5,1.),g.uniform(.26,.46)*(1.15-.45*abs(a))))
        f=lambda p:np.maximum(SU(.07,*[np.linalg.norm(p-np.array(c[:3]),axis=1)-c[3] for c in C]),-p[:,2]-.10-.04*np.sin(p[:,0]*5));P=Part(f,(-1.8,-1.,-.3),(1.8,1.,1.35),.055,['x'],('FFFFFF','FFFFFF'),1.);_CL[k]=(np.asarray(P.v,float),np.asarray(P.f),np.asarray(P.n,float))
    return _CL[k]
def cloud(p,s,k,c='E8ECFF',yaw=0,sz=1.):
    v,f,n=cloudshape(k%5);R=Rz(yaw);mesh_(C_(c),(v*[s,s,s*sz])@R.T+np.array(p),np.c_[f,f[:,2]],n@R.T)
def rails(i0,i1):
    for s in(-1,1):pipe(C_('E8F0FF'),[TP[i]+(np.cross(TT[i],TU[i])*s*.60+TU[i]*.10) for i in range(i0,i1,2 if i1-i0>40 else 1)],.065,6,1,1.,(0,0,1))
    for i in range(i0,i1,2):
        p,R=TR(TS[i]);turned(lambda:box(C_('8A4E4A'),(-.95,-.13,-.10),(.95,.13,.04)),R,p)
def terminus(w):   # WHERE THE LINE BEGINS.  A platform, a station house, a footbridge, a signal box, and a fishing village that never sleeps
    g=RG(47);y0,y1=-66.,-9.;pz=.62;WD=lambda c='C88A5A':T_('wood',c,0,1.5);P0=TR(0)[0];X0=float(P0[0]);TL='2A8A8A';DK='1A4A5A'
    for q in(-1,1):pipe(C_('E8F0FF'),[(X0+q*.60,y,P0[2]+.10) for y in(-72,P0[1]+.5)],.065,6,1)
    for y in np.arange(-72,P0[1]+.5,1.):box(C_('8A4E4A'),(X0-.95,y-.13,P0[2]-.10),(X0+.95,y+.13,P0[2]+.04))
    [pipe(C_('5A3A56'),[(X0+q*.7,y,.3),(X0+q*1.,y,-1)],.09,6,1) for q in(-1,1) for y in np.arange(-70,-6,5.)]
    box(C_('C8283E'),(X0-1.2,-73.2,.5),(X0+1.2,-72.6,1.5));[ball(C_('FF5A4A',4.),(X0+q*.8,-72.5,1.3),.16,(1,.6,1),8) for q in(-1,1)]   # buffers
    # platform
    for i,y in enumerate(np.arange(y0,y1,.62)):box(T_('wood',['C88A5A','B87A52','D89A66'][i%3],0,1.5),(-9.2,y,pz-.12),(-1.35,y+.58,pz))
    box(C_('F2C14E'),(-1.95,y0,pz),(-1.70,y1,pz+.014));box(C_('6A4048'),(-9.2,y0,pz-.45),(-1.35,y1,pz-.12));[box(C_('5A3440'),(x-.14,y-.14,-1),(x+.14,y+.14,pz-.12)) for x in(-8.6,-5.2,-1.8) for y in np.arange(y0+.5,y1,4.4)]
    def canopy(a,b):   # red tin roof on teal posts, lit from underneath
        for y in np.arange(a+1,b,3.7):
            for x in(-7.6,-4.6):cyl(C_(TL),(x,y,pz),.09,3.,n=10);cyl(C_(DK),(x,y,pz),.17,.32,n=10)
            pipe(C_(TL),[(-4.6,y,pz+2.4),(-3.6,y,pz+2.86),(-2.3,y,pz+3.0)],.06,7);pipe(C_(TL),[(-7.6,y,pz+3.0),(-2.3,y,pz+3.0)],.05,6)
        V=[];n=2
        for y in(a,b):V+=[(-8.7,y,pz+3.02),(-5.6,y,pz+4.05),(-1.7,y,pz+3.02),(-1.7,y,pz+2.88),(-8.7,y,pz+2.88)]
        mesh_(C_('C8344A'),V,[[q,5+q,5+(q+1)%5,(q+1)%5] for q in range(5)]+[[0,1,2,3],[0,3,4,4],[5,8,7,6],[5,9,8,8]]);[pipe(C_('8A1E3E'),[(-8.7,y,pz+3.05),(-5.6,y,pz+4.08),(-1.7,y,pz+3.05)],.045,6,1) for y in np.arange(a,b+.01,.9)];box(C_('F6F2E4'),(-1.76,a,pz+2.66),(-1.66,b,pz+2.98))
        for y in np.arange(a+1.6,b,3.2):ball(C_('FFF2C0',4.5),(-3.2,y,pz+2.78),.16,(1.5,1,.5),8);w.lamp((-3.2,y,pz+2.3),'FFC96A',5.2)
    canopy(-34.,-12.);canopy(-62.,-44.)
    nm=tex('stn2',300,110,lambda c:(c.drawRect(skia.Rect.MakeLTRB(0,78,300,96),fillp('2A8A8A')),words(c,'おわり',150,40,54,'1A1A3A')),'FFFFFF')
    for y in(-15.,-29.,-48.):[box(C_(DK),(-4.05,y+q-.05,pz),(-3.95,y+q+.05,pz+2.0)) for q in(-.95,.95)];box(C_(DK),(-4.06,y-1.0,pz+1.1),(-3.94,y+1.0,pz+1.95));[card(T_(nm,'FFFFFF',1.35),(-4.0+q*.08,y,pz+1.52),1.86,.70,90*q) for q in(-1,1)]
    for y in(-18.5,-25.,-52.):box(WD('E0A06A'),(-6.9,y,pz+.42),(-6.4,y+1.8,pz+.50));box(WD('E0A06A'),(-6.95,y,pz+.5),(-6.88,y+1.8,pz+1.02));[box(C_(DK),(-6.85,y+q,pz),(-6.45,y+q+.08,pz+.42)) for q in(.1,1.6)]
    for y,c in((-21.6,'D83A4A'),(-22.8,'3A6AC8')):box(C_(c),(-7.9,y,pz),(-7.1,y+1.0,pz+1.9));quad(C_('E8FAFF',2.2),[(-7.08,y+.1,pz+.85),(-7.08,y+.9,pz+.85),(-7.08,y+.9,pz+1.75),(-7.08,y+.1,pz+1.75)]);[ball(C_(['F2B83A','E8505A','5AC88A','F6F2E4'][q%4],1.3),(-7.06,y+.2+.2*(q%4),pz+1.05+.3*(q//4)),.07,(.5,1,1.5),6) for q in range(8)];w.lamp((-6.3,y+.5,pz+1.3),'CFEFFF',2.6)
    [box(C_(c),(x,y,pz),(x+sx,y+sy,pz+h)) for x,y,sx,sy,h,c in((-5.6,-13.4,.8,.5,.55,'8A4A3A'),(-5.5,-13.3,.6,.4,1.0,'C8A04A'),(-5.9,-37.,.9,.6,.6,'3E6A8A'),(-8.2,-38.,1.2,1.,.9,'A8704E'),(-7.0,-39.,.8,.8,.7,'8A5A4A'))]
    # station house, on the landward side
    def lit(x0,x1,z0,z1,y=None,x=None,c='FFD98A'):
        q=[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)] if x is None else [(x,x0,z0),(x,x1,z0),(x,x1,z1),(x,x0,z1)];quad(C_(c,1.9),q);m=[(q[0][0]+q[1][0])/2,(q[0][1]+q[1][1])/2];pipe(C_('4A2E3A'),[(*m,z0),(*m,z1)],.05,4,1);pipe(C_('4A2E3A'),[(*q[0][:2],(z0+z1)/2),(*q[1][:2],(z0+z1)/2)],.05,4,1)
    box(C_('6A5A78'),(-25,-60,-1),(-9.2,-10,pz-.05));hx,hy=-15.5,-32.
    box(WD('E8D2B0'),(hx-4.5,hy-8,pz),(hx+4.5,hy+8,pz+3.6));box(C_('8A4E3E'),(hx-4.6,hy-8.1,pz),(hx+4.6,hy+8.1,pz+.9));kroof(tl_(1),hx-4.5,hx+4.5,hy-8,hy+8,pz+3.5,2.6,1.1,.35);box(WD('E8D2B0'),(hx-2.4,hy-4,pz+4.6),(hx+2.4,hy+4,pz+7.));kroof(tl_(1),hx-2.4,hx+2.4,hy-4,hy+4,pz+6.9,1.9,.9,.4)
    [lit(hy+q-.8,hy+q+.8,pz+1.2,pz+2.9,x=hx+4.54) for q in(-6.4,-4.,4.,6.4)];[lit(hy+q-.6,hy+q+.6,pz+5.2,pz+6.5,x=hx+2.44) for q in(-2.6,0,2.6)];[lit(hx+q-.8,hx+q+.8,pz+1.2,pz+2.9,y=hy+8.04) for q in(-2.6,0,2.6)];box(C_('3A2434'),(hx+4.5,hy-1.4,pz),(hx+4.56,hy+1.4,pz+2.7));quad(C_('FFE6B0',1.6),[(hx+4.58,hy-1.1,pz),(hx+4.58,hy+1.1,pz),(hx+4.58,hy+1.1,pz+2.4),(hx+4.58,hy-1.1,pz+2.4)]);w.lamp((hx+6.4,hy,pz+1.8),'FFC56A',9.);[lantern((hx+5.2,hy+q,pz+2.8),.30,'FF6A4A',1.2,string=.4) for q in(-2.2,2.2)]
    ck=tex('clock2',200,200,lambda c:(c.drawCircle(100,100,96,fillp('FFF6D8')),c.drawCircle(100,100,92,strk('1A1A3A',9)),[c.drawLine(100+math.cos(a)*78,100+math.sin(a)*78,100+math.cos(a)*60,100+math.sin(a)*60,strk('1A1A3A',7)) for a in np.linspace(0,6.283,13)[:-1]],c.drawLine(100,100,100,42,strk('1A1A3A',8)),c.drawLine(100,100,90,44,strk('1A1A3A',11))),'1A4A5A');card(T_(ck,'FFFFFF',1.7),(hx+2.5,hy,pz+8.),1.9,1.9,90)
    # footbridge over the line
    by=-40.;[box(C_(TL),(x-.2,by+q-.2,0),(x+.2,by+q+.2,6.)) for x in(-7.4,-2.6,3.4,7.0) for q in(-1.2,1.2)];box(WD('A8704E'),(-8.,by-1.4,5.3),(7.6,by+1.4,5.6));[box(C_('3EA0A0'),(-8.,by+q-.06,5.6),(7.6,by+q+.06,6.8)) for q in(-1.35,1.35)];kroof(tl_(1),-8.,7.6,by-1.6,by+1.6,7.9,1.0,.5,.2);[box(C_(TL),(x-.08,by+q-.08,6.8),(x+.08,by+q+.08,8.)) for x in np.arange(-7.6,7.7,2.5) for q in(-1.3,1.3)];[ball(C_('FFE8A8',3.6),(x,by,7.5),.15,(1,1,1),7) for x in(-5,0,5)];w.lamp((0,by+1.8,6.6),'FFC96A',7.)
    for q in range(12):box(WD('A8704E'),(5.6,by-1.4-(q+1)*.5,5.3-(q+1)*.44),(7.4,by-1.4-q*.5,5.42-(q+1)*.44+.08))
    # signals and the signal box
    for x,y,c in((3.0,-14.,('E83848',.1)),(3.0,-24.,('3AD88A',1.))):cyl(C_('E8ECF6'),(x,y,-1),.10,7.4,n=8);obox(C_('1A1E3A'),(x-.0,y+.05,5.9),(.5,.3,1.2));[ball(C_(['E83848','F2B81E','3AD88A'][q],4. if q==(0 if y>-20 else 2) else .0),(x,y+.22,6.3-.4*q),.15,(1,.5,1),8) for q in range(3)];obox(C_('E8483A'),(x+.75,y,4.6),(1.4,.08,.34),0,0,18)
    box(C_('8A4E3E'),(4.6,-31,-1),(8.4,-26,3.2));box(WD('E8D2B0'),(4.4,-31.2,3.2),(8.6,-25.8,5.6));kroof(tl_(1),4.4,8.6,-31.2,-25.8,5.5,1.5,.8,.3);[lit(4.6+q*1.0,5.4+q*1.0,3.9,5.2,y=-25.76) for q in range(4)];[lit(-31+q*1.3,-30+q*1.3,3.9,5.2,x=8.64) for q in range(4)];w.lamp((6.5,-24.6,4.4),'FFC56A',6.)
    # the village behind: houses on stilts, boats drawn up, a lighthouse
    for i in range(20):
        x=-29-(i%5)*8.5+g.uniform(-2,2);y=-86+(i//5)*20.+g.uniform(-3,3);a,b=g.uniform(4.6,6.6),g.uniform(4.6,7.);h=g.uniform(3.2,6.4);z=1.2;c=['E8C8A0','C86A5A','5AA8A0','E8D8B8','8A78B0'][i%5];[box(C_('4A3248'),(x+p*a*.42-.12,y+q*b*.42-.12,-1),(x+p*a*.42+.12,y+q*b*.42+.12,z)) for p in(-1,1) for q in(-1,1)];box(WD(c),(x-a/2,y-b/2,z),(x+a/2,y+b/2,z+h));kroof(tl_(i%2),x-a/2,x+a/2,y-b/2,y+b/2,z+h-.1,1.9,.7,.3);[lit(y-b*.32+q*b*.34,y-b*.14+q*b*.34,z+1.+k*2.4,z+2.1+k*2.4,x=x+a/2+.03,c=['FFD98A','FFB86A','CFEFFF'][(i+q+k)%3]) for q in range(2) for k in range(int(h//2.6)) if g.random()<.8];[lit(x-a*.32+q*a*.34,x-a*.14+q*a*.34,z+1.,z+2.1,y=y+b/2+.03) for q in range(2)]
    for i in range(7):x=-27.5;y=-70+i*9.;box(WD('B87A52'),(x-1,y-4.6,.6),(x+1,y+4.6,.75));lantern((x+.6,y,2.6),.28,['FF6A4A','FFD67A'][i%2],1.15,string=.5)
    lx,ly=-40.,-2.;ball(C_('4A5A78'),(lx,ly,-3.2),7.,(1.2,1,.62),12);cyl(C_('F6F2EC'),(lx,ly,.6),2.0,13.,1.35,18);[cyl(C_('D83A4A'),(lx,ly,.6+q),2.02-.05*q,2.1,1.92-.05*q,18) for q in(1.6,6.2,10.6)];cyl(C_('2A3A6A'),(lx,ly,13.6),1.9,.35,n=18);cyl(C_('FFF6C8',4.8),(lx,ly,13.95),1.0,1.7,n=14);cyl(C_('D83A4A'),(lx,ly,15.6),1.35,1.3,.1,16);w.lamp((lx,ly,14.6),'FFF0B8',16.)
def harbour(w,y0=582.):   # THE CITY, FROM THE WATER.  Quay, cranes, a wheel, a bridge, and forty towers with somebody up in every one
    g=RG(83);box(C_('5A5E7E'),(-190,y0,-2),(190,y0+90,2.4));box(C_('8A90B4'),(-190,y0-.3,2.4),(190,y0+.5,3.));[box(C_('3A3E5E'),(x-.5,y0-.5,-1),(x+.5,y0-.2,2.2)) for x in np.arange(-188,190,7.)]
    for i,x in enumerate(np.arange(-120,130,9.)):cyl(C_('2A2E4E'),(x,y0+1.6,2.4),.13,4.6,.09,8);ball(C_('FFE8B0',4.6),(x,y0+1.6,7.2),.38,(1,1,1),8);(w.lamp((x,y0+.4,5.6),'FFD08A',11.) if abs(x-7)<60 and i%2 else 0)
    SG=[('ホテル','E0203A','FFFFFF'),('港','1A3A7A','FFFFFF'),('カラオケ','F2B81E','1A1638'),('銀行','F4F6FA','1A3A7A'),('薬','2A9A6A','FFFFFF'),('居酒屋','C8321E','FFE8B0')]
    def tower(x0,x1,ya,yb,h,k):
        WT.walls(k,x0,ya,x1,yb,2.4,2.4+h,1.25,3.0);z=2.4+h;box(C_('5A628E'),(x0-.35,ya-.35,z),(x1+.35,yb+.35,z+.9));m=k%6;cx,cy=(x0+x1)/2,(ya+yb)/2;W_=x1-x0
        for q in np.arange(8,h-3,9.):box(C_('4A5280'),(x0-.18,ya-.18,2.4+q),(x1+.18,yb+.18,2.4+q+.35))
        if m==0:WT.walls(k+1,x0+W_*.2,ya+1,x1-W_*.2,yb-1,z+.9,z+7.5,1.25,3.0);box(C_('5A628E'),(x0+W_*.2-.2,ya+.8,z+7.5),(x1-W_*.2+.2,yb-.8,z+8.));pipe(C_('E8483A'),[(cx,cy,z+8),(cx,cy,z+17)],[.22,.08],6,1);ball(C_('FF4A4A',4.),(cx,cy,z+17),.35)
        elif m==1:tank(cx-W_*.2,cy,z+.9,1.5);tank(cx+W_*.24,cy+1,z+.9,1.2)
        elif m==2:mesh_(C_('6A74A8'),[(x0,ya,z+.9),(x1,ya,z+.9),(x1,yb,z+.9),(x0,yb,z+.9),(cx,cy,z+9.5)],[[0,1,4,4],[1,2,4,4],[2,3,4,4],[3,0,4,4]]);pipe(C_('8A94C0'),[(cx,cy,z+9.3),(cx,cy,z+15)],.12,5,1)
        elif m==3:s_,b,c=SG[k%6];hh=1.8*len(s_)+.8;box(C_('1A1E3A'),(cx-1.3,ya-.9,z-hh-1.5),(cx+1.3,ya-.3,z-1.));card(T_(tex('hb%d'%(k%6),60,44*len(s_)+16,lambda c_:(c_.drawRect(skia.Rect.MakeWH(60,44*len(s_)+16),fillp(b)),words(c_,list(s_),30,30,36,c,None,True)),b),'FFFFFF',1.7),(cx,ya-.95,z-hh/2-1.25),2.2,hh)
        elif m==4:cyl(C_('6A74A8'),(cx,cy,z+.9),W_*.30,2.2,n=18);cyl(C_('B8C2E8'),(cx,cy,z+3.1),W_*.34,.4,n=18);[obox(C_('F6F8FF'),(cx,cy,z+3.55),(W_*.30,.5,.08),q) for q in(0,90)]
        else:box(C_('2A2E4E'),(x0+1,ya-.1,z+1.4),(x1-1,ya+.4,z+5.4));card(T_(tex('hw%d'%(k%3),200,80,lambda c_:(c_.drawRect(skia.Rect.MakeWH(200,80),fillp(['2A6AC8','D83A5A','2A8A6A'][k%3])),c_.drawPath(ell(46,42,24,24),fillp('F6F2E4')),[c_.drawRect(skia.Rect.MakeLTRB(84,20+q*18,180-q*22,30+q*18),fillp('F6F2E4')) for q in range(3)])),'FFFFFF',1.6),(cx,ya-.15,z+3.4),W_-2.6,3.6)
    k=0
    for r,(yy,h0,h1) in enumerate(((y0+9,9,24),(y0+25,20,44),(y0+44,34,66))):
        x=-150.+r*5
        while x<150:
            W_=g.uniform(8,15);h=g.uniform(h0,h1)
            if r==0 and(-34<x<-8 or 44<x<66):x+=W_;continue   # room for the wheel and the sheds
            tower(x,x+W_,yy+g.uniform(0,2.5),yy+12+g.uniform(0,2),h,k);k+=1;x+=W_+g.uniform(.8,3.4)
    for i in range(3):x=-33+i*8.4;box(C_(['A84A42','8A5A3E','A84A42'][i]),(x,y0+7,2.4),(x+7.6,y0+19,8.));mesh_(C_('4A3A56'),[(x-.3,y0+6.6,8),(x+7.9,y0+6.6,8),(x+3.8,y0+6.6,11.),(x-.3,y0+19.4,8),(x+7.9,y0+19.4,8),(x+3.8,y0+19.4,11.)],[[0,1,2,2],[3,5,4,4],[0,2,5,3],[1,4,5,2]]);[quad(C_('FFD08A',1.7),[(x+.9+q*2.2,y0+6.95,4.6),(x+2.2+q*2.2,y0+6.95,4.6),(x+2.2+q*2.2,y0+6.95,6.6),(x+.9+q*2.2,y0+6.95,6.6)]) for q in range(3)]
    cx,cz,R_=55.,20.,14.5   # the wheel
    for q in(-1,1):pipe(C_('C8D2F0'),[(cx+q*7.5,y0+10,2.4),(cx,y0+10,cz)],.34,7,1)
    for rr_ in(R_,R_-1.5):P=[(cx+rr_*math.cos(a),y0+9.,cz+rr_*math.sin(a)) for a in np.linspace(0,6.2832,41)];pipe(C_('E8F0FF',1.2),P,.16,6,1)
    for i in range(16):a=i*math.pi/8;p=(cx+R_*math.cos(a),y0+9.,cz+R_*math.sin(a));pipe(C_('A8B4E0'),[(cx,y0+9,cz),p],.07,5,1);box(C_(['E8505A','F2B83A','4AB8C8','F6F2E4'][i%4],1.4),(p[0]-.7,p[1]-.9,p[2]-1.7),(p[0]+.7,p[1]+.5,p[2]-.2));ball(C_(['FF8A9A','FFE08A','8AF0FF'][i%3],4.),p,.22)
    for x in(-62.,-50.,84.):   # dock cranes
        [pipe(C_('E8883A'),[(x+a,y0+3+b*4,2.4),(x+a*.7,y0+5,15.)],.30,6,1) for a in(-2.4,2.4) for b in(0,1)];box(C_('E8883A'),(x-2.6,y0+3.5,14.6),(x+2.6,y0+6.5,16.));pipe(C_('E8883A'),[(x,y0+5,16),(x-3 if x<0 else x+3,y0-12,30.)],[.5,.22],6,1);pipe(C_('2A2E4E'),[(x-3 if x<0 else x+3,y0-12,30.),(x-3 if x<0 else x+3,y0-12,12.)],.05,4,1);box(C_('F6F2E4'),(x-1,y0+2.6,16),(x+1,y0+4.6,18.));ball(C_('FF4A4A',4.),(x-3 if x<0 else x+3,y0-12,30.4),.30)
    for i in range(14):x=-72+(i%7)*3.1;box(C_(['C84A3E','3A7AB8','E8B03A','4A9A7A','D8D2E0'][i%5]),(x,y0+2.6,2.4+(i//7)*2.5),(x+2.9,y0+6.,4.8+(i//7)*2.5))
    for q in(-118.,-66.):   # a long bridge going off to the left
        [box(C_('E8483A'),(q+a-.6,y0-30,-2),(q+a+.6,y0-28,38)) for a in(-3.2,3.2)];[box(C_('E8483A'),(q-3.8,y0-30,z),(q+3.8,y0-28,z+1.2)) for z in(16,26,37)];ball(C_('FF4A4A',4.),(q,y0-29,39),.4)
    box(C_('6A74A8'),(-190,y0-33,13),(-20,y0-25,14.2));P=[(x,y0-29,14.4+22*((x+92)/26)**2) for x in np.linspace(-118,-66,21)];pipe(C_('E8EEFF'),P,.22,6,1);[pipe(C_('E8EEFF'),[p,(p[0],p[1],14.2)],.06,4,1) for p in P[1:-1]];[pipe(C_('E8EEFF'),[(x,y0-29,37),(x2,y0-29,14.3)],.20,6,1) for x,x2 in((-118,-172),(-66,-24))];[ball(C_('FFE8B0',3.5),(x,y0-33.2,15.),.26) for x in np.arange(-186,-20,8.)]
    for x,y,s in((-24,y0-16,1.),(30,y0-10,.8),(72,y0-20,1.2)):turned(lambda:(mesh_(C_('F2F4FA'),[(-1.5,-5,1.6),(1.5,-5,1.6),(1.7,4,1.6),(-1.7,4,1.6),(-.9,-4,0),(.9,-4,0),(1.2,4,0),(-1.2,4,0),(0,-7,2.1)],[[4,0,3,7],[1,5,6,2],[7,3,2,6],[0,8,1,1],[4,8,0,0],[5,1,8,8],[0,1,2,3]]),box(C_('E8D8B8'),(-1,-1.5,1.6),(1,2.5,3.4)),quad(C_('FFE08A',2.),[(-.8,-1.53,2.2),(.8,-1.53,2.2),(.8,-1.53,3.),(-.8,-1.53,3.)]),pipe(C_('8A94C0'),[(0,1,3.4),(0,1,6.4)],.06,5,1),ball(C_('FFF2C0',4.),(0,1,6.5),.16)),Rz(70+x),(x,y,0),s)
def _sky(w,track=(0,None),moon=1,term=1):
    w.sky=('3E9AB8','2A3A9A','0E0E3E');w.cloud=('3E4EA8',.16);w.stars=1.;w.moon=((.14,1,.30),.23,'BFE0FF');w.shade,w.light=(.46,.52,.96),(1.0,1.02,1.12);w.sun=(.45,-.35,.72);w.fog=(120,620,.72,'3A6AB0');w.fig=((.98,1.0,1.08),(.56,.60,1.0));w.box=(0,40,60);g=RG(61)
    quad(C_('123A6A',-2.),[(-500,-200,0),(500,-200,0),(500,900,0),(-500,900,0)])
    if track:rails(track[0],track[1] or len(TS)-2);terminus(w) if term else 0
    for i in range(150,len(TS)-10 if track else 0,26):   # trestles only where the line is low
        p,R=TR(TS[i])
        if .5<p[2]<3.2:[pipe(C_('5A3A56'),[p+R@np.array([s*.7,0,-.1]),(p[0]+s*1.,p[1],-1)],.09,6,1) for s in(-1,1)]
    for x,y,s in((-60,170,9),(74,120,7),(-95,60,8),(52,300,10),(-44,380,12),(90,240,8)):   # small islands with a gate each
        cloudshape(0);ball(C_('2E7A6A'),(x,y,-s*.35),s,(1.3,1,.62),12);[pipe(C_('E8483A'),[(x+q*2.2-8*(x>0)+4,y-s*1.05,-.5),(x+q*2.-8*(x>0)+4,y-s*1.05,5.4)],.30,8,1) for q in(-1,1)];[box(C_('E8483A'),(x-8*(x>0)+4-3.4,y-s*1.05-.3,z),(x-8*(x>0)+4+3.4,y-s*1.05+.3,z+.5)) for z in(4.2,5.4)];tree(x+1,y,s*.22,s*.24,('3E9A72','2E7A66'),4,x)
    skyline(720,-420,420,21,['2E4A92','2A4288','34529C'],'FFE6B0',(24,78),.12)
@world
def sora(w):_sky(w)   # OVER THE SEA.  A line that was never built, and tonight's the night
@world
def umi(w):_sky(w,(0,150))   # the same sea before the line has got up
@world
def owari(w):   # THE SAME, once he has stepped aboard
    _sky(w,term=0);harbour(w);w.sky=('6A6484','3A3458','12102A');w.cloud=('5A5478',.35);w.stars=.25;w.moon=((-.30,1,.34),.10,'E8E0E8');w.shade,w.light=(.40,.40,.58),(.86,.84,.90);w.fog=(60,420,.80,'5A5676');w.fig=((.95,.94,.99),(.50,.49,.68));w.pal=drained(.44,(1.,.97,1.06),.88)
@world
def spike(w):   # the same night, close to the rails
    _sky(w,None);w.sky=('6A6484','3A3458','12102A');w.cloud=('5A5478',.35);w.stars=.25;w.moon=((-.30,1,.34),.10,'E8E0E8');w.shade,w.light=(.40,.40,.58),(.86,.84,.90);w.fog=(60,420,.80,'5A5676');w.fig=((.95,.94,.99),(.50,.49,.68));w.pal=drained(.44,(1.,.97,1.06),.88)
MC.update(danchi=((2.,-14.6,3.2),(.8,0,9.6),17,0),danchi2=((9,-5.5,11.6),(5.8,0,13.2),20,0),danchi3=((-2,-3.4,.9),(1,-20,12),19,0),mizo=((.5,-1,1.5),(0,12,1.5),22,0),genba=((-2.,-6,2.2),(.3,9,3.4),21,-3),sora=((-30,40,14),(4,130,28),26,0),umi=((-9,14,5),(0,60,5),24,0),umi2=((9,8,3.2),(-3,-26,3.2),24,0),umi3=((13,-4,5.),(-10,-34,4),22,0),owari2=((8.,480,2.5),(8,540,12),27,0),owari3=((-20,470,6),(-40,540,14),25,0),owari=((-12,262,5),(8,300,2),24,0))
if __name__=='__main__':
    for n in sys.argv[4:]:
        t0=time.time();e,g_,l,r=MC[n];c=LCam('W_'+n.rstrip('23'),[],lambda t:(np.array(e,float),np.array(g_,float),l,r));im=c.frame(.5)[...,:3];cv2.imwrite(f'pv3/{n}.jpg',(np.clip(im,0,1)**.86*255)[...,::-1].astype(np.uint8));print(n,cam3.set3('W_'+n.rstrip('23')).n,round(time.time()-t0,1),flush=True)
