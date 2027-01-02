"""How a voice sounds, in numbers.  vm.measure(x 16k mono)"""
import numpy as np,subprocess
from scipy.signal import butter,sosfilt,lfilter
SR=16000
def load(f,a=None,d=None):
    c=['ffmpeg','-v','error']+(['-ss',str(a)] if a is not None else [])+['-i',f]+(['-t',str(d)] if d else [])+['-vn','-ac','1','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).copy()
def f0(x):
    y=sosfilt(butter(4,[70,900],'band',fs=SR,output='sos'),x);n,h=640,160;L=[]
    for i in range(0,len(y)-n*2,h):
        w=y[i:i+n*2]*np.hanning(n*2);e=np.sqrt((w**2).mean())
        F=np.fft.rfft(w,4096);r=np.fft.irfft(np.abs(F)**2)[:n];r/=r[0]+1e-9;lo,hi=SR//320,SR//70;k=lo+np.argmax(r[lo:hi]);L.append((SR/k if r[k]>.55 else 0,e,r[k]))
    return np.array(L)
def measure(x):
    P=f0(x);e=P[:,1];on=(P[:,0]>0)&(e>np.percentile(e,35));p=P[on,0];st=12*np.log2(p/np.median(p));st=st[abs(st)<9]
    n=1024;S=[];T=[]
    for i in range(0,len(x)-n,512):
        w=x[i:i+n]*np.hanning(n);S.append(np.abs(np.fft.rfft(w))**2)
    S=np.array(S);en=S.sum(1);S=S[en>np.percentile(en,40)];fr=np.fft.rfftfreq(n,1/SR);m=S.mean(0);b=lambda a,c:10*np.log10(m[(fr>=a)&(fr<c)].sum()/m.sum()+1e-9)
    cen=(S*fr).sum(1)/S.sum(1);r=20*np.log10(np.maximum(e,1e-6));r=r[r>np.percentile(r,40)]
    return dict(pitch=round(float(np.median(p))),p10=round(float(np.percentile(p,10))),p90=round(float(np.percentile(p,90))),wobble_st=round(float(st.std()),2),low=round(b(80,300),1),mid=round(b(300,1500),1),pres=round(b(1500,4500),1),air=round(b(4500,8000),1),bright=round(float(np.median(cen))),loud_sd=round(float(r.std()),1))
