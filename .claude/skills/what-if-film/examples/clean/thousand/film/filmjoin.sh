# every scene, one picture, one level
cd /tmp/claude-0/s/438989015424/scratchpad/film;rm -rf J;mkdir -p J;V=/home/user/videos/thousand;i=0;:>J/l.txt
for f in $V/opening_real_narrator.mp4 $V/scene_3_first_day.mp4 $(for n in 04 05 06 07 08 09 10 11 12 13 14 15 16 17;do echo $PWD/out/s$n/scene.mp4;done);do i=$((i+1));n=$(printf %02d $i);echo $f >> J/src.txt;ffmpeg -v error -y -i $f -an -c copy J/$n.mp4;echo "file '$n.mp4'" >> J/l.txt;done
python3 - <<'P'
import subprocess,numpy as np,wave
S=open('J/src.txt').read().split();out=[];T=0;log=[]
def lufs(f):o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-vn','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;return float([l for l in o.split('\n') if l.strip().startswith('I:')][-1].split()[1])
from concurrent.futures import ThreadPoolExecutor as E
with E(4) as p:L=list(p.map(lufs,S))
for i,(f,I) in enumerate(zip(S,L),1):
    n=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f'J/{i:02d}.mp4'],capture_output=True,text=True).stdout);y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','44100','-f','f32le','-'],capture_output=True).stdout,np.float32).copy();N=n*1764;y=np.pad(y,(0,max(0,N-len(y))))[:N];g=10**(np.clip(-14.3-I,-4,4)/20);y=y*g;k=441;y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);out.append(y);log.append((round(T,1),f.split('/')[-2 if 'scene.mp4' in f else -1],I));T+=n/25
m=np.concatenate(out);w=wave.open('J/a.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(44100);w.writeframes((m.clip(-1,1)*32000).astype('<i2').tobytes());w.close();print(log);print('length',round(T,1),int(T//60),round(T%60))
P
ffmpeg -v error -y -f concat -safe 0 -i J/l.txt -i J/a.wav -map 0:v -map 1:a -c:v copy -af alimiter=limit=0.89:attack=3:release=80:level=false -c:a aac -b:a 192k -movflags +faststart J/film.mp4;ls -la J/film.mp4 | awk '{print int($5/1048576)" MB"}';ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 J/film.mp4;rm -f J/[0-9][0-9].mp4
