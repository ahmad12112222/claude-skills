"""A THOUSAND YEARS OLD: the people, the props and the stage.   Style measured off TOI, everybody in it is ours."""
import sys;_A=sys.argv[:];sys.argv=['x'];exec(open('toif.py').read().split("def g1():")[0]);import json,subprocess,math
import mumtest as MT;from gait import gait;import art9;from art9 import pear,ruff,P_,fl;sys.argv=_A
FPS=25;BL='../bld/';LC=dict(json.load(open('../nv/th.json')))
def _env(f):
    if f not in MT._e:x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{BL}vo/th_{f}.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(x)//160;r=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1));r=np.convolve(r,np.ones(4)/4,'same');MT._e[f]=r/np.percentile(r[r>.01],90)
    return MT._e[f]
MT.env=_env;MT.CUE.update({k:(k,0,v) for k,v in LC.items()});say=MT.say
# ---------------------------------------------------------------- people
from rig import Rig as Th,walkf
SCH=dict(legc='2E3560')
RUP=dict(age='kid',hair='slick',hairc='E9C25A',eye='3A7AC8',top='blazer',topc='26336E',tie='E2A62E',legc='8A8FA8',shoe=('5A2E22','5A2E22'),btn='F2C14E',bc='9A6A1E')
OZ=dict(age='kid',hair='mop',hairc='4A2A22',eye='8A5A2A',top='hoodie',topc='1F8F86',cord='F6E7C8',legc='3A3450',shoe=('F2A93C','F2A93C'),bag='E8843A')
TIL=dict(age='kid',hair='plait',hairc='B4502A',eye='3E8A5A',top='cardi',topc='E0A526',under='FBF2DC',legc='33406E',shoe=('7A2E3A','7A2E3A'),glasses=1,gc='2A1A5E',band='2F8AB8',lash=1)
FIN=dict(age='man',hair='sides',hairc='8E7A66',eye='5A6A4A',top='blazer',topc='7A5A3A',tie='2F6A5A',legc='4A4450',shoe=('3A2A22','3A2A22'),ears=1,glasses=1,tache='8E7A66')
CLS=[dict(age='kid',hair='bob',hairc='2E2A5A',top='cardi',topc='C8455A',legc='2E2E5A',shoe=('F6F3FA',)*2,lash=1),dict(age='kid',hair='afro',hairc='33232E',top='hoodie',topc='E07A2E',cord='FFF1D0',legc='3A4680',shoe=('F6F3FA',)*2,lash=1),dict(age='kid',hair='curt',hairc='5A3A26',top='jumper',topc='5A7FA8',legc='4A4058',shoe=('F6F3FA',)*2,bag='D8443A'),
dict(age='kid',hair='curls',hairc='D2602C',top='jumper',topc='6FA86A',check=1,legc='5A6484',shoe=('F6F3FA',)*2,glasses=1),dict(age='kid',hair='flat',hairc='2A2240',top='hoodie',topc='8A4FB8',cord='FFFFFF',legc='5A4638',shoe=('F6F3FA',)*2,ears=1),dict(age='kid',hair='long',hairc='E0B850',band='E2463E',top='jumper',topc='F0E4CC',stripe='3E7AB0',legc='3E5A8A',shoe=('E2463E',)*2,lash=1,bc='8A5A1E'),
dict(age='kid',hair='messy',hairc='7A4A2A',top='hoodie',topc='4A6A3A',cord='F0E4CC',legc='3A3450',shoe=('F6F3FA',)*2,bag='2F5A8A'),dict(age='kid',hair='puffs',hairc='3A2436',top='cardi',topc='E8709A',legc='4A4484',shoe=('3E8AD8',)*2,lash=1),dict(age='kid',hair='neat',hairc='3A2A3A',top='jumper',topc='B8363E',legc='4A4450',shoe=('5A3A2A',)*2,ears=1,glasses=1),
dict(age='kid',hair='bun',hairc='6A3A2A',top='hoodie',topc='2F9AA8',cord='FFE0A0',legc='2E3560',shoe=('F6F3FA',)*2,lash=1),dict(age='kid',hair='cap',hairc='5A4A3A',hatc='C8622E',top='jumper',topc='D8C090',legc='5A6484',shoe=('5A3A2A',)*2),dict(age='kid',hair='pony',hairc='3A2A50',band='F2C14E',top='hoodie',topc='D84A4A',cord='FFFFFF',legc='3A3450',shoe=('F6F3FA',)*2,lash=1)]
# ---------------------------------------------------------------- props
def vase(c,x,y,s,rot_=0,lw=5.5):   # foot at (x,y); tall, blue, with a band of pears
    c.save();c.translate(x,y);c.rotate(rot_);c.scale(s,s);z=skia.Path();z.moveTo(-34,0);z.cubicTo(-30,-26,-74,-70,-70,-128);z.cubicTo(-68,-176,-30,-182,-26,-214);z.cubicTo(-25,-226,-38,-234,-42,-246);z.lineTo(42,-246);z.cubicTo(38,-234,25,-226,26,-214);z.cubicTo(30,-182,68,-176,70,-128);z.cubicTo(74,-70,30,-26,34,0);z.close()
    c.save();c.clipPath(z,doAntiAlias=True);c.drawPaint(skia.Paint(Color=C('3E7FC0')));f=lambda p,col,a=1.,b=0:c.drawPath(p,skia.Paint(AntiAlias=True,Color=C(col,a),**(dict(MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,b)) if b else {})))
    r=skia.Path();r.addRect(skia.Rect(-90,-158,90,-96));f(r,'F4E7C6');[pear(c,q,-126,.34,0,0,3.6) for q in(-48,-8,32)];[c.drawLine(-90,q,90,q,skia.Paint(AntiAlias=True,Color=C('E8B03A'),StrokeWidth=6)) for q in(-162,-92,-20)];r=skia.Path();r.addOval(skia.Rect(28,-240,120,10));f(r,'14208A',.42,12);r=skia.Path();r.addRoundRect(skia.Rect(-56,-150,-44,-80),6,6);f(r,'FFFFFF',.75);r=skia.Path();r.addRoundRect(skia.Rect(-16,-214,-10,-190),3,3);f(r,'FFFFFF',.7);c.restore()
    c.drawPath(z,skia.Paint(AntiAlias=True,Color=C(LN_),Style=skia.Paint.kStroke_Style,StrokeWidth=lw/s,StrokeJoin=skia.Paint.kRound_Join));r=skia.Path();r.addOval(skia.Rect(-42,-254,42,-238));fl(c,r,'2A4E8A',lw/s*.9);c.restore()
def plaque(c,x,y,w,h,L,sz=40,rot_=0):
    c.save();c.translate(x,y);c.rotate(rot_);z=rr(-w/2,-h/2,w/2,h/2,10);pp(c,z,'E0A940',6);[c.drawCircle(a*(w/2-18),b*(h/2-18),6,skia.Paint(AntiAlias=True,Color=C('7A4A14'))) for a in(-1,1) for b in(-1,1)];n=len(L)
    for i,(q,k) in enumerate(L):F=skia.Font(skia.Typeface('Inter',skia.FontStyle.Bold()),sz*k);c.drawString(q,-F.measureText(q)/2,(i-(n-1)/2)*sz*1.25+sz*.34*k,F,skia.Paint(AntiAlias=True,Color=C('3A1E5A')))
    c.restore()
# ---------------------------------------------------------------- the stage
class Scn(Scene):
    refl=0.
    def put(s,P,x,y,Hp,fx=None,shadow=.42,blur=0,tint=None,**p):
        if s.refl and shadow:   # the wax on the floor gives a little of them back
            S,c=s.canvas();c.concat(skia.Matrix.MakeAll(1,0,0,0,-1,2*y-4,0,0,1));P.draw(c,x,y,Hp,shadow=0,**p);m=cv2.GaussianBlur(lay(S),(0,0),3.5);a=m[...,3:]/255*s.refl;s.im=s.im*(1-a)+m[...,:3]*s.t*s.refl
        super().put(P,x,y,Hp,fx,shadow,blur,tint,**p)
    def prop(s,f,blur=0,tint=None):S,c=s.canvas();f(c);s.over(S,tint,blur)
    def grade(s,con=1.04,rim=0):return s.done(con)
CAMS=dict(A=dict(e=(-3.6,-3.1,1.55),g=(2.0,2.1,1.32),ln=25),P=dict(e=(-.9,-2.0,1.50),g=(.05,4.0,1.72),ln=27),F=dict(e=(1.6,3.3,1.62),g=(-2.2,-2.4,1.18),ln=25),L=dict(e=(-.9,-1.6,.34),g=(1.7,1.6,.86),ln=27),V=dict(e=(.45,-.9,1.16),g=(1.55,2.4,1.10),ln=45),Q=dict(e=(3.6,-2.2,1.5),g=(-2.6,3.4,1.5),ln=27),K=dict(e=(-2.2,-1.6,1.45),g=(2.2,3.6,1.62),ln=42))
MU=(.945,.968,1.0)   # blue green red: warm afternoon indoors
def bgm(k,blur=0,gain=1.0,sat=1.04):return plate(f'{BL}mu2/{k}.png',blur,gain,sat)
_cr={}
def phone(c,x,y,k,r=0):c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);pp(c,rr(-34,-60,34,60,12),'3A3458',6);c.drawRoundRect(skia.Rect(-25,-48,25,48),5,5,skia.Paint(AntiAlias=True,Color=C('9AD8F0')));c.restore()
def note_(c,x,y,k,r,col):c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);pp(c,rr(-46,-62,46,62,6),col,6);c.drawRoundRect(skia.Rect(-26,-40,26,-16),4,4,skia.Paint(AntiAlias=True,Color=C('FBF2DC')));c.restore()
def hold(q,kind,col='D8643E',ang=(-.3,.95),flip=1):   # something small in a fist
    def f(c,P):
        o=P.P(V(q[0],q[1]+.03));(phone(c,o.x(),o.y(),.0011*P.k,8) if kind=='phone' else note_(c,o.x(),o.y(),.00125*P.k,-6,col));P.hand(V(*q),ang,'grip',flip,1.)
    return f
def busy_(j,a,tx,to=960):   # a room full of people minding their own business.  a goes round once a second
    w,w2=math.sin(a+j*1.9),math.sin(2*a+j*1.3);sg=1 if to>=tx else -1;k=j%7
    if k==0:return dict(hy=sg*64,by=sg*46,mouth=(.45+.4*w2,1.,.3),rh=(.14*sg+.02,.55+.03*w),rk='open',ra=90-sg*50,lh=(.04*sg,.44),brow=.3+.2*w,tilt=3*w)
    if k==1:return dict(hy=sg*18,by=sg*10,lid=.55,look=(.1*sg,-.9),pitch=-.10,mouth='flat',rh=(.045,.500),rk='grip',lh=(-.05,.455),fx=hold((.045,.500),'phone'),tilt=2+1.5*w)
    if k==2:return dict(back=1,hy=180-sg*(38+10*w),by=180-sg*12,lh=(-.14,.40),rh=(.14,.40))
    if k==3:return dict(hy=-sg*34,by=-sg*8,lid=.62,mouth='flat',lh=(.072,.530),rh=(-.066,.500),lk='fist',rk='fist',tilt=-3+1.5*w)
    if k==4:return dict(hy=sg*48,by=sg*22,mouth='smile',rh=(.060*sg+.02,.660+.006*w),rtop=1,rk='fist',lh=(.05*sg,.50),look=(.5*sg,.6),tilt=5*sg+1.5*w)
    if k==5:return dict(hy=-sg*58,by=-sg*40,mouth=(.3+.3*w2,.9,.3),lid='happy' if w>.5 else 1.,rh=(.12,.42),lh=(-.12,.42),tilt=3*w)
    return dict(hy=sg*26,by=sg*14,mouth='smile',rh=(.05,.515),lh=(-.05,.47),rk='grip',fx=hold((.05,.515),'book',('D8643E','3E8A6A','E8B03A')[j%3]),tilt=-3+1.5*w)
def toward(j,a,tx,to,up=0,gasp=1):   # everybody's head comes round to the same thing
    w=math.sin(a+j*1.9);d=max(-66,min(66,(to-tx)/7.));k=(j*3)%8;p=dict(hy=d+2*w,by=d*.55,pitch=.13*up,look=(.25*(1 if d>0 else -1)*(abs(d)>12),.5*up),brow=(.9 if gasp else .35)+.1*w,mouth=('dot' if j%3 else (.75,.9,-.1)) if gasp else 'flat',tilt=2*w+(j%3-1)*3,lh=(-.145,.40),rh=(.145,.40));sg=1 if d>=0 else -1
    if k==1:p.update(rh=(.045,.690),rtop=1,rk='fist',lh=(-.06,.46))
    if k==2:p.update(rh=(.17*sg,.72 if up else .60),rk='point',ra=(62 if sg>0 else 118) if up else (10 if sg>0 else 170),lh=(-.10,.42)) if sg>0 else p.update(lh=(-.17,.72 if up else .60),lk='point',la=118 if up else 170,rh=(.10,.42))
    if k==3:p.update(lh=(.072,.530),rh=(-.066,.500),lk='fist',rk='fist',lid=.75)
    if k==5:p.update(lh=(-.085,.700),rh=(.085,.695),ltop=1,rtop=1,lk='flat',rk='flat')
    if k==6:p.update(rh=(.075,.66 if up else .52),rtop=1,rk='grip',lh=(-.05,.47),fx=hold((.075,.66 if up else .52),'phone'))
    return p
def crowd_(key,base,cm,who,f,n=12,tint=MU,refl=.13,H=1.30):   # twelve drawings a second, so a crowd moves as smoothly as anybody else
    def get(i):
        i=i*2;k=(key,i%n)
        if k not in _cr:
            s=Scn(base(),None,tint);s.refl=refl;a=2*math.pi*(i%n)/n
            for d,j,(o,x,y) in sorted([((q[1]-cm['e'][0])**2+(q[2]-cm['e'][1])**2,j,q) for j,q in enumerate(who)],key=lambda z:-z[0]):
                o=CLS[o] if isinstance(o,int) else o;tx=proj(x,y,0,**cm)[0];p=f(j,a,tx);hh=(1.72 if o.get('age')=='man' else H*(1+.05*math.sin(j*2.7)));w=math.sin(a+j);s.world(Th(**o),x,y,hh,cm,bob=.003*w,sway=.05*math.sin(a+j),**p)
            _cr[k]=s.im.clip(0,255).astype(np.uint8)
        return _cr[k].astype(np.float32)
    return get
def stride(dist,sd=1,run=0,am=1.):   # a side-on walk.  dist in body heights
    st=.20 if not run else .40;cyc=2*st;p={}
    for q,o in(('l',0.),('r',.5)):
        u=(dist/cyc+o)%1.
        if u<.60:k=u/.60;x=(.5-k)*cyc*.60;y=0;r=14*max(0,1-k/.2)-26*max(0,(k-.70)/.30)**1.3
        else:k=(u-.60)/.40;e=k*k*(3-2*k);x=(-.5+e)*cyc*.60;y=(.045 if not run else .12)*math.sin(math.pi*k)**.9;r=-26*(1-k)**1.4+14*k*k
        p[q+'ft']=(sd*x,y);p[q+'fr']=r*(1 if sd>0 else 1)
    a=2*math.pi*dist/cyc;c=math.cos(a);p.update(by=sd*58,hy=sd*56,bob=-.006-.007*math.cos(2*a),lean=sd*3,tilt=sd*1.5*math.cos(2*a+.6),sway=-.14*sd+.08*math.cos(2*a-.9))
    for q,s_ in(('l',-1),('r',1)):w=s_*c*am;p[q+'h']=(sd*(.02+.115*w),.405+.030*abs(w));p[q+'e']=-sd
    return p
def whip(a,b,u,dx=1):   # a fast pan from one picture to the next
    u=ez(u);w=W;o=np.zeros_like(a);k=int(u*w)*dx
    if k>0:o[:,:w-k]=a[:,k:];o[:,w-k:]=b[:,:k]
    elif k<0:o[:,-k:]=a[:,:w+k];o[:,:-k]=b[:,w+k:]
    else:return a
    v=int(1+150*math.sin(math.pi*u));return cv2.blur(o,(v,1))
def render_main(G,ORDER,out='sg3'):
    D=dict(ORDER)
    if sys.argv[1]=='-':
        for q in sys.argv[2:]:n,i=q.split(':');cv2.imwrite(f'mt/{n}_{int(i):03d}.jpg',G[n](int(i)/FPS,int(i),D[n]).clip(0,255).astype(np.uint8),[1,94])
    if sys.argv[1]=='seg':
        os.makedirs(out,exist_ok=True)
        for n in sys.argv[2].split(','):
            p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-threads','1','-pix_fmt','yuv420p',f'{out}/{n}.mp4'],stdin=subprocess.PIPE)
            for i in range(round(D[n]*FPS)):p.stdin.write(G[n](i/FPS,i,D[n]).clip(0,255).astype(np.uint8).tobytes())
            p.stdin.close();p.wait();print(n,flush=True)
