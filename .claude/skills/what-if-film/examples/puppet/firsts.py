"""Sound for the first minute."""
import numpy as np,subprocess,wave,re,math,sys
import os,json;CAST=os.environ.get('CAST','C');TL=json.load(open(f'tl_{CAST}.json'));CUE=TL['CUE'];T0={};c=0.
for a,b in TL['L']:T0[a]=c;c+=b
At=lambda n,d=0.:T0[n]+d
sr=44100;N=int((c+.02)*sr);fx=np.zeros(N+sr*3);mu=fx.copy();vo=fx.copy();r=np.random.default_rng(4);
def add(x,t,g,b=None):
    b=fx if b is None else b;i=max(0,int(t*sr));x=x[:len(b)-i];b[i:i+len(x)]+=x*g
def nz(d,lo,hi):x=np.fft.rfft(r.normal(size=int(d*sr)));f=np.fft.rfftfreq(int(d*sr),1/sr);x[(f<lo)|(f>hi)]=0;x=np.fft.irfft(x,int(d*sr));return x/np.abs(x).max()
B_=lambda d:np.arange(int(d*sr))/sr
def tone(t,f0,f1,d,g,k=1.,b=None):x=B_(d);add(np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*(x/d)**k)/sr)*np.sin(np.pi*x/d)**.7,t,g,b)
def pop(t,g=.07,f=480):tone(t,f,f*2.1,.09,g)
def wh(t,g=.05,d=.24,lo=500,hi=5200):x=B_(d);add(nz(d,lo,hi)[:len(x)]*np.sin(np.pi*x/d)**2,t,g)
def thud(t,g=.12,f=95):x=B_(.18);add(np.sin(2*np.pi*(f*x+30*(1-np.exp(-x*30))/30))*np.exp(-x*22),t,g)
def tick(t,g=.05,f=2600):x=B_(.04);add(np.sin(2*np.pi*f*x)*np.exp(-x*120)+nz(.04,2000,9000)[:len(x)]*np.exp(-x*200),t,g)
def boing(t,g=.06,f=180,d=.40):x=B_(d);add(np.sin(2*np.pi*np.cumsum(f*(1+.9*x/d)*(1+.16*np.sin(2*np.pi*21*x)*np.exp(-x*5)))/sr)*np.exp(-x*7),t,g)
def laugh(t,g=.05):   # a very new baby
    for j in range(5):x=B_(.13);f=620+70*(j%2)-12*j;q=2*np.pi*np.cumsum(f*(1+.18*np.sin(np.pi*x/.13)))/sr;add((np.sin(q)+.5*np.sin(2*q)+.25*np.sin(3*q))*np.sin(np.pi*x/.13)**1.5,t+.15*j,g)
def pluck(m,t,g,d=.8):x=B_(d);f=440*2**((m-69)/12);add(sum(np.sin(2*np.pi*f*k*x)*np.exp(-x*(5+2.6*k))/k for k in(1,2,3,4))*np.minimum(1,x*400),t,g,mu)
def bass(m,t,g):x=B_(.35);f=440*2**((m-69)/12);add((np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x))*np.exp(-x*7)*np.minimum(1,x*200),t,g,mu)


def drum(t,g=.2):
    x=B_(.35);add(np.sin(2*np.pi*(62*x+46*(1-np.exp(-x*24))/24))*np.exp(-x*11),t,g,mu);z=nz(.05,300,2400);add(z*np.exp(-np.arange(len(z))/sr*90),t,g*.35,mu)
def seq(t0,t1,CH,ML,b8,gb=.13,gc=.030,gm=.040,ln=.5):
    i=0
    while t0+i*b8<t1-.05:
        t=t0+i*b8;k=CH[(i//8)%len(CH)]
        if i%4==0:bass(k[0],t,gb)
        if i%4==2:[pluck(q,t,gc,.28) for q in k[1:]]
        q=ML[i%len(ML)];(pluck(q,t,gm,ln) if q else 0);i+=1
Am=((45,57,60,64),(45,57,60,64),(41,57,60,65),(40,56,59,64));tip=(76,None,72,None,75,None,71,None,69,None,72,None,81,None,76,None)
# the roof: drums and a low string
for i in range(13):
    t=i*.24;(drum(t,.26) if i%4 in(0,3) else drum(t,.10));pluck((45,57,52,57,48,60,52,57)[i%8],t,.05,.4)
z=nz(3.1,120,700);add(z*np.linspace(.4,1,len(z)),0,.030);wh(At('a1',.02),.12,.5,300,3800);thud(At('a1',.46),.30,80);tick(At('a1',.47),.08,700);wh(At('a1',.86),.05,.2);x=B_(.7);add((np.sin(2*np.pi*3150*x)+.6*np.sin(2*np.pi*4730*x))*np.exp(-x*7),At('a2',.34),.055);wh(At('a3',.06),.07,.26,300,2400);wh(At('a3',.33),.20,.16,700,7000);thud(At('a3',.40),.26,85);tick(At('a3',.40),.16,1800);bell(At('a3',.42),93,.05) if 'bell' in globals() else 0;tone(At('a3',.44),260,760,.50,.05);[wh(At('a3',.48+.10*j),.05,.11,900,6000) for j in range(4)];wh(At('a3',.88),.24,.26,200,5000)
seq(At('a4'),At('b1'),((45,57,60,64),),(None,),.30,.09,.024);wh(At('a4',.10),.06,.36,300,3000);wh(At('a4',1.16),.07,.2);[tick(At('a4',.2+.4*j),.03,1700) for j in range(3)];pop(At('a4',1.24),.05,330)
seq(At('b1'),At('s2',.28),Am,tip,.30)
[(thud(At('b1',.06+.115*j),.07,190),tick(At('b1',.06+.115*j),.02,1500)) for j in range(8)];wh(At('b1',.92),.06,.2);[thud(At('b1',1.30+.37*j),.08,150) for j in range(2)];tone(At('b1',.02),700,1500,.16,.05);[tick(At('b1',.05+.012*j),.03,3000+200*(j%5)) for j in range(12)];[pop(At('b2',d),.055,f) for d,f in((.06,420),(.16,480),(.26,380),(.44,330))];pop(At('b3',1.19),.06,600);wh(At('b4',1.14),.04,.2);[tone(At('b5',.22+.17*j),330-34*j,310-34*j,.17,.05) for j in range(3)];[pop(At('b6',d),.05,f) for d,f in((.55,360),(.84,430))];wh(At('b7'),.04,.5,200,1800);boing(At('b8',.18),.035,220,.5)
[(thud(At('b9',d),.10,150),tick(At('b9',d),.05,1500)) for d in(1.03,1.27,1.51,1.75)];laugh(At('b10',.10),.055);boing(At('b11',.07),.08,140,.45);[tick(At('b11',.12+.045*j),.030*math.exp(-j*.14),3800) for j in range(11)]
pop(At('b12',.12),.05,440);wh(At('b12',1.16),.04,.2);[wh(At('b13',.12+.04*j),.05,.2,400+200*j,5000) for j in range(4)];thud(At('b13',.40),.10,80);[tick(At('b16',.03+.050*j),.036,1700+300*(j%2)) for j in range(16)]
wh(At('s2',.08),.05,.2);tick(At('s2',.32),.05,900);[tick(At('s4',.05*j),.03,3000) for j in range(4)];x=B_(.10);add(np.sin(2*np.pi*np.cumsum(300+900*x/.10)/sr)*np.sin(np.pi*x/.10),At('s4',.24),.13);wh(At('s4',.24),.10,.34,300,4500);thud(At('s4',.74),.09,120);wh(At('s4',.60),.05,.2);pop(At('s4',.36),.05,700);[tick(At('s5',.42+.05*j),.07,2400-600*j) for j in(0,1)];wh(At('s6',.06),.04,.2);pop(At('s7',.12),.04,420);wh(At('s8',.05),.06,.22);pop(At('s9',.12),.05,520);boing(At('s9',.76),.03,240,.4);thud(At('b17',.10),.10,200);tick(At('b17',.10),.07,1200);laugh(At('b17',.12),.045)
seq(At('b17'),At('g4'),((48,60,64,67),(43,59,62,67),(45,60,64,69),(43,59,62,65)),(76,79,None,76,74,None,79,None,72,76,None,79,81,79,76,74),.24,.12,.032,.042,.35);[tick(At('g1',.05+.24*j),.030,5200) for j in range(5)];wh(At('g1'),.05,.16);wh(At('g2'),.05,.16);[thud(At('g2',.05+.24*j),.06,170) for j in range(2)];pop(At('g2',.56),.05,380);wh(At('g3'),.05,.16);[tone(At('g3',.12+.16*j),2500,3300,.09,.030) for j in range(3)];pop(At('g3',.62),.04,300);tone(At('g3',.80),3000,2300,.10,.03)
seq(At('g4'),At('h1'),((41,57,60,65),(43,59,62,67)),(77,None,76,None,72,None,None,None),.34,.10,.028,.036,.9);pop(At('g4',.09),.05,330);laugh(At('g4',.72),.045);wh(At('g5',.28),.05,.2)
for a,d in((.05,.62),(1.02,.36),(1.86,1.0)):
    for q in np.arange(a,a+d,.085):(lambda z:add(z*np.sin(np.pi*np.linspace(0,1,len(z))),At('g6',q),.030))(nz(.06,1800,7000))
[tick(At('h1',.10+.36*q**1.0),.055*(.5+.5*((k_*7)%5)/5),1500+((k_*37)%9)*220) for k_,q in enumerate(np.linspace(0,1.7,46))];thud(At('h1',.36),.10,130)
seq(At('h1',.3),At('h7',.30),((48,55,60,64),(45,57,60,64),(41,57,60,65),(43,59,62,65)),(72,None,76,None,79,None,76,None,77,None,74,None,71,None,74,None),.30,.10,.028,.036,.6)
[tone(At('h2',.1+.5*j),2600,3200,.09,.020) for j in range(5)];[(thud(At('h2',.10+.465*j/1.),.05,170),tick(At('h2',.10+.465*j),.018,1200)) for j in range(4)];pop(At('h2',1.76),.05,440);tick(At('h3',.56),.03,900);[tick(At('h3',d),.02,2600) for d in(.04,.10,.80)]
def snr(t,g=.045):x=B_(.62);z=nz(.62,90,900);x=np.arange(len(z))/sr;add(z*(.55+.45*np.sin(2*np.pi*27*x))*np.sin(np.pi*x/.62).clip(0)**1.4,t,g);tone(t+.70,900,520,.36,g*.35)
wh(At('h3',.99),.07,.16);thud(At('h3',1.12),.20,85);boing(At('h3',1.13),.03,150,.4);wh(At('h3',1.24),.03,.24,1500,7000);snr(At('h3',1.50));wh(At('h4',.02),.04,.3);x=B_(.6);add((np.sin(2*np.pi*2637*x)+.5*np.sin(2*np.pi*3951*x))*np.exp(-x*8),At('h4',1.22),.045);pop(At('h5',.16),.05,420);snr(At('h6',.05),.035);[tick(At('h6',.2+.25*j),.03,2100) for j in range(5)]
wh(At('h7',.18),.10,.18,200,2500);thud(At('h7',.35),.22,120);z=nz(.09,700,5200);add(z*np.exp(-np.arange(len(z))/sr*46),At('h7',.35),.20);tick(At('h7',.36),.16,1900)
x=B_(1.05);add(np.sin(2*np.pi*np.cumsum(420+1500*(x/1.05)**1.6)/sr)*(.4+.6*x)*.6,At('h8',.06),.050);[tick(At('h8',.12+.045*j),.03,3600) for j in range(20)];snr(At('h9',1.40),.03) if 0 else 0
tone(At('h10',.12),760,210,.44,.10);thud(At('h10',.55),.24,75);[tick(At('h10',.55+.021*j),.075*math.exp(-j*.05),1400+((j*37)%9)*240) for j in range(26)];snr(At('h10',.72),.04)
add(nz(c-3.1,150,900),3.1,.005)
_v={}
def voice(f,a,e,t,g=1.):
    if f not in _v:_v[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../bld/vo/{f}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    y=_v[f];a0=a
    while a0>.02 and a-a0<.10 and np.sqrt((y[int(a0*sr)-400:int(a0*sr)]**2).mean())>.006:a0-=.01
    e0=e
    while e0<len(y)/sr-.02 and e0-e<.22 and np.sqrt((y[int(e0*sr):int(e0*sr)+400]**2).mean())>.006:e0+=.01
    y=y[int(a0*sr):int(e0*sr)].astype(float).copy();k=int(.012*sr);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);w=int(.11*sr);q=np.sqrt(np.convolve(y*y,np.ones(w)/w,'same'))+1e-6;pk=np.percentile(q,92);gg=np.clip(pk/q,1,5)**.6;gg=np.where(q<pk*.04,1.,gg);y*=np.convolve(gg,np.ones(2200)/2200,'same');y*=.13*g/np.sqrt((y[np.abs(y)>.02]**2).mean());add(y,t-(a-a0),1.,vo);SP.append((f,round(t,2),round(t+e0-a,2)))
SP=[]
def vc(k,t,g=1.):f,a,b=CUE[k];voice(f,a,b,t,g)
NR=lambda a,b,n,d:voice('nar',a,b,At(n,d),1.05)
NR(.19,3.17,'a1',.06);NR(3.38,4.73,'a4',.04);NR(6.30,9.58,'b1',.05);voice('len',.18,2.41,At('b3',.05));voice('gran',.24,2.15,At('b4',.04));NR(10.64,11.82,'b6',.05);NR(12.90,14.01,'b7',.05);NR(15.04,16.33,'b8',.02);NR(17.28,19.19,'b9',.02);NR(20.20,20.72,'b10',.02);NR(21.76,23.20,'b11',.04);voice('pip',.24,1.80,At('b12',.05));voice('len',3.92,4.95,At('b14',.10));voice('pip',3.44,5.28,At('b15',.04))
vc('martin',At('s2',.34));vc('click',At('s5',.30),1.3);vc('long',At('s6',.05));vc('since',At('s7',.07));vc('what',At('s8',.07));vc('lamp',At('s9',.08))
NR(24.30,27.42,'g1',.05);NR(28.48,29.93,'g4',.04);NR(31.03,32.79,'g5',.02);vc('wrap',At('g6',.05));vc('socks',At('g6',1.04));vc('dog',At('g6',1.82));NR(33.96,34.91,'h1',.10);NR(35.90,37.81,'h2',.04);vc('good',At('h2',1.96));NR(38.62,41.04,'h3',.01);NR(42.04,44.18,'h4',.03);NR(44.95,45.37,'h5',.26);vc('nocart',At('h9',.18))
Q=sorted(SP,key=lambda q:q[1])
for a,b in zip(Q,Q[1:]):
    if b[1]<a[2]-.03:print('OVERLAP',a,b)
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');dk=1/(1+e*10);m=(vo*1.75+fx*1.5*(.6+.4*dk)+mu*1.35*(.42+.58*dk))[:N];m=np.tanh(m*1.1);k=int(.25*sr);m[-k:]*=np.linspace(1,0,k)**.7;w=wave.open('a_.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m.clip(-1,1)*32000).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',f'v{CAST}_.mp4','-i','a_.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]]);print('secs',round(c,2))
