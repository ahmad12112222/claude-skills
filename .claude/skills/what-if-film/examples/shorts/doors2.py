"""EVERY DOOR IS A DIFFERENT WORLD, looser."""
exec(open('doors1.py').read().split("live.SH=SH")[0]);exec(open('v2.py').read())
cue2(z1=('s6nar',11.00,12.62),z2=('s6nar',12.75,14.10))
def maw(c,X,Y,s,m,t):   # a shark, from the front, which is the wrong place to be
    fn=skia.Path();fn.moveTo(X-.30*s,Y-1.0*s);fn.quadTo(X-.02*s,Y-1.35*s,X+.06*s,Y-1.85*s);fn.quadTo(X+.18*s,Y-1.35*s,X+.34*s,Y-1.0*s);fn.close();ob_=lambda p,cc,w:(c.drawPath(p,Pt(cc)),c.drawPath(p,Pt(LN,1,w*s)));ob_(fn,'5A8AC8',.05)
    for q in(-1,1):p=skia.Path();p.moveTo(X+q*1.0*s,Y+.1*s);p.quadTo(X+q*1.7*s,Y+.3*s,X+q*2.0*s,Y+.9*s+.1*s*math.sin(t*20));p.quadTo(X+q*1.4*s,Y+.8*s,X+q*.9*s,Y+.6*s);p.close();ob_(p,'5A8AC8',.05)
    b=skia.Path();b.addOval(skia.Rect.MakeXYWH(X-1.2*s,Y-1.15*s,2.4*s,2.35*s));ob_(b,'6FA0DC',.06);c.save();c.clipPath(b,doAntiAlias=True);c.drawOval(skia.Rect.MakeXYWH(X-1.1*s,Y+.05*s,2.2*s,1.8*s),Pt('F4F6FF'));c.drawOval(skia.Rect.MakeXYWH(X-.75*s,Y-1.05*s,.55*s,.22*s),Pt('FFFFFF',.5));c.restore();c.drawPath(b,Pt(LN,1,.06*s))
    ry=(.10+.82*m)*s;rx=(.72+.22*m)*s;cy=Y+.20*s;p=skia.Path();p.addOval(skia.Rect.MakeXYWH(X-rx,cy-ry,2*rx,2*ry));c.drawPath(p,Pt('4A0A3A'));c.save();c.clipPath(p,doAntiAlias=True);c.drawOval(skia.Rect.MakeXYWH(X-rx*.66,cy-ry*.62,rx*1.32,ry*1.2),Pt('1A0420'));c.drawOval(skia.Rect.MakeXYWH(X-rx*.55,cy+ry*.35,rx*1.1,ry*.9),Pt('F0668E'));c.drawLine(X,cy+ry*.45,X,cy+ry,Pt('C83E6E',1,.04*s))
    for r0,z in((1.,.30),(.80,.17)):
        for i in range(22):
            a=i/22*6.283;f=lambda q,r:(X+rx*r*math.cos(q),cy+ry*r*math.sin(q));g=skia.Path();g.moveTo(*f(a-.13,r0+.02));g.lineTo(*f(a+.13,r0+.02));g.lineTo(*f(a,r0-z));g.close();c.drawPath(g,Pt('FFFFFF'));c.drawPath(g,Pt(LN,1,.018*s))
    c.restore();c.drawPath(p,Pt(LN,1,.055*s))
    for q in(-1,1):c.drawCircle(X+q*.62*s,Y-.55*s,.20*s,Pt('FFFFFF'));c.drawCircle(X+q*.62*s,Y-.55*s,.20*s,Pt(LN,1,.045*s));c.drawCircle(X+q*.56*s,Y-.52*s,.095*s,Pt(LN));c.drawCircle(X+q*.53*s,Y-.56*s,.03*s,Pt('FFFFFF'));c.drawLine(X+q*.34*s,Y-.62*s,X+q*.86*s,Y-.90*s,Pt(LN,1,.10*s))
def z1(c,t,x):x.put(ink,(0,1.2,.015),1.2,turn=.12*math.sin(t*7),lid=1.,eye=1.15,brow=1.5,mouth=(.45+.25*math.sin(t*21),1.,-.6),look=(.5*math.sin(t*6),0),sweat=((-.8,.35),(.82,.5)),**wob_(t*1.5))
shot('z1',1.62,P_('dH'),lambda t:(lambda u:Cam(lerp((1.0*math.sin(4*(1-u)),-3.4,1.75),(.02,.10,1.0),u),lerp((0,3.2,1.2),(0,1.2,.96),u),lerp(19,27,u),300*(1-u)**1.5-4*u))(ease(t/1.15)),z1,bg='C8707C');VO+=[('z1','z1',.02)]
def z2(c,t,x):
    op=K([(0,2),(.10,9),(.18,3),(.26,10),(.34,125)],t,.11);d=t-.36;X,Y,k,_=x.at((0,1.9,1.05));doorway(x,c,(0,1.6,0),DCOL[0],op,'0E3A7A',w=.62)
    if d>0:
        u=cl(d/.78);s=lerp(.42*k,2500,u**2.6).item();maw(c,X+26*math.sin(t*40),Y+(960-Y)*u-.10*s,s,K([(0,.25),(.30,.8),(.55,1.05)],d,.18),t);lines(c,t,540,960,54,700,'FFFFFF',.6)
        [c.drawCircle(540+math.cos(i*2.4)*(260+1100*u),960+math.sin(i*2.4)*(260+1300*u),14+10*(i%3),Pt('E8FAFF',.8,7)) for i in range(18)]
        if u>.86:c.drawRect(skia.Rect.MakeWH(W,H),Pt('1A0420',cl((u-.86)/.12)))
shot('z2',1.38,P_('dH'),lambda t:Cam((0,lerp(-1.5,-.55,ease(t/.34)).item() if t<.36 else lerp(-.55,-1.1,outq((t-.36)/.3)).item(),1.08),(0,1.9,1.05),26,K([(0,-5),(.36,7)],t,.2)),z2,shake=lambda t:.004+.03*(t>.34));VO+=[('z2','z2',.0)]
first(2)
for q in SH:   # a corridor is narrow
    if q[2] in(P_('dH'),P_('dJ'),P_('dK')):q[5]['orbit']=5.;q[5]['wa']=22.
    if q[0] in('d2','e2'):q[5]['orbit']=0.
    if q[0]=='d2':q[5]['nopunch']=1;q[5]['drift']=.5
live.SH=SH;live.VO=VO
if __name__=='__main__':main9(VO,'doors2')
