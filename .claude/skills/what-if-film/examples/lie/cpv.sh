# cpv.sh "shots" "fig frames" "film frames" out.png cols : camera, set, people and finished picture, small
cd "$(dirname "$0")"; mkdir -p pvf pvp pvo
mkdir -p pvo; for s in $1; do python3 - $s <<'P'
import sys,shotinfo;s=sys.argv[1];q=shotinfo.SHOTS.get(s);print(s,q['set'] if q and q['set'] else '-', q.get('pl',s) if q else s)
P
done > pvo/list
awk '$2!="-"{print $1}' pvo/list | xargs -P4 -I{} sh -c "[ -n \"$KEEPCAM\" ] && [ -f cam/{}.json ] || python3 act.py {} cam 1 cam 640 360 2 >pvf/{}.cam 2>&1"
awk '$2!="-" && $1==$3{print $1,$2}' pvo/list | timeout 100 xargs -P4 -L1 sh -c '[ -n "$KEEPPL" ] && [ -f pvp/$0.png ] || (python3 plate.py $0 960 540 1 $1 >pvf/$0.pl 2>&1; mv pl/$0* pvp/ 2>/dev/null)'
awk '$2!="-"{print $1}' pvo/list | timeout 110 xargs -P4 -I{} sh -c "[ -n \"$KEEPFIG\" ] || (rm -f pvf/{}_*; python3 act.py {} pvf 1 '$2' 960 540 2 >pvf/{}.log 2>&1)"
for s in $1; do grep -h "REACH" pvf/$s.log 2>/dev/null | head -2 | cut -c1-160; grep -h -A60 Traceback pvf/$s.cam pvf/$s.log pvf/$s.pl 2>/dev/null | tail -3 | cut -c1-260; done
rm -f pvo/*.png; for s in $1; do echo $s; done | FIG=pvf PLT=pvp timeout 100 xargs -P4 -I{} sh -c "python3 comp.py {} pvo 960 '$3' >pvf/{}.cmp 2>&1 || tail -3 pvf/{}.cmp"
python3 zs.py $4 $5 $(for s in $1; do ls pvo/${s}_*.png; done)
