import sys,json,re,subprocess;from faster_whisper import WhisperModel
m=WhisperModel('base.en',compute_type='int8',cpu_threads=1);L={q[0]:q[2] for q in json.load(open('../film/lines.json'))};import numpy as np;au=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
W=lambda s:re.sub(r"[^a-z0-9 ]",'',s.lower()).split()
for n in sys.argv[1:]:
    T=json.load(open(f'../film/out/{n}/tl.json'))['vo'];h=set(W(' '.join(s.text for s in m.transcribe(au(f'../film/out/{n}/scene.mp4'),beam_size=1)[0])));bad=[]
    tot=ok=0
    for k in T:
        w=W(L[k]);g=sum(x in h for x in w);tot+=len(w);ok+=g
        if g<.6*len(w):bad.append((k,L[k][:50]))
    print(n,round(100*ok/tot),'% of words heard',bad,flush=True)
