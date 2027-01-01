cd /tmp/claude-0/s/438989015424/scratchpad/bld
g(){ python3 cosy.py "$@" 2>&1 | grep -E "painted|rror"; }
g c1 960 540 12 L M R
g c1 1920 1080 16 T3
OPEN=1.7 g c1o 1920 1080 16 T3
NOTOAST=1 g c1o 1920 1080 16 T2
mkdir -p c1t; OPEN=.7 g c1t 1920 1080 14 T3; mv c1t/T3.png c1o/T3a.png; mv c1t/T3_id.png c1o/T3a_id.png
echo COSYDONE
