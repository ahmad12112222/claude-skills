# Reference: prompts, hook and evidence

Prompts are quoted from the video's screen. Times are approximate.

| Step | Time | Prompt |
|---|---|---|
| Study | 2:42 | Watch these videos frame by frame. Don't tell me what you think. Measure it. 1. How long is every shot? 2. How tall is the hero, counted in heads? 3. Where does the light touch the face? |
| Story | 3:34 | Before we write anything, interview me. 5 questions about my own life, one at a time. Then build the story from MY answers. If an idea sounds like something you have seen before, push me to go stranger. |
| Script | 4:20 | Write the script. Rules: - show it first, explain it later - someone speaks in the first 30 seconds - lines under 8 words |
| Script fix | 4:31 | New rule: the hero is never gone for more than 30 seconds. Check every scene. |
| Voice | 4:50 | Make the voice-over with a free local text-to-speech model. Record it in long takes, one whole paragraph at a time. Then give me the start time of every word. |
| Hero | 5:12 | The head is too big. I want him 3.5 heads tall. The hands need 5 fingers with knuckles. Show me front, side and back again. |
| Fall | 6:20 | He looks like he is standing. Do not add more movement. Add air: tilt the body, let the wind pull the coat, and make stones fly past him. |
| Motion check | 6:45 | Measure the speed of the hand in every single frame. List every place where it suddenly jumps. |
| Frame sheet | 7:26 | Render ONE frame from every scene and show me all of them in one image. Then stop and wait. |
| Fix | 7:47 | Second 45: he looks like he is standing. He should be falling. Tilt his body and let the wind pull his coat. |

The interview questions shown: Who would you protect, no matter what it costs? When did people laugh at you? What are you scared of? (Only 3 of the 5 are given.)

No prompt was seen for the ugly version. Ours: "Build the whole film start to finish at low resolution with grey stand-ins and the real voice. Print shot number and time on every frame."

## Motion check example (6:49)
`hand.L: fastest 12.0 m/s, 2 jumps` / `frame 31 (1.25s): 2.4 to 12.0 m/s` / `frame 32 (1.29s): 12.0 to 0.0 m/s`
One frame at full speed between two slow ones is a pop: spread the acceleration over more frames.

## How the creator's film opens (0:00-0:50)
1. Second-person line that drops you into danger: you just jumped out of a plane with no parachute.
2. Who you are, in one line: 18, never done this.
3. The place and its mystery: a city that died 31 years ago.
4. The threat: one of them is waiting for you.
5. The stakes: one fight decides who gets the planet.
6. Back to the body: falling at 200 km/h, breathing in and out.

Pictures alternate between huge scale (moon, plane, clouds, Earth) and close detail (boots on the ramp, the enemy's face).

Weak and strong openings compared (4:07): "Forty ships arrive over forty capitals" is information. "You just jumped out of a plane with no parachute" creates a question.

## Project layout seen on screen
`anim_s1.py`, `set_plane.py`, `hero.py`, `camera.py`, `render.py`, with folders for shots, voice and sets. Separate chats for the film, hero sheet, landing test and voice takes. The next film has 262 shots, rendered shot by shot.
