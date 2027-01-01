import skia,math
from puppet import *
from puppet import C,mix,V,rot
LN='1E0B5A'
def pp(c,z,col,lw=3.5,sh=1):
    b=z.getBounds();c.drawPath(z,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(b.left(),b.top()),skia.Point(b.right(),b.bottom())],[C(mix(col,'FFFFFF',.25)),C(col),C(mix(col,'14066A',.35))],[0,.5,1])));c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=lw,Color=C(LN),StrokeJoin=skia.Paint.kRound_Join))
def rr(a,b,c_,d,r):z=skia.Path();z.addRoundRect(skia.Rect(a,b,c_,d),r,r);return z
def radio(c,x,y,k,rot_=0):
    c.save();c.translate(x,y);c.rotate(rot_);c.scale(k,k);z=skia.Path();z.addArc(skia.Rect(-38,-62,38,-2),180,180);c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=11,Color=C(LN)));c.drawPath(z,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5,Color=C('D8C9A4')));c.drawLine(44,-30,70,-96,skia.Paint(AntiAlias=True,StrokeWidth=4,Color=C(LN)));pp(c,rr(-62,-34,62,40,12),'3E9A94',4);pp(c,rr(8,-22,50,-4,4),'FFE9B8',3);c.drawLine(24,-22,24,-4,skia.Paint(StrokeWidth=3,Color=C('D8323E')));z=skia.Path();z.addCircle(-26,4,25);pp(c,z,'2A2444',4);[c.drawCircle(-26+9*i,4+9*j,2.2,skia.Paint(AntiAlias=True,Color=C('8A84B0'))) for i in(-1,0,1) for j in(-1,0,1)]
    for q in(18,40):z=skia.Path();z.addCircle(q,16,8);pp(c,z,'F2B93A',3)
    c.restore()
def note(c,x,y,k,col='F2B93A'):c.save();c.translate(x,y);c.scale(k,k);c.rotate(10);z=skia.Path();z.addOval(skia.Rect(-14,-9,10,9));z.addRect(skia.Rect(5,-52,10,0));z.addPoly([skia.Point(10,-52),skia.Point(30,-38),skia.Point(28,-24),skia.Point(10,-36)],True);z=skia.Simplify(z);pp(c,z,col,3);c.restore()
def spoon(c,x,y,k,rot_,egg=1):
    c.save();c.translate(x,y);c.rotate(rot_);c.scale(k,k);pp(c,rr(-6,-4,74,4,4),'C8CCD8',3);z=skia.Path();z.addOval(skia.Rect(66,-12,104,10));pp(c,z,'D8DCE8',3)
    if egg:z=skia.Path();z.addOval(skia.Rect(70,-44,102,0));pp(c,z,'FBF2DC',3)
    c.restore()
def sword(c,x,y,k,rot_):c.save();c.translate(x,y);c.rotate(rot_);c.scale(k,k);z=skia.Path();z.addPoly([skia.Point(*q) for q in((-9,0),(9,0),(9,-190),(0,-214),(-9,-190))],True);pp(c,z,'FFE9A8',4);c.drawLine(0,-8,0,-186,skia.Paint(AntiAlias=True,StrokeWidth=3,Color=C('C98A2E')));pp(c,rr(-36,-4,36,9,5),'F2B93A',4);pp(c,rr(-7,9,7,46,4),'8A2A3A',4);z=skia.Path();z.addCircle(0,52,9);pp(c,z,'D8323E',3);c.restore()
def handpt(P,q):   # where a hand ended up on the page
    o=P.P(V(*q));return o.x(),o.y()
