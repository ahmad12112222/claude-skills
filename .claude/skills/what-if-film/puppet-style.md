# The puppet style (USE THIS ONE)

Worked out from three full reference videos the user supplied (two of about 22 minutes, one of 21). Copy the way it is made, never their characters, places, jokes or scenes.

## The one big secret
**People are flat 2D puppets. Places are 3D.** Do not model people in 3D. `examples/puppet/puppet.py` draws them with skia in milliseconds; Blender (`examples/toon3d`) only paints rooms, once per camera.

## People
- Every piece is its own closed shape with the **same navy line** (`1F0A5C`, never black): upper body, each sleeve, cuff, hood, each finger, shoe, clump of hair. Arms lie **on top of** the body, so you see the whole outline of the shoulder.
- Head: a plain ball, near white. Soft white glow top left, a hard-edged **lilac crescent on the left rim**, lilac fade under the chin. One small white dash near the top.
- Eyes: tall navy ovals. Big white dot upper left, small one lower right. Ours keep a glow of the person's own colour at the bottom. Lids cut them flat for bored, cross or sly.
- Brows: thick navy bars floating above the eyes. **They do most of the acting.** Mouth: small, low and simple.
- Extras do the comedy: sweat drops, blush, red face, steam, tears, wobbly mouth, one eyebrow up.
- Clothes: strong flat colour, airbrushed dark on the far side, one or two **pale dashes of shine** on each sleeve, three little fold lines at the elbow, ribbed cuffs.
- Hands: four sausage fingers and a thumb, each outlined. Always doing something. For close-ups of props, a big detailed hand fills the frame.
- Head is about a third of a child's height, a quarter of an adult's. The hero keeps one strong plain outfit so you find him in any crowd.
- Everyone else has their own hair shape, hat or prop. Crowds are the same puppets in duller colours, blurred.

## Places
- Soft 3D with real light: long window shadows on floors, warm sun, worn paint, patterned tiles and wallpaper, lots of small clutter. One clear colour mood for each place (mint and wood classroom, deep red cinema, purple night office, sandy town).
- Behind a close-up the room goes **out of focus**. Light film grain and a gentle vignette over everything. People are tinted by the room's light.

## Movement
- Pose, hold, pose. A move takes 3 to 5 frames, goes slightly too far, then settles. Hair, cords and hats follow a beat late.
- Something always moves: breathing, a blink, eyes sliding, a tilt, sweat, the camera drifting. 84 to 87% of all frames have movement.
- Walking is simple: feet swing, body bobs, arms counter-swing, and the room slides past.
- A face changes two or three times inside one shot.

## Cutting (measured)
| | Town film | Mafia film |
|---|---|---|
| Shots | 843 in 23 min | 914 in 22 min |
| Average shot | 1.6 s | 1.4 s |
| Middle half | 0.9 to 1.9 s | 0.8 to 1.7 s |

Wide to set the place, then line, reaction, line. Punch straight in on the same angle for a joke. Cut to an object (phone, pot, shoe, receipt) whenever the narrator names it. Roughly one shot in five has nobody's face in it.

## Story
- One silly rule or secret, stated in the first seconds ("in this town, drinking is forbidden"). Everybody treats it as normal.
- The narrator talks to "you" in short present-tense lines; characters cut in with one-liners.
- The person who enforces the rule is close to the hero (here, his dad). The rule turns out to have a kind or sad reason. Everything silly from the first half is needed in the finale. It ends on a quiet, warm scene and one last joke.

## How to make a scene
1. Paint each room empty in Blender (`EMPTY=1 python3 one.py plate ...`), one picture for each camera.
2. Write each shot as a function of time with `K([(t, pose), ...], t)` pops. See `examples/puppet/lamp.py`.
3. For a close-up, crop and blur the wide picture; draw the puppet two to three times bigger.
4. Sound with `lamps.py`: footsteps, pops on every look, whooshes on every arm, music that stops dead for the joke.

## Lessons from the first full minute (`examples/puppet/first.py`, 44 shots)

- `at(cam, x, y)` turns a place in the 3D room into a screen position and a size, so puppets stand on the floor properly. Draw people **furthest first**.
- Props that people touch (cot, lampshade, bowl, remote, notebook, bricks) are drawn in 2D with the same line, never modelled.
- Decorate rooms for the story: bunting and balloons on the first day home, bricks four years later. Wallpaper, cushions, photos, toys and flowers stop a room looking empty.
- Big jokes are cheap here: Dad as a Christmas tree, a coat stand and a stone statue took one short function each.
- Check every shot for: head cut off at the top, arm across the mouth, somebody hidden behind somebody else, feet not touching the floor or sofa.
- Drawing is about 7 frames a second here, so a ten-minute film is well under two hours plus roughly two minutes for each room picture.

## Walking, running, sitting, lying (`gait.py`)

- **Turn the body side-on to walk** (`side=1` or `-1`): slimmer body, one arm behind it, one in front, far leg a shade darker. Sliding a front-facing puppet looks wrong at any speed.
- `gait(distance, side, run, age=...)` takes the **distance travelled in body heights**, so the planted foot never slides. Heel lands, foot rolls, toe pushes off; knees point forwards, elbows point backwards; the body is lowest when the feet are furthest apart.
- About 2 steps a second is a normal walk. Running leans in, both feet leave the floor, fists up, hair streams back.
- Tiptoe: short steps, high knees, hands tucked up.
- **Sitting:** draw the thighs after the jacket, knees apart, shins foreshortened. **Asleep on a sofa = lying down**: turn the whole puppet 90 degrees and let one arm hang.

## Voices for this film

**Chosen by the user:** narrator Titan, Dad "Miller" (dry, weary; `pCL8Ua4MoAGISUaDmw69`), Mum "Dot" (dry, sarcastic; `VWH2c3eNaWZMOIq4VMUS`). The user rejected the first British pair. Record all a person's lines in one take, then put the times in the `CUE` table; shot lengths follow the voices by themselves.


## Animals, outdoors and long chases (`dog.py`, `yard.py`, `hall.py`, `second.py`, `seconds.py`)

- `Dog` has five poses: `stand` (also gallops with `run=phase`), `sit`, `sleep` (`br` 0..1 = how full of air he is), and a head with lids, jaw, tongue, hat, and `hold=` for something in the teeth.
- **Chase:** paint one very wide background (4200 px) through a long lens and slide the camera along it with the runner. Slight sideways blur on the background only.
- **Night:** same painting, colours pulled to dark blue (`_N`), people tinted less than the room, drop their normal floor shadow.
- **Behind somebody:** use `back=1` so the hood shows and the pocket, cords and tie do not.
- **Blending:** skia's `toarray` gives colours that are NOT multiplied by alpha. Use `rgb*A + bg*(1-A)`, or dust, breath and shadows glow.
- **Before a full render run `smoke.py`**: it draws every second frame of every shot without backgrounds in about 30 seconds and lists crashes. One picture per shot misses them.

## Making another clip quickly (`stage.py`, `sndkit.py`, `third.py`, `fourth.py`)

- A clip is one file: a `CUE_T` table of voice times, `PLT`/`CAMS_` for its room paintings, one small function per shot, and the `SH` list. `stage.py` does the rest: `- [shot.frame]` for a sheet, `smoke` for crashes, `run` to draw. Matching sound file uses `sndkit.py`.
- Plate endings: `_N` night, `_R` rain, `_W` snow (turns the green white). Same painting, four weathers.
- Fill every hole in walls with separate boxes and never let two faces share a plane: they render as black lines.
- When a person appears in a picture inside the picture, use a second `Pup` for them, or the first one's hands get drawn at the small size.
- **Colab package:** paint rooms here, zip pictures + voices + fonts + code, and let Colab draw only the people. No GPU needed (`nb.py`, `make.py`). Always run it once from a clean unzipped copy.
- Each clip got new people: teacher, headmaster, posh lady, pigeon, ten classmates. Keep doing that.

## Poses that have to make sense (from the user's first full-film notes)
- **Nobody is drawn standing and then rotated.** Lying down is the side-on body on its back: head by the cushions, one knee up with the foot flat, one arm over the edge (`lying`). Sitting uses `sit=`. A deckchair is solved from the grass up (`reclin`): hips in the sling, feet on the ground.
- **Held things are held.** A remote lies across the palm with the fingers closed over it (`remH`), a newspaper has a hand on each edge (`news`). Never a prop floating beside a fist.
- **If one person moves another, their hands stay joined** the whole way (`t5`: the grabbed hand is the pivot).
- **Things that go into something are clipped at its edge** (sock behind the drawer front, a boy through the gap in a car window) and then gone.
- **Do not cut from wide to close on the same beat with a new pose.** Keep the plate and push the camera in (`d2` into `d3`).
- **Crowds do not appear or vanish.** Show them arrive, show where they hide, show them come back.
- A throw is wind-up, whip, flash, then the object alone in slow motion, then it fills the screen.
- Snow on a mountain is a shelf that overhangs the real slope (`cornice` in town.py), never a row of balls.
