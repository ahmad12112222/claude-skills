import sys;sys.argv=['x','/tmp/x','1','1']
from cam3 import *
def tex(n,w,h,f):
    S=skia.Surface(w,h);c=S.getCanvas();f(c,w,h);S.makeImageSnapshot().save(f'tex/{n}.png',skia.kPNG)
B=skia.Typeface('DejaVu Sans',skia.FontStyle.Bold())
def txt(c,s,x,y,z,cl,gl=None,mid=1):
    f=skia.Font(B,z);w=f.measureText(s);x=x-w/2*mid
    if gl:c.drawString(s,x,y,f,skia.Paint(Color=skia.Color(*[int(gl[i:i+2],16) for i in(0,2,4)],190),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=z*.16,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,z*.10)))
    c.drawString(s,x,y,f,fillp(cl))
def fig(who,face,K,G_,eye,tgt,lens,w,h):
    a=Actor(who,[(0,K)],[(0,face)],((0,*G_),),lively=0);q=G.draw([a.at(.3)],eye,tgt,lens,rim=.14,shadow=0.);a_=q.copy();return skia.Image.fromarray(cv2.cvtColor(a_,cv2.COLOR_RGBA2BGRA),skia.kBGRA_8888_ColorType)
br=fig('brock10','smirk',D(turn=8,lx=-.12,ly=-.30,lz=.34,rx=.12,ry=-.30,rz=.30,bend=-3),('fist','fist'),(0,-3.4,1.62),(0,0,1.62),42,1920,1080)
def bill(c,w,h):
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,h)],[skia.Color(90,40,190),skia.Color(230,60,120)])))
    for i in range(18):a=i*.349;c.drawPath(poly([(w*.30,h*.5),(w*.30+3000*math.cos(a),h*.5+3000*math.sin(a)),(w*.30+3000*math.cos(a+.17),h*.5+3000*math.sin(a+.17))]),fillp('FFFFFF',.10))
    c.drawImageRect(br,skia.Rect(420,0,1500,1080),skia.Rect(-60,0,-60+h*1.0,h),skia.SamplingOptions(skia.FilterMode.kLinear))
    txt(c,'BROCK',w*.71,h*.36,h*.25,'FFFFFF','3A1060');txt(c,'MADDOX',w*.71,h*.61,h*.20,'FFD75A','3A1060');txt(c,'UNDEFEATED',w*.71,h*.82,h*.115,'FFFFFF','3A1060')
tex('billA',1600,900,bill)
def b2(c,w,h):c.drawPaint(fillp('12A0A8'));[c.drawCircle(w*x,h*y,h*r,fillp('FFFFFF',.14)) for x,y,r in((.1,.2,.2),(.9,.8,.3),(.8,.15,.1))];txt(c,'INK POP',w/2,h*.55,h*.34,'FFFFFF','0A4060');txt(c,'NOW EVEN BLACKER',w/2,h*.80,h*.12,'FFE66A')
tex('billB',1600,900,b2)
for i,(s,cl,bg) in enumerate((('HOTEL','FF5A9A','2A1038'),('NOODLES','FFC24A','381410'),('CINEMA','5AE0FF','0E1E48'),('ARCADE','8AFF9A','10302E'))):
    def v(c,w,h,s=s,cl=cl,bg=bg):
        c.drawPaint(fillp(bg));c.drawRoundRect(skia.Rect(14,14,w-14,h-14),30,30,strk(cl,10));m=len(s);z=min(w*.72,(h-90)/m)
        for j,q in enumerate(s):txt(c,q,w/2,60+z*(j+.80),z*.95,'FFFFFF' if 0 else cl,cl)
    tex(f'neon{i}',260,1300,v)
