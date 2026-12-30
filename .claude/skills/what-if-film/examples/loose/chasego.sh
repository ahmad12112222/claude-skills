cd /tmp/claude-0/s/438989015424/scratchpad/loose
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
lane(){ for n in "$@"; do python3 chase.py ch 1 1 $n > ch/r_$n 2>&1; done; }
lane m1 m7 mb m8 mf mg mj &
lane m4 me m2 m5 m3 mk mi &
lane mm m9 ma mh m6 md ml mc &
wait; grep -l "ERR\|Traceback" ch/r_*; ls ch/*.jpg | wc -l
