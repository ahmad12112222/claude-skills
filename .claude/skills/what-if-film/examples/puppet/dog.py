"""Duke.  Units: his shoulder is about .70 high.  Faces right; flip=1 turns him round."""
from puppet import *
FUR,CRM,DRK='8E98B8','F6EEE4','4E5680'
class Dog(Pup):
    def __init__(s):s.o={};s.a=dict(R=.27)
    def begin(s,c,x,y,H,flip):
        s.c=c;s.k=H;s.org=V(0,0);s.lw=max(1.5,.0118*H);s.tilt=0;s.t=0;s.sd=0;c.save();c.translate(x,y);c.scale(-1 if flip else 1,1)
    def sh(s,w=.62,x=0,a=.45):s.c.drawOval(skia.Rect((x-w)*s.k,-.05*s.k,(x+w)*s.k,.055*s.k),skia.Paint(Color=C('1A1040',a),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,.022*s.k)))
    def leg(s,a,k,f,w=.150,far=0,ro=0):   # hip, knee, paw
        col=mix(FUR,'14066A',.26) if far else FUR;cr=mix(CRM,'14066A',.18) if far else CRM;s.shape(s.tube([a,k,V(*f)+V(0,.050+w*.5)],w,1),col,edge=.022)
        q=lambda x,y:V(*f)+rot(V(x,y),ro);s.shape(s.path([q(-.085,0),q(-.095,.055),q(-.03,.105),q(.075,.095),q(.130,.045),q(.120,0)],1,.9),cr,edge=.012,hi=.05);[s.ln([q(.035+.045*j,.052),q(.045+.045*j,.004)],.7) for j in(0,1)]
    def dhead(s,hc,tilt=0,t=.35,lid=.6,ang=14,mouth=0,look=(0,0),brow=0,hat=0,ear=0,sleep=0,cross=0,R=.285,tongue=0,hold=None,wob=0):
        s.hd=V(*hc);s.tilt=tilt;s.a['R']=R;h=s.h;mx=t*.42
        for q in(-1,1):   # ears that flop
            b=h(q*.66+t*.06,.72);z=s.path([h(q*.42+t*.06,.86),h(q*.80+t*.05,1.02+ear*.25),h(q*1.22+t*.04+q*ear*.2,.66+ear*.5),h(q*1.28+t*.03+q*ear*.15,.22+ear*.55),h(q*1.02+t*.04,.34+ear*.25),h(q*.86+t*.05,.52)],1,.9);s.shape(z,DRK if q>0 else FUR,edge=.016,w=1.)
        z=s.path([h(-.94,.38),h(-.66,.88),h(0,1.0),h(.66,.88),h(.94,.38),h(1.02,-.18),h(.86,-.62),h(0,-.86),h(-.86,-.62),h(-1.02,-.18)],1,.95)
        def patch():s.fill(s.path([h(.02+mx*.6,.95),h(.98,.9),h(1.1,.1),h(.60+mx*.6,-.10),h(.16+mx*.6,.18)],1,.9),DRK);s.dash(h(-.46,.72),h(-.18,.82),.020,al=.5)
        s.shape(z,FUR,edge=.034,inner=patch,w=1.1)
        # lower jaw: an underbite you can see from next door
        op=mouth;jy=-.62-.42*op;z=s.path([h(mx-.56,-.42),h(mx-.60,jy+.06),h(mx-.34,jy-.20),h(mx,jy-.26),h(mx+.34,jy-.20),h(mx+.60,jy+.06),h(mx+.56,-.42)],1,.95);s.shape(z,CRM,edge=.016,w=1.05)
        if op>.08:
            z=s.path([h(mx-.46,-.42),h(mx-.46,jy+.10),h(mx-.20,jy-.06),h(mx+.20,jy-.06),h(mx+.46,jy+.10),h(mx+.46,-.42)],1,.8);s.c.save();s.c.clipPath(z,doAntiAlias=True);s.fill(z,'3A0838');s.fill(s.oval(h(mx,jy+.02),R*.32,R*.20),'F0668A');s.c.restore();s.line(z,.8)
        for q in(-1,1):   # fangs, pointing up
            x,y=mx+q*.33,(-.50-.30*op if op>.08 else -.58);z=s.path([h(x-.075,y-.10),h(x+q*.01,y+.17),h(x+.075,y-.10)],1,.2);s.fill(z,'FFFFFF');s.line(z,.75)
        if tongue:z=s.path([h(mx+.06,-.56),h(mx+.02,-.98),h(mx+.16,-1.10),h(mx+.30,-.98),h(mx+.28,-.56)],1,.9);s.shape(z,'F0668A','B83A6A',edge=.010,w=.8)
        if hold:hold(h,mx)
        lo=.05*wob
        for q in(-1,1):z=s.path([h(mx+q*.02,-.04),h(mx+q*.34,.08),h(mx+q*.66,-.10),h(mx+q*.74,-.42-lo*q),h(mx+q*.52,-.62-lo*q),h(mx+q*.20,-.52),h(mx,-.34)],1,.95);s.shape(z,CRM,edge=.018,w=1.0);[s.fill(s.oval(h(mx+q*(.30+.13*j),-.28-.08*(j%2)),R*.022,R*.022),LN,.7) for j in(0,1,2)]
        z=s.path([h(mx-.23,.10),h(mx,.17),h(mx+.23,.10),h(mx+.17,-.07),h(mx,-.17),h(mx-.17,-.07)],1,.95);s.shape(z,'2A1D55','0C0430',edge=.008,hi=0,w=.9);s.dash(h(mx-.11,.09),h(mx+.02,.115),.016,al=.8)
        for q in(-1,1):
            cx,cy=mx*1.05+q*.40+look[0]*.08+(-q*.05 if cross else 0),.36+look[1]*.07;w,hh=.150,.185
            if sleep:s.ln([h(cx-w*1.1,cy+.02),h(cx,cy-.07),h(cx+w*1.1,cy+.02)],1.6);continue
            s.fill(s.oval(h(cx,cy),R*(w+.035),R*(hh+.03)),'FFFFFF' if cross else FUR if q<0 else DRK);e=s.oval(h(cx,cy),R*w,R*hh);s.c.save();top=cy+hh*(2*min(1,lid)-1);sl=-q*ang*.010
            if lid<1:s.c.clipPath(s.path([h(cx-.4,top-q*sl*.4),h(cx+.4,top+q*sl*.4),h(cx+.4,cy-.6),h(cx-.4,cy-.6)],1,0),doAntiAlias=True)
            if cross:s.fill(e,'FFFFFF');s.line(e,.9);s.fill(s.oval(h(cx-q*.05+look[0]*.04,cy+look[1]*.07),R*.075,R*.085),LN);s.fill(s.oval(h(cx-q*.05-.03+look[0]*.04,cy+.03+look[1]*.07),R*.024,R*.026),'FFFFFF')
            else:s.fill(e,LN);s.c.clipPath(e,doAntiAlias=True);s.fill(s.oval(h(cx,cy-hh*.9),R*w*1.05,R*hh*.60),'F2B01E',.95,.008);s.fill(s.oval(h(cx-w*.3,min(cy+hh*.38,top-.07)),R*.050,R*.054),'FFFFFF');s.fill(s.oval(h(cx+w*.32,cy-hh*.36),R*.026,R*.028),'FFFFFF')
            s.c.restore()
            if lid<1:s.ln([h(cx-w*1.15,top-q*sl*w*1.1),h(cx+w*1.15,top+q*sl*w*1.1)],1.3)
        for q in(-1,1):cx=mx*1.05+q*.40;d=ang*.0075;by=.36+.30+.08*brow;s.fill(s.tube([h(cx-q*.18,by-d),h(cx,by+.035),h(cx+q*.20,by+d)],R*.095),LN)
        if hat:s.party(h,hat,mx*.3)
    def party(s,h,a=1,x=0):   # a paper hat on elastic
        R=s.a['R'];s.ln([h(x-.36,.90),h(x-.90,-.1),h(x-.72,-.70)],.6);s.ln([h(x+.36,.90),h(x+.90,-.1),h(x+.72,-.70)],.6);z=s.path([h(x-.40,.86),h(x+.02,1.86),h(x+.42,.86),h(x,.78)],1,.12)
        def st():[s.fill(s.path([h(x-.6,.80+.30*j),h(x+.6,1.02+.30*j),h(x+.6,1.15+.30*j),h(x-.6,.93+.30*j)],1,0),'F6C445') for j in range(4)];s.dash(h(x-.16,1.06),h(x-.03,1.50),.014,al=.6)
        s.shape(z,'F0508A','7A1A6A',edge=.016,inner=st,w=1.)
        z=s.path([h(x+.02+.17*(1+.35*(i%2))*math.cos(i*math.pi/8),1.88+.17*(1+.35*(i%2))*math.sin(i*math.pi/8)) for i in range(16)],1,.3);s.shape(z,'35C0D8',edge=.006,w=.9)
    def collar(s,a,b,w=.085):
        z=s.tube([a,(V(*a)+V(*b))/2+V(.02,-.035),b],w,1);s.shape(z,'E2263C',edge=.012,w=1.);m=(V(*a)+V(*b))/2+V(.03,-.10);s.fill(s.oval(m,.045,.05),'F6C445');s.line(s.oval(m,.045,.05),.8)
    def end(s):s.c.restore()
    def stand(s,c,x,y,H,flip=0,t=0.,run=None,crouch=0,bark=0,**k):   # side on: standing, or galloping when run is a phase
        s.begin(c,x,y,H,flip);(s.sh(.66,.05) if k.pop('sha',1) else 0);ph=(run or 0)*2*math.pi;p=0 if run is None else 9*math.sin(ph+.4);by=0 if run is None else .05*math.sin(ph*1+1.9)+.03;by-=.10*crouch;br=.006*math.sin(t*4)
        B=lambda x_,y_:V(0,.46+by)+rot(V(x_,y_-.46),p)
        if run is None:F=dict(hf=(-.40,0),hn=(-.30,0),ff=(.30,0),fn=(.42,0));ro=dict(hf=0,hn=0,ff=0,fn=0)
        else:
            F={};ro={}
            for n,x0,o in(('hn',-.34,2.5),('hf',-.42,2.95),('fn',.40,0.),('ff',.32,.45)):q=ph+o;F[n]=(x0+.36*math.cos(q),.17*max(0,-math.sin(q))+by*.4);ro[n]=-38*max(0,-math.sin(q))
        kn=lambda a,f,d,b:(V(*a)+V(*f))/2+V(d,b)
        s.leg(B(-.36,.40),kn(B(-.36,.40),F['hf'],.05,.04),F['hf'],far=1,ro=ro['hf']);s.leg(B(.28,.44),kn(B(.28,.44),F['ff'],-.03,0),F['ff'],far=1,ro=ro['ff'])
        tl=.18*math.sin(t*22) if k.pop('wag',0) else .04*math.sin(t*3);s.shape(s.tube([B(-.50,.56),B(-.60,.68+tl*.4),B(-.62+tl*.4,.80)],.062,1),FUR,edge=.010)
        z=s.path([B(-.53,.52),B(-.42,.67+br),B(-.08,.66+br),B(.26,.76+br),B(.52,.72),B(.60,.48),B(.44,.24),B(.10,.26-br),B(-.20,.31),B(-.46,.30)],1,1.);s.shape(z,FUR,edge=.044,inner=lambda:(s.fill(s.path([B(.62,.62),B(.44,.56),B(.34,.30),B(.44,.18),B(.7,.3)],1,1.),CRM),s.fill(s.path([B(-.40,.72),B(-.12,.72),B(-.10,.50),B(-.34,.46),B(-.48,.56)],1,1.),DRK),s.dash(B(-.02,.63),B(.18,.68),.022,al=.45)),w=1.1)
        s.leg(B(-.30,.38),kn(B(-.30,.38),F['hn'],.07,.04),F['hn'],w=.175,ro=ro['hn']);s.leg(B(.36,.42),kn(B(.36,.42),F['fn'],-.03,0),F['fn'],w=.160,ro=ro['fn'])
        hx=B(.60,.90-.10*crouch)+V(.05*bark,.02*bark);s.collar(B(.36,.80),B(.66,.66));k.setdefault('t',.55);k.setdefault('ear',0 if run is None else .45+.3*math.sin(ph));s.dhead(hx,**k);hd=s.P(hx);s.end();return hd
    def sleep(s,c,x,y,H,flip=0,t=0.,br=None,hat=0,wake=0,**k):   # a warm grey hill with a head on the end.  br: 0 empty .. 1 full of air
        s.begin(c,x,y,H,flip);s.sh(.74,.06);b=.5-.5*math.cos(t*2.1) if br is None else br;u=.085*b
        s.shape(s.tube([(-.62,.14),(-.80,.09),(-.92,.13)],.062,1),FUR,edge=.010)
        z=s.path([(-.68,.02),(-.74,.24),(-.54,.46+u*.8),(-.18,.54+u*1.3),(.18,.50+u),(.42,.34+u*.3),(.46,.06),(.2,0),(-.4,0)],1,1.);s.shape(z,FUR,edge=.05,inner=lambda:(s.fill(s.path([(-.60,.50+u),(-.22,.62+u*1.3),(-.12,.36+u),(-.40,.26),(-.62,.34)],1,1.),DRK),s.dash((-.06,.47+u*1.1),(.16,.44+u),.024,al=.45),s.fill(s.path([(-.5,-.02),(.4,-.02),(.3,.07),(-.4,.07)],1,1.),CRM)),w=1.1)
        s.shape(s.path([(-.60,.0),(-.62,.18),(-.42,.28),(-.24,.20),(-.20,.02)],1,1.),FUR,edge=.026);s.shape(s.path([(-.36,0),(-.36,.06),(-.26,.105),(-.12,.09),(-.08,.03),(-.10,0)],1,.9),CRM,edge=.010)
        s.shape(s.path([(.30,0),(.30,.07),(.50,.12),(.80,.10),(.86,.04),(.82,0)],1,.9),CRM,edge=.012);s.collar((.30,.44+u*.3),(.46,.16));k.setdefault('sleep',1);k.setdefault('t',.35);k.setdefault('ang',4);k.setdefault('wob',.5*math.sin(t*2.1));hx=V(.62,.325+u*.12);s.dhead(hx,tilt=k.pop('tilt',7),hat=hat,**k);hd=s.P(hx);nose=s.P(s.h(.62,-.05));m=s.c.getTotalMatrix();s.end();f=-1 if flip else 1;return (x+f*hd.x(),y+hd.y()),(x+f*nose.x(),y+nose.y())
    def sit(s,c,x,y,H,flip=0,t=0.,**k):   # facing us
        s.begin(c,x,y,H,flip);s.sh(.46);br=.008*math.sin(t*4)
        s.shape(s.tube([(.34,.08),(.52,.10),(.60,.22+.05*math.sin(t*9))],.062,1),FUR,edge=.010);[s.shape(s.path([(q*.20,.0),(q*.44,.0),(q*.50,.16),(q*.40,.34),(q*.20,.30)],1,1.),FUR,edge=.024) for q in(-1,1)]
        z=s.path([(-.36,.06),(-.38,.36),(-.30,.62+br),(0,.72+br),(.30,.62+br),(.38,.36),(.36,.06),(0,.02)],1,1.);s.shape(z,FUR,edge=.04,inner=lambda:s.fill(s.path([(-.20,.62),(.20,.62),(.22,.24),(0,.12),(-.22,.24)],1,1.),CRM),w=1.1)
        for q in(-1,1):s.leg((q*.17,.40),(q*.18,.22),(q*.17-.02,0),w=.150);s.shape(s.path([(q*.30,0),(q*.30,.07),(q*.40,.10),(q*.54,.06),(q*.54,0)],1,.9),CRM,edge=.010)
        s.collar((-.24,.70+br),(.24,.70+br));k.setdefault('t',0.);hx=V(0,.93+br);s.dhead(hx,**k);hd=s.P(hx);s.end();return hd
duke=Dog()
