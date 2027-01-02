"""Cut the takes into phrases, lift them to TOI's pitch, quicken a touch, and hold the loudness flat the way he does."""
import sys,json,subprocess;sys.path.insert(0,'nv');from vm import *
T=dict(n1=('t1nar',0,4.15),n2=('t1nar',4.18,5.88),n3=('t1nar',5.93,9.42),n4=('t1nar',9.46,15.25),n5=('t1nar',15.30,18.36),n6=('t1nar',18.37,21.80),n7=('t1nar',21.84,26.10),n8=('t1nar',26.12,29.48),n9=('t1nar',29.44,33.73),n10=('t1nar',33.74,36.80),
p1=('t2nar',0,4.20),p2=('t2nar',4.24,8.36),p3=('t2nar',8.37,9.58),p4=('t2nar',9.58,11.44),p5=('t2nar',11.44,13.38),p6=('t2nar',13.38,17.64),p7=('t2nar',17.65,23.24),p8=('t2nar',23.25,26.72),
g1=('t2ger',.18,1.1),g2=('t2ger',1.58,3.1),g3=('t2ger',3.55,5.7),g4=('t2ger',5.85,10.64),i1=('t2ink',0,.95),i2=('t2ink',1.98,3.3),i3=('t2ink',3.82,5.5),i4=('t2ink',5.84,10.2),i5=('t2ink',10.36,11.44))
O={}
for k,(f,a,b) in T.items():
    x=load(f'bld/vo/{f}.mp3',a,b-a);e=np.sqrt(np.convolve(x**2,np.ones(320)/320,'same'));on=np.where(e>.035*np.percentile(e,97))[0];a2=max(a,a+on[0]/SR-(.16 if k in('n7','n9') else .05));b2=min(b,a+on[-1]/SR+.10);P=f0(load(f'bld/vo/{f}.mp3',a2,b2-a2));p=P[(P[:,0]>0)&(P[:,1]>np.percentile(P[:,1],45)),0];m=float(np.median(p));nar=k[0] in'np'
    st=float(np.clip(12*np.log2(188/m),0,5.5)) if nar else 0.;tp=1.19 if nar else 1.06 if k[0]=='g' else 1.0
    af=(f'rubberband=pitch={2**(st/12):.4f}:tempo={tp}:formant=preserved:pitchq=quality:transients=smooth,' if st or tp!=1 else '')+('acompressor=threshold=-22dB:ratio=3.2:attack=6:release=90:makeup=2,equalizer=f=220:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=2.5,' if nar else 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=110,')+'loudnorm=I=-17:TP=-2:LRA=5,aresample=44100'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a2}','-t',f'{b2-a2}','-i',f'bld/vo/{f}.mp3','-af',af,'-ac','1',f'bld/vo/th_{k}.wav']);y=load(f'bld/vo/th_{k}.wav');O[k]=round(len(y)/SR,2);print(k,O[k],'was',round(m),'lift',round(st,1),'now',measure(y)['pitch'] if len(y)>SR else '')
json.dump(O,open('nv/th.json','w'));print('total',round(sum(O.values()),1))
import glob;z=np.concatenate([load(f'bld/vo/th_{k}.wav') for k in O if k[0] in'np']);print('NARRATOR',measure(z),'loud range');print('words a minute',round(155/ (sum(O[k] for k in O if k[0] in 'np')/60)))
