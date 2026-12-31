"""Cuts one tall clip from the finished film.   clip.py N [still t t t]"""
import sys,subprocess,cv2,numpy as np,skia,math
from plan import *
cv2.setNumThreads(1);K=int(sys.argv[1]);FT='../fonts/LilitaOne-Regular.ttf'
# where the window looks, in % of the picture's width: start, middle, end of each shot
X=dict(o1=(54,52,52),o2=(52,50,46),o3=(70,74,77),o4=(25,50,66),n1=(45,50,50),n2=(50,52,52),n3=(55,55,55),n4=(48,50,50),n5=(55,55,56),n6=(48,47,52),n7=(48,48,48),m1=(52,52,53),m2=(50,50,50),m3=(50,50,51),m4=(47,55,62),o5=(48,48,48),o6=(52,52,50),o7=(47,50,52),o8=(48,50,50),
 y1=(48,50,48),y2=(52,52,50),y3=(38,38,38),y4=(42,45,45),y5=(52,52,52),y6=(50,50,50),r0=(48,48,48),r1=(45,48,50),r2=(48,47,62),r3=(36,48,53),r4=(48,48,48),r5=(48,48,50),r6=(50,50,52),m5=(50,60,60),m6=(50,47,45),m7=(48,50,50),m8=(48,50,50),m9=(50,50,50),ma=(52,55,52),mb=(45,45,45),mc=(50,55,58),md=(60,62,64),me=(42,46,48),mf=(50,50,50),mg=(48,52,52),mh=(50,50,50),mi=(52,52,52),mj=(54,48,50),mk=(45,50,47),ml=(58,52,38),mm=(45,45,47),
 a1=(50,54,54),a2=(62,53,42),a3=(40,34,30),a4=(47,47,47),a5=(50,52,55),a6=(50,50,50),a7=(53,55,55),a8=(50,50,50),a9=(52,52,50),aa=(62,47,45),ab=(54,55,55),ac=(52,52,50),ap=(45,48,50),ad=(50,52,52),ae=(50,50,50),af=(46,47,50),ag=(47,47,48),ah=(50,50,50),ai=(48,48,48),aj=(50,50,50),ak=(48,48,48),al=(50,50,50),am=(50,48,45),
 d1=(48,48,48),d2=(48,38,36),d3=(50,50,50),d4=(52,52,52),d5=(48,48,48),d6=(50,50,50),d7=(50,50,50),d8=(48,68,72),d9=(46,50,48),da=(48,48,48),db=(45,45,50),dc=(52,52,50),dd=(50,50,50),de=(70,68,62),df=(40,50,50),dg=(44,42,42),dh=(30,33,64),di=(50,50,50),dj=(48,48,48),dk=(40,45,36),dl=(45,45,45),dm=(45,50,50),
 h7=(55,55,53),h8=(42,42,42),h9=(47,48,48),ha=(52,46,42),i1=(48,48,48),i2=(50,50,50),i3=(60,57,55),i4=(50,50,50),i5=(50,50,50),i6=(36,38,38),i7=(50,50,50),i8=(50,46,50),i9=(50,52,62),ia=(48,50,52),ib=(62,58,50),ic=(45,40,46),id=(42,48,48),ie=(50,50,50),ig=(62,60,57),ih=(52,52,53),ii=(50,50,50),ij=(50,50,50),ik=(50,50,50),il=(46,46,48),im=(50,50,50))
N_,IN,MA,SE,UM,GR,TR=('FFFFFF','6FE3FF','FF6A6A','FF9AD8','FFE14A','C79BFF','FFB04A')
# shot, seconds into it, length, words ('|' starts a new card)
CAPS=[('o1',.35,2.32,'14 MILLION PEOPLE|LIVE IN THIS CITY.',N_),('o2',.12,2.90,'TONIGHT, EVERY ONE OF THEM|IS LOOKING FOR YOU.',N_),('o3',.35,1.58,'THE POLICE ARE|LOOKING FOR YOU.',N_),('o3',2.05,1.94,'THE TAXI DRIVERS ARE|LOOKING FOR YOU.',N_),('o4',.95,1.1,"SHE'S LOOKING FOR YOU.",N_),('o5',.08,1.3,'YOU HAVE NO MONEY.',N_),('o5',1.45,.94,'NO PHONE.',N_),('o5',2.90,.9,'ONE SHOE.',N_),('o6',.62,1.38,'THE FOOTSTEPS STOP.',N_),('o7',.40,1.04,'YOU HOLD YOUR BREATH.',N_),('o7',2.35,1.54,"IT ISN'T YOUR HAND.",N_),('o8',.18,2.86,"SHH.|WE'RE ON YOUR SIDE.",SE),
 ('n1',.15,2.54,'THIS MORNING, NOBODY|WAS LOOKING FOR YOU.',N_),('n1',3.0,1.30,'NOBODY EVER HAS.',N_),('n2',.12,1.43,'YOU OWN ONE THING.',N_),('n3',.08,1.66,'YOU FOUND IT IN A BIN.',N_),('n3',1.95,1.53,'THREE RIBS WERE BROKEN.',N_),('n3',3.56,1.02,'YOU FIXED IT ANYWAY.',N_),('n4',.18,2.09,'EVERY DAY,|PEOPLE WALK PAST YOU.',N_),('n4',2.42,2.21,'TODAY IT WAS|4,011.',N_),('n4',4.88,1.3,'NONE OF THEM LOOKED DOWN.',N_),('n5',.85,1.23,'YOU KNOW HOW THAT FEELS.',N_),('n6',1.72,1.90,'NOW YOU OWN NOTHING.',N_),
 ('m1',.03,1.15,'ONE MINUTE TO MIDNIGHT.',N_),('m1',1.87,1.7,"THEY'RE STILL|WALKING PAST YOU.",N_),('m2',.15,1.60,'BRING ME THIS BOY.',MA),('m2',1.75,1.26,'BEFORE SUNRISE.',MA),('m3',.10,1.64,'UM... HI?',IN),('m4',.08,2.36,"NOW YOU'RE WORTH|1 BILLION YEN.",N_),
 ('y1',.35,1.08,'THIS IS THE MAYOR.',N_),('y1',1.75,1.82,'EVERYBODY LOVES|THE MAYOR.',N_),('y2',.25,1.56,'HE SHAKES EVERY HAND.',N_),('y3',.32,1.44,'HE STOPS|WHEN HE SEES YOU.',N_),('y4',.15,1.69,'AND WHO DO YOU|BELONG TO?',MA),('y5',.12,.72,'NOBODY.',IN),('y6',.12,1.50,'NOBODY WOULD|MISS YOU, THEN.',MA),('r0',.25,3.44,"IT'S THE KINDEST THING|ANYONE HAS DONE|FOR YOU ALL YEAR.",N_),('r1',.2,2.0,'HIS HOUSE IS|FULL OF PICTURES.',N_),('r1',2.6,1.3,"THEY'RE ALL SMILING.",N_),('r2',.10,1.2,'YOU TOUCH ONE.',N_),('r2',1.75,1.46,"IT'S WARM.",N_),('r3',.85,2.2,"I'VE BEEN THIS ONE|FOR 11 YEARS.",MA),('r3',3.25,1.55,"I'M BORED OF IT.",MA),('r4',.10,1.0,'HUH?!',IN),('r5',.25,1.82,'YOU LEAVE|THROUGH THE WINDOW.',N_),('r6',.25,1.46,'YOU LEAVE A SHOE.',N_),
 ('m6',.42,1.11,'OUT OF MY WAY!',GR),('m7',.25,.71,'NO PHONE.',N_),('m7',1.15,.75,'NO MONEY.',N_),('m7',2.10,.95,'ONE SHOE.',N_),('ma',.18,1.1,"HE'S MINE.",GR),('md',.30,1.9,'NINETEEN|EIGHTY-SEVEN!',UM),('md',2.28,1.62,'THEY LEFT ME|ON A TRAIN!',UM),('me',.25,1.05,'AND YOU...',UM),('me',1.35,1.9,'YOU USED|THE GOOD TAPE.',UM),('mf',.08,1.2,'YOU CAN TALK?!',IN),('mi',-.12,.9,'HOLD ON!',UM),('mj',.10,.9,'IT CAN FLY.',N_),('ml',.70,1.4,"IT CAN'T STEER.",N_),('mm',.62,1.56,'HMPH.|FOUND YOU.',GR),
 ('a2',.20,1.73,"THERE'S ANOTHER SIDE|TO THIS CITY.",N_),('a2',1.95,1.5,"IT'S WHERE|THE STORIES LIVE.",N_),('a5',.75,1.92,'SHE HAS SCISSORS|TALLER THAN YOU.',N_),('a6',.15,1.83,'HER SMILE IS A ZIP.',N_),('a6',2.20,1.3,"IT'S FULL OF PINS.",N_),('a7',.16,1.5,'DO I LOOK PRETTY?',SE),('aa',.75,1.55,'THEY RUN FASTER|THAN YOU DID.',N_),('ab',.38,.8,'RUDE.',SE),('ac',.30,1.15,'SHE LOOKS AT YOUR FOOT.',N_),('ap',.35,2.08,'FOUR SECONDS LATER,|YOU HAVE A NEW SHOE.',N_),('ad',.58,1.44,'WHY ARE YOU HELPING ME?',IN),('ae',.28,1.9,'SOMEBODY|ASKED US TO.',SE),('ag',1.70,1.45,"THIS ONE DOESN'T TALK.",N_),('ah',.15,1.4,'HE JUST BREATHES IN.',N_),('ai',.45,2.67,'YOU CAN HEAR 200 PEOPLE|BEING BRAVE.',N_),('ak',.40,2.2,'YOU CAN HEAR 200 PEOPLE|LEAVING.',N_),('al',.30,1.7,'BUT THE LANE|IS FOUND NOW.',N_),('al',2.35,2.05,'HE STAYS BEHIND|TO HOLD IT.',N_),('am',.35,2.5,'HE GIVES YOU|A SMALL FLAME IN A JAR.',N_),
 ('d1',.75,1.6,'THIS IS THE LAST STATION.',N_),('d2',.25,1.2,'THE TRAINS STOP.',N_),('d2',1.80,1.4,"THE PASSENGERS DON'T.",N_),('d4',.18,1.0,'TICKETS.',TR),('d5',.28,1.3,"YOU DON'T HAVE A TICKET.",N_),('d5',1.95,1.75,"YOU'VE NEVER|HAD A TICKET.",N_),('d7',.10,2.0,'...HOLD ON|TO SOMETHING.',TR),('dc',-1.0,2.7,'FOR THE FIRST TIME TONIGHT,|YOU LAUGH.',N_),('dg',.42,1.5,"HE ISN'T SCARED|OF THE LIGHT.",N_),('dh',.50,1.5,"HE ISN'T SCARED|OF THE TEETH.",N_),('di',.26,2.9,'THEY CAN ONLY HURT PEOPLE|WHO ARE AFRAID OF THEM.',MA),('di',3.51,1.2,"DIDN'T THEY TELL YOU?",MA),('dl',.63,1.3,'END OF THE LINE, KID.',TR),('dm',.36,.8,'GO!',TR),
 ('h8',.28,1.6,"YOU'VE BEEN RUNNING|ALL NIGHT.",N_),('h9',.20,1.2,'YOU TURN ROUND.',N_),('i1',.30,2.62,'14 MILLION PEOPLE|ARE LOOKING FOR YOU.',N_),('i3',.40,1.4,'SO LET THEM LOOK.',N_),('i6',.35,3.04,'THERE HE IS.|WELL DONE, EVERYONE.',MA),('i7',.22,1.5,"WHO'S GOING|TO MISS HIM?",MA),('i9',1.15,1.1,'WE WOULD.',SE),('ig',.18,1.15,"DON'T LOOK AT THEM.",IN),('ig',1.80,1.2,'LOOK AT HIM.',IN),('ik',.30,2.0,'MIRRORS ONLY SHOW|WHAT\'S THERE.',N_)]
TITLE={1:('THE WHOLE CITY','IS HUNTING HIM'),2:('THE MAYOR TOOK','HIS FACE OFF'),3:('HIS UMBRELLA','CAME ALIVE'),4:('HER SMILE','IS A ZIP'),5:('THE LAST TRAIN','IS ALIVE'),6:('HE STOPPED','RUNNING')}
END={k:('FOLLOW FOR',f'PART {k+1}') for k in range(1,6)};END[6]=('SEE HIS','REAL FACE')
SH=shots(K);n=sum(b-a for _,a,b in SH);TAIL=66;PW,PH,PY=1080,1350,262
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
CARD=[];p=0
for nm,a,b in SH:
    for s,o,d,w,col in CAPS:
        if s!=nm:continue
        L=w.split('|');q=sum(len(z) for z in L);t=p/30+o
        for z in L:e=d*len(z)/q;CARD.append([t,t+e,z,col]);t+=e
    p+=b-a
CARD.sort()
for i,c in enumerate(CARD):c[1]=min(c[1]+.18,CARD[i+1][0] if i+1<len(CARD) else 1e9,n/30)
sm=lambda u:u*u*(3-2*u)
def look(nm,u):
    s,m,e=X[nm];return s+(m-s)*sm(u*2) if u<.5 else m+(e-m)*sm(u*2-1)
fe=np.ones(1920,np.float32);y=np.arange(1920);fe=np.clip(np.minimum((y-PY)/46,(PY+PH-1-y)/46),0,1).astype(np.float32);fe=(fe*fe*(3-2*fe))[:,None,None]
def tall(f,nm,u):
    x=look(nm,u)/100*1920;x0=min(max(x-432,0),1920-864);M=np.float32([[864/PW,0,x0],[0,1080/PH,0]]);w=cv2.warpAffine(f,M,(PW,PH),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);w=cv2.addWeighted(w,1.35,cv2.GaussianBlur(w,(0,0),1.6),-.35,0)
    s=cv2.resize(w,(108,135),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(cv2.resize(s,(144,192),interpolation=cv2.INTER_LINEAR)[:,18:126],(0,0),7);b=cv2.resize(b,(1080,1920),interpolation=cv2.INTER_LINEAR).astype(np.float32)*.62;g=np.zeros((1920,1080,3),np.float32);g[PY:PY+PH]=w;return (b*(1-fe)+g*fe).astype(np.uint8)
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
PFP=skia.Image.open('/home/user/videos/pfp/inky_pfp_red.png')
def frames(a,b):
    p=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-ss',f'{max(0,a/30-.004):.4f}','-i','v.mp4','-an','-frames:v',str(b-a),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,stdin=subprocess.DEVNULL)
    for _ in range(b-a):
        r=p.stdout.read(1920*1080*3)
        if len(r)<1920*1080*3:raise SystemExit(('short read',a,b))
        yield np.frombuffer(r,np.uint8).reshape(1080,1920,3)
    p.stdout.close();p.wait()
def endcard(im,j):b=cv2.GaussianBlur(cv2.resize(im,(270,480)),(0,0),6);return draw((cv2.resize(b,(1080,1920)).astype(np.float32)*(.42 if j>4 else .8-.076*j)).astype(np.uint8),0,j/30)
def sound(out):
    from scipy.signal import fftconvolve
    sr=44100;A=np.fromfile('../join/a.raw','<i2').astype(np.float64)/32768;R=[]   # join neighbouring shots, so only real jumps get a seam
    for _,a,b in SH:
        if R and R[-1][1]==a:R[-1][1]=b
        else:R.append([a,b])
    o=np.zeros((n+TAIL)*1470);p=0;f=int(.05*sr);rg=np.random.default_rng(1);t=np.arange(int(1.9*sr))/sr;ir=rg.normal(size=len(t))*np.exp(-t*3.2);ir/=np.sqrt((ir**2).sum())
    for a,b in R:
        s=A[a*1470:b*1470].copy();g=int(.008*sr);s[:g]*=np.linspace(0,1,g);s[-f:]*=np.linspace(1,0,f);o[p:p+len(s)]+=s;w=A[b*1470-int(.6*sr):b*1470]*np.linspace(0,1,int(.6*sr))**.5;wet=fftconvolve(w,ir)[len(w):]*.6;p+=len(s);m=min(len(wet),len(o)-p);o[p:p+m]+=wet[:m]
    e=int(.5*sr);o[-e:]*=np.linspace(1,0,e);o/=max(1,np.abs(o).max()/.97);(o*32767).astype('<i2').tofile(out)
if __name__=='__main__':
    if len(sys.argv)>2:   # a sheet: middle of every shot, plus the end card
        I=[];p=0;ph=[]
        for nm,a,b in SH:
            for u in((.12,.5,.88) if b-a>70 else (.25,.8)):
                j=int((b-a)*u);f=next(frames(a+j,a+j+1));m=draw(tall(f,nm,u),(p+j)/30);ph.append(m);q=cv2.resize(m,(216,384),interpolation=cv2.INTER_AREA);cv2.putText(q,nm,(6,376),0,.5,(0,255,0),1);I.append(q)
            p+=b-a
        I.append(cv2.resize(endcard(ph[-1],40),(216,384),interpolation=cv2.INTER_AREA))
        while len(I)%12:I.append(np.zeros_like(I[0]))
        cv2.imwrite(f'c{K}.png',np.vstack([np.hstack(I[i:i+12]) for i in range(0,len(I),12)]));cv2.imwrite(f'big{K}.png',ph[int(sys.argv[2])]);sys.exit()
    sound(f'c{K}.raw');O=f'/home/user/videos/clips/clip_{K}.mp4';e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-f','s16le','-ar','44100','-ac','1','-i',f'c{K}.raw','-c:v','libx264','-threads','1','-preset','veryfast','-tune','animation','-crf','18','-maxrate','12M','-bufsize','24M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',O],stdin=subprocess.PIPE);p=0
    for nm,a,b in SH:
        for j,f in enumerate(frames(a,b)):raw=tall(f,nm,j/max(1,b-a-1));m=draw(raw,p/30);e.stdin.write(m.tobytes());p+=1
    for j in range(TAIL):e.stdin.write(endcard(raw,j).tobytes())
    e.stdin.close();e.wait();print('clip',K,'frames',p+TAIL,round((p+TAIL)/30,1),'s')
