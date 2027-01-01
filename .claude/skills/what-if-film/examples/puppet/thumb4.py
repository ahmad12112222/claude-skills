import sys;src=open('thumb2.py').read().split("\ndef a():")[0];exec(src)
im=cv2.resize(cv2.imread('../th2/ai1.png'),(1920,1080),interpolation=cv2.INTER_AREA).astype(np.float32)
def wd(im,s,cx,y,size,col):
    def f(c):
        F=skia.Font(skia.Typeface('Inter',skia.FontStyle(900,5,skia.FontStyle.kUpright_Slant)),size);F.setScaleX(1.04);w=F.measureText(s);x=cx-w/2
        q=Pt('100828',1,size*.26);q.setStrokeJoin(skia.Paint.kRound_Join);c.drawString(s,x,y,F,q);c.drawString(s,x,y+size*.045,F,q);q=Pt(col,1,size*.05);q.setStrokeJoin(skia.Paint.kRound_Join);c.drawString(s,x,y,F,q);c.drawString(s,x,y,F,Pt(col))
    return over(im,lay(f),sh=(6,12))
im=wd(im,'AGE 4',322,158,140,'FFFFFF');im=wd(im,'AGE 10',1318,158,140,'FFE21E');cv2.imwrite('/home/user/videos/thumbnails/dad_ninja_5_age_4_age_10.jpg',im.clip(0,255).astype(np.uint8),[1,93]);cv2.imwrite('z5.jpg',im.clip(0,255).astype(np.uint8))
