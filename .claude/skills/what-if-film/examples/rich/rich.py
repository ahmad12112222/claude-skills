"""THE RICH LOOK.  Flat people who stand in real light: gold edge on the sunny side, lilac shade on the other, creases in skin and cloth, real things with an ink line round them, and bodies that move in one long arc."""
import skia,math,numpy as np,cv2
from puppet import *
from puppet import C,mix,V,rot,LN,SK,SKD
W,H=1920,1080;CR='8A6AA8'
def ez(u):u=min(1,max(0,u));return u*u*u*(u*(6*u-15)+10)
def over(u,k=1.35):   # arrives, goes a little past, settles
    u=min(1,max(0,u));return 1+(k+1)*(u-1)**3+k*(u-1)**2
def kf(t,L,e=ez):   # numbers through time: (when it starts to move, how long it takes, where to)
    v=np.array(L[0][2],float);
    for a,d,q in L[1:]:
        if t>a:v=v+(np.array(q,float)-v)*(e((t-a)/d) if d else 1)
    return float(v) if v.ndim==0 else tuple(v)
LAG=dict(lh=0,rh=0,look=-.05,lean=.05,hx=.05,bob=.05,hd=.08,tilt=.10,turn=.03,brow=-.03,lid=-.02,ang=-.03)
def act(t,L):   # a body through a list of (start, length, pose).  the eyes go first, then the hand in an arc, then the back, then the head
    P=dict(L[0][2]);p0=L[0][2];vel=0.
    for a,d,q in L[1:]:
        for k,v in q.items():
            lg=LAG.get(k,0);u=(t-a-lg)/d
            if u<=0:continue
            b=P.get(k,p0.get(k,v))
            if isinstance(v,(int,float)) and isinstance(b,(int,float)) and not isinstance(v,bool):e=over(u,1.1) if k in('lean','tilt','bob') else ez(u);P[k]=b+(v-b)*e
            elif k in('lh','rh') and b is not None:
                e=over(u,.8);b_,v_=V(*b),V(*v);x=b_+(v_-b_)*e;n=v_-b_;s_=q.get('arc',.16)*math.sin(math.pi*min(1,u))*(1-.3*u);P[k]=tuple(x+V(-n[1],n[0])*s_*(1 if n[0]<0 else -1))
            elif k in('look','hd'):P[k]=tuple(b_+(v_-b_)*ez(u) for b_,v_ in zip(b,v))
            elif k!='arc':P[k]=v
    P.pop('arc',None);return P
class Rich(Pup):
    @property
    def lw(s):return s._lw
    @lw.setter
    def lw(s,v):s._lw=v*.70
    def shape(s,p,col,sh=None,edge=.020,inner=None,w=1.,hi=.10):
        def inn():
            b=p.getBounds();d=edge*s.k
            if b.width()*b.height()>(.05*s.k)**2:   # light falls down the near side and dies away towards the far one
                s.c.drawPath(p,skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(b.left(),b.top()),skia.Point(b.right()+b.width()*.1,b.bottom()+b.height()*.2)],[C(mix(col,'FFF2D0',.5),.30),C(col,0),C(mix(col,'2A0E7A',.55),.34)],[0,.42,1.])))
            if inner:inner()
        super().shape(p,col,sh,edge*1.15,inn,w,hi)
    def hand(s,h,d,kind,flip=1,z=1.):
        super().hand(h,d,kind,flip,z*1.16);k=s.a['hand']*z*1.07;d=V(*d)/(np.linalg.norm(d)+1e-9);n=V(-d[1],d[0])*flip;Q=lambda x,y:V(*h)+(n*x+d*y)*k
        if s.k>520:
            for x in(-.50,-.12,.26):s.ln([Q(x-.09,.74),Q(x,.80),Q(x+.09,.74)],.42,CR,.8)
            s.ln([Q(-.55,-.42),Q(0,-.34),Q(.5,-.44)],.45,CR,.7)
    def torso(s,p):
        super().torso(p);a=s.a;tr=s.tr;sw,tw,sh,tb=a['sw'],a['tw'],a['sh'],a['tb'];dk=mix(s.o['topc'],'14066A',.60);zz=lambda q:tb+(sh-tb)*q;ln_=p.get('lean',0)
        if p.get('back') or s.sd:return
        for q in(-1,1):   # cloth pulls from the armpit and bunches at the waist
            s.ln([tr((q*sw*.86,zz(.80))),tr((q*sw*.66,zz(.70))),tr((q*sw*.58,zz(.58)))],.50,dk,.85);s.ln([tr((q*sw*.90,zz(.70))),tr((q*sw*.74,zz(.62)))],.42,dk,.8)
        g=1 if ln_>=0 else -1;[s.ln([tr((g*tw*1.0,zz(.20+.11*j))),tr((g*tw*.66,zz(.15+.10*j))),tr((g*tw*.40,zz(.17+.09*j)))],.45,dk,.8) for j in(0,1,2)]
        s.dash(tr((-sw*.70,zz(.60))),tr((-tw*.82,zz(.34))),.0075,mix(s.o['topc'],'FFFFFF',.60),.85)
    def sleeve(s,q,S,e,h,kind,flip,ang):
        super().sleeve(q,S,e,h,kind,flip,ang);o,a=s.o,s.a;w=a['arm'];dk=mix(o['topc'],'14066A',.60)
        if o.get('short'):return
        u=(e-S)/(np.linalg.norm(e-S)+1e-9);m=V(-u[1],u[0]);d=(h-e)/(np.linalg.norm(h-e)+1e-9);n=V(-d[1],d[0]);s.ln([S+u*a['u']*.30-m*w*.44,S+u*a['u']*.42-m*w*.10],.42,dk,.8);s.ln([S+u*a['u']*.48+m*w*.44,S+u*a['u']*.60+m*w*.12],.42,dk,.8);[s.ln([h-d*(.044+.014*j)+n*w*.44,h-d*(.040+.014*j),h-d*(.050+.014*j)-n*w*.40],.40,dk,.8) for j in(0,1)]
    def face(s,p):
        o,h=s.o,s.h;t=s.t;R=s.a['R'];lk=p.get('look',(0,0));ox=t*.42;ep=.375*(1-.16*abs(t));ey=.02+p.get('pitch',0.);lid=p.get('lid',1.);br=p.get('brow',0.);an=p.get('ang',0.);al=p.get('angl',an);ar=p.get('angr',an);bl=p.get('browl',br);brr=p.get('browr',br);bc=o.get('bc',LN);k=p.get('eye',1.);pu=p.get('pupil',1.);ec=o.get('eye','7A4FE0');c=s.c;K_=R*s.k
        for q in(-1,1):s.fill(s.oval(h(ox+q*ep*1.30,ey-.36),R*.19,R*.115),'F07A96',.34,R*.085)   # a little blood in the cheeks
        for q in(-1,1):
            cx=ox+q*ep+lk[0]*.09;cy=ey+lk[1]*.07;sx=1-.34*max(0,q*t);w,hh=.172*sx*k,.300*k;ag,bo=(al,bl) if q<0 else (ar,brr)
            s.fill(s.oval(h(cx,cy-.02),R*w*1.35,R*hh*1.18),'B9A0D6',.30,R*.05)
            if lid=='happy' or (not isinstance(lid,str) and lid<.08):
                u=.12 if lid=='happy' else -.07;s.ln([h(cx-w*1.15,cy-.03),h(cx-w*.5,cy+u*.75),h(cx,cy+u),h(cx+w*.5,cy+u*.75),h(cx+w*1.15,cy-.03)],2.0);s.ln([h(cx+q*w*1.0,cy+.00),h(cx+q*w*1.42,cy+.06)],1.1)
                if lid=='happy':s.ln([h(cx-w*.7,cy-.16),h(cx,cy-.12),h(cx+w*.7,cy-.16)],.55,CR,.8)
            else:
                e=s.oval(h(cx,cy),R*w,R*hh,-s.tilt);c.save();top=cy+hh*(2*min(1,lid)-1);sl=-q*ag*.0048*(1 if lid<1 else 0)
                if lid<1:c.clipPath(s.path([h(cx-.5,top+q*sl*-.5),h(cx+.5,top+q*sl*.5),h(cx+.5,cy-.6),h(cx-.5,cy-.6)],1,0),doAntiAlias=True)
                s.fill(e,LN);c.save();c.clipPath(e,doAntiAlias=True)   # a deep eye: colour lives in a ring, strokes run in towards the dark
                s.fill(s.oval(h(cx,cy),R*w*.97,R*hh*.97),mix(ec,'0E0440',.42));s.fill(s.oval(h(cx,cy-hh*.60),R*w*1.05,R*hh*.62),ec,.95,R*.05);s.fill(s.oval(h(cx,cy-hh*.95),R*w*.8,R*hh*.34),mix(ec,'FFFFFF',.55),.85,R*.03)
                n=34 if s.k>700 else 16
                for i in range(n):
                    a_=2*math.pi*i/n+.07*math.sin(i*5);r0=.97;r1=.62+.10*math.sin(i*2.7);co=mix(ec,'FFFFFF',.50) if math.sin(a_)<-.1 and i%2 else mix(LN,ec,.25);s.ln([h(cx+w*r0*math.cos(a_),cy+hh*r0*math.sin(a_)),h(cx+w*r1*math.cos(a_),cy+hh*r1*math.sin(a_))],.42 if s.k>700 else .5,co,.75)
                s.fill(s.oval(h(cx,cy+hh*.05),R*w*.60*pu,R*hh*.62*pu),LN,1.,R*.012);s.fill(s.oval(h(cx,cy+hh*.95),R*w*1.1,R*hh*.42),LN,.50,R*.05)   # the lid's own shadow
                gy=min(cy+hh*.42,top-.09);s.fill(s.oval(h(cx-w*.30,gy),R*.062*k,R*.072*k,20),'FFFFFF');s.fill(s.oval(h(cx+w*.36,cy-hh*.40),R*.030*k,R*.036*k),'FFFFFF',.95);s.fill(s.oval(h(cx-w*.02,gy-hh*.34),R*.014*k,R*.016*k),'FFFFFF',.8);c.restore();s.line(e,.9);c.restore()
                tp=min(top,cy+hh*1.0)
                if lid<1:s.ln([h(cx-w*1.15,top+q*sl*-.3*w*2-.012),h(cx,top+.018),h(cx+w*1.15,top+q*sl*.3*w*2-.012)],1.5);s.ln([h(cx-w*.95,top+.075),h(cx,top+.105),h(cx+w*.95,top+.075)],.55,CR,.9)
                else:s.ln([h(cx-w*.80,cy+hh*.74),h(cx-w*.35,cy+hh*1.0),h(cx+w*.35,cy+hh*1.0),h(cx+w*.80,cy+hh*.74)],1.15);s.ln([h(cx-w*.62,cy+hh*1.20),h(cx,cy+hh*1.30),h(cx+w*.62,cy+hh*1.20)],.5,CR,.8)
                s.ln([h(cx-w*.62,cy-hh*1.14),h(cx+.0,cy-hh*1.22),h(cx+w*.66,cy-hh*1.12)],.5,CR,.85)
                if p.get('tired',0) or o.get('bags'):s.ln([h(cx-w*.75,cy-hh*1.30),h(cx,cy-hh*1.42),h(cx+w*.75,cy-hh*1.28)],.5,CR,.75)
                if o.get('lash'):[s.ln([h(cx+q*w*.84,cy+hh*(.56-.26*j)),h(cx+q*w*1.20,cy+hh*(.74-.28*j)),h(cx+q*w*1.50,cy+hh*(.92-.28*j))],1.1) for j in(0,1) if cy+hh*(.56-.26*j)<tp+.03]
                else:s.ln([h(cx+q*w*.80,min(top,cy+hh*.62)-.01),h(cx+q*w*1.16,min(top,cy+hh*.62)+.045)],.9)
            by=cy+.425+.10*bo;d=ag*.0058   # brows: thick where they meet, thin at the end, a few hairs
            z=s.path([h(cx-q*.205,by-d-.045),h(cx-q*.20,by-d+.045),h(cx+q*.02,by+.100),h(cx+q*.25,by+d+.010),h(cx+q*.02,by+.018)],1,.9);s.fill(z,bc);s.line(z,.35,bc);[s.ln([h(cx-q*(.15-.10*j),by-d*(.7-.4*j)+.0),h(cx-q*(.11-.10*j),by-d*(.5-.4*j)+.055)],.35,mix(bc,'FFFFFF',.32),.9) for j in(0,1,2)]
            if o.get('nick') and q>0:s.ln([h(cx+.085,by-.03),h(cx+.125,by+.12)],1.5,SK)
        if ag<-3 or an<-3:[s.ln([h(ox+q*.055,ey+.36),h(ox+q*.040,ey+.25)],.65,CR,.95) for q in(-1,1)]
        if br>.5:[s.ln([h(ox-.26+.04*j,ey+.70+.085*j),h(ox,ey+.735+.085*j),h(ox+.26-.04*j,ey+.70+.085*j)],.5,CR,.75) for j in(0,1)]
        s.ln([h(ox*1.1-.018,-.20+ey*.6),h(ox*1.1+.030,-.215+ey*.6)],.6,CR,.9)   # barely a nose
        m=p.get('mouth','smile');mx=ox*1.12;my=-.50+p.get('pitch',0.)*.6
        if m in('smile','smirk') or isinstance(m,tuple) and m[2]>.2:[s.ln([h(mx+q*.215,my+.10),h(mx+q*.245,my+.045),h(mx+q*.235,my-.005)],.55,CR,.85) for q in((-1,1) if m!='smirk' else (1,))]
        if m=='smile':s.ln([h(mx-.18,my+.060),h(mx-.07,my-.025),h(mx+.07,my-.025),h(mx+.18,my+.060)],2.0)
        if m=='grin':z=s.path([h(mx-.25,my+.10),h(mx,my+.045),h(mx+.25,my+.10),h(mx+.15,my-.085),h(mx,my-.125),h(mx-.15,my-.085)],1,.75);s.fill(z,'FFFFFF');s.ln([h(mx-.21,my+.015),h(mx,my-.025),h(mx+.21,my+.015)],.55);[s.ln([h(mx+x,my+.06),h(mx+x*.9,my-.10)],.4,CR) for x in(-.13,-.045,.045,.13)];s.line(z,1.3)
        if m=='teeth':z=s.path([h(mx-.25,my+.050),h(mx-.08,my+.075),h(mx+.08,my+.055),h(mx+.25,my+.075),h(mx+.24,my-.085),h(mx+.07,my-.065),h(mx-.08,my-.090),h(mx-.24,my-.065)],1,.5);s.fill(z,'FFFFFF');s.ln([h(mx-.24,my-.01),h(mx,my-.005),h(mx+.24,my-.005)],.7);[s.ln([h(mx+x,my+.06),h(mx+x,my-.075)],.5) for x in(-.15,-.05,.05,.15)];s.line(z,1.2)
        if m=='smirk':s.ln([h(mx-.11,my-.01),h(mx+.02,my-.035),h(mx+.18,my+.065)],2.0)
        if m=='flat':s.ln([h(mx-.10,my),h(mx+.10,my)],1.9)
        if m=='sad':s.ln([h(mx-.13,my-.05),h(mx,my+.03),h(mx+.13,my-.05)],1.9)
        if m=='wob':s.ln([h(mx-.18,my-.015),h(mx-.10,my+.035),h(mx-.02,my-.020),h(mx+.06,my+.035),h(mx+.13,my-.015),h(mx+.18,my+.02)],1.8)
        if m in('wob','sad','flat'):s.ln([h(mx-.07,my-.13),h(mx+.07,my-.13)],.5,CR,.8)
        if m=='dot':s.fill(s.oval(h(mx,my),R*.065,R*.045),LN)
        if isinstance(m,tuple):
            op,mw,sm=m;W_=.235*mw;y0=my+.05
            if op<.12:s.ln([h(mx-W_*.7,my+.03*sm),h(mx,my-.02*sm),h(mx+W_*.7,my+.03*sm)],1.9)
            else:
                z=s.path([h(mx-W_,y0+.05*sm),h(mx-W_*.4,y0+.012*sm),h(mx+W_*.4,y0+.012*sm),h(mx+W_,y0+.05*sm),h(mx+W_*.72,y0-.24*op),h(mx,y0-.36*op),h(mx-W_*.72,y0-.24*op)],1,.8);c.save();c.clipPath(z,doAntiAlias=True);s.fill(z,'3A0838');s.fill(s.oval(h(mx+.02,y0-.36*op),R*W_*.74,R*.18*op),'F0668A');s.fill(s.oval(h(mx-.03,y0-.30*op),R*W_*.30,R*.04*op),'FFC0D0',.8,R*.012)
                if op>.3:s.fill(s.path([h(mx-W_,y0+.10),h(mx+W_,y0+.10),h(mx+W_*.9,y0-.055*op),h(mx-W_*.9,y0-.055*op)],1,.2),'FFFFFF')
                c.restore();s.line(z,1.2);s.ln([h(mx-.06,y0-.36*op-.07),h(mx+.06,y0-.36*op-.07)],.5,CR,.8)
        if o.get('scar'):[s.ln([h(ox+.70-.045,-.17+j*.05),h(ox+.70+.045,-.17-j*.05)],.9) for j in(-1,1)]
        for x,y in p.get('sweat',()):z=s.path([h(x,y+.15),h(x+.050,y+.02),h(x+.045,y-.04),h(x,y-.065),h(x-.045,y-.04),h(x-.050,y+.02)],1,.8);s.fill(z,'A6E2F6');s.fill(s.oval(h(x+.015,y-.02),R*.030,R*.035),'5CB8E0',.6,R*.01);s.line(z,.7,'1F5C96');s.fill(s.oval(h(x-.014,y+.01),R*.011,R*.022),'FFFFFF')
# ------------------------------------------------------------------ a hand that fills the screen.  points along +x; 1 = the width of the palm
def _cap(P,w0,w1,n=10):   # a finger: a soft line with thickness that changes
    z=skia.Path();pts=[];L=np.array(P,float);q=np.linspace(0,len(L)-1,n*(len(L)-1)+1);X=np.stack([np.interp(q,range(len(L)),L[:,i]) for i in(0,1)],1)
    for _ in range(5):X[1:-1]=(X[:-2]+X[1:-1]*2+X[2:])/4
    T=np.gradient(X,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;N=np.stack([-T[:,1],T[:,0]],1);u=np.linspace(0,1,len(X));w=(w0+(w1-w0)*u)*(1+.045*np.cos(u*math.pi*4))/2;a=X+N*w[:,None];b=X-N*w[:,None];th=math.atan2(T[-1][1],T[-1][0]);tip=[X[-1]+w[-1]*np.array([math.cos(th+math.pi/2-math.pi*i/10),math.sin(th+math.pi/2-math.pi*i/10)]) for i in range(1,10)]
    z.addPoly([skia.Point(*q) for q in[*a,*tip,*b[::-1]]],True);return z,X,T,N,w
def smooth(z,r):q=skia.Path();skia.Paint(PathEffect=skia.CornerPathEffect.Make(r)).getFillPath(z,q);return q
class Big:
    def __init__(s,c,x,y,k,ang,flip=1,lw=5.2,sk=SK):s.c=c;s.k=k;s.lw=lw/k;s.sk=sk;c.save();c.translate(x,y);c.rotate(ang);c.scale(k,k*flip)
    def done(s):s.c.restore()
    def skin(s,z,sh=.26,w=1.,col=None,line=1):
        c=s.c;col=col or s.sk;c.save();c.clipPath(z,doAntiAlias=True);c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(col)));b=z.getBounds()
        c.save();c.translate(.02,-.075);c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.20,Color=C(mix(col,'5A2A9A',.50),sh*2.3),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,.055)));c.restore();c.save();c.translate(0,.05);c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=.07,Color=C('FFF6E0',.85),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,.022)));c.restore();c.restore()
        if line:c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=s.lw*w,Color=C(LN),StrokeJoin=skia.Paint.kRound_Join))
    def ln(s,P,w=.5,col=LN,a=1.):
        z=skia.Path();z.moveTo(*P[0])
        if len(P)==3:z.quadTo(*P[1],*P[2])
        else:[z.lineTo(*q) for q in P[1:]]
        s.c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=s.lw*w,Color=C(col,a),StrokeCap=skia.Paint.kRound_Cap))
    def finger(s,P,w0=.27,w1=.20,nail=1):
        z,X,T,N,w=_cap(P,w0,w1);s.skin(z,.22);n=len(X)
        for f in(.34,.68):
            i=int(f*(n-1));a=X[i];[s.ln([a-N[i]*w[i]*.55+T[i]*.03*j,a+T[i]*(.03*j+.022),a+N[i]*w[i]*.55+T[i]*.03*j],.42,CR,.95) for j in(-.6,.6)]
        if nail:
            a=X[-1]+T[-1]*w[-1]*.10;t,m=T[-1],N[-1];q=w[-1];z=skia.Path();z.moveTo(*(a-t*q*.55-m*q*.50));z.quadTo(*(a-t*q*.95),*(a-t*q*.55+m*q*.50));z.lineTo(*(a+t*q*.42+m*q*.46));z.quadTo(*(a+t*q*1.0),*(a+t*q*.42-m*q*.46));z.close();z=smooth(z,.03);s.c.drawPath(z,skia.Paint(AntiAlias=True,Color=C('FFE4E8')));s.c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=s.lw*.45,Color=C(CR)));s.ln([a-t*q*.2-m*q*.2,a+t*q*.25-m*q*.2],.6,'FFFFFF')
        return z
    def arm(s,x0,x1,w,col=None,cuff=None,cw=.0):   # forearm running back along -x, in skin or in cloth
        z=skia.Path();z.moveTo(x1,-w*.40);z.cubicTo(x1-.5,-w*.44,x0+.6,-w*.56,x0,-w*.60);z.lineTo(x0,w*.60);z.cubicTo(x0+.6,w*.56,x1-.5,w*.44,x1,w*.40);z.close();s.skin(z,.30,1.,col)
def reach(c,x,y,k,ang,flip,t,curl=0.,spread=1.,sleeve='2A2444',bend=None,lw=5.2):   # the back of a hand, going for something
    B=Big(c,x,y,k,ang,flip,lw);B.arm(-4.2,.10,.74)
    if sleeve:
        z=skia.Path();z.moveTo(-1.55,-.60);z.cubicTo(-2.4,-.72,-3.4,-.84,-4.6,-.90);z.lineTo(-4.6,.90);z.cubicTo(-3.4,.84,-2.4,.72,-1.55,.60);z.quadTo(-1.42,0,-1.55,-.60);z.close();B.skin(z,.34,1.,sleeve);[B.ln([(-1.9-.35*i,-.66-.04*i),(-2.05-.35*i,-.30),(-1.86-.35*i,-.05)],.55,mix(sleeve,'0A0230',.6)) for i in range(4)];z=skia.Path();z.moveTo(-1.46,-.64);z.quadTo(-1.30,0,-1.46,.64);z.lineTo(-1.74,.68);z.quadTo(-1.58,0,-1.74,-.68);z.close();B.skin(smooth(z,.06),.30,1.,sleeve);[B.ln([(-1.66+.02*abs(y_),y_),(-1.50+.02*abs(y_),y_)],.35,mix(sleeve,'FFFFFF',.4),.8) for y_ in np.linspace(-.5,.5,9)]
    b=bend or [0]*5;wr=.05*math.sin(t*7)
    B.finger([(.28,.40),(.62,.66+.03*b[4]),(1.02,.74+.06*b[4]-.10*curl)],.30,.23)   # thumb behind
    F=[];K=((.90,-.345,.78,-13),(.99,-.115,.96,-4),(.98,.120,.93,4),(.88,.345,.74,12))
    for i,(x0,y0,L,a0) in enumerate(K):
        a0=a0*spread;q=[np.array([x0-.25,y0*.9])];a_=math.radians(a0);p=np.array([x0,y0]);q.append(p)
        for j in range(2):a_=math.radians(a0);sh=math.cos(math.radians(min(85,(curl*(38+22*j)+b[i]*(20+14*j)))));p=p+np.array([math.cos(a_),math.sin(a_)])*L*.5*sh+np.array([0,.035*b[i]]);q.append(p)
        F.append(q)
    for i in(3,0,2,1):B.finger(F[i])
    z=skia.Path();z.moveTo(-.14,-.30);z.cubicTo(.25,-.44,.62,-.52,.94,-.47);z.cubicTo(1.10,-.30,1.16,-.05,1.12,.12);z.cubicTo(1.08,.34,1.0,.48,.90,.49);z.cubicTo(.60,.52,.25,.44,-.14,.30);z.close()
    c.save();c.clipRect(skia.Rect(-1,-1,1.02,1));B.skin(z,.20,1.,None,0);c.restore()
    for g in(-1,1):B.ln([(-.20,g*.298),(.35,g*.50),(.92,g*.475)],1.)
    for i,(x0,y0,L,a0) in enumerate(K):B.ln([(x0-.03,y0-.085),(x0+.055,y0),(x0-.03,y0+.085)],.5,CR,.95);B.ln([(x0-.18,y0*.94),(x0-.45,y0*.72)],.35,CR,.45)
    for y_ in(-.23,0.,.23):B.ln([(1.06,y_),(.98,y_*.97),(.90,y_*.95)],.75)
    B.ln([(-.16,-.22),(-.08,0),(-.16,.22)],.5,CR,.9);B.ln([(-.26,-.20),(-.20,0),(-.27,.18)],.4,CR,.7);B.done()
def grab(c,x,y,k,ang,flip,col,sq=0.,lw=5.2,part='all'):   # somebody else's hand closing round a wrist.  comes down along +x, fingers fold over what it holds
    B=Big(c,x,y,k,ang,flip,lw);w=.80
    z=skia.Path();z.moveTo(-.95,-.58);z.cubicTo(-2.2,-.70,-3.4,-.86,-5.5,-.95);z.lineTo(-5.5,.95);z.cubicTo(-3.4,.86,-2.2,.70,-.95,.58);z.close();B.arm(-1.6,.08,.78);B.skin(z,.34,1.,col);[B.ln([(-1.5-.55*i,-.62-.03*i),(-1.70-.55*i,-.25),(-1.45-.55*i,.05)],.55,mix(col,'3A0A5A',.55)) for i in range(5)];z=skia.Path();z.moveTo(-.84,-.64);z.quadTo(-.70,0,-.84,.64);z.lineTo(-1.14,.66);z.quadTo(-1.0,0,-1.14,-.66);z.close();B.skin(smooth(z,.07),.30,1.,col);[B.ln([(-1.06+.02*abs(y_),y_),(-.88+.02*abs(y_),y_)],.35,mix(col,'3A0A5A',.5),.8) for y_ in np.linspace(-.52,.52,10)]
    z=skia.Path();z.moveTo(-.14,-.34);z.cubicTo(.20,-.50,.50,-.56,.78,-.50);z.cubicTo(1.0,-.30,1.02,.30,.78,.52);z.cubicTo(.50,.56,.20,.50,-.14,.34);z.close();B.skin(z,.22)
    for i,y0 in enumerate((.385,-.385,.13,-.13)):L=(.26,.26,.34,.34)[i]*(1-.10*sq);B.finger([(.42,y0*.95),(.66,y0),(.78+L*.5,y0*(1.03+.05*sq)),(.78+L,y0*1.02)],.290,.262,0)
    for y0 in(-.385,-.13,.13,.385):B.ln([(.58,y0-.09),(.66,y0),(.58,y0+.09)],.5,CR,.95);B.ln([(.52,y0*.9),(.20,y0*.7)],.35,CR,.45)
    B.ln([(-.16,-.24),(-.08,0),(-.16,.24)],.5,CR,.9);B.done()
# ------------------------------------------------------------------ light
def lay(S):m=S.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);m[...,:3]*=m[...,3:]/255;return m   # colour already multiplied by how solid it is
def shift(m,dx,dy):return cv2.warpAffine(m,np.float32([[1,0,dx],[0,1,dy]]),(m.shape[1],m.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
GOLD=np.float32([120,196,255])
def sunlit(m,L=(-1.,-.62),s=1.,rim=1.,shade=.62,warm=1.,dap=None,rimc=GOLD,outl=1):
    """m: a drawn layer, BGRA, straight from the canvas.  L points at the light.  gives back colour, alpha (colour already multiplied by alpha)"""
    a=m[...,3]/255;c=m[...,:3]*1.;l=np.float32(L);l=l/np.linalg.norm(l);h2=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);d=30*s/4
    sh=1-cv2.GaussianBlur(shift(h2,l[0]*d*2.1,l[1]*d*2.1),(0,0),max(.6,d*.55));sh=np.clip((sh-.30)/.42,0,1);sh=cv2.resize(sh,(W,H),interpolation=cv2.INTER_LINEAR);sh=sh*sh*(3-2*sh)
    near=1-cv2.GaussianBlur(shift(h2,-l[0]*d*1.0,-l[1]*d*1.0),(0,0),max(.5,d*.55));near=cv2.resize(np.clip(near*1.5-.25,0,1),(W,H),interpolation=cv2.INTER_LINEAR)
    k=(1-sh[...,None]*shade*np.float32([.30,.56,.50]));c=c*k*np.float32([1-.055*warm,1-.008*warm,1.0]);c=c+near[...,None]*a[...,None]*np.float32([10,30,44])*warm*rim
    if dap is not None:c=c*(1-(1-dap[...,None])*np.float32([.34,.50,.52]))
    if rim:
        w=3.0*s**.5+1.2;o=np.clip(np.maximum(shift(a,l[0]*w,l[1]*w),shift(a,l[0]*w*.5,l[1]*w*.5))-a,0,1)*rim
        fade=np.clip(near*1.5+.25,0,1);o=o*fade;c=c+o[...,None]*rimc;a=np.clip(a+o,0,1)
    return c,a
_io={}
def plate(f,gain=1.):
    if f not in _io:m=cv2.imread(f);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA if m.shape[1]>W else cv2.INTER_CUBIC) if m.shape[1]!=W else m;x=m.astype(np.float32)/255;g=x.mean(2,keepdims=True);x=np.clip(g+(x-g)*1.10,0,1);x=np.clip(x*gain*(1.0+.10*(1-x)),0,1);_io[f]=x*255
    return _io[f]
def gcol(i):return np.array([60+(i*151)%190,60+(i*97)%190,60+(i*53)%190],float)
def labels(f,n=24):
    m=cv2.imread(f).astype(np.float32);P=np.stack([np.zeros(3)]+[gcol(i) for i in range(n)]);d=np.stack([((m-p)**2).sum(2) for p in P],0);l=d.argmin(0).astype(np.uint8);return cv2.medianBlur(l,5)   # 0 nothing, i+1 group i
def ink(f,which,w=4.6,ks=15):
    """navy lines round the chosen groups, smooth as a pen.  gives back premultiplied colour and alpha"""
    l=labels(f);S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);sx=W/l.shape[1]
    for g in which:
        g=g if isinstance(g,tuple) else (g,);m=np.isin(l,[q+1 for q in g]).astype(np.uint8)*255;m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(ks,ks)) if len(g)>1 or g[0] in(1,6) else np.ones((5,5),np.uint8));m=(cv2.GaussianBlur(m,(0,0),2.2)>127).astype(np.uint8);cs,hr=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
        for j_,q in enumerate(cs):
            if len(q)<50 or cv2.contourArea(q)<(2400 if hr[0][j_][3]>=0 else 700):continue
            p=q[:,0,:].astype(np.float32);k=np.exp(-.5*(np.arange(-9,10)/3.6)**2);k/=k.sum();p=np.stack([np.convolve(np.r_[p[-9:,i],p[:,i],p[:9,i]],k,'valid') for i in(0,1)],1)*sx;ed=(p[:,0]<3)|(p[:,0]>W-4)|(p[:,1]<3)|(p[:,1]>H-4);z=skia.Path();pen=0
            for (x,y),e in zip(np.r_[p[::2],p[:1]],np.r_[ed[::2],ed[:1]]):
                if e:pen=0;continue
                (z.lineTo if pen else z.moveTo)(float(x),float(y));pen=1
            c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,Color=C(LN),StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
    m=lay(S);return m[...,:3],m[...,3]/255
def inked(f,idf,which,w=4.6,gain=1.,pop=1.,ks=15):   # a painted thing with its pen line, and a touch more snap inside the line
    k=('i',f,idf,str(which),w)
    if k not in _io:
        b=plate(f,gain).copy();l=labels(idf);al=sorted({q for g in which for q in(g if isinstance(g,tuple) else (g,))});m=cv2.resize(np.isin(l,[q+1 for q in al]).astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)[...,None];x=b/255;g=x.mean(2,keepdims=True);q=np.clip(g+(x-g)*1.16,0,1);q=np.clip((q-.5)*1.12+.53,0,1)*255;b=b*(1-m*pop)+q*m*pop;c,a=ink(idf,which,w,ks);_io[k]=b*(1-a[...,None])+c
    return _io[k]
def grain(i):r=np.random.default_rng(i%7+50);return cv2.resize(r.normal(0,2.0,(H//2,W//2)).astype(np.float32),(W,H))[...,None]
_d=np.random.default_rng(9).random((90,6))
def dust(c,t,n=46,al=.8,s=1.):   # specks turning in the sunlight
    for i in range(n):
        x,y,z,a,b,e=_d[i%90];px=(x*1.2-.1+.02*math.sin(t*.7+a*9)+t*.012*(b-.3))%1.1*W;py=(y*1.1+.03*math.sin(t*.5+e*8)-t*.010*(.5+z))%1.1*H;r=(1.1+2.6*z*z)*s;q=al*(.35+.65*abs(math.sin(t*1.3+e*7)))*(.3+.7*a);c.drawCircle(px,py,r,skia.Paint(AntiAlias=True,Color=C('FFF0C4',q),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,.6+1.6*z)))
def rays(c,t,x0=-200,y0=-260,a0=34,n=5,al=.15,L=2600):
    c.save();c.translate(x0,y0);c.rotate(a0)
    for i in range(n):w=70+46*((i*7)%5);y=(i-n/2)*190+14*math.sin(t*.4+i);q=al*(.7+.3*math.sin(t*.8+i*2));c.drawRect(skia.Rect(0,y,L,y+w),skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(L,0)],[C('FFD890',q),C('FFC870',q*.55),C('FFC070',0)],[0,.45,1.]),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26)))
    c.restore()
def panes(x0,y0,w,h,sk=-.42,n=2,m=3,soft=7,lo=0.):   # window light lying across somebody: 1 in the sun, lo in the bars
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.concat(skia.Matrix.MakeAll(1,sk,x0,.10,1,y0,0,0,1))
    for i in range(n):
        for j in range(m):c.drawRect(skia.Rect(w*i/n+w*.03,h*j/m+h*.022,w*(i+1)/n-w*.03,h*(j+1)/m-h*.022),skia.Paint(AntiAlias=True,Color=C('FFFFFF')))
    return cv2.GaussianBlur(lay(S)[...,3]/255,(0,0),soft)*(1-lo)+lo
