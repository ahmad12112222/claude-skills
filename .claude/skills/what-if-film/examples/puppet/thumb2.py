"""Thumbnails for the dad film, from the film's own puppets.   thumb2.py a b"""
import sys;AV=sys.argv[1:];sys.argv=['x','x']
PLT={};ALT={};GAM={};CAMS_={};CUE_T={};exec(open('snowkit.py').read())
W2,H2=1920,1080;red=Pup(**dict(INKH,age='kid',topc='E2303E',cord='F6C445',legc='2A2A5E'));grn=Pup(**dict(INKH,age='kid',topc='2FA864',cord='FFFFFF',legc='2A2A5E'))
def lay(f):S=skia.Surface(W2,H2);c=S.getCanvas();c.clear(0);f(c);m=S.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);return m[...,:3],m[...,3]/255
bgr=lambda h:np.float32([int(h[i:i+2],16) for i in(4,2,0)])
def over(im,L,glow=None,gs=40,ga=.9,rim=None,rd=(-9,-7),shade_=None,sh=(18,26)):
    col,a=L
    if glow:g=cv2.GaussianBlur(cv2.dilate(a,np.ones((25,25))),(0,0),gs)[...,None]*ga;im=im*(1-g)+bgr(glow)*g
    d=cv2.GaussianBlur(cv2.warpAffine(a,np.float32([[1,0,sh[0]],[0,1,sh[1]]]),(W2,H2)),(0,0),22)[...,None]*.45;im=im*(1-d)+bgr('0A0438')*d;col=col.copy()
    if shade_:   # the side away from the light falls into colour
        g=np.linspace(0,1,W2,dtype=np.float32)[None,:,None];xs=np.where(a.max(0)>.5)[0];x0,x1=xs[0],xs[-1];g=np.clip((np.arange(W2)[None,:,None]-x0-(x1-x0)*.35)/((x1-x0)*.75),0,1).astype(np.float32);g=g if shade_[1]>0 else np.clip(1-(np.arange(W2)[None,:,None]-x0)/((x1-x0)*.75),0,1).astype(np.float32);col=col*(1-.55*g)+col*bgr(shade_[0])/255*.55*g
    if rim:r=np.clip(a-np.roll(a,(-rd[1],-rd[0]),(0,1)),0,1);r=cv2.GaussianBlur(np.clip(a-cv2.warpAffine(a,np.float32([[1,0,-rd[0]],[0,1,-rd[1]]]),(W2,H2)),0,1),(0,0),2.2)[...,None];col=col*(1-r*.92)+bgr(rim)*r*.92
    return im*(1-a[...,None])+col*a[...,None]
def words(im,L,x,y,size,rot=-5,cols=('FFF27A','FF9A1E')):
    def f(c):
        c.save();c.translate(x,y);c.rotate(rot);F=skia.Font(skia.Typeface('Inter',skia.FontStyle(900,5,skia.FontStyle.kUpright_Slant)),size);F.setSkewX(-.12);F.setScaleX(.94);yy=0
        for s in L:
            B=skia.TextBlob.MakeFromString(s,F)
            for w_,k in((size*.36,'FFFFFF'),(size*.25,'1A0B52')):q=Pt(k,1,w_);q.setStrokeJoin(skia.Paint.kRound_Join);c.drawTextBlob(B,0,yy,q)
            c.drawTextBlob(B,size*.025,yy+size*.05,Pt('1A0B52'));q=Pt('FFFFFF');q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,yy-size*.78),skia.Point(0,yy)],[C(cols[0]),C(cols[1])]));c.drawTextBlob(B,0,yy,q);yy+=size*1.02
        c.restore()
    return over(im,lay(f))
def finish(im,n,vig=.45):
    yy,xx=np.mgrid[0:H2,0:W2].astype(np.float32);v=1-vig*np.clip((((xx-960)/1180)**2+((yy-540)/760)**2)-.35,0,1)[...,None];im=im*v;g=im.mean(2,keepdims=True);im=np.clip(g+(im-g)*1.16,0,255);im=np.clip((im/255-.5)*1.06+.505,0,1)*255
    out=f'/home/user/videos/thumbnails/{n}.jpg';cv2.imwrite(out,cv2.resize(im.astype(np.uint8),(1920,1080)),[1,93]);return im
def rays(im,x,y,col,a=.25,n=18):
    yy,xx=np.mgrid[0:H2,0:W2].astype(np.float32);th=np.arctan2(yy-y,xx-x);d=np.hypot(xx-x,yy-y);r=np.clip(np.sin(th*n)*3,0,1)*np.clip(1-d/1700,0,1)*a;r=cv2.GaussianBlur(r,(0,0),3)[...,None];return im*(1-r)+bgr(col)*r
def a():   # that is not a lamp
    m=cv2.imread('../bld/r3/T0.png').astype(np.float32);M=cv2.getRotationMatrix2D((960,600),0,1.16);M[0,2]+=120;im=cv2.GaussianBlur(cv2.warpAffine(m,M,(W2,H2),borderMode=cv2.BORDER_REFLECT),(0,0),7);g=im.mean(2,keepdims=True);im=(g*.45+im*.55)*np.float32([.66,.24,.30])+np.float32([34,4,14])
    yy,xx=np.mgrid[0:H2,0:W2].astype(np.float32);l=np.exp(-(((xx-640)/620)**2+((yy-470)/560)**2))[...,None];im=im*(1-.55*l)+l*bgr('FF9A2A')*.95;im=rays(im,640,370,'FFE27A',.38)
    def lamp(c):
        dad.draw(c,640,1612,1380,lid=.02,mouth='flat',shadow=0,**_LAMP);q=[*dad.P(dad.h(0,.15))];_shade(c,q[0],q[1]-62,1550);x,y=q[0],q[1]+20
        for s in(-1,1):   # he is watching
            e=skia.Path();e.moveTo(x+s*40,y+10);e.quadTo(x+s*105,y-62,x+s*182,y-44);e.quadTo(x+s*178,y+46,x+s*104,y+50);e.quadTo(x+s*54,y+46,x+s*40,y+10);e.close();c.drawPath(e,Pt('FFFFFF',.9,0,20));c.drawPath(e,Pt('FFFFFF'));c.save();c.clipPath(e,doAntiAlias=True);c.drawCircle(x+s*108+26,y+0,46,Pt('1F9A5A'));c.drawCircle(x+s*108+28,y+2,27,Pt(LN));c.drawCircle(x+s*108+14,y-16,12,Pt('FFFFFF'));c.restore();c.drawPath(e,Pt(LN,1,15))
    im=over(im,lay(lamp),'FFD25A',46,.75,'FFF6C8',(-8,-6),('5A48C0',1))
    im=over(im,lay(lambda c:red.draw(c,1390,1790,1470,turn=-.42,lid=.52,ang=10,mouth='flat',look=(-.95,0),brow=-.1,browr=1.3,shadow=0,tilt=-4)),'3A1C8A',30,.55,'FFC24A',(-11,-5),('5A48C0',1))
    return finish(words(im,['NOT A LAMP'],110,1000,205,-4),'dad_ninja_1_not_a_lamp')
def b():   # he is a what
    yy,xx=np.mgrid[0:H2,0:W2].astype(np.float32);t=(yy/H2)[...,None];im=bgr('1B0A5A')*(1-t)+bgr('FF4A78')*t;im=np.where(t>.55,im*(1-(t-.55)/.45*.5)+bgr('FFA03A')*((t-.55)/.45*.5),im)
    MX_,MY=1190,410;d=np.hypot(xx-MX_,yy-MY)[...,None];im=im+bgr('FF9AB0')*np.exp(-(d/560)**2)*.55;im=rays(im,MX_,MY,'FFC0D0',.20,16);k=np.clip((372-d)/3,0,1);im=im*(1-k)+(bgr('FFF3C4')*(1-.10*(yy/H2)[...,None]))*k
    def crat(c):[c.drawCircle(MX_+x,MY+y,r,Pt('F0D890',.7)) for x,y,r in((-230,-120,50),(-120,210,64),(250,140,44),(150,-250,34),(-290,60,26))]
    im=over(im,lay(crat),sh=(0,0))
    def town(c):
        r=np.random.default_rng(4);x=-40
        while x<1960:w=r.uniform(120,210);h=r.uniform(190,330);p=skia.Path();p.moveTo(x,1100);p.lineTo(x,1080-h);p.lineTo(x+w*.5,1080-h-r.uniform(50,100));p.lineTo(x+w,1080-h);p.lineTo(x+w,1100);p.close();c.drawPath(p,Pt('2A1262'));[c.drawRect(skia.Rect.MakeXYWH(x+w*(.2+.38*i),1080-h+40+72*j,w*.20,36),Pt('FFD25A')) for i in(0,1) for j in range(3) if r.random()>.35];x+=w-4
    im=over(im,lay(town))
    def ninja(c):
        nin.draw(c,1180,1650,1500,turn=-.15,lid=.80,ang=16,lh=(-.40,.70),lk='open',la=150,le=-1,rh=(.315,.90),re=1,rk='fist',lean=4,sway=.25,shadow=0);q=[*nin.P((.315,.90))];sock(c,q[0]+16,q[1]+84,2.5,-10);nin.hand((.315,.90),(0,1),'fist',-1)
    im=over(im,lay(ninja),'FF5A8A',44,.55,'FFE08A',(-10,-8),('7A3AD0',1))
    def kid_(c):red.draw(c,520,1700,1300,turn=.12,lid=.50,ang=10,mouth='flat',look=(.9,-.1),brow=-.1,browr=1.3,shadow=0,tilt=3)
    im=over(im,lay(kid_),'2A0E7A',34,.65,'FFC24A',(11,-6),('5A30C0',-1))
    return finish(words(im,["HE'S MY DAD"],70,1000,205,-4,('FFFFFF','FFE04A')),'dad_ninja_2_hes_my_dad')
O=[globals()[k]() for k in AV];s=[cv2.resize(o.astype(np.uint8),(960,540),interpolation=cv2.INTER_AREA) for o in O];t=np.zeros((120,960*len(O),3),np.uint8)
for i,o in enumerate(O):t[5:113,20+960*i:212+960*i]=cv2.resize(o.astype(np.uint8),(192,108),interpolation=cv2.INTER_AREA)
cv2.imwrite('z.jpg',np.vstack([np.hstack(s),t]),[1,93])
