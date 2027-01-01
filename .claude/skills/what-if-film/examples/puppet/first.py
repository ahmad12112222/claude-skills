"""DAD NINJA, the first minute.   first.py - shot.frame,..  (sheet)   |   first.py run"""
import re
exec(open('lamp.py').read().split("def s1(c,t):")[0].replace("from puppet import *","from puppet import *",1))
CAST=os.environ.get('CAST','C')   # C: Dad = Miller, Mum = Dot (the user's choice)
CUE_=dict(A=dict(click=('dadA',.15,.87),since=('dadA',2.28,3.48),lamp=('dadA',4.63,5.43),wrap=('dadA',6.57,7.39),socks=('dadA',8.32,9.03),dog=('dadA',10.01,11.58),nocart=('dadA',12.50,13.68),martin=('mumA',.14,.74),long=('mumA',2.55,3.80),what=('mumA',4.71,5.78),good=('mumA',7.86,8.62)),
 B=dict(click=('dadB',.10,.80),since=('dadB',2.47,3.55),lamp=('dadB',4.96,5.79),wrap=('dadB',7.05,7.81),socks=('dadB',8.98,9.73),dog=('dadB',10.81,12.56),nocart=('dadB',13.69,14.96),martin=('mumB',.19,.96),long=('mumB',2.26,3.57),what=('mumB',4.41,5.37),good=('mumB',6.24,6.92)));CUE_['C']={k:CUE_['B' if CUE_['A'][k][0]=='mumA' else 'A'][k] for k in CUE_['A']};CUE=CUE_[CAST]
CL_={k:v[2]-v[1] for k,v in CUE.items()}
def cue(k,at,t,*a):f,x,y=CUE[k];return say(f,x,y,at,t,*a)
from gait import gait
def s2(c,t):mum.draw(c,900,1980,1720,turn=K([(0,-.1),(.10,.55)],t,.18),lid=bl(t,(.0,),K([(0,1.),(.30,.40)],t)),ang=K([(0,0),(.30,14)],t),brow=K([(0,.4),(.30,-.55)],t),look=(K([(0,0),(.10,.55)],t),0),mouth=cue('martin',.34,t,-.5,'flat'),tilt=K([(0,-3),(.10,2),(.34,5)],t),sway=K([(0,0),(.10,.4),(.24,0)],t,.2))
def s3(c,t):j=5*math.sin(t*50)*(t>.12);lampman(c,1000,1330,1080,t,j,lh=(-.128+K([(0,0),(.1,.022)],t),.418),rh=(.128-K([(0,0),(.1,.022)],t),.418));x,y=head_px(dad);[dad.fill(z,'8FD8F2') or dad.line(z,.6,'2E86B8') for z in [dad.path([dad.h(q,-.72-.9*max(0,(t-.35-o)%.7)+.24),dad.h(q+.085,-.72-.9*max(0,(t-.35-o)%.7)),dad.h(q,-.82-.9*max(0,(t-.35-o)%.7)),dad.h(q-.085,-.72-.9*max(0,(t-.35-o)%.7))],1,.8) for q,o in((.55,0),(-.5,.3)) if t>.35+o]]
def s4(c,t):
    u=t-.24;up=u>0;dad.draw(c,1130,1330,1010,lid=1. if u>.10 else .02,brow=K([(0,0),(.34,1.2)],t),mouth='flat',look=(K([(0,0),(.62,-.9)],t,.1),0),tilt=K([(0,0),(.26,-5),(.40,0)],t),hd=(0,K([(0,0),(.26,.012),(.42,0)],t)),**LAMP);hx,hy=head_px(dad)
    g=K([(0,(0,0)),(.24,(-.12,.17),.20),(.62,(-.44,-.40),.22)],t);sx,sy=hx+g[0]*1010,hy-45-g[1]*1010;rt=K([(0,0),(.24,-16),(.62,-8)],t);a=lambda q:((sx-740)/960+q*.20,(1330-sy)/960-.04)
    mum.draw(c,740,1330,960,turn=.6,lid=.35,ang=16,brow=-.6,mouth='flat',look=(.6,0),lean=K([(0,6),(.24,-4),(.62,-6)],t),lh=a(-1),rh=a(1) if t<.62 else a(1.),lk='fist',rk='fist',ltop=1,rtop=1,le=-1,re=1,sway=K([(0,0),(.26,-.35),(.42,.2),(.6,0)],t,.18));shade(c,sx,sy,1130,rt)
    for q,sg in(('l',-1),('r',1)):S=mum.S[q];e,hh=mum.ik(S,a(sg),mum.a['u'],mum.a['l'],sg);mum.hand(hh,(sg*-.3,1) if t<.62 else (-sg*.2,1),'fist',1 if q=='l' else -1)
DC=dict(turn=-.35)
def s5(c,t):dad.draw(c,960,2050,1720,turn=K([(0,0),(.62,-.25)],t),lid=bl(t,(.42,),1.),brow=K([(0,1.),(.30,.7),(.75,.3)],t),mouth=cue('click',.30,t,-.2,'flat'),look=(K([(0,-.9),(.16,.0),(.66,-.8)],t,.09),0),sweat=((-.62,.42),(.70,.30)),tilt=K([(0,0),(.66,-4)],t))
def s6(c,t):mum.draw(c,900,1980,1720,turn=.5,lid=bl(t,(1.36,),K([(0,.4),(.5,.75)],t)),ang=K([(0,12),(.5,-6)],t),brow=K([(0,-.4),(.5,.5)],t),look=(.5,0),mouth=cue('long',.05,t,-.2,'flat'),tilt=K([(0,4),(.5,-7),(1.1,-3)],t),rh=K([(0,(.20,.42)),(.08,(.285,.62)),(1.0,(.30,.58))],t,.2),rk='open',re=-1,ra=62,sway=K([(0,0),(.5,-.2),(.65,0)],t,.2))
def s7(c,t):dad.draw(c,960,2050,1720,turn=-.3,lid=K([(0,1.),(.12,.72)],t),brow=K([(0,.5),(.12,.9),(.55,.4)],t),mouth=cue('since',.07,t,.5,'smile'),look=(-.7,0),tilt=K([(0,-3),(.12,5),(.5,0)],t))
def s8(c,t):mum.draw(c,900,1980,1720,turn=.5,lid=K([(0,.75),(.08,1.)],t),brow=K([(0,.4),(.08,1.2)],t),look=(.5,0),mouth=cue('what',.07,t,-.5,'flat'),tilt=-4,lh=K([(0,(-.20,.42)),(.06,(-.29,.60))],t,.2),rh=K([(0,(.20,.42)),(.06,(.29,.60))],t,.2),lk='open',rk='open',le=1,re=-1,la=118,ra=62,hd=(0,K([(0,0),(.06,.012),(.2,0)],t)))
def s9(c,t):dad.draw(c,960,2050,1720,turn=K([(0,-.3),(.75,.05)],t),lid=St([(0,.8),(1.02,'happy')],t),brow=K([(0,.4),(.12,1.)],t),mouth=cue('lamp',.08,t,1.,'smile'),look=(K([(0,-.6),(.75,.1)],t),0),tilt=K([(0,0),(.15,-5),(.8,4)],t),blush=K([(0,0),(.9,.8)],t),bob=K([(0,0),(.12,.012),(.4,0)],t))
R3='../bld/r3/';CAM=dict(W=((.06,-4.05,1.22),(.04,1.2,.96),32),T=((.95,-1.75,1.32),(1.40,1.42,1.26),36),M=((.95,-2.55,1.36),(1.08,1.3,1.32),33),B=((.20,-1.35,1.00),(.10,1.6,.98),36),S=((-1.55,-1.9,1.02),(-1.75,1.5,.80),38),F=((.35,-2.7,.26),(-1.25,1.4,.62),30))
def at(cm,x,y,z=0.):   # a place in the room -> where it is on screen, and how many pixels a metre is there
    e,g,l=CAM[cm];e,g=V(*e),V(*g);f=(g-e)/np.linalg.norm(g-e);r=np.cross(f,V(0,0,1));r/=np.linalg.norm(r);u=np.cross(r,f);d=V(x,y,z)-e;q=d@f;k=l/36*1920/q;return 960+(d@r)*k,540-(d@u)*k,k
gran,len_,bee,nico,stan,pip,baby,nin=[Pup(**q) for q in(GRAN,LEN,BEE,NICO,STAN,PIP,BABY,NINJA)];kid4=Pup(**dict(INKU,age='small'));kidb=Pup(**dict(INKU,age='small',logo=None));HT=dict(dad=1.74,mum=1.66,gran=1.50,len_=1.72,bee=1.66,nico=1.06,stan=1.68,pip=1.0,baby=.62,kid4=1.04)
def put(c,cm,n,x,y,t=0,**k):
    P=globals()[n];X,Y,s=at(cm,x,y);se=sum(map(ord,n));k.setdefault('bob',0);k['bob']+=.0022*math.sin(t*3.1+se);k['tilt']=k.get('tilt',0)+1.0*math.sin(t*1.9+se);P.draw(c,X,Y,HT[n]*s,**k);return P
def Pt(col,a=1,st=0,blur=0):return skia.Paint(AntiAlias=True,Color=C(col,a),Style=skia.Paint.kStroke_Style if st else skia.Paint.kFill_Style,StrokeWidth=st,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur) if blur else None)
def rr(c,x,y,w,h,r,col,lw=4,sh=1):
    q=skia.Rect.MakeXYWH(x,y,w,h);c.drawRoundRect(q,r,r,Pt(col))
    if sh:c.save();c.clipRRect(skia.RRect.MakeRectXY(q,r,r),doAntiAlias=True);c.drawRoundRect(skia.Rect.MakeXYWH(x-w*.05,y-h*.10,w,h),r,r,Pt(mix(col,'14066A',.45),.6,min(w,h)*.22,min(w,h)*.09));c.restore()
    c.drawRoundRect(q,r,r,Pt(LN,1,lw))
def cot(c,X,Y,k,fr):   # the cot, back half then front half.  k = pixels a metre, Y = floor line of the front legs
    W2,lw=.50*k,max(2,.0085*k);dy=.17*k;y0=Y-(0 if fr else dy);sc=1 if fr else .93;w=W2*sc;hh=.80*k*sc
    if not fr:rr(c,X-W2*.96,Y-.52*k,W2*1.92,.16*k,.05*k,'F6C445',lw)
    n=9
    for i in range(n):x=X-w+2*w*(i+.5)/n;rr(c,x-.013*k,y0-hh*.92,.026*k,hh*.62,.01*k,'FBF7F2',lw*.8,0)
    for z in(.94,.36):rr(c,X-w,y0-hh*z,2*w,.055*k,.02*k,'FFFFFF',lw)
    for q in(-1,1):rr(c,X+q*w-.035*k,y0-hh*1.02,.07*k,hh*1.02,.025*k,'FFFFFF',lw)
def star(c,x,y,r,col='FFFFFF',a=1.):
    p=skia.Path()
    for i in range(8):q=i*math.pi/4;u=r if i%2==0 else r*.16;(p.moveTo if i==0 else p.lineTo)(x+u*math.sin(q),y-u*math.cos(q))
    p.close();c.drawPath(p,Pt(col,a))
def brick(c,x,y,s,col,rot_=0):
    c.save();c.translate(x,y);c.rotate(rot_);lw=max(1.5,s*.07)
    for i in(-1,1):rr(c,i*s*.5-s*.24,-s*.78,s*.48,s*.34,s*.10,mix(col,'FFFFFF',.12),lw,0)
    rr(c,-s,-s*.5,2*s,s,s*.12,col,lw);c.drawLine(-s*.72,-s*.20,-s*.20,-s*.20,Pt('FFFFFF',.7,s*.10));c.restore()
BC=('E2463E','2F7FE0','F6C445','3DAE5C','F2873A','F6F3FA')
def sock(c,x,y,s,rot_):
    c.save();c.translate(x,y);c.rotate(rot_);c.scale(s,s);p=skia.Path();p.moveTo(-26,-70);p.lineTo(26,-70);p.lineTo(28,4);p.quadTo(66,10,72,38);p.quadTo(74,66,40,66);p.lineTo(-6,62);p.quadTo(-32,56,-28,20);p.close();c.drawPath(p,Pt('F6F3FA'));c.save();c.clipPath(p,doAntiAlias=True);[c.drawRect(skia.Rect.MakeXYWH(-40,z,90,12),Pt('E2263C')) for z in(-62,-40)];c.drawCircle(58,54,26,Pt('E2263C'));c.drawPath(p,Pt('9C86D0',.6,16,7));c.restore();c.drawPath(p,Pt(LN,1,6));c.restore()
def roofs(c,t):   # the edge of a roof, night
    p=skia.Path();p.moveTo(-200,860);p.lineTo(2200,790);p.lineTo(2200,1300);p.lineTo(-200,1300);p.close();c.drawPath(p,Pt('3A2468'));c.save();c.clipPath(p,doAntiAlias=True)
    for r in range(5):
        for i in range(30):x=-200+i*92+46*(r%2);y=862+r*78-(x+200)*.029;c.drawRoundRect(skia.Rect.MakeXYWH(x,y-40,88,112),40,40,Pt(('4A2E80','52348C','442A78')[(i*7+r*3)%3]));c.drawRoundRect(skia.Rect.MakeXYWH(x,y-40,88,112),40,40,Pt('1E1250',1,5))
    c.restore();c.drawLine(-200,860,2200,790,Pt('8E74D8',1,10))
# ---------------------------------------------------------------- the cold open
def a1(c,t):
    roofs(c,t);u=min(1,t/.46);x=-260+1180*u;y=838-560*math.sin(math.pi*min(1,u*.5+.5))*(1-u)-0*u if u<1 else 838
    if u<1:   # from a far roof to this one, getting bigger all the way
        e=u*u*(3-2*u);H0=400+310*e;x=330+590*e;y=690+190*e-46*math.sin(math.pi*u);c.save();c.rotate(-14+16*u,x,y-H0*.5);nin.draw(c,x,y,H0,turn=.4,lid=.7,ang=12,shadow=0,lh=(-.30,.60),rh=(.32,.82),lk='fist',rk='fist',re=1,le=-1,lft=(-.17,.12),rft=(.15,.22),ln=-1,rn=1,sway=-.5,lean=12);c.restore()
    else:
        d=t-.46;q=back(d/.18,2.2);nin.draw(c,920,846,860,turn=K([(0,.4),(.42,-.25),(.80,.35)],d,.12),lid=.62,ang=12,lh=(-.10,.02+.03*(1-q)),rh=(.40,.62),lk='flat',rk='open',ra=30,la=-90,le=-1,re=1,lft=(-.17,0),rft=(.19,0),bob=-.15*q,ln=-1,rn=1,hd=(0,-.02*q),lean=6,sway=.3*math.sin(t*9)*.5+.35)
        for i in range(9):r=d/.5;a=-.2+i*.45;c.drawCircle(920+math.cos(a)*(150+260*min(1,r)**.6),842-abs(math.sin(a))*70*min(1,r)**.6,46*(1-min(1,r))+2,Pt('C9B4F0',.75*(1-min(1,r)),0,6)) if r<1 else 0
def a2(c,t):
    nin.draw(c,930,2060,1740,turn=.1,lid=K([(0,1.),(.14,.5)],t,.12),ang=K([(0,0),(.14,16)],t,.12),sway=.25+.12*math.sin(t*11));x,y=[*nin.P(nin.h(.62,.22))];g=max(0,1-abs(t-.42)/.20)
    if g>0:c.save();c.rotate(t*90,x,y);star(c,x,y,190*g);c.restore();c.drawCircle(x,y,60*g,Pt('FFFFFF',.5,0,22))
def a3(c,t):   # wind up like a pitcher, whip, and then the sock has the screen to itself
    roofs(c,t);X,Y,Hn=760,1120,1080;T=.40;pw=min(1,max(0,(t-.10)/.20));d=t-T
    rh=K([(0,(.10,.60)),(.06,(-.30,.92),.18),(T-.05,(.10,1.06),.05),(T,(.42,.66),.05),(T+.07,(.20,.24),.12)],t);ln=K([(0,0),(.06,-24,.20),(T-.05,10,.06),(T,30,.06)],t)
    nin.draw(c,X+K([(0,0),(T-.04,90,.12)],t),Y,Hn,side=1,turn=.55,lid=.62,ang=16,walk=1,lean=ln,bob=K([(0,0),(.08,.02),(T,-.07,.08)],t),lft=(-.14,0),lfr=K([(0,0),(T,-34)],t,.08),rft=K([(0,(.10,0)),(.06,(.16,.30),.16),(T-.05,(.34,0),.07)],t),rfr=K([(0,0),(.06,22),(T-.05,0)],t,.08),rh=rh,rk='fist' if t<T else 'open',re=-1 if t<T-.03 else 1,rtop=1,lh=K([(0,(.14,.56)),(.06,(.34,.78),.16),(T,(-.24,.52),.08)],t),lk='flat',sway=K([(0,.2),(.06,.7),(T,-1.0)],t,.12),shadow=1)
    if t<T:q=[*nin.P(rh)];sock(c,q[0]+6,q[1]+40,1.45,K([(0,10),(.06,-38),(T-.05,50)],t))
    if -.05<d<.12:   # the arm, too fast to see
        a=1-max(0,d)/.12;p=skia.Path();p.moveTo(X-210,Y-900);p.quadTo(X+260,Y-1330,X+560,Y-700);p.quadTo(X+270,Y-1130,X-210,Y-900);p.close();c.drawPath(p,Pt('FFFFFF',.85*a,0,3));p=skia.Path();p.moveTo(X-60,Y-985);p.quadTo(X+260,Y-1230,X+520,Y-740);p.quadTo(X+250,Y-1120,X-60,Y-985);p.close();c.drawPath(p,Pt('E2263C',.9*a))
    if d>=0:
        cx,cy=1130,500;u=min(1,d/.13);v=min(1,max(0,(d-.13)/.36));w=max(0,d-.49)/.16;sz=1.5+3.6*u**1.6+.9*v+30*w**2.4;x=X+560+(cx-X-560)*u;y=Y-640+(cy-Y+640)*u
        c.drawRect(skia.Rect.MakeXYWH(-200,-200,2400,1500),Pt('0C0430',.58*u));r=np.random.default_rng(int(t*25));
        for i in range(44):   # everything rushing past it
            a=r.uniform(0,6.283);r0=r.uniform(330,620)+w*300;L_=r.uniform(260,900);p=skia.Path();n=r.uniform(5,20);p.moveTo(x+math.cos(a)*r0,y+math.sin(a)*r0);p.lineTo(x+math.cos(a)*(r0+L_)-math.sin(a)*n,y+math.sin(a)*(r0+L_)+math.cos(a)*n);p.lineTo(x+math.cos(a)*(r0+L_)+math.sin(a)*n,y+math.sin(a)*(r0+L_)-math.cos(a)*n);p.close();c.drawPath(p,Pt(('FFFFFF','F7B8D0','FFE48A')[i%3],.85*u))
        c.drawCircle(x,y,70*sz,Pt('FF5A8A',.55,0,46));rot_=-60+900*u+150*v+500*w
        for k in(3,2,1):c.saveLayerAlpha(None,int(70/k));sock(c,x-34*k*(1-v*.5),y+22*k,sz*(1-.07*k),rot_-26*k*(1.3-v));c.restore()
        sock(c,x,y,sz,rot_)
        if d<.10:star(c,X+560,Y-640,420*(1-d/.10));c.drawRect(skia.Rect.MakeXYWH(-200,-200,2400,1500),Pt('FFFFFF',.75*(1-d/.06))) if d<.06 else 0
def bowl(c,x,y,s):p=skia.Path();p.addArc(skia.Rect.MakeXYWH(x-s,y-s*.9,2*s,s*1.8),0,180);p.close();c.drawOval(skia.Rect.MakeXYWH(x-s,y-s*.22,2*s,s*.44),Pt('FFF6DC'));[c.drawCircle(x-s*.6+s*.24*i,y-s*.04*(i%2),s*.10,Pt('E8A23A')) for i in range(6)];c.drawPath(p,Pt('2F9AD0'));c.drawPath(p,Pt(LN,1,s*.07));c.drawOval(skia.Rect.MakeXYWH(x-s,y-s*.22,2*s,s*.44),Pt(LN,1,s*.07))
def a4(c,t):
    X,Y,k=at('S',-1.62,1.05);z=K([(0,-.9),(.10,.0,.34),(1.16,-1.0,.16)],t)
    if z>-.95:
        c.save();c.translate(X+430,-150+z*640);c.scale(1,-1);nin.draw(c,0,0,1050,turn=-.25,lid=bl(t,(.62,),1.),shadow=0,lh=(-.16,.60),rh=(.035,.76),rk='point',lk='relax',ra=85,re=1,rtop=1,le=-1,sway=.3*math.sin(t*6),lft=(-.03,0),rft=(.05,0));c.restore()
    kid4.draw(c,X,Y-.24*k,1.04*k*1.05,sit=.02,shadow=0,turn=K([(0,0),(1.10,.55)],t,.14),lid=bl(t,(.30,),.62),mouth='dot' if (t*5)%1<.5 and t<1. else 'flat',lh=(-.09,.31),rh=K([(0,(.08,.34)),(.2,(.03,.47)),(.5,(.08,.34)),(.75,(.03,.47)),(1.0,(.08,.34))],t,.2),lk='grip',rk='fist',le=-1,re=1,ltop=1,rtop=1,sway=K([(0,0),(1.1,-.5),(1.28,0)],t));x,y=[*kid4.P((-.02,.29))];bowl(c,x,y,.115*k)
# ---------------------------------------------------------------- one day old
CX,CY=.15,.30
def lampW(c,cm,t,j=0,**k):
    X,Y,s=at(cm,1.40,1.42);lampman(c,X,Y,1.74*s,t,j,**k)
SITB=dict(sit=.17,spread=1.35,lh=(-.16,.17),rh=(.16,.17),lk='flat',rk='flat')
def cotW(c,cm,t,**k):X,Y,s=at(cm,CX,CY-.10);cot(c,X,Y,s,0);baby.draw(c,X,Y-.36*s,.66*s,shadow=0,**{**SITB,**k});cot(c,X,Y,s,1)
CL=dict(lh=(-.035,.50),rh=(.035,.50),lk='fist',rk='fist',le=-1,re=1,ltop=0)
def fam(c,t,cm='W',L={},lamp_=1,b={}):   # everyone in their places, furthest first
    D=dict(stan=(-.24,1.62,dict(turn=.2,lid=.7)),lamp=(1.40,1.42,0),gran=(.42,1.34,dict(turn=-.1,lid=.8)),mum=(-.66,1.06,dict(turn=.35,lid='happy',mouth=(.7,1.1,.8),**CL)),len_=(-1.42,.80,dict(turn=.4,lid='happy',mouth='smile')),bee=(-2.12,.66,dict(turn=.45,lid='happy',mouth=(.8,1.1,.8))),pip=(1.04,.44,dict(turn=-.5,lid=.8)),cot=(0,.30,0),nico=(-1.02,.16,dict(turn=.45,mouth=(.8,1.,.8))))
    for n,(x,y,k) in sorted(D.items(),key=lambda q:-q[1][1]):
        if n=='lamp':
            if L.get('dad'):put(c,cm,'dad',*L['dad'].pop('pos',(1.40,1.42)),t,**L['dad'])
            if lamp_:lampW(c,cm,t,L.get('j',0),**L.get('lamp',{}))
        elif n=='cot':cotW(c,cm,t,**{**dict(turn=.1),**b})
        else:q=dict(k);q.update(L.get(n,{}));x,y=q.pop('pos',(x,y));put(c,cm,n,x,y,t,**q)
CF=np.random.default_rng(4).uniform(0,1,(90,6))
def confetti(c,t):
    for x,y,v,r,k,z in CF:
        X=1920*x+40*math.sin(t*3+r*9);Y=-120+(y*1250+(260+260*v)*t)%1300-60;c.save();c.translate(X,Y);c.rotate(r*360+t*260*(v-.3));c.scale(1,.35+.65*abs(math.sin(t*6+r*7)));q=9+9*z;c.drawRoundRect(skia.Rect.MakeXYWH(-q,-q*.55,2*q,q*1.1),3,3,Pt(('F0668E','F6C445','2E9AC0','3DAE5C','8A5AD8','FFFFFF')[int(k*6)]));c.restore()
def b1(c,t):
    b1_(c,t);confetti(c,t)
def b1_(c,t):
    ta=.92;x=-3.55+(3.55-1.02)*min(1,t/ta);d=(x+3.55)/1.06;nk=dict(pos=(x,.16),**gait(d,1,1,age='small'),mouth=(.9,1.1,.9),lid=1.) if t<ta else dict(bob=.11*abs(math.sin((t-ta)*8.5)),turn=.45,lid='happy',mouth=(1.,1.1,.9),lean=K([(0,-12),(.03,0)],t-ta,.22),lh=(-.24,.62),rh=(.24,.62),lk='open',rk='open',la=115,ra=65,le=1,re=-1)
    fam(c,t,L=dict(bee=dict(rk='open',ra=70,re=-1,rh=(.20+.03*math.sin(t*17),.66)),nico=nk,mum=dict(lean=6,tilt=5*math.sin(t*4)),gran=dict(lean=-4),len_=dict(bob=.008*math.sin(t*8))),b=dict(lid=bl(t,(.7,),1.),turn=K([(0,-.3),(.9,.3)],t),mouth='flat'))
def b2(c,t):   # what a baby sees
    U=lambda a:K([(0,-.6),(a,0,.30)],t);stan.draw(c,1180,2140+U(.42)*-700,1720,turn=-.15,lid=.6,mouth='smile',shadow=0,tilt=-6)
    len_.draw(c,430,2080+U(.24)*-700,1800,turn=.35,lid='happy',mouth=(.6+.2*math.sin(t*14),1.1,.9),shadow=0,tilt=12,lean=6);gran.draw(c,1560,2150+U(.14)*-700,1720,turn=-.35,lid=K([(0,1.),(.9,.6)],t),mouth='smile',shadow=0,tilt=-13,lean=-6,brow=.4)
    mum.draw(c,970,2230+U(.04)*-700,1760,turn=.0,lid=St([(0,1.),(.62,'happy')],t),mouth=(.7+.25*math.sin(t*16),1.1,.9),shadow=0,brow=.6,tilt=4*math.sin(t*5),**{**CL,'lh':(-.05,.60),'rh':(.05,.60)})
def b3(c,t):   # aww
    bee.draw(c,360,2090,1700,turn=.4,lid=.8,mouth=St([(0,'smile'),(1.3,(.7,1.,.8))],t),look=(.6,0));m=say('len',.18,2.41,.05,t,.8,'smile');len_.draw(c,1010,2030,1720,turn=.12,lid=St([(0,'happy'),(.85,1.),(1.95,'happy')],t),brow=K([(0,.3),(.85,1.)],t),mouth=m,tilt=K([(0,-8),(.85,6)],t),blush=.7,rh=K([(0,(.12,.45)),(1.18,(.180,.806))],t,.2),re=St([(0,1),(1.2,-1)],t),rk=St([(0,'relax'),(1.18,'point')],t),ra=St([(0,-90),(1.18,172)],t),rtop=1)
def b4(c,t):   # he hasn't got one
    stan.draw(c,560,2140,1700,turn=.35,lid=K([(0,.6),(1.2,.95)],t),look=(.7,0),mouth='flat');gran.draw(c,1080,2090,1720,turn=K([(0,.05),(1.14,-.5)],t),lid=K([(0,.75),(.10,.45),(1.4,.9)],t),brow=K([(0,0),(1.2,.9)],t),look=(K([(0,0),(1.10,-.5)],t),K([(0,-.6),(1.10,0)],t)),mouth=say('gran',.24,2.15,.04,t,-.1,'flat'),tilt=K([(0,5),(.5,0),(1.14,-6)],t),**CL)
def b5(c,t):bee.draw(c,360,2090,1700,turn=.35,lid='happy',mouth=(.8+.2*math.sin(t*22),1.,.9),bob=.008*abs(math.sin(t*16)));len_.draw(c,1010,2030+K([(0,0),(.22,46)],t,.3),1720,turn=.1,lid=K([(0,1.),(.22,.75)],t),ang=K([(0,0),(.2,-22)],t),mouth='sad' if t<.40 else 'wob',look=(0,K([(0,0),(.40,-.8)],t)),tilt=K([(0,0),(.22,8)],t))
def babyCU(c,t,**k):X,Y,s=960,1700,1330;cot(c,X,Y,s,0);baby.draw(c,X,Y-.41*s,.82*s,shadow=0,**{**SITB,**k});cot(c,X,Y,s,1)
def b6(c,t):babyCU(c,t,turn=K([(0,-.25),(.62,.0),(.92,.35)],t,.15),lid=bl(t,(.52,),K([(0,.55),(.92,.8)],t)),look=(K([(0,-.4),(.55,.0),(.84,.95)],t,.10),0),mouth='flat',sway=K([(0,0),(.62,-.5),(.78,.2),(.92,-.5),(1.1,0)],t))
def b7(c,t):lampman(c,1000,1330,1080,t,0,tilt=0)
def b8(c,t):babyCU(c,t,turn=.4,lid=K([(0,1.),(.16,.34)],t),ang=K([(0,0),(.16,10)],t),brow=K([(0,.3),(.16,-.3)],t),look=(.7,0),mouth='dot',tilt=K([(0,0),(.16,-12,.4),(.80,12,.35)],t),sway=K([(0,0),(.2,.4),(.84,-.5),(1.1,0)],t))
def b9(c,t):   # shoes
    f=lambda q:sum(26*max(0,1-abs(t-a-.05)/.09) for a in q);a_=f((.98,1.22,1.46,1.70));X=1000;dad.draw(c,X,900,1750,shadow=1,rfr=a_,rft=(.050,.0),lft=(-.050,0),**LAMP)
def b10(c,t):babyCU(c,t,turn=.35,lid='happy',mouth=(.75+.25*math.sin(t*26),1.2,.9),blush=.7,bob=.03*abs(math.sin(t*14)),tilt=6*math.sin(t*13),lh=(-.30,.62+.04*math.sin(t*20)),rh=(.30,.62-.04*math.sin(t*20)),lk='open',rk='open',la=120,ra=60,le=1,re=-1,sway=.35*math.sin(t*14))
def b11(c,t):
    q=K([(0,0),(.06,.022),(.2,0)],t,.09);j=2.2*math.sin(t*70)*(t>.12)*math.exp(-max(0,t-.8)*2);lampman(c,1000,1330,1080,t,j,bob=q,lh=(-.115,.418),rh=(.115,.418))
    if .08<t<.62:[c.drawLine(1000+math.cos(a)*330,300-math.sin(a)*250,1000+math.cos(a)*(330+90*back((t-.08)/.14)),300-math.sin(a)*(250+70*back((t-.08)/.14)),Pt(LN,1,13)) for a in(.5,.95,1.57,2.19,2.64)]
def b12(c,t):pip.draw(c,930,1640,1380,turn=K([(0,-.35),(1.18,.5)],t),lid=bl(t,(1.10,),1.),brow=K([(0,.2),(.10,.8)],t),mouth=say('pip',.24,1.80,.05,t,.1,'dot'),look=(K([(0,-.6),(1.12,.7)],t),K([(0,0),(1.12,.5)],t)),tilt=K([(0,0),(.1,-9),(1.18,6)],t),lh=K([(0,(-.16,.30)),(.12,(-.26,.50))],t,.2),lk='point',la=150,le=1,sway=K([(0,0),(1.18,-.4),(1.34,0)],t))
def b13(c,t):
    T_=lambda a,b_,d=.18:K([(0,a),(d,b_)],t,.14);e=dict(lid=1.,mouth='dot',brow=.8,look=(.8,0));fam(c,t,L=dict(j=0,mum=dict(e,turn=T_(.35,.7)),len_=dict(e,turn=T_(.4,.7,.22)),bee=dict(e,turn=T_(.45,.7,.26)),nico=dict(e,turn=T_(.45,.7,.14)),stan=dict(e,turn=T_(.2,.7,.30),lid=.8),gran=dict(e,turn=T_(-.1,.7,.20)),pip=dict(turn=T_(-.5,.6,.10),lid=.4,look=(.7,.6),mouth='flat')),b=dict(turn=.4,lid='happy',mouth=(.8,1.1,.9)))
def b14(c,t):bee.draw(c,360,2090,1700,turn=.55,lid=.85,mouth='flat',look=(.8,0));len_.draw(c,1010,2030,1720,turn=.45,lid=K([(0,1.),(.62,.5)],t),brow=.5,mouth=say('len',3.92,4.95,.10,t,.7,'smile'),look=(.6,0),tilt=K([(0,0),(.12,7),(.38,-3),(.62,5)],t))
def b15(c,t):pip.draw(c,900,1640,1380,turn=.45,lid=K([(0,.8),(.45,.26)],t),ang=K([(0,0),(.45,12)],t),brow=K([(0,.3),(.45,-.4)],t),mouth=say('pip',3.44,5.28,.04,t,-.3,'flat'),look=(.6,.7),tilt=K([(0,0),(.45,-10),(1.3,-3)],t),lh=(-.115,.30),rh=(.115,.30),lk='fist',rk='fist',le=-1,re=1)
def b16(c,t):
    q=.035*math.sin(t*46);X=1000;dad.draw(c,X,930,1750,shadow=1,lft=(-.052,0),rft=(.052,0),walk=1,bob=-.022,ln=-1,rn=1,hx=q*.35,**LAMP);[c.drawPath(z,Pt(LN,.9,9)) for z in [arcp(X+s*(170+26*j),650,60+20*j,s) for s in(-1,1) for j in(0,1)] if (t*9)%1<.6]
def arcp(x,y,r,s):p=skia.Path();p.addArc(skia.Rect.MakeXYWH(x-r,y-r,2*r,2*r),-40 if s>0 else 140,80);return p
def b17(c,t):
    A_=dict(turn=.6,look=(.7,0));k=dict(pos=(1.62,1.40),lid='happy',mouth='smile',blush=.7,lh=(-.105,.455),rh=(.105,.455),lk='fist',rk='fist',le=-1,re=1,turn=-.2)
    fam(c,t,lamp_=0,L=dict(dad=k,mum=dict(pos=(1.02,1.10),turn=.3,lid=.02,mouth='flat',brow=-.4,tilt=9,lh=(-.10,.42),rh=(.035,.845),rk='flat',ra=125,re=1,rtop=1,ltop=0,lk='relax'),len_=dict(A_,lid=1.,mouth=(.5,.6,-.3),brow=1.),bee=dict(A_,lid='happy',mouth=(.9,1.1,.9),bob=.012*abs(math.sin(t*15))),nico=dict(A_,lid=1.,mouth=(1.,1.1,.9),bob=.05*abs(math.sin(t*10)),lk='open',rk='open',lh=(-.24,.60),rh=(.24,.60),la=115,ra=65,le=1,re=-1),stan=dict(A_,lid=.35,mouth='flat'),pip=dict(turn=.55,lid=.4,mouth='smirk',look=(.6,.6)),gran=dict(pos=(.30,1.30),turn=.6,lid=.3,mouth='flat',brow=.4,look=(.7,0))),b=dict(turn=.35,lid='happy',mouth=(.9,1.1,.9),bob=.03*abs(math.sin(t*12)),lh=(-.30,.60),rh=(.30,.60),lk='open',rk='open',la=120,ra=60,le=1,re=-1))
# ---------------------------------------------------------------- twenty years of hiding
def g1(c,t):   # Christmas
    X,Y,k=at('W',.95,1.45);H_=1.78*k;dad.draw(c,X,Y,H_,lid=bl(t,(.55,),1.),look=(K([(0,-.8),(.6,.8)],t,.1),0),mouth='dot',lh=(-.2,.6),rh=(.2,.6))
    for i,(y,w) in enumerate(((.16,.46),(.40,.39),(.64,.31))):
        p=skia.Path();y1,y0=Y-H_*y,Y-H_*(y+.36);p.moveTo(X-w*H_,y1);n=7
        for j in range(n):x0=X-w*H_+2*w*H_*j/n;p.quadTo(x0+w*H_/n,y1+H_*.05,x0+2*w*H_/n,y1-H_*.0)
        p.lineTo(X+H_*.06,y0);p.lineTo(X-H_*.06,y0);p.close();c.drawPath(p,Pt(('2E9A54','36A85E','40B468')[i]));c.save();c.clipPath(p,doAntiAlias=True);c.drawPath(p,Pt('0E4A3A',.55,H_*.05,H_*.02));c.restore();c.drawPath(p,Pt(LN,1,4.6))
        for j in range(4-i%2):bx=X-w*H_*.66+w*H_*1.32*j/(3-i%2);by=y1-H_*.055-H_*.03*(j%2);c.drawCircle(bx,by,H_*.024,Pt(('E2263C','F6C445','2F7FE0','F0668E')[(i+j)%4]));c.drawCircle(bx,by,H_*.024,Pt(LN,1,3.4));c.drawCircle(bx-H_*.008,by-H_*.008,H_*.006,Pt('FFFFFF'))
    c.save();q=skia.Rect.MakeXYWH(X-.16*H_,Y-.835*H_,.32*H_,.125*H_);c.clipRRect(skia.RRect.MakeRectXY(q,30,30),doAntiAlias=True);c.drawRect(q,Pt('0E3A34'));z=H_;dad.draw(c,X,Y+H_*.095,H_,lid=bl(t,(.55,),1.),look=(K([(0,-.8),(.6,.8)],t,.1),0),mouth='dot',shadow=0);c.restore();c.drawRoundRect(q,30,30,Pt(LN,1,4));star(c,X,Y-1.06*H_,H_*.10,'F6C445');put(c,'W','mum',-.35,.95,t,turn=.35,lid='happy',mouth=(.7,1.,.8),lh=(.02,.52),rh=(.13,.52),lk='flat',rk='flat',la=20,ra=160);x,y,s=at('W',-.35,.95);rr(c,x-.02*s,y-1.08*s,.34*s,.26*s,6,'F0668E',4);c.drawRect(skia.Rect.MakeXYWH(x+.125*s,y-1.08*s,.05*s,.26*s),Pt('F6C445'));put(c,'W','stan',-1.35,.8,t,turn=.3,lid=.6,mouth='smile')
def g2(c,t):   # the coat stand at a party
    X,Y,k=at('W',.55,1.5);H_=1.74*k;dad.draw(c,X,Y,H_,lid=.02,mouth='flat',lh=(-.36,.70),rh=(.36,.70),le=1,re=-1,lk='fist',rk='fist')
    for sx,col,l in((-1,'E2463E',.34),(1,'3E86D8',.40)):
        x=X+sx*.31*H_;y=Y-.715*H_;p=skia.Path();p.moveTo(x-.075*H_,y);p.lineTo(x+.075*H_,y);p.lineTo(x+.105*H_,y+l*H_);p.quadTo(x,y+l*H_+14,x-.105*H_,y+l*H_);p.close();c.drawPath(p,Pt(col));c.save();c.clipPath(p,doAntiAlias=True);c.drawPath(p,Pt(mix(col,'14066A',.5),.6,H_*.05,H_*.02));c.restore();c.drawPath(p,Pt(LN,1,4.6));c.drawLine(x,y,x,y+l*H_,Pt(LN,1,3))
    x,y=X,Y-.965*H_;p=skia.Path();p.addOval(skia.Rect.MakeXYWH(x-.21*H_,y-.035*H_,.42*H_,.085*H_));c.drawPath(p,Pt('4A3A8C'));c.drawPath(p,Pt(LN,1,4.6));rr(c,x-.115*H_,y-.17*H_,.23*H_,.17*H_,22,'4A3A8C',4.6);c.drawRect(skia.Rect.MakeXYWH(x-.112*H_,y-.05*H_,.224*H_,.035*H_),Pt('E2263C'))
    tb_=.56;d=-1.75+1.39*min(1,t/tb_);w=gait((d+1.75)/1.66,1,0,step=.32) if t<tb_ else dict(turn=.55)
    w.update(rh=(.10,.62) if t<tb_ else (.30,.80),rk='fist',re=-1 if t<tb_ else 1,rtop=0,lid='happy',mouth=(.7,1.1,.8));put(c,'W','bee',d,1.2,t,**w)
    if 1:xx,yy=[*bee.P((.33,.80) if t>=tb_ else w['rh'])];c.save();c.translate(xx+20,yy);c.rotate(20*math.sin(t*10));rr(c,-26,0,52,120,16,'F6C445',4);c.restore()
def g3(c,t):   # a statue in the garden
    S_=c;X,Y=1050,905;H_=600;c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.26,.40,.12,0,.16,.27,.41,.13,0,.17,.27,.42,.15,0,.20,0,0,0,1,0])));dad.draw(c,X,Y-84,H_,shadow=0,turn=-.3,lid=St([(0,.02),(.62,1.),(.92,.02)],t),look=(-.8,.8),mouth='flat',lh=(-.34,.90),rh=(.09,.50),lk='point',la=60,le=1,re=1,rk='fist');rr(c,X-120,Y-92,240,92,8,'C9C2CC',5);c.restore()
    bx,by=[*dad.P(dad.h(-.05,1.22))];hop=10*abs(math.sin(t*12));p=skia.Path();p.addOval(skia.Rect.MakeXYWH(bx-34,by-54-hop,72,52));c.drawPath(p,Pt('4AA8E8'));c.drawPath(p,Pt(LN,1,4.4));c.drawCircle(bx-26,by-62-hop,23,Pt('4AA8E8'));c.drawCircle(bx-26,by-62-hop,23,Pt(LN,1,4.4));c.drawCircle(bx-33,by-65-hop,4.6,Pt(LN));p=skia.Path();p.moveTo(bx-47,by-64-hop);p.lineTo(bx-66,by-57-hop);p.lineTo(bx-46,by-52-hop);p.close();c.drawPath(p,Pt('F6A53A'));c.drawPath(p,Pt(LN,1,3.6));gran.draw(c,560,930,520,turn=.4,lid=.7,mouth='smile',rh=(.26,.52),rk='fist',re=1);x,y=[*gran.P((.29,.52))];rr(c,x-6,y-30,78,58,10,'3DAE5C',4.4);c.drawLine(x+72,y-14,x+122,y-44,Pt(LN,1,16));c.drawLine(x+72,y-14,x+120,y-43,Pt('3DAE5C',1,8));[c.drawCircle(x+128+18*j+((t*90+j*16)%40),y-38+((t*160+j*31)%90),4.4,Pt('8FD8F2')) for j in range(6)]
def g4(c,t):   # found
    X,Y,s=560,1390,1150;cot(c,X,Y,s,0);baby.draw(c,X,Y-.30*s,.92*s*.9,shadow=0,turn=.5,lid=St([(0,1.),(.70,'happy')],t),mouth=St([(0,'smile'),(.70,(.9,1.1,.9))],t),look=(.6,.3),blush=.6,sway=K([(0,0),(.7,-.3),(.85,0)],t));cot(c,X,Y,s,1);dad.draw(c,1420,1890,1560,turn=-.55,lean=K([(0,0),(.08,-13,.3)],t),lid=St([(0,1.),(1.05,'happy')],t),brow=K([(0,.4),(.3,1.2)],t),mouth=St([(0,'dot'),(1.0,'smile')],t),look=(-.6,-.5),tilt=-8,lh=(-.20,.44),blush=K([(0,0),(1.05,.7)],t))
def note(c,x,y,s,r=0):c.save();c.translate(x,y);c.rotate(r);rr(c,-s,-s*1.3,2*s,2.6*s,s*.12,'E2463E',s*.07);rr(c,-s*.84,-s*1.18,1.72*s,2.34*s,s*.05,'FFF8E8',s*.05,0);c.restore()
def g5(c,t):dad.draw(c,960,2050,1720,turn=K([(0,-.5),(.30,.1)],t),lid=K([(0,1.),(.34,.6)],t),ang=K([(0,0),(.34,9)],t),brow=K([(0,.8),(.34,0)],t),mouth=St([(0,'smile'),(.34,'smirk')],t),look=(K([(0,-.6),(.34,.1)],t),K([(0,0),(.34,-.7)],t)),lh=(-.10,.60),lk='grip',le=-1,ltop=1,rh=(.07+.018*math.sin(t*30)*(t>.4),.635+.010*math.sin(t*47)*(t>.4)),rk='fist',re=1,rtop=1);x,y=[*dad.P((-.055,.60))];note(c,x-10,y+20,105,-8);dad.hand((-.115,.60),(.6,.5),'fist',1);q=(.07+.018*math.sin(t*30)*(t>.4),.635+.010*math.sin(t*47)*(t>.4));X,Y=[*dad.P(q)];c.drawLine(X+46,Y-74,X-40,Y+34,Pt(LN,1,26));c.drawLine(X+46,Y-74,X-34,Y+26,Pt('F6C445',1,15));dad.hand(q,(-.5,.45),'fist',-1)
FNT=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),86);HW=None
def g6(c,t):   # the list
    c.save();c.rotate(-3,960,540);rr(c,420,-60,1100,1300,40,'E2463E',14);rr(c,500,0,980,1300,20,'FFF8E8',9,0);[c.drawLine(540,330+j*150,1440,330+j*150,Pt('9CC4E8',1,5)) for j in range(6)];[rr(c,470,60+j*150,70,34,17,'C9C2CC',6,0) for j in range(7)]
    f2=skia.Font(skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()),70);f2.setSkewX(-.16);L=(("1. Bubble wrap",.05,.62),("2. Socks",1.02,.36),("3. One angry dog",1.86,1.0));c.drawString("THE LIST",790,170,skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),84),Pt('E2263C'));tip=(620,300)
    for j,(s_,a,d) in enumerate(L):
        n=int(len(s_)*min(1,max(0,(t-a)/d)));y=312+j*150
        if n:c.drawString(s_[:n],580,y,f2,Pt('2A1A78'));w=f2.measureText(s_[:n]);tip=(580+w+14,y-8)
    c.restore();x,y=tip;x+=6;wr=any(a<=t<=a+d for _,a,d in L);x+=8*math.sin(t*44)*wr;y+=12*math.sin(t*37)*wr;c.save();c.translate(x,y+4);c.drawLine(12,10,270,215,Pt(LN,1,60));c.drawLine(42,33,270,215,Pt('F6C445',1,40));c.drawLine(12,10,40,32,Pt('F2D6B0',1,34));c.drawLine(4,3,11,9,Pt(LN,1,18))
    z=Pup(**DAD);z.c=c;z.k=1500;z.org=V(0,0);z.lw=11;z.a=dict(z.a,hand=.125);sl=skia.Path();sl.moveTo(400,330);sl.lineTo(1300,960);c.drawPath(sl,Pt(LN,1,330));c.drawPath(sl,Pt('B98444',1,306));c.drawLine(500,310,960,630,Pt('E6C08A',.9,22));z.hand((.172,-.150),(-.66,.46),'fist',-1);c.restore()
# ---------------------------------------------------------------- four years later
RB=np.random.default_rng(5);BR=[(RB.uniform(-60,1980),RB.uniform(700,1060),RB.uniform(-35,35),int(RB.integers(6)),RB.uniform(0,.34)) for _ in range(120)];BR.sort(key=lambda q:q[1])
def bricks(c,t,y0=0,k=1.,fall=1):
    for x,y,r,q,d in BR:
        s=(16+34*((y-700)/360)**1.2)*k;u=min(1,max(0,(t-d)/.34)) if fall else 1;yy=y-(1-u*u)*1100
        if fall and u>=1:yy-=26*abs(math.sin(min(1,(t-d-.34)/.22)*math.pi))*(t-d-.34<.22)
        if u>0:c.drawOval(skia.Rect.MakeXYWH(x-s*1.1,y+s*.2,2.3*s,s*.7),Pt('1A1040',.35*u,0,s*.2));brick(c,x,yy+y0,s,BC[q],r+(1-u)*200)
def h1(c,t):bricks(c,t)
def bag(c,x,y,s,col='F6C445'):c.drawArc(skia.Rect.MakeXYWH(x-s*.5,y-s*.7,s,s*1.2),180,180,False,Pt(LN,1,s*.16));c.drawArc(skia.Rect.MakeXYWH(x-s*.5,y-s*.7,s,s*1.2),180,180,False,Pt(mix(col,'14066A',.4),1,s*.07));rr(c,x-s*.8,y,1.6*s,1.15*s,s*.18,col,s*.07)
def h2(c,t):   # bye
    Dd=kid4;dad.draw(c,470,800,430,turn=.35,lid='happy',mouth='smile',lh=(-.10,.42),rh=(.22+.03*math.sin(t*15),.86),rk='open',ra=75,re=-1);kid4.draw(c,610,838,270,turn=.4,lid=.7,mouth='smirk',rh=(.24+.03*math.sin(t*13),.60),rk='open',ra=70,re=-1)
    tw=1.70;x0,x1=712,1262;x=x0+(x1-x0)*min(1,t/tw);w=gait((x-x0)/560,1) if t<tw else {}
    if t<tw:w.update(lid=bl(t,(.8,),.9),mouth='smile');bh=w['rh']
    else:d=t-tw;w=dict(turn=K([(0,.4),(.05,-.45)],d),lid=St([(0,1.),(.42,'happy')],d),mouth=cue('good',.26,d,.9,'smile'),brow=.6,lh=K([(0,(-.10,.46)),(.10,(-.25,.86))],d,.2) if d<.3 else (-.25+.03*math.sin(d*18),.86),lk='open',la=105,le=1,sway=K([(0,.4),(.1,-.2),(.25,0)],d))
    mum.draw(c,x,960,560,**w);X,Y=[*mum.P(bh if t<tw else (.115,.42))];bag(c,X+6,Y+14,46)
def remH(P,c,h,d,s,flip=1,z=1.,q='l'):   # it lies across the palm and the fingers close over it.  h: the hand, d: which way the top points, s: its length
    S_=P.S[q];v=V(*h)-S_;L_=np.linalg.norm(v);R_=(P.a['u']+P.a['l'])*.998;h=S_+v*min(1,R_/(L_+1e-9));d=V(*d)/np.linalg.norm(V(*d));p0=P.P(h);p1=P.P(h+d*.1);ang=math.degrees(math.atan2(p1.x()-p0.x(),-(p1.y()-p0.y())));c.save();c.translate(p0.x(),p0.y());c.rotate(ang);remote(c,s);c.restore();n=V(-d[1],d[0])*flip;P.hand(h,n,'fist',-flip,z);return p0.x(),p0.y()
def remote(c,s):
    lw=max(2.5,.034*s);rr(c,-.155*s,-.72*s,.31*s,1.04*s,.075*s,'2E2A5C',lw);c.drawCircle(0,-.58*s,.062*s,Pt('E2263C'));c.drawCircle(0,-.58*s,.062*s,Pt(LN,1,lw*.6));[c.drawCircle((-.080+.080*i)*s,(-.40+.105*j)*s,.027*s,Pt(('9A8CE0','F6C445')[(i+j)%2])) for i in range(3) for j in range(3)];c.drawLine(-.10*s,-.66*s,-.10*s,-.30*s,Pt('8E84D8',.9,.022*s))
def news(c,P,y=.50,w=.19,h=.27,dy=0.,**k):   # open in front of him, a hand on each edge.  draw after the person
    a,b,m=P.P((-w,y+h/2)),P.P((w,y-h/2)),P.P((0,y));x0,y0,x1,y1=a.x(),a.y(),b.x(),b.y();W_,H1=x1-x0,y1-y0;lw=max(4,.012*W_*1.2)
    for s_ in(-1,1):   # two pages, a little curl at the outside
        p=skia.Path();e=m.x()+s_*W_/2;p.moveTo(m.x(),y0+.05*H1);p.quadTo(m.x()+s_*W_*.25,y0-.04*H1,e,y0+.02*H1);p.lineTo(e,y1-.02*H1);p.quadTo(m.x()+s_*W_*.25,y1-.07*H1,m.x(),y1);p.close();c.drawPath(p,Pt('FBF6EA' if s_<0 else 'F1EADB'));c.save();c.clipPath(p,doAntiAlias=True);c.drawLine(m.x(),y0,m.x(),y1,Pt('8A7AA8',.55,W_*.06,W_*.02));g=m.x()+s_*W_*.27;rr(c,g-W_*.17,y0+.12*H1,W_*.34,H1*.10,3,'2A2150',0,0) if s_<0 else rr(c,g-W_*.17,y0+.12*H1,W_*.34,H1*.26,4,'9CC4E8',lw*.5,0);[c.drawLine(g-W_*.17,y0+(.32+.11*j+(.14 if s_>0 else 0))*H1,g+W_*(.17 if j%3<2 else .06),y0+(.32+.11*j+(.14 if s_>0 else 0))*H1,Pt('9A92B4',1,H1*.030)) for j in range(6)];c.restore();c.drawPath(p,Pt(LN,1,lw))
    for s_ in(-1,1):P.hand((s_*(w-.004),y-.035),(-s_,.25),'fist',s_)
NEWS=lambda y=.50,w=.19:dict(lh=(-(w-.004),y-.035),rh=(w-.004,y-.035),lk='fist',rk='fist',le=-1,re=1)
def paper(c,x,y,w,h):rr(c,x-w,y-h/2,2*w,h,6,'F4EEE0',5);c.drawLine(x,y-h/2,x,y+h/2,Pt(LN,.7,3));[c.drawLine(x+s*w*.86,y-h*.18+j*h*.12,x+s*w*.16,y-h*.18+j*h*.12,Pt('8E88A8',1,h*.028)) for s in(-1,1) for j in range(5)];[c.drawLine(x+s*w*.86,y-h*.34,x+s*w*.16,y-h*.34,Pt(LN,1,h*.06)) for s in(-1,1)]
def dadsofa(c,t,cm,asleep,talk=None,x=-1.72,rem=0,**k):
    X,Y,s=at(cm,x,1.05);H_=1.74*s;kw=dict(sit=.0,shadow=0,lid=.02 if asleep else .8,mouth='flat',tilt=14 if asleep else 0,hd=(.012,-.012) if asleep else (0,0),lh=(-.16,.40),rh=(.20,.40),lk='relax',rk='fist' if rem else 'relax',le=-1,re=1);kw.update(k);Y+=.22*s;dad.draw(c,X,Y,H_,**kw)
    if rem:remH(dad,c,kw['rh'],(.15,1),.13*H_,-1,1.,'r')
    return X,Y,H_
def snore(c,x,y,t,s=1.):q=.5+.5*math.sin(t*5.2-1.2);r=(14+30*q)*s;c.drawCircle(x+r*.8,y+r*.3,r,Pt('BFE8FA',.75));c.drawCircle(x+r*.8,y+r*.3,r,Pt('2E86B8',1,4*s));c.drawCircle(x+r*.55,y,r*.22,Pt('FFFFFF'))
def zed(c,x,y,t):
    for j in range(3):u=(t*.7+j/3)%1;f=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),44+60*u);f.setSkewX(-.2);a=min(1,u*5)*(1-max(0,u-.7)/.3);p=Pt(LN,a,12);c.drawString('Z',x+90*u+14*math.sin(u*9),y-230*u,f,p);c.drawString('Z',x+90*u+14*math.sin(u*9),y-230*u,f,Pt('FFFFFF',a))
def lying(c,t,cm,x=-.86,rem=1,ang=-90,snz=1,k_=1.,drop=0.,**k):   # on his back, head by the cushions, one knee up, one arm over the edge
    X,Y,s=at(cm,x+.02,1.16,.655);Y-=drop*s;H_=1.70*s;br=math.sin(t*2.6);kw=dict(side=1,turn=.30,shadow=0,lid=.02,mouth=(.30+.28*math.sin(t*5.2),.7,-.2),tilt=3,lean=-2+1.1*br,lft=(-.035,0),rft=(-.030,.235),walk=1,lh=(-.335,.47),rh=(.088+.004*br,.405),lk='fist',rk='flat',ra=-64,le=1,re=-1,lback=0,rtop=1,lfr=-4,rfr=-86);kw.update(k);c.save();c.rotate(ang,X,Y);dad.draw(c,X,Y,H_,**kw)
    hx,hy=remH(dad,c,kw['lh'],(-.25,-1),.135*H_) if rem else [*dad.P((-.27,.40))]
    q=dad.P(dad.h(.06,-.20));c.restore();a=math.radians(ang);RT=lambda u,v:(X+(u-X)*math.cos(a)-(v-Y)*math.sin(a),Y+(u-X)*math.sin(a)+(v-Y)*math.cos(a));xx,yy=RT(q.x(),q.y());LYH[:]=RT(hx,hy)
    if snz:snore(c,xx,yy-10*k_,t,snz)
    return xx,yy,H_
LYH=[0,0]   # where his hand ended up
def h3(c,t):   # reading.  then not reading.
    T=1.00
    if t<T:nod=K([(0,0),(.60,6,.16),(.76,1,.12),(.88,15,.14)],t);X,Y,H_=dadsofa(c,t,'S',0,lid=St([(0,.80),(.56,.30),(.78,.62),(.88,.02)],t),look=(-.3+.6*min(1,t/.5),.5),tilt=nod,hd=(0,-.004*nod),mouth='smile' if t<.56 else 'flat',sit=0,**NEWS(.50-.0022*nod));news(c,dad,.50-.0022*nod)
    else:
        d=t-T;X,Y,s=at('S',-1.72,1.05)
        if d<.12:u=(d/.12)**1.7;c.save();c.rotate(-66*u,X+60,Y-.25*s);c.translate(-90*u,30*u);X1,Y1,H_=dadsofa(c,t,'S',0,lid=.02,tilt=15+10*u,mouth='flat',sit=.05,lh=(-.22,.55),rh=(.22,.60),lk='relax',rk='relax');c.restore();x,y=X,Y
        else:b=.055*abs(math.sin((d-.12)*12))*math.exp(-(d-.12)*6);x,y,H_=lying(c,t,'S',rem=1,snz=0 if d<.40 else 1.,drop=b)
        py=min(1,max(0,d/.46));z=1-py;X,Y,s=at('S',-1.72,1.05,.56);c.save();c.translate(X-10+90*math.sin(z*6)*z,Y-470*z*z-8);c.rotate(-3+30*math.sin(z*6)*z);p=skia.Path();W_,h1=.20*H_,.10*H_
        for s_ in(-1,1):p=skia.Path();p.moveTo(0,-h1*.62);p.quadTo(s_*W_*.5,-h1*.66,s_*W_,h1*.30);p.lineTo(s_*W_*.97,h1*.62);p.quadTo(s_*W_*.5,-h1*.30,0,-h1*.22);p.close();c.drawPath(p,Pt('FBF6EA' if s_<0 else 'E9E1D2'));[c.drawLine(s_*W_*(.20+.24*j),-h1*(.36-.18*j),s_*W_*(.34+.24*j),-h1*(.24-.24*j),Pt('9A92B4',1,5)) for j in range(3)];c.drawPath(p,Pt(LN,1,6))
        c.restore()
        if d>.35:zed(c,x+10,y-90,t)
def h4(c,t):   # the remote.  nobody is getting that out of there
    b=5*math.sin(t*5);z=Pup(**DAD);z.sd=0;z.c=c;z.k=3300;z.lw=12;z.org=V(900,560+b);p=skia.Path();p.moveTo(-260,250+b);p.quadTo(250,330+b,640,500+b);c.drawPath(p,Pt(LN,1,330));c.drawPath(p,Pt('B98444',1,304));p2=skia.Path();p2.moveTo(-200,170+b);p2.quadTo(240,232+b,520,350+b);c.drawPath(p2,Pt('E6C08A',.9,20));q=skia.Path();q.moveTo(655,508+b);q.lineTo(748,548+b);c.drawPath(q,Pt(LN,1,292));c.drawPath(q,Pt('FFFFFF',1,266));c.drawLine(780,560+b,900,590+b,Pt(LN,1,214));c.drawLine(770,556+b,900,590+b,Pt(SK,1,190))
    c.save();c.translate(1010,600+b);c.rotate(14+1.5*math.sin(t*5));remote(c,720);c.restore();z.hand((.030,-.018),(1,-.28),'fist',1,1.25)
    x,y=1108,196+b;(star(c,x,y,150*max(0,1-abs(t-1.35)/.3)) if t>1.05 else 0)
def h5(c,t):kid4.draw(c,930,1730,1400,turn=K([(0,-.1),(.16,.3)],t),lid=K([(0,1.),(.16,.5)],t),angr=0,brow=K([(0,.4),(.16,0)],t),browr=K([(0,.4),(.42,1.1)],t),look=(.5,0),mouth=St([(0,'flat'),(.20,'smirk')],t),tilt=K([(0,0),(.16,-7)],t),sway=K([(0,0),(.16,.4),(.32,0)],t))
def h6(c,t):   # tiptoe
    x,y,H_=lying(c,t,'F',snz=.5);bricks(c,t,20,.92,0);D=t*.62;Hk=700;X=1690-D*Hk;w=gait(D,-1,0,step=.20,age='small',lean=9);up=abs(math.sin(2*math.pi*D/.40))
    for q in'lr':f=w[q+'ft'];w[q+'ft']=(f[0],f[1]*2.1+.012);w[q+'fr']=-20-10*(f[1]>0)
    w.update(lh=(-.20,.42+.02*up),rh=(-.13,.45-.02*up),lk='flat',rk='flat',la=-60,ra=-70,le=1,re=1,bob=w['bob']+.030*up,lid=K([(0,1.),(.3,.8)],t),look=(-.3,-.6),mouth='dot',sweat=((.30,.62),),shadow=1);w['turn']=-.6;kid4.draw(c,X,1035,Hk,**w)
def h7(c,t):   # the foot
    for x,y,r,s,q in((250,960,-12,95,1),(620,1010,18,88,3),(1500,1000,-20,100,0),(1790,930,10,90,4),(1180,1060,4,92,2)):brick(c,x,y,s,BC[q],r)
    y=K([(0,-330),(.20,0,.16)],t,.16);sq=max(0,1-abs(t-.36)/.12);brick(c,960,860,120,'E2263C',0);z=Pup(**dict(INKU,age='small',shoe=('F6F3FA','F6F3FA')));z.c=c;z.k=3000;z.org=V(960,0);z.lw=11;L=skia.Path();c.save();c.translate(0,y);p=skia.Path();p.moveTo(960,-600);p.lineTo(960,470);c.drawPath(p,Pt(LN,1,300));c.drawPath(p,Pt('2F62B8',1,276));c.drawLine(880,-200,880,330,Pt('A9C8F4',.8,18));f=skia.Path();f.moveTo(850,440);f.lineTo(1070,440);f.quadTo(1085,560,1270,620);f.quadTo(1350,660,1320,745);f.lineTo(1080,760-24*sq);f.quadTo(960,700-40*(t>.36),850,745);f.quadTo(800,600,850,440);f.close();c.drawPath(f,Pt('F6F3FA'));c.save();c.clipPath(f,doAntiAlias=True);c.drawRect(skia.Rect.MakeXYWH(800,470,400,26),Pt('E2263C'));c.drawRect(skia.Rect.MakeXYWH(800,512,400,26),Pt('E2263C'));c.drawCircle(1300,700,96,Pt('E2263C'));c.drawPath(f,Pt('9C86D0',.6,50,20));c.restore();c.drawPath(f,Pt(LN,1,12));c.restore()
    if t>.36:u=(t-.36)/.2;[c.drawLine(960+math.cos(a)*(230+90*min(1,u)),820-math.sin(a)*(110+60*min(1,u)),960+math.cos(a)*(320+190*min(1,u)),820-math.sin(a)*(170+130*min(1,u)),Pt('F6C445',1,24*(1-min(1,u)*.6))) for a in(.15,.55,2.6,3.0)]
def h8(c,t):   # do not scream
    r=min(1,max(0,(t-.18)/.62));kid4.draw(c,930+7*math.sin(t*64)*(t>.2),1730,1400,turn=.05,lid=1.,eye=1.0+.18*(t>.1),brow=K([(0,.2),(.10,1.1)],t),ang=-16,mouth=St([(0,'flat'),(.12,'wob')],t),red=r*.85,blush=r,sweat=((-.55,.60),(.10,.72),(.66,.50)) if t>.25 else (),lh=K([(0,(-.2,.3)),(.12,(-.24,.44))],t),rh=K([(0,(.2,.3)),(.12,(.24,.44))],t),lk='fist',rk='fist',le=-1,re=1,sway=.25*math.sin(t*60)*(t>.2))
    if t>.42:
        for q in(-1,1):
            x,y=[*kid4.P(kid4.h(q*.40+.02,-.30))];u=min(1,(t-.42)/.3);c.drawLine(x,y,x+q*16,y+190*u,Pt('2E86B8',1,40));c.drawLine(x,y,x+q*16,y+190*u,Pt('A8E2F8',1,27))
def h9(c,t):   # he didn't even open his eyes
    q=skia.Path();q.addRoundRect(skia.Rect.MakeXYWH(330,300,640,640),150,150);c.save();c.rotate(-12,650,620);c.drawPath(q,Pt('F6C445'));c.save();c.clipPath(q,doAntiAlias=True);c.drawPath(q,Pt('B9782A',.55,90,40));c.restore();c.drawPath(q,Pt(LN,1,12));c.restore()
    c.save();c.rotate(-80,930,560);dad.draw(c,930,560+.862*1640,1640,turn=.02,shadow=0,lid=.02,mouth=cue('nocart',.18,t,-.1,'flat'),tilt=K([(0,4),(1.42,4)],t),brow=K([(0,0),(.16,.3)],t),bob=.003*math.sin(t*5));p=dad.P(dad.h(.08,-.16));c.restore();a=math.radians(-80);dx,dy=p.x()-930,p.y()-560;x,y=930+dx*math.cos(a)-dy*math.sin(a),560+dx*math.sin(a)+dy*math.cos(a);(snore(c,x,y,t,2.) if t<.14 or t>.24+CL_['nocart'] else 0)
def h10(c,t):   # timber
    lying(c,t,'F',snz=.5);bricks(c,t,20,.92,0);u=min(1,max(0,(t-.12)/.42))**2.2;sh=10*max(0,1-abs(t-.60)/.16)*math.sin(t*90);c.save();c.rotate(-86*u,1360,915);kid4.draw(c,1360,915,620,turn=.0,lid=.30,mouth='flat',red=.5*(1-u),shadow=0,lh=(-.115,.30),rh=(.115,.30),lk='fist',rk='fist');c.restore()
    if t>.54:v=(t-.54)/.45;[brick(c,800+190*math.cos(a)*1.9*v*1.3,960-430*math.sin(a)*v+760*v*v*.9,30,BC[i%6],v*500+i*50) for i,a in enumerate(np.linspace(.3,2.8,11)) if v<1.2]
NIGHT=None
def nightplate():
    S=skia.Surface(W,H);c=S.getCanvas();c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,1000)],[C('140C46'),C('3A1E86'),C('9A3E98')],[0,.55,1])));r=np.random.default_rng(2);[c.drawCircle(r.uniform(0,W),r.uniform(0,560),r.uniform(.8,2.8),Pt('FFFFFF',r.uniform(.3,1))) for _ in range(170)];c.drawCircle(1380,300,270,Pt('FFE8C0',.28,0,60));c.drawCircle(1380,300,150,Pt('FFF4DC'));[c.drawCircle(1380+x,300+y,q,Pt('F0D8B4')) for x,y,q in((-50,-30,26),(40,40,34),(62,-52,16),(-30,62,18))]
    for lay,(col,y0,wn) in enumerate((('4A2A8A',620,.5),('33206E',720,.75),('24165A',830,1.))):
        x=-40
        while x<W+40:
            w=r.uniform(110,230);h=r.uniform(60,250);c.drawRect(skia.Rect.MakeXYWH(x,y0-h,w,900),Pt(col));p=skia.Path();p.moveTo(x-8,y0-h);p.lineTo(x+w/2,y0-h-r.uniform(30,80));p.lineTo(x+w+8,y0-h);p.close();c.drawPath(p,Pt(mix(col,'0A0630',.3)))
            for i in range(int(w//42)):
                for j in range(int((h+140)//54)):
                    if r.random()<.42*wn+.1:c.drawRoundRect(skia.Rect.MakeXYWH(x+16+i*42,y0-h+20+j*54,20,28),3,3,Pt(('FFD27A','FFB45A','FFE6A8')[r.integers(3)],.55+.45*wn))
            x+=w+r.uniform(0,30)
    return S.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
def plate(n,bk):
    if (n,bk) not in B:
        if n=='NIGHT':m=nightplate().astype(np.float32)/255
        else:
            f=(f'../bld/pl/{n}.png' if n[0]=='q' else R3+n+'.png');m=cv2.imread(f)
            if m is None:f='../bld/r3p/'+n+'.png';m=cv2.imread(f)
            if m is None:m=np.full((H,W,3),(150,200,235),np.uint8)
            m=cv2.resize(m.astype(np.float32)/255,(W,H),interpolation=cv2.INTER_AREA);m=np.clip((m-.5)*1.07+.495,0,1)**1.04;g=m.mean(2,keepdims=True);m=np.clip(g+(m-g)*1.14,0,1)
        m=cv2.GaussianBlur(m,(0,0),bk) if bk else m;B[n,bk]=(m*255).astype(np.uint8)
    return B[n,bk]
exec("B={}"+open('lamp.py').read().split("\nB={}")[1].split("def plate(n,bk):")[0]);exec("def frame(i,n):"+open('lamp.py').read().split("def frame(i,n):")[1].split("if __name__")[0])
Z=lambda P,z0,z1,x,y,b:(P,(z0,x,y),(z1,x,y),b,0)
LC,PC,GC,DC_,MC=(2.4,560,480),(2.5,1240,560),(2.5,880,500),(1.5,1020,470),(2.4,560,470)
R25=lambda x:round(x*25)/25
SH=[(a1,1.52,'NIGHT',(1.06,930,560),(1.12,960,560),0,0),(a2,.76,'NIGHT',(1.9,1100,420),(2.05,1100,420),12,0),(a3,1.12,'NIGHT',(1.02,960,540),(1.06,980,530),2,0),(a4,1.56,'S',(1.,960,540),(1.08,960,520),0,0),
(b1,1.92,'W',(1.,960,540),(1.10,860,560),0,0),(b2,1.64,*Z('N',1.0,1.10,960,540,7)),(b3,2.36,*Z('W',2.4,2.52,560,480,9)),(b4,2.0,*Z('W',2.5,2.62,900,470,9)),(b5,.84,*Z('W',2.5,2.5,560,480,9)),(b6,1.32,*Z('B',1.05,1.12,960,540,6)),(b7,1.20,'T',(1.,960,540),(1.16,990,470),2,0),(b8,1.36,*Z('B',1.14,1.22,960,540,6)),(b9,1.96,*Z('W',3.0,3.12,1408,700,5)),(b10,.92,*Z('B',1.05,1.05,960,540,6)),(b11,1.50,'T',(1.1,985,480),(1.1,985,480),2,0),(b12,1.60,*Z('W',2.4,2.52,1500,520,9)),(b13,1.0,'W',(1.06,960,540),(1.10,1040,540),0,0),(b14,1.20,*Z('W',2.4,2.4,560,480,9)),(b15,1.88,*Z('W',2.4,2.66,1500,520,9)),(b16,.84,*Z('W',3.0,3.1,1408,700,5)),
(s2,1.20,*Z('W',2.5,2.62,700,470,9)),(s3,.0,*Z('T',1.,1.,960,540,2)),(s4,1.24,'M',(1.02,960,540),(1.02,960,540),0,0),(s5,R25(CL_['click']+.52),*Z('T',1.5,1.5,1020,470,9)),(s6,R25(max(1.62,CL_['long']+.34)),*Z('W',2.5,2.62,700,470,9)),(s7,R25(CL_['since']+.12),*Z('T',1.5,1.56,1020,470,9)),(s8,R25(CL_['what']+.14),*Z('W',2.7,2.7,700,470,9)),(s9,R25(max(1.32,CL_['lamp']+.50)),*Z('T',1.62,1.72,1020,470,9)),(b17,1.24,'W',(1.10,1000,560),(1.,960,540),0,0),
(g1,1.10,'W',(1.12,1000,560),(1.18,1010,560),0,0),(g2,1.08,'W',(1.2,1090,590),(1.26,1100,590),2,0),(g3,1.12,'q7',(1.05,960,560),(1.12,980,560),2,0),(g4,1.52,*Z('B',1.05,1.12,960,540,6)),(g5,1.80,*Z('T',1.5,1.6,1020,470,9)),(g6,R25(1.82+CL_["dog"]+.10),*Z('B',1.6,1.66,960,700,16)),
(h1,1.12,'F',(1.,960,540),(1.05,960,560),0,0),(h2,R25(1.70+.26+CL_['good']+.18),'q7',(1.0,960,540),(1.08,1030,560),0,0),(h3,2.44,'S',(1.,960,540),(1.12,930,500),0,0),(h4,2.20,*Z('S',1.7,1.9,1100,620,11)),(h5,.96,*Z('W',2.4,2.5,1000,480,9)),(h6,1.60,'F',(1.02,960,540),(1.06,940,545),0,0),(h7,.76,*Z('F',1.6,1.66,1200,760,7)),(h8,1.16,*Z('W',2.4,2.62,1000,480,9)),(h9,R25(CL_['nocart']+.42),*Z('S',1.5,1.58,760,560,10)),(h10,1.24,'F',(1.04,940,540),(1.,960,540),0,0)]
SH=[q for q in SH if q[1]>0]
import json;json.dump(dict(L=[(q[0].__name__,round(q[1]*FPS)/FPS) for q in SH],CUE=CUE),open(f'tl_{CAST}.json','w'))
def _f(a):return frame(*a)
if __name__=='__main__':
    if sys.argv[1]=='-':
        J=[tuple(int(v) for v in q.split('.')) for q in sys.argv[2].split(',')] if len(sys.argv)>2 else [(n,int(SH[n][1]*FPS*.62)) for n in range(len(SH))];I=[]
        for n,i in J:
            try:m=cv2.resize(frame(i,n),(480,270),interpolation=cv2.INTER_AREA)
            except Exception as e:import traceback;print(n,SH[n][0].__name__,traceback.format_exc()[-260:]);m=np.zeros((270,480,3),np.uint8)
            cv2.putText(m,f'{n}.{i}',(6,20),0,.55,(0,0,0),4);cv2.putText(m,f'{n}.{i}',(6,20),0,.55,(255,255,255),1);I.append(m)
        while len(I)%5:I.append(I[0]*0)
        cv2.imwrite('z.jpg',np.vstack([np.hstack(I[i:i+5]) for i in range(0,len(I),5)]),[1,91]);sys.exit()
    from multiprocessing import Pool
    ON=sys.argv[2].split(',') if len(sys.argv)>2 else None;J=[(i,n) for n in range(len(SH)) if not ON or SH[n][0].__name__ in ON for i in range(round(SH[n][1]*FPS))];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p',f'v{CAST}_.mp4'],stdin=subprocess.PIPE);cv2.setNumThreads(1)
    with Pool(4) as q:
        for m in q.imap(_f,J,chunksize=8):p.stdin.write(m.tobytes())
    p.stdin.close();p.wait();print(len(J),'frames',len(SH),'shots',round(len(J)/25,2),'secs')
