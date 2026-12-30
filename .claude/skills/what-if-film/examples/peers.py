"""Schoolmates and staff built on people.py: eight pupils (own clothes, and WHO_g in PE kit), Coach Bea and Mr Pott the cook. Hair comes from C['style']."""
from people import *
from people import _c2
import people
KIT=dict(out='shorts',neck='crew',coat=('F4F0EA','ACA4C6'),pant=('2C4F8E','1C2F62'),shoe=('F4F0E8','ACA4C0'),kit=1)
PE={}
PE['MILO']=dict(k=1.00,g=.98,hs=1.10,nl=.044,hair='none',style='crop',hc=('E0AE58','8E5E48'),hi='FFE2A0',out='sweater',neck='crew',nc=('3E7A5A','244A48'),coat=('3E7A5A','244A48'),trim=('F2E2B8','B09A94'),pant=('8A6A4E','54403E'),shoe=('5A3A34','33222A'),neck_w=.84,glasses='2A2338',skull=dict(jaw=1.08,chin=1.0,cheek=1.14,wide=1.05,brow=.3,nose=.72,sock=.6,len=.84),tint='A87CA0',
 face=ff(skin='F2C4A2',dark='C48684',light='FCDCC2',line='54262C',nw=.92,hollow=0,es=.0365,eye=(.0200,.0134),ir=.0112,tilt=.0,browk=.0056,arch=1.2,frown=-.7,brow=('A87038','D09A58'),iris=('1E4A3A','4E9A6A','B4E6B0'),lips=('CC7A6A','9A4C48','E8A294'),mw=.92,freckles='CC8A62',blush='EE7E70',blusha=90,sock=60))
PE['AYO']=dict(k=1.20,g=.76,hs=1.05,nl=.074,hair='none',style='puffs',hc=('2C2028','150F1A'),hi='7A5A70',out='jacket',neck='crew',nc=('F4F0EA','ACA4C6'),coat=('F2B632','A8623A'),trim=('F7F0E2','B4AABE'),pant=('34406E','1F2648'),shoe=('F4F0E8','ACA4C0'),neck_w=.74,skull=dict(jaw=.95,chin=.92,cheek=1.08,brow=.3,nose=.82,nw=1.14,lips=1.3,len=.90),tint='7E5E90',
 face=ff(girl=1,skin='7E4C36',dark='53303A',light='9C6448',line='1E0E16',nw=1.16,hollow=0,es=.0360,eye=(.0206,.0112),ir=.0100,lash=.0044,tilt=.14,browk=.0056,arch=1.3,frown=-.1,brow=('1A1016','3E2A30'),iris=('1E100E','5A3420','A4683A'),lips=('98464A','5E2632','C47270'),lip=.0052,mw=1.06,blush='B04A48',blusha=50,sock=90))
PE['LEI']=dict(k=1.04,g=.78,hs=1.08,nl=.058,hair='none',style='bob',hc=('22223A','10101E'),hi='6A74B8',out='jacket',neck='crew',nc=('F4F0EA','ACA4C6'),coat=('8E5AC0','4E3286'),trim=('F2A0C0','A05A90'),pant=('2A2A3E','171726'),shoe=('F2A0C0','A05A90'),neck_w=.74,skull=dict(jaw=.98,chin=.90,cheek=1.10,brow=.2,nose=.66,nw=.90,hook=0,len=.87),tint='A47CB0',
 face=ff(girl=1,skin='F4D0AC',dark='C4928C',light='FEE6CC',line='46222E',nw=.90,hollow=0,es=.0360,eye=(.0198,.0098),ir=.0102,lash=.0044,tilt=.20,browk=.0048,arch=.6,frown=.35,brow=('22202E','4A485E'),iris=('1A1218','4A3230','8A6250'),lips=('CC6A72','963E50','E8A0A0'),mw=.86,mole=(.030,.066),blusha=50,sock=60))
PE['DEV']=dict(k=1.14,g=.86,hs=1.05,nl=.062,hair='none',style='quiff',hc=('2A1E24','140E16'),hi='7E5E66',out='jacket',neck='hood',nc=('D8D4E2','8E88AC'),coat=('B8413E','6A2440'),trim=('F4F0EA','ACA4C6'),pant=('3A3E52','222436'),shoe=('F4F0E8','ACA4C0'),neck_w=.86,skull=dict(jaw=1.02,chin=1.04,cheek=1.02,brow=.7,nose=1.10,nw=1.02,hook=.6,len=.92),tint='8E6A98',
 face=ff(skin='B87A50',dark='80483E',light='D49A6E',line='2E1418',nw=1.04,hollow=0,es=.0352,eye=(.0194,.0112),ir=.0100,lash=.0046,tilt=.06,browk=.0098,arch=.9,frown=.1,brow=('1C1216','44303A'),iris=('24120E','6A3E24','B4783C'),lips=('A45E50','6E3636','C6806E'),mw=1.08,sock=120))
PE['NOOR']=dict(k=1.08,g=.80,hs=1.06,nl=.060,hair='none',style='hijab',noear=1,hc=('2E9A98','1A5A70'),hi='8ADCD0',out='dress',neck='scarf',nc=('2E9A98','1A5A70'),coat=('F0E4D2','B0A0B4'),trim=('2E9A98','1A5A70'),pant=('35547A','203456'),shoe=('5A3A4A','33222E'),neck_w=.76,skull=dict(jaw=.96,chin=.94,cheek=1.04,brow=.3,nose=.90,nw=.94,len=.90),tint='A07898',
 face=ff(girl=1,skin='D8A078',dark='A46A62',light='EEC09A',line='40202A',nw=.94,hollow=0,es=.0352,eye=(.0206,.0116),ir=.0102,lash=.0046,tilt=.12,browk=.0066,arch=1.2,frown=-.3,brow=('2A1A1E','5A4044'),iris=('3A2410','8A5E24','E0B04E'),lips=('C06460','863A44','DE9088'),mw=.96,blusha=56,sock=80))
PE['TANK']=dict(k=1.40,g=1.22,hs=1.04,nl=.046,hair='none',style='buzz',hc=('5E4038','34242A'),out='hoodie',neck='hood',nc=('3A4258','20263A'),coat=('3A4258','20263A'),trim=('E05A36','8E2E3E'),pant=('5A5C6E','343648'),shoe=('E05A36','8E2E3E'),belly=.04,skull=dict(jaw=1.16,chin=1.22,cheek=1.06,brow=1.5,nose=1.0,nw=1.22,len=.94),tint='9A7098',
 face=ff(skin='E8B08C',dark='B27470',light='F8CCA8',line='46202A',cap='A47A68',nw=1.24,es=.0350,eye=(.0170,.0074),ir=.0080,tilt=.02,browk=.0092,arch=.1,frown=1.0,brow=('4E342E','7E5C4E'),iris=('2A3A4E','5E86A8','B6D8E4'),lips=('B86A60','7E3E42','D8948A'),mw=1.10,plaster=1,blush='E0604E',blusha=70,sock=170))
PE['INES']=dict(k=1.12,g=.80,hs=1.05,nl=.066,hair='none',style='pony',hc=('8A3E2A','4E2230'),hi='D8865A',out='dungarees',neck='crew',nc=('F6EEDC','B4A6BA'),coat=('F6EEDC','B4A6BA'),stripe='E0705A',trim=('4A72A8','2C4678'),pant=('4A72A8','2C4678'),shoe=('E05A6A','8E3056'),neck_w=.76,skull=dict(jaw=.97,chin=.92,cheek=1.04,brow=.3,nose=.90,nw=.92,len=.90),tint='A2769A',
 face=ff(girl=1,skin='D89A74',dark='A4625C',light='EEBC96',line='42202A',nw=.94,hollow=0,es=.0354,eye=(.0202,.0108),ir=.0100,lash=.0044,tilt=.12,browk=.0062,arch=1.1,frown=.0,brow=('54281E','8A5040'),iris=('2A3A16','6E8E3A','CCE08A'),lips=('C4585A','8A3244','E08C86'),mw=1.04,mole=(-.034,.060),blusha=54,sock=80))
PE['THEO']=dict(k=1.26,g=.88,hs=1.04,nl=.068,hair='none',style='locs',hc=('3A2620','1E141A'),hi='8E604A',out='hoodie',neck='hood',nc=('6FB45A','3A7056'),coat=('6FB45A','3A7056'),trim=('F4F0EA','ACA4C6'),pant=('2C3048','1A1C30'),shoe=('2C3048','1A1C30'),neck_w=.88,skull=dict(jaw=1.03,chin=1.06,cheek=1.05,brow=.8,nose=1.0,nw=1.24,lips=1.3,len=.95),tint='765888',
 face=ff(skin='5E3A2E',dark='3C2430',light='7C5040',line='160A12',nw=1.24,hollow=0,es=.0356,eye=(.0190,.0098),ir=.0092,lash=.0040,tilt=.08,browk=.0078,arch=.7,frown=.0,brow=('140C10','36262A'),iris=('160C0C','4A2A1C','92602E'),lips=('7A4442','4A2630','A4686A'),lip=.0052,mw=1.10,blusha=20,sock=110))
PE['BEA']=dict(k=1.36,g=.96,hs=1.02,nl=.066,hair='none',style='cap',hc=('5A5266','2E2A40'),hi='C8C2DA',out='jacket',neck='crew',nc=('F4F0EA','ACA4C6'),coat=('22887E','145060'),trim=('F4F0EA','ACA4C6'),pant=('22304E','141C34'),shoe=('F4F0E8','ACA4C0'),neck_w=.84,skull=dict(jaw=1.04,chin=1.02,cheek=1.06,brow=.6,nose=.96,nw=1.0,hook=.6),tint='8A6494',
 face=ff(girl=1,skin='A8694A',dark='70403E',light='C4885E',line='281218',nw=1.06,age=.7,es=.0350,eye=(.0186,.0084),lash=.0040,tilt=.08,browk=.0074,arch=.7,frown=.7,brow=('3A3040','6E6478'),iris=('24140E','6E4424','B8803C'),lips=('9E4C48','662C36','C2726A'),mw=1.10,sock=140))
PE['POTT']=dict(k=1.28,g=1.12,hs=1.06,nl=.050,belly=.16,hair='none',style='chef',hc=('B8B0BE','706A88'),hi='F4F0FA',out='sweater',neck='crew',nc=('F6F3F8','A79FC4'),coat=('F6F3F8','A79FC4'),trim=('F6F3F8','A79FC4'),pant=('3C4054','222538'),shoe=('241E28','131019'),skull=dict(jaw=1.12,chin=1.04,cheek=1.14,brow=.9,nose=1.24,nw=1.30,hook=.4),tint='A27696',
 face=ff(skin='EDB694',dark='B87A76',light='FBD2B2',line='4A222A',nw=1.32,age=1,es=.0350,eye=(.0166,.0084),tilt=-.06,browk=.0092,arch=1.2,frown=-.5,brow=('A8A0B0','DCD6E4'),iris=('24405A','5A8EB4','BCE0EC'),lips=('BC6E64','844448','DC9A8E'),mw=1.05,blush='E0584A',blusha=110))
for w in list(PE):
    if w not in('BEA','POTT'):PE[w]['hs']*=1.25 if w!='TANK' else 1.12;PE[w]['neck_w']=PE[w].get('neck_w',1)*1.02;e_=PE[w]['face'];e_['eye']=(e_['eye'][0]*1.05,e_['eye'][1]*1.14);e_['ir']*=1.10
    if w not in('BEA','POTT','TANK'):q=PE[w]['skull'];q['len']*=.92;q['cheek']+=.05;q['wide']=q.get('wide',1)*1.04;q['nose']*=.86;q['chin']*=.96;e_['sock']=int(e_['sock']*.55)
    CAST[w]=PE[w]
    if w not in('BEA','POTT'):
        q=dict(PE[w],**KIT);q['trim']=q['nc']=('2C4F8E','1C2F62')
        if w=='NOOR':q.update(out='jacket',neck='scarf',nc=PE[w]['nc'],coat=('2C4F8E','1C2F62'),trim=('F4F0EA','ACA4C6'),pant=('2C4F8E','1C2F62'))
        q.pop('stripe',None);CAST[w+'_g']=q
def fade(e=1.7,a=.45):return lambda t:(a+(1-a)*min(1,t/.22))*(1-max(0,(t-.45)/.55)**e)
def peer(s,add,A,clump,shell,L,H,hi,GO,ink,r,nm,skn):
    C_=s.C;st=C_['style'];gl=C_.get('glasses')
    def cap(hf,sd,bk,th=.010):   # scalp under the locks
        def hl(a):t=sn(a);return hf if t>.36 else (hf-(.36-t)*(hf-sd)/.36 if t>0 else sd-(-t)*(sd-bk)/.45 if t>-.45 else bk)
        shell(lambda a:.270,hl,0,tau,lambda t,a:th*min(1,(1-t)*7+.3),H,90,16,L*1.1,True);return hl
    def lock(a,y0,y1,w,lift=.016,da=0,o0=.006,o1=.010,tip=0,m=None,sh=None,pf=None,sd=False,th=.45):   # one lock lying on the skull from y0 down to y1
        n=6;P=[]
        for i in range(n):
            t=i/(n-1);P.append(A(max(.02,y0+(y1-y0)*t),rad(a+da*t),o0+(o1-o0)*t+lift*sn(math.pi*min(1,t*.85+.1)))+V((0,min(0,y0+(y1-y0)*t-.02),0)))
        d=V((cs(rad(a)),0,sn(rad(a))));P[-1]=P[-1]+d*tip;clump(P,w,th,m,sh,L*.9,prof=pf or fade(),sh=sd)
    if st=='crop':   # thick straw-coloured mop, pushed forward
        cap(.216,.150,.060)
        for i in range(16):lock(196+148*i/15,.225,.085+r.uniform(-.01,.01),.0175,.012,r.uniform(-8,8),sh=(.2,.5) if i%3==0 else None)
        for i in range(12):lock(-8+(18 if i>5 else 0)+(190/11)*i*.92,.258,.150 if i in(0,1,10,11) else .200+r.uniform(-.01,.01),.0190,.020,12-24*(i%2),tip=.010,sh=(.25,.55) if i%2==0 else None,sd=True)
        for i in range(9):a=i/9*tau;clump((V((.012*cs(a),.268,.012*sn(a)-.02)),V((.045*cs(a),.284,.045*sn(a)-.01)),V((.078*cs(a),.262,.074*sn(a))),V((.094*cs(a),.230,.092*sn(a)))),.0200,.5,None,(.2,.5) if i%3==0 else None,L*.9,prof=fade())
    elif st=='bob':   # blunt fringe, glossy sides that turn in at the jaw
        cap(.214,.120,.050);bl=fade(6,.6)
        for i in range(17):a=-22+(224+0)*((i/16)) if False else 168+(204)*i/16;lock(a,.262,.040,.0200,.016,0,.006,.016,tip=-.010,pf=bl,sh=(.22,.36) if i%2==0 else None)
        for i in range(9):lock(38+104*i/8,.264,.163+.004*(i%2),.0178,.012,0,.004,.010,pf=bl,sh=(.45,.62) if i%2 else None,sd=True)
        cl=mat(s.name+'cl','F2C84A','A8704A',None)
        for k in(0,1):p=A(.196-.014*k,rad(26),.026);add(sph(1,14,8,tuple(p),(.006,.0035,.017)),cl,L*.7)
    elif st=='quiff':   # short faded sides, big lifted front
        cap(.216,.150,.070,.005)
        for row,(y,k,l) in enumerate(((.214,8,.066),(.236,8,.070),(.256,7,.060))):
            for i in range(k):
                a=rad(24+132*(i+.4*(row%2))/(k-.6));p=A(y,a,.002);u=r.uniform(.9,1.12);d=V((cs(a)*.35+.18,1.0,.62-.55*row)).normalized();clump((p-d*.010,p+d*l*.45*u+V((0,0,.010)),p+d*l*.80*u+V((.006,0,-.004)),p+d*l*u+V((.016,-.004,-.026))),.0195,.55,None,(.2,.5) if i%2==0 else None,L*.95,prof=fade(1.5),sh=row==0 and i%2==0)
        for i in range(12):lock(190+160*i/11,.262,.165,.0170,.016,r.uniform(-6,6),sh=(.2,.5) if i%4==0 else None)
    elif st=='buzz':shell(lambda a:.270,lambda a:.214 if sn(a)>.45 else (.214-(.45-sn(a))*.18 if sn(a)>.05 else .070),0,tau,lambda t,a:.0035*min(1,(1-t)*9+.2),H,96,16,L*.9,True)
    elif st=='pony':   # combed tight, long tail with a ribbon
        hl=cap(.214,.165,.080);K_=V((0,.232,-.112))
        for i in range(22):
            a=rad(-62+304*i/21);p=A(hl(a),a,.002);q=p.lerp(K_,.5);n=(q-V((0,.13,-.01))).normalized();q=V((0,.13,-.01))+n*(.122 if abs(cs(a))<.9 else .112);clump((p,p.lerp(q,.55)+n*.008,q,K_),.0175,.35,None,(.25,.55) if i%3==0 else None,L*.8,prof=lambda t:.55+.45*sn(math.pi*min(1,t+.2)))
        for i in range(8):x=(i-3.5)/3.5;clump((K_,K_+V((x*.030,.026,-.040)),K_+V((x*.050,-.050,-.072)),K_+V((x*.050+.010,-.150,-.060)),K_+V((x*.022+.030*sn(i),-.235-.02*(i%3),-.040))),.0200,.55,None,(.15,.45) if i%2==0 else None,L)
        rb=mat(s.name+'rb','F2C84A','A8704A',None);add(sph(1,18,12,tuple(K_),(.024,.022,.018)),rb,L)
        for x in(1,-1):clump((A(.205,rad(90-x*42),.004),A(.170,rad(90-x*60),.016),A(.120,rad(90-x*66),.018),A(.070,rad(90-x*62),.012)),.0085,.45,None,(.2,.5),L*.8,sh=True)
    elif st=='puffs':   # centre parting and two round afro puffs
        hl=cap(.212,.170,.080,.008);pt=flat(s.name+'pt',C_['face']['skin']);bn=mat(s.name+'bn','F05A78','962E5E',None)
        add(([tuple(A(.214+.056*i/8,rad(90),.0095)+V((x,0,0))) for i in range(9) for x in(-.0016,.0016)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)]),pt,0,False)
        for x in(1,-1):
            c=V((x*.100,.262,-.022));add(sph(1,24,16,tuple(c),(.056,.056,.052)),H,L*1.1);add(sph(1,18,10,tuple(c-V((x*.034,.036,-.004))),(.026,.022,.026)),bn,L*.8)
            for i in range(54):
                y=1-2*(i+.5)/54;b=i*2.39996;q=math.sqrt(1-y*y);n=V((q*cs(b),y,q*sn(b)));t=n.cross(V((0,1,.2))).normalized()*(1 if i%2 else -1);p=c+n*.048;clump((p,p+n*.016+t*.006,p+n*.018+t*.022,p+n*.004+t*.028),.0130,.75,None,(.25,.55) if i%5==0 else None,L*.7,prof=lambda t:.75+.25*sn(math.pi*t))
        for i in range(7):   # soft edge at the hairline
            for x in(1,-1):a=rad(90-x*(8+9*i));clump((A(hl(a)-.002,a,.003),A(hl(a)+.014,a,.013),A(min(.262,hl(a)+.034),a-x*.10,.012)),.0120,.45,None,(.3,.7) if i%2 else None,L*.7,prof=lambda t:.5+.5*sn(math.pi*min(1,t+.15)))
    elif st=='locs':   # shoulder locs, some tied over the crown
        cap(.216,.160,.060);gd=mat(s.name+'gd','F2C14E','96603E',None);rp=lambda t:.86+.14*sn(t*26) if t<.93 else .7
        for i in range(24):
            a=150+240*i/23;y1=.050+.045*max(0,sn(rad(a)))-.050*(i%3==0);l=.018 if i%2 else .026;P=[A(.262-.045*j if j<5 else .06,rad(a+4*sn(i*1.7)*j/5),.006+l*min(1,j/2)) for j in range(5)];e=P[-1];P.append(V((e.x*1.05,y1-.03,e.z*1.04)));clump(P,.0118,.85,None,(.2,.42) if i%4==0 else None,L*.8,prof=rp)
            if i%5==2:q=P[-1].lerp(P[-2],.35);add(sph(1,12,8,tuple(q),(.0128,.0085,.0128)),gd,L*.6)
        for i in range(8):   # front ones swept across
            a=46+88*i/7;p=A(.222,rad(a),.004);clump((p,p+V((.004,.030,.016)),p+V((.030,.046,-.010)),V((.066+.012*(i%3),.262-.004*i,-.010)),V((.108,.200-.012*(i%4),-.020)),V((.116,.130-.020*(i%3),-.018))),.0118,.85,None,(.15,.4) if i%2 else None,L*.8,prof=rp,sh=True)
    elif st=='hijab':
        n=64;rows=((.0,.088),(.05,.096),(.13,.080),(.30,.03),(.50,-.045),(.72,-.095),(.90,-.120),(1,-.128));v=[]
        for t,z in rows:
            for j in range(n):
                b=tau*j/n;sb,cb=sn(b),cs(b);e=(1-max(0,(t-.5)/.5)**2.4*.97);gx=(.0775+.050*sn(math.pi*min(1,t*1.7+.05))**.6)*e;gy=(.098+.082*sn(math.pi*min(1,t*1.7+.05))**.6)*e;x=gx*cb;y=.112+gy*(1 if sb>0 else 1.12)*sb;v.append((x,y,z+(-.046*abs(cb)**2.2+.010*max(0,sb)-.026*max(0,-sb))*(1-t)**2+.003*sn(b*6+t*6)*t))
        o=add((v,[(q*n+j,q*n+(j+1)%n,(q+1)*n+(j+1)%n,(q+1)*n+j) for q in range(len(rows)-1) for j in range(n)]),H,L*1.3);s.soft.add(o.name);b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);fc=max(b.faces,key=lambda e:e.calc_center_median().y)
        if fc.normal.y<0:bmesh.ops.reverse_faces(b,faces=b.faces)
        b.to_mesh(o.data);b.free();v=[]
        for j in range(n):
            p=V(v_) if (v_:=o.data.vertices[j].co) else 0;p=p/(C_['hs']/s.k);d=V((p.x,p.y-.112,0)).normalized()
            for k in range(8):c=tau*k/8;v.append(tuple(p+d*.0055*cs(c)+V((0,0,.0055*sn(c)))))
        add((v,[(j*8+k,j*8+(k+1)%8,((j+1)%n)*8+(k+1)%8,((j+1)%n)*8+k) for j in range(n) for k in range(8)]),mat(s.name+'rm',C_['hi'],C_['hc'][0],None),L*.8)
        for x0,b0,b1 in((1,-62,38),(1,-70,10),(-1,-58,30)):   # folds wrapping round the cheek
            P=[];[P.append(V((x0*(.100+.010*i/8)*cs(rad(b0+(b1-b0)*i/8)),.112+.142*sn(rad(b0+(b1-b0)*i/8)),.052-.05*i/8))) for i in range(9)];clump(P,.0060,.5,None,None,L*.7,prof=lambda t:sn(math.pi*max(.04,t))**.6)
    elif st=='cap':   # coach: silver-streaked crop under a red cap
        cap(.205,.135,.055,.012);gy=mat(s.name+'gy',C_['hi'],'8A84A6',None)
        for i in range(16):lock(188+164*i/15,.200,.052,.0170,.012,r.uniform(-7,7),m=gy if i in(2,3,12) else None,sh=(.2,.5) if i%3==0 else None)
        for x in(1,-1):
            for j in range(3):lock(90-x*(66+9*j),.198,.118-.012*j,.0125,.010,-x*4,m=gy if j==1 else None)
        rd=mat(s.name+'cr','D8423E','7E2442',None);wh=mat(s.name+'cw','F7F0E2','B4AABE',None);shell(lambda a:.270,lambda a:.200,0,tau,lambda t,a:.016+.012*sn(math.pi*min(1,t*.8+.1)),rd,80,14,L*1.2,True,fn=lambda p,t,a:p+V((0,.026*cs(min(1,t)*math.pi/2)**.7,0)));v=[]
        for i in range(25):
            a=rad(14+152*i/24)
            for q,(o,y) in enumerate(((.012,.206),(.062*sn(a)**.6+.014,.196-.010*sn(a)),(.060*sn(a)**.6+.014,.190-.010*sn(a)),(.012,.200))):v.append(tuple(A(.200,a,o)+V((0,y-.200,0))))
        add((v,[(i*4+q,i*4+(q+1)%4,(i+1)*4+(q+1)%4,(i+1)*4+q) for i in range(24) for q in range(4)]),rd,L*1.1);add(sph(1,12,8,(0,.298,-.010),(.010,.006,.010)),wh,L*.7);p=A(.236,rad(90),.032);add(sph(1,20,8,tuple(p),(.020,.016,.004)),wh,L*.6)
    elif st=='chef':
        cap(.205,.140,.060,.010);wh=mat(s.name+'hw','FFFFFF','B4ABD0',None);shell(lambda a:.236,lambda a:.192,0,tau,.016,wh,80,5,L*1.1,True);v=[];n=60
        for y,q in((.232,.106),(.250,.122),(.284,.136),(.312,.126),(.326,.090),(.330,.0)):
            for j in range(n):b=tau*j/n;k=q*(1+.045*sn(b*11)*(q>.1));v.append((k*cs(b)*.98,y+.010*sn(b),k*sn(b)-.010))
        add((v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)[::-1] for i in range(5) for j in range(n)]),wh,L*1.2)
        for i in range(14):lock(192+156*i/13,.190,.070,.0170,.012,r.uniform(-7,7),sh=(.2,.5) if i%3==0 else None)
        for x in(1,-1):lock(90-x*78,.190,.092,.0130,.010);clump((V((x*.002,.0745,.1100)),V((x*.018,.0740,.1090)),V((x*.036,.066,.0980)),V((x*.050,.078,.0870))),.0105,.6,None,(.2,.6),L)
    if gl:   # round glasses
        rd=flat(s.name+'rd',gl)
        for x in(1,-1):
            c=V((x*.0365,.1260,.1060));n=40;add(([(c.x+(.0235+.0014*cs(b))*cs(a),c.y+(.0225+.0014*cs(b))*sn(a),c.z-.010*max(0,cs(a)*x)**2+.0014*sn(b)) for a in[i/n*tau for i in range(n)] for b in[j/6*tau for j in range(6)]],[(i*6+j,((i+1)%n)*6+j,((i+1)%n)*6+(j+1)%6,i*6+(j+1)%6) for i in range(n) for j in range(6)]),rd,L*.3,False)
            add(([(x*.0600,.1310,.0960),(x*.0600,.1280,.0960),(x*.0975,.1270,-.006),(x*.0975,.1300,-.006)],[(0,1,2,3)]),rd,L*.3,False)
        add(([(-.0130,.1300,.1090),(.0,.1330,.1120),(.0130,.1300,.1090),(.0130,.1272,.1090),(.0,.1302,.1120),(-.0130,.1272,.1090)],[(0,1,4,5),(1,2,3,4)]),rd,L*.3,False)
def extra(s,ad,on,sheet,strip,L,name):
    C_=s.C;w=s.kind.split('_')[0]
    disc=lambda x,y,r_,d,m,ln=0,n=24:ad(([on(x+r_*cs(tau*k/n)/s.G,y+r_*sn(tau*k/n),d) for k in range(n)],[tuple(range(n))]),m,ln)
    if C_.get('kit') and w!='NOOR':
        nv=flat(name+'nv','2C4F8E');disc(.055,.200,.021,.013,nv,L*.4);disc(.055,.200,.013,.0150,flat(name+'yl','F2C84A'))
        strip([(-.13+.26*i/16,.088,0,1) for i in range(17)],.0115,.0130,nv);strip([(-.13+.26*i/16,.058,0,1) for i in range(17)],.0045,.0130,nv)
    elif w=='BEA':
        cd=flat(name+'cd','F2C84A');[strip([(x*(.062-.060*i/10),.300-.170*i/10,.95,.3*x) for i in range(11)],.0036,.0230,cd) for x in(1,-1)];c=V(on(0,.112,.030));me=mat(name+'ws','F2C84A','A8704A',None);ad(sph(1,18,12,tuple(c),(.017,.017,.012)),me,L*.8);ad(sph(1,10,8,tuple(c+V((.018,.010,0))),(.013,.006,.007)),me,L*.7)
    elif w=='POTT':
        ap=mat(name+'ap','3E8A9A','245468',None);sheet(lambda t:(-.085-.040*(1-t),.085+.040*(1-t)),-.14,.190,.0135,ap,L*.9);[strip([(x*(.080-.018*i/8),.190+.110*i/8,1,.1) for i in range(9)],.0060,.0160,ap,L*.5) for x in(1,-1)];sheet(lambda t:(-.060,.060),-.06,.030,.0190,ap,L*.7)
    elif w=='TANK':o=flat(name+'og','E05A36');strip([(-.14+.28*i/14,.172,0,1) for i in range(15)],.0150,.0240,o,L*.6)
    elif w=='LEI':
        pk=flat(name+'pk','F2A0C0');[strip([(x*.030+x*.004*i/8,-.02+.27*i/8,1,0) for i in range(9)],.0040,.0150,pk) for x in(1,-1)]
for w in list(PE)+[q+'_g' for q in PE]:setattr(Person,'do_'+w,peer);setattr(Person,'ex_'+w,extra)
