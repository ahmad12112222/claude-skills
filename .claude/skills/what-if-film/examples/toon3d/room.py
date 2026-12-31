from sets import *
import time
t0=time.time();reset();light((56,0,28),2.6,('A8D8F0','E4F4FA'),1.0,2.,'FFE8C4');YW=2.4;wl=mat('F4DDB2',.85,.05,.12,5);wn=mat('EDE4D2',.5,.05,.08,10)
WX,WZ,WW,WHH=-1.75,1.62,.78,.62   # the window is a real hole
for c,h in(((-4.3+.0,YW+.05,2.),(1.77,.05,2.)),((2.0,YW+.05,2.),(2.97,.05,2.)),((WX,YW+.05,.5),(WW,.05,.5)),((WX,YW+.05,3.12),(WW,.05,.88))):box(c,h,wl,0)
box((3.6,.2,2.),(.05,2.4,2.),wl,0);box((-.6,YW-.03,3.1),(6,.05,.05),WH(),.02);box((0,-1,-.09),(7,5,.04),mat('4A2E1C'),0);box((-.6,YW-.02,.46),(6,.02,.44),wn,.004);[box((-6+.42*i,YW-.045,.46),(.012,.012,.40),wn,.004) for i in range(26)];box((-.6,YW-.04,.92),(6,.045,.030),WH(),.01);box((-.6,YW-.04,.07),(6,.04,.07),WH(),.01)
boards(-5,3.7,-4.4,YW);m=WH();[box((WX+q*(WW+.03),YW-.02,WZ),(.05,.06,WHH+.08),m) for q in(-1,1)];[box((WX,YW-.02,WZ+q*(WHH+.03)),(WW+.08,.06,.05),m) for q in(-1,1)];box((WX,YW,WZ),(.02,.02,WHH),m,.004);box((WX,YW+.004,WZ),(WW,.02,.02),m,.004);box((WX,YW-.10,WZ-WHH-.06),(WW+.16,.12,.03),m)
tube([(WX-1.25,YW-.14,2.44),(WX+1.25,YW-.14,2.44)],.022,mat('B9853A',.3,met=.6,spec=.8),sp=0);[lathe((WX+q*1.27,YW-.14,2.44),[(.001,-.05),(.045,-.02),(.045,.02),(.001,.05)],mat('B9853A',.3,met=.6,spec=.8),20,cap=0) for q in(-1,1)];[curtain(WX+q*.78 if q>0 else WX-1.18,WX+1.18 if q>0 else WX-.78,YW-.14,.22,2.42,'2E9A94',q) for q in(-1,1)]
box((0,20,-.3),(60,17,.05),mat('62AE38',sc=.6,var=.25),0);townhouse(-3.6,9,1.9,4.0,'F2A08E',SLATE,'2F6FA8','F4F1EA',2);townhouse(.6,9.4,1.8,3.6,'9ACCE4',TILE,'B8323E','F4F1EA',3);tree((-1.9,6.2,0),2.6,.95,4200,3)
SUN=lambda o:[(o,'F6C63A')]
frame_(-.10,1.92,.24,.29,YW,'B9793F',('BFE0EC',[([(-1,-1),(1,-1),(1,-.2),(.3,.25),(-.3,-.1),(-1,.2)],'6DB36A'),(circ(.45,.5,.24,20),'F6C63A')]));frame_(.52,2.08,.18,.18,YW,'E8B23A',('F08AA0',[(circ(0,0,.5,20),'F6F1E4')]),'round');frame_(1.06,1.86,.21,.27,YW,'F4F1EA',('F6D88A',[(arch(0,-1,.35,.42),'E8604C')]),'arch')
lathe((.15,.55,.004),[(1.62,0),(1.62,.012),(1.45,.016),(.001,.016)],mat('2E8E8A',.95,.10,.5,60),64,np.diag([1,.72,1]),cap=0);lathe((.15,.55,.008),[(1.42,0),(1.42,.012),(.001,.016)],mat('F6EAD2',.95,.10,.5,60),64,np.diag([1,.72,1]),cap=0);lathe((.15,.55,.012),[(1.22,0),(1.22,.012),(.001,.016)],mat('E8785A',.95,.10,.5,60),64,np.diag([1,.72,1]),cap=0)
sofa((-1.75,1.55,0),1.0)
# the telly
wd='8A5230';box((2.05,1.95,.27),(.78,.26,.20),mat(wd,.4,.2,.12,7,'woodx',coat=.3),.015);[box((2.05+q*.385,1.68,.27),(.36,.012,.165),mat('A8683C',.4,.2,.12,7,'woodx',coat=.3),.01) for q in(-1,1)];[lathe((2.05+q*.07,1.665,.27),[(.016,0),(.02,.02),(.001,.028)],mat('E8B23A',.25,met=.7,spec=.8),16,Rx(90),cap=0) for q in(-1,1)];[lathe((2.05+p*.66,1.95+q*.18,0),[(.022,0),(.032,.08)],mat(wd,.4),14) for p in(-1,1) for q in(-1,1)]
E=[rb((2.05,1.98,.86),(.56,.22,.37),.10,mat('E8553C',.3,.03,.03,10,spec=.5,coat=.5),None,.02)];rb((1.98,1.775,.87),(.41,.03,.28),.028,mat('BFE4F4',.08,.02,0,spec=.7,coat=.8,emit=.45),None,.011);[lathe((2.53,1.765,.98-.14*j),[(.032,0),(.028,.03),(.001,.034)],mat('F4F1EA',.4),20,Rx(90),cap=0) for j in range(2)];[tube([(2.05+q*.05,1.98,1.22),(2.05+q*.26,1.98,1.56)],.008,mat('C8CCD4',.2,met=.8),sp=0) for q in(-1,1)];edge(E,.010)
plant((3.15,1.95,0),1.35,seed=4);b=Batch(3)
for z in(1.35,1.75):box((2.85,YW-.13,z),(.55,.12,.018),mat('A8683C',.4,.2,.12,7,'woodx',coat=.3),.006);x=2.34;[(b.box((x_:=2.36+.062*i,YW-.13,z+.02+.13*k_),(.026,.085,.13*k_),('D8453A','3E7FB8','F2C14E','4A9A6A','8A5AA8','F4F1EA','E8885A')[(i*3+int(z*10))%7],None,.05) if i%6 else 0) for i,k_ in enumerate(b.r.uniform(.72,1.0,15))]
b.done(mat('FFFFFF',.7,.06,.1,20,attr=1),bevel=.005,seg=1)
# the cot
cx,cy=.15,.30;cw=mat('F4F1EA',.4,.05,.05,10,coat=.2);[box((cx+p*.46,cy+q*.27,.42),(.026,.026,.42),cw,.008) for p in(-1,1) for q in(-1,1)];[box((cx,cy+q*.27,z),(.46,.018,.026),cw,.008) for q in(-1,1) for z in(.36,.74)];[box((cx+p*.46,cy,z),(.018,.27,.026),cw,.008) for p in(-1,1) for z in(.36,.74)];[box((cx-.40+.08*i,cy+q*.27,.55),(.010,.010,.18),cw,.003) for i in range(11) for q in(-1,1)];[box((cx+p*.46,cy-.20+.08*i,.55),(.010,.010,.18),cw,.003) for i in range(6) for p in(-1,1)];rb((cx,cy,.43),(.43,.24,.06),.05,mat('F6EAD2',.9,.05,.2,50));rb((cx,cy-.02,.49),(.42,.23,.035),.03,mat('F2C14E',.9,.08,.3,50))
Person((cx+.02,cy+.03,.36),14,.64,line=.0125,**dict(INKU,topc='E2263C'),face=dict(eyes='open',mouth='smile',scar=0,nick=0,look=(.55,.12),brow=.5),pose=dict(yaw=20,lh=(-.175,-.10,.46),rh=(.175,-.10,.46),lhk='open',rhk='open',re=(1,.2,-.8),le=(-1,.2,-.8)))
# Dad, being a lamp
d=Person((1.18,1.42,0),-6,1.72,**dict(DAD,hair=None),face=dict(eyes='shut',mouth='flat'),pose=dict(lh=(-.128,-.012,.342),rh=(.128,-.012,.342),lf=(-.045,0,0),rf=(.045,0,0)));h=d.w(d.hc);lampshade(h+A(0,0,-.14),.50,.66,'FFDf96'.upper(),.95)
Person((-.72,.80,0),24,1.66,**MUM,face=dict(eyes='happy',mouth='laugh',lash=1,bc='7A2A1C'),pose=dict(lh=(-.075,-.125,.475),rh=(.075,-.125,.475),lhk='fist',rhk='fist',le=(-1,.1,-.7),re=(1,.1,-.7),pitch=14,yaw=10,lean=5))
Person((2.02,.30,0),-46,1.18,line=.009,hair='puffs',hairc='5A3226',top='tee',topc='F08A3E',legc='3E9A6A',shoe=('F2C14E','F2C14E'),face=dict(eyes='half',mouth='flat',brow=-.2,ang=8,look=(-.35,.45),bc='3A2018'),pose=dict(yaw=-6,pitch=-17,roll=8,rh=(.060,-.115,.520),re=(1,.2,-.6),rhk='fist'))
for x,y,p,c in((-2.7,1.2,.9,'FFD9A0'),(.8,.2,1.5,'FFE4C0')):l=bpy.data.lights.new('a','AREA');l.energy=62;l.size=1.8;l.color=lin(c)[:3];o=bpy.data.objects.new('a',l);o.location=(x,y-1.6,2.85);bpy.context.scene.collection.objects.link(o)
CAMS=dict(room=((.45,-3.75,1.20),(.22,1.2,1.02),27,4.6,9),lamp=((1.15,-2.1,1.22),(1.45,1.0,1.14),32,3.1,5.6),cot=((.55,-1.35,1.02),(.12,.6,.74),34,1.75,5.6))
if __name__=='__main__':
    w,h,sp=(int(q) for q in sys.argv[2:5]);print('built',round(time.time()-t0,1),flush=True)
    for k in sys.argv[5:]:e,g,l,f,s=CAMS[k];t1=time.time();shoot(e,g,l,f'{sys.argv[1]}_{k}.png',w,h,sp,f,s);print(k,round(time.time()-t1,1),flush=True)
