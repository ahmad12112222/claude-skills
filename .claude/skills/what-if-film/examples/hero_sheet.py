from hero import *
lk=sys.argv[7];h=Hero('H',lk);sc=[ribbon('a',5,18,h.M['scarf']),ribbon('b',5,16,h.M['scarf'])]
S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
for i,(yaw,close) in enumerate(((0,0),(38,0),(90,0),(180,0),(24,1))):
    P=dict(pelvis=V((0,0,.684)),hipR=(yaw,0,0),chestR=(yaw,1,0),headR=(yaw,0,0));f=rot(yaw)
    for q,x in(('.L',1),('.R',-1)):
        P['hand'+q],P['handD'+q]=hang(h,P,x,2,14,.13);P['pole'+q]=f@V((x*.2,1,0));P['foot'+q]=(f@V((x*.105,0,0))+V((0,0,.090)),yaw+x*9,0,0)
    h.solve(P);h.express(1,0);scarf(h,sc,1.0,f@V((.15,.35,-1.3)))
    if i==0 and lk=='A':print('REACH',{k:round(v,2) for k,v in h.reach.items()},'heads tall',round((h.headc.z+R)/(2*R),2))
    if close:look(h.headc+V((0,-1.75,.02)),h.headc+V((0,0,-.05)),62)
    else:look(V((0,-5.2,.95)),V((0,0,.90)),85)
    S.render.resolution_x,S.render.resolution_y=(int(H*.62),H) if not close else (H,H)
    S.render.filepath=f'{out}/{lk}{i}.png';bpy.ops.render.render(write_still=True)
