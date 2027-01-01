"""Sound for the second minute."""
NAME=globals()["NAME"]
import numpy as np,subprocess,wave,re,math,sys
import os,json;TL=json.load(open(f'tl_{NAME}.json'));CUE=TL['CUE'];T0={};c=0.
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
_v={}
def onset_(y,a,lo=0.):   # where a line really starts.  a word like "stairs" has a little silence after its S, so look past gaps
    L=lambda q:np.sqrt((y[max(0,int(q*sr)-400):max(1,int(q*sr))]**2).mean())>.006
    a0=q=a
    while q>max(.02,lo) and a-q<.45 and a0-q<.09:
        if L(q):a0=q-.01
        q-=.01
    return max(a0,lo,0.)
def voice(f,a,e,t,g=1.):
    if f not in _v:_v[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../bld/vo/{f}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    y=_v[f];a0=a
    O_=globals().get('CUE',{}).values();lo=max([q[2] for q in O_ if q[0]==f and q[2]<=a+.02]+[0.])-.02;hi=min([onset_(y,q[1]) for q in O_ if q[0]==f and q[1]>=e-.12 and q[1]>a+.1]+[1e9])-.01
    a0=onset_(y,a,lo)
    e0=min(e,hi)
    while e0<min(len(y)/sr-.02,hi) and e0-e<.22 and np.sqrt((y[int(e0*sr):int(e0*sr)+400]**2).mean())>.006:e0+=.01
    y=y[int(a0*sr):int(e0*sr)].astype(float).copy();k=int(.012*sr);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);w=int(.11*sr);q=np.sqrt(np.convolve(y*y,np.ones(w)/w,'same'))+1e-6;pk=np.percentile(q,92);gg=np.clip(pk/q,1,5)**.6;gg=np.where(q<pk*.04,1.,gg);y*=np.convolve(gg,np.ones(2200)/2200,'same');y*=.13*g/np.sqrt((y[np.abs(y)>.02]**2).mean());add(y,t-(a-a0),1.,vo);SP.append((f,round(t,2),round(t+e0-a,2)))
SP=[]
def vc(k,t,g=1.):f,a,b=CUE[k];voice(f,a,b,t,g)

def say_all(VO):
    for k,n,d,*g in VO:vc(k,At(n,d),g[0] if g else 1.05)
def finish(OUT):
    globals()['OUT']=OUT
    Q=sorted(SP,key=lambda q:q[1])
    for a,b in zip(Q,Q[1:]):
        if b[1]<a[2]-.03:print('OVERLAP',a,b)
    e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');dk=1/(1+e*10);m=(vo*1.75+fx*1.5*(.6+.4*dk)+mu*1.35*(.42+.58*dk))[:N];m=np.tanh(m*1.1);k=int(.25*sr);m[-k:]*=np.linspace(1,0,k)**.7;w=wave.open(f'a_{NAME}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m.clip(-1,1)*29500).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'v_{NAME}.mp4','-i',f'a_{NAME}.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT]);print('secs',round(c,2))
