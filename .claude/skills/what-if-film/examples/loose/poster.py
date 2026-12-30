import sys;from legsheet import *
from rig import fillp,strk
N=dict(slit='THE SEAMSTRESS',crawler='LAST TRAIN',toilet='NUMBER THREE',kasa='LOST PROPERTY',bones='THE QUIET GIANT',tall='THE LAMPLIGHTER',longneck='MRS NOSY',spider='GRANNY KNIT',redcloak='RED OR BLUE',doll='HAND-ME-DOWN',kappa='MANHOLE',eyes='NIGHT WATCHMAN',mayor='THE MAYOR',mayor0='THE MAYOR, FACE OFF',jizo='THE STONE STATUE')
W_,H_=720,960;GW=('2A3FA8','0A1040')
def bg(n,vill):
    S=skia.Surface(W_,H_);c=S.getCanvas();a,b=('8A1E3E','1C0620') if vill else ('3448B8','0B0F3C');c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[skia.Point(0,0),skia.Point(0,H_)],colors=[skia.Color(*bytes.fromhex(b)),skia.Color(*bytes.fromhex(a))])));g=np.random.default_rng(len(n)*7+ord(n[0]))
    x,y,r=W_*.5+g.uniform(-60,60),330,235;mc='FFB0A8' if vill else 'DCE6FF';[c.drawCircle(x,y,r*q,skia.Paint(Color=skia.Color(*bytes.fromhex(mc),k),AntiAlias=True)) for q,k in((1.35,22),(1.18,34))];c.drawCircle(x,y,r,fillp(mc));[c.drawCircle(x+u*r,y+v*r,q*r,fillp('F2A098' if vill else 'B8C6F2',.75)) for u,v,q in((-.45,-.3,.2),(.3,.35,.26),(.5,-.35,.12),(-.2,.55,.12))]
    cl='14051E' if vill else '10154A';X=-20
    while X<W_+20:   # rooftops
        w=g.uniform(60,130);h=g.uniform(150,330);c.drawRect(skia.Rect.MakeLTRB(X,H_-h,X+w,H_),fillp(cl));[c.drawRect(skia.Rect.MakeXYWH(X+10+20*i,H_-h+16+30*j,10,15),fillp('F2C14E',.55)) for i in range(int((w-16)/20)) for j in range(int(h/30)-1) if g.uniform()<.16];X+=w
    return S,c
def card(n):
    F=fig(n);G_=G;c_,d,l=cell(G_,F,W_,H_-110,.05);im=G_.draw([F],(c_[0],c_[1]-d,c_[2]+.25),(c_[0],c_[1],c_[2]),18/math.tan(math.radians(l)/2)*(H_-110)/W_*.94,L=(-.62,-.70,.55),rim=.20).astype(np.float32)
    S,c=bg(n,n in('mayor','mayor0'));b=S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype(np.float32);y0=4;a=im[...,3:]/255.;b[y0:y0+H_-110]=im[...,:3]+(1-a)*b[y0:y0+H_-110]
    BUF=np.ascontiguousarray(np.dstack([b.clip(0,255),np.full(b.shape[:2],255)]).astype(np.uint8));S=skia.Surface(W_,H_);c=S.getCanvas();c.drawImage(skia.Image.fromarray(BUF,colorType=skia.kRGBA_8888_ColorType),0,0);f=skia.Font(skia.Typeface('DejaVu Sans',skia.FontStyle.Bold()),44 if len(N[n])<17 else 36);w=f.measureText(N[n]);r=skia.Rect.MakeLTRB(0,H_-92,W_,H_);c.drawRect(r,fillp('C81E3A' if n[:5]=='mayor' else '0A0A28'));c.drawString(N[n],W_/2-w/2,H_-32,f,fillp('FFFFFF'));c.drawRect(skia.Rect.MakeLTRB(0,0,W_,H_),strk('0A0A28',10));cv2.imwrite(f'lg/c_{n}.png',S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3][...,::-1])
G=GL(W_,H_-110,1.5)
for n in sys.argv[1].split(','):card(n)
