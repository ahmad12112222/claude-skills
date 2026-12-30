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
    elif kind=='quiff':   # shaved sides, a big swept-up front like a breaking wave
        for i,a in enumerate(w(-64,64,9)):K.append(([S(a-6,27,1.03),S(a+2,36,1.24+.03*(i%2)),S(a*.9+16,56,1.36+.05*(i%2)),S(a*.8+34,74,1.34+.04*(i%2)),S(a*.7+62,72,1.25+.10*(i%2))],[.010,.0190,.0190,.0140,.0015]))
        return lambda p:U(.004,cap(p,.0032,l,.184),*[loop(p,*k) for k in K])
    elif kind=='beanie':   # knitted hat pulled low, hair poking out
        for i in range(9):a=-150+i*37.5;K.append(([S(a,24,1.03),S(a+5,4 if abs(a)>60 else 18,1.12),S(a+9,-16 if abs(a)>60 else 9,1.10)],[.012,.0135,.0015]))
        return lambda p:U(.0022,cap(p,.004,l,.172),*[loop(p,*k) for k in K])
    elif kind=='bob':   # one blunt shape to the chin, straight fringe
        def fb(p):
            e=elp(p,(0,.018,.150*l),(.1010,.118,.108));o=np.maximum(np.minimum(e,np.maximum(np.maximum(np.hypot(p[:,0]/1.0,(p[:,1]-.020)/1.14)-.1015,p[:,2]-.150*l),.030*l-p[:,2])),-np.maximum(np.maximum(np.abs(p[:,0])-.068,p[:,1]+.010),p[:,2]-.176*l));return o
        for a in(-150,-110,110,150,180):K.append(([S(a,60,1.2),S(a,10,1.24),S(a,-40,1.22)],[.006,.010,.012]))
        return lambda p:U(.0035,fb(p),*[loop(p,*k) for k in K[:0]])
    elif kind=='hijab':
        def hj(p):
            o=smin(elp(p,(0,.022,.150*l),(.098,.116,.110)),elp(p,(0,.006,.010),(.088,.094,.085)),.05);fo=elp(p,(0,-.110,.098*l),(.0640,.115,.0830));return np.maximum(o,-fo)
        return lambda p:U(.004,hj(p),loop(p,[(-.060,-.066,.030),(-.010,-.096,-.004),(.060,-.080,-.020),(.088,-.020,.010)],[.006,.016,.016,.004]))
    elif kind=='pony':   # scraped up tight, a long tail thrown to one side
        for a in w(-60,60,9):K.append(([S(a,29,1.02),S(a*.9,56,1.10),S(a*.5,88,1.13)],[.006,.0140,.011]))
        T_=[(0,.045,.255),(.020,.085,.300),(.075,.120,.285),(.125,.125,.215),(.150,.105,.130),(.148,.085,.040),(.165,.070,-.030)]
        for d,r in((0,1.),(.020,.8),(-.018,.8)):K.append(([(x+d*(j>1),y+d*.5*(j>1),z*l) for j,(x,y,z) in enumerate(T_)],[.014*r,.024*r,.034*r,.036*r,.032*r,.024*r,.002]))
        b=(.004,)
    elif kind=='locs':   # chin-length twists, each its own rope
        for i in range(30):
            a=-172+i*11.9;fr=abs(a)<52;e=56-14*(i%2);r=.0125
            K.append(([S(a*.8,e+12,1.04),S(a,e-8,1.19),S(a+4*(i%2)-2,24,1.21 if fr else 1.24)]+([] if fr else [S(a,-6,1.22),S(a+3,-30-6*(i%3),1.16)]),[r,.0150,.0105] if fr else [r,.0155,.0150,.0135,.0070]))
        b=(.010,)
    elif kind=='hawk':   # shaved sides, a tall crest
        for i,e in enumerate(w(34,175,11)):
            a,el=(0,e) if e<=90 else (180,180-e)
            for x in(-1,1):K.append(([S(a+x*7,el,1.0),S(a+x*4,el+3,1.22),S(a+x*(2+3*(i%2)),el+7 if e<=90 else el+4,1.46+.07*(i%2))],[.013,.0175,.0015]))
        return lambda p:U(.0022,cap(p,.0035,l,.178),*[loop(p,*k) for k in K])
    elif kind=='braid':   # scraped back, one heavy braid over the shoulder
        for a in w(-60,60,8):K.append(([S(a,29,1.02),S(a*.95,54,1.11),S(a*.7,86,1.13),S(180-a*.6,40,1.11),S(180-a*.2,4,1.12)],[.006,.0150,.0155,.015,.010]))
        B_=np.array([(.012,.120,.075),(.050,.122,.035),(.080,.120,.0),(.098,.124,-.035),(.106,.134,-.075),(.108,.142,-.115),(.108,.148,-.155),(.106,.150,-.195)]);t=np.linspace(0,7,17);P_=np.stack([np.interp(t,range(8),B_[:,j]) for j in range(3)],1);E_=[(P_[i]+A((-1)**i*.010,0,0),.0260-.0004*i) for i in range(16)];K.append(([P_[16]+A(0,0,.02),P_[16]+A(0,0,-.02),P_[16]+A(.004,0,-.075)],[.012,.020,.003]));g0=lambda p:U(.003,*[elp(p,c,(r,r*.95,r*.82)) for c,r in E_]);b=(.005,)
        return lambda p:np.minimum(U(.0022,cap(p,b[0],l),*[loop(p,*k) for k in K[:-1]]),U(.004,g0(p),loop(p,*K[-1])))
    elif kind=='bun':   # centre parting, swept back into a high loose bun, strands round the face
        for d in(-1,1):
            for a in(16,34,52,70):K.append(([S(d*4,66,1.03),S(d*a,48-a*.10,1.17),S(d*(a+42),22,1.18),S(d*(a+84),18,1.08)],[.013,.0200,.0185,.006]))
            K.append(([S(d*20,52,1.10),S(d*50,30,1.17),S(d*66,2,1.17),S(d*66,-24,1.15),S(d*58,-44,1.16)],[.007,.0125,.0115,.0085,.0012]))
        for i in range(9):t=i*.7;c=np.array((0,.098,.262*l));K.append(([c,c+(.034*np.cos(t),.020*np.sin(t)+.016,.034*np.sin(t)+.012),c+(.050*np.cos(t+.9),.030,.050*np.sin(t+.9)+.012)],[.020,.0235,.010]))
        b=(.008,)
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
    q=b['q'];l=q.get('long',1.);H=[Part(headf(q),(-.12,-.145,-.045),(.12,.13,.26*l),.0042,['head'],sk,1.,face='human'),Part(hair(kind,l),(-.20,-.19,-.30 if kind=='braid' else -.10),(.22,.22,.40*l),.0046,['head'],hr,1.05)];H[-1].st=.012;H[0].push=.045;H[1].push=.010
    if q.get('tache'):H.append(Part(tache(l),(-.06,-.125,.03),(.06,-.06,.080*l),.0024,['head'],hr,.6))
    if q.get('beard'):hf=headf(q);H.append(Part(lambda p:np.maximum(hf(p)-.0095,smin(p[:,2]-.0215*l,np.maximum(np.maximum(.034-np.abs(p[:,0]),(p[:,2]-.050*l-(np.abs(p[:,0])-.034)*.95)*.72),p[:,1]-.012),.012)),(-.12,-.145,-.06),(.12,.06,.13*l),.0036,['head'],q['beard'],.8));H[-1].push=.006
    if q.get('hat'):   # ribbed beanie
        rb=lambda p:.0016*np.cos(np.arctan2(p[:,0],-(p[:,1]-.020))*34);z0=lambda p:(.168+.10*np.clip(p[:,1]+.06,0,.14)*-.35)*l
        H.append(Part(lambda p:np.maximum(elp(p,(0,.026,.170*l),(.0965,.113,.108))-rb(p),z0(p)-p[:,2]),(-.13,-.13,.10),(.13,.17,.31),.0040,['head'],q['hat'],.9));H.append(Part(lambda p:np.maximum(elp(p,(0,.024,.166*l),(.1045,.121,.170))-rb(p),np.abs(p[:,2]-z0(p)-.018)-.021),(-.14,-.14,.10),(.14,.17,.24),.0040,['head'],q['hat2'],.9))
    if q.get('gum'):H.append(Part(lambda p:np.linalg.norm(p-A(0,-.148,.034*l),axis=1)-.0430,(-.06,-.20,-.02),(.06,-.09,.09),.0045,['head'],('FF8AC0','D05A98'),.9,gloss=1.))
    if q.get('phones'):H.append(Part(lambda p:np.minimum(np.minimum(*[np.maximum(np.hypot(p[:,1]-.014,p[:,2]-.105*l)-.034,np.abs(p[:,0]-s*.100)-.015) for s in(-1,1)]),np.maximum(np.abs(np.hypot(p[:,0]*.98,p[:,2]-.130*l)-.118)-.006,np.maximum(np.abs(p[:,1]-.014)-.012,.10*l-p[:,2]))),(-.14,-.04,.05),(.14,.07,.29),.0042,['head'],q['phones'],.8))
    if q.get('gl'):H.append(Part(glasses(l),(-.10,-.12,.06),(.10,.03,.145*l),.0021,['head'],q['gl'],.35));H[-1].nosh=1
    if q.get('hoop'):H.append(Part(lambda p:np.minimum(*[np.hypot(np.hypot(p[:,1]-.014,p[:,2]-.052*l)-.0150,p[:,0]-s*.0865)-.0026 for s in(-1,1)]),(-.10,-.02,.02),(.10,.05,.08),.0024,['head'],q['hoop'],.5))
    if q.get('tie'):H.append(Part(lambda p:np.minimum(*[np.linalg.norm(p-A(s*.094,.040,.205*l),axis=1)-.0205 for s in(-1,1)]),(-.13,0,.17),(.13,.08,.25),.005,['head'],q['tie'],.8))
    if q.get('band'):H.append(Part(lambda p:np.maximum(elp(p,(0,.020,.158*l),(.108,.126,.112)),np.abs(p[:,2]-.212*l+.42*p[:,1])-.0165),(-.12,-.12,.10),(.12,.16,.31),.005,['head'],q['band'],.8))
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
    if kind=='varsity':   # letterman jacket: big sewn letter, poppers, striped hem
        for y,cc,w_ in((.024,q['c4'],.052),(.012,q['c3'],.009),(.036,q['c3'],.009)):c.drawLine(-.30,y,.30,y,strk(cc,w_))
        c.drawLine(0,n-.10,0,.13,strk(INK,.0060));[(c.drawPath(ell(.018,n+.06+.075*i,.0085,.0085),fillp(q['c3'])),c.drawPath(ell(.018,n+.06+.075*i,.0085,.0085),strk(INK,.0030))) for i in range(6)]
        L=[(.062,n+.105),(.062,n+.245)]
        for cc,w_ in((INK,.0350),(q['c3'],.0270),(q['c4'],.0120)):
            c.drawLine(.072,n+.120,.072,n+.232,strk(cc,w_))
            for y in(n+.148,n+.205):c.drawPath(spline([(.072,y-.028),(.112,y-.024),(.122,y),(.112,y+.026),(.072,y+.028)],False,.6),strk(cc,w_))
        for s in(-1,1):kk([(s*.150,n+.36),(s*.100,n+.42)],.0100);c.drawPath(spline([(s*.150,n+.36),(s*.100,n+.42)],False),strk(q['c3'],.0055))
    if kind=='dino':   # hoodie with a dinosaur on it
        p=poly([(-.30,.16),(-.30,-H*.30),(.30,-H*.30),(.30,.16)]);c.drawPath(p,fillp(q['c4']));kk([(-.30,-H*.30),(.30,-H*.30)],.0040)
        d=spline([(-.085,n+.235),(-.030,n+.225),(-.020,n+.165),(-.035,n+.140),(-.020,n+.105),(.035,n+.105),(.050,n+.135),(.030,n+.160),(.045,n+.200),(.085,n+.245),(.030,n+.262),(.022,n+.295),(.002,n+.295),(-.004,n+.262),(-.030,n+.262)],True,.6);c.drawPath(d,fillp(q['c3']));c.drawPath(d,k);c.drawPath(ell(.025,n+.125,.006,.006),fillp(INK));[c.drawPath(poly([(-.030-.011*i,n+.140+.024*i),(-.046-.013*i,n+.140+.024*i),(-.030-.013*i,n+.160+.024*i)]),fillp('F2C14E')) for i in range(4)]
        [kk([(s*.030,n+.020),(s*.032,n+.080)],.0085) for s in(-1,1)];[c.drawPath(spline([(s*.030,n+.020),(s*.032,n+.080)],False),strk('FFFFFF',.0048)) for s in(-1,1)]
    if kind=='biker':   # cropped jacket, lapels, zip off to one side, strap top under it
        p=poly([(-.075,n-.10),(.075,n-.10),(.060,n+.10),(.020,n+.30),(-.040,n+.30),(-.070,n+.10)]);c.drawPath(p,fillp(q['c3']));c.drawPath(p,k)
        for s in(-1,1):L=poly([(s*.066,n-.08),(s*.140,n+.02),(s*.120,n+.09),(s*.135,n+.11),(s*.045,n+.20)]);c.drawPath(L,fillp(q['c4']));c.drawPath(L,k);[c.drawPath(ell(s*(.112-.018*i),n+.055+.03*i,.0045,.0045),fillp('F6F2FF')) for i in range(3)]
        c.drawLine(.045,n+.20,.075,.14,strk(INK,.0080));c.drawLine(.045,n+.20,.075,.14,strk('E8ECF8',.0036));[(c.drawLine(x,n+.26,x+.055,n+.30,strk(INK,.0075)),c.drawLine(x,n+.26,x+.055,n+.30,strk('E8ECF8',.0034))) for x in(-.150,.115)]
    if kind=='robe':   # champion's robe, gold trim, bare chest
        p=poly([(-.088,n-.12),(.088,n-.12),(.076,n+.10),(.022,n+.36),(-.022,n+.36),(-.076,n+.10)]);c.drawPath(p,fillp(q['sk'][0]));c.drawPath(p,k);kk([(0,n+.10),(0,n+.30)],.0036);[kk([(s*.004,n+.165),(s*.034,n+.185),(s*.060,n+.155)],.0036) for s in(-1,1)]
        for s in(-1,1):L=poly([(s*.070,n-.12),(s*.120,n-.06),(s*.108,n+.12),(s*.042,n+.40),(s*.002,n+.40),(s*.066,n+.10)]);c.drawPath(L,fillp(q['c3']));c.drawPath(L,k)
    if kind=='singlet':
        for s in(-1,1):p=poly([(s*.30,n-.12),(s*.082,n-.12),(s*.078,n+.02),(s*.118,n+.135),(s*.175,n+.21),(s*.30,n+.24)]);c.drawPath(p,fillp(q['sk'][0]));kk([(s*.082,n-.12),(s*.078,n+.02),(s*.118,n+.135),(s*.175,n+.21),(s*.30,n+.24)],.0110);c.drawPath(spline([(s*.082,n-.12),(s*.078,n+.02),(s*.118,n+.135),(s*.175,n+.21),(s*.30,n+.24)],False),strk(q['c4'],.0062))
        y=n+.055;p=poly([(-.079,y),(0,y+.035),(.079,y),(.060,n-.12),(-.060,n-.12)]);c.drawPath(p,fillp(q['sk'][0]));kk([(-.080,y),(0,y+.035),(.080,y)],.0110);c.drawPath(spline([(-.080,y),(0,y+.035),(.080,y)],False),strk(q['c4'],.0062))
        b=[(.030,n+.115),(-.034,n+.200),(-.004,n+.200),(-.028,n+.275),(.040,n+.182),(.008,n+.182)];c.drawPath(poly(b),fillp(q['c3']));c.drawPath(poly(b),k)
    if kind=='number':
        for s in(-1,1):p=poly([(s*.30,n-.12),(s*.150,n-.12),(s*.135,n+.06),(s*.165,n+.17),(s*.120,.02),(s*.110,.16),(s*.30,.16)]);c.drawPath(p,fillp(q['c3']));c.drawPath(p,k)
        for w_,cl in((.034,INK),(.022,q['c4'])):c.drawPath(poly([(-.045,n+.105),(.045,n+.105),(-.006,n+.245)]) if 0 else spline([(-.045,n+.105),(.045,n+.105),(.030,n+.150),(-.006,n+.245)],False,.15),strk(cl,w_))
        kk([(-.085,n+.0),(0,n+.055),(.085,n+.0)],.0090)
    if kind=='hoodie':
        p=poly([(-.085,-H*.36),(.085,-H*.36),(.128,-H*.02),(.120,.02),(-.120,.02),(-.128,-H*.02)]);c.drawPath(p,fillp(q['c4']));c.drawPath(p,strk(INK,.0040))
        for s in(-1,1):kk([(s*.030,n+.030),(s*.034,n+.100),(s*.028,n+.150)],.0100);c.drawPath(spline([(s*.030,n+.030),(s*.034,n+.100),(s*.028,n+.150)],False),strk('F6F2FF','.0' and .0052))
        c.drawPath(ell(0,n+.195,.042,.042),fillp(q['c3']));c.drawPath(ell(0,n+.195,.042,.042),strk(INK,.0036))
        for i in range(4):r=skia.Rect.MakeXYWH(-.026+.0135*i,n+.178,.0125,.026);c.drawRoundRect(r,.004,.004,fillp('F6F2FF'));c.drawRoundRect(r,.004,.004,strk(INK,.0024))
        r=skia.Rect.MakeXYWH(-.022,n+.200,.034,.012);c.drawRoundRect(r,.004,.004,fillp('F6F2FF'));c.drawRoundRect(r,.004,.004,strk(INK,.0024))
    if kind=='apron':
        b=poly([(-.30,.16),(-.30,-H*.40),(-.150,-H*.46),(-.095,-H*.80),(.095,-H*.80),(.150,-H*.46),(.30,-H*.40),(.30,.16)]);c.drawPath(b,fillp(q['c3']));c.drawPath(b,strk(INK,.0044))
        for s in(-1,1):kk([(s*.090,-H*.80),(s*.082,n-.02),(s*.070,n-.07)],.0125);c.drawPath(spline([(s*.090,-H*.80),(s*.082,n-.02),(s*.070,n-.07)],False),strk(q['c3'],.0070))
        c.drawPath(spline([(-.29,-H*.385),(0,-H*.40),(.29,-H*.385)],False),strk(q['c4'],.016));kk([(-.29,-H*.40),(0,-H*.417),(.29,-H*.40)],.0030);kk([(-.29,-H*.365),(0,-H*.383),(.29,-H*.365)],.0030)
        p=poly([(-.085,-H*.26),(.085,-H*.26),(.078,-H*.02),(-.078,-H*.02)]);c.drawPath(p,k);c.drawPath(spline([(0,-H*.57),(-.030,-H*.64),(-.016,-H*.69),(0,-H*.655),(.016,-H*.69),(.030,-H*.64)],True,.8),fillp(q['c4']));c.drawPath(spline([(0,-H*.57),(-.030,-H*.64),(-.016,-H*.69),(0,-H*.655),(.016,-H*.69),(.030,-H*.64)],True,.8),k)
    if kind=='vcoat':
        c.drawPath(poly([(-.095,n-.08),(.095,n-.08),(.014,n+.330),(-.014,n+.330)]),fillp(q['c3']));[kk([(-.05,n+.02+.028*i),(0,n+.030+.028*i),(.05,n+.02+.028*i)],.0024) for i in range(3)]
        for s in(-1,1):t=poly([(s*.080,n-.08),(s*.165,n+.000),(s*.125,n+.075),(s*.150,n+.100),(s*.016,n+.345),(s*.004,n+.325)]);c.drawPath(t,fillp(q.get('lap','2E6A68')));c.drawPath(t,strk(INK,.0042));[(c.drawPath(ell(s*.050,n+.375+.058*i,.0100,.0100),fillp(q['c4'])),c.drawPath(ell(s*.050,n+.375+.058*i,.0100,.0100),k)) for i in range(3)]
        kk([(0,n+.335),(.004,.13)],.0042);c.drawPath(spline([(.10,n+.200),(.055,n+.265),(.004,n+.300)],False),strk('F2C14E',.0065))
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
 pip=D(sk='brown',hr=('3A2632','1E1322'),hair='puffs',b=D(m=.86,H=.36,sw=.135,hw=.105,neck=.039,Lu=.20,Ll=.185,Lt=.28,Ls=.265,hk=.86,fk=.86,hdk=1.12),q=D(long=.92,jaw=.92,chin=.80,nose=.62,cheek=1,es=1.24,gap=1.06,iris='6A4020',iris2='B07A3A',rosy=.55,freck=1,tie=('F2C14E','B07A24'),gapt=1,plast=1,bw=.9),top=('F6E9D2','B8A0A8'),chest='dung',c=D(c3='E2604A',c4='3E8F8A'),tr=('3E8F8A','205458'),shoe=[('F2C14E','A8702A'),('F0EDF8','A69EC4')]),
 nan=D(sk='brown',hr=('D8D4E4','9490B0'),hair='curls',b=D(m=1.02,H=.44,sw=.162,hw=.150,belly=.045,neck=.047,Lu=.245,Ll=.225,Lt=.335,Ls=.32,hdk=1.06),q=D(long=.98,jaw=1.0,chin=.95,nose=1.05,fat=.45,cheek=1,es=1.06,iris='5A3A22',old=2,lash=1,hoop=('F2C14E','A8702A'),brow='8A86A0',lip='B0506A',rosy=.35),top=('7A4E9E','432A6A'),chest='cardi',c=D(c3='F6E9D2',c4='F0A63C'),tr=('4A4468','262244'),shoe=[('8A4A4A','4A2434'),('2A2040','151024')]),
 tobi=D(sk='deep',hr=('2E2638','15101F'),hair='hightop',b=D(m=.92,H=.50,sw=.186,hw=.120,neck=.068,Lu=.295,Ll=.27,Lt=.47,Ls=.45,hdk=1.03),q=D(long=1.08,jaw=.95,chin=.92,nose=.98,es=1.02,iris='4A2C1C',iris2='8A5A34',bw=1.15,gl=('F2C14E','A8702A')),top=('EE7A34','A03E3A'),chest='zip',c=D(c3='F6F2FF'),tr=('2E3866','161C40'),shoe=[('F0EDF8','A69EC4'),('EE7A34','A03E3A')]),
 bex=D(sk='pale',hr=('2C5A6E','15304A'),hair='slant',b=D(m=.88,H=.455,sw=.162,hw=.130,neck=.063,Lu=.26,Ll=.24,Lt=.40,Ls=.385,hdk=1.05),q=D(long=.99,jaw=.90,chin=.78,nose=.78,es=1.16,iris='3E9A78',iris2='9ADCA8',lash=1,lip='8A3A5E',nring=1,tilt=1.8,brow='15304A',bw=.85),top=('343050','1A1734'),chest='tee',c=D(c3='E2364C'),tr=('5A5478','2E2A4C'),shoe=[('E2364C','8A1F40'),('F0EDF8','A69EC4')],short=1),
 rocco=D(sk='peach',hr=('5A3A2E','2E1C20'),hair='buzz',b=D(m=1.42,H=.55,sw=.245,hw=.165,belly=.075,neck=.040,Lu=.31,Ll=.275,Lt=.43,Ls=.42,hk=1.16,fk=1.1,hdk=1.08),q=D(long=.98,jaw=1.24,chin=1.35,nose=1.35,fat=1.0,es=.88,iris='4E6E9A',iris2='9AC0E0',bw=1.7,ba0=3,stub='6A4A50',scar=1),top=('8FA6CE','55669E'),chest='guard',c=D(),tr=('2E3452','181C34'),shoe=[('2A2438','15101F'),('15101F','0C0814')]),
 lena=D(sk='tan',hr=('7A2E3E','42162C'),hair='long',b=D(m=.90,H=.49,sw=.172,hw=.134,neck=.068,Lu=.285,Ll=.26,Lt=.44,Ls=.43,hdk=1.02),q=D(long=1.03,jaw=.88,chin=.80,nose=.88,es=1.12,iris='7A5226',iris2='D0A050',lash=1,lip='C0405A',mole=1,tilt=2.2,brow='42162C',bw=.9),top=('F0B93E','B07428'),chest='blazer',c=D(c3='F6F2FF',c4='D89A2E'),tr=('F0ECF6','A8A0C4'),shoe=[('C0405A','7A1E3E'),('2A2040','151024')]))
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
# ---------------------------------------------------------------- cast of "Everyone forgets you at midnight"
PEOPLE.update(
 mara=D(sk='tan',hr=('4A2E34','281822'),hair='bun',b=D(m=.95,H=.475,sw=.166,hw=.142,belly=.012,neck=.064,Lu=.27,Ll=.25,Lt=.41,Ls=.395,hdk=1.03),nr=.036,q=D(long=1.0,jaw=.92,chin=.82,nose=.92,es=1.10,iris='6A4A2A',iris2='C09050',lash=1,lip='B8566A',bag=.35,rosy=.3,brow='281822'),top=('4E8FA0','2A5470'),chest='apron',c=D(c3='F6E9D2',c4='E2604A'),tr=('4A4468','262244'),shoe=[('8A4A4A','4A2434'),('2A2040','151024')]),
 juno=D(sk='tan',hr=('4A2E34','281822'),hair='messy',b=D(m=.88,H=.40,sw=.148,hw=.112,neck=.048,Lu=.225,Ll=.21,Lt=.33,Ls=.315,hk=.92,fk=.95,hdk=1.08),nr=.033,sm=1,q=D(long=.95,jaw=.94,chin=.84,nose=.72,cheek=1,es=1.18,iris='4E7A3E',iris2='A8D87A',bw=1.25,rosy=.35,gapt=1,mole=1),top=('F0B93E','B07428'),chest='zip',c=D(c3='3E8F8A'),tr=('3E4468','20244A'),shoe=[('E2604A','98304A'),('F0EDF8','A69EC4')]),
 dot=D(sk='deep',hr=('2E2638','15101F'),hair='curls',b=D(m=1.30,H=.50,sw=.205,hw=.178,belly=.085,neck=.046,Lu=.275,Ll=.25,Lt=.37,Ls=.36,hk=1.06,hdk=1.05),nr=.050,q=D(long=.97,jaw=1.08,chin=1.05,nose=1.15,fat=.9,cheek=1,es=1.04,iris='4A2C1C',iris2='8A5A34',lash=1,hoop=('F2C14E','A8702A'),band=('E2364C','8A1F40'),rosy=.5,bl='E8705A',lip='C0506A'),top=('E8A0B0','B0607E'),chest='apron',c=D(c3='F6F2FF',c4='8A5AB0'),tr=('5A4A6A','32284A'),shoe=[('F0EDF8','A69EC4'),('8A5AB0','523074')]),
 vane=D(sk='pale',hr=('2A2434','14101E'),hair='slick',b=D(m=.90,H=.545,sw=.192,hw=.122,neck=.078,Lu=.315,Ll=.285,Lt=.49,Ls=.465,hk=1.05,hdk=1.02),nr=.038,q=D(long=1.10,jaw=.86,chin=.92,nose=1.32,es=.94,iris='D89A2E',iris2='FFE08A',bag=.8,bw=1.0,tilt=2.2,ba0=4,old=1),top=('1F4A4A','0F2832'),chest='vcoat',long=1,c=D(c3='2A2236',c4='C8973E'),tr=('2A2438','15101F'),shoe=[('2C2440','151024'),('15101F','0C0814')]))

# ---------------------------------------------------------------- cast of "You saved every hit for 10 years"
PEOPLE.update(
 magnus=D(sk='peach',hr=('3A3244','1C1626'),hair='wave',b=D(m=1.30,H=.555,sw=.238,hw=.150,neck=.050,Lu=.315,Ll=.28,Lt=.47,Ls=.45,hk=1.14,fk=1.1,hdk=1.08),nr=.058,q=D(long=1.03,jaw=1.16,chin=1.22,nose=1.22,es=.92,iris='3A7A9A',iris2='A0E0F4',bw=1.7,ba0=5,old=1,scar=1,tache=1,beard=('3A3244','1C1626')),top=('B8283E','6A1238'),chest='vcoat',long=1,fur=('F6EFE0','B8A8B8'),belt=1,ck=1.14,c=D(c3='1E1A2C',c4='F2C14E',lap='F2C14E'),tr=('2A2438','15101F'),shoe=[('2C2440','151024'),('F2C14E','A8702A')]),
 remi=D(sk='brown',hr=('2E2230','160F1C'),hair='locs',b=D(m=.88,H=.455,sw=.160,hw=.124,neck=.052,Lu=.262,Ll=.242,Lt=.40,Ls=.385,hdk=1.05),nr=.035,q=D(long=.98,jaw=.92,chin=.84,nose=.88,cheek=1,es=1.16,iris='7A4A1E',iris2='E0A048',bw=1.05,rosy=.3,gapt=1,phones=('3EC0C8','1C6E86')),top=('F08A34','A84A34'),chest='hoodie',c=D(c3='E2364C',c4='D8702A'),tr=('3A4470','1C2248'),shoe=[('F6F2FF','A69EC4'),('3EC0C8','1C6E86')]),
 zip=D(sk='deep',hr=('F6E08A','B89048'),hair='hawk',b=D(m=.86,H=.485,sw=.170,hw=.112,neck=.066,Lu=.30,Ll=.28,Lt=.50,Ls=.48,hdk=1.0),nr=.038,bare=1,q=D(long=1.02,jaw=.90,chin=.86,nose=.92,es=1.06,iris='4E8A2E',iris2='C8F06A',bw=.95,tilt=1.8,brow='2A1A20',nring=1),top=('C8F03E','6E9A2E'),chest='number',c=D(c3='2A2440',c4='F6F2FF'),tr=('2A2440','14101F'),shoe=[('E2364C','8A1F40'),('C8F03E','6E9A2E')]),
 bruna=D(sk='pale',hr=('D8683A','8E3428'),hair='braid',b=D(m=1.52,H=.54,sw=.262,hw=.172,belly=.030,neck=.046,Lu=.32,Ll=.285,Lt=.46,Ls=.44,hk=1.22,fk=1.12,hdk=1.04),nr=.062,bare=1,wrap=1,q=D(long=.98,jaw=1.16,chin=1.18,nose=1.12,fat=.35,es=.98,iris='4E8E6E',iris2='A8E0B8',bw=1.25,lash=1,freck=1,brow='8E3428',lip='C0605A',ln='5A2430'),top=('3E62C0','20306E'),chest='singlet',c=D(c3='F2C14E',c4='F6F2FF'),tr=('3E62C0','20306E'),shoe=[('F6F2FF','A69EC4'),('E2364C','8A1F40')]),
 sable=D(sk='brown',hr=('ECE8F8','A49CC8'),hair='long',b=D(m=.88,H=.50,sw=.172,hw=.130,neck=.070,Lu=.29,Ll=.265,Lt=.46,Ls=.445,hdk=1.0),nr=.0345,q=D(long=1.05,jaw=.88,chin=.80,nose=.96,es=1.08,iris='6A4AC0',iris2='C8A8FF',lash=1,mole=1,tilt=2.5,lip='6A2A5E',brow='8A82A8',bw=.85,ba0=2),top=('2E2A44','161228'),chest='blazer',c=D(c3='8A5AD8',c4='3E385C'),tr=('2E2A44','161228'),shoe=[('8A5AD8','4A2A86'),('15101F','0C0814')]))
def furcollar(b,cols):
    H=b['H'];C=[]
    for i,a in enumerate(np.radians(np.linspace(16,344,19))):C.append((np.sin(a)*(.118+.012*(i%2)),-np.cos(a)*.098+.012,H+.012-.030*np.cos(a)-.010*(i%2),.040+.006*(i%3)))
    for s in(-1,1):
        for j in range(5):C.append((s*(.062-.006*j),-.112-.012*min(j,2),H-.055-.052*j,.036-.003*j))
    return Part(lambda p:U(.006,*[np.linalg.norm(p-A(x,y,z),axis=1)-r for x,y,z,r in C]),(-.22,-.24,H-.36),(.22,.19,H+.13),.0060,['chest'],cols,1.)
def champbelt(b):
    f=trunkf(b,.034,None,-1.);z0=-.012;g=lambda p:np.maximum(f(p),np.abs(p[:,2]-z0)-.030)
    pl=lambda p:np.maximum(np.maximum(f(p)-.012,p[:,1]),np.hypot(p[:,0]/1.35,p[:,2]-z0)-.066)
    pr=lambda p:np.maximum(np.maximum(f(p)-.020,p[:,1]),np.hypot(p[:,0],p[:,2]-z0)-.024)
    B=(-.34,-.34,-.12);C=(.34,.26,.10);return[Part(g,B,C,.0070,['hips'],('2A2036','14101F'),1.),Part(pl,B,C,.0052,['hips'],('F6CC58','B47C2C'),1.),Part(pr,B,C,.0046,['hips'],('E2364C','8A1F40'),.8)]
def wraps(b,s_):
    T=b['Lu']+b['Ll'];return Part(lambda p:np.maximum(np.hypot(p[:,1],p[:,2])-np.interp(p[:,0],[T-.17,T],[.052*b['m']**.55,.036*b['m']**.55])-.0022*np.sin(p[:,0]*230+p[:,2]*30),np.abs(p[:,0]-(T-.085))-.080),(T-.19,-.10,-.10),(T+.01,.10,.10),.0050,['ua','fa'],('F6F2EA','B8AEC8'),.9,w=two(0,b['Lu'],.03))
def machine():   # GOLIATH: a boxing robot the size of a van
    ye=('F2B230','A8602A');st=('8C94B4','4A5080');dk=('3A3A5C','1C1A34');b=dict(m=1.9,belly=0.,H=.74,sw=.40,hw=.23,neck=-.02,Lu=.44,Ll=.44,Lt=.46,Ls=.46,hk=.02,fk=2.1,hdk=1.25);H=b['H'];P=[]
    P.append(Part(lambda p:np.maximum(U(.05,bx(p,(0,.0,H*.70),(.315,.205,H*.255),.075),bx(p,(0,-.03,H*.80),(.36,.170,H*.13),.060)),-bx(p,(0,-.25,H*.46),(.13,.06,.035),.010)),(-.42,-.28,H*.36),(.42,.26,H*1.10),.0090,['chest'],ye,1.25,[([((x,0,H*.93),(0,-1,0)),((x,0,H*.52),(0,-1,0))],.8) for x in(-.20,.20)]+[([((x,0,H*.60),(0,-1,0)) for x in(-.28,-.24,-.21)],.8)]))
    P.append(Part(lambda p:np.maximum(np.hypot(p[:,0],p[:,1])-.165-.012*np.cos(p[:,2]*110),np.abs(p[:,2]-H*.25)-.17),(-.20,-.20,.0),(.20,.20,H*.52),.0085,['hips','chest'],dk,1.,w=lambda p:(lambda a:np.stack([1-a,a],-1).astype(np.float32))(np.clip(p[:,2]/H/.45,0,1))))
    P.append(Part(lambda p:U(.03,bx(p,(0,0,-.02),(.215,.155,.075),.040),bx(p,(0,-.10,-.10),(.075,.045,.085),.025)),(-.26,-.20,-.23),(.26,.20,.10),.0085,['hips'],st,1.1))
    P.append(Part(lambda p:np.maximum(np.hypot(p[:,0],p[:,2]-H*.735)-.088,np.abs(p[:,1]+.205)-.035),(-.10,-.26,H*.56),(.10,-.15,H*.90),.0062,['chest'],st,1.1));P.append(Part(lambda p:np.maximum(np.hypot(p[:,0],p[:,2]-H*.735)-.062,np.abs(p[:,1]+.225)-.028),(-.08,-.27,H*.60),(.08,-.18,H*.86),.0058,['chest'],('FF5A4E','D8283E'),.9,gloss=.6))
    for x in(-.19,.19):P.append(Part(lambda p,x=x:np.maximum(np.hypot(p[:,0]-x,p[:,1]-.21)-.040,np.abs(p[:,2]-H*.98)-.15),(x-.06,.15,H*.72),(x+.06,.27,H*1.22),.0062,['chest'],dk,1.))
    hd=[Part(lambda p:np.maximum(U(.02,bx(p,(0,0,.105),(.105,.110,.085),.035),bx(p,(0,-.045,.045),(.080,.080,.045),.022)),-bx(p,(0,-.125,.120),(.085,.040,.020),.006)),(-.15,-.17,-.04),(.15,.15,.24),.0058,['head'],ye,1.1),Part(lambda p:bx(p,(0,-.085,.120),(.083,.014,.018),.005),(-.10,-.12,.09),(.10,-.05,.15),.0040,['head'],('FF6A5A','FF6A5A'),.6),Part(lambda p:np.minimum(*[np.maximum(np.hypot(p[:,1]-.01,p[:,2]-.11)-.045,np.abs(p[:,0]-s*.125)-.020) for s in(-1,1)]),(-.16,-.05,.05),(.16,.07,.17),.0052,['head'],st,.9),Part(lambda p:np.maximum(np.hypot(p[:,0],p[:,1])-.075,np.abs(p[:,2]+.02)-.05),(-.09,-.09,-.09),(.09,.09,.05),.0065,['chest'],dk,1.)][:3]
    Lu,T=b['Lu'],b['Lu']+b['Ll'];ar=[Part(lambda p:np.maximum(elp(p,(.02,0,.01),(.165,.175,.165)),-(p[:,2]+.085)),(-.17,-.20,-.12),(.21,.20,.20),.0080,['ua'],ye,1.2),Part(lambda p:np.hypot(p[:,1],p[:,2])*1.-.078-.008*np.cos(p[:,0]*75)+np.maximum(0,np.abs(p[:,0]-Lu*.5)-Lu*.42)*3,(-.02,-.12,-.12),(Lu+.06,.12,.12),.0080,['ua'],dk,1.),Part(lambda p:np.maximum(np.hypot(p[:,0]-Lu,p[:,1])-.100,np.abs(p[:,2])-.095),(Lu-.12,-.12,-.12),(Lu+.12,.12,.12),.0075,['fa'],st,1.1),Part(lambda p:U(.012,cone(p,(Lu+.13,0,0),(T-.075,0,0),.125,.150),np.maximum(np.hypot(p[:,1],p[:,2])-.172,np.abs(p[:,0]-(T-.055))-.030)),(Lu-.02,-.20,-.20),(T+.11,.20,.20),.0085,['fa'],ye,1.2,[([((T-.16,0,0),(0,-np.cos(a),np.sin(a))) for a in np.linspace(-1.2,1.2,7)],.8)])]
    fi=lambda p:np.maximum(U(.012,bx(p,(T+.10,0,0),(.095,.105,.115),.045),bx(p,(T+.135,-.095,.030),(.050,.035,.070),.025)),-np.minimum(*[np.maximum(np.abs(p[:,2]-z)-.004,.150-(p[:,0]-T)) for z in(-.040,.040)]));ar.append(Part(fi,(T-.03,-.17,-.15),(T+.23,.14,.15),.0062,['fa'],st,1.1,[([((T+x,0,z),(0,-1,0)) for x in(.09,.13,.17)],.9) for z in(-.040,.040)]))
    lt,LT=b['Lt'],b['Lt']+b['Ls'];lg=[Part(lambda p:np.hypot(p[:,1],p[:,2])-.092-.008*np.cos(p[:,0]*70)+np.maximum(0,np.abs(p[:,0]-lt*.5)-lt*.45)*3,(-.02,-.13,-.13),(lt+.05,.13,.13),.0085,['th'],dk,1.),Part(lambda p:np.maximum(np.hypot(p[:,0]-lt,p[:,1])-.110,np.abs(p[:,2])-.100),(lt-.13,-.13,-.12),(lt+.13,.13,.12),.0078,['sh'],st,1.1),Part(lambda p:U(.02,bx(p,(lt+.25,0,0),(.165,.125,.120),.045)),(lt+.05,-.16,-.16),(LT+.0,.16,.16),.0085,['sh'],ye,1.2)]
    sk=st;b.update(q=D(sk=sk,hr=dk),sk=sk,body=P,arm=[ar,ar],leg=[lg,lg],foot=shoe(2.1,[st,dk],1.1),head=hd,hs=sk,name='goliath',line=1.2);return b

# ---------------------------------------------------------------- the school cast of "You saved every hit for 10 years"
_bq=D(long=1.0,jaw=1.20,chin=1.26,nose=.74,es=.94,iris='3A8AC0',iris2='A8E4FF',bw=1.45,ba0=4,brow='A8742E',plast=1,tilt=.6)
PEOPLE.update(
 brock=D(sk='peach',hr=('F6D06A','B8822E'),hair='quiff',b=D(m=1.42,H=.565,sw=.248,hw=.150,neck=.045,Lu=.315,Ll=.285,Lt=.47,Ls=.455,hk=1.18,fk=1.12,hdk=1.06),nr=.060,q=_bq,tg=.019,top=('C8283E','741A3C'),slv=('F6F0E4','B4A8C4'),chest='varsity',c=D(c3='F2C14E',c4='F6F0E4'),tr=('3A5A9A','1E2E62'),shoe=[('F6F2FF','A69EC4'),('C8283E','741A3C')]),
 brock10=D(sk='peach',hr=('F6D06A','B8822E'),hair='quiff',b=D(m=1.62,H=.60,sw=.278,hw=.164,neck=.040,Lu=.335,Ll=.300,Lt=.49,Ls=.475,hk=1.26,fk=1.16,hdk=1.08),nr=.066,q=dict(_bq,jaw=1.24,chin=1.34,plast=0,scar=1,old=1,stub='B88A6A',tilt=1.),top=('3A2A6E','1C1440'),long=1,belt=1,chest='robe',c=D(c3='F2C14E',c4='F2C14E',lap='F2C14E'),tr=('F2C14E','A8702A'),shoe=[('F6F2FF','A69EC4'),('F2C14E','A8702A')]),
 dex=D(sk='pale',hr=('8A4A2E','4E2420'),hair='beanie',b=D(m=.80,H=.52,sw=.168,hw=.114,neck=.072,Lu=.315,Ll=.295,Lt=.51,Ls=.49,hdk=1.0),nr=.034,q=D(long=1.12,jaw=.84,chin=.86,nose=1.38,es=1.0,iris='6A8A3E',iris2='C0E07A',bw=.95,ba0=5,freck=1,gapt=1,bag=.5,hat=('7A8AA8','465478'),hat2=('5A6A8E','303C62')),top=('4E7A4A','284A3A'),chest='hoodie',c=D(c3='F2C14E',c4='3E643E'),hood=('3E643E','1E3A2E'),tr=('5A5060','302A40'),shoe=[('2C2440','151024'),('F6F2FF','A69EC4')]),
 gia=D(sk='olive' if 'olive' in SKN else 'tan',hr=('2A2036','120C1C'),hair='pony',b=D(m=.90,H=.49,sw=.170,hw=.138,neck=.068,Lu=.285,Ll=.26,Lt=.46,Ls=.445,hdk=1.02),nr=.0345,q=D(long=1.02,jaw=.88,chin=.80,nose=.86,es=1.12,iris='5A3A22',iris2='B07A3A',lash=1,lip='D8406A',tilt=3.0,brow='2A2036',bw=1.0,ba0=3,hoop=('F2C14E','A8702A'),gum=1),top=('2C2640','14101F'),chest='biker',c=D(c3='F06AA8',c4='463C62'),tr=('8A9AC8','4E5A94'),shoe=[('F06AA8','A03A78'),('F6F2FF','A69EC4')]),
 wren=D(sk='light' if 'light' in SKN else 'pale',hr=('2C2848','14122A'),hair='bob',b=D(m=.84,H=.445,sw=.156,hw=.126,neck=.060,Lu=.255,Ll=.235,Lt=.39,Ls=.375,hdk=1.07),nr=.033,q=D(long=.96,jaw=.90,chin=.76,nose=.70,cheek=1,es=1.14,iris='4A3222',iris2='9A6A3A',lash=1,lip='B8586A',brow='2C2848',bw=.8,rosy=.35,gl=('E2364C','8A1F40')),top=('F2C04A','B07C2C'),chest='cardi',c=D(c3='F6F2FF',c4='5A8AC8'),tr=('4A4E7E','262A50'),shoe=[('8A4A3A','4A2430'),('2A2040','151024')]),
 nico=D(sk='tan',hr=('B8542E','6E2A26'),hair='messy',b=D(m=.80,H=.37,sw=.136,hw=.108,neck=.042,Lu=.205,Ll=.190,Lt=.29,Ls=.275,hk=.88,fk=.92,hdk=1.13),nr=.030,q=D(long=.92,jaw=.94,chin=.80,nose=.62,cheek=1,es=1.26,gap=1.06,iris='3E8A4E',iris2='A0E08A',freck=1,gapt=1,rosy=.5,brow='8A3A26',bw=1.05),top=('5ABF8A','2A7A66'),chest='dino',c=D(c3='F6F2FF',c4='47A878'),hood=('47A878','246A58'),sm=1,tr=('E8A04A','A0602E'),shoe=[('E2364C','8A1F40'),('F6F2FF','A69EC4')]))
def machine():   # GOLIATH: iron, soot and fire. arms to the knees, a furnace for a chest, a jaw full of bars
    ir=('4A4666','1E1A34');st=('7E7A9E','3A3660');dk=('2A2640','100C1E');rd=('A02A34','4A1030');fi=('FFC04A','FF8A2E');fr=('FF6A2E','E03A2A');b=dict(m=2.4,belly=0.,H=.86,sw=.52,hw=.25,neck=-.10,Lu=.58,Ll=.60,Lt=.42,Ls=.42,hk=.02,fk=2.5,hdk=1.5);H=b['H'];P=[];q=lambda f,lo,hi,s,bn,c,l=1.1,L=(),**k:Part(f,lo,hi,s,bn,c,l,L,**k)
    body=lambda p:U(.09,elp(p,(0,.02,H*.76),(.50,.31,H*.27)),elp(p,(0,.15,H*.96),(.36,.24,.17)),bx(p,(0,-.10,H*.62),(.27,.17,H*.17),.09))
    fur=lambda p:bx(p,(0,-.32,H*.60),(.170,.14,.115),.045)
    P.append(q(lambda p:np.maximum(body(p),-fur(p)),(-.60,-.40,H*.34),(.60,.46,H*1.24),.0115,['chest'],ir,1.35,[([((x*s,0,H*z),(0,-1,0)) for x,z in((.05,.985),(.20,.93),(.30,.80),(.33,.62))],1.) for s in(-1,1)]))
    P.append(q(lambda p:np.maximum(bx(p,(0,-.235,H*.60),(.185,.03,.130),.03),-9),(-.24,-.30,H*.38),(.24,-.16,H*.80),.0090,['chest'],fi,.6,gloss=.0))
    for i,x in enumerate(np.linspace(-.135,.135,5)):P.append(q(lambda p,x=x:cone(p,(x,-.300,H*.60-.135),(x*1.04,-.315,H*.60+.135),.0155,.0155),(x-.04,-.36,H*.60-.17),(x+.04,-.26,H*.60+.17),.0062,['chest'],dk,.9))
    P.append(q(lambda p:np.maximum(np.maximum(body(p)-.020,-bx(p,(0,-.32,H*.60),(.180,.30,.125),.045)),bx(p,(0,-.32,H*.60),(.215,.30,.160),.055)),(-.26,-.44,H*.36),(.26,-.05,H*.84),.0085,['chest'],rd,1.2))
    P.append(q(lambda p:np.maximum(np.hypot(p[:,0],p[:,1]-.02)-.175-.016*np.cos(p[:,2]*95),np.abs(p[:,2]-H*.22)-.20),(-.22,-.22,-.05),(.22,.26,H*.50),.0100,['hips','chest'],dk,1.,w=lambda p:(lambda a:np.stack([1-a,a],-1).astype(np.float32))(np.clip(p[:,2]/H/.40,0,1))))
    P.append(q(lambda p:U(.03,bx(p,(0,0,-.03),(.240,.175,.085),.045),bx(p,(0,-.12,-.13),(.085,.055,.11),.03)),(-.29,-.23,-.29),(.29,.23,.10),.0095,['hips'],st,1.2))
    for s in(-1,1):
        P.append(q(lambda p,s=s:np.maximum(cone(p,(s*.20,.30,H*.90),(s*.27,.38,H*1.42),.062,.052),-cone(p,(s*.262,.37,H*1.36),(s*.29,.40,H*1.55),.036,.036)),(s*.235-.16,.20,H*.80),(s*.235+.16,.50,H*1.50),.0085,['chest'],dk,1.1))
        for j,(x,y,z,dx,dz) in enumerate(((.30,-.10,1.02,.05,.20),(.40,.03,.99,.10,.21),(.47,.15,.93,.16,.17))):P.append(q(lambda p,s=s,x=x,y=y,z=z,dx=dx,dz=dz:cone(p,(s*x,y,H*z),(s*(x+dx),y-.02,H*z+dz),.052,.004),(s*(x+dx/2)-.14,y-.09,H*z-.07),(s*(x+dx/2)+.14,y+.07,H*z+dz+.03),.0075,['chest'],('E8E0F0','8A80AC'),1.1))
    O=A(0,-.150,-.020)   # the head hangs forward, low between the shoulders
    m=lambda f:(lambda p:f(p-O));hb=lambda p:U(.018,bx(p,(0,0,.130),(.098,.105,.070),.040),bx(p,(0,-.030,.045),(.088,.095,.050),.030));mo=lambda p:bx(p,(0,-.120,.036),(.070,.060,.030),.010)
    ey=lambda p:np.minimum(*[bx(np.stack([(p[:,0]-s*.046)*.94+s*(p[:,2]-.118)*.34,p[:,1]+.112,(p[:,2]-.118)*.94-s*(p[:,0]-s*.046)*.34],1),(0,0,0),(.034,.040,.0135),.005) for s in(-1,1)])
    hd=[q(m(lambda p:np.maximum(np.maximum(hb(p),-mo(p)),-ey(p))),(-.14,-.32,-.05),(.14,.0,.23),.0052,['head'],ir,1.2),q(m(lambda p:np.minimum(bx(p,(0,-.078,.036),(.072,.012,.032),.004),bx(p,(0,-.084,.118),(.088,.010,.036),.004))),(-.12,-.27,-.04),(.12,-.20,.16),.0045,['head'],fi,.4)]
    hd+=[q(m(lambda p:np.minimum.reduce([cone(p,(x,-.122,.068 if u else .004),(x,-.128,.030 if u else .040),.0120,.0025) for u in(0,1) for x in np.linspace(-.054+.009*u,.054-.009*u,6-u)])),(-.09,-.31,-.05),(.09,-.24,.07),.0036,['head'],('F2ECF8','9A90B8'),.7),q(m(lambda p:np.maximum(U(.012,bx(p,(0,-.088,.158),(.092,.042,.016),.012),bx(p,(0,-.105,.120),(.013,.030,.040),.010)),-9)),(-.13,-.32,.03),(.13,-.13,.19),.0050,['head'],rd,1.)]
    for s in(-1,1):hd.append(q(m(lambda p,s=s:np.minimum(cone(p,(s*.085,.02,.165),(s*.165,.02,.205),.030,.024),cone(p,(s*.165,.02,.205),(s*.200,-.03,.310),.024,.003))),(s*.14-.12,-.24,.09),(s*.14+.12,-.05,.34),.0052,['head'],('E8E0F0','8A80AC'),1.1))
    Lu,T=b['Lu'],b['Lu']+b['Ll'];ar=[q(lambda p:np.maximum(U(.02,elp(p,(.04,0,.02),(.235,.230,.215)),elp(p,(.10,0,.02),(.18,.20,.18))),-(p[:,2]+.13)),(-.22,-.26,-.16),(.31,.26,.27),.0100,['ua'],ir,1.3,[([((.04+.02*j,0,0),(0,-np.cos(a),np.sin(a))) for a in np.linspace(-.5,1.3,7)],1.) for j in(-4,5)]),
     q(lambda p:np.hypot(p[:,1],p[:,2])-.105-.012*np.cos(p[:,0]*62)+np.maximum(0,np.abs(p[:,0]-Lu*.55)-Lu*.42)*3,(.0,-.15,-.15),(Lu+.07,.15,.15),.0095,['ua'],dk,1.),q(lambda p:np.maximum(np.hypot(p[:,0]-Lu,p[:,1])-.125,np.abs(p[:,2])-.120),(Lu-.15,-.15,-.15),(Lu+.15,.15,.15),.0090,['fa'],st,1.2),
     q(lambda p:U(.02,cone(p,(Lu+.16,0,0),(T-.10,0,0),.150,.215),np.maximum(np.hypot(p[:,1],p[:,2])-.240,np.abs(p[:,0]-(T-.09))-.040)),(Lu-.02,-.27,-.27),(T+.10,.27,.27),.0110,['fa'],ir,1.3,[([((T-.24,0,0),(0,-np.cos(a),np.sin(a))) for a in np.linspace(-1.2,1.2,7)],.9)]),
     q(lambda p:np.maximum(np.hypot(p[:,1],p[:,2])-.225,np.abs(p[:,0]-(T-.155))-.014),(T-.20,-.25,-.25),(T-.12,.25,.25),.0085,['fa'],fr,.8)]
    fist=lambda p:np.maximum(U(.016,bx(p,(T+.13,0,0),(.150,.165,.185),.060),bx(p,(T+.17,-.150,.05),(.080,.055,.110),.035)),-np.minimum.reduce([np.maximum(np.abs(p[:,2]-z)-.006,.215-(p[:,0]-T)) for z in(-.085,0,.085)]))
    ar.append(q(fist,(T-.05,-.26,-.22),(T+.32,.20,.22),.0090,['fa'],st,1.3,[([((T+x,0,z),(0,-1,0)) for x in(.10,.17,.24)],1.1) for z in(-.085,0,.085)]));ar.append(q(lambda p:np.minimum.reduce([cone(p,(T+.265,.02,z),(T+.355,.02,z),.036,.006) for z in(-.128,-.043,.043,.128)]),(T+.20,-.06,-.19),(T+.38,.10,.19),.0070,['fa'],('E8E0F0','8A80AC'),1.))
    lt,LT=b['Lt'],b['Lt']+b['Ls'];lg=[q(lambda p:np.hypot(p[:,1],p[:,2])-.120-.012*np.cos(p[:,0]*62)+np.maximum(0,np.abs(p[:,0]-lt*.5)-lt*.45)*3,(-.02,-.17,-.17),(lt+.06,.17,.17),.0100,['th'],dk,1.),q(lambda p:np.maximum(np.hypot(p[:,0]-lt,p[:,1])-.135,np.abs(p[:,2])-.130),(lt-.16,-.16,-.16),(lt+.16,.16,.16),.0090,['sh'],rd,1.2),q(lambda p:U(.03,cone(p,(lt+.14,0,0),(LT-.05,0,0),.125,.175)),(lt+.0,-.21,-.21),(LT+.12,.21,.21),.0100,['sh'],ir,1.3,[([((lt+.24,0,0),(0,-np.cos(a),np.sin(a))) for a in np.linspace(-1.2,1.2,7)],.9)])]
    b.update(q=D(sk=st,hr=dk),sk=st,body=P,arm=[ar,ar],leg=[lg,lg],foot=shoe(2.5,[st,dk],1.2),head=hd,hs=st,name='goliath',line=1.3);return b

# ---------------------------------------------------------------- the hits show on his body: ink soaks in, climbs, and he gets bigger
VEINS=[[(.30,8),(.24,30),(.17,18),(.10,40),(.03,24)],[(.36,-30),(.28,-46),(.20,-30),(.12,-52),(.05,-36)],[(.24,30),(.20,58),(.14,74)],[(.40,22),(.34,10),(.30,8)],[(.17,18),(.13,-4),(.08,-14)]]
def veined(b,s_,sk,sh,stage):
    f=armf(b);g=lambda t,a:((t,0,0),(0,-np.cos(np.radians(a)),np.sin(np.radians(a))));P=armpart(b,sk,1.5,0);n=[0,0,1,2,4][stage]
    if n:
        w=[0,0,1.4,1.9,2.4][stage];X=Part(f,(-.09,-.11,-.11),(b['Lu']+b['Ll']+.03,.11,.11),.02,['ua','fa'],sk,1.5,[([g(t+.012*s_,a) for t,a in v],w*(1 if i<2 else .7)) for i,v in enumerate(VEINS[:n])],w=two(0,b['Lu'],.034));P.L=P.L+X.L
    e=.138 if b['m']<2 else .118;sf=lambda p:np.maximum(np.maximum(f(p)-.0085-.003*np.clip((p[:,0]-e+.05)/.05,0,1),p[:,0]-e),-(p[:,0]+.045)*.0-1.)
    return [P,Part(sf,(-.13,-.17,-.17),(e+.015,.17,.17),.0065,['ua','fa'],sh,1.5,[([g(e-.012,a) for a in np.linspace(-80,80,7)],.6)],w=two(0,b['Lu'],.034))]
def headveins(c,v,flow=0):   # head circle radius 1, y down.  flow 1 = still picture; flow (splat, head, tail) = ink on the move
    from rig import taper
    if not flow:return
    sz,hd,tl=flow if isinstance(flow,tuple) else (1.,1.,0.)
    if sz<=.01 and hd-tl<.03:return
    c.save();c.clipPath(ell(0,0,.985,.985),skia.ClipOp.kIntersect,True);q=resamp(np.array([(-.60,.30),(-.70,.46),(-.52,.60),(-.44,.76),(-.22,.84),(-.12,1.02)]),60)
    if sz>.01:c.drawPath(spline([(-.60+(.20 if i%2 else .30)*sz*math.cos(i*.5236),.26+(.15 if i%2 else .25)*sz*math.sin(i*.5236)) for i in range(12)],True,.5),fillp('241D38'))
    a,b=int(tl*59),int(hd*59)
    if b-a>3:
        w=np.interp(np.arange(a,b+1)/59,[0,.4,.75,1],[.150,.110,.100,.130]);w[-min(6,len(w)):]*=np.linspace(1,.75,min(6,len(w)))
        if tl>0:w*=np.clip(np.linspace(.25,3,len(w)),0,1)
        c.drawPath(taper(q[a:b+1],w),fillp('241D38'))
        for i,(x,y) in enumerate(((-.90,.30),(-.30,.50),(-.62,.86))):
            k=7+16*i
            if a<=k<b:u=min(1,(b-k)/12);p=q[k]+(np.array([x,y])-q[k])*u;c.drawPath(taper(np.array([q[k],p]),[.060,.006]),fillp('241D38'))
        c.drawPath(spline(q[a:b+1:3],False),strk('8E6AFF',.060));c.drawPath(spline(q[a:b+1:3],False),strk('E6DCFF',.026))
    c.restore()

# ---------------------------------------------------------------- faces in the corridor
PEOPLE.update(
 amal=D(sk='tan',hr=('4AA8B8','236A86'),hair='hijab',b=D(m=.90,H=.47,sw=.166,hw=.136,neck=.062,Lu=.27,Ll=.25,Lt=.43,Ls=.41,hdk=1.03),nr=.034,q=D(long=1.0,jaw=.90,chin=.80,nose=.90,es=1.14,iris='5A3A22',iris2='B07A3A',lash=1,lip='B8506A',brow='3A2430',bw=.95),top=('B89AE0','6E50A0'),chest='cardi',c=D(c3='F6F2FF',c4='F2C14E'),tr=('3A3A62','1C1C3E'),shoe=[('F6F2FF','A69EC4'),('4AA8B8','236A86')]),
 omari=D(sk='deep',hr=('2A2030','120C1A'),hair='curls',b=D(m=1.30,H=.50,sw=.212,hw=.166,belly=.085,neck=.045,Lu=.28,Ll=.255,Lt=.41,Ls=.40,hk=1.08,hdk=1.08),nr=.052,q=D(long=.96,jaw=1.06,chin=1.0,nose=1.05,fat=.9,cheek=1,es=1.04,iris='4A2C1C',iris2='9A6A3A',bw=1.2,phones=('F2C14E','A8702A')),top=('3E9AD0','1E5A92'),chest='tee',c=D(c3='F6F2FF'),tr=('6A5A4A','3A2E30'),shoe=[('E2364C','8A1F40'),('F6F2FF','A69EC4')]),
 kit=D(sk='pale',hr=('6AD85A','2E8A4E'),hair='hawk',b=D(m=.86,H=.485,sw=.168,hw=.116,neck=.066,Lu=.285,Ll=.265,Lt=.46,Ls=.445,hdk=1.02),nr=.034,q=D(long=1.04,jaw=.92,chin=.90,nose=1.0,es=1.08,iris='6A6A8A',iris2='C8C8E8',bw=.9,lash=1,nring=1,tilt=1.5,brow='2A2036',lip='4A2A5A',bag=.7),top=('2A2440','100C1E'),chest='biker',c=D(c3='E2364C',c4='443A60'),tr=('B82E44','6A1632'),shoe=[('1E1A30','0C0816'),('8A94B0','4A5080')]),
 priya=D(sk='brown',hr=('241C2E','0E0A16'),hair='braid',b=D(m=.88,H=.465,sw=.160,hw=.132,neck=.064,Lu=.265,Ll=.245,Lt=.42,Ls=.405,hdk=1.04),nr=.033,q=D(long=1.0,jaw=.88,chin=.80,nose=.92,es=1.16,iris='4A2C1C',iris2='A06A34',lash=1,lip='A8405A',brow='241C2E',bw=.95,hoop=('F2C14E','A8702A')),top=('F07A4A','A8403E'),chest='hoodie',c=D(c3='4AA8B8',c4='D8603A'),hood=('D8603A','8A3038'),tr=('4A6AA8','243A72'),shoe=[('F6F2FF','A69EC4'),('F07A4A','A8403E')]),
 sven=D(sk='pale',hr=('E8D8A0','A88E5A'),hair='slick',b=D(m=.92,H=.58,sw=.186,hw=.122,neck=.074,Lu=.34,Ll=.315,Lt=.56,Ls=.54,hdk=1.02),nr=.038,q=D(long=1.12,jaw=.96,chin=1.0,nose=.95,es=.96,iris='3E8AB0',iris2='A8E0F4',bw=1.0,gl=('2C2240','17112A'),brow='A88E5A'),top=('F6F2FF','A8A0C8'),chest='zip',c=D(c3='E2364C'),tr=('2E3866','161C40'),shoe=[('3E8F8A','205458'),('F6F2FF','A69EC4')]),
 lulu=D(sk='peach',hr=('F08AC0','A84A8E'),hair='puffs',b=D(m=.84,H=.42,sw=.150,hw=.122,neck=.054,Lu=.24,Ll=.22,Lt=.37,Ls=.355,hdk=1.08),nr=.032,q=D(long=.94,jaw=.90,chin=.76,nose=.66,cheek=1,es=1.22,iris='3E9A78',iris2='9ADCA8',lash=1,rosy=.5,tie=('5AC8E8','2A7AA8'),lip='D8507A',bw=.85),top=('F6E9D2','B8A0A8'),chest='dung',c=D(c3='5AC8E8',c4='8A5AB0'),tr=('8A5AB0','523074'),shoe=[('F2C14E','A8702A'),('F6F2FF','A69EC4')],sm=1),
 jay=D(sk='brown',hr=('2E2230','160F1C'),hair='locs',b=D(m=1.12,H=.53,sw=.210,hw=.136,neck=.056,Lu=.305,Ll=.28,Lt=.48,Ls=.46,hk=1.08,hdk=1.03),nr=.046,q=D(long=1.04,jaw=1.04,chin=1.02,nose=.98,es=1.0,iris='5A3A22',iris2='B07A3A',bw=1.2),top=('2E8FA6','164E68'),slv=('F6F0E4','B4A8C4'),tg=.017,chest='number',c=D(c3='F6F0E4',c4='F2C14E'),tr=('5A5478','2E2A4C'),shoe=[('F6F2FF','A69EC4'),('2E8FA6','164E68')]))
# ---- people of the ten years
def _v(n,b=None,q=None,**k):o=dict(PEOPLE[n]);o['b']=dict(o['b'],**(b or {}));o['q']=dict(o['q'],**(q or {}));o.update(k);return o
PEOPLE.update(
 biglen=_v('rocco',b=D(m=1.60,H=.60,sw=.285,hw=.190,belly=.098,Lt=.46,Ls=.45,hk=1.30,fk=1.2),q=dict(tache=1,band=('F2C14E','A8702A'),brow='A6A2BC',stub='8A7A8A',scar=0,plast=1,old=1),sk='tan' if 'tan' in str(PEOPLE) else 'peach',hr=('D6D2E4','8C86A8'),bare=1,wrap=1,top=('E2364C','8A1F40'),chest='singlet',c=D(c3='F6F2FF',c4='F2C14E'),tr=('2A2A50','15122C'),shoe=[('E2364C','8A1F40'),('F6F2FF','A69EC4')]),
 moss=_v('rocco',b=D(m=1.18,H=.55,belly=.055,sw=.225),q=dict(beard=('A8583A','5E2A24'),hat=('F2C14E','A8702A'),hat2=('F6D88A','B8822E'),scar=0,brow='7A3A28',old=1),hr=('A8583A','5E2A24'),hair='beanie',top=('F0963C','A8502A'),chest='zip',c=D(c3='E8FF9A'),tr=('3E4A78','1E2448'),shoe=[('8A5A3A','4E2E22'),('2A2440','15101F')]),
 dex10=_v('dex',b=D(m=1.02,H=.54,sw=.200),q=dict(old=1,stub='8A7466'),top=('E6EAF6','9A9CC4'),chest='zip',c=D(c3='F2C14E'),tr=('D8DCF0','8E90BC'),shoe=[('F2C14E','A8702A'),('E2364C','8A1F40')]),
 gia10=_v('gia',b=D(m=1.42,H=.55,sw=.240,hw=.155,Lu=.31,Ll=.285,hk=1.16,neck=.050),q=dict(gum=0,old=1),top=('E86A9A','9A3468'),bare=1,wrap=1,chest='singlet',c=D(c3='F2C14E',c4='F6F2FF'),tr=('4A4470','241E44')),
 wren10=_v('wren',b=D(H=.54,Lt=.46,Ls=.44),top=('F2C14E','B07A2C')))
PEOPLE['gia_pop']=_v('gia',q=dict(gum=0))
