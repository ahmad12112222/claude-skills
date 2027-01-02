"""THE TURNING PUPPET.  The head is a ball: every feature has a place on it, so it can turn from the front to the side to the back.
The body is a barrel that turns the same way.  Wide, chunky, big sleeves, short legs: proportions measured off TOI.  Our own people."""
from toi import *
from puppet import C,mix,V,rot
import math,numpy as np
RA=math.radians
TB=dict(kid=dict(R=.156,hc=.840,sh=.676,sw=.098,tb=.362,tw=.112,leg=.094,arm=.108,u=.136,l=.122,hand=.061,foot=.092),small=dict(R=.190,hc=.806,sh=.600,sw=.104,tb=.290,tw=.116,leg=.096,arm=.108,u=.116,l=.106,hand=.060,foot=.092),
 man=dict(R=.130,hc=.868,sh=.732,sw=.096,tb=.378,tw=.102,leg=.084,arm=.096,u=.158,l=.140,hand=.055,foot=.086),woman=dict(R=.134,hc=.864,sh=.722,sw=.086,tb=.385,tw=.098,leg=.078,arm=.088,u=.150,l=.134,hand=.050,foot=.078))
class Rig(Toi):
    @property
    def lw(s):return s._lw
    @lw.setter
    def lw(s,v):s._lw=max(1.8,.191*s.k**.51)   # measured: a little person gets a thick line for their size
    def __init__(s,**o):super().__init__(**o);s.a=dict(TB[o.get('age','kid')]);b=o.get('wide',1.);s.a['sw']*=b;s.a['tw']*=b
    # ------------------------------------------------ geometry
    def barrel(s,x,y,a,deep=.74):   # a point x across the chest (-1..1 of half width a), turned with the body
        th=math.asin(max(-1,min(1,x)));X=a*math.sin(th)*s.cb+a*deep*math.cos(th)*s.sb;return X,a*deep*math.cos(th)*s.cb-a*math.sin(th)*s.sb
    def half(s,a,deep=.74):return math.hypot(a*s.cb,a*deep*s.sb)
    def F(s,lon,lat,r=1.):   # a place on the head.  lon 0 is his nose, + is his left as we see it from the front (screen right)
        lo=RA(lon+s.hy);la=RA(lat+s.pit*math.cos(lo));return r*math.cos(la)*math.sin(lo),r*math.sin(la),math.cos(la)*math.cos(lo)
    def hp(s,lon,lat,r=1.):x,y,_=s.F(lon,lat,r);return s.h(x,y)
    # ------------------------------------------------ the whole person
    def draw(s,c,x,y,H,**p):
        o,a=s.o,s.a;s.c=c;s.org=V(x,y);s.k=H;s.lw=1;sd=p.get('side',0);t=p.get('turn',0.)
        if p.get('back'):by=p.get('by',180-t*35);hy=p.get('hy',180-t*55)
        elif sd:by=p.get('by',sd*62);hy=p.get('hy',sd*58 if abs(t)>.3 or not t else t*70)
        else:by=p.get('by',t*34);hy=p.get('hy',t*66)
        s.by,s.hy=by,hy;s.cb,s.sb=math.cos(RA(by)),math.sin(RA(by));s.ch,s.shy=math.cos(RA(hy)),math.sin(RA(hy));s.pit=p.get('pitch',0.)*60;s.t=t;s.sd=0;s.bk=s.cb<-.05
        sq=p.get('squash',0.);bob=p.get('bob',0.);lean=p.get('lean',0.);hip=V(p.get('hx',0.),a['tb']+bob);tr=lambda v:hip+rot(V(v[0]*(1+sq),(v[1]-a['tb'])*(1-sq)),-lean);s.tr=tr;s.hip=hip
        if p.get('shadow',1):q=s.P((hip[0]*.5,0));c.drawOval(skia.Rect(q.x()-.17*H,q.y()-.024*H,q.x()+.17*H,q.y()+.028*H),skia.Paint(Color=C('1A1040',.45),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,.013*H)))
        al=a['u']+a['l'];S={};Z={}
        for q,x_ in(('l',-1),('r',1)):S[q]=tr((x_*a['sw']*1.02*(abs(s.cb) if s.bk else s.cb),a['sh']-a['arm']*.46));Z[q]=-x_*s.sb
        s.S=S
        def arm(q):
            sg=-1 if q=='l' else 1;h=p.get(q+'h');h=V(*h) if h is not None else V(S[q][0]+sg*al*.10*abs(s.cb)+.02*s.sb,S[q][1]-al*.95);el=p.get(q+'e',sg if abs(s.sb)<.55 else (-1 if s.sb>0 else 1));e,h=s.ik(S[q],h,a['u'],a['l'],el);s.sleeve(q,S[q],e,h,p.get(q+'k','relax'),p.get(q+'f',1 if q=='l' else -1),p.get(q+'a'))
        far=[q for q in'lr' if p.get(q+'back') or Z[q]<-.34];
        if s.bk:far=[q for q in'lr' if (p.get(q+'h') is not None and not p.get(q+'front'))]   # seen from behind, busy hands are on the other side of him
        [arm(q) for q in far]
        s.hd=tr((s.sb*.012,a['hc']))+V(0,0);s.tilt=p.get('tilt',0.)+lean;R=a['R'];hc=s.hd;s.h=lambda x,y:hc+rot(V(x*R,y*R),-s.tilt)
        if p.get('sit') is not None:s.torso(p);s.legs2(p)
        else:s.legs2(p);s.torso(p)
        s.collar(p);near=[q for q in'lr' if q not in far];top=[q for q in near if p.get(q+'top')];[arm(q) for q in near if q not in top] if not s.bk else None
        s.head(p);[arm(q) for q in(top if not s.bk else near)]
    # ------------------------------------------------ legs and shoes
    def legs2(s,p):
        o,a=s.o,s.a;col=o['legc'];w=a['leg'];c,sb=abs(s.cb),s.sb;L=[]
        for q,x in(('l',-1),('r',1)):
            z=-x*s.sb;hx=x*w*.50*c;ft=p.get(q+'ft');ft=V(*ft) if ft is not None else V(x*w*.52*max(c,.30)-(.012*x*abs(sb)),0.);L.append((z,q,V(hx,0),ft,p.get(q+'fr',0.)))
        L.sort(key=lambda q:q[0]);hipy=a['tb']+.030
        for z,q,hx,ft,fr in L:
            A_=s.hip+V(hx[0],.030);an=V(ft[0],ft[1]+.046);tot=a['tb']-.012;u=l=tot/2;d=np.linalg.norm(an-A_);far=z<-.3
            if d<tot-.004 and abs(sb)>.30:kn,an=s.ik(A_,an,u,l,(1 if sb>0 else -1)*(1 if 1 else 0));pts=[A_,A_*.5+kn*.5+(kn-(A_+an)/2)*.18,kn,kn*.5+an*.5+(kn-(A_+an)/2)*.18,an]
            elif d<tot-.004 and p.get('knee'):kn=(A_+an)/2+V((-1 if q=='l' else 1)*.02,0);pts=[A_,kn,an]
            else:pts=[A_,an]
            s.shoe(an-V(0,.046),q,fr,far);z_=s.tube(pts,w*(1.0 if not far else .96),0,len(pts)>2);cc=mix(col,'14062A',.24) if far else col;n=V(1,0)
            def inn(pts=pts):
                s.fill(s.tube([pts[0]+V(-w*.20,0),pts[len(pts)//2]+V(-w*.20,0),pts[-1]+V(-w*.20,.02)] if len(pts)>2 else [pts[0]+V(-w*.20,-.03),pts[-1]+V(-w*.20,.05)],w*.20,1,len(pts)>2),mix(cc,'FFFFFF',.55),.24);b=pts[-1];[s.ln([b+V(-w*.5,.016+.05*j),b+V(-w*.12,.010+.05*j)],.5,mix(cc,'0A0430',.6),.8) for j in(0,1)]
            s.shape(z_,cc,edge=.012,inner=inn)
    def shoe(s,f,q,fr,far):
        o,a=s.o,s.a;sh=o['shoe'][0 if q=='l' else 1];w=a['foot'];d=s.sb;L=w*(.50+.34*abs(d));cx=d*w*.30;g=lambda x,y:V(*f)+rot(V(x+cx,y),fr if d>=0 else -fr*-1);b=s.bk
        z=s.path([g(-L,.004),g(-L*.97,.030),g(-L*.56-(d*w*.20),.060),g(L*.34-(d*w*.20),.062),g(L*.92,.034 if d<=0 else .030),g(L*1.02,.004)],1,.75);col=mix(sh,'14062A',.22) if far else sh
        s.shape(z,col,edge=.008,w=.95,inner=lambda:(s.fill(s.path([g(-L*1.1,-.01),g(L*1.1,-.01),g(L*1.1,.011),g(-L*1.1,.011)],1,0),'FFFFFF' if sh!='F6F3FA' else 'E2463E'),s.ln([g(-L*1.1,.0125),g(L*1.1,.0125)],.7),s.ln([g(-L*.30,.030),g(L*.34,.030)],.9,mix(sh,'FFFFFF',.7) if sh!='F6F3FA' else '3E8AD8') if not b else 0))
    # ------------------------------------------------ the top half
    def torso(s,p):
        o,a=s.o,s.a;tr=s.tr;sw,tw,sh,tb=a['sw'],a['tw'],a['sh'],a['tb'];col=o['topc'];t=o['top'];dk=mix(col,'14066A',.42);lng=.045 if t in('blazer','coat') else .012;hs,ht=s.half(sw,.80),s.half(tw,.80);B=lambda x,y,k=1.:tr((s.barrel(x,0,sw+(tw-sw)*min(1,max(0,(sh-y)/(sh-tb))))[0]*k,y));zz=lambda q:tb+(sh-tb)*q;vis=lambda x:s.barrel(x,0,1.)[1]>.06;f=s.sb*.010;front=s.cb>-.05
        body=s.path([tr((-hs*.50+f,sh+.018)),tr((hs*.50+f,sh+.018)),tr((hs*.98+f,sh-.030)),tr((ht*1.00+f*1.6,zz(.5))),tr((ht*1.08+f,tb+.006-lng)),tr((ht*.98,tb-.022-lng)),tr((-ht*.98,tb-.022-lng)),tr((-ht*1.08+f,tb+.006-lng)),tr((-ht*1.00+f*.5,zz(.5))),tr((-hs*.98+f,sh-.030))],1,.55)
        def L(P,w=.9,c_=LN_,al=1.):
            Q=[]
            for x,y in P:
                if vis(x):Q.append(B(x,y))
                else:
                    if len(Q)>1:s.ln(Q,w,c_,al)
                    Q=[]
            if len(Q)>1:s.ln(Q,w,c_,al)
        def poly(P,c_,w=.9,al=1.,sm=.15):
            if all(not vis(x) for x,_ in P):return
            z=s.path([B(x,y) for x,y in P],1,sm);s.fill(z,c_,al);(s.line(z,w) if w else 0)
        def inn():
            s.fill(s.tube([tr((-ht*.66,zz(.80))),tr((-ht*.72,zz(.22)))],ht*.26,1,0),mix(col,'FFFFFF',.60),.26);s.fill(s.tube([tr((ht*.86,zz(1.0))),tr((ht*.94,zz(-.1)))],ht*.50,1,0),mix(col,'1A0650',.45),.30)
            if o.get('stripe'):[s.fill(s.path([tr((-ht*1.3,zz(q))),tr((ht*1.3,zz(q))),tr((ht*1.3,zz(q+.13))),tr((-ht*1.3,zz(q+.13)))],1,0),o['stripe']) for q in(.16,.44,.72)]
            if o.get('check'):[s.ln([tr((-ht*1.3,zz(q))),tr((ht*1.3,zz(q)))],1.7,mix(col,'FFFFFF',.4),.5) for q in(.25,.5,.75)];[L([(x,zz(1.)),(x,zz(0))],1.7,mix(col,'FFFFFF',.4),.5) for x in(-.75,-.25,.25,.75)]
            if t in('hoodie','jumper','tee'):s.ln([tr((-ht*1.2,zz(.075)-lng)),tr((f,zz(.045)-lng)),tr((ht*1.2,zz(.075)-lng))],.9);[s.ln([tr((-ht+ht*2*j/9,zz(.045)-lng)),tr((-ht+ht*2*j/9,zz(-.06)-lng))],.4,dk,.5) for j in range(1,9)] if t!='tee' else 0
            if t=='hoodie':poly([(-.62,zz(.10)),(-.44,zz(.42)),(.44,zz(.42)),(.62,zz(.10))],mix(col,'14062A',.10),.95)
            if t=='blazer':
                poly([(-.46,sh+.03),(.46,sh+.03),(.16,zz(.42)),(0,zz(.34)),(-.16,zz(.42))],o.get('under','FBF7FF'),0)
                if o.get('tie') and vis(0):z=s.path([B(-.10,sh+.01),B(.10,sh+.01),B(.07,sh-.028),B(.15,zz(.50)),B(0,zz(.38)),B(-.15,zz(.50)),B(-.07,sh-.028)],1,.1);s.fill(z,o['tie']);s.line(z,.75)
                for q in(-1,1):poly([(q*.34,sh+.026),(q*.80,zz(.76)),(q*.58,zz(.69)),(q*.02,zz(.32)),(q*.22,zz(.78))],mix(col,'FFFFFF',.12),.9,1.,.1);poly([(q*.28,zz(.20)),(q*.74,zz(.22)),(q*.74,zz(.11)),(q*.28,zz(.09))],mix(col,'FFFFFF',.06),.8)
                L([(0,zz(.33)),(0,tb-lng-.03)]);[s.fill(s.oval(B(.16,zz(q)),.009,.009),o.get('btn','F2C14E')) for q in(.26,.08) if vis(.16)]
            if t=='cardi':poly([(-.40,sh+.03),(.40,sh+.03),(0,zz(.40))],o.get('under','FBF7FF'),.9);L([(0,zz(.40)),(0,tb-.04)]);[s.fill(s.oval(B(.15,zz(q)),.009,.009),o.get('btn','F2C14E')) for q in(.30,.12) if vis(.15)];s.ln([tr((-ht*1.2,zz(.06))),tr((ht*1.2,zz(.06)))],.8)
            if o.get('logo') and t=='tee' and vis(0):s.fill(s.path([B(0,zz(.5))+V(.040*(1 if i%2==0 else .46)*math.sin(i*math.pi/5)*max(.3,s.cb),.041*(1 if i%2==0 else .46)*math.cos(i*math.pi/5)) for i in range(10)],1,0),o['logo'])
            if s.bk and t in('blazer','coat'):s.ln([tr((0,zz(.95))),tr((0,zz(-.1)))],.6,dk,.7)
        s.shape(body,col,edge=.016,inner=inn);b=o.get('bag')
        if b:
            if s.cb<-.2:k=-s.cb;z=s.path([tr((-sw*.80*k,sh-.006)),tr((sw*.80*k,sh-.006)),tr((sw*.96*k,tb+.06)),tr((-sw*.96*k,tb+.06))],1,.35);s.shape(z,b,edge=.02,inner=lambda:s.fill(s.tube([tr((-sw*.5*k,sh-.05)),tr((-sw*.56*k,zz(.5)))],.020,1,0),'FFFFFF',.3));z=s.path([tr((-sw*.60*k,zz(.44))),tr((sw*.60*k,zz(.44))),tr((sw*.64*k,tb+.085)),tr((-sw*.64*k,tb+.085))],1,.3);s.shape(z,mix(b,'FFFFFF',.12),edge=.01,w=.9)
            else:
                if abs(s.sb)>.5:sg=-1 if s.sb>0 else 1;z=s.path([tr((sg*ht*.70,sh-.01)),tr((sg*(ht+.060),sh-.03)),tr((sg*(ht+.072),zz(.40))),tr((sg*(ht+.045),tb+.05)),tr((sg*ht*.7,tb+.06))],1,.6);s.shape(z,b,edge=.02)
                for q in(-1,1):
                    if vis(q*.55):z=s.tube([B(q*.52,sh+.012),B(q*.66,zz(.5)),B(q*.92,zz(.12))],.026,1,1);s.fill(z,b);s.line(z,.9)
    def collar(s,p):
        o,a=s.o,s.a;tr=s.tr;sh=a['sh'];R=a['R'];sw=a['sw'];col=o['topc'];t=o['top'];f=s.sb*.014;B=lambda x,y:tr((s.barrel(x,0,sw)[0],y));vis=lambda x:s.barrel(x,0,1.)[1]>.06
        if t!='hoodie':
            s.shape(s.tube([tr((f,sh-.004)),tr((f,sh+.05))],sw*.95*(.8 if abs(s.sb)>.5 else 1),0),o.get('skin',SKN),edge=.006)
            if t in('tee','jumper'):s.shape(s.tube([tr((-sw*.56+f,sh+.018)),tr((f*1.5,sh-.002)),tr((sw*.56+f,sh+.018))],.024,1,1),mix(col,'14066A',.14),edge=.003,w=.9)
            if t=='blazer' and s.cb>.1:[s.shape(s.path([B(q*.03,sh-.002),B(q*.40,sh+.034),B(q*.52,sh+.002),B(q*.22,sh-.030)],1,.2),o.get('under','FFFFFF'),edge=.003,w=.85) for q in(-1,1)]
            return
        w=R*(1.0-.16*abs(s.sb));bx=-s.sb*R*.20
        if s.bk:
            z=s.path([tr((-w*.92,sh+.050)),tr((-w*.80,sh-.02)),tr((-w*.34,sh-.115)),tr((w*.34,sh-.115)),tr((w*.80,sh-.02)),tr((w*.92,sh+.050)),tr((0,sh+.08))],1,.95);s.shape(z,mix(col,'14062A',.06),edge=.02,inner=lambda:s.ln([tr((-w*.50,sh+.01)),tr((0,sh-.055)),tr((w*.50,sh+.01))],.9));return
        z=s.path([tr((-w*.96+bx,sh+.085)),tr((-w*.98+bx,sh+.030)),tr((-w*.60+bx*.6,sh-.020)),tr((f,sh-.042)),tr((w*.60+bx*.6,sh-.020)),tr((w*.98+bx,sh+.030)),tr((w*.96+bx,sh+.085)),tr((0,sh+.10))],1,.9)
        s.shape(z,col,edge=.014,inner=lambda:(s.streak(tr((-w*.82+bx,sh+.045)),tr((-w*.62+bx,sh-.002)),R*.13,col),[s.ln([tr((q*w*.62+f,sh+.050)),tr((q*w*.26+f,sh-.008)),tr((f*1.6,sh-.040))],.9) for q in(-1,1)]))
        cd=o.get('cord','FFFFFF');g=p.get('cord',0.)
        for q in(-1,1):
            if not vis(q*.34):continue
            b=B(q*.34,sh-.018);L=[b,b+V(q*.010+g*.3,-.032),b+V(-q*.004+g*.7,-.060),b+V(q*.006+g,-.088)];z=s.tube(L,.0175);s.fill(z,cd);s.line(z,.85);e0=L[-1];z=s.poly([e0+V(-.013,.004),e0+V(.013,.004),e0+V(.015,-.026),e0+V(-.015,-.026)],.004);s.fill(z,mix(cd,'FFFFFF',.25));s.line(z,.85)
    # ------------------------------------------------ the head
    def head(s,p):
        o,a=s.o,s.a;R=a['R'];c=s.c;h=s.h;sk=mix(o.get('skin','F6EEF8'),'F2708C',p.get('red',0.));st=o.get('hair');s.behind(p)
        if o.get('ears'):
            for q in(-1,1):
                x,y,z=s.F(q*94,-6)
                if z<=.18:s.shape(s.oval(h(x*1.06,y),R*.17,R*.21),sk,edge=.004,w=1.)
        z=s.oval(s.hd,R,R*.985,-s.tilt);c.save();s.fill(z,sk);c.clipPath(z,doAntiAlias=True);c.save();c.clipPath(s.oval(h(.085,-.03),R*1.0,R*.995),skia.ClipOp.kDifference,True);s.fill(z,LIL,.85);c.restore();s.fill(s.oval(h(.42,-.92),R*.95,R*.42),LIL,.34,R*.16);c.restore()
        if not p.get('blank'):c.save();c.clipPath(z,doAntiAlias=True);s.face(p);c.restore()
        s.line(z,1.);s.hair(p)
        if o.get('ears'):
            for q in(-1,1):
                x,y,z_=s.F(q*94,-6)
                if z_>.18:s.shape(s.oval(h(x,y),R*.17,R*.22),sk,edge=.004,w=1.,inner=lambda:s.ln([h(x-.05,y+.08),h(x+.05,y),h(x-.03,y-.10)],.6))
        if o.get('glasses'):s.specs(p)
    def face(s,p):
        o,h=s.o,s.h;R=s.a['R'];c=s.c;lk=p.get('look',(0,0));lid=p.get('lid',1.);br=p.get('brow',0.);an=p.get('ang',0.);bc=o.get('bc',LN_);k=p.get('eye',1.)
        if s.ch<-.42:return
        EC=mix(LN_,o.get('eye','7A4FE0'),.18);gl=o.get('glasses');ew,eh=o.get('ew',(.158,.222) if not gl else (.190,.225));wf=lambda z:.34+.66*max(0,z)
        for q in(-1,1):
            lo=q*27+lk[0]*6;cx,cy,z=s.F(lo,-5+lk[1]*4.5)
            if z<.10:continue
            w,hh=ew*wf(z)*k,eh*k;ag,bo=(p.get('angl',an),p.get('browl',br)) if q<0 else (p.get('angr',an),p.get('browr',br))
            if lid=='happy' or (not isinstance(lid,str) and lid<.10):u=.12 if lid=='happy' else -.07;s.line(s.path([h(cx-w*1.15,cy-.02),h(cx,cy+u),h(cx+w*1.15,cy-.02)],0,1.),1.45)
            else:
                e=s.oval(h(cx,cy),R*w,R*hh,-s.tilt);top=cy+hh*(2*min(1,lid)-1);sl=-q*ag*.006;c.save()
                if lid<1:c.clipPath(s.path([h(cx-.5,top-sl*.5),h(cx+.5,top+sl*.5),h(cx+.5,cy-.7),h(cx-.5,cy-.7)],1,0),doAntiAlias=True)
                s.fill(e,EC);c.clipPath(e,doAntiAlias=True);s.fill(s.oval(h(cx,cy-hh*.95),R*w*.9,R*hh*.50),mix(EC,o.get('eye','7A4FE0'),.5),.45,R*.05);gy=min(cy+hh*.34,top-.06);s.fill(s.oval(h(cx-w*.20,gy),R*.046*k,R*.050*k),'FFFFFF');s.fill(s.oval(h(cx+w*.34,cy-hh*.42),R*.020*k,R*.022*k),'FFFFFF',.9);c.restore()
                if lid<1:s.line(s.path([h(cx-w*1.16,top-sl*w*1.1),h(cx+w*1.16,top+sl*w*1.1)],0,0),1.15)
                elif not gl:s.line(s.path([h(cx-w*1.10,cy+hh*.42),h(cx-w*.60,cy+hh*.90),h(cx,cy+hh*1.04),h(cx+w*.60,cy+hh*.90),h(cx+w*1.10,cy+hh*.42)],0,.9),.85)
                if o.get('lash'):x1=cx+q*w*1.0;s.line(s.path([h(x1,min(top,cy+hh*.50)),h(x1+q*.085*wf(z),min(top,cy+hh*.50)+.055)],0,0),1.)
            by=18+3.2*min(1,lid if not isinstance(lid,str) else 1)*0+6*bo;d=ag*.38;L=[]
            for j,(dl,dy) in enumerate(((-q*14.,-d*1.0-.5),(0,1.8),(q*15.,d*1.0-1.2))):x,y,zz=s.F(q*27.5+dl+lk[0]*2,by+dy);L.append(h(x,y))
            z_=s.tube(L,R*.100);s.fill(z_,bc)
            if o.get('nick') and q>0:x,y,_=s.F(q*27.5+7,by);s.line(s.path([h(x-.02,y-.09),h(x+.03,y+.09)],0,0),1.2,o.get('skin','F6EEF8'))
        m=p.get('mouth','smile');mx,my,mz=s.F(0,-28);mx*=.985 if abs(s.hy)<60 else .93;f=.36+.64*max(0,mz)
        if s.ch<-.05:return
        if o.get('tache'):
            for q in(-1,1):z=s.path([h(mx,my+.20),h(mx+q*.15*f,my+.21),h(mx+q*.30*f,my+.07),h(mx+q*.14*f,my+.05),h(mx,my+.10)],1,.7);s.fill(z,o['tache']);s.line(z,.85)
            my-=.06
        L=lambda P:s.line(s.path([h(mx+x*f,my+y) for x,y in P],0,.9),1.35)
        if m=='smile':L([(-.13,.030),(0,-.035),(.13,.030)])
        if m=='smirk':L([(-.10,-.01),(.03,-.02),(.13,.05)])
        if m=='flat':L([(-.085,0),(.085,0)])
        if m=='sad':L([(-.10,-.035),(0,.025),(.10,-.035)])
        if m=='wob':L([(-.14,-.01),(-.07,.028),(0,-.014),(.07,.028),(.14,-.005)])
        if m=='dot':s.fill(s.oval(h(mx,my),R*.060*f,R*.044),LN_)
        if m in('grin','teeth'):z=s.path([h(mx-.19*f,my+.065),h(mx,my+.045),h(mx+.19*f,my+.065),h(mx+.13*f,my-.085),h(mx,my-.115),h(mx-.13*f,my-.085)],1,.7);s.fill(z,'FFFFFF');s.ln([h(mx-.16*f,my-.005),h(mx+.16*f,my-.005)],.6);s.line(z,1.1)
        if isinstance(m,tuple):
            op,mw,sm=m;W_=.145*mw*f;y0=my+.05
            if op<.12:L([(-.10*mw,.02*sm),(0,-.02*sm),(.10*mw,.02*sm)])
            else:
                z=s.path([h(mx-W_,y0+.03*sm),h(mx,y0+.010),h(mx+W_,y0+.03*sm),h(mx+W_*.66,y0-.17*op),h(mx,y0-.25*op),h(mx-W_*.66,y0-.17*op)],1,.85);c.save();c.clipPath(z,doAntiAlias=True);s.fill(z,LN_);s.fill(s.oval(h(mx,y0-.27*op),R*W_*.72,R*.11*op),'E8708E');c.restore();s.line(z,.9)
        if p.get('blush') or o.get('rosy'):
            for q in(-1,1):
                x,y,z=s.F(q*40,-20)
                if z>.15:s.fill(s.oval(h(x,y),R*.15*wf(z),R*.09),'F7A0B4',.42,R*.05)
        if o.get('scar'):
            x,y,z=s.F(50,-16)
            if z>.05:[s.ln([h(x-.042*wf(z),y+j*.045),h(x+.042*wf(z),y-j*.045)],.95) for j in(-1,1)]
        for x,y in p.get('sweat',()):z=s.path([h(x,y+.13),h(x+.045,y),h(x,y-.05),h(x-.045,y)],1,.8);s.fill(z,'9ADCF4');s.line(z,.75)
    def specs(s,p):
        if s.ch<-.3:return
        o,h=s.o,s.h;R=s.a['R'];gc=o.get('gc','2A1A5E');E=[]
        for q in(-1,1):
            x,y,z=s.F(q*26.5,-5)
            if z>.10:f=.34+.66*z;E.append((q,x,y,f));s.line(s.oval(h(x,y),R*.300*f,R*.320),1.25,gc);s.fill(s.tube([h(x-.16*f,y+.10),h(x-.04*f,y+.19)],R*.045,1,0),'FFFFFF',.55)
        if len(E)==2:s.ln([h(E[0][1]+.29*E[0][3],E[0][2]+.05),h((E[0][1]+E[1][1])/2,E[0][2]+.10),h(E[1][1]-.29*E[1][3],E[1][2]+.05)],1.1,gc)
        for q,x,y,f in E:
            x2,y2,z2=s.F(q*84,2)
            if z2>-.25:s.ln([h(x+q*.29*f,y+.04),h(x2,y2)],1.05,gc)
    # ------------------------------------------------ hair: everything on the ball above the hairline
    def line_(s,lon,T):   # the hairline at this longitude
        lon=(lon+180)%360-180;return float(np.interp(lon,[q[0] for q in T],[q[1] for q in T]))
    def cap(s,T,c,k=1.07,bump=None,lines=(),sheen=1,w=1.05,extra=None):
        h=s.h;lo=[];n=61
        for i in range(n):ph=-90+180*i/(n-1);la=s.line_(ph-s.hy,T);x=math.cos(RA(la))*math.sin(RA(ph));y=math.sin(RA(la));kk=1+(min(k,1.10)-1)*abs(math.sin(RA(ph)))**3;lo.append((x*kk,y*kk))
        a0=s.line_(90-s.hy,T);a1=s.line_(-90-s.hy,T);up=[]
        for i in range(41):g=a0+(180-a1-a0)*i/40;m_=min(i,40-i)/7.;m_=min(1.,m_)**.6 if k>1.10 else 1.;r=(min(k,1.10)+(k-min(k,1.10))*m_)+(bump(g)*m_ if bump else 0);up.append((r*math.cos(RA(g)),r*math.sin(RA(g))))
        z=s.path([h(*q) for q in lo+up],1,.0);z=skia.Op(z,extra,skia.PathOp.kUnion_PathOp) if extra is not None else z;dk=mix(c,'14062A',.5)
        def inn():
            if sheen:s.fill(s.oval(h(-.30,.62),s.a['R']*.42,s.a['R']*.26),mix(c,'FFB070',.45),.42,s.a['R']*.16)
            for ln in lines:
                L=[]
                for la in np.linspace(84,s.line_(ln,T)+2,9):
                    x,y,zz=s.F(ln,la,1.02)
                    if zz>.02:L.append(h(x,y))
                if len(L)>2:s.ln(L,.6,dk,.85)
        s.shape(z,c,edge=.020,inner=inn,w=w)
    def tuft(s,A_,B_,w,c,r=1.3,mid=None,hi=1,front=True):   # a lick rooted on the ball at A=(lon,lat), its tip at B=(lon,lat) r away.   drawn with its own side of the head
        x,y,z=s.F(*A_,1.0);bx,by,bz=s.F(*B_,r)
        if (z>-.12)!=front:return
        mx,my=((x+bx)/2,(y+by)/2) if mid is None else s.F(*mid[:2],mid[2])[:2];a=V(x,y);b=V(bx,by);m=V(mx,my);d=b-a;n=V(-d[1],d[0])/(np.linalg.norm(d)+1e-9);h=s.h;f=.55+.45*abs(z);cu=.16 if (A_[0]*7+A_[1])%2<1 else -.16;m=m+n*w*cu*2.2;b=b-n*w*cu*.8
        q=s.path([h(*(a-n*w*.52*f)),h(*(m-n*w*.60*f)),h(*b),h(*(m+n*w*.48*f)),h(*(a+n*w*.52*f))],1,.75);s.shape(q,c,edge=.010,w=1.,inner=lambda:(s.ln([h(*(a*.6+m*.4+n*w*.30)),h(*(m*.5+b*.5+n*w*.12))],.6,mix(c,'14062A',.5),.8),s.ln([h(*(a*.7+m*.3-n*w*.28)),h(*(m-n*w*.24)),h(*(m*.45+b*.55-n*w*.08))],1.6,mix(c,'FF9A4A',.42),.9) if hi else 0))
    def ball(s,A_,r,rad,c,front,sq=1.):
        x,y,z=s.F(*A_,r)
        if (z>-.10)==front:s.shape(s.oval(s.h(x,y),s.a['R']*rad,s.a['R']*rad*sq),c,edge=.012,w=1.,inner=lambda:[s.ln([s.h(x-rad*.5,y+rad*(.1+.3*j)),s.h(x+rad*.1,y+rad*(.3+.3*j))],.6,mix(c,'14062A',.5)) for j in(-1,0)])
    def style(s):   # hairline tables: (longitude, latitude).  0 is the middle of the forehead
        k=s.o.get('hair')
        return dict(mop=[(-180,-34),(-96,-26),(-74,-8),(-60,22),(-44,34),(-20,30),(0,38),(20,30),(44,36),(60,22),(74,-8),(96,-26),(180,-34)],slick=[(-180,-30),(-100,-24),(-78,-6),(-64,26),(-40,48),(-10,42),(20,34),(48,24),(64,14),(78,-6),(100,-24),(180,-30)],plait=[(-180,-46),(-100,-48),(-76,-40),(-62,0),(-55,24),(0,27),(55,24),(62,0),(76,-40),(100,-48),(180,-46)],
         curt=[(-180,-32),(-100,-24),(-80,-4),(-66,18),(-40,34),(-4,58),(4,58),(40,34),(66,18),(80,-4),(100,-24),(180,-32)],bob=[(-180,-52),(-96,-56),(-70,-54),(-60,0),(-54,20),(0,22),(54,20),(60,0),(70,-54),(96,-56),(180,-52)],afro=[(-180,-36),(-96,-28),(-76,-8),(-60,26),(0,38),(60,26),(76,-8),(96,-28),(180,-36)],curls=[(-180,-34),(-96,-26),(-76,-6),(-62,22),(-46,30),(-30,24),(-12,32),(8,25),(28,33),(46,25),(62,20),(76,-6),(96,-26),(180,-34)],
         flat=[(-180,-28),(-100,-20),(-80,0),(-62,30),(0,34),(62,30),(80,0),(100,-20),(180,-28)],pony=[(-180,-20),(-100,-16),(-80,2),(-60,26),(-20,46),(20,40),(60,24),(80,2),(100,-16),(180,-20)],puffs=[(-180,-20),(-100,-16),(-80,2),(-58,26),(-26,42),(0,36),(26,42),(58,26),(80,2),(100,-16),(180,-20)],bun=[(-180,-14),(-100,-12),(-80,4),(-58,28),(-20,44),(20,44),(58,28),(80,4),(100,-12),(180,-14)],
         long=[(-180,-62),(-96,-64),(-68,-60),(-58,0),(-46,30),(-6,52),(20,42),(50,24),(58,0),(68,-60),(96,-64),(180,-62)],messy=[(-180,-32),(-96,-24),(-76,-4),(-62,24),(-44,36),(-28,26),(-8,40),(10,27),(30,38),(48,26),(62,22),(76,-4),(96,-24),(180,-32)],neat=[(-180,-28),(-100,-22),(-80,-2),(-64,26),(-36,50),(0,40),(40,30),(64,18),(80,-2),(100,-22),(180,-28)],cap=[(-180,-30),(-100,-24),(-80,-2),(-62,26),(62,26),(80,-2),(100,-24),(180,-30)],sides=[(-180,18)]*1).get(k)
    def behind(s,p):   # what hangs on the far side
        o=s.o;k=o.get('hair');c=o.get('hairc','3A2A2A');sw=p.get('sway',0.);h=s.h;R=s.a['R']
        if k in('mop','messy','slick'):s.tufts(c,False,sw)
        if k=='long':lo=-1.42;x=sw*.22;z=s.path([h(-1.04,.2),h(-1.16,-.5),h(-1.22+x,lo),h(-.4+x,lo-.08),h(.4+x,lo-.02),h(1.22+x,lo),h(1.16,-.5),h(1.04,.2)],1,.8);(s.shape(z,mix(c,'14062A',.18),edge=.02) if not s.bk else 0)
        if k=='bob' and not s.bk:z=s.path([h(-1.06,.1),h(-1.12,-.5),h(-1.02,-.86),h(1.02,-.86),h(1.12,-.5),h(1.06,.1)],1,.6);s.shape(z,mix(c,'14062A',.22),edge=.02)
        if k=='pony' and not s.bk:s.tail(c,sw,p)
        if k=='puffs':[s.ball((q*68,50),1.30,.42,c,False) for q in(-1,1)]
        if k=='bun' and not s.bk:s.ball((180,62),1.24,.40,c,False)
        if k=='plait':[s.plait_(q,c,sw,False) for q in(-1,1)]
        if k=='sides':[s.sidet(q,c,False) for q in(-1,1)]
    def tail(s,c,sw,p):
        h=s.h;x,y,_=s.F(180,34,1.06);g=-s.shy if abs(s.shy)>.35 else (.9 if s.hy<=0 else -.9);g=g if not s.bk else s.shy*-1;x2=x+g*.42;L=[h(x-.12,y+.14),h(x+g*.34,y+.36),h(x+g*.86+sw*.2,y-.06),h(x+g*.92+sw*.5,y-.92),h(x+g*.66+sw*.6,y-1.16),h(x+g*.34+sw*.3,y-.52),h(x+.06,y-.20)]
        s.shape(s.path(L,1,.85),c,edge=.02,inner=lambda:s.ln([h(x+g*.20,y+.10),h(x+g*.62+sw*.2,y-.10),h(x+g*.70+sw*.5,y-.80)],.7,mix(c,'14062A',.5)));s.shape(s.oval(h(x+g*.06,y+.04),R_(s)*.15,R_(s)*.20),s.o.get('band','E2463E'),edge=.004,w=.9)
    def plait_(s,q,c,sw,front):
        x,y,z=s.F(q*98,-38,1.04);h=s.h
        if (z>-.02)!=front:return
        for j in range(4):X,Y=x+q*.05*j*abs(s.ch)+sw*.10*j,y-.02-.27*j;z_=s.path([h(X-.18,Y+.14),h(X+.18,Y+.14),h(X+.21,Y-.04),h(X,Y-.17),h(X-.21,Y-.04)],1,.9);s.shape(z_,c,edge=.006,w=.95)
        X=x+q*.18*abs(s.ch)+sw*.42;s.shape(s.oval(h(X,y-1.06),s.a['R']*.12,s.a['R']*.09),s.o.get('band','E2463E'),edge=.004,w=.9);s.shape(s.path([h(X-.07,y-1.12),h(X+.07,y-1.12),h(X+.13,y-1.36),h(X-.13,y-1.36)],1,.3),c,edge=.004,w=.9)
    def sidet(s,q,c,front):
        x,y,z=s.F(q*92,2,1.04);h=s.h
        if (z>.05)!=front:return
        f=.55+.45*max(0,z);z_=s.path([h(x-.20*f,y+.30),h(x+.16*f,y+.34),h(x+.28*f+q*.05,y+.06),h(x+.14*f,y-.10),h(x+.22*f,y-.32),h(x-.14*f,y-.36),h(x-.26*f,y-.02)],1,.8);s.shape(z_,c,edge=.01,w=1.)
    def swoosh(s,L,c,front,sw=0,n_=2):   # a big curved lock, laid out on the ball: (lon,lat,r)
        P=[s.F(a+sw*6*max(0,r-1.05),b,r) for a,b,r in L];z=sum(q[2] for q in P)/len(P)
        if (z>-.08)!=front:return
        if not s.bk and abs(s.hy)>34:   # turned away, a lock keeps its body instead of folding up on itself
            hy=s.hy;e=34 if hy>0 else -34;s.hy=e;P=[s.F(a+sw*6*max(0,r-1.05),b,r) for a,b,r in L];s.hy=hy;dx=(math.sin(RA(hy))-math.sin(RA(e)))*.22;P=[(x+dx,y,q) for x,y,q in P]
        h=s.h;Q=[V(q[0],q[1]) for q in P];z_=s.path([h(*q) for q in Q],1,1.0);m=len(Q);a=(Q[0]+Q[-1])/2;tip=max(range(m),key=lambda i:np.linalg.norm(Q[i]-a));k1,k2=Q[max(1,tip//2)],Q[min(m-1,(tip+m)//2)]
        def inn():
            for u in ((.36,.68) if n_>1 else (.5,)):b=k1*(1-u)+k2*u;s.ln([h(*(a*.75+b*.25)),h(*(b)),h(*(Q[tip]*.72+b*.28))],.62,mix(c,'14062A',.5),.85)
            b=k1*.82+k2*.18;s.ln([h(*(a*.45+b*.55)),h(*b),h(*(Q[tip]*.45+b*.55))],1.7,mix(c,'FFA860',.42),.9)
        s.shape(z_,c,edge=.012,w=1.,inner=inn)
    def tufts(s,c,front,sw):
        k=s.o.get('hair')
        if k in('mop','messy'):L=[[(150,62,1.04),(172,62,1.36),(196,44,1.34),(186,28,1.05)],[(10,80,1.04),(-34,82,1.34),(-72,58,1.46),(-60,48,1.20),(-34,54,1.03)],[(-12,76,1.04),(24,86,1.34),(62,64,1.52),(50,54,1.25),(64,42,1.20),(34,48,1.03)],[(-34,62,1.04),(-66,52,1.17),(-80,20,1.15),(-70,2,1.07),(-56,22,1.04),(-40,42,1.02)],[(-54,58,1.05),(-20,72,1.18),(22,58,1.20),(46,30,1.13),(48,8,1.05),(28,22,1.03),(4,34,1.02),(-28,44,1.02)]]
        elif k=='messy':L=[[(l-20,44,1.03),(l-10,62,1.20),(l+6,74 if abs(l)<60 else 50,1.50),(l+10,58,1.20),(l+22,44,1.03)] for l in(180,-135,125,-78,66,-42,32,-6)]
        elif k=='slick':L=[[(-46,54,1.04),(-34,70,1.20),(0,76,1.33),(40,62,1.35),(66,42,1.24),(70,28,1.10),(50,32,1.05),(24,42,1.03),(-10,48,1.02)]]
        else:L=[]
        L.sort(key=lambda q:sum(s.F(a,b,r)[2] for a,b,r in q)/len(q)) if k=='messy' else None
        [s.swoosh(q,c,front,sw) for q in L]
    def hair(s,p):
        o,h=s.o,s.h;R=s.a['R'];k=o.get('hair');c=o.get('hairc','3A2A2A');sw=p.get('sway',0.)
        if k is None:return
        if k=='drop':
            g=math.cos(RA(s.hy*.86)) if abs(s.hy)<=100 else -math.cos(RA(180-abs(s.hy)));f=(1 if g>=0 else -1)*max(.46,abs(g));Q=lambda x,y:h(-x*f+sw*(max(0,y-.9))*.5*(1+x),y+sw*-1*x*.18)
            z=s.path([Q(-.24,.95),Q(-.12,1.20),Q(.10,1.50),Q(.44,1.68),Q(.82,1.56),Q(1.04,1.24),Q(1.17,.90),Q(1.11,.62),Q(.90,.53),Q(.70,.67),Q(.71,.94),Q(.75,1.18),Q(.58,1.35),Q(.37,1.30),Q(.28,1.12),Q(.28,.94)],1,1.0)
            s.shape(z,'2B1C5A',edge=.016,w=1.05,inner=lambda:(s.ln([Q(-.02,1.24),Q(.12,1.46),Q(.36,1.56)],1.8,'B9A4F4',.95),s.ln([Q(.46,1.57),Q(.55,1.56)],1.8,'B9A4F4',.95),s.ln([Q(.84,.92),Q(.84,.78)],2.2,'D8CCFF',.95)));s.ln([Q(-.28,.945),Q(0,.99),Q(.32,.935)],1.0);return
        if k=='sides':
            if s.bk:z=s.path([h(1.03*math.cos(RA(g)),1.03*math.sin(RA(g))) for g in np.linspace(-30,16,8)]+[h(.5,.16),h(0,.10),h(-.5,.16)]+[h(1.03*math.cos(RA(g)),1.03*math.sin(RA(g))) for g in np.linspace(164,210,8)]+[h(-.5,-.62),h(0,-.56),h(.5,-.62)],1,.7);s.shape(z,c,edge=.016)
            [s.sidet(q,c,True) for q in(-1,1)];return
        T=s.style();T=T or s.style.__call__()
        if k=='afro':s.cap(T,c,1.36,lambda g:.035*math.sin(RA(g*17)),(),0);r=np.random.default_rng(3);dk=mix(c,'FFC8A0',.35);[s.ln([h(x-.05,y),h(x,y+.06),h(x+.05,y+.01)],.6,dk,.6) for x,y in ((u*math.cos(g),.10+u*math.sin(g)) for g,u in zip(r.uniform(.5,2.6,34),r.uniform(.80,1.16,34)))]
        elif k=='curls':s.cap(T,c,1.13,lambda g:.055*abs(math.sin(RA(g*9))),(),0);r=np.random.default_rng(5);[s.ln([h(x-.08,y),h(x-.02,y+.07),h(x+.07,y+.03),h(x+.03,y-.04)],.65,mix(c,'14062A',.45),.8) for x,y in ((u*math.cos(g),u*math.sin(g)) for g,u in zip(r.uniform(.75,2.4,18),r.uniform(.74,1.05,18)))]
        elif k=='flat':
            w=.99*max(.88,abs(s.ch));z=s.path([h(-w*1.0,.30),h(-w*1.05,1.24),h(-w*.96,1.34),h(w*.96,1.34),h(w*1.05,1.24),h(w*1.0,.30),h(0,.72)],1,.22);s.cap(T,c,1.05,None,(),0,1.05,z);[s.ln([h(-w+w*2*j/8,1.30),h(-w+w*2*j/8,1.10)],.7,mix(c,'FFFFFF',.22),.8) for j in range(1,8)];s.ln([h(-w*.70,1.20),h(-w*.42,1.20)],2.0,'FFFFFF',.5)
        else:
            L=dict(slick=(-34,-16,2,20,38,120,160,-120,-160),plait=(-46,-22,0,22,46,110,140,180,-110,-140),curt=(-50,-26,26,50,130,180,-130),bob=(-44,-20,4,28,110,145,180,-110,-145),pony=(-40,-14,14,40,80,120,-80,-120),puffs=(-40,-14,0,14,40,90,-90,150,-150,180),bun=(-40,-14,14,40,90,-90,140,-140),long=(-30,0,24,44,110,140,180,-110,-140),neat=(-30,-6,18,42,120,-120,160),cap=(),mop=(),messy=()).get(k,());s.cap(T,c,1.07 if k!='bob' else 1.09,None,L)
        if k in('mop','messy','slick'):s.tufts(c,True,sw)
        if k=='plait':[s.plait_(q,c,sw,True) for q in(-1,1)]
        if k=='puffs':[s.ball((q*68,50),1.30,.42,c,True) for q in(-1,1)]
        if k=='bun' and s.bk:s.ball((180,42),1.02,.42,c,True)
        if k=='pony' and s.bk:s.tail(c,sw,p)
        if k=='long' and s.bk:lo=-1.36;x=sw*.2;z=s.path([h(-1.05,.2),h(-1.12,-.5),h(-1.14+x,lo),h(-.4+x,lo-.08),h(.4+x,lo-.02),h(1.14+x,lo),h(1.12,-.5),h(1.05,.2),h(.6,.3),h(-.6,.3)],1,.8);s.fill(z,c);z=s.path([h(-1.07,0),h(-1.12,-.5),h(-1.14+x,lo),h(-.4+x,lo-.08),h(.4+x,lo-.02),h(1.14+x,lo),h(1.12,-.5),h(1.07,0)],0,.8);s.line(z,1.05);[s.ln([h(q,.5),h(q*1.05+x,lo+.2)],.6,mix(c,'14062A',.5)) for q in(-.6,-.2,.25,.65)]
        if k in('long','pony','bob') and o.get('band') and k=='long':   # a hairband over the top
            L=[]
            for la in np.linspace(-90,90,25):
                x,y,z=(1.09*math.sin(RA(la))*math.cos(RA(s.hy)),1.09*math.cos(RA(la)),-math.sin(RA(la))*math.sin(RA(s.hy)))
                if y>.12 and z>-.25:L.append(h(x,y))
            if len(L)>2:z=s.tube(L,R*.16,0,1);s.shape(z,o['band'],edge=.004,w=.95)
        if k=='cap':
            b_=o.get('hatc','6A8A4A');z=s.path([h(1.14*math.cos(RA(g)),1.14*math.sin(RA(g))*(1. if g<90 else 1.)) for g in np.linspace(18,162,21)]+[h(-.6,.34),h(0,.38),h(.6,.34)],1,.5);s.shape(z,b_,edge=.022,w=1.05,inner=lambda:(s.ln([h(-1.1,.56),h(0,.66),h(1.1,.56)],.5,mix(b_,'14062A',.45)),s.ln([h(-.62,.88),h(-.30,1.02)],2.4,mix(b_,'FFFFFF',.6),.8)))
            if s.ch>-.3:
                P_=[s.F(a_,24,1.10)[:2] for a_ in(-52,-26,0,26,52)];Q_=[s.F(a_,20,r_)[:2] for a_,r_ in((46,1.34),(24,1.52),(0,1.60),(-24,1.52),(-46,1.34))];Q_=[(x,y-.10) for x,y in Q_];z=s.path([h(*q) for q in P_+Q_],1,.5);s.shape(z,mix(b_,'14062A',.16),edge=.008,w=1.)
R_=lambda s:s.a['R']
def walkf(t,sp=1.,am=1.):   # walking straight at us (or straight away)
    a=t*sp*2*math.pi;s1,c1=math.sin(a),math.cos(a);l,r=max(0,s1),max(0,-s1);return dict(lft=(-.048,.052*l*am),rft=(.048,.052*r*am),knee=1,bob=-.010*abs(c1)*am-.002,hx=.010*c1*am,lean=1.5*c1*am,tilt=-2.0*c1*am,lh=(-.150+.012*s1,.385+.030*max(0,-s1)*am),rh=(.150+.012*s1,.385+.030*max(0,s1)*am),sway=.10*math.cos(a-.8),cord=.007*math.cos(a-1.))
