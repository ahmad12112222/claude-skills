"""Flat puppets: every part its own outlined shape, drawn over 3D rooms.  Heights are 1; y goes up from the floor."""
import skia,math,numpy as np
LN='1F0A5C';SK='F3EAF6';SKD='CDB6DF'
def C(h,a=1.):h=h.lstrip('#');return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:6],16),int(255*a))
def mix(a,b,t):A,B=[[int(h[i:i+2],16) for i in(0,2,4)] for h in(a,b)];return '%02X%02X%02X'%tuple(int(p+(q-p)*t) for p,q in zip(A,B))
V=lambda *q:np.array(q,float)
def rot(v,d):a=math.radians(d);return V(v[0]*math.cos(a)-v[1]*math.sin(a),v[0]*math.sin(a)+v[1]*math.cos(a))
AGE=dict(man=dict(R=.133,hc=.862,sh=.700,sw=.098,tb=.405,tw=.092,leg=.078,arm=.066,u=.158,l=.140,hand=.046,foot=.080),woman=dict(R=.140,hc=.855,sh=.690,sw=.082,tb=.420,tw=.078,leg=.066,arm=.054,u=.150,l=.136,hand=.041,foot=.070),
 kid=dict(R=.172,hc=.824,sh=.622,sw=.098,tb=.318,tw=.106,leg=.083,arm=.076,u=.142,l=.122,hand=.050,foot=.088),small=dict(R=.232,hc=.765,sh=.505,sw=.098,tb=.222,tw=.110,leg=.084,arm=.076,u=.112,l=.098,hand=.048,foot=.086),baby=dict(R=.262,hc=.735,sh=.450,sw=.098,tb=.175,tw=.118,leg=.086,arm=.078,u=.094,l=.080,hand=.046,foot=.080))
class Pup:
    def __init__(s,**o):s.o=o;s.a=AGE[o.get('age','kid')]
    # ---- drawing tools, in body units
    def P(s,v):return skia.Point(*(s.org+V(v[0],-v[1])*s.k))
    def path(s,pts,close=1,ten=.5):   # a smooth line through points
        p=[V(*q) for q in pts];n=len(p);ten*=.62;z=skia.Path();z.moveTo(s.P(p[0]));g=lambda i:p[i%n] if close else p[min(max(i,0),n-1)]
        for i in range(n if close else n-1):a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);z.cubicTo(s.P(b+(c-a)*ten/3),s.P(c-(d-b)*ten/3),s.P(c))
        if close:z.close()
        return z
    def poly(s,pts,r=.012):z=skia.Path();z.addPoly([s.P(p) for p in pts],True);q=skia.Path();pt=skia.Paint(PathEffect=skia.CornerPathEffect.Make(r*s.k));pt.getFillPath(z,q);return q
    def oval(s,c,rx,ry,ang=0):
        z=skia.Path();q=s.P(c);z.addOval(skia.Rect(q.x()-rx*s.k,q.y()-ry*s.k,q.x()+rx*s.k,q.y()+ry*s.k));m=skia.Matrix();m.setRotate(-ang,q.x(),q.y());z.transform(m);return z
    def tube(s,pts,w,cap=1,smooth=1):
        z=s.path(pts,0) if smooth else skia.Path();
        if not smooth:z.moveTo(s.P(pts[0]));[z.lineTo(s.P(p)) for p in pts[1:]]
        q=skia.Path();skia.Paint(Style=skia.Paint.kStroke_Style,StrokeWidth=w*s.k,StrokeCap=skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap,StrokeJoin=skia.Paint.kRound_Join).getFillPath(z,q);return skia.Simplify(q) if hasattr(skia,'Simplify') else q
    def fill(s,p,col,a=1.,blur=0):s.c.drawPath(p,skia.Paint(AntiAlias=True,Color=C(col,a),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur*s.k) if blur else None))
    def line(s,p,w=1.,col=LN,a=1.,blur=0):s.c.drawPath(p,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w*s.lw,Color=C(col,a),StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur*s.k) if blur else None))
    def ln(s,pts,w=.62,col=LN,a=1.,smooth=1):s.line(s.path(pts,0) if smooth else s.tubeline(pts),w,col,a)
    def shape(s,p,col,sh=None,edge=.020,inner=None,w=1.,hi=.10):   # flat colour, airbrushed dark on the far side, a breath of light on the near one
        c=s.c;b=p.getBounds();sh=sh or mix(col,'1A0A6A',.42);c.save();c.clipPath(p,doAntiAlias=True);s.fill(p,col)
        d=edge*s.k;c.save();c.translate(-d*.55,-d*.35);c.drawPath(p,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=d*2.0,Color=C(sh,.62),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,d*.75)));c.restore()
        if hi:c.drawPath(p,skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(b.left()+b.width()*.34,b.top()+b.height()*.24),max(b.width(),b.height())*.62,[C(mix(col,'FFFFFF',.45),hi*4),C(col,0)])))
        if inner:inner()
        c.restore();s.line(p,w)
    def dash(s,a,b,w=.010,col='FFFFFF',al=.55):s.fill(s.tube([a,b],w,smooth=0),col,al)
    # ---- hands: round fingers, each with its own outline
    def hand(s,h,d,kind,flip=1,z=1.):
        k=s.a['hand']*z*.92;d=V(*d)/(np.linalg.norm(d)+1e-9);n=V(-d[1],d[0])*flip;Q=lambda x,y:V(*h)+(n*x+d*y)*k
        fw=.62;F,T=dict(open=([(-.72,.35,-1.18,1.62),(-.26,.6,-.42,1.98),(.24,.6,.36,1.96),(.68,.35,1.04,1.60)],(.60,-.10,1.52,.42)),relax=([(-.62,.3,-.66,1.22),(-.20,.4,-.22,1.42),(.22,.4,.20,1.42),(.60,.3,.56,1.26)],(.66,-.1,.98,.74)),fist=([(-.62,.55,-.62,.92),(-.21,.62,-.21,1.02),(.20,.62,.20,1.02),(.60,.55,.60,.92)],(.74,.0,.34,.42)),point=([(-.62,.5,-.60,.84),(-.21,.55,-.20,.92),(.20,.55,.20,.92),(.58,.5,.70,2.05)],(.72,.0,.10,.40)),flat=([(-.60,.3,-.78,1.6),(-.20,.4,-.26,1.86),(.21,.4,.24,1.86),(.60,.3,.68,1.62)],(.62,-.1,1.20,.72)),grip=([(-.62,.35,-.30,.80),(-.62,.35,-.30,.80)],(.7,.0,.3,.5)))[kind]
        f0=lambda a:s.tube([Q(a[0],a[1]),Q(a[2],a[3])],fw*k,smooth=0);pal=s.oval(Q(0,.10),.92*k,.86*k,math.degrees(math.atan2(d[1],d[0]))-90)
        def one(p):s.c.save();s.fill(p,SK);s.c.restore();s.line(p,.85)
        if kind!='fist':[one(f0(a)) for a in F]
        s.shape(pal,SK,SKD,edge=.010,w=.85,hi=.05)
        if kind!='fist':[s.fill(s.tube([Q(a[0],a[1]-.25),Q(a[0]*.75+a[2]*.25,a[1]*.72+a[3]*.28)],(fw-.13)*k,smooth=0),SK) for a in F]
        else:[one(f0(a)) for a in F]
        [s.fill(s.tube([Q(a[0]*.45+a[2]*.55+.12,a[1]*.45+a[3]*.55),Q(a[0]*.25+a[2]*.75+.12,a[1]*.25+a[3]*.75)],.10*k,smooth=0),SKD,.55) for a in F if kind in('open','flat','relax')]
        t=f0(T);one(t);s.fill(s.tube([Q(T[0]-.22,T[1]),Q(T[0]*.72+T[2]*.28,T[1]*.72+T[3]*.28)],(fw-.13)*k,smooth=0),SK) if kind!='fist' and kind!='point' else 0
    def ik(s,a,b,u,l,sg):
        a,b=V(*a),V(*b);v=b-a;d=min(np.linalg.norm(v),(u+l)*.999);e=v/(np.linalg.norm(v)+1e-9);b=a+e*d;x=(u*u-l*l+d*d)/(2*d+1e-9);h=math.sqrt(max(0,u*u-x*x));return a+e*x+V(-e[1],e[0])*h*sg,b
    # ---- the whole person
    def draw(s,c,x,y,H,**p):
        o,a=s.o,s.a;s.c=c;s.org=V(x,y);s.k=H;s.lw=max(1.4,.0088*H*(a['R']/.172)**.5);s.t=t=p.get('turn',0.);lean=p.get('lean',0.);bob=p.get('bob',0.);sq=p.get('squash',0.)
        hip=V(p.get('hx',0.),a['tb']+.02+bob);tr=lambda v:hip+rot(V(v[0]*(1+sq),(v[1]-a['tb']-.02)*(1-sq)),-lean);s.tr=tr
        if p.get('shadow',1):
            q=s.P((p.get('hx',0),.0));c.drawOval(skia.Rect(q.x()-.17*H,q.y()-.030*H,q.x()+.17*H,q.y()+.034*H),skia.Paint(Color=C('1A1040',.50),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,.014*H)))
            c.save();c.translate(q.x(),q.y());c.rotate(-7);c.drawOval(skia.Rect(-.04*H,-.030*H,.46*H,.022*H),skia.Paint(Color=C('1A1040',.26),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,.016*H)));c.restore()
        sd=p.get('side',0);s.sd=sd
        if sd:p=dict(p);far='l' if sd>0 else 'r';near='r' if sd>0 else 'l';p.setdefault(far+'back',1);S={q:tr((sd*(-.010 if q==near else .012),a['sh']-a['arm']*.42)) for q in'lr'}
        else:S={'l':tr((-a['sw']*.86,a['sh']-a['arm']*.42)),'r':tr((a['sw']*.86,a['sh']-a['arm']*.42))}
        s.S=S
        al=a['u']+a['l']
        def arm(q):
            sg=-1 if q=='l' else 1;h=p.get(q+'h');h=V(*(h if h is not None else (S[q][0]+sg*al*.16,S[q][1]-al*.95)));e,h=s.ik(S[q],h,a['u'],a['l'],p.get(q+'e',sg));s.sleeve(q,S[q],e,h,p.get(q+'k','relax'),p.get(q+'f',1 if q=='l' else -1),p.get(q+'a'))
        for q in'lr':
            if p.get(q+'back'):arm(q)
        if p.get('sit') is not None:s.torso(p);s.legs(p,hip)
        else:s.legs(p,hip);s.torso(p)
        head=tr((0,a['hc']))+V(*p.get('hd',(0,0)));s.hd=head;s.tilt=p.get('tilt',0.)
        over=[q for q in'lr' if not p.get(q+'back') and p.get(q+'top')];[arm(q) for q in'lr' if not p.get(q+'back') and q not in over]
        s.collar(p);s.head(p);[arm(q) for q in over]
    def legs(s,p,hip):
        o,a=s.o,s.a;w=a['leg'];side=abs(s.t)>.75
        if p.get('nolegs'):return
        if s.sd:return s.sidelegs(p,hip)
        if p.get('sit') is not None:   # facing us on a seat: thighs come forward, shins hang down
            d=p['sit'];L=a['tb']-.05;sp=p.get('spread',1.)
            for q in(-1,1):
                kn=hip+V(q*w*1.02*sp,-.050);ft_=kn+V(q*w*.30*sp,-L*.60+d);sh=ft_;c0=o.get('shoe',('E2263C','F6F3FA'))[0 if q<0 else 1];F=a['foot']
                s.shape(s.path([sh+V(-F*.46,.0),sh+V(-F*.50,F*.42),sh+V(0,F*.84),sh+V(F*.50,F*.42),sh+V(F*.46,.0)],1,1.),c0,edge=.010,hi=.08);s.shape(s.path([sh+V(-F*.50,-.004),sh+V(-F*.49,F*.18),sh+V(F*.49,F*.18),sh+V(F*.50,-.004)],1,.5),'FFFFFF' if c0!='F6F3FA' else 'E2263C',edge=.004,w=.8,hi=0)
                s.shape(s.tube([kn+V(0,-.004),ft_+V(0,F*.80)],w*1.0,0),mix(o['legc'],'14066A',.10),edge=.016,hi=.05,inner=lambda:s.ln([ft_+V(-w*.4,F*1.05),ft_+V(w*.1,F*1.12)],.5))
                th=s.path([hip+V(q*w*.04,.030),hip+V(q*w*1.10,.040),kn+V(q*w*.60,.026),kn+V(q*w*.66,-w*.30),kn+V(q*w*.30,-w*.70),kn+V(-q*w*.34,-w*.68),kn+V(-q*w*.62,-w*.26),hip+V(q*w*.06,-.030)],1,.9);s.shape(th,mix(o['legc'],'FFFFFF',.07),edge=.018,hi=.14,inner=lambda:(s.ln([kn+V(-w*.34,-w*.30),kn+V(0,-w*.42),kn+V(w*.32,-w*.28)],.6),s.dash(kn+V(-w*.22,w*.16),kn+V(w*.10,w*.20),.007,al=.30)))
            return
        for q in('l','r') if s.t>=0 else('r','l'):
            sg=-1 if q=='l' else 1;h=hip+V(sg*w*(.56 if not side else .12),.0);f=V(*p.get(q+'ft',(hip[0]+sg*w*(.62 if not side else .2),0)));L=a['tb']+.02-.062;kn,an=s.ik(h,f+V(0,.062),L*.52,L*.52,p.get(q+'n',(1 if s.t<0 else -1)*(1 if side or p.get('walk') else sg*-.6)) )
            if np.linalg.norm(h-(f+V(0,.062)))>L*.985:kn=(h+an)/2+V(sg*.004,0)
            # shoe
            c0=o.get('shoe',('E2263C','F6F3FA'))[0 if q=='l' else 1];dr=s.t if abs(s.t)>.2 else sg*.30;Lf=a['foot']*(.80+.45*abs(dr));fr=p.get(q+'fr',0.);ft=lambda v:f+rot(V(v[0]*(1 if dr>=0 else -1),v[1]),fr*(1 if dr>=0 else -1));hf=a['foot']*.74
            top=s.path([ft((-Lf*.50,.008)),ft((-Lf*.52,hf*.8)),ft((-Lf*.10,hf*1.25)),ft((Lf*.22,hf*.92)),ft((Lf*.80,hf*.46)),ft((Lf*.86,.008))],1,.8);s.shape(top,c0,edge=.010,hi=.08)
            s.shape(s.path([ft((-Lf*.56,.002)),ft((-Lf*.56,.018)),ft((Lf*.88,.018)),ft((Lf*.88,.002))],1,.4),'FFFFFF' if c0!='F6F3FA' else 'E2263C',edge=.004,w=.8,hi=0);[s.ln([ft((Lf*(.18+.13*j),hf*(.94-.14*j))),ft((Lf*(.30+.13*j),hf*(1.0-.16*j)))],.7,'FFFFFF' if c0!='F6F3FA' else 'B9A9DC') for j in(0,1,2)]
            z=s.tube([h,kn,an+(an-kn)/(np.linalg.norm(an-kn)+1e-9)*.006],w,0);d=(an-kn)/(np.linalg.norm(an-kn)+1e-9);n=V(-d[1],d[0])
            def fold():
                s.ln([kn+n*w*.5*sg,kn+n*w*.12*sg-d*.012],.5);s.ln([kn+n*w*.5*sg+d*.018,kn+n*w*.2*sg+d*.010],.45);s.ln([an-d*.020-n*w*.5,an-d*.010+n*w*.05],.5);s.dash(h+(kn-h)*.35-n*w*.26,h+(kn-h)*.75-n*w*.26,.006,al=.22)
            s.shape(z,o['legc'],inner=fold,edge=.016,hi=.05)
        s.shape(s.path([hip+V(-w*1.10,.05),hip+V(w*1.10,.05),hip+V(w*1.10,-.022),hip+V(0,-.050),hip+V(-w*1.10,-.022)],1,.35),o['legc'],w=.01,hi=0,edge=.001)
    def sidelegs(s,p,hip):   # seen from the side.  the far leg is drawn first and a shade darker
        o,a=s.o,s.a;w=a['leg']*1.04;sd=s.sd;L=a['tb']+.02-.062
        for q in(('l','r') if sd>0 else ('r','l')):
            fr=q==('l' if sd>0 else 'r');col=mix(o['legc'],'14066A',.24) if fr else o['legc'];h=hip+V(sd*(.010 if fr else -.006),-.004);f=V(*p.get(q+'ft',(hip[0],0)));rl=p.get(q+'fr',0.);piv=f+V(sd*a['foot']*.30,0);ank=piv+rot(V(-sd*a['foot']*.30,.062),rl*sd);kn,an=s.ik(h,ank,L*.522,L*.522,sd)
            c0=o.get('shoe',('E2263C','F6F3FA'))[0 if q=='l' else 1];c0=mix(c0,'14066A',.18) if fr else c0;Lf=a['foot']*1.22;hf=a['foot']*.74;ft=lambda v:piv+rot(V(sd*(v[0]-a['foot']*.30),v[1]),rl*sd)
            top=s.path([ft((-Lf*.46,.008)),ft((-Lf*.48,hf*.8)),ft((-Lf*.06,hf*1.25)),ft((Lf*.24,hf*.92)),ft((Lf*.78,hf*.46)),ft((Lf*.84,.008))],1,.8);s.shape(top,c0,edge=.010,hi=.08);s.shape(s.path([ft((-Lf*.52,.002)),ft((-Lf*.52,.018)),ft((Lf*.86,.018)),ft((Lf*.88,.002))],1,.4),'FFFFFF' if o.get('shoe',('','F6F3FA'))[0 if q=='l' else 1]!='F6F3FA' else 'E2263C',edge=.004,w=.8,hi=0);[s.ln([ft((Lf*(.18+.13*j),hf*(.94-.14*j))),ft((Lf*(.30+.13*j),hf*(1.0-.16*j)))],.7,'FFFFFF' if c0[:2]!='F6' else 'B9A9DC') for j in(0,1,2)]
            d=(an-kn)/(np.linalg.norm(an-kn)+1e-9);n=V(-d[1],d[0])
            def fold():[s.ln([kn+n*w*.5*sd*-1+d*(.004+.014*j),kn-n*w*.12*sd+d*(.010+.012*j)],.5,mix(col,'0A0440',.5)) for j in(0,1)];s.dash(h+(kn-h)*.30-V(w*.24,0),h+(kn-h)*.75-V(w*.24,0),.006,al=.20);s.ln([an-d*.016-n*w*.5,an-d*.008+n*w*.1],.5,mix(col,'0A0440',.5))
            k2=kn+(h-kn)*.10;k3=kn+(an-kn)*.10;s.shape(s.tube([h,k2,k3,an+d*.006],w,0),col,inner=fold,edge=.016,hi=.05)
            if o.get('well'):s.shape(s.tube([an-d*a['tb']*.24,an-d*.004],w*1.16,1),c0,edge=.014,inner=lambda:s.dash(an-d*a['tb']*.22-n*w*.28,an-d*.01-n*w*.28,.008,al=.6))
            if o.get('well'):z_=s.path([ft((-Lf*.47,.016)),ft((-Lf*.50,hf*1.1)),ft((-Lf*.10,hf*1.5)),ft((Lf*.26,hf*1.2)),ft((Lf*.78,hf*.78)),ft((Lf*.86,.016))],1,.85);s.shape(z_,c0,edge=.012,hi=.05,inner=lambda:s.dash(ft((Lf*.36,hf*.80)),ft((Lf*.62,hf*.62)),.008,al=.6))
            if o.get('boxers'):z_=s.tube([h+V(0,.02),h+(kn-h)*.62],w*1.34,0);s.shape(z_,'FBF7FF',SKD,edge=.012,inner=lambda:[s.fill(s.oval(h+(kn-h)*(.10+.26*j)+V(.018*(-1)**j,0),.011,.011),'F0407A') for j in(0,1,2)])
        s.shape(s.path([hip+V(-w*.62,.05),hip+V(w*.62,.05),hip+V(w*.60,-.020),hip+V(0,-.034),hip+V(-w*.60,-.020)],1,.35),o['legc'],w=.01,hi=0,edge=.001)
    def torso(s,p):
        o,a=s.o,s.a;tr=s.tr;sw,tw,sh,tb=a['sw'],a['tw'],a['sh'],a['tb'];sl_=.70 if s.sd else 1.;sw,tw=sw*sl_*(1.06 if s.sd else 1),tw*sl_*(1.06 if s.sd else 1);col=o['topc'];t=o['top'];tu=s.t*.022 if not s.sd else s.sd*tw*.62
        body=s.path([tr((-sw*.55,sh+.012)),tr((sw*.55,sh+.012)),tr((sw*1.0,sh-.030)),tr((tw*1.06,(sh+tb)/2)),tr((tw*1.10,tb+.020)),tr((tw*.98,tb-.006)),tr((-tw*.98,tb-.006)),tr((-tw*1.10,tb+.020)),tr((-tw*1.06,(sh+tb)/2)),tr((-sw*1.0,sh-.030))],1,.72);X=lambda x,z:tr((x+tu,z));zz=lambda q:tb+(sh-tb)*q;dk=mix(col,'14066A',.45)
        bk_=p.get('back')
        def inn():
            if bk_:s.ln([tr((-tw*1.1,zz(.085))),X(0,zz(.055)),tr((tw*1.1,zz(.085)))],.6);return
            if t=='hoodie':
                pk=s.path([X(-tw*.62,zz(.10)),X(-tw*.40,zz(.40)),X(tw*.40,zz(.40)),X(tw*.62,zz(.10))],0,.2);s.fill(pk,dk,.18);s.line(pk,.6);s.ln([tr((-tw*1.1,zz(.085))),X(0,zz(.055)),tr((tw*1.1,zz(.085)))],.6);[s.ln([X(x*tw,zz(.07)),X(x*tw,zz(-.01))],.4,dk) for x in np.linspace(-.9,.9,9)]
            if t=='blazer':
                s.fill(s.path([X(-sw*.42,sh+.02),X(sw*.42,sh+.02),X(sw*.10,zz(.42)),X(0,zz(.36)),X(-sw*.10,zz(.42))],1,.1),o.get('under','FBF7FF'));tie=s.path([X(-.014,sh-.004),X(.014,sh-.004),X(.010,sh-.026),X(.022,zz(.52)),X(0,zz(.42)),X(-.022,zz(.52)),X(-.010,sh-.026)],1,.12);s.fill(tie,o.get('tie','D8263E'));s.line(tie,.55);s.ln([X(-.010,sh-.026),X(.010,sh-.026)],.5)
                for q in(-1,1):l=s.path([X(q*sw*.44,sh+.014),X(q*sw*.82,zz(.74)),X(q*sw*.56,zz(.70)),X(q*.004,zz(.37)),X(q*sw*.30,zz(.80))],1,.15);s.fill(l,mix(col,'FFFFFF',.08));s.line(l,.6);s.ln([X(q*tw*.36,zz(.20)),X(q*tw*.86,zz(.22))],.6)
                s.ln([X(0,zz(.37)),X(0,tb-.01)],.6);s.fill(s.oval(X(.016,zz(.27)),.0075,.0075),'F2C14E')
            if t=='cardi':
                s.fill(s.path([X(-sw*.40,sh+.02),X(sw*.40,sh+.02),X(0,zz(.40))],1,.1),o.get('under','FBF7FF'));s.ln([X(-sw*.42,sh+.02),X(0,zz(.40)),X(sw*.42,sh+.02)],.6,smooth=1);s.ln([X(0,zz(.40)),X(0,tb-.01)],.6);[s.fill(s.oval(X(.016,zz(q)),.007,.007),'F2C14E') for q in(.30,.17)];s.ln([tr((-tw*1.1,zz(.085))),X(0,zz(.06)),tr((tw*1.1,zz(.085)))],.55);[s.line(s.path([X(q*tw*.30,zz(.34)),X(q*tw*.82,zz(.34)),X(q*tw*.80,zz(.15)),X(q*tw*.34,zz(.15))],1,.12),.5) for q in(-1,1)]
            if t=='tee' and o.get('logo'):s.fill(s.path([X(.040*(1 if i%2==0 else .46)*math.sin(i*math.pi/5),zz(.56)+.041*(1 if i%2==0 else .46)*math.cos(i*math.pi/5)) for i in range(10)],1,0),o['logo'])
            if o.get('stripe'):[s.fill(s.path([tr((-tw*1.3,zz(q))),X(0,zz(q-.02)),tr((tw*1.3,zz(q))),tr((tw*1.3,zz(q+.11))),X(0,zz(q+.09)),tr((-tw*1.3,zz(q+.11)))],1,.2),o['stripe']) for q in(.06,.30,.54,.78)]
            if o.get('dung'):
                g=o['legc'];bb=s.path([X(-tw*.52,zz(.74)),X(tw*.52,zz(.74)),X(tw*.62,zz(.36)),tr((tw*1.2,zz(.26))),tr((tw*1.2,tb-.03)),tr((-tw*1.2,tb-.03)),tr((-tw*1.2,zz(.26))),X(-tw*.62,zz(.36))],1,.25);s.fill(bb,g);s.line(bb,.6);pk=s.path([X(-tw*.30,zz(.58)),X(tw*.30,zz(.58)),X(tw*.26,zz(.32)),X(-tw*.26,zz(.32))],1,.2);s.line(pk,.5)
                for q in(-1,1):st=s.tube([X(q*tw*.44,zz(.70)),X(q*tw*.62,sh+.03)],.017,0,0);s.fill(st,g);s.line(st,.5);s.fill(s.oval(X(q*tw*.42,zz(.68)),.009,.009),'F6C445');s.line(s.oval(X(q*tw*.42,zz(.68)),.009,.009),.5)
            [s.ln([tr((q*tw*1.06,zz(.30+.10*j))),tr((q*tw*.78,zz(.27+.10*j)))],.45,dk) for q in(-1,1) for j in(0,1)]
        s.shape(body,col,dk,inner=inn,edge=.022)
    def sleeve(s,q,S,e,h,kind,flip,ang):
        o,a=s.o,s.a;w=a['arm'];col=o['topc'];d=(h-e)/(np.linalg.norm(h-e)+1e-9);hd=d if ang is None else V(math.cos(math.radians(ang)),math.sin(math.radians(ang)));n=V(-d[1],d[0]);dk=mix(col,'14066A',.45);el=e
        # soften the elbow a touch
        A1=S+(e-S)*.80;A2=e+(h-e)*.20
        if o.get('short'):
            s.shape(s.tube([S,A1,e+(A1-e)*.25+(A2-e)*.25,A2,h],w*.62,1),SK,SKD,edge=.012,hi=.05);s.hand(h+d*.012,hd,kind,flip);v=(e-S)/np.linalg.norm(e-S);m=V(-v[1],v[0]);z=S+v*a['u']*.62;s.shape(s.path([S+v*-.030+m*w*.30,S+v*-.030-m*w*.30,S-m*w*.52,z-m*w*.60,z+m*w*.60,S+m*w*.52],1,.75),col,dk,edge=.014);s.ln([z-v*.012-m*w*.56,z-v*.012+m*w*.56],.45,dk);return
        s.hand(h+d*.010,hd,kind,flip)
        def fold():
            [s.ln([e+n*w*.5*sg_+d*(.004+.016*j),e+n*w*.10*sg_+d*(.012+.014*j)],.5,dk) for j in(0,1,2) for sg_ in(1,)];u=(e-S)/(np.linalg.norm(e-S)+1e-9);m=V(-u[1],u[0]);g=1 if m[0]<0 else -1;s.dash(S+u*a['u']*.18+m*g*w*.24,S+u*a['u']*.52+m*g*w*.24,.0085,mix(col,'FFFFFF',.62),.95);n2=n*(1 if n[1]>0 or n[0]<0 else -1);s.dash(e+d*a['l']*.34+n2*w*.22,e+d*a['l']*.60+n2*w*.22,.0075,mix(col,'FFFFFF',.62),.9)
        s.shape(s.tube([S,A1,e+(A1-e)*.22+(A2-e)*.22,A2,h-d*.018],w,1),col,dk,inner=fold,edge=.018)
        cc=o.get('cuffc',col);cu=s.poly([h-d*.030+n*w*.46,h+d*.004+n*w*.46,h+d*.004-n*w*.46,h-d*.030-n*w*.46],.012);s.shape(cu,cc,mix(cc,'14066A',.45),edge=.008,w=.85,hi=.04,inner=(lambda:[s.ln([h-d*.026+n*w*x,h-d*.002+n*w*x],.4,mix(cc,'14066A',.55)) for x in(-.28,-.10,.10,.28)]) if o['top'] in('hoodie','cardi') else None)
    def collar(s,p):
        o,a=s.o,s.a;tr=s.tr;sh=a['sh'];col=o['topc'];tu=s.t*.022 if not s.sd else s.sd*.016;R=a['R'];a=dict(a,sw=a['sw']*(.80 if s.sd else 1));dk=mix(col,'14066A',.45);t=o['top']
        if t!='hoodie':
            nk=s.tube([tr((tu,sh-.004)),tr((tu,sh+.05))],a['sw']*.56,0);s.shape(nk,SK,SKD,edge=.012,hi=0)
            if t in('tee','cardi'):s.shape(s.tube([tr((-a['sw']*.36+tu,sh+.012)),tr((tu,sh-.006)),tr((a['sw']*.36+tu,sh+.012))],.020),dk if t=='tee' else col,dk,edge=.006,w=.8,hi=.04)
            if t=='blazer':[s.shape(s.path([tr((tu+q*.006,sh-.004)),tr((tu+q*a['sw']*.44,sh+.030)),tr((tu+q*a['sw']*.50,sh+.006)),tr((tu+q*a['sw']*.22,sh-.022))],1,.2),'FFFFFF',SKD,edge=.006,w=.75,hi=0) for q in(-1,1)]
            return
        # the hood lies round the neck, with two cords
        hd=s.path([tr((-R*.96,sh+.050)),tr((-R*.86,sh-.006)),tr((-R*.42,sh-.040)),tr((tu,sh-.052)),tr((R*.42,sh-.040)),tr((R*.86,sh-.006)),tr((R*.96,sh+.050)),tr((R*.55,sh+.085)),tr((-R*.55,sh+.085))],1,.85)
        s.shape(hd,col,dk,edge=.020,inner=lambda:(s.ln([tr((-R*.62,sh+.02)),tr((-R*.20,sh-.020)),tr((tu,sh-.050))],.6),s.ln([tr((R*.62,sh+.02)),tr((R*.20,sh-.020)),tr((tu,sh-.050))],.6)))
        if p.get('back'):s.shape(s.path([tr((-R*.58,sh+.022)),tr((-R*.50,sh-.060)),tr((-R*.18,sh-.128)),tr((R*.18,sh-.128)),tr((R*.50,sh-.060)),tr((R*.58,sh+.022)),tr((0,sh+.045))],1,.95),col,dk,edge=.022,inner=lambda:s.ln([tr((-R*.34,sh-.010)),tr((0,sh-.052)),tr((R*.34,sh-.010))],.7));return
        cd=o.get('cord','35D0E8');sw=p.get('cord',0.)
        for q in(-1,1):
            b=tr((tu+q*R*.26,sh-.026));L=[b,b+V(q*.004+sw*.3,-.030),b+V(-q*.006+sw*.7,-.058),b+V(q*.004+sw,-.088)];z=s.tube(L,.0135);s.fill(z,cd);s.line(z,.7);e0=L[-1];tp=s.poly([e0+V(-.0095,.004),e0+V(.0095,.004),e0+V(.0115,-.024),e0+V(-.0115,-.024)],.004);s.fill(tp,mix(cd,'FFFFFF',.25));s.line(tp,.7);s.dash(b+V(-.003,-.006),L[1]+V(-.003,0),.004,al=.8)
    # ---- heads
    def h(s,x,y):return s.hd+rot(V(x,y)*s.a['R'],-s.tilt)   # in head radii
    def head(s,p):
        o,a=s.o,s.a;R=a['R'];c=s.c;h=s.h;t=s.t;s.hair_back(p);b=p.get('blush',0.);red=p.get('red',0.);sk=mix(SK,'F2708C',red)
        if o.get('ears'):
            for q in(-1,1):
                if q*t<.55:s.shape(s.oval(h(q*(1.0-.05*abs(t))+t*-.10,-.06),R*.17,R*.22),sk,SKD,edge=.008,w=.9,hi=0);s.ln([h(q*1.02+t*-.10,.04),h(q*1.08+t*-.10,-.05),h(q*1.0+t*-.10,-.12)],.5,mix(SKD,LN,.4))
        z=s.oval(s.hd,R*1.0,R*.985,-s.tilt)
        def inn():
            g=s.P(h(-.05,.30));c.drawPath(z,skia.Paint(Shader=skia.GradientShader.MakeRadial(g,R*s.k*1.45,[C('FFFFFF',.95*(1-red)),C(sk,0)])))
            m=skia.Path();m.addPath(z);q=s.oval(h(.085,-.055),R*1.0,R*.99);c.save();c.clipPath(q,skia.ClipOp.kDifference,True);c.drawPath(m,skia.Paint(AntiAlias=True,Color=C(SKD,.80)));c.restore()   # the near edge catches a lilac rim
            s.fill(s.oval(h(.0,-1.02),R*.95,R*.42),SKD,.55,.022)
            if b or red:[s.fill(s.oval(h(q*.52+t*.34,-.36),R*.20,R*.15),'FF5C8A',.55*max(b,red),.016) for q in(-1,1)]
            s.dash(h(-.02+.1,.80),h(.17+.05,.79),.010,al=.9)
        s.c.save();s.fill(z,sk);s.c.clipPath(z,doAntiAlias=True);inn();s.c.restore();s.line(z,1.12);(0 if p.get('back') or p.get('blank') else s.face(p));s.hair(p)
    def face(s,p):
        o,h=s.o,s.h;t=s.t;R=s.a['R'];lk=p.get('look',(0,0));ox=t*.42;ep=.385*(1-.16*abs(t));ey=.02+p.get('pitch',0.);lid=p.get('lid',1.);br=p.get('brow',0.);an=p.get('ang',0.);al=p.get('angl',an);ar=p.get('angr',an);bl=p.get('browl',br);brr=p.get('browr',br);bc=o.get('bc',LN);k=p.get('eye',1.)
        for q in(-1,1):
            cx=ox+q*ep+lk[0]*.09;cy=ey+lk[1]*.07;sx=(1-.34*max(0,q*t))*(1.);w,hh=.168*sx*k,.265*k;ag,bo=(al,bl) if q<0 else (ar,brr)
            if lid=='happy' or (not isinstance(lid,str) and lid<.08):
                u=.10 if lid=='happy' else -.07;s.ln([h(cx-w*1.05,cy-.02),h(cx,cy+u),h(cx+w*1.05,cy-.02)],1.7)
            else:
                e=s.oval(h(cx,cy),R*w,R*hh,-s.tilt);s.c.save();top=cy+hh*(2*min(1,lid)-1);sl=-q*ag*.0048*(1 if lid<1 else 0)
                if lid<1:s.c.clipPath(s.path([h(cx-.5,top-sl*0+q*sl*-.5),h(cx+.5,top+q*sl*.5),h(cx+.5,cy-.6),h(cx-.5,cy-.6)],1,0),doAntiAlias=True)
                s.fill(e,LN);iy=cy-hh*.42;s.c.clipPath(e,doAntiAlias=True);s.fill(s.oval(h(cx,cy-hh*.92),R*w*1.05,R*hh*.62),o.get('eye','7A4FE0'),.95,.010);s.fill(s.oval(h(cx,cy-hh*1.02),R*w*.8,R*hh*.32),mix(o.get('eye','7A4FE0'),'FFFFFF',.45),.8,.006)
                gy=min(cy+hh*.40,top-.085);s.fill(s.oval(h(cx-w*.30,gy),R*.060,R*.064),'FFFFFF');s.fill(s.oval(h(cx+w*.32,cy-hh*.36),R*.030,R*.032),'FFFFFF');s.c.restore()
                if lid<1:s.ln([h(cx-w*1.12,top+q*sl*-.3*w*2),h(cx+w*1.12,top+q*sl*.3*w*2)],1.3)
                if o.get('lash'):[s.ln([h(cx+q*w*.86,cy+hh*(.52-.26*j)),h(cx+q*w*(1.42),cy+hh*(.80-.30*j))],1.0) for j in(0,1)]
                else:s.ln([h(cx+q*w*.80,min(top,cy+hh*.62)-.01),h(cx+q*w*1.16,min(top,cy+hh*.62)+.045)],.8)
            by=cy+.385+.09*bo;d=ag*.0055;z=s.tube([h(cx-q*.19,by-d),h(cx+q*.02,by+.045),h(cx+q*.21,by+d-.005)],R*.088)
            s.fill(z,bc)
            if o.get('nick') and q>0:s.ln([h(cx+.075,by-.05),h(cx+.125,by+.10)],1.3,SK)
        m=p.get('mouth','smile');mx=ox*1.12;my=-.44+p.get('pitch',0.)*.6
        if o.get('tache'):
            for q in(-1,1):z=s.path([h(mx,my+.23),h(mx+q*.14,my+.25),h(mx+q*.31,my+.11),h(mx+q*.36,my+.17),h(mx+q*.30,my+.05),h(mx+q*.13,my+.08),h(mx,my+.13)],1,.7);s.fill(z,o['tache']);s.line(z,.7)
            my-=.05
        if m=='smile':s.ln([h(mx-.15,my+.045),h(mx-.05,my-.025),h(mx+.05,my-.025),h(mx+.15,my+.045)],1.9)
        if m=='smirk':s.ln([h(mx-.10,my-.01),h(mx+.02,my-.03),h(mx+.15,my+.05)],1.9)
        if m=='flat':s.ln([h(mx-.09,my),h(mx+.09,my)],1.9)
        if m=='sad':s.ln([h(mx-.12,my-.045),h(mx,my+.03),h(mx+.12,my-.045)],1.9)
        if m=='wob':s.ln([h(mx-.15,my-.01),h(mx-.07,my+.03),h(mx+.01,my-.02),h(mx+.08,my+.03),h(mx+.15,my-.01)],1.7)
        if m=='dot':s.fill(s.oval(h(mx,my),R*.065,R*.045),LN)
        if isinstance(m,tuple):   # (open 0..1, width, smile)
            op,mw,sm=m;W=.20*mw;y0=my+.05
            if op<.12:s.ln([h(mx-W*.7,my+.03*sm),h(mx,my-.02*sm),h(mx+W*.7,my+.03*sm)],1.8)
            else:
                z=s.path([h(mx-W,y0+.05*sm),h(mx-W*.4,y0+.012*sm),h(mx+W*.4,y0+.012*sm),h(mx+W,y0+.05*sm),h(mx+W*.72,y0-.24*op),h(mx,y0-.36*op),h(mx-W*.72,y0-.24*op)],1,.8);s.c.save();s.c.clipPath(z,doAntiAlias=True);s.fill(z,'3A0838');s.fill(s.oval(h(mx+.02,y0-.38*op),R*W*.72,R*.17*op),'F0668A')
                if op>.3:s.fill(s.path([h(mx-W,y0+.10),h(mx+W,y0+.10),h(mx+W*.9,y0-.055*op),h(mx-W*.9,y0-.055*op)],1,.2),'FFFFFF')
                s.c.restore();s.line(z,1.0)
        if o.get('scar'):[s.ln([h(ox+.70-.045,-.14+j*.05),h(ox+.70+.045,-.14-j*.05)],.8) for j in(-1,1)]
        if o.get('glasses'):
            for q in(-1,1):s.line(s.oval(h(ox+q*ep,ey+.01),R*.285*(1-.25*max(0,q*t)),R*.325),1.15,o.get('gc',LN));s.fill(s.path([h(ox+q*ep-.10,ey+.22),h(ox+q*ep-.02,ey+.26),h(ox+q*ep-.13,ey-.02),h(ox+q*ep-.18,ey+.06)],1,.2),'FFFFFF',.35);s.ln([h(ox+q*(ep+.28),ey+.05),h(ox*.3+q*.98,ey+.10)],1.1,o.get('gc',LN))
            s.ln([h(ox-ep+.28,ey+.05),h(ox,ey+.10),h(ox+ep-.28,ey+.05)],1.1,o.get('gc',LN))
        for x,y in p.get('sweat',()):z=s.path([h(x,y+.13),h(x+.045,y),h(x,y-.045),h(x-.045,y)],1,.8);s.fill(z,'8FD8F2');s.line(z,.6,'2E86B8');s.fill(s.oval(h(x-.012,y),R*.014,R*.018),'FFFFFF')
    def hair_back(s,p):
        o,h=s.o,s.h;k=o.get('hair');c=o.get('hairc','3A2A2A');t=s.t;sw=p.get('sway',0.)
        if k=='long':
            z=s.path([h(-.90,.55),h(-1.12,.0),h(-1.14+sw*.1,-.60),h(-1.10+sw*.3,-1.05),h(-1.30+sw*.5,-1.42),h(-.86+sw*.4,-1.36),h(-.50+sw*.3,-1.22),h(0,-1.16),h(.50+sw*.3,-1.22),h(.86+sw*.4,-1.36),h(1.30+sw*.5,-1.42),h(1.10+sw*.3,-1.05),h(1.14+sw*.1,-.60),h(1.12,.0),h(.90,.55)],1,.8);s.shape(z,mix(c,'14066A',.30),edge=.02,inner=lambda:[s.ln([h(q*1.0,-.3),h(q*(.98)+sw*.3,-1.0),h(q*1.06+sw*.4,-1.32)],.6,mix(c,'0A0430',.6)) for q in(-1,1)])
    def hair(s,p):
        o,h=s.o,s.h;R=s.a['R'];k=o.get('hair');c=o.get('hairc','3A2A2A');t=s.t;sw=p.get('sway',0.);dk=mix(c,'14062A',.5);hl=mix(c,'FFFFFF',.45)
        if k=='drop':   # one heavy drop of ink
            sg=-1;Q=lambda x,y:h(sg*x+sw*(max(0,y-.9))*.5*(1+x)+t*-.06,y+sw*sg*x*.18)
            z=s.path([Q(-.22,.95),Q(-.10,1.20),Q(.10,1.48),Q(.42,1.64),Q(.78,1.52),Q(.98,1.20),Q(1.10,.88),Q(1.04,.62),Q(.84,.54),Q(.66,.68),Q(.68,.94),Q(.72,1.18),Q(.56,1.34),Q(.36,1.30),Q(.26,1.12),Q(.26,.94)],1,1.0)
            s.shape(z,'2B1C5A','0C0430',edge=.018,hi=.10,w=1.1,inner=lambda:(s.ln([Q(-.02,1.22),Q(.12,1.44),Q(.36,1.52)],1.8,'B9A4F4',.95),s.ln([Q(.44,1.53),Q(.52,1.52)],1.8,'B9A4F4',.95),s.ln([Q(.80,.90),Q(.80,.78)],2.2,'D8CCFF',.95)))
            s.ln([Q(-.26,.945),Q(0,.985),Q(.30,.935)],1.0)
        if k=='neat':   # side parting, swept across
            x=t*.20;z=s.path([h(-1.02,-.10),h(-1.06,.22),h(-.94,.62),h(-.62,.98),h(-.30,1.14),h(.12,1.24),h(.62,1.12),h(.96,.72),h(1.07,.22),h(1.02,-.10),h(.93,.12),h(.88+x*.3,.50),h(.52+x,.62),h(.10+x,.70),h(-.34+x,.86),h(-.58+x*.8,.74),h(-.84+x*.4,.52),h(-.93,.10)],1,.8)
            def inn():
                [s.ln([h(-.32+x,.90+.03*j),h(-.02+x,.84+.10*j),h(.45+x,.74+.11*j),h(.90,.50+.10*j)],.6,dk) for j in(0,1,2)];s.ln([h(-.34+x,.86),h(-.38+x,1.0),h(-.30,1.12)],.8,dk);s.ln([h(-.10+x,1.02),h(.30+x,.98)],2.4,hl,.9);[s.ln([h(-.98,.10+.12*j),h(-.88,.26+.13*j)],.5,dk) for j in(0,1,2)]
            s.fill(s.path([h(-.90,.44),h(-.58+x*.8,.66),h(-.34+x,.79),h(.10+x,.62),h(.52+x,.54),h(.88,.40),h(.88,.52),h(.52+x,.66),h(-.34+x,.88),h(-.84,.54)],1,.6),SKD,.75);s.shape(z,c,edge=.020,inner=inn,w=1.1)
        if k=='long':
            x=t*.20;z=s.path([h(-1.02,-.55),h(-1.12,-.10),h(-1.06,.42),h(-.76,.90),h(-.28,1.13),h(.28,1.13),h(.76,.90),h(1.06,.42),h(1.12,-.10),h(1.02,-.55),h(.86,-.30),h(.88+x*.3,.22),h(.60+x,.60),h(.06+x,.76),h(-.34+x,.84),h(-.60+x,.62),h(-.88+x*.3,.20),h(-.86,-.30)],1,.85)
            def inn():[s.ln([h(-.30+x,.86+.02*j),h(.10+x,.84+.07*j),h(.56+x,.70+.09*j),h(.94,.30+.12*j)],.6,dk) for j in(0,1,2)];[s.ln([h(q*1.0,.10-.02*j),h(q*(.96+.04*j),-.30)],.6,dk) for q in(-1,1) for j in(0,1)];s.ln([h(.12+x,.98),h(.46+x,.88)],2.4,hl,.9)
            s.shape(z,c,edge=.020,inner=inn,w=1.1);b=s.path([h(-1.06,.44),h(-.76,.92),h(-.28,1.15),h(.28,1.15),h(.76,.92),h(1.06,.44),h(.96,.42),h(.68,.80),h(.25,1.0),h(-.25,1.0),h(-.68,.80),h(-.96,.42)],1,.8);s.shape(b,o.get('band','F2C14E'),edge=.006,w=.9)
        if k=='bun':   # Gran
            z=s.path([h(-.02+.36*math.cos(i*math.pi/6),1.30+.32*math.sin(i*math.pi/6)) for i in range(12)],1,1.);s.shape(z,c,edge=.012,inner=lambda:[s.ln([h(-.22+.05*j,1.18+.12*j),h(.02,1.30+.10*j),h(.22-.05*j,1.16+.12*j)],.6,dk) for j in(0,1)]);x=t*.2
            L=[h(-1.04,-.18),h(-1.10,.18),h(-1.02,.58),h(-.72,.96),h(-.26,1.12),h(.26,1.12),h(.72,.96),h(1.02,.58),h(1.10,.18),h(1.04,-.18),h(.94,.12),h(.86,.34),h(.70+x*.5,.42),h(.62+x*.6,.62),h(.40+x,.58),h(.24+x,.76),h(.02+x,.64),h(-.20+x,.76),h(-.40+x,.58),h(-.62+x*.6,.62),h(-.70+x*.5,.42),h(-.86,.34),h(-.94,.12)];z=s.path(L,1,.9)
            s.shape(z,c,edge=.018,w=1.1,inner=lambda:([s.ln([h(q*.30+x,.74),h(q*.42,.94),h(q*.20,1.08)],.6,dk) for q in(-1,1)],[s.ln([h(q*.78,.50),h(q*.86,.74)],.6,dk) for q in(-1,1)],s.ln([h(-.30,.99),h(.05,1.03)],2.2,'FFFFFF',.9)))
        if k=='afro':   # Auntie Bee
            x=t*.2;n_=26;R0=lambda i:(1.36+.05*(i%2));z=skia.Path();out=[h(R0(i)*math.cos(q)*1.02,.42+R0(i)*math.sin(q)) for i,q in enumerate(np.linspace(-.42,math.pi+.42,n_))];z=s.path(out+[h(-1.0,.06),h(-.86+x*.4,.40),h(-.46+x,.62),h(0+x,.68),h(.46+x,.62),h(.86+x*.4,.40),h(1.0,.06)],1,.9)
            def inn():
                r=np.random.default_rng(3)
                for _ in range(46):
                    q,u=r.uniform(-.3,math.pi+.3),r.uniform(.80,1.28);P_=(u*math.cos(q),.42+u*math.sin(q));s.ln([h(P_[0]-.07,P_[1]),h(P_[0],P_[1]+.07),h(P_[0]+.07,P_[1]+.01)],.7,hl if P_[0]<.1 and P_[1]>.9 else dk,.75)
            s.shape(z,c,edge=.03,w=1.1,inner=inn)
        if k=='messy':   # Nico
            x=t*.2;P_=[(-1.02,-.05),(-1.22,.30),(-1.02,.46),(-1.24,.82),(-.86,.86),(-.86,1.26),(-.46,1.08),(-.28,1.50),(.04,1.14),(.36,1.52),(.52,1.06),(.96,1.20),(.88,.80),(1.22,.70),(1.02,.40),(1.18,.16),(1.0,-.05),(.92,.22),(.76+x*.5,.62),(.50+x,.44),(.36+x,.76),(.08+x,.52),(-.10+x,.80),(-.36+x,.50),(-.52+x,.74),(-.78+x*.5,.46),(-.92,.20)];z=s.path([h(*q) for q in P_],1,.35);s.shape(z,c,edge=.018,w=1.1,inner=lambda:([s.ln([h(a_,b_),h(a_*.86,b_-.28)],.6,dk) for a_,b_ in((-.80,1.10),(-.28,1.34),(.34,1.34),(.86,1.08))],s.ln([h(-.52,.92),h(-.30,1.12)],2.2,hl,.9)))
        if k=='cap':   # Grandad Stan: white hair under a flat cap
            for q in(-1,1):z=s.path([h(q*.90,.44),h(q*1.10,.30),h(q*1.12,-.02),h(q*1.0,-.22),h(q*.90,-.02)],1,.9);s.shape(z,c,edge=.008,w=.9)
            x=t*.2;b_=o.get('hatc','6A8A4A');z=s.path([h(-1.16,.52),h(-1.24,.82),h(-.86,1.22),h(-.20,1.40),h(.52,1.32),h(1.08,1.02),h(1.26,.72),h(1.12,.50),h(.4+x,.62),h(-.4+x,.62)],1,.9);s.shape(z,b_,edge=.024,w=1.1,inner=lambda:([s.ln([h(-1.2+.42*j,.5),h(-1.0+.42*j,1.5)],.35,mix(b_,'FFFFFF',.35),.6) for j in range(6)],s.ln([h(-1.2,.98),h(1.2,1.04)],.35,mix(b_,'FFFFFF',.35),.6),s.ln([h(-.72,1.10),h(-.36,1.22)],2.4,mix(b_,'FFFFFF',.5),.9)))
            z=s.path([h(-.86+x,.60),h(0+x,.74),h(.86+x,.60),h(.92+x,.44),h(.45+x,.36),h(-.45+x,.36),h(-.92+x,.44)],1,.9);s.shape(z,mix(b_,'14066A',.22),edge=.010,w=1.0)
        if k=='bob':   # a straight fringe and a sharp edge
            x=t*.20;z=s.path([h(-1.04,-.62),h(-1.14,-.05),h(-1.06,.50),h(-.74,.95),h(-.26,1.14),h(.26,1.14),h(.74,.95),h(1.06,.50),h(1.14,-.05),h(1.04,-.62),h(.80,-.52),h(.86,.05),h(.82+x*.3,.46),h(.30+x,.50),h(-.30+x,.50),h(-.82+x*.3,.46),h(-.86,.05),h(-.80,-.52)],1,.55)
            s.shape(z,c,edge=.020,w=1.1,inner=lambda:([s.ln([h(q*.26+x,.54),h(q*.30+x*.6,.78)],.6,dk) for q in(-1.6,0,1.6)],s.ln([h(-.50,.90),h(.10,1.00)],2.4,hl,.9)))
        if k=='curls':
            x=t*.2;out=[h(1.20*(1+.075*(i%2))*math.cos(q)*1.0,.16+1.10*(1+.075*(i%2))*math.sin(q)) for i,q in enumerate(np.linspace(-.62,math.pi+.62,25))];z=s.path(out+[h(-.90,-.20),h(-.88,.30),h(-.62+x,.52),h(-.40+x,.40),h(-.16+x,.62),h(.10+x,.46),h(.36+x,.62),h(.62+x,.44),h(.88,.28),h(.90,-.20)],1,1.)
            s.shape(z,c,edge=.022,w=1.1,inner=lambda:[s.ln([h(a-.10,b),h(a,b+.10),h(a+.10,b+.02)],.8,hl if b>.8 and a<.2 else dk,.8) for a,b in((-.8,.55),(-.5,.80),(-.1,.98),(.35,.90),(.72,.66),(-.98,.10),(.98,.10),(.1,.74))])
        if k=='pony':   # scraped back, with one big swish
            x=t*.2;z=s.path([h(.52+sw*.2,.92),h(1.02+sw*.5,1.42),h(1.62+sw,1.16),h(1.72+sw*1.4,.40),h(1.46+sw*1.6,-.20),h(1.34+sw*1.2,.36),h(1.10+sw*.6,.72)],1,.95);s.shape(z,c,edge=.018,w=1.05,inner=lambda:s.ln([h(1.02+sw*.5,1.18),h(1.40+sw,.92),h(1.48+sw*1.3,.36)],1.4,hl,.8));s.shape(s.oval(h(.74,.98),R*.17,R*.13,40),o.get('band','F2C14E'),edge=.005,w=.85)
            z=s.path([h(-1.03,-.10),h(-1.07,.36),h(-.76,.90),h(-.26,1.12),h(.26,1.12),h(.76,.90),h(1.07,.36),h(1.03,-.10),h(.92,.26),h(.60+x,.70),h(.10+x,.62),h(-.30+x,.84),h(-.70+x*.6,.52),h(-.92,.22)],1,.85);s.shape(z,c,edge=.018,w=1.1,inner=lambda:s.ln([h(-.40,.98),h(.06,1.03)],2.4,hl,.9))
        if k=='sides':   # only what is left round the ears
            for q in(-1,1):z=s.path([h(q*.84,.58),h(q*1.08,.62),h(q*1.26,.38),h(q*1.16,.14),h(q*1.28,-.08),h(q*1.06,-.24),h(q*.92,-.06),h(q*.90,.24)],1,.8);s.shape(z,c,edge=.010,w=1.)
            s.dash(h(-.46,.80),h(-.14,.90),.020,al=.9)
        if k=='sunhat':
            x=t*.2;[s.shape(s.path([h(q*.78,.40),h(q*1.16,.30),h(q*1.24,-.20),h(q*1.06,-.52),h(q*.88,-.22),h(q*.90,.10)],1,1.),c,edge=.012,w=1.) for q in(-1,1)];b_=o.get('hatc','F2D28A');z=s.path([h(-.86,.62),h(-.80,1.22),h(-.40,1.52),h(.40,1.52),h(.80,1.22),h(.86,.62)],1,.8);s.shape(z,b_,edge=.022,w=1.1);s.shape(s.path([h(-.88,.62),h(-.86,.86),h(0,.94),h(.86,.86),h(.88,.62),h(0,.70)],1,.7),o.get('band','8A3A9A'),edge=.008,w=.9)
            z=s.path([h(-1.72+x,.52),h(-1.10+x,.80),h(0+x,.70),h(1.10+x,.80),h(1.72+x,.52),h(1.0+x,.42),h(0+x,.40),h(-1.0+x,.42)],1,.95);s.shape(z,b_,edge=.016,w=1.1)
        if k=='peak':   # the post
            for q in(-1,1):z=s.path([h(q*.90,.46),h(q*1.08,.30),h(q*1.06,-.10),h(q*.94,-.14),h(q*.88,.2)],1,.9);s.shape(z,c,edge=.008,w=.9)
            x=t*.2;b_=o.get('hatc','D8323E');z=s.path([h(-1.10,.62),h(-1.30,1.02),h(-.80,1.34),h(0,1.44),h(.80,1.34),h(1.30,1.02),h(1.10,.62)],1,.9);s.shape(z,b_,edge=.022,w=1.1,inner=lambda:s.dash(h(-.70,1.14),h(-.30,1.26),.018,al=.5));z=s.path([h(-1.02,.44),h(-1.06,.72),h(0,.80),h(1.06,.72),h(1.02,.44),h(0,.54)],1,.8);s.shape(z,mix(b_,'14066A',.35),edge=.010,w=1.);z=s.path([h(-.80+x,.50),h(0+x,.60),h(.80+x,.50),h(.86+x,.34),h(0+x,.30),h(-.86+x,.34)],1,.9);s.shape(z,'2A1D55',edge=.008,w=1.);s.fill(s.oval(h(x,.92),s.a['R']*.12,s.a['R']*.13),'F6C445');s.line(s.oval(h(x,.92),s.a['R']*.12,s.a['R']*.13),.8)
        if k=='flick':   # baby Inku: the drop has only just started
            Q=lambda x_,y:h(-x_+sw*(max(0,y-.9))*.5,y);z=s.path([Q(-.16,.96),Q(-.06,1.14),Q(.14,1.28),Q(.40,1.24),Q(.48,1.04),Q(.36,.92),Q(.26,1.02),Q(.20,1.06),Q(.16,.96)],1,1.);s.shape(z,'2B1C5A','0C0430',edge=.012,hi=.1,w=1.05,inner=lambda:s.ln([Q(.04,1.14),Q(.18,1.20)],1.8,'B9A4F4',.95));s.ln([Q(-.20,.955),Q(0,.985),Q(.20,.95)],1.0)
        if k=='mask':   # Dad at work
            z=s.path([h(-1.06,.20),h(-1.05,.62),h(-.74,1.02),h(-.26,1.14),h(.26,1.14),h(.74,1.02),h(1.05,.62),h(1.06,.20),h(1.02,-.52),h(.66,-1.0),h(0,-1.12),h(-.66,-1.0),h(-1.02,-.52)],1,.9);hole=s.path([h(-.86+t*.2,.10),h(-.72+t*.2,.36),h(0+t*.2,.40),h(.72+t*.2,.36),h(.86+t*.2,.10),h(.70+t*.2,-.22),h(0+t*.2,-.28),h(-.70+t*.2,-.22)],1,.9);q=skia.Op(z,hole,skia.kDifference_PathOp);s.shape(q,c,edge=.022,w=1.1,inner=lambda:([s.ln([h(-.8+.1*j,.62+.12*j),h(0,.50+.17*j),h(.8-.1*j,.62+.12*j)],.6,dk) for j in(1,2)],s.ln([h(-.62,.86),h(-.34,.98)],2.4,mix(c,'FFFFFF',.4),.9)));s.line(hole,1.0)
            for j in(0,1):z=s.path([h(.98,.34-.1*j),h(1.36+sw,.42-.30*j),h(1.62+sw*1.6,.20-.46*j),h(1.40+sw,.18-.34*j)],1,.8);s.shape(z,'E2263C',edge=.008,w=.9)
            z=s.path([h(-1.08,.42),h(-.4+t*.2,.56),h(.4+t*.2,.56),h(1.08,.42),h(1.06,.24),h(.4+t*.2,.38),h(-.4+t*.2,.38),h(-1.06,.24)],1,.8);s.shape(z,'E2263C',edge=.008,w=.95)
        if o.get('beard'):
            bc_=o['beard'];ox=t*.3;z=s.path([h(-1.02,.06),h(-1.08,-.42),h(-.84,-.90),h(-.42,-1.22),h(0,-1.30),h(.42,-1.22),h(.84,-.90),h(1.08,-.42),h(1.02,.06),h(.84,-.16),h(.62+ox*.6,-.30),h(.30+ox,-.26),h(0+ox,-.20),h(-.30+ox,-.26),h(-.62+ox*.6,-.30),h(-.84,-.16)],1,.8);mo=s.oval(h(ox*1.3,-.48),s.a['R']*.24,s.a['R']*.11);q=skia.Op(z,mo,skia.kDifference_PathOp);s.shape(q,bc_,edge=.016,w=1.0,inner=lambda:[s.ln([h(-.6+.24*j,-.72-.12*(j%2)),h(-.56+.22*j,-.98)],.6,mix(bc_,'14062A',.4)) for j in range(6)]);s.line(mo,.8)
        if k=='puffs':
            for q in(-1,1):
                z=s.path([h(q*.82+.36*(1+.07*(i%2))*math.cos(i*math.pi/9)+sw*.2,.92+.36*(1+.07*(i%2))*math.sin(i*math.pi/9)) for i in range(18)],1,1.);s.shape(z,c,edge=.016,inner=lambda:[s.ln([h(q*.82-.12+.14*j,1.08-.05*j),h(q*.82+.02+.12*j,.98-.06*j)],.6,hl,.6) for j in(0,1)])
                s.shape(s.oval(h(q*.66,.76),R*.15,R*.09,-q*45),o.get('band','F2C14E'),edge=.005,w=.85)
            x=t*.2;z=s.path([h(-1.0,.0),h(-1.05,.42),h(-.72,.92),h(-.25,1.09),h(.25,1.09),h(.72,.92),h(1.05,.42),h(1.0,.0),h(.88,.30),h(.52+x,.62),h(.03+x,.80),h(-.46+x,.62),h(-.88,.30)],1,.8);s.shape(z,c,edge=.016,inner=lambda:(s.ln([h(.03+x,.80),h(.0,1.1)],1.1,SK),[s.ln([h(q*.24+x,.80),h(q*.50,.98)],.6,dk) for q in(-1,1)]),w=1.1)
        if k=='flat':
            x=t*.2;z=s.path([h(-1.0,-.12),h(-1.04,.30),h(-1.0,.70),h(-1.02,1.20),h(-.88,1.36),h(0,1.40),h(.90,1.36),h(1.04,1.20),h(1.0,.70),h(1.04,.30),h(1.0,-.12),h(.92,.14),h(.84,.58),h(.45+x,.66),h(-.45+x,.66),h(-.84,.58),h(-.92,.14)],1,.55);s.shape(z,c,edge=.020,inner=lambda:(s.ln([h(-.72,1.16),h(-.30,1.22)],2.4,hl,.8),[s.ln([h(q*.96,.36-.1*j),h(q*.90,.30-.1*j)],.5,hl,.5) for q in(-1,1) for j in(0,1,2)]),w=1.1)
INKU=dict(hair='drop',eye='8A4FF0',top='tee',topc='30265E',short=1,legc='2F62B8',shoe=('E2263C','F6F3FA'),logo='FF3B4E',scar=1,nick=1)
INKH=dict(INKU,top='hoodie',topc='D6243C',short=0,cord='FFFFFF',legc='2A2A5E')
DAD=dict(age='man',hair='neat',hairc='7A4A32',eye='2FA25A',top='blazer',topc='B98444',legc='4A4470',shoe=('7A4A32','7A4A32'),ears=1,glasses=1,tache='7A4A32')
MUM=dict(age='woman',hair='long',hairc='6A3260',eye='14A8A2',band='F6C445',top='cardi',topc='F0668E',legc='2E4C96',shoe=('F6C445','F6C445'),lash=1)
PIP=dict(age='small',hair='puffs',hairc='6A3C2A',eye='E09A1E',top='tee',topc='F6C445',legc='2FA070',shoe=('E2263C','E2263C'),band='E2263C')
OMARI=dict(age='kid',hair='flat',hairc='2E2442',eye='D0801E',top='hoodie',topc='2F86E0',cord='FFFFFF',legc='7A5238',shoe=('E2263C','E2263C'),ears=1)
PIP=dict(age='small',hair='puffs',hairc='6A3C2A',eye='E09A1E',top='tee',topc='F6C445',dung=1,legc='2FA070',shoe=('E2263C','E2263C'),band='E2263C')
BABY=dict(age='baby',hair='flick',eye='8A4FF0',top='tee',topc='FF4A5C',logo='FFFFFF',legc='FF4A5C',shoe=('F6F3FA','F6F3FA'))
GRAN=dict(age='woman',hair='bun',hairc='E4DEF0',eye='2E8FE0',top='cardi',topc='9A66CC',legc='5A5480',shoe=('4AB0C0','4AB0C0'),glasses=1,gc='D9962A',lash=1,bc='8E84A8')
LEN=dict(age='man',hair=None,eye='D2541E',top='tee',topc='E2463E',stripe='F6EAD2',legc='3E3A60',shoe=('F6F3FA','F6F3FA'),ears=1,tache='B9B0CC',bc='8E84A8')
BEE=dict(age='woman',hair='afro',hairc='4A2C40',eye='F09A1E',top='blazer',topc='1FA89E',under='F6C445',tie='F6C445',legc='F2953A',shoe=('E2263C','E2263C'),lash=1)
NICO=dict(age='small',hair='messy',hairc='F28A34',eye='2FB04E',top='tee',topc='46B060',stripe='F6F1E0',legc='3E62B8',shoe=('3E86D8','3E86D8'),bc='B0481E')
STAN=dict(age='man',hair='cap',hairc='D6CFE2',eye='5C7C98',beard='D6CFE2',top='cardi',topc='7E9450',legc='6E4E38',shoe=('5A3E30','5A3E30'),bc='A69CBC')
NINJA=dict(DAD,hair='mask',hairc='2E2A5C',top='tee',topc='2E2A5C',legc='2E2A5C',shoe=('2E2A5C','2E2A5C'),tache=None,ears=0)

FOX=dict(age='woman',hair='bun',hairc='C8562E',eye='4A8A4E',glasses=1,top='cardi',topc='4E9E8E',legc='5A3A6A',shoe=('E2B23A','E2B23A'),ears=1)
HOLT=dict(age='man',hair='sides',hairc='D8D2E0',eye='6A7A9A',tache='D8D2E0',top='blazer',topc='2F3E78',tie='F2B632',legc='2F3560',shoe=('2A1D55','2A1D55'),ears=1)
LADY=dict(age='woman',hair='sunhat',hairc='E8DCEC',hatc='F2D28A',eye='C05A8A',glasses=1,top='cardi',topc='9A5AC0',legc='5A3A7A',shoe=('E2263C','E2263C'))
_k=lambda **k:dict(dict(age='kid',legc='3E4A7A',shoe=('5A3E30','5A3E30'),ears=1),**k)
WREN=_k(hair='bob',hairc='2F6FC0',eye='E0447A',top='cardi',topc='F2BE3C',ears=0);TESS=_k(hair='pony',hairc='E8702E',eye='3FA25A',top='tee',topc='F08AA8',short=1,logo='FFFFFF');AYA=_k(hair='bob',hairc='2A2238',eye='B8862E',top='hoodie',topc='6AC0A8',cord='FFFFFF',ears=0)
FINN=_k(hair='messy',hairc='F2C850',eye='3E86D8',top='tee',topc='3FA06A',short=1,logo='F6E84A',stripe=0);JUN=_k(hair='neat',hairc='241C34',eye='8A5A2E',top='blazer',topc='C84A3E',tie='2A1D55');ROSA=_k(hair='curls',hairc='7A3A2A',eye='2F9A98',top='tee',topc='F2A02E',short=1,logo='E2263C')
ZED=_k(hair='messy',hairc='3FAE6A',eye='E2A02E',top='hoodie',topc='2E2844',cord='B8F04A');KIT=_k(hair='cap',hairc='C8703A',hatc='E2463E',eye='5A9AE0',top='tee',topc='F4F1EA',short=1,logo='3E86D8');LULU=_k(hair='puffs',hairc='3A2438',eye='C04A9A',band='F0508A',top='cardi',topc='8A6AE0');SUKI=_k(hair='curls',hairc='F2A8C0',eye='4A6AD0',top='hoodie',topc='F6D04A',cord='FFFFFF')
