"""THE DIRECTOR.  A scene is a list of beats: a line, and the shots that play while it is said.  Lengths come from the voices, so a new voice re-times everything.
   sNN.py still [shots..] | seg a b (every b-th shot from a) | list"""
import sys;_AR=sys.argv[:];sys.argv=['x'];from thC import *;from thC import _i,_cr,_x,_y;import thA,thB,thC;from gerald import *;import gerald as _gm;sys.argv=_AR
from thB import hb,bag,sword_,gz,smp,photo,bicorne
FV='../film/vo/';LINES={k:(w,t) for k,w,t in json.load(open('../film/lines.json'))};_ln={}
def ln(k):
    if k not in _ln:_ln[k]=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',FV+k+'.wav'],capture_output=True,text=True).stdout or 0) or len(LINES[k][1])/15.
    return _ln[k]
_en={}
def env_(k):
    if k not in _en:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',FV+k+'.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=max(1,len(x)//160)
        if len(x)<400:_en[k]=np.zeros(4)
        else:r=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1));r=np.convolve(r,np.ones(4)/4,'same');_en[k]=r/np.percentile(r[r>.01],90)
    return _en[k]
CUR=dict(t0=0.,vo={})
def lev(k,t):   # how loud somebody is talking, now
    if k not in CUR['vo']:return 0.
    u=t+CUR['t0']-CUR['vo'][k];q=env_(k);j=int(u*100);return float(q[j]) if 0<=j<len(q) else 0.
def mouth(k,t,sm=.3,rest='flat'):
    if k not in CUR['vo']:return rest
    u=t+CUR['t0']-CUR['vo'][k]
    if not 0<=u<ln(k):return rest
    e=lev(k,t);j=int(u*9);o=min(1.,e*(.9,.6,1.,.7)[j%4]);return (o,(1.05,.75,1.15,.85,1.,.65)[j%6],sm)
# ---------------------------------------------------------------- hands
HG=dict(side=dict(lh=(-.145,.41),rh=(.145,.41),lk='relax',rk='relax'),clasp=dict(lh=(-.05,.45),rh=(.05,.45),lk='relax',rk='relax'),fold=dict(lh=(.072,.530),rh=(-.066,.500),lk='fist',rk='fist'),hips=dict(lh=(-.135,.43),rh=(.135,.43),lk='fist',rk='fist'),
 chin=dict(rh=(.045,.690),rk='fist',rtop=1,lh=(-.06,.46),lk='relax'),shrug=dict(lh=(-.215,.560),rh=(.215,.560),lk='open',rk='open',la=125,ra=55),desk=dict(lh=(-.085,.470),rh=(.085,.470),lk='flat',rk='flat'),point=dict(rh=(.205,.600),rk='point',ra=12,lh=(-.10,.42),lk='relax'),pointl=dict(lh=(-.205,.600),lk='point',la=168,rh=(.10,.42),rk='relax'),
 up=dict(rh=(.215,.640),rk='point',ra=82,lh=(-.10,.42),lk='relax'),cheeks=dict(lh=(-.150,.725),rh=(.150,.725),lk='flat',rk='flat',ltop=1,rtop=1,le=1,re=-1),fists=dict(lh=(-.07,.47),rh=(.07,.47),lk='fist',rk='fist'),hold=dict(lh=(-.085,.505),rh=(.085,.505),lk='grip',rk='grip'),wave=dict(rh=(.225,.700),rk='open',ra=80,lh=(-.10,.42)),
 chest=dict(rh=(.010,.545),rk='flat',lh=(-.10,.42)),yay=dict(lh=(-.215,.80),rh=(.215,.80),lk='fist',rk='fist'),pock=dict(lh=(-.058,.440),rh=(.058,.440),lk='fist',rk='fist'),offer=dict(rh=(.215,.560),rk='flat',ra=8,re=-1,lh=(-.06,.46),lk='fist'),back=dict(lh=(-.05,.43),rh=(.05,.43),lback=1,rback=1),gasp=dict(lh=(-.17,.700),rh=(.17,.700),lk='open',rk='open',la=110,ra=70))
DEF=dict(tilt=0.,hy=0.,lid=1.,brow=0.,lean=0.,pitch=0.,hx=0.,look=(0.,0.),lh=(-.145,.41),rh=(.145,.41),squash=0.,bob=0.,ang=0.,eye=1.,red=0.)
def _hg(p):
    p=dict(p)
    if 'g' in p:q=dict(HG[p.pop('g')]);q.update(p);p=q
    return p
def pose(t,d,K):   # K: first a dict, then (when 0..1 of the shot, dict[, how long])
    P=_hg(K[0]) if K else {}
    for q in K[1:]:
        f,n=q[0],_hg(q[1]);du=q[2] if len(q)>2 else .17;a=f*d if f<=1 else f-1;u=(t-a)/du
        if u<=0:
            continue
        e=over(min(1.,u))
        for k,v in n.items():
            if isinstance(v,(int,float)) and not isinstance(v,bool) and isinstance(P.get(k,DEF.get(k)),(int,float)):o=P.get(k,DEF.get(k,v));P[k]=o+(v-o)*e
            elif isinstance(v,tuple) and isinstance(P.get(k,DEF.get(k)),tuple) and len(v)==2:o=P.get(k,DEF.get(k));P[k]=tuple(a_+(b_-a_)*e for a_,b_ in zip(o,v))
            else:P[k]=v
    return P
def blinks(t,ph):u=(t+ph*.73)%2.9;return 0<=u<.13
def A(P,X,Y,H_,*K,say=None,sm=.3,rest=None,mv=(0,0),fx=None,blur=0,ph=None,still=0,shadow=0,w=None,walk=0,dist=None,**k):
    """somebody.  X,Y: where their feet are on the page (often below it); w=(cams,key,x,y): in the room instead.  mv: how far they drift in the shot."""
    ph=(X*.013+H_*.007)%6.3 if ph is None else ph
    def f(s,t,i,d):
        p=pose(t,d,(k,)+K if not K or not isinstance(K[0],dict) else (dict(k,**K[0]),)+K[1:]);e=lev(say,t) if say else 0.;x,y,h=X,Y,H_
        if w:cams,key,wx,wy=w;x,y,q=proj(wx+mv[0]*t/d,wy+mv[1]*t/d,0,**cams[key]);h=H_*q
        else:x+=mv[0]*ez(t/d);y+=mv[1]*ez(t/d)
        if walk:g=dict(walkf(t+ph,walk)) if abs(walk)<10 else stride(.05+(t+ph)*.62,1 if walk>0 else -1);[g.pop(z,0) for z in p if z in('lh','rh','hy','by','tilt')];p={**g,**p}
        p.setdefault('by',p.get('hy',0.)*.42 if abs(p.get('hy',0.))<100 else p.get('hy',0.));m=p.pop('mouth',None) or rest or 'flat'
        if say:m=mouth(say,t,sm,m)
        if not still:   # nobody is a statue.  talking heads swing, dip and lean with what they are saying
            E=min(1.,sum(lev(say,t-q) for q in(0.,.09,.18,.27))*.45) if say else 0.;h0=p.get('hy',0.)
            if abs(h0)<100:p['hy']=h0+2.6*math.sin(t*1.9+ph*2)+E*(7.5*math.sin(t*4.6+ph)+4.*math.sin(t*7.7+ph*3))
            p['pitch']=p.get('pitch',0.)+.010*math.sin(t*2.3+ph)+E*.045*math.sin(t*6.1+ph)
            if E and abs(h0)<100:p['lean']=p.get('lean',0.)+E*1.8*math.sin(t*3.3+ph)
            if E and not fx and not walk:
                for z,s_ in(('lh',0.),('rh',.5)):
                    v=p.get(z)
                    if v is not None and len(v)==2:p[z]=(v[0],v[1]+E*.020*math.sin(t*6.3+ph+s_))
        if not still:p['tilt']=p.get('tilt',0.)+2.1*math.sin(t*2.7+ph)+3.0*min(1,e)*math.sin(t*8.+ph);p['bob']=p.get('bob',0.)+.0025*math.sin(t*3.3+ph)+.006*min(1,e);p['sway']=p.get('sway',.05*math.sin(t*4.1+ph)+.05*min(1,e)*math.sin(t*9));p['cord']=p.get('cord',.004*math.sin(t*4.4+ph))
        if blinks(t,ph) and isinstance(p.get('lid',1.),(int,float)) and not p.get('nob'):p['lid']=.05
        p.pop('nob',0);F=fx(t,d) if fx else None;s.put(P,x,y,h,fx=F,shadow=shadow,blur=blur,mouth=m,**p)
    return f
def GE(x,y,k,*K,say=None,sm=0.,arm=None,coat=0,**c):   # gerald
    D=dict(neck=.9,turn=.3,lid=.6,look=(0.,0.),brow=0.,ang=0.,tilt=0.)
    def f(s,t,i,d):
        q={**D,**c,**(K[0] if K and isinstance(K[0],dict) else {})};K_=(q,)+tuple(K[1:] if K and isinstance(K[0],dict) else K);p=pose(t,d,K_);m=mouth(say,t,sm,p.pop('mouth','flat')) if say else p.pop('mouth','flat');e=lev(say,t) if say else 0.;p['ang']=p.get('ang',0)+1.5*math.sin(t*2.1)+2.5*min(1,e)*math.sin(t*7);b=1 if blinks(t,x*.01) else 0;ar=arm(t,d) if arm else None
        s.prop(lambda c_:(gz(c_,x,y,k),gerald(c_,x,y,k,t,mouth=m,nod=.5*min(1,e),arm=ar,blink_=b,**p)))
    return f
def PR(g,blur=0):return lambda s,t,i,d:s.prop(lambda c:g(c,t,d),blur)
def FR(*polys):return lambda s,t,i,d:[front(s,s.bg0,p(t) if callable(p) else p) for p in polys]
def hull(cams,key,c,h):P=np.float32([proj(c[0]+a*h[0],c[1]+b*h[1],c[2]+e*h[2],**cams[key])[:2] for a in(-1,1) for b in(-1,1) for e in(-1,1)]);return cv2.convexHull(P)[:,0]
def GL(x,y,r,col,a=.5):   # a pool of light
    def f(s,t,i,d):g=np.exp(-(((_x-x)/r)**2+((_y-y)/(r*.8))**2))*a;s.im=s.im+np.float32(col)[None,None]*g[...,None]
    return f
def VG(a=.5,col=(70,20,40)):
    def f(s,t,i,d):v=(((_x-960)/1100)**2+((_y-540)/720)**2).clip(0,1)**1.3*a;s.im=s.im*(1-v[...,None])+np.float32(col)*v[...,None]
    return f
def SH(tx,ty):return lambda s,t,i,d:None
def ST(bg,cam_,*acts,tint=DAY,refl=0.,old=0,crowd_blur=0,free=0,shake=None):
    """a set-up.  bg: picture or function of the frame number.  cam_=(zoom from, to, x, y[, tilt from, to])   free: people do not move with the camera"""
    def f(t,i,d):
        b=bg(i) if callable(bg) else bg;z0,z1,cx,cy=cam_[:4];r0,r1=(cam_[4:]+(0.,0.))[:2] if len(cam_)>4 else (0.,0.);cx=cx if not isinstance(cx,tuple) else cx[0]+(cx[1]-cx[0])*ez(t/d);cy=cy if not isinstance(cy,tuple) else cy[0]+(cy[1]-cy[0])*ez(t/d);dx,dy=(shake(t,d) if shake else (0,0));im,M=cam(b,z0+(z1-z0)*ez(t/d)+.012*t,cx,cy,dx,dy,rot_=r0+(r1-r0)*ez(t/d));s=Scn(im,None if free else M,tint);s.bg0=b;s.refl=refl
        for a in acts:
            if a:a(s,t,i,d)
        m=s.done();return old_(m,old) if old else m
    return f
def shk(at,a=14,f=70,k=9):return lambda t,d:(0,0) if t<at*d else (a*math.exp(-(t-at*d)*k)*math.sin((t-at*d)*f),a*.8*math.exp(-(t-at*d)*k)*math.cos((t-at*d)*f*.9))
class Reel:
    def __init__(s,name,mood='light',grade=1,tail=.0):s.n=name;s.S=[];s.vo={};s.t=0.;s.mood=mood;s.sfx=[];s.grade=grade;s.beds=[(0.,mood)]
    def beat(s,key,*shots,w=None,lead=.06,tail=.12,dur=None,hold=0.):
        """key: a line, or None for a beat nobody talks over.  shots: functions, or (function, (sound,at,..),..)"""
        D=(lead+ln(key)+tail+hold) if key else dur;w=w or [1]*len(shots);W_=sum(w)
        if key:s.vo[key]=s.t+lead
        for q,v in zip(shots,w):
            fn,*fx=q if isinstance(q,tuple) else (q,);d=max(8,round(D*v/W_*FPS))/FPS
            for z in fx:s.sfx.append((z[0],s.t+(z[1]*d if z[1]<=1 else z[1]-1))+tuple(z[2:]))
            s.S.append((fn,s.t,d,key));s.t+=d
    def bed(s,mood):s.beds.append((s.t,mood))
    def main(s):
        D='../film/out/'+s.n;os.makedirs(D,exist_ok=True);CUR['vo']=s.vo;a=sys.argv[1:] or ['list']
        def fr(j,t,i):fn,t0,d,_=s.S[j];CUR['t0']=t0;return fn(t,i,d).clip(0,255).astype(np.uint8)
        lut=np.interp(np.arange(256)/255.,(0,.25,.5,.75,1),(0,.185,.435,.715,.985))*255
        def gr(m):
            if not s.grade:return m
            x=lut[m].astype(np.float32);g=x.mean(2,keepdims=True);x=g+(x-g)*.90;x[...,0]+=5;return x.clip(0,255).astype(np.uint8)
        if a[0]=='list':print(s.n,len(s.S),'shots',round(s.t,1),'s',round(s.t/len(s.S),2),'each');json.dump(dict(vo=s.vo,sfx=s.sfx,beds=s.beds,len=s.t,shots=[(t0,d,k) for _,t0,d,k in s.S]),open(D+'/tl.json','w'))
        if a[0]=='still':
            J=[int(q) for q in a[3:]] if len(a)>3 else range(len(s.S))
            for j in list(J)[int(a[1])::int(a[2])]:
                d=s.S[j][2];t=d*.55
                try:cv2.imwrite(f'{D}/q{j:02d}.jpg',cv2.resize(gr(fr(j,t,int(t*FPS))),(640,360),interpolation=cv2.INTER_AREA),[1,90])
                except Exception as e:import traceback;print('SHOT',j,repr(e)[:200],traceback.format_exc().strip().split('\n')[-3][:160],flush=True)
        if a[0]=='seg':
            for j in range(int(a[1]),len(s.S),int(a[2])) if len(a)<4 else [int(q) for q in a[3:]][int(a[1])::int(a[2])]:
                d=s.S[j][2];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-threads','1','-pix_fmt','yuv420p',f'{D}/_{j:02d}.mp4'],stdin=subprocess.PIPE)
                for i in range(round(d*FPS)):p.stdin.write(gr(fr(j,i/FPS,i)).tobytes())
                p.stdin.close();p.wait();os.replace(f'{D}/_{j:02d}.mp4',f'{D}/{j:02d}.mp4');print(j,flush=True)
def sheet(n,o='z.jpg',cols=6):
    import glob;F=sorted(glob.glob(f'../film/out/{n}/q*.jpg'));I=[]
    for q in F:m=cv2.resize(cv2.imread(q),(400,225),interpolation=cv2.INTER_AREA);cv2.putText(m,q[-6:-4],(6,20),0,.6,(0,0,0),4);cv2.putText(m,q[-6:-4],(6,20),0,.6,(255,255,255),2);I.append(m)
    while len(I)%cols:I.append(np.zeros((225,400,3),np.uint8))
    cv2.imwrite(o,np.vstack([np.hstack(I[i:i+cols]) for i in range(0,len(I),cols)]),[1,90])
