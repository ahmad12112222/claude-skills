"""SIXTY SECONDS TO GET HOME, looser."""
_h=open('home1.py').read().split("live.SH=SH")[0];assert _h.count("        o['post']=post\n")==1
exec(_h.replace("        o['post']=post\n","        o['real']=bool(o.get('post'));o['post']=post\n"));exec(open('v2.py').read())
def z1(c,t,x):f1(c,.35+t,x);words(c,"MUM'S NEARLY HOME!",540,520,130,'FFFFFF',K([(0,0),(.06,1)],t,.14))
shot('z1',1.05,P4('sQ'),lambda t:(lambda u:Cam(lerp((12.6,4.9,9.6),(13.0,3.2,7.3),u),lerp((5.3,5.9,7.25),(8.0,5.55,7.45),u),lerp(33,40,u),lerp(-26,7,u)))(ease(t/.8)),z1,ck=(4,3.2),pop=1,shake=.008)
shot('z2',.86,P4('kN'),lambda t:Cam(lerp((-1.7,.2,1.25),(-1.6,-1.0,1.10),ease((t-.20)/.3)),(-1.95,2.6,1.40),lerp(30,24,ease((t-.2)/.3)),lerp(-10,12,ease(t/.7))),lambda c,t,x:g1(c,t+.42,x),ck=(3.2,2.6),shake=lambda t:.07*math.exp(-max(0,t-.20)*6)*(t>.20),post=lambda r,c,t:impact(r,1) if .20<=t<.234 else None)
rew(.80,[('f2',.9),('e3',.8),('d2',1.),('c3',.8),('b2',1.3),('a7',.6),('a5',1.)])
first(3)
for q in SH:
    if q[0] in('b2','d3'):q[5]['nopunch']=1
live.PUNCH.update(a4=[(-1,1.24,0)],a5=[(-1,1.28,0)],a6=[(-1,1.12,0)],e2=[(-1,1.22,0)],e3=[(-1,1.12,0)],b2=[(1.1,1.10,-6)])
live.SH=SH;live.VO=VO
if __name__=='__main__':main9(VO,'home2')
