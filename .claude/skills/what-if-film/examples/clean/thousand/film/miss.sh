# miss.sh sNN.. : draw any shot that is not there
cd /tmp/claude-0/s/438989015424/scratchpad/pup
for n in $*;do M=$(python3 - $n <<'P'
import os,sys,json
n=sys.argv[1];D='../film/out/'+n;N=len(json.load(open(D+'/tl.json'))['shots']);print(*[j for j in range(N) if not os.path.exists(f'{D}/{j:02d}.mp4') or os.path.getsize(f'{D}/{j:02d}.mp4')<2000])
P
);[ -n "$M" ] && echo "$n drawing $M" && OMP_NUM_THREADS=1 python3 $n.py seg 0 1 $M 2>&1 | grep -i error;done;echo WHOLE $*
