"""Shot list. Times are seconds in the raw voice-over; T() turns them into film time (a little faster, with two added silences)."""
SPD=1.06;GAP=((98.9,.9),(99.85,.8))
def T(t):return t/SPD+sum(g for a,g in GAP if t>a)
L=[ # name, start in voice, set
('g1',0,'gym'),('g2',2.35,'gym'),('g3',6.65,'gym'),('g4',9.2,'gym'),('g5',11.5,'gym'),('g6',13.8,'gym'),
('c1',17.4,'front'),('c2',19.7,'canteen'),('c3',22.7,'canteen'),
('l1',24.65,'lake'),('u1',28.6,'under'),('u2',31.6,'under'),('s1',34.9,'lake'),('s2',37.8,'lake'),('s3',41.0,'lake'),
('f1',42.95,'front'),('k1',45.7,'flat'),('k2',48.6,'fire'),('k3',50.5,'fire'),('z1',51.95,'roof'),('z2',54.0,'roof'),
('h1',55.75,'lab'),('h2',58.7,'flat'),('n1',63.0,'flat'),('r1',67.35,'room'),('r2',69.5,'room'),
('w1',71.7,'lake'),('w2',74.65,'lake'),('w3',77.5,'lake'),('w4',79.7,'lake'),('w5',81.4,'lake'),('u3',83.2,'under'),('u4',85.1,'under'),
('b1',86.6,'lake'),('b2',89.7,'lake'),('b3',93.4,'lake'),('b4',95.0,'lake'),('b5',97.4,'lake'),('b6',99.0,'lake'),('e1',100.1,'lake'),('e2',103.7,'sunset')]
TAIL=T(105.2)+3.0
def fr(x):return round(x*12)
SHOTS={}
for i,(n,a,s) in enumerate(L):
    b=T(L[i+1][1]) if i+1<len(L) else TAIL;f0,f1=fr(T(a)),fr(b);SHOTS[n]=dict(set=s,f0=f0,dur=(f1-f0)/12,n=f1-f0)
for n in 'w1 w2 w3 w4 w5 b1 b2 b3 b4 b5 b6 e1'.split():SHOTS[n]['dusk']=1
SHOTS['k1']['bg']=('4A1F2C','6E2C30','F08A3C');SHOTS['h2']['bg']=('16404C','1E5A66','BFFCEC');SHOTS['n1']['bg']=('2A2C58','363A70','C8CCFF')
if __name__=='__main__':
    for n,v in SHOTS.items():print(n,v['set'],v['f0'],v['n'],round(v['dur'],2))
    print('frames',sum(v['n'] for v in SHOTS.values()),'secs',TAIL)
