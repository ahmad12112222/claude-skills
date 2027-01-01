"""THE FLOOR IS LAVA, looser.   lava2.py - [shot.frame,..] | run"""
exec(open('lava1.py').read().split("live.SH=SH")[0]);exec(open('v2.py').read())
cue2(z1=('s6nar',.05,2.50),z2=('s6nar',3.10,3.70))
shot('z1',1.42,P_('J'),lambda t:(lambda u:Cam(lerp((-.75,5.35,2.35),(.30,5.05+2.0*t,.50),u),lerp((.1,1.0,.9),(0,2.0+2.0*t,1.12),u),lerp(19,25,u),lerp(-38,9,u)))(ease(t/.75)),lambda c,t,x:g4(c,.15+t,x),shake=.014);VO+=[('z1','z1',.05)]
def z2(c,t,x):h3(c,.42+1.02*t,x);lines(c,t,540,800,40,760,'FFF6C8',.5)
shot('z2',1.18,P_('J'),lambda t:(lambda u:Cam(lerp((.55,7.1,.55),(-.25,7.35,1.05),u),lerp((.40,3.6,1.45),(-.10,4.7,1.62),u),lerp(22,23,u),lerp(16,-15,u)))(ease(t/1.1)),z2,shake=.008)
rew(.66,[('h1',.5),('f2',.9),('e1',1.6),('d2',.7),('c3',.6),('c1',.5)]);VO+=[('z2','rw',.02)]
first(3)
recam(a4=lambda t:Cam(lerp((.2,-1.6,.7),(-1.55+.22*t,-.35,1.52),outq(t/.30)),(-1.95,1.2,1.46),30,lerp(-16,2,outq(t/.4))),g3=lambda t:Cam(lerp((1.0,5.6,1.7),(-.25+.12*t,7.3,2.58),outq(t/.32)),(.12,9.4,2.55),27,lerp(20,-2,outq(t/.45))))
live.PUNCH.update(c7=[(.62,1.30,-6,0,1),(1.35,.72,9)])
live.SH=SH;live.VO=VO
if __name__=='__main__':main9(VO,'lava2')
