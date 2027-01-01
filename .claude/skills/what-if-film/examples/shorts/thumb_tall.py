import skia,cv2,numpy as np
im=cv2.resize(cv2.imread('../th2/tall1.png'),(1080,1920),interpolation=cv2.INTER_AREA)
S=skia.Surface(1080,1920);c=S.getCanvas();c.drawImage(skia.Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGBA)),0,0)
P=lambda col,a=1.,w=0,b=0:skia.Paint(AntiAlias=True,Color=skia.Color(*(int(col[i:i+2],16) for i in(0,2,4)),int(255*a)),**(dict(Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join) if w else {}),**(dict(MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,b)) if b else {}))
def word(s,cx,y,z,col,rot=0):
    F=skia.Font(skia.Typeface('Inter',skia.FontStyle(900,5,skia.FontStyle.kUpright_Slant)),z);F.setScaleX(1.04);x=-F.measureText(s)/2;c.save();c.translate(cx,y);c.rotate(rot)
    c.drawString(s,x+6,14,F,P('100828',.5,z*.28,12));c.drawString(s,x,z*.05,F,P('100828',1,z*.27));c.drawString(s,x,0,F,P('100828',1,z*.27));c.drawString(s,x,0,F,P(col,1,z*.05));c.drawString(s,x,0,F,P(col));c.restore()
word('AGE 4',262,388,148,'FFFFFF',-3);word('AGE 10',318,1128,148,'FFE21E',-3)
import sys
if len(sys.argv)>1:word('PART '+sys.argv[1],805,1575,112,'FFFFFF',-3)
o=cv2.cvtColor(S.toarray(colorType=skia.kRGBA_8888_ColorType),cv2.COLOR_RGBA2BGR);cv2.imwrite('/home/user/videos/covers/cover_ninja_film_tall'+('_part_'+sys.argv[1] if len(sys.argv)>1 else '')+'.jpg',o,[1,94])
cv2.imwrite('z.jpg',cv2.resize(o,(405,720),interpolation=cv2.INTER_AREA))
