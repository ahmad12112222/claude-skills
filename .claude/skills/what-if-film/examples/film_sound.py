"""Voice, effects and a small score, all placed from the shot list."""
import numpy as np,wave,subprocess,filmshots as FS
T=FS.T;S={n:(v['f0']/12,v['dur']) for n,v in FS.SHOTS.items()};A=lambda n,d=0:S[n][0]+d
END=sum(v['n'] for v in FS.SHOTS.values())/12;sr=48000;N=int(sr*END);r=np.random.default_rng(3);fx=np.zeros(N);mu=np.zeros(N);t=np.arange(N)/sr
def flt(x,lo=None,hi=None):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/sr);G=np.ones_like(q)
    if hi:G/=(1+(q/hi)**4)**.5
    if lo:G*=(q/lo)**2/(1+(q/lo)**4)**.5
    return np.fft.irfft(X*G,len(x))
nm=lambda x:x/(np.abs(x).max()+1e-9);nz=lambda s:r.normal(size=int(s*sr));B=lambda s:np.arange(int(s*sr))/sr
def add(x,at,g=1,b=None):
    b=fx if b is None else b;i=int(at*sr)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n>0:b[i:i+n]+=x[:n]*g
def bed(a,b,lo,hi,g,wob=.3,f=.13,fade=.25):   # steady air: room, wind, water
    s=b-a;q=B(s);e=np.minimum(1,np.minimum(q/fade,(s-q)/fade)).clip(0);add(nm(flt(nz(s),lo,hi))*(1-wob+wob*np.sin(2*np.pi*f*q))*e,a,g)
def boom(at,g,f=38,d=3.6):b=B(1.4);add(np.sin(2*np.pi*(f*b+70*(1-np.exp(-b*16))/16))*np.exp(-b*d),at,g);add(nm(nz(.3)*np.exp(-B(.3)*24)),at,g*.4)
def whoosh(at,s,g,lo=200,hi=2400):b=B(s);add(nm(flt(nz(s),lo,hi))*np.sin(np.pi*b/s)**2,at,g)
def crack(at,g,n=14,sp=.25,f=(900,4200)):
    for i in range(n):b=B(.09);q=r.uniform(*f);add((np.sin(2*np.pi*q*b)+.8*r.normal(size=len(b)))*np.exp(-b*r.uniform(50,110)),at+abs(r.normal(0,sp)),g*r.uniform(.3,1))
def bell(at,f,g,d=5,b_=None):b=B(2.2);add((np.sin(2*np.pi*f*b)+.35*np.sin(2*np.pi*2.76*f*b)*np.exp(-b*4))*np.exp(-b*d)*np.minimum(1,b*400),at,g,b_)
def bubbles(a,b,n,g):
    for _ in range(n):f=r.uniform(260,1100);q=B(.09);add(np.sin(2*np.pi*np.cumsum(f*(1+5*q))/sr)*np.sin(np.pi*q/.09)**2,r.uniform(a,b),g*r.uniform(.3,1))
def splash(at,g):boom(at,g*.8,46,5);b=B(1.7);add(nm(flt(nz(1.7),350,5200)*np.minimum(1,b*30)*np.exp(-b*2.8)),at,g*.75);bubbles(at+.2,at+1.2,20,g*.12)
def bounce(at,g):b=B(.25);add(np.sin(2*np.pi*(95*b+60*(1-np.exp(-b*40))/40))*np.exp(-b*16),at,g);add(nm(flt(nz(.08),300,1800))*np.exp(-B(.08)*50),at,g*.4)
def beat(at,g):
    for o,q in((0,1),(.19,.65)):b=B(.3);add(np.sin(2*np.pi*(46*b+6*(1-np.exp(-b*30))/30))*np.exp(-b*13),at+o,g*q)
def crowd(a,b,g):
    s=b-a;q=B(s);x=sum(nm(flt(nz(s),f*.8,f*1.25))*(.6+.4*np.sin(2*np.pi*r.uniform(1.5,4)*q+i)) for i,f in enumerate((420,620,900,1300,1900)));add(nm(x)*np.minimum(1,np.minimum(q/.3,(s-q)/.3)).clip(0),a,g)
# ---- gym
bed(0,A('c1'),120,900,.030);h1=A('g1',S['g1'][1]-.42);whoosh(A('g1',.95),.7,.26);boom(h1,.8,52,6);bounce(h1,.5);crack(h1+.02,.32,22,.05)
b=B(.5);add(np.sin(2*np.pi*2900*b)*np.exp(-b*8),h1,.05)
for i in range(12):bell(T(4.85)+i*.075,1400*2**(i/12),.028,9)
whoosh(A('g3',1.35),.75,.38);whoosh(A('g3',1.9),.5,.5,120,1600);bounce(A('g4',.42),.75);boom(A('g4',.42),.25,60,8);[bounce(A('g4',.42+x),.45*.7**i) for i,x in enumerate((.75,1.35,1.80))]
# ---- school
bed(A('c1'),A('c2'),900,5200,.018,.6,.7)
for i in range(6):bell(A('c1',.2+i*.33+r.uniform(-.05,.05)),r.uniform(2600,4100),.012,14)
for i in range(7):b=B(.07);add(nm(flt(nz(.07),200,1500))*np.exp(-b*60),A('c1',.05+i*.385),.055)
crowd(A('c2'),A('l1'),.030);bed(A('c2'),A('c3'),2200,9000,.045,.5,3);b=B(.3)
for i in range(5):add(nm(flt(nz(.16),700,3200))*np.sin(np.pi*B(.16)/.16),A('c2',.4+i*.42),.10)   # panting
for i in range(3):bell(A('c3',.30+i*.62),r.uniform(2100,2600),.05,16)
# ---- lake and water
bed(A('l1'),A('u1'),120,700,.055);crack(A('l1',1.2),.20,26,.45,(500,3000));boom(A('l1',1.2),.18,44,6);crack(A('l1',2.7),.30,24,.15);splash(A('l1',3.0),.70)
def under(a,b,g=.11):bed(a,b,30,190,g,.35,.4,.08)
under(A('u1'),A('s1'));bubbles(A('u1'),A('u1',2.6),60,.16);bubbles(A('u2'),T(32.7),16,.10);[beat(A('u1',.2+i*.48),.42) for i in range(6)]
bed(A('s1'),A('f1'),120,700,.050)
for i in range(8):b=B(.09);add(nm(flt(nz(.09),300,2600))*np.exp(-b*45),A('s1',.02+i*.215),.09)
for i in range(6):bell(A('s1',.2+i*.38),r.uniform(1500,2300),.018,20)
# ---- fame
crowd(A('f1')-.1,A('k1'),.20);[bell(A('f1',.1+i*.21),1250+200*(i%3),.014,16) for i in range(11)]
bed(A('k1'),A('k2'),40,240,.12);boom(A('k1',.05),.35,34,2.4);whoosh(A('k1',2.2),.6,.18,80,900)
s=A('z1')-A('k2');q=B(s);add(nm(flt(nz(s),60,1100))*(.75+.25*np.sin(q*37))*np.minimum(1,q*8)*np.minimum(1,(s-q)*6),A('k2'),.40);boom(A('k2'),.4,40,3)
for i in range(50):b=B(.03);add(r.normal(size=len(b))*np.exp(-b*190),A('k2')+r.uniform(0,s),.09)
bed(A('z1'),A('h1'),900,7000,.060,.15,.3);zt=T(53.05);[add(r.normal(size=int(.05*sr))*np.exp(-B(.05)*60),zt+x,g) for x,g in((0,.5),(.11,.25),(.33,.35),(.47,.2))];boom(zt,.50,30,1.5);b=B(3);add(nm(flt(nz(3),25,170)*np.exp(-b*1.0)*np.minimum(1,b*20)),zt+.04,.42)
for i in range(16):b=B(.04);add(np.sign(np.sin(2*np.pi*120*b))*flt(nz(.04),900),A('z2')+r.uniform(0,.95),.035)
# ---- lab
s=A('n1')-A('h1');q=B(s);add((np.sin(2*np.pi*60*q)+.5*np.sin(2*np.pi*120.4*q))*np.minimum(1,np.minimum(q,s-q)*3),A('h1'),.035);[bell(A('h1',.3+i*.92),1040,.045,11) for i in range(7)];bubbles(A('h1'),A('h2'),14,.05)
for i,(x,f) in enumerate(((63.85,392),(65.15,294),(66.45,196))):b=B(1.5);add(np.sin(2*np.pi*np.cumsum(f*(1-.35*np.clip((b-.6)/.5,0,1)))/sr)*np.exp(-b*1.9)*np.minimum(1,b*60),T(x),.13);boom(T(x),.25,42,5);whoosh(T(x)+.60,.35,.12)
# ---- night, winter
bed(A('r1'),A('w1'),60,320,.035);[add(np.sin(2*np.pi*4300*B(.05))*np.sin(2*np.pi*36*B(.05))**2,A('r1',.2+i*.5+j*.07),.010) for i in range(8) for j in range(3)]
for i in range(4):b=B(.08);add(nm(flt(nz(.08),150,900))*np.exp(-b*45),A('r1',.05+i*.21),.09)
add(nm(flt(nz(.25),100,700))*np.exp(-B(.25)*18),A('r1',.72),.10)
bed(A('w1'),A('u3'),150,900,.090,.4,.22);[add(nm(flt(nz(.10),400,2600))*np.exp(-B(.10)*38),A('w1',.1+i*.295),.040+.05*(i>9)) for i in range(18)]
[bounce(A('w3',.30+i*.44),.18) for i in range(3)];crack(A('w3',1.5),.30,26,.25,(500,3000));boom(A('w3',1.38),.28,40,5);crack(A('w4',.2),.42,36,.10);boom(A('w4',.2),.45,36,3);splash(A('w4',.42),.58)
b=B(1.1);add(np.sin(2*np.pi*2100*b)*np.exp(-b*3)*np.minimum(1,b*9),A('w5',.45),.030)
splash(A('u3')-.03,.35);under(A('u3'),A('b1'),.10);bubbles(A('u3'),A('b1'),44,.14);[beat(A('u3',.05+i*.42),.38) for i in range(8)]
splash(A('b1')-.02,.22);bed(A('b1'),A('e2'),150,800,.050,.4,.2)
for i in range(3):add(nm(flt(nz(.12),80,600))*np.exp(-B(.12)*30),A('b1',1.02+i*.483),.25)
for i,x in enumerate(np.cumsum([0,.62,.58,.54,.50,.46,.42,.40,.38,.36,.35])):
    if A('b2',1.15)+x<A('b4',.7):beat(A('b2',1.15)+x,.32+.03*i)
b=B(1.2);add(nm(np.sin(2*np.pi*np.cumsum(700*np.exp(-b*2.2))/sr)*np.exp(-b*1.2)),A('b4',.4),.05)
boom(A('b5',.28),.60,40,2.6);b=B(1.6);add(nm(flt(nz(1.6),300,5000)*np.exp(-b*2.6)),A('b5',.28),.22);[beat(A('b5',.7+i*.55),.40) for i in range(3)]
b=B(.45);add(nm(flt(nz(.45),500,2600))*np.sin(np.pi*b/.45)**2,A('b6',.02),.14)   # a breath
bed(A('e2'),END,400,2600,.022,.4,.2,.6)
# ---- score: the same four notes, playful, then lost, then found
def key(at,f,g,d=2.6,br=.35):b=B(2.8);add((np.sin(2*np.pi*f*b)+br*np.sin(4*np.pi*f*b)*np.exp(-b*2)+.12*np.sin(6*np.pi*f*b)*np.exp(-b*5))*np.exp(-b*d)*np.minimum(1,b*220),at,g,mu)
def pad(a,b,F,g,fd=.6):
    s=b-a;q=B(s);e=np.minimum(1,np.minimum(q/fd,(s-q)/fd)).clip(0);add(sum(np.sin(2*np.pi*f*q+.5*np.sin(q*.8+f)) for f in F)/len(F)*e,a,g,mu)
n=lambda m:440*2**((m-69)/12);MOT=(76,79,74,72);bt=.30
def groove(a,b,ch,g):
    k=0
    while a+k*bt<b-.2:
        c=ch[(k//8)%len(ch)];at=a+k*bt
        if k%4==0:key(at,n(c-24),g*1.1,4.5,.6)
        if k%2:[key(at,n(c+x),g*.42,9) for x in(0,4 if c in(60,65,67) else 3,7)]
        if k%16 in(0,3,6,10):key(at,n(MOT[(0,3,6,10).index(k%16)]),g*.75,5)
        k+=1
groove(T(6.7),A('l1',2.6),(60,57,65,67),.13);groove(A('s1',.2),A('k1'),(60,57,65,67),.13)
pad(0,T(6.6),(n(45),n(52),n(57)),.12);pad(A('u1'),A('u2',1),(n(38),n(45),n(51)),.22);pad(A('u2',1),A('s1',.2),(n(48),n(55),n(64),n(67)),.20);[key(A('u2',1.2+i*.32),n(m),.10,1.8) for i,m in enumerate((72,76,79,84))]
k=0
while A('k1')+k*.25<A('h1')-.1:   # driving low notes while people try to end him
    at=A('k1')+k*.25;f=n((33,33,36,31)[(k//8)%4]);b=B(.24);add(np.tanh(2.2*np.sin(2*np.pi*f*b))*np.exp(-b*7),at,.15 if k%2 else .21,mu);k%4==0 and add(np.sin(2*np.pi*(48*b+60*(1-np.exp(-b*40))/40))*np.exp(-b*12),at,.30,mu);k+=1
pad(A('k1'),A('h1'),(n(57),n(60),n(64)),.09)
pad(A('h1'),A('r1'),(n(45),n(52),n(59),n(60)),.13);[key(A('h1',.2+i*1.15),n(m),.10,1.4) for i,m in enumerate((69,72,71,64,69,72,71,64,62))]
pad(A('r1'),A('w1',.4),(n(41),n(53),n(60),n(64)),.11,.8);[key(A('r1',.1+i*.98),n(m),.15,1.3) for i,m in enumerate(MOT)]
[key(A('w1',.25+i*.62),n(m+12),.075,1.6,.7) for i,m in enumerate(MOT+(76,79,74,71,72,67))]   # music box
pad(A('w4'),A('b4',.6),(n(29),n(36),n(41.3),n(35.5)),.30,1.0);pad(A('b2',1),A('b4',.6),(n(65),n(68.1)),.05,1.2);pad(A('b4',.2),A('b5',.28),(n(81),),.020,.4)
pad(A('b5',.28),A('b6',.1),(n(36),n(48),n(55),n(60),n(63)),.34,.35);key(A('b6',.95),n(76),.14,1.0)
pad(A('e1')-.2,END,(n(41),n(48),n(57),n(60),n(64)),.20,1.0);pad(A('e2')-.3,END,(n(36),n(55),n(64),n(67)),.13,1.0);[key(A('e1',.15+i*.62),n(m),.19,1.2) for i,m in enumerate(MOT+(76,79,84,83,79,76,79,72))]
mu=mu+.28*np.concatenate([np.zeros(int(.21*sr)),mu])[:N]+.14*np.concatenate([np.zeros(int(.43*sr)),mu])[:N]
# ---- voice: a touch faster, with two held silences
raw=subprocess.run(['ffmpeg','-v','error','-i','fm/vo.mp3','-af',f'atempo={FS.SPD}','-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout;v=np.frombuffer(raw,np.float32);vo=np.zeros(N);ed=[0]+[a for a,_ in FS.GAP]+[106]
for a,b in zip(ed,ed[1:]):
    x=v[int(a/FS.SPD*sr):int(b/FS.SPD*sr)].copy();q=int(.015*sr);x[:q]*=np.linspace(0,1,q);x[-q:]*=np.linspace(1,0,q);add(x,T(a+1e-6),1,vo)
vo=nm(vo);e=flt(np.abs(vo),None,5);duck=1-.52*np.clip(e/.09,0,1);o=vo*.86+fx*(.50+.50*duck)*.72+mu*(.35+.65*duck)*.62
o=np.tanh(o*1.08)*.90;q=int(1.2*sr);o[-q:]*=np.linspace(1,0,q)
f=wave.open('fm/mix.wav','wb');f.setparams((1,2,sr,0,'NONE',''));f.writeframes((o*32000).astype('<i2').tobytes());print('len',N/sr,'peak',np.abs(o).max())
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1)
for a in S:i,j=int(S[a][0]*sr),int(sum(S[a])*sr);print(a,'mix',db(o[i:j]),'voice',db(vo[i:j]*.86),'fx',db((fx*(.5+.5*duck)*.72)[i:j]),'music',db((mu*(.35+.65*duck)*.62)[i:j]))
