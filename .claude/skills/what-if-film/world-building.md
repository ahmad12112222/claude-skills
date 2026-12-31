# Build a new world for every story

The user's rule: "do not stick to certain sets, improvise from whatever story you are given and build a world around that". Never reuse an old set by default.

1. Ask what the story is really about, and let the place show it. Lost umbrella -> a desert of everything ever lost. A mayor who steals faces -> a round room of framed smiles.
2. One impossible idea per place, one sentence long. (A corridor where every door is the same door. A village hanging off telegraph poles.)
3. Each place gets its own sky, two or three main colours, its own floor and its own light. Two places in one film must never share a palette.
4. Put a small joke or clue in every place (rubber ducks, LOST tags, the red-bibbed statues by the path).
5. Keep our look: ink outlines, two-tone light, pools of coloured lamplight, mirrors where there is water or polish, depth in front, middle and back.
6. Leave a clear space around faces; nothing hangs across them.

Code: `examples/loose/world.py` (any set drawn live in 3D: shapes, sky, lamps, fog, mist, wet or water floors, figures hidden correctly behind things) and `worlds_legend.py` (six places as examples). `wscene.py NAME SCALE` draws one with its cast.

## Chase scenes with a big crowd (first used for the urban legends film)

- `live.py` is the camera to use: real shadows from the sun and from one moving torch or headlamp (`key`), people tinted by the lamps
  beside them, mirrored floors, crowds standing correctly behind things. People far away use a coarser skin, so 16 runners stay affordable.
- `worlds_chase.py` shows how a whole street is put together: shopfront paintings, stacked neon, wires, a train bridge, a dead end, and
  roofs in every direction for when somebody leaves the ground.
- `hunters.py`: hats and hand props are extra parts added to a person, so any cast member can become a policeman, a chef or a grandmother.
- `chase.py`: `chaser()` runs a person along a heading, `gang()` fills an alley, `Brolly` is a living umbrella, `beams()` draws torch light.
- Run three renders at once, not four: each needs about 3 GB of memory.

## Mood before colour (the user asked why everything was always colourful and always one set)

- Never stay in one place for a whole sequence. A chase should cross many places: give each its own geometry, light and two or three colours.
- Bright neon everywhere is not the default. Pick the palette from the feeling: grey rain for lonely, sick green for watched, white for exposed,
  amber and black for danger, chalk and ink for the whole city against him, one deep blue for escape.
- Save strong colour for what matters. In the urban legends film people are drained (`G.mute`) and only the legends, Inky and the statue's red
  bib keep their colour (`vivid`), so the yellow umbrella landing is the first real colour in the film.
- `worlds_moods.py` has eight examples; `w.pal = drained(...)` recolours a finished set. `chasefinal.py` whips the camera sideways between places.

## No copy-paste houses (asked for twice)
A street or skyline made of one box repeated reads as dead. `worlds_town.py` has the cure:
- `town(w,g)`: a night city from above. Thirteen kinds of plot (tiled houses, glass towers, drums, bath house with chimney, pagoda, stacked cabins, gardens, clock towers, cinema, market hall), a canal with lantern boats, a Ferris wheel.
- `rooftop(...)`: every flat roof gets a use: garden, washing, beer garden, pool, pitch, glass house.
- `house(w,k,L)`: eight street fronts with people at the windows. Never put the same kind next door.
- `skyline(...)`: far silhouettes: gables, domes, cranes, pagodas. Never plain rectangles.
- Then add things that move: a train, an airship, birds, steam, car lights.
- A villain's house should look like him (hedges cut into his smile, his own banners, a smiling shape in each lit window).

## Moon and flying
- Use the cratered moon from the jump film (`moon_sky.py`, saved as `tex/moon.npy`), with a blue glow and a thin ring.
- Someone hanging from something is a pendulum: `flyphys.py`. Body and legs swing late, flaps kick, the camera follows with a small lag.

## Checks the user's first review asked for (do these before sending)
- Anything held goes through the closed fist, never the wrist: `inhand()` in `part1.py` turns the hand so the stick lies along the knuckle line (`rG` in `pose3.py`). Keep the stick beside the head from the camera's side, never across the face.
- Putting something down: the hand travels with it, it stands where it was let go, and only then does the hand leave.
- Seated or crouching: soles flat on the ground, both feet pointing the same way (`FLAT`). Look at every pair of feet at full size.
- An arm that reaches across must not come back through its owner's own body. Bring it back on its own side.
- A crowd looks at the person it is there for: `watch(people, where)`.
- Posters, banners and billboards of a character are painted from that character (`mayorpic.py`), never a generic face.
- Look behind the hero in every reverse shot. The street has to carry on to something (arch, town hall, skyline).
- A leaning body keeps its hips over its feet. Sliding only the hips sideways looks broken.
- One shoe missing: the other foot is a clear white sock with stripes and a toe through it, or it reads as a wrong shoe.
- Voices: check each line's level from start to end, not only its average; lift lines that die away (`level()`). Music dips under a voice, it never drops out.
- Bodies are cached in `bodies/`. Delete the character's file after changing how they are built.

## Scan every part before it goes to the user
Do this before any full render: small previews of every shot (`scanjobs.py` makes the jobs, `scansheet.py` the timed sheets), one frame every 0.4 s, and look at all of them. What the first full scan caught:
- People crossing on the same line walk through each other. Give each direction its own lanes, at least .6 apart, one speed per lane.
- The reverse shot must show the other side of the room, with the person where they stood before the cut. Don't move them to a nicer background.
- A hand that covers a mouth covers the mouth: check it against the open-mouth face.
- Hands that should meet do meet: same height, within reach.
- When the camera leaves somebody, all of them leaves the picture. No hand left floating at the edge.
- When the camera rises, tilt it down enough to keep the feet of the person in the picture.
- Nobody in a crowd stands with both arms straight out. Give each one a job: shade the eyes, point, hold a torch up.
- What the Part 2 scan added: a second copy of the hero can appear in a mirror floor, so fly him far above it in dream shots; a hand waiting in the dark must start well behind the black, or specks show; after a fall, bring both raised arms down; torches near the lens need small glows (`LITE(r=1.5)`), or faces wash out.
- Turn toward a point with atan2(dx,-dy).
- Parts are `partN.py` + `worlds_partN.py` + `partNsound.py`. Pack them with a new `film.json` for the same Colab notebook, then draw every shot once from a clean unzip before sending.
- Check the finished render at full size too (timed sheets every 0.4 s, then zoom into anything odd). Part 1's Colab render showed three misses: a hand under the chin instead of over the mouth after a cut, an empty shoe with no opening, and edge light (`rim`) turning a car's flat side white. Use `rim=0` in shots with cars close to the lens.
