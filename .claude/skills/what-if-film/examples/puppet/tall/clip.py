"""Cuts one tall clip from the finished film.   clip.py N [still t t t]"""
import sys,subprocess,cv2,numpy as np,skia,math
from plan import *
cv2.setNumThreads(1);K=int(sys.argv[1]);FT='../fonts/LilitaOne-Regular.ttf'
from caps import cards
TITLE={1:('MY DAD IS','THE LAMP'),2:('PUT A HAT ON','THE ANGRY DOG'),3:('MY DAD MADE ME','THROW SOCKS'),4:('NOBODY CAN','SEE ME'),5:('DAD, ARE YOU','A NINJA?'),6:("DON'T MAKE",'A SOUND')}
END={k:('FOLLOW FOR',f'PART {k+1}') for k in range(1,6)};END[6]=('SEE WHAT','HAPPENS NEXT')
SH=shots(K);n=sum(b-a for _,a,b in SH);TAIL=55;PW,PH,PY=1080,1350,262
TF=skia.Typeface.MakeFromFile(FT)
def P(c,al=1.,w=0,blur=0):
    p=skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*[int(c[i:i+2],16)/255 for i in(0,2,4)],al))
    if w:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
def txt(c,s,x,y,z,col,mx=980,sk=-.06,k=1.):
    f=skia.Font(TF,z);w=f.measureText(s)
    if w>mx:z*=mx/w;f=skia.Font(TF,z);w=mx
    f.setSkewX(sk);c.save();c.translate(x,y);c.scale(k,k)
    for d in range(0,int(z*.09),3):c.drawString(s,-w/2+d*.4,d,f,P('08040F',1,z*.24))
    c.drawString(s,-w/2,0,f,P(col));c.restore()
CARD=[];p=0;_C=cards()
for nm,a,b in SH:
    for s0,e0,w,col in _C:
        if a/25-.06<=s0<b/25-.06:CARD.append([p/25+s0-a/25,p/25+e0-a/25,w,col])
    p+=b-a
CARD.sort()
for i,c in enumerate(CARD):c[1]=min(c[1]+.20,CARD[i+1][0] if i+1<len(CARD) else 1e9,n/25)
sm=lambda u:u*u*(3-2*u)
def look(nm,u):
    s,m,e=X[nm];return s+(m-s)*sm(u*2) if u<.5 else m+(e-m)*sm(u*2-1)
fe=np.ones(1920,np.float32);y=np.arange(1920);fe=np.clip(np.minimum((y-PY)/46,(PY+PH-1-y)/46),0,1).astype(np.float32);fe=(fe*fe*(3-2*fe))[:,None,None]
def tall(f,nm,u):
    wc=WIDE.get(nm,864);ph=round(1080*PW/wc);ph=min(ph,PH);x=look(nm,u)/100*1920;x0=min(max(x-wc/2,0),1920-wc);M=np.float32([[wc/PW,0,x0],[0,1080/ph,0]]);w=cv2.warpAffine(f,M,(PW,ph),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);w=cv2.addWeighted(w,1.35,cv2.GaussianBlur(w,(0,0),1.6),-.35,0)
    s=cv2.resize(w,(108,135),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(cv2.resize(s,(144,192),interpolation=cv2.INTER_LINEAR)[:,18:126],(0,0),7);b=cv2.resize(b,(1080,1920),interpolation=cv2.INTER_LINEAR).astype(np.float32)*.62;py=PY+(PH-ph)//2;g=np.zeros((1920,1080,3),np.float32);g[py:py+ph]=w
    if ph==PH:q=fe
    else:yy=np.arange(1920);q=np.clip(np.minimum((yy-py)/46,(py+ph-1-yy)/46),0,1).astype(np.float32);q=(q*q*(3-2*q))[:,None,None]
    return (b*(1-q)+g*q).astype(np.uint8)
def draw(im,t,end=None):
    a=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy();c=skia.Canvas(a,colorType=skia.kBGRA_8888_ColorType)
    if end is None:
        A,B=TITLE[K];txt(c,A,540,166,92,'FFFFFF',900);txt(c,B,540,262,100,'FFE21A',900)
        for s,e,w,col in CARD:
            if s<=t<e:v=min(1,(t-s)/.12);txt(c,w,540,1420,86,col,960,k=.82+.18*(1-(1-v)**3)*1.0+.05*math.sin(v*math.pi))
    else:
        v=1-(1-min(1,end/.28))**3;R=230*v
        if R>4:
            q=skia.Path();q.addCircle(540,690,R);c.drawCircle(540,690,R+13,P('FFFFFF'));c.save();c.clipPath(q,doAntiAlias=True);c.drawImageRect(PFP,skia.Rect.MakeXYWH(540-R,690-R,2*R,2*R),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear));c.restore()
        A,B=END[K];txt(c,A,540,1080,118,'FFFFFF',900,k=v);txt(c,B,540,1220,150 if K<6 else 128,'FFE21A',900,k=v)
        if end>.35:txt(c,'FULL FILM ON YOUTUBE',540,1370,70,'FFFFFF',900,k=1-(1-min(1,(end-.35)/.2))**3)
    return a[...,:3]
PFP=skia.Image.open('/home/user/videos/pfp/inky_pfp_night.png')
def frames(a,b):
    p=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-ss',f'{max(0,a/25-.004):.4f}','-i','/home/user/videos/dad_ninja_full_film_v2.mp4','-an','-frames:v',str(b-a),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,stdin=subprocess.DEVNULL)
    for _ in range(b-a):
        r=p.stdout.read(1920*1080*3)
        if len(r)<1920*1080*3:raise SystemExit(('short read',a,b))
        yield np.frombuffer(r,np.uint8).reshape(1080,1920,3)
    p.stdout.close();p.wait()
def endcard(im,j):b=cv2.GaussianBlur(cv2.resize(im,(270,480)),(0,0),6);return draw((cv2.resize(b,(1080,1920)).astype(np.float32)*(.42 if j>4 else .8-.076*j)).astype(np.uint8),0,j/25)
def sound(out):
    from scipy.signal import fftconvolve
    sr=44100;A=np.fromfile('../ck/all.f32',np.float32).astype(np.float64);R=[]   # join neighbouring shots, so only real jumps get a seam
    for _,a,b in SH:
        if R and R[-1][1]==a:R[-1][1]=b
        else:R.append([a,b])
    o=np.zeros((n+TAIL)*1764);p=0;f=int(.05*sr);rg=np.random.default_rng(1);t=np.arange(int(1.9*sr))/sr;ir=rg.normal(size=len(t))*np.exp(-t*3.2);ir/=np.sqrt((ir**2).sum())
    for a,b in R:
        s=A[a*1764:b*1764].copy();g=int(.008*sr);s[:g]*=np.linspace(0,1,g);s[-f:]*=np.linspace(1,0,f);o[p:p+len(s)]+=s;w=A[b*1764-int(.6*sr):b*1764]*np.linspace(0,1,int(.6*sr))**.5;wet=fftconvolve(w,ir)[len(w):]*.6;p+=len(s);m=min(len(wet),len(o)-p);o[p:p+m]+=wet[:m]
    e=int(.5*sr);o[-e:]*=np.linspace(1,0,e);o/=max(1,np.abs(o).max()/.97);(o*32767).astype('<i2').tofile(out)
if __name__=='__main__':
    if len(sys.argv)>2:   # a sheet: middle of every shot, plus the end card
        I=[];p=0;ph=[]
        for nm,a,b in SH:
            for u in((.12,.5,.88) if b-a>70 else (.25,.8)):
                j=int((b-a)*u);f=next(frames(a+j,a+j+1));m=draw(tall(f,nm,u),(p+j)/25);ph.append(m);q=cv2.resize(m,(216,384),interpolation=cv2.INTER_AREA);cv2.putText(q,nm[4:],(6,376),0,.5,(0,255,0),1);I.append(q)
            p+=b-a
        I.append(cv2.resize(endcard(ph[-1],40),(216,384),interpolation=cv2.INTER_AREA))
        while len(I)%12:I.append(np.zeros_like(I[0]))
        cv2.imwrite(f'c{K}.png',np.vstack([np.hstack(I[i:i+12]) for i in range(0,len(I),12)]));cv2.imwrite(f'big{K}.png',ph[int(sys.argv[2])]);sys.exit()
    sound(f'c{K}.raw');O=f'/home/user/videos/clips/dad_clip_{K}.mp4';e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-','-f','s16le','-ar','44100','-ac','1','-i',f'c{K}.raw','-c:v','libx264','-threads','1','-preset','veryfast','-tune','animation','-crf','18','-maxrate','12M','-bufsize','24M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',O],stdin=subprocess.PIPE);p=0
    for nm,a,b in SH:
        for j,f in enumerate(frames(a,b)):raw=tall(f,nm,j/max(1,b-a-1));m=draw(raw,p/25);e.stdin.write(m.tobytes());p+=1
    for j in range(TAIL):e.stdin.write(endcard(raw,j).tobytes())
    e.stdin.close();e.wait();print('clip',K,'frames',p+TAIL,round((p+TAIL)/25,1),'s')
