"""The faces the Mayor took, as loose paper masks, and the smile that comes off him."""
import cv2,numpy as np,skia
from worlds_part4 import *
def save(S,n):
    a=S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType) if 0 else np.array(S.makeImageSnapshot().convert(colorType=skia.kBGRA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType));cv2.imwrite(f'tex/{n}.webp',a,[cv2.IMWRITE_WEBP_QUALITY,92])
im=cv2.imread('tex/mayorface.png',-1);x0,y0,x1,y1=276,196,566,520;q=im[y0:y1,x0:x1].copy();k=2
S=skia.Surface((x1-x0)*k,(y1-y0)*k);c=S.getCanvas();c.clear(skia.ColorTRANSPARENT);c.scale(k,k)
import math;o=spline([(145+121*math.copysign(abs(math.cos(q))**.86,math.cos(q))*(1 if math.sin(q)<.2 else 1-.20*(math.sin(q)-.2)),160+(150 if math.sin(q)>0 else 146)*math.sin(q)) for q in np.linspace(0,2*math.pi,25)[:-1]],True)
f=skia.Paint(AntiAlias=True,Color=skia.Color(*bytes.fromhex('F2C8A6')));c.drawPath(o,f)
def fp(d,h):c.drawPath(d,fillp(h))
c.save();c.clipPath(ell(146,160,126,152),skia.ClipOp.kIntersect,True)
fp(taper(resamp([(214,10),(196,80),(204,170),(180,300)],30),[60,64,60,70]),'C08874')
c.restore()
for s in(-1,1):
    X=146+s*52;c.drawPath(taper(resamp([(X-28,142),(X,120),(X+28,142)],16),[2,9,2]),fillp('1A1230'));c.drawPath(taper(resamp([(X-s*34,100),(X,78),(X+s*36,92)],16),[8,15,3]),fillp('8FA0D8'));c.drawPath(ell(X+s*26,196,20,12),fillp('EBA58C',.8))
c.drawPath(taper(resamp([(144,150),(134,196),(150,204)],10),[2,6,2]),fillp('7A4A44'))
m=skia.Path();m.moveTo(82,222);m.quadTo(146,248,210,222);m.quadTo(200,282,146,284);m.quadTo(92,282,82,222);m.close();c.drawPath(m,fillp('4A1028'));t=skia.Path();t.moveTo(86,224);t.quadTo(146,248,206,224);t.quadTo(200,246,146,254);t.quadTo(92,246,86,224);t.close();c.drawPath(t,fillp('FFFDF4'));c.drawPath(ell(146,276,28,10),fillp('E0546A'));c.drawPath(m,strk('1A1230',5))
for s in(-1,1):c.drawPath(taper(resamp([(146+s*46,190),(146+s*82,218),(146+s*84,244)],12),[1,4,1]),fillp('8A5450'))
c.drawPath(o,skia.Paint(AntiAlias=True,Color=skia.Color(*bytes.fromhex('1A1230')),Style=skia.Paint.kStroke_Style,StrokeWidth=9));c.drawPath(taper(resamp([(40,80),(36,130),(44,190)],10),[1,5,1]),fillp('FFF2DC'))
save(S,'w_mask')
SK=['F2C8A0','C88A5A','8A5638','FFE0C8','E0A880','6A4030','F6D0B0','B87848'];HR=['1A1420','6A3A20','D8B05A','C8C8D8','8A2A20','2A2A3A']
for i in range(24):
    r=np.random.default_rng(100+i);S=skia.Surface(300,390);c=S.getCanvas();c.clear(skia.ColorTRANSPARENT);c.scale(3.6,3.6);c.translate(-8.5,-8);q=r.uniform(.92,1.12);sk=SK[i%8];d_=''.join('%02X'%int(int(sk[j:j+2],16)*.72) for j in(0,2,4))
    P=[(50-29*q,48),(50-27*q,76),(36,100),(50,107),(64,100),(50+27*q,76),(50+29*q,48),(50+22*q,25),(50,17),(50-22*q,25)];o=skia.Path();o.addPoly([skia.Point(*p) for p in P],True);E=skia.CornerPathEffect.Make(22)
    c.drawPath(o,skia.Paint(AntiAlias=True,Color=skia.Color(*bytes.fromhex(sk)),PathEffect=E));c.save();c.clipPath(o,skia.ClipOp.kIntersect,True);c.drawRect(skia.Rect.MakeLTRB(62,10,100,102),fillp(d_));c.restore();h=HR[r.integers(6)]
    for s in(-1,1):
        X=50+s*12.5
        if i%3==0:c.drawPath(taper(resamp([(X-7,58),(X,52.5),(X+7,58)],10),[1,2.6,1]),fillp('17112A'))
        else:c.drawPath(ell(X,57,6.5,4.6),fillp('FFFDF4'));c.drawPath(ell(X,57,6.5,4.6),strk('17112A',1.8));c.drawPath(ell(X,57.4,2.9,3.5),fillp('17112A'))
        c.drawPath(taper(resamp([(50+s*5,46),(50+s*13,41-3*(i%2)),(50+s*22,47)],10),[2.6,3.6,1]),fillp(h))
    c.drawPath(taper(resamp([(50,60),(47,72),(51,74)],8),[1,2.2,1]),fillp('17112A'));m=skia.Path();m.moveTo(34,82);m.quadTo(50,89,66,82);m.quadTo(62,97,50,97);m.quadTo(38,97,34,82);m.close();c.drawPath(m,fillp('FFFDF4' if i%2 else '5A1830'));c.drawPath(m,strk('17112A',2.4))
    c.drawPath(o,skia.Paint(AntiAlias=True,Color=skia.Color(*bytes.fromhex('17112A')),PathEffect=E,Style=skia.Paint.kStroke_Style,StrokeWidth=3.4));save(S,f'w_fly{i}')
