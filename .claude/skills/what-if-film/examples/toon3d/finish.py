"""Puts the people over the plates, adds a slow push, and the sound."""
import cv2,numpy as np,subprocess,sys,wave,os
exec(open('clip.py').read().split("def cam(")[0].replace("exec(open('garden.py').read().split(\"Person((1.20\")[0]) if sys.argv[1]=='plate' else exec(\"from sets import *;import time;t0=time.time()\")","import math;A=lambda *v:np.array(v,float)"))
OUT=sys.argv[1];os.makedirs('fr',exist_ok=True);PUSH=dict(q1=(1.,1.05),q2=(1.045,1.045),q3=(1.,1.06),q4=(1.,1.08),q5=(1.02,1.07),q6=(1.,1.08),q7=(1.0,1.03));T0={};c=0;n_=0
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','v_.mp4'],stdin=subprocess.PIPE)
for n in ORDER:
    N=round(SH[n][0]*FPS);T0[n]=c;c+=N/FPS;B=cv2.imread(f'pl/{n}.png').astype(np.float32);h,w=B.shape[:2]
    for i in range(N):
        f=f'cf/{n}_{i:03d}.png';m=B
        if SH[n][1]:
            q=cv2.imread(f,-1).astype(np.float32);a=q[...,3:]/255;m=q[...,:3]*a+B*(1-a)
        u=i/max(1,N-1);k=PUSH[n][0]+(PUSH[n][1]-PUSH[n][0])*u;s=1080/h*k;M=np.float32([[s,0,960-w/2*s],[0,s,540-h*(.5 if n in('q1','q4','q7') else .47)*s-(0 if n in('q1','q4','q7') else 540*.0-32.4)*0]]);M[1,2]=540-h/2*s
        o=cv2.warpAffine(m,M,(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);p.stdin.write(o.clip(0,255).astype(np.uint8).tobytes());n_+=1
p.stdin.close();p.wait();sr=44100;N=int((c+.02)*sr);fx=np.zeros(N+sr*2);mu=fx.copy();vo=fx.copy();r=np.random.default_rng(4)
def add(x,t,g,b=None):b=fx if b is None else b;i=int(t*sr);x=x[:len(b)-i];b[i:i+len(x)]+=x*g
def nz(d,lo,hi):x=np.fft.rfft(r.normal(size=int(d*sr)));f=np.fft.rfftfreq(int(d*sr),1/sr);x[(f<lo)|(f>hi)]=0;x=np.fft.irfft(x);return x/np.abs(x).max()
B_=lambda d:np.arange(int(d*sr))/sr
add(nz(c,200,1400),0,.010);t=.2   # a quiet garden
while t<c-.4:
    f0=r.uniform(2600,4300)
    for j in range(int(r.integers(2,5))):b=B_(.075);add(np.sin(2*np.pi*np.cumsum(f0*(1+.18*np.sin(b*70+j)))/sr)*np.sin(np.pi*b/.075)**2,t+.10*j,.016)
    t+=r.uniform(.7,1.6)
def pluck(m,t,g,d=.9):b=B_(d);f=440*2**((m-69)/12);add(sum(np.sin(2*np.pi*f*k*b)*np.exp(-b*(5+2.6*k))/k for k in(1,2,3,4))*np.minimum(1,b*400),t,g,mu)
beat=.36;i=0;CH=((48,64,67),(45,60,64),(53,65,69),(55,62,67))
while i*beat<c-.2:
    k=CH[(i//4)%4];pluck(k[0],i*beat,.050) if i%4 in(0,2) else 0;[pluck(q,i*beat,.026,.35) for q in k[1:]] if i%2 else 0;(pluck((76,79,76,74,72,74,76,72)[i%8],i*beat,.030,.6) if i%8 in(0,2,3,5,6) else 0);i+=1
def pop(t,g=.10,f=520):b=B_(.09);add(np.sin(2*np.pi*np.cumsum(f*(1+1.4*b/.09))/sr)*np.sin(np.pi*b/.09),t,g)
def wh(t,g=.05,d=.24):b=B_(d);add(nz(d,500,5200)[:len(b)]*np.sin(np.pi*b/d)**2,t,g)
wh(T0['q1']+.08,.06);wh(T0['q1']+1.44,.045);pop(T0['q2']+.14,.05,420);pop(T0['q2']+.66,.05,360);wh(T0['q3']+1.04,.06);wh(T0['q4']-.06,.06,.3);b=B_(.5);add(np.sin(2*np.pi*2100*b)*np.exp(-b*11)+.5*np.sin(2*np.pi*3170*b)*np.exp(-b*14),T0['q4']+.30,.045);pop(T0['q5']+1.77,.045,300);wh(T0['q6']+.05,.05);b=B_(.12);add(nz(.12,120,900)[:len(b)]*np.exp(-b*34),T0['q6']+.20,.14);pop(T0['q7']+.36,.055,300)
def voice(f,a,e,t):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/{f}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32)[int(a*sr):int(e*sr)].astype(float);k=int(.012*sr);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);x*=.13/np.sqrt((x[np.abs(x)>.02]**2).mean());add(x,t,1.,vo)
voice('dad',.16,2.80,T0['q1']+.12);voice('dad',4.32,6.60,T0['q3']+.06);voice('inku',.10,3.02,T0['q5']+.05);voice('dad',7.98,10.62,T0['q6']+.08)
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');dk=1/(1+e*9);m=(vo*1.7+fx*1.15*(.6+.4*dk)+mu*1.5*(.45+.55*dk))[:N];m=np.tanh(m*1.1);k=int(.3*sr);m[-k:]*=np.linspace(1,0,k)**.7;w=wave.open('a_.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m.clip(-1,1)*32000).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','v_.mp4','-i','a_.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT]);print('frames',n_,'secs',round(c,2))
