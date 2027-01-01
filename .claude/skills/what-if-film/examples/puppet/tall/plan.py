import json
P='/tmp/claude-0/s/438989015424/scratchpad/';F=dict(first=('tl_C',0),second=('tl2',1621),third=('tl_c3',3184),fourth=('tl_c4',4539),fifth=('tl_c5',6118),sixth=('tl_c6',7162),seventh=('tl_c7',8211),eighth=('tl_c8',9024),ninth=('tl_c9',10220));AT={};O=[];X={}
for k,(f,o) in F.items():
    xx=json.load(open(f'{P}tk/x_{k}.json')) if k!='seventh' else {}
    for a,d in json.load(open(f'{P}pup/{f}.json'))['L']:n=k[:3]+'_'+a;n=n if n not in AT else n+f'.{sum(q.split(".")[0]==n for q in O)}';r=round(d*25);AT[n]=(o,o+r);O.append(n);X[n]=xx.get(a,[50,50,50]);o+=r
X.update(fir_a3=(44,58,59),fir_b3=(50,50,50),fir_b5=(42,42,42),fir_b14=(50,50,50),fir_b4=(48,50,50),fir_h2=(34,50,64),sec_d2=(64,62,58),sec_d3=(52,57,58),sec_d13=(44,44,44),thi_b12=(56,58,58),thi_b16=(50,50,50),fou_p12=(58,57,57),six_e20=(57,57,57),six_e21=(60,60,60),six_e22=(62,62,62),eig_q9=(40,50,60),eig_q7=(44,48,48),nin_r11=(40,58,62),nin_r21=(50,50,50),eig_q1=(38,50,55),sec_w13=(50,50,50),fir_g6=(50,50,50))
WIDE=dict(nin_r21=1420,thi_b16=1060,sec_w13=1060,fir_g6=1060,eig_q1=1300,eig_q9=1300,nin_r15=1200)
r=lambda a,b:O[O.index(a):O.index(b)+1]
CL={1:r('fir_a1','fir_h10'),2:r('sec_p1','sec_w15'),3:r('sec_w13','thi_b16'),4:[n for n in O if n.startswith('fou')],5:[n for n in O if n[:3] in('fif','six')],6:r('eig_q1','nin_r21')}
def shots(k):return [(n,*AT[n]) for n in CL[k]]
if __name__=='__main__':
    for k in CL:print(k,len(CL[k]),round(sum(b-a for _,a,b in shots(k))/25,1),CL[k][-1])
