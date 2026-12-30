import subprocess,sys,numpy as np,timeline as T,os
from PIL import Image,ImageDraw
pre,o=sys.argv[1:3];S=[n for n in T.DUR if n[0] in pre and os.path.exists(f'out/{n}.mp4')];J=[(n,f) for n in S for f in(.08,.36,.64,.93)];c=Image.new('RGB',(8*240,-(-len(J)//8)*135));d=ImageDraw.Draw(c)
for i,(n,f) in enumerate(J):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(T.DUR[n]*f),'-i',f'out/{n}.mp4','-frames:v','1','-vf','scale=240:135','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    if len(b)==240*135*3:c.paste(Image.frombytes('RGB',(240,135),b),(i%8*240,i//8*135));d.text((i%8*240+2,i//8*135+122),n,fill='white')
c.save(o);print(len(S))
