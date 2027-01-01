"""A few moving seconds in the clean look.   toim.py - shot:frame.. | seg shot,.. | tl"""
import sys;AV=sys.argv[:];sys.argv=['x'];exec(open('toif.py').read().split("def g1():")[0]);sys.argv=AV;import json,subprocess,math
import mumtest as MT
CUE=dict(a3=('narS',5.02,6.40),t1=('tifS',.0,2.10),p1=('posS',.16,1.78),a4=('narS',7.66,8.68));MT.CUE.update(CUE);say=MT.say;FPS=25
ORDER=[('S1',1.80),('S2',2.12),('S3',1.20),('S4',2.00)];D=dict(ORDER);VO=[('a3','S1',.04),('t1','S2',.0),('a4','S3',.08),('p1','S4',.16)]
T=dict(m=Toi(**MUMT),t=Toi(**TIFT),i=Toi(**INKU),p=Toi(**POST),b=Toi(**CRW[7]));_c={}
def crowded(key,f,cm,spots,mood,seed,n=6,blur=.8,tint=WARM):   # the people behind: six drawings that loop, so nobody is ever a statue
    def get(i):
        k=(key,i%n)
        if k not in _c:
            s=Scene(plate(f,blur),None,tint);r=np.random.default_rng(seed);a=2*math.pi*(i%n)/n;L=sorted([((x-cm['e'][0])**2+(y-cm['e'][1])**2,j,x,y) for j,(x,y) in enumerate(spots)],reverse=True);R=[(r.random(),r.uniform(-5,5),r.uniform(1.62,1.80),r.uniform(0,6.28)) for _ in spots]
            for _,j,x,y in L:
                o=CRW[(j*5+seed)%len(CRW)];P=Toi(**o);q,tl,hm,ph=R[j];tx=proj(x,y,0,**cm)[0];sg=1 if tx<1000 else -1;kid=o.get('age')=='kid';w=math.sin(a+ph);p=dict(CLP) if q<.6 else dict(lh=(-.03,.66+.012*w),rh=(.06,.50),lk='fist') if q<.8 else dict(lh=(-.17,.42),rh=(.17,.42))
                if kid:p={z:((v[0],v[1]-.06) if isinstance(v,tuple) else v) for z,v in p.items()}
                e=dict(happy=dict(lid='happy',mouth=(.9+.2*w,1.1,.5) if j%2 else 'smile'),worry=dict(lid=1.,mouth='dot' if j%2 else 'wob',brow=.9,look=(.3*sg,.7)),calm=dict(lid=1.,mouth='smile' if j%2 else 'flat',look=(.5*sg,0)))[mood];s.world(P,x,y,1.28 if kid else hm,cm,turn=(.25+.25*q)*sg,tilt=tl+2.2*w,hx=.006*w,bob=.004*w,**p,**e)
            _c[k]=s.im
        return _c[k]
    return get
CR1=[(-1.9,.2),(-1.5,1.3),(-1.2,2.3),(-.5,3.1),(.25,3.6),(1.0,4.0),(1.75,4.2),(-2.5,1.9),(-2.2,3.2),(-1.2,4.3),(-.2,4.9),(2.5,5.0),(2.0,2.9)]
c1=crowded('a','../bld/ft/A.png',CA,CR1,'calm',3);c1b=crowded('b','../bld/ft/A.png',CA,CR1,'worry',3);c2=crowded('c','../bld/ft/B.png',CB,[(2.2,2.2),(3.1,2.6),(3.9,3.4),(1.2,3.2),(.4,4.2),(4.6,2.2),(2.6,4.4)],'calm',5,blur=1.4)
def S1(t,i,d):   # the shove
    h=.50;e=t-h;sk=0 if e<0 else 15*math.exp(-e*9);im,M=cam((c1 if e<.12 else c1b)(i//4),1.10+.05*ez(t/d)+(.04*over(e/.15) if e>0 else 0),925,580,sk*math.sin(e*70),sk*math.cos(e*64)*.7);s=Scene(im,M,WARM)
    q=act(t,[(0,0,dict(turn=-.35,lean=0,tilt=0.,look=(-.7,0),lid=.72,brow=.1,hx=0.,rh=(.20,.50),lh=(-.17,.46),ang=5)),(.08,.30,dict(lean=9,hx=.05,tilt=6.,lh=(-.05,.58))),(h-.11,.14,dict(lean=-13,tilt=-9.,lh=(-.215,.62))),(h+.30,.40,dict(lean=3,tilt=6.,lh=(-.10,.50)))]);X=kf(t,[(0,0,1270),(.18,h-.18,1082),(h+.12,.45,1230)]);ly=abs(math.sin(min(1,max(0,(t-.18)/(h-.18)))*math.pi))
    p=act(t,[(0,0,dict(turn=.0,lean=0,tilt=0.,look=(0,-.3),lid=1.,brow=.1,rh=(.10,.50),lh=(-.17,.42),lft=(-.055,0),rft=(.055,0))),(h,.16,dict(lean=-22,tilt=-14.,look=(.8,.6),brow=1.2,rh=(.04,.70),lh=(-.30,.70),arc=.2)),(h+.36,.38,dict(lean=3,tilt=4.,look=(.2,.9),rh=(.12,.54),lh=(-.22,.50))),(h+.85,.3,dict(lean=0,tilt=0.,look=(.6,0),brow=.1))]);xm=800-64*ez(e/.3) if e>0 else 800
    if 0<e<.5:p['rft']=(.055+.03*math.sin(e*6),.11*math.sin(min(1,e/.42)*math.pi))
    u=max(0,e-.02);air_=0<u<.86
    s.put(T['t'],X,1085,900,mouth='grin',lk='fist',rk='grip',le=1,sway=.2*math.sin(t*9)*math.exp(-abs(e)*2),lft=(-.055,.05*ly),rft=(.055,0),fx=lambda c,P:spoon(c,*handpt(P,q['rh']),1.0,-10),**q)
    s.put(T['m'],xm,1070,900,mouth='flat' if e<0 else (.9,.9,-.2) if e<.55 else 'smile',lk='relax' if e<0 else 'open',rk='grip',sway=0 if e<0 else -.4*math.exp(-e*3)*math.cos(e*11),fx=lambda c,P:spoon(c,*handpt(P,p['rh']),1.0,-6,0 if air_ else 1),**p)
    if air_:S,c=s.canvas();x,y=handpt(T['m'],(.12,.54));c.save();c.translate(x+80-20*u,y-30-620*u*(1-u/.86)*1.5);c.rotate(520*u);z=skia.Path();z.addOval(skia.Rect(-19,-26,19,26));pp(c,z,'F4E6CC',4.5);c.restore();s.over(S)
    s.put(T['b'],150-10*t,1560,1500,back=1,turn=.3,shadow=0,tilt=4 if e<0 else 4-8*math.exp(-e*3),lh=(-.17,.42),rh=(.19,.44),bob=0 if e<0 else .012*math.exp(-e*6));return s.done()
def S2(t,i,d):   # oops
    im,M=cam(cv2.GaussianBlur(c1b(i//4),(0,0),3) if ('bl',i//4%6) not in _c else _c['bl',i//4%6],1.55+.08*ez(t/d),1180,520);_c.setdefault(('bl',i//4%6),cv2.GaussianBlur(c1b(i//4),(0,0),3));s=Scene(im,M,WARM);p=act(t,[(0,0,dict(turn=-.45,tilt=-5.,lean=4,look=(-.8,0),lid=.8,brow=.5,rh=(.06,.50),lh=(-.10,.48))),(.02,.26,dict(turn=-.25,tilt=8.,lean=-2,lid=1.,brow=1.,lh=(-.045,.70),arc=.2)),(.78,.34,dict(tilt=-7.,lid=.62,brow=.2,look=(-.7,-.1),lh=(-.28,.60),lean=3)),(1.45,.3,dict(tilt=4.,lid=.55))]);s.put(T['t'],1190,1500,1130,shadow=0,mouth=say('t1',.0,t,.3,'smirk'),lk='relax' if t<.78 else 'open',ang=5,sway=.14*math.sin(t*5),cord=.006*math.sin(t*5),**p);return s.done()
def S3(t,i,d):   # mum smiles
    im,M=cam(plate('../bld/ft/K.png',0),1.05+.07*ez(t/d),950,540);s=Scene(im,M,WARM);w=math.sin(t*3);s.put(Toi(**CRW[8]),1690,1180,860,turn=-.35,shadow=0,mouth='dot',brow=.9,look=(-.7,0),blur=2.,tilt=2*w,**CLP);s.put(Toi(**CRW[2]),1480,1170,900,turn=-.3,shadow=0,mouth='flat',brow=.6,look=(-.7,0),blur=2.,tilt=-2*w,**CLP)
    p=act(t,[(0,0,dict(turn=.35,tilt=4.,look=(.7,0),lid=1.,brow=.4,ang=0)),(.12,.45,dict(turn=.15,tilt=-4.,look=(.4,0),lid=.60,brow=.0,ang=7))]);s.put(T['m'],760,1790,1560,mouth='smile',shadow=0,lh=(-.04,.53),rh=(.05,.55),sway=.05*math.sin(t*4),**p);return s.done()
def S4(t,i,d):   # is that music
    im,M=cam(c2(i//4),1.50+.08*ez(t/d),1190,560);s=Scene(im,M,WARM);p=act(t,[(0,0,dict(turn=.10,tilt=2.,look=(.1,-.2),brow=.1,lid=.85)),(.55,.25,dict(turn=.05,tilt=-4.,look=(0,.5),brow=1.,lid=1.)),(1.15,.35,dict(turn=-.35,look=(-.9,0),tilt=5.))]);q=act(t,[(0,0,dict(turn=.05,tilt=0.,look=(.0,.1),brow=.2,pitch=0.,lh=(-.05,.44),rh=(.05,.45))),(.06,.34,dict(turn=-.25,tilt=7.,look=(-.4,1.),brow=.8,pitch=.06,rh=(.225,.665),arc=.25)),(1.30,.35,dict(turn=-.45,look=(-.9,0),pitch=0.,rh=(.08,.50)))])
    s.put(T['i'],1020,1180,860,mouth='flat' if t<.6 else 'dot',lh=(-.05,.46),rh=(.05,.44),sway=.06*math.sin(t*4),cord=.005*math.sin(t*4),**p);s.put(T['p'],1420,1190,840,mouth=say('p1',.16,t,.1,'dot'),rtop=1,re=-1 if .15<t<1.4 else 1,rk='point' if .15<t<1.4 else 'relax',ra=80 if .15<t<1.4 else None,cord=.005*math.sin(t*5),**q);return s.done()
if __name__=='__main__':
    if AV[1]=='-':
        for q in AV[2:]:n,i=q.split(':');cv2.imwrite(f'mt/{n}_{int(i):03d}.jpg',globals()[n](int(i)/FPS,int(i),D[n]).clip(0,255).astype(np.uint8),[1,94])
    if AV[1]=='tl':json.dump(dict(L=ORDER,CUE=CUE,VO=VO),open('tl_toi.json','w'))
    if AV[1]=='seg':
        os.makedirs('sg2',exist_ok=True)
        for n in AV[2].split(','):
            p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-threads','1','-pix_fmt','yuv420p',f'sg2/{n}.mp4'],stdin=subprocess.PIPE)
            for i in range(round(D[n]*FPS)):p.stdin.write(globals()[n](i/FPS,i,D[n]).clip(0,255).astype(np.uint8).tobytes())
            p.stdin.close();p.wait();print(n,flush=True)
