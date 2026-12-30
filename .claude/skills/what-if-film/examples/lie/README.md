# "What if you grew an inch every time you lied?" (7:40, 130 shots)
Newest and fastest pipeline: use this one for long films.
1. `script.py` + `phr.py` (finds the phrases in the voice files in `vo/`, which are not stored here) + `timeline.py` (every shot is as long as its line).
2. `shots.py` says who stands where, poses, faces, camera, height counter; `giants.py` and `fxs.py` hold drawn shots and effects; `sets.py` the places.
3. `cpv.sh` = small preview sheet. It writes to `pl/` and `cam/`, so never run it while `full.sh` is making the full-size plates.
4. `full.sh plates` = cameras, sets, people (can be stopped and restarted). `fin.sh` = finished picture per shot. `sound.py` = voice, effects, music.
5. `cut.py FILM.mp4 21` joins it, `chk.py FILM.mp4` finds dark, frozen or odd pictures, `sheet.py ab sheet.png` shows every shot of the acts a and b.

Time on 4 cores, no graphics card: sets 15 min, 5,600 drawings about 2 h 10, assembly about 30 min.

## Lessons
- Crowds: 9 drawn people repeat. `dressed()` in `giants.py` recolours clothes and keeps skin and hair, so no two neighbours match.
- Never let clouds or dust pass over a face: keep them at the edges of the picture.
- Loose dust puffs look like balloons. Use one low rolling bank.
- Render a falling or rolling figure in a wide frame, or his hair is cut off at the frame's own edge.
- Check with speech recognition that every line can be heard over the music.
