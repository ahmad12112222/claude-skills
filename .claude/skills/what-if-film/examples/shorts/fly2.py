"""THE FLY, looser."""
exec(open('fly1.py').read().split("live.SH=SH")[0]);exec(open('v2.py').read())
cue2(z1=('s6nar',15.20,16.40),z2=('s6nar',16.55,18.05))
def z1(c,t,x):
    u=back(t/.34,1.8);X=540+60*math.sin(t*7);Y=900+40*math.sin(t*9);lines(c,t,540,900,46,760,'FFFFFF',.55);fly(c,X,Y,90+760*u,t,rot_=10*math.sin(t*6),wing=1,lid=K([(0,1.),(.55,.5)],t),mouth='smirk',look=(0,.1),brow=.2,arms={-1:(-.07+.05*math.sin(t*44),.10),1:(.07+.05*math.sin(t*44),.13)})
shot('z1',1.18,P_('rA'),lambda t:Cam((.3,lerp(-3.2,-1.3,outq(t/.34)).item(),1.2),(.1,1.2,1.2),lerp(20,27,ease(t/.5)).item(),lerp(-30,6,outq(t/.5)).item()),z1,soft=2.2,shake=lambda t:.012*math.exp(-t*4));VO+=[('z1','z1',.0)]
def panel(c,P,cc,ang,t):
    c.save();p=skia.Path();p.moveTo(*P[0]);[p.lineTo(*q) for q in P[1:]];p.close();c.clipPath(p,doAntiAlias=True);c.drawRect(skia.Rect.MakeWH(W,H),Pt(cc));r=np.random.default_rng(12)
    c.translate(540,960);c.rotate(ang)
    for i in range(46):y=r.uniform(-1300,1300);L=r.uniform(400,1300);x0=((r.random()+t*6*r.uniform(.7,1.3))%1)*4200-2100;c.drawLine(x0,y,x0+L,y,Pt(('FFFFFF',mix(cc,'FFFFFF',.4),mix(cc,'14066A',.35))[i%3],.55,r.uniform(5,30)))
    c.rotate(-ang);c.translate(-540,-960)
def z2(c,t,x):
    a=outq(t/.22);b=outq((t-.10)/.22);h=6*math.sin(t*47)*math.exp(-t*1.2);m=1+.10*ease((t-.35)/1.1)
    panel(c,[(0,0),(1080,0),(1080,820),(0,1110)],'D8324A',-15,t);c.save();c.translate(540,470);c.scale(m,m);fly(c,lerp(1500,90,a).item()+h,20,1000,t,rot_=-5,wing=.6,lid=.42,ang=22,mouth='smirk',look=(-.3,.3),brow=-.3);c.restore();c.restore()
    panel(c,[(0,1110),(1080,820),(1080,1920),(0,1920)],'2E7AE0',-15,-t);c.save();c.translate(540,1440);c.scale(m,m);ink.rt=0.;ink.draw(c,lerp(-1300,-30,b).item()-h,1330,1650,turn=.22,shadow=0,lid=.62,ang=18,brow=-.5,mouth='flat',look=(.3,-.35),tilt=-3,loose=.4);hband(c,t,1.6);c.restore();c.restore()
    for wd,cc in((52,LN),(26,'FFFFFF')):c.drawLine(-40,1121,1120,809,Pt(cc,1,wd))
    r=np.random.default_rng(int(t*15))
    for i in range(9):X=r.uniform(60,1020);Y=1110-X*.2685;L=r.uniform(40,170);q=r.uniform(0,6.28);c.drawLine(X,Y,X+L*math.cos(q),Y+L*math.sin(q),Pt('FFE65A',1,9))
    words(c,'VS',540,1030,330,'FFE65A',K([(0,0),(.30,1.)],t,.16)*(1+.03*math.sin(t*30))) if t<1.02 else words(c,'WAR!',540,1030,400,'FFFFFF',K([(0,.3),(1.02,1.)],t,.13)*(1+.03*math.sin(t*30)))
    if .29<t<.36:c.drawRect(skia.Rect.MakeWH(W,H),Pt('FFFFFF',.55))
shot('z2',1.52,None,lambda t:Cam((0,-3,1),(0,0,1),25,0),z2,drift=0.,nopunch=1);VO+=[('z2','z2',.02)]
live.HARD|={'z2'};live.NOCAP|={'z2'}
first(2)
for q in SH:
    if q[0] in('t4','d2','d1'):q[5]['nopunch']=1
live.PUNCH.update(d1=[(.72,1.22,-4,0,1.5)],d2=[(.95,1.05,5,3.5,0)],t4=[(1.05,1.18,-5,-2,0)])
live.SH=SH;live.VO=VO
if __name__=='__main__':main9(VO,'fly2')
