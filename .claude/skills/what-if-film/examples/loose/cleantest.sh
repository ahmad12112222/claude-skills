# cleantest.sh N   every shot from a fresh unzip
cd /tmp/claude-0/s/438989015424/scratchpad/loose; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; n=$1
rm -rf ct_p$n; mkdir ct_p$n; cd ct_p$n; unzip -q /home/user/videos/inky_film_part$n.zip; cd film/loose
O=$(python3 -c "import json;print(' '.join(s['name'] for s in json.load(open('film.json'))['shots']))"); set -- $O
for k in 0 1 2 3; do L=""; i=0; for s in $O; do [ $((i%4)) = $k ] && L="$L $s"; i=$((i+1)); done; ../../../../cvenv/bin/python run.py part$n.py t .35 ${ST:-24} $L > t_l$k 2>&1 & done; wait
echo "TESTED $n shots with pictures: $(ls t/*.jpg | sed 's#.*/##;s/_.*//' | sort -u | wc -l) of $#; errors: $(cat t_l? | grep -c -E 'ERR|Traceback')" > ../../../ct$n.log
