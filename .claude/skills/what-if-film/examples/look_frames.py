"""Look frames for 'What if your body adapted to everything that tried to kill you?'  args: W H SPP SHOT OUT THREADS"""
import os,sys,re
SHOT=sys.argv[4];sys.argv[4]='[]';_src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'intro_scene.py')).read();LN_='# ----------------------------------------------------------------'
a_=_src.index(LN_+' the city');b_=_src.index(LN_+' Inky and Hammer');CITY_=SHOT in('fire','sunset','cry') or SHOT[:2]=='c_'
exec(_src[:a_]);exec(_src[a_:b_] if CITY_ else _src[a_:_src.index('def windows')])
import smash_parts as SP
from cast import F,B_IR
from cast_two import stance
CAST.update(
 SAMI=dict(k=.92,g=.86,hs=1.16,nl=.062,fw=1.05,fh=.92,nose=.55,hair='curls',hc=('4A2E26','24161E'),out='hoodie',neck='hood',nc=('F28C3A','A4463E'),coat=('F28C3A','A4463E'),trim=('F7EFE0','B4AABE'),pant=('3E5A8A','263A66'),shoe=('F4F0E8','ACA4C0'),
  face=F('DDA67C','A66C5E','F2C69C','5A2C2A',eye=(.0190,.0120),es=.036,ir=.0105,browk=.0054,arch=.9,brow=('2A1A1C','4A3030'),iris=B_IR,mw=.92,lip=.0030,blush='EE7E68',blusha=75,freckles='B8765A'),tint='B793AE'),
 HALE=dict(k=1.36,g=.76,hs=1.12,nl=.092,fw=.93,fh=1.06,jaw=-.08,hair='long',hc=('ECE9F2','9C94BC'),out='coat',neck='roll',nc=('1E1B2B','0F0D18'),coat=('F6F3F8','A79FC4'),trim=('C8303E','6E1C3C'),pant=('26222F','17141F'),shoe=('8E1F34','4C1030'),glasses='C8303E',
  face=F('EFC9B4','BE8C88','FBE0D0','4C2830',girl=1,tilt=.20,eye=(.0168,.0074),lash=.0034,browk=.0046,arch=.6,brow=('9A92AE','C8C2D6'),iris=('3A5674','7FB4CC','D4ECF2'),lips=('B02436','7E162E','DC5A62'),lip=.0044,nw=.88,blusha=18),tint='AE8CAE'),
 KILN=dict(k=1.52,g=1.34,hs=1.12,nl=.044,fw=1.08,jaw=.18,belly=.10,hair='bald',hc=('2A1C22','15101A'),out='dungarees',neck='crew',coat=('6A4A44','38263A'),trim=('3A3238','1E1826'),pant=('3A3238','1E1826'),shoe=('241E28','131019'),
  face=F('B06A50','74403F','D08C6A','3A181C',nw=1.36,browk=.0100,arch=.2,brow=('E8702C','F2A04A'),eye=(.0148,.0066),iris=('7A2410','E8702C','FFD25A'),beard=('B8441E','E8702C','F6A24A'),lips=('8A4C48','5E2F34','AE6C62'),lines=1,scar=[(.052,.112),(.046,.090),(.054,.066)],scarc='E8B09A'),tint='8C6E9C'),
 HUSH=dict(k=1.28,g=.76,hs=1.10,nl=.080,fw=.94,hair='hijab',hc=('2C4A3E','16282E'),out='coat',neck='scarf',nc=('9AD64A','4A7E46'),coat=('2A3A38','151F28'),trim=('9AD64A','4A7E46'),pant=('1E2628','10151C'),shoe=('151A1E','0C0F14'),
  face=F('C9CDB8','8A8F92','E2E6CE','26302E',tilt=.30,eye=(.0176,.0066),browk=.0040,arch=.2,brow=('26302E','3C4A46'),white='E8F6B8',iris=('1E4A1E','5EB02E','C8F27A'),lips=('6A7468','4A544E','8A9488')),tint='98A0A8',prop='mask'))
import people
import cast as _c1,cast_two as _c2
PZ=_c2.PZ;PZ.update(SAMI='calm',HALE='hip',KILN='heavy',HUSH='claw')
def noshade(k):
    for p in k.parts:
        if p[3] and p[3].name in C.objects:C.objects.unlink(p[3])
A_E=[]
def side(who,pos,yaw,scale=1,lw=1,face=None,pz=None,fix=None):
    e=people.Person('N'+who,who);k=CAST[who]['k']*scale
    if pz:PZ[who]=pz
    if who=='KILN':
        dk=mat('kdk','4A424C','241E2C',None);hot=flat('hot','FFB03A');hot2=flat('hot2','FFE27A');L=LN
        lo=lambda rows,m,b,c=(0,0,0),n=28,ln=L:e.add(b,([(c[0]+rr*math.cos(math.tau*j/n),c[1]+y,c[2]+rr*math.sin(math.tau*j/n)) for y,rr in rows for j in range(n)],[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rows)-1) for j in range(n)]),m,line=ln)
        for x in(-1,1):lo([(.05,.0),(.05,.052),(.42,.052),(.42,.064),(.47,.064),(.47,.044),(.43,.0)],dk,'chest',(x*.14,0,-.225),20)
        for q in('.L','.R'):lo([(.0,.05),(.015,.092),(.16,.096),(.20,.076),(.21,.03)],dk,'fore'+q)
        lo([(.215,.0),(.215,.040),(.24,.040),(.24,.0)],hot,'fore.R',n=20,ln=0)
        v,f=sph(1,28,14,(0,.03,.235),(.095,.095,.045));e.add('chest',(v,f),dk,line=L*1.2);v,f=sph(1,24,12,(0,.03,.262),(.066,.066,.034));e.add('chest',(v,f),hot,line=0)
        for i in(-1,0,1):e.add('chest',([(i*.036+a,.03+b,.302) for a,b in((-.006,-.07),(.006,-.07),(.006,.07),(-.006,.07))],[(0,1,2,3)]),dk,line=0)
    P=stance(e,who,yaw);fix and fix(P,yaw);e.W=Matrix.Translation(V(pos))@Matrix.Diagonal((k,k,k,1));e.solve(P);e.face_(face or {});e.lines(lw);noshade(e);A_E.append(e);return e
_pose=pose
def setp(h,sc,k,yaw=28,wind=(1,.8,-.45),lw=1,px=0,py=0,hd=None):
    if k=='stand':P=stand(h,yaw,yaw-4,px=px)
    else:P=_pose(k,yaw,px,py);h.gest(*P.pop('g'))
    if hd:P['headR']=hd;f=rot(yaw);P['hand.L']=P['hand.L']+V((.10,-.10,.34));P['handD.L']=V((.1,0,1));P['hand.R']=P['hand.R']+V((-.42,.10,.10));P['handD.R']=V((-.7,0,.7)).normalized();P['pole.R']=V((-.3,.8,-.4))
    h.solve(P);sc and scarf(h,sc,1.3,V(wind));h.lines(lw)
h=None
def inkyset(pz,yaw,mood,fit='wander',lw=1,px=0,py=0,wind=(1.,.4,-.3),drop=None,hyaw=None,sw_=((2,0),(6,0)),hd=None):
    global h,sc
    h,sc=mk('Inky','inkarch',fit);g=globals();i=_src.index('# the one hair: find');j=_src.index('eyes=[m for m');exec(_src[i:j],g)
    noshade(h);hy=yaw+{'stand':-4}.get(pz,0);y_=rad(hy if hyaw is None else hyaw);g['HY']=138-math.degrees(math.atan2(-math.sin(y_),-math.cos(y_)))-14;swing(*sw_)
    if drop:
        d=max([q for q in hair if q is not stem_],key=lambda q:len(q[0][0].data.vertices)*max(q[0][0].dimensions));d[0][0].data.materials[0]=flat('drop',drop)
    setp(h,sc,pz,yaw,wind,lw,px,py,**({'hd':hd} if hd else {}));h.set(mood);return h
def plane(z,m,x0=-60,x1=60,y0=-30,y1=60):return obj('pl',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m)
def ns(o):o.visible_shadow=False;return o
def wall(y,m,x0=-60,x1=60,z0=-5,z1=40):return ns(obj('wl',[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,1,2,3)],m))
def camat(p,g,w,ro=0):p,g=V(p),V(g);look(p,g,36*(g-p).length/w,ro);return w
def tear(p,d,l,r0,m,line=0):   # a lick of flame: fat root, thin tip
    v,f=limb(l,r0,r0*.10,1,16,5);d=V(d).normalized();q=V((0,1,0)).rotation_difference(d);return ns(obj('fl',[tuple(q@V(a)+V(p)) for a in v],f,m,line))
M=dict(foc=.35,dust=.5,rain=0,shaft=1);rr=random.Random(4);who=None
if SHOT=='cast':
    plane(0,mat('fl','5A568E','2C2A5C',None));wall(16,flat('bw','2B2C5E'))
    for i in range(9):ns(box('pn',(-18+i*4.2,15.6,0),(-15.2+i*4.2,15.8,9.5),flat('pp','343874' if i%2 else '3B3F80')))
    disc=mat('ds','8A84C8','4A4588',None);v=[(5.4*math.cos(a),1.7*math.sin(a),.02) for a in[math.tau*i/80 for i in range(80)]];obj('ds',v,[tuple(range(80))],disc)
    side('KILN',(-3.15,.35,0),22,face={});side('HALE',(-1.55,.25,0),14);inkyset('stand',10,'calm',lw=1.0,px=-.10,wind=(1.2,.3,-.35),sw_=((2,0),(4,0)));side('SAMI',(1.25,-.10,0),-14,face=dict(mood=1.2,by=.6,vis='E'));side('HUSH',(2.95,.25,0),-20)
    camat((-.1,-13,1.40),(-.1,0,1.17),7.9);M.update(foc=.6,hz=('3A3C7A','4A4688'));near=13
if SHOT[:2]=='c_':
    if 'dusk' in SHOT:
        _g=grad('dusk',[(0,'8A4A70'),(.47,'FFD07A'),(.515,'FFB866'),(.555,'F68E60'),(.61,'D8697A'),(.70,'94518A'),(.85,'4E3A7A'),(1,'33305E')],10,0,0);_m=_g.data.materials[0];bpy.data.objects.remove(_g);import smash_parts as SPx
        cl_=SPx.tone('cloudd',('B0607E','F2957E'),(.10,),(-.5,-.4,.75),'FFE0A0',(.35,-.2,-1),.42)
        for o in list(C.objects):
            if o.name.startswith('CITYM'):
                for i,mm in enumerate(o.data.materials):
                    if mm.name.startswith('sky'):o.data.materials[i]=_m
                    elif mm.name.startswith('cloud'):o.data.materials[i]=cl_
        v=[(-60+52*math.cos(a),540,52+52*math.sin(a)) for a in[math.tau*i/70 for i in range(70)]];ns(obj('su',v,[tuple(range(70))],flat('su','FFF3C0')));M.update(hz=('F0905E','A85A7E'),shaftc='FFE2A0',fog='F0A070',dust=.3)
    if 'roof' in SHOT or 'dusk' in SHOT:inkyset('stand',-30,'calm',lw=1.6,px=-1.2,wind=(1.6,.3,.2),sw_=((4,0),(10,0)));camat((2.2,-14,1.9),(1.2,0,4.0),17.5,0);near=14
    else:camat((60,40,78),(112,215,-30),150);near=130
    M.update(specks=0,foc=0,rain=40 if 'dusk' not in SHOT else 0,shaft=0,haze=.36 if not OLDCITY else .62)
if SHOT[:2]=='p_':
    w_=SHOT[2:];BG=dict(KILN=('4A1F2C','6E2C30','F08A3C'),HALE=('16404C','1E5A66','BFFCEC'),SAMI=('B8604A','E08A56','FFE0A0'),HUSH=('1E3430','2C4C42','C8F28A'),ZEPH=('262C5C','36407C','BFE8FF'))[w_]
    wall(9,flat('bw',BG[0]))
    for i in range(7):ns(obj('dg',[(-9+i*2.6,8.8,-2),(-7.9+i*2.6,8.8,-2),(-5.4+i*2.6,8.8,8),(-6.5+i*2.6,8.8,8)],[(0,1,2,3)],flat('d%d'%i,BG[1])))
    yw=dict(KILN=20,HALE=24,SAMI=-20,HUSH=22,ZEPH=-22)[w_]
    def fx(P,yaw):P['headR']=(yaw+dict(KILN=-4,HALE=-6,SAMI=8,HUSH=-6,ZEPH=6)[w_],dict(KILN=4,HALE=-2,SAMI=-2,HUSH=6,ZEPH=-3)[w_],dict(KILN=0,HALE=-3,SAMI=5,HUSH=0,ZEPH=5)[w_])
    e=side(w_,(0,0,0),yw,lw=.60,face=dict(SAMI=dict(mood=1.2,vis='E',by=.6),HALE=dict(lid=.86,mood=.35),ZEPH=dict(mood=1.5,vis='E',by=.5)).get(w_,{}),fix=fx);c=e.W@(e.B['head'].translation);zz=.125*e.C['hs'];wd=dict(KILN=.86,HALE=.62,SAMI=.56,HUSH=.68,ZEPH=.68)[w_]
    camat(c+V((0,-4.2,zz)),c+V((0,0,zz-dict(KILN=.12,HALE=.09,SAMI=.055,HUSH=.08,ZEPH=.045)[w_])),wd);M.update(foc=.9,dust=.35,shaft=1,shaftc=BG[2],hz=(BG[1],BG[0]),fog=BG[1]);near=4.2
if SHOT[:2]=='f_':
    w_=SHOT[2:];plane(0,mat('fl','4E5690','262A58',None));wall(16,flat('bw','262C5C'));r2=random.Random(9)
    for i in range(16):
        x=-9+i*1.2;v,f=sph(1,28,16,(x+r2.uniform(-.3,.3),15.5,6.4+r2.uniform(-.5,.7)),(r2.uniform(1.1,1.9),.4,r2.uniform(.8,1.3)));ns(obj('cl',v,f,flat('c%d'%i,'3C4684' if i%2 else '464F92')))
    bt=[(1.9,6.0),(1.35,4.5),(1.95,4.4),(1.2,2.7),(1.75,2.6),(.9,.35)];
    for w,y,c in((.17,15.0,'7FC8F0'),(.07,14.9,'FFFFFF')):
        for (x0,z0),(x1,z1) in zip(bt,bt[1:]):ns(obj('bt',[(x0-w,y,z0),(x0+w,y,z0),(x1+w*.8,y,z1),(x1-w*.8,y,z1)],[(0,1,2,3)],flat('bt',c)))
    side(w_,(0,0,0),-18,lw=.95,face=dict(mood=1.5,vis='E',by=.5));camat((.1,-9,1.12),(.1,0,1.01),2.24);M.update(foc=.35,rain=70,dust=.2,shaft=0,hz=('3A4688','4A5298'));near=9
if SHOT=='fire':
    def arm(P,yaw):f=rot(yaw);P['hand.R']=f@V((-.10,-.50,.92));P['handD.R']=f@V((.10,-1,-.02)).normalized();P['pole.R']=f@V((-1,.2,-.2));P['chestR']=(yaw+16,8,0);P['headR']=(yaw-10,4,0)
    k_=side('KILN',(-3.0,.2,0),74,lw=1.0,fix=arm);inkyset('stand',-40,'deadpan',lw=.9,px=1.15,wind=(3.4,.4,.7),drop='FF8A2E',sw_=((-10,0),(-16,0)))
    ho=(k_.W@k_.B['fore.R'])@V((0,.26,0));fo,fm,fc,fw=[flat(n,c) for n,c in(('fo','D83A2A'),('fm','FF7A28'),('fc','FFC23E'),('fw','FFF2B8'))];E=V((1.15,.0,.95))
    for i in range(330):
        q=rr.random();p=ho.lerp(E,q);sp=.05+.55*q**1.3;a=rr.uniform(0,math.tau);c=rr.random()**.6;k=min(3,int((1-c)*4.4));off=V((0,math.cos(a)*c*sp+.45*(1-k/3)-.05,math.sin(a)*c*sp));p=p+off
        if p.x>.35:p.y=max(p.y,.30+.5*(p.x-.35))
        d=(E-ho).normalized()+V((0,math.cos(a)*.18*q,math.sin(a)*.55*q+.10));tear(p,d,rr.uniform(.25,.75)*(.5+q),(.04+.16*q)*(1.25-.22*k),(fo,fm,fc,fw)[k])
    for i in range(150):   # it splits round him and climbs the air behind
        s=rr.choice((-1,1));c=rr.random();k=min(2,int(c*3));x=1.05+rr.uniform(-.2,2.5);y=.55+.5*(1-k/2)+rr.uniform(0,.5);z=max(.0,.95+s*rr.uniform(.35,.95)*(1+.25*(x-1)))
        tear((x,y,z),(1,.15,s*.35+rr.uniform(-.1,.5)),rr.uniform(.4,1.0),rr.uniform(.10,.26)*(1-.18*k),(fo,fm,fc)[k])
    for i in range(46):x=rr.uniform(-1.6,3.8);tear((x,rr.uniform(.5,2.2),0),(rr.uniform(0,.7),0,1),rr.uniform(.2,.75),rr.uniform(.05,.14),rr.choice((fo,fm,fc)))
    camat((-.3,-8.4,1.25),(-.45,0,1.10),6.7,-3);M.update(foc=.25,rain=0,hz=('7A3E4E','8A4A5A'),shaft=0,fog='C86A4A');near=8.4
if SHOT=='ice':
    ns(obj('bg',[(-60,40,-30),(60,40,-30),(60,40,-6),(-60,40,-6)],[(0,1,2,3)],flat('b0','0E2C5A')))
    cs=('0E2C5A','12386A','17487C','1D5A8E','266E9E','3486AE','4CA0BE')
    for i,c in enumerate(cs):ns(obj('bg',[(-60,39.9-i*.1,-9+i*2.6+ (1.2*0)),(60,39.9-i*.1,-9+i*2.6),(60,39.9-i*.1,30),(-60,39.9-i*.1,30)],[(0,1,2,3)],flat('b%d'%(i+1),c)))
    ice=flat('ice','7CC4DC');ns(plane(3.35,ice,-40,40,-20,11));hl=flat('hl','FDFFFF');r2=random.Random(2);v=[((.9+.35*r2.random())*math.cos(a)+.55,(.8+.3*r2.random())*math.sin(a)+1.5,3.33) for a in[math.tau*i/13 for i in range(13)]];ns(obj('ho',v,[tuple(range(13))],hl))
    for i in range(13):
        a=math.tau*i/13+.2;p=V((.55+1.15*math.cos(a),1.5+math.sin(a),3.32));pts=[p]
        for _ in range(5):a+=r2.uniform(-.5,.5);p=p+V((math.cos(a),math.sin(a),0))*r2.uniform(.4,1.3);pts.append(p)
        for j in range(5):
            u=pts[j+1]-pts[j];n=V((-u.y,u.x,0)).normalized()*.035*(1-j/5.5);ns(obj('ck',[tuple(pts[j]+n),tuple(pts[j]-n),tuple(pts[j+1]-n*.8),tuple(pts[j+1]+n*.8)],[(0,1,2,3)],hl))
    for i in range(9):g=SP.rock(r2,r2.uniform(.10,.26),(r2.uniform(-1.5,2.4),r2.uniform(.4,2.5),r2.uniform(2.1,3.1)),(0,0,0),True);SP.fall(g,0);g[0].data.materials[0]=mat('ic%d'%i,'E6FAFF','7FB8DC',None)
    bw,bb=flat('bw','E8FCFF'),flat('bb','6CC0DA')
    for i in range(70):
        z=r2.uniform(.2,3.2);x=.35+r2.gauss(0,.16+.22*z);s=r2.choice((.015,.025,.04,.065));y=r2.uniform(-.5,.8);v,f=sph(s,18,10,(x,y,z));ns(obj('bu',v,f,bb,LN*.35));v,f=sph(s*.34,10,6,(x-s*.4,y-s*.85,z+s*.4));ns(obj('bs',v,f,bw))
    inkyset('fall',62,'scared',lw=1.0,wind=(.1,.1,1.3),drop='8FE6FF',sw_=((14,0),(60,0)),hd=(-22,-14,26),hyaw=-22);camat((.1,-7.4,1.35),(.15,0,1.52),4.1,-5);M.update(foc=.3,hz=('2E80A8','123A6A'),shaftc='CFF6FF',fog='3E90B4',dust=.8);near=6.6
if SHOT=='lab':
    plane(0,mat('fl','2E5A66','15303F',None));wall(9,flat('bw','173A48'));tl=flat('tl','1D4350')
    for i in range(-8,9):obj('t',[(i*1.6-.015,-9,.004),(i*1.6+.015,-9,.004),(i*1.6+.015,9,.004),(i*1.6-.015,9,.004)],[(0,1,2,3)],tl)
    fr=mat('fr','6E8E98','34505E',None);sc1,sc2,rd=flat('s1','0E2A34'),flat('s2','5FF0D0'),flat('rd','FF4A4A')
    for i in range(5):
        x=-7.2+i*3.0;box('sf',(x,8.6,1.7),(x+2.4,8.9,3.5),fr,.02);ns(box('ss',(x+.1,8.55,1.8),(x+2.3,8.6,3.4),sc1));y0=2.55;pv=None
        for j in range(24):
            q=V((x+.2+j*.085,8.5,y0+(.0 if j%8 not in(3,4,5) else (.5,-.4,.22)[j%8-3])*(1 if i%2 else .6)))
            if pv:n=V((0,0,.022));ns(obj('ln',[tuple(pv-n),tuple(q-n),tuple(q+n),tuple(pv+n)],[(0,1,2,3)],rd if i==3 else sc2))
            pv=q
    for i in range(7):ns(box('lt',(-8+i*2.6,8.5,4.4),(-6.4+i*2.6,8.6,4.55),flat('lt','BFFCEC')))
    tx=1.35;gl=flat('gl','9FF8E4');cap=lambda z0,z1,r0,m,ln=.02:(lambda vf:obj('tk',[(a+tx,b+.35,c) for a,c,b in vf[0]],[q[::-1] for q in vf[1]],m,ln))(([(r0*math.cos(a),z,r0*math.sin(a)) for z in(z0,z1) for a in[math.tau*i/56 for i in range(56)]]+[(0,z1,0),(0,z0,0)],[(i,(i+1)%56,56+(i+1)%56,56+i) for i in range(56)]+[(56+i,56+(i+1)%56,112) for i in range(56)]))
    ns(cap(0,.22,1.12,fr));cap(.22,.27,.98,gl,0);ns(cap(2.62,3.0,1.12,fr));ns(cap(2.57,2.62,.98,gl,0))
    ns(box('gw',(tx-.92,1.5,.27),(tx+.92,1.52,2.6),flat('gw','2C7A80')))
    for x,w in((-.98,.03),(.95,.03)):ns(box('gs',(tx+x,.34,.24),(tx+x+w,.35,2.6),gl))
    for x,w in((-.66,.012),(.48,.05),(.57,.014)):ns(box('gs',(tx+x,-.50,.26),(tx+x+w,-.49,2.6),gl))
    for i in range(3):ns(box('cb',(tx-.6+i*.6,1.2,2.2),(tx-.57+i*.6,1.23,2.62),flat('cb','10242E')))
    inkyset('stand',-26,'tired',lw=.95,px=tx,py=0,wind=(.1,.1,-1.6),sw_=((0,0),(0,0)))
    bpy.context.view_layer.update()
    for o in [p[0] for p in h.parts]+[q[0] for q in sc]:o.matrix_world=Matrix.Translation(V((0,0,.27)))@o.matrix_world
    def think(P,yaw):f=rot(yaw);P['hand.R']=f@V((-.10,-.24,1.14));P['handD.R']=f@V((.35,-.2,1)).normalized();P['pole.R']=f@V((-.6,.1,-.9));P['headR']=(yaw+6,8,2)
    side('HALE',(-1.35,-1.1,0),58,lw=.95,fix=think);camat((-.25,-8.2,1.35),(.05,0,1.42),5.9,2);M.update(foc=.4,hz=('2E6A74','1E4A5C'),shaftc='BFFCEC',fog='4AA0A0');near=8.0
if SHOT=='sunset':
    for o in list(C.objects):
        if o.name.startswith('CITYM'):
            for i,mm in enumerate(o.data.materials):
                if mm.name.startswith('sky'):o.data.materials[i]=flat('dusk','F59A5E')
    for i,(z,c) in enumerate(((-60,'FFC46E'),(40,'FBA560'),(80,'F0845E'),(125,'D86A6E'),(180,'A85680'),(245,'7A4A86'))):ns(obj('sk',[(-900,560-i,z),(900,560-i,z),(900,560-i,900),(-900,560-i,900)],[(0,1,2,3)],flat('sk%d'%i,c)))
    v=[(-40+46*math.cos(a),540,34+46*math.sin(a)) for a in[math.tau*i/70 for i in range(70)]];ns(obj('su',v,[tuple(range(70))],flat('su','FFF3C0')))
    box('lg',(-6,-.35,-.6),(8,.55,.0),TRIM,.02)
    inkyset('sit',24,'smile',lw=.8,px=.42,py=.0,wind=(1.6,.2,.1),sw_=((4,0),(8,0)))
    P=pose('sit',-14,0,0);e=people.Person('NS','SAMI');gg=P.pop('g');e.gest(*gg);k=CAST['SAMI']['k'];P['headR']=(26,-6,6);e.W=Matrix.Translation(V((-.52,.02,0)))@Matrix.Diagonal((k,k,k,1));e.solve(P);e.face_(dict(gx=.5,mood=1.2,by=.6,vis='E'));e.lines(.8);noshade(e)
    camat((.1,-5.6,.50),(-.03,0,.62),3.3,0);M.update(foc=.7,hz=('F0905E','A85A7E'),shaftc='FFE2A0',fog='F0A070',dust=.7);near=5.6
if SHOT=='cry':
    inkyset('stand',-26,'crying',lw=.60,wind=(.8,.2,-.4),sw_=((3,0),(10,0)));c=h.headc.copy();camat(c+V((-.3,-4,.05)),c+V((-.02,0,.10)),1.42,-2);M.update(foc=1,rain=80,dust=.6,shaft=0);near=4
if SHOT=='white':
    plane(0,mat('fl','F4F1FA','B9B2D8',None));wall(13,flat('bw','E9E5F4'));ns(box('sk',(-60,12.9,0),(60,12.95,.05),flat('ln','C9C2E0')))
    ns(box('dr',(4.6,12.8,0),(6.6,12.9,3.7),flat('dk','15132A')));inkyset('stand',172,'calm',lw=1.2,px=0,wind=(.5,.2,-.6),hyaw=-60)
    pass
    bpy.context.view_layer.update()
    for o in [p[0] for p in h.parts]+[q[0] for q in sc]:o.matrix_world=Matrix.Translation(V((4.9,9.0,0)))@o.matrix_world
    def down(P,yaw):P['headR']=(yaw,26,0);P['chestR']=(yaw,8,0)
    side('HALE',(-2.1,1.6,0),-8,lw=1.3,pz='calm',fix=down);cm=mat('cm','8A84A8','4A4570',None);x=-3.5
    box('sg',(x-.32,1.9,.52),(x+.32,2.5,.60),cm,.02);box('sb',(x-.32,2.46,.60),(x+.32,2.54,1.25),cm,.02)
    for a in(-.28,.24):
        for b in(1.92,2.42):box('lg',(x+a,b,0),(x+a+.05,b+.05,.52),cm,.015)
    camat((.9,-13,2.0),(.75,0,1.35),8.6);M.update(foc=0,dust=0,shaft=0,hz=('F0ECF8','D8D2EA'),fog='F0ECF8');near=14
if SHOT[:3]=='sc_':
    import peers;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'school.py')).read())
# ---------------------------------------------------------------- render
j=_src.index(LN_+' passes');exec(_src[j:_src.index("if __name__=='__main__':",j)])
for o in C.objects:o.color=(0,0,0,1)
if h:
    for n in {p[0].name for p in h.parts}|{o[0].name for o in (sc or [])}:bpy.data.objects[n].color=(1,0,0,1)
for e in A_E+([globals()['e']] if SHOT=='sunset' else []):
    for p in e.parts:p[0].color=(1,0,0,1)
for o in C.objects:
    if o.type=='MESH' and o.material_slots and o.material_slots[0].material==SHADOW:o.hide_render=True
bpy.context.view_layer.update();G0=grid(30);b0=[proj(p) for p in G0]
hc=proj(h.headc) if h else (W/2,H/2,near);meta=dict(t=204,b0=b0,b1=b0,flash=0,ring=[],c=hc if SHOT!='cast' else (W/2,H/2,near),near=near,**M)
IS.file_format='PNG';IS.color_mode='RGB';IS.color_depth='8';S.view_settings.view_transform='Standard';S.cycles.samples=SPP;S.render.filepath=f'{out}/{SHOT}_f.png';bpy.ops.render.render(write_still=True);F_=np.asarray(Image.open(S.render.filepath).convert('RGB'))
VL.material_override=dep;D=exr('d',4);md=[m for o in C.objects if not o.hide_render for m in o.modifiers if m.name=='line']
for m in md:m.show_render=False
VL.material_override=clay;L_=exr('l',4);VL.material_override=face_;L_[...,1:]=exr('n',3)[...,1:]
f_=f'{out}/{SHOT}.npz';np.savez(f_,flat=F_,d=D[...,:2],l=L_,meta=np.array(meta,dtype=object));import intro_mix as mixa;mixa.paint(f_,f'{out}/{SHOT}.png');print('DONE',SHOT)
