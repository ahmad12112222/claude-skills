"""Second versions: a new opening, looser everything.   exec'd by lava2.py and friends, after the old shots"""
def first(k):SH[:]=SH[-k:]+SH[:-k]   # the newest k shots go to the front
def cue2(**q):live.CUE.update(q);CUE.update(q)
def rew(d,L,nm='rw',**o):   # the film running back through these moments
    n=len(L)
    def src(t):i=min(n-1,int(t/d*n));s,u=L[i];return s,max(0.,u+.12-(t-i*d/n)*1.6)
    SH.append((nm,d,None,lambda t:Cam((0,-3,1),(0,0,1),25,0),lambda c,t,x:None,{'src':src,**o}))
def recam(**q):
    for k,f in q.items():
        i=[s[0] for s in SH].index(k);s=list(SH[i]);s[3]=f;SH[i]=tuple(s)
