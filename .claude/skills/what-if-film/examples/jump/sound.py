"""Voice, effects and score for the jump."""
import numpy as np,wave,subprocess,film as FL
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
# A up through the street and clouds
bed(0,1.6,90,700,.10);rise(.5,A('P',.1),.10);air(.6,A('P'),.20);whoosh(.9,1.5,.35,150,1500);whoosh(2.3,1.3,.4,200,2600);whoosh(3.5,1.4,.5,300,4000)
# P plane over the moon
bell(A('P',.05),220,.10,2);engine(A('P'),A('B'),.10,66);bed(A('P'),A('B'),200,1500,.05)
# B boots
engine(A('B'),A('D',0),.17,58);[step(A('B',x),.55) for x in(.0+.02,.56,1.12,1.68,2.24,2.80,3.36)]
for i in range(9):add(np.sin(2*np.pi*r.uniform(2300,4200)*B(.12))*np.exp(-B(.12)*40),A('B',.3+i*.37),.025)
add(np.sin(2*np.pi*880*B(.18))*np.minimum(1,(.18-B(.18))/.02),A('B',.10),.05);add(np.sin(2*np.pi*880*B(.18))*np.minimum(1,(.18-B(.18))/.02),A('B',.95),.05);air(A('B',1.3),A('C',.4),.10)
# C jump
boom(A('C',.33),.5,55,6);crack(A('C',.33),.10,18,.10);whoosh(A('C',.3),.7,.45,300,3800)
# D under the plane
engine(A('D'),A('D',1.5),.30,52);whoosh(A('D',.1),1.9,.7,60,900);air(A('D',1.2),A('E'),.09);whoosh(A('D',3.75),1.0,.7,250,3600)
air(A('E'),A('F'),.32);whoosh(A('E'),.6,.4,300,3000);air(A('F'),A('G'),.12,250,900);whoosh(A('F'),.7,.4,200,2200)
engine(A('G'),A('H'),.12,70);bell(A('G',.1),196,.07,2)
# H quiet, J loud, K snap
bed(A('H'),A('J'),120,620,.15,.4,.35,.2);[beat(A('H',x),.36) for x in(.7,1.75,2.8,3.75,4.45)];rise(A('H',3.7),A('J',.05),.18,70,600);whoosh(A('H',4.2),.9,.7,200,3600)
air(A('J'),A('K'),.42,160,2400);rise(A('J',.2),A('L',.16),.20,55,700);[whoosh(A('J',x),.45,.4,300,3000) for x in(.2,.8,1.35,1.9)];crack(A('J',1.2),.05,30,.6)
whoosh(A('K'),.3,.7,500,5000);boom(A('K',.02),.45,60,6);air(A('K'),A('L',.1),.24);beat(A('K',.8),.4);beat(A('K',1.35),.5)
# landing, blast, dust
h=A('L',.16);boom(h,1.15,30,2.1);boom(h+.05,.8,44,3);add(nm(flt(nz(2.6),40,3000)*np.minimum(1,B(2.6)*300)*np.exp(-B(2.6)*1.9)),h,.85);crack(h,.22,90,.5,(300,2600));boom(A('M',.02),.7,34,3);crack(A('M',.4),.10,60,.6,(300,2200));add(nm(flt(nz(4),60,700)*np.exp(-B(4)*.8)),A('M',.1),.28)
bed(A('N'),END,120,700,.07,.4,.3,.4);crack(A('N',1.3),.035,40,1.0,(700,3000))
# score
pad(.3,A('B'),(55,82.4,110,164.8),.05);pad(A('B'),A('D'),(49,73.4,98),.05);pad(A('D'),A('H'),(55,82.4,130.8,164.8),.055);pad(A('H'),A('J'),(43.7,87.3,130.8,174.6),.055);pad(A('J'),A('L',.12),(49,73.4,98,146.8),.07);pad(A('N',.4),END,(55,82.4,110,164.8,220),.06)
for i,f in enumerate((440,523.3,659.3,587.3,523.3,440,392,440)):key(A('H',.35+i*.55),f,.045)
for i,f in enumerate((220,329.6,440,659.3)):key(A('N',1.1+i*.55),f,.055)
# voice: (start in recording, end, place in film)
raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','vo.mp3','-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).astype(float);vo=np.zeros(N);V=[]
for a,b,p in((0,1.62,.55),(2.92,4.55,2.55),(5.34,8.75,4.95),(9.74,10.75,A('B',2.0)),(11.86,12.85,A('D',.85)),(13.66,17.85,A('F',-.40)),(18.70,20.65,A('G',.2)),(21.46,24.5,A('H',.25)),(25.58,26.75,A('H',3.35)),(27.74,30.4,A('J',-.12)),(31.42,33.06,A('K',.12)),(33.95,35.24,A('N',2.0))):
    s=raw[int(a*sr):int(b*sr)].copy();k=int(.02*sr);s[:k]*=np.linspace(0,1,k);k=int(.05*sr);s[-k:]*=np.linspace(1,0,k);l=np.sqrt(np.convolve(s*s,np.ones(9600)/9600,'same')).max();s*=min(3.2,(.085/l)**.8);add(s,p,1,vo);V.append((p,p+b-a))
for x,y in zip(V,V[1:]):assert x[1]<=y[0]+.03,(x,y)
vo=np.tanh(vo*2.6);vo*=.80/np.abs(vo).max();e=np.convolve(np.abs(vo),np.ones(4800)/4800,'same');dk=1-.50*np.clip(e/.05,0,1);dk=np.convolve(dk,np.ones(4800)/4800,'same');m=vo+(fx*.62)*dk+mu*(.6+.4*dk);d=int(.09*sr);w=fx*.12;m[d:]+=w[:-d];m=np.tanh(m*1.1)*.93;m[-int(.5*sr):]*=np.linspace(1,0,int(.5*sr))
w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m*32000).astype('<i2').tobytes());w.close();print('sound',END,'peak',abs(m).max(),[f'{x:.1f}' for x,_ in V])
