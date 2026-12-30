cd "$(dirname "$0")"; mkdir -p spr
for b in zf zb; do for w in AYO MILO DEV LEI NOOR THEO INES TANK BADCUT; do echo ${b}_$w; done; done | xargs -P4 -I{} sh -c 'python3 act.py {} spr 1 all 720 960 4 >pvf/{}.log 2>&1 </dev/null'
grep -l Traceback pvf/z[fb]_*.log | head -3
