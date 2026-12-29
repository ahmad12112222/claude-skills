from human import *
import json
MODE_=sys.argv[7] if len(sys.argv)>7 else 'c'    # c = characters, b = background only
N=318
# ---- mouth shapes from the word times ElevenLabs returned
G2P=dict(youve='UF',been='MEL',quiet='UAeS',all='OL',night='LAES',whats='UAS',wrong='UOe',leave='LEF',him='eM',the='Le',boys='MOES',just='SAS',tired='SAeL',im='AEM',**{'not':'LAS'},listening='LESeLE',somebody='SOMALE',followed='FALOS',us='AS',here='eEe')
WORDS=dict(girl=(8,[("youve",.16,.32),("been",.44,.56),("quiet",.76,.96),("all",1.04,1.2),("night",1.28,1.8),("whats",2.16,2.4),("wrong",2.64,3.05)]),
 man=(94,[("leave",.24,.48),("him",.6,.92),("the",1.26,1.34),("boys",1.36,1.68),("just",1.76,1.92),("tired",2.0,2.5)]),
 hero=(170,[("im",.08,.24),("not",.36,.48),("tired",.52,1.02),("im",1.5,1.62),("listening",1.68,2.24),("somebody",2.72,3.2),("followed",3.28,3.6),("us",3.66,3.8),("here",3.84,4.22)]))
def track(who):
    st,ws=WORDS[who];o=['rest']*(N+2)
    for w,a,b in ws:
        a,b=st+a*24-1,st+b*24;v=G2P[w];n=max(len(v),1);nf=max(2,round(b-a));k=min(n,max(1,nf//2+(nf%2>0)))
        if k<n:keep=sorted(sorted(range(n),key=lambda i:-dict(M=5,F=5,A=4,O=4,U=3,E=2).get(v[i],1))[:k]);v=''.join(v[i] for i in keep)
        for f in range(nf+1):
            i=int(round(a))+f
            if 0<i<=N:o[i]=v[min(len(v)-1,int(f/(nf+1)*len(v)))]
    return o
TR={w:track(w) for w in WORDS}
if out=='track':
    for w in TR:print(w,''.join('.' if x=='rest' else x for x in TR[w][WORDS[w][0]:WORDS[w][0]+110]))
    sys.exit()
SHOT=[(1,'wide'),(50,'girl'),(88,'man'),(163,'hero'),(232,'tight'),(276,'react')]
def shot(f):return [s for s in SHOT if f>=s[0]][-1]
CAMS=dict(wide=((-.05,-4.4,1.38),(-.02,0,.98),58),girl=((-.30,-2.15,1.50),(-.66,-.05,1.31),68),man=((.10,-2.2,1.42),(.66,-.05,1.31),64),hero=((.28,-2.5,1.24),(.03,-.10,1.23),60),tight=((.22,-1.85,1.16),(.02,-.12,1.27),74),react=((.0,-2.9,1.16),(.0,0,1.17),52))
S.render.image_settings.color_mode='RGBA'
if MODE_=='b':
    # a rooftop at dusk: every colour from one warm-to-violet family
    grad('sky',[(.0,'F7C08A'),(.505,'F4A878'),(.53,'E58A7C'),(.58,'A9668E'),(.70,'5E4A86'),(.9,'33305F')],320,190,-160)
    random.seed(8);disc(17,189,48,16,'FFE2A8',.35);disc(12,188,48,16,'FFF0CE')
    for i in range(9):
        x=random.uniform(-90,90);z=random.uniform(22,60);[disc(1,187-i*.1,x+k*4,z+random.uniform(-.6,.6),'F2A48C',.0) for k in range(0)]
        w=random.uniform(12,28);obj('cl',[(x-w,187,z),(x-w*.4,187,z+1.6),(x+w*.3,187,z+2.2),(x+w,187,z+.6),(x+w*.4,187,z-.5),(x-w*.5,187,z-.4)],[(0,1,2,3,4,5)],flat('cl','D07E8C' if z<40 else '7D5C94'),0,False)
    WI=[flat('wi',c) for c in('FFD48A','F6B878','FFE7B4')]
    for lay,(y,c0,c1,h0,h1,n) in enumerate(((120,'9A6488','8A5A84',4,20,26),(75,'74507E','664878',0,10.5,20),(42,'54406E','483865',-3,4.6,13))):
        m=mat('b%d'%lay,c0,c1,None);X=-y*.75
        while X<y*.75:
            w=random.uniform(y*.05,y*.12);z=random.uniform(h0,h1);obj('b',[(X+a*w,y+b*4,-40+(z+40)*c) for c in(0,1) for a,b in((0,0),(1,0),(1,1),(0,1))],[(0,1,5,4),(1,2,6,5),(3,0,4,7),(4,5,6,7)],m,0,False)
            if random.random()<.45:obj('ant',[(X+w*.5,y,z),(X+w*.5+.12*y/60,y,z),(X+w*.5+.1*y/60,y,z+y*.06),(X+w*.5,y,z+y*.06)],[(0,1,2,3)],m,0,False)
            u=y*.0075
            for i in range(1,int(w/u/2)):
                for j in range(1,int((z+20)/u/2.6)):
                    if random.random()<.30-.05*lay:a,b=X+i*u*2,z-j*u*2.6;obj('w',[(a,y-.1,b),(a+u,y-.1,b),(a+u,y-.1,b+u*1.4),(a,y-.1,b+u*1.4)],[(0,1,2,3)],random.choice(WI),0,False)
            X+=w*random.uniform(1.0,1.15)
    # own roof: parapet behind, water tank, pipes, string of lamps
    BR=texture(mat('br','8A5E70','553C62',None),scale=1.6,lo=.84,hi=1.08);CP=texture(mat('cp','C08A7C','7A5270',None),scale=3)
    def box(a,b,m,l=.012):x0,y0,z0=a;x1,y1,z1=b;return obj('bx',[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,l,False)
    box((-14,1.9,-1),(14,2.2,.92),BR);box((-14.1,1.82,.92),(14.1,2.28,1.02),CP)
    ln=flat('mort','6B4860')
    for j in range(7):
        z=.08+j*.13;obj('m',[(-14,1.885,z),(14,1.885,z),(14,1.885,z+.010),(-14,1.885,z+.010)],[(0,1,2,3)],ln,0,False)
        for i in range(-34,34):
            if random.random()<.55:x=i*.34+(j%2)*.17;obj('m',[(x,1.885,z),(x+.010,1.885,z),(x+.010,1.885,z+.13),(x,1.885,z+.13)],[(0,1,2,3)],ln,0,False)
    TK=texture(mat('tk','7C4E5C','43305A',None),(1,1,.15),scale=5,lo=.80,hi=1.1)
    def cyl(p,r0,r1,h,m,l=.014):v,f=loft([(0,r0,r0,0),(h,r1,r1,0)],28);return obj('cy',[(p[0]+a,p[1]+c,p[2]+b) for a,b,c in v],[tuple(reversed(k)) for k in f],m,l,False)
    cyl((-3.6,5.2,1.9),.95,.90,1.7,TK);cyl((-3.6,5.2,3.6),1.02,.05,.55,TK)
    for x in(-.7,.7):
        for y in(-.4,.4):cyl((-3.6+x,5.2+y,.2),.06,.06,1.75,TK)
    cyl((3.3,3.4,.2),.16,.16,1.65,CP);cyl((3.3,3.4,1.85),.30,.05,.28,CP);cyl((4.6,5,.2),.05,.05,4.2,TK)
    LP=flat('lp','FFE9B0',strength=1.3);WR=flat('wr','2A2038');pr=None
    for i in range(29):
        s_=i/28;x=-3.2+7.8*s_;z=3.25-.9*4*s_*(1-s_)*.62+.5*s_;p=V((x,3.6,z))
        if pr:d=(p-pr).normalized();q=V((-d.z,0,d.x))*.010;obj('wr',[tuple(pr+q),tuple(p+q),tuple(p-q),tuple(pr-q)],[(0,1,2,3)],WR,0,False)
        if i%3==1:v,f=sph(.048,14,10,tuple(p-V((0,0,.075))),(1,1,1.2));obj('lp',v,f,LP)
        pr=p
    for f in frames:
        c=CAMS[f];look(V(c[0]),V(c[1]),c[2]);S.render.filepath=f'{out}/{f}.png';bpy.ops.render.render(write_still=True)
    sys.exit()
S.render.film_transparent=True
SEAT=.46
g=Human('G','GIRL');g.place_at((-.72,.02,0));m=Human('M','MAN',1.20);m.place_at((.78,.02,0));h=Hero('H','A');sc=[ribbon('a',5,18,h.M['scarf']),ribbon('b',5,16,h.M['scarf'])]
SHADOW.node_tree.nodes['Emission'].inputs[0].default_value=lin('6E4A6E')
LG=texture(mat('ledge','B98478','74506E',None),scale=2.2,lo=.86,hi=1.07);LD=texture(mat('ledge2','8E6274','584060',None),scale=2.2,lo=.86,hi=1.07)
def slab(a,b,m,l):x0,y0,z0=a;x1,y1,z1=b;obj('bx',[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,l,False)
slab((-6,-.20,SEAT-.09),(6,.55,SEAT),LG,.008);slab((-6,-.13,-.02),(6,.5,SEAT-.09),LD,0);obj('fl',[(-6,-6,0),(6,-6,0),(6,.6,0),(-6,.6,0)],[(0,1,2,3)],texture(mat('fl','A87A7E','6A4A6C',None),scale=1.4,lo=.88,hi=1.05),0,False)
amp={}
import wave,numpy as np
for w in WORDS:
    a=wave.open(w+'.wav');x=np.frombuffer(a.readframes(a.getnframes()),'<i2').astype(float)/32768;amp[w]=[float(np.sqrt((x[max(0,int((f-WORDS[w][0]-1.5)/24*44100)):max(1,int((f-WORDS[w][0]+1.5)/24*44100))]**2).mean())) if WORDS[w][0]<=f<=WORDS[w][0]+110 and int((f-WORDS[w][0]+1.5)/24*44100)<=len(x)+4000 and len(x[max(0,int((f-WORDS[w][0]-1.5)/24*44100)):max(1,int((f-WORDS[w][0]+1.5)/24*44100))]) else 0 for f in range(N+2)];q=max(amp[w]);amp[w]=[v/q for v in amp[w]];amp[w]=[sum(amp[w][max(0,i-2):i+3])/5 for i in range(N+2)]
def sit(o,f,k,ph,hip,lean,hd,hands,feet,speak):
    t=f/24;br=math.sin(t*1.75+ph)*.6;P=dict(pelvis=V((0,0,(SEAT+.075*k)/k)),hipR=(hip,-4,0),chestR=(hip*1.2,lean+br,math.sin(t*.6+ph)*.8));e=speak
    P['headR']=(hd[0]+1.2*math.sin(t*.9+ph)+e*2.5*math.sin(t*5.3),hd[1]+e*4.5-br*.4,hd[2]+e*2*math.sin(t*3.1+ph))
    f_=rot(hip)
    for q,x,H_,F_ in(('.L',1,hands[0],feet[0]),('.R',-1,hands[1],feet[1])):
        P['hand'+q]=f_@V(H_[:3])+V((0,0,br*.002));P['handD'+q]=(f_@V(H_[3:])).normalized();P['pole'+q]=f_@V((x*1.0,.5,-.35));P['foot'+q]=(f_@V((F_[0],F_[1],.090)),hip+x*7,0,0)
    return P
def blink(f,l):return min([1]+[abs(f-b)*.42+.0 for b in l])
def upd(f):
    s0,sh=shot(f);t=f/24
    sit_=(SEAT+.09)/1.13
    # --- girl: leans in to ask, then turns to follow the talk, then freezes
    e=amp['girl'][f];late=K(f,(278,0.),(287,1.,'o'))
    hy=K(f,(1,30.),(8,46.),(86,44.),(100,62.),(150,60.),(168,44.),(280,42.),(288,-34.,'o'));P=sit(g,f,g.k,0,14,K(f,(1,8.),(14,17.),(90,13.),(278,12.),(292,6.)),(hy,K(f,(1,4.),(60,8.),(80,3.),(278,4.),(288,-3.)),K(f,(1,0.),(58,0.),(68,7.),(90,4.),(280,0.))),((.13,-.31,.56,-.25,-1,-.35),(-.10,-.32,.555,.35,-1,-.35)),((.10,-.41),(-.10,-.36)),e)
    b=blink(f,(30,84,150,210,262));gx=K(f,(1,.5),(274,.5),(282,-.7,'o'));vis=TR['girl'][f]
    g.solve(P);g.face_(dict(vis=vis,lid=0 if b<.3 else .55 if b<.8 else 1.25 if late>.5 else 1.0,gx=round(gx*2)/2,brow=-.6 if late>.5 or 8<=f<88 else 0,by=1.2 if late>.5 else .5 if 55<f<88 else 0,mood=0))
    # --- man: arms folded on knees, waves the question away
    e=amp['man'][f];hy=K(f,(1,-24.),(30,-38.),(86,-40.),(97,-50.),(130,-42.),(170,-36.),(280,-34.),(290,34.,'o'))
    ln=K(f,(1,16.),(94,15.),(104,20.),(150,17.),(278,16.),(293,6.));up=K(f,(95,0.),(107,1.),(122,1.),(134,0.))
    P=sit(m,f,m.k,1.7,-12,ln,(hy,K(f,(1,8.),(96,5.),(160,9.),(280,8.),(290,-2.)),K(f,(1,0.),(94,0.),(104,-5.),(140,0.))),((.16,-.31,.545,-.5,-1,-.3),tuple(V((-.11,-.33,.55,)).lerp(V((-.20,-.36,.80)),up))+tuple(V((.5,-1,-.3)).lerp(V((-.35,-.75,.6)),up))),((.13,-.40),(-.12,-.44)),e)
    b=blink(f,(44,118,190,250));vis=TR['man'][f];m.solve(P);m.gest('relax','open' if up>.4 else 'relax');m.face_(dict(vis=vis,lid=0 if b<.3 else .55 if b<.8 else 1.15 if late>.5 else .85,gx=round(K(f,(1,-.5),(278,-.5),(285,.5,'o'))*2)/2,brow=.6 if f>=276 else .3,by=.6 if late>.5 else 0,mood=0))
    # --- hero: still, eyes down, then looks up past the camera
    e=amp['hero'][f];hy=K(f,(1,4.),(160,6.),(172,-6.,'o'),(200,-4.),(228,8.),(238,20.,'o'),(318,22.));hp=K(f,(1,16.),(160,15.),(176,5.,'o'),(228,7.),(238,0.,'o'),(318,-1.))
    P=sit(h,f,1,3.1,0,K(f,(1,12.),(165,11.),(178,6.),(232,5.),(240,1.,'o')),(hy,hp,K(f,(1,2.),(170,0.),(236,-3.))),((.085,-.27,.63,-.5,-1,-.4),(-.085,-.27,.63,.5,-1,-.4)),((.095,-.36),(-.095,-.33)),e)
    h.solve(P);b=blink(f,(20,72,140,176,214,300));lid=K(f,(1,.62),(162,.62),(172,1.),(230,1.),(237,1.12))
    MO=dict(rest=(0,0,0),M=(0,0,0),E=(.034,.012,1),A=(.030,.030,1),e=(.027,.017,1),O=(.019,.026,0),U=(.013,.016,0),F=(.025,.008,1),L=(.025,.019,1),S=(.028,.009,1))
    v=TR['hero'][f];h.talk=MO[v];h.gaze=(K(f,(1,.0),(168,-.2),(228,0.),(236,1.2,'o')),K(f,(1,-.9),(164,-.9),(172,0.,'o')))
    h.express(min(lid,.12 if b<.3 else .5 if b<.8 else 9),K(f,(1,-6.),(226,-6.),(236,16.,'o')),1);h.solve(P)
    scarf(h,sc,t,V((-.55-.25*math.sin(t*1.3),.10,-1.0)))
    c=CAMS[sh];dst=(V(c[0])-V(c[1])).length*50/c[2]/3.6;[o.lines(max(.42,min(1.1,dst))) for o in(g,m,h)]
    x=(f-s0)/60;look(V(c[0])+V((0,.045*x,0)),V(c[1]),c[2])
if out=='bake':
    pr={};sp={};cuts={a for a,_ in SHOT};bad=[]
    for f in range(1,N+1):
        upd(f)
        for o in(g,m,h):
            for k,v_ in o.reach.items():
                if v_>1.002:bad.append((f,o.name,k,round(v_,2)))
            for b in('head','hand.L','hand.R','foot.L','foot.R'):
                p=(o.W@o.B[b]).translation;k=(o.name,b);d=(p-pr.get(k,p)).length*24;pr[k]=p.copy();sp.setdefault(k,[]).append(d)
    print('OVERREACH',len(bad),bad[:4])
    for k,v_ in sp.items():j=[abs(a-b) for a,b in zip(v_[1:],v_[2:])];print('MOVE',k,'max speed %.2f m/s, biggest step %.2f at frame %d'%(max(v_),max(j),j.index(max(j))+3))
    sys.exit()
os.makedirs(out,exist_ok=True)
for f in frames:S.frame_set(f);upd(f);S.render.filepath=f'{out}/{f:04d}.png';bpy.ops.render.render(write_still=True)
