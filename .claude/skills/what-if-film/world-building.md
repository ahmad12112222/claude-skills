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
