import sys,re,subprocess;exec(open('garden.py').read().split("Person((1.20")[0]) if sys.argv[1]=='plate' else exec("from sets import *;import time;t0=time.time()")
import cv2
FPS=25;K_=1.08;W,H=int(1920*K_),int(1080*K_);ss=lambda x:(lambda u:u*u*(3-2*u))(min(1,max(0,x)))
def back(x,o=1.4):x=min(1,max(0,x));return 1+(o+1)*(x-1)**3+o*(x-1)**2   # arrives, goes a touch past, settles
def key(t,L):   # [(time,value,seconds to get there)]
    v=np.asarray(L[0][1],float)
    for T,q,d in L[1:]:
        if t>=T:v=v+(np.asarray(q,float)-v)*back((t-T)/d)
    return v
_e={}
def env(f):
    if f not in _e:x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/{f}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(x)//160;r=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1));r=np.convolve(r,np.ones(4)/4,'same');_e[f]=r/np.percentile(r[r>.01],90)
    return _e[f]
def say(f,a,b,t,mc=.6):   # mouth from the voice
    if not 0<=t<b-a:return (0.,1.,mc)
    i=int((a+t)*100);e=float(env(f)[min(i,len(env(f))-1)]);j=int(t*9);w=(1.05,.72,1.15,.85,1.0,.62)[j%6];return (min(1.1,e*(.85,.6,.95,.75)[j%4]),w,mc)
def blink(t,at,base):
    for q in at:
        if 0<=t-q<.20:return base if not .03<t-q<.15 else -9
    return base
R0=dict(lh=(-.152,-.018,.345),rh=(.152,-.018,.345))
def dad(t,lh,rh,face,yaw=0,pitch=0,roll=0,lean=0,turn=12,hk=('open','open'),pos=(1.20,-.55,0),le=(-.5,.35,-1),re=(.5,.35,-1)):
    b=math.sin(t*3.0)*.0025;return Person(pos,turn,1.72,**DAD,face=dict(dict(bc='4A2C20'),**face),pose=dict(lh=tuple(np.asarray(lh)+A(0,0,b)),rh=tuple(np.asarray(rh)+A(0,0,b)),le=le,re=re,lhk=hk[0],rhk=hk[1],yaw=yaw+math.sin(t*1.7)*1.2,pitch=pitch+math.sin(t*2.3+1)*.8,roll=roll,lean=lean,hip=(0,0,.325+b)))
def kid(t,face,yaw=0,pitch=0,roll=0,sway=0,rh=(.150,-.055,.395),turn=28,lean=0):
    b=math.sin(t*3.2+1)*.0025;return Person((.12,-1.05,0),turn,1.24,line=.0088,**INKU,sway=sway+math.sin(t*2.6)*.06,face=dict(dict(scar=1,nick=1),**face),pose=dict(lh=(-.152,-.03,.345+b),rh=tuple(np.asarray(rh)+A(0,0,b)),re=(1,.4,-.1),rhk='fist',yaw=yaw,pitch=pitch,roll=roll+math.sin(t*1.9)*.8,lean=lean,hip=(0,0,.325+b)))
def q1(t):
    lh=key(t,[(0,(-.150,-.03,.36),0),(.10,(-.285,-.10,.535),.34),(1.45,(-.215,-.11,.44),.30)]);rh=key(t,[(0,(.150,-.03,.36),0),(.10,(.285,-.10,.535),.34),(1.45,(.300,-.06,.50),.30)]);tk=t-.12
    dad(t,lh,rh,dict(eyes=blink(t,(.95,2.35),float(key(t,[(0,.6,0),(.1,1.05,.2),(1.4,.75,.2)]))),brow=float(key(t,[(0,.2,0),(.1,1.1,.25),(1.5,.7,.3)])),ang=-16,look=(float(key(t,[(0,-.5,0),(1.45,.7,.2),(2.3,-.5,.2)])),0),mouth=say('dad',.16,2.80,tk,.2)),yaw=float(key(t,[(0,-8,0),(1.42,20,.35),(2.25,-10,.35)])),roll=float(key(t,[(0,0,0),(.1,-7,.35),(1.45,4,.35)])),pitch=float(key(t,[(0,4,0),(.1,-4,.3),(1.45,2,.3)])))
    kid(t,dict(eyes=.30,mouth='flat',look=(.5,.3)),yaw=20,pitch=-10)
def q2(t):kid(t,turn=6,face=dict(eyes=blink(t,(.62,),.30),brow=float(key(t,[(0,0,0),(.72,.55,.2)])),ang=4,mouth='flat',look=(float(key(t,[(0,.0,0),(.14,.75,.12),(.66,-.35,.12)])),0)),yaw=float(key(t,[(0,-14,0),(.12,20,.28),(.66,-24,.28)])),roll=float(key(t,[(0,0,0),(.66,-5,.3)])),sway=float(key(t,[(0,0,0),(.16,.75,.12),(.32,-.35,.22),(.55,0,.2),(.68,-.7,.12),(.84,.3,.2)])))
def q3(t):
    tk=t-.06;rh=key(t,[(0,(.150,-.05,.36),0),(1.05,(.295,-.12,.60),.28)]);lh=key(t,[(0,(-.150,-.05,.36),0),(.04,(-.120,-.17,.50),.26),(1.05,(-.150,-.06,.38),.28)])
    dad(t,lh,rh,dict(eyes=blink(t,(1.0,),float(key(t,[(0,.45,0),(1.05,.95,.2)]))),brow=float(key(t,[(0,.2,0),(.3,.9,.2),(1.1,.6,.2)])),ang=float(key(t,[(0,0,0),(1.1,-8,.2)])),look=(float(key(t,[(0,-.5,0),(1.05,.6,.15),(1.85,-.5,.15)])),-.15),mouth=say('dad',4.32,6.60,tk,.9)),yaw=float(key(t,[(0,-16,0),(1.03,16,.3),(1.8,-14,.3)])),pitch=float(key(t,[(0,7,0),(.25,13,.2),(.55,5,.25)])),roll=float(key(t,[(0,-4,0),(1.05,5,.3)])),hk=('open','open'))
def q5(t):
    tk=t-.05;n=.0;kid(t,turn=4,face=dict(eyes=blink(t,(1.42,),float(key(t,[(0,.30,0),(1.75,.12,.25)]))),brow=float(key(t,[(0,.1,0),(1.75,.5,.2)])),ang=float(key(t,[(0,6,0),(1.75,-2,.2)])),look=(float(key(t,[(0,.6,0),(.95,.35,.15),(1.72,-.0,.15)])),.1),mouth=say('inku',.10,3.02,tk,-.15)),yaw=float(key(t,[(0,18,0),(.95,10,.3),(1.75,-22,.35)])),pitch=float(key(t,[(0,-8,0),(.7,-3,.2),(1.0,-9,.25),(2.35,4,.2),(2.6,-4,.25)])),roll=float(key(t,[(0,0,0),(1.75,6,.3)])),sway=float(key(t,[(0,.2,0),(.72,-.3,.15),(1.0,.2,.2),(1.78,-.7,.14),(1.95,.35,.22),(2.3,0,.25)])))
def q6(t):
    tk=t-.08;rh=key(t,[(0,(.150,-.05,.36),0),(.05,(.040,-.125,.500),.30),(1.75,(.055,-.130,.512),.18)]);dad(t,(-.150,-.04,.35),rh,dict(eyes=blink(t,(1.05,),float(key(t,[(0,.75,0),(1.2,.45,.3)]))),brow=float(key(t,[(0,.4,0),(.5,1.0,.3)])),ang=-14,look=(-.45,-.25),mouth=say('dad',7.98,10.62,tk,.8)),yaw=-16,pitch=float(key(t,[(0,2,0),(.05,9,.4),(1.75,14,.2),(2.1,8,.3)])),roll=float(key(t,[(0,0,0),(1.1,-6,.4)])),lean=float(key(t,[(0,0,0),(.05,5,.5)])),hk=('relax','fist'),re=(1,.2,-.6))
def q7(t):
    dad(t,(-.150,-.04,.35),(.040,-.125,.500),dict(eyes='happy',brow=.8,mouth='smile'),yaw=-14,pitch=6,roll=-5,hk=('relax','fist'),re=(1,.2,-.6))
    kid(t,dict(eyes=blink(t,(.95,),float(key(t,[(0,.30,0),(.35,.05,.25)]))),brow=-.1,ang=0,mouth='flat',look=(float(key(t,[(0,.4,0),(.32,0,.14)])),0)),turn=12,yaw=float(key(t,[(0,24,0),(.32,-12,.35)])),sway=float(key(t,[(0,0,0),(.36,-.7,.14),(.52,.35,.2),(.78,0,.2)])))
SH=dict(q1=(2.92,q1,(1.20,-4.35,1.24),(1.62,.3,1.10),32,3.8,5.),q2=(1.12,q2,(.02,-2.85,1.04),(.10,-1.05,.99),44,1.8,2.8),q3=(2.40,q3,(1.16,-2.75,1.40),(1.26,-.5,1.35),41,2.2,2.8),q4=(.80,None,(1.85,-2.0,1.18),(3.05,.55,.95),40,3.,4.),q5=(3.05,q5,(.02,-2.85,1.04),(.10,-1.05,.99),44,1.8,2.8),q6=(2.85,q6,(1.04,-2.55,1.40),(1.18,-.5,1.35),42,2.,2.8),q7=(1.45,q7,(.62,-4.35,1.18),(.72,-.7,1.02),36,3.6,4.));ORDER='q1 q2 q3 q4 q5 q6 q7'.split()
def cam(e,g,l):
    S=bpy.context.scene;c=bpy.data.cameras.new('c');c.lens=l;o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=e;o.rotation_euler=(Vector(g)-Vector(e)).to_track_quat('-Z','Y').to_euler();S.camera=o;return c
if __name__=='__main__':
    m=sys.argv[1];out=sys.argv[2];os.makedirs(out,exist_ok=True)
    if m=='plate':
        for n in sys.argv[4:]:
            T,f,e,g,l,fo,fs=SH[n];S=bpy.context.scene;a=set(S.objects);f(T*.5) if f else 0;new=[o for o in S.objects if o not in a]
            for o in new:o.visible_camera=False
            t1=time.time();shoot(e,g,l,f'{out}/{n}.png',W,H,int(sys.argv[3]),fo,fs);print(n,round(time.time()-t1,1),flush=True);[bpy.data.objects.remove(o) for o in new]
    else:   # people only, on glass
        k,N_,st=(int(q) for q in sys.argv[3:6]);reset();S=bpy.context.scene;r=S.render;r.engine='CYCLES';S.cycles.samples=14;S.cycles.use_denoising=False;S.cycles.use_adaptive_sampling=False;S.cycles.max_bounces=2;S.cycles.transparent_max_bounces=16;r.film_transparent=True;S.view_settings.view_transform='Standard';r.image_settings.color_mode='RGBA';r.resolution_x,r.resolution_y=W,H;r.threads_mode='FIXED';r.threads=int(sys.argv[6]);J=[(n,i) for n in ORDER if SH[n][1] for i in range(0,round(SH[n][0]*FPS),st)];cn=None
        for n,i in J[k::N_]:
            p=f'{out}/{n}_{i:03d}.png'
            if os.path.exists(p):continue
            T,f,e,g,l,_,_=SH[n]
            if cn!=n:cam(e,g,l);cn=n
            a=set(S.objects);f(i/FPS);r.filepath=p;bpy.ops.render.render(write_still=True);new=[o for o in S.objects if o not in a];ms=[o.data for o in new];[bpy.data.objects.remove(o) for o in new];[bpy.data.meshes.remove(q) for q in ms if q.users==0]
        print('done',k,flush=True)
