"""Everybody else: semi-realistic heads and bodies, drawn with the same smooth curves. All face right; flip=-1 turns them round."""
from rig import *
from anim import *
HF=dict(by=0.,ba=0.,lid=.12,mo=0.,mw=1.,mc=0.,ex=0.,ey=0.,teeth=0.,shut=0.)
HFACES=dict(calm={},smirk=dict(lid=.32,mc=.8,by=.10,ba=-5),smile=dict(mc=.9,lid=.2),stern=dict(ba=16,by=-.5,mc=-.6,lid=.25),greedy=dict(mc=1.,mo=.45,teeth=1,by=.5,lid=.05,ba=9),laugh=dict(mc=1.,mo=1.,teeth=1,shut=1,by=.5),shock=dict(by=1.2,lid=-.15,mo=.9,mw=.7),angry=dict(ba=20,by=-.5,mo=.6,teeth=1,lid=.2),worry=dict(ba=-14,by=.5,mc=-.6))
HV=dict(E=dict(mo=.45,teeth=1,mw=1.1),A=dict(mo=1.,teeth=1,mw=.95),O=dict(mo=.8,mw=.62,teeth=0),M=dict(mo=0,mw=.85))
def hface(n,**k):f=dict(HF);f.update(HFACES[n]);f.update(k);return f
def headshape(q):   # jaw, chin and length differ for everybody
    j,ch,L=q.get('jaw',1.),q.get('chin',1.),q.get('long',1.);return [(-.03,-.50),(.15,-.47),(.265,-.35),(.292,-.17),(.268,-.045),(.288,.07),(.262,.20*L),(.232*j,.33*L),(.168,.455*L*ch),(.07,.49*L*ch),(-.02,.45*L),(-.135*j,.31*L),(-.185,.14),(-.30,.06),(-.375,-.10),(-.355,-.31),(-.22,-.45)]
def humanhead(pen,c0,H,roll,f,q,flip=1,look=0.,t=0.,lag=0.):
    """q: skin, hair colours and which hair, beard, glasses. look: -1..1 turns the features a little; lag bends the hair"""
    M=skia.Matrix();M.setScale(H*flip,H);M.postRotate(roll);M.postTranslate(*c0);T=lambda p:(lambda z:(z.transform(M),z)[1])(skia.Path(p));sk,sd=q['skin'];hr,hd=q['hair'];lo=q.get('line','3A1A22');lk=look*.030
    if q.get('back'):pen.part(T(q['back'](lag)),hr,hd,.6,.6)
    F=spline(headshape(q),True,.92)
    def deco(c):
        c.concat(M)
        for p_,a in((spline([(-.02+lk,-.12),(.075+lk,-.135),(.135+lk,-.03),(.09+lk,.05),(-.01+lk,.04)],True,.9),.55),(spline([(.20+lk,.13),(.285,.10),(.27,.30),(.22+lk,.23)],True,.8),.6)):c.drawPath(p_,fillp(sd,a*.55))
        if q.get('blush'):c.drawPath(ell(.03+lk,.15,.06,.028),fillp(q['blush'],.6))
        if q.get('stub'):c.drawPath(spline([(-.17,.10),(-.06,.20),(.06,.18),(.16,.14),(.29,.16),(.24,.36),(.16,.49),(.05,.52),(-.15,.34)],True,.8),fillp(q['stub'],.55))
    pen.part(T(F),sk,sd,.95,.9,.10,1,deco)
    er=T(spline([(-.235,-.055),(-.165,-.085),(-.125,-.02),(-.145,.065),(-.185,.105),(-.225,.03)],True,.9))
    if not q.get('noear'):pen.part(er,sk,sd,.25,.6,0,.0)
    def feat(c):
        c.save();c.concat(M);w=.0145;iris=q.get('iris','5A3A22')
        if not q.get('noear'):c.drawPath(spline([(-.205,-.03),(-.165,-.045),(-.155,.02),(-.18,.055)],False),strk(lo,w*.7))
        for x,s,n in((.052+lk,1.,1),(.215+lk*1.3,.62,0)):   # near eye, far eye
            c.save();c.translate(x,-.035);c.scale(s,1);op=.047*(1-max(-.4,f['lid']));e=spline([(-.066,.006),(-.03,-op),(.022,-op*1.05),(.062,-.002),(.02,.026),(-.03,.027)],True,.85)
            if f['shut']>.5 or f['lid']>.82:c.drawPath(spline([(-.066,.0),(0,.022 if f['shut']<.5 else -.030),(.062,.0)],False),strk(INK,w*1.5/ max(s,.75)))
            else:
                c.drawPath(e,fillp('FBF8F4'));c.save();c.clipPath(e,skia.ClipOp.kIntersect,True);ix=.012+.026*f['ex']+look*.01;iy=-.012+.02*f['ey'];c.drawPath(ell(ix,iy,.031/max(s,.8),.036),fillp(iris));c.drawPath(ell(ix,iy,.015/max(s,.8),.018),fillp(INK));c.drawPath(ell(ix+.010,iy-.013,.008/max(s,.8),.009),fillp('FFFFFF'));c.drawPath(spline([(-.08,-.06),(.08,-.06),(.08,-op+.010),(0,-op+.012),(-.08,.002)],True,.4),fillp(sd,.35));c.restore()
                c.drawPath(taper(resamp([(-.074,.008),(-.034,-op-.003),(.022,-op-.005),(.070,-.003)],16),[.006,.0125,.0125,.006]),fillp(INK));c.drawPath(spline([(-.03,.030),(.03,.028)],False),strk(lo,w*.45))
                if q.get('lash'):[c.drawLine(-.062+d,-.006-d*.6,-.092+d,-.030-d*.9,strk(INK,.010)) for d in(0,.018)]
            c.restore();c.save();c.translate(x+.004,-.128-.032*f['by']);c.rotate(f['ba']*(1 if n else -1));c.drawPath(taper(resamp([(-.078*s,.016),(-.02*s,-.012),(.072*s,.004)],14),[.009*q.get('bw',1),.019*q.get('bw',1),.010*q.get('bw',1)] if n else [.013*q.get('bw',1),.017*q.get('bw',1),.007*q.get('bw',1)]),fillp(q.get('brow',hd)));c.restore()
        n=q.get('nose',1.);c.drawPath(taper(resamp([(.165+lk,-.075),(.178+lk*1.5,.0),(.222*n**.5+lk*2,.075*n),(.243*n**.5+lk*2,.112*n),(.205+lk*2,.140*n),(.158+lk*1.6,.128*n)],26),[.003,.007,.008,.009,.004]),fillp(lo));c.drawPath(ell(.176+lk*1.7,.128*n,.011,.007),fillp(lo,.9))
        x,y,mw,mo,mc=.150+lk*1.4,.268*q.get('long',1.),.080*f['mw'],f['mo'],f['mc']
        if mo<.12:c.drawPath(taper(resamp([(x-mw,y-.020*mc),(x,y+.012*mc),(x+mw*.72,y-.016*mc)],16),[.004,.009,.004]),fillp(lo));c.drawPath(spline([(x-.03,y+.045),(x+.028,y+.043)],False),strk(lo,w*.45,.6))
        else:
            h=.075*mo;m=spline([(x-mw,y-.020*mc),(x-mw*.3,y-.018+.006*mc),(x+mw*.72,y-.016*mc),(x+mw*.45,y+h*.85),(x-mw*.05,y+h),(x-mw*.6,y+h*.65)],True,.85);c.drawPath(m,strk(INK,w*1.1));c.save();c.clipPath(m,skia.ClipOp.kIntersect,True);c.drawPaint(fillp('4A1428'));c.drawPath(ell(x,y+h*1.05,mw*.6,h*.42),fillp('D9566A'))
            if f['teeth']>.4:c.drawRect(skia.Rect.MakeLTRB(x-mw,y-.05,x+mw,y+h*.22),fillp('FFFDF6'))
            c.restore()
        for z in q.get('lines',()):c.drawPath(spline(z,False),strk(lo,w*.55,.75))
        c.restore()
    pen.free(feat)
    if q.get('tache'):
        x,y=.150+lk*1.5,.215*q.get('long',1.);b=.02*f['mo'];pen.part(T(join([spline([(x+.012,y-.012),(x-.05,y-.012),(x-.115,y+.030+b),(x-.150,y+.010+b*.5),(x-.100,y+.055+b),(x-.03,y+.045),(x+.012,y+.025)],True,.8),spline([(x+.0,y-.012),(x+.045,y-.012),(x+.090,y+.026+b),(x+.112,y+.008+b*.5),(x+.080,y+.050+b),(x+.03,y+.043),(x+.0,y+.025)],True,.8)])),*q['tache'],.2,.55,0,0)
    if q.get('beard'):pen.part(T(spline([(-.18,.02),(-.13,.15),(-.02,.185),(.06,.185),(.15,.20),(.23+lk,.185),(.285,.12),(.275,.34),(.19,.54+.03*f['mo']),(.05,.57+.03*f['mo']),(-.12,.42),(-.20,.20)],True,.8)),*q['beard'],.7,.7,0,1);pen.free(lambda c:(c.save(),c.concat(M),c.drawPath(ell(.150+lk*1.4,.285,.070*f['mw'],.012+.045*f['mo']),fillp('5A1A2C')),c.restore()))
    if q.get('front'):
        for z in q['front'](lag):
            pp,cc=(z if isinstance(z,tuple) and not isinstance(z[0],(int,float)) else (z,(hr,hd)));pen.part(T(pp),*cc,.55,.65)
    if q.get('glasses'):
        def gl(c):
            c.save();c.concat(M);g=q['glasses']
            for x,a in((.052+lk,.092),(.226+lk*1.3,.062)):c.drawPath(ell(x,-.028,a,.088),fillp('FFFFFF',.20));c.drawPath(ell(x,-.028,a,.088),strk(g,.019))
            c.drawPath(spline([(.142+lk,-.035),(.155+lk,-.045),(.168+lk*1.2,-.035)],False),strk(g,.017));c.drawLine(-.040+lk,-.04,-.18,-.045,strk(g,.017));c.drawLine(.02+lk,-.085,-.0+lk,-.045,strk('FFFFFF',.012,.9));c.restore()
        pen.free(gl)
    if q.get('ring'):pen.part(T(ell(-.175,.135,.022,.028)),'FFD75E','C0862A',.1,.5)
# hair: functions of lag (how far the wind and the last move bend it)
def swept(l):   # high, brushed back in big soft waves
    return[spline([(.27,-.30),(.30,-.46),(.20,-.62),(.02,-.665),(-.20,-.62),(-.37-l*.05,-.50),(-.46-l*.08,-.30),(-.43-l*.10,-.12),(-.355-l*.12,.04),(-.27,.07),(-.23,-.05),(-.205,-.20),(-.10,-.285),(.05,-.30),(.17,-.335)],True,.85),(spline([(.24,-.44),(.10,-.545),(-.10,-.53),(-.28,-.40),(-.12,-.475),(.08,-.485)],True,.8),('FFFFFF','E6DCC6')),(spline([(-.20,-.42),(-.35,-.28),(-.385-l*.06,-.08),(-.31,-.24)],True,.8),('FFFFFF','E6DCC6'))]
def tufts(l):return[spline([(-.17,-.17),(-.26,-.22),(-.39,-.20),(-.45-l*.05,-.06),(-.40-l*.05,.08),(-.29,.11),(-.215,.03),(-.20,-.07)],True,.9),spline([(-.10,-.485),(.0,-.56-.02*l),(.10,-.60),(.06,-.535),(.16,-.545),(.09,-.475)],True,.7)]
def bun(l):return[spline([(.285,-.22),(.25,-.42),(.07,-.545),(-.16,-.54),(-.36,-.42),(-.415,-.20),(-.37,.0),(-.24,.03),(-.205,-.12),(-.06,-.24),(.12,-.29),(.24,-.28)],True,.85),ell(-.36-l*.03,-.52+abs(l)*.02,.155,.145)]
def bob(l):return[spline([(.29,-.17),(.27,-.40),(.08,-.55),(-.18,-.545),(-.39,-.40),(-.45,-.12),(-.43-l*.1,.20),(-.30-l*.12,.33),(-.15-l*.1,.30),(-.17,.05),(-.19,-.13),(-.05,-.21),(.14,-.215)],True,.85)]
def afro(l):return[join([ell(-.10-l*.02,-.33,.36,.33),ell(-.30-l*.02,-.10,.20,.26),ell(.12,-.40,.21,.18)])]
def short(l):return[spline([(.275,-.27),(.29,-.42),(.16,-.56),(-.06,-.585),(-.27,-.50),(-.40,-.30),(-.39,-.08),(-.30,.02),(-.225,-.04),(-.20,-.20),(-.02,-.30),(.13,-.32)],True,.8)]
def crop(l):return[spline([(.27,-.33),(.22,-.45),(.05,-.525),(-.17,-.50),(-.345,-.36),(-.385,-.14),(-.30,.0),(-.225,-.03),(-.19,-.22),(-.04,-.33),(.14,-.355)],True,.9)]
def longb(l):return spline([(.10,-.50),(-.20,-.52),(-.44,-.30),(-.50-l*.1,.10),(-.52-l*.25,.52),(-.40-l*.3,.80),(-.20-l*.25,.72),(-.02-l*.1,.45),(.0,.0)],True,.85)
def cap_(l):return[(spline([(.30,-.24),(.27,-.45),(.05,-.60),(-.20,-.58),(-.39,-.40),(-.42,-.21),(-.10,-.265)],True,.8),('3E7FA8','235070')),(spline([(.10,-.285),(.30,-.29),(.52,-.215),(.44,-.17),(.26,-.215),(.10,-.225)],True,.8),('2E6288','1B4058'))]
def beanie(l):return[(spline([(.285,-.22),(.29,-.42),(.10,-.66),(-.10,-.70),(-.33,-.52),(-.42,-.20),(-.12,-.23)],True,.85),('D8503E','963040')),(spline([(.305,-.19),(.30,-.31),(-.08,-.34),(-.42,-.27),(-.425,-.15),(-.08,-.21)],True,.6),('F0EAF6','B4AACB'))]
LOOK=dict(
 crane=dict(skin=('D9A074','A8654E'),hair=('F6EFD8','C9B58E'),front=swept,tache=('F6EFD8','C9B58E'),brow='D8C79A',bw=1.2,iris='4A8FA8',long=1.06,chin=1.03,nose=1.12,lines=[[(-.03,-.0+.05),(-.055,.075)],[(.075,.17),(.055,.24)]],line='5A2A2A'),
 quill=dict(skin=('C68E66','93583F'),hair=('8A8890','5C5A68'),front=tufts,glasses='2A2032',brow='6A6872',bw=1.3,iris='4A3828',nose=1.22,jaw=.95,lines=[[(.02,-.30),(.12,-.315),(.21,-.30)],[(.03,-.245),(.13,-.26),(.22,-.245)],[(.07,.17),(.045,.25)]],line='4A2420'))
BL=dict(ht=1.42,R=.0,neck=.16,nw=1.05,sw=.36,hw=.235,ua=.60,fa=.57,ul=.80,ll=.79,aw=(.125,.112,.100),fw=(.07,.06),lw=(.150,.125,.112),sk=('D9A074','A8654E'),top=('6A3EA8','422070'),shirt=('F6F1FF','B9AFD0'),leg=('3A3358','211B3A'),shoe=('2A2438','15101F'),acc=('F2C14E','B07E28'),sleeve=.90,hem=0.,hk=.92,cuff=0,cuffa=('F6F1FF','B9AFD0'),foot='flat')
def coatdeco(c,j):   # white collar, red tie, gold lapels, buttons
    n,m,s,u,cx,ink=j['neck'],j['m'],j['side'],j['up'],j['cx'],j['ink'];q=lambda a,b:n+s*a+u*b+cx*min(1,-b*1.2)
    c.drawPath(spline([q(-.17,.06),q(.17,.06),q(.10,-.36),q(.035,-.70),q(-.035,-.70),q(-.10,-.36)],True,.6),fillp('F6F1FF'));t=spline([q(-.045,-.10),q(.045,-.10),q(.030,-.17),q(.060,-.52),q(.0,-.62),q(-.060,-.52),q(-.030,-.17)],True,.5);c.drawPath(t,strk(ink,.03));c.drawPath(t,fillp('E23B4E'))
    for d in(-1,1):
        l=spline([q(d*.13,.07),q(d*.265,-.05),q(d*.24,-.30),q(d*.275,-.36),q(d*.13,-.58),q(d*.03,-.76),q(d*.055,-.42)],True,.45);c.drawPath(l,strk(ink,.030));c.drawPath(l,fillp('F2C14E'))
    c.drawPath(spline([q(.0,-.74),q(.015,-1.0),q(.0,-1.6)],False),strk(ink,.026));[(c.drawPath(ell(*q(.075,-b),.030,.030),fillp('F2C14E')),c.drawPath(ell(*q(.075,-b),.030,.030),strk(ink,.016))) for b in(.90,1.10,1.30)]
def coll(pen,n,u,s,cx,k=1.,c=('F6F1FF','B9AFD0')):
    for d in(-1,1):pen.part(poly([n+u*.13*k+s*d*.03+cx*.3,n+u*.13*k+s*d*.13*k,n+u*-.02*k+s*d*.20*k+cx*.2,n+u*-.15*k+s*d*.13*k+cx*.5,n+u*-.05*k+s*d*.01+cx*.6]),*c,.3,.7)
def jumperdeco(c,j):
    n,m,s,u,cx=j['neck'],j['m'],j['side'],j['up'],j['cx']
    for r,cc in((-.42,'C9A24A'),(-.54,'5E6E3A'),(-.66,'C9A24A')):
        L=[n+s*x+u*(r+.035*(1 if i%2 else -1))+cx*.5 for i,x in enumerate(np.linspace(-.5,.5,15))];c.drawPath(spline(L,False,.05),strk(cc,.035))
    c.drawPath(taper(np.array([j['a']-s*.1,j['b']+s*.1])+u*.05,[.055,.055],False),fillp('5E4A2C'))
class Human:
    def __init__(s,look,H=.74,flip=1,coat=None,col=True,**b):
        s.q=LOOK[look] if isinstance(look,str) else look;s.H=H*1.13;s.fl=flip;s.B=dict(BL,sk=s.q['skin'],**b);s.ct=coat;s.col=col;s.tail=[Chain([(0,0),(d*.05,.34),(d*.09,.70),(d*.12,1.02)],1.4,(46,14),.93) for d in(-1,1)] if coat else None;s.lx=None;s.lag=0.;s.lv=0.
    def __call__(s,pen,p,f,g,dt=1/30,wind=(0,0),front='both',held=None,W=(0,0),k=1.):
        B=s.B
        def under(pen,j):
            if not s.ct:return
            h,sd,up,w=j['hip'],j['side'],j['up'],j['w'];r=rot(p['lean']*.6);A,C=[t.step(h+sd*d*B['hw']*1.05+np.asarray(W)/k,r,dt,wind)-np.asarray(W)/k for t,d in zip(s.tail,(-1,1))];m=(A[-1]+C[-1])/2+V(0,.03);A[0]+=V(0,-.10);C[0]+=V(0,-.10)
            pen.part(spline(list(A)+[m]+list(C[::-1]),True,.8),*B['top'],1.1);cx=j['yw']*.15
            pen.free(lambda c:c.drawPath(spline([(A[0]+C[0])/2+sd*cx,(A[1]+C[1])/2+sd*cx*.8,(A[2]+C[2])/2+sd*cx*.6,m+sd*cx*.5],False),strk(pen.ink,.026)))
        B['under']=under
        def head(c):
            r=p['lean']*.35+p['nr'];x=c[0]+W[0]/k;v=0. if s.lx is None else (x-s.lx)/dt;s.lx=x;s.lv+=((v*.35+p['nr']*.02+wind[0]*.10-s.lag)*180-s.lv*13)*dt;s.lag+=s.lv*dt;l=max(-2.2,min(2.2,s.lag*s.fl))
            humanhead(pen,c+rot(r)@V(0,-s.H*.40),s.H,r,f,s.q,s.fl,p['fy'],0,l)
        n,u,sd=body(pen,p,B,'plain',*g,lambda c:(coll(pen,c-rot(p['lean'])@V(0,-1)*.16,rot(p['lean'])@V(0,-1),rot(p['lean'])@V(1,0),rot(p['lean'])@V(1,0)*p['yaw']*.17,1.25 if s.ct else .8) if s.col else 0,head(c)),front,held);return n
class HActor(Actor):
    def _go(s,dt):
        F,T=s.F,s.talk;s.F=();s.talk=();super()._go(dt);s.F,s.talk=F,T;t=s.t;f=dict(HF)
        for q in F:
            if q[0]<=max(0,t):f=hface(q[1]) if isinstance(q[1],str) else hface(**q[1])
        a=getattr(s,'hf',None) or dict(f);u=1-math.exp(-dt*20);s.hf={z:a[z]+(f[z]-a[z])*u for z in f};o=dict(s.hf)
        for a,fn in T:
            v=fn(t-a)
            if v and v!='rest':o.update(HV[v])
        if (t+s.seed*.9)%3.1<.10:o['lid']=1.
        s.f=o
def crane(flip=1):return Human('crane',.78,flip,'long',deco=coatdeco)
def quill(flip=1):return Human('quill',.74,flip,None,top=('7E6A3C','4E4024'),leg=('4A4658','2A2738'),ht=1.36,ul=.79,ll=.79,hk=.9,deco=jumperdeco,cuffa=('5E4A2C','3C2E1A'),sleeve=.88)
SK=[('F2C6A4','C48A74'),('D9A074','A8654E'),('9A6244','643A2C'),('6A4030','40241F'),('F6D4B8','CF9A84')];HR=[('2A2230','140F1C'),('5A3424','331C16'),('C8762E','8A4420'),('E8C46A','B0863A'),('8A8890','5C5A68')]
def passer(i):   # a new stranger every time
    r=np.random.default_rng(900+i);h=[short,bob,afro,bun,crop,cap_,beanie][i%7];q=dict(skin=SK[(i*3)%5],hair=HR[(i*2+1)%5],front=h,iris=['4A3828','3E7FA8','4E8A4E'][i%3],jaw=r.uniform(.9,1.1),chin=r.uniform(.96,1.05),nose=r.uniform(.85,1.2),bw=r.uniform(.8,1.3));q.update(dict(back=longb) if i%7==4 and i%2 else {});q.update(dict(glasses='2A2032') if i%5==2 else {});q.update(dict(ring=1) if i%3==0 else {});q.update(dict(beard=HR[(i*2+1)%5]) if i%7==5 else {})
    C=[('3E8F8A','235C60'),('E2604A','9C3444'),('F0A63C','B06A2A'),('4A6AB8','2A3E78'),('8A5AB0','56347A'),('E8E2F2','A9A0C4'),('5E9A56','376040')];L=[('3A3F60','20233C'),('6A5040','42302A'),('2E3450','191C30'),('80808E','53536A')]
    return Human(q,.72,1 if r.random()<.5 else -1,None if i%3 else 'c',top=C[(i*4)%7],leg=L[i%4],shoe=[('F0ECF6','A9A2C0'),('3A2A30','1C1218')][i%2],ht=r.uniform(1.28,1.45),ul=r.uniform(.76,.82),ll=.79,sw=r.uniform(.31,.40),hw=r.uniform(.21,.27),cuffa=C[(i*4+2)%7],col=i%2==0,hk=.88)
