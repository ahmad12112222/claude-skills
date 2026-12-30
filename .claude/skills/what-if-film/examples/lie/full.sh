# everything at full size; can be stopped and started again
cd "$(dirname "$0")"; mkdir -p fig log
python3 - <<'P' > jobs.txt
import shotinfo as S,timeline as T
J=[(round(S.SHOTS[n]['dur']*S.SHOTS[n]['fps']),n,S.SHOTS[n]['set'],S.SHOTS[n].get('pl',n)) for n in T.DUR if not S.SHOTS[n].get('drawn')]
for j in sorted(J,reverse=True):print(j[1],j[2],j[3])
P
if [ "$1" = plates ]; then
rm -f cam/[a-i][01]*.json; awk '{print $1}' jobs.txt | xargs -P4 -I{} sh -c 'python3 act.py {} cam 1 cam 1920 1080 2 >log/{}.cam 2>&1 </dev/null'
awk '$1==$3{print $1,$2}' jobs.txt | xargs -P4 -L1 sh -c 'python3 plate.py $0 1920 1080 1 $1 >log/$0.pl 2>&1 </dev/null'; echo PLATES
fi
awk '{print $1}' jobs.txt | xargs -P4 -I{} sh -c 'python3 act.py {} fig 1 all 1920 1080 4 >log/{}.fig 2>&1 </dev/null'
grep -l Traceback log/*; echo FIGURES DONE
