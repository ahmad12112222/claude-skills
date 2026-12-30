# "What if you grew an inch every time you lied?" (7:40, 130 shots)
Newest and fastest pipeline: use this one for long films.
1. `script.py` + `phr.py` (finds the phrases in the voice files in `vo/`, which are not stored here) + `timeline.py` (every shot is as long as its line).
2. `shots.py` says who stands where, poses, faces, camera, height counter; `giants.py` and `fxs.py` hold drawn shots and effects; `sets.py` the places.
3. `cpv.sh` = small preview sheet. It writes to `pl/` and `cam/`, so never run it while `full.sh` is making the full-size plates.
4. `full.sh plates` = cameras, sets, people (can be stopped and restarted). `fin.sh` = finished picture per shot. `sound.py` = voice, effects, music.
