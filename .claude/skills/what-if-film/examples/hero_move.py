from hero import *
MODE,LK=sys.argv[7],sys.argv[8];h=Hero('H',LK);sc=[ribbon('a',5,18,h.M['scarf']),ribbon('b',5,16,h.M['scarf'])]
T2=2*math.pi;cos=lambda p:math.cos(T2*p);sin=lambda p:math.sin(T2*p)
# gait: length of one step, frames per full cycle, share of the cycle each foot is on the ground
G=dict(walk=dict(step=.50,cyc=25,duty=.60),run=dict(step=1.02,cyc=16,duty=.34))
def anklefrom(ballx,y,pit,yaw=90):   # ankle position when the ball of the foot stays put and the heel lifts by pit
    o=rot(yaw,pit)@V((0,-.105,-.090));return V((ballx,y,0))-o
def heelfrom(hx,y,pit,yaw=90):o=rot(yaw,pit)@V((0,.060,-.090));return V((hx,y,0))-o
def foot(g,ph,x,side,of):
    c=G[g];v=2*c['step']/c['cyc'];d=c['duty'];n=math.floor(ph);u=ph-n;y=side*(.075 if g=='walk' else .045)
    mid=lambda k:(k-of+d/2)*c['cyc']*v+( .02 if g=='walk' else .03)      # where the ankle stands during step k
    def stance(k,q):
        X=mid(k)
        if g=='walk':
            if q<.13:p=-22*(1-q/.13);a=heelfrom(X-.060,y,p);return a,p,0
            lift=max(0,(q-.55)/.45);p=48*lift**1.5;return anklefrom(X+.105,y,p),p,-p
        p=10*(1-q/.25) if q<.25 else 62*max(0,(q-.45)/.55)**1.3
        return anklefrom(X+.105,y,p),p,-p
    if u<d:a,p,t=stance(n,u/d);return a,90,p,t
    q=(u-d)/(1-d);a0,p0,_=stance(n,1);a1,p1,_=stance(n+1,0);s=q*q*(3-2*q)
    e=s*.6+q*.4
    a=a0.lerp(a1,e);H_=.055 if g=='walk' else .36
    a.z+=H_*math.sin(math.pi*q**(.55 if g=='walk' else .85))**(1.0)
    p=K(q,(0,p0),(.30,p0+(8 if g=='walk' else 34)),(.75,-6. if g=='walk' else 14.),(1,p1));return a,90,p,-max(0,p0*(1-q*5))
def gait(g,f):
    c=G[g];ph=f/c['cyc'];x=f*2*c['step']/c['cyc'];P={};w=g=='walk'
    z=.655+.016*cos(2*(ph-.30)) if w else .600-.050*cos(2*(ph-.19))
    P['pelvis']=V((x+(.0 if w else .06),(.016 if w else .010)*sin(ph+.03),z))
    A,Bc=(7,8) if w else (13,20)
    P['hipR']=(90-A*cos(ph),3 if w else 13,(3.5 if w else 5)*sin(ph));P['chestR']=(90+Bc*cos(ph-.03),(3 if w else 19)+(1 if w else 3)*cos(2*(ph-.1)),(-2.5)*sin(ph))
    P['headR']=(84+(1.5 if w else 3)*cos(ph-.08),(1 if w else 3)+1.5*cos(2*(ph-.2)),1.0*sin(ph-.1))
    for q,s_,of in(('.L',1,0),('.R',-1,.5)):
        P['foot'+q]=foot(g,ph+of,x,s_,of);k=-cos(ph+of-.04);k2=-cos(ph+of-.10)
        if w:P['hand'+q],P['handD'+q]=hang(h,P,s_,4+24*k,16+13*max(0,k2)+5*k2,.09)
        else:P['hand'+q],P['handD'+q]=hang(h,P,s_,-8+50*k,88+22*k2,.10-.12*max(0,k))
        P['pole'+q]=V((-1,s_*.25,-.2))
    return P
def jump(f):
    P={};g=9.8/24**2;T0,T1=22,40;vx=2.35/(T1-T0);z0=.665;vz=g*(T1-T0)/2+(.60-z0)/(T1-T0)
    x=K(f,(1,0.),(14,-.06),(T0,.16,'i'));z=K(f,(1,.678),(4,.682),(14,.43),(17,.42),(T0,z0,'i'))
    if f>T0:t=min(f,T1)-T0;x=.16+vx*t;z=z0+vz*t-g*t*t/2
    if f>T1:x=K(f,(T1,.16+2.35),(T1+5,2.55,'o'),(T1+16,2.545),(70,2.545));z=K(f,(T1,.60),(T1+5,.36,'o'),(T1+8,.37),(T1+19,.690),(T1+24,.680),(70,.682))
    P['pelvis']=V((x,0,z));ln=K(f,(1,2.),(14,48.),(17,50.),(T0,12.,'i'),(27,-4.),(34,26.),(T1,22.),(T1+5,54.,'o'),(T1+8,52.),(T1+19,-2.),(70,2.))
    P['hipR']=(90,ln*.55,0);P['chestR']=(90,ln,0);P['headR']=(K(f,(1,70.),(10,86.),(T1+12,86.),(T1+22,52.)),K(f,(1,2.),(14,14.),(T0,-12.),(34,22.),(T1+5,30.),(T1+10,24.),(T1+20,0.)),0)
    P['sq']=K(f,(12,1.),(15,.95),(T0,1.05),(27,1.03),(T1,1.02),(T1+4,.92),(T1+10,1.0))
    sw=K(f,(1,4.),(14,-62.),(16,-66.),(T0+3,112.),(30,136.),(T1,62.),(T1+5,-28.),(T1+9,-34.),(T1+20,12.),(T1+26,3.));el=K(f,(1,14.),(14,26.),(T0,24.),(30,36.),(T1,40.),(T1+6,20.),(T1+20,20.),(70,14.))
    for q,s_ in(('.L',1),('.R',-1)):
        P['hand'+q],P['handD'+q]=hang(h,P,s_,sw+s_*4,el,.13+.10*(T0<f<T1));P['pole'+q]=V((-1,s_*.4,-.2)) if sw<80 else V((.2,s_*.8,-1))
        y=s_*.095;ya=90+s_*7;st=s_*.05
        if f<=T0:p=K(f,(16,0.),(T0,58.,'i'));P['foot'+q]=(anklefrom(.105+st,y,p,90),ya,p,-p)
        elif f<T1:
            q_=(f-T0)/(T1-T0);a=anklefrom(.105+st,y,58);b=heelfrom(2.47+st,y,-16);hipz=P['pelvis']
            tuck=hipz+V((K(q_,(0,-.30),(.45,-.05-st),(.8,.26),(1,.0)),y,K(q_,(0,-.50),(.45,-.33),(.8,-.47),(1,-.55))))
            m=ease(min(1,q_/.30),'s');n_=ease(max(0,(q_-.62)/.38),'s');pt=K(q_,(0,58.),(.45,40.),(.85,-14.),(1,-16.));ft=a.lerp(tuck,m).lerp(b,n_);hj=hipz+rot(*P['hipR'])@V((s_*.082,0,-.01));dd=ft-hj;P['foot'+q]=(hj+dd*min(1,.594/dd.length),ya,pt,0)
        else:p=K(f,(T1,-16.),(T1+2,0.));P['foot'+q]=(heelfrom(2.47+st,y,p),ya,p,0)
    return P
N={'walk':50,'run':48,'jump':70}[MODE];FN={'walk':lambda f:gait('walk',f),'run':lambda f:gait('run',f),'jump':jump}[MODE]
h.gest(*{'walk':('relax','relax'),'run':('fist','fist'),'jump':('open','open')}[MODE])
def nk(f):h.solve(FN(f));return h.B['neck'].translation.copy()
pp=[nk(f) for f in range(-12,N+2)];v=V((0,0,0));VL={}
for i,(a,b) in enumerate(zip(pp,pp[1:])):v=v*.74+(b-a)*FPS*.26;VL[i-11]=v.copy()
# stage: warm evening street, plain enough to judge the feet
sky=grad('sky',[(.0,'F2B27C'),(.505,'F6C58C'),(.56,'E99A86'),(.68,'9C6C98'),(.9,'544A80')],260,150,-130);sky.scale.x=5
disc(30,149.5,24,13,'FFE0A6',.25);disc(20,149,24,13,'FFF0CC')
random.seed(3)
def quad(x0,x1,y0,y1,z,m):return obj('q',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,0,False)
SHADOW.node_tree.nodes['Emission'].inputs[0].default_value=lin('9A6A80')
quad(-60,90,-12,3.2,-.004,flat('road','D9A08E'));quad(-60,90,3.2,3.5,.10,flat('kerb','F0C6A2'));quad(-60,90,3.5,60,.10,flat('pave','C68A88'));obj('kf',[(-60,3.2,0),(90,3.2,0),(90,3.2,.1),(-60,3.2,.1)],[(0,1,2,3)],flat('kf','8E5C7A'),0,False)
for i in range(-30,60):quad(i-.012,i+.012,-12,3.2,.0,flat('tk','C48C82')) if i%1==0 else 0
for i in range(-16,30):quad(i*3,i*3+1.5,1.0,1.14,.001,flat('dash','F4D9BC'))
W1=mat('w1','B0677C','74456E',None);W2=mat('w2','C98078','8A5074',None);W3=mat('w3','94587C','5E3C6A',None);WI=flat('wi','E9B283');WD=flat('wd','5A3A66')
x=-40
while x<70:
    w=random.uniform(3,6);hh=random.uniform(4,9);y=random.uniform(9,12);m=random.choice((W1,W2,W3));vv=[(x+a*w,y+b*5,c*hh) for c in(0,1) for a,b in((0,0),(1,0),(1,1),(0,1))];obj('b',vv,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],m,.03,False)
    for i in range(int(w/1.1)):
        for j in range(int(hh/1.5)):X=x+.45+i*1.1;Z=.9+j*1.5;obj('wi',[(X,y-.02,Z),(X+.55,y-.02,Z),(X+.55,y-.02,Z+.8),(X,y-.02,Z+.8)],[(0,1,2,3)],WI if random.random()<.4 else WD,0,False)
    x+=w+random.choice((0,0,.8))
POLE=mat('pole','6A4668','43305A',None)
for i in range(-5,9):v_,f_=limb(4.2,.06,.05,1,10,3);obj('pole',[(p[0]+i*7+2,5+p[2],p[1]) for p in v_],[tuple(reversed(k)) for k in f_],POLE,.014)
DUST=mat('dust','FBE3C6','D19E9C',None,-.05);puffs=[]
def puff(f0,p,v,r,l):
    vv,ff=[],[]
    for i in range(6):g_,h_=sph(random.uniform(.35,.6),14,8,(random.uniform(-.8,.8),random.uniform(-.4,.4),random.uniform(-.2,.4)));q=len(vv);vv+=g_;ff+=[tuple(q+e for e in g) for g in h_]
    puffs.append((obj('puff',vv,ff,DUST,0),f0,V(p),V(v),r,l))
if MODE=='run':
    for k in range(1,7):f0=(k*.5+.30)*16;xx=f0*2*1.02/16;[puff(f0+random.random(),(xx-.18,.0,.03),(-random.uniform(.2,1),random.uniform(-.4,.4),random.uniform(.3,.9)),random.uniform(.035,.075),11) for _ in range(3)]
if MODE=='jump':
    for i in range(6):puff(22,(-.02,random.uniform(-.2,.2),.03),(-random.uniform(.3,1.2),random.uniform(-.5,.5),.5),random.uniform(.05,.09),14)
    for i in range(16):a=i/16*T2;puff(41,(2.52,0,.03),(2.3*math.cos(a),1.7*math.sin(a),random.uniform(.2,.6)),random.uniform(.06,.11),17)
def upd(f):
    t=f/FPS;P=FN(f);h.solve(P);x=P['pelvis'].x
    b=.1 if (MODE=='walk' and f in(30,31)) or (MODE=='jump' and f in(57,58)) else 1;h.express(b,{'walk':0,'run':9,'jump':5}[MODE],2.2 if MODE=='jump' and 22<f<40 else 1);h.solve(P)
    scarf(h,sc,t,V((-.25,.12,-.75 if MODE!='run' else -.3))-VL[f]*(1.0 if MODE!='walk' else .8))
    for o,f0,p,v,r,l in puffs:
        a=(f-f0)/l;o.hide_render=not 0<=a<1
        if 0<=a<1:e=1-(1-a)**2.2;k=r*(.4+1.5*e)*(1-a**2.5);o.location=p+v*e*l/FPS*.7+V((0,0,k*.3));o.scale=(k,k,k*.9)
    n=noise(t*.8,1)*.008
    if MODE=='walk':xx=f*2*.5/25;look(V((xx+K(f,(1,1.7),(50,2.3)),-3.7,1.02+n)),V((xx+.05,0,.85)),43)
    elif MODE=='run':xx=f*2*1.02/16;look(V((xx+K(f,(1,1.6),(48,2.9)),K(f,(1,-3.9),(48,-3.1)),.66+n)),V((xx+.12,0,.86)),42,2)
    else:cx=K(f,(1,.55),(20,.75),(40,1.95),(70,2.35));sh=.05*math.exp(-(f-41)/3)*math.sin(f*3) if f>=41 else 0;look(V((cx+1.6,K(f,(40,-4.9),(70,-3.4)),.78+sh)),V((cx,0,.98+sh)),38)
if out=='bake':
    pr={};mx={}
    for f in range(1,N+1):
        P=FN(f);h.solve(P);b={k:round(v,2) for k,v in h.reach.items() if v>1.005}
        if b:print('OVER',MODE,f,b)
        for q in('.L','.R'):
            m=h.B['foot'+q]@Matrix.Rotation(rad(19.2),4,'X');pts={'heel':m@V((0,-.066,-.090)),'ball':h.B['toe'+q]@V((0,0,0)),'tip':h.B['toe'+q]@V((0,.07,0))}
            lo=min(p.z for p in pts.values())
            if lo<-.012:print('BELOW FLOOR',MODE,f,q,round(lo*100,1),'cm')
            for k,p in pts.items():
                o=pr.get((q,k))
                if o and p.z<.004 and o.z<.004 and (p-o).length>.012:k!='tip' and print('SLIDE',MODE,f,q,k,round((p-o).length*100,1),'cm')
                pr[(q,k)]=p.copy()
        for q in('.L','.R'):
            for part in('hand','foot'):
                a=h.B[part+q].translation-(V((P['pelvis'].x,0,0)));k=part+q;o=mx.setdefault(k,[]);o.append(a.copy())
    for k,o in mx.items():
        s=[(b-a).length*24 for a,b in zip(o,o[1:])];w_=max(range(1,len(s)),key=lambda i:abs(s[i]-s[i-1]));print('   at frame',w_+1,[round(e,1) for e in s[max(0,w_-3):w_+4]]);j=[abs(b-a) for a,b in zip(s,s[1:])];print(MODE,k,'top speed %.1f m/s, biggest change in one frame %.1f'%(max(s),max(j)))
else:
    for f in frames:S.frame_set(f);upd(f);S.render.filepath=f'{out}/{MODE}{f:03d}.png';bpy.ops.render.render(write_still=True)
