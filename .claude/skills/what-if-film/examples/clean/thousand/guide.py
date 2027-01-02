"""Stand-in voices for a part, made here for free.  Same levelling as the real ones, so the real ones drop straight in."""
import sys,json,subprocess,numpy as np;sys.path.insert(0,'nv');from vm import *
from scipy.io import wavfile;from kokoro_onnx import Kokoro
K=Kokoro('kk/m.onnx','kk/v.npz')
WHO=dict(N=('am_fenrir',1.16,172,'en-us'),I=('am_liam',1.02,150,'en-us'),T=('bf_lily',1.06,262,'en-gb'),O=('bm_fable',1.12,176,'en-gb'),S=('bf_isabella',1.02,0,'en-gb'))
L=[('q1','N',"Monday. Hobbleton School."),('q2','N',"Founded fifteen sixty-three."),('q3','N',"By the front door, there's the first stone they ever laid."),('q4','N',"And in the stone, there's a handprint."),
('q5','T',"It's the founder's! Nobody knows who he was."),('q6','T',"Everyone tries it on their first day, for luck."),('q7','N',"Twenty-six people put their hand in it."),('q8','N',"Too big."),('q9','N',"Too small."),('q10','N',"Too sticky."),
('q11','T',"Look. He had a bent little finger."),('q12','N',"You put your hand in your pocket."),('q13','I',"I'm all right for luck, thanks."),('q14','N',"First problem. They want your date of birth."),('q15','N',"You've practised this. You've practised it all week."),
('q16','I',"The fourth of May... ten."),('q17','S',"Two thousand and ten?"),('q18','I',"Yes. That one."),('q19','S',"Any allergies?"),('q20','I',"Arrows."),('q21','S',"I'll put nuts."),('q22','N',"Second problem. The form says: previous school."),('q23','N',"You write, it burned down."),
('q24','S',"Oh, how awful! When?"),('q25','I',"Twice."),('q26','N',"Third problem. Lunch."),('q27','N',"You've got four pounds twenty, and it's all from before the war."),('q28','N',"Which war, you're not sure."),('q29','O',"What's that? Is that a pirate coin?"),('q30','N',"And before you can answer, he's paid for both of you."),
('q31','O',"You can get me tomorrow. I'm Oz! Do you like chips?"),('q32','N',"You were there when potatoes arrived. You cried."),('q33','I',"They're all right."),('q34','N',"And just like that, you've been at school for four hours, and you've got a friend."),('q35','N',"Then you look up."),
('q36','N',"And the dinner lady's stopped, with the spoon in the air."),('q37','N',"She's looking at you like she's seen a ghost."),('q38','N',"Her badge says Mrs Bell."),('q39','N',"And your stomach drops. Because in nineteen fifty-six, it said Dot.")]
J=int(sys.argv[1]);O={};TMP=f'kk/x{J}.wav'
for k,w,t in L[J::2]:
    if len(sys.argv)<3 and __import__('os').path.exists(f'nv/g_{k}.ok'):continue
    v,sp,tp,lang=WHO[w];x,sr=K.create(t,voice=v,speed=sp,lang=lang,sentence_pause=.16,clause_pause=.06);wavfile.write(TMP,sr,(np.clip(x,-1,1)*30000).astype('int16'));y=load(TMP);P=f0(y);p=P[(P[:,0]>0)&(P[:,1]>np.percentile(P[:,1],45)),0];m=float(np.median(p)) if len(p) else 150.;st=float(np.clip(12*np.log2(tp/m),-1,4.5)) if tp else 0.
    af=(f'rubberband=pitch={2**(st/12):.4f}:formant=preserved:pitchq=quality:transients=smooth,' if abs(st)>.2 else '')+'acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=2,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1:g=2,loudnorm=I=-17:TP=-2:LRA=5,aresample=44100'
    subprocess.run(['ffmpeg','-v','error','-y','-i',TMP,'-af',af,'-ac','1',f'bld/vo/th_{k}.wav']);subprocess.run(['ffmpeg','-v','error','-y','-i',f'bld/vo/th_{k}.wav','-b:a','256k',f'bld/vo/th_{k}.mp3']);O[k]=round(len(load(f'bld/vo/th_{k}.wav'))/SR,2);open(f'nv/g_{k}.ok','w').write(str(O[k]))
print('VOICES',J,len(O),flush=True)
