"""Original full hairstyles for the ball-head hero. Points are in head units (centre 0, surface 1; +x his left, +y up, +z front)."""
import math
from mathutils import Vector as V
from hero import *
from hero_v3 import R,O,LN
sn=math.sin;cs=math.cos;tau=math.tau
STYLES=['tide','eclipse','crown','comet','split','storm','fin','feather','burst','locs','topknot','fringe','braids','curls','mane','undercut','ink','galaxy','smoke','kintsugi','halo','shards','duality','wings','whitelock','sidebraid','lowtail','halfup','sweepover','windswept','innerred','rattail','longstraight','longshag','longwarrior','longside','longwave','longbraids','longpony','longwind','inkarch','inkpair','inkred','inkfall','inkshort','inklong','inkgold','inkmix','snowup','snowdown','nightup','nightdown','redup','mixdown','bare','barecrack','bareband','barebrush','barepatch','baretear','wband','wrope','wdurag','wwrap','wkasa','wbeanie','wcap','wgoggles','epatch','estitch','emetal','eslant','bred','bwrap','beye','bglow']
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
    if getattr(s,'inked',0):   # turn the faces outwards so the ink line shows on pale hair
        import bmesh;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
    if dip:
        me=o.data;ink=me.materials[1] if len(me.materials)>1 else None;me.materials.append(dip[0]);k=len(me.materials)-1
        if ink:me.materials.append(ink)
        for g in me.polygons:
            i,j=divmod(g.index,U)
            if g.index>=n*U or i>=n*(dip[1]+.030*zig*(abs(((j/U*4+.25)%1)-.5)*4-1)):g.material_index=k
    return o
def style(s,k):
    M=s.M;L=lambda *a,**q:lock(s,*a,**q);cap=lambda hl,r=1.035:s.add('head',s.shell(R*r,hl,22,96),M['hair'],line=LN*.8)
    AC=__import__('os').environ.get('AC','E23A4C,8A1E48').split(',');red=mat(s.name+'h1',AC[0],AC[1],None);wht=mat(s.name+'h2','F4F1FA','B7AED2',None);teal=mat(s.name+'h3','27B8AE','12657F',None);gold=mat(s.name+'h4','F7B93E','B5652E',None)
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
    if k=='ink':       # wet black ink poured over his head and still running
        ph=[(sn(i*2.1)*.5+.5) for i in range(40)]
        cap(lambda z,x:.62+.05*sn(9*math.atan2(x,z)),1.05)
        def drip(t):
            if t<.78:return .92-.42*sn(math.pi/2*t/.78)
            u=(t-.78)/.22;return .50+.38*sn(u/.45*math.pi/2) if u<.45 else .88*math.sqrt(max(0,1-((u-.45)/.55)**2))
        for az,e,r in((-168,8,.15),(-140,26,.12),(-112,-4,.16),(-86,24,.12),(-62,2,.15),(-40,31,.11),(-19,20,.13),(8,34,.10),(30,24,.13),(52,-14,.16),(76,20,.12),(100,-2,.15),(126,24,.12),(152,0,.15)):L([S(az,62,1.02),S(az,(62*2+e)/3,1.025),S(az,(62+2*e)/3,1.025),S(az,e,1.03)],r,drip,.50,None,1,sm=22)
        for az,e,r in((52,-29,.055),(-168,-8,.045),(-112,-20,.05)):s.add('head',sph(1,18,12,tuple(O+R*V(S(az,e,1.02))),(R*r,R*r*1.35,R*r*.8)),M['hair'],line=LN*.6)
        for i in range(8):   # a splash frozen where it landed
            a=tau*i/8+.35;h=(.34,.20,.42,.24)[i%4];q=lambda r_,y:(r_*sn(a),y,r_*cs(a));L([q(.30,.92),q(.40,1.04),q(.50,1.04+h*.55),q(.60,1.04+h)],.135,lambda t:.30+.70*(1-t)**1.3 if t<.9 else .33*math.sqrt(max(0,1-((t-.9)/.1)**2)),1)
            if i%2==0:s.add('head',sph(1,18,12,tuple(O+R*V(q(.66,1.16+h))),(R*.062,R*.074,R*.062)),M['hair'],line=LN*.6)
    if k=='galaxy':    # a round cloud of hair with the night sky inside it
        sky=mat(s.name+'g1','2E2A6B','17143A',None);st=flat(s.name+'g2','FFF3C4');bl=flat(s.name+'g3','9FB6FF')
        GX=[((0,.66,-.22),1.0)]+[((x*1.0,y,z),r) for x,y,z,r in((-.86,.52,.02,.40),(-.78,.92,.04,.42),(-.42,1.26,.06,.44),(.04,1.40,.04,.46),(.48,1.24,.06,.44),(.82,.90,.04,.42),(.88,.50,.02,.40),(-.34,.94,.46,.38),(.10,1.02,.48,.40),(.50,.86,.42,.36),(-.92,.16,-.30,.42),(.92,.16,-.30,.42),(-.60,.70,-.86,.46),(0,1.10,-.80,.50),(.60,.70,-.86,.46),(0,.40,-1.0,.50),(-.70,1.10,-.42,.44),(.70,1.10,-.42,.44),(-.66,.72,.40,.30))]
        for (x,y,z),r in GX:s.add('head',sph(1,36,24,tuple(O+R*V((x,y,z))),(R*r,R*r,R*r)),sky,line=LN*.9)
        BL=[(V(q),r) for q,r in GX]
        def hit(d):   # furthest point of the cloud along d from its middle
            c=V((0,.75,-.15));b=0
            for q,r in BL:
                w=c-q;h_=w.dot(d);e=h_*h_-w.length_squared+r*r
                if e>0:b=max(b,-h_+math.sqrt(e))
            return c+d*(b+.018)
        def star(d,r,n,inner,m):
            d=V(d).normalized();c=hit(d);x=d.cross(V((0,1,0))).normalized();y=x.cross(d);c0=V((0,.75,-.15));pr=lambda q_:tuple(O+R*(hit((q_-c0).normalized())+d*.004));v=[pr(c)]
            for i in range(2*n):a=tau*i/(2*n)+math.pi/2;q=r*(1 if i%2==0 else inner);v.append(pr(c+x*q*cs(a)+y*q*sn(a)))
            s.add('head',(v,[(0,1+i,1+(i+1)%(2*n)) for i in range(2*n)]+[(0,1+(i+1)%(2*n),1+i) for i in range(0)]),m,line=0,sh=False)
        used=[]
        for i in range(260):
            az=g.uniform(-180,180);el=math.degrees(math.asin(g.uniform(-.25,.98)));d=V((cs(rad(el))*sn(rad(az)),sn(rad(el)),cs(rad(el))*cs(rad(az))))
            if hit(d).length<1.10 or (d-V((-.42,.55,.72)).normalized()).length<.34 or any((d-u_).length<.24 for u_ in used):continue
            used.append(d)
            star(d,(.150,.055,.080,.050,.105)[i%5],4,.30,st if i%3 else bl)
        q=hit(V((-.42,.55,.72)).normalized());d=V((-.42,.55,.72)).normalized();x=d.cross(V((0,1,0))).normalized();y=x.cross(d);A=[(cs(rad(a)),sn(rad(a))) for a in range(60,301,12)];B=[(.42+.80*cs(rad(a)),.80*sn(rad(a))) for a in range(282,77,-12)]
        v=[tuple(O+R*(q+d*.03+(x*(cs(.4)*u-sn(.4)*w)+y*(sn(.4)*u+cs(.4)*w))*.20)) for u,w in A+B];n=len(A);mm=len(B);f=[(i,i+1,n+mm-1-min(mm-1,round((i+1)*(mm-1)/(n-1))),n+mm-1-min(mm-1,round(i*(mm-1)/(n-1)))) for i in range(n-1)]
        s.add('head',(v,[tuple(dict.fromkeys(g_)) for g_ in f if len(set(g_))>2]),st,line=0,sh=False)
    if k=='smoke':     # hair that never settles: it rises off him like smoke
        cap(lambda z,x:.60+.08*z if z>-.1 else .592+.6*(z+.1));gry=mat(s.name+'s1','6E6788','4A4460',None);w=lambda t:(.62+.38*sn(math.pi*min(1,t*1.5)))*(1-t)**.55
        for x,z,h,b,r in((-.46,-.05,.86,-.24,.30),(.0,-.10,1.42,.10,.36),(.44,-.05,.98,.26,.30),(-.22,.24,1.02,-.10,.28),(.24,.22,.72,.14,.26),(-.20,-.40,1.12,-.22,.30),(.24,-.42,1.20,.18,.30)):
            L([(x,.76,z),(x*1.15-.12,.98+h*.18,z),(x*1.05+.16+b*.4,.98+h*.45,z*.9),(x+b-.14,.98+h*.75,z*.8),(x+b*1.5+.10,.98+h,z*.8)],r,w,.75,(gry,.52),3,face=(0,0,1))
        for x,y,z,r in((.24,2.52,-.08,.075),(-.62,2.0,-.05,.06),(.80,2.06,-.05,.065),(-.40,2.30,-.1,.045)):s.add('head',sph(1,18,12,tuple(O+R*V((x,y,z))),(R*r,)*3),gry,line=LN*.6)
    if k=='kintsugi':  # black glass hair, broken once and mended with gold; the cracks run on into his head
        gd=flat(s.name+'k1','F5B83A');s.add('head',s.shell(R*1.06,lambda z,x:.44+.18*z-.10*x if z>-.1 else .422+.65*(z+.1),22,96),M['hair'],line=LN*.8)
        for p in(((-.05,.86,.44),(.44,.98,.50),(.86,.76,.42),(1.12,.44,.22)),((-.10,.92,.10),(.44,1.12,.12),(.92,.92,.06),(1.18,.62,-.10)),((-.12,.86,-.34),(.36,1.06,-.34),(.82,.86,-.40),(1.06,.56,-.50)),((.0,.84,.50),(-.40,.88,.50),(-.76,.64,.44),(-.94,.34,.30))):
            L(p,.34,full,.45);q=[V(p[0]).lerp(V(p[1]),.35),V(p[0]).lerp(V(p[1]),.75),V(p[1]).lerp(V(p[2]),.35),V(p[1]).lerp(V(p[2]),.80)];L([tuple(o_*1.125+V((0,0,.07*(1 if i%2 else -1)))) for i,o_ in enumerate(q)],.042,lambda t:1-.6*t,.7,None,1,sm=1,U=8,m=gd,line=.4)
        def crack(P,r):
            Q=[]
            for (a,b),(c,d) in zip(P,P[1:]):
                for i in range(6):Q.append((a+(c-a)*i/6,b+(d-b)*i/6))
            Q.append(P[-1]);L([S(a,b,1.075 if b>30 else 1.018) for a,b in Q],r,lambda t:1-.75*t,.5,None,1,sm=2,U=8,m=gd,line=.45)
        crack([(-24,74),(-34,58),(-24,46),(-36,34),(-30,20),(-40,8),(-36,-4)],.062);crack([(-24,46),(-10,38),(-6,28)],.042);crack([(-36,34),(-52,30),(-58,18)],.042);crack([(40,72),(52,56),(44,44),(58,32),(54,18)],.052);crack([(44,44),(30,36)],.036);crack([(-24,74),(20,82),(40,72)],.030);crack([(-120,66),(-104,48),(-116,34),(-104,16)],.03);crack([(130,64),(112,46),(122,28)],.03)
    if k=='halo':      # one ring of hair circling above him, snapped open at the front
        cap(lambda z,x:.70+.08*z if z>-.1 else .692+.5*(z+.1));c=V((0,1.30,-.06));T=rad(-16)
        def H_(a,r=.92):x,z=r*sn(rad(a)),r*cs(rad(a));return tuple(c+V((x*cs(T),x*sn(T)+.10*z,z)))
        w=lambda t:min(1,.62+1.1*t)*(1-t)**.42
        L([(0,.94,-.20),(-.02,1.10,-.62),H_(188),]+[H_(188+i*18) for i in range(1,9)],.185,w,.9,(gold,.74),3,face=(0,1,0));L([(.02,.94,-.20),(.02,1.08,-.62),H_(174)]+[H_(174-i*18) for i in range(1,7)],.185,w,.9,(gold,.70),3,face=(0,1,0))
        for a,r in((354,.055),(8,.040),(22,.028)):s.add('head',sph(1,16,10,tuple(O+R*V(H_(a))),(R*r*1.2,)*3),gold,line=LN*.6)
    if k=='shards':    # hair that broke and never fell: black shards hanging in the air round his head
        cap(lambda z,x:.66+.10*z+.06*sn(11*math.atan2(x,z)) if z>-.1 else .65+.5*(z+.1),1.04);cy=mat(s.name+'c1','35D6E8','1682A6',None)
        for i,(az,el,l,w_,o) in enumerate(((-8,62,.46,.20,.12),(-52,48,.56,.21,.14),(-92,36,.62,.22,.16),(-138,42,.60,.22,.16),(40,54,.50,.20,.12),(84,38,.60,.22,.16),(132,42,.60,.22,.16),(180,36,.56,.22,.16),(-70,70,.78,.23,.18),(70,72,.70,.22,.18),(180,72,.80,.23,.18),(-30,82,.92,.24,.16),(-112,20,.26,.12,.34),(108,20,.24,.11,.34),(-30,60,.20,.09,.62),(20,74,.22,.10,.86),(-80,54,.22,.10,.92),(84,58,.20,.09,.88))):
            d=(V(S(az,el))+V((-.12,.30,-.08))).normalized();c=V(S(az,el,1.0+o));x=d.cross(V((.3,.1,1))).normalized();y=x.cross(d);e_=.35+.12*(i%3)
            v=[c]+[c+d*l*e_+(x*cs(a)+y*sn(a)*.45)*w_ for a in(.2,1.9,3.3,4.9)]+[c+d*l+x*.05*(1 if i%2 else -1)*l]
            s.add('head',([tuple(O+R*p) for p in v],[(0,1+(j_+1)%4,1+j_) for j_ in range(4)]+[(5,1+j_,1+(j_+1)%4) for j_ in range(4)]),cy if i in(3,6,9,12,15,17) else M['hair'],line=LN*.8)
    if k=='duality':   # split down the middle: wild black flame one side, calm white the other
        for sg,m in((-1,M['hair']),(1,wht)):
            v,f=s.shell(R*1.045,lambda z,x:.50+.20*z if z>-.1 else .48+.70*(z+.1),22,96);f=[g_ for g_ in f if sg*sum(v[i][0] for i in g_)>=-1e-4];s.add('head',(v,f),m,line=LN*.8)
        for az,el,l,r in((-150,34,.70,.32),(-112,36,.74,.32),(-78,44,.80,.34),(-46,56,.72,.32),(-130,62,.96,.36),(-80,70,1.02,.36),(-30,76,.88,.32)):
            p=V(S(az,el,.92));d=(p*.8+V((-.30,.80,-.05))).normalized();L([p,p+d*l*.50+V((-.05,0,0)),p+d*l],r,spike,.62,(red,.76),2)
        for z,e,r in((.62,.40,.26),(.34,.10,.32),(-.02,-.10,.34),(-.38,-.20,.34),(-.70,-.10,.30)):
            q=math.sqrt(1-z*z*.86)*1.05;L([(.06,1.0*q,z),(.46*q,.98*q,z*1.02),(.94*q,.62*q,z*1.03),(1.10*q,.24,z*1.03),(.98*q,e-.36,z*1.02)],r,lambda t:(.65+.35*sn(math.pi*min(1,t*1.2)))*(1-t**4)**.6,.42,None,1,m=wht)
        L([S(-8,60,1.03),S(-22,46,1.12),S(-30,28,1.10)],.17,full,.5);L([S(8,62,1.03),S(26,50,1.12),S(44,30,1.10)],.19,full,.5,m=wht)
    if k=='wings':     # hair that folds back into two wings, ready to open
        cap(lambda z,x:.54+.16*z+.12*x if z>-.1 else .524+.62*(z+.1));L([S(0,40,1.0),S(0,70,1.10),S(180,70,1.08)],.26,both,.5)
        for x in(-1,1):
            for i,(e,l,h,r) in enumerate(((44,1.20,.92,.25),(34,1.12,.62,.24),(24,.98,.34,.22),(14,.80,.10,.19))):p=V(S(x*66,e,.98));L([p,p+V((x*l*.42,h*.30+.06,-.10)),p+V((x*l*.80,h*.72,-.28)),p+V((x*l*.98,h*1.12,-.50))],r,lambda t:(.70+.30*sn(math.pi*min(1,t*1.3)))*(1-t**3)**.6,.34,(wht,.68),3,face=(0,.1,1))
    # ---- normal hair, one signature each
    leaf=lambda t:(.58+.42*sn(math.pi*min(1,t*1.25)))*(1-t**2.6)**.62
    def fall(az,e,r=.27,o=1.12,dx=0,rt=76,kick=.0,az0=.55,fl=.45,**q):   # a lock combed from the crown down to angle e, tip pushed dx degrees sideways
        m1=rt+(e-rt)*.42;m2=rt+(e-rt)*.76;return L([S(az*az0,rt,1.03),S(az*(az0+1)/2,m1,o+.02),S(az,m2,o+.03),S(az+dx,e,o+kick)],r,leaf,fl,**q)
    def back(e,o=1.12,r=.32,kick=.05,a0=70,n=11,j=6):
        for i in range(n):az=a0+(360-2*a0)*i/(n-1);az=az if az<=180 else az-360;fall(az,e+J(j),r,o,J(5),kick=kick,az0=.8)
    def tie(p,d,r,m=red,w=.05):x=V(d).normalized();L([tuple(V(p)-x*w),tuple(p),tuple(V(p)+x*w)],r,lambda t:1,1,None,1,m=m,line=.7)
    def plait(P,n,r0,r1,tail=3,m=red):
        P=[V(p) for p in P]
        for i in range(n):
            t=i/(n-1)*(len(P)-1.001);j=int(t);q=P[j].lerp(P[j+1],t-j);u=(P[j+1]-P[j]).normalized();y=u.cross(q.normalized());r=r0+(r1-r0)*i/(n-1);s.add('head',sph(1,16,10,tuple(O+R*(q+y*r*.28*(1 if i%2 else -1))),(R*r,R*r*1.05,R*r)),M['hair'],line=LN*.6)
        e=P[-1];d=(P[-1]-P[-2]).normalized();tie(e+d*.03,d,r1*1.05,m,.04);L([e+d*.05,e+d*.17,e+d*.34],r1*1.5,full,.9)
    if k=='whitelock': # layered side part, one white lock that will not lie flat
        cap(lambda z,x:.50+.16*z-.06*x if z>-.1 else .484+.85*(z+.1));back(2,1.10,.31)
        for az,e,r,dx in((64,-2,.27,-4),(82,-6,.27,0),(-64,-2,.27,4),(-82,-6,.27,0)):fall(az,e,r,1.12,dx)
        for a,e,r in((-14,30,.25),(-32,22,.27),(-50,12,.27)):L([S(26,74,1.03),S(a*.2+8,62,1.17),S(a*.75,46,1.18),S(a-6,e,1.09)],r,leaf,.45)
        for a,e,r in((44,26,.24),(60,14,.25)):L([S(26,74,1.03),S(a*.8,60,1.13),S(a,42,1.14),S(a+4,e,1.09)],r,leaf,.45)
        L([S(24,72,1.05),S(12,66,1.25),S(-4,50,1.31),S(-16,30,1.20),S(-14,19,1.13)],.165,leaf,.5,None,1,m=wht)
    if k=='sidebraid': # shaggy cut to the jaw with one thin braid in front of the ear
        cap(lambda z,x:.52+.18*z if z>-.1 else .50+.95*(z+.1));back(-26,1.12,.31,.10)
        for az,e,r,dx in((-22,34,.23,-10),(-6,27,.22,-6),(10,33,.22,8),(-42,20,.25,-6),(30,25,.24,8),(48,10,.25,6),(-60,2,.26,-4),(70,-14,.27,4),(-78,-18,.27,-4)):fall(az,e,r,1.12,dx)
        for az in(-140,-80,-20,40,100,170):L([S(az,64,1.05),S(az,72,1.18),S(az+16,58,1.20)],.24,full,.55)
        plait([S(-44,34,1.17),S(-46,14,1.21),S(-46,-6,1.22),S(-46,-26,1.24),S(-45,-44,1.30)],13,.082,.062)
    if k=='lowtail':   # centre part, long tail tied low and worn over the shoulder
        cap(lambda z,x:.58+.18*z-.34*x*(z>0) if z>-.1 else .24+.9*(z+.1))
        for x in(-1,1):
            for a,e,r in((26,22,.24),(46,4,.25),(62,-18,.22)):L([S(3*x,74,1.03),S(a*x*.55,60,1.14),S(a*x,38,1.15),S((a+8)*x,e,1.10)],r,leaf,.45)
            for a,e in((86,8),(112,-4),(140,-14),(168,-20)):L([S(a*x*.6,72,1.03),S(a*x,40,1.08),S(a*x+x*6,e,1.07)],.30,leaf,.38)
        p=V((-.52,-.44,-.90));tie(p,(-.5,-.7,.35),.17,red,.07)
        for d,r in((0,.27),(.10,.20),(-.10,.20)):L([p,p+V((-.32,-.18,.14)),V((-1.02+d*.6,-.98,-.18+d)),V((-1.0+d,-1.44,.34)),V((-.86+d*1.4,-1.86-.1*abs(d),.52))],r,lambda t:(.55+.45*sn(math.pi*min(1,t*1.5)))*(1-t**3)**.6,.75)
    if k=='halfup':    # top tied up in a rough little bun, the rest left down to the jaw
        cap(lambda z,x:.54+.16*z-.10*x if z>-.1 else .524+.95*(z+.1));back(-30,1.11,.30,.08,60,12)
        for az in(-60,-36,-12,12,36,60):L([S(az*1.1,36,1.02),S(az,58,1.11),(.0,1.08,-.36)],.23,both,.45)
        c=V((0,1.20,-.46));s.add('head',sph(1,30,20,tuple(O+R*c),(R*.30,R*.26,R*.28)),M['hair'],line=LN*.8);tie(c+V((0,-.17,.09)),(0,.9,-.45),.20,red,.045)
        for d in((-.40,.20,.02),(.36,.28,-.06),(.08,.44,-.06),(-.16,.36,-.22)):L([c,c+V(d)*.65+V((0,.05,0)),c+V(d)],.14,full,.6)
        for a,e,q in((-34,-2,.095),(38,6,.085),(-22,24,.07)):L([S(a*.7,52,1.03),S(a,40,1.14),S(a*1.2,20,1.14),S(a*1.12,e,1.11)],q,full,.6)
    if k=='sweepover': # one side cropped close with a small cut line, the long side falls to the cheek
        fade(lambda z,x:.16+.42*max(0,z) if z>-.1 else .16-.2*(z+.1));cap(lambda z,x:.62+.08*z if z>-.1 else .61+.6*(z+.1))
        for z,y,r in((-.62,-.10,.30),(-.34,-.22,.32),(-.04,-.24,.32),(.26,-.14,.31),(.50,.04,.28)):
            q=math.sqrt(1-z*z*.82)*1.05;L([(-.46*q,.80*q,z*.9),(-.14*q,1.13*q,z),(.44*q,1.04*q,z*1.04),(.92*q,.60*q,z*1.08),(1.05*q,y+.22,z*1.10),(.95*q,y,z*1.10)],r,leaf,.42,None,1)
        L([(-.40,.84,.40),(-.04,1.12,.50),(.36,.94,.72),(.62,.58,.88),(.70,.26,.88)],.25,leaf,.42)
        for e in(27,34):L([S(a,e-(a+90)*.05,1.026) for a in(-112,-94,-76,-58)],.036,both,.6,None,1,m=wht,line=0)
    if k=='windswept': # short and thick, always blown the same way, even indoors
        cap(lambda z,x:.52+.18*z-.04*x if z>-.1 else .50+.85*(z+.1))
        for y,z,l,r in((.60,.62,.52,.23),(.78,.44,.70,.27),(.90,.18,.78,.29),(.92,-.12,.80,.30),(.84,-.42,.74,.30),(.66,-.66,.64,.28)):
            for x0 in(.55,.0,-.50):
                x=x0*.8;l=l*(1 if x0>-.4 else .62);yy=math.sqrt(max(.1,1-x*x-z*z))*1.0;p=V((x,yy,z));L([p,p+V((-l*.34,.20+.06*sn(z*9+x0*4),0)),p+V((-l*.74,.20,-.04)),p+V((-l,.24+.22*(y-.6)+.16*sn(z*7+x0*3),-.06-.12*sn(z*5)))],r*.92,leaf,.6)
        for a,e,dx in((34,32,-20),(14,28,-22),(-8,26,-22),(-32,24,-20)):fall(a,e,.20,1.11,dx,az0=.8)
        for a,e in((78,14),(100,8),(-100,8),(130,4),(-130,4),(160,0),(-160,0)):fall(a,e,.28,1.08,-8,az0=.8)
    if k=='innerred':  # soft waves to the chin; lift them and the underside is red
        cap(lambda z,x:.54+.18*z-.26*x*(z>0) if z>-.1 else .30+.95*(z+.1))
        def wv(a,e,r,o,m=None,x0=.5):n=6;L([S(a*x0,76,1.02)]+[S(a*(x0+(1-x0)*min(1,i/3))+6*sn(i*2.1+a),70+(e-70)*i/n,o+.05*sn(i*1.9+a*.1)) for i in range(1,n+1)],r,leaf,.5,None,1,m=m)
        for x in(-1,1):
            for a,e in((52,-32),(72,-40),(94,-44),(118,-46),(144,-48),(170,-48)):wv(a*x,e,.25,1.07,red,.85)
            for a,e in((30,14),(46,-8),(66,-20),(90,-24),(116,-26),(142,-28),(168,-28)):wv(a*x,e,.29,1.17,None,.6 if a>50 else .2)
    if k=='rattail':   # neat short cut, with one long thin braid at the back he has never cut
        cap(lambda z,x:.50+.20*z if z>-.1 else .48+.80*(z+.1))
        for a,e,dx in((-46,28,-8),(-28,31,-10),(-10,30,-10),(8,33,-8),(26,33,8),(44,28,8)):fall(a,e,.22,1.11,dx,az0=.6)
        for a in(-150,-116,-84,-64,64,84,116,150,180):fall(a,8+J(4),.28,1.08,J(6),az0=.8)
        for a in(-150,-100,-50,0,50,100,150):L([S(a,66,1.03),S(a,74,1.16),S(a+12,60,1.17)],.23,full,.55)
        plait([(-.10,-.10,-1.08),(-.34,-.34,-1.16),(-.72,-.62,-1.02),(-.98,-.92,-.80),(-1.10,-1.24,-.60),(-1.28,-1.54,-.50)],20,.115,.075)
    # ---- longish hair: rolls over the ball of the head, then hangs straight down
    lw=lambda t:(.60+.40*sn(math.pi*min(1,t*1.4)))*(1-t**5)**.62
    def hang(az,y,r=.30,o=1.14,x0=.6,bow=.0,flip=.0,sway=0,fl=.40,n=4,wave=0,rt=76,**q):
        a=rad(az);sx,cz=sn(a),cs(a);P=[S(az*x0,rt,1.03),S(az*(x0+1)/2,min(52,rt-8),o+.01),S(az,22,o+.03)];w0=o+.05;b0=P[-1][1]
        for i in range(1,n+1):
            k=i/n;yy=.18+(y-.18)*k;w=w0-(.20-bow)*k+(flip*k**3);ph=wave*sn(i*2.0+az*.07);P.append((w*sx+sway*k*k+ph*cs(a),yy,w*cz-ph*sx))
        return L(P,r,lw,fl,**q)
    def curtain(y,a0=62,n=13,r=.31,**q):
        for i in range(n):az=a0+(360-2*a0)*i/(n-1);az=az if az<=180 else az-360;hang(az,y-.14*(1-abs(abs(az)-180)/120)+(.30 if i%2 else -.04)+J(.07),r*(1.08 if i%2 else 1),o=1.17 if i%2 else 1.13,x0=.8,**q)
    def part(x_,ends,r=.24,o=1.15,y=74):   # front pieces falling from a parting at angle x_
        for a,e in ends:L([S(x_+(4 if a>x_ else -4),y,1.03),S(x_+(a-x_)*.50,60,o),S(x_+(a-x_)*.85,40,o+.02),S(a,e,o-.03)],r,leaf,.45)
    if k=='longstraight':  # smooth and straight, down past the shoulder blades
        cap(lambda z,x:.60+.18*z-.36*x*(z>0) if z>-.1 else -.2,1.04);curtain(-1.72,60,13,.32)
        for x in(-1,1):
            for a,y,r in((40,-.70,.23),(54,-1.15,.27)):hang(a*x,y,r,x0=.10)
    if k=='longshag':      # layered, choppy, ends flicking out at the shoulders
        cap(lambda z,x:.52+.18*z if z>-.1 else -.1,1.04);curtain(-1.12,60,12,.29,flip=.34)
        for i in range(10):az=66+228*i/9;az=az if az<=180 else az-360;hang(az,-.42+J(.08),.27,o=1.20,x0=.8,flip=.26)
        part(10,((-14,29),(-32,22),(-50,8),(28,30),(46,16)),.24)
        for az in(-130,-70,-15,45,100,165):L([S(az,62,1.08),S(az,70,1.22),S(az+18,54,1.27)],.25,full,.5)
    if k=='longwarrior':   # half tied up in a red cord, half left loose down his back
        cap(lambda z,x:.52+.16*z-.10*x if z>-.1 else -.2,1.04);curtain(-1.60,72,12,.31)
        for az in(-62,-38,-13,13,38,62):L([S(az*1.1,35,1.02),S(az,58,1.13),(.0,1.02,-.52)],.24,both,.45)
        c=V((0,1.02,-.66));tie(c,(0,.75,-.65),.19,red,.07)
        for d,r in((0,.24),(-.22,.17),(.22,.17)):L([c,c+V((d*.4,.30,-.26)),c+V((d*.9,.22,-.62)),c+V((d*1.3,-.36,-.80)),c+V((d*1.7,-1.05,-.74))],r,lw,.7)
        for a,y in((-44,-.72),(47,-.60)):hang(a,y,.095,x0=.62,fl=.7,rt=54)
    if k=='longside':      # everything over one shoulder, red at the ends
        cap(lambda z,x:.54+.16*z-.06*x if z>-.1 else .30+1.0*(z+.1),1.04)
        for az in(74,98,122,146,170,-168,-144):L([S(az*.7 if az>0 else az*.9,72,1.03),S(az,44,1.13),S(az+18,10,1.13),(-.10-.004*(180-abs(az)),-.52,-1.02),(-.86,-.86,-.62)],.30,leaf,.42)
        for a,y,r,d in((-58,-1.10,.29,.0),(-74,-1.62,.33,.05),(-92,-1.88,.35,.0),(-110,-1.74,.34,.0),(-128,-1.46,.31,.0)):hang(a,y,r,bow=.10,sway=.10,x0=.7,dip=(red,.76),zig=2)
        part(30,((8,34),(-14,28),(-34,18),(-50,2)),.26);part(30,((50,24),(66,8)),.24)
    if k=='longwave':      # loose waves past the shoulders, red hidden underneath
        cap(lambda z,x:.56+.18*z-.30*x*(z>0) if z>-.1 else -.2,1.04)
        for x in(-1,1):
            for a,y in((50,-1.30),(66,-1.52),(86,-1.66),(108,-1.74),(130,-1.78),(152,-1.80),(173,-1.80)):hang(a*x,y,.23,o=1.05,x0=1,n=6,wave=.07,m=red,rt=30)
            for a,y in((50,-.62),(62,-1.02),(78,-1.24),(100,-1.34),(122,-1.40),(146,-1.42),(170,-1.44)):hang(a*x,y,.29,o=1.18,x0=.15 if a<55 else .7,n=6,wave=.10)
    if k=='longbraids':    # loose at the back, a braid on each side tied in red
        cap(lambda z,x:.58+.18*z-.36*x*(z>0) if z>-.1 else -.2,1.04);curtain(-1.62,74,12,.31)
        for x in(-1,1):
            part(0,((30*x,30),(48*x,16)),.23)
            plait([S(52*x,28,1.18),S(54*x,8,1.22),(1.0*x,-.24,.70),(.96*x,-.66,.68),(.90*x,-1.12,.66)],15,.120,.080)
    if k=='longpony':      # high tail, tied tight, whipping out behind him
        cap(lambda z,x:.50+.16*z-.14*x if z>-.1 else .24+.95*(z+.1),1.04);c=V((-.10,1.06,-.52))
        for az in(-150,-115,-80,-50,-17,17,50,80,115,150,180):L([S(az,(-22 if abs(az)>140 else -8 if abs(az)>100 else 18) if abs(az)>70 else 37,1.03),S(az,56,1.10),tuple(c)],.25,both,.42)
        tie(c+V((-.06,.10,-.06)),(-.6,.75,-.5),.20,red,.08);p=c+V((-.10,.16,-.10))
        for dy,dz,r,l in((0,0,.30,1),(.16,.10,.22,.88),(-.18,.06,.24,.92),(-.04,-.26,.24,.96)):L([p,p+V((-.40*l,.34+dy*.6,-.06+dz)),p+V((-.92*l,.14+dy,-.12+dz)),p+V((-1.24*l,-.46+dy,-.14+dz)),p+V((-1.60*l,-.94+dy*1.5,-.10+dz))],r,lw,.7)
        part(6,((-20,30),(-40,14),(30,28),(50,10)),.15)
    if k=='longwind':      # shoulder length, parted deep, one white lock running its whole length
        cap(lambda z,x:.54+.18*z-.08*x if z>-.1 else -.1,1.04);curtain(-1.18,66,12,.31,bow=.06)
        for a,y,r in((-30,-.02,.24),(-46,-.52,.28),(-62,-.96,.30)):L([S(34,73,1.03),S(a*.2+10,64,1.19),S(a*.8,40,1.22),S(a,8,1.22),(1.12*sn(rad(a*1.1)),min(-.1,y*.6),1.12*cs(rad(a*1.1))),(1.02*sn(rad(a*1.1)),y-.1,1.0*cs(rad(a*1.1)))],r,lw,.42)
        for a,y,r in((54,-.60,.25),(70,-.96,.29)):hang(a,y,r,x0=.65)
        L([S(30,74,1.10),S(10,66,1.29),S(-22,46,1.33),S(-38,14,1.33),(-.78,-.26,1.02),(-.70,-.72,.92)],.125,lw,.5,None,1,m=wht)
    # ---- ink drop family
    stem=lambda t:1.25-.80*t
    def bead(p,r,m=None,shine=True,neck=1.9,tilt=0):   # heavy teardrop hanging under p, with a wet highlight
        p=V(p);H_=r*(neck+1.1);L([p,p+V((tilt*.3,-H_*.5,0)),p+V((tilt,-H_,0))],r,lambda t:max(.10,(t/.62)**1.35) if t<.62 else math.sqrt(max(0,1-((t-.62)/.38)**2)),1,None,1,m=m,sm=14)
        if shine:c=p+V((tilt*.6-r*.42,-H_*.58,r*.80));s.add('head',sph(1,14,10,tuple(O+R*c),(R*r*.17,R*r*.30,R*r*.10)),wht,line=0,sh=False)
    def pour(D,cy=.62,am=.05,m=None,top=62):
        cap(lambda z,x:cy+am*sn(9*math.atan2(x,z)) if z>-.2 else cy-.05+am*sn(9*math.atan2(x,z)),1.05)
        def dr(t):
            if t<.78:return .95-.42*sn(math.pi/2*t/.78)
            u=(t-.78)/.22;return .53+.40*sn(u/.45*math.pi/2) if u<.45 else .93*math.sqrt(max(0,1-((u-.45)/.55)**2))
        for d in D:
            az,e,r=d[:3];L([S(az,top,1.02),S(az,(top*2+e)/3,1.03),S(az,(top+2*e)/3,1.03),S(az,e,1.04)],r,dr,.55,None,1,sm=22,m=d[3] if len(d)>3 else m)
            if r>=.13:q=V(S(az-3.2,e+4.5,1.04+r*.43));s.add('head',sph(1,14,10,tuple(O+R*q),(R*r*.13,R*r*.30,R*r*.13)),wht,line=0,sh=False)
    BK=[(100,6,.15),(122,26,.12),(145,2,.15),(168,22,.13),(-168,4,.15),(-146,26,.12),(-124,0,.15)]
    if k=='inkarch':   # one long hair bowed right over his forehead by a huge drop
        P=[(0,.95,-.10),(.06,1.30,-.06),(-.10,1.62,.06),(-.46,1.68,.30),(-.74,1.44,.52),(-.80,1.20,.62)];L(P,.070,stem,1,face=(.25,0,1));bead(P[-1],.155)
    if k=='inkpair':   # two hairs, a big drop and a small one, like scales
        A=[(-.02,.95,0),(-.04,1.24,.0),(-.24,1.52,.04),(-.56,1.52,.08),(-.74,1.30,.10)];B=[(.03,.95,0),(.08,1.18,0),(.24,1.36,.02),(.46,1.34,.04),(.56,1.20,.05)];L(A,.066,stem,1,face=(.25,0,1));bead(A[-1],.150);L(B,.058,stem,1,face=(.25,0,1));bead(B[-1],.095)
    if k=='inkred':    # the ink has turned red at the tip
        A=[(0,.95,0),(.05,1.26,.0),(-.10,1.56,.02),(-.44,1.60,.05),(-.68,1.36,.08)];L(A,.068,stem,1,(red,.62),1,face=(.25,0,1));bead(A[-1],.165,red)
    if k=='inkfall':   # caught at the moment a drop lets go
        A=[(0,.95,0),(.10,1.22,.0),(.06,1.54,.02),(-.28,1.74,.05),(-.70,1.62,.08),(-.98,1.38,.10)];L(A,.066,stem,1,face=(.25,0,1));bead(A[-1],.085,neck=2.6);bead((-1.02,1.02,.12),.125,neck=1.5);bead((-1.20,.52,.14),.060,neck=1.3,shine=False)
        s.add('head',s.shell(R*1.03,lambda z,x:.93+.012*sn(6*math.atan2(x,z)),10,72),M['hair'],line=LN*.7)
    if k=='inkshort':  # neat cap of ink with short even drips, like a haircut
        pour([(az,e,r) for az,e,r in((-80,20,.15),(-58,32,.12),(-37,25,.14),(-16,34,.12),(5,28,.14),(26,35,.12),(47,24,.14),(70,30,.12),(86,18,.14))]+[(a,e+6,r) for a,e,r in BK],.66,.03)
    if k=='inklong':   # poured over one side: long runs past the jaw, clean on the other
        pour([(-96,-34,.17),(-76,-14,.14),(-58,-40,.17),(-41,6,.13),(-24,27,.12),(-6,36,.11),(14,40,.10),(38,42,.10),(66,38,.11)]+[(100,34,.12),(124,26,.13),(146,8,.14),(168,-12,.15),(-168,-26,.16),(-146,-8,.14),(-122,-38,.17)],.68,.03);bead(S(-58,-47,1.05),.060,neck=1.2,shine=False)
    if k=='inkgold':   # black ink with two runs of gold in it
        gp=mat(s.name+'gp','F5B83A','B06A22',None);pour([(-84,4,.16),(-62,24,.12),(-42,8,.15,gp),(-21,31,.12),(0,24,.13),(22,35,.11),(44,14,.14),(64,-10,.15,gp),(84,16,.13)]+BK,.63,.04)
        for az in(-42,64):L([S(az,80,1.05),S(az,66,1.075),S(az,54,1.06)],.10,both,.6,None,1,m=gp)
    if k=='inkmix':    # dripping ink hair AND the one bent hair with its heavy drop
        pour([(-82,2,.16),(-60,24,.12),(-39,12,.15),(-19,32,.11),(2,26,.13),(24,36,.11),(46,20,.13),(68,-4,.15),(86,20,.12)]+BK,.64,.04)
        A=[(0,.95,0),(.06,1.28,.0),(-.08,1.56,.02),(-.42,1.60,.05),(-.66,1.38,.08)];L(A,.085,stem,1,face=(.25,0,1));bead(A[-1],.150)
    # ---- tall white spikes / soft white fringe
    snow=mat(s.name+'w1','FBFAFF','A9A8DA',None);H_=M['hair']
    def kap(hl,m,r=1.04):s.add('head',s.shell(R*r,hl,22,96),m,line=LN*.8)
    tall=lambda t:(1-t)**.82*1.12*(.84+.16*sn(math.pi*min(1,t*1.6)))
    def up(m,dip=None):     # thick spikes brushed straight up, a little fanned; close-cropped underneath
        g.seed(4);kap(lambda z,x:.62+.04*z+.05*x if z>-.1 else .616+.35*(z+.1),m)
        rows=[(46,(-66,-44,-22,0,22,44,66),.74,.23,.10),(44,(-88,88,-112,112,-136,136,-160,160,180),.66,.25,-.10),(64,(-70,-35,0,35,70,108,-108,145,-145,180),.98,.27,.0),(82,(0,90,180,-90),1.12,.27,.0)]
        for el,A,l,r,dz in rows:
            for i,az in enumerate(A):
                p=V(S(az+J(4),el,.98));d=V((p.x*.62,1.0,p.z*.42-.10)).normalized();q=l*(1+J(.13));b=V((J(.10),0,J(.05)))
                L([p,p+d*q*.36+V((p.x*.10,0,dz*.5)),p+d*q*.72+b*.4,p+d*q+b],r,tall,.62,dip and (dip,.66),2,m=m)
        for az,x in((-58,-.05),(-30,.05),(4,-.07),(34,.05),(60,.06)):p=V(S(az,43,1.02));L([p,p+V((x*.4,.16,.09)),p+V((x,.44+J(.05),.05))],.165,spike,.55,m=m)
    def down(m,dip=None,mix=None):   # full, airy, falling over the forehead to the brows
        g.seed(7);kap(lambda z,x:.48+.18*z if z>-.1 else .46+.85*(z+.1),m)
        for i,az in enumerate((180,150,-150,120,-120,94,-94,72,-72)):L([S(az*.7,72,1.03),S(az*.9,52,1.20),S(az,26,1.25),S(az+J(6),(-14 if abs(az)>110 else 2)+J(6),1.14+.04*(i%2))],.34,leaf,.5,dip and (dip,.74),2,m=m)
        for i,(a,e,b) in enumerate(((-64,6,-8),(-46,16,-8),(-28,14,8),(-11,20,-9),(6,14,8),(23,20,-7),(40,14,9),(58,8,7))):L([S(a*.35,76,1.05),S(a*.8,60,1.25),S(a,40,1.27),S(a+b,e,1.10)],.245,leaf,.52,dip and (dip,.72),2,m=(mix if mix and i in(2,5) else m))
        for az,e,q in((-120,60,.30),(-60,66,.34),(-15,70,.36),(35,68,.34),(85,64,.32),(140,60,.30)):L([S(az-40,80,1.06),S(az-22,74,1.27),S(az,e-6,1.24+q*.42)],.25,leaf,.6,m=m)
    s.inked=1
    if k=='snowup':up(snow)
    if k=='snowdown':down(snow)
    if k=='nightup':up(H_,wht)
    if k=='nightdown':down(H_,None,snow)
    if k=='redup':up(snow,red)
    if k=='mixdown':down(snow,H_)
    # ---- no hair at all: the bare head, plain or with one signature mark
    def flatm(P,r,prof,m,sm=16):   # ink painted on the skin; extra points keep it on the ball
        Q=[];P=[V(p) for p in P]
        for a,b in zip(P,P[1:]):n=max(1,int((b-a).length/.06));Q+=[(a.lerp(b,i/n)).normalized()*1.008 for i in range(n)]
        L(Q+[P[-1].normalized()*1.008],r,prof,.10,None,1,line=0,m=m,sm=2)
    if k=='bare':pass
    if k=='barecrack':   # a crack running down from the crown, with small side cracks
        F=lambda P,r:flatm([S(a,e,1.004) for a,e in P],r,lambda t:1.05-.85*t,M['hair'],3)
        F(((40,88),(-4,72),(-30,62),(-14,51),(-36,42),(-27,30),(-44,20),(-38,8),(-47,-4)),.060)
        F(((-14,51),(4,48),(2,40),(15,34)),.036);F(((-36,42),(-54,38),(-58,28)),.034);F(((-30,62),(-62,60),(-74,50)),.034);F(((-44,20),(-56,16),(-60,8)),.026);F(((40,88),(110,78),(125,66),(118,56)),.032)
    if k=='bareband':    # HIS SIGNATURE: long red headband, knotted behind, two tails that stream out
        ring_=[S(a,30+5*cs(rad(a)),1.006) for a in range(-180,181,8)];s.inked=1
        L(ring_,.118,lambda t:1,.20,None,1,m=red,sm=4,line=1.1)
        for d,w in((.030,.030),(-.036,.024)):L([S(a,30+5*cs(rad(a))+d*57,1.034) for a in range(-52-int(d*200),-8 if d>0 else -20,6)],w*.5,lambda t:.15+sn(math.pi*t),.2,None,1,line=0,m=mat(s.name+'bf',*(('B02A44','7A1840') if AC[0]=='E23A4C' else (AC[1],AC[1])),None),sm=4)
        c=V(S(180,25,1.07));L([c+V((-.13,.05,.02)),c+V((0,0,-.06)),c+V((.13,-.05,.02))],.12,lambda t:.55+.45*sn(math.pi*t),.8,None,1,m=red)
        for x,y,z,w in((-1.46,-.24,-.98,.135),(-1.30,.30,-.70,.115)):
            L([c,c+V((x*.22,.14+y*.2,z*.35)),c+V((x*.48,.02+y*.5,z*.62)),c+V((x*.75,.10+y*.8,z*.85)),c+V((x,y,z))],w,lambda t:.50+.50*t,.16,None,1,m=red,sm=12)
        s.inked=0
    if k=='barebrush':   # one thick brush stroke swept over the crown and down past his eye
        flatm([S(168,42,1.005),S(172,66,1.005),S(-120,86,1.005),S(-54,66,1.005),S(-47,46,1.005),S(-45,24,1.005),S(-46,2,1.005),S(-48,-14,1.005)],.19,lambda t:min(1,.55+3*t)*(1 if t<.62 else max(.05,1-((t-.62)/.38)**1.3)),M['hair'])
        for a,e,r in((-63,34,.045),(-66,20,.028),(-30,58,.034)):flatm([S(a,e+r*60,1.005),S(a,e,1.005),S(a,e-r*60,1.005)],r,lambda t:math.sqrt(max(0,1-(2*t-1)**2)),M['hair'])
    if k=='barepatch':   # stitched seam across the head, like he was put back together
        P=[S(a,e,1.004) for a,e in((-62,26),(-44,42),(-22,53),(8,59),(38,55),(64,43),(88,28))];flatm(P,.022,lambda t:1,M['hair'],8)
        for i in range(10):
            u=(i+.5)/10*6;j=int(u);f=u-j;p=V(P[j]).lerp(V(P[j+1]),f);d=(V(P[j+1])-V(P[j])).normalized();n=p.normalized();c=d.cross(n).normalized();q=[(p+c*w).normalized()*1.006 for w in(-.085,0,.085)];flatm(q,.020,lambda t:1,M['hair'],4)
    if k=='baretear':    # red war paint: two strokes under one eye and one through the brow
        for a,e,l in((-33,-13,17),(-28,-23,13)):flatm([S(a-l,e+5,1),S(a-l*.3,e+1,1),S(a+l*.8,e-1,1)],.048,lambda t:min(1,.45+4*t)*(1-t**4)**.7+.02,red)
        flatm([S(-34,62,1),S(-29,46,1),S(-25,32,1)],.055,lambda t:min(1,.45+4*t)*(1-t**4)**.7+.02,red)
    # ---- headwear for the bare head
    def solid(v,f,m,line=1.1):
        import bmesh;s.add('head',([tuple(O+R*V(p)) for p in v],f),m,line=LN*line);o=s.parts[-1][0];bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();return o
    def rev(prof,m,n=72,wob=lambda a,i:0,line=1.1,tilt=0,dz=0,a0=None):   # spin a closed outline (radius,height) round the head
        k=len(prof);v=[];f=[]
        for j in range(n):
            a=tau*j/n
            for i,(r,y) in enumerate(prof):
                r2=r*(1+wob(a,i));p=V((r2*sn(a),y,r2*cs(a)));c_,s_=cs(rad(tilt)),sn(rad(tilt));v.append((p.x,p.y*c_-p.z*s_,p.y*s_+p.z*c_+dz))
        for j in range(n):
            for i in range(k):a=j*k+i;b=((j+1)%n)*k+i;f.append((a,b,b-i+(i+1)%k,a-i+(i+1)%k))
        return solid(v,f,m,line)
    def dome(e0,r0,th=.05,top=90,puff=0):   # closed cap outline from elevation e0 to the crown
        E=[e0+(top-e0)*i/14 for i in range(15)];out=[((r0+th+puff*sn(rad(2*(e-e0)*90/(top-e0))))*cs(rad(e)),(r0+th+puff*sn(rad((e-e0)*90/(top-e0))))*sn(rad(e))) for e in E];inn=[(r0*cs(rad(e)),r0*sn(rad(e))) for e in E[::-1]];return [(max(.002,a),b) for a,b in out+inn]
    def tails(c,m,Ts):
        L([c+V((-.13,.05,.02)),c+V((0,0,-.06)),c+V((.13,-.05,.02))],.13,lambda t:.55+.45*sn(math.pi*t),.8,None,1,m=m)
        for x,y,z,w,dip in Ts:L([c,c+V((x*.22,.14+y*.2,z*.35)),c+V((x*.48,.02+y*.5,z*.62)),c+V((x*.75,.10+y*.8,z*.85)),c+V((x,y,z))],w,lambda t:.50+.50*t,.16,dip,1,m=m,sm=12)
    if k[0]=='w' and k in STYLES[STYLES.index('wband'):]:
        s.inked=1;blk=mat(s.name+'w2','322D42','191624',None);straw=mat(s.name+'w3','F0C76A','B07A3C',None);bone=mat(s.name+'w4','F6F2E6','B9AECB',None);dred=mat(s.name+'w5',*(('B02A44','6E1638') if AC[0]=='E23A4C' else (AC[1],AC[1])),None);glass=mat(s.name+'w6','57E0DA','1F8FA8',None)
        slope=lambda a:30+5*cs(rad(a))
        if k=='wband':     # extra wide black band, red stripe, big ragged tails
            for r,m,rr,ln in((.215,blk,1.004,1.1),(.070,red,1.050,.6)):L([S(a,slope(a)+5,rr) for a in range(-180,181,8)],r,lambda t:1,.20 if m is blk else .25,None,1,m=m,sm=4,line=ln)
            tails(V(S(180,28,1.09)),blk,((-1.55,-.34,-1.0,.20,(red,.74)),(-1.35,.36,-.72,.17,(red,.74))))
        if k=='wrope':     # thick twisted red and white rope, tasselled knot over one ear
            for h,m in((0,red),(math.pi,bone)):
                L([tuple(V(S(a,slope(a)+6.0*sn(rad(a*9)+h),1.055+.050*cs(rad(a*9)+h)))) for a in range(-180,181,5)],.092,lambda t:1,.95,None,1,m=m,sm=2,line=.8,U=16)
            c=V(S(-66,32,1.16));L([c+V((-.02,.13,0)),c,c+V((.02,-.13,0))],.15,lambda t:.4+.6*sn(math.pi*t),.9,None,1,m=red)
            for dx,l,m in((-.16,.66,red),(-.02,.84,bone)):L([c,c+V((dx-.06,-.22,.03)),c+V((dx-.08,-l*.7,.02)),c+V((dx-.10,-l,0))],.085,lambda t:.55 if t<.62 else .55+1.1*(t-.62)/.38,.8,None,1,m=m)
        if k=='wdurag':    # red cloth tied over the whole crown, black pattern along the edge
            s.add('head',s.shell(R*1.045,lambda z,x:.42+.10*z if z>-.1 else .41+.45*(z+.1),22,96),red,line=LN*1.1)
            for i in range(14):
                a=-180+i*360/14;e=math.degrees(math.asin(min(.9,.42+.10*max(-.1,cs(rad(a))))))+8;flat_=[S(a-5,e-2.5,1.052),S(a,e+6,1.052),S(a+5,e-2.5,1.052)];L(flat_,.026,lambda t:1,.2,None,1,line=0,m=bone,sm=6)
            for a in(-150,-110,150,110):L([S(a,30,1.05),S(a*1.05,48,1.055),S(a*1.1,64,1.05)],.03,full,.3,None,1,line=0,m=dred)
            tails(V(S(180,18,1.10)),red,((-1.35,-.42,-.92,.17,None),(-1.10,.16,-.80,.14,None)))
        if k=='wwrap':     # fighter's bandages wound round and round, one loose end, a red mark
            for i,(e,tl) in enumerate(((22,7),(33,-6),(45,8),(57,-7))):L([S(a,e+tl*cs(rad(a+i*50)),1.012+.012*(i%2)) for a in range(-180,181,8)],.125*(1-.05*i),lambda t:1,.20,None,1,m=bone,sm=4,line=.8)
            c=V(S(-128,30,1.06));L([c,c+V((-.30,.14,-.10)),c+V((-.62,-.04,-.16)),c+V((-.96,.12,-.24)),c+V((-1.22,-.06,-.30))],.10,lambda t:.9,.18,None,1,m=bone)
            for q in((S(-46,46,1.075),S(-34,37,1.075),S(-22,28,1.075)),(S(-22,47,1.075),S(-34,37,1.075),S(-46,27,1.075))):L(q,.038,lambda t:.5+.5*sn(math.pi*t),.25,None,1,line=0,m=red)
        if k=='wkasa':     # wide woven straw hat, pushed back, red cord and torn brim
            wb=lambda a,i:(.020*sn(3*a+1)+.03*(sn(11*a)>.86)*-1.6) if i in(0,1) else 0
            rev([(1.72,.36),(1.72,.41),(1.25,.80),(.80,1.14),(.36,1.42),(.002,1.52),(.002,1.40),(.80,1.02),(1.20,.70)],straw,96,wb,1.2,tilt=-7,dz=-.05)
            for rr,yy in((1.50,.595),(1.02,.985),(.58,1.29)):rev([(rr-.012,yy+.010),(rr+.012,yy-.010),(rr+.018,yy+.012),(rr-.006,yy+.030)],mat(s.name+'w7','B07A3C','7A4A2C',None),96,line=0,tilt=-7,dz=-.05)
            rev([(.88,1.04),(1.00,.965),(1.025,1.01),(.90,1.095)],blk,96,line=.8,tilt=-7,dz=-.05)
        if k=='wbeanie':   # chunky slouched beanie, ribbed cuff, big bobble
            rev(dome(24,1.02,.07,puff=.10),red,96,lambda a,i:.010*sn(20*a) if i<12 else 0)
            rev([(1.01,.22),(1.075,.20),(1.115,.32),(1.10,.50),(1.03,.55)],blk,192,lambda a,i:.013*(1 if sn(32*a)>0 else -1) if i in(1,2,3) else 0,line=1)
            c=V((0,1.30,-.02));import random as rn;q=rn.Random(5);nb=22
            for i in range(nb):
                y_=1-2*(i+.5)/nb;a=i*2.39996;d=V((math.sqrt(1-y_*y_)*cs(a),y_,math.sqrt(1-y_*y_)*sn(a)))
                L([c+d*.04,c+d*.17,c+d*(.25+q.random()*.03)],.105,lambda t:.9-.75*t*t,1,None,1,m=bone,line=.45,U=14)
        if k=='wcap':      # cap on backwards: brim behind, strap gap in front, red button and brim
            s.add('head',s.shell(R*1.06,lambda z,x:.42 if z>-.2 else .42-.12*(-z-.2),24,96),blk,line=LN*1.1)
            n=24;v=[];f=[]
            for i in range(n+1):
                a=rad(180-62+124*i/n);w=(1-(abs(i/n-.5)*2)**2.6)
                for rr,yy in((1.02,.40),(1.06+.72*w,.40-.20*w),(1.06+.72*w,.45-.20*w),(1.02,.47)):v.append((rr*sn(a),yy,rr*cs(a)))
            for i in range(n):
                for j in range(4):a=i*4+j;b=i*4+(j+1)%4;f.append((a,b,b+4,a+4))
            f+=[(3,2,1,0),tuple(n*4+j for j in range(4))];solid(v,f,red)
            for az in(0,60,120,180,240,300):L([S(az+30,26,1.064),S(az+30,55,1.066),S(az+30,86,1.066)],.012,lambda t:1,.4,None,1,line=0,m=mat(s.name+'w8','5A5470','3A3550',None))
            sk=s.M['skin'];L([S(-24,25,1.07),S(-19,38,1.07),S(0,45,1.07),S(19,38,1.07),S(24,25,1.07)],.018,lambda t:1,.4,None,1,line=0,m=bone);L([S(a,30,1.075) for a in range(-22,23,4)],.060,lambda t:1,.25,None,1,m=red,sm=4,line=.7)
            L([(0,1.03,0),(0,1.13,0)],.085,lambda t:1-.5*t,1,None,1,m=red)
        if k=='wgoggles':  # goggles pushed up on the forehead, wide strap
            L([S(a,slope(a)+6,1.004) for a in range(-180,181,8)],.115,lambda t:1,.22,None,1,m=blk,sm=4)
            for sg in(-1,1):
                c=V(S(sg*23,40,1.06));n_=c.normalized();ux=V((0,1,0)).cross(n_).normalized();uy=n_.cross(ux)
                for r0,h0,h1,m,ln in((.330,-.04,.13,red,1.1),(.250,.0,.150,glass,.8)):
                    N=40;v=[];f=[]
                    for h in(h0,h1):v+=[tuple(c+n_*h+(ux*cs(tau*i/N)+uy*sn(tau*i/N)*.86)*r0*(1 if h==h0 else .94)) for i in range(N)]
                    f=[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)]+[tuple(range(N)),tuple(range(N,2*N))];o=solid(v,f,m,ln);o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
                for d,w,l in((-.07,.034,.15),(.03,.016,.11)):q=c+n_*.158+ux*d;L([q-(ux*.5+uy)*l*.8,q,q+(ux*.5+uy)*l*.8],w,lambda t:.4+.6*sn(math.pi*t),.2,None,1,line=0,m=bone,face=tuple(n_))
            p,q=V(S(-7,41,1.13)),V(S(7,41,1.13));L([p,(p+q)*.5+V((0,.02,.03)),q],.055,lambda t:1,.8,None,1,m=blk)
        s.inked=0
    # ---- eye patches (over his right eye) and blindfolds (both eyes) for the bare head
    if k in('epatch','estitch','emetal','eslant','bred','bwrap','beye','bglow'):
        s.inked=1;blk=mat(s.name+'e2','322D42','191624',None);bone=mat(s.name+'e4','F6F2E6','B9AECB',None);gold=mat(s.name+'e5','FFC84A','B8692C',None);dred=mat(s.name+'e6','A3243F','64153A',None);lite=mat(s.name+'e7','4A445E','2A2538',None);hot=mat(s.name+'e8','FFE27A','FFE27A',None)
        EX_,EY_=-20.5,-1.
        def at(u,v,r=1.0):return V(S(EX_+u,EY_+v,r))
        def pad(pts,m,r0=1.0,h=.05,line=1.1):   # domed pad following the ball; outline in degrees round the eye
            N=len(pts);v=[];f=[];RG=((1,r0-.02),(1,r0+h*.55),(.93,r0+h*.85),(.6,r0+h*1.15),(.25,r0+h*1.3))
            for q,r in RG:v+=[tuple(at(a*q,b*q,r)) for a,b in pts]
            for j in range(len(RG)-1):f+=[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for i in range(N)]
            f+=[tuple(range(N)),tuple(range((len(RG)-1)*N,len(RG)*N))];return solid(v,f,m,line)
        def egg(w,top,bot,n=48):return [(w*cs(tau*i/n)*(1-.16*max(0,-sn(tau*i/n))),(top if sn(tau*i/n)>0 else bot)*sn(tau*i/n)) for i in range(n)]
        sl=lambda a:(lambda q:EY_+(47 if 0<q<180 else 20)*sn(rad(q)))((a-EX_)%360)
        def strap(m,w=.052):L([S(a,sl(a),1.004) for a in range(-180,181,6)],w,lambda t:1,.22,None,1,m=m,sm=4)
        def mark(P,w,m,prof=lambda t:.45+.55*sn(math.pi*t)):L(P,w,prof,.22,None,1,line=0,m=m,sm=6)
        lev=lambda a:3*cs(rad(a))-1
        def fold(m,w=.232,e=0,line=1.1,tl=0):L([S(a,lev(a)+e+tl*sn(rad(a)),1.004) for a in range(-180,181,6)],w,lambda t:1,.17,None,1,m=m,sm=4,line=line)
        def crease(m,w=.017):
            for a0,a1,d0,d1 in((-58,-26,8,5),(-50,-12,-8,-5),(16,56,7,9),(26,60,-9,-6),(-8,12,2,0)):mark([S(a0+(a1-a0)*i/5,lev(a0)+d0+(d1-d0)*i/5,1.047) for i in range(6)],w,m)
        if k=='epatch':     # classic black patch
            strap(blk);pad(egg(14.5,12.5,16.5),blk);mark([at(-8.5,4,1.062),at(-5,8,1.062),at(1,9.6,1.062)],.020,lite)
        if k=='estitch':    # hand-sewn red cloth patch, thick pale stitches and a cross
            strap(blk,.045);q=[(-13.5,12.5),(-4,13.5),(5,12.3),(13.6,13),(14.6,3),(13.4,-6),(14.2,-14.5),(4,-14.2),(-5,-15.4),(-13.6,-14),(-14.3,-4),(-13.3,4)];pad(q,red)
            for i in range(len(q)):
                a,b=q[i],q[(i+1)%len(q)]
                for f_ in(.25,.75):x,y=a[0]+(b[0]-a[0])*f_,a[1]+(b[1]-a[1])*f_;mark([at(x*1.10,y*1.10,1.034),at(x*.94,y*.94,1.062),at(x*.76,y*.76,1.066)],.016,bone,lambda t:1)
            for g_ in(-1,1):mark([at(-5*g_,5,1.078),at(0,-.5,1.084),at(5*g_,-6,1.078)],.030,bone)
        if k=='emetal':     # dark steel plate, gold rim, rivets and one gold slit
            strap(blk,.045);pad(egg(16.5,14.5,17.5),gold,h=.035);pad(egg(12.8,11,13.8),blk,h=.075,line=.7)
            for i in range(8):
                a=tau*(i+.5)/8;x,y=14.6*cs(a),(12.8 if sn(a)>0 else 15.6)*sn(a);c=at(x,y,1.040);v,f=[],[];n_=c.normalized();ux=V((0,1,0)).cross(n_).normalized();uy=n_.cross(ux);v=[tuple(c+(ux*cs(tau*j/12)+uy*sn(tau*j/12))*.021+n_*h_) for h_ in(-.01,.014) for j in range(12)];solid(v,[(j,(j+1)%12,12+(j+1)%12,12+j) for j in range(12)]+[tuple(range(12)),tuple(range(12,24))],blk,.4)
            mark([at(-8,-.5,1.092),at(0,.6,1.100),at(8,-.5,1.092)],.032,gold)
        if k=='eslant':     # black cloth tied on a slant, hiding one eye, red edge and tails
            z=lambda a,d=0:-3+d+(44 if 0<(a+27)%360<180 else 15)*sn(rad(a+27))
            L([S(a,z(a),1.004) for a in range(-180,181,6)],.235,lambda t:1-.52*max(0,min(1,(abs(t-.46)-.03)/.10)) if t<.46 else 1-.50*max(0,min(1,(t-.44)/.09)),.17,None,1,m=blk,sm=4)
            L([S(a,z(a),1.036+.020*max(0,1-(a/50)**2)) for a in range(-180,181,6)],.026,lambda t:1,.30,None,1,m=red,sm=4,line=0)
            tails(V(S(162,2,1.09)),blk,((-1.45,-.10,-.9,.13,(red,.74)),(-1.25,.42,-.66,.11,(red,.74))))
        if k=='bred':       # red blindfold, long tails
            fold(red);crease(dred);tails(V(S(180,-2,1.09)),red,((-1.55,-.10,-1.0,.17,None),(-1.35,.46,-.72,.14,None)))
        if k=='bwrap':      # bandages wound over both eyes, crossing, one loose end and a red smear
            for i,(e,tl) in enumerate(((-5.5,4),(6,-4),(0,7))):L([S(a,lev(a)+e+tl*sn(rad(a+20)),1.008+.014*i) for a in range(-180,181,6)],.125,lambda t:1,.20,None,1,m=bone,sm=4,line=.8)
            c=V(S(-128,0,1.07));L([c,c+V((-.30,.14,-.10)),c+V((-.62,-.04,-.16)),c+V((-.96,.12,-.24)),c+V((-1.22,-.06,-.30))],.10,lambda t:.9,.18,None,1,m=bone)
            for a,d,l in((-24,3,9),(-19,-2,7)):mark([S(a-l,d-2,1.072),S(a,d,1.072),S(a+l,d+3,1.072)],.030,red)
        if k=='beye':       # black blindfold with one big painted eye in the middle
            fold(blk);crease(lite,.013)
            for g_ in(-1,1):mark([S(-15,2,1.066),S(-7.5,2+g_*7.2,1.066),S(0,2+g_*9,1.066),S(7.5,2+g_*7.2,1.066),S(15,2,1.066)],.030,bone,lambda t:.55+.45*sn(math.pi*t))
            N=28;solid([tuple(V(S(4.6*cs(tau*i/N),2+4.6*sn(tau*i/N),r))) for r in(1.03,1.068) for i in range(N)],[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)]+[tuple(range(N)),tuple(range(N,2*N))],red,0)
            for x in(-9,0,9):mark([S(x,-7.3+abs(x)*.12,1.062),S(x*1.12,-9.6+abs(x)*.12,1.062),S(x*1.2,-11.4+abs(x)*.12,1.058)],.026,bone)
            tails(V(S(180,-2,1.09)),blk,((-1.45,-.10,-.95,.16,None),(-1.25,.42,-.70,.13,None)))
        if k=='bglow':      # torn black blindfold, his eyes burning gold through two slits
            fold(blk);crease(lite,.013)
            for g_ in(-1,1):
                P=[S(g_*(20.5+x),y,1.060) for x,y in((-9.5,-2.6),(-3,-.2),(4,2.4),(10.5,6.4))];mark(P,.080,hot);mark([tuple(V(p)*1.02) for p in P],.034,mat(s.name+'e9','FFFFF0','FFFFF0',None))
            tails(V(S(180,-2,1.09)),blk,((-1.50,-.16,-1.0,.17,(gold,.80)),(-1.30,.44,-.72,.14,(gold,.80))))
        s.inked=0
