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

## Our hero (chosen by the user, final)
Clean bald white ball head, nothing on it: no hair, band, hat or extra marks (`hair5.py` style `bare`). Face exactly as in `hero_face.py`: sleepy grey eyes, nick in one eyebrow, small x scar on the cheek. Keep this head and face the same in every video.
His clothes change: the user picks new ones for each video. `wander` was only a stand-in.
Optional extras that were drawn but NOT chosen: bands and hats (`bareband`, `wband`, `wkasa` ...), and outfit + headwear + accent colour sets (env `AC=light,shade`).

### Showing the hero in new clothes, fully lit
`FIT=street AC=19C2B4,11607A POSE=stand YAW=24 MOOD=smirk python3 hero_wear.py 1200 1500 6 "[]" OUT 1 gate`, then `PORTRAIT=1 python3 key_paint.py OUT/gate.npz out.png gate`. Backdrops: gate (sunset), hall (window), face (teal). About 1 minute each. Always show the hero with this lighting, never the flat sheet look: the user asked for it to stay. The yellow bounce stripe under his chin was removed on purpose because it read as painted on.

Update: after choosing bald, the user asked for hair again, with no headband and no eye patch; the choice of hair is open. Lit close-ups: `CLOSE=1.24 HEAD=<style> FIT=shadow python3 hero_wear.py ...`. Shown: nightdown, mixdown, longwarrior, innerred, longwind, fringe, topknot, burst. Eye patches and blindfolds (epatch, estitch, emetal, eslant, bred, bwrap, beye, bglow) exist in `hair5.py` but were turned down before being shown.
