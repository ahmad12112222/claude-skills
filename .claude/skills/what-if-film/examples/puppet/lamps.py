"""Sound for the lamp test."""
import numpy as np,subprocess,wave,re,math,sys
SH=[float(q) for q in re.findall(r"\(s\d+,([\d.]+),'P",open('lamp.py').read())];N_=[round(d*25)/25 for d in SH];T0=np.r_[0,np.cumsum(N_)];c=float(T0[-1]);At=lambda n,d=0.:float(T0[n-1])+d
sr=44100;N=int((c+.02)*sr);fx=np.zeros(N+sr*3);mu=fx.copy();vo=fx.copy();r=np.random.default_rng(4);
def add(x,t,g,b=None):
    b=fx if b is None else b;i=max(0,int(t*sr));x=x[:len(b)-i];b[i:i+len(x)]+=x*g
def nz(d,lo,hi):x=np.fft.rfft(r.normal(size=int(d*sr)));f=np.fft.rfftfreq(int(d*sr),1/sr);x[(f<lo)|(f>hi)]=0;x=np.fft.irfft(x);return x/np.abs(x).max()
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

b8=.30;CH=((45,57,60,64),(45,57,60,64),(41,57,60,65),(40,56,59,64));ML=(76,None,72,76,75,None,71,None,69,None,72,76,81,80,76,72);i=0
while i*b8<c-.2:
    t=i*b8;k=CH[(i//8)%4]
    if t<At(1,1.66) or t>At(9,.95):
        if i%4==0:bass(k[0],t,.13)
        if i%4==2:[pluck(q,t,.030,.28) for q in k[1:]]
        q=ML[i%16];(pluck(q,t,.040,.5) if q and i%2==0 else 0)
    i+=1
add(nz(c,150,900),0,.006)
[ (thud(At(1,.12+.25*j),.05,170),tick(At(1,.12+.25*j),.020,1300)) for j in range(6)];[bass(m,At(1,1.66),.10) for m in(33,)];pop(At(1,2.04),.07,360);wh(At(2,.08),.05,.2);tick(At(2,.32),.05,900);[tick(At(3,.12+.045*j),.034,1700+300*(j%2)) for j in range(22)]
[tick(At(4,.05*j),.03,3000) for j in range(4)];x=B_(.10);add(np.sin(2*np.pi*np.cumsum(300+900*x/.10)/sr)*np.sin(np.pi*x/.10),At(4,.24),.13);wh(At(4,.24),.10,.34,300,4500);thud(At(4,.74),.09,120);wh(At(4,.60),.05,.2);pop(At(4,.36),.05,700);[tick(At(5,.42+.05*j),.07,2400-600*j) for j in(0,1)];wh(At(6,.06),.04,.2);pop(At(7,.12),.04,420);wh(At(8,.05),.06,.22);pop(At(9,.12),.05,520);boing(At(9,.76),.03,240,.4);thud(At(10,.18),.10,200);tick(At(10,.18),.08,1200);pop(At(10,.62),.05,330);pop(At(10,.95),.04,250)
_v={}
def voice(f,a,e,t,g=1.):
    if f not in _v:_v[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../bld/vo/{f}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    y=_v[f];a0=a
    while a0>.02 and a-a0<.10 and np.sqrt((y[int(a0*sr)-400:int(a0*sr)]**2).mean())>.006:a0-=.01
    e0=e
    while e0<len(y)/sr-.02 and e0-e<.22 and np.sqrt((y[int(e0*sr):int(e0*sr)+400]**2).mean())>.006:e0+=.01
    y=y[int(a0*sr):int(e0*sr)].astype(float).copy();k=int(.012*sr);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);w=int(.11*sr);q=np.sqrt(np.convolve(y*y,np.ones(w)/w,'same'))+1e-6;pk=np.percentile(q,92);gg=np.clip(pk/q,1,5)**.6;gg=np.where(q<pk*.04,1.,gg);y*=np.convolve(gg,np.ones(2200)/2200,'same');y*=.13*g/np.sqrt((y[np.abs(y)>.02]**2).mean());add(y,t-(a-a0),1.,vo);SP.append((f,round(t,2),round(t+e0-a,2)))
SP=[]
voice('mum',.20,.96,At(2,.34));voice('dad10',1.48,2.12,At(5,.30),1.6);voice('mum',2.26,3.82,At(6,.05));voice('dad10',3.55,4.47,At(7,.07));voice('mum',4.69,5.58,At(8,.07));voice('dad10',5.81,6.76,At(9,.08))
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');dk=1/(1+e*10);m=(vo*1.75+fx*1.5*(.6+.4*dk)+mu*1.35*(.42+.58*dk))[:N];m=np.tanh(m*1.1);k=int(.25*sr);m[-k:]*=np.linspace(1,0,k)**.7;w=wave.open('a_.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m.clip(-1,1)*32000).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','v_.mp4','-i','a_.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]]);print('secs',round(c,2))
