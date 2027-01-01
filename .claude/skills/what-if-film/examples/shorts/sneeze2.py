"""YOU SNEEZED AND TIME STOPPED, looser."""
exec(open('sneeze1.py').read().split("live.SH=SH")[0]);exec(open('v2.py').read())
cue2(z1=('s6nar',4.75,6.36),z2=('s6nar',6.45,8.40),z3=('s6nar',9.00,10.06))
def z1(c,t,x):
    g=.4+.6*ease(t/.9);x.put(ink,(.7,2.1,LVb),1.2,turn=.06*math.sin(t*9),shadow=0,lid=K([(0,1.),(.55,.45),(.85,1.),(1.15,.4)],t,.12),eye=1.15,brow=K([(0,1.5),(.55,.5),(.85,1.5)],t),mouth=(.35+.3*math.sin(t*23),.8,-.4),look=(0,-.4),lh=(-.30,.62+.03*math.sin(t*31)),rh=(.30,.62-.03*math.sin(t*31)),lk='open',rk='open',tilt=4*math.sin(t*27)*g,sweat=((-.8,.3),(.8,.45)));nose(c,t,g);motes(c,x,.7)
shot('z1',1.62,P_('sP'),lambda t:(lambda u:Cam(lerp((.78,1.62,1.04),(.40,.55,1.10),u),(.72,2.1,lerp(1.045,.99,u).item()),lerp(40,27,u),lerp(24,-7,u)))(ease((t-.12)/1.1)),z1,soft=1.6,shake=.006,**FZ);VO+=[('z1','z1',.02)]
def z2(c,t,x):
    tr=.012*math.sin(t*37);P0=(1.1,2.95,2.52-.10*t);X,Y,k,_=x.at((1.1,3.0,LVb));c.save();c.translate(X,Y);c.scale(1,.30);c.drawCircle(0,0,1.0*k,Pt('140A40',.5,0,.05*k));c.restore()
    fz(c,lambda:(nan_(x,NP,t),bag(c,nan,(-.19,.36),nan.k*.9),x.prop((P0[0]+tr,P0[1],P0[2]),lambda c:piano(c,9))))
    x.put(ink,(-.05,2.5,LVb),1.2,turn=.55,lid=1.,eye=1.25,brow=1.6,mouth=(.9,1.3,-.5),look=(.7,-.7),lh=(-.30,.80+.04*math.sin(t*29)),rh=(.34,.86-.04*math.sin(t*29)),lk='open',rk='open',tilt=6*math.sin(t*19),sweat=((-.8,.3),(.8,.45)));nose(c,t,1.);motes(c,x)
    A_=x.at((1.1,2.9,3.55));z=A_[2];[(lambda y,a:(lambda p:(p.moveTo(A_[0]-.20*z,y-.1*z),p.lineTo(A_[0],y+.12*z),p.lineTo(A_[0]+.20*z,y-.1*z),c.drawPath(p,Pt(LN,a,.15*z)),c.drawPath(p,Pt('FF4A3A',a,.085*z))))(skia.Path()))(A_[1]+((t*2.2+j/3)%1.)*.55*z,1-((t*2.2+j/3)%1.)) for j in range(3)]
shot('z2',2.02,'s2/sA+s2/sU',lambda t:(lambda u:Cam(lerp((1.9,.9,4.3),(.25,-.55,.42),u),lerp((1.1,3.0,2.5),(.62,3.0,1.55),u),lerp(25,23,u),lerp(-34,8,u)))(ease((t-.10)/1.0)),z2,**FZ,bg='6FA2CC',shake=lambda t:.006+.012*(t>1.));VO+=[('z2','z2',.0)]
rew(1.06,[('c3',1.3),('c1',.9),('b4',.9),('b2',.5),('a6',1.2),('a4',1.5),('a2',1.8),('a1',1.4)]);VO+=[('z3','rw',.02)]
first(3)
live.PUNCH.update(c6=[(-1,1.32,0),(.95,1.25,7)],d2=[(-1,1.15,0)],h5=[(-1,1.18,0)])
live.SH=SH;live.VO=VO
if __name__=='__main__':main9(VO,'sneeze2')
