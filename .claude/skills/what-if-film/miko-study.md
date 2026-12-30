# Miko study: "What If You Simulated 100 YEARS of Training in 1 Day"

Watched in full (15:03, 1080p, Portuguese dub, machine-translated to English, 2026-12-29). Quotes are paraphrases of that translation. Learn the method. Never reuse his hero (curl of hair, forehead marks, hospital gown), other characters, story, logo or footage.

## Measured
| What | Value |
|---|---|
| Shots | about 570; mean 1.6 s, median 1.3 s (automatic cut detection, so flashes may count as cuts) |
| Under 1 s / over 4 s | about 190 / about 20 |
| Longest | about 12 s (2:40, the maths explainer), then 8.6 s (14:54, the ending) |
| Cuts per minute | 28 to 48; most in minute 4 (giant fight), fewest in quiet talking parts |
| Character outline at 1080p | about 8-9 px in close-up, about 4 px in wide shots; background lines thinner |

## Art style
1. **One colour family per place.** Cold blue-grey for the ward, wine red for the hall, wheat gold for the field, navy at night. The viewer knows where they are from colour alone. One accent only.
2. **Two flat tones on characters**, one hard edge between them. Shadows are lavender or purple, never grey or black. Light comes from the side, so a big part of the face is in shade.
3. **Simple hero, serious world.** A plain round head among realistic people, detailed rooms and patchy painted floors.
4. **Blurred background in close-ups**, sharp in wide shots. This does more than extra detail.
5. **Air:** light shafts, haze, floating specks, breath, smoke in chunky two-tone puffs.
6. **Dark enemies get a thin pale edge line** so they read against dark sets.
7. **Scale:** tiny hero, huge space, camera low.
8. Marks of the past stay on the body (tears, eye bags, age).

## Questions: what keeps people watching
- **0:00 show the end first.** He walks through gunfire calmly, crying, aged 15. Questions: how can he do this, and why is he sad? The rule is given (100 years in 1 day), not the reason.
- **0:47 jump back** to the start and plant the big question in the first dialogue: *who sold you?* He does not know. It is asked again around 3:27 and answered in two steps, at 10:35 (nobody did) and 11:08 (his father).
- Open a new question before closing the last: who survives, why the friend came back, who is watching, will he join him.
- **A counter gives constant tension:** stars in the sky = people left (712, then 166, 4, 2 and finally 1), plus a clock comparing inside and outside time.
- **Ends on a question to the viewer:** how long would you have lasted?

## Cues: planted early, paid off later
| Planted | Paid off |
|---|---|
| 3:07 each friend teaches one thing: read the hands, let a charging bull pass, know where everyone is with eyes closed | All three beat the father at 13:10-13:45 |
| 4:33 giant plants its left foot before each blow | Same tell, same win against the steel version at 9:36 |
| 2:10 snow never rises above the grass | 9:18 the gas behaves the same way, so he climbs |
| 0:54 a jacket given to a stranger | 14:37 he covers that friend's feet |
| 2:06 a friend comes back for you | 10:49 the real reason is guilt; 14:28 nobody comes back for the father |

Rules: show the cue as a normal moment, with no explanation. Repeat it once. At the pay-off, flash the old image or tag ("YEAR 8" with a box around the clue) for under a second. Every lesson must be used.

## Action
1. **The hero stays calm and small; the enemy does the moving.** Eyes closed, a breath, one step, one touch. Power shows in what happens to the enemy and the room.
2. **Beat order:** wide (size) > the tell in close-up > memory flash > calm face > very quick move > wide result > dust wall > calm face again.
3. The hit itself is short. The time goes into waiting before and damage after.
4. A fight is a puzzle with one solution the viewer could have guessed.
5. **First attempts fail** (12:40: it works but does nothing), so he must use what his friends taught him.
6. Change the angle each time: low, straight down, through legs, reflection in an eye.
7. The fight ends in feeling, not celebration.

## Destruction (4:42-4:49 stone titan, 9:53-9:59 steel titan)

- **Order:** contact > 2 frames (at 24 fps) of pure black and white; the user found 4 too long (world black with white edges, hero white) > shatter > dust fills one side > dust shrinks away > hero has not moved.
- **Dust:** hundreds of overlapping lumpy balls, never smoke. Flat mid tone, thin bright crescent on top, darker crescent underneath, thin outline in a darker shade of the dust colour (not black). They grow in about 6 frames and end by shrinking to small balls, not by fading.
- **Rock:** irregular chunks with flat faces, 3 to 4 flat tones by angle, a thin ink line on every edge and a thicker one outside. Floor slabs: pale top, near-black sides.
- **Sparks:** pale teardrops with the thin end pointing back to the hit, gone in 6 to 13 frames. Tiny pale triangles hang in the air for longer.
- **Collapse travels:** pieces give way one after another along the limb, about 2 frames apart.
- **(ours)** `examples/smash_shot.py` does all of this; `examples/smash_sound.py` makes its sound. Keep dust and slabs from covering the hero. 1080p at 14 samples takes about 5 s a frame on 4 cores.

## Pacing
Fast line, short silence, consequence. Real facts (brain power, hours of practice, reaction time) make the fantasy believable. Dialogue lines are 3-6 words. Cut to the bored staff outside for contrast and dark humour. After a big fight, give a quiet scene.

## Our recipe in this style
`examples/snow_scene.py` (render) + `examples/snow_comp.py` (look) + `examples/snow_sound.py`: 9 s, 7 shots, own characters. Characters and background are rendered as two layers, then blur, light shafts, snow, glow, vignette and text are added in 2D. That is fast and avoids noisy 3D blur.


## Hero face, outline and light (what the user asked for: "full and outlined", "not bland")
- **Hero:** white ball head, one even bold outline round head AND body, full limbs, clean flat clothes with no tiny lines. `examples/hero_v3.py` (six hairstyles).
- **Face is drawn, not modelled:** `examples/hero_face.py` paints 14 expressions as ink and maps them onto the ball. Resting face = heavy upper lid, thin line under the eye, tiny flat mouth. Smile = plain tall black ovals, no lids. Shock = white eye, small pupil, raised brows. Anger/sadness come from the lid slant and brows. Keep the fringe clear of raised brows.
- **Light:** (1) flat colour, (2) one hard key light with REAL cast shadows, tinted violet, never grey, (3) a large shadow shape across part of the head and body, (4) warm edge light from the windows, (5) soft-focus background, light beams, glow, dust, dark corners. `examples/lit_still.py` renders the layers and `examples/light_grade.py` mixes them. Render each lamp on its own, or the shadows come out speckled.

## Third film studied: "Secretly trained on an alien ship" (30:31, English)
- **Structure:** opens on the final fight ("nobody has ever laid a hand on this city until you"), then goes back ten years. About 1,150 cuts in 30 min, roughly one every 1.6 s. Numbers on screen count down. One small object (a bracelet) keeps returning and carries the ending, which stops on a cliff-hanger asking for part 2.
- **Lines:** 4 to 9 words, plain facts said calmly ("Nobody is hurt."). A rule is explained early ("they decide what things weigh") and wins the fight later.
- **Colour:** deep indigo world plus ONE accent per place (orange sun, teal hall, gold window). The hero wears the only bright saturated colour, so he is found at once even when tiny.
- **Head light:** hard shadow over a third to a half of the ball, soft lavender band low down, thin warm bounce under the chin, thin glowing line just OUTSIDE the black outline.
- **Depth:** three layers in most shots: dark blurred thing near the lens (hat, shoulder, rock), sharp hero, soft hazy background. Lines on the floor lead to the subject. Tiny hero in a huge space.
- **Clothes tell the story:** torn hems, stitched repairs, one meaningful item, dark fold shapes, half the shirt in shade.
- **(ours)** `examples/hero_v4.py`: bare ball head with ONE baby hair (8 kinds; ours, never his spiral), 6 outfits, 10 poses, 25 expressions. `python3 hero_v4.py 64 420 6 "[]" OUT 1 hair|fit|pose|face ITEMS [hair] [fit]`.
- **(ours)** `examples/cast_two.py`: 8 more characters and `stance()` so nobody stands like a dummy. `examples/key_still.py W H SPP "[]" OUT THREADS gate|face|hall`, then `key_paint.py OUT/x.npz x.png x`: finished lit stills.
- **Traps:** never tint the drawn face with bounce light (it washes the mouth out); light the head from its position, not mesh normals, or the shadow edge kinks; keep fold shapes off bare skin.
- **The one hair must be ours** (user: "original, similar to the one hair but different"). `hero_v4.py` hair names: ember (a candle flame; env BURN=.34 to 2.3 sets its size, so it shows his mood), thread, brush, drop, pulse, snap, moon, esse. Avoid spirals and knots: too close to Miko's.
- **Full hairstyles (user: "unique, forget about Miko"):** `examples/hair5.py`, used through `hero_v4.py`: tide, eclipse, crown, comet, split, storm, fin, feather; then real haircuts: burst, locs, topknot, fringe, braids, curls, mane, undercut; then never-seen ideas: ink, galaxy, smoke, kintsugi, halo, shards, duality, wings; then normal cuts with one signature detail (what the user asked for last): whitelock, sidebraid, lowtail, halfup, sweepover, windswept, innerred, rattail; long versions: longstraight, longshag, longwarrior, longside, longwave, longbraids, longpony, longwind (frame with env ZOOM=1.62 OFF=-.045); ink drop family: inkarch, inkpair, inkred, inkfall (one hair), inkshort, inklong, inkgold, inkmix (drips); tall or soft white anime hair: snowup, snowdown, nightup, nightdown, redup, mixdown (set s.inked=1 for pale hair so its ink line shows); no hair: bare, barecrack, bareband, barebrush, barepatch, baretear (war paint). Rule: one clear idea per style that reads as a black silhouette from the front, plus one accent colour. env YAW turns the head in `hair` mode.

## Our hero (chosen by the user, final): INKY
Name: **Inky**. White ball head, bald except for the **Heavy Drop**: one long hair bent over sideways by a big black ink drop with a small shine (`hair5.py` style `inkarch`). No band, hat, patch or other marks. Face as in `hero_face.py`: sleepy grey eyes, nick in one eyebrow, small x scar on the cheek. Same head and face in every video.
- Keep the arc wide and the drop hanging clear of the head on the side he faces. `swing()` in `examples/intro_scene.py` turns the hair to the camera, widens it and makes it lag and sway. Seen end-on it closes into a loop, which looks like Miko's curl: never leave it like that.
- The drop acts: it swings after a hit, trembles when he is scared, falls when he is sad.
- The user likes the current shadows, lighting and outlines: keep them.

His clothes change: the user picks new ones for each video. `wander` is only a stand-in.

## Side characters: new ones for every script (user's rule)
Design new side characters each time to suit that script: job, size, colours, clothes, one odd feature that matters to the story. Do not reuse the old cast unless the user asks for someone back. Build on the `cast.py` / `cast_two.py` system, then add parts made for the role. Example: `hammer()` in `intro_scene.py`, a demolition robot whose oversized fist is the thing that breaks. Never copy Miko's cast (caped halo hero and so on).

### Showing the hero in new clothes, fully lit
`FIT=street AC=19C2B4,11607A POSE=stand YAW=24 MOOD=smirk python3 hero_wear.py 1200 1500 6 "[]" OUT 1 gate`, then `PORTRAIT=1 python3 key_paint.py OUT/gate.npz out.png gate`. Backdrops: gate (sunset), hall (window), face (teal). About 1 minute each. Always show the hero with this lighting, never the flat sheet look: the user asked for it to stay. The yellow bounce stripe under his chin was removed on purpose because it read as painted on.

## Cold open, timing, camera, particles (from "100x Gravity" and "1,000 Pound Weights")
Measured from the two films the user sent (30 fps). Gravity 18:54, 742 shots, mean 1.5 s, median 1.1 s; almost half are under 1 s. Weights 14:52, 536 shots, mean 1.7 s, median 1.2 s. The first minute and the last fight cut fastest (65 to 69 cuts a minute), quiet teaching scenes slowest (about 21 to 28). A few holds go past 4 s.

**The opening the user loves (gravity, 0:00 to 1:00)**
1. First line is a threat happening now, in "you" form, already mid-fight. No greeting, no backstory.
2. Second line is the puzzle: you have not even reacted. The attacks grow (punch, dragged through glass, thrown, beam, statue) and the hero stays bored.
3. Then one line of reason, then a picture of the world that has it backwards (they cheer the villain), then the villain is the one who runs.
4. The attacks from the opening are repeated in one quick list near the end, when we know what they mean.

**One hit, beat by beat**
- The attacker flies past camera; background smears along the direction of travel, the figure stays sharp.
- Cut to a tiny calm hero in a big space. The attacker enters only in the last few frames.
- **Impact frame: 1 frame** at 30 fps. Navy with cream spikes spreading flat along the floor, thin spikes standing up, chips in the air, attacker black, hero cream. For glass it is inverted (cream with navy spikes). We use 2 frames at 24 fps.
- Extreme close-up of fist on body, about 0.3 to 0.5 s, thin white ring opening, short ticks.
- Wide: the damage is BEHIND the hero, never on him. Then feet that have not moved, calm face, slow push-in on the attacker whose smile goes.

**Camera:** orbit during flight; 10 to 20 degree tilt in action, level when calm; slow push-in on faces; shake dies in about a quarter second; every wide shot drifts a little.
**Particles:** two-tone rounded dust with purple shade that bursts in about 6 frames then slows almost to a stop; slabs tilt up and stay up; thin ring races ahead of the dust; paper-like chips; warm sparks; rain streaks as a constant.
**Colour:** one family per place, night navy and teal with warm windows, one accent colour owned by the enemy.
**Info on screen:** chalk drawings over the picture for facts, simple gauges and countdowns, LIVE news frame. Not built by us yet.

**Our version:** `examples/intro_scene.py` (scene and shots), `intro_mix.py` (paint: key, violet shadows, moving-background blur, trails, rings, rain, impact frame), `intro_timing.py` (cuts, set from the voice), `intro_sound.py`, `smash_parts.py` (rocks, slabs, dust). Run a tiny pass first, then `PAINT=pngdir python3 intro_scene.py 1920 1080 4 "range(0,396,4)" TMP 1` in 4 parallel parts; it skips frames already done. About 20 to 50 s a frame per core at 1080p. Characters must stay near the origin (move the city instead) or shadows get speckled. Make the voice first and cut to its word times.

**Fixed after the user's review, keep it this way**
- No dots or dirt on metal: one real sun for the shadow pass, facing light worked out in its own emission-only pass, `texture` switched off for robots.
- Never repeat a shot to fill time. Never send a clip with missing shots.
- Carry the attacker through the cut: he is a small light in the sky of the next shot and grows until he hits.
- Nothing cut off at the top: check hair, feet and head at the first and last frame of every shot.
- The user asks before renders: show stills first, and render a video only when asked.

## Human side characters: the head rules (user rejected the first cast as "rectangular and very long")
Use `examples/people.py` (`Person(name, WHO)`), not the old heads in cast.py. Head width about 0.68 of its height, widest above the ears, narrowing through a jaw corner to a chin; the jaw line climbs from chin to ear. Flat clean skin with no grain, one hard shadow across the face, crisp lids, one ink line down the shaded side of the nose. Hair is thick tapered locks with a few shine marks, never a cap or strings. Clothes need cut and objects (lapels, badge, vials). Close-ups: `look_frames.py` shots p_KILN, p_HALE, p_SAMI, p_HUSH. The user liked these ("really good"). Spare character made on request, not tied to a story: Zeph the storm chaser (shots p_ZEPH close-up, f_ZEPH full body).

## Buildings (the user: "bland with the same colours and shades")

Never use plain boxes with random lit squares. `examples/buildings.py` has nine kinds: brick, glass, deco, concrete, flats with balconies, dark office slab, round tower, mansard, slanted crown. Rules:
- Neighbours differ in wall colour, height, window shape and roof outline. Mix warm walls (brick, stone, terracotta) with cool glass.
- Every roof ends in something: crown, tank, hut, mast, sign, garden.
- Windows show life: curtains, blinds, lamps, people. Whole windows only, never cut at a corner.
- One side lit, one side in shade; ink lines on the edges; thin haze so far buildings fade without turning everything blue (`haze` .36-.40).
- Time of day by env `CITYTIME=night|sunset|day` (day not looked at yet). `OLDCITY=1` gives the old city for comparison.
- Preview shots in `look_frames.py`: `c_roof`, `c_air`, `c_dusk` (needs `CITYTIME=sunset`). No floating specks in city views (`specks=0`).

## School set (`examples/school.py`, people in `examples/peers.py`)

Shots in `look_frames.py`: `sc_front` (Kingswell High), `sc_gym`, `sc_canteen`, `sc_cast` / `sc_castg` (line-up, PE kit), `sc_h0` / `sc_h1` (faces). Pupils Milo, Ayo, Lei, Dev, Noor, Tank, Ines, Theo (add `_g` for PE kit), Coach Bea, Mr Pott the cook.
- Hair comes from `style=` in the cast entry: crop, puffs, bob, quiff, hijab, buzz, pony, locs, cap, chef. Use these for new people, but change colours, face and build.
- Children: bigger head for the body (`hs` x1.25), shorter lower face, wider cheeks, small nose, soft eye sockets.
- Rooms: two wall colours, patterned floor, windows with a view, things people use (scoreboard, bunting, menu, trays with real food), sun patches, and a small story in every frame.

## Why the hero looks bright and shiny

His white is a pale lilac grey (about DEDBEB), not pure white. The shine comes from: a bright rim just inside the ink line on the lit side, a second lighter shadow tone hugging the far edge, a glow line outside the outline, a glossy tube highlight on the hair, and darker saturated scenery behind. `ink_shine.py` adds this to Inky (levels 1 clean glow, 2 glossy, 3 full shine) from the extra `x` pass in `film_scene.py` (run it with KEEP=1). White light only: the user disliked a yellow bounce, and dislikes stray dots.

**Decided:** level 2, Glossy, is Inky's permanent finish in every film. It is on by default in `film_scene.py`; `SHINE=3` is only for moments when he uses his power, `SHINE=0` turns it off.

## Movement (the user: "stale, slow and boring")

Measured: Miko's openings move about twice as much as our first film, in bursts. Never drift from pose to pose at one speed.
- Pose to pose with a snap: wind up, hit the new pose in .10-.20 s, overshoot a little, settle, hold. `examples/move.py` has `poses`, `snap`, `ps`, `react`, `hop`, `alive`; `examples/filmacts2.py` shows them in use.
- Everybody in a crowd reacts, at different moments, in different ways. Nobody stands still while something happens.
- The camera whips to follow and punches in on faces. Fast shots are drawn 24 times a second.
- The cousin's line is now "Too easy" (it was "Sahn"). A joke first, the last line later.

## Falling through a moonlit sky (`examples/jump/`)

A 39 second film, 1920x1080, 30 pictures a second. Only Inky, his boots and the plane are 3D; sky, moon, clouds, city, dust and light are painted in numpy, so a finished picture takes seconds.
- `sky.py` moon with ring, puffy clouds, blur, bloom. `sprites.py` makes each cloud once into `spr/`. `city.py` ruined streets seen from any camera. `light.py` moonlight on a cut-out: hard bright edge on the moon side.
- `fig.py W H SPP SHOT OUT THREADS frames` Inky (calm, tiny, back, wide, fist, land). `boots.py` walk, hold, launch, ramp. `plane.py` top, under, rear. `film.py` puts every shot together, `sound.py` makes the sound.
- Look: one deep blue palette, orange only from the plane, red only on his scarf. Something passes close to the camera in every fast shot. Blur the world, never his face: draw him after the speed blur.
- Shot order: up through the clouds, plane on the moon, boots, jump, tiny figure on the moon, over the shoulder, from far above, plane leaving, quiet close fall, city, fists, landing, blast from above, standing in the dust.
- Check that his hair does not touch the top of the cut-out before the long render.

## Training moves (`examples/train/`)

A 28 second gym film of whole-body moves: scarf off, star jumps and a tuck jump, sit-ups, push-ups, a ball in one hand and a weight in the other, multitasking on one leg, one-handed push-ups, sunglasses on and off.
- `train.py W H SPP SHOT OUT THREADS "frames|all"` draws Inky as cut-outs. `CAMS=1` writes each camera to `pl/`, `plate.py SHOT W H THREADS` draws the empty gym once per camera, `comp.py` joins them, `sound.py` then `cut.py CC OUT.mp4` finish it.
- `plank()`, `situp()`, `loc()` give floor poses. `Bell`, `Ball`, `Shades` are props that follow the hands; `Shades` also sits on his face.
- Floor shadows: move the corners of the mesh yourself (`shadow()`). Giving an object a sheared matrix silently loses the shear, and the shadow then flickers and does not match the body.

## Lessons from the jump and training films

- In the air he changes pose about every second: tumble, reach, kick, then straighten. One held pose looks like floating.
- Look at the first, middle and last picture of every move before a long render: head, hair and feet inside the picture.
- Compare two pictures with the same pose: anything that differs (shadow, cloth, light) will flicker.
- Check what is in front of what in the first test pictures. Check that every spoken line can be heard over the effects.
- Too much blur turns the background to mud. Keep one clear thing to look at.

## Live 3D city (best quality so far, use for every action scene)
`citygeo.py` builds the block once, `city3.py` draws it live per frame: any lens position, sharp ink lines, true planar mirror in the wet road, about 0.2 s a frame. Painted plates (`setb.py` + `cam3.Set3`) go blurry when the camera leaves the spot they were painted from, so keep those for near-still talking shots.
User's wishes: sharp, bright, colourful; reflections only where a floor is wet or polished; no news broadcasts and no Brock reaction shots during the fight; hero and bully face each other when they talk. Smoke stays low on the ground and never covers the hero. Hero draws at up to 2x size in the air so he still reads.
