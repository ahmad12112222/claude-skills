"""The chase, place by place.  Every place has its own light and only a few colours; the human world is drained, the legends bring colour.
kawa riverside in the rain / densha last train / chika station concourse / parking car park / ichi old market / kosaten the great crossing
roji the dead end (gai, washed out) / yane rooftops under the moon (gai, in blue)"""
from worlds_chase import *
from worlds_chase import gai as _gai
P0=lambda s,**k:tex(s,**k)
DJ=BO
def sil(n,w_,h_,col,lit,seed,dens=.12,glow=0.):   # a far-off block of flats, a few windows on
    def f(c):
        r=RG(seed)
        for i in range(12):
            for j in range(16):
                if r.random()<dens:rr(c,8+i*24,8+j*24,13,14,lit,0,0)
                else:rr(c,8+i*24,8+j*24,13,14,n[1],0,0)
    return f
def block(t,x0,x1,y,z,cl='FFFFFF',g=0.):quad(T_(t,cl,g),[(x0,y,0),(x1,y,0),(x1,y,z),(x0,y,z)],[(0,0),(round((x1-x0)/3)/4,0),(round((x1-x0)/3)/4,round(z/3)/5),(0,round(z/3)/5)])
def vblock(t,x,y0,y1,z,cl='FFFFFF',g=0.):quad(T_(t,cl,g),[(x,y0,0),(x,y1,0),(x,y1,z),(x,y0,z)],[(0,0),(round(abs(y1-y0)/3)/4,0),(round(abs(y1-y0)/3)/4,round(z/3)/5),(0,round(z/3)/5)])
poster=lambda:tex('want2',120,160,lambda c:(rr(c,3,3,114,154,'EDE8DC',0,5),words(c,'お尋ね者',60,18,22,'3A3A44'),c.drawCircle(60,78,32,fillp('FFFFFF')),c.drawCircle(60,78,32,strk(INKC,5)),[c.drawPath(ell(60+s*12,76,4,7),fillp(INKC)) for s in(-1,1)],c.drawPath(spline([(52,48),(46,34),(62,28),(74,38)],False),strk(INKC,5)),c.drawPath(ell(76,44,6,8),fillp(INKC)),words(c,'10億円',60,136,26,INKC)))
def mayor():   # the mayor smiles at everybody
    def f(c):
        c.drawRect(skia.Rect.MakeWH(400,560),fillp('D9DDE6'));c.drawPath(poly([(0,560),(400,330),(400,560)]),fillp('B9BFCC'));c.drawPath(spline([(60,560),(80,440),(150,400),(250,400),(320,440),(340,560)]),fillp('343A48'));c.drawPath(poly([(170,398),(230,398),(214,470),(186,470)]),fillp('F4F4F8'));c.drawPath(poly([(192,410),(208,410),(214,500),(200,520),(186,500)]),fillp('B8283C'))
        c.drawPath(spline([(118,220),(126,320),(160,384),(200,400),(240,384),(274,320),(282,220),(260,130),(200,104),(140,130)]),fillp('E9DDD2'));c.drawPath(spline([(210,400),(240,384),(274,320),(282,220),(262,140),(256,250),(236,340)]),fillp('C2B2AE'));c.drawPath(spline([(112,230),(110,150),(150,90),(220,76),(280,110),(292,230),(276,180),(250,140),(180,140),(130,170)]),fillp('E8EAF0'))
        for s in(-1,1):c.drawPath(spline([(200+s*66,226),(200+s*46,212),(200+s*24,226)],False),strk(INKC,8));c.drawPath(spline([(200+s*74,190),(200+s*48,176),(200+s*24,186)],False),strk('A8AAB6',11))
        c.drawPath(spline([(192,250),(186,282),(204,288)],False),strk('8A7A7C',6));m=spline([(142,312),(200,330),(258,312),(236,356),(200,366),(164,356)]);c.drawPath(m,fillp('FFFFFF'));c.drawPath(m,strk(INKC,6));[c.drawLine(158+i*14,320,160+i*13,356,strk('A8AAB6',2.5)) for i in range(7)];c.drawRect(skia.Rect.MakeLTRB(0,484,400,560),fillp('1C2230'));words(c,'安心の街',200,522,52,'FFFFFF');c.drawRect(skia.Rect.MakeWH(400,560),strk('1C2230',14))
    return tex('mayor',400,560,f)
@world
def kawa(w):   # RIVERSIDE, RAIN.  Slate and lead.  One lamp
    w.sky=('9AA4B2','6E7888','4A5262');w.cloud=('7F8998',1.);w.stars=0;w.moon=None;w.shade,w.light=(.62,.66,.78),(.98,1.02,1.08);w.sun=(-.35,-.45,.82);w.fog=(12,88,.92,'8C96A5');w.fig=((.93,.96,1.02),(.60,.64,.78));w.box=(0,14,26);w.mist=(.0,.8,.8,.35,'A9B3C0');g=RG(4)
    q_=lambda k,x0,x1,y0,y1,z=0.,s=2.4:quad(k,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(x0/s,y0/s),(x1/s,y0/s),(x1/s,y1/s),(x0/s,y1/s)])
    q_(T_('slab','8E95A2',-1.),-6,6.2,-20,90,0,2.2);quad(C_('46505E',-2.),[(6.6,-30,-.0),(60,-30,-.0),(60,160,-.0),(6.6,160,-.0)]);box(T_('slab','A4ABB6',0,1.6),(6.1,-20,0),(6.7,90,.42));[pipe(C_('3C4450'),[(6.4,y,.4),(6.4,y,1.25)],.045,8,1) for y in np.arange(-18,88,2.)];[pipe(C_('3C4450'),[(6.4,-20,z),(6.4,90,z)],.035,8,1) for z in(.85,1.25)]
    # sloping bank of stone blocks with steps, a wall and houses up on top
    for i in range(7):box(T_('slab',['7F8794','8A929E','767E8B'][i%3],0,1.8),(-7.2-i*.62,-20,i*.42),(-6.6-i*.62+.62,90,i*.42+.42))
    for i in range(9):box(T_('slab','B2B8C2',0,1.8),(-6.2-i*.52,5.6,0),(-5.6-i*.52,8.2,.17+i*.33))
    for i in range(16):
        y=-16+i*7.2;h=g.uniform(4,8);box(T_('plaster',['8C93A0','A0A5AE','757C8A','989088'][i%4],0,3.4),(-19,y,2.9),(-11.6,y+6.6,2.9+h));mesh_(C_('3E4552'),[(-19.4,y-.3,2.8+h),(-11.2,y-.3,2.8+h),(-11.2,y+6.9,2.8+h),(-19.4,y+6.9,2.8+h),(-15.3,y-.3,4.8+h),(-15.3,y+6.9,4.8+h)],[[0,1,4,4],[3,2,5,5],[1,2,5,4],[0,3,5,4]])
        for q in(1.2,3.4,5.2):l=g.random()<.22;quad(C_('E9D9A8' if l else '444C5A',1.2 if l else 0),[(-11.57,y+q-.5,4.6),(-11.57,y+q+.5,4.6),(-11.57,y+q+.5,5.9),(-11.57,y+q-.5,5.9)]);box(C_('C2C8D0'),(-11.6,y+q-.6,4.48),(-11.5,y+q+.6,4.6))
    [wire(C_('2A303C'),(-10.6,y,8.4+d),(-10.6,y+9,8.4+d),.6,.02,12) for y in np.arange(-14,80,9) for d in(0,.35)];[pipe(C_('5A6270'),[(-10.6,y,2.8),(-10.6,y,9.4)],.12,8,1) for y in np.arange(-14,82,9)]
    # the bridge overhead, a box of cardboard under it
    B0,B1=15,22;box(T_('slab','727A87',0,2.4),(-14,B0,5.6),(70,B1,6.7));box(T_('slab','8B929D',0,2.4),(-14,B0-.25,6.7),(70,B0+.1,7.5));[box(T_('slab','868D99',0,2.4),(x-.7,B0+.6,0),(x+.7,B1-.6,5.7)) for x in(-5.2,5.0,16,30,46)];[box(C_('5C6472'),(-14,y-.15,5.2),(70,y+.15,5.65)) for y in np.linspace(B0+.6,B1-.6,4)];[pipe(C_('4A5260'),[(x,B0-.1,7.4),(x,B0-.1,8.3)],.05,6,1) for x in np.arange(-13,60,2.4)];pipe(C_('4A5260'),[(-14,B0-.1,8.3),(70,B0-.1,8.3)],.06,8,1)
    for x in(-9,11,27):lampost(w,x,18,1)
    [obox(T_('wood',c,0,1),(x,y,z),s,a) for c,x,y,z,s,a in(('A8937A',-3.9,16.6,.5,(1.7,.06,1.0),4),('9A866E',-4.7,17.3,.5,(.06,1.5,1.0),0),('B09A80',-3.9,17.2,1.03,(1.9,1.6,.05),3),('97836B',-3.2,17.9,.2,(.5,.4,.4),20))];quad(C_('5A7590'),[(-4.8,16.3,1.08),(-3.0,16.3,1.06),(-2.9,18.1,1.10),(-4.8,18.1,1.12)])
    for y in(4.2,28,44):pipe(C_('4A5260'),[(5.5,y,0),(5.5,y,3.6),(5.2,y,4.0),(4.7,y,4.0)],[.08,.06,.05,.05],8);ball(C_('FFF0C4',3.),(4.6,y,3.86),.17,n=10);w.lamp((4.6,y,3.4),'F3D9A2',6.)
    box(T_('slab','8C93A0',0,1.),(5.0,9.4,0),(5.9,9.9,.5));box(C_('6A5A50'),(-5.6,10.5,.42),(-5.1,13.5,.5));[box(C_('3C4450'),(-5.55,y,0),(-5.15,y+.08,.42)) for y in(10.8,13.1)];[cone(*p) for p in((4.9,12.4),)]
    for i in range(26):   # the other bank and the towers behind
        x=-60+i*7+g.uniform(-2,2);h=g.uniform(12,42);y=100+g.uniform(0,30);t=tex(f'fl{i%4}',300,400,sil((0,'5C6675'),0,0,0,'E6D8A8',60+i%4,.07),'727C8B');block(t,x,x+g.uniform(6,11),y,h)
    for i in range(15):y=-10+i*10;h=g.uniform(9,24);vblock(tex(f'fl{i%4}',300,400,sil((0,'5C6675'),0,0,0,'E6D8A8',60+i%4,.07),'727C8B'),62+g.uniform(0,8),y,y+9,h)
@world
def densha(w):   # LAST TRAIN.  Pale green strip light, dark glass
    w.sky=('0A1014','0A1014','0A1014');w.stars=0;w.cloud=('0A1014',0);w.shade,w.light=(.62,.74,.72),(1.00,1.08,1.03);w.sun=(.12,-.42,1.);w.fog=(10,52,.75,'A9BFB4');w.fig=((.97,1.04,.99),(.62,.72,.70));w.box=(0,8,15);g=RG(6);X,Z=2.75,3.0;fl=C_('7E8E88',-1.)
    quad(fl,[(-X,-7,0),(X,-7,0),(X,40,0),(-X,40,0)]);[box(C_('D9B93E'),(x-.05,-7,0),(x+.05,40,.006)) for x in(-1.75,1.75)];[box(C_('68776F'),(-X,y,0),(X,y+.04,.005)) for y in np.arange(-5,40,3.4)]
    quad(C_('C6D3CB',4.6) if 0 else ('', '93A49B',4.6,0),[(-X,-7,Z),(X,-7,Z),(X,40,Z),(-X,40,Z)])
    ad=[tex(f'ad{i}',200,140,f) for i,f in enumerate((lambda c:(c.drawRect(skia.Rect.MakeWH(200,140),fillp('EDEFEA')),words(c,'安心の街',100,44,36,'2C3A3A'),words(c,'市長より',100,92,26,'7A3440'),c.drawRect(skia.Rect.MakeWH(200,140),strk('2C3A3A',8))),lambda c:(c.drawRect(skia.Rect.MakeWH(200,140),fillp('C9D6CE')),c.drawCircle(60,70,38,fillp('5C726B')),words(c,'終電',140,58,40,'22302E'),words(c,'お早めに',140,104,22,'22302E'),c.drawRect(skia.Rect.MakeWH(200,140),strk('2C3A3A',8))),lambda c:(c.drawRect(skia.Rect.MakeWH(200,140),fillp('AEBFB6')),[c.drawLine(20,30+i*20,180-30*(i%2),30+i*20,strk('3E504C',6)) for i in range(5)],c.drawRect(skia.Rect.MakeWH(200,140),strk('2C3A3A',8)))))]
    for s in(-1,1):
        w0=lambda z0,z1,c,x=X:quad(C_(c),[(s*x,-7,z0),(s*x,40,z0),(s*x,40,z1),(s*x,-7,z1)]);w0(0,1.05,'AAB9B1');w0(2.15,Z,'BECBC4')
        for i in range(12):
            y=-6.6+i*3.9;d=i%3==2
            if d:   # doors
                [box(C_('C9D3CE'),(min(s*X,s*(X-.05)),y+a,0),(max(s*X,s*(X-.05)),y+a+1.0,2.3)) for a in(.45,1.5)];[quad(C_('101A20'),[(s*(X-.06),y+a+.2,1.05),(s*(X-.06),y+a+.8,1.05),(s*(X-.06),y+a+.8,2.0),(s*(X-.06),y+a+.2,2.0)]) for a in(.45,1.5)];box(C_('D9B93E'),(min(s*X,s*(X-.3)),y+.4,0),(max(s*X,s*(X-.3)),y+2.55,.01));box(C_('8FA098'),(min(s*X,s*(X-.06)),y+2.5,1.05),(max(s*X,s*(X-.06)),y+3.9,2.15));card(T_(ad[i%3],'FFFFFF',.9),(s*(X-.08),y+3.2,1.6),.9,.63,-90*s)
            else:
                quad(C_('0E171C'),[(s*(X-.01),y+.1,1.1),(s*(X-.01),y+3.8,1.1),(s*(X-.01),y+3.8,2.1),(s*(X-.01),y+.1,2.1)]);[box(C_('C2CEC8'),(min(s*X,s*(X-.06)),y+a,1.02),(max(s*X,s*(X-.06)),y+a+.1,2.18)) for a in(0,1.9,3.8)]
                [quad(C_(c,1.),[(s*(X-.02),y+a,z),(s*(X-.02),y+a+l,z),(s*(X-.02),y+a+l,z+.03),(s*(X-.02),y+a,z+.03)]) for a,l,z,c in((.4,1.2,1.7,'8FC0B4'),(2.1,1.5,1.4,'5E8A80'),(.9,.7,1.9,'5E8A80'))]
                box(C_('54705F'),(min(s*X,s*(X-.62)),y+.05,.38),(max(s*X,s*(X-.62)),y+3.8,.52));box(C_('5E7C69'),(min(s*X,s*(X-.14)),y+.05,.52),(max(s*X,s*(X-.14)),y+3.8,1.02));box(C_('8A9A92'),(min(s*X,s*(X-.5)),y+.1,0),(max(s*X,s*(X-.5)),y+3.7,.38));[box(C_('456050'),(min(s*(X-.13),s*(X-.63)),y+a,.525),(max(s*(X-.13),s*(X-.63)),y+a+.02,.53)) for a in np.arange(.55,3.7,.62)]
                card(T_(ad[(i+1)%3],'FFFFFF',.9),(s*(X-.05),y+1.0,2.55),.9,.55,-90*s);card(T_(ad[i%3],'FFFFFF',.9),(s*(X-.05),y+2.9,2.55),.9,.55,-90*s)
            pipe(C_('DCE4E0'),[(s*(X-.62),y+.02,.4),(s*(X-.62),y+.02,Z)],.028,8,1)
            pipe(C_('B8C6BE'),[(s*(X-.6),y,2.42),(s*(X-.6),y+3.9,2.42)],.02,6,1)
            for a in np.arange(.3,3.8,.55):sx=s*(X-.6);pipe(C_('E4E8E2'),[(sx,y+a,2.42),(sx,y+a,2.14)],.014,5,1);pipe(C_('F0F2EC'),[(sx+.0,y+a+.085*math.cos(q),2.06+.085*math.sin(q)) for q in np.linspace(0,6.283,11)],.016,5,1)
    [box(C_('F4FFF8',5.),(x-.10,y,Z-.05),(x+.10,y+3.1,Z-.01)) for x in(-.75,.75) for y in np.arange(-6,38,3.9)];[w.lamp((0,y,2.7),'C9EBDD',4.2) for y in np.arange(-4,30,3.9)]
    for y in np.arange(-3,38,3.9):card(T_(ad[int(y)%3],'FFFFFF',.9),(0,y,2.62),.95,.52)
    for y in(27.,):box(C_('9CACA4'),(-X,y,0),(-.7,y+.15,Z));box(C_('9CACA4'),(.7,y,0),(X,y+.15,Z));box(C_('9CACA4'),(-.7,y,2.2),(.7,y+.15,Z))
    quad(C_('B7C5BD'),[(-X,40,0),(X,40,0),(X,40,Z),(-X,40,Z)])
@world
def chika(w):   # STATION CONCOURSE.  White tile, black shadow, nowhere to hide
    w.sky=('E8ECEE','E8ECEE','E8ECEE');w.stars=0;w.cloud=('E8ECEE',0);w.shade,w.light=(.56,.60,.70),(1.10,1.12,1.12);w.sun=(-.40,-.30,.95);w.fog=(30,95,.9,'DDE3E6');w.fig=((1.02,1.03,1.03),(.52,.56,.68));w.box=(0,34,26);X,Z=6.4,4.1;g=RG(2)
    sq=tex('sqw',400,400,lambda c:[c.drawRoundRect(skia.Rect.MakeXYWH(i*50+1.5,j*50+1.5,47,47),3,3,fillp(['FFFFFF','F4F6F7','EAEEF0'][(i*7+j*3)%3])) for i in range(8) for j in range(8)],'9AA6B0');ti=T_(sq,'F2F4F5',0,1.6)
    quad(T_('slab','C4CACE',-1.,1),[(-X,-6,0),(X,-6,0),(X,90,0),(-X,90,0)],[(-X/2,-3),(X/2,-3),(X/2,45),(-X/2,45)]);quad(('','A9B2B8',4.6,0),[(-X,-6,Z),(X,-6,Z),(X,90,Z),(-X,90,Z)])
    [box(C_('E2BE3A'),(x-.17,-6,0),(x+.17,90,.012)) for x in(0.,)];[box(C_('C9A42C'),(-.10,y,.012),(.10,y+.2,.02)) for y in np.arange(-5,70,.5)]
    for s in(-1,1):
        quad(ti,[(s*X,-6,0),(s*X,90,0),(s*X,90,Z),(s*X,-6,Z)],[(0,0),(60,0),(60,2.6),(0,2.6)]);quad(C_('2C3E52'),[(s*(X-.01),-6,2.75),(s*(X-.01),90,2.75),(s*(X-.01),90,2.95),(s*(X-.01),-6,2.95)]);box(C_('56626E'),(min(s*X,s*(X-.06)),-6,0),(max(s*X,s*(X-.06)),90,.22))
        for i,y in enumerate(np.arange(4,86,5.2)):
            box(ti,(s*4.75-.38,y,0),(s*4.75+.38,y+.76,Z));box(C_('2C3E52'),(s*4.75-.40,y-.02,1.5),(s*4.75+.40,y+.78,1.72));box(C_('56626E'),(s*4.75-.41,y-.03,0),(s*4.75+.41,y+.79,.2))
            a=i%4
            if a==0:box(C_('1C2630'),(min(s*X,s*(X-.09)),y+1.5,.75),(max(s*X,s*(X-.09)),y+3.7,2.55));card(T_(mayor(),'FFFFFF',1.),(s*(X-.10),y+2.6,1.65),1.25,1.72,-90*s)
            elif a==1:card(T_(poster(),'FFFFFF'),(s*(X-.02),y+2.1,1.6),.6,.8,-90*s,0,4);card(T_(poster(),'FFFFFF'),(s*(X-.02),y+3.0,1.5),.6,.8,-90*s,0,-5)
            elif a==2:[box(C_(['D9DEE2','3E4C5C'][q%2]),(min(s*X,s*(X-.75)),y+1.2+q*.95,0),(max(s*X,s*(X-.75)),y+2.1+q*.95,1.95)) for q in range(3)];[quad(C_('F2F8FA',1.1),[(s*(X-.76),y+1.3+q*.95,.85),(s*(X-.76),y+2.0+q*.95,.85),(s*(X-.76),y+2.0+q*.95,1.8),(s*(X-.76),y+1.3+q*.95,1.8)]) for q in range(3)]
            else:box(C_('8794A0'),(min(s*X,s*(X-.5)),y+1.2,.4),(max(s*X,s*(X-.5)),y+3.8,.47));[box(C_('56626E'),(min(s*X,s*(X-.45)),y+q,0),(max(s*X,s*(X-.45)),y+q+.06,.4)) for q in(1.4,3.5)]
    [box(C_('FFFFFF',5.),(x-.13,y,Z-.06),(x+.13,y+3.2,Z-.01)) for x in(-2.4,2.4) for y in np.arange(-5,88,5.2)];[box(C_('8894A0'),(-X,y,Z-.25),(X,y+.3,Z)) for y in np.arange(4.2,88,5.2)]
    sg=tex('exit',420,90,lambda c:(c.drawRect(skia.Rect.MakeWH(420,90),fillp('26303C')),rr(c,14,14,62,62,'E2BE3A',6,0),words(c,'出口',150,46,48,'FFFFFF'),words(c,'EXIT 13',270,46,34,'FFFFFF',DJ),c.drawPath(poly([(350,34),(378,34),(378,20),(406,45),(378,70),(378,56),(350,56)]),fillp('FFFFFF')),words(c,'⇧' if 0 else '13',45,46,34,'1C2630',DJ)));
    for y in(9,24.6,40.2,55.8):box(C_('1C2630'),(-2.0,y,Z-1.05),(2.0,y+.12,Z-.2));card(T_(sg,'FFFFFF',1.),(0,y-.01,Z-.625),3.9,.80);[pipe(C_('56626E'),[(x,y+.06,Z-.2),(x,y+.06,Z)],.025,6,1) for x in(-1.6,1.6)]
    for x in np.arange(-4.0,4.1,1.15):box(C_('C9D0D6'),(x-.16,64,0),(x+.16,65.9,1.0));box(C_('2C3E52'),(x-.17,64,1.0),(x+.17,65.9,1.06));box(C_('E8303E',1.),(x-.08,63.98,.8),(x+.08,64,.9))
    for i in range(16):box(T_('slab','B4BCC4',0,1.5),(-4.4,76+i*.4,0),(4.4,76.4+i*.4,.2+i*.2))
    w.lup=(-.35,-.5,.8)
@world
def parking(w):   # CAR PARK.  Sodium light: everything is orange or black
    w.sky=('0E0905','0E0905','0E0905');w.stars=0;w.cloud=('0E0905',0);w.shade,w.light=(.40,.26,.20),(.86,.60,.34);w.sun=(-.62,-.32,.80);w.fog=(12,48,.92,'2A150A');w.fig=((1.08,.88,.62),(.50,.36,.34));w.box=(0,24,20);Z=3.5;g=RG(8);cc=lambda h:T_('slab',h,0,2.6)
    quad(T_('asphalt','8C8078',-1.,1),[(-22,-4,0),(22,-4,0),(22,56,0),(-22,56,0)],[(-9,-2),(9,-2),(9,23),(-9,23)]);quad(('','3A2414',4.6,0),[(-22,-4,Z),(22,-4,Z),(22,56,Z),(-22,56,Z)]);[box(C_('7A6350',0),(-22,y,Z-.5),(22,y+.45,Z-.02)) for y in np.arange(1.2,56,6.)]
    for s in(-1,1):quad(cc('B8A690'),[(s*15,-4,0),(s*15,56,0),(s*15,56,Z),(s*15,-4,Z)],[(0,0),(22,0),(22,1.4),(0,1.4)])
    quad(cc('B8A690'),[(-22,56,0),(22,56,0),(22,56,Z),(-22,56,Z)],[(0,0),(17,0),(17,1.4),(0,1.4)])
    bn=[tex(f'bay{i}',160,160,lambda c,i=i:words(c,f'B{3+i}',80,84,104,'E8C06A',DJ),'6E5C4C') for i in range(4)]
    for x in(-8.6,4.6,11.):
        for i,y in enumerate(np.arange(1.2,56,6.)):box(cc('C2AE96'),(x-.36,y-.15,0),(x+.36,y+.6,Z));[box(C_(['E8B62E','1E1610'][q%2]),(x-.38,y-.17,.12+q*.17),(x+.38,y+.62,.29+q*.17)) for q in range(6)];card(T_(bn[i%4],'FFFFFF'),(x-.37,y+.22,2.1),.62,.62,-90);card(T_(bn[i%4],'FFFFFF'),(x,y-.18,2.1),.62,.62,0)
    CL=['4E4640','8A3A2A','6E665C','3A4A50','B8AFA2'];
    for y in np.arange(2.6,54,3.):
        [box(C_('D8C8A8'),(min(a,b),y-.05,0),(max(a,b),y+.05,.006)) for a,b in((5.2,10.3),(-14.9,-9.4))]
    def pk(x,y,a,c):
        def f():
            box(C_(c),(-.85,-2.1,.30),(.85,2.1,.86));mesh_(C_(c),[(-.78,-.9,.85),(.78,-.9,.85),(.66,-.35,1.38),(-.66,-.35,1.38),(-.78,1.5,.85),(.78,1.5,.85),(.66,1.0,1.38),(-.66,1.0,1.38)],[[3,2,6,7],[0,1,2,3],[5,4,7,6],[1,5,6,2],[4,0,3,7]]);quad(C_('1E1C20'),[(-.66,-.86,.92),(.66,-.86,.92),(.58,-.42,1.33),(-.58,-.42,1.33)]);[quad(C_('1E1C20'),[(s*.775,-.55,.92),(s*.775,1.2,.92),(s*.685,.85,1.32),(s*.685,-.25,1.32)]) for s in(-1,1)];[box(C_('F6E2B0'),(s*.6-.16,-2.13,.58),(s*.6+.16,-2.08,.74)) for s in(-1,1)];box(C_('2A2624'),(-.88,-2.16,.28),(.88,-2.05,.46));box(C_('E8E0D0'),(-.24,-2.18,.40),(.24,-2.14,.55))
            for s in(-1,1):
                for yy in(-1.3,1.3):turned(lambda:(cyl(C_('17120F'),(0,0,0),.33,.20,n=16),cyl(C_('A89C8A'),(0,0,.2),.17,.02,n=12)),Rz(0,0,90*s),(s*.68,yy,.33))
        turned(f,Rz(a),(x,y,0))
    for i,y in enumerate(np.arange(4.1,54,3.)):
        if i%5!=3:pk(7.9,y,-90+g.uniform(-3,3),CL[i%5])
        if i%4!=1:pk(-12.2,y,90+g.uniform(-3,3),CL[(i+2)%5])
    for x in(-4.4,1.4,8.):
        for y in np.arange(4.2,54,6.):box(C_('FFE2A0',5.),(x-.65,y-.08,Z-.14),(x+.65,y+.08,Z-.08));
    for y in np.arange(4.2,54,6.):w.lamp((1.4,y,3.),'FFA23E',4.6);w.lamp((-4.4,y,3.),'FF9A34',4.0);w.lamp((8.,y,3.),'FF9A34',3.6)
    pipe(C_('8A7460'),[(3.2,-4,Z-.62),(3.2,56,Z-.62)],.09,8,1);pipe(C_('A83A22'),[(3.5,-4,Z-.62),(3.5,56,Z-.62)],.06,8,1);ar=tex('arw',100,300,lambda c:c.drawPath(poly([(38,290),(38,120),(10,120),(50,20),(90,120),(62,120),(62,290)]),fillp('E8D8B8')),'5E544C')
    ex=tex('sortie',300,80,lambda c:(c.drawRect(skia.Rect.MakeWH(300,80),fillp('123A2A')),words(c,'出口',90,42,46,'EAFFE8'),c.drawPath(poly([(190,30),(236,30),(236,14),(276,40),(236,66),(236,50),(190,50)]),fillp('EAFFE8'))));[box(C_('123A2A'),(-1.5,y,2.45),(.5,y+.1,3.0)) or card(T_(ex,'FFFFFF',1.4),(-.5,y-.01,2.72),1.9,.5) for y in(13.,31.)]
@world
def ichi(w):   # OLD MARKET.  Bulbs, brown wood, tarpaulin; smells of fish
    w.sky=('1E1A18','1E1A18','1E1A18');w.stars=0;w.cloud=('1E1A18',0);w.shade,w.light=(.56,.50,.52),(1.10,.96,.80);w.sun=(-.36,-.36,.95);w.fog=(12,46,.92,'2E241E');w.fig=((1.02,.94,.82),(.54,.48,.52));w.box=(0,20,18);g=RG(15);q_=lambda k,x0,x1,y0,y1,z=0.,s=2.:quad(k,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(x0/s,y0/s),(x1/s,y0/s),(x1/s,y1/s),(x0/s,y1/s)])
    q_(T_('slab','7C7068',-1.),-8,8,-6,60);BR=['8A6A4C','9A7856','745640','A5835E'];TP=['5E7A78','8C8270','6A5048','4E6468','94664A'];
    kj=[tex(f'kan{i}',260,90,lambda c,s=s,b=b:(c.drawRect(skia.Rect.MakeWH(260,90),fillp(b)),words(c,s,130,46,58,'EFE3C8'),c.drawRect(skia.Rect.MakeWH(260,90),strk('2A1E18',9)))) for i,(s,b) in enumerate((('魚勝','3E5258'),('乾物','6E4A34'),('豆腐','7A705E'),('八百清','47573E'),('茶','5A4238'),('漬物','6A3A34')))]
    nr=[tex(f'nor{i}',200,110,lambda c,s=s,b=b:(c.drawRect(skia.Rect.MakeWH(200,110),fillp(b)),[words(c,q,36+j*64,56,52,'EFE6D2') for j,q in enumerate(s)],[c.drawLine(x,40,x,110,strk('2A1E18',5)) for x in(67,133)]),'3A4A50') for i,(s,b) in enumerate((('いらい','44565C'),('大漁旗','7A3E34'),('旬の味','4E5A44')))]
    for s in(-1,1):
        for i in range(17):
            y=-5+i*3.6;k=i*2+(s>0);L=3.5;xf=s*3.15;xb=s*6.4;a,b=sorted((xf,xb))
            box(T_('wood',BR[k%4],0,1.3),(a+(1.6 if s>0 else 0),y,0),(b-(0 if s>0 else 1.6),y+L,5.2)) if k%9!=8 else None
            [box(T_('wood','5E4634',0,1),(xf-.07,yy-.07,0),(xf+.07,yy+.07,3.0)) for yy in(y+.07,y+L-.07)]
            m=k%4;tz=.82
            box(T_('wood',BR[(k+1)%4],0,1),(a if s<0 else a,y+.15,0),(a+1.5 if s>0 else b,y+L-.15,tz) if s>0 else (b,y+L-.15,tz)) if 0 else box(T_('wood',BR[(k+1)%4],0,1),(min(xf,xf+s*1.4),y+.15,0),(max(xf,xf+s*1.4),y+L-.15,tz))
            if m==0:   # fish on ice
                box(C_('CDD8DA'),(min(xf,xf+s*1.35),y+.2,tz),(max(xf,xf+s*1.35),y+L-.2,tz+.10));[turned(lambda:(ball(C_(['8FA4AE','B0796A','A3AEB0'][j%3]),(0,0,0),.12,(.8,2.3,.6),9),mesh_(C_(['6E828C','8E5C50','7E8A8C'][j%3]),[(0,.22,0),(-.09,.42,.02),(.09,.42,.02)],[[0,1,2,2]]),ball(C_('F2F2EC'),(.05,-.18,.05),.022,n=5)),Rz(90*s+g.uniform(-14,14)),(xf+s*(.35+.5*(j//5)),y+.5+(j%5)*.6,tz+.17)) for j in range(10)]
            elif m==1:   # roots and greens in crates
                for j in range(3):
                    yy=y+.35+j*1.0;box(T_('wood','B08A60',0,1),(min(xf-s*.1,xf+s*.9),yy,tz),(max(xf-s*.1,xf+s*.9),yy+.85,tz+.24));cl=['D8D2C4','A8623A','6E8450','8E4A3C'][(j+i)%4];[ball(C_(cl),(xf+s*g.uniform(.05,.75),yy+g.uniform(.1,.75),tz+.28+g.uniform(0,.08)),.115,n=7) for _ in range(9)]
            elif m==2:[(cyl(C_(['7A5038','56646A','9A8A70'][j%3]),(xf+s*(.3+.55*(j//4)),y+.5+(j%4)*.8,tz),.17,.42,.19,12),cyl(C_('D8CDB6'),(xf+s*(.3+.55*(j//4)),y+.5+(j%4)*.8,tz+.42),.18,.07,n=12)) for j in range(8)]
            else:[pipe(C_(['B0905E','8A4A38'][j%2]),[(xf+s*.2,y+.4+j*.4,2.5),(xf+s*.2,y+.42+j*.4,1.9),(xf+s*.24,y+.4+j*.4,1.5)],[.03,.075,.02],7) for j in range(7)];[box(C_(['B8AE98','8C9890'][j%2]),(min(xf+s*.2,xf+s*1.),y+.4+j*.95,tz),(max(xf+s*.2,xf+s*1.),y+1.2+j*.95,tz+.34)) for j in range(3)]
            c=TP[k%5];n=8;[quad(C_(c if q%2 or k%3 else 'B8AE98'),[(xf-s*.95,y+L*q/n,2.55),(xf-s*.95,y+L*(q+1)/n,2.55),(xf+s*1.2,y+L*(q+1)/n,3.25),(xf+s*1.2,y+L*q/n,3.25)]) for q in range(n)];[quad(C_(c),[(xf-s*.95,y+L*q/n,2.55),(xf-s*.95,y+L*(q+1)/n,2.55),(xf-s*.96,y+L*(q+.5)/n,2.34),(xf-s*.96,y+L*(q+.5)/n,2.34)]) for q in range(n)]
            card(T_(kj[k%6],'FFFFFF',.8),(xf+s*.3,y+L/2,3.72),2.5,.80,-90*s);quad(T_(nr[k%3],'FFFFFF'),[(xf+s*1.42,y+.4,1.6),(xf+s*1.42,y+L-.4,1.6),(xf+s*1.42,y+L-.4,2.5),(xf+s*1.42,y+.4,2.5)])
            ball(C_('FFE2A8',3.2),(xf-s*.55,y+1.7,2.28),.095,n=8);cyl(C_('3E3630'),(xf-s*.55,y+1.7,2.36),.17,.13,.05,12);pipe(C_('2A1E18'),[(xf-s*.55,y+1.7,2.48),(xf-s*.55,y+1.7,4.4)],.012,5,1);w.lamp((xf-s*.6,y+1.7,2.15),'F2B466',3.1)
            if k%3==1:[box(T_('wood',['9A8264','6E7C78'][j%2],0,1),(xf-s*.75-.25,y+.5+j*.6,(j//3)*.3),(xf-s*.75+.25,y+1.05+j*.6,.3+(j//3)*.3)) for j in range(3)]
            if k%5==2:cyl(C_('5E7A80'),(xf-s*.7,y+2.4,0),.27,.46,.31,16);quad(C_('3E5258',0),[(xf-s*.7-.2,y+2.2,.42),(xf-s*.7+.2,y+2.2,.42),(xf-s*.7+.2,y+2.6,.42),(xf-s*.7-.2,y+2.6,.42)])
    for i,y in enumerate(np.arange(-5,58,2.4)):pipe(C_('4A3A30'),[(-6.4,y,5.2),(0,y,6.3),(6.4,y,5.2)],.07,7,2)
    [quad(('',['544840','6A5C50','5C5046'][i%3],0,0),[(s*6.5,y,5.25),(s*6.5,y+2.4,5.25),(0,y+2.4,6.4),(0,y,6.4)]) for s in(-1,1) for i,y in enumerate(np.arange(-5,58,2.4)) if (i+(s>0))%4!=0]
    for y in np.arange(1,56,7.2):wire(C_('2A1E18'),(-3.6,y,4.5),(3.6,y+1.4,4.6),.6,.013,16);[quad(C_(['B8AE98','7A3E34','5E7A78','94826A'][j%4]),[(-3.+j*.8,y+.1+j*.18,4.25-.5*math.sin(j/8*3.14)),(-2.55+j*.8,y+.1+j*.18,4.25-.5*math.sin(j/8*3.14)),(-2.78+j*.8,y+.1+j*.18,3.75-.5*math.sin(j/8*3.14)),(-2.78+j*.8,y+.1+j*.18,3.75-.5*math.sin(j/8*3.14))]) for j in range(8)]
@world
def kosaten(w):   # THE GREAT CROSSING.  Ink black and chalk white, and the mayor smiling down on it
    w.sky=('39424F','1C222C','0C0F15');w.stars=.3;w.cloud=('333B48',.9);w.moon=None;w.shade,w.light=(.42,.47,.60),(.86,.92,1.02);w.sun=(-.55,-.42,.74);w.fog=(26,120,.86,'2C3440');w.fig=((.94,.97,1.03),(.50,.55,.70));w.box=(0,20,34);g=RG(21)
    quad(T_('asphalt','4E545F',-1.),[(-70,-60,0),(70,-60,0),(70,110,0),(-70,110,0)],[(-29,-25),(29,-25),(29,46),(-29,46)]);wh=lambda P:quad(C_('E9EDF2'),[(x,y,.006) for x,y in P])
    C0=np.array([0,20.]);R0=13.
    for a in(0,90,45,135):   # four crossings through one middle
        r=math.radians(a);u=np.array([math.cos(r),math.sin(r)]);v=np.array([-u[1],u[0]])
        for t in np.arange(-R0*(1.32 if a%90 else 1.),R0*(1.32 if a%90 else 1.)+.1,1.05):
            if a%90==0 and 0:continue
            if a%90 and abs(t)<5.6 or a==90 and abs(t)<2.35:continue
            q=[C0+u*(t-.27)-v*2.,C0+u*(t+.27)-v*2.,C0+u*(t+.27)+v*2.,C0+u*(t-.27)+v*2.];wh(q)
    for sx in(-1,1):
        for sy in(-1,1):
            cx,cy=sx*13.4,20+sy*13.4;x0,x1=sorted((cx,sx*60));y0,y1=sorted((cy,20+sy*70));box(T_('slab','8A919C',0,2.),(x0,y0,0),(x1,y1,.06));box(C_('AEB5BF'),(x0-.05,y0-.05,0),(x1+.05,y1+.05,.05))
            pipe(C_('59616D'),[(cx+sx*.4,cy+sy*.4,0),(cx+sx*.4,cy+sy*.4,6.2),(cx-sx*2.5,cy+sy*.2,6.6)],[.13,.1,.06],9);box(C_('20262F'),(cx-sx*2.5-.6,cy+sy*.2-.15,6.0),(cx-sx*2.5+.6,cy+sy*.2+.15,6.5));ball(C_('E83848',3.),(cx-sx*2.5+.35,cy+sy*.2-.17,6.25),.14,(1,.4,1),8);w.lamp((cx-sx*2.,cy-sy*1.,4.4),'C9D6EA',8.)
            [cyl(C_('B9C0CA'),(cx+sx*.2,cy+sy*q,.05),.09,.8,n=10) for q in(1.6,2.8,4.)];[cyl(C_('B9C0CA'),(cx+sx*q,cy+sy*.2,.05),.09,.8,n=10) for q in(1.6,2.8,4.)]
    T4=[tex(f'dk{i}',300,400,sil((0,'252C38'),0,0,0,['E8ECF2','D9E2EE'][i%2],90+i,.09),['3A4250','323A47','424A58','2E3541'][i]) for i in range(4)]
    def tower(x0,x1,y0,y1,h,t):block(t,x0,x1,y0,h,'FFFFFF',.9 if 0 else 0);quad(T_(t,'FFFFFF'),[(x1,y1,0),(x0,y1,0),(x0,y1,h),(x1,y1,h)],[(0,0),(1,0),(1,round(h/3)/5),(0,round(h/3)/5)]);vblock(t,x0,y0,y1,h);vblock(t,x1,y0,y1,h);box(C_('4C5563'),(x0-.2,y0-.2,h),(x1+.2,y1+.2,h+.7))
    for sx in(-1,1):
        for sy in(-1,1):
            for i in range(4):
                for j in range(4):x=sx*(23+i*12);y=20+sy*(23+j*13);tower(x-5.4,x+5.4,y-5.8,y+5.8,g.uniform(11,20)+(i+j)*5,T4[g.integers(4)])
            x,y=sx*18.6,20+sy*18.;box(T_('slab','6A7380',0,3),(x-3.4,y-3,0),(x+3.4,y+3,4.4));[box(C_('9CA5B2'),(x-3.45,y-3.05,z),(x+3.45,y+3.05,z+.12)) for z in(.9,1.8,2.7,3.6)]
    # the mayor, eight floors tall
    box(C_('1A2029'),(-9.5,64,0),(9.5,72,40));box(C_('9CA5B2'),(-8.0,63.5,9.4),(8.0,63.9,31.8));card(T_(mayor(),'FFFFFF',1.05),(0,63.45,20.6),15.4,21.6);[w.lamp((x,60,8),'E8F0FF',12.) for x in(-6,6)];[pipe(C_('9CA5B2'),[(x,63.4,9.0),(x,61.4,8.2)],.12,7,1) for x in(-6,-2,2,6)]
    for i in range(5):box(C_('E9EDF2',1.3),(-8.2+i*3.5,63.9,1.2),(-5.6+i*3.5,63.98,5.6))
    for a,b in(((-13,33),(13,33.5)),((-13,7),(13,6.6)),((-13.5,7),(-13.2,33)),((13.5,7),(13.2,33))):[wire(C_('0E1218'),(*a,z),(*b,z),1.0,.022,20) for z in(8.2,8.8)]
def drained(k,cool=(.92,.98,1.10),dark=1.):   # pull the colour out of a set built in full colour; the statue's red bib stays red
    def f(c):
        c=np.asarray(c,float);l=(c*np.array([.30,.55,.15])).sum(-1,keepdims=True);o=np.clip((l+(c-l)*k)*np.array(cool)*dark,0,1)
        return c if c.ndim==1 and np.abs(c-np.array([232,32,58])/255).max()<.01 else o
    return f
@world
def roji(w):   # THE DEAD END.  Wet concrete, almost no colour, until something yellow lands
    _gai(w);w.sky=('3C424D','20252E','0D1015');w.cloud=('343A46',.9);w.stars=.2;w.moon=None;w.shade,w.light=(.42,.46,.58),(.80,.86,.96);w.fog=(16,70,.85,'2A303A');w.fig=((.94,.97,1.02),(.50,.54,.68));w.pal=drained(.12,(.92,.98,1.07),1.02);w.box=(12,16,24)
@world
def yane(w):   # ROOFTOPS.  One blue, one moon
    _gai(w);w.sky=('5E7FB4','22386E','0A1230');w.cloud=('35538E',.95);w.stars=1.;w.moon=((-.10,1,.44),.17,'F6F2DC');w.shade,w.light=(.40,.50,.82),(.78,.92,1.18);w.fog=(40,210,.80,'3A5590');w.fig=((.95,1.0,1.10),(.48,.56,.92));w.pal=drained(.30,(.74,.90,1.26),.92)
MC=dict(kawa=((.05,-1.6,1.3),(.2,10,2.),24,0),densha=((.3,1.2,1.4),(0,8,1.3),22,-2),chika=((1.6,20,.9),(-.2,40,1.6),23,3),parking=((-4.3,24,1.0),(2,22.,1.1),22,-3),ichi=((.6,9,.8),(-.2,22,1.7),23,-3),kosaten=((-.5,7.0,.7),(0,22,3.6),20,0),roji=((8.6,15.6,1.3),(20,16.0,2.0),21,2),yane=((9,12,34),(-6,75,16),24,4),kosa2=((3,30,11),(0,22,0),20,-10))
