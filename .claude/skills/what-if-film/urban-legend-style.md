# Japanese urban legend videos: how the style works

From studying one 11-minute reference film (sampled frames, full transcript, cut list). Learn the method; never reuse its story, lines or designs.

**Numbers:** about 370 cuts, median shot 1.6 s, busiest during the final fight. Most spoken lines are 3 to 8 words.

**Tone:** scary picture, funny line, then heart. Every monster gets one scary entrance, one joke, one ordinary human wish, and one useful skill that pays off in the finale.

**Shape**
1. 15-second hook: powerless by day, something impossible by night, title card.
2. 3 AM: legends arrive one at a time, each from a different hiding place.
3. The backstory told as an old ink-and-paper print (cream paper, black brush, one red sun).
4. Monsters dropped into boring everyday places. Nobody notices. This is where the jokes live.
5. A threat with a deadline.
6. Bonding jobs, one per monster.
7. The secret comes out, then "we knew".
8. Final fight where every small early joke comes back as a weapon or a clue.
9. The bully or villain is spared, one last joke, one last scare.

**Look:** blue-violet everywhere, with red as the only strong colour. Flat white faces, long black hair with hard shine, thick ink lines, painted texture on walls. Warm orange only for safe rooms. Hero's face almost never changes, which makes the jokes land.

**Free to use, as folklore or widely told legends (design our own versions):** slit-mouthed woman, Teke Teke, Hanako of the toilets, red paper or blue paper, faceless noppera-bo, long-necked rokurokubi, one-eyed umbrella, giant skeleton gashadokuro, spider woman, child house-spirit zashiki-warashi, eyes in the paper screens, the 100-candle ghost story game.

## Our own cast (not copies)
The user rejected look-alikes: "i want my own take on them, design them uniquely". Rule: **each legend has turned into the thing it haunts**, and none of them has the usual long black hair and white face. All (except the giant) wear a strip of the stone statue's red bib, because the statue sent them.
Seamstress (zip mouth full of pins), Last Train (headlamp face, rails for a spine), Number Three (cracked mirror face, water hair), Lost Property (yellow umbrella), Quiet Giant (telegraph-pole antlers, lanterns in his ribs), Lamplighter (torn paper-lantern head), Mrs Nosy (long neck, curlers), Granny Knit (knitting-needle legs, wool-ball body), Red or Blue (two half men), Hand-Me-Down (broken doll), Manhole (iron cover for a shell), Night Watchman (eyes everywhere), the Mayor (takes his face off).
Code: `legends.py` (tubes, cloth, bony hands, painter), `legends2.py` (the cast), `poster.py`, `legscene.py`.

## Part three lessons (examples/loose/part3.py, worlds_part3.py, part3sound.py)
- A long track is measured by its length, loops included. Look up the real position before placing anyone on it.
- `Carry(actor, s(t))` lets somebody act in the train's own space (right, forward, up) while the train rides a loop. `rc()` does the same for the camera.
- A set piece that needs the moon behind it gets its own piece of track side on to the moon, away from the main line.
- Knitted or cloth rings: space the points evenly round the hem, or the corners crease.
- A lamp for a face: small glare when it points at the lens, no beam towards the viewer, or it hides the character.
- Props with big flat faces take no rim light (`Part.flat=1`), or holes and lids turn white.
- When someone is spoken to, turn them part of the way to the lens. A round white head from behind says nothing.
- The ink drop is taller than the head: leave room for it in every close-up.
- Check a hand-to-mouth pose from the side of the camera; the arm must not cross the face.

## Lessons from parts four and five
- **A crowd of thousands** (`crowd.py`): draw each person once as cut-outs (four views, three moods), then place them by the thousand, sorted far to near, hidden by the scenery's depth and mirrored in wet ground. Only the front row are full characters with real expressions. Torch glare must be capped: lights nearer than about 5 m turn the picture white.
- **A mirror that tells the truth**: mark a figure `only='r'` (real) or `only='m'` (mirror). To make the reflection readable, brighten it, push in and roll the camera 180 degrees so it ends the right way up.
- **Two sets sharing texture names** will swap pictures without an error. Give every set's textures their own prefix.
- **Tall characters** (over 2.5 m) need the camera at least 8 m away, or the head goes out of the picture.
- **Beaten means beaten**: after the villain falls, check his posters and screens are gone from every later shot.
- **Sunrise from behind** leaves faces dark. Keep the sun behind for the rim, and add a warm light from the front.
- Check the sound for near-silent moments between scenes; a low bed should run under everything.

## Lessons from the Part 3 review
The user marked these times; each is a rule now.
- **Anything long and bendy** (a neck, a rope, an arm) follows one smooth curve at a steady speed, with a slow wave along it. Never shoot out, stop and hold.
- **Catching, lifting and handing over must be possible.** The hands stay on the body the whole way, the arms stay within reach, and the catcher sags under the weight and straightens up. Use `handto()` to put a hand on a point.
- **Tools are always in a hand.** To cut cloth, build the mesh with a gap where the cut will be and open it behind the blades.
- **People in the background never stand still.** Give each one something to do (`pax()`: watch, paper, chat, hop, case, wave, walk) and natural skin.
- **Someone who jumps** faces where they are going: crouch, leap, land with bent knees, straighten up, then turn.
- **Nothing arrives out of nowhere.** If a train is needed, it is already standing there. A track that begins somewhere needs a station behind it.
- **Clouds** come from `clouds3.py`: noise with light sent through it, coloured for each sky, hidden behind scenery and mirrored in water. No balloon shapes.
- **Vehicles** need real parts: windows, rails, lettering, lights, wakes, rotor blur.
- **Far cities** need rooftops, signs, cranes and lit windows, not boxes with dots.
- `motion_check.py` compares two versions of a shot for stillness and sudden jolts.

## Lessons from checking Part 5
- **Front-row extras** must not share one pose. Give each a different idle (folded arms, clasped hands, thinking, hand on hip) and let them shift about.
- **City streets need life at ground level**: shopfronts with names and blinds, trees, bikes, vending machines, litter, and something at both ends of every road.
- **Rings on water** are thin lines, not filled discs, especially in the first few frames.
- **Reflected clouds** go only where the ground mirrors open sky, never over reflected buildings.
- After building a set, look at it from every direction the cameras face.
