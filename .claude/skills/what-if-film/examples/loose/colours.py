import cv2,numpy as np,skia,os
S='/home/user/videos/hits_story/';L=[('School hallway','pf2/p1_045.jpg'),('School yard',S+'04_yard.png'),("Boxing club",S+'05_gym.png'),('Rainy high street',S+'06_car.png'),('Mountain',S+'07_mountain.png'),('Tower block',S+'08_site.png'),("Inky's flat",S+'09_flat.png'),('Night market',S+'10_market.png'),('Train yard',S+'11_trains.png'),('Rooftop',S+'12_roof.png'),('City fight (new)','ff2/c1_003.jpg'),('The catch (new)','ff2/ca_012.jpg')]
W,HH=3,4;cw,ph,sw=1000,562,120;B=skia.Typeface('DejaVu Sans',skia.FontStyle.Bold());Sf=skia.Surface(W*cw+40*(W+1),HH*(ph+sw+90)+150);c=Sf.getCanvas();c.clear(skia.ColorSetRGB(24,20,44));P=lambda h:skia.Paint(Color=skia.ColorSetRGB(*[int(v) for v in h]),AntiAlias=True)
c.drawString("The colours of Inky's world",40,96,skia.Font(B,64),P((255,255,255)))
for i,(n,f) in enumerate(L):
    x=40+(i%W)*(cw+40);y=150+(i//W)*(ph+sw+90);im=cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2RGB);im=cv2.resize(im,(cw,ph),interpolation=cv2.INTER_AREA)
    c.drawImage(skia.Image.fromarray(cv2.cvtColor(im,cv2.COLOR_RGB2BGRA).copy(),skia.kBGRA_8888_ColorType),x,y)
    q=cv2.cvtColor(cv2.resize(im,(160,90),interpolation=cv2.INTER_AREA).astype(np.float32)/255,cv2.COLOR_RGB2LAB).reshape(-1,3);cv2.setRNGSeed(3);_,lb,ce=cv2.kmeans(q,14,None,(3,40,.1),3,cv2.KMEANS_PP_CENTERS);ct=np.bincount(lb.ravel(),minlength=14)/len(q);ch=np.hypot(ce[:,1],ce[:,2]);sc=ct**.5*(8+ch);pick=[]
    for k in np.argsort(-sc):
        if all(np.linalg.norm(ce[k]-ce[j])>20 for j in pick):pick.append(k)
        if len(pick)==6:break
    rgb=np.clip(cv2.cvtColor(ce[None].astype(np.float32),cv2.COLOR_LAB2RGB)[0]*255,0,255);z=cw/len(pick)
    for j,k in enumerate(sorted(pick,key=lambda k:-ce[k][0])):
        c.drawRect(skia.Rect(x+j*z,y+ph,x+(j+1)*z,y+ph+sw),P(rgb[k]));d=rgb[k].mean()>125;s='#%02X%02X%02X'%tuple(int(v) for v in rgb[k]);c.drawString(s,x+j*z+z/2-58,y+ph+sw/2+9,skia.Font(B,24),P((20,16,36) if d else (255,255,255)))
    c.drawString(n,x,y+ph+sw+44,skia.Font(B,34),P((255,255,255)))
Sf.makeImageSnapshot().save('/home/user/videos/world_colours.png',skia.kPNG)
