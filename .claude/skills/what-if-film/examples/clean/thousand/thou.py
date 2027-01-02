"""A THOUSAND YEARS OLD: the people, the props and the stage.   Style measured off TOI, everybody in it is ours."""
import sys;_A=sys.argv[:];sys.argv=['x'];exec(open('toif.py').read().split("def g1():")[0]);import json,subprocess,math
import mumtest as MT;from gait import gait;import art9;from art9 import pear,ruff,P_,fl;sys.argv=_A
FPS=25;BL='../bld/';LC=dict(json.load(open('../nv/th.json')))
def _env(f):
    if f not in MT._e:x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{BL}vo/th_{f}.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=len(x)//160;r=np.sqrt((x[:n*160].reshape(n,160)**2).mean(1));r=np.convolve(r,np.ones(4)/4,'same');MT._e[f]=r/np.percentile(r[r>.01],90)
    return MT._e[f]
MT.env=_env;MT.CUE.update({k:(k,0,v) for k,v in LC.items()});say=MT.say
# ---------------------------------------------------------------- people
class Th(Toi):
    def lump(s,a,m,b,w,col,hi=1):   # one fat lick of hair, outlined, with a dark line and a warm one
        h=s.h;a,m,b=[V(*q) for q in(a,m,b)];d=b-a;n=V(-d[1],d[0])/(np.linalg.norm(d)+1e-9);z=s.path([h(*(a-n*w*.55)),h(*(m-n*w*.62)),h(*b),h(*(m+n*w*.50)),h(*(a+n*w*.55))],1,.75)
        s.shape(z,col,edge=.012,w=1.,inner=lambda:(s.ln([h(*(a+n*w*.10)),h(*(m+n*w*.05)),h(*(a*.2+b*.8))],.6,mix(col,'14062A',.55)),s.ln([h(*(a*.7+m*.3-n*w*.30)),h(*(m-n*w*.28))],1.5,mix(col,'FF9A4A',.45),.9) if hi else 0))
    def hair(s,p):
        k=s.o.get('hair');c=s.o.get('hairc');h=s.h;t=s.t*.2;sw=p.get('sway',0.)
        if p.get('back') and k in('mop','slick','plait','curt'):
            lo=-.34;z=s.path([h(-1.05,.10),h(-.90,.70),h(-.4,1.10),h(.4,1.10),h(.90,.70),h(1.05,.10),h(.98,lo),h(.5,lo-.08),h(0,lo-.03),h(-.5,lo-.08),h(-.98,lo)],1,.8);s.shape(z,c,edge=.02,inner=lambda:[s.ln([h(x,lo-.1),h(x*1.02,lo+.25)],.6,mix(c,'14062A',.5)) for x in(-.7,-.3,.1,.5)])
            if k=='mop':[s.lump((x,.72),(x*1.1+.05,1.1),(x*1.25+.16,1.34-.15*abs(x)),.42,c) for x in(-.7,-.25,.25,.66)]
            if k=='plait':s.plaits(p)
            return
        if k=='mop':   # Oz: fat curls that fall over one eye
            z=s.path([h(-1.03,-.08),h(-1.10,.40),h(-.86,.86),h(-.3,1.14),h(.3,1.14),h(.86,.86),h(1.10,.40),h(1.03,-.08),h(.93,.25),h(.74+t,.60),h(.2+t,.66),h(-.3+t,.62),h(-.76+t,.56),h(-.93,.25)],1,.8);s.shape(z,c,edge=.018)
            for a,m,b,w in(((-.62,.86),(-1.06,.70),(-1.22,.28),.44),((.62,.86),(1.08,.72),(1.24,.34),.44),((-.30,.98),(-.62,1.30),(-.98,1.16),.44),((.34,.98),(.66,1.34),(1.02,1.12),.46),((.02,1.0),(.06,1.46),(.44,1.58),.46),((-.40+t,.98),(-.66+t,.72),(-.58+t,.36),.42),((.50+t,.98),(.74+t,.74),(.64+t,.44),.42),((.06+t,1.06),(-.16+t,.78),(.10+t,.42),.48)):s.lump(a,m,(b[0]+sw*.25,b[1]),w,c)
            return
        if k=='slick':   # Rupert: combed by somebody he pays
            z=s.path([h(-1.03,-.14),h(-1.10,.30),h(-.98,.74),h(-.62,1.08),h(-.10,1.30),h(.50,1.34),h(.98,1.10),h(1.14,.66),h(1.08,.20),h(1.02,-.14),h(.94,.16),h(.90+t*.3,.52),h(.70+t,.72),h(.30+t,.62),h(-.14+t,.72),h(-.50+t,.92),h(-.74+t*.5,.66),h(-.92,.22)],1,.85)
            s.shape(z,c,edge=.02,w=1.1,inner=lambda:([s.ln([h(-.46+t,.94+.06*j),h(0+t,.90+.12*j),h(.5+t,.84+.14*j),h(.96,.60+.13*j)],.6,mix(c,'14062A',.5)) for j in(0,1,2)],s.ln([h(-.20+t,1.13),h(.24+t,1.18)],2.6,'FFFFFF',.9)));s.lump((.62+t,1.18),(.98+t,1.30),(1.26+t+sw*.2,1.06),.30,c,0);return
        if k=='plait':
            z=s.path([h(-1.05,-.20),h(-1.13,.20),h(-1.02,.66),h(-.66,1.02),h(-.22,1.16),h(.22,1.16),h(.66,1.02),h(1.02,.66),h(1.13,.20),h(1.05,-.20),h(.93,.10),h(.88+t*.3,.46),h(.46+t,.50),h(.0+t,.54),h(-.46+t,.50),h(-.88+t*.3,.46),h(-.93,.10)],1,.85);s.shape(z,c,edge=.02,w=1.1,inner=lambda:([s.ln([h(x+t,.56),h(x*.9+t*.6,.84),h(x*.4,1.12)],.6,mix(c,'14062A',.5)) for x in(-.62,-.34,.34,.62)],s.ln([h(0,1.14),h(t,.56)],.8,mix(c,'14062A',.6)),s.ln([h(-.52,.92),h(-.24,1.02)],2.4,mix(c,'FFC08A',.6),.9)));return
        if k=='curt':
            z=s.path([h(-1.03,-.10),h(-1.12,.34),h(-.92,.82),h(-.40,1.16),h(.0,1.10),h(.40,1.16),h(.92,.82),h(1.12,.34),h(1.03,-.10),h(.95,.18),h(.86+t*.4,.34),h(.52+t,.62),h(.04+t,1.0),h(-.44+t,.62),h(-.82+t*.4,.34),h(-.95,.18)],1,.8);s.shape(z,c,edge=.02,w=1.1,inner=lambda:([s.ln([h(.04+t,1.0),h(q*.45+t,.80),h(q*.92,.42)],.6,mix(c,'14062A',.5)) for q in(-1,1)],s.ln([h(-.62,.84),h(-.32,1.0)],2.2,mix(c,'FFC08A',.5),.9)));return
        super().hair(p)
    def plaits(s,p):
        h=s.h;c=s.o['hairc'];sw=p.get('sway',0.)
        for q in(-1,1):
            for j in range(4):x,y=q*(1.00+.06*j)+sw*.10*j,-.28-.27*j;z=s.path([h(x-.17,y+.14),h(x+.17,y+.14),h(x+.20,y-.04),h(x,y-.17),h(x-.20,y-.04)],1,.9);s.shape(z,c,edge=.006,w=.95)
            x=q*1.24+sw*.42;z=s.oval(h(x,-1.36),s.a['R']*.12,s.a['R']*.09);s.shape(z,s.o.get('band','E2463E'),edge=.004,w=.9);z=s.path([h(x-.07,-1.42),h(x+.07,-1.42),h(x+.13,-1.66),h(x-.13,-1.66)],1,.3);s.shape(z,c,edge=.004,w=.9)
    def hair_back(s,p):
        if s.o.get('hair')=='plait' and not p.get('back'):s.plaits(p)
        else:super().hair_back(p)
    def torso(s,p):
        super().torso(p);o,a=s.o,s.a;b=o.get('bag')
        if not b:return
        tr=s.tr;sw,sh,tb=a['sw'],a['sh'],a['tb'];tu=s.t*.026
        if p.get('back'):
            z=s.path([tr((-sw*.86,sh-.02)),tr((sw*.86,sh-.02)),tr((sw*.98,tb+.05)),tr((-sw*.98,tb+.05))],1,.35);s.shape(z,b,edge=.02);z=s.path([tr((-sw*.62,tb+.15)),tr((sw*.62,tb+.15)),tr((sw*.66,tb+.07)),tr((-sw*.66,tb+.07))],1,.3);s.shape(z,mix(b,'FFFFFF',.10),edge=.01,w=.9);s.ln([tr((-sw*.8,sh-.09)),tr((sw*.8,sh-.09))],.9);return
        for q in(-1,1):z=s.tube([tr((q*sw*.66+tu,sh+.012)),tr((q*sw*.74+tu,(sh+tb)/2+.03)),tr((q*sw*1.0+tu,tb+.06))],.026,1,1);s.fill(z,b);s.line(z,.9)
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
MU=(.83,.915,1.0)   # blue green red: warm afternoon indoors
def bgm(k,blur=0,gain=1.12,sat=1.06):return plate(f'{BL}mu/{k}.png',blur,gain,sat)
_cr={}
def crowd_(key,base,cm,who,f,n=6,tint=MU,refl=.13,H=1.30):   # people drawn once in six small moods and looped;  who: (index or spec, x, y);  f(j,w,tx) -> pose
    def get(i):
        k=(key,i%n)
        if k not in _cr:
            s=Scn(base(),None,tint);s.refl=refl;a=2*math.pi*(i%n)/n
            for d,j,(o,x,y) in sorted([((q[1]-cm['e'][0])**2+(q[2]-cm['e'][1])**2,j,q) for j,q in enumerate(who)],key=lambda z:-z[0]):
                o=CLS[o] if isinstance(o,int) else o;w=math.sin(a+j*1.9);tx=proj(x,y,0,**cm)[0];p=dict(CLP,lh=(-.05,.45),rh=(.05,.44));p.update(f(j,w,tx));hh=(1.74 if o.get('age')=='man' else H*(1+.05*math.sin(j*2.7)));s.world(Th(**o),x,y,hh,cm,tilt=p.pop('tilt',0)+1.6*w,hx=.005*w,bob=.003*w,sway=.05*w,**p)
            _cr[k]=s.im
        return _cr[k].copy()
    return get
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
