"""Lays the people over the rooms, adds the push and the sound.  one_end.py plates people OUT"""
import cv2,numpy as np,subprocess,sys,wave,re,math
PD,CD,OUT=sys.argv[1:4];s=open('one.py').read();FPS=25;SH={m[0]:(float(m[1]),m[2],float(m[3]),float(m[4])) for m in re.findall(r"(\w\d)=\(([\d.]+),'(P\d+)',\w\d,([\d.]+),([\d.]+)\)",s)};ORDER=list(SH);T0={};c=0;n_=0
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','v1_.mp4'],stdin=subprocess.PIPE);C={}
for n in ORDER:
    d,P,z0,z1=SH[n];N=round(d*FPS);T0[n]=c;c+=N/FPS
    if P not in C:C[P]=cv2.imread(f'{PD}/{P}.png').astype(np.float32)
    B=C[P];h,w=B.shape[:2]
    for i in range(N):
        q=cv2.imread(f'{CD}/{n}_{i:03d}.png',-1).astype(np.float32);a=q[...,3:]/255;m=q[...,:3]*a+B*(1-a);k=z0+(z1-z0)*i/max(1,N-1);f=1080/h*k;M=np.float32([[f,0,960-w/2*f],[0,f,540-h/2*f]]);p.stdin.write(cv2.warpAffine(m,M,(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255).astype(np.uint8).tobytes());n_+=1
p.stdin.close();p.wait();sr=44100;N=int((c+.02)*sr);fx=np.zeros(N+sr*3);mu=fx.copy();vo=fx.copy();r=np.random.default_rng(4);At=lambda n,d=0.:T0[n]+d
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
# --- music: tiptoe.  stops dead when Mum says his name, comes back with the last joke
b8=.30;CH=((45,57,60,64),(45,57,60,64),(41,57,60,65),(40,56,59,64));ML=(76,None,72,76,75,None,71,None,69,None,72,76,81,80,76,72);stop=At('c2',.30);i=0
while i*b8<c-.2:
    t=i*b8;k=CH[(i//8)%4];on=t<stop-.05 or t>At('c8',1.0)
    if on:
        if i%4==0:bass(k[0],t,.13)
        if i%4==2:[pluck(q,t,.030,.28) for q in k[1:]]
        q=ML[i%16];(pluck(q,t,.040,.5) if q and i%2==0 else 0)
        if i%2:tick(t,.010,5200)
    i+=1
add(nz(c,150,900),0,.006)
wh(At('a1'),.05,.4);[pop(At('a2',d),.05,f) for d,f in((.42,430),(.95,360))];pop(At('a3',.56),.05,420);[wh(At('a4',d),.045,.3,300,3000) for d in(.05,.18,.28)];wh(At('a5',.16),.05,.2);[wh(At('a5',.42+.16*j),.022,.14) for j in range(4)];pop(At('a6',1.17),.06,600);wh(At('a7',1.14),.035,.2)
x=B_(.7);[tone(At('a8',.22+.17*j),330-34*j,310-34*j,.17,.05) for j in range(3)];pop(At('a9',.68),.055,380);[bass(m,At('b1',.05+.0*j),.10) for j,m in enumerate((33,45))];wh(At('b1'),.04,.5,200,1800);boing(At('b2',.18),.035,220,.5)
[ (thud(At('b3',d),.10,150),tick(At('b3',d),.05,1500)) for d in(1.20,1.47,1.75)];laugh(At('b4',.16),.050);boing(At('b5',.07),.08,140,.45);[tick(At('b5',.10+.045*j),.030*math.exp(-j*.14),3800) for j in range(11)]
pop(At('b6',.12),.05,440);wh(At('b6',1.24),.04,.2);[wh(At('b7',.20+.03*j),.05,.22,400+200*j,5000) for j in range(3)];thud(At('b7',.46),.10,80);[tick(At('c1',.05+.052*j),.034,1700+300*(j%2)) for j in range(15)]
wh(At('c2',.12),.05,.25);[tick(At('c3',.08+.06*j),.02,3000) for j in range(4)];x=B_(.10);add(np.sin(2*np.pi*np.cumsum(300+900*x/.10)/sr)*np.sin(np.pi*x/.10),At('c3',.32),.12);wh(At('c3',.32),.09,.34,300,4500);thud(At('c3',.60),.07,130);tick(At('c4',.62),.10,1800);tick(At('c4',.66),.06,1200);wh(At('c5',.10),.03,.2);pop(At('c7',.10),.035,340);pop(At('c8',.76),.045,520);laugh(At('c9',.18),.050);[tick(At('c9',q),.05,900) for q in(.22,.52,.82)]
_v={}
def voice(f,a,e,t,g=1.):
    if f not in _v:_v[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/{f}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    y=_v[f];a0=a
    while a0>.02 and a-a0<.10 and np.sqrt((y[int(a0*sr)-400:int(a0*sr)]**2).mean())>.006:a0-=.01
    e0=e
    while e0<len(y)/sr-.02 and e0-e<.22 and np.sqrt((y[int(e0*sr):int(e0*sr)+400]**2).mean())>.006:e0+=.01
    y=y[int(a0*sr):int(e0*sr)].astype(float).copy();k=int(.012*sr);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);w=int(.11*sr);q=np.sqrt(np.convolve(y*y,np.ones(w)/w,'same'))+1e-6;pk=np.percentile(q,92);gg=np.clip(pk/q,1,5)**.6;gg=np.where(q<pk*.04,1.,gg);y*=np.convolve(gg,np.ones(2200)/2200,'same');y*=.13*g/np.sqrt((y[np.abs(y)>.02]**2).mean());add(y,t-(a-a0),1.,vo);SP.append((f,round(t,2),round(t+e0-a,2)))
SP=[]
voice('nar',.19,3.17,At('a1',.10));voice('nar',3.38,4.73,At('a3',.06));voice('nar',6.30,9.58,At('a4',.05));voice('len',.18,2.41,At('a6',.05));voice('gran',.24,2.15,At('a7',.04));voice('nar',10.64,11.82,At('a9',.05));voice('nar',12.90,14.01,At('b1',.06));voice('nar',15.04,16.33,At('b2',.03));voice('nar',17.28,19.19,At('b3',.03));voice('nar',20.20,20.72,At('b4',.02));voice('nar',21.76,23.20,At('b5',.08));voice('pip',.24,1.80,At('b6',.05));voice('len',3.92,4.95,At('b8',.10));voice('pip',3.44,5.20,At('b9',.04));voice('mum',.20,.96,At('c2',.34));voice('dad10',1.48,2.12,At('c4',.30));voice('mum',2.26,3.82,At('c5',.05));voice('dad10',3.55,4.47,At('c6',.07));voice('mum',4.69,5.58,At('c7',.07));voice('dad10',5.81,6.76,At('c8',.08))
for a,b in zip(sorted(SP,key=lambda q:q[1]),sorted(SP,key=lambda q:q[1])[1:]):
    if b[1]<a[2]-.03:print('OVERLAP',a,b)
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');dk=1/(1+e*10);m=(vo*1.75+fx*1.5*(.6+.4*dk)+mu*1.35*(.42+.58*dk))[:N];m=np.tanh(m*1.1);k=int(.35*sr);m[-k:]*=np.linspace(1,0,k)**.7;w=wave.open('a1_.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m.clip(-1,1)*32000).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','v1_.mp4','-i','a1_.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT]);print('frames',n_,'secs',round(c,2),'shots',len(ORDER))
