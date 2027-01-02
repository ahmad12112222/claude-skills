"""The new narrator: a blend of two free voices, close to TOI's tone.  Every line is made to fit the time the old one took.   nar2.py part parts"""
import sys,json,subprocess,os,numpy as np;sys.path.insert(0,'nv');from vm import *
from scipy.io import wavfile;from kokoro_onnx import Kokoro
K=Kokoro('kk/m.onnx','kk/v.npz');ST=K.get_voice_style('am_santa')*.5+K.get_voice_style('am_fenrir')*.5
L=dict(n1="You're on a school trip, and somebody's just pushed you into a vase.",n2="You know. You made it.",n3="You catch it with one hand, you put it back, and you say sorry.",n4="And that would be the end of it. Except now the whole class is looking at the painting behind you.",n5="Boy With Pear. Sixteen forty-two.",n6="Same face. Same hair. Same pear.",n7="Twenty-six people look at the painting. Then they look at you.",n8="You take a bite. You have a good long think.",n9="Because there's one thing nobody in this room can ever find out.",n10="You look sixteen. You're one thousand and three.",
p1="Three weeks earlier. You're at home, and you're packing a school bag.",p2="That's Gerald. He's four hundred and twelve. He's the baby.",p3="Which is true.",p4="Your first school got Vikings.",p5="Your second one got the plague.",p6="Your third one was going really well, and then somebody invented France.",p7="Gerald's got a point. You can do about four years anywhere. Then people start to notice.",p8="You shake on it. It takes a while. He's a tortoise.")
import re,ast
g=open('nv/guide.py').read();L.update({k:t for k,w,t in ast.literal_eval('['+g[g.index("L=[")+3:g.index("\nO={}") if "\nO={}" in g else g.index("\nJ=")].rstrip().rstrip(']')+']') if w=='N'})
T=json.load(open('nv/th.json'));a,b=int(sys.argv[1]),int(sys.argv[2])
def mk(t,sp):
    x,sr=K.create(t,voice=ST,speed=sp,lang='en-us',sentence_pause=.20 if 1 else 0,clause_pause=.06);e=np.abs(x);on=np.where(e>.012*e.max())[0];return x[max(0,on[0]-600):on[-1]+1800],sr
for k in list(L)[a::b]:
    if os.path.exists(f'nv/n2/{k}.json'):continue
    tg=T[k];sp=1.16;x,sr=mk(L[k],sp);d=len(x)/sr;sp=float(np.clip(sp*d/tg,.98,1.42));x,sr=mk(L[k],sp);d=len(x)/sr;te=max(1.,min(1.15,d/tg));f=f'nv/n2/{k}.raw.wav';wavfile.write(f,sr,(np.clip(x/np.abs(x).max()*.9,-1,1)*32000).astype('int16'))
    af=f'rubberband=pitch=1.085:tempo={te:.3f}:formant=preserved:pitchq=quality:transients=smooth,acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=2,equalizer=f=4200:t=q:w=1.2:g=2.5,highshelf=f=7500:g=4,loudnorm=I=-17:TP=-2:LRA=5,aresample=44100'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',af,'-ac','1',f'nv/n2/{k}.wav']);n=len(load(f'nv/n2/{k}.wav'))/SR;json.dump([tg,round(n,2),round(sp,2),round(te,3)],open(f'nv/n2/{k}.json','w'));print(k,tg,round(n,2),round(sp,2),flush=True)
print('N2DONE',a,flush=True)
