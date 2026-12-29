"""Eight more side characters: people, two aliens, a machine and a villain. Same system as cast.py plus props built here."""
from cast import *
ST=('EADFC8','A897A6')
CAST.update(
 VERA=dict(k=1.21,g=.88,hs=1.13,fw=.98,jaw=-.04,hair='swept',hc=('C9D3EA','7A7FB0'),out='jacket',neck='roll',nc=('2A2838','171523'),coat=('343A5E','1C2040'),trim=('E4B04A','9A5A4A'),pant=('6A6478','3C3852'),shoe=('211D2C','130F1C'),ear=2,
  face=F('B87850','854A48','D09670','40202A',girl=1,nw=1.05,browk=.0070,arch=.5,brow=('8A90B4','C9D3EA'),eye=(.0166,.0080),lash=.0032,iris=('1E4A4E','2F9A94','8FE0D0'),lips=('9A4A4C','702F3C','C07A74'),lip=.0046,scar=[(.050,.112),(.046,.092),(.052,.070)],scarc='E2AE94'),tint='9E82AC'),
 HARJ=dict(k=1.23,g=1.10,hs=1.17,nl=.066,fw=1.04,jaw=.04,hair='turban',hc=('F08A2C','A2453E'),out='coat',neck='shirt',nc=('F6EEDC','B2A4BA'),coat=('28506A','1A2C50'),trim=('E8C25A','9A6A50'),pant=('E9DFCC','A79AB2'),shoe=('5A3A30','35222C'),
  face=F('B4764C','83493F','CC9468','3E1E24',nw=1.22,browk=.0098,arch=.6,brow=('1C1518','35282C'),eye=(.0160,.0080),iris=B_IR,beard=('1E171C','3A2E34','55464A'),lips=('A0605A','74403F','C48478')),tint='A080A2'),
 ROSA=dict(k=.99,g=1.20,hs=1.19,nl=.060,fw=1.10,fh=.95,jaw=.10,belly=.26,hair='curls',hc=('C8502C','7A2A38'),out='skirt',neck='crew',coat=('F2D25C','B0804E'),trim=('F7F1E6','B4AABE'),pant=('3E8A6C','245268'),shoe=('8E3B46','54243C'),
  face=F('F6CDB4','CF8E84','FFE4D0','7E4244',girl=1,nw=1.10,freckles='D08A62',blush='F0705E',blusha=95,eye=(.0162,.0094),browk=.0060,arch=1.3,brow=('8E3A28','B8583A'),iris=('2E5A34','5E9A4E','A8D48A'),lips=('D0505A','9A3244','EC8A88'),lip=.0050),tint='B793AE',prop='apron'),
 BRAM=dict(k=1.26,g=1.14,hs=1.12,nl=.064,fw=1.04,jaw=.18,hair='helmet',hc=('56684A','2F3C42'),out='jacket',neck='scarf',nc=('B49A6A','75566A'),coat=('6A7654','3C464A'),trim=('4A5440','2A3238'),pant=('59603F','333A3E'),shoe=('2E2A2C','1A171E'),
  face=F('E2AE88','B0766A','F4CBA6','56282C',nw=1.18,browk=.0084,arch=.2,eye=(.0148,.0064),brow=('5E4430','7E6248'),iris=('38506A','6A8CAC','AECBE0'),lips=('B4685E','844548','D08C80'),stub='6A4C3E',lines=0,scar=[(-.060,.100),(-.044,.088),(-.030,.070)],scarc='F6D2BC',blusha=60),tint='AC88A6',prop='pack'),
 SILAS=dict(k=1.46,g=.92,hs=1.05,nl=.090,fw=.92,fh=1.08,jaw=-.06,hair='hat',hc=('26203A','130F22'),out='coat',neck='scarf',nc=('8C1F3C','4C1034'),coat=('2A2342','151028'),trim=('8C1F3C','4C1034'),pant=('1E1A2E','110E1C'),shoe=('17131F','0C0A12'),sole=('8C1F3C','4C1034'),
  face=F('CFC6D8','8A7CA2','E6E0EE','2A1C38',browk=.0060,arch=-.3,tilt=.34,eye=(.0172,.0062),brow=('17121F','2A2234'),white='F8D860',iris=('5A1010','C22A1E','FF8A3C'),lips=('5A3048','3A1C32','7E4A62'),blusha=0),tint='9A86BC',prop='mask'),
 ORU=dict(k=1.42,g=.74,hs=1.24,nl=.110,fw=.90,fh=1.26,jaw=-.22,nose=.25,hair='halo',hc=('F0C65A','A0643E'),out='dress',neck='roll',nc=('F0E8D8','ACA0C0'),coat=('5A3E8C','32225E'),trim=('F0C65A','A0643E'),pant=('5A3E8C','32225E'),shoe=('2A2040','171228'),sole=('2A2040','171228'),
  face=F('5CBCB4','2F6E8E','8CE0CC','153A4C',nw=.7,es=.036,ir=.0120,eye=(.0225,.0135),tilt=.22,browk=.0012,arch=.8,brow=('2F6E8E','2F6E8E'),white='F6E9A8',iris=('102A3C','1E5A70','F0C65A'),lips=('2F7E8A','1E5468','7CCAC0'),lip=.0024,mw=.7,lines=1,blush='3E8EA8',blusha=70,freckles='F0D070'),tint='8E84B8'),
 PIP=dict(k=.66,g=.86,hs=1.30,nl=.050,fw=1.20,fh=.84,jaw=-.12,nose=.12,hair='antenna',hc=('F08AAE','964A82'),out='shorts',neck='scarf',nc=('F2C64A','A6683E'),coat=('F4F0E8','ACA4C0'),trim=('F08AAE','964A82'),pant=('4E5AA0','2E3470'),shoe=('F08AAE','964A82'),
  face=F('A6DC8C','5E9A84','CDF2AE','2C5444',mono=1,nw=.55,es=.041,ir=.0165,eye=(.0245,.0190),browk=.0026,arch=1.2,brow=('5E9A84','5E9A84'),iris=('1A1230','3A2468','8E6AE0'),lips=('5A9A74','3E7862','A8D898'),mw=.7,lip=.0024,blush='F09A7E',blusha=95,freckles='6EAE7A'),tint='9A8EBC'),
 UNIT7=dict(k=1.38,g=1.16,hs=1.10,nl=.050,hair='robot',hc=('E4E2EC','8E88AC'),out='vest',neck='none',coat=('E4E2EC','8E88AC'),trim=('3A3650','1F1C32'),pant=('3A3650','1F1C32'),shoe=('E4E2EC','8E88AC'),sole=('3A3650','1F1C32'),shade='1F1C32',
  face=F('3A3650','1F1C32','55507A','171225'),tint='9A8EBC',prop='bot'),
)
class Side2(Side):
    def __init__(s,name,who):
        super().__init__(name,who);C_=s.C;H=C_['hair'];M=s.M;hk=C_['hs']/s.k;fw,fh=C_.get('fw',1),C_.get('fh',1);L=LN*.62;sn,cs=math.sin,math.cos;tau=math.tau;pr=C_.get('prop');g=s.G
        hd=lambda geo,m,ln=L,sh=True:s.add('head',([(x*hk*fw,y*hk*fh,z*hk) for x,y,z in geo[0]],geo[1]),m,line=ln,sh=sh)
        def rev(rows,m,c=(0,0),wob=lambda a:0,ln=L*1.2,n=48):   # rows of (height, x radius, z radius)
            v=[(c[0]+rx*cs(a),y+wob(a)*(rx/.2),c[1]+rz*sn(a)) for y,rx,rz in rows for a in[tau*j/n for j in range(n)]];return hd((v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rows)-1) for j in range(n)]),m,ln)
        tx=lambda m,q=20:texture(m,scale=q,lo=.86,hi=1.10)
        def tor(y,rx,rz,r0,m,z=0,tilt=0,n=40,ln=L):
            v=[((rx+r0*cs(b))*cs(a),y+r0*sn(b)+tilt*sn(a),z+(rz+r0*cs(b))*sn(a)) for a in[tau*i/n for i in range(n)] for b in[tau*j/10 for j in range(10)]];return hd((v,[(i*10+j,i*10+(j+1)%10,((i+1)%n)*10+(j+1)%10,((i+1)%n)*10+j) for i in range(n) for j in range(10)]),m,ln)
        if H=='turban':
            tx(M['hair'],14)
            hd(sph(1,40,20,(0,.222,-.008),(.112,.070,.122)),M['hair'])
            for y,rx,rz,tl,z in((.186,.088,.106,.034,0),(.206,.092,.108,.030,-.004),(.228,.086,.100,.022,-.006),(.250,.070,.084,.012,-.008)):
                for sg in(1,-1):
                    n=44;v=[]
                    for i_ in range(n):
                        a=tau*i_/n
                        for b in[tau*j_/10 for j_ in range(10)]:v.append(((rx+.024*cs(b))*cs(a),y+.0165*sn(b)+tl*max(0,sn(a))*(.55+.45*sg*cs(a)),z+(rz+.024*cs(b))*sn(a)))
                    hd((v,[(p*10+q,p*10+(q+1)%10,((p+1)%n)*10+(q+1)%10,((p+1)%n)*10+q) for p in range(n) for q in range(10)]),M['hair'],L*.8,False)
        if H=='curls':
            r=random.Random(3);tx(M['hair'],18);hd(sph(1,36,18,(0,.186,-.030),(.106,.098,.106)),M['hair'])
            for i in range(120):
                y=1-2*(i+.5)/120;a=i*2.39996;q=math.sqrt(1-y*y);x_,y_,z_=q*cs(a)*.118,.180+y*.112-(.04 if y<-.3 else 0),-.028+q*sn(a)*.112
                if z_>.028 and y_<.216:continue
                hd(sph(1,12,8,(x_,y_,z_),(r.uniform(.022,.032),)*3),M['hair'],L*.9,False)
        if H=='helmet':
            tx(M['hair'],20);rev(smooth([(.165,.112,.128),(.172,.122,.140),(.186,.110,.126),(.230,.102,.116),(.270,.080,.090),(.292,.040,.046),(.298,.004,.004)],10),M['hair'],(0,-.004));st=flat(name+'st','2E2A2C')
            for x in(1,-1):hd(([(x*.094,.170,.020),(x*.094,.170,.004),(x*.066,.010,.062),(x*.066,.002,.050)],[(0,1,3,2)]),st,L*.4,False);hd(sph(1,20,12,(x*.036,.222,.108),(.031,.022,.016)),st,L);hd(sph(1,20,12,(x*.036,.223,.119),(.024,.016,.010)),flat(name+'gl'+str(x),'7FC4D8'),0,False)
            tor(.222,.100,.112,.0065,st,-.002,0)
        if H=='hat':
            tx(M['hair'],16);w=lambda a:.018*cs(2*a)+.010*sn(a)
            rev(smooth([(.196,.080,.092),(.192,.190,.200),(.190,.240,.250),(.196,.242,.252),(.202,.190,.200),(.206,.098,.110)],8),M['hair'],(0,-.004),w,L*1.6,64);rev(smooth([(.200,.099,.112),(.250,.092,.106),(.310,.082,.092),(.330,.066,.074),(.322,.004,.004)],8),M['hair'],(0,-.004),ln=L*1.4);rev([(.208,.1005,.1135),(.234,.0985,.1115)],M['scarf'],(0,-.004),ln=L)
        if H=='halo':
            go=M['hair'];tor(.250,.066,.074,.0065,go,-.010)
            for i in range(7):a=rad(24+22*i);hd(limb(.055+.045*sn(a),.0065,.0022,1,8,3),go,L*.8);p=s.parts[-1];p[2]=Matrix.Translation(V((.064*cs(a)*hk*fw,.252*hk*fh,(.064*sn(a)*.3)*hk)))@Matrix.Rotation(a-math.pi/2,4,'Z')@Matrix.Diagonal((hk,hk,hk,1))
            for q in range(3):hd(sph(1,12,8,(0,.196+.016*q,.108-.004*q),(.0045,.0065,.003)),go,L*.5,False)
        if H=='antenna':
            for x in(1,-1):
                n=12;v=[];P_=[V((x*(.030+.055*(i/n)**1.3),.250+.115*sn(i/n*1.7),-.005+.02*i/n)) for i in range(n+1)]
                for p in P_:v+=[(p.x+.0065*cs(b),p.y+.0065*sn(b)*.6,p.z+.0065*sn(b)) for b in[tau*j/8 for j in range(8)]]
                hd((v,[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(n) for j in range(8)]),M['skin'],L);hd(sph(1,18,12,tuple(P_[-1]),(.022,.022,.022)),M['hair'],L)
        if pr=='mask':   # cloth over nose and mouth, folded
            v,f=[],[];n=30
            for i in range(9):
                y=.098-.118*i/8
                for j in range(n+1):a=rad(-8+196*j/n);p=hpt(max(-.010,y),a,.009);k_=.016*math.exp(-((p.x)/.03)**2)*(1-i/9);v.append((p.x*(1+.05*i/8),y-(.012*sn(a) if i==0 else 0)-.03*sn(a)*(i/8)**2,p.z+k_))
            f=[(i*(n+1)+j+1,i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1) for i in range(8) for j in range(n)];hd((v,f),M['scarf'],L)
        if pr=='bot':
            for p in [p for p in s.parts if p[1]=='head']:bpy.data.objects.remove(p[0]);p[3] and bpy.data.objects.remove(p[3]);s.parts.remove(p)
            sq=lambda a,e=.55:(math.copysign(abs(cs(a))**e,cs(a)),math.copysign(abs(sn(a))**e,sn(a)));n=48;w_=M['coat'];dk=M['pant'];gl=flat(name+'eye','FF9A3C',strength=1.3)
            def box(rows,m,c=(0,0),ln=L*1.3):
                v=[];[v.append((c[0]+rx*sq(tau*j/n)[0],y,c[1]+rz*sq(tau*j/n)[1])) for y,rx,rz in rows for j in range(n)];return hd((v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rows)-1) for j in range(n)]+[tuple((len(rows)-1)*n+j for j in range(n))]),m,ln)
            box([(.00,.060,.062),(.02,.082,.084),(.09,.090,.092),(.10,.082,.084)],dk);box([(.085,.098,.100),(.10,.104,.106),(.21,.100,.102),(.25,.080,.080),(.262,.050,.050)],w_)
            hd(([(-.080,.112,.112),(.080,.112,.112),(.086,.176,.108),(-.086,.176,.108)],[(0,1,2,3)]),flat(name+'vz','171225'),L);hd(([(-.060,.136,.115),(.060,.136,.115),(.066,.152,.113),(-.066,.152,.113)],[(0,1,2,3)]),gl,0,False)
            for x in(1,-1):hd(sph(1,20,12,(x*.106,.140,0),(.018,.034,.034)),dk)
            hd(limb(.075,.004,.003,1,8,3),dk,L*.7);s.parts[-1][2]=Matrix.Translation((.070*hk,.235*hk,-.03*hk));
            for y in(.030,.052,.074):hd(([(-.045,y,.0865),(.045,y,.0865),(.045,y+.009,.0868),(-.045,y+.009,.0868)],[(0,1,2,3)]),flat(name+'gr%d'%(y*1e3),'8E88AC'),0,False)
            for q in('.L','.R'):
                s.add('arm'+q,sph(1,28,16,(0,.02,0),(.105,.095,.100)),w_,line=L*1.5)
                s.add('fore'+q,loft(smooth([(.03,.05,.05,0),(.05,.082,.082,0),(.12,.086,.086,0),(.175,.070,.070,0),(.185,.05,.05,0)],10)),w_,line=L*1.3);s.add('shin'+q,loft(smooth([(.02,.07,.07,0),(.05,.100,.100,0),(.14,.104,.104,0),(.24,.094,.094,0),(.25,.07,.07,0)],10)),w_,line=L*1.3);s.add('thigh'+q,loft(smooth([(.08,.08,.08,0),(.10,.105,.105,0),(.20,.098,.098,0),(.22,.08,.08,0)],10)),w_,line=L*1.3)
            f_=front(.10);s.add('chest',sph(.036,24,12,(0,.10,f_[1]*g+.040),(1,1,.5)),gl,line=L);s.add('chest',sph(.052,24,12,(0,.10,f_[1]*g+.026),(1,1,.5)),dk,line=L)
        if pr=='apron':
            m=mat(name+'ap','F7F1E6','B4AABE',None);v=[]
            for i in range(13):
                y=.10-.42*i/12
                for j in range(17):a=rad(28+124*j/16);w=1+.40*i/12;v.append((.176*g*w*cs(a),y,.150*g*w*sn(a)+.010))
            s.add('hips',(v,[(i*17+j+1,i*17+j,(i+1)*17+j,(i+1)*17+j+1) for i in range(12) for j in range(16)]),m,line=L*1.2);v=[]
            for i in range(9):
                y=.235-.33*i/8;w=.070+.035*min(1,i/3)
                for j in range(9):x=w*(2*j/8-1);rx,rz=front(y);b=1+.26*math.exp(-((y+.02)/.12)**2);v.append((x*g,y,rz*g*b*(1+.7*.26*math.exp(-(y/.12)**2))*math.sqrt(max(0,1-(x/rx)**2))+.018))
            s.add('chest',(v,[(i*9+j+1,i*9+j,(i+1)*9+j,(i+1)*9+j+1) for i in range(8) for j in range(8)]),m,line=L*1.2)
        if pr=='pack':
            k_=mat(name+'pk','8A7A4E','4E4650',None);v,f=sph(1,28,14,(0,.10,-.22),(.17,.19,.10));s.add('chest',(v,f),k_,line=LN);r2=limb(.36,.062,.062,1,20,6);s.add('chest',r2,mat(name+'rl','B49A6A','75566A',None),line=LN);s.parts[-1][2]=Matrix.Translation((-.18,.32,-.20))@Matrix.Rotation(rad(-90),4,'Z')
            for x in(1,-1):
                v=[]
                for i in range(13):y=.29-.30*i/12;xx=x*(.085+.045*i/12);rx,rz=front(y);z=rz*g*math.sqrt(max(0,1-(xx/rx)**2))+.012;v+=[(xx*g-.019,y,z),(xx*g+.019,y,z)]
                s.add('chest',(v,[(2*i+1,2*i,2*i+2,2*i+3) for i in range(12)]),k_,line=L,sh=False)
        if who=='VERA':   # one machine arm, eyepatch
            me=mat(name+'me','B9BCCB','676A92','FFFFFF');dk=flat(name+'dk','2A2838')
            for b in('fore.R','hand.R'):
                for p in s.parts:
                    if p[1]==b:p[0].data.materials[0]=me
            for y in(.02,.09,.15):s.add('fore.R',loft([(y,.062,.064,0),(y+.004,.068,.070,0),(y+.020,.068,.070,0),(y+.024,.062,.064,0)]),dk,line=L*.7)
            pt=[(.012,.146),(.054,.150),(.060,.128),(.046,.108),(.022,.108),(.010,.126)];hd(([(-x,y,hpt(y,math.acos(max(-1,min(1,-x/.095))),.004).z+.003+.006*(1-abs(abs(x)-.034)/.03)) for x,y in pt],[(5,4,3,2,1,0)]),dk,L*.7,False)
            tor(.158,.0865,.108,.0032,dk,-.004,-.012,ln=0)
PZ=dict(VERA='hip',HARJ='calm',ROSA='hip2',BRAM='strap',SILAS='claw',ORU='pray',PIP='wave',UNIT7='heavy')
def stance(h,who,yaw=16,shift=1):   # weight on one leg, hands doing something: no one stands like a shop dummy
    f=rot(yaw);G=max(0,h.G-.9);w=PZ.get(who,'calm');r=.02;P=dict(pelvis=f@V((r,0,0))+V((0,0,.674)),hipR=(yaw,0,-3),chestR=(yaw-4,2,3),headR=(yaw-6,2,-2));B=lambda *v:f@V(v)
    for q,x in(('.L',1),('.R',-1)):
        P['hand'+q],P['handD'+q]=hang(h,P,x,2,14,.13+.22*max(0,h.G-1)+(.12 if h.C.get('belly',0)>.2 else 0));P['pole'+q]=B(x*.2,1,0);P['foot'+q]=(B(x*(.115 if x>0 else .15),-.02 if x<0 else .03,0)+V((0,0,.09)),yaw+x*(8 if x>0 else 24),0,0)
    def H_(q,p,d,pole,n=None):P['hand'+q]=B(*p);P['handD'+q]=B(*d).normalized();P['pole'+q]=B(*pole);n and P.__setitem__('handN'+q,B(*n).normalized())
    if w=='hip':H_('.L',(.215,-.03,.80),(-.6,-.3,-.5),(1,.35,.1))
    if w=='hip2':H_('.R',(-.27,-.06,.80),(.6,-.3,-.5),(-1,.35,.1))
    if w=='strap':H_('.L',(.17,-.24,1.03),(-.5,-.1,.8),(.7,.1,-.7))
    if w=='claw':H_('.R',(-.36,-.34,1.02),(-.3,-.8,.45),(-.8,.2,-.6),(0,.3,1));P['headR']=(yaw-10,8,-4)
    if w=='pray':H_('.L',(.05,-.30,.96),(-.55,-.4,.5),(.9,.0,-.5));H_('.R',(-.05,-.31,.93),(.55,-.4,.5),(-.9,.0,-.5))
    if w=='wave':H_('.R',(-.40,-.10,1.20),(-.15,-.1,1),(-.7,.1,-.7),(0,-1,.1))
    if w=='heavy':
        for q,x in(('.L',1),('.R',-1)):P['hand'+q]=B(x*.36,-.10,.68);P['pole'+q]=B(x,.5,.1);P['handD'+q]=B(x*-.1,-.2,-1).normalized();P['foot'+q]=(B(x*.19,0,0)+V((0,0,.09)),yaw+x*16,0,0)
        P['pelvis']=V((0,0,.655))
    g={'claw':('relax','open'),'wave':('relax','open'),'heavy':('fist','fist'),'strap':('fist','relax')}.get(w,('relax','relax'));h.gest(*g);h.place_at((0,0,0));return P
NEW=['PIP','ROSA','VERA','HARJ','BRAM','UNIT7','ORU','SILAS']
if __name__=='__main__':
    S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
    for w in sys.argv[7].split(','):
        h=Side2('H'+w,w)
        for i,yaw in enumerate((16,24)):
            P=stance(h,w,yaw);h.solve(P);w!='UNIT7' and h.face_({} if i==0 else dict(gx=.4));[setattr(p[3],'hide_render',True) for p in h.parts if p[3]];c=h.W@(h.B['head'].translation)+V((0,0,.125*h.hs*(1.1 if w in('SILAS','HARJ') else 1)));r_=(.33 if w=='SILAS' else .26)*h.hs
            h.lines(1 if not i else .52)
            if i:look(c+V((0,-1.9,.02)),c+V((0,0,-.03)),36*1.9/(2*r_));S.render.resolution_x=S.render.resolution_y=H
            else:look(V((0,-9,1.05)),V((0,0,1.15)),36*9/2.6);S.render.resolution_x,S.render.resolution_y=H,int(H*1.5)
            S.render.filepath=f'{out}/{w}{i}.png';bpy.ops.render.render(write_still=True)
        for p in h.parts:p[0].hide_render=True
