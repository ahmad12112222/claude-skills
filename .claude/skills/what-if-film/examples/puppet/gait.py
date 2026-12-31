"""Walking and running that push off the floor.   gait(distance, H) -> pose.  distance and H in the same unit, so the planted foot never slides."""
import math
def gait(dist,sd=1,run=0,step=None,arm=1.,lean=None,age='woman'):
    """dist: how far the body has come, in body heights.  Two steps make one cycle."""
    from puppet import AGE;g=AGE[age];sy=g['sh']-g['arm']*.42;al=g['u']+g['l']
    st=step or (.46 if run else .27);cyc=2*st;p={}
    duty=.38 if run else .60   # share of the cycle a foot is on the floor
    lift=.17 if run else .055
    for q,o in(('l',0.),('r',.5)):
        u=(dist/cyc+o)%1.
        if u<duty:   # planted: goes straight back at exactly the walking speed
            k=u/duty;x=(.5-k)*cyc*duty;y=0;r=16*max(0,1-k/.16) if not run else 0;r=r-(30*max(0,(k-.72)/.28)**1.3)   # heel down, roll, push off the toe
        else:   # swings through
            k=(u-duty)/(1-duty);e=k*k*(3-2*k);x=(-.5+e)*cyc*duty;y=lift*math.sin(math.pi*k)**.9*(1.25-.5*k);r=-(30 if not run else 62)*(1-k)**1.4+16*k**2*(0 if run else 1)
        p[q+'ft']=(sd*x,y);p[q+'fr']=r
    a=2*math.pi*dist/cyc;c=math.cos(a)   # l foot forward when c=1
    p['bob']=(-.007-.009*math.cos(2*a)) if not run else (-.02+.045*abs(math.sin(a+.5)))
    p['lean']=sd*((4 if not run else 13) if lean is None else lean);p['tilt']=sd*(2.0*math.cos(2*a+.6)+(2 if not run else 5));p['side']=sd;p['walk']=1
    for q,s in(('l',-1),('r',1)):   # arms go the other way
        w=s*c*arm
        if run:p[q+'h']=(sd*al*(.34+.42*w),sy-al*(.44-.30*max(0,w)+.10*max(0,-w)));p[q+'e']=-sd;p[q+'k']='fist'
        else:th=w*.52;p[q+'h']=(sd*al*(.06+.94*math.sin(th)),sy-al*(.955*math.cos(th)-.05*max(0,w)));p[q+'e']=-sd;p[q+'k']='relax'
    p['sway']=(-.16 if not run else -.45)*sd+.10*math.cos(2*a-.9);p['turn']=.62*sd if not run else .66*sd
    return p
