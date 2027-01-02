from places import *
from places import _i,_x,_y
R=Reel('s17','end');YW,YK=[(lambda k:(lambda b=0:s4(k,b)))(k) for k in('YW','YK')]
ink=lambda *K,x=960,y=1560,h=1290,P=I,**k:A(P,x,y,h,*K,**k)
ROW=[(Th(**CLS[j]),x,y) for j,x,y in((0,-2.45,7.3),(8,-1.65,7.4),(3,-.85,7.3),(5,-.05,7.4),(11,.75,7.3),(7,1.55,7.4),(4,2.35,7.3),(2,-2.0,6.3),(10,-1.2,6.3),(6,-.45,6.3))]+[(RU,.35,6.3),(TI,1.1,6.3),(OZP,1.85,6.3),(I,2.6,6.3)];HT_=lambda P:1.36 if P is OZP else 1.28
def group_(smile=0,key='YW'):
    def f(s,t,i,d):
        A(FI,0,0,1.72,dict(hy=18,g='clasp',lid='happy' if smile else .8),w=(K4,key,-3.3,6.9),mouth='smile')(s,t,i,d);A(BEL,0,0,1.62,dict(hy=10+8*math.sin(t*2),g='wave' if smile else 'side',lid='happy' if smile else .9),w=(K4,key,1.15,8.2),mouth='smile')(s,t,i,d)
        for j,(P,x,y) in enumerate(ROW):A(P,0,0,HT_(P)*(1+.05*math.sin(j*2.3)*(j<10)),dict(hy=6*math.sin(j*2.1+t*.9),tilt=3*math.sin(j*1.7),lid='happy' if (smile and j%3!=1) else .95,g=('side','clasp','hips','side','fold')[j%5] if P is not I else 'side'),w=(K4,key,x,y),mouth=('grin','smile','smile')[j%3],shadow=.3)(s,t,i,d)
    return f
R.beat('s17_01',(ST(YW(),(1.02,1.10,960,560),group_()),('bell',0)),lead=.5,tail=.6)
CAMH=lambda t,d:(lambda c,P:(lambda o:(camera_(c,o.x(),o.y(),.00072*P.k,0),P.hand(V(-.14,.56),(.5,.85),'grip',1,1.),P.hand(V(.14,.56),(-.5,.85),'grip',-1,1.)))(P.P(V(0,.56))))
R.beat('s17_02',ST(YK(2.),(1.2,1.26,960,500),A(PHO,960,1540,1380,dict(hy=10,lid='happy',lh=(-.14,.56),rh=(.14,.56),lk='grip',rk='grip'),(.45,dict(hy=-10,lid=1.,brow=.8)),say='s17_02',sm=.5,fx=CAMH)),ST(YK(2.5),(1.44,1.5,960,470),A(PHO,960,1540,1380,dict(hy=-26,lid=1.,brow=1.1,lh=(-.14,.56),rh=(.14,.56),lk='grip',rk='grip'),(.5,dict(tilt=-7.,lean=4)),say='s17_02',sm=0.,fx=CAMH)),w=[.42,.58])
R.beat('s17_03',ST(YW(2.),(1.3,1.36,1000,490),A(OZP,560,1500,1270,dict(hy=0,lid=.9,g='side'),(.3,dict(hy=48,brow=1.1),.16),mouth='flat'),ink(dict(hy=0,lid=.9,g='side'),(.6,dict(lid=.7,hy=-20)),x=1300,y=1500,h=1200,mouth='flat')),ST(YW(2.),(1.3,1.36,960,490),ink(dict(hy=-10,lid=.9,g='side'),x=620,y=1500,h=1200,mouth='flat') if 0 else A(TI,960,1520,1270,dict(hy=0,lid=1.,g='side'),(.3,dict(hy=40,brow=.8),.16),mouth='flat')),(ST(YW(1.),(1.5,1.9,1170,640),group_(0)),('pop',.3)),w=[.30,.24,.46])
R.beat('s17_04',ST(YW(2.5),(1.4,1.48,960,470),ink(dict(hy=-14,lid=.7,brow=.9,g='side'),(.45,dict(hy=0,lid=.85,brow=.4)),(.75,dict(lid='happy')),say='s17_04',sm=.45)),lead=.3,tail=.45)
def snap_(t,i,d):   # one flash, and there he is
    b=_i.get('grp')
    if b is None:b=_i['grp']=ST(YW(),(1.28,1.28,1010,545),group_(1))(0.,0,1.)
    u=min(1,t/.35);z=1-.16*ez(u);S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);m=np.full((H,W,3),(92,58,40),np.float32);im_(c,b,960,540,1920*z,-2.2*ez(u),22);l=lay(S);a=l[...,3:]/255;m=m*(1-a)+l[...,:3];return m+255*max(0,1-t/.22)
R.beat('s17_05',(snap_,('snap',0)),lead=.05,tail=2.0)
# and home
R.bed('end2');ND_=night(hb('D',0),.86,(1.02,.92,.84));NE=dict(tint=(.94,.86,.82));DB=night(hb('G',1.5),.78,(1.06,.92,.82));NI=night(hb('I',1.5),.78,(1.06,.92,.82));LMP=GL(760,480,620,(40,110,190),.35)
def pmouth(x,y,k,r=0):return PR(lambda c,t,d:pencil(c,x,y+5*math.sin(t*5),k,r))
R.beat('s17_06',(ST(DB,(1.24,1.32,1100,500),GE(960,870,820,dict(neck=1.05,lid=.7,look=(-.5,0),glasses=0),(.4,dict(ang=6))),pmouth(1640,395,1.0,12),**NE),('soft',0)),(ST(ND_,(1.05,1.3,(1040,760),560),LMP,A(I,1000,1330,960,dict(hy=180,by=180,g='side') if 0 else dict(hy=0,by=0,g='side',lid=.8),mouth='flat') if 0 else None,GE(1130,980,620,dict(neck=.9,lid=.6,look=(-.3,0),glasses=0)) if 0 else None,PR(lambda c,t,d:pencil(c,860-230*ez(min(1,t/(.8*d))),520,1.3,-8)),**NE),('steps',0)),w=[.55,.45],lead=.5)
R.beat('s17_07',(ST(ND_,(1.3,1.5,640,540),PR(lambda c,t,d:(lambda u:(marks(c,u),pencil(c,446+190*u+118,511-52+3*math.sin(t*40)*(0<u<1),.9,-25)))(ez(min(1,max(0,t/d-.12)/.5)))),**NE),('scratch',.12)),ST(DB,(1.5,1.56,1180,430),GE(960,865,820,dict(neck=1.,lid=.7,look=(-.5,0),glasses=0),(.5,dict(lid=1.,brow=1.,look=(-.8,0)),.12)),**NE),(ST(DB,(1.6,1.72,1190,420),GE(960,865,820,dict(neck=1.05,lid=.55,look=(-.8,0),brow=.4,ang=-4,glasses=1)),**NE),('ting',.05)),w=[.44,.28,.28],tail=.25)
R.beat('s17_08',(ST(ND_,(2.1,3.0,(600,545),(545,530)),GL(560,530,110,(70,170,240),.45),PR(lambda c,t,d:marks(c,1.)),**NE),('tone',0)),(ST(ND_,(3.4,4.4,545,533),GL(560,530,110,(70,170,240),.45),PR(lambda c,t,d:(marks(c,1.),(lambda u:(c.drawLine(650,521,650,521+27*u,skia.Paint(AntiAlias=True,Color=C('F6D04A'),StrokeWidth=5,StrokeCap=skia.Paint.kRound_Cap)),c.drawLine(641,521,659,521,skia.Paint(AntiAlias=True,Color=C('F6D04A'),StrokeWidth=5,StrokeCap=skia.Paint.kRound_Cap)),c.drawLine(641,521+27*u,659,521+27*u,skia.Paint(AntiAlias=True,Color=C('F6D04A'),StrokeWidth=5,StrokeCap=skia.Paint.kRound_Cap))))(ez(min(1,t/.4))) if 0 else 0)),**NE),('heart',.1)),w=[.5,.5],lead=.3,tail=.6)
R.beat('s17_09',ST(DB,(1.5,1.6,1180,430),GE(960,865,820,dict(neck=1.05,lid=.6,look=(-.7,0),brow=.6),(.5,dict(brow=.9)),say='s17_09',sm=.3),**NE),lead=.4,tail=.8)
R.beat('s17_10',(ST(NI,(1.5,1.8,960,460),ink(dict(hy=-30,lid=1.,brow=1.1,g='side',pitch=-.03),(.5,dict(lid=.85,brow=1.3)),mouth=lambda t:'dot' if t<1.5 else 'wob'),**NE),('soft',0)),lead=.3,tail=1.6)
R.beat('s17_11',ST(NI,(1.36,1.42,960,480),ink(dict(hy=-20,lid=.9,brow=.9,g='side'),(.25,dict(hy=36)),(.6,dict(hy=40,brow=1.3,lid=1.,g='clasp')),say='s17_11',sm=-.1),**NE),tail=.25)
R.beat('s17_12',ST(DB,(1.5,1.58,1180,430),GE(960,865,820,dict(neck=1.,lid=.55,look=(-.7,0)),(.5,dict(look=(-.7,.6),ang=6)),say='s17_12'),**NE),(ST(NI,(1.3,1.36,960,900),ink(dict(hy=0,pitch=.10,lid=.8,g='side'),y=1180,h=1000,mouth='flat'),**NE),('beat',.1)),w=[.68,.32],tail=.3)
def wall(t,i,d):   # every picture he was ever in, and the new one
    q='wallp'
    if q not in _i:
        b=night(s4('DD',30.),.5,(.7,.6,.9))*0+np.float32([70,52,92]);b=b*(.75+.4*np.exp(-(((_x-960)/800)**2+((_y-430)/520)**2)))[...,None];yy=(np.sin(_x/46)>.72)[...,None];b=b*(1-.07*yy);S=skia.Surface(W,H);c=S.getCanvas();c.clear(0);boy=sepia(cv2.imread('../th/boy.png').astype(np.float32),.25)
        for a,x,y,w_ in((old_pic('med'),250,300,210),(boy,250,780,230),(old_pic('horse'),1670,300,210),(sepia(boy,.9),1670,780,230)):
            hh=w_*a.shape[0]/a.shape[1];fl(c,rr(x-w_/2-30,y-hh/2-30,x+w_/2+30,y+hh/2+30,6),'B8863A',9);im_(c,a,x,y,w_,0,0,0)
        g=ST(YW(),(1.28,1.28,1010,545),group_(1))(0.,0,1.);fl(c,rr(960-500,540-300,960+500,540+300,8),'E0A52E',11);im_(c,g,960,540,930,0,0,0);l=lay(S);a=l[...,3:]/255;_i[q]=b*(1-a)+l[...,:3]
    m,M=cam(_i[q],2.1-1.02*ez(min(1,t/(.85*d))),1180-220*ez(min(1,t/(.85*d))),560-20*ez(t/d));return m*min(1,max(0,(d-t)/.9))
R.beat('s17_13',(ST(NI,(1.5,1.62,960,460),ink(dict(hy=30,lid=.8,brow=.5,g='side'),(.5,dict(hy=0,lid='happy')),mouth='smile'),**NE),('warm',0)),(wall,('chordb',.0)),w=[.28,.72],lead=.4,tail=3.0)
if __name__=='__main__':R.main()
