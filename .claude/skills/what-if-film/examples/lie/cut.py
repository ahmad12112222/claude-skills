"""Joins the shots, adds the sound and checks the result."""
import subprocess,sys,timeline as T
O=sys.argv[1];open('cut.txt','w').write('\n'.join(f"file 'out/{n}.mp4'" for n in T.DUR))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','cut.txt','-i','mix.wav','-map','0:v','-map','1:a','-af','loudnorm=I=-15:TP=-3:LRA=11,alimiter=limit=0.75:level=false','-ar','48000','-c:v','libx264','-preset','medium','-crf',sys.argv[2],'-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',O],check=True)
