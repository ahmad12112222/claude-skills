# jn.sh sNN : put a scene's shots and its sound together
cd /tmp/claude-0/s/438989015424/scratchpad/pup;n=$1;D=../film/out/$n;python3 - $n <<'P'
import sys,json,glob,os
n=sys.argv[1];D=f'../film/out/{n}';T=json.load(open(D+'/tl.json'));F=[f'{D}/{j:02d}.mp4' for j in range(len(T['shots']))];M=[f for f in F if not os.path.exists(f) or os.path.getsize(f)<2000];print('MISSING',M) if M else 0
open(D+'/l.txt','w').write(''.join(f"file '{os.path.basename(f)}'\n" for f in F))
P
ffmpeg -v error -y -f concat -safe 0 -i $D/l.txt -c copy $D/v.mp4;[ -f $D/mix.wav ] || python3 mixs.py $n
ffmpeg -v error -y -i $D/v.mp4 -i $D/mix.wav -c:v copy -af "volume=6.5dB,alimiter=limit=0.89:attack=3:release=80:level=false" -c:a aac -b:a 192k -shortest -movflags +faststart $D/scene.mp4;python3 -c "
import subprocess,json;T=json.load(open('$D/tl.json'));v=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames,width,height','-of','csv=p=0','$D/v.mp4'],capture_output=True,text=True).stdout.strip();print('$n',v,'want',sum(round(d*25) for _,d,_ in T['shots']))"
