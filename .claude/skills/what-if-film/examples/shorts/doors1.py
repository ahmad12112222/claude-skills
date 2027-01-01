"""YOU ONLY WANTED THE TOILET.   doors1.py - [shot.frame,..] | run"""
import live;from live import *
Q_=os.environ.get('PD','s3');P_=lambda k:f'{Q_}/{k}'
OC=dict(INKH,age='kid',topc='2FB87A',cord='FFFFFF',legc='3A2A7E');ink=Pup(**OC);ink2=Pup(**OC);dad=Pup(**DAD)
bride=Pup(age='woman',hair='long',hairc='E8A03A',eye='3E8AE8',top='cardi',topc='FFFFFF',legc='FFFFFF',shoe=('F0668E','F0668E'),lash=1,band='FFFFFF');vic=Pup(age='man',hair='sides',hairc='D8D2E0',eye='6A7A9A',glasses=1,top='cardi',topc='2A2140',legc='2A2140',shoe=('2A2140','2A2140'),ears=1)
C_=dict(n1=('s3nar',.12,1.68),i1=('s0ink',40.28,41.96),n2=('s3nar',2.68,4.84),n3=('s3nar',5.56,7.40),i2=('s0ink',42.48,42.95),n4=('s3nar',7.72,9.64),i3=('s0ink',43.82,44.90),n5=('s3nar',9.96,11.95),n6=('s3nar',11.98,13.32),i4=('s0ink',45.18,47.22),n7=('s3nar',13.64,16.12),n8=('s3nar',16.14,18.52),i5=('s0ink',47.95,49.15),n9=('s3nar',19.32,22.32),n10=('s3nar',22.60,24.12),n11=('s3nar',24.78,27.24),n12=('s3nar',27.48,28.30),i6=('s0ink',50.38,52.38),i7=('s0ink',52.88,54.78),n13=('s3nar',28.74,31.56),n14=('s3nar',31.80,33.44),n15=('s3nar',33.72,36.24),n16=('s3nar',36.82,38.50),n17=('s3nar',38.84,39.80),d1=('s0dad',3.02,4.16))
live.CUE.update(C_);CUE.update(C_);say_=lambda k,a,t,*q:cue(k,a,t,*q);SH=[];VO=[];arc=lambda a,b,h:(lambda u:np.array([a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u+4*h*u*(1-u)]))
def shot(nm,d,P,cam,draw,**o):SH.append((nm,d,P,cam,draw,o))
def smooth(L,cl_=1):
    p=skia.Path();m=len(L);f=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2);p.moveTo(*(f(L[-1],L[0]) if cl_ else L[0]))
    for i in range(m if cl_ else m-1):p.quadTo(*L[i],*f(L[i],L[(i+1)%m]))
    p.close() if cl_ else p.lineTo(*L[-1]);return p
def ob(c,p,col,w=.03,sh=None):
    c.drawPath(p,Pt(col))
    if sh:c.save();c.clipPath(p,doAntiAlias=True);c.translate(*sh[1]);c.drawPath(p,Pt(sh[0],.55,w*9,w*3));c.restore()
    c.drawPath(p,Pt(LN,1,w))
# ------------------------------------------------ doors that swing, standing in the world
DCOL=('3E86D8','F2B632','F0668E','3FA06A','8A5AD8','FFFFFF')
def quad(x,P):return [x.at(p)[:2] for p in P]
def poly(c,L,col,w=5,a=1.):p=skia.Path();p.moveTo(*L[0]);[p.lineTo(*q) for q in L[1:]];p.close();c.drawPath(p,Pt(col,a));c.drawPath(p,Pt(LN,1,w)) if w else None;return p
def doorway(x,c,p,col,op=0.,inside=None,w=.45,h=2.1,kn=1,num=None,side=1):   # a frame standing on its own, door hinged on the left, opening towards us by op degrees
    X,Y,Z=p;k=x.at(p)[2];lw=max(3,.02*k);F=lambda a,b,d=0:(X+a,Y+d,Z+b)
    a=math.radians(op);hx=-w*side
    if inside is not None:
        pp=poly(c,quad(x,[F(-w,0),F(w,0),F(w,h),F(-w,h)]),'2A1A3A' if not callable(inside) and inside is True else inside if isinstance(inside,str) else '2A1A3A',0)
        if callable(inside):c.save();c.clipPath(pp,doAntiAlias=True);inside();c.restore()
    for A_ in([(-w-.12,0),(-w,0),(-w,h+.12),(-w-.12,h+.12)],[(w,0),(w+.12,0),(w+.12,h+.12),(w,h+.12)],[(-w-.16,h),(w+.16,h),(w+.16,h+.15),(-w-.16,h+.15)]):poly(c,quad(x,[F(*q) for q in A_]),'FFF6E6',lw)
    if op<178:
        D=lambda u,v:F(hx+side*2*w*u*math.cos(a),v,-2*w*u*math.sin(a));poly(c,quad(x,[D(0,0),D(1,0),D(1,h),D(0,h)]),col,lw);vis=abs(math.cos(a))>.03
        if vis:
            for u0 in(.12,.56):
                for v0,v1 in((.2,.92),(1.08,1.92)):poly(c,quad(x,[D(u0,v0),D(u0+.32,v0),D(u0+.32,v1),D(u0,v1)]),mix(col,'14066A',.14),lw*.6)
        q=x.at(D(.90,1.0));c.drawCircle(q[0],q[1],.055*k,Pt('F6C445'));c.drawCircle(q[0],q[1],.055*k,Pt(LN,1,lw*.7));c.drawCircle(q[0]-.015*k,q[1]-.015*k,.016*k,Pt('FFFFFF'))
    return k
# ------------------------------------------------ who lives there
def shark(c,t,mouth=.5,look=(0,0),leg=0.,happy=0,eye=1.):   # metres, nose to the right, about 2.6 long, centre at 0,0
    b=.05*math.sin(t*9)
    if leg:
        for q in(0,1):a=t*16+q*math.pi;x0=-.25+.35*q;kx=x0+.14*math.cos(a);c.drawLine(x0,.30,kx,.58,Pt(LN,1,.13));c.drawLine(kx,.58,kx-.10+.16*math.cos(a+.6),.86-.10*max(0,math.sin(a)),Pt(LN,1,.13));c.drawLine(x0,.30,kx,.58,Pt('5A8AC8',1,.085));c.drawLine(kx,.58,kx-.10+.16*math.cos(a+.6),.86-.10*max(0,math.sin(a)),Pt('5A8AC8',1,.085))
    ta=.22*math.sin(t*10);tl=skia.Path();tl.moveTo(-1.02,0);tl.quadTo(-1.25,-.25+ta,-1.50,-.56+ta);tl.quadTo(-1.34,-.10+ta,-1.46,.34+ta);tl.quadTo(-1.20,.14+ta*.5,-1.02,.08);tl.close();ob(c,tl,'5A8AC8',.032)
    fn=skia.Path();fn.moveTo(-.34,-.38);fn.quadTo(-.16,-.80,-.42,-1.02);fn.quadTo(.16,-.94,.24,-.42);fn.close();ob(c,fn,'5A8AC8',.032)
    bd=smooth([(-1.10,-.02),(-.72,-.30),(-.10,-.48),(.62,-.46),(1.10,-.22),(1.26,.02),(.96,.20),(.50,.40),(-.10,.42),(-.74,.20)]);ob(c,bd,'6FA0DC',.034);c.save();c.clipPath(bd,doAntiAlias=True);be=smooth([(-1.1,.10),(-.3,.16),(.55,.06),(1.3,.05),(1.2,.6),(-.9,.6)]);c.drawPath(be,Pt('F4F6FF'));c.drawLine(-.6,-.34,.5,-.42,Pt('FFFFFF',.45,.05));c.restore();c.drawPath(bd,Pt(LN,1,.034))
    m=mouth;mp=skia.Path();mp.moveTo(1.13,.07);mp.quadTo(.84,.14,.48,-.02);mp.quadTo(.56,.10+.44*m,.98,.14+.30*m);mp.quadTo(1.10,.12+.16*m,1.13,.07);mp.close();c.drawPath(mp,Pt('3A0838'));c.save();c.clipPath(mp,doAntiAlias=True)
    for i in range(7):g=skia.Path();gx=.50+.095*i;g.moveTo(gx,-.02+.018*i);g.lineTo(gx+.095,-.02+.018*i);g.lineTo(gx+.05,.14+.02*i);g.close();c.drawPath(g,Pt('FFFFFF'));c.drawPath(g,Pt(LN,1,.012))
    c.drawOval(skia.Rect.MakeXYWH(.62,.20+.2*m,.5,.3),Pt('F0668E'));c.restore();c.drawPath(mp,Pt(LN,1,.03));c.drawCircle(.66,-.20,.115*eye,Pt('FFFFFF'));c.drawCircle(.66,-.20,.115*eye,Pt(LN,1,.026));c.drawCircle(.69+.04*look[0],-.20+.04*look[1],.055,Pt(LN));c.drawCircle(.705+.04*look[0],-.222+.04*look[1],.018,Pt('FFFFFF'));c.drawLine(.50,-.37,.82,-.29,Pt(LN,1,.055)) if not happy else c.drawLine(.50,-.35,.82,-.39,Pt(LN,1,.05))
    [c.drawLine(.18-.10*i,-.20,.13-.10*i,.06,Pt(LN,1,.024)) for i in range(3)];pf=skia.Path();pf.moveTo(.06,.16);pf.quadTo(-.10,.46+b,-.38,.58+b);pf.quadTo(-.34,.30,-.20,.14);pf.close();ob(c,pf,'5A8AC8',.03)
def astro(c,x_,y_,H_,t,run=None,**k):   # a suit with somebody in it
    c.save();c.translate(x_,y_);c.scale(H_,H_);a=t*14 if run else 0;W1='F4F2FC'
    def lim(a0,b0,c0,w=.105):p=skia.Path();p.moveTo(*a0);p.quadTo(*b0,*c0);c.drawPath(p,Pt(LN,1,w+.026));c.drawPath(p,Pt(W1,1,w))
    lk=k.get('lk',(-.27,-.66));rk=k.get('rk',(.27,-.66));f=.10*math.sin(a) if run else 0;g=.10*math.cos(a) if run else 0
    rr(c,-.17,-.66,.34,.36,.06,'C8C4E0',.014)
    for q in(-1,1):s_=f*q;lim((.075*q,-.32),(.09*q+s_*.5,-.18),(.09*q+s_,-.05-.08*max(0,g*q*8)*.5),.125);rr(c,.09*q+s_-.085,-.07-.08*max(0,g*q*8)*.5,.19,.07,.03,'F0507A',.013,0)
    rr(c,-.155,-.64,.31,.36,.10,W1,.015);rr(c,-.085,-.52,.17,.11,.02,'3E5AB0',.011,0);[c.drawCircle(-.05+.05*i,-.465,.014,Pt(('FF5A4A','F6C445','5FD080')[i])) for i in range(3)];lim((-.14,-.58),(-.24,-.52),lk);lim((.14,-.58),(.24,-.52),rk);[(c.drawCircle(*h,.052,Pt('F0507A')),c.drawCircle(*h,.052,Pt(LN,1,.013))) for h in(lk,rk)]
    c.drawCircle(0,-.79,.185,Pt(W1));c.drawCircle(0,-.79,.185,Pt(LN,1,.015));v=skia.Rect.MakeXYWH(-.14,-.90,.28,.215);c.drawRoundRect(v,.10,.10,Pt('2A2A6E'));c.save();c.clipRRect(skia.RRect.MakeRectXY(v,.10,.10),doAntiAlias=True);c.drawLine(-.10,-.66,.02,-.93,Pt('8AB8F0',.55,.045));c.drawLine(-.03,-.66,.07,-.90,Pt('8AB8F0',.35,.02));[c.drawOval(skia.Rect.MakeXYWH(q*.052-.014,-.825,.028,.045),Pt('FFFFFF')) for q in(-1,1)];(c.drawArc(skia.Rect.MakeXYWH(-.03,-.775,.06,.035),0,180,False,Pt('FFFFFF',1,.012)) if not k.get('sad') else c.drawArc(skia.Rect.MakeXYWH(-.03,-.755,.06,.035),180,180,False,Pt('FFFFFF',1,.012)));c.restore();c.drawRoundRect(v,.10,.10,Pt(LN,1,.014));c.drawLine(.12,-.94,.16,-1.04,Pt(LN,1,.014));c.drawCircle(.16,-1.05,.022,Pt('F6C445'));c.drawCircle(.16,-1.05,.022,Pt(LN,1,.009));c.restore()
def rex(c,t,mouth=.4,run=None,look=0,nerv=0,arms=0.,ang=1):   # metres; facing right, 3 m tall, feet at 0
    g='6FB84A';d='4F9A3A';a=(t*11) if run else 0
    tl=smooth([(-.5,-1.35),(-1.2,-1.15+.1*math.sin(t*5)),(-2.1,-1.35+.25*math.sin(t*5)),(-2.2,-1.25+.25*math.sin(t*5)),(-1.2,-.80),(-.4,-.80)]);ob(c,tl,g,.04)
    for q in(1,0):   # legs
        s_=.38*math.sin(a+q*math.pi) if run else (.12 if q else -.12);u=.28*max(0,math.cos(a+q*math.pi)) if run else 0;p=skia.Path();p.moveTo(-.18+.1*q,-1.05);p.quadTo(.12+s_*.5+.1*q,-.75-u*.4,-.10+s_+.1*q,-.20-u);c.drawPath(p,Pt(LN,1,.44));c.drawPath(p,Pt(d if q else g,1,.36));ft=smooth([(-.30+s_+.1*q,-.02-u),(-.28+s_+.1*q,-.24-u),(.05+s_+.1*q,-.26-u),(.34+s_+.1*q,-.10-u),(.36+s_+.1*q,0-u)]);ob(c,ft,d if q else g,.035);[c.drawCircle(.16+.09*i+s_+.1*q,-.03-u,.035,Pt('FFF6DC')) for i in range(3)]
    bd=smooth([(-.62,-1.0),(-.55,-1.55),(-.15,-1.95),(.22,-2.30),(.52,-2.20),(.45,-1.55),(.30,-.95),(-.20,-.70)]);ob(c,bd,g,.04);c.save();c.clipPath(bd,doAntiAlias=True);c.drawPath(smooth([(.25,-2.2),(.60,-2.1),(.55,-1.4),(.35,-.8),(.0,-.75),(.15,-1.4)]),Pt('E8E89A'));[c.drawLine(-.55+.13*i,-1.5-.12*i,-.42+.13*i,-1.25-.12*i,Pt(d,1,.07)) for i in range(4)];c.restore();c.drawPath(bd,Pt(LN,1,.04))
    for q in(0,1):ax,ay=.34+.06*q,-1.62+.05*q;ex,ey=ax+.24+.05*math.sin(t*14+q)*(nerv>0),ay+.06-.14*arms;c.drawLine(ax,ay,ex,ey,Pt(LN,1,.13));c.drawLine(ax,ay,ex,ey,Pt(d if not q else g,1,.085));[c.drawLine(ex,ey,ex+.07,ey-.03+.06*i,Pt(LN,1,.03)) for i in range(2)]
    hy=.03*math.sin(t*4);m=mouth;jw=smooth([(.20,-2.18+hy),(.55,-2.12+hy),(1.10,-2.08+hy+.10*m),(1.28,-2.0+hy+.34*m),(1.05,-1.86+hy+.34*m),(.50,-1.90+hy+.14*m),(.20,-2.0+hy)]);ob(c,jw,d,.04);c.drawPath(smooth([(.45,-2.2+hy),(1.20,-2.2+hy),(1.20,-2.04+hy+.30*m),(.55,-2.0+hy+.12*m)]),Pt('3A0838')) if m>.05 else None;c.drawOval(skia.Rect.MakeXYWH(.62,-2.12+hy+.14*m,.46,.13),Pt('F0668E')) if m>.25 else None
    hd=smooth([(.02,-2.15+hy),(.02,-2.62+hy),(.36,-2.82+hy),(.66,-2.66+hy),(1.10,-2.56+hy),(1.38,-2.40+hy),(1.36,-2.16+hy),(.80,-2.14+hy),(.35,-2.10+hy)]);ob(c,hd,g,.04);[(lambda p:(c.drawPath(p,Pt('FFF6DC')),c.drawPath(p,Pt(LN,1,.014))))((lambda p,gx:(p.moveTo(gx,-2.15+hy),p.lineTo(gx+.10,-2.15+hy),p.lineTo(gx+.05,-2.02+hy),p.close(),p)[-1])(skia.Path(),.56+.115*i)) for i in range(7)]
    c.drawCircle(1.22,-2.44+hy,.026,Pt(LN));c.drawCircle(.52,-2.56+hy,.115,Pt('FFFBE0'));c.drawCircle(.52,-2.56+hy,.115,Pt(LN,1,.028));c.drawCircle(.55+.05*look,-2.55+hy,.050,Pt(LN));c.drawLine(.36,-2.74+hy+.02*ang,.68,-2.70+hy+.10*ang-.06,Pt(LN,1,.06));[c.drawPath((lambda p,i:(p.moveTo(-.02-.16*i,-2.55+.30*i),p.lineTo(-.20-.16*i,-2.56+.28*i),p.lineTo(-.10-.16*i,-2.38+.30*i),p.close(),p)[-1])(skia.Path(),i),Pt('F2A03A')) for i in range(4)]
def veil(c,P,t=0):   # the bride's dress and veil, over the puppet
    k=P.k;q=P.P((0,.42));X,Y=q.x(),q.y();b=P.P((0,.0));p=skia.Path();p.moveTo(X-.07*k,Y);p.cubicTo(X-.12*k,Y+.16*k,X-.28*k,Y+.30*k,X-.32*k,b.y()+.01*k);n=6
    for i in range(n):x0=X-.32*k+.64*k*i/n;p.quadTo(x0+.053*k,b.y()+.045*k,x0+.64*k/n,b.y()+.01*k)
    p.cubicTo(X+.28*k,Y+.30*k,X+.12*k,Y+.16*k,X+.07*k,Y);p.close();c.drawPath(p,Pt('FFFFFF'));c.save();c.clipPath(p,doAntiAlias=True);[c.drawLine(X+a*k*.3,Y,X+a*k,b.y(),Pt('CFC8EA',1,.012*k)) for a in(-.2,-.07,.07,.2)];c.restore();c.drawPath(p,Pt(LN,1,.0085*k))
def flow(c,P,h):q=P.P(h);X,Y=q.x(),q.y();k=P.k;c.drawLine(X,Y,X,Y+.10*k,Pt(LN,1,.05*k));c.drawLine(X,Y,X,Y+.10*k,Pt('5FA83A',1,.032*k));[(c.drawCircle(X+a*k,Y-b*k,.034*k,Pt(cc)),c.drawCircle(X+a*k,Y-b*k,.034*k,Pt(LN,1,.007*k))) for a,b,cc in((-.05,.02,'F0668E'),(.05,.02,'F0668E'),(0,.065,'F6C445'),(0,.0,'FF9AD8'))]
def bub(c,t,n=26):
    r=np.random.default_rng(6)
    for i in range(n):x=r.uniform(0,W)+30*math.sin(t*3+i);y=H*(1.05-((r.random()+t*r.uniform(.25,.5))%1.1));s=r.uniform(8,34);c.drawCircle(x,y,s,Pt('E8FAFF',.28));c.drawCircle(x,y,s,Pt('FFFFFF',.9,s*.12));c.drawCircle(x-s*.35,y-s*.35,s*.16,Pt('FFFFFF'))
def legsX(t,a=1.):return dict(lft=(.035,0),rft=(-.045,0),lfr=0,bob=-.02+.018*abs(math.sin(t*13))*a,hx=.012*math.sin(t*13)*a,tilt=4*math.sin(t*13)*a)   # crossed, and dancing
NEED=dict(lh=(-.045,.33),rh=(.045,.33),lk='fist',rk='fist',ltop=1,rtop=1)
def wob_(t):return dict(**legsX(t),**NEED)
# ------------------------------------------------ shots.  the landing first
def a1(c,t,x):x.put(ink,(0,1.2,.015),1.2,turn=K([(0,.1),(.55,-.5),(1.05,.5)],t),lid=1.,eye=1.08,brow=1.2,mouth='wob',look=(K([(0,0),(.55,-.6),(1.05,.6)],t),0),sweat=((-.8,.35),(.82,.5)),**wob_(t))
shot('a1',1.86,P_('dH'),lambda t:(lambda u:Cam(lerp((0,.05,.98),(0,-2.6,1.45),u),lerp((0,1.2,.98),(0,4.,1.02),u),lerp(27,21,u),lerp(-6,0,u)))(ease((t-.20)/1.1)),a1);VO+=[('n1','a1',.0)]
def a2(c,t,x):x.put(ink,(0,1.2,.015),1.2,turn=.05,lid=1.,eye=1.1,brow=1.3,mouth=say_('i1',.04,t,-.4,'wob'),sweat=((-.8,.35),(.82,.5)),**wob_(t))
shot('a2',1.72,P_('dH'),lambda t:Cam((.9*math.sin(-.6+.7*t),1.2-1.65*math.cos(-.6+.7*t),1.0),(0,1.25,.90),27,7*math.sin(t*3)),a2);VO+=[('i1','a2',.04)]
def a3(c,t,x):pass
shot('a3',2.28,P_('dH'),lambda t:(lambda u:Cam((.35*math.sin(u*6.28*1.2),-2.5+9.6*u,1.35+.2*math.sin(u*8)),(-.5*math.sin(u*6.28*1.2+.4),3.+10.5*u,1.15),21,16*math.sin(u*6.28*1.2)))(ease(t/2.3)),lambda c,t,x:(streaks(c,t,90,18,'FFFFFF',.22,4,6)),shake=lambda t:.003);VO+=[('n2','a3',.02)]
def grab(i,hk):   # his hand on a door, and the door going
    def f(c,t,x):
        op=K([(0,0),(.26,-96)],t,.16) if 1 else 0;p=(1.0,2.1,.0)
        x.put(ink,(.70,1.66,.015),1.2,turn=.55,lid=.95,brow=.9,mouth='wob',**{**legsX(t,.6),**dict(rh=(.30,.66),rk='fist',re=-1,lh=(-.045,.33),lk='fist',ltop=1)})
    return f
# the worlds, each with a door standing in it
def peek(x,c,t,p,col,op,t0=.0,out=0.,h=1.2,**k):   # the door opens and he looks out
    def ins():x.put(ink,(p[0]+.02+out,p[1]+.05,p[2]),h,shadow=0,**k)
    return doorway(x,c,p,col,op,ins)
def b1(c,t,x):   # the sea
    p=(-.15,1.6,.05);op=K([(0,8),(.10,118)],t,.2);peek(x,c,t,p,DCOL[0],op,turn=.1,lid=1.,eye=1.15,brow=1.2,mouth=(.6,1.,0) if t<1.5 else 'dot',look=(K([(0,0),(.9,.7)],t),.1),lh=(-.17,.42),rh=(.17,.42),sway=.6*math.sin(t*3),tilt=3*math.sin(t*4))
    sx=lerp(4.6,1.35,ease((t-.35)/1.1)).item();x.prop((sx,1.2,1.15+.05*math.sin(t*3)),lambda c:(c.scale(-1,1),shark(c,t,K([(0,.1),(1.35,.55)],t),(0,0))));bub(c,t)
    for i in range(7):a=i*.9;X,Y,k,_=x.at((-1.6+.5*i+.4*t,3.2+.4*(i%3),1.5+.35*math.sin(i*2+t)));z=.16*k;f_=skia.Path();f_.moveTo(X+z,Y);f_.quadTo(X,Y-z*.7,X-z*.8,Y);f_.lineTo(X-z*1.35,Y-z*.45);f_.lineTo(X-z*1.35,Y+z*.45);f_.lineTo(X-z*.8,Y);f_.quadTo(X,Y+z*.7,X+z,Y);f_.close();c.drawPath(f_,Pt(('F6A03A','F0507A','F6D04A')[i%3]));c.drawPath(f_,Pt(LN,1,max(2,z*.1)));c.drawCircle(X+z*.5,Y-z*.1,z*.11,Pt(LN))
shot('b1',1.98,P_('wS'),lambda t:(lambda u:Cam(lerp((-.15,-.3,1.15),(.75,-2.9,1.25),u),lerp((-.15,1.6,1.05),(.55,1.6,1.15),u),lerp(25,25,u),lerp(-10,4,u)+3*math.sin(t*2)))(ease((t-.05)/1.2)),b1);VO+=[('n3','b1',.04)]
def b2(c,t,x):   # nose to nose
    op=K([(0,118),(.52,0)],t,.14);p=(-.15,1.6,.05);peek(x,c,t,p,DCOL[0],op,turn=.45,lid=.95,brow=.9,mouth=say_('i2',.10,t,0,'flat'),look=(.6,0),lh=(-.17,.42),rh=(.17,.42),tilt=0);x.prop((1.28-.12*ease(t/.4),1.2,1.10),lambda c:(c.scale(-1,1),shark(c,t,.25+.3*(t>.55),(.0,0),0,t<.5)));bub(c,t)
    if t>.52:words(c,'SLAM!',360,560,200,'FFE65A',K([(0,0),(.52,1)],t,.13))
shot('b2',.98,P_('wS'),lambda t:Cam((.5,-1.0,1.15),(.42,1.6,1.10),27,4-6*t),b2,shake=lambda t:.03*math.exp(-max(0,t-.52)*9)*(t>.52));VO+=[('i2','b2',.10)]
def b3(c,t,x):   # space
    p=(.1,2.2,-.02);op=K([(0,8),(.10,118)],t,.2);d=max(0,t-.55);fl=.9*ease(d/1.0)
    def me():x.put(ink,(p[0]+.05+.5*fl,p[1]-.3*fl,p[2]+.65*fl+.05*math.sin(t*3)),1.2,shadow=0,turn2=-34*fl+8*math.sin(t*2)*fl,turn=.1,lid=1.,eye=1.15,brow=1.3,mouth='dot' if t<.6 else 'wob',lh=(-.17,.42) if t<.5 else (-.32,.70),rh=(.17,.42) if t<.5 else (.30,.60),lk='open',rk='open',lft=(-.05-.06*fl,.05*fl),rft=(.05+.08*fl,.10*fl),sway=-.6*fl,sweat=())
    doorway(x,c,p,DCOL[1],op,'F0A6B8' if 1 else None);X,Y,k,_=x.at((p[0],p[1],1.0));c.drawCircle(X,Y,.9*k,Pt('FFD8E0',.25,0,.3*k));me() if t>.13 else None
    A_=x.at((1.5,3.2,.15+.18*abs(math.sin(t*2.2))));astro(c,A_[0],A_[1],1.9*A_[2],t,rk=(.30,-.86+.05*math.sin(t*12)))
shot('b3',1.95,P_('wO'),lambda t:(lambda u:Cam(lerp((.1,.3,1.1),(-.75,-2.6,1.0),u),lerp((.1,2.2,1.05),(.55,2.4,1.45),u),25,lerp(12,-7,u)+4*math.sin(t*1.6)))(ease((t-.05)/1.3)),b3);VO+=[('n4','b3',.0)]
def b4(c,t,x):
    p=(.1,2.2,-.02);op=K([(0,118),(.92,0)],t,.14);doorway(x,c,p,DCOL[1],op,'F0A6B8');u=inq((t-.55)/.38)
    if t<.93:x.put(ink,lerp((.72,1.85,.72),(.10,2.25,.02),u),lerp(1.2,1.2,u).item(),shadow=0,turn2=-40+40*u+500*u*(1-u),turn=.1,lid=1.,brow=1.1,mouth=say_('i3',.02,t,0,'wob'),lh=(-.32,.62+.12*math.sin(t*26)),rh=(.32,.62-.12*math.sin(t*26)),lk='open',rk='open',lft=(-.10,.08),rft=(.12,.12),sway=-.6)
    A_=x.at((1.5,3.2,.15));astro(c,A_[0],A_[1],1.9*A_[2],t,rk=(.30,-.86+.05*math.sin(t*12)),sad=t>.95)
    if t>.92:words(c,'SLAM!',380,620,180,'FFE65A',K([(0,0),(.92,1)],t,.13))
shot('b4',1.28,P_('wO'),lambda t:Cam((.2,-1.3,1.15),(.62,2.3,1.15),25,-6+8*t),b4,shake=lambda t:.03*math.exp(-max(0,t-.92)*9)*(t>.92));VO+=[('i3','b4',.02)]
def crowdw(c,t,x,turned=1):
    L=[Pup(age='man',hair=h,hairc=hc,eye=e,top='blazer',topc=tc,tie=ti,legc='2A2140',ears=1) if g else Pup(age='woman',hair=h,hairc=hc,eye=e,top='cardi',topc=tc,legc='2A2140',lash=1) for g,h,hc,e,tc,ti in((1,'neat','3A2A2A','3E8A6A','5A6AC0','F0668E'),(0,'bob','8A3A5A','E08A1E','F2B632',None),(1,'curls','C8562E','5A7AD8','3FA06A','F6C445'),(0,'bun','E4DEF0','2E8FE0','9A66CC',None),(0,'afro','3A2230','E08A1E','F0507A',None),(1,'messy','F2A93C','3FA06A','8A5A3A','3E86D8'))]
    for i,P in enumerate(L[::-1]):
        q=-1 if i%2 else 1;y=5.9-1.55*(i//2+1)+.05;x.put(P,(q*(1.72+.22*(i%3)),y,.0),1.68,turn=-q*.35 if turned else q*.1,lid=(1.,.7,1.)[i%3],brow=(1.1,-.3,.8)[i%3],mouth=('dot','flat',(.5,.9,-.2))[i%3],look=(-q*.4,0),shadow=0,bob=.006*math.sin(t*5+i))
def b5(c,t,x):   # somebody's wedding
    x.put(vic,(-.1,11.2,.32),1.74,turn=0,lid=.8,mouth='smile',lh=(-.06,.50),rh=(.06,.50),lk='flat',rk='flat',ltop=1,rtop=1);x.put(bride,(.75,9.4,0),1.66,turn=-.3,lid=1.,mouth='flat');veil(c,bride)
    crowdw(c,t,x);p=(0,.35,0);op=K([(0,8),(.10,118)],t,.2);peek(x,c,t,p,DCOL[2],op,turn=0,lid=1.,eye=1.12,brow=1.2,mouth='dot' if t>.3 else 'wob',look=(K([(0,0),(.7,-.7),(1.15,.7)],t),0),**wob_(t))
shot('b5',2.02,P_('wC'),lambda t:(lambda u:Cam(lerp((.05,-1.6,1.15),(.9,-3.4,2.1),u),lerp((0,.5,1.0),(0,4.5,1.35),u),lerp(27,23,u),lerp(8,-3,u)))(ease((t-.45)/1.1)),b5);VO+=[('n5','b5',.0)]
def b6(c,t,x):   # and you're late
    x.put(vic,(-1.0,11.3,.32),1.74,turn=.2,lid=.8,mouth='smile',lh=(-.06,.50),rh=(.06,.50),lk='flat',rk='flat',ltop=1,rtop=1);rn=t>.62;b=abs(math.sin(t*9))*.02*(t>.1);x.put(bride,(0,9.2-.9*ease((t-.5)/.5),0),1.66,turn=0,lid=.75,ang=16,angl=16,brow=-.5,mouth=St([(0,'flat'),(.62,(.9,1.25,-.5))],t),lh=(-.17,.44),lk='fist',rh=K([(0,(.14,.50)),(.50,(.30,.74))],t,.12),rk='fist' if t<.5 else 'point',re=-1,bob=b,tilt=3*math.sin(t*7),lean=0);veil(c,bride);flow(c,bride,(-.17,.46));bride.hand((-.17,.44),(0,1),'fist',1)
shot('b6',1.56,P_('wC'),lambda t:Cam(lerp((.15,5.6,1.35),(.0,6.95,1.38),ease(t/.8)),(0,9.2,lerp(1.2,1.34,t).item()),27,K([(0,-5),(.5,6)],t,.2)),b6,shake=lambda t:.014*(t>.62));VO+=[('n6','b6',.04)]
def b7(c,t,x):   # wrong room
    crowdw(c,t,x);p=(0,.35,0);op=K([(0,118),(1.55,0)],t,.16);u=ease((t-.15)/1.0);bo=K([(0,(0,0)),(.25,(0,-1))],t);peek(x,c,t,p,DCOL[2],op,turn=.05,lid=.6,brow=1.1,mouth=say_('i4',.04,t,.4,'smile'),look=(0,0),lean=0,**{**legsX(t,.7),**dict(tilt=K([(0,0),(.9,8)],t),lh=(-.045,.33),lk='fist',ltop=1,rh=(.28,.70+.04*math.sin(t*14)),rk='open')});
    if t>1.52:words(c,'click.',640,640,90,'FFFFFF',K([(0,0),(1.53,1)],t,.13))
shot('b7',2.14,P_('wC'),lambda t:Cam(lerp((.45,-1.35,1.1),(.1,-1.85,1.2),ease(t/1.8)),(0,.6,1.02),26,lerp(-4,2,t/2)),b7);VO+=[('i4','b7',.04)]
def b8(c,t,x):   # a bit early
    p=(-.25,1.4,.05);op=K([(0,8),(.10,118)],t,.2);g=ease((t-1.1)/1.9);X0=lerp(7.5,2.05,g).item();st=(t>1.1)*(t<3.1)
    x.prop((X0,3.6,.0),lambda c:(c.scale(-1,1),rex(c,t*1.0,.12+.2*abs(math.sin(t*3)),1 if st else None,0)));peek(x,c,t,p,DCOL[3],op,turn=K([(0,-.3),(1.5,.5)],t),lid=1.,eye=K([(0,1.05),(1.9,1.25)],t),brow=1.1,mouth=St([(0,'smile'),(1.35,'dot')],t),look=(K([(0,-.3),(1.5,.8)],t),K([(0,0),(2.,.8)],t)),**wob_(t if t<1.6 else 1.6))
    for i in range(3):   # something flaps past
        X,Y,k,_=x.at((-5+4.2*t+1.4*i,9,5.2+.5*math.sin(t*2+i)));w_=.9*k*(.5+.5*abs(math.sin(t*7+i)));p2=skia.Path();p2.moveTo(X-w_,Y-.25*k*math.sin(t*7+i));p2.quadTo(X-w_*.3,Y-.1*k,X,Y+.1*k);p2.quadTo(X+w_*.3,Y-.1*k,X+w_,Y-.25*k*math.sin(t*7+i));p2.quadTo(X+w_*.3,Y+.15*k,X,Y+.22*k);p2.quadTo(X-w_*.3,Y+.15*k,X-w_,Y-.25*k*math.sin(t*7+i));c.drawPath(p2,Pt('8A4A6A'));c.drawPath(p2,Pt(LN,1,max(2,.04*k)))
shot('b8',5.0,P_('wD'),lambda t:(lambda u,v:Cam(lerp(lerp((-.25,-1.3,1.1),(.3,-3.2,1.2),u),(.1,-3.0,.75),v),lerp(lerp((-.25,1.5,1.0),(.3,1.8,1.5),u),(.9,2.6,1.75),v),lerp(25,22,u),lerp(9,-3,u)-5*v))(ease((t-.05)/1.0),ease((t-2.)/1.6)),b8,shake=lambda t:.035*max(0,math.cos(t*11))**6*(1.1<t<3.1));VO+=[('n7','b8',.02),('n8','b8',2.56)]
def b9(c,t,x):   # nice lizard
    p=(-.25,1.4,.05);op=K([(0,118),(1.52,0)],t,.10);x.prop((1.62-.25*ease(t/1.),2.2,.0),lambda c:(c.scale(-1.08,1.08),c.translate(0,.20),rex(c,t,.10+.75*ease((t-1.0)/.3),None,.3)));peek(x,c,t,p,DCOL[3],op,turn=.45,lid=1.,eye=1.2,brow=1.5,mouth=say_('i5',.06,t,.3,'wob'),look=(.6,.8),lh=(-.15,.52),rh=K([(0,(.15,.52)),(.2,(.20,.66))],t),lk='fist',rk='open',ltop=1,tilt=2*math.sin(t*34),sweat=((-.8,.35),(.82,.5)))
    if t>1.52:words(c,'SLAM!',400,520,220,'FFE65A',K([(0,0),(1.52,1)],t,.12))
shot('b9',1.95,P_('wD'),lambda t:Cam(lerp((.25,-2.35,1.0),(.05,-1.9,1.12),ease(t/1.3)),(.30,1.6,lerp(1.35,1.45,t/2).item()),25,lerp(6,-5,t/1.9)),b9,shake=lambda t:.05*math.exp(-max(0,t-1.52)*9)*(t>1.52)+.006*(1.<t<1.5));VO+=[('i5','b9',.06)]
# door five: the landing, and the landing, and the landing
def b10(c,t,x):
    z=1.02+.55*ease(t/3.0);q_=.43;cols=('8A5AD8','F0668E','3E86D8','F2B632','3FA06A','E2463E')
    def pic(d):   # a landing with a door in it, and in the door, a landing with a door in it
        c.drawRect(skia.Rect.MakeXYWH(-2600,-2600,5200,5200),Pt('F0A6B8'));[c.drawRect(skia.Rect.MakeXYWH(-2550+150*i,-2600,62,5200),Pt('F6BECB')) for i in range(34)];c.drawRect(skia.Rect.MakeXYWH(-2600,250,5200,180),Pt('F8EFE0'));c.drawRect(skia.Rect.MakeXYWH(-2600,430,5200,2600),Pt('B07038'));[c.drawLine(-2600,470+90*i*(1+.12*i),2600,470+90*i*(1+.12*i),Pt('8A5028',.8,7)) for i in range(12)];p=skia.Path();p.moveTo(-240,430);p.lineTo(240,430);p.lineTo(900,2200);p.lineTo(-900,2200);p.close();c.drawPath(p,Pt('3E5AB0'));[c.drawLine(k*215,430,k*810,2200,Pt('F6C445',1,26)) for k in(-1,1)];c.drawLine(-2600,250,2600,250,Pt('FFFFFF',1,26));c.drawLine(-2600,430,2600,430,Pt(LN,1,8))
        rr(c,-372,-760,744,1196,8,'FFF6E6',17,0);R_=skia.Rect.MakeXYWH(-300,-690,600,1120);c.save();c.clipRect(R_,doAntiAlias=True)
        if d<5:c.save();c.translate(0,-55);c.rotate(5*math.sin(t*1.3));c.scale(q_,q_);pic(d+1);c.restore()
        else:c.drawRect(R_,Pt('FFF6C8'))
        c.restore();c.drawRect(R_,Pt(LN,1,15));poly(c,[(-300,-690),(-300,430),(-560,600),(-560,-830)],cols[d%6],15);[poly(c,[(-345,a),(-345,b),(-515,b+(.42*(b+130)/5)*.9),(-515,a+(.42*(a+130)/5)*.9)],mix(cols[d%6],'14066A',.14),9) for a,b in((-580,-200),(-60,330))];c.drawCircle(-520,-40,30,Pt('F6C445'));c.drawCircle(-520,-40,30,Pt(LN,1,11))
        P=(ink,ink2)[d%2];P.rt=0.;tt=t-.15*d;bk=tt<1.55;P.draw(c,-70,660,1000,turn=.12 if bk else .22,back=1 if bk else 0,shadow=0,lid=1.,eye=1.15,brow=1.3,mouth='dot',lh=(-.27,.52),lk='fist',rh=(.045,.33) if not bk else (.17,.42),rk='fist',rtop=0 if bk else 1,bob=.012*math.sin(t*13+d),tilt=3*math.sin(t*6.5-d*.4),look=(-.1,-.1))
    c.save();c.translate(540,1010);c.scale(z,z);c.rotate(4*math.sin(t*1.1));pic(0);c.restore()
shot('b10',3.18,None,lambda t:Cam((0,0,1),(0,5,1),25,0),b10,hh=0.,bg='F0A6B8');VO+=[('n9','b10',.04)]
# ------------------------------------------------ everybody out
DYS=[-1.4+1.75*i for i in range(8)];WX=1.27
def wdoor(x,c,i,q,op,col,glow='BFF0FF',who=None):   # a door in the landing wall, swinging open into the hall
    y=DYS[i];X=q*WX;h=2.08;w=.43;a=math.radians(op);pp=quad(x,[(X,y-w,.0),(X,y+w,.0),(X,y+w,h),(X,y-w,h)]);p=poly(c,pp,glow,0);who() if who else None
    D=lambda u,v:(X-q*2*w*u*math.sin(a),y+w-2*w*u*math.cos(a),v);k=x.at((X,y,1))[2];poly(c,quad(x,[D(0,0),D(1,0),D(1,h),D(0,h)]),col,max(3,.018*k));[poly(c,quad(x,[D(u0,v0),D(u0+.32,v0),D(u0+.32,v1),D(u0,v1)]),mix(col,'14066A',.14),max(2,.012*k)) for u0 in(.12,.56) for v0,v1 in((.2,.92),(1.08,1.92))]
COLW=lambda i,q:('E2463E','F2B632','3E86D8','8A5AD8','3FA06A','F0668E','E8783A','2F9AA8')[(i*3+(q>0)*4)%8]
def c1(c,t,x):   # here is the problem
    x.put(ink,(0,2.2,.015),1.2,turn=K([(0,0),(.85,.8),(1.15,-.8)],t),lid=1.,eye=1.05,brow=K([(0,.3),(.8,1.3)],t),mouth='wob',look=(K([(0,0),(.85,.5),(1.15,-.5)],t),0),**wob_(t))
shot('c1',1.85,P_('dH'),lambda t:Cam(lerp((0,-.1,1.1),(0,-.9,1.3),ease(t/1.4)),(0,2.6,1.05),25,lerp(0,7,ease(t/1.4))),c1);VO+=[('n10','c1',.04)]
def c2(c,t,x):
    o=lambda i:K([(0,0),(.25+.42*i,100)],t,.18) if t>.25+.42*i else 0;d=lambda i:cl((t-.35-.42*i)/.45)
    wdoor(x,c,6,1,o(3),COLW(6,1),'F2A05A');wdoor(x,c,5,-1,o(2),COLW(5,-1),'FFF0D8')
    if d(3)>0:x.prop((1.15-.65*d(3),DYS[6],.02),lambda c:(c.scale(-1,1),rex(c,t,.5,1)))
    if d(2)>0:x.put(bride,(-1.15+.55*d(2),DYS[5],.02),1.66,turn=.3,lid=.7,ang=16,brow=-.5,mouth=(.8,1.2,-.5),lh=(-.17,.44),lk='fist',rh=(.28,.72),rk='fist');veil(c,bride) if d(2)>0 else None
    wdoor(x,c,4,1,o(1),COLW(4,1),'1A1050');wdoor(x,c,3,-1,o(0),COLW(3,-1),'4AB0E8')
    if d(1)>0:A_=x.at((1.15-.45*d(1),DYS[4],.02));astro(c,A_[0],A_[1],1.9*A_[2],t,run=1)
    if d(0)>0:x.prop((-1.2+.62*d(0),DYS[3],.95),lambda c:(c.scale(.82,.82),shark(c,t,.6,(0,0),1)));X,Y,k,_=x.at((-1.0,DYS[3],.1));[c.drawCircle(X+k*(.2+.3*i)*d(0),Y-.1*k*math.sin(i*2+t*9),.13*k,Pt('8AD8F8',.9)) for i in range(5)]
    x.put(ink,(.18,.55,.015),1.2,turn=0,lid=1.,eye=K([(0,1.),(.4,1.2)],t),brow=1.4,mouth=St([(0,'dot'),(1.3,'wob')],t),look=(0,0),**wob_(t))
shot('c2',2.75,P_('dH'),lambda t:Cam(lerp((.25,-.9,1.15),(-.25,-1.35,1.45),ease(t/2.4)),lerp((0,2.2,1.05),(0,4.0,1.30),ease(t/2.2)),24,lerp(-5,6,ease(t/2.4))),c2,shake=lambda t:.012*(t>.3));VO+=[('n11','c2',.02)]
def gang(c,t,x,y,gap=1.15,sd=1,faces=1):   # all of them, coming this way.  nearest drawn last
    b=lambda i:.06*abs(math.sin(t*13+i*1.7));x.prop((.15,y+3*gap,.02+b(3)),lambda c:rex(c,t,.75,1))
    x.put(bride,(-.55,y+2*gap,.02+b(2)),1.66,turn=.1,lid=.7,ang=16,brow=-.5,mouth=(.9,1.25,-.5),lh=(-.28,.80),lk='fist',rh=(.28,.62),rk='fist',lean=6*math.sin(t*13));veil(c,bride);flow(c,bride,(-.28,.82))
    A_=x.at((.62,y+1.1*gap,.02+b(1)));astro(c,A_[0],A_[1],1.85*A_[2],t,run=1,lk=(-.27,-.80),rk=(.27,-.56));x.prop((-.42,y+.55*gap,.95+b(0)),lambda c:(c.scale(.80,.80),shark(c,t,.75,(0,0),1)))
def d1(c,t,x):   # so you run
    y=8.6-5.*t;gang(c,t,x,y+1.5,1.1);a=t*17;f=math.sin(a);x.put(ink,(.05*math.sin(t*6),y,.02+.07*abs(math.cos(a))),1.2,turn=.05,lid=1.,eye=1.15,brow=1.4,mouth=(.95,1.2,-.3),lft=(-.05,.13*max(0,f)),rft=(.05,.13*max(0,-f)),lh=(-.22,.50+.14*f),rh=(.22,.50-.14*f),lk='fist',rk='fist',ltop=f>0,rtop=f<0,tilt=5*f,lean=3*f,sway=.5*math.sin(a),sweat=((-.85,.4),(.9,.55)));streaks(c,t,90,22,'FFFFFF',.5,5,8)
shot('d1',1.42,P_('dH'),lambda t:Cam((.22*math.sin(t*5),6.3-4.9*t,.72),(0,9.5-5*t,1.15),22,7*math.sin(t*5)),d1,shake=.012);VO+=[('n12','d1',.06)]
# in one door and out of another
def cross(L):   # L: (who, door from, door to, start, seconds)
    def f(c,t,x):
        ev=[];DO={}
        for who,(i0,q0),(i1,q1),t0,d in L:
            u=(t-t0)/d
            for (i,q),ta in(((i0,q0),t0-.10),((i1,q1),t0+d-.12)):DO.setdefault((i,q),[]).append(ta)
            if 0<u<1:p=lerp((q0*1.2,DYS[i0],.02),(q1*1.2,DYS[i1],.02),u);ev.append((p[1],who,p,1 if q1>q0 else -1))
        its=[(DYS[i],0,(i,q,ts)) for (i,q),ts in DO.items()]+[(y,1,(w,p,s)) for y,w,p,s in ev]
        for y,k,z in sorted(its,key=lambda q:(-q[0],q[1])):
            if k==0:i,q,ts=z;op=max([K([(0,0),(a,100),(a+.42,0)],t,.10) if t>a else 0 for a in ts]);wdoor(x,c,i,q,max(0,op),COLW(i,q),'3A2450') if op>1 else None
            else:
                w,p,s=z;b=.05*abs(math.sin(t*15))
                if w=='ink':g=gait(t*5.5/1.2,s,1,age='kid');g.update(lid=1.,brow=1.3,mouth=(.9,1.2,-.2),shadow=1);x.put(ink,(p[0],p[1],.02),1.2,**g)
                if w=='shark':x.prop((p[0],p[1],1.0+b),lambda c:(c.scale(s,1),shark(c,t,.7,(0,0),1)))
                if w=='astro':A_=x.at((p[0],p[1],.02+b));astro(c,A_[0],A_[1],1.85*A_[2],t,run=1,lk=(-.27,-.8),rk=(.27,-.56))
                if w=='bride':x.put(bride,(p[0],p[1],.02+b),1.66,turn=.5*s,lid=.7,ang=16,brow=-.5,mouth=(.9,1.2,-.5),lh=(-.28,.78),rh=(.28,.62),lk='fist',rk='fist',lean=8*s);veil(c,bride);flow(c,bride,(-.28,.80))
                if w=='rex':x.prop((p[0],p[1],.02+b),lambda c:(c.scale(s*.92,.92),rex(c,t,.7,1)))
                if w=='dad':g=gait(t*1.5/1.74,s,0,age='man');g.update(lid=.6,mouth='flat',lh=(s*.16,.52),rh=(s*.10,.50),lk='fist',rk='fist',look=(0,-.6));x.put(dad,(p[0],p[1],.02),1.74,**g);news(c,dad,.52,.11,.24)
    return f
shot('d2',3.72,P_('dH'),lambda t:Cam((.12*math.sin(t*2),-.55,1.5),(0,5,1.15),23,4*math.sin(t*2.2)),cross([('ink',(1,-1),(2,1),.08,.34),('shark',(1,-1),(2,1),.34,.40),('ink',(3,1),(2,-1),.72,.34),('bride',(3,1),(2,-1),.94,.38),('ink',(1,1),(3,-1),1.24,.38),('astro',(3,-1),(1,1),1.34,.40),('rex',(2,-1),(2,1),1.66,.46),('ink',(1,-1),(1,1),1.90,.30),('rex',(1,1),(1,-1),2.10,.42),('dad',(3,-1),(3,1),.5,2.7),('shark',(1,1),(2,-1),2.55,.40),('ink',(2,-1),(1,1),2.72,.34),('bride',(2,-1),(1,1),2.96,.40),('astro',(1,-1),(3,1),3.0,.5)]),shake=.006)
def d3(c,t,x):   # he is carrying the shark now
    y=7.4-5.2*t;gang(c,t,x,y+1.9,1.1) if t<.0 else None;b=lambda i:.06*abs(math.sin(t*13+i*1.7));x.prop((.25,y+3.1,.02+b(3)),lambda c:rex(c,t,.8,1));A_=x.at((.66,y+1.9,.02+b(1)));astro(c,A_[0],A_[1],1.85*A_[2],t,run=1,lk=(-.27,-.80),rk=(.27,-.56));x.put(bride,(-.6,y+1.4,.02+b(2)),1.66,turn=.2,lid=.7,ang=16,brow=-.5,mouth=(.9,1.25,-.5),lh=(-.28,.80),lk='fist',rh=(.28,.62),rk='fist',lean=6*math.sin(t*13));veil(c,bride);flow(c,bride,(-.28,.82))
    a=t*17;f=math.sin(a);x.prop((-.02,y-.02,1.62+.07*abs(math.cos(a))),lambda c:(c.rotate(5*f),c.scale(.72,.72),shark(c,t,.35,(0,0),0,1)));x.put(ink,(0,y,.02+.07*abs(math.cos(a))),1.2,turn=.05,lid=1.,eye=1.15,brow=1.4,mouth=(.95,1.2,-.3),lft=(-.05,.13*max(0,f)),rft=(.05,.13*max(0,-f)),lh=(-.19,1.0),rh=(.19,1.0),lk='flat',rk='flat',ltop=1,rtop=1,tilt=5*f,sway=.5*math.sin(a),sweat=((-.85,.3),));streaks(c,t,90,22,'FFFFFF',.5,5,8)
shot('d3',1.25,P_('dH'),lambda t:Cam((-.25+.4*t,5.0-5.1*t,.80),(0,8.2-5.1*t,1.22),22,lerp(9,-9,ease(t))),d3,shake=.012)
def e1(c,t,x):   # enough
    u=K([(0,0),(.10,1)],t);back_=[lambda:x.prop((.35,6.6,.02),lambda c:(c.scale(-1,1),rex(c,0,.3,None,.3,0,0,-1))),lambda:(x.put(bride,(-.10,5.0,.02),1.66,turn=.1,lid=1.,brow=1.,mouth='dot',lh=(-.20,.5),rh=(.2,.5)),veil(c,bride)),lambda:astro(c,*(lambda A_:(A_[0],A_[1],1.85*A_[2]))(x.at((.72,4.9,.02))),0),lambda:x.prop((-.62,4.35,.95),lambda c:(c.scale(.78,.78),shark(c,0,.15,(0,0),.001,1,1.2)))];[f() for f in back_]
    x.put(ink,(0,3.2,.015),1.2,turn=0,lid=1.,eye=1.2,brow=-.1 if t<1.9 else 1.,ang=14 if t<1.9 else 0,mouth=say_('i6',.06,t,-.5,'wob'),lh=(-.33,.66+.04*math.sin(t*28)),rh=(.33,.66-.04*math.sin(t*28)),lk='fist',rk='fist',lft=(.035,0),rft=(-.045,0),tilt=3*math.sin(t*34)*(t<1.9));lines(c,t,540,880,56,600,'FFFFFF',.7) if t<1.95 else None
shot('e1',2.35,P_('dH'),lambda t:Cam(lerp((.1,1.15,.95),(0,-.2,1.15),outq(t/.25)),(0,3.4,1.05),24,K([(0,-9),(.06,4)],t,.25)),e1,shake=lambda t:.016*(t<1.9));VO+=[('i6','e1',.06)]
def e2(c,t,x):   # a very small arm points
    p=(.0,0);x.prop((-.25,3.6,.02),lambda c:rex(c,t,.05,None,.6,1,K([(0,0),(.35,1.6)],t,.14),-1));x.put(ink,(-.62,2.6,.015),1.2,turn=K([(0,-.3),(.9,.5)],t),lid=1.,brow=.9,mouth=say_('i7',1.02,t,.5,'dot' if t<1. else 'smile'),look=(K([(0,-.2),(.9,.6)],t),K([(0,.8),(.9,.2)],t)),**{**wob_(t),'tilt':-4})
shot('e2',3.3,P_('dH'),lambda t:Cam(lerp((.55,-.35,1.15),(.30,-.05,1.35),ease(t/2.5)),(lerp(-.1,-.15,t)*1.,3.4,lerp(1.25,1.35,t/3).item()),24,lerp(4,-3,t/3)),e2);VO+=[('i7','e2',1.02)]
def e3(c,t,x):
    u=ease((t-.9)/.8);X,Y,k,_=x.at((0,12.95,1.0))
    for j in range(16):a=j*math.pi/8+t*.35;p=skia.Path();p.moveTo(X,Y);p.lineTo(X+1900*math.cos(a-.09),Y+1900*math.sin(a-.09));p.lineTo(X+1900*math.cos(a+.09),Y+1900*math.sin(a+.09));p.close();c.drawPath(p,Pt('FFF6C8',.42*u))
    c.drawCircle(X,Y,1.5*k,Pt('FFFDF0',.55*u,0,.5*k));[star(c,X+math.cos(a+t)*1.1*k,Y+math.sin(a*1.7+t)*1.3*k,(10+26*abs(math.sin(t*5+a*3)))*u) for a in np.arange(9)*.7]
shot('e3',5.25,P_('dK'),lambda t:(lambda u:Cam(lerp((0,4.2,1.45),(0,10.4,1.0),u),(0,13,lerp(1.1,.98,u).item()),lerp(20,26,u),lerp(-4,0,u)))(ease((t-.2)/4.)),e3);VO+=[('n13','e3',.02),('n14','e3',3.06)]
def e4(c,t,x):   # never been so happy
    y=3.6+2.0*t;u=(t*1.15)%1.;h=4*.75*u*(1-u);x.put(ink,(0,y,.02+h),1.2,turn=.15*math.sin(t*5),lid='happy',brow=.9,mouth=(.9,1.35,1.),lh=(-.33,.76),rh=(.33,.76),lk='open',rk='open',lft=(-.16,.10),rft=(.16,.05),tilt=8*math.sin(t*4),sway=-.8);r=np.random.default_rng(3)
    for i in range(22):X,Y,k,z=x.at((r.uniform(-1.2,1.2),r.uniform(1,9),(r.uniform(0,3.4)-t*.5)%3.3));(c.save(),c.translate(X,Y),c.rotate(t*90+i*40),c.drawOval(skia.Rect.MakeXYWH(-.05*k,-.025*k,.10*k,.05*k),Pt(('F0668E','FFB8D0','FFFFFF')[i%3])),c.restore()) if z>.5 else None
    for i in range(7):X,Y,k,_=x.at((r.uniform(-1.,1.),r.uniform(2,8),r.uniform(.8,2.6)+.2*math.sin(t*2+i)));star(c,X,Y,8+26*abs(math.sin(t*5+i*2)))
shot('e4',2.62,P_('dJ'),lambda t:Cam((.5*math.sin(t*1.6),6.3+2.0*t,.85),(0,3.6+2.0*t,1.10),24,7*math.sin(t*1.7)),e4,slow=.5,tint=(1.10,1.03,1.02));VO+=[('n15','e4',.02)]
def f1(c,t,x):   # occupied
    op=K([(0,6),(.34,122)],t,.22);SEAT=(0,1.18,.0)
    x.put(dad,(0,1.20,-.20),1.74,shadow=0,sit=.0,turn=0,lid=.7,mouth=say_('d1',1.28,t,0,'flat'),brow=K([(0,.1),(1.1,.9)],t),look=(0,K([(0,-.7),(1.1,0)],t)),lh=(-.17,.50),rh=(.17,.50),lk='fist',rk='fist');news(c,dad,.47+.0*t,.20,.26)
    if t<.95 and op<170:doorway(x,c,(0,-.25,0),'FFFFFF',op,None,.45,2.1)
shot('f1',3.0,P_('wT'),lambda t:(lambda u:Cam(lerp((0,-1.85,1.12),(0,-.95,1.10),u),(0,1.2,lerp(1.0,.92,u).item()),lerp(23,26,u),lerp(4,-2,u)))(ease((t-.3)/1.0)),f1);VO+=[('n16','f1',-.0 if 0 else .0)]
VO[-1]=('n16','e5',.0);VO.append(('d1','f1',1.28))
def e5(c,t,x):   # a hand on the handle
    u=ease(t/1.2);X,Y,k,_=x.at((0,12.95,1.0));c.drawCircle(X,Y,1.3*k,Pt('FFFDF0',.35,0,.5*k));x.put(ink,(-.42,12.25,.015),1.2,turn=.6,lid='happy' if t<1. else .9,brow=.9,mouth='smile',rh=(.30,.76),rk='fist',re=-1,lh=(-.045,.33),lk='fist',ltop=1,**legsX(t,.5))
shot('e5',1.62,P_('dK'),lambda t:Cam(lerp((.55,10.3,1.0),(.15,10.9,1.0),ease(t/1.4)),(-.10,13,.98),25,lerp(6,-2,t/1.6)),e5)
SH[-1],SH[-2]=SH[-2],SH[-1]
def g1(c,t,x):   # a queue
    L=[lambda:x.prop((.25,7.1,.02),lambda c:(c.scale(-1,1),c.rotate(1.5*math.sin(t*9)),rex(c,t*.5,.05,None,.4,1,0,-1))),lambda:(x.put(bride,(-.02,5.4,.02),1.66,turn=.05,lid=.7,brow=.9,mouth='wob',**{**wob_(t+.3)}),veil(c,bride)),lambda:astro(c,*(lambda A_:(A_[0]+8*math.sin(t*13),A_[1],1.85*A_[2]))(x.at((.72,4.6,.02))),t,sad=1,lk=(-.05,-.36),rk=(.05,-.36)),lambda:x.prop((-.62,4.0,.92),lambda c:(c.scale(.74,.74),c.rotate(3*math.sin(t*11)),shark(c,t*.4,.08,(0,-.5),.001,1,1.1)))];[f() for f in L]
    x.put(ink,(.1,2.9,.015),1.2,turn=K([(0,.0),(.12,-.1)],t),lid=K([(0,1.),(.95,.5)],t),brow=K([(0,1.),(.95,-.1)],t),mouth=St([(0,'dot'),(.95,'flat')],t),look=(0,0),**wob_(t))
shot('g1',2.35,P_('dH'),lambda t:Cam(lerp((.0,1.35,1.0),(0,-.85,1.55),ease((t-.05)/.8)),lerp((.1,3.0,.98),(0,4.6,1.15),ease((t-.05)/.8)),23,lerp(0,-4,ease(t))),g1);VO+=[('n17','g1',.10)]
live.SH=SH;live.VO=VO
if __name__=='__main__':main9(VO,'doors1')
