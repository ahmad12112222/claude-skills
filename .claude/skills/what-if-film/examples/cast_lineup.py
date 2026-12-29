from cast import *
S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';who=sys.argv[7].split(',')
for w in who:
    h=Hero('H','A') if w=='HERO' else Side('H'+w,w);k=getattr(h,'k',1);sc=[ribbon('a',5,18,h.M['scarf']),ribbon('b',5,16,h.M['scarf'])] if w=='HERO' else None
    for i,(yaw,close) in enumerate(((16,0),(26,1),(90,2),(180,2))):
        st=h.C.get('stoop',0) if w!='HERO' else 0;P=dict(pelvis=V((0,0,.684)),hipR=(yaw,0,0),chestR=(yaw,1+st,0),headR=(yaw+(4 if i==0 else 0),0,0));f=rot(yaw)
        for q,x in(('.L',1),('.R',-1)):P['hand'+q],P['handD'+q]=hang(h,P,x,2+st*.6,14,.13+.22*max(0,getattr(h,'G',1)-1)+(.12 if w!='HERO' and h.C.get('belly',0)>.2 else 0));P['pole'+q]=f@V((x*.2,1,0));P['foot'+q]=(f@V((x*.105,0,0))+V((0,0,.090)),yaw+x*9,0,0)
        h.solve(P) if w=='HERO' else (h.place_at((0,0,0)),h.solve(P),h.face_([{},dict(gx=.4),{},{}][i]))
        if w=='HERO':h.express(1,0);scarf(h,sc,1.0,f@V((.15,.35,-1.3)));c=h.headc.copy();r_=.36
        else:c=h.W@(h.B['head'].translation)+V((0,0,.125*h.hs));r_=.235*h.hs
        h.lines(1 if not close else .75 if w=='HERO' else .52)
        if close==1:look(c+V((0,-1.9,.02)),c+V((0,0,-.03)),36*1.9/(2*r_));S.render.resolution_x,S.render.resolution_y=H,H
        elif close==2:look(c+V((0,-1.9,.02)),c+V((0,0,-.03)),36*1.9/(2*r_));S.render.resolution_x,S.render.resolution_y=H//2,H//2
        else:look(V((0,-9,1.05)),V((0,0,1.05)),36*9/2.4);S.render.resolution_x,S.render.resolution_y=int(H*.75),int(H*1.5)   # 2.4 m tall picture for everybody, so heights compare
        S.render.filepath=f'{out}/{w}{i}.png';bpy.ops.render.render(write_still=True)
    for p in h.parts:p[0].hide_render=True;p[3] and setattr(p[3],'hide_render',True)
    if sc:[setattr(o[0],'hide_render',True) for o in sc]
