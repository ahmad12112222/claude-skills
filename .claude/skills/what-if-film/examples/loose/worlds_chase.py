"""MIDNIGHT STREET: a rainy shopping street that never closes.  Crossing, shops, stacked neon, wires, a train bridge, a pagoda
tower under the moon, a dead-end alley on the right at y 14.2..17.6, and roofs as far as you can see for when we leave the ground."""
from live import *
BO=skia.Typeface('DejaVu Sans',skia.FontStyle.Bold());RG=lambda s:np.random.default_rng(s);INKC='17112A'
def rr(c,x,y,w,h,cl,r=0,ol=3,oc=INKC):
    q=skia.Rect.MakeXYWH(x,y,w,h);c.drawRoundRect(q,r,r,fillp(cl))
    if ol:c.drawRoundRect(q,r,r,strk(oc,ol))
NC=['FF3E6A','3EE0F0','FFD23E','FF7AD0','6AF08A','FF8A2E','B47AFF','F6F2FF']
def shopfront(k):
    g=RG(40+k)
    def goods(c,x0,y0,x1,y1,rows,cols):
        for r in range(rows):
            h=(y1-y0)/rows;yb=y0+(r+1)*h;c.drawRect(skia.Rect.MakeLTRB(x0,yb-5,x1,yb),fillp('4A3A5A'));x=x0+4
            while x<x1-14:w=g.uniform(9,20);hh=g.uniform(.45,.86)*(h-8);rr(c,x,yb-5-hh,w,hh,cols[g.integers(len(cols))],3,2);(c.drawRect(skia.Rect.MakeXYWH(x+2,yb-5-hh*.55,w-4,hh*.2),fillp('FFFFFF',.75)) if g.random()<.6 else 0);x+=w+g.uniform(1,5)
    def f(c):
        W_,H_=600,300
        if k==0:   # corner shop
            c.drawRect(skia.Rect.MakeWH(W_,H_),fillp('FFFBE8'));goods(c,10,20,250,250,4,NC);goods(c,350,20,590,250,4,NC);rr(c,255,10,45,290,'DFF6FF',0,5);rr(c,300,10,45,290,'DFF6FF',0,5);[c.drawLine(262+45*i,30,285+45*i,120,strk('FFFFFF',7)) for i in(0,1)];rr(c,266,60,68,34,'E8304A',4,3);words(c,'OPEN',300,76,22,'FFFFFF',BO)
        if k==1:   # noodles
            c.drawRect(skia.Rect.MakeWH(W_,H_),fillp('FFC46A'));c.drawRect(skia.Rect.MakeLTRB(0,170,W_,300),fillp('A8502E'));[c.drawLine(x,170,x,300,strk('7A3222',4)) for x in range(0,600,40)]
            for i in range(5):x=70+i*115;cl=['3A2A5A','7A2A4A','2A4A6A','4A3A2A','5A2A5A'][i];c.drawCircle(x,112,28,fillp(cl));c.drawPath(poly([(x-45,178),(x-34,138),(x+34,138),(x+45,178)]),fillp(cl));rr(c,x-24,158,48,20,'F6F2E8',8,3)
            for i in range(9):rr(c,20+i*64,14,46,52,'FFF6DC',2,3);words(c,'麺飯肉魚茶酒餅丼汁'[i],43+i*64,40,34,'C8203A')
        if k==2:   # game hall
            c.drawRect(skia.Rect.MakeWH(W_,H_),fillp('5A1A7A'))
            for i in range(8):
                x=12+i*73;rr(c,x,30,62,230,['FF3E8A','3EC8F0','FFD23E','6AF08A'][i%4],8,5);rr(c,x+7,42,48,96,'1A0E3A',5,3)
                for j in range(3):words(c,['7','★','♥','◆'][g.integers(4)],x+15+j*16,90,20,NC[g.integers(7)],BO)
                [c.drawCircle(x+14+j*17,160,6,fillp('FFFFFF')) for j in range(3)];rr(c,x+10,180,42,14,'FFFFFF',5,2)
        if k==3:   # chemist
            c.drawRect(skia.Rect.MakeWH(W_,H_),fillp('FFF23E'));goods(c,8,54,592,290,5,['E8304A','FFFFFF','2A8AE0','2AB87A','FF7AB0','FF8A2E'])
            for i in range(9):x=10+i*66;rr(c,x,6,58,40,['E8203A','FFFFFF'][i%2],3,3);words(c,['安い','特価','98円','薬','得','NEW','本日','2個','激安'][i],x+29,24,20,['FFF23E','E8203A'][i%2])
        if k==4:   # claw machines
            c.drawRect(skia.Rect.MakeWH(W_,H_),fillp('2A1A5A'))
            for i in range(4):
                x=14+i*147;rr(c,x,16,130,270,['FF5AA0','3EC8E0','FFB82E','8A6AF0'][i],10,6);rr(c,x+10,44,110,140,'E8F6FF',6,4);c.drawLine(x+65,44,x+65,86,strk('5A5A7A',5));c.drawPath(poly([(x+50,104),(x+65,84),(x+80,104)]),strk('5A5A7A',6))
                for j in range(9):cx,cy=x+24+(j%5)*20+g.uniform(-3,3),170-(j//5)*20;cl=NC[g.integers(7)];c.drawCircle(cx,cy,13,fillp(cl));c.drawCircle(cx,cy,13,strk(INKC,2.5));[c.drawCircle(cx+s*5,cy-2,2.2,fillp(INKC)) for s in(-1,1)]
                rr(c,x+18,200,50,20,'FFFFFF',5,3);c.drawCircle(x+94,210,11,fillp('E8203A'));c.drawCircle(x+94,210,11,strk(INKC,3));rr(c,x+38,240,54,36,'1A0E3A',5,3)
        if k==5:   # sushi, with a tank
            c.drawRect(skia.Rect.MakeWH(W_,H_),fillp('E8D8B8'));rr(c,16,40,250,150,'2A9AD0',8,6)
            for i in range(6):x,y=46+g.uniform(0,180),70+i*18;c.drawPath(poly([(x,y),(x+14,y-9),(x+32,y),(x+42,y-8),(x+42,y+8),(x+32,y),(x+14,y+9)]),fillp(['FF7A4A','F6F2FF','FFC83E'][i%3]))
            for i in range(4):[rr(c,290+i*76,40+j*84,64,74,'FFF6DC' if (i+j)%2 else 'FFD98A',2,4) for j in range(3)]
            words(c,'寿司',432,160,110,'C8203A',ol='FFFFFF');c.drawRect(skia.Rect.MakeLTRB(0,200,270,300),fillp('6A3A2E'))
        if k==6:   # old records and books
            c.drawRect(skia.Rect.MakeWH(W_,H_),fillp('E8A85A'));goods(c,8,16,380,290,5,['7A3A5A','3A5A8A','E8D0A0','A8402E','4A7A5A','F2C14E'])
            for i in range(4):x,y=440+(i%2)*95,80+(i//2)*110;c.drawCircle(x,y,42,fillp('17112A'));c.drawCircle(x,y,15,fillp(NC[i]));c.drawCircle(x,y,3,fillp('FFFFFF'));c.drawPath(ell(x,y,30,30),strk('4A4A6A',2))
        if k==7:   # pub
            c.drawRect(skia.Rect.MakeWH(W_,H_),fillp('7A2E2A'));[c.drawLine(x,0,x,300,strk('4A1A20',5)) for x in range(0,600,24)];rr(c,30,40,240,150,'FFB84A',0,8);[c.drawLine(30+i*40,40,30+i*40,190,strk('4A1A20',5)) for i in range(1,6)];c.drawLine(30,115,270,115,strk('4A1A20',5));c.drawCircle(110,150,20,fillp('7A3A2A'));c.drawCircle(190,146,22,fillp('7A3A2A'));rr(c,320,20,130,280,'FFD27A',0,8);[c.drawLine(320+i*32,20,320+i*32,300,strk('4A1A20',5)) for i in range(1,4)];[(rr(c,480+(i%2)*54,220-(i//2)*56,50,54,'E8C89A',12,4),words(c,'酒',505+(i%2)*54,246-(i//2)*56,28,'C8203A')) for i in range(6)]
        if k==8:   # shutter with a painted wave
            c.drawRect(skia.Rect.MakeWH(W_,H_),fillp('8A9AC0'));[c.drawLine(0,y,600,y,strk('5A6A98',3)) for y in range(8,300,13)]
            for cl,o in(('17112A',9),('FF5A9A',0)):c.drawPath(spline([(80,230),(130,110),(230,70),(300,120),(270,170),(230,140),(300,210),(420,230),(520,150),(540,240)],False),strk(cl,26+o))
            c.drawPath(spline([(110,220),(150,130),(230,95)],False),strk('FFFFFF',7))
        c.drawRect(skia.Rect.MakeWH(W_,H_),strk('2A1A3A',10))
    return tex(f'shop{k}',600,300,f)
def windows(k):
    g=RG(70+k);wall=['3A2E6A','5A2A5E','24386E','6A3448','2A4E6A','4A3A7A'][k%6]
    def f(c):
        for i in range(8):
            for j in range(8):
                x,y=i*50,j*50;lit=g.random()<.5;cl=['FFD27A','FFE9B0','FFB25A','FF9AC0','8AE8F0'][g.choice(5,p=[.38,.3,.16,.08,.08])] if lit else ['2A2A5E','343070','1E2450'][g.integers(3)];rr(c,x+8,y+9,34,31,cl,0,3,'140E2E')
                if lit and g.random()<.4:c.drawRect(skia.Rect.MakeXYWH(x+9,y+10,9+g.integers(9),29),fillp('FFFFFF',.4))
                if lit and g.random()<.22:c.drawCircle(x+26,y+26,5,fillp('3A2040'));c.drawRect(skia.Rect.MakeXYWH(x+20,y+30,13,9),fillp('3A2040'))
                c.drawLine(x+25,y+9,x+25,y+40,strk('140E2E',2));c.drawLine(x+6,y+42,x+44,y+42,strk('140E2E',3))
    return tex(f'wn{k}',400,400,f,wall)
def bigwin(k):   # one window, close enough to look into
    g=RG(90+k)
    def f(c):
        lit=k<5;b=['FFD98A','FFE9B8','FFB868','FFC8DC','A8F0F0','2A3270','342A6A'][k];c.drawRect(skia.Rect.MakeWH(160,140),fillp(b))
        if k in(0,3):[c.drawPath(poly([(x,0),(x+44*s,0),(x+26*s,140),(x,140)]),fillp(['E86A5A','5AA8C8'][k%2])) for x,s in((0,1),(160,-1))]
        if k==1:c.drawCircle(80,86,20,fillp('4A2A4A'));c.drawPath(poly([(48,140),(56,110),(104,110),(112,140)]),fillp('4A2A4A'))
        if k==2:[c.drawLine(0,y,160,y,strk('C8743A',4)) for y in range(8,140,13)]
        if k==4:rr(c,20,86,34,54,'3A8A6A',5,3);rr(c,96,30,50,36,'FFFFFF',3,3)
        if not lit:c.drawPath(poly([(20,0),(60,0),(20,140),(-20,140)]),fillp('FFFFFF',.10));c.drawPath(poly([(90,0),(110,0),(70,140),(50,140)]),fillp('FFFFFF',.10))
        c.drawLine(80,0,80,140,strk('2A1A3A',8));c.drawRect(skia.Rect.MakeWH(160,140),strk('2A1A3A',14))
    return tex(f'bw{k}',160,140,f)
def neon(n,s,bg,cl,vert=True,ol=None):
    L=len(s);w,h=(100,100*L*1.03+34) if vert else (max(160,92*L+40),130)
    def f(c):
        rr(c,5,5,w-10,h-10,bg,12,5,cl);rr(c,12,12,w-24,h-24,bg,8,2,'FFFFFF');words(c,s,w/2,64 if vert else h/2,82 if vert else 80,cl,vert=vert,ol=ol)
    return tex(n,w,h,f,bg),w/h
def place(w,f,a,c):
    n=len(w.L);R=Rz(a);turned(f,R,c)
    for i in range(n,len(w.L)):q=w.L[i];w.L[i]=(*(R@np.array(q[:3])+np.array(c)),*q[3:])
def bike(c):
    for y in(-.52,.52):pipe(C_('17112A'),[(0,y+.31*math.cos(a),.33+.31*math.sin(a)) for a in np.linspace(0,6.283,17)],.028,6,2);[pipe(C_('B8C0D8'),[(0,y+.3*math.cos(a),.33+.3*math.sin(a)),(0,y-.3*math.cos(a),.33-.3*math.sin(a))],.006,4) for a in np.linspace(0,3.14,5)[:-1]]
    [pipe(C_(c),q,.028,6) for q in([(0,-.52,.33),(0,-.40,.86)],[(0,-.42,.76),(0,.10,.36)],[(0,-.42,.80),(0,.20,.78)],[(0,.10,.36),(0,.24,.90)],[(0,.52,.33),(0,.10,.36)],[(0,.52,.33),(0,.20,.76)])];pipe(C_('17112A'),[(-.26,-.30,.98),(-.14,-.40,.94),(.14,-.40,.94),(.26,-.30,.98)],.022,6);ball(C_('17112A'),(0,.26,.93),.10,(.8,1.5,.45),8);box(C_('C8D0E0'),(-.16,-.78,.72),(.16,-.48,.94))
def cone(x,y):
    box(C_('E8502A'),(x-.19,y-.19,0),(x+.19,y+.19,.04));cyl(C_('FF6A2E'),(x,y,.04),.13,.55,.03,12);cyl(C_('FFFFFF'),(x,y,.24),.092,.12,.070,12,0)
def acu(x,y,z,yaw=0):   # air conditioner, fan and all.  front towards -y
    turned(lambda:(box(C_('D8DCEC'),(-.44,-.16,0),(.44,.16,.62)),*[box(C_('5A608A'),(-.40+.0,-.175,.08+i*.07),(-.30,-.165,.11+i*.07)) for i in range(0)]),Rz(yaw),(x,y,z));turned(lambda:(cyl(C_('3A4068'),(0,0,0),.25,.012,n=18),ball(C_('C8D0E8'),(0,0,.02),.055,(1,1,.5),7),*[turned(lambda:box(C_('8A94C0'),(.04,-.035,.012),(.21,.035,.03)),Rz(120*q+20)) for q in range(3)]),Rz(yaw)@Rz(0,90),np.array([x,y,z+.31])+Rz(yaw)@np.array([.08,-.19,0]))
def lampost(w,x,y,s):
    pipe(C_('3A3A66'),[(x,y,0),(x,y,4.4),(x-s*.4,y,5.0),(x-s*1.2,y,5.1)],[.085,.07,.055,.05],9);cyl(C_('3A3A66'),(x,y,0),.15,.5,.11,12);box(C_('FFF2C8',3.),(x-s*1.55,y-.12,4.98),(x-s*.95,y+.12,5.06));box(C_('3A3A66'),(x-s*1.6,y-.15,5.06),(x-s*.9,y+.15,5.16));w.lamp((x-s*1.2,y,4.6),'FFD08A',7.5)
def wrap_(c,w_=.2):pass
@world
def gai(w):
    w.sky=('FF5A98','6A2AB8','141052');w.cloud=('B04AC8',.95);w.stars=.8;w.moon=((-.10,1,.44),.15,'FFF0C8');w.shade,w.light=(.50,.44,.96),(1.02,.98,1.30);w.sun=(-.52,-.50,.80);w.fog=(34,190,.70,'7A3AC0');w.fig=((.98,.95,1.06),(.62,.54,1.04));w.box=(1,22,38);g=RG(12);R_=7.2
    SH=[shopfront(k) for k in range(9)];BW=[bigwin(k) for k in range(7)];WN=[windows(k) for k in range(6)]
    SG=[neon(f'ng{i}',*q) for i,q in enumerate((('カラオケ','FF2E6A','FFF6F0'),('居酒屋','FFE9C0','D8203A'),('ラーメン','E8203A','FFF23E'),('ゲーム','1A1050','3EF0F0'),('ホテル','2A0E4A','FF7AD0'),('喫茶','0E4A4A','FFE08A'),('薬','FFFFFF','18A860'),('質','FFD23E','D8203A'),('本','2A4AC8','FFFFFF'),('焼肉','17112A','FF6A2E'),('寿司','F6F2FF','2A4AC8'),('古着','E86A2E','FFF6E0'),('歯科','EAFBFF','2A8AD0'),('麻雀','0E6A3E','FFF23E'),('占い','4A1A8A','8AF0FF'),('酒','C8203A','FFFFFF')))]
    HZ=[neon(f'nh{i}',*q,False) for i,q in enumerate((('まんぷく','E8203A','FFF23E'),('ドキドキ','FF4AA0','FFFFFF'),('ミナト堂','18A8A0','FFFFFF'),('銀の猫','17112A','F2C14E'),('24時間','2A6AE0','FFFFFF'),('さかな丸','F6F2FF','2A5AC8'),('おもちゃ','FFB82E','D8203A'),('ねむらない','3A1A7A','6AF0F0')))]
    MU=[tex('mural0',300,170,lambda c:(c.drawRect(skia.Rect.MakeWH(300,170),fillp('FF4A7A')),[c.drawPath(poly([(150,85),(150+300*math.cos(a),85+300*math.sin(a)),(150+300*math.cos(a+.13),85+300*math.sin(a+.13))]),fillp('FFD23E')) for a in np.linspace(0,6.283,24,endpoint=False)],c.drawCircle(150,92,56,fillp('F6F2FF')),c.drawCircle(150,92,56,strk(INKC,6)),[c.drawPath(ell(150+s*20,86,8,13),fillp(INKC)) for s in(-1,1)],c.drawPath(spline([(126,112),(150,126),(174,112)],False),strk(INKC,6)),words(c,'げんき！',150,26,34,'FFFFFF',ol=INKC))),
        tex('mural1',300,170,lambda c:(c.drawRect(skia.Rect.MakeWH(300,170),fillp('2AC0D8')),c.drawRect(skia.Rect.MakeLTRB(120,30,180,170),fillp('F6F2FF')),c.drawRect(skia.Rect.MakeLTRB(120,30,180,170),strk(INKC,6)),c.drawRect(skia.Rect.MakeLTRB(120,70,180,120),fillp('E8203A')),words(c,'星水',150,95,30,'FFFFFF'),rr(c,132,10,36,20,'FFD23E',4,5),words(c,'シュワッ',55,60,30,'FFFFFF',ol=INKC),words(c,'100円',240,120,34,'FFF23E',ol=INKC))),
        tex('mural2',300,170,lambda c:(c.drawRect(skia.Rect.MakeWH(300,170),fillp('FFE9C8')),c.drawCircle(200,86,62,fillp('E8203A')),c.drawCircle(84,100,40,fillp('F2C8A0')),c.drawCircle(84,100,40,strk(INKC,5)),c.drawPath(poly([(40,86),(50,42),(118,42),(128,86)]),fillp('B8C0D8')),[c.drawLine(84+s*22,96,84+s*8,96,strk(INKC,5)) for s in(-1,1)],c.drawPath(spline([(64,114),(84,132),(104,114)],False),strk(INKC,5)),words(c,'安心の街',214,80,34,'FFFFFF'),words(c,'市長',214,122,26,'FFFFFF')))]
    # ground: wet road, kerbs, paint
    rd=T_('asphalt','8A86C8',-1.,1);sl=T_('slab','A89AD0',-1.,1);q_=lambda key,x0,x1,y0,y1,z=0.,s=2.4:quad(key,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(x0/s,y0/s),(x1/s,y0/s),(x1/s,y1/s),(x0/s,y1/s)])
    q_(rd,-4.6,4.6,-30,120);q_(rd,-90,-4.6,1,7);q_(rd,4.6,90,1,7);PV=((-30,0),(8,120))
    for s in(-1,1):
        for a,b in PV:
            x0,x1=sorted((s*4.6,s*(R_+.2)));q_(sl,x0,x1,a,b,.03,1.8);box(C_('B8B0DC'),(s*4.6-.09,a,0),(s*4.6+.09,b,.055))
        for a,b in((0,1),(7,8)):x0,x1=sorted((s*4.6,s*90));q_(sl,x0,x1,a,b,.03,1.8)
        [box(C_('F2C14E'),(s*5.25-.16,y,.03),(s*5.25+.16,y+.36,.042)) for y in np.arange(8,60,.42)]
    q_(sl,R_-.2,21.2,14.2,17.6,.0,1.8)
    wp=lambda x0,x1,y0,y1:box(C_('F0ECFF'),(x0,y0,0),(x1,y1,.006))
    [wp(x-.24,x+.24,1.4,6.6) for x in np.arange(-4.1,4.2,.92)];[wp(-4.5,4.5,y,y+.32) for y in(-.4,8.2)];[wp(-.07,.07,y,y+1.7) for y in np.arange(10,100,3.6)];[wp(-.07,.07,y,y+1.7) for y in np.arange(-28,-2,3.6)];[wp(s*x-.24,s*x+.24,1.4,6.6) for s in(-1,1) for x in(8.6,9.5,10.4)]
    WL=[('brick','C86A5A',2.1),('plaster','5A7AB8',3.6),('tiles','E8D8E8',1.8),('plaster','D88A5A',3.6),('brick','8A6AA8',2.1),('plaster','3E8A8A',3.6),('plaster','B85A7A',3.6),('brick','E0B078',2.1)]
    def bld(L,fl,k,dep=11.,shop=True,near=True):   # local: front at y=0 facing -y, x 0..L
        r=RG(500+k);tx,tint,sc=WL[k%8];wl=T_(tx,tint,0,sc);H0=3.5+fl*2.9;tr=['F0E6F4','3A2E5E','D8C8E8','E8B84A'][k%4];box(wl,(0,0,0),(L,dep,H0));box(C_('2A2050'),(-.05,-.10,H0),(L+.05,dep,H0+.55))
        if shop:
            t=SH[k%9];quad(T_(t,'FFFFFF',1.6),[(.25,-.02,.05),(L-.25,-.02,.05),(L-.25,-.02,2.75),(.25,-.02,2.75)]);[box(C_(tr),(x-.12,-.16,0),(x+.12,0,3.0)) for x in(.12,L-.12)];hz,a=HZ[k%8];hh=.74;ww=min(L-.4,hh*a*1.5);box(C_('2A1A3A'),(L/2-ww/2-.1,-.34,2.86),(L/2+ww/2+.1,0,2.96+hh+.08));quad(T_(hz,'FFFFFF',2.2),[(L/2-ww/2,-.36,2.92),(L/2+ww/2,-.36,2.92),(L/2+ww/2,-.36,2.92+hh),(L/2-ww/2,-.36,2.92+hh)]);w.lamp((L/2,-1.3,1.7),['FFE6B0','FFB45A','FF6AD0','FFE84A','C88AFF','FFD8A0','FFB86A','FF9A5A','8A9AFF'][k%9],5.4)
            if k%3!=0:   # striped awning
                c1,c2=[('E8304A','FFF6F0'),('2A8AA8','FFF6F0'),('F2A82E','8A2A3A'),('3EA86A','FFF6E0')][k%4];n=max(6,int(L/.42));[quad(C_([c1,c2][i%2]),[(L*i/n,-.95,2.38),(L*(i+1)/n,-.95,2.38),(L*(i+1)/n,-.04,2.84),(L*i/n,-.04,2.84)]) for i in range(n)];[quad(C_([c1,c2][i%2]),[(L*i/n,-.96,2.16),(L*(i+1)/n,-.96,2.16),(L*(i+1)/n,-.95,2.38),(L*i/n,-.95,2.38)]) for i in range(n)]
            else:
                for i,x in enumerate(np.arange(.6,L-.3,.95)):lantern((x,-.55,2.36),.19,['FF4A3A','FF8A3A','FFD06A'][(i+k)%3],1.25,string=.3)
            if near:   # clutter on the pavement
                z=r.integers(7);x=r.uniform(.7,L-.7)
                if z==0:[(box(C_(NC[j]),(x+j*.46-.2,-1.05,.05),(x+j*.46+.2,-.65,1.2)),box(C_('EAF8FF',1.2),(x+j*.46-.15,-1.07,.62),(x+j*.46+.15,-1.05,1.1)),ball(C_('FFFFFF'),(x+j*.46,-1.09,.38),.06,n=6)) for j in range(3)]
                if z in(1,5):[box(T_('wood',['F2B24A','E8604A','4A9AC8'][j%3],0,1),(x+(j%2)*.52-.24,-1.1,.05+(j//2)*.32),(x+(j%2)*.52+.24,-.72,.34+(j//2)*.32)) for j in range(5)]
                if z==2:[(cyl(C_('C8603A'),(x+j*.42,-.85,.03),.15,.28,.19,12),*[pipe(C_(['3EA86A','2E8A5A'][q%2]),[(x+j*.42,-.85,.28),(x+j*.42+.14*math.cos(q*1.3),-.85+.14*math.sin(q*1.3),.62),(x+j*.42+.30*math.cos(q*1.3),-.85+.30*math.sin(q*1.3),.70)],[.03,.05,.004],5,3) for q in range(6)]) for j in range(3)]
                if z==3:turned(lambda:bike(['E8304A','3AC0C8','F2C14E'][k%3]),Rz(80+k*7),(x,-.9,.03))
                if z in(4,6):obox(C_('F6F2FF'),(x,-1.0,.48),(.55,.05,.9),0,12);card(T_(SG[k%16][0],'FFFFFF'),(x,-1.04,.50),.30,.72,0,12)
                if k%4==1:x=L-.62;box(C_(['E8203A','2A6AE0','F6F2FF'][k%3]),(x-.40,-.78,.03),(x+.40,-.10,1.92));card(T_('w_vend','FFFFFF',2.),(x,-.795,.99),.74,1.84);w.lamp((x,-1.5,1.2),'9AD8FF',3.)
        n=max(1,int(L/1.75));st=k%4
        for f in range(fl):
            z=3.75+f*2.9
            if st==3:quad(C_('8AE8F0' if f%2 else 'FFD98A',1.5),[(.3,-.03,z+.35),(L-.3,-.03,z+.35),(L-.3,-.03,z+2.3),(.3,-.03,z+2.3)]);[box(C_('2A2050'),(x-.05,-.10,z+.3),(x+.05,0,z+2.35)) for x in np.linspace(.3,L-.3,n*2+1)];[box(C_(['6A3A5A','3A4A7A'][q%2]),(.4+r.uniform(0,L-1.6),-.045,z+.36),(1.1+r.uniform(0,.3),-.035,z+1.0+r.uniform(0,.6))) for q in range(0)]
            for i in range(n):
                x=(i+.5)*L/n;ww=.62
                if st!=3:
                    lit=r.random()<.62;t=BW[r.integers(5) if lit else 5+r.integers(2)];quad(T_(t,'FFFFFF',1.7 if lit else 0),[(x-ww,-.02,z+.55),(x+ww,-.02,z+.55),(x+ww,-.02,z+1.95),(x-ww,-.02,z+1.95)]);box(C_(tr),(x-ww-.08,-.12,z+.46),(x+ww+.08,0,z+.55));box(C_(tr),(x-ww-.08,-.10,z+1.95),(x+ww+.08,0,z+2.05))
                if st==1:
                    box(C_('D8D0E8'),(x-.85,-.85,z+.18),(x+.85,0,z+.30));box(C_('5A5A8A'),(x-.85,-.87,z+1.02),(x+.85,-.81,z+1.08));[box(C_('5A5A8A'),(x-.85+q*.212,-.86,z+.30),(x-.825+q*.212,-.82,z+1.02)) for q in range(9)]
                    if r.random()<.5:pipe(C_('3A3A66'),[(x-.8,-.7,z+1.7),(x+.8,-.7,z+1.7)],.015,5);[quad(C_(['F6F2FF','FF8AB0','8AD0F0','FFD86A'][r.integers(4)]),[(x-.6+q*.42,-.7,z+.98+.1*(q%2)),(x-.27+q*.42,-.7,z+.98+.1*(q%2)),(x-.27+q*.42,-.7,z+1.68),(x-.6+q*.42,-.7,z+1.68)]) for q in range(3)]
                elif st in(0,2) and r.random()<.45:acu(x+.1,-.22,z-.22)
        for i in range(1+int(L>5)):   # signs sticking out over the pavement
            x=[.35,L-.35][(i+k)%2];z=4.1
            while z<H0-1.0:
                t,a=SG[r.integers(16)];h=min(H0+.4-z,r.uniform(.9,1.1)/a if a>.6 else r.uniform(.72,.86)/a);ww=h*a;y=-.35-ww/2
                box(C_('2A1A3A'),(x-.12,y-ww/2-.05,z-.05),(x+.12,y+ww/2+.05,z+h+.05));[quad(T_(t,'FFFFFF',2.4),[(x+s*.125,y-s*ww/2,z),(x+s*.125,y+s*ww/2,z),(x+s*.125,y+s*ww/2,z+h),(x+s*.125,y-s*ww/2,z+h)]) for s in(-1,1)];box(C_('2A1A3A'),(x-.03,-.4,z+.2),(x+.03,0,z+.28))
                if z<9:w.lamp((x,y-.4,z+h/2),NC[(k+int(z))%7],4.6)
                z+=h+.28
        x=L*.5   # roof
        if k%3==0:[box(C_('4A3A6A'),(q-.05,.5,H0+.5),(q+.05,.6,H0+1.4)) for q in np.linspace(.6,L-.6,4)];m=MU[(k//3)%3];ww=L-.4;hh=ww*.567;box(C_('2A1A3A'),(.1,.38,H0+1.3),(L-.1,.62,H0+1.5+hh));quad(T_(m,'FFFFFF',1.9),[(.2,.36,H0+1.4),(L-.2,.36,H0+1.4),(L-.2,.36,H0+1.4+hh),(.2,.36,H0+1.4+hh)])
        elif k%3==1:cyl(T_('wood','A8704E',0,1),(x,3,H0+1.3),.95,1.7,n=14);cyl(C_('5A3A5A'),(x,3,H0+3.0),1.1,.7,.1,14);[box(C_('4A3A6A'),(x+a-.05,3+b-.05,H0+.4),(x+a+.05,3+b+.05,H0+1.3)) for a in(-.6,.6) for b in(-.6,.6)]
        else:pipe(C_('B8B8D8'),[(x,2,H0+.5),(x,2,H0+3.4)],.04,6);[pipe(C_('B8B8D8'),[(x-.7+.1*q,2,H0+2.+q*.32),(x+.7-.1*q,2,H0+2.+q*.32)],.022,5) for q in range(5)];[acu(q,2.5,H0+.55) for q in(1.,2.1)]
        ball(C_('FF3A4A',3.),(L-.4,.6,H0+.85),.10,n=6) if k%2 else None
        w.roof(w,L-.2,dep-2.2,H0+.55,k,.1,2.) if getattr(w,'town',None) else None
        w.wall(k*5+1,-.03,.7,L+.03,dep+.03,3.,H0) if getattr(w,'town',None) else None
    k=0
    for s,seg in((-1,((-30,0),(8,60))),(1,((-30,0),(8,14.2),(17.6,60)))):
        for a,b in seg:
            y=a
            while y<b-.5:
                L=min(g.uniform(4.0,6.4),b-y);L=b-y if b-y-L<3.2 else L;fl=int(g.integers(3,8));y_=y;kk=k
                if s>0:place(w,lambda:bld(L,fl,kk,14.2 if 7<y_<30 else 11,near=y_>-8),-90,(R_,y+L,0))
                else:place(w,lambda:bld(L,fl,kk,near=y_>-8),90,(-R_,y,0))
                y+=L;k+=1
    for s in(-1,1):   # side streets
        for a,c_y in((0,8),(180,0)):
            x=R_+.0
            for j in range(9):L=g.uniform(4.6,6.6);X=x+(11 if j==0 and 0 else 0);x+=L;place(w,lambda:bld(L,int(g.integers(3,8)) if j>2 else 3,k,.3 if j<3 else 5.4 if a==0 else 9,near=False),a,((s*X if s>0 else -X-L) if a==0 else (X+L if s>0 else -X),c_y-(.32 if a==0 else -.32)*(j<3),0));k+=1
    # poles and a mess of wires
    PL=[]
    for s in(-1,1):
        for i,y in enumerate(np.arange(9.4 if s>0 else 11.8,60,8.6)):
            x=s*4.95;pipe(C_('8A7AA0'),[(x,y,0),(x,y,9.2)],[.15,.11],9,2);[box(C_('6A5A80'),(x-.95,y-.05,z),(x+.95,y+.05,z+.1)) for z in(7.6,8.4)];cyl(C_('B0A8D0'),(x-s*.42,y,6.2),.27,.85,n=14);cyl(C_('F2C14E'),(x,y,.9),.158,.5,n=12,cap=0);PL.append((s,y,x));[cyl(C_('8AD8F0'),(x+q,y,8.5),.05,.16,.035,8) for q in(-.8,-.4,.4,.8)]
    for s in(-1,1):
        Q=[p for p in PL if p[0]==s]
        for a,b in zip(Q[:-1],Q[1:]):[wire(C_('17112A'),(a[2]+q,a[1],z),(b[2]+q,b[1],z),.5+.2*i,.016,12) for i,(q,z) in enumerate(((-.8,8.66),(.4,8.66),(.8,8.66),(-.7,7.75),(.7,7.7)))]
    for a,b in zip([p for p in PL if p[0]<0],[p for p in PL if p[0]>0]):
        wire(C_('17112A'),(a[2],a[1],7.7),(b[2],b[1],7.8),.7,.016,16);A_,B_=np.array((-7.1,a[1]+2,6.3)),np.array((7.1,b[1]+3,6.0));wire(C_('17112A'),A_,B_,.9,.013,18)
        for j,u in enumerate(np.linspace(.07,.93,10)):p=A_*(1-u)+B_*u;p[2]-=.9*4*u*(1-u)+.36;lantern(p,.20,['FF4A4A','FFB04A','FFE6A0','FF6AA8'][j%4],1.2,string=.12)
        w.lamp((0,a[1]+2.5,4.8),'FF9A6A',6.)
    [lampost(w,s*5.0,y,s) for s,y in((-1,8.7),(1,12.9),(-1,24),(1,31),(-1,40),(1,-.8),(-1,-5))]
    # lights at the crossing
    for x,y,a in((-5.0,.5,0),(5.0,7.6,180)):
        pipe(C_('4A4A78'),[(x,y,0),(x,y,4.6),(x+(1.6 if x<0 else -1.6),y,4.8)],.07,8);X=x+(1.3 if x<0 else -1.3);box(C_('2A2A4E'),(X-.62,y-.14,4.42),(X+.62,y+.14,4.86));[ball(C_(c,3. if c=='FF3A4A' else 0),(X-.38+.38*i,y+(-.15 if a==0 else .15),4.64),.13,(1,.4,1),8) for i,c in enumerate(('1E5A4A','6A5A2A','FF3A4A'))]
    # noodle cart
    def cart():
        box(T_('wood','C8603A',0,1.2),(-1.2,-.6,.45),(1.2,.6,1.05));[pipe(C_('17112A'),[(s*.9,.62*q,.36+0),(s*.9,.62*q+.001,.36)],.3,10) for s in() for q in()];[turned(lambda:cyl(C_('3A2A3A'),(0,0,0),.36,.08,n=18),Rz(0,90),(x,-.62,.38)) for x in(-.7,.7)];[box(C_('8A3A2A'),(x-.05,y-.05,1.0),(x+.05,y+.05,2.3)) for x in(-1.15,1.15) for y in(-.55,.55)];quad(C_('E8304A'),[(-1.5,-1.0,2.2),(1.5,-1.0,2.2),(1.3,0,2.7),(-1.3,0,2.7)]);quad(C_('B8203A'),[(-1.5,1.0,2.2),(1.5,1.0,2.2),(1.3,0,2.7),(-1.3,0,2.7)]);[quad(C_('FFF2D8' if i%2 else 'E8304A'),[(-1.4+i*.47,-1.0,1.75),(-.96+i*.47,-1.0,1.75),(-.96+i*.47,-.98,2.2),(-1.4+i*.47,-.98,2.2)]) for i in range(6)];[lantern((x,-1.05,1.55),.2,'FF5A3A',1.25,string=.4) for x in(-1.4,1.4)];[cyl(C_('B8C0D8'),(x,.1,1.05),.22,.3,n=14) for x in(-.5,.2)];w.lamp((0,-1.4,1.6),'FF9A4A',5.)
    place(w,cart,72,(-3.7,16.2,0));[cone(*p) for p in((3.6,11.2),(3.9,12.3),(-3.9,21),(4.0,20.2))]
    # train on the bridge
    ty=52;box(T_('slab','6A5AA0',0,2.4),(-70,ty,6.6),(70,ty+5,7.8));[box(T_('slab','7A6AB0',0,2.4),(x-.9,ty+.4,0),(x+.9,ty+4.6,6.7)) for x in(-14,-6.2,6.2,14)];box(C_('8A8ABC'),(-70,ty-.05,7.8),(70,ty+.1,8.6))
    for i in range(7):
        x=-34+i*9.6;box(C_('E8E6F6'),(x,ty+1,8.0),(x+9.2,ty+4,11.2));box(C_('2AB88A'),(x-.02,ty+.97,8.5),(x+9.22,ty+4.03,8.95));[quad(C_('FFE9A8',2.4),[(x+.5+q*1.45,ty+.98,9.4),(x+1.6+q*1.45,ty+.98,9.4),(x+1.6+q*1.45,ty+.98,10.6),(x+.5+q*1.45,ty+.98,10.6)]) for q in range(6)];[box(C_('4A2A5A'),(x+.8+q*1.45,ty+.96,9.4),(x+1.2+q*1.45,ty+.97,10.05)) for q in range(0,6,2)]
    # and a department store closing the other end
    box(T_('plaster','5A3A8A',0,3.6),(-16,-40,0),(16,-31,24));[quad(C_('FFE0A0' if (i+j)%3 else 'FF9AC8',1.6),[(x,-30.97,z),(x+2.2,-30.97,z),(x+2.2,-30.97,z+1.7),(x,-30.97,z+1.7)]) for i,x in enumerate(np.arange(-15,14,3.)) for j,z in enumerate(np.arange(4.4,14,2.9))];[quad(T_(SH[q],'FFFFFF',1.7),[(x+5.8,-30.96,.1),(x,-30.96,.1),(x,-30.96,3.2),(x+5.8,-30.96,3.2)]) for q,x in ((0,-12),(4,-6),(2,.2),(3,6.2))]
    turned(lambda:(box(C_('2A1A3A'),(-7.4,-.3,0),(7.4,.2,8.4)),quad(T_(MU[0],'FFFFFF',2.),[(-7,-.32,.2),(7,-.32,.2),(7,-.32,8.1),(-7,-.32,8.1)])),Rz(180),(0,-30.6,14.4))
    # pagoda tower at the far end, lit up red
    for i in range(6):
        z=10*i*.92;r=9.5-i*1.25;y=112;box(C_('C8304A'),(-r*.62,y-r*.62,z),(r*.62,y+r*.62,z+7.6));[box(C_('FFD27A',2.2),(x-.55,y-r*.62-.05,z+2),(x+.55,y-r*.62,z+5.6)) for x in np.linspace(-r*.42,r*.42,4)];n=13;X=np.linspace(-1,1,n);V=[]
        for q in range(n):cu=2.2*abs(X[q])**3;V+=[(X[q]*r*1.15,y-r*1.15,z+7.2+cu),(X[q]*r*.66,y-r*.5,z+9.6),(X[q]*r*1.15,y-r*1.15,z+6.7+cu)]
        mesh_(C_('2A3A7A'),V,[[3*q+a,3*q+3+a,3*q+4+a if a==0 else 3*q+3+2,3*q+1+a if a==0 else 3*q+2] if a==0 else [3*q,3*q+3,3*q+5,3*q+2] for q in range(n-1) for a in(0,1)]);[lantern((s*r*1.05,y-r*1.1,z+7.6),.9,'FFB04A',1.2,string=1.) for s in(-1,1)]
    pipe(C_('F2C14E'),[(0,112,55),(0,112,70)],[.5,.05],8)
    # roofs for ever
    if getattr(w,'town',None):w.town(w,g,SG,MU)
    else:
        for i in range(-10,11):
            for j in range(-3,14):
                x,y=i*13+g.uniform(-2,2),j*12.5+g.uniform(-2,2)+3
                if abs(x)<25 and y<62 or (abs(x)<11) or abs(y-4)<9:continue
                a,b,h=g.uniform(4,5.8),g.uniform(4,5.5),g.uniform(9,30)+(8 if abs(i)>6 else 0);t=WN[g.integers(6)]
                for p,L in(([(x-a,y-b),(x+a,y-b)],2*a),([(x+a,y-b),(x+a,y+b)],2*b),([(x-a,y+b),(x-a,y-b)],2*b),([(x+a,y+b),(x-a,y+b)],2*a)):quad(T_(t,'FFFFFF',1.),[(*p[0],0),(*p[1],0),(*p[1],h),(*p[0],h)],[(0,0),(round(L/2.2)/8,0),(round(L/2.2)/8,round(h/2.6)/8),(0,round(h/2.6)/8)])
                box(C_(['3A3478','5A3A7A','2E4A80','6A3A62'][g.integers(4)]),(x-a-.1,y-b-.1,h-.01),(x+a+.1,y+b+.1,h+.6));z=g.integers(5)
                if z==0:t,q=SG[g.integers(16)];hh=6;box(C_('2A1A3A'),(x-hh*q/2-.2,y-b-.6,h-4),(x+hh*q/2+.2,y-b-.2,h+hh-3.6));quad(T_(t,'FFFFFF',2.2),[(x-hh*q/2,y-b-.62,h-3.8),(x+hh*q/2,y-b-.62,h-3.8),(x+hh*q/2,y-b-.62,h+hh-3.8),(x-hh*q/2,y-b-.62,h+hh-3.8)])
                if z==1:cyl(T_('wood','A8704E',0,1),(x,y,h+1.4),1.5,2.4,n=12);cyl(C_('5A3A5A'),(x,y,h+3.8),1.7,1.,.1,12)
                if z==2:box(C_('8A7AB8'),(x-1.6,y-1.4,h),(x+1.4,y+1.5,h+2.6));pipe(C_('D8D0F0'),[(x,y,h+2.6),(x,y,h+7)],.07,5);ball(C_('FF3A4A',3.),(x,y,h+7.1),.2,n=6)
                if z==3:m=MU[g.integers(3)];box(C_('2A1A3A'),(x-a*.9,y-b-.1,h+1),(x+a*.9,y-b+.2,h+1.3+a*1.02));quad(T_(m,'FFFFFF',1.8),[(x-a*.86,y-b-.12,h+1.1),(x+a*.86,y-b-.12,h+1.1),(x+a*.86,y-b-.12,h+1.1+a*.975),(x-a*.86,y-b-.12,h+1.1+a*.975)])
    # ---------- the dead end
    y0,y1,xb=14.2,17.6,21.;box(T_('brick','B0607A',0,2.1),(xb,y0-1,0),(xb+.6,y1+1,8.6));box(C_('E8D8E8'),(xb-.12,y0,8.4),(xb+.7,y1,8.7))
    gf=tex('graf',300,200,lambda c:[c.drawPath(spline(p,False),strk(cl,z)) for p in([(40,150),(70,60),(120,120),(170,50),(220,140),(262,70)],) for cl,z in(('17112A',44),('3EE0F0',32),('FFFFFF',6))]+[words(c,'行止',150,178,36,'FFD23E',ol='17112A')],'B0607A')
    turned(lambda:quad(T_(gf,'D8C8E8'),[(-1.45,-.02,.5),(1.45,-.02,.5),(1.45,-.02,2.4),(-1.45,-.02,2.4)]),Rz(-90),(xb-.01,(y0+y1)/2,0))
    for yy,s in((y0,1),(y1,-1)):   # pipes, units, vents, barred windows, meters
        for x in(8.4,12.6,16.9,19.6):pipe(C_(['C86A4A','6A8AB8','A8A0C8','D8A04A'][int(x)%4]),[(x,yy+s*.09,0),(x,yy+s*.09,11)],.07,8,2);[cyl(C_('4A4070'),(x,yy+s*.09,z),.095,.1,n=10) for z in(1.2,3.4,5.6)]
        pipe(C_('8A8AB8'),[(8.4,yy+s*.12,3.1),(14.6,yy+s*.12,3.1),(14.6,yy+s*.12,6.5)],.05,7,2)
        for x,z in((10.2,2.5),(11.5,2.5),(15.4,2.3),(18.2,3.0),(10.6,5.6),(15.8,5.4)):acu(x,yy+s*.20,z,0 if s<0 else 180)
        for x,z,k_ in((13.6,3.6,0),(17.6,5.6,2),(9.4,4.2,1),(20.2,4.6,3)):
            Z=yy+s*.03;quad(T_(BW[k_],'FFFFFF',1.7),[(x-s*.5*-1,Z,z),(x+s*.5*-1,Z,z),(x+s*.5*-1,Z,z+.95),(x-s*.5*-1,Z,z+.95)]);[box(C_('2A2050'),(x-.5+q*.2-.015,min(Z,Z+s*.06),z),(x-.5+q*.2+.015,max(Z,Z+s*.06),z+.95)) for q in range(6)];w.lamp((x,yy+s*.8,z+.3),'FFC87A',2.6)
        [box(C_('9A9AC0'),(x-.16,min(yy,yy+s*.2),1.2),(x+.16,max(yy,yy+s*.2),1.62)) for x in(11.0,11.45,11.9)]
    pt=tex('want',120,160,lambda c:(rr(c,3,3,114,154,'FFF6DC',0,5),words(c,'お尋ね者',60,18,22,'C8203A'),c.drawCircle(60,78,32,fillp('F6F2FF')),c.drawCircle(60,78,32,strk(INKC,5)),[c.drawPath(ell(60+s*12,76,4,7),fillp(INKC)) for s in(-1,1)],c.drawPath(spline([(52,48),(46,34),(62,28),(74,38)],False),strk(INKC,5)),c.drawPath(ell(76,44,6,8),fillp(INKC)),words(c,'10億円',60,136,26,INKC)))
    for x,z,a in((12.0,1.55,3),(15.0,1.7,-4),(17.8,1.5,5)):turned(lambda:quad(T_(pt,'FFFFFF'),[(-.24,-.02,-.32),(.24,-.02,-.32),(.24,-.02,.32),(-.24,-.02,.32)]),Rz(0,0,a),(x,y1-.0,z))
    def bin_(c,lid=1):cyl(C_(c),(0,0,0),.26,.72,.31,16);cyl(C_('D8D8F0'),(0,0,.72),.34,.07,.30,16) if lid else None;pipe(C_('4A4A78'),[(-.08,0,.82),(0,0,.88),(.08,0,.82)],.02,5)
    [turned(lambda:bin_(c),Rz(a),(x,y,0)) for c,a,x,y in(('4A9AA8',10,20.3,14.7),('E8803A',40,19.55,14.65),('6A8AC8',0,13.2,17.15))]
    for i,(x,y,z) in enumerate(((20.2,17.1,0),(20.2,17.1,.34),(20.25,17.1,.68),(19.6,17.15,0),(19.62,17.15,.34),(14.6,14.6,0),(14.62,14.62,.34))):box(C_(['E8304A','F2B82E','3A8AD0'][i%3]),(x-.27,y-.2,z),(x+.27,y+.2,z+.31));box(C_('17112A'),(x-.2,y-.205,z+.10),(x+.2,y+.205,z+.20))
    turned(lambda:bike('FF7AA8'),Rz(84,0,8),(16.4,17.2,0));[obox(T_('wood','D8A06A',0,1),(18.6+q*.1,14.42+q*.03,.6),(.9,.05,1.2),4*q,8) for q in range(2)]
    # the little stone statue, red bib, in its corner
    turned(lambda:(box(T_('slab','A8A0C8',0,1.2),(-.3,-.25,0),(.3,.25,.22)),cyl(C_('B8B4D0'),(0,0,.22),.17,.40,.14,14),ball(C_('B8B4D0'),(0,0,.76),.155,n=10),cyl(C_('E8203A'),(0,0,.52),.19,.12,.15,14),*[ball(C_('3A3458'),(s*.05,-.145,.78),.014,(1.6,.6,.5),5) for s in(-1,1)],box(T_('wood','8A4A3A',0,1),(-.42,-.3,1.15),(.42,.3,1.21)),*[box(C_('E0283A'),(s*.34-.03,-.2,0),(s*.34+.03,-.14,1.15)) for s in(-1,1)],lantern((0,-.26,1.02),.07,'FFC25A',1.2,string=.05)),Rz(-90),(20.55,15.75,0));w.lamp((20.2,15.8,.95),'FFB45A',1.8)
    pipe(C_('4A4A78'),[(21,16.6,4.6),(20.5,16.6,4.9),(20.2,16.6,4.7)],.035,6);ball(C_('FFE6A0',3.4),(20.2,16.6,4.5),.13,n=8);w.lamp((19.9,16.4,4.2),'FFC25A',6.);[wire(C_('17112A'),(x,y0,z),(x+1.4,y1,z+.4),.4,.012,10) for x,z in((9,6.2),(12,7),(17,7.6))]
    a,b=np.array((11.2,y0,5.2)),np.array((11.8,y1,5.4));wire(C_('17112A'),a,b,.3,.01,10);[quad(C_(['F6F2FF','FF8AB0','8AD0F0'][i]),[a+(b-a)*u+(0,0,-.95),a+(b-a)*(u+.16)+(0,0,-.95),a+(b-a)*(u+.16)+(0,0,-.24),a+(b-a)*u+(0,0,-.24)]) for i,u in enumerate((.2,.42,.64))]
    for x,y,cl in((9.4,15.9,'FF6AA8'),(12.6,15.6,'8AA8FF')):w.lamp((x,y,3.2),cl,4.4)
CAMS=dict(street=((-1.2,-5.5,1.5),(.2,12,3.4),22,-2),far=((2.6,30,1.2),(-.6,-6,3.2),23,3),alley=((8.6,15.6,1.3),(20,16.0,2.0),21,2),mouth=((20.2,15.4,1.2),(8,16.1,1.9),22,-3),up=((9,16,30),(-6,75,12),24,4),shop=((-2.4,9.5,1.5),(-9,15,2.6),24,0))
if __name__=='__main__':
    import time;OUT_=sys.argv[4:]
