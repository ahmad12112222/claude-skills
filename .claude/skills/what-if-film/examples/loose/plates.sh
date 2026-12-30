cd /tmp/claude-0/s/438989015424/scratchpad/loose; W=$1; SP=$2; P=$3; TH=$4; shift 4
echo "$@" | tr ' ' '\n' | xargs -P $P -I{} sh -c "python3 setb.py {} $W $SP $TH >t/{}.log 2>&1 </dev/null; grep -h 'Error' t/{}.log; python3 comp0.py {}"
