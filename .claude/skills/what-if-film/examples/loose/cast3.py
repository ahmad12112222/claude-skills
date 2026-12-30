"""Who they are: sizes, clothes, faces."""
from sculpt import *
import skia,math
from rig import fillp,strk,spline,taper,resamp,ell,poly,col,F0,INK
D=lambda **k:k
BASE=D(m=1.,belly=0.,H=.50,sw=.190,hw=.140,neck=.075,Lu=.285,Ll=.255,Lt=.43,Ls=.40,hk=1.,fk=1.)
INKC=('17112A',)
def shirt_lines(b):return[]
def build(name,**o):
    P=[];side=[]
    if name=='inky':
        b=dict(BASE,m=1.36,H=.43,sw=.205,hw=.122,neck=.055,Lu=.225,Ll=.215,Lt=.325,Ls=.305,hk=1.12,fk=1.08);sk=('EAE6F8','A399CC');sh=('D8433F','8E2440');tr=('4A4E66','282A44');P+=[neckp(b,sk,1.5,.058),pelvis(b,tr,1.),trunk(b,sh,1.5,.008,-.060,.006,neck=-.002)]
        blt=lambda p:np.maximum(trunkf(b,.020,None,-1.)(p),np.abs(p[:,2]+.078)-.016);P+=[Part(blt,(-.27,-.24,-.11),(.27,.24,-.04),.0070,['hips'],('E8B03C','A8702A'),1.)];P+=[Part(lambda p:bx(p,(0,-.138,-.078),(.026,.010,.021),.005),(-.04,-.17,-.11),(.04,-.10,-.04),.004,['hips'],('F2F0FA','A8A2C4'),1.)]
        arm=lambda s:[armpart(b,sk,1.5,.118),sleeve(b,.142,.062,.072,sh,1.5,.003,s),Part(lambda p:np.maximum(np.hypot(p[:,1],p[:,2])-.031-.0022*np.sin(p[:,0]*210),np.abs(p[:,0]-(b['Lu']+b['Ll']-.030))-.032),(b['Lu']+.10,-.05,-.05),(b['Lu']+b['Ll']+.01,.05,.05),.0045,['ua','fa'],('F6F2EA','B8AEC8'),.9,w=two(0,b['Lu'],.03))];leg=lambda s:[legpart(b,tr,1.5,(.080,.069,.064),.965,.006,s)];ft=shoe(1.12,[('F0EDF8','A69EC4'),('D8433F','8E2440')],1.1);hs=sk
        R=.232;hd=[Part(lambda p:np.linalg.norm(p-A(0,0,R*.96),axis=1)-R,(-R-.02,-R-.02,-.03),(R+.02,R+.02,2*R+.02),.0105,['head'],sk,1.5,face='inky',gloss=1.)];b['R']=R
    elif name=='crane':
        b=dict(BASE,m=.98,H=.535,sw=.200,hw=.128,neck=.085,Lu=.305,Ll=.270,Lt=.455,Ls=.43,hk=1.03,q=D(long=1.06,chin=1.05,nose=1.12,jaw=1.02,look='crane'));sk=('DBA37C','A2624E');co=('6B3FAC','3C1E6E');wh=('F6F2FF','B4AAD2');P+=[neckp(b,sk,.9,.050),pelvis(b,('2E2A44','191630'),.9),trunk(b,co,1.,.020,-.06,.004,neck=.004,face='crane'),coatskirt(b,co,1.)]
        P+=[Part(lambda p:np.maximum(np.maximum(np.abs(U(.02,cone(p,(0,.012,b['H']*.95),(0,-.002,b['H']+.075),.074,.066))-0)-.006,np.abs(p[:,2]-b['H']-.012+.45*p[:,1])-.036),-(np.abs(p[:,0])-.012+ (p[:,1]>-.02)*1. )),(-.12,-.13,b['H']-.09),(.12,.12,b['H']+.10),.0030,['chest'],wh,.9)]
        arm=lambda s:[sleeve(b,b['Lu']+b['Ll']-.030,.058,.047,co,1.,.005,s),Part(lambda p:np.maximum(np.hypot(p[:,1],p[:,2])-.037,np.abs(p[:,0]-(b['Lu']+b['Ll']-.022))-.018),(b['Lu']+.15,-.05,-.05),(b['Lu']+b['Ll']+.01,.05,.05),.0045,['ua','fa'],wh,.9,w=two(0,b['Lu'],.03))];leg=lambda s:[legpart(b,('3A3458','201B3C'),1.,(.084,.060,.056),.985,.005,s)];ft=shoe(1.05,[('2C2440','151024'),('15101F','0C0814')],.9);hs=sk;hd=human(b,sk,('F6EFDC','C2AE8C'),'swept',tache=1)
    elif name=='quill':
        b=dict(BASE,m=.94,H=.50,sw=.178,hw=.140,belly=.055,neck=.070,Lu=.280,Ll=.250,Lt=.41,Ls=.39,q=D(nose=1.25,jaw=.97,look='quill',gl=1,long=1.02));sk=('CC9470','8E5442');ju=('8A7240','544424');P+=[neckp(b,sk,.9,.049),pelvis(b,('54506A','2E2B46'),.9),trunk(b,ju,1.,.016,-.085,.006,neck=-.002,face='quill')]
        P+=[Part(lambda p:np.maximum(np.maximum(np.abs(cone(p,(0,.012,b['H']*.95),(0,-.002,b['H']+.07),.070,.060))-.006,np.abs(p[:,2]-b['H']-.006+.5*p[:,1])-.026),-(np.abs(p[:,0])-.010+(p[:,1]>-.02)*1.)),(-.12,-.13,b['H']-.09),(.12,.12,b['H']+.10),.0030,['chest'],('F6F2FF','B4AAD2'),.9)]
        arm=lambda s:[sleeve(b,b['Lu']+b['Ll']-.018,.057,.050,ju,1.,.007,s),Part(lambda p:np.maximum(np.hypot(p[:,1],p[:,2])-.043-.002*np.sin(np.arctan2(p[:,1],p[:,2])*16),np.abs(p[:,0]-(b['Lu']+b['Ll']-.022))-.020),(b['Lu']+.15,-.06,-.06),(b['Lu']+b['Ll']+.01,.06,.06),.0045,['ua','fa'],('5E4A2C','3A2C1A'),.9,w=two(0,b['Lu'],.03))];leg=lambda s:[legpart(b,('54506A','2E2B46'),1.,(.092,.070,.066),.985,.006,s)];ft=shoe(1.02,[('6A4430','3A2220'),('2A2030','151020')],.9);hs=sk;hd=human(b,sk,('9A98A6','62607A'),'tufts')
    else:
        i=o['i'];r=np.random.default_rng(700+i);SK=[('F2C8A8','BE8672'),('DBA37C','A2624E'),('9C6648','62382E'),('6E4434','40241F'),('F6D6BC','C8947E')];HR=[('30283E','171226'),('6A3E2A','3A2018'),('CC7C34','864020'),('EACB74','AC8038'),('9A98A6','62607A')];C=[('3E8F8A','205458'),('E2604A','98304A'),('F0A63C','AC6428'),('4A6AB8','283A74'),('8A5AB0','523074'),('E8E2F2','A297C4'),('5E9A56','345C40')]
        kind=['short','bob','afro','bun','crop','cap','beanie','pony'][i%8];sk=SK[(i*3)%5];b=dict(BASE,m=r.uniform(.9,1.22),belly=[0,.02,.0,.07][i%4],H=r.uniform(.47,.52),sw=r.uniform(.172,.205),hw=r.uniform(.128,.15),Lu=.28,Ll=.25,Lt=r.uniform(.39,.44),Ls=.39,q=D(long=r.uniform(.97,1.06),nose=r.uniform(.82,1.2),jaw=r.uniform(.88,1.08),chin=r.uniform(.8,1.1),fat=[0,.2,0,1][i%4],look='x%d'%i,gl=i%5==2));c=C[(i*4)%7];c2=C[(i*4+2)%7];tr=[('3E4468','20244A'),('6E5444','3E2A2C'),('2E3452','181C34'),('84849A','505072')][i%4]
        P+=[neckp(b,sk,.9,.050),pelvis(b,tr,.9),trunk(b,c,1.,.013,-.085,.006)];short=i%3==0
        arm=lambda s:([armpart(b,sk,.9,.136),sleeve(b,.16,.062,.066,c,1.,.004,s)] if short else [sleeve(b,b['Lu']+b['Ll']-.02,.060,.046,c,1.,.006,s)]);leg=lambda s:[legpart(b,tr,1.,(.088,.066,.060),.98,.006,s)];ft=shoe(1.02,[[('F0EDF8','A69EC4'),('3A2C38','1E1626')][i%2],('F0EDF8','A69EC4')],.9);hs=sk
        hc=HR[(i*2+1)%5];hd=human(b,sk,hc,'crop' if kind in('cap','beanie') else kind,beard=i%8==5,hat=(kind,c2) if kind in('cap','beanie') else None)
    b.update(q=b.get('q'),sk=sk,body=P,arm=[arm(0),arm(2)],leg=[leg(0),leg(1.5)],foot=ft,head=hd,hs=hs,name=name,line=1.2 if name=='inky' else 1.);return b
def hairlines(kind,l):
    if kind in('crop','afro','tufts'):return ()
    o=(0,.022,.160*l);R=[]
    for a in(-62,-38,-14,12,36,60):
        a=np.radians(a);R.append(([(o,(np.sin(a)*(.9+.12*np.sin(q*2)),-np.cos(q),np.sin(q)*np.cos(a)+.10)) for q in np.radians(np.linspace(38,150,8))],.75))
    if kind in('swept','bob'):R+=[([(o,(s*1.,-np.cos(q)*.8,np.sin(q)*.55-.12)) for q in np.radians(np.linspace(70,150,5))],.7) for s in(-1,1)]
    return R
def human(b,sk,hr,kind,tache=0,beard=0,hat=None):
    q=b['q'];l=q.get('long',1.);H=[Part(headf(q),(-.11,-.145,-.02),(.11,.13,.26*l),.0042,['head'],sk,.9,face='human')];H.append(Part(hairs(kind,l),(-.15,-.16,-.02),(.15,.24,.31*l),.0048,['head'],hr,1.1,hairlines(kind,l)));H[-1].st=.012
    from sculpt import tache as tf,beard as bf
    if tache:H.append(Part(tf(l),(-.06,-.125,.04),(.06,-.06,.085*l),.0024,['head'],hr,.6))
    if beard:H.append(Part(bf(q,l),(-.10,-.13,-.07),(.10,.03,.14),.0045,['head'],hr,.8))
    if q.get('gl'):H.append(Part(glasses(l),(-.10,-.12,.08),(.10,.03,.155*l),.0021,['head'],('2C2240','17112A'),.35))
    if hat:H.append(Part(hairs(hat[0],l),(-.12,-.20,.10),(.12,.15,.31*l),.0050,['head'],hat[1],.9))
    q.update(sk=sk,hr=hr);b['tq']=q;return H

# ------------------------------------------------------------------ painted faces and clothes, laid on from the front
def canvas(w,h,x0,z0,z1):
    S=skia.Surface(w,h);c=S.getCanvas();c.clear(skia.Color4f(0,0,0,0));k=w/(-2*x0);c.scale(k,k);c.translate(-x0,z1);return S,c
def grab(S):return S.toarray(alphaType=skia.kPremul_AlphaType,colorType=skia.kRGBA_8888_ColorType).copy()
def inkytex(f,R):
    from rig import inkyhead,Pen
    S,c=canvas(900,900,-1.,-1.,1.);p=Pen();inkyhead(p,(0,0),1.,0,0,0,f,[(0,-1),(0,-1.1),(0,-1.2)]);p.P[-1]['f'](c);return grab(S),(-R,-.04*R,1.96*R,.02)
IR=['5A3A22','3E7FA8','4E8A4E','6A5AA0']
def humantex(q,f):
    l=q.get('long',1.);S,c=canvas(800,1040,-.10,-.02,.24);sd=q['sk'][1];nm=q['look'];k=sum(map(ord,nm));lo='2A1428';old=nm in('crane','quill');ir={'crane':'3E8FB0','quill':'5A4630'}.get(nm,IR[k%4]);br=q['hr'][1] if nm!='crane' else '9C8054';ez=-.1155*l;L=lambda P,w,a=1.,cl=lo:c.drawPath(taper(resamp(P,18),[w*.35,w,w,w*.3]),fillp(cl,a))
    for s in(-1,1):
        X=lambda x:s*x
        c.drawPath(spline([(X(.012),ez-.004),(X(.024),ez-.013),(X(.046),ez-.012),(X(.054),ez+.002),(X(.045),ez+.015),(X(.022),ez+.015)],True,.9),fillp(sd,.42))
        c.drawPath(spline([(X(.062),-.092*l),(X(.050),-.074*l),(X(.043),-.050*l),(X(.056),-.040*l),(X(.070),-.062*l)],True,.8),fillp(sd,.40))
        op=.0098*(1-max(-.4,f['lid']));ey=ez+.001
        if f['shut']>.5 or f['lid']>.82:u=-.006 if f['shut']>.5 else .004;L([(X(.0165),ey),(X(.031),ey+u),(X(.0465),ey-.001)],.0021)
        else:
            e=spline([(X(.0160),ey+.0022),(X(.0235),ey-op*.92),(X(.0335),ey-op),(X(.0430),ey-op*.55),(X(.0470),ey-.0010),(X(.0400),ey+.0052),(X(.0270),ey+.0058)],True,.85);c.drawPath(e,fillp('FAF6F2'));c.save();c.clipPath(e,skia.ClipOp.kIntersect,True);x=X(.0312)+.0062*f['ex'];y=ey-.0018+.005*f['ey'];c.drawPath(ell(x,y,.0074,.0078),fillp(ir));c.drawPath(ell(x,y,.0074,.0078),strk(INK,.0014));c.drawPath(ell(x,y,.0036,.0038),fillp(INK));c.drawPath(ell(x-.0026,y-.0030,.0021,.0022),fillp('FFFFFF'));c.drawPath(spline([(X(.012),ey-.014),(X(.05),ey-.014),(X(.05),ey-op*.3),(X(.033),ey-op+.0030),(X(.018),ey-op*.5)],True,.5),fillp('4A3A6A',.35));c.restore()
            L([(X(.0145),ey+.0030),(X(.0235),ey-op*.92-.0006),(X(.0335),ey-op-.0008),(X(.0435),ey-op*.6),(X(.0505),ey-.0014)],.0023);L([(X(.024),ey+.0066),(X(.033),ey+.0070),(X(.041),ey+.0056)],.0008,.8);L([(X(.019),ey-op-.0035),(X(.031),ey-op-.0060),(X(.043),ey-op-.0030)],.0009,.75)
        if old:L([(X(.0545),ey-.003),(X(.0630),ey-.007)],.0009,.7);L([(X(.0550),ey+.001),(X(.0640),ey+.002)],.0009,.7);L([(X(.020),ey+.0125),(X(.030),ey+.0150),(X(.040),ey+.0125)],.0010,.7)
        by=ez-.0185-.0070*f['by'];a=math.tan(math.radians(f['ba']))*.017;bw=q.get('bw',1.2 if nm=='crane' else 1.);c.drawPath(taper(resamp([(X(.0125),by+.0025+a),(X(.0290),by-.0040),(X(.0420),by-.0030-a*.5),(X(.0545),by+.0035-a)],18),[.0027*bw,.0042*bw,.0032*bw,.0007]),fillp(br))
        c.drawPath(ell(X(.0082),-.0755*l,.0036,.0017,s*18),fillp(lo,.9));L([(X(.0175),-.092*l),(X(.0205),-.083*l),(X(.0170),-.0755*l)],.0010,.75)
        mc,mo=f['mc'],f['mo'];L([(X(.0225),-.083*l),(X(.0330+.003*mc),-.066*l),(X(.0350+.004*mc),-.050*l+.004*mo)],.0015 if old else .0009,.85 if old else .45)
    L([(-.004,-.119*l),(-.0065,-.100*l),(-.010,-.0855*l)],.0009,.55)
    if old:
        for j in range(3):L([(-.030+.004*j,-.166*l-.0085*j),(0,-.163*l-.0085*j),(.032-.003*j,-.167*l-.0085*j)],.0010,.6)
        L([(-.004,-.127*l),(-.005,-.138*l)],.0012,.7);L([(.005,-.127*l),(.0055,-.137*l)],.0012,.7)
    mw,my=.0245*f['mw'],-.0490*l
    if mo<.12:
        L([(-mw,my-.0050*mc),(-mw*.4,my+.0012*mc),(0,my+.0022*mc),(mw*.4,my+.0012*mc),(mw,my-.0050*mc)],.0017);c.drawPath(spline([(-mw*.7,my+.0015),(0,my+.0030),(mw*.7,my+.0015),(mw*.45,my+.0085),(-mw*.45,my+.0085)],True,.8),fillp(q.get('lip',sd),.45));L([(-mw*.4,my+.0115),(mw*.4,my+.0115)],.0009,.6)
    else:
        h=.0220*mo;m=spline([(-mw,my-.0050*mc),(-mw*.35,my-.0045+.0015*mc),(mw*.35,my-.0045+.0015*mc),(mw,my-.0050*mc),(mw*.62,my+h*.78),(0,my+h),(-mw*.62,my+h*.78)],True,.85);c.drawPath(m,fillp('3E1024'));c.save();c.clipPath(m,skia.ClipOp.kIntersect,True);c.drawPath(ell(0,my+h*1.05,mw*.62,h*.42),fillp('D4566A'))
        if f['teeth']>.4:c.drawRect(skia.Rect.MakeLTRB(-mw,my-.02,mw,my+min(.0062,h*.30)),fillp('FFFDF6'))
        c.restore();c.drawPath(m,strk(INK,.0019));L([(-mw*.5,my+h+.0065),(mw*.5,my+h+.0065)],.0010,.6)
    return grab(S),(-.10,-.02,.24,.02)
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
