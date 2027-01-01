---
name: what-if-film
description: Make a "What If You..." animated story film (Miko-like 3D toon stickman, anime look) entirely from code with Claude + Blender, no AI video generator. Use when the user says "make a what if video", "Miko style", "stickman animation", "animate this story in Blender", or wants a faceless animated YouTube story film planned, scripted, built or fixed.
---

# What-If film with Claude + Blender

**Story for a secret-identity film: read `secret-identity-formula.md`.**

**Look: read `clean-style.md` first. It replaces the people and lighting in every other style note.** Then `rich-style.md` for real-looking close-ups and rooms, and `puppet-style.md` for movement. The rich look is the newest: real-looking things, rooms with sunlight, gold edge light on the people, long arcs of movement.

**Look and movement: read `puppet-style.md` first.** It is the user's chosen style (flat 2D puppets over 3D rooms). Use `toon-3d-style.md` for rooms only. Everything about cel-shaded 3D people below is the old way.

Learned from: "I Spent Hundreds of Dollars Cracking Miko's Animation Style With Claude (Free Skill)" by The Ugly Version, https://www.youtube.com/watch?v=RLqEZrfC1AY (8:40, watched 2026-12-29).
Lines marked **(ours)** are additions, not from the video.

## When to use
A narrated "what if you..." story with one simple hero in a serious, cinematic world. Claude writes Python; Blender renders it. The creator used a normal PC with a 4 GB graphics card.

## What you need
- Blender, ffmpeg, and a free text-to-speech voice that runs locally (the video does not name its voice tool).
- Reference videos, for measuring only.
- Time: the creator's first full version took about a week, version 4 one more day. Full renders run overnight.
- **(ours)** Start from `examples/falling_shot.py`, a tested shot (toon shading, ink outlines, rig, cloth, clouds, city). It renders without a GPU: 96 frames at 1280x720 took about 4 minutes on 4 CPU cores in a cloud session. That is roughly 1 hour per finished minute, and more for busy scenes or 1080p. Cloud sessions are wiped, so render scene by scene and save each one, or render on the user's computer.

## Steps
Do them in order. Stop for the user's OK after 2, 3, 5, 6 and the frame sheet in 8.

1. **Study: measure, don't imitate.** "Make it look like X" fails. Get numbers: shot lengths, hero height in heads, outline thickness, where light touches the face. Use `scripts/measure_cuts.py` for cuts.
2. **Story: the user leads.** Interview them with 5 questions about their own life, one at a time (who would you protect? when did people laugh at you? what scares you?). Build the story from the answers. Plant a small odd detail early that pays off later. It must fit in one sentence that makes a friend say "wait, what?"
3. **Script.** Show it first, explain later. Open inside the action so the viewer has a question. Someone speaks in the first 30 seconds. Lines under 8 words. The hero is never gone for more than 30 seconds.
4. **Voice before pictures.** The voice decides how long each picture stays. Generate one whole paragraph at a time; sentence by sentence sounds robotic. Then get the start time of every word and time the shots to it.
5. **Hero sheet.** Front, side and back, plus hands. Compare beside the reference and correct with exact numbers. Expect about 3 versions. Give the hero original marks, clothes and name.
6. **Ugly version.** The whole film, start to finish, small and rough, with the real voice, and shot number + time printed on each frame. Fix the story and timing here: a mistake costs 10 minutes here and a whole night later. Never skip it.
7. **Movement.**
   - Falling: do not add movement, add air. Tilt the body, let wind pull the coat, send stones past. The hero does almost nothing; the world moves.
   - Punch: foot, then hip, then shoulder, hand last. If only the arm moves, he is waving.
   - Check with numbers: export hand positions and run `scripts/measure_motion.py`.
8. **Camera and light.** Every shot answers one question: Where are we? What's coming? Did it hit? How bad was it? No answer: cut it. Use one main light per scene that touches face, coat and dust, or the hero looks like a sticker.
   Then render ONE frame from every scene into one sheet, stop, and collect the user's notes. Only then render everything.

## Measured targets (from the video's reference)
| What | Value |
|---|---|
| Average shot | 1.7 s stated (see "Unverified") |
| Hero height | 3.5 heads |
| Head width / shoulder width | 0.76 |
| Outline thickness | 1/54 of the head |
| Hands | 5 fingers with knuckles, never mittens |

Look: round pale head, minimal face, dark outlines, flat toon shading; detailed serious backgrounds; the creator's film is mostly night blue with one warm accent colour and the moon as the light.

## How to give and ask for fixes
Never accept "make it better". Get three things: **the second, what is wrong, what it should be.** If the user is vague, show the frame and ask which part.
> Second 45: he looks like he is standing. He should be falling. Tilt his body and let the wind pull his coat.

All on-screen prompts, the hook breakdown and the mistakes list: [reference.md](reference.md)

**The look to use now:** `examples/loose/` (sculpted characters, loose movement, displaced sets, mirror-wet roads; read its README first).

**Full-length film structure and tools:** `examples/lie/` (read its README first).

**Earlier look:** `examples/hero_v4.py`, `cast_two.py`, `key_still.py` + `key_paint.py`.

**Always:** the hero is **Inky** (bald ball head, one hair bent by a heavy ink drop). Every script gets **new side characters** designed for it. Best starting point for action: `examples/intro_scene.py` + `intro_mix.py`.

**Read [script-writing.md](script-writing.md) before writing any script:** voice, pacing, structure, planted details. The user wants every script written this way.

**Read [world-building.md](world-building.md) before making any set:** every story gets its own new world. Do not reuse old sets by default.

**Read [miko-study.md](miko-study.md) before writing a story, a fight or a look:** measured style, questions, planted cues and action order from a full Miko film. Start new shots from `examples/snow_scene.py`, our closest match.

## Lessons from our own tests
- Measure the fist-to-face gap on the hit frame. A flash hid a 12 cm miss; the target is under 1 cm.
- Look at every frame around a hit and a landing. That showed a dodge with nothing to dodge and a cape flying through a face.
- Reset positions during a close-up, where the other fighter is off screen.
- In Blender, `matrix_world = m` silently drops shear, so flattened shadows stand up. Put the matrix in `matrix_parent_inverse` instead (see `place()`).
- Render test frames at 480x270 first; they take seconds.

## Common mistakes
- Asking for a look instead of numbers.
- Letting Claude invent the story.
- Hero missing for minutes during explanation (the creator's was gone for 6).
- Skipping the ugly version (the creator then had to re-render a whole film).
- Copying the character. Take the method, not the character, hair, clothes or name.

## Unverified / check before relying on
- **Shot length:** the cut times shown on screen average about 2.2 s (median 1.6 s), not 1.7 s. Measure your own reference.
- **Money:** "42 million views in 28 days" and "$21,000" are third-party estimates, as the creator says. Not a forecast.
- **Cost:** the title says "hundreds of dollars"; no breakdown is given.
- The video shows the workflow, not the Blender shader, rig or render settings. The example shot has our own; `examples/punch_shot.py` adds a two-character fight. `examples/hero.py` is the current hero (3 looks: A hair, B beanie, C hood); `hero_sheet.py W H SPP "[]" OUT THREADS LOOK` draws the design sheet and `hero_move.py W H SPP FRAMES OUT THREADS walk|run|jump LOOK` has tested walk, run and jump cycles (OUT = `bake` checks foot sliding and stretched limbs). Side characters are people, never ball heads: `cast.py` holds 11 of them as data (height, build, head shape, skin, painted face, hair, clothes), `facepaint.py` paints their skin, eyes and mouth shapes, and `cast_lineup.py W H SPP "[]" OUT THREADS NAME,NAME` draws them. Add a person by adding an entry to CAST; no two may share hair, outfit, skin or build. `talk_scene.py` drives lips from the word times ElevenLabs returns (needs girl.wav, man.wav, hero.wav; still uses the first two test people in `human.py`). The hero is black and white: `hero_bw.py` holds 6 options (Runner, Shadow, Ronin, Cracked One, Split, Kid) waiting for the user's pick. `smash_shot.py` is the reference for impacts, rubble and dust. Crowds and whole buildings collapsing are not built yet.
- The creator's own free skill (with prompts and `measure_motion.py`) is linked in the video's pinned comment. The user has a copy (password-protected zip). It is a guide plus a measuring script, with no character, shader or renderer. Do not republish it here; the scripts in this folder are our own.
