import numpy as np,wave
sr=48000;fps=24;N=int(sr*115/fps);t=np.arange(N)/sr;r=np.random.default_rng(3);o=np.zeros(N)
def lp(x,f):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X/(1+(q/f)**4)**.5,len(x))
def hp(x,f):return x-lp(x,f)
def add(x,at,g=1):
    i=int(at*sr);n=min(len(x),N-i);o[i:i+n]+=x[:n]*g
nz=lambda s:r.normal(size=int(s*sr))
o+=lp(nz(N/sr),130)*1.0*.35
hit=33/fps;T=np.arange(int(hit*sr))/sr;w=lp(nz(hit),420)*(T/hit)**3.2;add(w/np.abs(w).max(),0,.40)   # fist rushing in
T=np.arange(int(.9*sr))/sr;add(np.sin(2*np.pi*(34*T+46*(1-np.exp(-T*14))/14))*np.exp(-T*5.5),hit,.95)
c=nz(.35)*np.exp(-np.arange(int(.35*sr))/sr*26);add(c/np.abs(c).max(),hit,.55)
T=np.arange(int(3.2*sr))/sr;q=lp(nz(3.2),240)*np.exp(-T*1.5)*np.minimum(1,T*18);add(q/np.abs(q).max(),37/fps,.62)      # rumble
q=hp(lp(nz(3.2),2600),500)*np.exp(-T*1.9)*np.minimum(1,T*8);add(q/np.abs(q).max(),38/fps,.20)                       # dust
for i in range(85):   # stones landing
    at=38/fps+.15+r.gamma(2.2,.33);d=.05+.09*r.random();f=r.uniform(90,520);T=np.arange(int(d*3*sr))/sr;k=(np.sin(2*np.pi*f*T)+.7*r.normal(size=len(T)))*np.exp(-T/d*3.2);k=lp(k,f*5)
    if at<N/sr-.05:add(k/np.abs(k).max(),at,r.uniform(.05,.20)*(1.3 if f<200 else .8))
o=np.tanh(o*1.1)*.86;o[-int(.25*sr):]*=np.linspace(1,0,int(.25*sr));wave_=wave.open('smash.wav','wb');wave_.setparams((1,2,sr,0,'NONE',''));wave_.writeframes((o*32000).astype('<i2').tobytes());print(round(np.abs(o).max(),2))
