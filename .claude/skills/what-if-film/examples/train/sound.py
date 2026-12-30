"""Effects and beat for the training video."""
import numpy as np,wave,subprocess,cut as FL
END=FL.TOTAL/30;sr=48000;N=int(sr*END);r=np.random.default_rng(3);fx=np.zeros(N);mu=np.zeros(N);t=np.arange(N)/sr;A=lambda k,d=0:FL.START[k]/30+d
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
def key(at,f,g,d=2.6,br=.35):b=B(2.8);add((np.sin(2*np.pi*f*b)+br*np.sin(4*np.pi*f*b)*np.exp(-b*2)+.12*np.sin(6*np.pi*f*b)*np.exp(-b*5))*np.exp(-b*d)*np.minimum(1,b*220),at,g,mu)
def pad(a,b,F,g,fd=.6):
    s=b-a;q=B(s);e=np.minimum(1,np.minimum(q/fd,(s-q)/fd)).clip(0);add(sum(np.sin(2*np.pi*f*q+.5*np.sin(q*.8+f)) for f in F)/len(F)*e,a,g,mu)
n=lambda m:440*2**((m-69)/12);MOT=(76,79,74,72);bt=.30
def rise(a,b,g,f0=60,f1=420):s=b-a;q=B(s);f=f0*(f1/f0)**(q/s);p=2*np.pi*np.cumsum(f)/sr;add((np.sin(p)+.4*np.sin(2.01*p))*(q/s)**2.2*np.minimum(1,(s-q)/.03),a,g)
def step(at,g):add(np.sin(2*np.pi*(62*B(.3)+50*(1-np.exp(-B(.3)*40))/40))*np.exp(-B(.3)*17),at,g);add(nm(flt(nz(.10),900,5200))*np.exp(-B(.1)*46),at,g*.55);add(np.sin(2*np.pi*340*B(.35))*np.exp(-B(.35)*14),at,g*.16)
def air(a,b,g,lo=160,hi=1500):bed(a,b,lo,hi,g,.35,.9,.10);bed(a,b,40,150,g*.8,.3,.5,.10)
def engine(a,b,g,f=74):s=b-a;q=B(s);add((np.sin(2*np.pi*f*q)+.6*np.sin(2*np.pi*f*1.507*q+np.sin(q*9))+.4*np.sin(2*np.pi*f*2.02*q))*(.8+.2*np.sin(2*np.pi*11*q))*np.minimum(1,np.minimum(q/.12,(s-q)/.12)).clip(0),a,g*.5);bed(a,b,60,420,g,.2,3,.12)

T=END;bed(0,T,120,900,.018)
def grunt(at,g):whoosh(at,.30,g,300,1600)
def squeak(at,g,f=1500):b=B(.09);add(np.sin(2*np.pi*np.cumsum(f*(1+3*b))/sr)*np.sin(np.pi*b/.09)**2,at,g)
def clink(at,g):[add(np.sin(2*np.pi*f*B(.5))*np.exp(-B(.5)*d),at,g*q) for f,d,q in((2130,16,1),(3470,22,.6),(5210,30,.3))]
k='scarf_';whoosh(A(k,.55),.45,.35,300,3200);whoosh(A(k,.85),.35,.55,400,4200);whoosh(A(k,1.60),.5,.7,300,4200);bounce(A(k,1.72),.2)
k='jumps'
for a,T_,m in((.48,.5,.6),(1.32,.5,.6),(2.26,.76,1.)):grunt(A(k,a-.10),.4*m);squeak(A(k,a-.02),.05);step(A(k,a+T_),.75*m);boom(A(k,a+T_),.35*m,58,8);squeak(A(k,a+T_+.03),.05,1900)
whoosh(A(k,2.2),.7,.45,250,3000)
for k in('situps','pushups','onehand'):
    for j,a in enumerate(FL.EFF[k]):T0={'situps':1.05,'pushups':1.,'onehand':1.32}[k];whoosh(A(k,a-.5*T0),.4*T0,.13,150,900);grunt(A(k,a-.14),.32+.08*j);bounce(A(k,a+.10),.14)
b=B(1.2);[add(np.sin(2*np.pi*np.cumsum(70+14*np.sin(2*np.pi*7*q_))/sr)*np.sin(np.pi*q_/.5)**2,A('onehand',2.75),.06) for q_ in(B(.5),)]
k='hold';clink(A(k,.05),.10);whoosh(A(k,.80),.35,.3);bounce(A(k,1.42),.45);grunt(A(k,1.70),.35);clink(A(k,1.86),.13);clink(A(k,2.5),.08)
k='multi';bed(A(k),A(k,3.7),500,2600,.05,.5,7,.2);[(clink(A(k,.35+1.1*j),.07),grunt(A(k,.10+1.1*j),.18)) for j in range(4)]
k='shades';whoosh(A(k,.55),.3,.25);add(nm(nz(.03))*np.exp(-B(.03)*160),A(k,1.24),.30);bell(A(k,1.45),1568,.14,4);bell(A(k,1.53),2093,.10,4);add(nm(nz(.03))*np.exp(-B(.03)*160),A(k,2.66),.22);whoosh(A(k,2.68),.3,.25);bell(A(k,3.0),1319,.12,4)
for k,_ in FL.ORDER[1:]:whoosh(A(k)-.12,.26,.22,500,5000)
# beat: 126 a minute, stops for a breath before the one-handed push-ups
bp=60/126;nb=int(T/bp);ho,ho2=A('onehand')-.35,A('onehand',.25);BA=(40,40,43,45,40,40,47,45)
for i in range(nb*2):
    a=i*bp/2
    if ho<=a<ho2 or a>T-.9:continue
    if i%2==0:b=B(.28);add(np.sin(2*np.pi*(50*b+95*(1-np.exp(-b*34))/34))*np.exp(-b*13),a,.62,mu)
    if i%4==2:add(nm(flt(nz(.18),900,6500))*np.exp(-B(.18)*24),a,.26,mu)
    add(nm(flt(nz(.05),6000,14000))*np.exp(-B(.05)*(60 if i%2 else 110)),a,.10 if i%2 else .05,mu)
    f=n(BA[(i//4)%8]+(12 if i%4==3 else 0));b=B(bp*.46);add(np.tanh(2.2*np.sin(2*np.pi*f*b))*np.minimum(1,b*200)*np.exp(-b*6),a,.24,mu)
    if a>=A('situps') and i%8 in(0,3,6):[key(a,n(m),.045,7) for m in((64,67,71) if (i//16)%2==0 else (62,67,69))]
key(T-.85,n(64),.12,3);key(T-.85,n(71),.10,3);key(T-.85,n(76),.08,3)
e=np.minimum(1,(T-t)/.35).clip(0,1);x=(fx*.85+mu*.50)*e;x=np.tanh(x*1.15);x=x/np.abs(x).max()*.86
w=wave.open('snd.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32767).astype('<i2').tobytes());w.close();print('sound',T,'rms',np.sqrt((x**2).mean()))
