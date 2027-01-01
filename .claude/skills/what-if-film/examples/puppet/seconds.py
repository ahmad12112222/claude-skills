"""Sound for the second minute."""
import numpy as np,subprocess,wave,re,math,sys
import os,json;TL=json.load(open('tl2.json'));CUE=TL['CUE'];T0={};c=0.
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
def snr(t,g=.045):x=B_(.62);z=nz(.62,90,900);x=np.arange(len(z))/sr;add(z*(.55+.45*np.sin(2*np.pi*27*x))*np.sin(np.pi*x/.62).clip(0)**1.4,t,g);tone(t+.70,900,520,.36,g*.35)

def bark(t,g=.20,f=150):
    x=B_(.20);q=2*np.pi*np.cumsum(f*(1+.9*np.exp(-x*26))*(1-.5*x/.2))/sr;y=sum(np.sin(q*k)/k**.7 for k in range(1,9))*np.minimum(1,x*160)*np.exp(-x*15);z=nz(.20,500,2600)[:len(x)]*np.exp(-x*22);add(np.tanh(1.5*(y*.5+z*.6)),t,g)
def growl(t,d,g=.05):x=B_(d);q=2*np.pi*np.cumsum(72+10*np.sin(2*np.pi*3*x))/sr;add(np.tanh(sum(np.sin(q*k)/k for k in range(1,7)))*(.6+.4*np.sin(2*np.pi*24*x))*np.sin(np.pi*x/d)**.6,t,g)
def breath(t,d,g=.05,up=1):z=nz(d,150,1100);n=np.linspace(0,1,len(z));add(z*np.sin(np.pi*n)**1.3*(.5+.5*(n if up else 1-n)),t,g)
def bubble(t,g=.10,f=900):tone(t,f,f*1.9,.045,g);tick(t,g*.7,2600)
def steps(n,t0,d,dt,g=.06,f=170):[(thud(At(n,t0+q),g,f),tick(At(n,t0+q),g*.35,1300)) for q in np.arange(0,d,dt)]
def bell(t,m,g=.03):x=B_(.9);f=440*2**((m-69)/12);add((np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2.76*f*x)*np.exp(-x*4))*np.exp(-x*5),t,g)
L_={a:b for a,b in TL['L']}
Am=((45,57,60,64),(45,57,60,64),(41,57,60,65),(40,56,59,64));tip=(76,None,72,None,75,None,71,None,69,None,72,None,81,None,76,None);jol=((48,60,64,67),(43,59,62,67),(45,60,64,69),(41,57,60,65))
# the remote
seq(0,At('thumb'),((48,60,64,67),(41,57,60,65),(43,59,62,67),(48,60,64,67)),(76,None,79,None,84,None,83,79,81,None,79,None,76,None,74,None),.27,.10,.028,.040,.5);[bell(.05+.27*j,m) for j,m in enumerate((88,86,84,88,91,88))];steps('p1',.1,1.5,.30,.045);steps('p2',.05,1.3,.34,.05);snr(At('p1',.2),.030);snr(At('p3',.15),.035);wh(At('p3',.90),.07,.2);bell(At('p3',.94),84,.05);bell(At('p3',1.04),88,.05);bell(At('p3',1.14),91,.05)
tick(At('thumb',.97),.16,1500);tick(At('thumb',1.03),.10,2300);boing(At('p5',.42),.035,300,.4)
# Duke
z=nz(1.2,60,300);add(z*np.linspace(.2,1,len(z)),At('d1'),.06);growl(At('d1',.25),1.0,.07);thud(At('d1',1.18),.25,70);bark(At('d1',1.24),.30,120);seq(At('d1',1.18),At('d5'),((40,52,55,59),(40,52,55,59),(41,53,56,60),(40,52,55,59)),(64,None,None,67,64,None,63,None),.21,.15,.030,.030,.25)
[drum(At('d1',1.18)+.42*j,.16) for j in range(int((At('d5')-At('d1',1.3))/.42))];[bark(At('d2',.04+.24*j),.20,140+8*(j%3)) for j in range(6)];wh(At('d2',.30),.12,.6,400,5000);[tick(At('d2',.34+.05*j),.03,3000) for j in range(12)];[bark(At('d3',.05+.21*j),.16,155) for j in range(4)];[wh(At('d4',.12+.13*j),.05,.12,700,6000) for j in range(8)];growl(At('d4',.10),.9,.06)
# go on, then
seq(At('d5'),At('d10'),Am,tip,.26,.10,.026,.034,.4);wh(At('d5',.88),.05,.2);pop(At('d5',.95),.05,500);breath(At('d7',.02),.42,.06);snr(At('d7',.36),.05);[tick(At('d9',.08+.20*j),.05,900) for j in range(3)];[thud(At('d9',.08+.20*j),.05,170) for j in range(3)];x=B_(.5);add(np.sin(2*np.pi*(880*x))*np.sin(2*np.pi*(1245*x))*np.exp(-x*6),At('d9',.62),.10);growl(At('d9',.66),.6,.06)
# the chase
CH_=((45,57,60,64),(43,55,59,62),(41,57,60,65),(40,56,59,64));RM=(69,72,76,72,69,72,76,79,67,71,74,71,67,71,74,77,65,69,72,69,65,69,72,76,64,68,71,68,64,68,71,74)
for a,b in(('d10','d15'),):
    seq(At(a),At(b),CH_,RM,.105,.13,.030,.040,.16);[drum(q,.22 if j%2==0 else .10) for j,q in enumerate(np.arange(At(a),At(b)-.1,.21))]
for n in('d10','d12','d13'):steps(n,.02,L_[n]-.05,.135,.075,120);[bark(At(n,.10+.52*j),.12,150) for j in range(int(L_[n]/.52))]
tone(At('d10',.02),1500,900,.6,.03);tone(At('d12',.02),1300,700,.7,.03);[bark(At('d11',.06+.37*j),.20,145) for j in range(3)];[tick(At('d11',.03+.09*j),.03,900+100*(j%3)) for j in range(9)];z=nz(.42,500,6000);add(z*np.linspace(.3,1,len(z))**2,At('d13',2.30),.11);steps('d14',.02,.8,.15,.05,150);boing(At('d14',.55),.05,210,.5);growl(At('d14',.75),.55,.035)
# breathing
lo=((45,57,60,64),(41,57,60,65));seq(At('d15'),At('d20',.5),lo,(69,None,None,None,72,None,None,None),.30,.08,.018,.026,.9);breath(At('d16',.02),.80,.10,1);breath(At('d18',.02),.85,.10,0);tone(At('d17',.05),240,250,.5,.02);tick(At('d19',.26),.05,1000);thud(At('d19',.26),.05,170);wh(At('d20',.40),.05,.2);pop(At('d20',.54),.07,640);[bell(At('d20',.60+.10*j),m,.030) for j,m in enumerate((84,88,91))]
seq(At('d21'),At('w1'),jol,(76,79,84,None,83,79,None,76,77,81,84,None,83,None,79,None),.21,.11,.030,.040,.32);snr(At('d21',.02),.035);[tone(At('d21',.2+.18*j),2700,3400,.08,.022) for j in range(3)];[tick(At('d21',d),.05,1900) for d in(1.24,1.52,1.78)];boing(At('d21',1.80),.05,250,.45);[tone(At('d22',.12+.21*j),f,f*1.02,.20,.028) for j,f in enumerate((1568,1760,1568,1318,1568,2093,1976))]
# bubble wrap
seq(At('w1'),At('w5'),jol,(72,None,76,None,79,None,76,None,74,None,77,None,81,None,79,None),.23,.10,.028,.036,.35);x=B_(1.9);z=nz(1.9,80,420);add(z*(.6+.4*np.sin(2*np.pi*5*np.arange(len(z))/sr)),At('w1',.05),.09);[bubble(At('w1',q),.035,800+90*(j%7)) for j,q in enumerate(np.arange(.10,2.0,.075))];pop(At('w2',.10),.04,420);pop(At('w3',.06),.04,500);wh(At('w4',L_['w4']-.36),.05,.3)
seq(At('w5'),At('w7',.24),Am,tip,.27,.09,.024,.032,.45);[bell(At('w5',.10+.12*j),m,.035) for j,m in enumerate((79,83,86,91,95))];wh(At('w6',.05),.05,.6,200,1600);wh(At('w7',.04),.05,.2);[bubble(At('w7',.26+d),g,f) for d,g,f in((0,.24,620),(.10,.16,880),(.15,.14,1050),(.24,.11,760),(.33,.07,1200),(.52,.05,900))];thud(At('w7',.26),.12,130)
# in the dark
seq(At('w9'),At('w13'),lo,(81,None,76,None,72,None,76,None,80,None,76,None,71,None,76,None),.26,.09,.022,.034,.5);[tick(At('w9',.12+.30*j),.022,700) for j in range(6)];[tone(At('w10',.05+.33*j),300,240,.14,.05) for j in range(3)];[tick(At('w11',.05+.30*j),.02,700) for j in range(3)];x=B_(1.6);[add(np.sin(2*np.pi*4300*B_(.03))*np.sin(np.pi*B_(.03)/.03),At('w9',.08+.55*k+.045*j),.018) for k in range(6) for j in range(3)];x=B_(.3);add((np.sin(2*np.pi*1900*x)+.5*np.sin(2*np.pi*3300*x))*np.exp(-x*14),At('w12',.36),.06);bell(At('w12',.66),88,.04)
def pencil(t,d,g=.055):z=nz(d,1800,7000);add(z*np.sin(np.pi*np.linspace(0,1,len(z)))**.6,t,g)
pencil(At('w13',.10),.10);pencil(At('w13',.20),.16);pencil(At('w13',.52),.10);pencil(At('w13',.62),.16);pencil(At('w13',.98),.32);bell(At('w13',.30),84,.03);bell(At('w13',.72),88,.03)
seq(At('w13'),At('w15',.1),((48,60,64,67),(41,57,60,65),(43,59,62,65),(48,60,64,67)),(72,None,76,None,79,None,76,None,74,None,77,None,76,None,72,None),.28,.10,.026,.036,.6);[tick(At('w14',.05+.15*j),.05,1100+250*(j%3)) for j in range(9)];x=B_(.5);bell(At('w14',1.2),96,.02);wh(At('w15',.04),.06,.2);[bass(m,At('w15',.62+.13*j),.18) for j,m in enumerate((45,44,43))];thud(At('w15',.62),.10,90)
add(nz(At('w1')-At('d1'),1800,6500),At('d1'),.004);[tone(q,2600+300*(j%3),3300,.07,.012) for j,q in enumerate(np.arange(At('d3'),At('w1'),1.9)) if not At('d10')<q<At('d15')]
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

for k,n,d,g in(('xmas','p1',.05,1.05),('easter','p3',.03,1.05),('press','thumb',.05,1.05),('nocart','p4',.18,1.),('duke','d1',.06,1.05),('post','d2',.02,1.05),('leaves','d3',.05,1.05),('tues','d4',.06,1.05),('bday','d5',.06,1.),('asleep','d6',.06,1.),('wake','d8',.06,1.),('first','d9',.05,1.05),('tree','d10',.05,1.05),('second','d12',.05,1.05),('chases','d12',.05+.83+.12,1.05),('trous','d13',.05,1.05),('slow','d15',.05,1.05),('inn','d16',.06,1.05),('stop','d17',.06,1.05),('out','d18',.06,1.05),('step','d19',.06,1.05),('happy','d20',.42,1.35),('morning','d21',.05,1.05),('hat','d21',1.24+.12,1.05),('never','d22',.06,1.05),('wrap','w1',.04,1.05),('why','w2',.06,1.),('what','w3',.05,1.),('warm','w3',.05+.33+.16,1.),('no','w4',.05,1.),('dont','w4',.05+.40+.24,1.),('bisc','w5',.04,1.05),('cross','w6',.05,1.05),('hear','w8',.08,1.2),('summer','w9',.05,1.05),('dark','w9',.05+.61+.12,1.05),('well','w10',.05,1.05),('sand','w11',.06,1.05),('think','w14',.05,1.05),('socks','w15',.14,1.)):vc(k,At(n,d),g)
Q=sorted(SP,key=lambda q:q[1])
for a,b in zip(Q,Q[1:]):
    if b[1]<a[2]-.03:print('OVERLAP',a,b)
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');dk=1/(1+e*10);m=(vo*1.75+fx*1.5*(.6+.4*dk)+mu*1.35*(.42+.58*dk))[:N];m=np.tanh(m*1.1);k=int(.25*sr);m[-k:]*=np.linspace(1,0,k)**.7;w=wave.open('a_.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m.clip(-1,1)*32000).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','v2_.mp4','-i','a_.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]]);print('secs',round(c,2))
