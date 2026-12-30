"""Part two: Lantern Lane lit and blown out, a public toilet nobody has cleaned since 1974, and the penguin house."""
from worlds_part1 import *
from worlds_part1 import _tree
import worlds_legend
from worlds_legend import lantern as _lan
_lane=WD['lane'];_wash=WD['washroom']
@world
def rokuji(w):   # LANTERN LANE, with somewhere behind you as well as in front
    _lane(w);w.moon=((.02,1,.50),.17,'BCD0FF');w.sky=('B85AA8','4A2A9A','120E40')
    g=RG(8);W_=['6A2E4A','2E5A6A','7A4A2A']
    for i,(x0,x1,z) in enumerate(((-5.2,-1.75,7.6),(1.75,5.2,8.8),(-1.75,1.75,10.5))):   # the end of the lane: a tall bath house with one round window and a gate under it
        z0=3.6 if i==2 else 0;y=-10.6;box(T_('wood',W_[i],0,1.6),(x0,y-5,z0),(x1,y,z))
        for zz in np.arange(z0+1.1,z-1.2,2.1):
            for xx in np.arange(x0+.75,x1-.4,1.25):
                if i==2 and zz>6:continue
                quad(T_('w_sj%d'%g.integers(4),'FFFFFF',2.),[(xx+.45,y+.02,zz),(xx-.45,y+.02,zz),(xx-.45,y+.02,zz+1.2),(xx+.45,y+.02,zz+1.2)]);box(C_('3A1A3A'),(xx-.56,y,zz-.12),(xx+.56,y+.30,zz-.03))
        box(C_('2A2A5A'),(x0-.3,y-5,z),(x1+.3,y+.8,z+.28))
    cyl_=[(0+1.25*math.cos(a),-10.55,8.0+1.25*math.sin(a)) for a in np.linspace(0,6.283,25)];mesh_(C_('FFD27A',2.),[(0,-10.55,8.0)]+cyl_,[[0,i+1,i+2,0] for i in range(24)]);[box(C_('3A1A3A'),(a,-10.53,6.7),(a+.09,-10.46,9.3)) for a in(-.55,.46)];box(C_('3A1A3A'),(-1.3,-10.53,7.96),(1.3,-10.46,8.05))
    w.gate(-9.2,.92);[_lan((s*1.5,-9.4,2.3),.30,'FF5A3A',1.2,string=.9) for s in(-1,1)];w.lamp((0,-8.6,2.4),'FF8A4A',6.)
    for yy in(3.85,5.45):box(C_('2A1430'),(-2.60,yy-.07,0),(-1.92,yy+.07,2.75))   # a gap between two houses that no lantern reaches
    box(C_('2A1430'),(-2.60,3.78,2.62),(-1.90,5.52,2.80));quad(C_('07040F'),[(-2.02,3.9,0),(-2.02,5.4,0),(-2.02,5.4,2.65),(-2.02,3.9,2.65)])
    # somewhere to sit, and somebody small keeping an eye on it all
    box(T_('wood','8A4A3A',0,1.),(1.55,6.2,.0),(2.45,8.2,.46));box(C_('5A2A2A'),(1.50,6.15,.46),(2.5,8.25,.53))
    for x,y,h in((-2.1,6.3,.62),(-2.15,6.95,.42)):cyl(C_('7A4A3A'),(x,y,0),.26,h,.24,14);cyl(C_('D8A24A'),(x,y,h-.08),.27,.05,.27,14)
@world
def kurai(w):   # THE SAME LANE, after somebody has breathed in
    WD['rokuji'](w);w.sky=('141A44','0A0E2C','04061A');w.cloud=('1A2050',.8);w.moon=None;w.stars=.6;w.shade,w.light=(.20,.24,.46),(.30,.36,.62);w.L=[];w.fog=(9,46,.94,'070A20');w.mist=(.0,1.5,1.2,.5,'1A2450');w.fig=((.42,.50,.86),(.17,.20,.44))
    f=drained(.30,(.62,.78,1.25),.34);w.pal=lambda c:f(c)
def bowl_(x,y,turn=0,lid=True):   # a tired old toilet
    P='E8EADC'
    def b():
        cyl(C_(P),(0,-.03,0),.235,.30,.225,18);[cyl(C_(P if i else 'D2D6C6'),(0,-.06,.30+.035*i),.20+.015*i,.035,.21+.015*i,20) for i in range(3)];cyl(C_('5A9AB0'),(0,-.06,.404),.145,.012,.145,18)
        box(C_(P),(-.21,.20,.36),(.21,.40,.86));box(C_('D2D6C6'),(-.23,.18,.86),(.23,.42,.91));cyl(C_('B8C0C8'),(.15,.19,.74),.02,.02,.02,8)
        if lid:turned(lambda:box(C_('C8CCB8'),(-.20,-.02,0),(.20,.03,.44)),Rz(0,-12,0),(0,.17,.42))
    turned(b,Rz(turn),(x,y,0))
@world
def benjo(w):   # A PUBLIC TOILET, 2 A.M.  Pale green tile, one tube that can't make its mind up
    g=RG(21);w.sky=('0A1418','060C10','03060A');w.stars=0;w.cloud=('0A1418',0);w.shade,w.light=(.46,.56,.50),(.84,.96,.84);w.sun=(-.35,-.55,.76);w.fog=(9,30,.7,'1E3230');w.fig=((.96,1.02,.94),(.52,.62,.60))
    r_=RG(4);sq=tex('bjt',400,400,lambda c:[c.drawRoundRect(skia.Rect.MakeXYWH(i*50+2,j*50+2,46,46),4,4,fillp(['EEF2E0','E2EAD4','DCE6D0','F2F4E6','B8C8A8'][r_.choice(5,p=[.35,.3,.2,.1,.05])])) for i in range(8) for j in range(8)],'7E9484')
    ti=T_(sq,'BFD8BE',0,1.4);tl=T_(sq,'6E9A92',0,1.4);fl=T_(sq,'8EA89E',-1.,1.);X,Y0,Y1,H_=3.4,-4.2,4.4,3.1
    quad(fl,[(-X,Y0,0),(X,Y0,0),(X,Y1,0),(-X,Y1,0)],[(0,0),(5,0),(5,6.4),(0,6.4)])
    def wall(a,b,z0,z1,m):
        L=math.dist(a,b);quad(m,[(*a,z0),(*b,z0),(*b,z1),(*a,z1)],[(0,z0/1.4),(L/1.4,z0/1.4),(L/1.4,z1/1.4),(0,z1/1.4)])
    for a,b in(((-X,Y0),(-X,Y1)),((X,Y1),(X,Y0)),((-X,Y1),(X,Y1)),((X,Y0),(.62,Y0)),((-.62,Y0),(-X,Y0))):wall(a,b,0,1.35,tl);wall(a,b,1.35,H_,ti);
    wall((.62,Y0),(-.62,Y0),2.2,H_,ti);quad(C_('A8B4A0'),[(-X,Y0,H_),(X,Y0,H_),(X,Y1,H_),(-X,Y1,H_)])
    for s in(-1,1):box(C_('4A6A66'),(s*.62-.05,Y0-.06,0),(s*.62+.05,Y0+.10,2.25))
    box(C_('4A6A66'),(-.67,Y0-.06,2.18),(.67,Y0+.10,2.28));quad(C_('16283A'),[(-9,Y0-6,-.02),(9,Y0-6,-.02),(9,Y0,-.02),(-9,Y0,-.02)]);[box(C_('22344A'),(x,Y0-7,0),(x+1.7,Y0-6,2.+q)) for x,q in((-5,3),(-3,1.2),(-1,2.4),(1.0,.8),(3,3.2))];cyl(C_('101C28'),(1.6,Y0-3.2,0),.05,3.0,.04,8);ball(C_('FFE6A8',3.),(1.6,Y0-3.2,3.05),.16);w.lamp((1.2,Y0-2.4,2.2),'FFD88A',4.)
    # four cubicles.  He is in the last one
    XS=[-3.35,-1.70,-.05,1.60,3.35];yF=2.45
    for i in range(4):
        a,b=XS[i],XS[i+1]
        if i:box(C_('C8A24A'),(a-.03,yF,.16),(a+.03,Y1,2.15))
        for q0,q1 in((a+.03,a+.36),(b-.36,b-.03)):box(C_('C8A24A'),(q0,yF-.03,.16),(q1,yF+.03,2.15))
        if i<3:   # doors: one hanging, one open, one shut
            op=(14,78,4)[i];an=math.radians(op);turned(lambda:(box(C_('D8B45A'),(0,-.025,.18),(b-a-.74,.025,2.08)),box(C_('9A7A3A'),(b-a-.90,-.05,1.02),(b-a-.80,-.025,1.10))),Rz(op,0,4 if i==0 else 0),(a+.37,yF,0))
        bowl_((a+b)/2,Y1-.48);cyl(C_('F6F2E6'),(b-.20,Y1-1.0,.80),.05,.10,.05,10)
    box(C_('8A6A30'),(-X,yF-.05,2.15),(X,yF+.05,2.24))
    gr=lambda c:[c.drawPath(taper(resamp(p,14),[2,4,1]),fillp('2A2A4A')) for p in([(8,20),(26,8),(44,24)],[(12,34),(30,30),(46,38)])]
    card(T_(tex('bj_no',80,110,lambda c:(c.drawRect(skia.Rect.MakeLTRB(4,4,76,106),strk('C83A3A',5)),words(c,'故障中',40,40,20,'C83A3A'),words(c,'1974',40,76,24,'2A2A4A')),'F6F2DC')),(-2.52,yF-.05,1.45),.34,.46,0,0,6)
    # basins, a mirror that has seen better days, a hand dryer with no hands
    box(C_('D8DCCC'),(-X,-1.9,.74),(-X+.52,1.4,.86));mr=C_('7AA8A8');box(mr,(-X+.01,-1.8,1.25),(-X+.03,1.3,2.15));[pipe(C_('E8F4F0'),[(-X+.035,y,z),(-X+.035,y+.32,z+.24),(-X+.035,y+.28,z+.52),(-X+.035,y+.62,z+.80)],.006,4) for y,z in((-.9,1.3),(.3,1.28))]
    for y in(-1.4,-.25,.9):cyl(C_('F2F4E8'),(-X+.27,y,.84),.17,.05,.19,16);pipe(C_('B8C4C8'),[(-X+.05,y,.86),(-X+.07,y,1.02),(-X+.22,y,1.0)],.018,8);pipe(C_('B8C4C8'),[(-X+.25,y,.74),(-X+.25,y,.44),(-X+.02,y,.40)],.025,8)
    box(C_('C8D0D0'),(X-.22,-.4,1.15),(X-.01,-.05,1.55));card(T_(poster(),'F0F4EA'),(X-.012,-1.6,1.6),.60,.80,90,0,2);card(T_(poster(),'F0F4EA'),(X-.012,.9,1.55),.60,.80,90,0,-3)
    for x in(-1.6,1.6):box(C_('F4FFF0',2.8),(x-.6,-.6,H_-.10),(x+.6,-.48,H_-.03));w.lamp((x,-.55,H_-.8),'D8FFE0',4.6)
    w.lamp((2.45,3.4,2.4),'E0FFE4',2.4);cyl(C_('E8D84A'),(2.3,-3.0,0),.20,.5,.12,4);cyl(C_('5A8A9A'),(-2.6,-3.2,0),.16,.30,.20,14);pipe(C_('8A6A4A'),[(-2.55,-3.2,.1),(-2.9,-3.85,1.5)],.018,6)
    for i in range(3):quad(C_('F6F2E6'),[(-.8+i*.9,1.2+i*.2,.012),(-.66+i*.9,1.0,.012),(-.1+i*.9,1.7,.012),(-.22+i*.9,1.8+i*.1,.012)])
PENG=[(-2.6,3.4,20,1.),(-1.9,4.6,-10,.92),(-3.4,5.2,35,1.05),(-.9,5.9,5,.85),(2.7,3.7,-30,1.),(3.5,5.0,-45,.9),(1.9,5.6,-15,1.05),(4.2,3.5,-60,.95),(-4.3,4.0,50,.9),(-.2,7.2,0,.95),(2.9,7.0,-20,.86),(-2.6,7.0,15,1.)]
@world
def zoo(w):   # THE PENGUIN HOUSE, closed until nine
    g=RG(33);w.sky=('3A5AA8','1A2A72','0A1040');w.cloud=('4A6AB8',.8);w.moon=((-.42,1,.42),.10,'C8DCFF');w.stars=1.;w.shade,w.light=(.52,.62,.94),(.98,1.06,1.20);w.sun=(-.5,.35,.72);w.fog=(18,80,.8,'2A3E88');w.fig=((.96,1.0,1.10),(.54,.62,.94));w.mist=(.0,.35,.5,.12,'6AA8D8')
    quad(C_('DCEEFA'),[(-14,1.9,0),(14,1.9,0),(14,14,0),(-14,14,0)]);quad(C_('2E8AC0',-2.),[(-14,-12,-.02),(14,-12,-.02),(14,1.6,-.02),(-14,1.6,-.02)])
    V=[(x,1.6+.35*math.sin(x*1.3)+.2*math.sin(x*3.1),z) for x in np.linspace(-14,14,40) for z in(.16,.0)];mesh_(C_('F6FCFF'),V+[(x,16,.16) for x in np.linspace(-14,14,40)],[[2*i,2*i+2,81+i,80+i] for i in range(39)]);mesh_(C_('A8D4F0'),V,[[2*i+1,2*i+3,2*i+2,2*i] for i in range(39)])
    for i in range(34):   # painted concrete icebergs
        x=g.uniform(-9,9);y=g.uniform(8.2,11);h=g.uniform(1.2,4.4)*(1.25-abs(x)/14);n=6;a=np.sort(g.uniform(0,6.28,n));r=g.uniform(.7,1.5);b=[(x+r*math.cos(q),y+r*.7*math.sin(q),0) for q in a];t=[(x+r*.45*math.cos(q)+.2,y+r*.35*math.sin(q),h+g.uniform(-.3,.3)) for q in a];mesh_(C_(['F2FAFF','D6EAF8','BCDCF2'][i%3]),b+t,[[j,(j+1)%n,n+(j+1)%n,n+j] for j in range(n)]+[[n,n+1,n+2,n+3],[n,n+3,n+4,n+5]])
    box(C_('F2FAFF'),(-1.25,6.6,0),(1.25,8.8,3.2));box(C_('D6EAF8'),(-1.6,6.9,0),(-1.2,8.6,2.3));box(C_('BCDCF2'),(1.2,6.9,0),(1.7,8.6,2.6));box(C_('10142A'),(-.62,6.55,.16),(.62,6.62,2.62));[box(C_('F6F2E8'),(s*.67-.06,6.50,.10),(s*.67+.06,6.60,2.70)) for s in(-1,1)];box(C_('F6F2E8'),(-.73,6.50,2.62),(.73,6.60,2.74))
    # everybody else is asleep: giraffe house, big cats, trees
    for x,c,h in((-13,'C87A4A',5.),(-8.5,'4A7A8A',3.6),(8.,'8A5A8A',4.4),(13,'C8A24A',3.8)):box(T_('wood',c,0,2.),(x-2.2,13,0),(x+2.2,16,h));[mesh_(C_('3A2A5A'),[(x-2.6,12.7,h),(x+2.6,12.7,h),(x+2.6,16.3,h),(x-2.6,16.3,h),(x,14.5,h+1.4)],[[0,1,4,0],[1,2,4,1],[2,3,4,2],[3,0,4,3]])];quad(C_('FFD88A',2.),[(x-.6,12.98,.9),(x+.6,12.98,.9),(x+.6,12.98,1.9),(x-.6,12.98,1.9)])
    for x,y,s in((-10.8,12,1.5),(-6,14,1.8),(5.6,14.4,1.7),(10.6,12.4,1.4),(0.4,17,2.2)):_tree(x,y,0,s,('3E8A6A','2A6A5A','5AA87A'),4,int(x*7)%9)
    for x in(-6.5,6.5):cyl(C_('1E2850'),(x,2.6,0),.07,3.4,.05,8);ball(C_('FFF2C0',3.),(x,2.6,3.5),.22);w.lamp((x*.9,2.8,2.8),'FFE0A0',6.)
    ps=tex('zoo_p',300,110,lambda c:(c.drawRoundRect(skia.Rect.MakeLTRB(6,6,294,104),12,12,strk('FFF2C0',6)),words(c,'ペンギン',150,42,46,'FFF2C0'),words(c,'9:00 - 17:00',150,84,24,'9AE0FF')),'1E3A7A');card(T_(ps,'FFFFFF',1.6),(0,6.48,3.55),2.6,.95);w.lamp((0,5.6,2.4),'FF8A7A',3.4)
    for i in range(29):x=-14+i;cyl(C_('4A5A9A'),(x,-6.2,0),.03,1.1,.03,6)
    pipe(C_('4A5A9A'),[(-14,-6.2,1.1),(14,-6.2,1.1)],.045,8);cyl(C_('5A8AC8'),(-1.6,3.3,.16),.18,.32,.22,14)
    for i in range(5):ball(C_('B8D0E8'),(-1.6+.07*math.cos(i*1.3),3.3+.07*math.sin(i*1.3),.50),.06,(1,1.8,.6))
_o2=WD['washroom']
@world
def mizu(w):   # BETWEEN DOORS, plus one in the floor
    w.noducks=1;_wash(w)
