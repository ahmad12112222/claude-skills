"""Sound for the re-timed opening.  The narrator is his own recording: cut into lines, one level, nothing else."""
import json,ast,re,sys,subprocess,numpy as np
sys.argv=[sys.argv[0]]+sys.argv[1:];OUT_=sys.argv[1]
_s=open('donA.py').read();import types
import importlib.util
TL_=json.load(open('donA.json'));L=TL_['L'];K=TL_['K'];VO=TL_['VO'];D=json.load(open('../nv/th.json'));RAWC=json.load(open('../nv/raw.json'))
D.update({k:b-a for k,(f,a,b) in RAWC.items()});json.dump(dict(L=L,VO=VO,CUE={k:(f'th_{k}',0,v) for k,v in D.items()}),open('tl_dn.json','w'));NAME='dn'
SRC=open('ths.py').read();exec(SRC[SRC.index("exec(open('sndkit.py')"):SRC.index("say_all(")]);_At=At
def At(n,d=0.):return T0[n]+d*K.get(n,1.)
exec(SRC[SRC.index("def gasp_("):SRC.index("# the gallery")].replace("G=.42","").strip()) ;G=.42
E_={}
for k,n,o in VO:
    t=T0[n]+o
    if k in RAWC:
        f,a,b=RAWC[k];y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f'../bld/vo/{f}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float).copy();q=int(.02*sr);y[:q]*=np.linspace(0,1,q);y[-q:]*=np.linspace(1,0,q)
        if f not in E_:z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../bld/vo/{f}.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32);E_[f]=.175/np.sqrt((z[np.abs(z)>.02]**2).mean())
        add(y*E_[f],t,1.,vo);SP.append((k,round(t,2),round(t+b-a,2)))
    else:vc(k,t,1.05)
exec(SRC[SRC.index("# the gallery"):SRC.index("finish(sys.argv[1])")])
Q=sorted(SP,key=lambda q:q[1]);[print('OVERLAP',a,b) for a,b in zip(Q,Q[1:]) if b[1]<a[2]-.05]
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');dk=1/(1+e*13);m=(vo*1.75+fx*1.35*(.5+.5*dk)+mu*1.25*(.34+.66*dk))[:N];k=int(.25*sr);m[-k:]*=np.linspace(1,0,k)**.7;m=m*.5
import wave;w=wave.open('a_dn.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m.clip(-1,1)*32767).astype('<i2').tobytes());w.close()
o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','a_dn.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float([l for l in o.split('\n') if l.strip().startswith('I:')][-1].split()[1]);g=-13.5-I;print('secs',round(c,2),'lift',round(g,1))
subprocess.run(['ffmpeg','-v','error','-y']+(['-i','v_dn.mp4'] if len(sys.argv)<3 else [])+['-i','a_dn.wav','-af',f'volume={g}dB,alimiter=limit=0.89:attack=3:release=80:level=false']+(['-c:v','copy'] if len(sys.argv)<3 else [])+['-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT_])
