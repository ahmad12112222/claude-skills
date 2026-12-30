# finished picture per shot; a shot is done when its mp4 exists
cd "$(dirname "$0")"; mkdir -p out
[ -f pl/b04w.png ] || { cp cam/b04.json cam/b04w.json; python3 plate.py b04w 1920 1080 1 corridorw >log/b04w.pl 2>&1 </dev/null; }
python3 -c "import timeline as T;[print(n) for n in T.DUR]" | xargs -P4 -I{} sh -c '[ -f out/{}.mp4 ] || python3 comp.py {} out 1920 >log/{}.cmp 2>&1 </dev/null || rm -f out/{}.mp4'
grep -l Traceback log/*.cmp; ls out/*.mp4 | wc -l; echo COMP DONE
