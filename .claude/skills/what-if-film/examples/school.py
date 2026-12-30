R2=random.Random(12)
if SHOT[:7]=='sc_cast':
    G_='_g' if SHOT=='sc_castg' else ''
    plane(0,mat('fl','6A66A8','3A3874',None));wall(16,flat('bw','3B4A8C'));[ns(box('pn',(-18+i*4.2,15.6,0),(-15.2+i*4.2,15.8,9.5),flat('pp%d'%(i%2),'4658A0' if i%2 else '5064AE'))) for i in range(9)]
    WH=['BEA','MILO','AYO','LEI','DEV','NOOR','TANK','INES','THEO','POTT'];pzs=dict(BEA='hip',MILO='calm',AYO='hip2',LEI='calm',DEV='wave',NOOR='pray',TANK='heavy',INES='hip',THEO='strap',POTT='calm');mds=dict(MILO=dict(mood=1.1,by=.5),AYO=dict(mood=1.3,vis='E'),DEV=dict(mood=1.4,vis='E',by=.4),NOOR=dict(mood=1),INES=dict(mood=.8),POTT=dict(mood=1.2),THEO=dict(mood=.8))
    x=-4.05
    for w in WH:side(w+(G_ if w not in('BEA','POTT') else ''),(x,0,0),18-4*(WH.index(w)),lw=.95,face=mds.get(w,{}),pz=pzs[w]);x+=.98 if w in('TANK','INES','THEO','BEA') else .86
    camat((-.02,-13,1.35),(-.02,0,1.06),9.1);M.update(foc=.5,specks=0,shaft=0,hz=('4A5AA0','5A5AA0'));near=13
if SHOT[:4]=='sc_h':
    wall(9,flat('bw','3F6F9E'));WH=[['MILO','AYO','LEI','DEV','NOOR'],['TANK','INES','THEO','BEA','POTT']][int(SHOT[-1])];MD=dict(MILO=dict(mood=1.1,by=.5),AYO=dict(mood=1.3,vis='E'),DEV=dict(mood=1.4,vis='E',by=.4),NOOR=dict(mood=1),INES=dict(mood=.8),POTT=dict(mood=1.2),THEO=dict(mood=.8))
    for i,w in enumerate(WH):
        e=side(w,((i-2)*.62,0,0),-22 if i>2 else 22,lw=.6,face=MD.get(w,{}),pz='calm');c=e.W@(e.B['head'].translation);dz=2-c.z;bpy.context.view_layer.update()
        for p in e.parts:p[0].matrix_world=Matrix.Translation(V((0,0,dz)))@p[0].matrix_world
    camat((0,-6,2.13),(0,0,2.08),3.1);M.update(foc=.5,specks=0,shaft=0,dust=0,hz=('4A80AA','4A70A0'));near=6
from PIL import ImageDraw as ID_,ImageFont as IF_
DJ='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def pic(nm,x0,x1,z0,z1,y,draw,res=200):   # a drawn sign, poster or board on the back wall
    w,h_=int((x1-x0)*res),int((z1-z0)*res);im=Image.new('RGB',(w,h_));draw(ID_.Draw(im),w,h_);p=f'{out}/{SHOT}_{nm}.png';im.save(p);m=bpy.data.materials.new(nm);m.use_nodes=True;t=m.node_tree;t.nodes.clear();i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(p);e=t.nodes.new('ShaderNodeEmission');t.links.new(i.outputs[0],e.inputs[0]);o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0])
    q=obj(nm,[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,1,2,3)],m);l=q.data.uv_layers.new(name='UV');[setattr(l.data[k],'uv',u) for k,u in enumerate(((0,0),(1,0),(1,1),(0,1)))];return ns(q)
fnt=lambda n:IF_.truetype(DJ,int(n))
def cyl(x,y,r_,z0,z1,m,ln=0,k=1,n=28):
    v=[(x+r_*q*math.cos(math.tau*i/n),y+r_*q*math.sin(math.tau*i/n),z) for z,q in((z0,1),(z1,k)) for i in range(n)];return obj('cy',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n,2*n)),tuple(range(n-1,-1,-1))],m,ln,False)
def bar(a,b,r_,m,ln=0,n=10):
    a,b=V(a),V(b);d=(b-a).normalized();x=d.orthogonal().normalized();y=d.cross(x);v=[tuple(p+(x*math.cos(math.tau*i/n)+y*math.sin(math.tau*i/n))*r_) for p in(a,b) for i in range(n)];return obj('ba',v,[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]+[tuple(range(n)),tuple(range(2*n-1,n-1,-1))],m,ln,False)
def ball(x,y,z,r_,m,ln=.012,s=(1,1,1)):v,f=sph(1,28,18,(x,y,z),tuple(r_*q for q in s));return obj('bl',v,f,m,ln)
def quad(p,m):return ns(obj('q',p,[tuple(range(len(p)))],m))
def rgbm(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))
def bricks(d,w,h_,a,b,c,bh=22):
    r=random.Random(3);d.rectangle([0,0,w,h_],fill=rgbm(a))
    for j in range(h_//bh+1):
        for i in range(-1,w//(bh*2)+2):
            x=i*bh*2.2+(j%2)*bh*1.1
            if r.random()<.10:d.rectangle([x,j*bh,x+bh*2.1,j*bh+bh],fill=rgbm(c))
            d.line([(x,j*bh),(x,j*bh+bh)],fill=rgbm(b),width=1)
        d.line([(0,j*bh),(w,j*bh)],fill=rgbm(b),width=1)
SEAT,TBL=.38,.70
def seat(who,x,y,yaw,face={},hd=None,hands=None,lw=1):   # someone on a bench with their hands on the table
    k=CAST[who]['k'];z=SEAT+.10*k-.40*k
    def fx(P,yw):
        f=rot(yw);P['pelvis']=V((0,0,.40));P['hipR']=(yw,-4,0);P['chestR']=(yw,9,0);P['headR']=hd or (yw,4,0);th=(TBL+.035-z)/k
        for q,s_ in(('.L',1),('.R',-1)):P['foot'+q]=(f@V((s_*.11,-.36,0))+V((0,0,.09-z/k)),yw+s_*8,0,0);P['hand'+q]=f@V((s_*.17,-.33,0))+V((0,0,th));P['handD'+q]=f@V((-s_*.55,-.8,-.05)).normalized();P['pole'+q]=f@V((s_*1,.3,-.3));P['handN'+q]=V((0,0,1))
        hands and hands(P,f,th)
    return side(who,(x,y,z),yaw,lw=lw,face=face,pz='calm',fix=fx)
_p0=_pose
def _pose(k,yaw,px,py):
    if k!='seat':return _p0(k,yaw,px,py)
    f=rot(yaw);T=V((px,py,0));B=lambda x,y,z:f@V((x,y,z))+T;P=dict(pelvis=B(0,0,SEAT+.09),hipR=(yaw,-4,0),chestR=(yaw,8,0),headR=(yaw,0,0),g=('relax','relax'))
    for q,s_ in(('.L',1),('.R',-1)):P['foot'+q]=(B(s_*.10,-.34,.09),yaw,0,0);P['hand'+q]=B(s_*.15,-.33,TBL+.035);P['handD'+q]=f@V((-s_*.55,-.8,-.05)).normalized();P['pole'+q]=f@V((s_*1,.3,-.3));P['handN'+q]=V((0,0,1))
    return P
def tray(x,y,z,c,kind):   # canteen tray with a proper lunch on it
    m=mat('tr'+c,c,peers.people._c.darker(c,'8C78B0'),None);box('t',(x-.21,y-.145,z),(x+.21,y+.145,z+.018),m,.008);wt=mat('pl','FBF7F0','B7AFCB',None);cyl(x-.05,y,.115,z+.018,z+.034,wt,.006,1.1)
    if kind==0:   # burger and chips
        bn=mat('bun','E0A050','9A5E44',None);cyl(x-.08,y,.050,z+.034,z+.056,bn,.006);cyl(x-.08,y,.056,z+.056,z+.066,mat('sal','7CC05A','4A7E4E',None),.005);cyl(x-.08,y,.052,z+.066,z+.082,mat('pat','6E3E30','42242A',None),.005);ball(x-.08,y,z+.084,.052,bn,.007,(1,1,.62))
        for i in range(12):q=R2.uniform(-.03,.03);bar((x+.01+.004*i,y-.06+q,z+.040),(x+.03+R2.uniform(-.02,.03),y+.04+q,z+.055+.02*R2.random()),.0055,mat('chp','FFD25E','C88A4A',None),.004,6)
    elif kind==1:   # pizza slice
        pz=mat('pz','F6B84A','B8703E',None);cr=mat('crs','C87E42','84503C',None);v=[(x-.14,y+.06,z+.036),(x+.04,y+.06,z+.036),(x-.05,y-.10,z+.036)];obj('pz',v+[(a,b,c_+.014) for a,b,c_ in v],[(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],pz,.007);bar((x-.145,y+.066,z+.046),(x+.045,y+.066,z+.046),.015,cr,.006);[cyl(x+a,y+b,.017,z+.050,z+.054,mat('pep','C83E34','7E2838',None),.004) for a,b in((-.08,.03),(-.02,.025),(-.05,-.035))]
    else:   # pasta
        for i in range(20):a=R2.uniform(0,6.28);q=R2.uniform(0,.055);ball(x-.05+q*math.cos(a),y+q*math.sin(a),z+.046+.018*(1-q/.055),.016,mat('pas','F4C860','B07E48',None),.004,(1.5,.8,.8))
        ball(x-.05,y,z+.075,.030,mat('sau','D0452E','862A34',None),.005,(1.2,1.1,.5))
    if kind!=1:ball(x+.145,y+.065,z+.052,.036,mat('apl','D8343E','82203E',None),.007);bar((x+.145,y+.065,z+.085),(x+.152,y+.065,z+.106),.003,mat('stm','5A3A2A','33222A',None),.003,6)
    mc=mat('mlk','F6FAFF','A8B4DC',None);box('mk',(x+.105,y-.105,z+.018),(x+.175,y-.035,z+.115),mc,.006);box('mk2',(x+.104,y-.1065,z+.045),(x+.176,y-.034,z+.080),mat('mkb','4A8AD8','2C529A',None))
if SHOT=='sc_gym':
    wd=mat('fl','E0A468','9C6250',None);plane(0,wd);pl=flat('pk','C98A56');pl2=mat('p2','E8B278','A66C54',None)
    for i in range(-30,31):quad([(i*.34-.004,-9,.002),(i*.34+.004,-9,.002),(i*.34+.004,9,.002),(i*.34-.004,9,.002)],pl)
    for i in range(46):x=R2.randrange(-30,30)*.34;y=R2.uniform(-6,8);l_=R2.uniform(.8,2);obj('pk',[(x+.006,y,.0015),(x+.334,y,.0015),(x+.334,y+l_,.0015),(x+.006,y+l_,.0015)],[(0,1,2,3)],pl2)
    def arc(cx,cy,r_,w,m,a0=0,a1=360,n=72):[obj('ar',[(cx+q*math.cos(rad(a)),cy+q*math.sin(rad(a)),.004) for a,q in((a0+(a1-a0)*i/n,r_-w),(a0+(a1-a0)*i/n,r_+w),(a0+(a1-a0)*(i+1)/n,r_+w),(a0+(a1-a0)*(i+1)/n,r_-w))],[(0,1,2,3)],m) for i in range(n)]
    wl=mat('wl','FBF6EA','B8A8C4',None);bl=mat('bll','3C78C8','2A4A92',None);arc(.2,1.2,2.0,.035,wl);obj('ln',[(-20,1.17,.004),(20,1.17,.004),(20,1.24,.004),(-20,1.24,.004)],[(0,1,2,3)],wl);obj('l2',[(-20,5.4,.004),(20,5.4,.004),(20,5.5,.004),(-20,5.5,.004)],[(0,1,2,3)],bl);arc(4.6,8.4,3.0,.035,bl,180,360)
    pic('brk',-14,14,1.9,8.0,9,lambda d,w,h_:bricks(d,w,h_,'E8D2B0','D2B498','F0DEC2',18),70)
    pd=mat('pad','2E6AA8','1C3E7A',None);[box('pad',(-14+i*1.42,8.75,.12),(-14+i*1.42+1.38,9.0,1.86),pd,.018) for i in range(20)];box('sk',(-14,8.7,0),(14,9,.12),mat('skt','5A3E42','33242E',None),.01);box('rl',(-14,8.8,1.88),(14,9,1.98),mat('rail','F2B83A','A8683E',None),.012)
    fr=mat('fr','6A5A6E','3E3450',None)
    for i in range(6):   # tall windows
        x=-12.2+i*4.4;box('wf',(x,8.86,4.1),(x+2.8,8.98,6.9),fr,.02);quad([(x+.1,8.85,4.2),(x+2.7,8.85,4.2),(x+2.7,8.85,6.8),(x+.1,8.85,6.8)],flat('gl','BFE6FA'));quad([(x+.1,8.845,4.2),(x+2.7,8.845,4.2),(x+2.7,8.845,4.75),(x+1.9,8.845,5.0),(x+1.1,8.845,4.7),(x+.1,8.845,5.1)],flat('tr','8CC88E'));quad([(x+.5,8.842,4.2),(x+1.0,8.842,4.2),(x+2.2,8.842,6.8),(x+1.7,8.842,6.8)],flat('g2','E6F8FF'))
        [box('wm',(x+a-.03,8.80,4.2),(x+a+.03,8.85,6.8),fr) for a in(.97,1.84)];box('wm',(x+.1,8.80,5.46),(x+2.7,8.85,5.54),fr)
    for i in range(4):   # sun on the floor
        x=-6.2+i*3.6;obj('sn',[(x,2.6,.003),(x+1.9,2.6,.003),(x+3.1,5.0,.003),(x+1.2,5.0,.003)],[(0,1,2,3)],mat('sn','FFD79A','B8785A',None))
    wb=mat('wbr','D88E4E','8E5344',None)   # wall bars
    for i in range(3):
        x=-7.0+i*1.25;[box('wu',(x+a,8.45,.1),(x+a+.09,8.62,3.5),wb,.014) for a in(0,1.12)];[bar((x+.05,8.50,.35+.245*j),(x+1.16,8.50,.35+.245*j),.030,wb,.010) for j in range(13)]
    wt=mat('bb','FBFAFF','B4B0D2',None);rd=mat('hoop','F0602E','9A3040',None);box('bb',(3.55,8.05,3.15),(5.65,8.15,4.55),wt,.025);[box('bq',a,b,rd) for a,b in(((4.22,8.03,3.42),(4.98,8.045,3.48)),((4.22,8.03,3.95),(4.98,8.045,4.01)),((4.22,8.03,3.42),(4.28,8.045,4.01)),((4.92,8.03,3.42),(4.98,8.045,4.01)))];box('arm',(4.5,8.15,3.6),(4.7,8.9,3.8),fr,.015)
    n=30;hp=[V((4.6+.30*math.cos(math.tau*i/n),7.68+.30*math.sin(math.tau*i/n),3.38)) for i in range(n)];[bar(hp[i],hp[(i+1)%n],.022,rd,.008,8) for i in range(n)];nt=mat('net','FFFFFF','C0BCDC',None)
    for i in range(12):
        for s_ in(1,-1):P_=[V((4.6+.29*q*math.cos(math.tau*(i+s_*j*.5)/12),7.68+.29*q*math.sin(math.tau*(i+s_*j*.5)/12),3.36-.13*j)) for j,q in enumerate((1,.86,.72,.62))];[bar(P_[j],P_[j+1],.008,nt,.003,5) for j in range(3)]
    def sb(d,w,h_):
        d.rectangle([0,0,w,h_],fill=(24,28,56));d.rectangle([6,6,w-7,h_-7],outline=(242,184,58),width=5);f=fnt(h_*.17)
        for x,t,c in((.25,'HOME','FFFFFF'),(.75,'AWAY','FFFFFF')):d.text((w*x,h_*.24),t,font=f,fill='#'+c,anchor='mm')
        for x,t in((.25,'07'),(.75,'12')):d.text((w*x,h_*.64),t,font=fnt(h_*.42),fill=(255,120,70),anchor='mm')
        d.text((w*.5,h_*.6),':',font=fnt(h_*.4),fill=(255,206,90),anchor='mm')
    box('sbf',(-2.35,8.75,2.35),(.45,8.95,3.75),fr,.025);pic('sb',-2.25,.35,2.43,3.67,8.74,sb)
    for i,(x,c,c2) in enumerate(((1.15,'D8423E','F2C84A'),(2.25,'2E9A98','FFFFFF'))):quad([(x,8.72,3.85),(x+.75,8.72,3.85),(x+.75,8.72,2.45),(x+.375,8.72,2.2),(x,8.72,2.45)],flat('bn%d'%i,c));quad([(x+.375+.2*math.cos(a),8.71,3.2+.2*math.sin(a)) for a in[math.tau*j/5+math.pi/2 for j in range(5)]],flat('bs%d'%i,c2))
    bw=mat('bch','C98448','865044',None);box('bn',(-7.0,6.0,.44),(-2.2,6.45,.52),bw,.015);[box('bl',(x,6.05,0),(x+.10,6.4,.44),bw,.012) for x in(-6.8,-4.65,-2.5)]
    for i in range(3):box('vt',(5.7+.07*i,4.9,.02+.36*i),(7.5-.07*i,5.7,.36+.36*i),bw,.016)
    box('vtp',(5.88,4.88,1.10),(7.32,5.72,1.30),mat('lea','8E4A3E','532A36',None),.018);box('mt',(-.6,5.7,0),(2.6,7.2,.10),mat('mat1','D8504A','84304A',None),.016);box('mt',(-.3,5.85,.10),(2.7,7.25,.20),mat('mat2','F2B83A','A8683E',None),.016)
    db=mat('db','F0503E','94283E',None);[ball(x,y,.15,.15,m) for x,y,m in((-1.2,3.3,mat('db2','4A9AE0','2C5AA0',None)),(2.55,2.4,mat('db3','F2C84A','A8704A',None)))]
    def throw(P,yaw):
        f=rot(yaw);P['pelvis']=f@V((0,-.10,0))+V((0,0,.60));P['hipR']=(yaw+10,12,0);P['chestR']=(yaw+30,20,0);P['headR']=(yaw-16,4,0);P['foot.L']=(f@V((.10,-.34,0))+V((0,0,.09)),yaw,0,0);P['foot.R']=(f@V((-.12,.32,0))+V((0,0,.12)),yaw-20,34,0)
        P['hand.R']=f@V((-.06,-.56,.98));P['handD.R']=f@V((.05,-1,-.10)).normalized();P['pole.R']=f@V((-1,.2,-.2));P['hand.L']=f@V((.36,.14,.70));P['handD.L']=f@V((.5,.6,-.5)).normalized();P['pole.L']=f@V((.6,.8,0))
    side('TANK_g',(-2.75,.1,0),66,lw=1.0,face=dict(mood=-.6,vis='E',brow=1),fix=throw)
    inkyset('stand',-52,'deadpan',fit='street',lw=.95,px=2.05,py=.1,wind=(1.5,.3,.1),sw_=((-8,0),(-14,0)))
    B0=V((.70,.0,1.50));ball(B0.x,B0.y,B0.z,.17,db,.016,(1.16,1,.92));[quad([tuple(B0+V((-.10-.02*abs(k),.02,.045*k+.012))),tuple(B0+V((-.10-.02*abs(k),.02,.045*k-.012))),tuple(B0+V((-1.25+.18*abs(k)+.1*(k%2),.02,.045*k)))],flat('sp','FFF6E2')) for k in(-3,-2,-1,1,2,3)]
    def duck(P,yaw):
        f=rot(yaw);P['pelvis']=f@V((0,.05,0))+V((0,0,.50));P['chestR']=(yaw,28,0);P['headR']=(yaw,14,0)
        for q,s_ in(('.L',1),('.R',-1)):P['hand'+q]=f@V((s_*.17,-.13,.96));P['handD'+q]=f@V((-s_*.3,.0,1)).normalized();P['pole'+q]=f@V((s_*1,-.2,-.1))
    side('MILO_g',(3.15,1.9,0),-30,lw=1.0,face=dict(mood=-1.4,by=1.4,lid=1.3,gx=-.6,vis='O'),fix=duck)
    side('AYO_g',(-.95,3.4,0),20,lw=1.0,face=dict(mood=-.8,by=1,lid=1.2,vis='O'),pz='wave');side('NOOR_g',(.25,4.0,0),10,lw=1.0,face=dict(by=1.2,mood=-1,lid=1.25),pz='pray');side('DEV_g',(1.55,3.7,0),-8,lw=1.0,face=dict(mood=1.3,vis='E'),pz='hip');side('LEI_g',(4.35,3.4,0),-20,lw=1.0,face=dict(lid=.8),pz='calm')
    side('BEA',(-2.25,4.0,0),24,lw=1.05,face=dict(mood=-.8,vis='E',brow=.6),pz='hip2')
    camat((-.1,-8.8,1.02),(.02,0,1.36),7.0,-2);M.update(foc=.32,specks=0,dust=.25,shaft=1,shaftc='FFE8B8',hz=('D8C0B0','C8A08C'),fog='F0D8B8');near=8.6
if SHOT=='sc_canteen':
    ca,cb=mat('ca','F2E6D2','B09CB4',None),mat('cb','7CB8B0','4E7C92',None);plane(0,ca)
    for i in range(-16,17):
        for j in range(-4,13):
            if (i+j)%2:x,y=i*.75,-3+j*.75;obj('tl',[(x,y,.002),(x+.75,y,.002),(x+.75,y+.75,.002),(x,y+.75,.002)],[(0,1,2,3)],cb)
    wall(8.6,flat('wu','F6D9A2'));pic('til',-12,12,0,1.55,8.55,lambda d,w,h_:[d.rectangle([0,0,w,h_],fill=rgbm('E8705A'))]+[d.rectangle([i*24+1,j*24+1,i*24+22,j*24+22],fill=rgbm(random.Random(i*99+j).choice(('F07E66','EC765E','E46A56')))) for i in range(w//24+1) for j in range(h_//24+1)],80);box('dl',(-12,8.45,1.55),(12,8.6,1.63),mat('dld','FBF4E6','B4A4C0',None),.012)
    st=mat('stl','C4CCDE','6E7698',None);dk=mat('dkk','4A4C68','2A2A46',None);cn=mat('cnt','3E8A9A','245468',None);box('ct',(-.6,6.2,0),(6.8,7.2,.98),cn,.02);[box('cp',(-.45+i*1.22,6.15,.12),(-.45+i*1.22+1.10,6.2,.86),mat('cpp','52A2AE','2E6478',None),.012) for i in range(6)];box('cttop',(-.7,6.05,.98),(6.9,7.3,1.06),st,.018)
    for i,(c,c2) in enumerate((('F4C860','B07E48'),('D0452E','862A34'),('7CC05A','4A7E4E'),('E8A050','9A5E44'),('F6EEDC','B4A6BA'))):   # hot food behind glass
        x=.0+i*1.3;box('pan',(x,6.35,1.06),(x+1.05,6.95,1.14),dk,.012);[ball(x+.12+.17*(q%6),6.45+.15*(q//6),1.16,.10,mat('fd%d'%i,c,c2,None),.007,(1,.9,.55)) for q in range(18)]
        quad([(x+.35,6.0,1.2),(x+.45,6.0,1.2),(x+.70,6.0,1.62),(x+.60,6.0,1.62)],flat('gls','F2FBFF'))
    [box('gp',(x,6.02,1.06),(x+.04,6.06,1.68),st,.008) for x in(-.4,2.9,6.4)];box('gt',(-.5,5.98,1.66),(6.6,6.30,1.70),st,.012)
    for x in(-.1,5.7):bar((x,6.7,2.75),(x,6.7,5),.012,dk);cyl(x,6.7,.30,2.45,2.75,mat('lmp','F2B83A','A8683E',None),.014,.25);ball(x,6.7,2.46,.12,flat('blb','FFF6D8'),0)
    def menu(d,w,h_):
        d.rectangle([0,0,w,h_],fill=rgbm('26403E'));d.text((w*.5,h_*.15),'TODAY',font=fnt(h_*.15),fill='#FFE08A',anchor='mm')
        for i,(a,b) in enumerate((('BURGER','2.50'),('PIZZA','2.20'),('PASTA','1.90'),('MYSTERY PIE','0.50'))):y=h_*(.36+.16*i);d.text((w*.07,y),a,font=fnt(h_*.095),fill='#F4F0E4' if i<3 else '#FF9A8A',anchor='lm');d.text((w*.93,y),b,font=fnt(h_*.095),fill='#A8E0C8',anchor='rm')
    box('mbf',(1.5,8.35,2.25),(4.7,8.5,4.05),mat('mbw','8A5A40','54343A',None),.025);pic('menu',1.6,4.6,2.35,3.95,8.34,menu)
    fr=mat('fr','FBF4E6','B4A4C0',None)
    for i in range(3):   # windows on to the playground
        x=-9.6+i*2.95;box('wf',(x,8.4,1.9),(x+2.4,8.55,4.2),fr,.02);quad([(x+.1,8.39,2.0),(x+2.3,8.39,2.0),(x+2.3,8.39,4.1),(x+.1,8.39,4.1)],flat('sky','9ADCF6'));quad([(x+.1,8.385,2.0),(x+2.3,8.385,2.0),(x+2.3,8.385,2.6),(x+1.7,8.385,2.95),(x+1.0,8.385,2.6),(x+.5,8.385,2.9),(x+.1,8.385,2.7)],flat('hed','7CC07A'));quad([(x+.5,8.38,2.0),(x+.85,8.38,2.0),(x+1.75,8.38,4.1),(x+1.4,8.38,4.1)],flat('gl2','C6F0FC'));box('wm',(x+1.17,8.33,2.0),(x+1.23,8.39,4.1),fr)
    def poster(c,c2,t):
        def dr(d,w,h_):d.rectangle([0,0,w,h_],fill=rgbm(c));d.ellipse([w*.2,h_*.14,w*.8,h_*.14+w*.6],fill=rgbm(c2));d.text((w*.5,h_*.80),t,font=fnt(w*.17),fill='#FFFFFF',anchor='mm')
        return dr
    pic('p1',-.75,.15,2.1,3.35,8.5,poster('5A4EA8','F2C84A','EAT UP'));pic('p2',5.3,6.2,2.1,3.35,8.5,poster('2E8A6A','FF8A6A','BE KIND'))
    for j,(yy,zz) in enumerate(((5.2,4.15),)):   # bunting
        P_=[V((-9+i*.55,yy,zz-.35*math.sin(math.pi*((i%9)/9)))) for i in range(34)]
        for i in range(33):bar(P_[i],P_[i+1],.008,dk);c=('D8423E','F2C84A','3E8A9A','F08AAE')[i%4];quad([tuple(P_[i]+V((.06,-.01,0))),tuple(P_[i]+V((.46,-.01,0))),tuple(P_[i]+V((.26,-.01,-.38)))],flat('bu%d'%(i%4),c))
    tw=mat('tbl','F0B870','A66C54',None);ed=mat('ted','8A5A48','54363E',None)
    def table(x0,x1,y,lw=.014,near_=1):
        box('tb',(x0,y-.36,TBL-.05),(x1,y+.36,TBL),tw,lw);box('te',(x0-.01,y-.37,TBL-.052),(x1+.01,y-.36,TBL-.004),ed)
        for s_ in((1,-1) if near_ else (1,)):box('bc',(x0+.1,y+s_*.62-.15,SEAT-.05),(x1-.1,y+s_*.62+.15,SEAT),tw,lw)
        for x in(x0+.5,x1-.6):box('lg',(x,y-.06,0),(x+.10,y+.06,TBL-.05),dk,lw);box('lg2',(x+.02,y-(.72 if near_ else .3),.18),(x+.08,y+.72,.25),dk,lw)
    table(-2.6,2.4,0,near_=0);table(-7.0,-.9,3.1);table(3.4,8.0,3.0)
    inkyset('seat',-4,'side' if 0 else 'calm',fit='street',lw=.90,px=0,py=.60,wind=(.4,.2,-1),sw_=((3,0),(7,0)))
    def eat(P,f,th):P['hand.R']=f@V((-.10,-.26,0))+V((0,0,th+.16));P['handD.R']=f@V((.3,-.3,.9)).normalized();P['pole.R']=f@V((-1,.1,-.6))
    def chin(P,f,th):P['hand.L']=f@V((.08,-.20,0))+V((0,0,th+.20));P['handD.L']=f@V((-.2,.1,1)).normalized();P['pole.L']=f@V((.8,-.3,-.8))
    seat('MILO',-1.12,.66,24,dict(mood=1.5,vis='E',by=.7),(34,2,4),eat);seat('AYO',1.14,.66,-22,dict(mood=1.6,vis='A',by=.6),(-34,2,-4),chin)
    tray(-1.02,-.02,TBL,'3E7AC0',0);tray(.02,-.04,TBL,'D8504A',2);tray(1.05,-.02,TBL,'4AA06A',1)
    seat('LEI',-4.9,3.76,10,dict(lid=.85,mood=.4),(40,2,0));seat('NOOR',-3.7,3.76,-10,dict(mood=1.3,vis='E'),(-34,2,0));seat('INES',-2.45,3.76,-16,dict(mood=1),(-46,2,0));tray(-4.8,3.1,TBL,'F2B83A',1);tray(-3.7,3.1,TBL,'3E7AC0',2);tray(-2.6,3.1,TBL,'D8504A',0)
    def carry(P,yaw):
        f=rot(yaw)
        for q,s_ in(('.L',1),('.R',-1)):P['hand'+q]=f@V((s_*.15,-.32,.80));P['handD'+q]=f@V((-s_*.1,-1,.05)).normalized();P['pole'+q]=f@V((s_*1,.5,-.5));P['handN'+q]=V((0,0,1))
    side('TANK',(2.75,1.7,0),-38,lw=1.05,face=dict(mood=-.7,brow=1,gx=-.3),pz='calm',fix=carry);o_=rot(-38)@V((0,-.40,0))*1.4;tray(2.75+o_.x,1.7+o_.y,1.18,'8A8CA4',0)
    side('DEV',(3.75,2.4,0),-34,lw=1.05,face=dict(mood=1.2,vis='E'),pz='calm');side('THEO',(.95,5.2,0),165,lw=1.05,pz='calm');side('POTT',(3.15,7.75,0),-10,lw=1.1,face=dict(mood=1.5,vis='E'),pz='wave')
    camat((.15,-6.9,1.55),(.12,0,1.27),6.0,0);M.update(foc=.45,specks=0,dust=.2,shaft=1,shaftc='FFE8B8',hz=('E8C8A0','D8A890'),fog='F6DDB0');near=6.4
if SHOT=='sc_front':
    import buildings as BD
    def sky(z0,c):ns(obj('sk',[(-300,200-z0*.01,z0),(300,200-z0*.01,z0),(300,200-z0*.01,200),(-300,200-z0*.01,200)],[(0,1,2,3)],flat('sk%d'%z0,c)))
    g=grad('dsk',[(0,'BDE8F6'),(.49,'D6F2F6'),(.53,'A6DDF4'),(.60,'6EBCEC'),(.72,'3E92D8'),(1,'2C70BE')],10,0,0);m_=g.data.materials[0];bpy.data.objects.remove(g);v,f=sph(260,64,40);ns(obj('sky',v,f,m_))
    cl=SP.tone('cl',('A8C4EC','FFFFFF'),(.02,),(-.5,-.4,.75))
    for cx,cz,n_c in((-62,58,13),(12,70,11),(66,50,15),(-20,44,8),(110,72,10),(-118,46,12)):
        for i in range(n_c):s_=R2.uniform(3.5,8.5);v,f=sph(1,26,16,(cx+R2.gauss(0,9),190,cz+abs(R2.gauss(0,3.2))),(s_*1.2,s_*.5,s_*.85));ns(obj('cl',v,f,cl))
    plane(0,mat('grs','8CC45A','4E8A62',None),-80,80,-20,70);gm=mat('gr2','9CD266','5A966A',None)
    for i in range(26):x,y=R2.uniform(-20,20),R2.uniform(-4,16);a_=R2.uniform(.8,2.4);obj('gp',[(x+a_*math.cos(t)*1.6,y+a_*math.sin(t)*.5,.003) for t in[math.tau*j/20 for j in range(20)]],[tuple(range(20))],gm)
    pv=mat('pv','EAD6BC','A890B0',None);obj('pth',[(-3.6,-14,.006),(3.4,-14,.006),(2.4,17.2,.006),(-2.6,17.2,.006)],[(0,1,2,3)],pv);pl=flat('pvl','CDB49E')
    for j in range(24):y=-6+j;obj('pj',[(-3.4,y-.02,.008),(3.2,y-.02,.008),(3.2,y+.02,.008),(-3.4,y+.02,.008)],[(0,1,2,3)],pl)
    for x in(-1.2,1.1):obj('pj',[(x-.02,-14,.008),(x+.02,-14,.008),(x*.8+.02,17,.008),(x*.8-.02,17,.008)],[(0,1,2,3)],pl)
    Cc=BD.City(out,'day',seed=3,line=.07);wm=Cc.wallm('brick',0);F_c=Cc.flatm;cr=F_c('F2E4CC');rf=F_c('4E5E82');c_=(2.7,3.5)
    for x0,x1,y0,h_ in((-24.3,-8.1,20,7),(8.1,24.3,20,7),(-8.1,8.1,18.6,7)):
        Cc.box(x0,y0,0,x1,30,h_,wm,rf,c_);Cc.box(x0-.25,y0-.25,h_-.15,x1+.25,30.2,h_+.35,cr);Cc.box(x0-.1,y0-.10,0,x1+.1,30,.55,F_c('B8A8A4'));Cc.box(x0-.4,y0-.4,h_+.35,x1+.4,30.4,h_+3.2,rf,k=.62)
        for i in range(int((x1-x0)/2.7)):Cc.box(x0+i*2.7-.12,y0-.08,.5,x0+i*2.7+.12,y0+.1,h_-.1,F_c('B45A46'))
    # entrance: steps, columns, gable, clock tower
    for i in range(4):Cc.box(-3.6+.0*i,17.0-.0+.35*i-1.2,0,3.6,18.6,.18*(i+1),F_c('D8CCC4'))
    Cc.box(-3.4,17.2,.7,3.4,18.7,.75,cr);[Cc.cyl(x,17.5,.24,.72,4.5,cr,16) for x in(-3.0,-1.7,1.7,3.0)];Cc.box(-3.6,17.1,4.5,3.6,18.7,5.1,cr);Cc.face([(-3.7,17.05,5.1),(3.7,17.05,5.1),(0,17.05,6.8)],cr);Cc.face([(-3.0,17.0,5.3),(3.0,17.0,5.3),(0,17.0,6.55)],F_c('A84A3E'))
    Cc.box(-1.3,18.45,.72,1.3,18.62,4.1,F_c('3A3048'));[Cc.box(x,18.40,.78,x+1.16,18.5,3.4,F_c('3E7A8A')) for x in(-1.2,.04)];[Cc.box(x,18.36,1.9,x+.7,18.42,3.1,Cc.glowm('FFE2A0')) for x in(-.97,.27)]
    Cc.box(-1.9,18.7,7,1.9,22.5,11.7,wm,cr,c_);Cc.box(-2.2,18.4,11.7,2.2,22.8,12.2,cr);Cc.box(-2.1,18.5,12.2,2.1,22.7,16.1,F_c('3E8A86'),k=.05);Cc.box(-.05,20.5,15.5,.05,20.7,18,F_c('F2B83A'))
    Cc.done('SCH',INK)
    ck=[(1.15*math.cos(a),18.55,9.9+1.15*math.sin(a)) for a in[math.tau*i/44 for i in range(44)]];quad([(x*1.14,18.57,9.9+(z-9.9)*1.14) for x,y,z in ck],flat('ckr','F2B83A'));quad(ck,flat('ckf','FFFDF2'));[quad([tuple(V((0,18.53,9.9))+V((math.sin(a)*q-math.cos(a)*w,0,math.cos(a)*q+math.sin(a)*w))) for q,w in((q0,-w0),(q0,w0),(q1,w0),(q1,-w0))],flat('hnd','2A2340')) for a,q0,q1,w0 in [(rad(255),-.1,.62,.07),(rad(300),-.1,.95,.05)]+[(math.tau*i/12,.92,1.06,.03) for i in range(12)]]
    pic('nm',-3.1,3.1,4.58,5.02,17.04,lambda d,w,h_:(d.rectangle([0,0,w,h_],fill=rgbm('F2E4CC')),d.text((w/2,h_*.5),'KINGSWELL HIGH',font=fnt(h_*.72),fill='#5A3040',anchor='mm')),150)
    tk=mat('trk','8A5A44','53343C',None);L1,L2,L3=mat('lf1','6CB452','3A7658',None),mat('lf2','88C85C','4A8A5C',None),mat('lf3','F29AB4','A85A8C',None)
    def tree(x,y,h_,m,s_=1):
        bar((x,y,0),(x+.1,y,h_),.22*s_,tk,.03);bar((x,y,h_*.6),(x+.8*s_,y,h_*1.05),.11*s_,tk,.025);bar((x,y,h_*.65),(x-.8*s_,y,h_*1.1),.10*s_,tk,.025)
        for i in range(16):a=R2.uniform(0,6.28);q=R2.uniform(.2,1.6)*s_;ball(x+q*math.cos(a),y+q*.6*math.sin(a),h_*1.18+R2.uniform(-.5,1.5)*s_-(q*.25),R2.uniform(.65,1.05)*s_,m,.04)
    tree(-8.4,8.5,3.0,L1,1.15);tree(-13.5,13,3.4,L3,1.3);tree(9.2,12.5,3.2,L2,1.25);tree(15.5,15,3.4,L1,1.3);tree(-19,16,3.4,L2,1.3)
    for s_ in(-1,1):
        for i in range(7):x=s_*(4.2+i*1.1);ball(x,16.4,.55,.75,L1 if i%2 else L2,.03,(1,.8,.8))
        for i in range(14):x=s_*(3.7+.35*i);y=14.9+R2.uniform(-.2,.2);bar((x,y,0),(x,y,.3),.02,L1);ball(x,y,.36,.11,mat('fw%d'%(i%3),*((('F2C84A','B07E48'),('F0607A','962E5E'),('FFFFFF','B4B0D2'))[i%3]),None),.012)
    # yellow bus
    by,bd=mat('bus','F8B62E','B0683A',None),mat('bsd','2E2C44','1A182C',None);bx,yb=6.0,8.6;box('bs',(bx,yb,.55),(bx+8.5,yb+2.5,3.1),by,.03);box('bs2',(bx-1.4,yb+.15,.55),(bx,yb+2.35,1.75),by,.03);box('br',(bx+.15,yb+.15,3.1),(bx+8.3,yb+2.35,3.28),mat('bsr','FFF0C8','B89A9A',None),.02)
    for z in(1.42,1.05):box('bt',(bx,yb-.02,z),(bx+8.5,yb,z+.07),bd)
    for i in range(7):x=bx+.35+i*1.15;box('bw',(x,yb-.03,1.85),(x+.95,yb,2.75),bd,.01);quad([(x+.06,yb-.04,1.91),(x+.89,yb-.04,1.91),(x+.89,yb-.04,2.69),(x+.06,yb-.04,2.69)],flat('bg','A6DCF0'));quad([(x+.2,yb-.05,1.91),(x+.42,yb-.05,1.91),(x+.72,yb-.05,2.69),(x+.5,yb-.05,2.69)],flat('bg2','E2F6FC'))
    for x in(bx-.5,bx+6.6):
        for q,m in((.52,bd),(.26,mat('hub','C4CCDE','6E7698',None))):v=[(x+q*math.cos(a),yb-.06-(.02 if q<.4 else 0)+d,.52+q*math.sin(a)) for d in(0,.3) for a in[math.tau*i/30 for i in range(30)]];obj('wh',v,[(i,30+i,30+(i+1)%30,(i+1)%30) for i in range(30)]+[tuple(range(30))],m,.02)
    ball(bx-1.42,yb+.5,1.15,.17,flat('hl','FFFBE0'),.012,(.5,1,1));pic('sb',bx+2.6,bx+6.4,2.80,3.06,yb-.04,lambda d,w,h_:(d.rectangle([0,0,w,h_],fill=rgbm('F8B62E')),d.text((w/2,h_*.5),'SCHOOL BUS',font=fnt(h_*.85),fill='#2E2C44',anchor='mm')),150)
    def walk(P,yaw,s_=1):
        f=rot(yaw);P['pelvis']=V((0,0,.655));P['foot.L']=(f@V((.08,-.20*s_,0))+V((0,0,.095)),yaw,-14 if s_>0 else 30,0);P['foot.R']=(f@V((-.08,.22*s_,0))+V((0,0,.12)),yaw,30 if s_>0 else -14,0)
    w1=lambda P,y:walk(P,y,1);w2=lambda P,y:walk(P,y,-1)
    inkyset('stand',-24,'calm',fit='street',lw=1.0,px=.15,py=0,wind=(1.2,.3,-.2),sw_=((4,0),(9,0)))
    side('MILO',(-1.35,.5,0),14,lw=1.0,face=dict(mood=1.3,vis='E',by=.6,gx=.5),fix=w1);side('AYO',(1.75,.55,0),-24,lw=1.0,face=dict(mood=1.5,vis='A',by=.5,gx=-.4),pz='wave')
    side('DEV',(-3.55,3.4,0),28,lw=1.05,face=dict(mood=1.2,vis='E'),pz='wave');side('NOOR',(-2.45,4.0,0),-30,lw=1.05,face=dict(mood=1.2,vis='E'),fix=w2);side('TANK',(4.35,2.9,0),-34,lw=1.05,face=dict(mood=-.7,brow=1),pz='heavy')
    side('LEI',(1.15,6.8,0),168,lw=1.1,fix=w1);side('THEO',(-.35,7.4,0),190,lw=1.1,fix=w2);side('INES',(2.55,8.8,0),160,lw=1.1,fix=w1)
    camat((-.2,-9.2,1.15),(.1,0,2.30),8.9,0);M.update(foc=.18,specks=0,dust=0,shaft=1,shaftc='FFF4D0',haze=.10,hz=('C8E8F4','E8E8D8'),fog='D8F0F4');near=9.0
