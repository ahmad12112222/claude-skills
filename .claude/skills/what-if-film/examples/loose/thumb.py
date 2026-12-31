"""Thumbnail: Inky calm in front, monsters at his back, the city scared stiff.   thumb.py OUT SCALE 1 a|b"""
from part5 import *
G.mute=1.
def hunter(n,x,y,turn,F,arms,seed,k=None,hold=None,**kw):
    h=HO.get(n,()) if hold is None else hold;a=Hunter(n,[(0,D(turn=turn,hp=kw.get('hp',4),bend=kw.get('bend',-10),lean=kw.get('lean',0),sq=1.03,shr=.08))],[(0,F)],((0,'open','open') if not h else (0,'open','fist'),),seed=seed,hold=h,up=arms,air=P(x,y),lively=0.);return viv(a)
FEAR=lambda s=0:D(l=(-.34,-.30,.62+.06*s),r=(.34,-.34,.56+.08*s))
def sign(c,x,y,w,h,ro,l1,l2,cl='FF2A2A'):   # a red board that glows
    c.save();c.translate(x,y);c.rotate(ro);c.skew(-.04,0)
    bl=lambda s,al,col:skia.Paint(Color4f=skia.Color4f(*[int(col[i:i+2],16)/255 for i in(0,2,4)],al),AntiAlias=True,BlendMode=skia.BlendMode.kPlus,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,s))
    R=skia.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2);c.drawRoundRect(R.makeOutset(26,26),30,30,bl(60,.75,'FF1A1A'));c.drawRoundRect(R.makeOutset(24,24),26,26,fillp('17112A'));c.drawRoundRect(R.makeOutset(16,16),20,20,fillp('5A6088'));c.drawRoundRect(R.makeOutset(7,7),14,14,fillp('2A2E4E'));c.drawRoundRect(R,10,10,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,-h/2),skia.Point(0,h/2)],[skia.Color(200,16,30),skia.Color(110,4,20)])));c.drawRoundRect(R.makeInset(10,10),8,8,strk('FF6A6A',5,.9))
    for a in(-1,1):
        for b in(-1,1):c.drawCircle(a*(w/2+11),b*(h/2+11),7,fillp('C8CEE8'))
    def tx(s,yy,z):
        f=skia.Font(skia.Typeface('DejaVu Sans',skia.FontStyle(900,3,skia.FontStyle.kUpright_Slant)),z);f.setScaleX(.80);ww=f.measureText(s);c.drawString(s,-ww/2,yy,f,bl(22,.9,'FF5A5A'));pt=strk('4A0010',z*.16);c.drawString(s,-ww/2,yy,f,pt);c.drawString(s,-ww/2,yy,f,fillp('FFFFFF'))
    for s,yy,z in l2:tx(s,yy,z)
    c.restore()
def words(c):   # the other style: two fat lines, white then yellow
    c.save();c.translate(1390,0);c.rotate(-3);c.skew(-.08,0)
    for w,y,z,col in(("THEY'RE",178,170,'FFFFFF'),('WITH ME',338,190,'FFE21A')):
        f=skia.Font(skia.Typeface('DejaVu Sans',skia.FontStyle(900,3,skia.FontStyle.kUpright_Slant)),z);f.setScaleX(.84);f.setEmbolden(True);x=-f.measureText(w)/2;c.drawString(w,x+7,y+10,f,strk('0A0618',z*.24));c.drawString(w,x,y,f,strk('0A0618',z*.22));c.drawString(w,x,y,f,fillp(col))
    c.restore()
def pale(a):   # lift the bone out of the night
    at0=a.at
    def up(q):
        b,h=q.get('cols') or q['part'].cols;l=lambda z,k:tuple(np.clip(np.array(c4_(z)[:3])*(1-k)+np.array([.86,.95,1.])*k,0,1))
        m=float(np.mean(c4_(b)[:3]));return dict(q,vivid=1,cols=('%02X%02X%02X'%tuple(int(255*v) for v in l(b,.55)),'%02X%02X%02X'%tuple(int(255*v) for v in l(h,.36)))) if m>.45 else dict(q,vivid=1)
    a.at=lambda t,dt=1/30:[up(q) for q in at0(t,dt)];return a
def shine(im,s,a,k=1.):   # the same gloss as the channel picture
    F_=np.asarray(a.B.at['head'][0]);h=np.asarray(a.B.at['head'][1]);R=a.b['R']*a.k;c0=h+F_@A(0,0,R*.96);q0,_=pj(s,c0);e0=pj(s,c0+s.B_x*R if hasattr(s,'B_x') else c0+A(R*.97,0,0))[0];r=float(np.hypot(e0[0]-q0[0],e0[1]-q0[1]));yy,xx=np.mgrid[:H,:W].astype(np.float32);x0,y0,r0=q0[0]*W/1920,q0[1]*H/1080,r*W/1920;hd=np.hypot(xx-x0,yy-y0)/r0;l2=im.mean(-1);ins=np.clip((.84-hd)/.05,0,1);ft=np.clip((.60-l2)/.10,0,1)*ins;im=im*(1-ft[...,None]*.9*(1-.55*np.clip((im[...,:1]-im[...,1:2]-.10)*6,0,1)));dx,dy=(xx-x0)/r0,(yy-y0)/r0;lt=np.clip(1-np.hypot(dx-.34,dy+.42)/1.35,0,1);hm=np.clip((1-hd)/.03,0,1)*(im.mean(-1)>.55);tone=np.stack([.82+.18*lt,.82+.18*lt,.92+.08*lt],-1);im=im*(1-hm[...,None])+im*tone*hm[...,None]
    X,Y=q0[0],q0[1];arc=lambda a,b,k_,m=26:[V(X+r*k_*math.cos(math.radians(t_)),Y+r*k_*math.sin(math.radians(t_))) for t_ in np.linspace(a,b,m)]
    def f(c):c.drawPath(taper(arc(290,336,.835),[1,r*.07,r*.105,r*.08,1]),fillp('FFFFFF'));c.drawPath(ell(X+r*.835*math.cos(math.radians(349)),Y+r*.835*math.sin(math.radians(349)),r*.040,r*.048),fillp('FFFFFF'));c.drawPath(taper(arc(108,172,.915),[1,r*.022,r*.040,r*.022,1]),fillp('9AF0FF',.9))
    return over(im.astype(np.float32),f)
def fin2(im):   # louder than the film
    g=im.mean(-1,keepdims=True);im=np.clip(g+(im-g)*1.30,0,1.2);im=np.clip((im-.5)*1.12+.53,0,1);yy,xx=np.mgrid[:H,:W].astype(np.float32);d=np.hypot((xx-W/2)/(W*.62),(yy-H/2)/(H*.72));return im*(1-.32*np.clip(d-.55,0,1))[...,None]
def hero(face):   # Inky on his own, big and glossy
    a=kid([(0,D(turn=12,ht=-6,hr=6,hp=-3,lx=.085,ly=-.235,lz=.290,rx=-.085,ry=-.285,rz=.235,bend=-5,shr=.03,sq=1.0))],[(0,face)],((0,'fist','fist'),),seed=950,air=lambda p,t:dict(p,x=0,y=0,z=0),lively=0.);g={}
    def post(im,t,s):
        al=np.clip(s.a,0,1).astype(np.float32);al=al if al.ndim==3 else al[...,None];g['a']=al[...,:1].copy();g['im']=shine(im,s,a);return im
    LCam('W_spike',[a],lambda t:(A(.60,-3.3,1.22),A(.60,0,1.245),55.,0),key=lambda t:((1.0,-2.6,2.7),(0,0,1.2),32,12,(.95,.93,.92)),post=post,seed=950,hk=0.,rim=.19).frame(0.);return g
def make(n):
    g=hero('smirk' if n!='c' else 'bored')
    M=[viv(hers([(0,D(turn=10,rx=.30,ry=-.46,rz=.50,lx=-.34,ly=-.40,lz=.34,hp=10,hr=-10,bend=12))],[(0,'smile')],.66,3.3,951))]
    gi=pale(giant([(0,D(turn=6,hp=22,bend=18,lx=-.62,rx=.62,ly=-.5,ry=-.5,lz=.55,rz=.5))],953,x=-9.5,y=66,z=-33.,k=30.))
    br=Brolly(lambda t:D(x=.95,y=1.15,turn=38,op=1.06,mo=1.7,wag=.3,k=.92,z=.20,lean=10))
    MO=[('gran',2.02,1.15,-30,'shock',FEAR(2)),('cop',2.42,1.95,-36,'shock',FEAR(1)),('chef',3.10,2.0,-40,'scared',FEAR()),('nurse',2.05,3.1,-30,'scared',FEAR()),('sumo',3.55,3.3,-38,'shock',FEAR(1)),('suit',2.85,3.4,-34,'shock',FEAR(2)),('builder',4.4,4.4,-40,'scared',FEAR()),('cabbie',3.4,5.0,-36,'shock',FEAR(1))]
    H_=[hunter(q,x,y,tn,f,ar,960+i,hold=()) for i,(q,x,y,tn,f,ar) in enumerate(MO)];cr=Crowd(pack(77,0,cut=lambda x,y:y<9.5 or x<2.6));got={}
    def post(im,t,s):
        al=np.clip(s.a,0,1).astype(np.float32);al=al if al.ndim==3 else al[...,None];al=al[...,:1]
        o=fin2(im);o=over(o.astype(np.float32),lambda c:sign(c,1478,186,740,250,3,None,[('WANTED',-26,82),('¥1 BILLION',98,136)]) if n=='a' else words(c))
        f=g['a'][...,0];r1=int(15*SC*2)|1;st=cv2.GaussianBlur(cv2.dilate(f,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r1,r1))),(0,0),1.2*SC)[...,None];gl=cv2.GaussianBlur(f,(0,0),42*SC)[...,None];o=o*(1-.30*gl)+c4_('7FE8FF')*gl*.55;o=o*(1-st)+st;hm=np.clip((g['im']-.5)*1.05+.52,0,1);o=o*(1-g['a'])+hm*g['a'];got['im']=o;return o
    f=SeaCam('W_kessen',[gi]+M+H_,lambda t:(A(1.15,-2.2,1.05),A(1.15,3.0,1.60),25.,-2),props=lambda t:br(t),key=lambda t:((-.9,-2.6,3.4),(1.6,1.8,1.0),40,14,(.70,.68,.70)),lights=lambda t:[(3.6,1.4,2.6,5.5,'FF4A4A'),(.9,2.2,2.2,3.6,'7AE8FF'),(-4.,38.,22.,60.,'F4F8FF')],pre=lambda im,t,s:cr.pre(im*np.array([1.02,.92,1.12],np.float32),t,s,turnto=lambda i,t:(-.6,0),mood=lambda i,t:'b' if i%2 else 'c',lights=.0),post=post,seed=950,hk=0.,rim=.26);f.frame(0.);return got['im']
if __name__=='__main__':
    for n in sys.argv[4:]:im=make(n);cv2.imwrite(f'{OUT}/thumb_{n}.png',(np.clip(im,0,1)[...,::-1]*255).astype(np.uint8));print(n,im.shape)
