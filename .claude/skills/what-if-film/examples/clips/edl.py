import json,glob
W=[4129,2841,3664,3931,3114];S=[];c=0
for w in W:
    for f in sorted(glob.glob('../colab*/film/loose/film.json')):
        J=json.load(open(f))['shots']
        if sum(s['frames'] for s in J)==w:break
    else:raise SystemExit(('no',w))
    for s in J:S.append((s['name'],c,c+s['frames']));c+=s['frames']
AT={n:(a,b) for n,a,b in S}
def rng(t0,t1):   # shots (name,first,last+1) inside a stretch of film, in frames
    a,b=round(t0*30),round(t1*30);return [(n,max(a,x),min(b,y)) for n,x,y in S if y>a and x<b and min(b,y)-max(a,x)>2]
if __name__=='__main__':print(c);print(' '.join(f'{n}:{a/30:.2f}' for n,a,b in S))
