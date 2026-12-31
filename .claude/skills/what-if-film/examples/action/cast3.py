"""Who they are: sizes, clothes, faces."""
from sculpt import *
import skia,math
from rig import fillp,strk,spline,taper,resamp,ell,poly,col,F0,INK
D=lambda **k:k
BASE=D(m=1.,belly=0.,H=.50,sw=.190,hw=.140,neck=.075,Lu=.285,Ll=.255,Lt=.43,Ls=.40,hk=1.,fk=1.)
INKC=('17112A',)
MI,SWI,HWI=1.36,.205,.122   # Inku's build
def shirt_lines(b):return[]
def build(name,**o):
    if name=='goliath':return folk.machine()
    P=[];side=[]
    if name=='inky':
        b=dict(BASE,m=[MI,.92,1.34,1.80,2.35][o.get('stage',0)],H=.43,sw=[SWI,.150,.186,.224,.268][o.get('stage',0)],hw=[HWI,.112,.120,.128,.138][o.get('stage',0)],neck=.055,Lu=.225,Ll=.215,Lt=.325,Ls=.305,hk=1.12,fk=1.08);sk=('EAE6F8','A399CC');sh=o.get('sh',('D8433F','8E2440'));tr=o.get('tr',('4A4E66','282A44'));P+=[neckp(b,sk,1.5,.058,'inky'),pelvis(b,tr,1.,.046),trunk(b,sh,1.5,.010,.036,.005,neck=-.002)];P+=[neckband(b,sh,.008,.0670,1.2)]
        blt=lambda p:np.maximum(trunkf(b,.0165,None,-1.)(p),np.abs(p[:,2]-.030)-.0135);tf_=trunkf(b,.0165,None,-1.);yb=-next(y for y in np.arange(.30,.02,-.002) if tf_(np.array([[0.,-y,.030]]))[0]<0)
        P+=[Part(blt,(-.27,-.24,.0),(.27,.24,.06),.0045,['hips'],('8A5634','4E2C24'),.9)];P+=[Part(lambda p:np.maximum(bx(p,(0,yb-.002,.030),(.0215,.0065,.0185),.004),-bx(p,(0,yb-.006,.030),(.0125,.012,.0100),.002)),(-.04,yb-.03,.0),(.04,yb+.03,.06),.0028,['hips'],('F2E2B0','B08A48'),.8),Part(lambda p:bx(p,(.004,yb-.005,.030),(.0135,.0035,.0022),.001),(-.03,yb-.03,.0),(.04,yb+.03,.06),.0026,['hips'],('F2E2B0','B08A48'),.5)]
        for x_ in(-.074,.074):yl=-next(y for y in np.arange(.30,.02,-.002) if tf_(np.array([[x_,-y,.030]]))[0]<0);P+=[Part(lambda p,x_=x_,yl=yl:bx(p,(x_,yl-.001,.030),(.0055,.0055,.0185),.002),(x_-.02,yl-.03,.0),(x_+.02,yl+.03,.06),.0030,['hips'],tr,.7)]
        arm=lambda s:[armpart(b,sk,1.5,0),folk.wraps(b,s)] if o.get('bare') else folk.veined(b,s,sk,sh,o['stage']) if o.get('stage') else [armpart(b,sk,1.5,.118),sleeve(b,.142,.062,.072,sh,1.5,.003,s),Part(lambda p:np.maximum(np.hypot(p[:,1],p[:,2])-.031-.0022*np.sin(p[:,0]*210),np.abs(p[:,0]-(b['Lu']+b['Ll']-.030))-.032),(b['Lu']+.10,-.05,-.05),(b['Lu']+b['Ll']+.01,.05,.05),.0045,['ua','fa'],('F6F2EA','B8AEC8'),.9,w=two(0,b['Lu'],.03))];leg=lambda s:[legpart(b,tr,1.5,(.080,.069,.064),.965,.006,s)];ft=shoe(1.12,[('F0EDF8','A69EC4'),('D8433F','8E2440')],1.1);hs=sk
        R=.232;hd=[Part(lambda p:np.linalg.norm(p-A(0,0,R*.96),axis=1)-R,(-R-.02,-R-.02,-.03),(R+.02,R+.02,2*R+.02),.0105,['head'],sk,1.5,face='inky',gloss=1.)];b['R']=R;b['vein']=[0,0,.34,.62,1.][o.get('stage',0)];b['flow']=o.get('flow',0)
    elif name=='crane':
        b=dict(BASE,m=.98,H=.535,sw=.200,hw=.128,neck=.069,Lu=.305,Ll=.270,Lt=.455,Ls=.43,hk=1.03,q=D(long=1.06,chin=1.0,nose=1.18,jaw=1.0,look='crane',iris='3E8FB0',iris2='A8E4F0',tache=1,old=1,bw=1.35,brow='B09A74',es=.98,tilt=1.6));sk=('DBA37C','A2624E');co=('6B3FAC','3C1E6E');wh=('F6F2FF','B4AAD2');P+=[neckp(b,sk,.9,.040),pelvis(b,('2E2A44','191630'),.9),trunk(b,co,1.,.020,-.06,.004,neck=.004,face='crane'),coatskirt(b,co,1.)]
        P+=[collar(b,wh,.020,.86)]
        arm=lambda s:[sleeve(b,b['Lu']+b['Ll']-.030,.058,.047,co,1.,.005,s),Part(lambda p:np.maximum(np.hypot(p[:,1],p[:,2])-.037,np.abs(p[:,0]-(b['Lu']+b['Ll']-.022))-.018),(b['Lu']+.15,-.05,-.05),(b['Lu']+b['Ll']+.01,.05,.05),.0045,['ua','fa'],wh,.9,w=two(0,b['Lu'],.03))];leg=lambda s:[legpart(b,('3A3458','201B3C'),1.,(.084,.060,.056),.985,.005,s)];ft=shoe(1.05,[('2C2440','151024'),('15101F','0C0814')],.9);hs=sk;hd=human(b,sk,('F6EFDC','C2AE8C'),'wave')
    elif name=='quill':
        b=dict(BASE,m=.94,H=.50,sw=.178,hw=.140,belly=.055,neck=.050,Lu=.280,Ll=.250,Lt=.41,Ls=.39,q=D(nose=1.38,jaw=.93,chin=.92,look='quill',gl=('2C2240','17112A'),long=1.05,old=2,bag=.6,bw=1.5,brow='62607A',es=.98,iris='5A4630',iris2='A88A5A'));sk=('CC9470','8E5442');ju=('8A7240','544424');P+=[neckp(b,sk,.9,.042),pelvis(b,('54506A','2E2B46'),.9),trunk(b,ju,1.,.016,-.085,.006,neck=-.002,face='quill')]
        P+=[collar(b,('F6F2FF','B4AAD2'),.016,.84,.85)]
        arm=lambda s:[sleeve(b,b['Lu']+b['Ll']-.018,.057,.050,ju,1.,.007,s),Part(lambda p:np.maximum(np.hypot(p[:,1],p[:,2])-.043-.002*np.sin(np.arctan2(p[:,1],p[:,2])*16),np.abs(p[:,0]-(b['Lu']+b['Ll']-.022))-.020),(b['Lu']+.15,-.06,-.06),(b['Lu']+b['Ll']+.01,.06,.06),.0045,['ua','fa'],('5E4A2C','3A2C1A'),.9,w=two(0,b['Lu'],.03))];leg=lambda s:[legpart(b,('54506A','2E2B46'),1.,(.092,.070,.066),.985,.006,s)];ft=shoe(1.02,[('6A4430','3A2220'),('2A2030','151020')],.9);hs=sk;hd=human(b,sk,('9A98A6','62607A'),'tufts')
    elif name in PEOPLE:
        o_=PEOPLE[name];b=dict(BASE,**o_['b'],q=dict(o_['q'],look=name));sk=SKN[o_['sk']];c=o_['top'];P+=[neckp(b,sk,.9,dict(pip=.030,nan=.039,tobi=.042,bex=.0345,rocco=.060,lena=.0345).get(name,o_.get('nr',.040))),pelvis(b,o_['tr'],.9),trunk(b,c,1.,o_.get('tg',.015),-.085 if name!='pip' else -.05,.005,face=o_['chest'])];b['cq']=o_['c']
        P+=[collar(b,dict(zip=c,guard=('AFC2E6','6A7AB4'),blazer=('F6F2FF','B4AAD2'))[o_['chest']],.015,dict(rocco=1.14,lena=.80,tobi=.86).get(name,.86))] if o_['chest'] in('zip','guard','blazer') else [neckband(b,dict(cardi=('F6E9D2','B8A0A8'),tee=c,dung=('E2604A','98304A'),apron=c,vcoat=('2A2236','15101F'),singlet=sk,number=c,hoodie=o_.get('hood',('C86A2C','7E3A2E')),dino=o_.get('hood'),varsity=o_['c'] and ('F6F0E4','B4A8C4'),biker=c,robe=('F2C14E','A8702A'))[o_['chest']],.015,.0690)]
        b['cq']=dict(o_['c'],sk=sk)
        if o_.get('long'):P.append(coatskirt(b,c,1.))
        if o_.get('fur'):P.append(folk.furcollar(b,o_['fur']))
        if o_.get('belt'):P+=folk.champbelt(b)
        w=b['m']**.6;arm=lambda s:([armpart(b,sk,.9,0)]+([folk.wraps(b,s)] if o_.get('wrap') else [])) if o_.get('bare') else ([armpart(b,sk,.9,.120),sleeve(b,.150,.060*w,.066*w,c,1.,.004,s)] if o_.get('short') else [sleeve(b,b['Lu']+b['Ll']-.02,.059*w,.045*w,o_.get('slv') or (('E2604A','98304A') if name=='pip' else c),1.,.006,s)]);k=.80 if name=='pip' else .84 if o_.get('sm') else w;leg=lambda s:[legpart(b,o_['tr'],1.,(.090*k,.068*k,.062*k),.98,.006,s)];ft=shoe(1.03,o_['shoe'],.95);hs=sk;hd=human(b,sk,o_['hr'],o_['hair'])
    else:
        i=o['i'];r=np.random.default_rng(700+i);SK=[('F2C8A8','BE8672'),('DBA37C','A2624E'),('9C6648','62382E'),('6E4434','40241F'),('F6D6BC','C8947E')];HR=[('30283E','171226'),('6A3E2A','3A2018'),('CC7C34','864020'),('EACB74','AC8038'),('9A98A6','62607A')];C=[('3E8F8A','205458'),('E2604A','98304A'),('F0A63C','AC6428'),('4A6AB8','283A74'),('8A5AB0','523074'),('E8E2F2','A297C4'),('5E9A56','345C40')]
        kind=['messy','slant','curls','long','buzz','slick','hightop','wave'][i%8];sk=SK[(i*3)%5];b=dict(BASE,m=r.uniform(.9,1.22),belly=[0,.02,.0,.07][i%4],H=r.uniform(.47,.52),sw=r.uniform(.172,.205),hw=r.uniform(.128,.15),Lu=.28,Ll=.25,Lt=r.uniform(.39,.44),Ls=.39,q=D(long=r.uniform(.97,1.06),nose=r.uniform(.82,1.2),jaw=r.uniform(.88,1.08),chin=r.uniform(.8,1.1),fat=[0,.2,0,1][i%4],look='x%d'%i,gl=('2C2240','17112A') if i%5==2 else None,es=r.uniform(.95,1.15),bw=r.uniform(.8,1.4),lash=i%8 in(1,3),iris=['5A3A22','3E7FA8','4E8A4E','6A5AA0'][i%4],iris2=['A8743E','A8DCF0','A8DC8A','C0B0F0'][i%4],stub='5A4050' if i%8==4 else None));c=C[(i*4)%7];c2=C[(i*4+2)%7];tr=[('3E4468','20244A'),('6E5444','3E2A2C'),('2E3452','181C34'),('84849A','505072')][i%4]
        P+=[neckp(b,sk,.9,.040),pelvis(b,tr,.9),trunk(b,c,1.,.013,-.085,.006),neckband(b,c)];short=i%3==0
        arm=lambda s:([armpart(b,sk,.9,.136),sleeve(b,.16,.062,.066,c,1.,.004,s)] if short else [sleeve(b,b['Lu']+b['Ll']-.02,.060,.046,c,1.,.006,s)]);leg=lambda s:[legpart(b,tr,1.,(.088,.066,.060),.98,.006,s)];ft=shoe(1.02,[[('F0EDF8','A69EC4'),('3A2C38','1E1626')][i%2],('F0EDF8','A69EC4')],.9);hs=sk
        hc=HR[(i*2+1)%5];hd=human(b,sk,hc,kind)
    for z_ in P:
        if name!='inky' and z_.bones in(['chest'],['hips','chest']):z_.push=.016
    b.update(q=b.get('q'),sk=sk,body=P,arm=[arm(0),arm(2)],leg=[leg(0),leg(1.5)],foot=ft,head=hd,hs=hs,name=name,line=1.2 if name=='inky' else 1.);return b
from folk import collar,neckband,canvas,grab,human,facetex as humantex,chestpaint,PEOPLE,SKN
import folk
def inkytex(f,R,vein=0,flow=0):
    from rig import inkyhead,Pen
    S,c=canvas(900,900,-1.,-1.,1.);p=Pen();inkyhead(p,(0,0),1.,0,0,0,f,[(0,-1),(0,-1.1),(0,-1.2)]);p.P[-1]['f'](c);folk.headveins(c,vein,flow);return grab(S),(-R,-.04*R,1.96*R,.02)
def chest(kind,H,neck):   # head-on painting for the trunk; z=0 hips
    x0,z0,z1=-.30,-.14,H+.10;S,c=canvas(1000,int(1000*(z1-z0)/.6),x0,z0,z1);n=-(H*.955)
    if kind=='crane':
        c.drawPath(poly([(-.085,n-.07),(.085,n-.07),(.052,n+.10),(.012,n+.215),(-.012,n+.215),(-.052,n+.10)]),fillp('F6F2FF'));t=poly([(-.017,n-.010),(.017,n-.010),(.011,n+.020),(.022,n+.165),(0,n+.200),(-.022,n+.165),(-.011,n+.020)]);c.drawPath(t,fillp('E2364C'));c.drawPath(poly([(.002,n+.02),(.011,n+.020),(.022,n+.165),(0,n+.200)]),fillp('9A1F40'));c.drawPath(t,strk(INK,.0036))
        for s in(-1,1):
            q=poly([(s*.066,n-.06),(s*.118,n+.012),(s*.104,n+.080),(s*.120,n+.094),(s*.050,n+.205),(s*.006,n+.262),(s*.022,n+.180),(s*.048,n+.085)]);c.drawPath(q,fillp('F0B93E'));c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawPath(poly([(s*.03,n+.10),(s*.060,n+.10),(s*.02,n+.27),(s*.0,n+.27)]),fillp('B07A24'));c.restore();c.drawPath(q,strk(INK,.0042));c.drawLine(s*.150,n+.335,s*.085,n+.350,strk(INK,.0045))
        c.drawPath(spline([(0,n+.255),(.006,n+.40),(.004,n+.62)],False),strk(INK,.0045))
        for j in range(3):
            y=n+.300+.062*j
            for s in(-1,1):c.drawPath(ell(s*.040,y,.0098,.0098),fillp('F0B93E'));c.drawPath(ell(s*.040,y,.0098,.0098),strk(INK,.0032));c.drawPath(ell(s*.040-.003,y-.003,.003,.003),fillp('FFFFFF'))
        c.drawPath(poly([(.090,n+.115),(.128,n+.125),(.112,n+.098)]),fillp('F6F2FF'));c.drawPath(poly([(.090,n+.115),(.128,n+.125),(.112,n+.098)]),strk(INK,.0032))
    if kind=='quill':
        for r,cc in((.150,'D8AE50'),(.186,'4E6A44'),(.222,'D8AE50')):c.drawPath(spline([(x,n+r+.012*(1 if i%2 else -1)) for i,x in enumerate(np.linspace(-.27,.27,28))],False,.05),strk(cc,.0125))
        for x in np.linspace(-.18,.18,25):c.drawLine(x,.050,x*1.01,.082,strk('544424',.0032))
        c.drawLine(-.25,.048,.25,.048,strk(INK,.003))
    return grab(S),(x0,z0,z1,.0)
