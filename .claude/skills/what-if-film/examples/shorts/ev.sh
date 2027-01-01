# ev.sh NAME every width cols : the whole film as small pictures
cd /tmp/claude-0/s/438989015424/scratchpad/pup; python3 crash.py $1.py 2>/dev/null | tail -1; L=$(python3 -c "
import json;T=json.load(open('tl_tmp.json'));E=$2;k=0;o=[]
for a,d in T['L']:
    n=round(d*30);o+=[f'{a}.{i}' for i in range(n) if (k+i)%E==0];k+=n
print(','.join(o))");WD=$3 CO=$4 python3 $1.py - $L 2>&1 | grep -v -i fontc | tail -2; cp z.jpg ev_$1.jpg
