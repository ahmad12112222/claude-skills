cd /tmp/claude-0/s/438989015424/scratchpad/loose
python3 - <<'P'
import timing as TM,os
L=[];miss=[]
S=sorted(TM.DUR,key=lambda k:TM.START[k]);E=[round(TM.START[k]*30) for k in S]+[round(30.4*30)]
for n,a,b in zip(S,E,E[1:]):
    N=round(TM.DUR[n]*30)
    for i in range(b-a):
        p=f'full/{n}_{min(i,N-1):03d}.jpg'
        if not os.path.exists(p):miss.append(p)
        L.append(f"file '{os.path.abspath(p)}'\nduration {1/30:.6f}")
open('list.txt','w').write('\n'.join(L));print('frames',len(L),'missing',len(miss),miss[:5])
P
ffmpeg -v error -y -r 30 -f concat -safe 0 -i list.txt -i mix.wav -vf "fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 17 -c:a aac -b:a 192k -af loudnorm=I=-15:TP=-1.5 -ar 44100 -movflags +faststart -shortest /home/user/videos/inky_loose_test.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,nb_frames,duration -of csv=p=0 /home/user/videos/inky_loose_test.mp4; ls -la /home/user/videos/inky_loose_test.mp4
