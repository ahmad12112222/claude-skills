from dad21 import *
if sys.argv[4]=='faces':
    N=['dad','mum','omari','pip','nan','wren','nico','lulu','jay','priya','sven','kit','lena','suit','magnus','nurse','chef','biglen'];E_=['smile','smile','smirk','laugh','smile','calm','laugh','smile','smirk','smile','calm','smirk','smile','calm','smile','smile','smile','smile']
    for r in(0,1):
        Q=[]
        for i,n in enumerate(N[r*9:r*9+9]):b=folk.PEOPLE[n]['b'];Q.append(pal(n,-1.84+.46*i,0,0,None,E_[r*9+i],z=1.30-b['H']-b['Lt']-b['Ls'],seed=3))
        f=cam2(Q,lambda t:[],lambda t:((0,-6.,1.56),(0,0,1.50),42,0),(0,0,8),wn='W_nsch',hk=0.);[q.at(.4) for q in Q];cv2.imwrite(f'{OUT}/f{r}.png',(grade(f.frame(.4))[...,::-1]*255).astype(np.uint8))
else:
    k0=int(sys.argv[5]);b=Blk();x=-7.9
    for k in range(k0,k0+4):
        w=(1.27,2.05,1.95,2.05,1.80,2.04,1.80,1.58)[k];home(b,k,x+w,4.4);x+=2*w+.62
        if k<k0+3:(tree(b,x-.31,4.0,2.2,.55,('6DB36A','8CC46A','5AA878')[k%3],'F0708A' if k%2 else None) if k%2 else bush(b,x-.31,4.0,.34))
    b.box((0,3.35,.03),(14,1.0,.05),flat('E6DED8'));b.box((0,2.28,.04),(14,.08,.08),flat('FFFFFF'));b.box((0,-.9,.004),(14,3.1,.010),flat('8E8CA6'));c=(x-.62-7.9)/2;M=b.done().mesh()
    f=cam2([],lambda t:[M],lambda t:((c,-13.5,2.6),(c,4.4,2.55),35,0),(0,0,14),wn='W_dday',hk=0.);cv2.imwrite(f'{OUT}/h{k0}.png',(grade(f.frame(.4))[...,::-1]*255).astype(np.uint8))
