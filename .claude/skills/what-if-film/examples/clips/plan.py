from edl import S,AT
O=[s[0] for s in S];r=lambda a,b:O[O.index(a):O.index(b)+1]
CL={1:r('o1','o4')+r('n1','n7')+r('m1','m4')+r('o5','o8'),2:r('y1','mc'),3:r('n1','n3')+r('n6','n7')+r('m5','mm')+r('a1','a2'),4:r('a1','am'),5:r('d1','dm'),6:r('h7','im')}
CUT={6:{'im':534.0}}   # the last clip stops just before the mask falls
def shots(k):return [(n,AT[n][0],round(CUT.get(k,{}).get(n,AT[n][1]/30)*30)) for n in CL[k]]
if __name__=='__main__':
    for k in CL:print(k,len(CL[k]),round(sum(b-a for _,a,b in shots(k))/30,1))
