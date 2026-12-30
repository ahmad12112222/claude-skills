"""Snappy pose-to-pose movement.  Hold a pose, pull back, snap to the next in 2-4 frames, overshoot, settle.  Body leads, head follows, hands and hair drag behind."""
def snap(x,d=.13,over=.16,ant=.10,ta=.12,k=9,w=17):   # x = seconds since the move starts; 0 before, 1 after
    if x<=-ta:return 0.
    if x<0:return -ant*math.sin(math.pi/2*(x+ta)/ta)
    if x<d:q=x/d;q=q*q*(3-2*q);return -ant+(1+over+ant)*q
    return 1+over*math.exp(-(x-d)*k)*math.cos((x-d)*w)
def ring(x,k=6,w=16):return math.exp(-x*k)*math.sin(x*w) if x>0 else 0.   # what loose things do after a jolt
LAG=dict(pelvis=0,hipR=0,chestR=.02,headR=.045,sq=0);DIRS=('handD','pole','handN')
def lag(k):return LAG.get(k,.055 if k.startswith('hand') else .0)
def poses(keys,t,drag=1,**kw):   # keys = [(time, pose, optional settings)]; moves add up, so a new one can start before the last has settled
    P=cp(keys[0][1])
    for i in range(1,len(keys)):
        t0,Q=keys[i][:2];o=dict(kw,**(keys[i][2] if len(keys[i])>2 else {}));R=keys[i-1][1]
        for k in set(Q)|set(R):
            a,b=R.get(k),Q.get(k)
            if k=='sq':continue
            if a is None or b is None:
                if t>=t0 and b is not None:P[k]=b
                continue
            w=snap(t-t0-lag(k)*drag,**o)
            if k.startswith('foot'):
                w=max(0,min(1,w));d=(b[0]-a[0]).length;p,*r=P[k];z=min(.12,d*.5)*math.sin(math.pi*w);P[k]=(p+(b[0]-a[0])*w+V((0,0,z)),*[u+(v2-v1)*w for u,v1,v2 in zip(r,a[1:],b[1:])])
            elif isinstance(b,tuple):P[k]=tuple(u+(v2-v1)*w for u,v1,v2 in zip(P[k],a,b))
            elif k.startswith(DIRS):w=max(0,min(1,w));P[k]=(P[k]+(b-a)*w)
            else:P[k]=P[k]+(b-a)*w
        x=t-t0;P['sq']=P.get('sq',1)*(1-.05*ring(x,9,20)*min(1,(Q['pelvis']-R['pelvis']).length*12))
    for k in P:
        if k.startswith(DIRS) and P[k].length<.05:P[k]=V((0,-.3,-1))
        elif k.startswith(DIRS):P[k]=P[k].normalized()
    return P
def ps(e,yaw,base=None,x=0,y=0,z=0,hip=(0,0,0),chest=(0,0,0),head=(0,0,0),L=None,R=None,fL=None,fR=None):   # a pose made from the resting one. L/R = (hand place, direction, elbow side)
    P=cp(base or e.P0);f=rot(yaw);d=f@V((x,y,z));o_=V(getattr(e,'O',(0,0,0)))+d;P['pelvis']=P['pelvis']+d
    for k,v in(('hipR',hip),('chestR',chest),('headR',head)):P[k]=tuple(a+b for a,b in zip(P[k],v))
    for q in('.L','.R'):P['hand'+q]=P['hand'+q]+d
    for q,v in(('.L',L),('.R',R)):
        if v:hand(P,q,yaw,v[0],v[1],v[2] if len(v)>2 else ((1 if q=='.L' else -1),.3,-.4),v[3] if len(v)>3 else None,o_)
    for q,v in(('.L',fL),('.R',fR)):
        if v:a,*b=P['foot'+q];P['foot'+q]=(a+f@V(v[:3]),b[0]+(v[3] if len(v)>3 else 0),b[1]+(v[4] if len(v)>4 else 0),*b[2:])
    return P
UP=(0,-.15,1)
def react(e,yaw,kind):   # big readable reactions; every one makes a different shape
    s=lambda **k:ps(e,yaw,**k)
    if kind=='jump':return s(y=.10,z=.02,chest=(0,-16,0),head=(0,-8,0),L=((.34,-.20,1.16),UP,(1,.2,-.6)),R=((-.34,-.20,1.16),UP,(-1,.2,-.6)),fL=(.03,-.10,0),fR=(-.03,.12,0))
    if kind=='head':return s(z=-.02,chest=(0,-10,0),head=(0,-10,4),L=((.15,-.06,1.52),(-.5,.1,.8),(1,-.1,.2)),R=((-.15,-.06,1.52),(.5,.1,.8),(-1,-.1,.2)))
    if kind=='mouth':return s(y=.05,z=-.04,chest=(0,12,-4),head=(0,6,-6),L=((.03,-.26,1.20),(-.5,-.1,.8),(.8,0,-.7)),R=((-.03,-.27,1.17),(.5,-.1,.8),(-.8,0,-.7)))
    if kind=='duck':return s(y=.04,z=-.20,hip=(0,16,0),chest=(0,34,0),head=(0,12,0),L=((.12,-.30,1.12),(-.6,.2,.7),(1,-.3,.3)),R=((-.12,-.30,1.12),(.6,.2,.7),(-1,-.3,.3)),fL=(.05,-.06,0),fR=(-.05,.06,0))
    if kind=='point':return s(y=-.06,chest=(16,8,0),head=(0,-4,0),R=((-.16,-.58,1.08),(0,-1,.08),(-.8,.3,-.6)),L=((.26,-.06,.80),(-.6,-.3,-.5),(1,.35,.1)),fR=(0,-.18,0))
    if kind=='laugh':return s(y=.03,z=-.06,chest=(0,26,6),head=(0,-14,8),L=((.06,-.22,.86),(-.8,-.2,.1),(1,.1,-.2)),R=((-.10,-.26,.84),(.8,-.2,.1),(-1,.1,-.2)))
    if kind=='cheer':return s(z=.05,chest=(0,-10,0),head=(0,-14,0),L=((.30,-.06,1.62),(.1,0,1),(1,.1,-.2)),R=((-.30,-.06,1.62),(-.1,0,1),(-1,.1,-.2)))
    if kind=='step':return s(y=.22,z=-.03,hip=(0,-6,0),chest=(0,-12,6),head=(0,-2,0),L=((.32,-.34,1.02),(0,-.5,.85),(1,.2,-.6),(0,-1,.2)),R=((-.32,-.30,.98),(0,-.5,.85),(-1,.2,-.6),(0,-1,.2)),fL=(0,.30,0),fR=(0,.16,0))
    return s()
def hop(P,x,hgt=.12,T_=.34):   # one jump with a crouch before and a squash after
    if -.12<x<0:c=math.sin(math.pi*(x+.12)/.12);P['pelvis']=P['pelvis']+V((0,0,-.07*c));return P
    if 0<=x<T_:q=x/T_;P=shift(P,(0,0,4*hgt*q*(1-q)));P['sq']=1.05;return P
    if x>=T_:P['pelvis']=P['pelvis']+V((0,0,-.07*math.exp(-(x-T_)*12)));P['sq']=1-.07*math.exp(-(x-T_)*12)*math.cos((x-T_)*20)
    return P
def alive(P,t,ph):   # weight shifts and glances instead of breathing on the spot
    a=math.floor(t/1.1+ph*.37);q=snap((t/1.1+ph*.37-a)*1.1,.12,.10,.05);r=random.Random(int(a)*31+int(ph*7));r0=random.Random(int(a-1)*31+int(ph*7));v=lambda R:(R.uniform(-9,9),R.uniform(-5,4),R.uniform(-3,3));A,B=v(r0),v(r);hrot(P,*[x+(y-x)*q for x,y in zip(A,B)]);return breathe(P,t,ph,2)
def cam_(p,g,w,ro=0,t=0,hand_=.010):   # hand-held: never quite still
    n=lambda s:math.sin(t*2.3+s)*.6+math.sin(t*5.1+s*2)*.3+math.sin(t*9.7+s*3)*.12;k=hand_*w/3
    camat(V(p)+V((n(0)*k,0,n(2)*k)),V(g)+V((n(1)*k*.8,0,n(3)*k*.8)),w,ro+.5*n(4))
def jolt(*ev):   # hair answer to every jolt: ev = (time, strength)
    def g(t):
        a=sum(s*ring(t-t0,4.2,11) for t0,s in ev);b=sum(s*ring(t-t0-.07,3.4,11) for t0,s in ev);return((30*a,0),(70*b,0))
    return g
