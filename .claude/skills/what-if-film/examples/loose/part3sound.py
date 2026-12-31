"""Sound for part three: the flats, under the road, the building site and the last train.  Writes part3.wav"""
import re,ast
cs=open('chasesound.py').read();f2=open('part3.py').read()
DU_=eval('dict('+re.search(r'DU\.update\((.*?)\)\nSETS',f2,re.S).group(1).replace('\n','')+')');O_=re.search(r"^ORDER='(.*?)'",f2,re.M).group(1).split()
i=cs.index("DU=eval(");j=cs.index("\nh=h.replace");k=cs.index("# --- nobody")
exec(compile(cs[:i]+"DU=DU_;O=O_;T0={};c=0\nfor k in O:T0[k]=c;c+=round(DU[k]*30)/30"+cs[j:k],'head','exec'))
def siren(a,b,g):s_=b-a;u=B(s_);add(np.sin(2*np.pi*np.cumsum(620+190*np.sin(2*np.pi*.42*u))/sr)*np.minimum(1,np.minimum(u*2,(s_-u)*2)),a,g)
def snip(t,g):[(bell(t+d,q,g*.5,16),tick(t+d,g*1.6)) for d,q in((0,3100),(.012,4300))];b=B(.16);add(nm(flt(nz(.16)[:len(b)],2600,9000))*np.exp(-((b-.06)/.03)**2),t-.06,g*1.5)
def zipr(t,d,g,up=1):
    b=B(d);f=(300+900*b/d) if up else (1200-900*b/d);add(nm(flt(nz(d)[:len(b)],1800,8500)*(.35+.65*(np.sin(2*np.pi*np.cumsum(f*.12)/sr)>0)))*np.minimum(1,b*60)*np.minimum(1,(d-b)*60),t,g)
def quack(t,g,f0=520,d=.16):b=B(d);p=2*np.pi*np.cumsum(f0*(1.15-.35*b/d))/sr;add(sum(np.sin(p*q)*(1.2 if q in(3,4,5) else .5)/q**.5 for q in range(1,9))*np.sin(np.pi*b/d)**.6,t,g*.16)
def honk(t,g,f0=330):quack(t,g,f0,.22);quack(t+.26,g*.7,f0*.92,.16)
def knock(t,g):boom(t,g,170,28);tick(t,g*.7)
def water(a,b,g):bed(a,b,300,3000,g,.3,.7,.4);bed(a,b,90,300,g*.6,.3,.3,.4)
def mbox(at,m,g):b=B(1.3);add(sum(np.sin(2*np.pi*n(m)*q*b)*np.exp(-b*(3.2+q*2))*w for q,w in((1,1),(3.01,.35),(5.4,.15))),at,g,mu)

IN_=[[57,58,64,69],[53,57,58,65],[50,57,58,62],[52,56,59,64]];FL=[[57,60,64,69],[53,57,60,65],[60,64,67,72],[55,59,62,67]]
def rail(a,b,g,p=.62):
    bed(a,b,45,260,g,.25,2.2,.10);x=a+.1
    while x<b-.1:
        for o in(0,.11):boom(x+o,g*1.1,92,16);tick(x+o,g*.5)
        x+=p
def drive(a,b,CH,bpm,g):
    song(a,b,CH,bpm,(0,2,3,2,1,2,3,(1,3)),g,koto,.24,.22);e=30/bpm;x=a;i=0
    while x<b-.05:
        if i%8 in(0,3,6):taiko(x,.30,58)
        x+=e;i+=1
def rotor(a,b,g):
    x=a
    while x<b:boom(x,g*min(1,(x-a)*3+.2,(b-x)*3+.1),74,30);x+=.085
def wind_(a,b,g):bed(a,b,240,1500,g,.35,1.3,.25);bed(a,b,1800,6000,g*.35,.4,2.1,.25)
def tink(t,g):bell(t,2640,g,7);bell(t,3985,g*.6,9);bell(t,5230,g*.3,12);tick(t,g*2)
def tear(t,g,d=.55):b=B(d);add(nm(flt(nz(d)[:len(b)],150,3800)*(.4+.6*(np.sin(2*np.pi*31*b)>0)))*np.exp(-b*3.2)*np.minimum(1,b*200),t,g);boom(t,g,52,4)
# ================= the flats
drive(A('c1',.05),A('c4',.35),IN_,186,.055);run_(A('c1'),E_('c1'),.035,.20);mob(A('c1',.1),E_('c1'),.022,.15);crowd(A('c1'),A('c4'),.03);siren(A('c1'),E_('c2'),.010)
whoosh(A('c2',.5),.3,.35,400,3600);taiko(A('c2',.62),.55,50);beat(A('c2',1.5),.3)
run_(A('c3'),A('c3',.9),.13,.26);whoosh(A('c3',.86),.40,.55,300,4600);knock(A('c3',1.42),.6);crack(A('c3',1.42),.18,22,.2);stretch(A('c3',1.5),.06,.5,150,100)
u=B(.32);add(nm(flt(nz(.32)[:len(u)],500,3600))*np.minimum(1,u*40)*np.minimum(1,(.32-u)*30),A('c4',.36),.45);knock(A('c4',.68),.5);pad(A('c4',.5),A('c7'),[n(x) for x in(45,51,56)],.05,.4)
[stretch(A('c5',x),.10,d,f,g_) for x,d,f,g_ in((.10,.45,150,300),(1.25,.4,280,360))];[stretch(A('c6',x),.11,d,f,g_) for x,d,f,g_ in((.05,1.3,110,220),(1.35,2.1,120,430))];[tick(A('c6',2.0+.075*q),.09) for q in range(15)];boing(A('c6',3.15),.09,200)
[koto(A('c5',.2+.31*q),n(m),.05) for q,m in enumerate((69,70,64,_,62,64,57,_,58,57,64,_,69,70,76,75,69,64,62)) if m]
drive(A('c7'),A('cb',.60),IN_,196,.042);[step(A('c7',.085*q),.09) for q in range(20)];mob(A('c7'),E_('c8'),.018,.14)
[(boom(A('c8',.12+.09*i),.3,80,9),step(A('c8',.12+.09*i),.22)) for i in range(4)];stretch(A('c9',.2),.07,.4,240,330);boing(A('c9',2.6),.08,300)
knock(A('ca',.30),.35);beat(A('ca',.5),.35);stretch(A('ca',.74),.05,.2,300,200);u=B(.30);add(nm(flt(nz(.3)[:len(u)],900,6500)*(.4+.6*(np.sin(2*np.pi*58*u)>0)))*np.minimum(1,u*40),A('ca',1.12),.4);tick(A('ca',1.42),.4)
fallw(A('cb'),A('cb',.60),.06);hit(A('cb',.60),1.0,42);tear(A('cb',.92),.62);[yell(A('cb',.95),.20,240,.5,-.4)]
fallw(A('cc'),A('cd',.54),.075);wind_(A('cc'),A('cd',.54),.09);whoosh(A('cd',.05),.35,.35,120,900);u=B(.5);add(nm(flt(nz(.5)[:len(u)],180,1500))*np.minimum(1,u*30)*np.minimum(1,(.5-u)*20),A('cd',.02),.42)
hit(A('cd',.56),.75,62);boing(A('cd',.62),.13,150);stretch(A('cd',.60),.06,.4,120,70);splash(A('cd',1.58),.35);boom(A('cd',1.74),.75,96,7);bell(A('cd',1.74),190,.13,5);screech(A('ce',.18),.42,.10);boom(A('ce',.62),.35,70,8);fallw(A('ce',.8),A('ce',1.40),.05);hit(A('ce',1.42),1.25,38);[crack(A('ce',1.43+.05*q),.22,24,.15) for q in range(3)];siren(A('ce',1.5),E_('ce'),.022);boing(A('ce',1.72),.06,130)
# ================= under the road
water(A('cf'),E_('cg'),.045);[drip(A('cf',.2+.41*q+R.uniform(-.1,.1)),R.uniform(.05,.10)) for q in range(14)];[slosh(A('cf',.1+.44*q),.13) for q in range(7)];pad(A('cf'),A('ch',.2),[n(x) for x in(45,52,57,64)],.075,.5)
[mbox(A('cf',.1+.36*q),m,.05) for q,m in enumerate((69,72,76,_,74,72,69,_,67,69,72,_,74,76,79,_)) if m]
[tick(A('cg',.55+.05*q),.05) for q in range(14)];bell(A('cg',1.35),1760,.04,6);tick(A('cg',1.65),.2);[(crack(A('cg',x),.22,60,.07,(900,7000)),tick(A('cg',x),.25)) for x in(2.42,2.62,2.82)];boing(A('cg',2.95),.05,340)
boom(A('ch',.12),.5,95,8);bell(A('ch',.12),205,.10,5);whoosh(A('ch',.28),.3,.35,300,3000);step(A('ch',1.36),.35);[tick(A('ch',1.6+.09*q),.04) for q in range(5)]
# ================= the building site
wind_(A('ch'),E_('co'),.040);pad(A('ch'),A('ci',.6),[n(x) for x in(33,40,45,52)],.085,.3);[mbox(A('ch',.45+.36*q),m,.05) for q,m in enumerate((69,68,64,57))];[(taiko(A('ci',.5+.45*j),.40,52),step(A('ci',.52+.45*j),.25)) for j in range(4)];pad(A('ci'),E_('cj'),[n(x) for x in(33,39,45)],.085,.2);crowd(A('ci'),E_('ci'),.03);stretch(A('ci',.8),.07,.7,90,140)
NT_=[float((lambda i:.16+.20*i-.012*i*i)(q)) for q in range(8)]
[(boom(A('cj',x),.75,60+4*q,8),bell(A('cj',x),1150+130*q,.10,5),crack(A('cj',x),.16,30,.12)) for q,x in enumerate(NT_)];rise(A('cj',1.7),E_('cj'),.06,60,140)
[mbox(A('ck',.05+.34*q),m,.05) for q,m in enumerate((64,_,69,68,_,64,_,72,71,_,68,_,69,_)) if m];pad(A('ck'),E_('cl'),[n(x) for x in(33,40,45,48)],.07,.4);stretch(A('ck',.3),.05,.9,90,60);beat(A('cl',.05),.35);beat(A('cl',1.9),.45);bell(A('cl',1.9),233,.07,2)
[(tick(A('cm',.10+.035*q),.24),bell(A('cm',.10+.035*q),2200+R.uniform(-300,300),.018,20)) for q in range(int(1.4/.035))];[tick(A('cn',.05*q),.13*(1-q/30)) for q in range(26)];[whoosh(A('cm',.2+.22*q),.2,.25,500,5200) for q in range(6)];[yell(A('cm',.5+R.uniform(0,.3)),.16*R.uniform(.5,1),R.uniform(200,700),.5,.2) for _ in range(9)];drive(A('cm'),A('cn',.1),IN_,210,.06)
boing(A('cn',.04),.16,120);[(hit(A('cn',x+.45),.35,56),stretch(A('cn',x),.05,.45,150,90),run_(A('cn',x),A('cn',x+.5),.05,.14)) for x in(.30,1.05,1.85,2.65,3.45)];bell(A('cn',1.95),n(81),.07,3);bell(A('cn',1.95),n(88),.05,3);[mbox(A('cn',.3+.33*q),m,.055) for q,m in enumerate((69,73,76,81,_,78,76,73,_,74,73,69)) if m];pad(A('cn'),E_('cn'),[n(x) for x in(45,52,57,61)],.06,.4)
snip(A('co',.12),.30);snip(A('co',.46),.32);snip(A('co',.80),.34);tear(A('co',1.12),.24,.35);[step(A('co',1.36+.15*q),.16) for q in range(4)];taiko(A('co',1.66),.6,46);pad(A('co',.3),E_('co'),[n(x) for x in(33,36,42)],.08,.3)
# ================= the last station
bed(A('d1'),E_('d7'),160,700,.055,.3,.22);bed(A('d1'),E_('d7'),700,2600,.016,.3,.3);[step(A('d1',.15+.48*q),.13) for q in range(6)];[step(A('d2',.05+.48*q),.12) for q in range(4)]
[tick(A('d1',.2+1.0*q),.10) for q in range(3)];pad(A('d1'),A('d3',.3),[n(x) for x in(45,52,59,64)],.075,.8);[mbox(A('d1',.3+.62*q),m,.05) for q,m in enumerate((76,_,71,72,69,_,64,_,71)) if m];bell(A('d1',.05),n(57),.10,1.0)
beat(A('d2',1.95),.55);bell(A('d2',1.95),n(58),.10,1.5);[drip(A('d2',.2+.27*q),.06) for q in range(11)];pad(A('d2',1.9),E_('d3'),[n(x) for x in(33,40,46)],.09,.3)
[(tear(A('d3',.02+.74*q),.16,.5),boom(A('d3',.3+.74*q),.45,58,6),bell(A('d3',.3+.74*q),410,.03,8)) for q in range(3)];hit(A('d3',1.42),.8,50);bell(A('d3',1.42),n(76),.10,1.4);[tick(A('d3',1.42+.045*q),.12) for q in range(5)];horn(A('d3',1.62),.55,.035)
stretch(A('d4',.05),.08,.4,70,110);pad(A('d4'),A('d7',1.5),[n(x) for x in(38,45,50,53)],.07,.5);[tick(A('d5',x),.10) for x in(.3,.55,.85,1.15)];boing(A('d5',1.7),.05,190);[mbox(A('d5',.2+.52*q),m,.04) for q,m in enumerate((69,_,65,64,_,62,_)) if m]
siren(A('d6'),E_('d7')-.4,.020);rotor(A('d6'),E_('d7')-.3,.17);crowd(A('d6'),E_('d7'),.022);bed(A('d6'),E_('d6'),70,260,.07);horn(A('d6',.4),.8,.018);taiko(A('d6',.03),.55,48)
[step(A('d7',x),.14) for x in(.46,.76)];knock(A('d7',1.10),.35);stretch(A('d7',1.12),.08,.35,90,60);whoosh(A('d7',1.30),.8,.42,160,2400);rise(A('d7',1.30),A('d7',2.1),.07,110,420);knock(A('d8',.36),.45);whoosh(A('d8',.40),.32,.45,200,2600)
# ---- the ride
def whis(t,d,g):b=B(d);add(sum(np.sin(2*np.pi*f*b*(1+.01*np.sin(b*34)))*w for f,w in((622,1),(740,.8),(932,.6)))*np.minimum(1,np.minimum(b*14,(d-b)*8)).clip(0)+.5*nm(flt(nz(d)[:len(b)],2500,7000))*np.minimum(1,np.minimum(b*14,(d-b)*8)).clip(0),t,g)
whis(A('d8',.06),.75,.050);[(hit(A('d8',x+.2),.75,58+4*q),bell(A('d8',x+.2),300+40*q,.07,7)) for q,x in enumerate((.50,.82,1.10,1.34,1.54))];rail(A('d8',.3),E_('d8'),.10,.34);whis(A('d9',.10),.9,.040)
drive(A('d8',.30),A('dc',.15),FL,184,.090);drive(A('dc',.15),A('de',.90),FL,184,.058);rail(A('d9'),A('dc',-1.1),.085,.24);rail(A('dc',-1.1),A('de'),.040,.24);wind_(A('d9'),A('de'),.075);[splash(A('d9',.1+.21*q),.42) for q in range(8)];tear(A('d9',.05),.45,.9);[crack(A('d9',.1+.16*q),.20,30,.12) for q in range(14)];rise(A('d9',1.2),E_('d9'),.07,120,520)
rotor(A('db'),A('db',1.7),.20);whoosh(A('db',.7),1.0,.5,200,3800);hit(A('db',1.72),1.35,40);crack(A('db',1.74),.5,8,.7);[bell(A('db',1.8+.1*q),R.uniform(300,900),.05,6) for q in range(6)];fallw(A('db',1.95),E_('db'),.05);pad(A('da'),A('de',.8),[n(x) for x in(45,52,57,60,64)],.06,.5)
[bell(A('dd',.1+.22*q),n(m),.05,2.4) for q,m in enumerate((81,84,88,93,88,84,81,79,81))];whis(A('dd',.35),1.1,.022)
# ---- somebody steps aboard
hit(A('de',.95),.45,44);rail(A('de'),E_('di'),.060,.36);wind_(A('de'),E_('dp'),.040);pad(A('de',.8),A('dj',.8),[n(x) for x in(33,39,40)],.105,.6);bed(A('de',.2),A('df',1.2),45,170,.11,.3,3.);[splash(A('de',.9+.3*q),.18) for q in range(4)];beat(A('de',1.5),.4)
whoosh(A('df',.60),.4,.30,250,2200);[step(A('df',x),.42) for x in(1.14,1.86,2.14)];boom(A('df',1.14),.55,58,6);step(A('df',.56),.25);tick(A('df',1.55),.12);[beat(A('df',.3+.9*q),.32) for q in range(3)]
hit(A('dg',.30),.75,56);u=B(1.6);add((np.sin(2*np.pi*100*u)+.5*np.sin(2*np.pi*300*u))*np.exp(-u*1.5),A('dg',.3),.05);[step(A('dg',.45+.45*q),.30) for q in range(4)]
rise(A('dh',.05),A('dh',.52),.12,80,300);u=B(.9);add(nm(flt(nz(.9)[:len(u)],90,900)*(.5+.5*np.sin(2*np.pi*38*u)))*np.exp(-u*2.6)*np.minimum(1,u*30),A('dh',.42),.75);[bell(A('dh',.56+.03*q),500+90*q,.07,9) for q in range(5)];boom(A('dh',.56),.8,46,4)
[beat(A('di',.2+1.1*q),.26) for q in range(5)];bell(A('di',3.4),n(46),.10,1.2);pad(A('di'),A('dj',.8),[n(x) for x in(28,34,40)],.075,.6)
stretch(A('dj',.45),.10,.42,140,300);tink(A('dj',.92),.17)
# ---- it comes apart
[(hit(A('dk',.20+.30*q),1.0,48+4*q),crack(A('dk',.22+.30*q),.40,12,.5),splash(A('dk',.82+.30*q),.60),boom(A('dk',.82+.30*q),.4,50,4)) for q in range(5)];tear(A('dk',.1),.55,1.6);bed(A('dk'),A('dl',.3),50,420,.13,.1,3.,.5);whis(A('dk',.5),1.4,.028)
[tick(A('dl',x),.14) for x in(.30,.44,1.62,1.90,2.26)];SAD=((69,.15),(72,.75),(76,1.35),(74,2.05));[mbox(A('dl',t),m,.07) for m,t in SAD];pad(A('dl'),A('dm',.35),[n(x) for x in(45,52,57,60)],.075,.7)
whoosh(A('dm',.52),.55,.60,250,5000);hit(A('dm',.56),.4,62);wind_(A('dm',.4),E_('dn'),.10);pad(A('dn'),E_('dp'),[n(x) for x in(41,48,53,57)],.080,.8)
[mbox(A('dn',1.45)+t,m,.075) for m,t in((72,0),(71,.55),(69,1.10),(64,1.70),(65,2.40),(64,3.05),(60,3.9),(57,4.8))]
splash(A('do'),.30);[drip(A('do',.4+.35*q),.09) for q in range(5)];[tick(A('do',x),.12) for x in(1.02,1.18,1.30)];u=B(1.0);add(np.sin(2*np.pi*np.cumsum(420*np.exp(-u*1.6))/sr)*np.exp(-u*2.2),A('do',1.30),.05);boom(A('do',1.32),.5,40,2.2)
water(A('do'),END,.028);[slosh(A('dp',.15+.62*q),.06) for q in range(5)];beat(A('dp',2.45),.35)
# never a hole: one low bed runs from the first frame to the last
bed(0,END,70,320,.034,.3,.4);bed(A('cf'),A('d1',.5),110,520,.030,.25,.3);bed(A('dg'),END,90,420,.022,.25,.3)
N7=lambda s,o,a,b:(A(s,o),'nar7',a,b);N8=lambda s,o,a,b:(A(s,o),'nar8',a,b)
VO=[N7('c1',.30,0,1.55),N7('c2',.35,2.72,4.16),N7('c4',.32,5.76,6.88),N7('c5',.30,7.84,9.23),N7('c6',.25,10.08,10.83),N7('c6',2.0,11.8,13.2),(A('c7',.05),'nosy',.08,1.60),(A('c8',.18),'nosy',1.76,2.76),(A('c9',.37),'nosy',3.43,6.40),(A('cc',.02),'inky4',.08,1.22),(A('cd',.18),'man',.42,1.44),N7('cf',.08,14.88,17.87),N7('cg',.22,18.8,20.56),N7('ci',.80,22.0,22.83),(A('ck',.22),'knit',.24,2.04),(A('cl',.18),'knit',3.12,4.6),N7('cn',.55,24.16,25.31),N7('cn',2.25,26.24,28.0),N7('co',1.02,29.52,31.3),
N8('d1',.75,0,1.52),N8('d2',.25,2.56,3.6),N8('d2',1.80,4.32,5.55),(A('d4',.18),'train',.16,.88),N8('d5',.28,7.24,8.27),N8('d5',1.95,9.04,10.67),(A('d7',.10),'train',2.5,4.40),N8('dc',-1.0,11.92,14.56),(A('dc',1.88),'inky4',3.42,7.8),N8('dg',.42,16.08,17.47),N8('dh',.50,18.24,19.63),(A('di',.26),'mayor3',.24,3.08),(A('di',3.51),'mayor3',3.49,4.56),(A('dl',.63),'train',6.0,7.16),(A('dm',.36),'train',8.26,8.56),(A('dn',.45),'inky4',8.72,9.68),N8('dp',1.15,21.12,22.3)]
_C={}
def snug(t,f_,a,b):   # widen each cut until it really starts and ends in silence
    if f_ not in _C:_C[f_]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo7/{f_}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    x=_C[f_];q=lambda s:float(np.sqrt((x[max(0,int(s*16000)):int(s*16000)+240]**2).mean()+1e-12));a0,b0=a,b
    while a>.01 and a0-a<.34 and (q(a)>.004 or q(a-.03)>.004):a-=.01
    while b-b0<.34 and b<len(x)/16000-.02 and (q(b)>.006 or q(b+.03)>.006):b+=.01
    a=max(0,a-.015);return (max(0.,t-(a0-a)),f_,a,b+.01)
VO=[snug(*q) for q in VO];_e=-9
for t,f_,a_,b_ in sorted(VO):
    if t<_e-.02:print('OVERLAP',f_,a_,round(_e-t,2))
    _e=t+b_-a_
def level(a):   # ride the fader: the end of the line is as loud as the start
    w=int(.11*sr);e=np.sqrt(np.convolve(a*a,np.ones(w)/w,'same'))+1e-6;pk=np.percentile(e,92);g=np.clip(pk/e,1,7.5)**.88;g=np.where(e<pk*.035,np.minimum(g,1.5),g);k=int(.05*sr);g=np.convolve(g,np.ones(k)/k,'same');return a*g
vo=np.zeros(N);W={};LV=[]
for t,f_,s_,e_ in VO:
    if f_ not in W:W[f_]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo7/{f_}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    a=W[f_][int(s_*sr):int(e_*sr)].astype(float).copy();k=int(.012*sr);a[:k]*=np.linspace(0,1,k);a[-k*3:]*=np.linspace(1,0,k*3);a=level(a);a*=.135/np.sqrt((a[np.abs(a)>.02]**2).mean());p=int(t*sr);a=a[:N-p];vo[p:p+len(a)]+=a
    q=len(a)//4;LV.append((f_,round(s_,1),round(20*np.log10(np.sqrt((a[:q]**2).mean())/np.sqrt((a[-q:]**2).mean()+1e-9)),1)))
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');duck=np.convolve(np.pad(1/(1+e*13),(2205,2205),'edge'),np.ones(4410)/4410,'same')[2205:-2205][:N]
m=vo*1.8+fx[:N]*.46*(.50+.50*duck)+mu[:N]*.95*(.55+.45*duck);m=np.tanh(m*1.15)/1.05;k=int(.35*sr);m[-k:]*=np.linspace(1,0,k)
import wave;w=wave.open('part3.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(m,-1,1)*32000).astype('<i2').tobytes());w.close()
q=int(.25*sr);L=[20*np.log10(np.sqrt((m[z:z+q]**2).mean())+1e-6) for z in range(0,len(m)-q,q)];print('sound',round(c,2),'frames',round(c*30),'peak',round(float(np.abs(m).max()),2),'quietest',round(min(L[:-2]),1),'at',round(int(np.argmin(L[:-2]))*.25,2));print('start-end level',[z for z in LV if abs(z[2])>6])
R_=(vo**2);print('voice over the rest',[(f_,round(s_,1),round(10*np.log10((R_[int(t*sr):int((t+e_-s_)*sr)]*3.24).mean()/(((fx[int(t*sr):int((t+e_-s_)*sr)]*.46*(.5+.5*duck[int(t*sr):int((t+e_-s_)*sr)])+mu[int(t*sr):int((t+e_-s_)*sr)]*.95*(.55+.45*duck[int(t*sr):int((t+e_-s_)*sr)]))**2).mean()+1e-9)),1)) for t,f_,s_,e_ in VO])
