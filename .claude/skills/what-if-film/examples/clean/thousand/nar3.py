"""Narrator lines again, unhurried: each one may use all the room before the next line."""
import re,ast;s=open('nv/nar2.py').read();exec(s[:s.index("def mk(")])
O=ast.literal_eval(re.search(r'^ORDER=(\[.*\])$',open('pup/thC.py').read(),re.M)[1]);VO=ast.literal_eval(re.search(r'^VO=(\[.*\])$',open('pup/thC.py').read(),re.M)[1]);A={};q=0
for n,d in O:A[n]=q;q+=d
P=[(k,A[n]+o) for k,n,o in VO];AV={P[i][0]:(P[i+1][1] if i+1<len(P) else q-.5)-P[i][1]-.07 for i in range(len(P))}
TX=dict(L,q2="Founded, fifteen sixty-three.",q22="Second problem. The form says, previous school.",q23="You write: it burned down.",q38="Her badge says: Mrs. Bell.",q39="And your stomach drops. Because in nineteen fifty-six, it said, Dot.")
def mk(t,sp):
    x,sr=K.create(t,voice=ST,speed=sp,lang='en-us',sentence_pause=.18,clause_pause=.05,trim=False);e=np.sqrt(np.convolve(x**2,np.ones(240)/240,'same'));on=np.where(e>.006*e.max())[0];return x[max(0,on[0]-1400):on[-1]+1800],sr
for k in [k for k in AV if k in L][a::b]:
    av=AV[k];sp=1.14;x,sr=mk(TX[k],sp);d=len(x)/sr
    if d>av:sp=min(1.34,sp*d/av*1.01);x,sr=mk(TX[k],sp);d=len(x)/sr
    te=max(1.,d/av);f=f'nv/n2/{k}.raw.wav';wavfile.write(f,sr,(np.clip(x/np.abs(x).max()*.9,-1,1)*32000).astype('int16'))
    af=f'rubberband=pitch=1.085:tempo={te:.3f}:formant=preserved:pitchq=quality:transients=smooth,acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=2,equalizer=f=4200:t=q:w=1.2:g=2.5,highshelf=f=7500:g=4,loudnorm=I=-17:TP=-2:LRA=5,aresample=44100'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',af,'-ac','1',f'bld/vo/th_{k}.wav']);subprocess.run(['ffmpeg','-v','error','-y','-i',f'bld/vo/th_{k}.wav','-b:a','256k',f'bld/vo/th_{k}.mp3']);n=len(load(f'bld/vo/th_{k}.wav'))/SR;open(f'nv/n2/{k}.len','w').write(str(round(min(n,av+.03),2)));print(k,'room',round(av,2),'is',round(n,2),'speed',round(sp,2),round(te,2),flush=True)
print('N3DONE',flush=True)
