import sys,json,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=1)
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../bld/vo/{f}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);o=[]
    for g in m.transcribe(a,beam_size=3,word_timestamps=True,condition_on_previous_text=False)[0]:o+=[[round(x.start,2),round(x.end,2),x.word.strip()] for x in g.words]
    json.dump(o,open(f'w_{f}.json','w'))
