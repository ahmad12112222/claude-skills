"""Characters drawn as true curves: every outline is smooth at any size, every limb can bend, stretch and drag.
Units: Inky is 4 tall. x right, y DOWN, feet on y=0."""
import skia,math,numpy as np
def col(h,a=1.):h=h.lstrip('#');return skia.Color4f(int(h[:2],16)/255,int(h[2:4],16)/255,int(h[4:6],16)/255,a)
INK='140F22'
def fillp(c,a=1.):return skia.Paint(Color4f=col(c,a),AntiAlias=True)
def strk(c,w,a=1.):return skia.Paint(Color4f=col(c,a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
V=lambda x,y:np.array([x,y],float)
def rot(a):a=math.radians(a);return np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])
def spline(P,closed=True,k=.5):   # a smooth curve through points (Catmull-Rom)
    P=[np.asarray(p,float) for p in P];n=len(P);p=skia.Path();p.moveTo(*P[0])
    for i in range(n if closed else n-1):
        g=(lambda j:P[j%n]) if closed else (lambda j:P[max(0,min(n-1,j))]);a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);q=b+(c-a)*k*.2;r=c-(d-b)*k*.2;p.cubicTo(*q,*r,*c)
    if closed:p.close()
    return p
def poly(P):
    p=skia.Path();p.moveTo(*P[0]);[p.lineTo(*q) for q in P[1:]];p.close();return p
def curve(S,E,H,n=30,r=.86):   # shoulder, elbow, hand -> a flowing line that still shows the elbow
    t=np.linspace(0,1,n)[:,None];C=E+(E-(S+H)/2)*(r-.35);b=(1-t)**2*S+2*t*(1-t)*C+t*t*H;return b
def taper(L,w,cap=True):   # a line of points with a width at each -> closed smooth shape
    L=np.asarray(L,float);n=len(L);w=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(w)),w);T=np.gradient(L,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;N=np.c_[-T[:,1],T[:,0]];A=L+N*w[:,None];B=L-N*w[:,None];p=skia.Path();p.moveTo(*A[0]);[p.lineTo(*q) for q in A[1:]]
    if cap:
        a=math.atan2(N[-1][1],N[-1][0]);[p.lineTo(L[-1][0]+w[-1]*math.cos(a-s),L[-1][1]+w[-1]*math.sin(a-s)) for s in np.linspace(0,math.pi,12)]
    [p.lineTo(*q) for q in B[::-1]]
    if cap:
        a=math.atan2(-N[0][1],-N[0][0]);[p.lineTo(L[0][0]+w[0]*math.cos(a-s),L[0][1]+w[0]*math.sin(a-s)) for s in np.linspace(0,math.pi,12)]
    p.close();return p
def ell(x,y,a,b,r=0):
    p=skia.Path();p.addOval(skia.Rect.MakeLTRB(-a,-b,a,b));m=skia.Matrix();m.setRotate(r);m.postTranslate(x,y);p.transform(m);return p
def mov(p,dx,dy):q=skia.Path(p);q.offset(dx,dy);return q
def join(P):
    o=P[0]
    for q in P[1:]:
        z=skia.Op(o,q,skia.PathOp.kUnion_PathOp);o=z if z else o
    return o
def ik(S,H,a,b,bend):   # elbow / knee; stretches when the reach is too far
    d=H-S;L=np.linalg.norm(d)+1e-9;k=max(1,L/((a+b)*.995));a*=k;b*=k;x=(a*a-b*b+L*L)/(2*L);y=math.sqrt(max(0,a*a-x*x));u=d/L;return S+u*x+np.array([-u[1],u[0]])*y*bend,k
class Pen:   # collects the parts of a figure, then draws outline and flat, hard-shadowed colour
    def __init__(s,light=(-.55,-.75),amt=.12,rim='FFFFFF',ink=INK,lw=.052,tint=None):s.P=[];s.L=V(*light)/np.linalg.norm(light);s.amt=amt;s.rim=rim;s.ink=ink;s.lw=lw;s.tint=tint
    def part(s,path,base,shade,sh=1.,line=1.,rim=0,out=1,deco=None):s.P.append(dict(p=path,b=base,s=shade,sh=sh,l=line,r=rim,o=out,d=deco));return path
    def free(s,f):s.P.append(dict(f=f))   # drawn as it is, on top of what is there
    def path(s):   # the whole silhouette
        q=skia.Path();[q.addPath(a['p']) for a in s.P if 'p' in a and a['o']];return q
    def draw(s,c,glow=None):
        if glow:
            for a in s.P:
                if 'p' in a and a['o']:c.drawPath(a['p'],strk(glow[0],s.lw*2+glow[1]*2,glow[2]))
        for a in s.P:
            if 'p' in a and a['o']:c.drawPath(a['p'],strk(s.ink,s.lw*2*a['o']))
        for a in s.P:
            if 'f' in a:a['f'](c);continue
            p=a['p']
            if a['l']:c.drawPath(p,strk(s.ink,s.lw*.95*a['l']))
            c.save();c.clipPath(p,skia.ClipOp.kIntersect,True);c.drawPaint(fillp(a['s']));d=-s.L*s.amt*a['sh'];c.drawPath(mov(p,*(-d)),fillp(a['b']))
            if a['r']:   # bright edge on the lit side
                q=skia.Path(p);q.setFillType(skia.PathFillType.kInverseWinding);c.drawPath(mov(q,*(d*a['r'])),fillp(s.rim,.85))
            if a['d']:a['d'](c)
            c.restore()
            if a['l']:c.drawPath(p,strk(s.ink,s.lw*.40*a['l']))
# ------------------------------------------------------------------ hands: wrist at 0, fingers along +x, thumb towards -y
def cap(a,b,w0,w1):return taper(np.linspace(a,b,8),[w0,w1])
def fing(P,w):P=[V(*p) for p in P];t=np.linspace(0,1,12)[:,None];L=(1-t)**2*P[0]+2*t*(1-t)*P[1]+t*t*P[2];return taper(L,[w,w*.86])
def hand(kind):
    if kind=='fist':
        return ell(.125,0,.135,.125),[[(.17,-.045),(.245,-.05)],[(.17,.012),(.255,.012)],[(.165,.066),(.235,.07)]],[fing([(.03,-.09),(.13,-.17),(.20,-.075)],.044)]
    if kind=='point':
        return join([ell(.115,.02,.12,.115),fing([(.12,-.05),(.28,-.075),(.42,-.06)],.040)]),[[(.16,.02),(.225,.022)],[(.15,.07),(.21,.075)]],[fing([(.03,-.07),(.10,-.12),(.17,-.02)],.040)]
    if kind=='open':
        f=[fing([(.13,-.07),(.24,-.13),(.34,-.17)],.040),fing([(.15,-.025),(.29,-.05),(.40,-.055)],.042),fing([(.15,.03),(.29,.035),(.39,.05)],.041),fing([(.12,.075),(.22,.11),(.31,.145)],.036),fing([(.04,-.08),(.08,-.19),(.17,-.25)],.042)];return join([ell(.11,0,.115,.112)]+f),[],[]
    if kind=='flat':
        f=[fing([(.13,-.055),(.26,-.06),(.38,-.045)],.038),fing([(.13,-.01),(.28,-.012),(.41,.0)],.039),fing([(.13,.035),(.27,.04),(.39,.045)],.038),fing([(.11,.075),(.22,.085),(.32,.085)],.034),fing([(.04,-.07),(.12,-.15),(.22,-.155)],.040)];return join([ell(.11,.005,.115,.105)]+f),[[(.20,-.034),(.33,-.030)],[(.20,.013),(.34,.018)],[(.19,.060),(.30,.063)]],[]
    f=[fing([(.12,-.05),(.24,-.055),(.29,.02)],.040),fing([(.12,-.005),(.25,-.0),(.29,.065)],.040),fing([(.11,.04),(.22,.05),(.255,.105)],.038),fing([(.03,-.07),(.10,-.13),(.18,-.10)],.040)];return join([ell(.10,0,.112,.108)]+f),[[(.18,-.02),(.24,.005)],[(.17,.03),(.23,.055)]],[]
def drawhand(pen,kind,at,ang,k,base,shade,flip=1):
    p,ln,top=hand(kind);m=skia.Matrix();m.setScale(k,k*flip);m.postRotate(ang);m.postTranslate(*at);q=skia.Path(p);q.transform(m);pen.part(q,base,shade,.45)
    def deco(c):
        for a in top:
            z=skia.Path(a);z.transform(m);c.drawPath(z,strk(pen.ink,pen.lw*.5));c.drawPath(z,fillp(base))
        for a in ln:
            z=skia.Path();z.moveTo(*a[0]);z.lineTo(*a[1]);z.transform(m);c.drawPath(z,strk(pen.ink,pen.lw*.38))
    pen.free(deco)
# ------------------------------------------------------------------ Inky's face.  numbers, so one face can melt into the next
F0=dict(eh=1.,ew=1.,lid=0.,la=0.,low=0.,by=0.,ba=0.,bc=.5,bt=1.,mw=.10,mc=0.,mo=0.,mx=0.,teeth=0.,ring=0.,arc=0.,blush=0.,sweat=0.,tear=0.,ex=0.,ey=0.,hl=1.,wob=0.)
FACES=dict(calm=dict(),bored=dict(lid=.48,by=-.03,mw=.09),smile=dict(mc=.55,mw=.17,by=.03),grin=dict(mc=.7,mw=.24,mo=.55,teeth=1,by=.06),laugh=dict(arc=1,mc=.6,mw=.26,mo=1.0,by=.10,blush=1),smirk=dict(lid=.30,mc=.5,mw=.15,mx=.09,ba=-7,by=-.02),proud=dict(arc=-1,mc=.6,mw=.18,by=.07,blush=1),
 sad=dict(ba=20,by=.03,mc=-.6,mw=.14,lid=.18,la=10),worry=dict(ba=17,by=.06,mc=-.35,mw=.12,wob=1,sweat=1),guilty=dict(ba=19,by=.02,lid=.32,la=9,ey=.10,mc=-.4,mw=.10,sweat=1),lie=dict(ba=14,by=.09,ex=-.12,mc=.45,mw=.20,sweat=1),
 shock=dict(ring=1,by=.17,eh=1.15,ew=1.15,mo=.9,mw=.085,bc=.9),scared=dict(ring=1,by=.13,ba=15,mw=.20,mo=.5,teeth=1,sweat=1),angry=dict(ba=-24,by=-.10,bt=1.25,lid=.22,la=-14,mw=.13,mc=-.25),shout=dict(ba=-22,by=-.06,bt=1.3,mw=.21,mo=1.15,teeth=1,lid=.12,la=-12),grit=dict(ba=-24,by=-.10,bt=1.3,lid=.28,la=-14,mw=.19,mo=.42,teeth=2),
 hurt=dict(ex=0,eh=-1,by=-.02,ba=-14,mw=.17,mo=.35,teeth=2),closed=dict(arc=-1,by=.0,mw=.09),cry=dict(ba=22,by=.05,lid=.15,la=11,mc=-.8,mw=.17,wob=1,tear=1),wow=dict(eh=1.22,ew=1.18,by=.16,mo=.6,mw=.12,hl=1.5),sus=dict(lid=.42,low=.18,ba=-9,by=-.03,mx=-.05,mw=.09))
def face(name,**k):f=dict(F0);f.update(FACES[name]);f.update(k);return f
VIS=dict(rest=None,E=dict(mo=.38,mw=.17,teeth=1),A=dict(mo=1.0,mw=.165),O=dict(mo=.75,mw=.095),M=dict(mo=0,mw=.11))
def inkyhead(pen,c0,R,roll,yaw,pit,f,hair,sq=1.):
    """c0 centre, R radius, roll in degrees, yaw/pit where the face looks (radians)"""
    M=skia.Matrix();M.setScale(1/math.sqrt(sq),sq);M.postRotate(roll);M.postTranslate(*c0);T=lambda p:(lambda q:(q.transform(M),q)[1])(skia.Path(p))
    # the hair: a chain of points in world space, thick at the root, with the heavy drop
    H=np.asarray(hair,float);hp=taper(resamp(H,34),[R*.105,R*.085,R*.060,R*.036]);tip=H[-1];d=H[-1]-H[-2];ang=math.degrees(math.atan2(d[1],d[0]))-90
    dr=skia.Path();r=R*.165;dr.moveTo(0,-r*1.3);dr.cubicTo(r*.25,-r*.35,r*1.0,r*.35,r*.98,r*1.05);dr.cubicTo(r*.96,r*1.75,r*.45,r*2.05,0,r*2.05);dr.cubicTo(-r*.45,r*2.05,-r*.96,r*1.75,-r*.98,r*1.05);dr.cubicTo(-r*1.0,r*.35,-r*.25,-r*.35,0,-r*1.3);dr.close();m=skia.Matrix();m.setRotate(ang);m.postTranslate(*tip);dr.transform(m)
    pen.part(dr,'2C2640','140F22',.3,.2,0,.55);pen.part(hp,'2C2640','140F22',.35,.2,0,.55)
    def hs(c):
        q=ell(-r*.38,r*.72,r*.17,r*.42,14);q.transform(m);c.drawPath(q,fillp('FFFFFF'));q=ell(-r*.12,r*1.45,r*.10,r*.13);q.transform(m);c.drawPath(q,fillp('FFFFFF',.9));L=resamp(H,34)[5:24];c.drawPath(spline(L+V(-R*.022,-R*.030),False),strk('8E86B8',R*.026))
    pen.free(hs);O=T(ell(0,0,R,R))
    def deco(c):   # second soft shade and the gloss
        c.drawPath(T(spline([(-.80*R,-.28*R),(-.66*R,-.56*R),(-.40*R,-.76*R),(-.44*R,-.66*R),(-.62*R,-.46*R),(-.72*R,-.22*R)])),fillp('FFFFFF'));c.drawPath(T(ell(-.76*R,-.06*R,.035*R,.055*R,15)),fillp('FFFFFF'))
    pen.part(O,'E9E6F6','A79DCB',2.1,1.,.13,1,deco)
    def feat(c):
        c.save();c.clipPath(O,skia.ClipOp.kIntersect,True);c.concat(M)
        def pr(lon,lat):
            a,b=lon+yaw,lat+pit;return V(R*math.sin(a)*math.cos(b),-R*math.sin(b)),max(.0,math.cos(a)),math.cos(b)
        for s in(-1,1):
            lon=s*.37+f['ex'];lat=-.02-f['ey'];(p,fx,fy)=pr(lon,lat)
            if fx<.10:continue
            w,h=R*.118*f['ew']*fx**.7,R*.212*f['eh']*fy;c.save();c.translate(*p)
            if f['eh']<0:   # screwed shut:  > <
                q=skia.Path();z=R*.12;q.moveTo(-s*z*-1*fx,-z*.8);q.lineTo(-s*z*fx*1.0,0);q.lineTo(s*z*fx,z*.8);q.reset();q.moveTo(s*z*fx,-z*.75);q.lineTo(-s*z*fx,0);q.lineTo(s*z*fx,z*.75);c.drawPath(q,strk(INK,R*.05))
            elif abs(f['arc'])>.5 or f['eh']<.16:   # shut: arch up when happy, down when calm
                k=1 if f['arc']>.5 else -1;q=skia.Path();q.moveTo(-w*1.45,R*.045*k);q.quadTo(0,-R*.115*k,w*1.45,R*.045*k);c.drawPath(q,strk(INK,R*.048))
            else:
                e=ell(0,0,w*(1+.35*f['ring']),h*(1+.02*f['ring']))
                if f['ring']>.5:c.drawPath(e,fillp('FFFFFF'));c.drawPath(e,strk(INK,R*.042));c.drawPath(ell(0,0,w*.42,h*.30),fillp(INK))
                else:
                    c.save();lt=-h+2*h*f['lid']
                    if f['lid']>.02 or f['low']>.02:
                        q=skia.Path();a=math.tan(math.radians(f['la']))*s;q.moveTo(-3*w,lt-a*-3*w*1);q.lineTo(3*w,lt-a*3*w*-1 if 0 else lt+a*3*w);q.lineTo(3*w,h*(1-2*f['low']));q.lineTo(-3*w,h*(1-2*f['low']));q.close();c.clipPath(q,skia.ClipOp.kIntersect,True)
                    c.drawPath(e,fillp(INK));c.drawPath(ell(w*.32,-h*.36+max(0,f['lid'])*h*.95,w*.36*f['hl'],h*.23*f['hl']),fillp('FFFFFF'));c.drawPath(ell(-w*.32,h*.45,w*.16*f['hl'],h*.09*f['hl']),fillp('FFFFFF',.75));c.restore()
                    if f['lid']>.05:
                        a=math.tan(math.radians(f['la']))*s;c.drawLine(-w*1.25,lt-a*w*1.25,w*1.25,lt+a*w*1.25,strk(INK,R*.045))
            c.restore()
            (b,fx,fy)=pr(s*.40+f['ex']*.6,.36+f['by']*1.25);ln=R*.17*fx**.8;c.save();c.translate(*b);c.rotate(f['ba']*s);t=np.linspace(-1,1,14);L=np.c_[t*ln,-R*.055*f['bc']*(1-t*t)];q=taper(L,[R*.026*f['bt'],R*.046*f['bt'],R*.040*f['bt'],R*.022*f['bt']] if s>0 else [R*.022*f['bt'],R*.040*f['bt'],R*.046*f['bt'],R*.026*f['bt']]);c.drawPath(q,fillp(INK))
            if s<0:c.drawPath(poly([(-ln*.62,-R*.12),(-ln*.50,-R*.12),(-ln*.34,R*.08),(-ln*.46,R*.08)]),fillp('E9E6F6'))   # his nicked brow
            c.restore()
            if f['blush']>.1:
                (b,fx,fy)=pr(s*.56,-.30);c.drawPath(ell(*b,R*.13*fx,R*.065),fillp('F59AA8',.75*min(1,f['blush'])))
            if f['tear']>.1:
                (b,fx,fy)=pr(s*.40,-.24);c.drawPath(ell(b[0],b[1]+R*.05,R*.05*fx,R*.085),fillp('8FD4FF'));c.drawPath(ell(b[0],b[1]+R*.05,R*.05*fx,R*.085),strk('3E7FC0',R*.018))
        (b,fx,fy)=pr(.66,-.22)
        if fx>.15:z=R*.052;[c.drawLine(b[0]-z*fx,b[1]+q*z,b[0]+z*fx,b[1]-q*z,strk(INK,R*.024)) for q in(-1,1)]
        (b,fx,fy)=pr(f['mx']*2+f['ex']*.4,-.44);w,o=R*f['mw']*1.25*fx**.6,f['mo'];c.save();c.translate(*b)
        if o<.10:
            t=np.linspace(-1,1,17);L=np.c_[t*w,R*.11*f['mc']*(1-t*t)-R*.03*f['mc']+f['wob']*R*.022*np.sin(t*7.5)];c.drawPath(spline(L,False),strk(INK,R*.042))
        else:
            h=R*.24*o;mc=max(-.6,min(1,f['mc']));q=spline([(-w,-h*.30*mc),(-w*.55,-h*.50+h*.10*mc),(0,-h*.52+h*.16*mc),(w*.55,-h*.50+h*.10*mc),(w,-h*.30*mc),(w*.72,h*.45),(0,h*.80),(-w*.72,h*.45)],True,1.);c.drawPath(q,strk(INK,R*.045));c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);c.drawPaint(fillp('4A1230'))
            if f['teeth']>1.5:c.drawPaint(fillp('FFFFFF'));[c.drawLine(x*w,-h,x*w,h,strk(INK,R*.018)) for x in(-.5,0,.5)];c.drawLine(-w,h*.12,w,h*.12,strk(INK,R*.018))
            else:
                c.drawPath(ell(0,h*.86,w*.75,h*.45),fillp('F0647E'))
                if f['teeth']>.5:c.drawRect(skia.Rect.MakeLTRB(-w*.8,-h,w*.8,-h*.22+h*.12*mc),fillp('FFFFFF'))
            c.restore()
        c.restore()
        if f['sweat']>.3:
            (b,fx,fy)=pr(-.86,.42);q=skia.Path();z=R*.075;q.moveTo(b[0],b[1]-z*1.7);q.cubicTo(b[0]+z*1.3,b[1],b[0]+z,b[1]+z,b[0],b[1]+z);q.cubicTo(b[0]-z,b[1]+z,b[0]-z*1.3,b[1],b[0],b[1]-z*1.7);c.drawPath(q,fillp('A8DDFF'));c.drawPath(q,strk('3E7FC0',R*.020))
        c.restore()
    pen.free(feat)
def resamp(P,n):   # even points on the smooth curve through P
    P=np.asarray(P,float);m=len(P);o=[]
    for i in range(m-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(m-1,i+2)]
        for t in np.linspace(0,1,12,endpoint=False):o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o.append(P[-1]);o=np.array(o);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];u=np.linspace(0,s[-1],n);return np.c_[np.interp(u,s,o[:,0]),np.interp(u,s,o[:,1])]
# ------------------------------------------------------------------ the body: joints as plain numbers
P0=dict(hx=0.,hy=-1.42,lean=0.,bow=0.,sq=1.,nx=0.,ny=0.,nr=0.,yaw=.25,fy=.25,fp=0.,lhx=-.62,lhy=-1.30,rhx=.62,rhy=-1.30,lha=100.,rha=80.,le=1.,re=-1.,lfx=-.26,lfy=0.,lfa=0.,rfx=.26,rfy=0.,rfa=0.,lk=-1.,rk=-1.,rise=0.)
INKY=dict(cuffc=('55659E','2E3966'),ht=1.10,R=.60,neck=.10,sw=.34,hw=.25,ua=.50,fa=.52,ul=.66,ll=.635,aw=(.118,.112,.108),fw=(.074,.062),lw=(.168,.148,.140),sk=('E9E6F6','A79DCB'),top=('F6B93B','C67A2E'),shirt=('2E3A66','1A2144'),leg=('3D4B7C','232C56'),shoe=('EB5640','A32C40'),acc=('EB5640','A32C40'),sleeve=.62,hem=0.,hk=1.)
def body(pen,p,B,kind='jacket',lh='relax',rh='relax',head=None,front='both',held=None):
    """p pose numbers, B build and colours. Returns where the neck is, so the head can sit there."""
    sq=p['sq'];hip=V(p['hx'],p['hy']);up=rot(p['lean'])@V(0,-1);side=rot(p['lean'])@V(1,0);T=B['ht']*sq;chest=hip+up*T*.62+side*p['bow']*.16;neck=hip+up*T+side*p['bow']*.10+V(0,-p['rise']*.3);yw=p['yaw'];w=1/math.sqrt(sq);sx=math.cos(yw*1.1);S={}
    for s,n in((-1,'l'),(1,'r')):S[n]=neck+up*(-.17*B['ht']/1.1)+side*(s*B['sw']*sx*w+yw*.06)
    sk,skd=B['sk'];ink=pen.ink
    def leg(n,s):
        h=hip+side*(s*B['hw']*.62*max(.35,sx))+V(0,.02);f=V(p[n+'fx'],p[n+'fy']);a=p[n+'fa'];an=f+rot(a)@V(0,-.13);K,k=ik(h,an,B['ul'],B['ll'],p[n+'k']);L=curve(h,K,an,34,.95);z=1/math.sqrt(k);W=[q*z for q in B['lw']];cut=int(34*(1-.22*B['hem']))
        if B['hem']>.02:pen.part(taper(L[cut-3:],[B['fw'][0]*.95,B['fw'][1]*1.05]),sk,skd,.5)
        # shoe: a rounded toe that follows the foot's angle
        d=1 if yw>=-.02 else -1;R=rot(a);q=lambda x,y:f+R@V(x*d,y)
        if B.get('foot','shoe')=='shoe':
            pen.part(spline([q(-.15,-.03),(q(-.16,-.15)),q(-.06,-.24),q(.07,-.23),q(.18,-.165),q(.33,-.13),q(.385,-.05),q(.36,-.01),q(.1,-.0)],True,.9),*B['shoe'],.55);sole=spline([q(-.165,-.045),q(.1,-.05),q(.385,-.055),q(.385,.0),q(.1,.005),q(-.16,.0)],True,.6);pen.part(sole,'F8F6FF','B0AACB',.15,.7)
            pen.free(lambda c:[c.drawLine(*q(x,-.215+x*.25),*q(x+.045,-.155+x*.25),strk('F8F6FF',.024)) for x in(.05,.12)])
        else:pen.part(spline([q(-.14,-.02),q(-.14,-.16),q(-.02,-.22),q(.10,-.17),q(.36,-.10),q(.40,-.02),q(.1,.0)],True,.8),*B['shoe'],.5)
        pen.part(taper(L[:cut],W),*B['leg'],.75)
        if B.get('cuff',1):pen.part(taper(L[cut-4:cut+4],[W[-1]*1.08,W[-1]*1.08],False),*B.get('cuffc',B['leg']),.3,.8)
    def arm(n,s,hk):
        H=V(p[n+'hx'],p[n+'hy']);E,k=max((ik(S[n],H,B['ua'],B['fa'],b) for b in(1,-1)),key=lambda q:q[0][1]*1.+.75*s*q[0][0]);L=curve(S[n],E,H,34);z=1/math.sqrt(k);c=int(34*B['sleeve']);d=L[-1]-L[-4];ang=p[n+'ha'];drawhand(pen,hk,L[-1]+0*d,ang,B['hk'],sk,skd,1 if (math.cos(math.radians(ang))>=0) else -1)
        if B['sleeve']<.93:pen.part(taper(L[c-4:],[B['fw'][0]*z,B['fw'][1]*z]),sk,skd,.5)
        sl=taper(L[:c],[q*z for q in B['aw']]);acc=B['acc'][0]
        def st(cv):
            if kind=='jacket':[cv.drawPath(taper(L[i:i+2],[.3,.3],False),fillp(acc)) for i in(int(c*.42),int(c*.42)+3)]
        pen.part(sl,*B['top'],.8,1.,0,1,st);cu=taper(L[c-3:c+3],[B['aw'][-1]*1.10*z]*2,False);pen.part(cu,*B.get('cuffa',B['shirt']),.3,.8)
    def torso():
        a,b=hip-side*B['hw']*max(.62,sx)*w+V(0,.05),hip+side*B['hw']*max(.62,sx)*w+V(0,.05);ca,cb=chest-side*B['hw']*1.10*max(.65,sx)*w,chest+side*B['hw']*1.10*max(.65,sx)*w;nk=neck+up*-.03;m=(a+b)/2+V(0,.03)
        P=[a,ca,S['l']+up*.02-side*.05,S['l']+up*.10,nk-side*.13+up*.02,nk+side*.13+up*.02,S['r']+up*.10,S['r']+up*.02+side*.05,cb,b,m];sh=spline(P,True,.85);cx=side*yw*.17
        def deco(c):
            if kind=='jacket':   # open front: shirt with the diamond, hood collar, hem band
                f0,f1=nk+cx*.7,m+cx;op=spline([f0-side*.10,f0+side*.10,(f0+f1)/2+side*.115,f1+side*.125+V(0,.1),f1-side*.125+V(0,.1),(f0+f1)/2-side*.115],True,.6);c.drawPath(op,fillp(B['shirt'][0]));c.save();c.clipPath(op,skia.ClipOp.kIntersect,True);c.drawPath(mov(op,.13,.05),fillp(B['shirt'][1]));c.restore();c.drawPath(op,strk(ink,.026));q=(f0*.55+f1*.45);g=.075;c.drawPath(poly([q+up*g*1.25,q+side*g*.8,q-up*g*1.25,q-side*g*.8]),fillp(acc_:=B['acc'][0]))
                hb=taper(np.linspace(a-side*.1,b+side*.1,6)+up*.045+V(0,.02)*0,[.05,.05],False);c.save();c.clipPath(op,skia.ClipOp.kDifference,True);c.drawPath(hb,fillp(B['shirt'][0]));c.drawPath(hb,strk(ink,.02));c.restore()
        pen.part(sh,*B['top'],1.25,1.,0,1,deco if kind!='plain' else B.get('deco') and (lambda c:B['deco'](c,dict(hip=hip,neck=nk,m=m,side=side,up=up,cx=cx,sw=B['sw'],a=a,b=b,ink=ink))))
        if kind=='jacket':
            hd=spline([nk-side*.27+up*-.02,nk-side*.20+up*.11,nk+up*.13+cx*.3,nk+side*.20+up*.11,nk+side*.27+up*-.02,nk+side*.10+up*-.10+cx,nk+up*-.13+cx,nk-side*.10+up*-.10+cx],True,.9);pen.part(hd,*B['top'],.5)
    near='r' if yw<0 else 'l';far='l' if near=='r' else 'r';sg=dict(l=-1,r=1);hk=dict(l=lh,r=rh)
    if front in('near','none'):arm(far,sg[far],hk[far])
    if front=='none':arm(near,sg[near],hk[near])
    leg(far,sg[far]);leg(near,sg[near])
    if B['neck']:pen.part(taper([neck+up*-.10,neck+up*(B['neck']+.12)],[.085*B.get('nw',1),.080*B.get('nw',1)]),sk,skd,.5)
    if B.get('under'):B['under'](pen,dict(hip=hip,neck=neck,side=side,up=up,yw=yw,w=w,p=p))
    torso()
    if head:head(neck+up*(B['neck']+B['R']*.93)+V(p['nx'],p['ny']))
    if front=='both':arm(far,sg[far],hk[far])
    if held:held(pen,p,S)
    if front in('both','near'):arm(near,sg[near],hk[near])
    return neck,up,side
