"""Stand-in voices, only so the pictures have something to be in time with.   temp.py part parts"""
import sys,json,subprocess,os,numpy as np;from scipy.io import wavfile;from kokoro_onnx import Kokoro
K=Kokoro('kk/m.onnx','kk/v.npz');g=K.get_voice_style;V=dict(N=(g('am_santa')*.5+g('am_fenrir')*.5,1.10),I=('am_liam',1.0),T=('bf_lily',1.05),O=('bm_fable',1.1),R=('bm_daniel',1.05),F=('bm_george',1.02),G=('bm_lewis',.95),B=('bf_isabella',.92),C=('bf_emma',1.0),P=('am_puck',1.1))
L=json.load(open('film/lines.json'));a,b=int(sys.argv[1]),int(sys.argv[2])
for k,w,t in L[a::b]:
    o=f'film/vo/{k}.wav'
    if os.path.exists(o):continue
    v,sp=V[w];x,sr=K.create(t,voice=v,speed=sp,lang='en-us' if w in 'NIP' else 'en-gb',sentence_pause=.24,clause_pause=.08);e=np.abs(x);on=np.where(e>.012*e.max())[0];x=x[max(0,on[0]-500):on[-1]+1600];x=x/np.abs(x).max()*.85;wavfile.write('film/vo/_'+k+'.wav',sr,(x*32000).astype('int16'));subprocess.run(['ffmpeg','-v','error','-y','-i','film/vo/_'+k+'.wav','-af','loudnorm=I=-17:TP=-2:LRA=6,aresample=44100','-ac','1',o]);os.remove('film/vo/_'+k+'.wav')
print('TEMPDONE',a,flush=True)
