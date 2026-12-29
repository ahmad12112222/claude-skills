"""Original full hairstyles for the ball-head hero. Points are in head units (centre 0, surface 1; +x his left, +y up, +z front)."""
import math
from mathutils import Vector as V
from hero import *
from hero_v3 import R,O,LN
sn=math.sin;cs=math.cos;tau=math.tau
STYLES=['tide','eclipse','crown','comet','split','storm','fin','feather','burst','locs','topknot','fringe','braids','curls','mane','undercut']
full=lambda t:sn(math.pi*min(1,.30+.70*t))**.8      # fat at the root, clean point
both=lambda t:sn(math.pi*t)**.75                       # pointed at both ends
def lock(s,P,r,prof=full,fl=.55,dip=None,zig=2,sm=16,U=36,line=.9,m=None,face=None):
    P=[tuple(p) for p in P]
    """One smooth lock through P. dip=(material,start 0..1) colours the end with a jagged edge. face = direction its flat side looks."""
    Q=[]
    for i in range(len(P)-1):
        a,b,c,d=[V(P[max(0,min(len(P)-1,i+k))]) for k in(-1,0,1,2)]
        for j in range(sm):t=j/sm;Q.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    Q.append(V(P[-1]));n=len(Q)-1;v=[];f=[];x=None
    for i,q in enumerate(Q):
        T=(Q[min(n,i+1)]-Q[max(0,i-1)]).normalized();k=V(face) if face else q.normalized();y=T.cross(k)
        x=y.normalized() if y.length>.12 or x is None else x;x=(x-T*x.dot(T)).normalized();z=x.cross(T);w=max(.004,r*prof(i/n))
        for j in range(U):a=tau*j/U;v.append(tuple(O+R*(q+x*w*cs(a)+z*w*fl*sn(a))))
    for i in range(n):
        for j in range(U):a=i*U+j;b=i*U+(j+1)%U;f.append((a,b,b+U,a+U))
    f+=[tuple(range(U-1,-1,-1)),tuple(n*U+j for j in range(U))]
    s.add('head',(v,f),m or s.M['hair'],line=LN*line);o=s.parts[-1][0]
    if dip:
        me=o.data;ink=me.materials[1] if len(me.materials)>1 else None;me.materials.append(dip[0]);k=len(me.materials)-1
        if ink:me.materials.append(ink)
        for g in me.polygons:
            i,j=divmod(g.index,U)
            if g.index>=n*U or i>=n*(dip[1]+.030*zig*(abs(((j/U*4+.25)%1)-.5)*4-1)):g.material_index=k
    return o
def style(s,k):
    M=s.M;L=lambda *a,**q:lock(s,*a,**q);cap=lambda hl,r=1.035:s.add('head',s.shell(R*r,hl,22,96),M['hair'],line=LN*.8)
    red=mat(s.name+'h1','E23A4C','8A1E48',None);wht=mat(s.name+'h2','F4F1FA','B7AED2',None);teal=mat(s.name+'h3','27B8AE','12657F',None);gold=mat(s.name+'h4','F7B93E','B5652E',None)
    if k=='tide':      # one great sea wave rolling across his head, foam on the crest
        cap(lambda z,x:.60+.12*z if z>-.1 else .588+.6*(z+.1));F=(0,.0,1)
        w=lambda t:(.70+.30*sn(math.pi*min(1,t*1.6)))*(1-t)**.48
        L([(-.62,.62,.05),(-.66,1.06,.06),(-.40,1.50,.08),(.08,1.66,.10),(.46,1.50,.12),(.56,1.22,.14),(.36,1.12,.16)],.36,w,1.0,(wht,.60),3,face=F)
        L([(-.30,.86,.28),(-.24,1.14,.30),(.04,1.32,.32),(.36,1.26,.34),(.50,1.04,.36),(.36,.95,.38)],.25,w,.9,(wht,.62),3,face=F)
        L([(-.70,.55,-.30),(-.86,.92,-.30),(-.80,1.26,-.28),(-.52,1.44,-.26)],.26,full,.9,face=F)
        L([(.10,.90,.20),(.44,.98,.24),(.74,.84,.26),(.92,.60,.22)],.24,full,.8,(wht,.76),3,face=F)
    if k=='eclipse':   # a tilted crescent moon resting on his head, silver at both points
        cap(lambda z,x:.76+.05*z);c_=(.10,1.50);r_=.50;P_=lambda a:(c_[0]+r_*sn(rad(a)),c_[1]-r_*cs(rad(a)),-.02)
        w=lambda t:(1-t)**.60*(.86+.14*sn(math.pi*t))
        L([P_(14-15*i) for i in range(15)],.29,w,.50,(wht,.74),2,face=(0,0,1));L([P_(-20+14*i) for i in range(8)],.27,w,.50,(wht,.66),2,face=(0,0,1))
    if k=='crown':     # a ring of blades, gold at every point: a crown nobody gave him
        s.add('head',s.shell(R*1.045,lambda z,x:.66,16,96),M['hair'],line=LN*.8)
        for i in range(8):
            a=tau*i/8+.30;h=.62 if i%2==0 else .44;c=.62
            L([(c*sn(a),.74,c*cs(a)),(.74*sn(a),1.02,.74*cs(a)),(.90*sn(a),.94+h,.90*cs(a))],.29,lambda t:(1-t)**.62,.34,(gold,.70),2)
    if k=='comet':     # everything pulled to one side into a long burning tail
        cap(lambda z,x:.58+.12*z-.08*x if z>-.1 else .568+.62*(z+.1))
        for z in(.50,.16,-.20):L([(.62,.66,z*1.05),(.30,.98,z),(-.16,1.08,z*.8),(-.62,.92,z*.4)],.30,both,.5)
        w=lambda t:(.50+.50*sn(math.pi*min(1,t*1.7)))*(1-t)**.5
        L([(-.40,.88,.02),(-.74,1.14,.0),(-1.10,1.36,-.04),(-1.50,1.30,-.10),(-1.86,1.50,-.16)],.36,w,.8,(red,.46),3,face=(0,0,1))
        L([(-.46,.80,.06),(-.84,.96,.10),(-1.20,.98,.08),(-1.60,.84,.0)],.25,w,.8,(red,.52),3,face=(0,0,1))
        L([(-.52,.70,.0),(-.86,.74,-.04),(-1.18,.62,-.08)],.18,w,.8,(red,.56),3,face=(0,0,1))
    if k=='split':     # shaved on one side, one heavy curtain with a white streak on the other
        cap(lambda z,x:.60+.10*z if z>-.1 else .59+.6*(z+.1));w=lambda t:(.60+.40*sn(math.pi*min(1,t*1.1)))*(1-t**4)**.6
        for z,b,y,r,d in((-.62,-.05,-.75,.38,0),(-.28,-.02,-.95,.42,0),(.08,.06,-.86,.42,0),(.40,.10,-.52,.40,1)):
            q=math.sqrt(1-z*z*.8)*1.06;L([(-.50*q,.84*q,z*.8),(-.05,1.13*q,z*.95),(.52*q,.98*q,z+b),(1.0*q,.52*q,z+b*1.6),(1.20*q,.02,z+b*2),(1.06*q,y,z+b*2.2)],r,w,.40,(wht,-.5) if d else None,1)
        L([(.0,1.08,.30),(.34,1.04,.62),(.70,.74,.74),(.92,.22,.70)],.27,full,.4)
    if k=='storm':     # a small thundercloud with one gold bolt running out of it
        import random;g=random.Random(5);s.add('head',s.shell(R*1.04,lambda z,x:.56+.10*z,18,96),M['hair'],line=LN*.8)
        for x,y,z,r in((0,1.12,.0,.46),(-.46,1.0,.10,.34),(.48,1.0,.06,.36),(-.20,.98,.48,.31),(.26,1.00,.46,.29),(.0,.98,-.48,.38),(-.62,.78,-.28,.28),(.64,.78,-.28,.28),(-.24,1.40,.02,.27),(.22,1.36,-.06,.27)):s.add('head',sph(1,28,18,tuple(O+R*V((x,y,z))),(R*r,R*r*.92,R*r)),M['hair'],line=LN*.8)
        B=[(1.35*x,1.25*y+.03) for x,y in((-.02,.02),(.13,.02),(.07,-.17),(.19,-.17),(-.05,-.52),(.01,-.27),(-.11,-.27))]
        def p(x,y,o):q=V((x-.30,.97+y*.95,0));q.z=math.sqrt(max(.02,1-min(.98,q.x**2+q.y**2)))+.0;return tuple(O+R*(q.normalized()*(1.03+o)+V((0,0,.16*max(0,(q.y-.72)/.28)))))
        s.add('head',([p(x,y,o) for o in(.06,0) for x,y in B],[tuple(range(6,-1,-1)),tuple(range(7,14))]+[(i,(i+1)%7,(i+1)%7+7,i+7) for i in range(7)]),flat(s.name+'bo','FFC53D'),line=LN*.7,sh=False)
    if k=='fin':       # a shark fin of hair, shaved sides
        for i,(z,h,l) in enumerate(((.62,.34,.20),(.40,.62,.34),(.10,.86,.50),(-.26,.80,.66),(-.62,.52,.74))):
            q=V((0,math.sqrt(1-z*z)*.90,z));L([q,q+V((-.02,h*.60,-l*.12)),q+V((-.10,h,-l))],.44,lambda t:(1-t)**.60,.42,(teal,.66),2,face=(1,0,0))
        for x in(-1,1):L([(.13*x,.80,.66),(.20*x,1.0,.20),(.20*x,.96,-.34),(.12*x,.62,-.84)],.17,both,.6)
    if k=='feather':   # three long feathers laid back over one ear
        cap(lambda z,x:.70+.08*z if z>-.1 else .692+.5*(z+.1));w=lambda t:(.42+.58*sn(math.pi*min(1,t*.95+.06))**.8)*(1-t)**.34
        for P,r,d in(([(.24,.94,.10),(-.30,1.36,.0),(-.92,1.60,-.12),(-1.52,1.60,-.26)],.25,teal),([(.16,.96,.20),(-.40,1.16,.12),(-1.02,1.22,.0),(-1.64,1.08,-.12)],.25,red),([(.0,.96,.28),(-.50,.96,.24),(-1.00,.86,.14),(-1.44,.60,.02)],.23,wht)):L(P,r,w,.30,(d,.56),3,face=(0,.1,1))
        for p,q,r_ in(((.02,.92,.44),(.50,.86,.60),(.84,.56,.56)),((.10,.94,.30),(.62,.86,.36),(.98,.50,.30))):L([p,q,r_],.20,full,.5)
    def S(az,el,r=1.0):a,e=rad(az),rad(el);return (r*cs(e)*sn(a),r*sn(e),r*cs(e)*cs(a))
    import random;g=random.Random(11);J=lambda a:g.uniform(-a,a)
    blunt=lambda t:(.72+.28*sn(math.pi*min(1,t*1.3)))*(1-t**4)**.55;spike=lambda t:(1-t)**.62*(.80+.20*sn(math.pi*t))
    gold2=mat(s.name+'h5','F2C14A','A8662C',None);side=mat(s.name+'h6','8E86A6','6A6284',None)
    fade=lambda hl,r=1.012:s.add('head',s.shell(R*r,hl,20,96),side,line=0)
    ring=lambda p,d,r,m:(lambda q,x:L([tuple(q-x*.045),tuple(q),tuple(q+x*.045)],r,lambda t:1,1,None,1,m=m,line=.7))(V(p),V(d).normalized())
    if k=='burst':     # big wind-blown spikes, white at the ends
        cap(lambda z,x:.52+.20*z-.05*x if z>-.1 else .50+.80*(z+.1))
        for az,el,l,r in((-150,28,.62,.34),(150,28,.62,.34),(180,40,.80,.38),(-112,38,.66,.34),(112,38,.60,.34),(-75,52,.70,.36),(75,52,.58,.34),(-140,62,.86,.38),(140,62,.80,.38),(0,84,.72,.40),(-60,74,.82,.38),(50,74,.66,.36)):
            p=V(S(az,el,.92));d=(p*.9+V((-.40,.55,-.25))).normalized();L([p,p+d*l*.55+V((0,.02,0)),p+d*l*1.05+V((-.10,-.03,-.05))],r,spike,.62,(wht,.70),2)
        for az,x,y in((-44,-.20,-.16),(-14,-.10,-.24),(14,.12,-.20),(42,.22,-.12)):p=V(S(az,56,1.0));L([p,p+V((x*.7,.02,.24)),V(S(az+x*70,30+y*20,1.10))],.23,spike,.5)
    if k=='locs':      # chin-length locs with gold rings, parted off-centre
        cap(lambda z,x:.60+.16*z if z>-.1 else .584+.75*(z+.1))
        for i,az in enumerate((-158,-134,-112,-90,-68,-48,48,68,90,112,134,158,180,-32,32)):
            f=abs(az)<40;e=(8 if f else -24+8*(i%2)) ;o=1.09+.04*(i%2);P=[S(az*.55,78,1.0),S(az*.92,52,o+.02),S(az,24,o+.05),S(az*1.02,e,o+.05)]
            L(P,.135,blunt,.95,None,1)
            if i%3==0:a_,b_=V(P[2]),V(P[3]);ring(a_.lerp(b_,.55),b_-a_,.150,gold2)
        for az in(-150,-90,-30,30,90,150):L([S(az,58,1.0),S(az,76,1.16),S(az+120,84,1.10)],.15,blunt,.95)
    if k=='topknot':   # high samurai knot, red tie, loose strands by the face
        cap(lambda z,x:.50+.16*z-.16*x if z>-.1 else .484+.60*(z+.1))
        for az in(-52,-18,18,52):L([S(az,38,1.0),S(az,62,1.09),(.0,1.08,-.16)],.24,both,.42)
        L([(-.02,1.02,-.18),(.0,1.24,-.20)],.20,lambda t:1,1,None,1,m=red)
        q=V((0,1.26,-.20))
        for x,y,z,r in((0,.92,-.10,.25),(-.52,.80,-.16,.24),(.50,.84,-.12,.24),(-.86,.44,-.10,.21),(.84,.50,-.06,.21),(-.30,.62,-.62,.23),(.34,.60,-.58,.23),(.18,.66,.34,.21),(-.24,.62,.30,.20)):d=V((x,y,z));L([q,q+d*.50+V((0,.10,0)),q+d],r,spike,.7)
        for x in(-1,1):L([S(26*x,44,1.02),S(44*x,34,1.12),S(56*x,6,1.12),S(52*x,-18,1.10)],.085,full,.6)
    if k=='fringe':    # soft heavy fringe swept low, faded sides
        fade(lambda z,x:.36+.30*max(0,z) if z>-.1 else .36+.35*(z+.1));s.add('head',s.shell(R*1.05,lambda z,x:.66+.06*z,16,96),M['hair'],line=LN*.8)
        for az,e,b,r in((-58,26,-8,.25),(-34,17,-10,.28),(-10,19,-12,.29),(14,23,-10,.28),(38,28,-6,.26),(60,34,4,.24)):L([S(az*.5+30,80,1.04),S(az+14,60,1.20),S(az+4,40,1.20),S(az+b,e,1.09)],r,lambda t:(.70+.30*sn(math.pi*min(1,t*1.2)))*(1-t**3)**.6,.55,None,1)
        for az in(-150,-110,110,150,180):L([(.05,1.10,.05),S(az,66,1.16),S(az,42,1.08)],.30,full,.5)
    if k=='braids':    # tight rows running back into two long braids with red ends
        fade(lambda z,x:.50+.22*z if z>-.1 else .478+.75*(z+.1))
        for x in(-.62,-.37,-.12,.12,.37,.62):
            pts=[]
            for i in range(15):
                e=rad(40+i*8.2);r_=math.sqrt(1-x*x);pts.append((x*1.03,r_*sn(e)*1.03,r_*cs(e)*1.03))
            for i in range(14):q=V(pts[i]).lerp(V(pts[i+1]),.5);s.add('head',sph(1,14,9,tuple(O+R*q),(R*.105,R*.082,R*.082)),M['hair'],line=LN*.55)
        for x in(-1,1):
            P=[V((x*.40,.52,-.86)),V((x*.66,.24,-.98)),V((x*.92,-.18,-.80)),V((x*1.06,-.62,-.48)),V((x*1.06,-1.04,-.22))]
            for i in range(13):
                t=i/12*3.999;j=int(t);q=P[j].lerp(P[j+1],t-j);r_=.155-.0045*i;s.add('head',sph(1,16,10,tuple(O+R*(q+V((.030*(1 if i%2 else -1),0,0)))),(R*r_,R*r_*.86,R*r_)),M['hair'] if i<11 else red,line=LN*.7)
            L([P[4],P[4]+V((x*.03,-.14,.02)),P[4]+V((0,-.30,.03))],.13,full,.8,m=red)
    if k=='curls':     # high fade with loose curls dropping on the forehead
        fade(lambda z,x:.30+.40*max(0,z) if z>-.1 else .30+.30*(z+.1));s.add('head',s.shell(R*1.05,lambda z,x:.64+.06*z,16,96),M['hair'],line=LN*.8)
        for i in range(30):
            el=90-40*math.sqrt((i+.5)/30);az=i*137.5;c=V(S(az,el,1.10));r_=.135+.02*(i%3);x_=c.cross(V((0,0,1))).normalized() if abs(c.z)<.95 else V((1,0,0));y_=c.normalized().cross(x_);n_=c.normalized();ph=g.uniform(0,6)
            L([tuple(c+(x_*cs(ph+a)+y_*sn(ph+a))*r_*(1-.10*a/2)+n_*(.02+.045*a)) for a in[j*.85 for j in range(7)]],.090,lambda t:.75+.25*sn(math.pi*t) if t<.9 else .8*((1-t)/.1)**.5,.9,None,1,sm=5,U=12,line=.7)
        for az,e in((-30,30),(-6,24),(18,31)):L([S(az,58,1.12),S(az-9,48,1.20),S(az+5,40,1.18),S(az-5,e,1.10),S(az+6,e-3,1.13)],.085,full,.9,U=14)
    if k=='mane':      # long loose hair past the shoulders, fading to white
        cap(lambda z,x:.46+.34*z-.30*x if z>-.1 else -.30,1.05)
        for az,e,o in((-64,-52,1.16),(-86,-62,1.20),(-110,-66,1.24),(-135,-68,1.26),(-160,-70,1.26),(180,-70,1.28),(160,-70,1.26),(135,-68,1.26),(110,-66,1.24),(86,-62,1.20),(64,-52,1.16)):L([S(az*.5,80,1.02),S(az*.9,46,1.12),S(az,8,1.17),S(az,-26,o),S(az+J(4),e,o+.16)],.33,lambda t:(.65+.35*sn(math.pi*min(1,t*1.1)))*(1-t**4)**.6,.42,(wht,.72),2)
        for x in(-1,1):L([S(4*x,72,1.03),S(24*x,54,1.13),S(46*x,28,1.12),S(56*x,-4,1.12)],.19,full,.5)
    if k=='undercut':  # swept over to one side with a blue flash
        blue=mat(s.name+'h7','3A8DF0','234A9A',None);fade(lambda z,x:.22+.52*max(0,z) if z>-.1 else .22+.2*(z+.1));s.add('head',s.shell(R*1.05,lambda z,x:.70+.04*z,16,96),M['hair'],line=LN*.8)
        for z,r,m in((-.58,.32,None),(-.26,.34,None),(.06,.34,None),(.36,.32,blue),(.58,.28,None)):
            q=math.sqrt(1-z*z);L([(.60*q,.80*q,z),(.36*q,1.16*q,z),(-.16*q,1.34*q+.06,z*1.05),(-.70*q,1.14*q,z*1.12),(-1.06*q,.72*q,z*1.10+.02)],r,lambda t:(.62+.38*sn(math.pi*min(1,t*1.2)))*(1-t**3)**.6,.52,None,1,m=m)
