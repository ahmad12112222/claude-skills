# The rich look (use this for every new film and Short)

Flat, outlined people standing in real light, with real-looking things around them. Studied from a 23-minute French film the user sent and asked us to match in style. Copy the style only. The cast, sets, lines and jokes are always ours.

## What makes it look expensive
1. **Close-ups of things, about one shot in three.** A bag, a jar, toast, a letter. Modelled in Blender with real texture (leather grain, stitching, brass, crumbs, gingham), blurred background, then a navy pen line drawn round each part. `examples/rich/stuff.py` has a handbag, jam jar, toast, plate, mug, knife and cloth.
2. **Rooms somebody lives in.** Beams, hanging pans, a plate dresser, tiles that differ slightly, check curtains, plants, a clock. Low sun through a side window so panes of light fall across the floor. `cosy.py`.
3. **Light on the people.** Thin gold line *outside* the ink line on the sunny side, lilac shade on the far side, a shadow thrown on whatever is behind them, dust and soft rays in the air. `sunlit()`, `castshadow()`, `air()` in `rich.py`.
4. **Detail in faces and hands.** Tall eyes with strokes round the iris and three highlights, lid and under-eye creases, blush, tapered brows, cheek lines. Screen-filling hands with nails and knuckles: `reach()` and `grab()`.
5. **Long arcs.** `act(t, [(start, length, pose), ..])`: the eyes go first, the hand travels in a curve, the back follows, the head arrives last and goes slightly too far. One sentence can hold three or four poses.
6. **Real contact.** A hand on a shoulder, a grabbed wrist, a pat on the head that pushes the head down. Draw the far arm behind, then draw the hand again on top.

## Rhythm
Average shot about 1.5 seconds. Thing, room, hand, face, hit, two people, face, face, thing, punchline. Speed lines only for the 2 or 3 frames when something lands.

## Recipe
1. `cosy.py DIR W H SAMPLES cams..` paints each view and a second flat-colour picture (`_id.png`) saying which thing is where. About 2 minutes a view at 1080p on 4 cores, so sketch at 960x540 first.
2. `inked(picture, id, groups)` adds the pen lines. `front(id)` gives the mask for anyone standing behind a table.
3. Write shots as functions of time, as in `mumtest.py`. Check one frame from every shot before rendering.

## Traps already hit
- Skia hands back colours that are *not* multiplied by alpha. `lay()` fixes that. Without it every soft thing glows white.
- Keep the camera inside the painting (`cam()` clamps it) or the edges mirror.
- Cloth and crumbs must be in the front mask, or people show through them.
- Small stitches break up the pen line. Close the gaps in the mask first.
- A shirt sleeve is short on Inku, so his big arm must be bare.

## Crowds, running and the red mood (from the Mum film's first minute)
- `examples/rich/m1.py` holds 25 shots and `m1snd.py` the sound. `python3 m1.py seg A1,A2` writes each shot straight to a small video, so no pile of pictures fills the disk.
- **Running:** `track()` moves the painting sideways with a strong sideways blur while `gait(.., run=1)` runs on the spot.
- **A shove:** the one pushing leans away first, then in. The one pushed gets one foot off the floor, both arms up, and the egg leaves the spoon.
- **Mood:** `mood(img, 0..1)` turns the whole world red. Draw the health bar after it so the bar stays bright.
- **Rewind:** call the earlier shots backwards, add scan lines and torn strips.
- Put things on the ground (trenches, dust) before the people, or they cross their faces.
- Two people side by side need different shoes and colours.
- Metal copies whatever is round it. A shiny spoon on a lawn goes green, so make it duller.
- Run `freezedetect=n=-58dB:d=0.3` on the finished clip. A third of a second with nobody moving already feels dead, so give every shot a little camera drift from its first frame.
- Check where each spoken line really starts and ends by its loudness. The word times that come with the voice can be out by half a second, and the lips follow them.
- Voices: Tiffany a5zfmqTslZJBP0jutmVY, Posy nDJIICjR9zfJExIFeSCN, Mum VWH2c3eNaWZMOIq4VMUS, Inku B6uUx2p7cRgxseOUyP6P, narrator dtSEyYGNJqjrtBArPCVZ.
