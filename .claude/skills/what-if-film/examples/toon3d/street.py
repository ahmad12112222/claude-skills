from sets import *
import time
t0=time.time();reset();light((50,0,-30),4.6,('7FC6E8','D8F0F8'),1.05);Y=4.6
townhouse(-5.6,Y,1.75,4.2,'8CC0D8',SLATE,'D8453A','F4F1EA',1);townhouse(-1.75,Y,1.7,2.9,'F2A08E',TILE,'2F6FA8','F4F1EA',2);townhouse(1.95,Y,1.65,4.3,'F4D58A',PLUM,'2F8A6A','5A7AA8',3,kind='arch');townhouse(5.6,Y,1.7,3.0,'B9DBA4',MOSS,'E8803A','F4F1EA',4);townhouse(9.4,Y,1.8,4.2,'E8B4C8',SLATE,'5A4AA0','F4F1EA',5);townhouse(-9.6,Y,1.8,3.0,'F6E0A0',TILE,'2F8A6A','F4F1EA',6)
lawn(-11,11,2.95,4.4,.10,None,dens=1300)
for i,(a,b,c) in enumerate(((-7.4,-3.9,'F4F1EA'),(-3.5,-.1,'D8A868'),(.3,3.6,'F4F1EA'),(3.95,7.3,'8CC4D8'),(7.6,11,'F4F1EA'))):fence(a,b,2.95,.55,c);r=np.random.default_rng(i);n=900;P=np.c_[r.uniform(a,b,n),3.12+.22*r.random(n),.34*r.random(n)**.8];leaves(P,np.tile(A(0,-.5,.8),(n,1)),.045,GR,40+i,.8);flowers(P[:n//2]+A(0,-.02,.07),.036,50+i)
B=Batch(2)
for j in range(3):   # paving
    x=-11.+(j%2)*.4
    while x<11:w=B.r.uniform(.62,1.0);B.box((x+w/2,2.72-.52*j-.25,.045),(w/2-.008,.25,.05),('D6C8B4','CABBA6','E0D4C2','C2B4A2')[B.r.integers(4)],None,.04);x+=w
B.done(mat('FFFFFF',.88,.12,.3,9,attr=1),bevel=.012);box((0,1.14,.05),(11,.055,.062),mat('EDE8E0',.8,.1,.2),.015);box((0,-3.5,-.05),(12,4.6,.06),mat('4E5060',.92,.22,.5,26),0);[box((-10+2.1*i,-1.15,.0125),(.55,.055,.003),mat('F2EDE0',.8,.12,.1),0) for i in range(11)];box((0,40,-.12),(80,60,.05),mat('62AE38',sc=.6,var=.25),0)
[townhouse(x,14+(i%2),2.0,4.8,c,q,'B8323E','F4F1EA',i) for i,(x,c,q) in enumerate(((-8,'F4C6D0',MOSS),(-3.4,'9ED0C0',PLUM),(3.9,'E8A48A',SLATE),(8.4,'F6E0A0',TILE)))]
lamppost(1.18,1.75,3.1);postbox(-3.35,1.95);tree((-7.6,3.7,0),3.2,1.1,5200,6);tree((3.78,3.75,0),3.3,1.05,5200,2,('5FA83A','78C04E','4C8E30'));car((3.55,.10,.012),180,'F0B62E')
Person((1.20,2.05,.09),0,1.72,**DAD,face=dict(eyes='wide',mouth='flat',look=(-.55,0),brow=.4,bc='4A2C20'),pose=dict(lh=(-.128,-.012,.342),rh=(.128,-.012,.342),lf=(-.045,0,0),rf=(.045,0,0)))
Person((-1.15,1.45,.09),-34,1.30,line=.0088,**INKU,face=dict(eyes='half',mouth='flat',scar=1,nick=1,look=(-.4,.1),ang=10,brow=-.2),pose=dict(rh=(.075,-.115,.545),re=(1,.2,-.7),rhk='fist',yaw=-10))
Person((-2.35,1.62,.09),-38,1.36,line=.0085,hair='flat',hairc='2C2438',top='cardi',topc='3E86D8',legc='7A5238',shoe=('E2263C','E2263C'),face=dict(eyes='wide',mouth='open',brow=.5,look=(-.3,0),bc='1E1626'),pose=dict(rh=(.115,-.125,.52),lh=(-.12,-.11,.50),rhk='open',lhk='open',re=(1,.2,-.8),le=(-1,.2,-.8)))
Person((.20,2.30,.09),18,1.62,hair='bob',hairc='3A5AA8',top='cardi',topc='F2BE3C',legc='3A4680',shoe=('8A4A3A','8A4A3A'),glasses=1,face=dict(eyes='happy',mouth='smile',bc='1C2C58'),pose=dict(lh=(-.09,-.115,.47),rh=(.09,-.115,.47),le=(-1,.1,-.7),re=(1,.1,-.7),lhk='fist',rhk='fist'))
Person((2.75,1.95,.09),-16,1.08,line=.0098,hair='messy',hairc='F08A32',top='tee',short=1,topc='4AA85E',legc='E8803A',shoe=('E2263C','E2263C'),face=dict(eyes='open',mouth='laugh',brow=.4,look=(-.3,.1),bc='A84420'),pose=dict(rh=(.215,-.05,.66),re=(1,.3,-.4),rhk='open',yaw=-10))
CAMS=dict(street=((.55,-4.7,1.42),(.45,2.4,1.50),25.5,6.4,10),kids=((-1.5,-1.35,1.12),(-1.62,1.7,1.10),34,2.9,5.6),pole=((1.05,-1.0,1.35),(1.25,2.0,1.22),36,2.9,5.6))
if __name__=='__main__':
    w,h,sp=(int(q) for q in sys.argv[2:5]);print('built',round(time.time()-t0,1),flush=True)
    for k in sys.argv[5:]:e,g,l,f,s=CAMS[k];t1=time.time();shoot(e,g,l,f'{sys.argv[1]}_{k}.png',w,h,sp,f,s);print(k,round(time.time()-t1,1),flush=True)
