# One-minute Shorts (1080 x 1920, 30 fps)

Flat puppets standing inside painted 3D places, with a camera that really flies through them.

## Story shape
- First line is the problem, said in under 2 seconds, with the picture already moving.
- One simple rule or countdown. A new surprise every 2 to 3 seconds. About 25 to 40 shots.
- A parent or Nan stays completely calm while everything goes wrong. That is most of the comedy.
- End on a small twist that leads back into the first shot, so it loops.

## How it is made
1. `paint.py` + a set file: paint each place ONCE in Blender, tall and extra wide (lens 18), and save a distance map beside it. Distances come from a 1-sample pass, which is as good as a full one and takes seconds.
2. `live.py`: turns painting + distance map into a relief, so the camera can push, orbit and roll through it. Puppets are placed at real positions in metres with `x.put`, props with `x.prop`.
3. `X1.py` = the shots. `python3 X1.py - a1.20,b2.14` draws test frames, `run` draws it all, `patch a1,b2` redraws a few shots inside a finished picture.
4. `crash.py X1.py` runs every shot quickly for errors and writes the timings. `X1s.py` adds sound and prints any voices that overlap.

## Checks that caught real mistakes
- Look at every shot WITH its painting. Camera looking the wrong way shows the empty back of the set.
- Nothing may cover the hero's face: veils, big animals and props go behind, or pass quickly.
- Glows go behind people, or they look washed out.
- Joined paintings (`a+b+c`) can leave holes. `back` and `fillgap` cover them.
- Keep full-screen flashes to fewer than 3 a second.
- Keep night scenes bright enough to read on a phone.
- Before stopping a painting, check which shots use it.
- Words drawn inside something measured in metres need `mt`, or the letters space badly.
- Check the first, middle and last moment of every shot, not just one frame. Most faults were at the edges.
- An on-screen countdown must only ever go down. Print all its values in order.
- Looking-up paintings have no ground. Join them with the front view (`front+up`).
- Run a speech check on the finished file. Words starting "St" or "Sp" have a tiny silence after the S, and it is easy to cut the S off. `onset_` in `sndkit.py` handles it.

## Second versions: looser (the user liked these, use them by default)
- `loose.py` loads at the end of `live.py`. Shots hand over with whip pans, spins, tilts and zoom-throughs. A camera that would stand still swings round the character. Long shots jump in on a word. Bodies squash, stretch, drag and overshoot from how they moved a moment ago. The word being said lights up.
- Open in the middle of the worst moment with a spoken promise, then cut or rewind (`rew`) to the start.
- `X2.py` adds the new opening to `X1.py`. `X2s.py` adds a whoosh to every camera whip.
- `bash ev.sh X2 12 118 20` lays the whole film out as small pictures. Always look at it: automatic jump-ins can aim at the wrong person, and swings can push through a narrow corridor wall (set `orbit`, `nopunch` or `PUNCH` for that shot).
- `cov9.py` makes a tall cover. Words stay between y 240 and 1680, or profile grids cut them off.
- A background job is stopped after two hours. Queue no more than four Shorts in one job.
