"""Side characters: clean sculpted heads, big acting eyes, separate brows, chunky hair. All our own designs."""
from sculpt import *
import skia,math
from rig import fillp,strk,spline,taper,resamp,ell,poly,INK
import people as _P
D=lambda **k:k
def canvas(w,h,x0,z0,z1):
    S=skia.Surface(w,h);c=S.getCanvas();c.clear(skia.Color4f(0,0,0,0));k=w/(-2*x0);c.scale(k,k);c.translate(-x0,z1);return S,c
def grab(S):return S.toarray(alphaType=skia.kPremul_AlphaType,colorType=skia.kRGBA_8888_ColorType).copy()
# ---------------------------------------------------------------- what a face can do.  a-fields make the two sides differ
_P.HF.update(by=0.,bya=0.,ba=0.,baa=0.,lid=.12,lida=0.,sq=0.,mo=0.,mw=1.,mc=0.,mx=0.,ex=0.,ey=0.,ir=1.,teeth=0.,grit=0.,shut=0.,wink=0.,tear=0.,sweat=0.,blush=0.,bag=0.,crow=0.)
_P.HFACES.clear();_P.HFACES.update(calm=D(),smile=D(mc=1.,sq=.45,by=.25,blush=.5,mw=1.1),laugh=D(mc=1.,mo=1.,teeth=1,shut=1.,by=.8,blush=.7,mw=1.15,crow=1.),smirk=D(lid=.38,lida=.10,mc=.7,mx=1.,by=.1,bya=.7,ba=5,sq=.25),proud=D(lid=.62,mc=.8,by=.7,sq=.2,mw=1.05),greedy=D(mc=1.1,mo=.45,teeth=1,by=.2,ba=13,sq=.5,mw=1.25,ir=.85,crow=1.),
 sus=D(lid=.50,sq=.45,ex=.9,by=-.25,bya=.9,ba=6,mc=-.35,mx=-.6,mw=.8),stern=D(ba=15,by=-.55,mc=-.6,lid=.28,sq=.25),angry=D(ba=25,by=-.8,mo=.42,grit=1.,lid=.16,sq=.40,mw=1.2,mc=-.7,ir=.82),shout=D(ba=24,by=-.5,mo=1.25,teeth=1,lid=.02,sq=.25,mw=1.15,mc=-.5,ir=.75),
 shock=D(by=1.5,lid=-.38,mo=.85,mw=.66,ir=.62,ba=-3),scared=D(by=1.2,ba=-17,lid=-.32,mo=.35,grit=1.,mw=1.05,mc=-.6,ir=.58,sweat=1.),worry=D(ba=-17,by=.55,mc=-.7,mw=.85,sweat=.8,lid=.05),sad=D(ba=-21,by=.35,mc=-1.,lid=.42,ey=.5,mw=.85),cry=D(ba=-24,by=.5,mc=-1.1,mo=.55,teeth=1,lid=.30,sq=.6,tear=1.,mw=1.05,blush=.7),
 disgust=D(ba=13,baa=10,by=-.3,bya=.6,lid=.42,lida=.22,sq=.65,mc=-1.,mx=.9,mw=.95),tired=D(lid=.60,ba=-7,by=-.15,mc=-.35,bag=1.,ey=.2),think=D(ex=.8,ey=-.9,by=.4,bya=-.9,ba=4,mc=-.15,mx=.9,mw=.62,lid=.08))
_P.HV.clear();_P.HV.update(E=D(mo=.42,teeth=1,mw=1.15,grit=0.),A=D(mo=.95,teeth=1,mw=1.,grit=0.),O=D(mo=.72,mw=.60,teeth=0,grit=0.),M=D(mo=0.,mw=.88,grit=0.))
# ---------------------------------------------------------------- heads
def headf(q):   # smooth planes only, so the shadow is one clean edge
    j,ch,l,ns,fat,ck=q.get('jaw',1.),q.get('chin',1.),q.get('long',1.),q.get('nose',1.),q.get('fat',0.),q.get('cheek',0.)
    def f(p):
        o=U(.040,elp(p,(0,.020,.158*l),(.0775,.095,.081)),elp(p,(0,-.026,.092*l),(.0635+fat*.012,.063,.080)));ja=U(.026,*[cone(p,(s*.050*j,.010,.066*l),(s*.019*ch,-.064,.017),.0215+fat*.010,.0175+fat*.006) for s in(-1,1)]);o=smin(o,ja,.034)
        if fat:o=smin(o,elp(p,(0,-.020,.002),(.055,.050,.030*fat+.001)),.03)
        if ck:o=U(.030,o,*[elp(p,(s*.040,-.052,.066*l),(.026,.024,.022)) for s in(-1,1)])
        o=smin(o,cone(p,(0,-.080,.116*l),(0,-.104-.012*ns,.072*l),.0050,.0092*ns),.010);o=smin(o,elp(p,(0,-.100-.010*ns,.0690*l),(.0145*ns,.0110,.0078)),.007)
        for s in(-1,1):o=smin(o,ear(p,s,l),.005)
        return o
    return f
def skull(l,az,el,k=1.):a,e=np.radians(az),np.radians(el);return(.080*k*np.sin(a)*np.cos(e),.020-.097*k*np.cos(a)*np.cos(e),(.158+.083*k*np.sin(e))*l)
def cap(p,g,l,hl=.186,back=.052):y=p[:,1];z=np.interp(y,[-.10,-.055,-.012,.020,.045,.10],[hl,hl-.006,.150,.122,back+.01,back])*l;return np.maximum(elp(p,(0,.020,.158*l),(.0775+g,.095+g,.083+g)),z-p[:,2])
def hair(kind,l=1.):
    S=lambda az,el,k=1.:skull(l,az,el,k);K=[];w=np.linspace
    if kind=='wave':   # tall, brushed back, with one lock loose
        for i,a in enumerate(w(-62,62,8)):K.append(([S(a-10,29,1.02),S(a-6,46,1.23+.03*(i%2)),S(a*.9+8,72,1.27+.035*(i%2)),S(180-a,62,1.24),S(180-a,14,1.12)],[.009,.0195+.002*(i%2),.0205,.018,.002]))
        for s in(-1,1):K+=[([S(s*68,20,1.02),S(s*92,16,1.18),S(s*122,6,1.20),S(s*146,-20,1.08)],[.006,.016,.016,.002]),([S(s*74,4,1.01),S(s*98,-2,1.12),S(s*124,-16,1.13),S(s*146,-40,1.04)],[.004,.012,.013,.002])]
        b=(.008,)
    elif kind=='tufts':
        for s in(-1,1):
            for i in range(6):K.append(([S(s*(84+13*i),6-3*i,1.03),S(s*(86+13*i),12-5*i+6*(i%2),1.26),S(s*(92+13*i),6-9*i+10*(i%2),1.46+.06*(i%2))],[.013,.0155,.002]))
        K+=[([(x*.5,-.012,.232*l),(x*1.1+.004,-.020,.258*l),(x*2.1+.014,-.010,.272*l+.004*j)],[.0030,.0042,.0010]) for j,x in enumerate((-.012,-.002,.009))];f0=lambda p:np.maximum(cap(p,.004,l),p[:,2]-.128*l);return lambda p:U(.003,f0(p),*[loop(p,*k) for k in K])
    elif kind=='curls':
        n=74;i=np.arange(n)+.5;el=np.degrees(np.arcsin(1-1.32*i/n));az=(i*137.508)%360-180;C=[S(a,e,1.10+.05*((j*7)%3)) for j,(a,e) in enumerate(zip(az,el)) if e>-34 and not(abs(a)<62 and e<30)];C=np.array(C,np.float32);return lambda p:U(.0025,cap(p,.012,l),*[np.linalg.norm(p-c,axis=1)-.0205 for c in C])
    elif kind=='hightop':
        n=70;i=np.arange(n)+.5;r=np.sqrt(i/n);t=i*2.399;C=np.array([(.066*a*np.cos(b),.016+.080*a*np.sin(b),(.274+.012*np.cos(b*2)-.010*a*a)*l) for a,b in zip(r,t)],np.float32);bk=lambda p:bx(p,(0,.016,.236*l),(.077,.090,.044),.030);return lambda p:U(.004,cap(p,.0035,l,.192),bk(p),*[np.linalg.norm(p-c,axis=1)-.0115 for c in C])
    elif kind=='slant':   # blunt fringe, long on one side, shaved on the other
        for a in w(-52,46,8):K.append(([S(a-16,74,1.08),S(a-6,48,1.20),S(a+4,20,1.13)],[.012,.0175,.0085]))
        for i,y in enumerate(w(-.030,.085,6)):K.append(([(.020,y*.5+.01,.246*l),(.088,y,.196*l),(.103,y-.004,.105*l),(.094,y-.018,.004*l+.10*max(0,y))],[.012,.021,.021,.010]))
        for i,a in enumerate(w(100,215,5)):K.append(([S(a,72,1.08),S(a,30,1.17),S(a,-8,1.15)],[.013,.018,.006]))
        b=(.006,)
    elif kind=='puffs':
        for a in w(-58,58,7):K.append(([S(a*.5+6,72,1.06),S(a*.9,46,1.16),S(a*1.06+7,20,1.11)],[.011,.0165,.002]))
        for s in(-1,1):
            for i in range(9):t=i*.7;c=np.array((s*.100,.044,.205*l));K.append(([c,c+(s*(.030+.012*np.cos(t)),.030*np.sin(t),.026*np.cos(t)+.008),c+(s*(.052+.014*np.cos(t*1.7)),.050*np.sin(t),.046*np.cos(t)-.022)],[.016,.0215,.002]))
        b=(.007,)
    elif kind=='long':
        for i,a in enumerate(w(-8,-66,4)):K.append(([S(-16,72,1.05),S(a-12,46,1.18),S(a-30,14,1.19),(-.094,.004+.008*i,.050*l),(-.080-.006*i,.010+.014*i,-.060)],[.010,.0185,.0180,.0165,.002]))
        for i,a in enumerate(w(6,64,5)):K.append(([S(-14,72,1.05),S(a,54,1.20),S(a+24,20,1.21),(.097,.000+.009*i,.050*l),(.084+.004*i,.004+.016*i,-.066)],[.010,.0190,.0190,.0170,.002]))
        for i,x in enumerate(w(-.075,.075,6)):K.append(([(x*.6,.05,.244*l),(x*1.1,.124,.160*l),(x*1.15,.120,.050*l),(x*1.05,.096,-.075-.012*(i%2))],[.014,.022,.022,.003]))
        b=(.007,)
    elif kind=='buzz':return lambda p:cap(p,.0035,l,.184)
    elif kind=='messy':
        for i,a in enumerate(w(-70,70,8)):K.append(([S(a*.6,76,1.05),S(a*.95-8,48,1.24),S(a*1.05+(9 if i%2 else -5),20+7*(i%2),1.18)],[.012,.0190,.0015]))
        for i in range(12):a=70+i*20;K.append(([S(a,60,1.06),S(a,26,1.22),S(a+8,-14+10*(i%2),1.22)],[.012,.0185,.0015]))
        b=(.008,)
    elif kind=='slick':
        for a in w(-60,60,9):K.append(([S(a,28,1.02),S(a*.95,52,1.10),S(a*.8,88,1.13),S(180-a*.8,40,1.10),S(180-a*.4,6,1.10)],[.006,.0130,.0140,.013,.006]))
        K+=[([(x*.3,.114,.170*l),(x,.150,.130*l),(x*.8,.140,.030*l),(x*.3,.120,-.045)],[.012,.0165,.0165,.002]) for x in(-.022,.0,.022)];b=(.004,)
    return lambda p:U(dict(slant=.010,long=.0075,wave=.0035).get(kind,.0022),cap(p,b[0],l),*[loop(p,*k) for k in K])
def tache(l=1.):K=[([(s*.002,-.111,.0555*l),(s*.018,-.107,.0545*l),(s*.035,-.090,.0490*l),(s*.050,-.079,.0590*l)],[.0052,.0078,.0056,.0012]) for s in(-1,1)];return lambda p:U(.0022,*[loop(p,*k) for k in K])
def glasses(l,k=1.):
    def f(p):
        o=None
        for s in(-1,1):q=p-A(s*.0335,-.1050,.1045*l);d=np.hypot(np.hypot(q[:,0],q[:,2])-.0275*k,q[:,1])-.0023;o=d if o is None else np.minimum(o,d);o=np.minimum(o,cone(p,(s*.0605,-.1040,.108*l),(s*.0860,.012,.112*l),.0021,.0021))
        return np.minimum(o,cone(p,(-.0065,-.1060,.108*l),(.0065,-.1060,.108*l),.0021,.0021))
    return f
def human(b,sk,hr,kind,**_):
    q=b['q'];l=q.get('long',1.);H=[Part(headf(q),(-.12,-.145,-.045),(.12,.13,.26*l),.0042,['head'],sk,1.,face='human'),Part(hair(kind,l),(-.20,-.19,-.10),(.20,.22,.34*l),.0046,['head'],hr,1.05)];H[-1].st=.012;H[0].push=.045;H[1].push=.010
    if q.get('tache'):H.append(Part(tache(l),(-.06,-.125,.03),(.06,-.06,.080*l),.0024,['head'],hr,.6))
    if q.get('gl'):H.append(Part(glasses(l),(-.10,-.12,.06),(.10,.03,.145*l),.0021,['head'],q['gl'],.35));H[-1].nosh=1
    if q.get('hoop'):H.append(Part(lambda p:np.minimum(*[np.hypot(np.hypot(p[:,1]-.014,p[:,2]-.052*l)-.0150,p[:,0]-s*.0865)-.0026 for s in(-1,1)]),(-.10,-.02,.02),(.10,.05,.08),.0024,['head'],q['hoop'],.5))
    if q.get('tie'):H.append(Part(lambda p:np.minimum(*[np.linalg.norm(p-A(s*.094,.040,.205*l),axis=1)-.0205 for s in(-1,1)]),(-.13,0,.17),(.13,.08,.25),.005,['head'],q['tie'],.8))
    if q.get('band'):H.append(Part(lambda p:np.maximum(elp(p,(0,.020,.158*l),(.092,.109,.098)),np.abs(p[:,2]-.196*l+.42*p[:,1])-.0135),(-.10,-.10,.12),(.10,.14,.27),.005,['head'],q['band'],.8))
    q.update(sk=sk,hr=hr);b['tq']=q;return H
# ---------------------------------------------------------------- the painted face
def facetex(q,f):
    l=q.get('long',1.);S,c=canvas(900,1170,-.10,-.02,.24);sd=q['sk'][1];lo=q.get('ln','2A1428');L=lambda P,w,a=1.,cl=lo:c.drawPath(taper(resamp(P,20),[w*.30,w,w,w*.25]),fillp(cl,a));es=q.get('es',1.)*1.12;ez=-.1045*l;gap=.0335*q.get('gap',1.);ir=q.get('iris','5A3A22');fem=q.get('lash',0);old=q.get('old',0);sh=f['shut']
    if q.get('stub'):c.drawPath(spline([(-.066,-.070*l),(-.036,-.060*l),(0,-.058*l),(.036,-.060*l),(.066,-.070*l),(.058,-.030),(.030,.008),(-.030,.008),(-.058,-.030)],True,.8),fillp(q['stub'],.42))
    bl=max(f['blush'],q.get('rosy',0.))
    if bl>.05:
        for s in(-1,1):c.drawPath(ell(s*.044,-.073*l,.0135,.0075),fillp(q.get('bl','E2604A'),.30*min(1,bl)))
    if q.get('freck'):
        for s in(-1,1):[c.drawPath(ell(s*(.030+.0085*(i%4)),-(.0800-.0062*(i//4)-.0016*(i%2))*l,.0012,.0012),fillp(sd,.95)) for i in range(8)]
    for s in(-1,1):
        X=lambda x:s*(gap+x*es);lid=min(1.,f['lid']+f['lida']*s);wk=f['wink']>.5 and s>0;w=.0190;up=.0142*es*(1-lid);dn=.0088*es*(1-.75*f['sq']);tl=.0022*q.get('tilt',1.);bag=max(f['bag'],q.get('bag',0.))
        if bag>.05:c.drawPath(spline([(X(-.017),ez+.004),(X(-.008),ez+dn+.0050),(X(.006),ez+dn+.0060),(X(.017),ez+.003),(X(.012),ez+dn+.0010),(X(-.006),ez+dn)],True,.85),fillp('8A4A6E',.42*bag));L([(X(-.013),ez+dn+.0050),(X(.001),ez+dn+.0078),(X(.013),ez+dn+.0040)],.0009,.6*bag)
        if sh>.5 or wk:L([(X(-w),ez+.0042),(X(-.008),ez-.0055),(X(.004),ez-.0065),(X(w),ez+.0034)],.0036);L([(X(-.010),ez+.0100),(X(.002),ez+.0118),(X(.012),ez+.0095)],.0010,.6)
        elif lid>.86:L([(X(-w),ez+.0010),(X(-.007),ez+.0058),(X(.006),ez+.0056),(X(w),ez-.0012)],.0034)
        else:
            P=[(X(-w),ez+.0034),(X(-.0105),ez-up*.80),(X(.0010),ez-up),(X(.0125),ez-up*.66),(X(w),ez-tl),(X(.0095),ez+dn*.90),(X(-.0070),ez+dn)];e=spline(P,True,.88);c.drawPath(e,fillp('FFFDF8'));c.save();c.clipPath(e,skia.ClipOp.kIntersect,True);x=X(0)+(.0080*f['ex']-.0008*s)*es;y=ez-.0022+.0055*f['ey'];r=.0100*es*f['ir']
            c.drawPath(ell(x,y,r,r*1.08),fillp(ir));c.drawPath(ell(x,y+r*.38,r*.72,r*.55),fillp(q.get('iris2','8A6A4A'),.75));c.drawPath(ell(x,y,r,r*1.08),strk(INK,.0013));c.drawPath(ell(x,y,r*.50,r*.54),fillp(INK));c.drawPath(ell(x-r*.36,y-r*.42,r*.27,r*.30),fillp('FFFFFF'));c.drawPath(ell(x+r*.34,y+r*.40,r*.13,r*.13),fillp('FFFFFF',.8))
            c.drawPath(spline([(X(-.024),ez-.03),(X(.024),ez-.03),(X(.024),ez-tl+.002),(X(.0125),ez-up*.66+.0036),(X(.001),ez-up+.0042),(X(-.0105),ez-up*.80+.0040),(X(-.022),ez+.005)],True,.5),fillp('6A5A9A',.34))
            if f['tear']>.3:c.drawPath(spline([(X(-.016),ez+dn*.35),(X(0),ez+dn*.45),(X(.016),ez+dn*.2),(X(.012),ez+.02),(X(-.012),ez+.02)],True,.6),fillp('BFE6FF',.85))
            c.restore();L([(X(-w-.0008),ez+.0040),(X(-.0105),ez-up*.80-.0008),(X(.0010),ez-up-.0012),(X(.0128),ez-up*.66-.0010),(X(w+.0030),ez-tl-.0012)],.0037+.0007*fem);L([(X(-.0085),ez+dn+.0004),(X(.003),ez+dn+.0010),(X(.0135),ez+dn*.72)],.0013,.85)
            if lid>-.1:L([(X(-.0135),ez-up*.8-.0050),(X(.0005),ez-up-.0062),(X(.0150),ez-up*.62-.0048)],.0010,.75)
            if fem:[L([(X(.0120+.0036*i),ez-up*(.72-.26*i)-.001),(X(.0185+.0040*i),ez-up*(.72-.26*i)-.0058+.0016*i)],.0019) for i in range(3)]
        if f['tear']>.3:
            a=c.drawPath;a(spline([(X(-.0060),ez+dn+.001),(X(.0010),ez+dn+.001),(X(.0040),-.060*l),(X(.0030),-.026),(X(-.0030),-.020),(X(-.0050),-.056*l)],True,.8),fillp('A9DCFF',.92));L([(X(-.0060),ez+dn+.001),(X(-.0050),-.056*l),(X(-.0030),-.020)],.0011,.8,'4E8AC8')
        # brows: one thick stroke, each side on its own
        y=ez-.0262*es**.5-.0098*(f['by']+f['bya']*(s>0));a=math.tan(math.radians(f['ba']+f['baa']*(s>0)+q.get('ba0',0)))*.0245;bw=q.get('bw',1.);c.drawPath(taper(resamp([(X(-.0200),y+.0030+a),(X(-.0060),y-.0022+a*.25),(X(.0085),y-.0040-a*.45),(X(.0225),y+.0030-a)],20),[.0040*bw,.0054*bw,.0040*bw,.0006]),fillp(q.get('brow',q['hr'][1])))
        if f['ba']+f['baa']*(s>0)>11:L([(s*.0065,ez-.012),(s*.0050,ez-.025)],.0014,.85)
        if old or f['crow']>.4:[L([(X(.0235),ez-.002+.0045*i),(X(.0300),ez-.005+.0072*i)],.0010,.65) for i in range(2+(old>1))]
        if f['mc']>.5 or old or f['grit']>.4 or f['mo']>.8:L([(s*.0190,-.0660*l),(s*(.0300+.003*max(0,f['mc'])),-.0540*l),(s*(.0320+.005*f['mw']*max(0,f['mc'])),-.0390*l)],.0013,.70 if old else .30)
        L([(s*.0128*q.get('nose',1.),-.0715*l),(s*.0148*q.get('nose',1.),-.0665*l),(s*.0105,-.0628*l)],.0013,.8);c.drawPath(ell(s*.0056,-.0620*l,.0030,.0013,s*16),fillp(lo,.9))
    L([(-.0060,-.0612*l),(0,-.0594*l),(.0060,-.0612*l)],.0014,.85)
    if old:[L([(-.030+.005*j,-(.168+.0085*j)*l),(0,-(.165+.0085*j)*l),(.032-.004*j,-(.169+.0085*j)*l)],.0011,.5) for j in range(min(2,old))]
    elif f['by']>1.:[L([(-.022,-(.166+.008*j)*l),(0,-(.164+.008*j)*l),(.022,-(.166+.008*j)*l)],.0010,.45) for j in range(2)]
    # mouth
    mw,my,mo,mc,mx=.0245*f['mw']*q.get('mouth',1.),-.0385*l,f['mo'],f['mc'],f['mx'];lc=lambda s:my-.0062*mc-.0048*mx*s+.0030*abs(mc)*(mc<0)*0;x0=.0045*mx;lip=q.get('lip')
    if mo<.12:
        P=[(x0-mw,lc(-1)),(x0-mw*.45,my+.0026*mc),(x0,my+.0040*mc),(x0+mw*.45,my+.0026*mc),(x0+mw,lc(1))]
        if lip:c.drawPath(spline([(x0-mw*.8,my),(x0-mw*.25,my-.0052),(x0,my-.0036),(x0+mw*.25,my-.0052),(x0+mw*.8,my),(x0+mw*.4,my+.0068),(x0-mw*.4,my+.0068)],True,.85),fillp(lip))
        L(P,.0026);L([(x0-.0085,my+.0100),(x0+.0085,my+.0100)],.0012,.55)
        if mc>.4:[L([(x0+s*mw-.0012*s,lc(s)-.0028),(x0+s*mw+.0022*s,lc(s)+.0016)],.0014,.8) for s in(-1,1)]
    else:
        h=.0285*mo;P=[(x0-mw,lc(-1)),(x0-mw*.42,my-.0056+.0022*mc),(x0,my-.0050+.0030*mc),(x0+mw*.42,my-.0056+.0022*mc),(x0+mw,lc(1)),(x0+mw*.72,my+h*.62-.002),(x0+mw*.2,my+h-.004),(x0-mw*.2,my+h-.004),(x0-mw*.72,my+h*.62-.002)];m=spline(P,True,.85)
        if lip:c.drawPath(m,strk(lip,.0068))
        c.drawPath(m,fillp('4A1026'));c.save();c.clipPath(m,skia.ClipOp.kIntersect,True)
        if f['grit']>.5:
            c.drawPaint(fillp('FFFDF6'));c.drawPath(spline([(x0-mw,lc(-1)+h*.28),(x0,my+h*.36),(x0+mw,lc(1)+h*.28)],False),strk('6A3A54',.0013));[c.drawLine(x0+mw*a,my-.02,x0+mw*a*.96,my+.03,strk('9A7A94',.0008)) for a in(-.7,-.42,-.14,.14,.42,.7)]
        else:
            c.drawPath(ell(x0,my+h*1.02,mw*.62,h*.40),fillp('E0607A'))
            if f['teeth']>.4:c.drawPath(spline([(x0-mw*1.1,my-.03),(x0+mw*1.1,my-.03),(x0+mw,lc(1)+.0030),(x0+mw*.4,my+min(.0052,h*.30)),(x0-mw*.4,my+min(.0052,h*.30)),(x0-mw,lc(-1)+.0030)],True,.5),fillp('FFFDF6'))
            if q.get('gapt') and f['teeth']>.4:c.drawRect(skia.Rect.MakeLTRB(x0-.0009,my-.01,x0+.0011,my+.006),fillp('4A1026'))
        c.restore();c.drawPath(m,strk(INK,.0023));L([(x0-mw*.42,my+h+.0036),(x0+mw*.42,my+h+.0036)],.0012,.5)
    if q.get('mole'):c.drawPath(ell(.030,-.052*l,.0017,.0017),fillp(lo))
    if q.get('nring'):c.drawPath(ell(.0118,-.0640*l,.0034,.0034),strk('F2C14E',.0013))
    if q.get('scar'):L([(-.050,-.128*l),(-.044,-.112*l),(-.046,-.094*l)],.0030,.9,'F0B8A0');L([(-.051,-.127*l),(-.0452,-.112*l),(-.0472,-.095*l)],.0008,.8)
    if q.get('plast'):c.save();c.translate(-.046,-.066*l);c.rotate(-24);c.drawRoundRect(skia.Rect.MakeLTRB(-.0125,-.0045,.0125,.0045),.003,.003,fillp('F6D9A8'));c.drawRoundRect(skia.Rect.MakeLTRB(-.0125,-.0045,.0125,.0045),.003,.003,strk(INK,.0011));c.drawRect(skia.Rect.MakeLTRB(-.0045,-.0045,.0045,.0045),fillp('FFFFFF',.7));c.restore()
    if f['sweat']>.4:
        for x,y,k in((-.058,-.142,1.),(.054,-.158,.75)):d=spline([(x,(y-.012*k)*l),(x+.0042*k,(y-.001*k)*l),(x,(y+.0045*k)*l),(x-.0042*k,(y-.001*k)*l)],True,.8);c.drawPath(d,fillp('BFE8FF'));c.drawPath(d,strk('3E7FB8',.0012))
    return grab(S),(-.10,-.02,.24,.02)
# ---------------------------------------------------------------- clothes painted on the trunk
def chestpaint(kind,H,q):
    x0,z0,z1=-.30,-.14,H+.10;S,c=canvas(1000,int(1000*(z1-z0)/.6),x0,z0,z1);n=-(H*.955);k=strk(INK,.0034);kk=lambda P,w=.0034:c.drawPath(spline(P,False),strk(INK,w))
    def tag(x,y,cc='1E1A34',w=.030):r=skia.Rect.MakeLTRB(x-w,y-.010,x+w,y+.010);c.drawRoundRect(r,.003,.003,fillp(cc));c.drawRoundRect(r,.003,.003,k);[c.drawLine(x-w*.65+i*w*.32,y,x-w*.5+i*w*.32,y,strk('F6F2FF',.0040)) for i in range(4)]
    if kind=='zip':   # track top: yoke, stripes, zip
        c.drawPath(poly([(-.30,n-.12),(.30,n-.12),(.30,n+.105),(.10,n+.130),(0,n+.155),(-.10,n+.130),(-.30,n+.105)]),fillp(q['c3']));kk([(-.26,n+.110),(-.10,n+.130),(0,n+.155),(.10,n+.130),(.26,n+.110)],.0040);c.drawPath(spline([(-.27,n+.126),(-.10,n+.146),(0,n+.171),(.10,n+.146),(.27,n+.126)],False),strk('FFFFFF',.0100))
        c.drawLine(0,n-.05,0,.12,strk(INK,.0075));c.drawLine(0,n-.05,0,.12,strk('D8D2EA',.0032));c.drawRect(skia.Rect.MakeLTRB(-.005,n+.035,.005,n+.060),fillp('F2C14E'));c.drawRect(skia.Rect.MakeLTRB(-.005,n+.035,.005,n+.060),strk(INK,.0022));[kk([(s*.075,-.10),(s*.115,-.035)],.0042) for s in(-1,1)]
    if kind=='tee':   # big drop print
        c.drawPath(spline([(0,n+.10),(.030,n+.165),(0,n+.200),(-.030,n+.165)],True,.8),fillp(q['c3']));c.drawPath(spline([(0,n+.10),(.030,n+.165),(0,n+.200),(-.030,n+.165)],True,.8),k);kk([(-.075,n-.005),(0,n+.045),(.075,n-.005)],.0046)
    if kind=='dung':   # dungarees over a stripy top
        for i in range(6):c.drawRect(skia.Rect.MakeLTRB(-.30,n-.05+.056*i,.30,n-.024+.056*i),fillp(q['c3']))
        b=poly([(-.30,.16),(-.30,-H*.36),(-.105,-H*.40),(-.085,-H*.76),(.085,-H*.76),(.105,-H*.40),(.30,-H*.36),(.30,.16)]);c.drawPath(b,fillp(q['c4']));c.drawPath(b,strk(INK,.0044))
        for s in(-1,1):t=poly([(s*.062,-H*.72),(s*.088,-H*.72),(s*.128,n-.06),(s*.098,n-.06)]);c.drawPath(t,fillp(q['c4']));c.drawPath(t,k);c.drawPath(ell(s*.072,-H*.715,.0105,.0105),fillp('F2C14E'));c.drawPath(ell(s*.072,-H*.715,.0105,.0105),k)
        p=poly([(-.046,-H*.62),(.046,-H*.62),(.042,-H*.42),(0,-H*.38),(-.042,-H*.42)]);c.drawPath(p,k);c.drawLine(-.046,-H*.58,.046,-H*.58,strk('F6E3B0',.0022))
    if kind=='cardi':
        c.drawPath(poly([(-.070,n-.06),(.070,n-.06),(.010,n+.245),(-.010,n+.245)]),fillp(q['c3']));[kk([(s*.080,n-.06),(s*.045,n+.10),(s*.008,n+.25),(s*.006,.13)],.0040) for s in(-1,1)];[(c.drawPath(ell(0,n+.285+.055*i,.0088,.0088),fillp('F6EFDC')),c.drawPath(ell(0,n+.285+.055*i,.0088,.0088),k)) for i in range(4)]
        for s in(-1,1):[c.drawPath(ell(s*(.11+.045*(i%2)),n+.13+.055*i,.0095,.0095),fillp(q['c4'])) for i in range(5)]
        for i in range(9):c.drawPath(ell(-.056+.014*i,n+.018+.030*(1-abs(i-4)/4),.0064,.0064),fillp('F6F2FF'));c.drawPath(ell(-.056+.014*i,n+.018+.030*(1-abs(i-4)/4),.0064,.0064),strk(INK,.0020))
    if kind=='guard':
        c.drawLine(0,n+.02,0,.12,k);t=poly([(-.016,n),(.016,n),(.020,n+.20),(0,n+.235),(-.020,n+.20)]);c.drawPath(t,fillp('1E1A34'));c.drawPath(t,k)
        for s in(-1,1):r=skia.Rect.MakeLTRB(s*.095-.036,n+.135,s*.095+.036,n+.215);c.drawRect(r,k);c.drawLine(s*.095-.036,n+.155,s*.095+.036,n+.155,k)
        st=[(-.095+(.024 if i%2==0 else .011)*math.sin(i*math.pi/5),n+.098-(.024 if i%2==0 else .011)*math.cos(i*math.pi/5)) for i in range(10)];c.drawPath(poly(st),fillp('F2C14E'));c.drawPath(poly(st),strk(INK,.0026));tag(.095,n+.105)
    if kind=='blazer':
        c.drawPath(poly([(-.080,n-.06),(.080,n-.06),(.004,n+.235),(-.004,n+.235)]),fillp(q['c3']))
        for s in(-1,1):t=poly([(s*.072,n-.06),(s*.122,n+.010),(s*.100,n+.060),(s*.116,n+.078),(s*.010,n+.250),(s*.002,n+.235)]);c.drawPath(t,fillp(q['c4']));c.drawPath(t,strk(INK,.0040));kk([(s*.085,-.030),(s*.150,-.040)],.0042)
        kk([(0,n+.245),(.006,.12)],.0042);[(c.drawPath(ell(.026,n+.285+.06*i,.0085,.0085),fillp('F2C14E')),c.drawPath(ell(.026,n+.285+.06*i,.0085,.0085),k)) for i in range(2)]
    return grab(S),(x0,z0,z1,.0)
SKN=dict(pale=('F8D8BE','C98E80'),peach=('F2BE98','B87660'),tan=('DBA37C','A2624E'),brown=('A9704E','6C3E38'),deep=('7C4C38','4A2830'))
PEOPLE=dict(
 pip=D(sk='brown',hr=('3A2632','1E1322'),hair='puffs',b=D(m=.86,H=.36,sw=.135,hw=.105,neck=.045,Lu=.20,Ll=.185,Lt=.28,Ls=.265,hk=.86,fk=.86,hdk=1.12),q=D(long=.92,jaw=.92,chin=.80,nose=.62,cheek=1,es=1.24,gap=1.06,iris='6A4020',iris2='B07A3A',rosy=.55,freck=1,tie=('F2C14E','B07A24'),gapt=1,plast=1,bw=.9),top=('F6E9D2','B8A0A8'),chest='dung',c=D(c3='E2604A',c4='3E8F8A'),tr=('3E8F8A','205458'),shoe=[('F2C14E','A8702A'),('F0EDF8','A69EC4')]),
 nan=D(sk='brown',hr=('D8D4E4','9490B0'),hair='curls',b=D(m=1.02,H=.44,sw=.162,hw=.150,belly=.045,neck=.052,Lu=.245,Ll=.225,Lt=.335,Ls=.32,hdk=1.06),q=D(long=.98,jaw=1.0,chin=.95,nose=1.05,fat=.45,cheek=1,es=1.06,iris='5A3A22',old=2,lash=1,hoop=('F2C14E','A8702A'),brow='8A86A0',lip='B0506A',rosy=.35),top=('7A4E9E','432A6A'),chest='cardi',c=D(c3='F6E9D2',c4='F0A63C'),tr=('4A4468','262244'),shoe=[('8A4A4A','4A2434'),('2A2040','151024')]),
 tobi=D(sk='deep',hr=('2E2638','15101F'),hair='hightop',b=D(m=.92,H=.50,sw=.186,hw=.120,neck=.085,Lu=.295,Ll=.27,Lt=.47,Ls=.45,hdk=1.03),q=D(long=1.08,jaw=.95,chin=.92,nose=.98,es=1.02,iris='4A2C1C',iris2='8A5A34',bw=1.15,gl=('F2C14E','A8702A')),top=('EE7A34','A03E3A'),chest='zip',c=D(c3='F6F2FF'),tr=('2E3866','161C40'),shoe=[('F0EDF8','A69EC4'),('EE7A34','A03E3A')]),
 bex=D(sk='pale',hr=('2C5A6E','15304A'),hair='slant',b=D(m=.88,H=.455,sw=.162,hw=.130,neck=.070,Lu=.26,Ll=.24,Lt=.40,Ls=.385,hdk=1.05),q=D(long=.99,jaw=.90,chin=.78,nose=.78,es=1.16,iris='3E9A78',iris2='9ADCA8',lash=1,lip='8A3A5E',nring=1,tilt=1.8,brow='15304A',bw=.85),top=('343050','1A1734'),chest='tee',c=D(c3='E2364C'),tr=('5A5478','2E2A4C'),shoe=[('E2364C','8A1F40'),('F0EDF8','A69EC4')],short=1),
 rocco=D(sk='peach',hr=('5A3A2E','2E1C20'),hair='buzz',b=D(m=1.42,H=.55,sw=.245,hw=.165,belly=.075,neck=.050,Lu=.31,Ll=.275,Lt=.43,Ls=.42,hk=1.16,fk=1.1,hdk=1.08),q=D(long=.98,jaw=1.24,chin=1.35,nose=1.35,fat=1.0,es=.88,iris='4E6E9A',iris2='9AC0E0',bw=1.7,ba0=3,stub='6A4A50',scar=1),top=('8FA6CE','55669E'),chest='guard',c=D(),tr=('2E3452','181C34'),shoe=[('2A2438','15101F'),('15101F','0C0814')]),
 lena=D(sk='tan',hr=('7A2E3E','42162C'),hair='long',b=D(m=.90,H=.49,sw=.172,hw=.134,neck=.082,Lu=.285,Ll=.26,Lt=.44,Ls=.43,hdk=1.02),q=D(long=1.03,jaw=.88,chin=.80,nose=.88,es=1.12,iris='7A5226',iris2='D0A050',lash=1,lip='C0405A',mole=1,tilt=2.2,brow='42162C',bw=.9),top=('F0B93E','B07428'),chest='blazer',c=D(c3='F6F2FF',c4='D89A2E'),tr=('F0ECF6','A8A0C4'),shoe=[('C0405A','7A1E3E'),('2A2040','151024')]))
# ---------------------------------------------------------------- collars and neckbands built as clean sheets, edges drawn as true lines
def sheet_part(V,cols,edges,line=.9,push=.03,closed=False):
    n,m=V.shape[:2];v=V.reshape(-1,3).astype(np.float32);F=[]
    for i in range(n if closed else n-1):
        for j in range(m-1):a,b,c,d=i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+j+1,i*m+j+1;F+=[(a,b,c),(a,c,d)]
    F=np.array(F,np.int32);N=np.zeros_like(v);t=np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]]);[np.add.at(N,F[:,k],t) for k in range(3)];N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    o=v-v.mean(0)*A(1,1,0);o[:,2]=0;k=V.shape[1]-2
    if (N.reshape(n,m,3)[:,k]*o.reshape(n,m,3)[:,k]).sum()<0:N=-N;F=F[:,::-1]
    p=Part.__new__(Part);p.v,p.n,p.f=v,N,F;p.bones=['chest'];p.cols=cols;p.line=line;p.st=.010;p.face=None;p.gloss=0;p.wf=None;p.w=np.ones((len(v),1),np.float32);p.push=push;p.L=[]
    for i0,i1,wd in edges:
        q=np.array([V[i][j] for i,j in zip(np.linspace(i0[0],i1[0],max(abs(i1[0]-i0[0]),abs(i1[1]-i0[1]))+1).round().astype(int),np.linspace(i0[1],i1[1],max(abs(i1[0]-i0[0]),abs(i1[1]-i0[1]))+1).round().astype(int))],np.float32)
        if len(q)<8:m_=np.linspace(0,len(q)-1,10);q=np.stack([np.interp(m_,np.arange(len(q)),q[:,k_]) for k_ in range(3)],-1).astype(np.float32)
        p.L.append((q,np.ones((len(q),1),np.float32),wd))
    return p
def _top(b,grow):
    f=trunkf(b,grow,None,-1.)
    def z(x,y):
        t=np.linspace(b['H']*1.25,b['H']*.70,260);v=f(np.stack([np.full(260,x),np.full(260,y),t],1).astype(np.float32));i=np.nonzero(v<0)[0];return t[i[0]] if len(i) else b['H']*.9
    return z
def collar(b,cols,grow=.018,k=1.,h=1.):
    H=b['H'];fn=trunkf(b,grow,None,-1.);ph=np.radians(np.linspace(8,352,87));n=len(ph);V=np.zeros((n,11,3));R=np.zeros((n,8));Z=np.zeros((n,8));rr=np.linspace(.03,.20,230)
    for i,a in enumerate(ph):
        c=np.cos(a);d=np.degrees(min(a,2*np.pi-a));tip=np.clip(1-abs(d-19)/34,0,1)**1.3;zt=H+.052*h-.030*c;zo=zt-.026*h-.036*tip
        for j,u in enumerate(np.linspace(0,1,8)):
            z=zt-.004+(zo-zt+.004)*u;v=fn(np.stack([rr*np.sin(a),-rr*np.cos(a)+.006,np.full(230,z)],1).astype(np.float32));q=np.nonzero(v<.0045)[0];R[i,j]=max((.0585+.012+.014*u**.7)*k,rr[q[-1]]+.0015 if len(q) else 0);Z[i,j]=z
        x,y=np.sin(a),-np.cos(a);V[i,0]=(.057*k*x,.057*k*y+.006,zt-.045);V[i,1]=(.0590*k*x,.0590*k*y+.006,zt-.002);V[i,2]=(.0655*k*x,.0655*k*y+.006,zt+.0025)
    R=np.maximum.accumulate(np.minimum(R,.112),1);e=np.pad(R,((4,4),(0,0)),mode='edge');R=np.maximum(np.stack([e[i:i+9].mean(0) for i in range(n)]),R-.002)
    for i,a in enumerate(ph):V[i,3:]=np.stack([R[i]*np.sin(a),-R[i]*np.cos(a)+.006,Z[i]],1)
    n-=1;return sheet_part(V,cols,[((0,10),(n,10),.95),((0,2),(n,2),.8),((0,1),(0,10),1.),((n,1),(n,10),1.)])
def neckband(b,cols,grow=.013,r=.0690,line=.9,w=.0085):
    zf=_top(b,grow);V=[];ph=np.radians(np.arange(0,360,5));Z=np.array([zf(r*np.sin(a),-r*np.cos(a)-.002) for a in ph]);Z=np.array([np.mean(np.take(Z,range(i-3,i+4),mode='wrap')) for i in range(len(Z))])
    for a,z in zip(ph,Z):V.append([((r+w*np.cos(t))*np.sin(a),-(r+w*np.cos(t))*np.cos(a)-.002,z+.001+w*.85*np.sin(t)) for t in np.radians([250,180,125,80,35,-10,-60])])
    V=np.array(V+[V[0]]);n=len(V)-1;return sheet_part(V,cols,[((0,5),(n,5),.9),((0,2),(n,2),.8)],line)
