"""Before and after."""
import cv2,numpy as np,skia,subprocess
V='/home/user/videos/dad_ninja_full_film_v2_1080p.mp4'
for t,o in((287,'ba_k'),(299,'ba_f')):subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',V,'-frames:v','1',o+'.png'])
r=lambda f:cv2.resize(cv2.imread(f),(1200,675),interpolation=cv2.INTER_AREA);L=[('ba_k.png','mt/s2_042.jpg'),('ba_f.png','mt/s7_010.jpg'),(None,'mt/s3_050.jpg')]
o=np.full((110+3*699,2424,3),(38,20,24),np.uint8)
for i,(a,b) in enumerate(L):
    y=110+i*699
    if a:o[y:y+675,0:1200]=r(a);o[y:y+675,1224:2424]=r(b)
    else:o[y:y+675,0:1200]=r('mf/0447.jpg');o[y:y+675,1224:2424]=r(b)
S=skia.Surface(2424,o.shape[0]);c=S.getCanvas();c.clear(0);F=skia.Typeface('Inter',skia.FontStyle.Bold());f=skia.Font(F,58);w=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF);c.drawString('BEFORE',34,76,f,w);c.drawString('NOW',1258,76,f,skia.Paint(AntiAlias=True,Color=0xFFFFC24A))
y=110+2*699;c.drawRoundRect(skia.Rect(24,y+24,560,y+98),16,16,skia.Paint(AntiAlias=True,Color=0xE0181426));c.drawString('NEW: real-looking things',44,y+74,skia.Font(F,38),skia.Paint(AntiAlias=True,Color=0xFFFFC24A))
m=S.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);a=m[...,3:]/255;o=(o*(1-a)+m[...,:3]*a).astype(np.uint8);cv2.imwrite('/home/user/videos/before_and_after_new_look.jpg',o,[1,92]);cv2.imwrite('z.jpg',cv2.resize(o,(1212,o.shape[0]//2),interpolation=cv2.INTER_AREA))
