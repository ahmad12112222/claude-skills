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
