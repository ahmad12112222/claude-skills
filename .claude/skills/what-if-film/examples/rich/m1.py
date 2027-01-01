"""THE MUM FILM, the first minute.   m1.py - shot:frame ..  |  m1.py seg shot,shot,..  |  m1.py tl"""
import sys;AR=sys.argv[:];src_=open('mumframes.py').read().split("def f1():")[0];sys.argv=['x'];exec(src_);sys.argv=AR
import mumtest as MT;from mumtest import *;from gait import gait
CUE=dict(a1=('narS',0.04,2.46),a2=('narS',3.2,4.84),a3=('narS',5.02,6.4),a4=('narS',7.66,8.68),a5=('narS',9.4,13.4),a6=('narS',15.0,17.42),a7=('narS',18.06,19.84),a8=('narS',20.42,23.32),a9=('narS',24.26,25.5),a10=('narS',25.98,27.04),a11=('narS',27.48,28.58),a12=('narS',29.76,32.0),a13=('narS',32.52,34.74),a14=('narS',36.0,40.58),a15=('narS',41.12,42.04),b1=('narS',42.92,47.12),b2=('narS',47.96,51.9),u1=('mumS',.08,1.30),u2=('mumS',2.46,4.10),k1=('inkS',.02,1.62),t1=('tifS',.0,2.10),p1=('posS',.16,1.78))
CUE.update({'r_'+k:v for k,v in MT.CUE.items()});MT.CUE.update(CUE);BD='../bld/sd/'
FE=dict(e=(0,-4.6,1.45),g=(0,4,1.35),ln=30);TIN=Cast(**INKU);TM=Cast(**dict(MUM,shoe=('4AB8C0','4AB8C0')));TT=Cast(**TIFF);TP=Cast(**POSY);TL_=Cast(**PELL);TG=Cast(**dict(TARQ));TJ=Cast(**JO)
EX=[Cast(**dict(age='woman',hair='bob',hairc='3A5A8A',top='cardi',topc='5AA86A',legc='3A3A6A',eye='C87A2A',lash=1)),Cast(**dict(age='woman',hair='afro',hairc='4A2C40',top='hoodie',topc='8A5AD8',cord='F6C445',legc='3A4A7A',eye='8A5A2A',lash=1))]
_pc={}
def P0(n,blur=0,gain=1.06):
    k=(n,blur,gain)
    if k not in _pc:
        f=BD+n+'.png';f=f if os.path.exists(f) else '../bld/sdt/'+n+'.png';m=cv2.imread(f);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32);x=m/255;g=x.mean(2,keepdims=True);x=np.clip(g+(x-g)*1.08,0,1);m=np.clip(x*gain,0,1)*255;_pc[k]=cv2.GaussianBlur(m,(0,0),blur) if blur else m
    return _pc[k]
def FP(x,y):return proj(x,y,0,**FE)   # a spot on the grass: where on the page, and how many pixels a metre is there
def st(L,P,x,y,Hm,**p):X,Y,k=FP(x,y);P.draw(L.c,X,Y,Hm*k,**p);return X,Y,Hm*k
def solo(bg,M_,P,x,y,Hm,s=None,sh=.30,**p):
    L=Layer(M_);X,Y,K=st(L,P,x,y,Hm,**p);z=abs(M_[0,0]);m=lay(L.S);bg=shadowed(bg,castshadow(m,.16*K*z,.02*K*z,sh,15));return put(L,bg,s=(s or K*z/900))
def mood(im,r,glow=1.):   # the world goes the wrong colour
    if r<=0:return im
    g=im.mean(2,keepdims=True);q=(g*.55+im*.45)*np.float32([.47,.34,.78]);yy=np.linspace(1,0,H,dtype=np.float32)[:,None,None];q=q+np.float32([26,10,92])*yy**1.6*glow;return im*(1-r)+q*r
def top(im,f):
    L=Layer();f(L.c);m=lay(L.S);a=m[...,3:]/255;return im*(1-a)+m[...,:3]
def hspoon(L,P,q,rot_=-8,k=1.,egg=1,ey=0,er=0):   # the spoon in a hand, and the egg, which may be somewhere else
    x,y=handpt(P,q);c=L.c;K=P.k/880*k;spoon(c,x-6*K,y-4*K,1.05*K,rot_,0)
    if egg:a=math.radians(rot_);X,Y=x+86*K*math.cos(a),y+86*K*math.sin(a)-20*K;c.save();c.translate(X,Y-ey*K);c.rotate(er);z=skia.Path();z.addOval(skia.Rect(-17*K,-23*K,17*K,23*K));pp(c,z,'FBF2DC',3.2*max(.7,K));c.restore()
def ginv(t,d):return min(1,max(0,t/d))
def star(c,x,y,r,a=1.):c.save();c.translate(x,y);c.drawPath(star4(r),skia.Paint(AntiAlias=True,Color=C('FFF6C0',a)));c.restore()
def puff(c,x,y,r,a=.8,col='E8F0D0'):c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Color=C(col,a),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,r*.35)))
# ------------------------------------------------------------------ the shots
def A1(t,i,d):   # an egg, a spoon, a very bad idea
    b=inked(BD+'egg.png',BD+'egg_id.png',[(0,),(1,),(2,)],4.8,1.04,ks=7) if os.path.exists(BD+'egg_id.png') else P0('egg');u=ez(t/d);im,M_=cam(b,1.06+.14*u,1000-90*u,560-40*u,2.2*math.sin(t*19),1.6*math.sin(t*23),rot_=-1+1.6*u);return air(im,t,i,.10,26)
def feet(c,P,x,y,K,**p):P.draw(c,x,y,K,shadow=0,**p)
def A2(t,i,d):   # gold trainers
    im,M_=cam(P0('low',1),1.05+.08*ez(t/d),960+30*t,560);L=Layer(M_);hop=0 if t<1.02 else 20*math.exp(-(t-1.02)*7)*abs(math.sin((t-1.02)*22))
    feet(L.c,TM,640,965-hop,2500,lft=(-.075,0),rft=(.055,0));m=lay(L.S);im=shadowed(im,castshadow(m,120,20,.3,18));im=put(L,im,s=1.6)
    x=kf(t,[(0,0,2500),(.02,1.0,1135)],lambda u:u*(2-u));dist=(2500-x)/2600;L=Layer(M_)
    if t<1.0:g=gait(dist,-1,0);g.pop('turn',0);feet(L.c,TT,x,985,2600,**{k:v for k,v in g.items() if k in('lft','rft','lfr','rfr','side','walk','bob')})
    else:feet(L.c,TT,1135,985,2600,lft=(-.085,0),rft=(.05,0),turn=-.5)
    m=lay(L.S);im=shadowed(im,castshadow(m,120,20,.3,18));im=put(L,im,s=1.6)
    if t>.96:
        e=t-.96;im=top(im,lambda c:[star(c,990+170*math.cos(a)*min(1,e*6),880+110*math.sin(a)*min(1,e*6),34*max(0,1-e*2.2)) for a in(-2.6,-1.9,-1.2,-.5)])
    return air(im,t,i,.10,20)
def lineup(im,M_,t,who=(1,1),mm=0):
    for j,(x,y) in enumerate(((-2.35,-.9),(2.55,-.75))):im=solo(im,M_,EX[j],x,y,1.66,turn=.2 if j==0 else -.3,lid=blink(t,(.6+.4*j,),1.),mouth='smile' if mm==0 else 'dot',look=(.5 if j==0 else -.6,0 if mm==0 else .8),brow=.3+.8*mm,rh=(.12,.50),rk='grip',lh=(-.17,.42))
    return im
def A3(t,i,d):   # the shove
    h=.52;e=t-h;sk=0 if e<0 else 16*math.exp(-e*9);im,M_=cam(P0('field',1),1.22+.05*ez(t/d)+(.05*over(e/.15) if e>0 else 0),985,575,sk*math.sin(e*70),sk*math.cos(e*64)*.7);im=lineup(im,M_,t)
    p=act(t,[(0,0,dict(turn=.0,lean=0,tilt=0.,look=(0,-.2),lid=1.,brow=.2,hx=0.,rh=(.10,.52),lh=(-.17,.42),lft=(-.055,0),rft=(.055,0))),(h,.16,dict(lean=-22,tilt=-14.,look=(.8,.6),brow=1.2,hx=-.08,rh=(.02,.74),lh=(-.40,.70),arc=.2)),(h+.34,.38,dict(lean=3,tilt=4.,look=(.1,.9),hx=0.,rh=(.12,.56),lh=(-.22,.50))),(h+.80,.3,dict(lean=0,tilt=0.,look=(.6,0),brow=.1))])
    if 0<e<.5:p['rft']=(.055+.02*math.sin(e*6),.10*math.sin(min(1,e/.42)*math.pi))
    L=Layer(M_);X,Y,K=st(L,TM,-.42-.22*ez(e/.3) if e>0 else -.42,-1.2,1.68,mouth='flat' if e<0 else (.8,.8,-.3) if e<.55 else 'smile',sway=0 if e<0 else -.4*math.exp(-e*3)*math.cos(e*11),lk='relax' if e<0 else 'open',rk='grip',**p)
    u=max(0,e-.02);ey=0 if u<=0 or u>.86 else 620*u*(1-u/.86)*1.5;hspoon(L,TM,p['rh'],-8+(26*math.sin(u*5)*math.exp(-u*3) if u>0 else 0),1.,1,ey,ey*.9);m=lay(L.S);im=shadowed(im,castshadow(m,150,18,.30,15));im=put(L,im,s=1.1)
    q=act(t,[(0,0,dict(turn=-.35,lean=0,tilt=0.,look=(-.6,0),lid=.7,brow=.1,hx=0.,rh=(.24,.56),lh=(-.17,.44),ang=6,lft=(-.055,0),rft=(.055,0))),(.12,.30,dict(lean=9,hx=.05,tilt=6.,lh=(-.10,.60))),(h-.10,.14,dict(lean=-15,hx=-.13,tilt=-9.,lh=(-.235,.60))),(h+.30,.40,dict(lean=3,hx=.0,tilt=7.,look=(-.3,.2),lh=(-.14,.50)))]);L=Layer(M_);st(L,TT,kf(t,[(0,0,.66),(.20,h-.20,.20),(h+.10,.45,.56)],lambda u:u*u*(3-2*u) if u<1 else 1),-1.15,1.74,mouth='grin',lk='fist',rk='grip',le=1,sway=.2*math.sin(t*9)*math.exp(-abs(e)*2),**q);hspoon(L,TT,q['rh'],-10);m=lay(L.S);im=shadowed(im,castshadow(m,150,18,.30,15));im=put(L,im,s=1.1)
    if 0<=e<.10:im=top(im,lambda c:streaks(c,t,930,560,34,r0=430))
    return air(im,t,i,.10,20)
def A4(t,i,d):   # oops
    im,M_=cam(P0('field',6),1.42+.10*ez(t/d),1180+20*t,520);L=Layer(M_);p=act(t,[(0,0,dict(turn=-.45,tilt=-5.,lean=4,look=(-.8,0),lid=.7,brow=.3,rh=(.20,.42),lh=(-.20,.46),hx=.0)),(.04,.28,dict(turn=-.20,tilt=8.,lean=-3,lid=1.,brow=1.1,lh=(-.045,.735),arc=.22)),(.62,.34,dict(tilt=-7.,lid=.62,brow=.2,look=(-.7,-.1),lh=(-.24,.66),lean=3)),(1.25,.3,dict(tilt=5.,lid=.5))])
    cu(L.c,TT,1190,560,1150,mouth=say('t1',.0,t,.5,'smirk'),lk='relax' if t<.62 else 'open',sway=.16*math.sin(t*5),ang=5,**p);return air(put(L,im,s=1.4,shade=.66),t,i,.12,24)
def mumcu(t,z,r,p,hh=1500,y=565,x=960,**k):
    im,M_=cam(P0('field',7),z,930,500);im=mood(im,r);L=Layer(M_);cu(L.c,TM,x,y,hh,**p,**k);return im,M_,L
def A5(t,i,d):   # the smile stays where it is
    p=act(t,[(0,0,dict(turn=.25,tilt=3.,look=(.7,0),lid=1.,brow=.3,lean=0)),(.15,.4,dict(turn=.12,tilt=-3.,look=(.4,0),brow=.05))]);im,M_,L=mumcu(t,1.45+.05*ez(t/d),0,p,1150,mouth='smile',sway=.05*math.sin(t*4),lh=(-.17,.42),rh=(.17,.42));return air(put(L,im,s=1.4),t,i,.10,20)
def A6(t,i,d):   # and something starts to sing
    r=ez((t-.3)/1.9);p=act(t,[(0,0,dict(turn=.10,tilt=-3.,look=(.4,0),lid=1.,brow=.05,lean=0,ang=0)),(.55,.9,dict(turn=.0,tilt=0.,look=(.15,0),lid=.56,brow=-.1,ang=12))]);im,M_,L=mumcu(t,1.62+.42*ez(t/d),r,p,1150,mouth='smile',sway=.10*r*math.sin(t*2.2),pupil=1-.55*r,lh=(-.17,.42),rh=(.17,.42))
    im=put(L,im,tint=(1.-.06*r,1-.20*r,1-.02*r),s=1.5,shade=.62+.45*r,rimc=GOLD*(1-r)+np.float32([60,50,255])*r,rim=1+.6*r);im=air(im,t,i,.10*(1-r)+.001,26)
    return top(im,lambda c:[c.drawCircle(960+900*math.sin(j*2.4),1120-((t*210*(.5+(j%5)*.18)+j*97)%1180),3+j%4,skia.Paint(AntiAlias=True,Color=C('FF5A4A',.75*r),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,2.5))) for j in range(26)])
def A7(t,i,d):   # you have heard this before
    im,M_=cam(P0('field',6),1.5+.20*ez(t/d),800,520);im=mood(im,.42);L=Layer(M_);p=act(t,[(0,0,dict(turn=-.25,tilt=3.,look=(-.3,-.7),lid=.85,brow=.1,lean=0)),(.45,.24,dict(tilt=-2.,look=(0,0),lid=1.,brow=1.0,turn=-.05)),(.95,.45,dict(turn=.45,look=(1.,.1),tilt=-6.))]);rh=(.15+.004*math.sin(t*50)*(t>.5),.555)
    cu(L.c,TIN,830,560,1080,mouth='flat' if t<.5 else 'dot',pupil=1-.45*ez((t-.4)/.3),sway=.05*math.sin(t*4),lh=(-.17,.42),rh=rh,rk='grip',**p);hspoon(L,TIN,rh,-6+3*math.sin(t*48)*(t>.5),.95);return air(put(L,im,s=1.4,shade=.68),t,i,.07,24)
def A8(t,i,d):   # posy
    im,M_=cam(P0('field',6),1.45,1260-10*t,520);im=mood(im,.5);L=Layer(M_);p=act(t,[(0,0,dict(turn=.2,tilt=0.,look=(.2,.3),brow=.3,pitch=0.)),(.10,.35,dict(turn=-.25,tilt=7.,look=(-.5,1.),brow=1.,pitch=.10)),(.85,.35,dict(turn=.20,tilt=-6.,look=(.6,1.)))]);cu(L.c,TP,1270,580,1080,mouth=say('p1',.06,t,.1,'dot'),lid=blink(t,(.78,),1.),sway=0,lh=(-.17,.42),rh=(.17,.42),cord=.02*math.sin(t*3),**p);return air(put(L,im,s=1.4,shade=.68),t,i,.07,24)
def splat(c,x,y,e,k=1.):
    g=min(1,e/.07);z=skia.Path();n=22;r=np.random.default_rng(3)
    for j in range(n):a=2*math.pi*j/n;q=(1+(.42 if j%2 else -.1)*r.uniform(.5,1.))*g;X,Y=x+150*k*q*math.cos(a),y+40*k*q*math.sin(a);(z.moveTo if j==0 else z.lineTo)(X,Y)
    z.close();pp(c,smooth(z,30*k),'FDFBF4',4);z=skia.Path();z.addOval(skia.Rect(x-58*k*g,y-30*k*g,x+58*k*g,y+14*k*g));pp(c,z,'F6A81E',4);c.drawOval(skia.Rect(x-34*k,y-22*k,x-6*k,y-10*k),skia.Paint(AntiAlias=True,Color=C('FFF2C0',.9)))
    for j in range(7):a=-2.8+.43*j;u=e;X,Y=x+(240+40*(j%3))*u*3*math.cos(a)*k,y+(520*u*math.sin(a)+1500*u*u)*k;s=10*(1+j%3);z=skia.Path();z.addPoly([skia.Point(X-s,Y),skia.Point(X+s*.6,Y-s),skia.Point(X+s,Y+s*.5)],True);pp(c,z,'F4E4C8',2.5)
def A9(t,i,d):   # the egg
    h=.60;e=t-h;im,M_=cam(P0('low',1),1.10+.10*ez(t/d),960,620,*((14*math.exp(-e*12)*math.sin(e*80),10*math.exp(-e*12)*math.cos(e*70)) if e>0 else (0,0)));im=mood(im,.5);L=Layer(M_);run=ez((t-.95)/.45);sh=run*run*1700;feet(L.c,TIN,560+sh,985-40*math.sin(min(1,run)*math.pi),2650,lft=(-.085+.30*run,.10*run),rft=(.085-.22*run,.05*math.sin(run*3)),turn=.9 if run>.02 else 0,lean=0);m=lay(L.S);im=shadowed(im,castshadow(m,120,20,.25,18));im=put(L,im,s=1.5)
    L=Layer(M_);c=L.c
    if e<0:u=t/h;c.save();c.translate(1120,-120+1080*u*u);c.rotate(260*u);z=skia.Path();z.addOval(skia.Rect(-62,-84,62,84));pp(c,z,'FBF2DC',5);c.restore();c.save();c.translate(1290,-260+1150*u*u);c.rotate(-340*u);spoon(c,-60,0,2.1,0,0);c.restore()
    else:splat(c,1120,952,e,1.25);c.save();c.translate(1400,962-60*abs(math.sin(min(1,e/.3)*math.pi)));c.rotate(-340+(0 if e>.3 else 90*(1-e/.3)));spoon(c,-60,0,2.1,0,0);c.restore()
    im=put(L,im,s=.9);return air(im,t,i,.06,20)
def track(P,t,v,blur,z=1.35,cx0=960,cy=590,sgn=1):   # the camera runs alongside
    off=v*t;b=P0('field',0);bl=max(1,int(blur));k_='tr%d'%bl
    if k_ not in _pc:w=np.hstack([b,b[:,::-1]]);_pc[k_]=cv2.blur(np.hstack([w,w[:,:600]]),(bl,1))
    w=_pc[k_];wv=W*2;x0=(cx0+sgn*off)%wv;vw,vh=W/z,H/z;M_=np.float32([[z,0,960-x0*z],[0,z,540-cy*z]]);M2=M_.copy()
    if x0-vw/2<0:x0+=wv;M_[0,2]-=wv*z*0
    M_=np.float32([[z,0,960-(x0)*z],[0,z,540-cy*z]]);return cv2.warpAffine(w,M_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def A10(t,i,d):   # run
    v=6.2;ac=min(1,.35+t/.5);im=mood(track(None,t,v*300*ac/1.35,120,1.5,700),.5);D_=v*t*ac/1.28;g=gait(D_,1,1,age='kid');g.update(lid=1.,brow=1.3,ang=-10,mouth=(.8+.15*math.sin(t*26),1.,-.5),pupil=.6,look=(.8,0),lean=20,sweat=((-.9+.0*t,.45),(-1.15,.1-.2*((t*3)%1))),shadow=0);L=Layer();X=820+110*ez(t/d)+18*math.sin(t*5);Y=985;K=900;TIN.draw(L.c,X,Y,K,**g);m=lay(L.S);sh_=castshadow(m,10,0,0,12);im=top(im,lambda c:c.drawOval(skia.Rect(X-190,Y-22,X+230,Y+26),skia.Paint(Color=C('0E2A14',.5),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14))));im=put(L,im,s=1.1,shade=.66)
    def fx(c):
        for j in range(5):
            u=((t*3.3+j*.37)%1);puff(c,X-140-460*u,Y-10-70*u,16+46*u,.5*(1-u),'B8D890')
        for j in range(9):y=180+j*92+20*math.sin(j*7);x=(1-((t*3.1+j*.29)%1))*2700-400;c.drawLine(x,y,x+300+60*(j%3),y,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=3+j%3,Color=C('FFFFFF',.28),StrokeCap=skia.Paint.kRound_Cap))
    return air(top(im,fx),t,i,.05,10)
def A11(t,i,d):   # the radio, on the way past
    im,M_=cam(P0('field',1),1.66-.16*ez(t/1.1),640+330*ez((t-.62)/1.2),625-15*ez(t/1.1),5*math.sin(t*9),4*math.sin(t*12));im=mood(im,.55);g0=.72;e=t-g0;x=kf(t,[(0,0,-3.55),(0,g0+.05,-2.27),(g0+.12,d-g0-.12,1.5)],lambda u:u);y=.25;v=abs(x+3.55)
    def tbl(c,has):
        X,Y,k=FP(-1.85,.55);tw=.62*k;pp(c,rr(X-tw/2,Y-.74*k,X+tw/2,Y-.68*k,6),'B8783C',4);[pp(c,rr(X+q*tw*.42-7,Y-.68*k,X+q*tw*.42+7,Y,3),'7A4A26',4) for q in(-1,1)]
        if has:radio(c,X,Y-.74*k-40*.9,.95,0)
    L=Layer(M_);tbl(L.c,e<0);im=put(L,im,s=.7)
    g=gait((v if t<g0 else 1.95+1.0*max(0,t-g0)+v*.8)/1.28,1,1,age='kid')
    if abs(e)<.34:w=1-abs(e)/.34;w=w*w*(3-2*w);g['rh']=tuple(a*(1-w)+b*w for a,b in zip(g['rh'],(.34,.60)));g['lean']=g['lean']*(1-w)+22*w
    if e>=0:w=ez((e-.05)/.35);g['rh']=tuple(a*(1-w)+b*w for a,b in zip(g['rh'],(.24,.47)));g['rk']='fist'
    g.update(lid=1.,brow=1.2,ang=-8,mouth=(.8,1.,-.4),pupil=.6,look=(.8,0));L=Layer(M_);X,Y,K=st(L,TIN,x,y,1.28,**g)
    if e>=0:hx_,hy_=handpt(TIN,g['rh']);radio(L.c,hx_+4,hy_+4+6*math.sin(t*30),.95,12*math.sin(t*22))
    m=lay(L.S);im=shadowed(im,castshadow(m,90,12,.28,15));im=put(L,im,s=.9);return air(im,t,i,.06,16)
def wide(t,z,cx,cy,r,mx=-.42,**mp):
    im,M_=cam(P0('field',0),z,cx,cy);im=mood(im,r);im=lineup(im,M_,t,mm=1 if r>.3 else 0);p=dict(turn=.1,lid=.55,ang=12,brow=-.1,look=(.5,0),mouth='smile',rh=(.12,.52),rk='grip',lh=(-.20,.46),lk='fist',sway=.10*math.sin(t*2.5)*r);p.update(mp);L=Layer(M_);st(L,TM,mx,-1.2,1.68,**p);hspoon(L,TM,p['rh'],-6);im=shadowed(im,castshadow(lay(L.S),150,18,.30,15));im=put(L,im,tint=(1,1-.12*r,1),s=1.,rimc=GOLD*(1-r)+np.float32([60,50,255])*r);return im,M_
def tiff(im,M_,t,x0=.66,egg=1,**k):
    p=dict(turn=-.45,lid=1.,look=(-.6,1.),brow=1.1,mouth='dot',rh=(.24,.56),rk='grip',lh=(-.17,.44),pitch=.05);p.update(k);L=Layer(M_);st(L,TT,x0,-1.15,1.74,**p);hspoon(L,TT,p['rh'],-10+(0 if egg else 30),1.,egg);im=shadowed(im,castshadow(lay(L.S),150,18,.30,15));return put(L,im,s=1.)
def A12(t,i,d):   # the bar
    u=ez((t+.10)/1.9);z=1.34-.30*u+.012*math.sin(t*5);im,M_=wide(t,z,900+60*u,560,.62);im=tiff(im,M_,t,mouth='grin' if t<.9 else 'dot',lid=.7 if t<.9 else 1.,look=(-.6,0) if t<.9 else (-.5,1.))
    X,Y,k=FP(-.42,-1.2);hx_=(X*M_[0,0]+Y*M_[0,1]+M_[0,2]);w=kf(t,[(0,0,0.),(.30,.22,120.),(.62,2.0,3100.)],lambda u:u*u*(3-2*u) if u<1 else 1)
    f=min(1,max(.0,(t-.44)/1.9));gl=.5+.5*math.sin(t*9);im=im+np.float32([20,10,70])*ez((t-.3)/.5)*.5*(.7+.3*gl)
    return top(air(im,t,i,.03,16),lambda c:bar(c,hx_-w*.5,92,w,46,1.,'',(1,1)) if t>.3 else None)
def barpan(t,i,d,x0,v,r,fx=None,z=1.15,cy=600):
    im=cam(P0('up',0),z,960,cy)[0];b=P0('up',0);w=np.hstack([b,b[:,::-1],b]);X=x0+v*t;M_=np.float32([[z,0,960-X*z],[0,z,540-cy*z]]);bl=max(1,int(abs(v)*.016));im=cv2.warpAffine(w,M_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);im=cv2.blur(im,(bl,1)) if bl>3 else im;im=mood(im,r,.6);im=air(im,t,i,.02,10);im=top(im,lambda c:bar(c,-200,300+4*math.sin(t*6),2400,78,1.,'',(0,0)))
    sh=(t*2600)%2600-300;return top(im,lambda c:(c.save(),c.clipRect(skia.Rect(-10,300,1930,378)),c.drawRect(skia.Rect(sh,290,sh+150,390),skia.Paint(Color=C('FFFFFF',.35),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26))),c.restore(),fx(c,X) if fx else None))
def pigeon(c,x,y,k,t,fly_=0):
    c.save();c.translate(x,y);c.scale(k,k);z=skia.Path();z.moveTo(-60,-16);z.cubicTo(-40,-62,18,-66,34,-96);z.cubicTo(44,-118,76,-112,76,-88);z.lineTo(92,-80);z.lineTo(74,-74);z.cubicTo(70,-30,40,-4,6,-2);z.cubicTo(-20,0,-40,-4,-60,-16);z.close();pp(c,z,'8A92B0',4.5);z=skia.Path();z.addOval(skia.Rect(50,-98,64,-82));pp(c,z,'FFB020',3);c.drawCircle(58,-90,3.4,skia.Paint(AntiAlias=True,Color=C(LN)))
    a=math.sin(t*38)*55 if fly_ else 0;c.save();c.translate(-4,-44);c.rotate(-a);z=skia.Path();z.moveTo(14,-4);z.cubicTo(-10,-30,-58,-22,-84,4 if not fly_ else -40);z.cubicTo(-50,16,-8,18,14,-4);z.close();pp(c,z,'6A7296',4);c.restore();[c.drawLine(q,-2,q,12,skia.Paint(AntiAlias=True,StrokeWidth=4,Color=C('E8703A'))) for q in(-6,12) if not fly_];c.restore()
def A13(t,i,d):return barpan(t,i,d,700,1500,.62)
def A14(t,i,d):   # a pigeon has sat down on it
    def fx(c,X):x=1500-t*620;fl=t>.72;e=max(0,t-.72);pigeon(c,x+e*260,262-1500*e*e-260*e,1.5,t,fl)
    return barpan(t,i,d,2500,820,.62,fx)
def A15(t,i,d):   # tiffany has noticed
    im,M_=cam(P0('field',6),1.48+.16*ez(t/d),1180,520);im=mood(im,.7);L=Layer(M_);p=act(t,[(0,0,dict(turn=-.35,tilt=3.,look=(-.4,.2),lid=.7,brow=.1,pitch=0.)),(.20,.34,dict(turn=-.10,tilt=-4.,look=(-.1,1.),lid=1.,brow=1.3,pitch=.12))]);cu(L.c,TT,1180,600,1130,mouth='grin' if t<.34 else 'wob',pupil=.5 if t>.4 else 1.,sway=.3+.12*math.sin(t*14),sweat=() if t<.6 else ((-.70,.55-.3*(t-.6)),),lh=(-.17,.42),rh=(.17,.42),**p);im=put(L,im,s=1.4,shade=.9,rimc=np.float32([60,50,255]),rim=1.5);return air(im,t,i,.02,20)
def A16(t,i,d):   # MUM! BREATHE!
    im,M_=cam(P0('field',3),1.3+.06*t,760,560,3*math.sin(t*31),5*math.sin(t*26));im=mood(im,.62);u=t/d;s_=math.sin(t*21);K=620+760*u**1.5;X,Y=560+190*u,930+560*u**1.5
    L=Layer(M_);rh=(.26,.93+.02*math.sin(t*26));TIN.draw(L.c,X,Y-20*abs(s_),K,turn=.15,lean=6+3*s_,tilt=-4*s_,bob=.0,lft=(-.085,.13*max(0,s_)),rft=(.085,.13*max(0,-s_)),lh=(-.32,.58+.05*s_),lk='open',le=-1,rh=rh,rk='fist',mouth=say('k1',.10,t,-.7,'teeth'),lid=1.,eye=1.06,pupil=.5,brow=1.3,ang=-14,look=(.4,0),sweat=((-.62,.55),(.72,.45),(-.9,.1)),sway=-.25*s_,shadow=0);hx_,hy_=handpt(TIN,rh);radio(L.c,hx_,hy_-16*K/660,1.25*K/660,10*math.sin(t*24))
    [note(L.c,hx_+(70+46*j)*K/660,hy_-(70+40*j)*K/660-20*math.sin(t*9+j),(1.1-.12*j)*K/660,('F2B93A','F0668E','5AC0C8')[j]) for j in range(3)];im=put(L,im,s=K/760,shade=.72);im=top(im,lambda c:streaks(c,t,960,520,26,'FFD8D0',r0=720)) if .1<t<1.9 and i%2 else im;return air(im,t,i,.03,14)
def A17(t,i,d):   # nothing at all
    p=dict(turn=0.,tilt=0.,look=(0,0),brow=-.12,lean=0,ang=12);im,M_,L=mumcu(t,1.95+.06*t,.78,p,1150,y=560,mouth='smile',lid=blink(t,(.92,),.56),pupil=.42,sway=.06*math.sin(t*1.8),lh=(-.17,.42),rh=(.17,.42));im=put(L,im,tint=(.96,.80,1.),s=1.7,shade=1.05,rimc=np.float32([60,50,255]),rim=1.6);return air(im,t,i,.001,14)
def A18(t,i,d):   # after you, love
    r=.78*(1-ez((t-.05)/.55));p=act(t,[(0,0,dict(turn=.0,tilt=0.,look=(0,0),lid=.56,brow=-.12,lean=0,ang=12,rh=(.17,.42),lh=(-.17,.42))),(.08,.42,dict(tilt=7.,brow=.5,ang=0,look=(.4,0),turn=.20)),(.34,.55,dict(rh=(.36,.60),lean=4,arc=.3))]);im,M_,L=mumcu(t,1.62-.10*ez(t/d),r,p,1150,x=900,mouth=say('u1',.30,t,.6,'smile'),rk='open',ra=40,pupil=1-.55*(r/.78),sway=.10*math.sin(t*4));L_=L
    if t>.16:L_=L
    im=put(L,im,s=1.5,shade=.66+.3*r);return air(im,t,i,.14*(1-r/.78)+.001,26)
def A19(t,i,d):   # and it is an ordinary day again
    r=.62*(1-ez(t/.35));e=t-.55;p=act(t,[(0,0,dict(turn=.1,tilt=0.,lean=0,brow=.3,rh=(.12,.52),lh=(-.20,.46))),(.10,.45,dict(turn=.45,tilt=8.,brow=.6)),(1.15,.40,dict(tilt=-5.,lean=3)),(1.85,.40,dict(tilt=6.,lean=-2))]);im,M_=wide(t,1.05+.20*ez(t/d),960+60*ez(t/d),560,r,lid='happy',ang=0,**p)
    ed=t>1.42;w_=ez((t-.55)/.5);q=act(t,[(0,0,dict(tilt=0.,lean=0,lh=(-.17,.44))),(.55,.50,dict(tilt=6.,lean=10,lh=(-.05,.62))),(1.50,.20,dict(tilt=-6.,lean=13))]);im=tiff(im,M_,t,x0=.66+.34*w_+.10*ez((t-1.5)/.3),egg=0 if ed else 1,mouth='wob',look=(-.8,0) if t<1.62 else (.5,-1.),turn=-.45 if t<1.62 else .2,pupil=.5,rh=(.24,.56+.007*math.sin(t*60)),pitch=0,lk='open',sway=.15*math.sin(t*6),**q)
    if ed:   # there goes hers
        X,Y,k=FP(1.02+.55,-1.15);u=min(1,(t-1.42)/.30);L=Layer(M_);c=L.c;y0=Y-.95*k
        if u<1:c.save();c.translate(X,y0+(Y-y0)*u*u);c.rotate(300*u);z=skia.Path();z.addOval(skia.Rect(-15,-20,15,20));pp(c,z,'FBF2DC',3.2);c.restore()
        else:splat(c,X,Y-4,t-1.72,.34)
        im=put(L,im,s=.5)
    X,Y,k=FP(-.42,-1.2);hx_=X*M_[0,0]+M_[0,2];w=3100*(1-ez(t/.5))+90
    im=air(im,t,i,.11*(1-r),24)
    if e<0:im=top(im,lambda c:bar(c,hx_-w*.5,92,w,46,1.,'',(1,1)))
    elif e<.35:im=top(im,lambda c:[star(c,hx_+math.cos(a)*430*e,115+math.sin(a)*330*e,40*(1-e/.35)) for a in np.linspace(0,6.28,9)])
    return top(im,lambda c:[pigeon(c,2100-(t-.9-.25*j)*900,250+70*j+30*math.sin(t*5+j),.55,t+j*.1,1) for j in range(3) if t>.9+.25*j and (c.save() or 1) and (c.restore() or 1)])
def A20(t,i,d):   # flat on your back
    im,M_=cam(P0('low',1),1.10+.05*ez(t/d),1000,600);L=Layer(M_);c=L.c;e=min(1,t/.22);X,Y=800,880-90*(1-e)**2;br=.012*math.sin(t*9);fl=min(1,max(0,t-1.25)/.30)**2;an=math.radians(180+2+6*math.sin(t*3)*(1-fl)-78*fl);arm_=(INK.a['sw']*-.86+(.27*math.cos(an)),.60+.27*math.sin(an))
    c.save();c.translate(X-560,Y-10);c.rotate(90);TIN.draw(c,0,0,1150,shadow=0,nolegs=0,turn=0,mouth=(.45+.25*math.sin(t*9),.8,.0),lid=.0 if t<1.0 else blink(t,(),min(1,(t-1.0)/.3)),brow=.6,look=(0,-.2),lh=arm_,rh=(.30,.66+br),lk='open' if t<1.28 else 'relax',rk='open',lft=(-.10,.01),rft=(.12,.0),sweat=((.5,.7),(-.5,.6)),sway=-.3);c.restore();im=shadowed(im,castshadow(lay(L.S),10,46,.34,16));im=put(L,im,s=1.3,shade=.6,L=(-.4,-1.))
    L=Layer(M_);radio(L.c,1690,930+6*abs(math.sin(t*14)),1.9,4*math.sin(t*14));[note(L.c,1590+60*math.sin(j*2+t*3),740-((t*190+j*130)%400),1.5*(1-((t*190+j*130)%400)/520),('F2B93A','F0668E','5AC0C8')[j]) for j in range(3)];im=put(L,im,s=.9)
    L=Layer(M_);yy=kf(t,[(0,0,0.),(1.25,.4,1.)]);
    return air(im,t,i,.14,26)
def A21(t,i,d):   # the race
    g0=1.30;e=t-g0;px=0 if e<.30 else -kf(e,[(0,0,0.),(.30,.34,1.)]);z=1.06+.07*ez(t/1.25)+.16*ez((e-.9)/1.6);im,M_=cam(P0('field',0),z,900+120*px,575,*((20*math.exp(-e*6)*math.sin(e*60),12*math.exp(-e*6)*math.cos(e*50)) if e>0 else (0,0)));bl=int(70*math.sin(math.pi*min(1,max(0,(e-.30)/.34)))) if e>.3 else 0
    gone=e>.06
    if e>.06:   # where she was; where she is
        def fx(c):
            X,Y,k=FP(-.42,-1.2);z_=skia.Path();Xe,Ye,ke=FP(-1.25,6.0);z_.moveTo(X-60,Y+6);z_.lineTo(Xe-10,Ye);z_.lineTo(Xe+12,Ye);z_.lineTo(X+70,Y+16);z_.close();c.save();c.concat(skia.Matrix.MakeAll(*[float(q) for q in M_[0]],*[float(q) for q in M_[1]],0,0,1));g=min(1,(e-.06)/.08);c.clipRect(skia.Rect(0,Y+20-(Y-Ye+30)*g,W,H));pp(c,z_,'5A3A22',4);c.restore();c.save();c.concat(skia.Matrix.MakeAll(*[float(q) for q in M_[0]],*[float(q) for q in M_[1]],0,0,1))
            for j in range(16):
                u=j/15;xx,yy=X+5+(Xe-X)*u,Y-(Y-Ye)*u;a=max(0,1-(e-.06)*.50);s=(1-u*.82);puff(c,xx+26*math.sin(j*5)*s,yy-(20+90*min(1,(e-.06)*1.2)*(.5+.5*((j*7)%5)/5))*s,(34+46*min(1,e*1.6))*s,.55*a*(1 if g>u else 0),'D8C8A0')
            c.restore()
        im=top(im,fx)
        if e>.5:im=top(im,lambda c:[puff(c,FP(-.42,-1.2)[0]*M_[0,0]+M_[0,2]-150*q_*.55+22*math.sin(t*3+j),(FP(-.42,-1.2)[1]-330*q_)*M_[1,1]+M_[1,2]-((t*70+j*33)%90),16+.25*((t*70+j*33)%90),.34*(1-((t*70+j*33)%90)/90),'C8BCA8') for j,q_ in enumerate((.05,.3,.55,.8))])
    if e>.55:   # a small, very calm person, a long way off
        L=Layer(M_);X,Y,k=FP(-1.25,6.0);TM.draw(L.c,X,Y,1.68*k,turn=-.2,lid='happy',mouth='smile',rh=(.17,.52),rk='grip',lh=(-.20+.06*(e>1.2),.46 if e<1.2 else .80+.02*math.sin(t*14)),lk='open',brow=.5,le=-1);hspoon(L,TM,(.17,.52),-6);im=put(L,im,s=.4)
    for j,(x,y) in enumerate(((-2.35,-.9),(2.0,-.8))):im=solo(im,M_,EX[j],x+1.0*min(1,max(0,e-.5)),y,1.66,turn=.5 if e<0 else .3,tilt=0 if e<0 else kf(e,[(0,0,0.),(1.2,.5,10.)]),lean=8 if e<0 else -14*math.exp(-e*1.5)+10*ez((e-1.2)/.5),lid=1. if e<.1 else ('happy' if e<.7 else 1.),mouth='flat' if e<0 else 'wob',brow=.3 if e<0 else 1.2,sway=0 if e<0 else -.9*math.exp(-e*1.4),look=(.8,0) if e<1.1 else (.7,-1.),rh=(.12,.50),rk='grip',lh=(-.20,.5),lft=(-.08,0),rft=(.09,0))
    im=tiff(im,M_,t,egg=1 if e<.10 else 0,turn=.45 if e<0 else kf(e,[(0,0,-.45),(1.75,.55,.0)]),tilt=0 if e<0 else kf(e,[(0,0,-3.),(1.8,.5,7.)]),mouth='grin' if e<0 else ('dot' if e<1.9 else 'flat'),lid=.75 if e<0 else blink(e,(2.45,2.75),kf(e,[(0,0,1.),(2.0,.3,.72)])),look=(.8,0) if e<0 else kf(e,[(0,0,(-.8,.1)),(1.7,.4,(0,0))]),brow=.2 if e<0 else 1.1,lean=9 if e<0 else -16*math.exp(-e*1.3),sway=.1 if e<0 else -1.0*math.exp(-e*1.4),pitch=0)
    L=Layer(M_)
    if not gone:
        w=ez((t-.7)/.4);p=dict(turn=.5,lean=10*w,hx=-.02*w,bob=-.03*w,lid=.6,ang=8,look=(.9,0),mouth='smile',rh=(.17,.52),rk='grip',lh=(-.14,.50),lk='fist',lft=(-.10*w-.05,0),rft=(.10*w+.05,0),tilt=3*w);st(L,TM,-.42,-1.2,1.68,**p);hspoon(L,TM,p['rh'],-6);im=shadowed(im,castshadow(lay(L.S),150,18,.30,15));im=put(L,im,s=1.)
    if .0<e<.12:im=top(im,lambda c:streaks(c,t,1010,520,40,r0=260))
    if bl>3:im=cv2.blur(im,(1,max(3,bl//3)))
    return air(im,t,i,.11,20)
REW=['A19','A18','A16','A12','A11','A10','A9','A7','A6','A4','A3','A2','A1']
def A22(t,i,d):   # let's go back a bit
    n=len(REW);u=min(.9999,(t/d)**.85);j=int(u*n);f=u*n-j;k=REW[j];dd=D_[k];tt=dd*(1-f)*.96;im=globals()[k](tt,int(tt*FPS),dd);im=np.clip(im,0,255).astype(np.float32);r=np.random.default_rng(i);g=im.mean(2,keepdims=True);im=(g*.35+im*.65)*np.float32([1.08,1.0,.94])
    for q in range(4):y=int((r.random()+t*1.7)%1*H);h_=r.integers(10,46);sl=im[y:y+h_];im[y:y+h_]=np.roll(sl,int(r.integers(-160,160)),1)*.8+50
    im[::4]*=.80;im=np.roll(im,int(6*math.sin(i*2.1)),0);im[...,2]=np.roll(im[...,2],7,1);im[...,0]=np.roll(im[...,0],-7,1)
    return top(im,lambda c:[(z:=skia.Path(),z.addPoly([skia.Point(1700+90*q,110),skia.Point(1610+90*q,160),skia.Point(1700+90*q,210)],True),pp(c,z,'FFFFFF',6)) for q in(0,1)])
# ---------------- the rules
def hole(c,t):   # where the ceiling used to be
    r=np.random.default_rng(8);n=18;P=[skia.Point(1050+ (250+55*r.uniform(-1,1))*math.cos(2*math.pi*j/n),62+(92+24*r.uniform(-1,1))*math.sin(2*math.pi*j/n)) for j in range(n)];z=skia.Path();z.addPoly(P,True);c.drawPath(z,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,-40),skia.Point(0,160)],[C('5AAEE8'),C('CFEAF8')])));c.save();c.clipPath(z,doAntiAlias=True);[puff(c,900+((120*j+t*26)%420),30+30*(j%2),46,.95,'FFFFFF') for j in range(4)];c.restore();c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=20,Color=C('7A5A3A')));c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5,Color=C(LN)))
    for a,l in((.5,96),(2.6,120),(3.9,60),(5.6,84)):x,y=1050+250*math.cos(a),62+92*math.sin(a);c.save();c.translate(x,y);c.rotate(20*math.sin(a*3)+4*math.sin(t*3+a));pp(c,rr(-9,-8,9,l,2),'8A5A30',4);c.restore()
def tophat(c,x,y,k,rot_=0):c.save();c.translate(x,y);c.rotate(rot_);c.scale(k,k);pp(c,rr(-24,-44,24,-4,4),'4A4A6A',3.5);pp(c,rr(-40,-7,40,3,4),'4A4A6A',3.5);c.drawRect(skia.Rect(-23,-17,23,-10),skia.Paint(Color=C('D8323E')));c.restore()
def board(c,x,y,k,rot_,sq=.5):
    c.save();c.translate(x,y);c.rotate(rot_);c.scale(k,k*sq);pp(c,rr(-120,-120,120,120,8),'DCEFD8',5)
    for j in range(8):[pp(c,rr(-120+30*j,q,-90+30*j,q+30,1),('E2463E','F6C445','3E86D8','5AB45E','F0668E','8A5AC8')[(j+int(q>0))%6],2.5) for q in(-120,90)];[pp(c,rr(q,-90+30*min(j,5),q+30,-60+30*min(j,5),1),('5AB45E','F0668E','E2463E','F6C445')[j%4],2.5) for q in(-120,90)]
    c.restore()
def B1(t,i,d):   # rule two
    f,g=src('W');from rich import _io
    b=inked(f,g,[(11,),(12,13),(14,15,16),(17,18),(1,2,3,4,5,6,7,8,9,10)],2.6,1.10)
    if 'wm' not in _io:_io['wm']=front(labels(g))
    bl=2.02;e=t-bl
    if t<bl:   # a dice, a look
        u=ez(t/bl);im,M_=cam(bgplate('R',2),1.10+.12*u,980,530);L=Layer(M_);p=act(t,[(0,0,dict(turn=-.35,tilt=4.,look=(-.6,-.9),lid=1.,brow=.3,ang=0,lean=5)),(.75,.5,dict(lid=.55,ang=13,brow=-.1,tilt=-3.,turn=-.2,look=(-.7,-.5),lean=8))]);cu(L.c,TM,1270,440,1480,mouth='smile' if t<.8 else 'flat',lh=(-.20,.44),rh=(.14,.40),sway=.05*math.sin(t*4),pupil=1-.5*ez((t-.7)/.4),**p);im=put(L,im,s=1.5,shade=.66+.3*ez((t-.8)/.5));im=mood(im,.45*ez((t-.9)/.7),.7)
        L=Layer(M_);p=act(t,[(0,0,dict(turn=.35,tilt=-3.,look=(.6,-.8),brow=.3,lid=1.)),(.85,.25,dict(look=(.9,.5),brow=1.3,tilt=-9.,turn=.30)),(1.35,.3,dict(tilt=3.,look=(.9,.1)))]);cu(L.c,TIN,560,690,1360,mouth='smirk' if t<.9 else 'wob',pupil=1 if t<.9 else .55,sway=.05*math.sin(t*5),lh=(-.17,.42),rh=(.17,.42),sweat=() if t<1.1 else ((.74,.5-.2*(t-1.1)),),**p);im=put(L,im,s=1.5,shade=.66)
        L=Layer(M_);pp(L.c,rr(-60,905,1990,1200,4),'B8783C',5);[L.c.drawLine(-60,y_,1990,y_+4,skia.Paint(AntiAlias=True,StrokeWidth=3,Color=C('8A5426',.8))) for y_ in(948,1008)];im=put(L,im,s=1.,rim=.6)
        L=Layer(M_);board(L.c,930,968,2.1,0,.25);a=min(1,t/.55);x=1180-250*a;y=900-120*abs(math.cos(a*math.pi*2.5))*(1-a);L.c.save();L.c.translate(x,y);L.c.rotate(360*a+8);pp(L.c,rr(-34,-34,34,34,9),'FBF7EE',5);L.c.drawCircle(0,0,8,skia.Paint(AntiAlias=True,Color=C('D8323E')));L.c.restore();[tophat(L.c,735,945,1.1),0];im=shadowed(im,castshadow(lay(L.S),14,18,.35,10));im=put(L,im,s=.9);return air(im,t,i,.14,24)
    sk=26*math.exp(-e*5);z=1.20+.06*ez(e/2.4);im,M_=cam(b,z,1000,470,sk*math.sin(e*66),sk*math.cos(e*58));fm=cv2.warpAffine(_io['wm'],M_,(W,H),flags=cv2.INTER_LINEAR)
    L=Layer(M_);hole(L.c,e);m=lay(L.S);a=m[...,3:]/255;im=im*(1-a)+m[...,:3];im=top(im,lambda c:rays(c,t,1150,-40,98,4,.34,1300))
    x,y,k=proj(.62,.95,0);L=Layer(M_);p=act(e,[(0,0,dict(tilt=0.,turn=-.2,rh=(.10,.56),lid='happy',brow=.5)),(.5,.5,dict(rh=(.03,.70))),(1.2,.4,dict(rh=(.10,.56)))]);TM.draw(L.c,x,y,1.66*k,mouth='smile',rk='grip',lh=(-.18,.46),shadow=0,sway=.4*math.exp(-e*2)*math.sin(e*12),**p);hx_,hy_=handpt(TM,p['rh']);pp(L.c,rr(hx_-17,hy_-26,hx_+13,hy_+8,5),'5E8CA8',3.5);im=shadowed(im,castshadow(lay(L.S),70,22,.3,18)*(1-fm));im=put(L,im,mask_=None,s=.6) if 0 else L.put(im,mask=1-fm,s=.6)
    x,y,k=proj(-.95,.85,0);L=Layer(M_);p=act(e,[(0,0,dict(turn=.2,tilt=0.,look=(.2,1.),pitch=.08,brow=1.3,lid=1.)),(1.02,.10,dict(tilt=-9.,look=(0,.9),pitch=-.02,lid=.5)),(1.35,.3,dict(tilt=0.,look=(.0,0),pitch=0.,lid=.62,brow=.1,turn=.05))]);TIN.draw(L.c,x,y,1.30*k,mouth='dot' if e<1.1 else 'flat',shadow=0,sway=-.5*math.exp(-e*1.6)*math.cos(e*9),lh=(-.17,.42),rh=(.17,.42),**p);q=TIN.P(TIN.h(.10,1.02));im=shadowed(im,castshadow(lay(L.S),70,22,.3,18)*(1-fm));im=L.put(im,mask=1-fm,s=.6)
    L=Layer(M_);c=L.c;u=min(1,e/1.02);yy=-60+(q.y()+4+60)*u*u;bo=0 if e<1.02 else 46*abs(math.sin(min(1,(e-1.02)/.3)*math.pi))*(1 if e<1.32 else 0);tophat(c,q.x(),yy-bo,.62,720*u+(0 if e<1.32 else -6));r=np.random.default_rng(6)
    for j in range(22):v=r.uniform(.5,1.3);xx=1050+r.uniform(-240,240);y_=80+(e*v)**2*420-r.uniform(0,90);rr_=r.uniform(4,15);(c.save(),c.translate(xx+30*math.sin(e*3+j),y_),c.rotate(e*300*v+j*40),pp(c,rr(-rr_,-rr_*.6,rr_,rr_*.6,1),('EAD9B4','8A5A30','F6F1E4')[j%3],2.5),c.restore()) if y_<900 else 0
    im=put(L,im,s=.5);return air(im,t,i,.06,40,1.4)
def B2(t,i,d):   # rule three
    f,g=src('W');from rich import _io
    b=inked(f,g,[(1,2,3,4,5,6,7,8,9,10),(11,),(12,13),(14,15,16),(17,18)],2.6,1.10)
    if 'wm' not in _io:_io['wm']=front(labels(g))
    S_=[(-1.95,2.2,.90,1.),(-1.55,2.25,.90,.8),(-.45,2.2,.90,1.),(.95,2.2,1.16,.7),(1.35,2.2,1.05,.8),(2.1,2.3,.92,1.),(2.75,2.3,.92,.9),(-1.15,2.3,1.16,.7),(.31,2.2,.93,.9),(-.75,-.1,.745,1.15),(.12,.25,.745,1.),(.95,.0,.745,1.2),(-1.28,.15,.46,1.),(.62,.8,.46,1.)];n=min(len(S_),1+int(max(0,t-.2)/.085));im,M_=cam(b,1.16+.18*ez(t/d),960-40*ez(t/d),560-10*t);fm=cv2.warpAffine(_io['wm'],M_,(W,H),flags=cv2.INTER_LINEAR)
    def rad(L,sel):
        for j in range(n):
            if sel(S_[j][1]):x,y,k=proj(*S_[j][:3]);a=over((t-.2-.085*j)/.2,1.5);s=S_[j][3]*k/300*.62*max(.01,a);radio(L.c,x,y-40*s+ (3*abs(math.sin(t*12+j)) if t>1.9 else 0),s,(4*math.sin(t*12+j)) if t>1.9 else 0)
    L=Layer(M_);rad(L,lambda y:y>1.);im=shadowed(im,castshadow(lay(L.S),14,6,.3,7));im=L.put(im,mask=1-fm*0,s=.4) if 0 else put(L,im,s=.4)
    x,y,k=proj(-.35,.9,0);L=Layer(M_);p=act(t,[(0,0,dict(turn=-.4,tilt=0.,look=(-.8,0),brow=.8,lid=1.)),(.55,.3,dict(turn=.4,look=(.8,.1),tilt=4.)),(1.15,.3,dict(turn=0.,look=(0,0),tilt=-4.,brow=.3,lid=.7)),(2.3,.3,dict(tilt=5.,lid=.62)),(3.2,.3,dict(tilt=-3.))]);TIN.draw(L.c,x,y,1.30*k,mouth='flat',shadow=0,lh=(-.07,.50),rh=(.07,.50),lk='grip',rk='grip',sway=.06*math.sin(t*5),**p);hx_,hy_=TIN.P(V(.0,.50)).x(),TIN.P(V(0,.50)).y();radio(L.c,hx_,hy_-6,.95,0);im=shadowed(im,castshadow(lay(L.S),70,22,.3,18)*(1-fm));im=L.put(im,mask=1-fm,s=.6)
    L=Layer(M_);rad(L,lambda y:y<=1.);im=shadowed(im,castshadow(lay(L.S),16,8,.35,8));im=put(L,im,s=.5)
    if t>1.9:im=top(im,lambda c:[note(c,200+j*260+30*math.sin(t*3+j),520-((t*120+j*77)%300),1.1*(1-((t*120+j*77)%300)/420),('F2B93A','F0668E','5AC0C8')[j%3]) for j in range(7)])
    return air(im,t,i,.16,40)
def B3(t,i,d):   # who's moved my handbag
    im,M_=cam(bgplate('M',3),1.12+.26*ez(t/d),960,550);r=.7*ez((t-.45)/1.1);im=mood(im,r,.9);L=Layer(M_);p=act(t,[(0,0,dict(turn=.0,tilt=-3.,look=(0,0),brow=.3,lid=.7)),(.30,.16,dict(turn=.45,tilt=5.,look=(1.,.3),brow=1.3,lid=1.)),(1.30,.30,dict(turn=.0,tilt=-4.,look=(0,-.3)))]);cu(L.c,TIN,960,560,1500,mouth='flat' if t<.35 else 'wob',pupil=1. if t<.35 else .45,lh=(-.07,.585),rh=(.07,.585),lk='grip',rk='grip',sway=.06*math.sin(t*5),sweat=() if t<.7 else ((.74,.5-.25*(t-.7)),(-.70,.62-.2*(t-.7))),**p);q=TIN.P(V(0,.56));radio(L.c,q.x(),q.y()+20,2.4,1.5*math.sin(t*40)*(t>.5));im=put(L,im,tint=(1-.05*r,1-.2*r,1.),s=1.7,shade=.68+.3*r,rimc=GOLD*(1-r)+np.float32([60,50,255])*r);im=air(im,t,i,.10*(1-r)+.001,26);return top(im,lambda c:bar(c,-60,70,2040*1.0,40*ez((t-1.2)/.25)+.1,1.,'',(0,0)) if t>1.2 else None) if t<2.5 else im*0
ORDER=[('A1',2.60),('A2',1.96),('A3',1.76),('A4',2.04),('A5',1.28),('A6',2.60),('A7',1.60),('A8',1.68),('A9',1.52),('A10',1.72),('A11',2.00),('A12',3.00),('A13',1.48),('A14',1.20),('A15',1.28),('A16',1.92),('A17',1.56),('A18',1.96),('A19',2.64),('A20',2.48),('A21',4.68),('A22',1.60)]+MT.ORDER+[('B1',4.64),('B2',4.12),('B3',2.64)]
D_=dict(ORDER)
VO=[('a1','A1',.14),('a2','A2',.10),('a3','A3',.02),('t1','A4',.0),('a4','A5',.14),('a5','A6',.04),('p1','A8',.06),('a6','A9',.02),('a7','A11',.06),('a8','A12',.20),('a9','A13',.14),('a10','A14',.06),('a11','A15',.08),('k1','A16',.10),('u1','A18',.30),('a12','A19',.06),('a13','A20',.04),('a14','A21',.06),('a15','A22',.10)]+[('r_'+a,b,c_) for a,b,c_ in MT.VO]+[('b1','B1',.06),('b2','B2',.06),('u2','B3',.34)]
def frame(n,i):
    t=i/FPS
    if hasattr(MT,n) and n[0]=='s':return MT.frame(n,i)
    return finish_(globals()[n](t,i,D_[n]),i,t)
if __name__=='__main__' and len(AR)>1:
    if AR[1]=='-':
        for q in AR[2:]:n,i=q.split(':');cv2.imwrite(f'mt/{n}_{int(i):03d}.jpg',frame(n,int(i)),[1,92])
    if AR[1]=='tl':
        json.dump(dict(L=ORDER,CUE=CUE,VO=VO),open('tl_m1.json','w'));print('secs',round(sum(d for _,d in ORDER),2))
        for a,b,c_ in VO:
            l=CUE[a][2]-CUE[a][1]
            if c_+l>D_[b]+.02:print('runs over',a,b,round(c_+l-D_[b],2))
    if AR[1]=='seg':
        os.makedirs('sg',exist_ok=True)
        for n in AR[2].split(','):
            N=round(D_[n]*FPS);o=f'sg/{n}.mp4';p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-threads','1','-pix_fmt','yuv420p',o+'.t.mp4'],stdin=subprocess.PIPE)
            for i in range(N):p.stdin.write(frame(n,i).tobytes())
            p.stdin.close();p.wait();os.replace(o+'.t.mp4',o);print(n,N,flush=True)
