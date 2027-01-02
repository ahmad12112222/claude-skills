"""THE CLEAN LOOK, measured off the films the user wants to match.  Plain dark eyes, flat pale faces, flat saturated clothes with one wide pale streak, one even navy line, fat sleeves in two pieces, hands that are always doing something.
Ours are our own people.  Pup gives the drawing tools, the hair and the walking legs."""
from puppet import *
from puppet import C,mix,V,rot
LN_='1E0B5A';SKN='EFE6F4';LIL='C9B8E4'
import puppet as _p
TA=dict(man=dict(R=.140,hc=.858,sh=.712,sw=.088,tb=.398,tw=.106,leg=.088,arm=.080,u=.140,l=.130,hand=.050,foot=.080),woman=dict(R=.146,hc=.850,sh=.700,sw=.080,tb=.402,tw=.100,leg=.080,arm=.072,u=.136,l=.126,hand=.046,foot=.074),
 kid=dict(R=.178,hc=.820,sh=.640,sw=.090,tb=.322,tw=.116,leg=.092,arm=.084,u=.126,l=.116,hand=.053,foot=.088),small=dict(R=.225,hc=.770,sh=.540,sw=.092,tb=.240,tw=.116,leg=.090,arm=.080,u=.106,l=.096,hand=.050,foot=.086))
class Toi(Pup):
    def __init__(s,**o):super().__init__(**o);s.a=TA[o.get('age','kid')]
    @property
    def lw(s):return s._lw
    @lw.setter
    def lw(s,v):s._lw=max(1.6,.0062*s.k*(s.a['R']/.178)**.35)
    def line(s,p,w=1.,col=LN_,a=1.,blur=0):super().line(p,w,LN_ if col==_p.LN else col,a,blur)
    def shape(s,p,col,sh=None,edge=.020,inner=None,w=1.,hi=.10):   # flat, with the far edge a soft shade deeper
        c=s.c;c.save();c.clipPath(p,doAntiAlias=True);s.fill(p,col)
        if edge>.004:
            d=max(edge,.014)*s.k*1.5;c.save();c.translate(-d*.62,-d*.30);c.drawPath(p,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=d*1.5,Color=C(mix(col,'1A0A6A',.34),.55),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,d*.50)));c.restore()
        if inner:inner()
        c.restore();s.line(p,w)
    def streak(s,a,b,w,col,al=.34):s.fill(s.tube([a,b],w,1,0),mix(col,'FFFFFF',.72),al)   # one wide pale band, round at both ends
    # ---- hands: fat fingers, each its own piece
    def hand(s,h,d,kind,flip=1,z=1.):
        k=s.a['hand']*z;d=V(*d)/(np.linalg.norm(d)+1e-9);n=V(-d[1],d[0])*flip;Q=lambda x,y:V(*h)+(n*x+d*y)*k;sk=s.o.get('skin',SKN);one=lambda P,w:(lambda z_:(s.fill(z_,sk),s.line(z_,.92)))(s.tube([Q(*q) for q in P],w*k,1,len(P)>2))
        if kind=='open':
            for x,y,a in((-.62,.55,-1.08),(-.22,.72,-.36),(.20,.72,.34),(.60,.52,1.02)):one([(x,.10),(a,1.50+.30*(y-.5))],.52)
            pal=s.oval(Q(0,.02),.90*k,.84*k,math.degrees(math.atan2(d[1],d[0]))-90);s.fill(pal,sk);s.line(pal,.92);[s.fill(s.tube([Q(x,.14),Q(x*.60+a*.40,.80)],.42*k,1,0),sk) for x,a in((-.62,-1.08),(-.22,-.36),(.20,.34),(.60,1.02))];one([(.52,-.22),(1.30,.30)],.50);s.fill(s.tube([Q(.34,-.24),Q(.72,-.10)],.36*k,1,0),sk);return
        pal=s.oval(Q(0,-.04),.90*k,.84*k,math.degrees(math.atan2(d[1],d[0]))-90);s.fill(pal,sk);s.line(pal,.92)
        if kind=='point':one([(.36,.16),(.38,1.62)],.60);[one([(x,.30),(x,.74)],.60) for x in(-.52,-.06)];one([(.68,-.14),(.10,.24)],.54);return
        if kind=='grip':[one([(.60,y),(-.48,y+.05)],.60) for y in(.58,.08)];one([(.56,-.40),(-.12,-.34)],.54);return
        L=dict(relax=(.26,1.02),fist=(.24,.66),flat=(.2,1.32)).get(kind,(.26,.98))
        for x in(-.56,.56,.0):one([(x,L[0]),(x*.84,L[1]-(.16 if abs(x)>.5 else 0))],.64)
        one([(.80,-.24),(.66,.34)],.54)
    # ---- clothes
    def sleeve(s,q,S,e,h,kind,flip,ang):
        o,a=s.o,s.a;w=a['arm'];col=o['topc'];d=(h-e)/(np.linalg.norm(h-e)+1e-9);hd=d if ang is None else V(math.cos(math.radians(ang)),math.sin(math.radians(ang)));u=(e-S)/(np.linalg.norm(e-S)+1e-9);n=V(-d[1],d[0]);m=V(-u[1],u[0]);m=m if m[0]<0 else -m;n_=n if n[0]<0 or (abs(n[0])<.3 and n[1]>0) else -n;dk=mix(col,'14066A',.40)
        s.hand(h+d*.018,hd,kind,flip)
        if o.get('short'):
            z=s.tube([S+u*.02,e,h],w*.66,1,1);sk=o.get('skin',SKN);s.shape(z,sk,edge=.010);s.hand(h+d*.018,hd,kind,flip);z=s.tube([S,S+u*a['u']*.62],w*1.06,1,0);s.shape(z,col,edge=.016,inner=lambda:s.streak(S+u*.004+m*w*.14,S+u*a['u']*.42+m*w*.14,w*.30,col));return
        up=s.tube([S,S+u*(a['u']-.004)],w*1.05,1,0);s.shape(up,col,edge=.012,inner=lambda:(s.fill(s.tube([S+u*a['u']*.10-m*w*.15,S+u*a['u']*.72-m*w*.15],w*.40,1,0),mix(col,'2A0630',.30),.62),s.streak(S+u*a['u']*.10+m*w*.20,S+u*a['u']*.66+m*w*.20,w*.24,col,.42)))
        fo=s.tube([e-d*.004,h-d*.020],w*.98,1,0);fc=mix(col,'2A0630',.20);s.shape(fo,fc,edge=.014,inner=lambda:(s.streak(e+d*a['l']*.12+n_*w*.15,e+d*a['l']*.58+n_*w*.15,w*.24,col,.28),[s.ln([e+d*(.006+.020*j)-n_*w*.46,e+d*(.014+.018*j)-n_*w*.12],.55,dk,.8) for j in(0,1)]))
        cc=o.get('cuffc',mix(col,'1A0440',.26));cu=s.poly([h-d*.026+n*w*.50,h+d*.006+n*w*.46,h+d*.006-n*w*.46,h-d*.026-n*w*.50],.014);s.shape(cu,cc,edge=.006,w=.92,inner=(lambda:[s.ln([h-d*.022+n*w*x,h+d*.002+n*w*x],.45,mix(cc,'14066A',.5)) for x in(-.24,0,.24)]) if o['top'] in('hoodie',) else None)
    def torso(s,p):
        o,a=s.o,s.a;tr=s.tr;sl=.80 if s.sd else 1.;sw,tw,sh,tb=a['sw']*sl,a['tw']*sl,a['sh'],a['tb'];col=o['topc'];t=o['top'];tu=s.t*.026 if not s.sd else s.sd*.020;dk=mix(col,'14066A',.42);X=lambda x,y:tr((x+tu,y));zz=lambda q:tb+(sh-tb)*q;lng=.050 if t in('blazer','coat') else 0
        body=s.path([tr((-sw*.55,sh+.014)),tr((sw*.55,sh+.014)),tr((sw*1.04,sh-.036)),tr((tw*1.02,(sh+tb)/2)),tr((tw*1.06,tb+.014-lng)),tr((tw*.90,tb-.014-lng)),tr((-tw*.90,tb-.014-lng)),tr((-tw*1.06,tb+.014-lng)),tr((-tw*1.02,(sh+tb)/2)),tr((-sw*1.04,sh-.036))],1,.70);bk=p.get('back')
        def inn():
            s.streak(tr((-tw*.62,zz(.74))),tr((-tw*.72,zz(.30))),tw*.20,col,.26)
            if t in('hoodie','tee','jumper'):s.ln([tr((-tw*1.2,zz(.10)-lng)),X(0,zz(.055)-lng),tr((tw*1.2,zz(.10)-lng))],.9)
            if bk:s.ln([X(0,zz(.9)),X(0,zz(.15))],.5,dk,.6) if t in('blazer','coat') else 0;return
            if t=='hoodie':pk=s.path([X(-tw*.62,zz(.12)),X(-tw*.42,zz(.44)),X(tw*.42,zz(.44)),X(tw*.62,zz(.12))],0,.25);s.fill(pk,dk,.16);s.line(pk,.95)
            if t=='blazer':
                s.fill(s.path([X(-sw*.46,sh+.03),X(sw*.46,sh+.03),X(sw*.20,zz(.46)),X(0,zz(.36)),X(-sw*.20,zz(.46))],1,.1),o.get('under','FBF7FF'))
                if o.get('tie'):z=s.path([X(-.016,sh),X(.016,sh),X(.011,sh-.026),X(.022,zz(.50)),X(0,zz(.40)),X(-.022,zz(.50)),X(-.011,sh-.026)],1,.1);s.fill(z,o['tie']);s.line(z,.7)
                for q in(-1,1):l=s.path([X(q*sw*.40,sh+.022),X(q*sw*.92,zz(.72)),X(q*sw*.62,zz(.66)),X(q*.004,zz(.34)),X(q*sw*.26,zz(.78))],1,.12);s.fill(l,mix(col,'FFFFFF',.10));s.line(l,.85);s.line(s.poly([X(q*tw*.30,zz(.14)),X(q*tw*.80,zz(.16)),X(q*tw*.80,zz(.07)),X(q*tw*.30,zz(.05))],.004),.75)
                s.ln([X(0,zz(.34)),X(0,tb-lng-.01)],.85);[s.fill(s.oval(X(.018,zz(q)),.008,.008),o.get('btn','F2C14E')) for q in(.24,.06)]
            if t=='cardi':
                s.fill(s.path([X(-sw*.42,sh+.03),X(sw*.42,sh+.03),X(0,zz(.42))],1,.1),o.get('under','FBF7FF'));s.line(s.path([X(-sw*.44,sh+.02),X(0,zz(.42)),X(sw*.44,sh+.02)],0,.1),.9);s.ln([X(0,zz(.42)),X(0,tb-.02)],.9);[s.fill(s.oval(X(.018,zz(q)),.008,.008),o.get('btn','F2C14E')) for q in(.32,.16)];s.ln([tr((-tw*1.2,zz(.09))),X(0,zz(.05)),tr((tw*1.2,zz(.09)))],.8)
            if o.get('check'):[s.ln([tr((-tw*1.2,zz(q))),tr((tw*1.2,zz(q)))],1.6,mix(col,'FFFFFF',.35),.5) for q in(.3,.55,.8)];[s.ln([X(x*tw,zz(1.)),X(x*tw,zz(0))],1.6,mix(col,'FFFFFF',.35),.5) for x in(-.6,-.1,.4,.85)]
            if o.get('stripe'):[s.fill(s.path([tr((-tw*1.3,zz(q))),tr((tw*1.3,zz(q))),tr((tw*1.3,zz(q+.11))),tr((-tw*1.3,zz(q+.11)))],1,.0),o['stripe']) for q in(.14,.38,.62,.86)]
            if o.get('dung'):
                g=o['legc'];bb=s.path([X(-tw*.56,zz(.72)),X(tw*.56,zz(.72)),X(tw*.66,zz(.34)),tr((tw*1.3,zz(.24))),tr((tw*1.3,tb-.05)),tr((-tw*1.3,tb-.05)),tr((-tw*1.3,zz(.24))),X(-tw*.66,zz(.34))],1,.25);s.fill(bb,g);s.line(bb,.9);s.line(s.path([X(-tw*.32,zz(.56)),X(tw*.32,zz(.56)),X(tw*.28,zz(.28)),X(-tw*.28,zz(.28))],1,.2),.8)
                for q in(-1,1):z=s.tube([X(q*tw*.46,zz(.68)),X(q*tw*.64,sh+.03)],.020,0,0);s.fill(z,g);s.line(z,.8);z=s.oval(X(q*tw*.44,zz(.66)),.011,.011);s.fill(z,'F6C445');s.line(z,.7)
            if o.get('logo') and t=='tee':s.fill(s.path([X(.040*(1 if i%2==0 else .46)*math.sin(i*math.pi/5),zz(.50)+.041*(1 if i%2==0 else .46)*math.cos(i*math.pi/5)) for i in range(10)],1,0),o['logo'])
        s.shape(body,col,edge=.020,inner=inn)
    def collar(s,p):
        o,a=s.o,s.a;tr=s.tr;sh=a['sh'];col=o['topc'];tu=s.t*.026 if not s.sd else s.sd*.020;R=a['R'];t=o['top'];sw=a['sw']
        if t!='hoodie':
            nk=s.tube([tr((tu*.6,sh-.006)),tr((tu*.6,sh+.05))],sw*.60,0);s.shape(nk,o.get('skin',SKN),edge=.008)
            if t in('tee','jumper'):s.shape(s.tube([tr((-sw*.44+tu,sh+.016)),tr((tu,sh-.006)),tr((sw*.44+tu,sh+.016))],.024),mix(col,'14066A',.12),edge=.004,w=.9)
            if t=='blazer':[s.shape(s.path([tr((tu+q*.006,sh-.004)),tr((tu+q*sw*.50,sh+.032)),tr((tu+q*sw*.56,sh+.004)),tr((tu+q*sw*.24,sh-.026))],1,.2),o.get('under','FFFFFF'),edge=.004,w=.85) for q in(-1,1)]
            return
        hd=s.path([tr((-R*.90,sh+.062)),tr((-R*.86,sh+.004)),tr((-R*.46,sh-.040)),tr((tu,sh-.054)),tr((R*.46,sh-.040)),tr((R*.86,sh+.004)),tr((R*.90,sh+.062)),tr((R*.55,sh+.09)),tr((-R*.55,sh+.09))],1,.9);s.shape(hd,col,edge=.018,inner=lambda:(s.streak(tr((-R*.72,sh+.030)),tr((-R*.50,sh-.010)),R*.14,col),s.ln([tr((-R*.50,sh+.030)),tr((-R*.18,sh-.018)),tr((tu,sh-.050))],.9),s.ln([tr((R*.50,sh+.030)),tr((R*.18,sh-.018)),tr((tu,sh-.050))],.9)))
        if p.get('back'):s.shape(s.path([tr((-R*.62,sh+.030)),tr((-R*.54,sh-.060)),tr((-R*.20,sh-.130)),tr((R*.20,sh-.130)),tr((R*.54,sh-.060)),tr((R*.62,sh+.030)),tr((0,sh+.05))],1,.95),col,edge=.02,inner=lambda:s.ln([tr((-R*.36,sh-.010)),tr((0,sh-.056)),tr((R*.36,sh-.010))],.9));return
        cd=o.get('cord','FFFFFF');g=p.get('cord',0.)
        for q in(-1,1):b=tr((tu+q*R*.28,sh-.024));L=[b,b+V(q*.010+g*.3,-.034),b+V(-q*.004+g*.7,-.062),b+V(q*.006+g,-.092)];z=s.tube(L,.0165);s.fill(z,cd);s.line(z,.85);e0=L[-1];tp=s.poly([e0+V(-.012,.004),e0+V(.012,.004),e0+V(.014,-.026),e0+V(-.014,-.026)],.004);s.fill(tp,mix(cd,'FFFFFF',.25));s.line(tp,.85)
    # ---- heads
    def head(s,p):
        o,a=s.o,s.a;R=a['R'];c=s.c;h=s.h;t=s.t;s.hair_back(p);sk=o.get('skin',SKN);sk=mix(sk,'F2708C',p.get('red',0.))
        if o.get('ears'):
            for q in(-1,1):
                if q*t<.55:s.shape(s.oval(h(q*(1.0-.05*abs(t))+t*-.10,-.10),R*.17,R*.21),sk,edge=.004,w=1.)
        z=s.oval(s.hd,R,R*.985,-s.tilt);c.save();s.fill(z,sk);c.clipPath(z,doAntiAlias=True)
        c.save();c.clipPath(s.oval(h(.075,-.02),R*1.0,R*.995),skia.ClipOp.kDifference,True);s.fill(z,LIL,.95);c.restore();s.fill(s.oval(h(-.16,.30),R*.72,R*.62),'FFFFFF',.40,R*.22);s.fill(s.oval(h(.30,-.98),R*.95,R*.34),LIL,.45,R*.13);c.restore();s.line(z,1.)
        (0 if p.get('back') or p.get('blank') else s.face(p));s.hair(p)
    def face(s,p):
        o,h=s.o,s.h;t=s.t;R=s.a['R'];c=s.c;lk=p.get('look',(0,0));ox=t*.46;ep=.385*(1-.14*abs(t));ey=-.07+p.get('pitch',0.);lid=p.get('lid',1.);br=p.get('brow',0.);an=p.get('ang',0.);al,ar=p.get('angl',an),p.get('angr',an);bl,brr=p.get('browl',br),p.get('browr',br);bc=o.get('bc',LN_);k=p.get('eye',1.)
        EC=mix(LN_,o.get('eye','7A4FE0'),.20)
        for q in(-1,1):
            cx=ox+q*ep+lk[0]*.075;cy=ey+lk[1]*.06;sx=1-.30*max(0,q*t);ew,eh=o.get('ew',(.166,.222) if not o.get('glasses') else (.205,.232));w,hh=ew*sx*k,eh*k;ag,bo=(al,bl) if q<0 else (ar,brr)
            if lid=='happy' or (not isinstance(lid,str) and lid<.10):u=.13 if lid=='happy' else -.05;s.line(s.path([h(cx-w*1.15,cy-.02),h(cx,cy+u),h(cx+w*1.15,cy-.02)],0,1.),1.35)
            else:
                e=s.oval(h(cx,cy),R*w,R*hh,-s.tilt);c.save();top=cy+hh*(2*min(1,lid)-1)
                if lid<1:sl=-q*ag*.006;c.clipPath(s.path([h(cx-.5,top-sl*.5),h(cx+.5,top+sl*.5),h(cx+.5,cy-.7),h(cx-.5,cy-.7)],1,0),doAntiAlias=True)
                s.fill(e,EC);c.clipPath(e,doAntiAlias=True);s.fill(s.oval(h(cx,cy-hh*.80),R*w*.95,R*hh*.50),mix(EC,o.get('eye','7A4FE0'),.55),.55,R*.05);gy=min(cy+hh*.38,top-.070);s.fill(s.oval(h(cx+w*.24,gy),R*.045*k,R*.050*k),'FFFFFF');s.fill(s.oval(h(cx-w*.30,cy-hh*.34),R*.020*k,R*.022*k),'FFFFFF',.9);c.restore()
                if lid<1:sl=-q*ag*.006;s.line(s.path([h(cx-w*1.12,top-sl*w*1.1),h(cx+w*1.12,top+sl*w*1.1)],0,0),1.05)
                if not o.get('lash') and lid!=0 and o.get('tick',1) and not o.get('glasses'):s.line(s.path([h(cx+q*w*.72,min(top,cy+hh*.66)),h(cx+q*w*1.22,min(top,cy+hh*.66)+.018)],0,0),.9)
                if o.get('lash'):s.line(s.path([h(cx+q*w*.90,min(top,cy+hh*.42)),h(cx+q*w*1.42,min(top,cy+hh*.42)+.06)],0,0),1.0)
            by=cy+.390+.10*bo;d=ag*.0062;z=s.tube([h(cx-q*.20,by-d-.005),h(cx+q*.02,by+.030),h(cx+q*.215,by+d-.022)],R*.082);s.fill(z,bc)
            if o.get('nick') and q>0:s.line(s.path([h(cx+.070,by-.06),h(cx+.120,by+.10)],0,0),1.2,o.get('skin',SKN))
        m=p.get('mouth','smile');mx=ox*1.10;my=-.470+p.get('pitch',0.)*.6
        if o.get('tache'):
            for q in(-1,1):z=s.path([h(mx,my+.21),h(mx+q*.15,my+.22),h(mx+q*.30,my+.08),h(mx+q*.14,my+.06),h(mx,my+.11)],1,.7);s.fill(z,o['tache']);s.line(z,.85)
            my-=.05
        L=lambda P:s.line(s.path([h(mx+x,my+y) for x,y in P],0,.9),1.25)
        if m=='smile':L([(-.13,.035),(0,-.035),(.13,.035)])
        if m=='smirk':L([(-.10,-.01),(.03,-.02),(.13,.05)])
        if m=='flat':L([(-.085,0),(.085,0)])
        if m=='sad':L([(-.10,-.035),(0,.025),(.10,-.035)])
        if m=='wob':L([(-.14,-.01),(-.07,.028),(0,-.014),(.07,.028),(.14,-.005)])
        if m=='dot':s.fill(s.oval(h(mx,my),R*.055,R*.042),LN_)
        if m in('grin','teeth'):z=s.path([h(mx-.20,my+.065),h(mx,my+.045),h(mx+.20,my+.065),h(mx+.13,my-.085),h(mx,my-.115),h(mx-.13,my-.085)],1,.7) if m=='grin' else s.path([h(mx-.19,my+.05),h(mx+.19,my+.05),h(mx+.18,my-.07),h(mx-.18,my-.07)],1,.3);s.fill(z,'FFFFFF');s.ln([h(mx-.16,my-.005),h(mx+.16,my-.005)],.6);s.line(z,1.1)
        if isinstance(m,tuple):
            op,mw,sm=m;W_=.150*mw;y0=my+.05
            if op<.12:L([(-W_*.7,.02*sm),(0,-.02*sm),(W_*.7,.02*sm)])
            else:
                z=s.path([h(mx-W_,y0+.03*sm),h(mx,y0+.010),h(mx+W_,y0+.03*sm),h(mx+W_*.66,y0-.17*op),h(mx,y0-.25*op),h(mx-W_*.66,y0-.17*op)],1,.85);c.save();c.clipPath(z,doAntiAlias=True);s.fill(z,LN_);s.fill(s.oval(h(mx,y0-.27*op),R*W_*.72,R*.11*op),'E8708E');c.restore();s.line(z,.9)
        if o.get('blush',1):[s.ln([h(ox+q*(.58)+.035*j,ey-.30),h(ox+q*(.58)+.035*j+.025,ey-.24)],.55,'F08AA8',.8) for q in(-1,1) for j in(-1,0,1)] if p.get('blush') else 0
        if o.get('scar'):[s.ln([h(ox+.66-.04,-.22+j*.045),h(ox+.66+.04,-.22-j*.045)],.85) for j in(-1,1)]
        if o.get('glasses'):
            for q in(-1,1):s.line(s.oval(h(ox+q*ep,ey+.01),R*.300*(1-.22*max(0,q*t)),R*.325),1.15,o.get('gc',LN_));s.ln([h(ox+q*(ep+.29),ey+.05),h(ox*.3+q*.98,ey+.10)],1.0,o.get('gc',LN_))
            s.ln([h(ox-ep+.29,ey+.05),h(ox,ey+.10),h(ox+ep-.29,ey+.05)],1.0,o.get('gc',LN_))
        for x,y in p.get('sweat',()):z=s.path([h(x,y+.13),h(x+.045,y),h(x,y-.05),h(x-.045,y)],1,.8);s.fill(z,'9ADCF4');s.line(z,.75)
    def hair(s,p):
        if s.o.get('hair')=='quiff':
            h=s.h;c=s.o['hairc'];t=s.t*.2;z=s.path([h(-1.03,-.10),h(-1.09,.38),h(-.95,.78),h(-.74,1.00),h(-.74,1.26),h(-.36,1.28),h(-.26,1.56),h(.16,1.42),h(.44,1.70),h(.80,1.40),h(1.06,1.16),h(.98,.86),h(1.10,.42),h(1.03,-.10),h(.93,.22),h(.86+t,.54),h(.62+t,.66),h(.40+t,.88),h(.02+t,.66),h(-.30+t,.86),h(-.62+t,.58),h(-.80+t,.62),h(-.92,.20)],1,.45);s.shape(z,c,edge=.018);return
        super().hair(p)
        if p.get('back') and s.o.get('hair') not in(None,'drop'):   # from behind, hair and one clean line across the neck
            h=s.h;c=s.o['hairc'];lo=-.55 if s.o['hair'] in('long','bob','pony') else -.30;z=s.path([h(-1.02,.10),h(-.80,.75),h(0,1.02),h(.80,.75),h(1.02,.10),h(.96,lo),h(.5,lo-.06),h(0,lo-.02),h(-.5,lo-.06),h(-.96,lo)],1,.8);s.shape(z,c,edge=.02)
GD='E8A42E'
INKU=dict(hair='drop',eye='8A4FF0',top='hoodie',topc='D9203E',cord='FFD76A',legc='262456',shoe=('E2263C','F6F3FA'),scar=1,nick=1)
MUMT=dict(age='woman',hair='long',hairc='5A2A58',eye='14A8A2',band='F6C445',top='cardi',topc='E8527E',legc='2A3A78',shoe=('3FB0B8','3FB0B8'),lash=1)
TIFT=dict(age='woman',hair='pony',hairc='F2C860',eye='9A5AD8',band='F0407A',top='hoodie',topc='8A4FD8',cord=GD,legc='F1E9DC',shoe=(GD,GD),lash=1,bc='8A5A1E')
POST=dict(age='kid',hair='puffs',hairc='D2602C',eye='3E8AD8',top='hoodie',topc='F0B22A',cord='FFFFFF',legc='4A4484',shoe=('3E8AD8','3E8AD8'))
PELT=dict(age='man',hair='sides',hairc='8A7A6A',eye='7A6A4A',top='blazer',topc='5E7F5E',tie='B8443E',legc='4A4450',shoe=('5A3A2A','5A3A2A'),ears=1,glasses=1)
CRW=[dict(age='woman',hair='bob',hairc='33507E',top='cardi',topc='4E9E62',legc='2E2E5A',shoe=('F6F3FA','F6F3FA'),lash=1),dict(age='woman',hair='afro',hairc='4A2C40',top='blazer',topc='C8622E',tie=None,under='F2D9B0',legc='3A3450',shoe=('F6F3FA','F6F3FA'),lash=1),dict(age='man',hair='neat',hairc='3A2A3E',top='jumper',topc='3F7FB8',legc='4A4058',shoe=('6A4A34','6A4A34'),ears=1),dict(age='man',hair='messy',hairc='B8562A',top='jumper',topc='8FBF8A',check=1,legc='5A6484',shoe=('F6F3FA','F6F3FA'),ears=1),dict(age='kid',hair='flat',hairc='2E2442',top='hoodie',topc='2F86C8',cord='FFFFFF',legc='5A4638',shoe=('F6F3FA','F6F3FA'),ears=1),dict(age='kid',hair='curls',hairc='6A3A22',top='tee',topc='F2E6CC',stripe='E2584E',legc='3E5A8A',shoe=('E2263C','E2263C')),dict(age='woman',hair='bun',hairc='CFC8DC',top='cardi',topc='8E62B8',legc='4A4470',shoe=('5AA8B8','5AA8B8'),glasses=1),dict(age='man',hair='cap',hairc='8E87A2',hatc='5E7A4A',top='blazer',topc='8A6A44',tie='3A6A5A',legc='4A4450',shoe=('4A3226','4A3226'),ears=1),dict(age='woman',hair='curls',hairc='D8622E',top='jumper',topc='F6F0E4',stripe='5AA0C8',dung=1,legc='3E8A84',shoe=('F6C445','F6C445'),lash=1)]
