import numpy as np,wave,subprocess
from intro_timing import *
sr=48000;fps=24;N=int(sr*END/fps);r=np.random.default_rng(3);fx=np.zeros(N);t=np.arange(N)/sr
def flt(x,lo=None,hi=None):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/sr);G=np.ones_like(q)
    if hi:G/=(1+(q/hi)**4)**.5
    if lo:G*=(q/lo)**2/(1+(q/lo)**4)**.5
    return np.fft.irfft(X*G,len(x))
nm=lambda x:x/np.abs(x).max();nz=lambda s:r.normal(size=int(s*sr));T=lambda s:np.arange(int(s*sr))/sr
def add(x,at,g=1,b=None):
    b=fx if b is None else b;i=int(at*sr);n=min(len(x),N-i)
    if n>0:b[i:i+n]+=x[:n]*g
hit=HIT/fps;w=hit-.09
add(nm(flt(nz(N/sr),60,500))*(.7+.3*np.sin(t*.9)),0,.10)                    # night wind
a=T(w);jet=nm(flt(nz(w),70,900))*(.45+.25*np.sin(a*7.3)*np.sin(a*2.1));env=np.where(a<S2/fps,.75,.16+.9*np.clip((a-S2/fps)/(w-S2/fps),0,1)**3.5);add(jet*env*np.minimum(1,a*5),0,.42)
wh=np.sin(2*np.pi*np.cumsum(420+1500*np.clip((a-4.4)/(w-4.4),0,1)**2)/sr)*np.clip((a-4.4)/(w-4.4),0,1)**2;add(wh,0,.07)
for c in(D2/fps,S2/fps):b=T(.5);add(nm(flt(nz(.5),200,2200))*np.sin(np.pi*np.minimum(1,b/.5))**2,c-.25,.20)
def boom(at,g,f=38):
    b=T(1.4);add(np.sin(2*np.pi*(f*b+70*(1-np.exp(-b*16))/16))*np.exp(-b*3.6),at,g);c=nz(.4)*np.exp(-T(.4)*22);add(nm(c),at,g*.55)
boom(hit,.95)
b=T(2.6);cl=sum(np.sin(2*np.pi*f*b+i)*np.exp(-b*d)/(i+1.5) for i,(f,d) in enumerate(((212,2.2),(487,2.8),(731,3.4),(1190,4.4),(1873,6),(2760,8))));add(nm(cl),hit,.34)   # steel on something harder
boom(S5/fps,.75,32);b=T(3.2);add(nm(flt(nz(3.2),30,260)*np.exp(-b*1.2)*np.minimum(1,b*18)),S5/fps,.62);add(nm(flt(nz(3.2),500,3000)*np.exp(-b*1.5)*np.minimum(1,b*8)),S5/fps,.20)
for i in range(70):
    at=S5/fps+.25+r.gamma(2.2,.34);d=.05+.09*r.random();f=r.uniform(90,520);b=T(d*3);add(nm(flt((np.sin(2*np.pi*f*b)+.7*r.normal(size=len(b)))*np.exp(-b/d*3.2),None,f*5)),at,r.uniform(.05,.17))
for k in range(4):   # heartbeat while nothing moves
    for o,g in((0,.42),(.20,.28)):b=T(.3);add(np.sin(2*np.pi*(46*b+6*(1-np.exp(-b*30))/30))*np.exp(-b*13),S6/fps+.15+k*.95+o,g)
b=T(.35);add(np.sin(2*np.pi*(900*b+2600*b*b))*np.exp(-b*17),S7/fps+1.55,.12)   # the drop
bk=(S8+11)/fps
b=T(.25);add(nm(nz(.25)*np.exp(-b*30)),bk,.40)
for i in range(46):
    at=bk+abs(r.normal(.35 if i>14 else .05,.28));f=r.uniform(700,3400);b=T(.22);add((np.sin(2*np.pi*f*b)+.5*np.sin(2*np.pi*f*2.41*b))*np.exp(-b*r.uniform(18,45)),at,r.uniform(.02,.075))
for q in(26,27,30,31,33):b=T(.05);add(np.sign(np.sin(2*np.pi*118*b))*flt(nz(.05),800),(S8+q)/fps,.05)
b=T(1.1);add(np.sin(2*np.pi*np.cumsum(520*np.exp(-b*1.5)+60)/sr)*np.exp(-b*2.2),(S8+34)/fps,.10)
# low uneasy pad, climbs into the hit, drops out, returns under the face
m=np.zeros(N)
for f,g in((55,.5),(82.4,.3),(110.4,.22),(130.8,.16),(164.6,.08)):m+=g*np.sin(2*np.pi*f*t+.6*np.sin(t*.7+f))*(1+.25*np.sin(2*np.pi*(.17+f/900)*t))
p=np.interp(t,[0,.5,hit-.4,hit-.09,hit,S6/fps,S7/fps,END/fps-.6,END/fps],[0,.5,1,.9,0,.25,.75,.95,0]);m=nm(m)*p
pulse=sum((np.abs(t-(k*.5))<.0) for k in range(1)) if 0 else 0
for k in range(int(hit/.5)):b=T(.35);add(np.sin(2*np.pi*58*b)*np.exp(-b*12),k*.5,.10+.16*k/12)
raw=subprocess.run(['ffmpeg','-v','error','-i','vo.mp3','-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout;v=np.frombuffer(raw,np.float32);vo=np.zeros(N)
def clip(a,b,at):
    x=v[int(a*sr):int(b*sr)].copy();k=int(.02*sr);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);add(x,at,1,vo);print('voice',round(at,2),'->',round(at+b-a,2))
clip(0,5.90,.02);clip(6.74,8.98,8.56);clip(9.78,11.52,10.72);clip(12.16,14.99,13.05)
vo=nm(vo);e=flt(np.abs(vo),None,6);duck=1-.55*np.clip(e/.10,0,1);o=vo*.80+fx*(.55+.45*duck)*.80+m*.20*duck
o=np.tanh(o*1.05)*.90;k=int(.3*sr);o[-k:]*=np.linspace(1,0,k)
f=wave.open('a.wav','wb');f.setparams((1,2,sr,0,'NONE',''));f.writeframes((o*32000).astype('<i2').tobytes());print('peak',np.abs(o).max(),'len',N/sr)
for a,b in((0,5.9),(5.96,6.6),(6.7,8.4),(8.5,10.4),(10.7,12.8),(13,16)):print(a,b,'rms',round(float(np.sqrt((o[int(a*sr):int(b*sr)]**2).mean())),3))
