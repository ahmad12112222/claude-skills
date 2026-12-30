"""Places of the lie film.  Every set is a function; FG = things that stand in front of people, HOLES = window openings (screen corners are written next to the plate)."""
FG=[];HOLES={}
def dk(c,k='8C78B0'):return peers.people._c.darker(c,k)
def mt(c,d=None):return mat('m'+c+(d or ''),c,d or dk(c),None)
def fg(*o):
    for q in o:FG.extend(q if isinstance(q,(list,tuple)) else [q])
def skydome(st,name='dsk',cl=None,seed=4,cz=60):   # smooth sky with flat puffy clouds
    cam.data.clip_end=2500
    g=grad(name,st,10,0,0);m_=g.data.materials[0];bpy.data.objects.remove(g);v,f=sph(470,64,40);ns(obj('sky',v,f,m_))
    if cl:
        import random as _r;r=_r.Random(seed);c=SP.tone('cl',cl,(.02,),(-.5,-.4,.75)) if 'SP' in globals() else flat('cl',cl[1])
        for i in range(9):
            cx=-330+i*80+r.uniform(-20,20);z=cz+r.uniform(-25,60)
            for j in range(r.randrange(7,13)):s_=r.uniform(7,17);v,f=sph(1,26,16,(cx+r.gauss(0,18),380,z+abs(r.gauss(0,6))),(s_*1.3,s_*.5,s_*.8));ns(obj('cl',v,f,c))
def slab(x0,x1,z0,z1,y,m):return quad([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],m)
def car(c='F6F3FB',c2=None,x=0,y=0,z=0,yaw=0,k=1,ln=.02):   # a rounded car seen from the side, nose to -x
    b=mt(c,c2);d=flat('cwin','2A3358');gl=flat('cwg','8FC4E6');bl=mt('2A2A3C','16162A');o=[]
    prof=[(-1.75,.30),(-1.80,.62),(-1.62,.80),(-.95,.90),(-.45,1.34),(.70,1.36),(1.25,.98),(1.72,.90),(1.80,.62),(1.76,.30)]
    v=[(a,q*(.62 if h_<1.0 else .50),h_) for q in(-1,1) for a,h_ in prof];n=len(prof);o.append(obj('car',v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],b,ln,False))
    for q in(-1,1):
        yy=q*.635;o.append(ns(obj('cw',[(-.80,yy*.99,.93),(.02,yy*.99,.93),(.02,yy*.87,1.27),(-.42,yy*.87,1.27)],[(0,1,2,3)],gl)));o.append(ns(obj('cw',[(.10,yy*.99,.93),(1.06,yy*.99,.93),(.68,yy*.87,1.28),(.10,yy*.87,1.27)],[(0,1,2,3)],gl)));o.append(ns(obj('cl2',[(-1.7,yy,.52),(1.7,yy,.52),(1.7,yy,.55),(-1.7,yy,.55)],[(0,1,2,3)],flat('cgold','F2C14E'))))
        for a in(-1.12,1.12):
            for r_,m_,e in((.34,bl,0),(.20,mt('D8DCEC','8890B4'),.02)):
                w=[(a+r_*math.cos(t),q*(.52+j*.12+e),.34+r_*math.sin(t)) for j in(0,1) for t in[math.tau*i/26 for i in range(26)]];o.append(obj('whl',w,[(i,26+i,26+(i+1)%26,(i+1)%26) for i in range(26)]+[tuple(range(26)),tuple(range(51,25,-1))],m_,ln*.7,False))
    v,f=sph(.10,18,12,(-1.74,-.42,.66));o.append(obj('hl',v,f,flat('hlm','FFF3C0'),ln*.6));M_=Matrix.Translation(V((x,y,z)))@Matrix.Rotation(rad(yaw),4,'Z')@Matrix.Scale(k,4)
    for q in o:q.matrix_world=M_
    return o
def words(t,c,bg,sz=.6,font=None):
    def dr(d,w,h_):d.rectangle([0,0,w,h_],fill=rgbm(bg));d.text((w/2,h_*.5),t,font=fnt(h_*sz),fill='#'+c,anchor='mm')
    return dr
MARKS=[(1,'3','B0584A'),(2,'4','4A7AB0'),(3,'5','B0584A'),(4,'6','4A7AB0'),(5,'7','4E9A6A'),(6,'8','B0584A')]
def kitchen(bk=0,night=0,pic_=0):
    ca,cb=mt('F6E6C8','B89AA8'),mt('E8A878','A06A72');plane(0,ca)
    for i in range(-14,15):
        for j in range(-5,8):
            if (i+j)%2:x,y=i*.55,-2.6+j*.55;obj('tl',[(x,y,.002),(x+.55,y,.002),(x+.55,y+.55,.002),(x,y+.55,.002)],[(0,1,2,3)],cb)
    wall(2.6,flat('wu','8FC7B4'));[slab(-9+i*.5,-9+i*.5+.22,1.0,6,2.585,flat('st','9ED2C0')) for i in range(38)];pn=mt('F7F1E4','B4A6C0');box('dado',(-9,2.5,0),(9,2.6,1.0),pn,.012);[box('dd',(-9+i*.62,2.47,.12),(-9+i*.62+.52,2.5,.86),mt('EFE6D4','A99CB8'),.006) for i in range(30)]
    fr=mt('FFFBF0','B4A6C4');dr_=mt('D9674E','8A3450')
    box('door',(-.52,2.44,.02),(.52,2.5,2.05),dr_,.012);[box('dp',(a,2.41,z0),(a+.38,2.44,z1),mt('E47A5E','963E56'),.008) for a in(-.43,.05) for z0,z1 in((.14,.86),(1.02,1.86))];ball(.42,2.36,.98,.035,mt('F2C14E','A8683E'),.006)
    for x in(-.66,.52):box('jb',(x,2.36,0),(x+.14,2.5,2.16),fr,.012)
    box('jt',(-.72,2.36,2.05),(.72,2.5,2.20),fr,.012)
    for i,(n,a,c) in enumerate(MARKS):z=.80+.058*i;slab(.535,.62,z,z+.007,2.352,flat('mk'+c,c))
    # window over the sink
    box('wf',(-2.75,2.42,1.15),(-1.25,2.5,2.15),fr,.014);slab(-2.66,-1.34,1.24,2.06,2.41,flat('sk','BFE8FA' if not night else '2A3A78'));slab(-2.66,-1.34,1.24,1.42,2.405,flat('hg','86C878' if not night else '1E3A5A'));box('wm',(-2.02,2.38,1.24),(-1.98,2.41,2.06),fr);box('wm',(-2.66,2.38,1.62),(-1.34,2.41,1.66),fr)
    for s_ in(-1,1):
        for i in range(4):cyl(-2.0+s_*(.70+.07*i),2.34,.045,1.05,2.22,mt('F2C14E','B07050'),.007,1,10)
    wd=mt('E0A468','8E5A58');box('ct',(-3.4,1.9,0),(-.95,2.5,.84),mt('4E8FA6','2C5276'),.014);[box('cd',(-3.34+i*.60,1.87,.10),(-3.34+i*.60+.54,1.9,.76),mt('5FA4BA','336084'),.008) for i in range(4)];box('ctp',(-3.45,1.84,.84),(-.90,2.52,.90),wd,.012);box('snk',(-2.4,1.95,.895),(-1.6,2.35,.905),mt('AEB6CC','6A7094'),.006);bar((-2.0,2.40,.90),(-2.0,2.40,1.14),.016,mt('D8DCEC','8890B4'),.005);bar((-2.0,2.40,1.14),(-2.0,2.22,1.10),.014,mt('D8DCEC','8890B4'),.005)
    cyl(-1.18,2.2,.07,.90,1.06,mt('E2574C','8A2C48'),.007,1.15);[bar((-1.18,2.2,1.05),(-1.18+.10*a,2.2+.02*a,1.30),.010,mt(c,dk(c)),.004) for a,c in((-1,'E0A468'),(.1,'D8DCEC'),(1,'8A5A44'))]
    # fridge with crayon drawings, shelf
    box('fg_',(1.35,1.85,0),(2.25,2.5,1.86),mt('F4B9A8','B06E84'),.02);box('fl',(1.35,1.84,1.16),(2.25,1.86,1.18),mt('8A4A5E','5A2E48'));[box('fh',(1.42,1.80,a),(1.46,1.85,b),mt('F2F0FA','A8A4C4'),.006) for a,b in((.70,1.08),(1.26,1.50))]
    def kid(k):
        def d_(d,w,h_):
            r=random.Random(k);d.rectangle([0,0,w,h_],fill='#FFFDF4')
            if k==0:d.ellipse([w*.68,h_*.06,w*.92,h_*.06+w*.24],fill='#FFC83A');d.polygon([(w*.12,h_*.9),(w*.12,h_*.5),(w*.35,h_*.28),(w*.58,h_*.5),(w*.58,h_*.9)],fill='#E2574C');d.rectangle([w*.28,h_*.66,w*.42,h_*.9],fill='#4AB6C8')
            if k==1:[d.ellipse([w*(.5+.24*math.cos(a))-w*.13,h_*(.42+.2*math.sin(a))-w*.13,w*(.5+.24*math.cos(a))+w*.13,h_*(.42+.2*math.sin(a))+w*.13],fill='#F08AAE') for a in[math.tau*i/6 for i in range(6)]];d.ellipse([w*.36,h_*.42-w*.14,w*.64,h_*.42+w*.14],fill='#FFD24A');d.line([(w*.5,h_*.62),(w*.5,h_*.96)],fill='#4E9A6A',width=max(3,w//18))
        return d_
    for k,x,z in((0,1.56,1.36),(1,1.86,1.30)):pic('kd%d'%k,x,x+.26,z,z+.34,1.835,kid(k),300)
    if pic_:pic('gran',.86,1.24,1.18,1.70,2.49,granpic,500)   # Pip's picture, found and hung up at last
    box('sf',(2.5,2.25,1.45),(3.6,2.5,1.50),wd,.010);[cyl(2.65+.2*i,2.38,.065,1.50,1.70+.04*(i%2),mt(c,dk(c)),.007) for i,c in enumerate(('E2574C','F2C14E','4E8FA6','4E9A6A','F4B9A8'))]
    box('st_',(2.42,1.85,0),(3.4,2.5,.90),mt('F2F0FA','A8A4C4'),.016);box('sg',(2.55,1.83,.18),(3.27,1.86,.66),flat('ov','3A3050'),.01);[cyl(2.65+.45*i,2.15,.13,.90,.915,mt('4A4660','2A2640'),.006) for i in range(2)];cyl(2.66,2.12,.12,.915,1.10,mt('E2574C','8A2C48'),.009)
    bar((0,0.9,2.6),(0,.9,5),.010,mt('3A3050'));cyl(0,.9,.26,2.38,2.62,mt('F2C14E','A8683E'),.014,.35);ball(0,.9,2.38,.09,flat('blb','FFF6D8'),0)
    if bk:
        for i,(x,y) in enumerate(((-1.75,.55),(-.75,1.35),(1.05,.35),(1.75,1.25))):cyl(x,y,.15,0,.30,mt(('8FA0C8','E2574C','F2C14E','4E9A6A')[i]),.012,1.2);cyl(x,y,.165,.27,.285,flat('wat','7FD0F4'),.004,1.0)
        [quad([(a+.34*q*math.cos(t)*(1+.2*math.sin(3*t)),1.0+a*.0,3.2) for t in[0,1,2]],flat('zz','8FC7B4')) for a,q in((0,.01),)]
    M.update(foc=.40,specks=0,dust=.25,shaft=1,shaftc='FFE8B0',hz=('A8D4C0','B8D8C0'),fog='E8E4C0');return 3.4
def granpic(d,w,h_):   # Pip and Grandad, in crayon
    r=random.Random(5);u=w/100;d.rectangle([0,0,w,h_],fill='#FFFDF4');d.rectangle([0,h_*.80,w,h_],fill='#8FD070')
    for i in range(26):x=r.uniform(0,w);d.line([(x,h_*.80),(x+r.uniform(-3,3)*u,h_*(.80-r.uniform(.02,.06)))],fill='#5CAA50',width=int(2*u))
    d.ellipse([70*u,5*u,92*u,27*u],fill='#FFC83A');[d.line([(81*u+14*u*math.cos(a),16*u+14*u*math.sin(a)),(81*u+20*u*math.cos(a),16*u+20*u*math.sin(a))],fill='#FFC83A',width=int(2.4*u)) for a in[math.tau*i/9 for i in range(9)]]
    def man(x,y,s,c,hair,dress=0):
        L=int(3*u);d.line([(x,y+20*s*u),(x,y+48*s*u)],fill=c,width=int(12*s*u));[d.line([(x+q*3*s*u,y+46*s*u),(x+q*6*s*u,y+70*s*u)],fill='#3A3A6A',width=int(5*s*u)) for q in(-1,1)];d.ellipse([x-12*s*u,y-6*s*u,x+12*s*u,y+18*s*u],fill='#F6C8A0',outline='#5A3A3A',width=max(2,int(1.4*u)))
        [d.ellipse([x+q*5*s*u-1.6*u,y+3*s*u,x+q*5*s*u+1.6*u,y+3*s*u+3.2*u],fill='#2A2038') for q in(-1,1)];d.arc([x-6*s*u,y+3*s*u,x+6*s*u,y+13*s*u],20,160,fill='#C8424E',width=max(2,int(1.6*u)))
        if hair=='g':[d.ellipse([x+q*12*s*u-4*u,y+0*s*u,x+q*12*s*u+4*u,y+9*s*u],fill='#C8C8D8') for q in(-1,1)];d.rectangle([x-12*s*u,y-9*s*u,x+12*s*u,y-3*s*u],fill='#6A7AB0');d.line([(x-15*s*u,y-3*s*u),(x+15*s*u,y-3*s*u)],fill='#6A7AB0',width=int(3*u))
        else:[d.ellipse([x+q*15*s*u-5*u,y-3*s*u,x+q*15*s*u+5*u,y+10*s*u],fill='#7A3E2C') for q in(-1,1)];d.pieslice([x-13*s*u,y-8*s*u,x+13*s*u,y+16*s*u],180,360,fill='#7A3E2C')
    man(34*u,34*u,1.12,'#4E9A6A','g');man(68*u,66*u,.72,'#FFC83A','p');d.line([(41*u,62*u),(62*u,84*u)],fill='#F6C8A0',width=int(4*u));d.polygon([(50*u,20*u),(46*u,14*u),(50*u,11*u),(52*u,14*u),(55*u,11*u),(58*u,15*u)],fill='#E2574C')
def corridor(broken=1):
    a,b=mt('E9DDF0','A694C4'),mt('CFC0E2','8E7EB4');plane(0,a);[obj('tl',[(i*.8,j*.8-3,.002),(i*.8+.8,j*.8-3,.002),(i*.8+.8,j*.8-2.2,.002),(i*.8,j*.8-2.2,.002)],[(0,1,2,3)],b) for i in range(-10,10) for j in range(8) if (i+j)%2]
    wall(2.4,flat('wu','F2C98A'));box('dd',(-9,2.3,0),(9,2.4,.14),mt('5A4A6E'),.01)
    for i in range(6):
        for x0 in(-5.6,1.95):x=x0+i*.60;box('lk',(x,1.95,.10),(x+.57,2.4,1.86),mt(('3E8FA6','2F7A96')[i%2]),.014);[box('lv',(x+.14,1.93,1.52+.06*j),(x+.43,1.95,1.545+.06*j),mt('1E4E6A')) for j in range(3)];box('lh',(x+.44,1.91,.92),(x+.49,1.95,1.10),mt('D8DCEC','8890B4'),.005)
    fr=mt('FFFBF0','B4A6C4');box('wf',(-1.75,2.28,.95),(1.55,2.4,2.55),fr,.018);slab(-1.64,1.44,1.06,2.44,2.27,flat('sky','9ADCF6'));quad([(-1.64,2.265,1.06),(1.44,2.265,1.06),(1.44,2.265,1.35),(.6,2.265,1.55),(-.4,2.265,1.32),(-1.64,2.265,1.52)],flat('hed','7CC07A'))
    st=flat('gw','DDF5FF');hole_=[(.30+.52*(1+.35*(i%2)*.9)*math.cos(t)*(.75+.5*((i*7)%5)/5),1.82+.40*(1+.35*(i%2))*math.sin(t)*(.75+.5*((i*3)%5)/5)) for i,t in enumerate([math.tau*i/15 for i in range(15)])];broken and quad([(x,2.262,z) for x,z in hole_],flat('hol','4FA8DA'));broken and quad([(x*.86+.042,2.260,(z-1.82)*.86+1.82) for x,z in hole_],flat('ho2','68BCE8'))
    for i,t in enumerate([math.tau*i/11+.2 for i in range(11*broken)]):p=(.30+.5*math.cos(t),1.82+.42*math.sin(t));q=(.30+(1.0+.35*(i%3))*math.cos(t+.12),1.82+(.56+.1*(i%2))*math.sin(t+.12));q=(max(-1.6,min(1.4,q[0])),max(1.08,min(2.42,q[1])));n=.010;quad([(p[0]-n,2.258,p[1]),(p[0]+n,2.258,p[1]+n),(q[0],2.258,q[1])],st)
    box('wm',(-.66,2.22,1.06),(-.60,2.27,2.44),fr)
    r=random.Random(7)
    for i in range(26*broken):x,y=.3+r.gauss(0,.55),1.2+r.uniform(-.7,.7);s_=r.uniform(.03,.10);t=r.uniform(0,6);obj('gs',[(x+s_*math.cos(t+q)*k,y+s_*math.sin(t+q)*k,.006) for q,k in((0,1),(2.2,.8),(4.0,1.1))],[(0,1,2)],flat('gsh','E4F8FF' if i%2 else 'B8E4F6'))
    pic('nt',-3.0+5.05,2.0+.05,1,1.01,2.2,lambda d,w,h_:0) if 0 else None
    box('nb',(-3.0-.0,2.3,2.0),(-2.05,2.38,2.5),mt('8A5A40'),.012);[slab(-2.92+.29*i,-2.70+.29*i,2.1,2.38,2.29,flat('np%d'%i,c)) for i,c in enumerate(('FFF3C0','F8C8D8','C8F0E0'))]
    M.update(foc=.40,specks=0,dust=.2,shaft=1,shaftc='FFF0C8',hz=('E0C8B0','D8B8C0'),fog='F0DCC0');return 3.4
def hospital():
    plane(0,mt('CFE0EA','8C9CC4'));wall(2.4,flat('wu','DDEBF0'));slab(-9,9,0,1.0,2.39,flat('w2','A9CEDA'));box('rl',(-9,2.36,1.0),(9,2.4,1.06),mt('F7F7FF','A8A8CC'),.01);fr=mt('FFFFFF','A8A8CC')
    box('wf',(.4,2.3,1.25),(2.3,2.4,2.6),fr,.018);slab(.5,2.2,1.35,2.5,2.29,flat('sk','F6C9A8'));slab(.5,2.2,1.35,1.75,2.288,flat('sk2','E8A088'));box('wm',(1.32,2.26,1.35),(1.38,2.29,2.5),fr)
    wh=mt('FFFFFF','B4BEDC');mtl=mt('C4CCDE','7A82A6');box('bd',(-1.35,.35,.42),(.75,1.45,.52),mtl,.014);box('mt',(-1.33,.37,.52),(.73,1.43,.70),wh,.02);box('sh',(-.55,.33,.56),(.75,1.47,.725),mt('A8D4E0','6A8CB4'),.018);v,f=sph(1,28,16,(-1.02,.9,.78),(.24,.40,.09));obj('pil',v,f,wh,.014)
    for x in(-1.40,.78):bar((x,.42,.15),(x,.42,1.05 if x<0 else .85),.022,mtl,.008);bar((x,1.38,.15),(x,1.38,1.05 if x<0 else .85),.022,mtl,.008);bar((x,.42,1.05 if x<0 else .85),(x,1.38,1.05 if x<0 else .85),.022,mtl,.008);[cyl(x,y,.06,0,.12,mt('3A3A4E'),.006) for y in(.42,1.38)]
    box('nt',(-2.05,.75,0),(-1.55,1.35,.72),mt('E0A468','8E5A58'),.014)
    # the envelope, unopened, on the bedside table; a flat cap on the chair
    box('en',(-1.98,.80,.722),(-1.62,1.10,.735),mt('FFF3D8','C0A89C'),.006);quad([(-1.98,.80,.7365),(-1.62,.80,.7365),(-1.80,.97,.7365)],flat('enf','F4DDB4'));quad([(-1.70,1.02,.737),(-1.65,1.02,.737),(-1.65,1.08,.737),(-1.70,1.08,.737)],flat('stp','E2574C'))
    v,f=sph(1,26,14,(.20,.80,.75),(.15,.15,.07));obj('cap',v,f,mt('6A7AB0','3A4478'),.012);box('cpb',(.10,.62,.735),(.30,.72,.75),mt('6A7AB0','3A4478'),.010)
    M.update(foc=.35,specks=0,dust=.5,shaft=1,shaftc='FFE0C0',hz=('D8DCE8','E0D0D0'),fog='F0DCD0');return 3.6
def theatre(seats=1):
    plane(-1.0,mt('3A1E36','1E1024'));wd=mt('C07A4E','6E3E4E');box('stg',(-6,-.8,-1.0),(6,4,0),wd,.02);[slab(-6+i*.5,-6+i*.5+.02,-.95,-.05,-.81,flat('sl','8E4E46')) for i in range(24)];[quad([(x,-.8,.002),(x+.02,-.8,.002),(x+.02,4,.002),(x,4,.002)],flat('pk','9A5C48')) for x in[-6+.4*i for i in range(30)]]
    wall(3.6,flat('bk','5A1E3E'));cu=mt('C8304A','6A1838');[cyl(-6.2+i*.33,3.3+.07*(i%2),.20,0,5.6,cu,.014,1,14) for i in range(39)];n0=len(C.objects)
    cv=mt('E23B52','7A1C3C')
    for s_ in(-1,1):
        for i in range(8):x=s_*(3.5+i*.36);cyl(x,.2+.08*(i%2),.22,-.0,5.8,cv,.018,1,14)
    for i in range(24):x=-6.4+i*.56;cyl(x,.05,.30,3.55+.22*math.cos((x)*1.4)**2,5.8,cv,.018,1,14)
    [ball(-6.3+i*.56,-.2,3.62+.22*math.cos((-6.3+i*.56)*1.4)**2,.07,mt('F2C14E','A8683E'),.008) for i in range(24)]
    [ns(o) for o in list(C.objects)[n0:]]
    # the sign for a drink that does not exist
    ns(box('sg',(-1.75,2.9,2.25),(1.75,3.05,3.25),mt('F2C14E','A8683E'),.02));pic('gl',-1.65,1.65,2.33,3.17,2.88,words('GLORP','FFF4D8','E23B6E',.74),200);[ball(-1.75+i*.25,2.86,z,.045,flat('bb','FFF6D0'),.004) for i in range(15) for z in(2.27,3.23)]
    for i in range(12):x=-4.4+i*.8;v,f=sph(1,16,10,(x,-.72,.03),(.13,.10,.10));obj('ft',v,f,mt('4A3A5A','2A2038'),.010);ball(x,-.66,.07,.055,flat('ftl','FFF0B8'),0)
    M.update(foc=.35,specks=0,dust=.5,shaft=1,shaftc='FFD8A0',hz=('7A2E48','8A3A50'),fog='C85A5A');return 5
def stagefloor():   # Crane's platform on the shore, sea and city behind him, late sun
    skydome([(0,'FFD28A'),(.49,'FFD28A'),(.515,'FFB26E'),(.56,'F4796A'),(.66,'B4508A'),(.82,'5A3A92'),(1,'2E2A72')],cl=('B4507E','FFB48A'),cz=70)
    ns(obj('sun',*(lambda v,f:(v,f))(*sph(34,48,24,(-70,370,26))),flat('sun','FFF0C0')));sea=mt('E08A7A','7A4A8E');plane(-1.2,sea,-500,500,6,400);r=random.Random(3)
    for i in range(170):y=6.5+(i/170)**2*330;x=r.uniform(-1,1)*(5+y*.9);w=r.uniform(.5,1.6)*(.5+y*.05);h_=.012*(1+y*.10);quad([(x-w,y,-1.17),(x,y+h_*9,-1.17),(x+w,y,-1.17),(x,y-h_*4,-1.17)],flat('wv%d'%(i%3),('FFD0A0','F4A488','A8608E')[i%3]))
    import buildings as BD;Cc=BD.City(OUTC,'sunset',seed=5,line=.10);rr=random.Random(8)
    for i in range(30):x=-250+i*17+rr.uniform(-5,5);w=rr.uniform(9,16);hh=rr.uniform(10,30)*(1.8 if rr.random()<.2 else 1);Cc.tower(x*1.35,390+rr.uniform(0,50),w,w*.9,-2,hh)
    Cc.done('SKL',INK)
    dk_=mt('B07A62','5E3E5E');box('pf',(-9,-3,-.3),(9,5,0),dk_,.02);[quad([(x,-3,.002),(x+.02,-3,.002),(x+.02,5,.002),(x,5,.002)],flat('pk','8A5650')) for x in[-9+.45*i for i in range(40)]]
    rl=mt('F6E6D8','A87E9E')
    for i in range(20):bar((-9+i*.95,4.6,0),(-9+i*.95,4.6,.95),.030,rl,.010)
    for z in(.95,.55):bar((-9,4.6,z),(9.2,4.6,z),.026,rl,.010)
    for s_ in(-1,1):   # lamps
        x=s_*4.6;bar((x,3.4,0),(x,3.4,3.2),.05,mt('3A3258','201A38'),.014);box('lb',(x-.35,3.2,3.1),(x+.35,3.5,3.55),mt('3A3258','201A38'),.014);[ball(x-.2+.2*i,3.15,3.32,.085,flat('lw','FFF6D8'),.004) for i in range(3)]
    M.update(foc=.35,specks=0,dust=.35,shaft=1,shaftc='FFC890',hz=('F0946E','C0608A'),fog='F0A080');return 5
def nstreet(giant=0,day=1):
    n0=len(C.objects);nstreet_();
    if giant:fg([o for o in list(C.objects)[n0:] if o.name.split('.')[0] in('ho','rf','ch','cy','df','dr','q','bl','stp','wl','wm','w2','pv')])
    return 9 if not giant else 40
def nstreet_():   # Nan's street: a row of small houses
    skydome([(0,'FFE9C4'),(.49,'FFE9C4'),(.53,'FFD2A4'),(.60,'F6B0A0'),(.74,'9AB4E0'),(1,'4A7CC8')],cl=('E8A8B0','FFF2E0'),cz=80)
    plane(0,mt('8E8CA6','56547A'),-80,80,-14,3.0);[quad([(x,-2.2,.004),(x+1.4,-2.2,.004),(x+1.4,-2.0,.004),(x,-2.0,.004)],flat('rl','F4F0E4')) for x in range(-40,40,3)];box('pv',(-80,3.0,0),(80,60,.10),mt('D8C8C0','9484A4'),.02);[quad([(x,3.0,.104),(x+.025,3.0,.104),(x+.025,5.0,.104),(x,5.0,.104)],flat('pj','B4A4AC')) for x in[-30+i*1.1 for i in range(56)]]
    r=random.Random(11);W_=4.2;cs=('D86A58','E8B46A','7AB0A8','C88AA0','8AA0CC','E0906A');doors=('3E7A8A','D8423E','F2C14E','4E9A6A','5A4A8E','2E5A7A')
    for i in range(-6,7):
        x=i*W_;c=cs[i%6];w=mt(c);y=6.0;wt=mt('FFF8EC','B4A6C4');box('ho',(x-W_/2+.02,y,.1),(x+W_/2-.02,y+6,4.6),w,.03);v=[(x-W_/2-.05,y-.25,4.6),(x+W_/2+.05,y-.25,4.6),(x+W_/2+.05,y+3,6.7),(x-W_/2-.05,y+3,6.7),(x-W_/2-.05,y+6.2,4.6),(x+W_/2+.05,y+6.2,4.6)];obj('rf',v,[(0,1,2,3),(3,2,5,4),(0,3,4),(1,5,2)],mt('6A5A7E','40365C'),.03,False)
        [quad([(x-W_/2-.05,y-.25+3.25*t,4.62+2.1*t),(x+W_/2+.05,y-.25+3.25*t,4.62+2.1*t),(x+W_/2+.05,y-.25+3.25*t+.04,4.62+2.1*t+.03),(x-W_/2-.05,y-.25+3.25*t+.04,4.62+2.1*t+.03)],flat('rfl','56486E')) for t in(.2,.4,.6,.8)]
        box('ch',(x+W_/2-.55,y+2.6,6.0),(x+W_/2-.05,y+3.3,7.6),mt('B8604E'),.02);[cyl(x+W_/2-.42+.24*q,y+2.95,.08,7.6,7.95,mt('E08A5E'),.01) for q in(0,1)]
        box('df',(x+.62,y-.08,.1),(x+1.62,y,2.30),wt,.014);box('dr',(x+.70,y-.11,.12),(x+1.54,y-.08,2.0),mt(doors[i%6]),.012);slab(x+.78,x+1.46,1.45,1.86,y-.115,flat('dg','FFE2A0'));slab(x+.70,x+1.54,2.04,2.24,y-.09,flat('dg2','BFE8FA'));ball(x+.80,y-.15,1.0,.035,mt('F2C14E','A8683E'),.005);box('stp',(x+.52,y-.55,.1),(x+1.72,y-.0,.20),mt('E8DCD4','A094B4'),.014)
        box('wl',(x-1.72,y-.10,.95),(x+.12,y,2.25),wt,.016);slab(x-1.62,x+.02,1.05,2.15,y-.105,flat('wg','8EC4E4'));quad([(x-1.3,y-.107,1.05),(x-1.0,y-.107,1.05),(x-.3,y-.107,2.15),(x-.6,y-.107,2.15)],flat('wg2','C4E8F8'));box('wm',(x-.83,y-.13,1.05),(x-.77,y-.105,2.15),wt)
        for a in(-1.45,.45):box('w2',(x+a,y-.08,2.95),(x+a+1.05,y,4.10),wt,.016);slab(x+a+.08,x+a+.97,3.03,4.02,y-.085,flat('wg','8EC4E4'));box('wm',(x+a+.50,y-.11,3.03),(x+a+.55,y-.085,4.02),wt)
        for q in range(5):ball(x-1.5+q*.36,y-.35,.32,.24,mt('6CB452','3A7658'),.014,(1,.7,.8))
    for x,c in((-9,'5A8AC8'),(9.5,'F2C14E')):car(c,x=x,y=1.6,yaw=0)
    M.update(foc=.25,specks=0,dust=.1,shaft=1,shaftc='FFF0D0',haze=.08,hz=('F4DCC8','E0C4C8'),fog='F6E0D0');return 9
def piproomr():   # the other side of her room
    plane(0,mt('E8B890','9E6E7E'));wall(2.2,flat('wu','F3B7C4'));[quad([(x+.05*math.cos(t)*(1.4 if q%2 else .7),2.19,z+.05*math.sin(t)*(1.4 if q%2 else .7)) for q,t in enumerate([math.tau*q/8 for q in range(8)])],flat('sr','FAD0D8')) for i in range(-9,10) for j in range(7) for x,z in((i*.6+(j%2)*.3,.5+j*.5),)]
    wd=mt('F7F1E8','B4A0BC');box('sh',(-2.2,1.8,0),(-.9,2.2,1.9),wd,.016);r=random.Random(4)
    for j in range(3):
        box('sk',(-2.12,1.76,.12+j*.6),(-.98,1.80,.16+j*.6),wd,.01);x=-2.08
        while x<-1.15:w=r.uniform(.05,.10);h_=r.uniform(.26,.40);box('bk',(x,1.80,.17+j*.6),(x+w,1.95,.17+j*.6+h_),mt(r.choice(('E2574C','F2C14E','4E9A6A','4A7AB0','A88AD0','F08AAE'))),.006);x+=w+.012
    def sun(d,w,h_):granpic(d,w,h_)
    pic('g',.85,1.35,1.15,1.80,2.17,sun,300);pic('h',1.6,2.2,1.25,1.75,2.17,lambda d,w,h_:(d.rectangle([0,0,w,h_],fill='#FFFDF4'),[d.ellipse([w*.2+i*w*.2,h_*.3+(i%2)*h_*.2,w*.35+i*w*.2,h_*.3+(i%2)*h_*.2+w*.15],fill=c) for i,c in enumerate(('#E2574C','#F2C14E','#4E9A6A'))]),200)
    M.update(foc=.40,specks=0,dust=.35,shaft=1,shaftc='FFF0D0',hz=('F0B8B8','E8B0C0'),fog='F8D8D0');return 3.2
def inland():   # the shore seen from the water: promenade, flags, city behind
    skydome([(0,'FFD28A'),(.49,'FFD28A'),(.515,'FFB26E'),(.56,'F4796A'),(.66,'B4508A'),(.82,'5A3A92'),(1,'2E2A72')],cl=('B4507E','FFB48A'),cz=90);plane(0,mt('C89478','6E4A68'),-200,200,-20,300);import buildings as BD;Cc=BD.City(OUTC,'sunset',seed=15,line=.05);r=random.Random(18)
    for i in range(14):Cc.tower(-52+i*8.2,26+r.uniform(-1,5),8.0,8,0,r.uniform(9,26))
    Cc.done('INL',INK);rl=mt('F6E6D8','A87E9E');P_=[V((-14+i*1.2,9,5.2-.7*math.sin(math.pi*((i%8)/8)))) for i in range(25)]
    for i in range(24):bar(P_[i],P_[i+1],.012,mt('3A3258'));c=('E23B6E','F2C14E','4AB6C8','F6F0E4')[i%4];quad([tuple(P_[i]+V((.10,-.01,0))),tuple(P_[i]+V((1.02,-.01,0))),tuple(P_[i]+V((.56,-.01,-.75)))],flat('bu%d'%(i%4),c))
    for x in(-13.8,-4.4,5.2,14.6):bar((x,9,0),(x,9,5.4),.07,rl,.02)
    M.update(foc=.35,specks=0,dust=.3,shaft=1,shaftc='FFC890',hz=('E88A6E','C0608A'),fog='F0A080');return 7
def skysun():   # only sky, late light
    skydome([(0,'FFC886'),(.40,'FFC886'),(.47,'FF9E6E'),(.54,'E8667A'),(.66,'9A4A96'),(.82,'503A92'),(1,'2A2870')]);M.update(foc=0,specks=0,dust=0,shaft=0,haze=0,hz=('F0946E','C0608A'));return 6
def skyday():
    skydome([(0,'FFE9C4'),(.44,'FFE4BE'),(.50,'F8C8B4'),(.60,'B8BCE4'),(.74,'7AA2DC'),(1,'4A7CC8')],cl=('E8A8B0','FFF2E0'),cz=40);M.update(foc=0,specks=0,dust=0,shaft=0,haze=0,hz=('F4DCC8','E0C4C8'));return 6
def sea():   # under water, sand and weed
    g=grad('dsk',[(0,'123E72'),(.42,'1E5C96'),(.52,'2E80B4'),(.66,'56B4D4'),(1,'A8ECF0')],10,0,0);m_=g.data.materials[0];bpy.data.objects.remove(g);v,f=sph(300,48,30);ns(obj('sky',v,f,m_));cam.data.clip_end=2500;plane(0,mt('C8B48E','5E7A92'),-200,200,-40,200);r=random.Random(6)
    for i in range(40):x,y=r.uniform(-40,40),r.uniform(6,60);s_=r.uniform(.5,2.4);ball(x,y,s_*.2,s_,mt('6A7A9A','34466E'),.05,(1.2,1,.7))
    for i in range(46):
        x,y=r.uniform(-34,34),r.uniform(8,40);h_=r.uniform(2,7);p=V((x,y,0));c=mt('3E9A7A','1E5A6A')
        for j in range(6):q=p+V((.35*math.sin(j*1.3+i),0,h_/6));bar(p,q,.16*(1-j/8),c,.03,7);p=q
    for i in range(4):x=-26+i*15;quad([(x,30,0),(x+5,30,0),(x+13,30,40),(x+10,30,40)],flat('ry','4A9EC4'))
    M.update(foc=.2,specks=0,dust=.8,shaft=1,shaftc='CFF6FF',hz=('2E80A8','1E5A8A'),fog='3E90B4');return 20
def seatop():   # calm water from above
    plane(0,mt('3E9CC0','2A6A9C'),-60,60,-60,60);r=random.Random(9)
    for i in range(130):x,y=r.uniform(-9,9),r.uniform(-6,6);w=r.uniform(.15,.7);quad([(x-w,y,.01),(x-w*.4,y+.05,.01),(x+w*.3,y+.02,.01),(x+w,y+.06,.01),(x+w*.3,y-.03,.01),(x-w*.4,y-.01,.01)],flat('wv%d'%(i%3),('7FD0E4','58B4D4','C8F0F4')[i%3]))
    M.update(foc=0,specks=0,dust=0,shaft=1,shaftc='FFF0D0',hz=('58B4D4','58B4D4'),fog='A0DCE8');return 6
def aud():   # rows of red seats in the dark
    plane(0,mt('3A1E36','1E1024'));wall(7,flat('wu','2A1638'));[slab(-9+i*1.6,-9+i*1.6+.8,0,8,6.98,flat('st','341C44')) for i in range(13)];c=mt('B02E46','5A1A3C')
    for j,(y,z) in enumerate(((.55,0),(1.75,.35),(2.95,.70),(4.15,1.05))):
        box('stp',(-9,y-.9,z-.35),(9,y+.4,z),mt('4A2844','28142E'),.01)
        for i in range(-9,10):x=i*.92+(j%2)*.46;v,f=sph(1,22,12,(x,y+.12,z+.85),(.38,.09,.46));obj('st',v,f,c,.014)
    M.update(foc=.35,specks=0,dust=.5,shaft=1,shaftc='FFD8A0',hz=('6A2A48','6A2A48'),fog='8A3A50');return 5
def piproom():
    plane(0,mt('E8B890','9E6E7E'));wall(2.2,flat('wu','F3B7C4'));r=random.Random(2)
    for i in range(-9,10):
        for j in range(7):x=i*.6+(j%2)*.3;z=.5+j*.5;quad([(x+.05*math.cos(t)*(1.4 if q%2 else .7),2.19,z+.05*math.sin(t)*(1.4 if q%2 else .7)) for q,t in enumerate([math.tau*q/8 for q in range(8)])],flat('sr','FAD0D8'))
    fr=mt('FFFFFF','B8A4CC');X0,X1,Z0,Z1=-1.15,1.15,.95,2.45;box('wf',(X0-.12,2.08,Z0-.12),(X1+.12,2.2,Z1+.12),fr,.018);slab(X0,X1,Z0,Z1,2.07,flat('skh','A8D8F0'));HOLES['win']=[(X0,2.07,Z0),(X1,2.07,Z0),(X1,2.07,Z1),(X0,2.07,Z1)];box('sl',(X0-.22,1.92,Z0-.16),(X1+.22,2.2,Z0-.08),fr,.014)
    fg(box('wm',(-.03,2.02,Z0),(.03,2.07,Z1),fr));fg(box('wm',(X0,2.02,1.68),(X1,2.07,1.73),fr));bar((-1.6,1.98,2.72),(1.6,1.98,2.72),.025,mt('F2C14E','A8683E'),.007)
    cu=mt('4AB6C8','23608E')
    for s_ in(-1,1):
        for i in range(4):fg(cyl(s_*(1.18+.10*i),1.96,.065,.65,2.72,cu,.010,1,12))
    wd=mt('F7F1E8','B4A0BC');box('bd',(-3.1,.7,0),(-1.5,2.1,.40),wd,.016);box('bl',(-3.1,.66,.40),(-1.7,2.12,.56),mt('F2C14E','B07050'),.018);v,f=sph(1,22,12,(-1.75,1.4,.60),(.16,.36,.10));obj('pl',v,f,mt('FFFFFF','B8A4CC'),.012)
    box('ds',(1.65,1.5,.60),(3.0,2.1,.66),wd,.012);[box('dl',(x,1.55,0),(x+.06,1.61,.6),wd,.008) for x in(1.7,2.9)];[cyl(2.0+.07*i,1.8,.05,.66,.82,mt(c),.006) for i,c in enumerate(('E2574C',))];[bar((2.0,1.8,.80),(1.96+.03*i,1.8,.98),.010,mt(c),.003) for i,c in enumerate(('F2C14E','4E9A6A','4A7AB0'))]
    q=quad([(1.0*math.cos(t),.3+.55*math.sin(t),.004) for t in[math.tau*i/40 for i in range(40)]],mt('A88AD0','6A528E'));ball(1.45,1.7,.18,.18,mt('B8804E'),.012);ball(1.45,1.62,.42,.13,mt('B8804E'),.010);[ball(1.45+s_*.10,1.66,.53,.045,mt('B8804E'),.007) for s_ in(-1,1)];[ball(1.45+s_*.045,1.50,.45,.014,flat('ey','2A1A28'),0) for s_ in(-1,1)]
    M.update(foc=.40,specks=0,dust=.35,shaft=1,shaftc='FFF0D0',hz=('F0B8B8','E8B0C0'),fog='F8D8D0');return 3.2
def chartwall(big=0):   # plain wall with a giant ruler: heights are compared here
    plane(0,mt('6A78B8','38407C'));wall(2.0,flat('wu','7FA0DC'));[slab(-9+i*1.0,-9+i*1.0+.5,0,9,1.99,flat('st','88A8E2')) for i in range(18)];box('sk',(-9,1.94,0),(9,2.0,.14),mt('F7F4FC','9A98C8'),.01)
    HF=1.42/58.   # one inch in set units (he is 58 inches tall at scale .80)
    globals()['INCH']=HF;box('rul',(1.05,1.90,0),(1.45,1.96,10.6*12*HF),mt('F6D27A','B0805E'),.012)
    for i in range(0,128):
        z=i*HF;L=.30 if i%12==0 else .18 if i%6==0 else .10;slab(1.07,1.07+L,z,z+.006 if i%12 else z+.010,1.895,flat('tk','4A3050'))
        if i%12==0 and i:pic('n%d'%i,1.45,1.70,z-.07,z+.07,1.90,words(str(i//12),'FFFFFF','7FA0DC',.95),260)
    M.update(foc=.6,specks=0,dust=.1,shaft=1,shaftc='FFF4D0',hz=('8AA8E0','8AA8E0'),fog='A8C0EC');return 4
def town(time='sunset',seed=6,cars=1,w=13,far=1):   # a city street, for someone eighty-four feet tall
    pal=dict(sunset=[(0,'FFD08A'),(.49,'FFD08A'),(.53,'FFA66E'),(.60,'EE6E70'),(.74,'8A4494'),(1,'33286E')],night=[(0,'3A5AA8'),(.49,'3A5AA8'),(.55,'26408E'),(.68,'152866'),(1,'0A1238')],day=[(0,'E4F4FA'),(.49,'E4F4FA'),(.54,'B0E0F4'),(.64,'6CB8E8'),(1,'2C70BE')])[time]
    skydome(pal,cl=dict(sunset=('A84878','FFB48A'),night=('1C3070','4A70C0'),day=('B4CCEC','FFFFFF'))[time],cz=90)
    if time=='night':ns(obj('mo',*(lambda v,f:(v,f))(*sph(24,48,24,(70,370,170))),flat('mo','FFF8DC')))
    plane(0,mt('5A5878' if time!='night' else '2E3660','343254' if time!='night' else '181E40'),-300,300,-80,400);ln_=flat('lnm','F4E8C8' if time!='night' else '8A94C0')
    for i in range(40):y=-40+i*7;quad([(-.18,y,.01),(.18,y,.01),(.18,y+3.4,.01),(-.18,y+3.4,.01)],ln_)
    for s_ in(-1,1):box('pv',(s_*w if s_>0 else -w-4,-60,0),(w+4 if s_>0 else -w,300,.25),mt('A8A0B8','6A628A') if time!='night' else mt('4A5486','28305A'),.04)
    import buildings as BD;Cc=BD.City(OUTC,time,seed=seed,line=.07);r=random.Random(seed)
    for s_ in(-1,1):
        y=-14.
        while y<150:
            d=r.uniform(9,15);wd=r.uniform(10,15);hh=r.uniform(10,20) if y<60 else r.uniform(16,46);x=s_*(w+3.5+wd/2);Cc.tower(x,y+d/2,wd,d*.96,0,hh);y+=d+.5
    if far:
        for i in range(16):Cc.tower(-90+i*12+r.uniform(-3,3),190+r.uniform(0,40),11,10,0,r.uniform(24,70))
    Cc.done('TWN',INK)
    if cars:
        for i,(x,y,c) in enumerate(((-9.6,-3,'E2574C'),(9.6,4,'5AA0D8'),(-9.6,12,'F2C14E'),(9.6,17,'F4F0FA'),(-9.6,28,'6AB48A'),(9.6,34,'C878A8'))):car(c,x=x,y=y,yaw=90 if x>0 else -90,k=1.15)
    M.update(foc=.2,specks=0,dust=.15,shaft=1 if time!='night' else 0,shaftc='FFD0A0',haze=.16,hz=dict(sunset=('F0906E','D0688A'),night=('30509E','243E88'),day=('C8E4F4','C8E4F4'))[time],fog=dict(sunset='F0A080',night='3A5AA0',day='D8ECF6')[time]);return 60
def carpark():
    skydome([(0,'3A5AA8'),(.49,'3A5AA8'),(.55,'26408E'),(.68,'152866'),(1,'0A1238')],cl=('1C3070','4A70C0'),cz=70);ns(obj('mo',*(lambda v,f:(v,f))(*sph(30,48,24,(-120,380,150))),flat('mo','FFF8DC')))
    plane(0,mt('343E70','1C2348'),-300,300,-80,400);ln_=flat('lnm','C4CCEC')
    for j in range(5):
        for i in range(-14,15):y=-6+j*13;quad([(i*3.0-.07,y,.01),(i*3.0+.07,y,.01),(i*3.0+.07,y+5.2,.01),(i*3.0-.07,y+5.2,.01)],ln_)
    import buildings as BD;Cc=BD.City(OUTC,'night',seed=9,line=.07);r=random.Random(4)
    for i in range(18):Cc.tower(-120+i*14+r.uniform(-3,3),90+r.uniform(0,30),r.uniform(10,14),11,0,r.uniform(12,38))
    Cc.done('CPK',INK);r=random.Random(5)
    for j in range(5):
        for i in range(-13,14):
            if abs(i*3+1.5)<14 and 4<-6+j*13+2<34:continue
            if r.random()<.55:car(r.choice(('E2574C','5AA0D8','F2C14E','F4F0FA','6AB48A','8A7AC8')),x=i*3.0+1.5,y=-6+j*13+2.6,yaw=90,k=1.1,ln=.03)
    for x in(-19,19):
        for y in(2,30):bar((x,y,0),(x,y,9),.16,mt('8A94C0','4A5488'),.04);box('lh',(x-1.2,y-.3,9),(x+1.2,y+.3,9.3),mt('8A94C0','4A5488'),.04);ball(x-.8,y,8.95,.35,flat('lw','FFF0B8'),0);ball(x+.8,y,8.95,.35,flat('lw','FFF0B8'),0);quad([(x+5*math.cos(t),y+3.6*math.sin(t),.02) for t in[math.tau*i/40 for i in range(40)]],mt('5A6AA4','2E3A70'))
    M.update(foc=.2,specks=0,dust=.3,shaft=0,haze=.12,hz=('30509E','243E88'),fog='3A5AA0');return 50
def livingroom():   # evidence: a ruined sofa, and a very empty dog bed
    plane(0,mt('B0765A','6A4458'));wall(2.4,flat('wu','6FA8A0'));[slab(-9+i*.7,-9+i*.7+.35,0,6,2.39,flat('st','78B0A8')) for i in range(28)];box('sk',(-9,2.3,0),(9,2.4,.16),mt('F7F1E4','B4A6C0'),.01);q=quad([(1.9*math.cos(t),.4+.9*math.sin(t),.004) for t in[math.tau*i/44 for i in range(44)]],mt('E8C48A','A8807A'))
    s=mt('D8604E','8A3048');box('so',(-1.9,1.2,.12),(1.1,2.2,.50),s,.02);box('sb',(-1.9,1.85,.40),(1.1,2.25,1.15),s,.02);[box('sa',(x,1.15,.12),(x+.32,2.25,.76),mt('E27262','96384E'),.02) for x in(-2.1,.98)];w=mt('FFF8EC','C4B4C8');r=random.Random(3)
    for i in range(34):x,z=-.35+r.gauss(0,.36),.62+r.gauss(0,.16);ball(x,1.80-r.uniform(0,.35),max(.45,z),r.uniform(.05,.11),w,.008)
    for i in range(22):x,y=-.3+r.gauss(0,.7),.7+r.uniform(-.4,.3);ball(x,y,.04,r.uniform(.03,.07),w,.006)
    b=mt('5A7AB0','344A80');n=40;[ball(1.95+.46*math.cos(t),.85+.30*math.sin(t),.10,.12,b,.010) for t in[math.tau*i/18 for i in range(18)]];quad([(1.95+.42*math.cos(t),.85+.27*math.sin(t),.07) for t in[math.tau*i/30 for i in range(30)]],mt('F2E4C8','B09AA8'))
    box('fr',(-1.4,2.33,1.5),(-.3,2.4,2.25),mt('F2C14E','A8683E'),.014);slab(-1.33,-.37,1.57,2.18,2.32,flat('pc','F6D8B0'));quad([(-1.33,2.318,1.57),(-.37,2.318,1.57),(-.6,2.318,1.9),(-.9,2.318,1.72),(-1.15,2.318,1.98)],flat('pc2','7AA88A'));cyl(1.9,2.0,.03,0,1.5,mt('6A4A3E'),.008);cyl(1.9,2.0,.26,1.45,1.85,mt('FFE2A0','D8A070'),.014,.65)
    M.update(foc=.4,specks=0,dust=.25,shaft=1,shaftc='FFE8B0',hz=('8AB4A8','A0B8A8'),fog='D8D8B8');return 3.4
def bedroomx():room();return 3.2
def office():   # Crane's desk: model of the harbour
    plane(0,mt('5A3A78','30204E'));wall(2.4,flat('wu','3E2A66'));[slab(-9+i*.8,-9+i*.8+.05,0,6,2.39,flat('st','F2C14E')) for i in range(24)];box('dk',(-2.0,.2,0),(2.0,1.2,.72),mt('8A4A3E','4E2838'),.02);box('dkt',(-2.1,.1,.72),(2.1,1.3,.80),mt('C07A4E','6E3E4E'),.016)
    pic('ps',-2.9,-1.2,1.2,2.6,2.35,words('BIG','F2C14E','E23B6E',.5),160);pic('p2',1.3,2.9,1.2,2.6,2.35,words('BIGGER','E23B6E','F2C14E',.26),160)
    def mp(d,w,h_):d.rectangle([0,0,w,h_],fill='#F4E4C0');d.polygon([(0,h_*.55),(w*.25,h_*.5),(w*.45,h_*.62),(w*.7,h_*.52),(w,h_*.6),(w,h_),(0,h_)],fill='#5AA8D0');[d.rectangle([w*(.06+.09*i),h_*(.18+.06*(i%3)),w*(.12+.09*i),h_*.45],fill=('#D86A58','#8E7AB0','#E8B46A')[i%3]) for i in range(10)];d.line([(w*.42,h_*.70),(w*.58,h_*.92)],fill='#E23B6E',width=w//40);d.line([(w*.58,h_*.70),(w*.42,h_*.92)],fill='#E23B6E',width=w//40)
    box('mpf',(-.95,2.3,1.15),(1.05,2.38,2.65),mt('F2C14E','A8683E'),.014);pic('mp',-.88,.98,1.22,2.58,2.29,mp,260)
    M.update(foc=.4,specks=0,dust=.3,shaft=1,shaftc='FFD8A0',hz=('6A4A90','6A4A90'),fog='9A6AA0');return 3.4
def skyline():   # the city as a cut-out, seen from the water
    import buildings as BD;Cc=BD.City(OUTC,'sunset',seed=5,line=.16);r=random.Random(21)
    for row,(y,lo,hi) in enumerate(((60,18,52),(20,8,26),(0,5,14))):
        for i in range(38):
            x=-230+i*12.4+r.uniform(-3,3);hh=r.uniform(lo,hi)*(1.5 if r.random()<.16 else 1)
            if row==0 and 14<i<24:hh*=.62
            Cc.tower(x,y+r.uniform(-4,4),r.uniform(8,12),10,0,hh)
    Cc.done('SKL',INK);fg(C.objects['SKL']);M.update(foc=0,specks=0,dust=0,shaft=0,haze=0);return 400
def aerial():   # looking straight down on the shore
    plane(0,mt('6A648C','4A4470'),-400,400,-20,500);plane(-.5,mt('3A78A8','2A4A86'),-600,600,-500,-12);bch=mt('F2D8A8','B8909A');box('bc',(-400,-34,-.4),(400,-10,.1),bch,.1)
    import buildings as BD;Cc=BD.City(OUTC,'sunset',seed=12,line=.10);r=random.Random(4)
    for i in range(-11,12):
        for j in range(0,12):
            if abs(i)<1 and j<2:continue
            cx,cy=i*26,8+j*24
            if r.random()<.10:box('pk',(cx-9,cy-8,0),(cx+9,cy+8,.2),mt('6AB05A','3E7A5A'),.08);[ball(cx+r.uniform(-8,8),cy+r.uniform(-7,7),1.4,r.uniform(1.4,2.4),mt('5AA04E','356E52'),.08) for _ in range(9)];continue
            box('kb',(cx-10.6,cy-9.6,0),(cx+10.6,cy+9.6,.2),mt('9A92B4','6E668E'),.08);[Cc.tower(cx+a,cy+b,8.6,8,0,r.uniform(5,30)*(1.6 if r.random()<.1 else 1)) for a in(-5.2,5.2) for b in(-4.8,4.8)]
    Cc.done('AER',INK);ln_=flat('lnm','F4E8C8');[quad([(i*26+13-.25,2+q*9,.05),(i*26+13+.25,2+q*9,.05),(i*26+13+.25,6+q*9,.05),(i*26+13-.25,6+q*9,.05)],ln_) for i in range(-11,11) for q in range(30)]
    for i in range(150):x=r.uniform(-200,200);y=-40-r.random()**1.5*170;w_=r.uniform(3,9);quad([(x-w_,y,-.4),(x,y+.8,-.4),(x+w_,y,-.4),(x,y-.5,-.4)],flat('wv%d'%(i%2),('6AB0D0','A8DCE8')[i%2]))
    M.update(foc=0,specks=0,dust=0,shaft=0,haze=.06,hz=('E0A0A0','D08AA0'),fog='E0A890');return 260
SETS=dict(skyline=skyline,aerial=aerial,kitchen=kitchen,kitchenb=lambda:kitchen(1),kitchenp=lambda:kitchen(0,0,1),corridor=corridor,corridorw=lambda:corridor(0),hospital=hospital,theatre=theatre,shore=stagefloor,nstreet=nstreet,nstreetg=lambda:nstreet(1),piproomr=piproomr,inland=inland,skysun=skysun,skyday=skyday,sea=sea,seatop=seatop,aud=aud,piproom=piproom,chart=chartwall,town=town,townn=lambda:town('night'),townd=lambda:town('day',8),carpark=carpark,living=livingroom,bedroom=bedroomx,office=office)
