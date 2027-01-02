export OMP_NUM_THREADS=3;mkdir -p s4
run(){ f=$1;p=$2;shift 2;python3 $f.py s4t_$p 1600 900 12 $* 2>&1 | grep --line-buffered -E 'rror|painted' | sed -u "s/^/$f /"; for k in $*;do mv s4t_$p/$k.png s4/$p$k.png;done; }
run classroom L W B K D N; run play Y W B K; run theatre T T M A L F; run wall U W G P C; run oak O W H F; run oak O NW NH NF; run cottage D W M D; run step P O K; run venice V W; echo S4DONE
