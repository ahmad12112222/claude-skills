import numpy as np,wave
sr=44100;n=int(4.5*sr);T=np.arange(n)/sr;r=np.random.default_rng(3);out=np.zeros(n)
def bp(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(F*np.exp(-(np.maximum(0,lo-f)/lo*3)**2-(np.maximum(0,f-hi)/hi*3)**2),len(x))
def add(t,d,fn,g):
    i=int(t*sr);m=min(int(d*sr),n-i);x=np.arange(m)/sr;y=fn(x,m);out[i:i+m]+=g*y/max(1e-9,np.abs(y).max())
nz=lambda m:r.standard_normal(m)
fr=lambda f:(f-1)/24
add(0,4.5,lambda x,m:bp(nz(m),80,500)*(1+.4*np.sin(x*5)),.10)                                   # wind
for f in(9,17,59):add(fr(f),.18,lambda x,m:bp(nz(m),60,400)*np.exp(-x*35)+np.sin(2*np.pi*70*x)*np.exp(-x*30)*2,.32)  # steps
whoosh=lambda c:(lambda x,m:bp(nz(m),c*.6,c*1.6)*np.exp(-((x-x[-1]*.6)/(x[-1]*.2))**2))
add(fr(17),.32,whoosh(700),.42);add(fr(55),.24,whoosh(1300),.55)
add(fr(60),.9,lambda x,m:2.6*np.sin(2*np.pi*(48*x+9*(1-np.exp(-x*22))))*np.exp(-x*6)+bp(nz(m),100,1800)*np.exp(-x*20)*.55,.95)   # hit
add(fr(60),.08,lambda x,m:bp(nz(m),1500,6000)*np.exp(-x*70),.5)
add(fr(64),.8,whoosh(500),.30)
add(fr(87),.5,lambda x,m:np.sin(2*np.pi*(45*x+5*(1-np.exp(-x*25))))*np.exp(-x*9)*2+bp(nz(m),80,700)*np.exp(-x*14)*.5,.6)  # landing
add(fr(88),.65,lambda x,m:bp(nz(m),300,2600)*(1-x/x[-1])**1.5*(1+.3*np.sin(x*90)),.28)            # skid
out=np.tanh(out*1.2)*.85;out[-3000:]*=np.linspace(1,0,3000)
w=wave.open('punch.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((out*32767).astype('<i2').tobytes())
