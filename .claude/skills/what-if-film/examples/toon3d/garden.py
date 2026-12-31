from sets import *
import time
t0=time.time();reset();light((50,0,-34),4.7,('7FC6E8','D8F0F8'),1.05);X=-1.1
house1(X)
inpath=lambda x,y:(abs(x-(X+.15)-(y-2)*-.12)<.55 and y>-3.2) or 0
lawn(-8,9,-4.2,3.0,.12,lambda x,y:(2.45<x<5.45),dens=1500);slabs(X+.15,X+.75,2.35,-3.4,9,z=.10)
box((3.95,-.4,.0),(1.45,4.2,.035),mat('C9C0B6',.9,.16,.35,6),.01);[box((3.95,-3.9+1.4*i,.036),(1.45,.012,.002),mat('9A928C'),0) for i in range(6)]
car((3.75,1.0,.035),222)
table((-3.55,.10,0));chair((-3.55,.72,0),0);chair((-4.55,.10,0),90);mug((-3.25,-.05,.742));mug((-3.92,.18,.742),'F0B02E')
lathe((-3.60,.08,.742),[(.05,0),(.105,.012),(.115,.02),(.105,.018),(.05,.006)],mat('F6F3EC',.3,coat=.4),36);[box((-3.62+.04*i,.08,.775+.022*i),(.052,.048,.010),mat('D89A4A',.8,.2,.4,30),.010,Rz(20*i)) for i in range(3)]
tree((-6.6,3.4,0),3.6,1.35,7000,1);tree((6.9,4.6,0),3.4,1.25,6000,4,('5FA83A','78C04E','4C8E30'));[bush((x,3.6,.35),.55,1500,.055,GR,20+i,(1.2,.8,.9)) for i,x in enumerate((3.0,3.9,4.8,5.7))]
fence(5.75,8.6,2.6);townhouse(6.6,8.4,1.7,4.1,'8CC0D8',TILE,'B8323E','F4F1EA',2);townhouse(-7.4,8.2,1.8,3.9,'F2D48A',PLUM,'3A6FB0','5A7AA8',3);townhouse(10.4,8.8,1.6,3.0,'B8D8A8',SLATE,'E8623E','F4F1EA',5)
box((0,40,-.12),(80,60,.05),mat('62AE38',sc=.6,var=.25),0);[bush((x,34+3*(i%2),-1.5),7.5,2600,.42,GR,30+i,(1.5,.6,.62)) for i,x in enumerate((-32,-19,-6,8,21,34))];[townhouse(x,17+2*(i%2),2.0,4.2+.5*(i%3),c,q,'B8323E','F4F1EA',i) for i,(x,c,q) in enumerate(((-13,'9ED0C0',TILE),(-2.4,'F4C6D0',MOSS),(3.0,'F6E0A0',SLATE),(15.5,'E8A48A',PLUM)))]
Person((1.20,-.55,0),12,1.72,**DAD,face=dict(eyes='wide',brow=.9,ang=-18,mouth='oh',look=(-.5,0),bc='4A2C20'),pose=dict(lh=(-.285,-.09,.52),rh=(.285,-.09,.52),le=(-.5,.3,-1),re=(.5,.3,-1),lhk='open',rhk='open',roll=-5))
Person((.12,-1.05,0),28,1.24,line=.0088,**INKU,face=dict(eyes='half',mouth='flat',scar=1,nick=1,look=(.5,.2)),pose=dict(lh=(-.152,-.03,.345),rh=(.150,-.055,.395),re=(1,.4,-.1),rhk='fist',yaw=16,pitch=-9))
Person((-3.55,.60,0),6,1.64,**MUM,face=dict(eyes='happy',mouth='smile',lash=1,bc='7A2A1C'),pose=dict(hip=(0,.03,.305),lf=(-.06,-.17,0),rf=(.06,-.17,0),lk=(-.1,-1,.7),rk=(.1,-1,.7),lh=(-.10,-.20,.485),rh=(.10,-.20,.485),le=(-1,.2,-.6),re=(1,.2,-.6)))
CAMS=dict(dorm=((-2.2,-1.2,3.2),(-2.85,3.4,3.55),50,4.6,16),wide=((.75,-7.9,1.35),(.45,1.2,1.62),30,7.2,9),two=((1.35,-4.6,1.12),(1.75,.6,1.12),36,3.9,5.6),mum=((-2.75,-2.6,1.32),(-3.60,.9,.96),35,3.2,4.),car=((1.7,-3.4,1.05),(3.65,1.0,.72),30,4.2,5.6),house=((-3.2,-3.6,1.0),(-.55,3.2,2.05),24,7.,11))
if __name__=='__main__':
    w,h,sp=(int(q) for q in sys.argv[2:5]);print('built',round(time.time()-t0,1),flush=True)
    for k in sys.argv[5:]:e,g,l,f,s=CAMS[k];t1=time.time();shoot(e,g,l,f'{sys.argv[1]}_{k}.png',w,h,sp,f,s);print(k,round(time.time()-t1,1),flush=True)
