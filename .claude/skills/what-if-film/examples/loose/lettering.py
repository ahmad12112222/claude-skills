"""Chunky thumbnail lettering.   lettering.py IN OUT '[["HE\\'S",x,y,size,"FFE21A"],...]' rot"""
import sys,json,skia,cv2,numpy as np
def P(c,a=1.,w=0,blur=0,plus=0):
    p=skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*[int(c[i:i+2],16)/255 for i in(0,2,4)],a))
    if w:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    if plus:p.setBlendMode(skia.BlendMode.kPlus)
    return p
def letter(m,L,rot=-4,font='LilitaOne-Regular.ttf',glow='FF3A1A'):
    m=cv2.resize(m,(1920,1080),interpolation=cv2.INTER_AREA);a=np.dstack([m,np.full(m.shape[:2],255,np.uint8)]).copy();c=skia.Canvas(a,colorType=skia.kBGRA_8888_ColorType)
    tf=skia.Typeface.MakeFromFile('/tmp/claude-0/s/438989015424/scratchpad/fonts/'+font);T=[]
    for w,x,y,z,col in L:
        f=skia.Font(tf,z);f.setEdging(skia.Font.Edging.kAntiAlias);f.setSkewX(-.10);T.append((w,x,y,z,col,f))
    c.save();c.rotate(rot)
    for w,x,y,z,col,f in T:c.drawString(w,x,y,f,P(glow,.55,z*.30,z*.12,1))
    for w,x,y,z,col,f in T:
        for d in range(0,int(z*.075),2):c.drawString(w,x+d*.55,y+d,f,P('07040F',1,z*.225))
    for w,x,y,z,col,f in T:
        c.drawString(w,x,y,f,P('FFFFFF' if col!='FFFFFF' else 'FFFFFF',1,z*.075));g=f.getMetrics();top=y-z*.74
        hi=''.join('%02X'%min(255,int(int(col[i:i+2],16)*1.0+38)) for i in(0,2,4));lo=''.join('%02X'%int(int(col[i:i+2],16)*(.78 if col!='FFFFFF' else .86)) for i in(0,2,4))
        p=P(col);C=lambda h:skia.Color(*[int(h[i:i+2],16) for i in(0,2,4)]);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,top),skia.Point(0,y)],[C(hi),C(col),C(lo)],[0,.5,1]));c.drawString(w,x,y,f,p)
    c.restore();return a[...,:3].copy()
if __name__=='__main__':cv2.imwrite(sys.argv[2],letter(cv2.imread(sys.argv[1]),json.loads(sys.argv[3]),float(sys.argv[4])),[1,93])
