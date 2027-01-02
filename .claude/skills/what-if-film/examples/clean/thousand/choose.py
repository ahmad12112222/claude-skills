"""Four narrators say the same thing, one after another, with a big letter on screen."""
import sys,subprocess,numpy as np;sys.path.insert(0,'nv');from vm import *
from scipy.io import wavfile;from kokoro_onnx import Kokoro
import skia,cv2
K=Kokoro('kk/m.onnx','kk/v.npz');g=K.get_voice_style;V=[('A','In the video now',g('am_santa')*.5+g('am_fenrir')*.5,1.085),('B','Calm and steady',g('am_eric'),1.06),('C','Deeper',g('am_michael'),1.04),('D','British',g('bm_fable')*.6+g('bm_lewis')*.4,1.04)]
T="Your first school got Vikings. Your second one got the plague. Your third one was going really well, and then somebody invented France."
Y=[];S=[];t=0
for a,n,s,p in V:
    x,sr=K.create(T,voice=s,speed=1.16,lang='en-gb' if a=='D' else 'en-us',sentence_pause=.20,clause_pause=.06);wavfile.write('kk/c.wav',sr,(np.clip(x/np.abs(x).max()*.9,-1,1)*32000).astype('int16'));subprocess.run(['ffmpeg','-v','error','-y','-i','kk/c.wav','-af',f'rubberband=pitch={p}:formant=preserved:pitchq=quality,acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=2,loudnorm=I=-16:TP=-2:LRA=5,aresample=44100','-ac','1','kk/c2.wav']);sr2,y=wavfile.read('kk/c2.wav');y=np.concatenate([np.zeros(18000,np.int16),y,np.zeros(22000,np.int16)]);Y.append(y);S.append(len(y)/44100);print(a,round(S[-1],2),flush=True)
wavfile.write('kk/all.wav',44100,np.concatenate(Y));B=[skia.Color(*c) for c in((232,72,72),(47,143,134),(74,110,190),(224,165,38))]
for i,(a,n,_,_) in enumerate(V):
    s=skia.Surface(1920,1080);c=s.getCanvas();m=skia.Image.open(f'rv/{"b1 b2 b3 b1".split()[i]}.png');c.drawImageRect(m,skia.Rect(0,0,1920,1080),skia.SamplingOptions(skia.FilterMode.kLinear));c.drawRect(skia.Rect(0,0,1920,1080),skia.Paint(Color=skia.Color(25,10,50,120)));P=skia.Paint(AntiAlias=True,Color=B[i]);c.drawRoundRect(skia.Rect(710,210,1210,710),70,70,P);P=skia.Paint(AntiAlias=True,Color=skia.ColorWHITE);f=lambda z:skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),z);c.drawString(a,960-f(380).measureText(a)/2,598,f(380),P);c.drawString(n,960-f(84).measureText(n)/2,850,f(84),P);s.makeImageSnapshot().save(f'kk/c{i}.png',skia.kPNG)
open('kk/c.txt','w').write(''.join(f"file 'c{i}.png'\nduration {S[i]:.3f}\n" for i in range(4))+"file 'c3.png'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','kk/c.txt','-i','kk/all.wav','-vf','fps=25,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','/home/user/videos/thousand/narrator_choices.mp4']);print('CHOICES',round(sum(S),1))
