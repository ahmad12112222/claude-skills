"""People of the lie film: Pip the little sister, Nan, Silas Crane the salesman, Mr Quill the teacher, Vee the reporter."""
from people import *
from people import _c2
import people,peers
from peers import fade
PE={}
PE['PIPA']=dict(k=.82,g=.86,hs=1.36,nl=.040,hair='none',style='bunches',hc=('7A3E2C','40202C'),hi='D08A60',out='dungarees',neck='crew',nc=('FBE9C8','C0A6B4'),coat=('FFD24A','C07A42'),trim=('E2574C','8A2C48'),pant=('E2574C','8A2C48'),shoe=('F4F0E8','ACA4C0'),neck_w=.80,skull=dict(jaw=1.02,chin=.92,cheek=1.16,wide=1.08,brow=.2,nose=.52,nw=.90,sock=.5,len=.76),tint='A67C9C',
 face=ff(girl=1,skin='F0C09C',dark='C08478',light='FCDCC0',line='54262C',nw=.86,hollow=0,es=.0370,eye=(.0220,.0166),ir=.0138,lash=.0040,tilt=.05,browk=.0050,arch=1.2,frown=-.55,brow=('6A3626','9A6248'),iris=('2A160E','8A5226','E0A858'),lips=('D07468','9A4648','EAA294'),lip=.0030,mw=.96,freckles='C88A62',blush='F07E72',blusha=100,sock=50))
PE['NANA']=dict(k=1.08,g=1.02,hs=1.16,nl=.046,hair='none',style='nanbun',hc=('E4DEEC','9A92B8'),hi='FFFFFF',out='dress',neck='shirt',nc=('F7F0E2','B4AABE'),coat=('5E9A8A','2E5A6A'),trim=('F2D9A0','B08A7A'),pant=('B8567A','6A2C5A'),shoe=('6A4A5A','3A263A'),neck_w=.82,glasses='7A3E5A',skull=dict(jaw=1.05,chin=.98,cheek=1.12,wide=1.03,brow=.4,nose=.98,nw=1.06,sock=.8,len=.88),tint='A27696',
 face=ff(girl=1,skin='E8B48E',dark='AE7468',light='F8D0AC',line='46222A',nw=1.04,age=1.1,hollow=0,es=.0360,eye=(.0194,.0102),ir=.0098,lash=.0038,tilt=-.04,browk=.0056,arch=1.2,frown=-.5,brow=('B0A8BE','E2DCEA'),iris=('1E3A34','4E8A78','BCE6CC'),lips=('BE6A66','864050','E09A92'),mw=1.0,blush='E46A60',blusha=90,sock=100))
PE['CRANE']=dict(k=1.40,g=.80,hs=1.03,nl=.082,hair='none',style='slick',hc=('F4ECD8','A8987E'),hi='FFFFFF',out='coat',neck='shirt',nc=('F7F4FC','B4ABD0'),coat=('6E3AA8','37205E'),trim=('6E3AA8','37205E'),pant=('5A2F90','2E1A52'),shoe=('F7F4FC','A8A0C4'),neck_w=.80,skull=dict(jaw=1.06,chin=1.16,cheek=1.08,brow=.8,nose=1.10,nw=.92,sock=1.0,hook=.7,len=.98),tint='8C6CA0',
 face=ff(skin='E0A47C',dark='A2645E',light='F4C49C',line='3E1C2A',nw=.96,age=.5,es=.0350,eye=(.0194,.0080),ir=.0088,lash=.0044,tilt=.14,browk=.0070,arch=1.5,frown=.35,brow=('8A7A62','C8B894'),iris=('3A2A08','C89A1E','FFE98A'),lips=('A8545A','6E2A3E','CE8684'),mw=1.22,sock=150))
PE['QUILL']=dict(k=1.34,g=.74,hs=1.04,nl=.088,hair='none',style='ringhair',hc=('5A4A4E','2E2432'),hi='9A868A',out='sweater',neck='shirt',nc=('F4F0EA','ACA4C6'),coat=('8A6A3E','503A3C'),trim=('5E7A4E','36504A'),pant=('4A4A60','262840'),shoe=('4A302C','2A1A22'),neck_w=.78,glasses='2A2338',skull=dict(jaw=.94,chin=1.04,cheek=.98,brow=.7,nose=1.34,nw=.96,sock=1.0,hook=1,len=1.0),tint='9A7098',
 face=ff(skin='D8A488',dark='9E6A6A',light='EEC4A8',line='3C1E28',nw=1.0,age=.9,es=.0350,eye=(.0184,.0082),ir=.0086,tilt=-.04,browk=.0092,arch=.8,frown=.5,brow=('4A3A3E','7E6A6C'),iris=('22303A','5A7A8A','B4CEDA'),lips=('A86660','744048','C8908A'),mw=.94,sock=150))
PE['BADCUT']=dict(k=1.22,g=.86,hs=1.12,nl=.060,hair='none',style='awful',hc=('C8743A','7E3E34'),hi='F0A868',out='hoodie',neck='hood',nc=('7A9AE0','42589A'),coat=('7A9AE0','42589A'),trim=('F4F0FA','AAA2C6'),pant=('5A4A5E','342A40'),shoe=('F2C14E','A8703E'),neck_w=.78,skull=dict(jaw=1.0,chin=.94,cheek=1.10,brow=.4,nose=.90,nw=1.05,len=.88),tint='A0708C',
 face=ff(skin='EDB896',dark='B27A72',light='FAD6B8',line='4A222A',nw=1.0,hollow=0,es=.0362,eye=(.0204,.0128),ir=.0108,browk=.0060,arch=1.1,frown=-.4,brow=('8E4A2C','C07A48'),iris=('1E3A2A','5A9A5E','B4E09A'),lips=('C8766A','924A4A','E4A294'),mw=1.05,freckles='C07E5A',blush='F07A70',blusha=70,sock=60))
PE['VEE']=dict(k=1.24,g=.76,hs=1.05,nl=.074,hair='none',style='bob',hc=('2A1A2E','160E1C'),hi='8A5A8E',out='jacket',neck='crew',nc=('F4F0EA','ACA4C6'),coat=('FF7E5E','A83C52'),trim=('F7F0E2','B4AABE'),pant=('2E3A5E','1A223E'),shoe=('2A2038','161022'),neck_w=.76,skull=dict(jaw=.94,chin=.92,cheek=1.08,brow=.3,nose=.80,nw=1.12,lips=1.3,len=.92),tint='7E5E90',
 face=ff(girl=1,skin='8E583E',dark='5C3640',light='AC7050',line='220F18',nw=1.12,hollow=0,es=.0360,eye=(.0204,.0106),ir=.0100,lash=.0046,tilt=.16,browk=.0058,arch=1.2,frown=.15,brow=('1C1018','40282E'),iris=('1E100E','5A3420','A4683A'),lips=('B0404E','6A1E34','D8707A'),lip=.0052,mw=1.06,shadow='7A3A6A',blush='B04A48',blusha=40,sock=90))
CAST.update(PE)
def peer5(s,add,A,clump,shell,L,H,hi,GO,ink,r,nm,skn):
    C_=s.C;st=C_['style']
    def cap(hf,sd,bk,th=.010,m=None):
        def hl(a):t=sn(a);return hf if t>.36 else (hf-(.36-t)*(hf-sd)/.36 if t>0 else sd-(-t)*(sd-bk)/.45 if t>-.45 else bk)
        shell(lambda a:.270,hl,0,tau,lambda t,a:th*min(1,(1-t)*7+.3),m or H,90,16,L*1.1,True);return hl
    def lock(a,y0,y1,w,lift=.016,da=0,o0=.006,o1=.010,tip=0,m=None,sh=None,pf=None,sd=False,th=.45):
        n=6;P=[]
        for i in range(n):t=i/(n-1);P.append(A(max(.02,y0+(y1-y0)*t),rad(a+da*t),o0+(o1-o0)*t+lift*sn(math.pi*min(1,t*.85+.1)))+V((0,min(0,y0+(y1-y0)*t-.02),0)))
        d=V((cs(rad(a)),0,sn(rad(a))));P[-1]=P[-1]+d*tip;clump(P,w,th,m,sh,L*.9,prof=pf or fade(),sh=sd)
    if st=='bunches':   # chunky fringe, two high tails that flick up
        hl=cap(.214,.165,.080);bn=mat(s.name+'bn','4AB6C8','23608E',None)
        for i in range(9):lock(36+108*i/8,.262,.176+.012*((i*5)%3-1),.0190,.016,10-20*(i%2),.004,.012,sh=(.3,.6) if i%2==0 else None,sd=True)
        for x in(1,-1):
            c=V((x*.094,.226,-.020));add(sph(1,18,12,tuple(c+V((x*.012,.004,0))),(.020,.024,.024)),bn,L*.9)
            for i in range(7):
                q=(i-3)/3;b=c+V((x*.022,.004,q*.010));clump((b,b+V((x*.040,.026+.010*abs(q),q*.030)),b+V((x*.082,-.006,q*.044)),b+V((x*.100,-.062+.014*(i%2),q*.040)),b+V((x*.128,-.092+.020*(i%3),q*.030))),.0215,.6,None,(.2,.5) if i%2==0 else None,L)
            for i in range(6):a=rad(90-x*(62+16*i));p=A(hl(a),a,.002);clump((p,p.lerp(c,.5)+V((x*.012,.004,0)),c),.0165,.4,None,(.3,.6) if i%2 else None,L*.8,prof=lambda t:.6+.4*sn(math.pi*min(1,t+.2)))
    elif st=='nanbun':   # soft waves swept up into a round bun
        hl=cap(.212,.160,.070);K_=V((0,.292,-.050));add(sph(1,28,18,tuple(K_),(.062,.050,.058)),H,L*1.2)
        for i in range(7):b=i*.9;clump([K_+V((.060*cs(b+t*1.5)*(1-.35*t),-.020+.055*t,.056*sn(b+t*1.5)*(1-.35*t))) for t in(0,.33,.66,1)],.0130,.5,None,(.2,.6) if i%2==0 else None,L*.7,prof=lambda t:.4+.6*sn(math.pi*min(1,t+.1)))
        for i in range(20):
            a=rad(-50+280*i/19);p=A(hl(a),a,.004);q=p.lerp(K_,.5);n=(q-V((0,.13,-.01))).normalized();q=V((0,.13,-.01))+n*.128;clump((p,p.lerp(q,.5)+n*.016,q,K_+V((0,-.030,0))),.0205,.5,None,(.25,.5) if i%3==0 else None,L*.85,prof=lambda t:.6+.4*sn(math.pi*min(1,t+.2)))
        for x in(1,-1):lock(90-x*58,.205,.105,.0110,.012,-x*8,sh=(.3,.6));add(sph(.0062,12,8,tuple(A(.082,rad(90-x*96),.012))),GO,L*.5)
    elif st=='slick':   # swept straight back in shining rows, thin moustache
        hl=cap(.222,.160,.070,.006)
        for i in range(15):
            x=(i-7)/7;a=rad(90-x*62);p=A(.226-.030*abs(x)**2,a,.003);clump((p,p+V((x*.004,.028-.010*abs(x),.004)),V((x*.078,.285-.030*x*x,.010)),V((x*.092,.262-.030*x*x,-.070)),V((x*.070,.180-.02*x*x,-.112))),.0150,.62,None,(.12,.34) if i%2==0 else None,L*.9,prof=fade(2.4,.5),sh=i%2==0)
        for i in range(10):lock(196+148*i/9,.215,.060,.0170,.012,r.uniform(-5,5),sh=(.2,.4) if i%3==0 else None)
        for x in(1,-1):clump((V((x*.003,.0705,.1100)),V((x*.018,.0720,.1085)),V((x*.036,.0690,.0985)),V((x*.050,.0800,.0880))),.0042,.6,None,None,L*.6);lock(90-x*76,.190,.120,.0090,.008)
    elif st=='ringhair':   # bald on top, wings of hair over the ears, a pen behind one
        for x in(1,-1):
            for i in range(9):a=90-x*(74+11*i);lock(a,.176-.004*i,.075+.004*i,.0165,.016,-x*16,tip=.014,sh=(.2,.5) if i%3==0 else None)
        for i in range(3):clump((A(.225,rad(140-6*i),.004),V((.050-.02*i,.285,.020)),V((-.040-.012*i,.283,.018)),A(.225,rad(30+5*i),.012)),.0062,.5,None,None,L*.6)
        pn=mat(s.name+'pn','F2B83A','A8683E',None);p=V((.098,.160,.040));add(([tuple(p+V((q*cs(b)*.0052,q*sn(b)*.0052,0))+V((.010*t,.026*t,-.105*t))) for t in(0,1) for q in(1,) for b in[tau*j/8 for j in range(8)]],[(j,(j+1)%8,8+(j+1)%8,8+j) for j in range(8)]+[tuple(range(8)),tuple(range(15,7,-1))]),pn,L*.6)
    elif st=='awful':   # half shaved, half mown, one brave tuft
        hl=cap(.232,.196,.150,.004)
        for i in range(8):lock(20+18*i,.266,.205+.030*((i*3)%4)/3,.0150,.010,8*(-1)**i,.003,.008,sh=(.3,.6) if i%2 else None,sd=True)
        for i,(a,l) in enumerate(((60,.10),(95,.045),(130,.075),(200,.05),(300,.085),(330,.04))):p=A(.262,rad(a),.0);clump((p,p+V((cs(rad(a))*.012,l*.6,sn(rad(a))*.012)),p+V((cs(rad(a))*.030+.01*(-1)**i,l,sn(rad(a))*.02))),.0150,.7,None,(.2,.6),L)
        for i in range(5):lock(150+7*i,.20,.075-.006*i,.0150,.014,4,tip=.012,sh=(.2,.5) if i%2 else None)
    if C_.get('glasses'):
        k='X'+st;old=C_['style'];C_['style']=k;peers.peer(s,add,A,clump,shell,L,H,hi,GO,ink,r,nm,skn);C_['style']=old
def extra5(s,ad,on,sheet,strip,L,name):
    w=s.kind.split('_')[0]
    disc=lambda x,y,r_,d,m,ln=0,n=24:ad(([on(x+r_*cs(tau*k/n)/s.G,y+r_*sn(tau*k/n),d) for k in range(n)],[tuple(range(n))]),m,ln)
    if w=='PIPA':   # a sewn-on sun
        y_=flat(name+'su','FFD24A');[strip([(.020*cs(b)+.002*q*cs(b)*6*.8,.070+.020*sn(b)+.0096*q*sn(b),-sn(b),cs(b)) for q in(0,1)],.0030,.0285,y_) for b in[tau*i/8 for i in range(8)]];disc(0,.070,.013,.0290,y_,L*.5)
    elif w=='QUILL':   # bow tie and a waistcoat edge
        bw=mat(name+'bw','C8443E','6E2440',None)
        for x in(1,-1):ad(([on(x*.004,.268,.030),on(x*.044,.292,.034),on(x*.050,.268,.036),on(x*.044,.244,.034)],[(0,1,2,3)] if x<0 else [(3,2,1,0)]),bw,L)
        ad(sph(.0105,14,10,on(0,.268,.034),(1,1,.6)),bw,L*.8);dk=flat(name+'dg','B8925A')
        for i in range(-3,4):
            for j in range(5):x,y=i*.036,-.05+j*.052;ad(([on(x,y+.020,.0125),on(x+.013,y,.0125),on(x,y-.020,.0125),on(x-.013,y,.0125)],[(0,1,2,3)]),dk,0) if abs(i)<3 or j<4 else None
    elif w=='NANA':
        c5=flat(name+'pk','F2D9A0')
        for i in range(5):ad(sph(.0088,14,8,on(0,.235-.055*i,.014),(1,1,.5)),c5,L*.6)
        strip([(.004,.262-.32*i/10,1,0) for i in range(11)],.0012,.0128,flat(name+'sm','2E5A6A'));ad(sph(.013,16,10,on(.070,.210,.016),(1,1,.5)),mat(name+'br','E2574C','8A2C48',None),L*.7)
    elif w=='VEE':
        wh=flat(name+'wh','F4F0EA');sheet(lambda t:(-.100,-.050),.120,.152,.0150,wh,L*.7);strip([(-.092+.034*i/4,.136,0,1) for i in range(5)],.0060,.0170,flat(name+'rd','E23B4E'))
        [strip([(x*(.024+.040*i/8),.07+.20*i/8,1,-.2*x) for i in range(9)],.0085,.0150,mat(name+'lp','D85A4A','8A2C48',None),L*.6) for x in(1,-1)]
for w in PE:setattr(Person,'do_'+w,peers.peer if PE[w]['style']=='bob' else peer5);setattr(Person,'ex_'+w,extra5)
_c2.PZ.update(PIPA='calm',NANA='pray',CRANE='hip',QUILL='claw',VEE='calm')
