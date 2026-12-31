"""Sound for the opening.  Every blow lands on its own drawing."""
import re
SHT=[('r1',4.4)]
cs=open('chasesound.py').read();i=cs.index("DU=eval(");j=cs.index("\nh=h.replace");k=cs.index("# --- nobody")
exec(compile(cs[:i]+"DU=dict(SHT);O=[a for a,_ in SHT];T0={};c=0\nfor k in O:T0[k]=c;c+=DU[k]"+cs[j:k],'head','exec'))
from scipy.signal import fftconvolve
def sub(t,g,f0=70,f1=28,d=1.1):b=B(d);add(np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-b*9))/sr)*np.exp(-b*3.4)*np.minimum(1,b*400),t,g)
def blast(t,g,d=1.4,lo=60,hi=5200):b=B(d);add(nm(flt(nz(d)[:len(b)],lo,hi))*np.exp(-b*4.2)*np.minimum(1,b*900),t,g)
def HITB(t,g=1.):   # stone on stone the size of a street
    sub(t,1.5*g);blast(t,.75*g);blast(t,.55*g,2.2,30,420);crack(t,.45*g,40,.3,(700,5200));crack(t+.04,.30*g,60,.7,(300,3000));b=B(.05);add(np.sign(np.sin(2*np.pi*95*b))*np.exp(-b*60),t,.8*g)
def swish(t,d,g,lo=180,hi=5200):whoosh(t,d,g,lo,hi)
def rubble(t,d,g,n_=60):[crack(t+R.uniform(0,d)**1.0,g*R.uniform(.15,.7),int(R.integers(12,46)),.12,(300,3800)) for _ in range(n_//6)];blast(t,g*.4,d,80,1800);[tick(t+R.uniform(.05,d),g*R.uniform(.1,.45)) for _ in range(n_)]
def groan(t,d,g,f=52):b=B(d);add(nm(np.tanh(3*sum(np.sin(2*np.pi*np.cumsum(f*k*(1+.05*np.sin(b*5+k)+.12*b/d))/sr+k)/k for k in(1,2,3,5))))*np.minimum(1,np.minimum(b*4,(d-b)*4)).clip(0)*(.6+.4*np.sin(2*np.pi*13*b)),t,g)
def steps(a,b,rate,g):
    x=a
    while x<b:tick(x,g*1.2);boom(x,g*.8,150,30);crack(x,g*.25,20,.05,(1200,6000));x+=rate

H_=29/30;T1=H_+.22
wind=lambda a,b,g:(bed(a,b,140,900,g,.3,1.1,.35),bed(a,b,1600,5000,g*.35,.35,1.9,.3))
wind(0,END,.05);groan(.05,.85,.20,33);swish(.50,.47,1.6,45,2400);b=B(.45);add(np.sin(2*np.pi*np.cumsum(40+120*(b/.45)**3)/sr)*(b/.45)**2,.52,.35)
HITB(H_,2.3);sub(H_,1.9,58,21,2.4);blast(H_+.02,.8,2.4,40,900);[splash(H_+.04+.06*q,.55) for q in range(5)];rubble(H_+.08,1.6,.45,50);bed(H_+.1,3.2,300,2600,.05,.1,1.4,.3)
[crack(T1+x,g,34,.35,(120,1900)) for x,g in((.0,.7),(.28,.4),(.62,.8),(.95,.55),(1.35,.9),(1.75,.6),(2.2,.8),(2.6,.7),(2.9,.8))];groan(T1+.1,1.5,.26,41);groan(T1+1.2,1.95,.40,29);rubble(T1+.3,1.2,.35,30);rubble(T1+1.1,1.4,.55,40);rubble(T1+2.2,.9,.75,50);sub(T1+2.75,1.3,44,20,1.2)
swish(H_+.10,.5,.45,400,3600);swish(H_+.7,.6,.22,500,3000);swish(3.70,.45,.8,250,5200);boom(3.72,.5,90,9);step(3.38,.25);step(3.46,.2)
mt=np.zeros(N+sr*4)
def madd(x,t,g):p=int(t*sr);mt[p:p+len(x)]+=x*g
saw=lambda f,b:sum(np.sin(2*np.pi*f*k*b+k*.3)/k for k in range(1,14) if f*k<9000)
def strg(t,m,d,g):b=np.arange(int((d+.08)*sr))/sr;x=sum(saw(n(m)*q,b) for q in(.996,1.0,1.005));madd(x*np.minimum(1,b*90)*np.exp(-np.maximum(0,b-d*.55)*22),t,g)
def brass(t,L,d,g):
    b=np.arange(int(d*sr))/sr
    for m in L:x=saw(n(m),b)+saw(n(m)*1.007,b);x=x*(1-np.exp(-b*16));madd(np.tanh(x*.9)*np.minimum(1,b*40)*np.exp(-np.maximum(0,b-d*.4)*4.5)*np.minimum(1,(d-b)*10),t,g)
def kick(t,g):b=np.arange(int(.5*sr))/sr;madd(np.sin(2*np.pi*(44*b+75*(1-np.exp(-b*30))/30))*np.exp(-b*8),t,g)
def tk(t,g,f=78):b=np.arange(int(.7*sr))/sr;madd((np.sin(2*np.pi*(f*b+50*(1-np.exp(-b*24))/24))*np.exp(-b*7)+nm(flt(nz(.7)[:len(b)],180,2400))*np.exp(-b*38)*.5),t,g)
def snr(t,g):b=np.arange(int(.35*sr))/sr;madd(nm(flt(nz(.35)[:len(b)],500,8000))*np.exp(-b*15)+np.sin(2*np.pi*190*b)*np.exp(-b*24)*.7,t,g)
def hat(t,g):b=np.arange(int(.07*sr))/sr;madd(nm(flt(nz(.07)[:len(b)],6000,15000))*np.exp(-b*70),t,g)

brass(H_,(26,38,45),2.9,.10);brass(H_+1.55,(24,36,43),2.4,.075);kick(.15,.35);kick(.50,.45);kick(H_,.8);[tk(H_+.0+z,g,60) for z,g in((0,.7),(1.55,.45),(2.30,.35),(2.75,.5),(2.95,.35),(3.10,.45),(3.25,.6))]
b=np.arange(int(4.4*sr))/sr;[madd(sum(np.sin(2*np.pi*n(m)*q*b) for q in(1,1.004,.5))*np.minimum(1,b*1.5),0,.022) for m in(26,38,45)]
vo=np.zeros(N);mt=mt[:N]+mu[:N]*.5;rr=np.random.default_rng(5);tt=np.arange(int(2.4*sr))/sr;out=[];dry=.34*(fx[:N]*.40+mt*1.25);wet_=.34*(fx[:N]*.40*.30+mt*.35)
for ch in(0,1):ir=rr.normal(size=len(tt))*np.exp(-tt*2.4);ir=flt(ir,80,4200);ir/=np.sqrt((ir**2).sum());out.append(dry+fftconvolve(wet_,ir)[:N])
z=np.stack(out,1);pk=np.abs(z).max(1);w_=int(.004*sr);en=np.maximum.reduceat(pk,np.arange(0,len(pk),w_));en=np.repeat(en,w_)[:len(pk)];g=np.minimum(1,.92/np.maximum(en,1e-6));g=np.minimum(g,np.convolve(np.pad(g,(3000,3000),'edge'),np.ones(6001)/6001,'valid'));z=np.tanh(z*g[:,None]*1.05)/np.tanh(1.05)*.88;k=int(.18*sr);z[-k:]*=np.linspace(1,0,k)[:,None]
import wave;w=wave.open('restyle.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(z,-1,1)*32000).astype('<i2').tobytes());w.close();db=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-6)),1);print('len',N/sr,[db(z[int(a*sr):int((a+.4)*sr)]) for a in np.arange(0,4.2,.4)])
