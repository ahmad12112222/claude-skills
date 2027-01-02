# draws whatever is in ../film/queue.txt, one scene after another, three shots at a time
touch ../film/done.txt
while [ ! -f ../film/STOP ];do n=$(grep -v -x -f ../film/done.txt ../film/queue.txt 2>/dev/null | head -1)
 if [ -z "$n" ];then sleep 5;continue;fi
 if [ -n "$(pgrep -f 'python3 s04.py seg')" ] && [ "$n" != s04 ];then sleep 4;continue;fi
 python3 $n.py list > ../film/out/$n/list.log 2>&1;for a in 0 1 2;do OMP_NUM_THREADS=1 python3 $n.py seg $a 3 > ../film/out/$n/seg$a.log 2>&1 & done;wait;echo $n >> ../film/done.txt;done
