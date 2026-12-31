"""MOTION TEST: Mum finds the lamp.   lamp.py OUT.mp4 [still frame list -> z.jpg]"""
from puppet import *
import cv2,subprocess,sys,wave
W,H,FPS=1920,1080,25;import os;PL='../bld/pe/' if os.path.exists('../bld/pe/P11.png') else '../bld/pf1/'
def back(x,o=1.55):x=min(1,max(0,x));return 1+(o+1)*(x-1)**3+o*(x-1)**2
def K(L,t,d=.17):   # pop from pose to pose, a little too far, then settle
    v=np.asarray(L[0][1],float)
    for q in L[1:]:
        T,x=q[0],q[1];e=q[2] if len(q)>2 else d
        if t>=T:v=v+(np.asarray(x,float)-v)*back((t-T)/e)
    return float(v) if np.ndim(v)==0 else tuple(v)
def St(L,t):
    r=L[0][1]
    for a,b in L:r=b if t>=a else r
    return r
_e={}
def env(f):
    if f not in _e:x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../bld/vo/{f}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(x)//160;r=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1));r=np.convolve(r,np.ones(4)/4,'same');_e[f]=r/np.percentile(r[r>.01],90)
    return _e[f]
def say(f,a,b,at,t,sm=.3,rest='flat'):
    u=t-at
    if not 0<=u<b-a:return rest
    e=float(env(f)[min(int((a+u)*100),len(env(f))-1)]);j=int(u*9);o=min(1.,e*(.9,.6,1.,.7)[j%4]);return (o,(1.05,.75,1.15,.85,1.,.65)[j%6],sm)
def bl(t,L,lid):return -9 if any(0<=t-q<.12 for q in L) else lid
mum,dad,kid=Pup(**MUM),Pup(**DAD),Pup(**INKU)
def shade(c,x,y,k,rot_=0,wob=0):   # the lampshade, drawn like everything else
    c.save();c.translate(x,y);c.rotate(rot_+wob);p=skia.Path();w0,w1,h=.265*k,.150*k,.335*k;p.moveTo(-w0,h*.5);p.lineTo(-w1,-h*.5);p.quadTo(0,-h*.58,w1,-h*.5);p.lineTo(w0,h*.5);p.quadTo(0,h*.66,-w0,h*.5);p.close();lw=max(1.4,.0088*k)
    c.save();c.clipPath(p,doAntiAlias=True);c.drawPath(p,skia.Paint(AntiAlias=True,Color=C('FFDF8A')));c.drawPath(p,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=k*.05,Color=C('C9782E',.55),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,k*.022)));c.drawCircle(-w1*.2,0,h*.55,skia.Paint(Color=C('FFF6CF',.75),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,k*.05)))
    for u in(-.6,-.2,.2,.6):q=skia.Path();q.moveTo(w1*u,-h*.55);q.lineTo(w0*u,h*.62);c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=lw*.6,Color=C('C98A3A',.75)))
    q=skia.Path();q.moveTo(-w0,h*.40);q.quadTo(0,h*.55,w0,h*.40);c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=k*.026,Color=C('E2563C')));q=skia.Path();q.moveTo(-w0*.70,h*.16);q.lineTo(-w0*.60,-h*.16);c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=k*.013,StrokeCap=skia.Paint.kRound_Cap,Color=C('FFFFFF',.85)));c.restore()
    c.drawPath(p,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=lw*1.1,Color=C(LN),StrokeJoin=skia.Paint.kRound_Join));c.restore()
def head_px(P):q=P.P(P.hd);return q.x(),q.y()
def walk(ph,st=.085,up=.035):   # one step cycle seen three-quarter on
    f=lambda a:(st*math.cos(a),up*max(0,-math.sin(a)),-22*max(0,-math.sin(a))-10*max(0,math.cos(a))*(math.sin(a)>0));a=ph*2*math.pi;l,r=f(a),f(a+math.pi);return dict(lft=(l[0]-.012,l[1]),rft=(r[0]+.012,r[1]),lfr=l[2],rfr=r[2],bob=.010*abs(math.sin(a)),walk=1,lean=3,tilt=2.2*math.sin(a),lh=(-.105-.085*math.cos(a),.440),rh=(.105+.085*math.cos(a),.440),le=-1 if math.cos(a)>0 else 1,re=-1 if math.cos(a)>0 else 1)
LAMP=dict(lh=(-.128,.418),rh=(.128,.418),lk='fist',rk='fist')
def lampman(c,x,y,h,t,jit=0,**k):dad.draw(c,x+jit,y,h,lid=.02,mouth='flat',**{**LAMP,**k});hx,hy=head_px(dad);shade(c,hx,hy-h*.045,h*1.12,0,jit*.5)
MX=lambda t:K([(0,-120.)],t)
def s1(c,t):   # in comes Mum, not a care in the world.  then a second look.
    lampman(c,1408,842,568,t);tw=1.62;x=-90+min(t,tw)*(1000+90)/tw;v=t<tw;ph=min(t,tw)*2.0
    kid2(c,t,560,900,430,turn=K([(0,-.5),(.55,0),(.95,.5)],t,.2),look=(K([(0,-.6),(.5,.3),(.9,.8)],t,.12),0),lid=.8)
    w=walk(ph) if v else {};d=t-tw
    if v:mum.draw(c,x,850,540,turn=.55,lid='happy',mouth='smile',sway=.10*math.sin(ph*12.6-.8),**w)
    else:mum.draw(c,x,850,540,turn=K([(0,.55),(.02,.35),(.42,.75)],d,.13),lid=K([(0,1.),(.42,.42)],d),mouth=St([(0,'smile'),(.10,'dot'),(.45,'flat')],d),look=(K([(0,0),(.40,.6)],d),0),brow=K([(0,.3),(.42,-.3)],d),lean=K([(0,-7),(.12,0)],d,.2),sway=K([(0,.35),(.05,-.2),(.25,0)],d,.2),tilt=K([(0,0),(.42,6)],d))
def kid2(c,t,x,y,h,**k):
    q=k.pop('look',(0,0));kid.draw(c,x,y,h,look=q,mouth=k.pop('mouth','flat'),sway=.05*math.sin(t*3),bob=.002*math.sin(t*3.4),**k)
def s2(c,t):mum.draw(c,900,1980,1720,turn=K([(0,-.1),(.10,.55)],t,.18),lid=bl(t,(.0,),K([(0,1.),(.30,.40)],t)),ang=K([(0,0),(.30,14)],t),brow=K([(0,.4),(.30,-.55)],t),look=(K([(0,0),(.10,.55)],t),0),mouth=say('mum',.20,.96,.34,t,-.5,'flat'),tilt=K([(0,-3),(.10,2),(.34,5)],t),sway=K([(0,0),(.10,.4),(.24,0)],t,.2))
def s3(c,t):j=5*math.sin(t*50)*(t>.12);lampman(c,1000,1330,1080,t,j,lh=(-.128+K([(0,0),(.1,.022)],t),.418),rh=(.128-K([(0,0),(.1,.022)],t),.418));x,y=head_px(dad);[dad.fill(z,'8FD8F2') or dad.line(z,.6,'2E86B8') for z in [dad.path([dad.h(q,-.72-.9*max(0,(t-.35-o)%.7)+.24),dad.h(q+.085,-.72-.9*max(0,(t-.35-o)%.7)),dad.h(q,-.82-.9*max(0,(t-.35-o)%.7)),dad.h(q-.085,-.72-.9*max(0,(t-.35-o)%.7))],1,.8) for q,o in((.55,0),(-.5,.3)) if t>.35+o]]
def s4(c,t):
    u=t-.24;up=u>0;dad.draw(c,1130,1330,1010,lid=1. if u>.10 else .02,brow=K([(0,0),(.34,1.2)],t),mouth='flat',look=(K([(0,0),(.62,-.9)],t,.1),0),tilt=K([(0,0),(.26,-5),(.40,0)],t),hd=(0,K([(0,0),(.26,.012),(.42,0)],t)),**LAMP);hx,hy=head_px(dad)
    g=K([(0,(0,0)),(.24,(-.12,.17),.20),(.62,(-.44,-.40),.22)],t);sx,sy=hx+g[0]*1010,hy-45-g[1]*1010;rt=K([(0,0),(.24,-16),(.62,-8)],t);a=lambda q:((sx-740)/960+q*.20,(1330-sy)/960-.04)
    mum.draw(c,740,1330,960,turn=.6,lid=.35,ang=16,brow=-.6,mouth='flat',look=(.6,0),lean=K([(0,6),(.24,-4),(.62,-6)],t),lh=a(-1),rh=a(1) if t<.62 else a(1.),lk='fist',rk='fist',ltop=1,rtop=1,le=-1,re=1,sway=K([(0,0),(.26,-.35),(.42,.2),(.6,0)],t,.18));shade(c,sx,sy,1130,rt)
    for q,sg in(('l',-1),('r',1)):S=mum.S[q];e,hh=mum.ik(S,a(sg),mum.a['u'],mum.a['l'],sg);mum.hand(hh,(sg*-.3,1) if t<.62 else (-sg*.2,1),'fist',1 if q=='l' else -1)
DC=dict(turn=-.35)
def s5(c,t):dad.draw(c,960,2050,1720,turn=K([(0,0),(.62,-.25)],t),lid=bl(t,(.42,),1.),brow=K([(0,1.),(.30,.7),(.75,.3)],t),mouth=say('dad10',1.48,2.12,.30,t,-.2,'flat'),look=(K([(0,-.9),(.16,.0),(.66,-.8)],t,.09),0),sweat=((-.62,.42),(.70,.30)),tilt=K([(0,0),(.66,-4)],t))
def s6(c,t):mum.draw(c,900,1980,1720,turn=.5,lid=bl(t,(1.36,),K([(0,.4),(.5,.75)],t)),ang=K([(0,12),(.5,-6)],t),brow=K([(0,-.4),(.5,.5)],t),look=(.5,0),mouth=say('mum',2.26,3.82,.05,t,-.2,'flat'),tilt=K([(0,4),(.5,-7),(1.1,-3)],t),rh=K([(0,(.20,.42)),(.08,(.285,.62)),(1.0,(.30,.58))],t,.2),rk='open',re=-1,ra=62,sway=K([(0,0),(.5,-.2),(.65,0)],t,.2))
def s7(c,t):dad.draw(c,960,2050,1720,turn=-.3,lid=K([(0,1.),(.12,.72)],t),brow=K([(0,.5),(.12,.9),(.55,.4)],t),mouth=say('dad10',3.55,4.47,.07,t,.5,'smile'),look=(-.7,0),tilt=K([(0,-3),(.12,5),(.5,0)],t))
def s8(c,t):mum.draw(c,900,1980,1720,turn=.5,lid=K([(0,.75),(.08,1.)],t),brow=K([(0,.4),(.08,1.2)],t),look=(.5,0),mouth=say('mum',4.69,5.58,.07,t,-.5,'flat'),tilt=-4,lh=K([(0,(-.20,.42)),(.06,(-.29,.60))],t,.2),rh=K([(0,(.20,.42)),(.06,(.29,.60))],t,.2),lk='open',rk='open',le=1,re=-1,la=118,ra=62,hd=(0,K([(0,0),(.06,.012),(.2,0)],t)))
def s9(c,t):dad.draw(c,960,2050,1720,turn=K([(0,-.3),(.75,.05)],t),lid=St([(0,.8),(1.02,'happy')],t),brow=K([(0,.4),(.12,1.)],t),mouth=say('dad10',5.81,6.76,.08,t,1.,'smile'),look=(K([(0,-.6),(.75,.1)],t),0),tilt=K([(0,0),(.15,-5),(.8,4)],t),blush=K([(0,0),(.9,.8)],t),bob=K([(0,0),(.12,.012),(.4,0)],t))
def s10(c,t):
    dad.draw(c,1408,842,568,turn=-.2,lid='happy',mouth='smile',blush=.7,lh=(-.105,.455),rh=(.105,.455),lk='fist',rk='fist',le=-1,re=1);mum.draw(c,1130,850,540,turn=.3,lid=.02,mouth='wob' if t<.5 else 'flat',brow=-.4,tilt=K([(0,0),(.25,9)],t,.25),lean=K([(0,0),(.25,4)],t),rh=K([(0,(.14,.42)),(.18,(.035,.845))],t,.2),rk='flat',re=-1,ra=125,rtop=1,sway=K([(0,0),(.25,.25),(.42,0)],t,.2))
    kid2(c,t,560,900,430,turn=K([(0,.5),(.62,0)],t,.16),look=(K([(0,.6),(.62,0)],t),0),lid=bl(t,(.60,),K([(0,.9),(.95,.42)],t)),mouth='flat',brow=K([(0,.4),(.95,-.2)],t))
# plate, start and end framing (zoom, x, y), blur, extra tilt
SH=[(s1,2.40,'P1',(1.,960,540),(1.10,1010,570),0,0),(s2,1.20,'P1',(2.5,520,470),(2.62,530,470),9,0),(s3,1.24,'P7',(1.0,960,540),(1.13,975,480),2,0),(s4,1.24,'P11',(1.02,960,540),(1.02,960,540),0,0),(s5,1.16,'P7',(1.5,1020,470),(1.5,1020,470),9,0),(s6,1.72,'P1',(2.5,520,470),(2.62,520,470),9,0),(s7,1.10,'P7',(1.5,1020,470),(1.56,1020,470),9,0),(s8,1.08,'P1',(2.7,520,470),(2.7,520,470),9,0),(s9,1.32,'P7',(1.62,1020,470),(1.72,1020,470),9,0),(s10,1.72,'P1',(1.12,960,560),(1.0,960,540),0,0)]
B={};rg=np.random.default_rng(1);GR=[cv2.GaussianBlur(rg.normal(size=(H,W)).astype(np.float32),(0,0),.8)*3.2 for _ in range(6)];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(1-.30*np.clip((((xx-960)/1100)**2+((yy-540)/640)**2)-.35,0,1.2))[...,None]
def plate(n,bk):
    if (n,bk) not in B:
        m=cv2.imread(PL+n+'.png').astype(np.float32)/255;m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA);m=np.clip((m-.5)*1.08+.49,0,1)**1.06;g=m.mean(2,keepdims=True);m=np.clip(g+(m-g)*1.12,0,1);m=cv2.GaussianBlur(m,(0,0),bk) if bk else m;B[n,bk]=(m*255).astype(np.uint8)
    return B[n,bk]
def frame(i,n):
    f,d,P,a,b,bk,_=SH[n];N=round(d*FPS);u=i/max(1,N-1);t=i/FPS;z,cx,cy=[p+(q-p)*u for p,q in zip(a,b)];cx+=3*math.sin(t*2.1+n)/z;cy+=2.2*math.sin(t*2.9+n*2)/z;big=z>1.3;M=np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]);bg=cv2.warpAffine(plate(P,bk/z if big else bk),M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);c.save()
    if big:q=1+(z/a[0]-1)*1.0;c.translate(960+2.6*math.sin(t*2.1+n),540+2*math.sin(t*2.9+n));c.scale(q,q);c.translate(-960,-540)
    else:c.concat(skia.Matrix.MakeAll(z,0,960-cx*z,0,z,540-cy*z,0,0,1))
    f(c,t);c.restore();m=S.toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32);A=m[...,3:]/255;rgb=m[...,:3]*np.float32([.945,.975,1.0]);o=rgb*A+bg*(1-A);o=o*VG+GR[(i+n)%6][...,None];return o.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>2:
        I=[]
        for q in sys.argv[2].split(','):
            n,i=(int(v) for v in q.split('.'));I.append(cv2.resize(frame(i,n),(640,360),interpolation=cv2.INTER_AREA))
        while len(I)%3:I.append(I[0]*0)
        cv2.imwrite('z.jpg',np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]),[1,92]);sys.exit()

    from multiprocessing import Pool
    J=[(i,n) for n in range(len(SH)) for i in range(round(SH[n][1]*FPS))];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','v_.mp4'],stdin=subprocess.PIPE);cv2.setNumThreads(1)
    with Pool(4) as q:
        for m in q.starmap(frame,J,chunksize=6):p.stdin.write(m.tobytes())
    p.stdin.close();p.wait();print(len(J),'frames')
