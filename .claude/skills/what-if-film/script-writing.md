# How to write an Inky script

From reading two full Miko scripts ("100x Gravity" and "1,000 Pound Weights", machine transcripts). Learn the method. Never reuse their plots, characters, names or lines.

## Measured
| | Gravity | Weights |
|---|---|---|
| Length | 18:54 | 14:52 |
| Spoken words (narrator + characters) | 3,196 | 2,520 |
| Words a minute | 169 | 170 |
| Typical sentence | 8 words | 8 words |
| Sentences of 5 words or fewer | 34% | 30% |
| Sentences over 15 words | 9% | 15% |
| "you / your" | 1 word in 17 | 1 word in 17 |

Plan about 170 words a minute: 60 s = 170, 10 min = 1,700, 15 min = 2,550. The densest minutes are training and world-building (about 200 to 215); the thinnest are the biggest visual moments (about 110 to 135), where the picture talks.

## Voice
- Second person, present tense. The viewer IS the hero. Past tense only for backstory.
- One fact per sentence, plain words, concrete nouns and exact numbers. No "suddenly", no naming feelings.
- Rhythm: two or three plain sentences, then a very short one that turns it.
- Understate. The bigger the event, the calmer the line. Humour is dry and comes from that calm.
- Hide the meaning in an object or a body: hands in pockets, a shoe sliding, an orange rolling. Let the viewer work it out.
- Few questions (9 and 4 in a whole film). Curiosity comes from a fact that does not fit, left unexplained.
- Characters speak little, one or two lines. Villains talk more than the hero. The hero's lines answer something said earlier.

## Structure (share of running time)
1. **Cold open, 0 to 5%.** A threat in progress, then the fact that does not fit. Escalate. Close on a line that flips who is in danger, or one line of motive.
2. **Drop back, 3 to 25%.** Hero at the bottom. The world's one rule, the injury done to him, what he lost, who was kind to him. The villains are loved in public and cruel in private.
3. **Training, 10 to 50%.** Years in a few images: same action at age 10, 13, 17. Small wins that are hidden. A mentor or friend, and a loss that was partly the hero's fault or the cost of his secret.
4. **First proof, 25 to 60%.** The first villain falls, or the impossible object breaks. The subscribe line sits right after a peak or a low point: one short joke in the film's own theme.
5. **Villains one at a time, 45 to 75%.** Each has one gift, and each is beaten by the weakness inside that gift, in a different place, with a different method. Never the same fight twice.
6. **Catch up with the cold open, about 65 to 75%.** Replay it in a few words, now that we know what it means, and go past it.
7. **Last fight, 75 to 90%.** The hero really struggles. He wins by an idea explained earlier, not by more power.
8. **Payoff, last 10%.** The hero repeats the villain's own words back. The revenge fits the crime: take what the villain values most, not only a life. End on one hard short line, then stop. No recap.

## Devices to use every time
- **Plant and return.** At least six small things shown early that come back changed: a phrase, a tap, an object, a rule. List them in a table (planted at / returns at / new meaning) before writing.
- **The rule with a loophole.** State the power's rule early. Later show what the rule never said.
- **Hide it in plain sight.** The hero seems to lose or do nothing; after the win, one sentence shows it was the plan and points to clues we already saw.
- **Real fact beside the impossible.** Real figure first, then the hero's: "A grown man faints at 5 G. You live at 100." About one a minute, never two in a row, always just before or during the action it explains. **Check every fact with a source before recording.** The films' own figures were not checked by us.
- **Cruel echo.** A villain's casual line in act one becomes the last thing they hear.
- **Cut on the word.** End a paragraph on the word that starts the next picture.
- **Leave silence** after an impact, a death and the last line.

## Order of work
1. One-line idea: what if [ordinary body or thing] + [extreme condition] + [long time]?
2. The rule, its loophole, the real science next to it.
3. Who hurt him, who was kind, what the villain values most, the final sentence.
4. New side characters made for this script: gift, weakness inside the gift, public face, private cruelty.
5. Plant and return table.
6. Cold open, then the rest. Read it aloud at 170 words a minute and cut every sentence that explains what the picture shows.
7. Check: word count, sentences of five words or fewer at least 30%, no scene without either a new question or an answer, nothing borrowed from Miko's films.

## Sample cold open (ours, a draft the user has not approved)
Idea: every hit Inky takes is stored in the drop on his head.

> The strongest machine ever built is about to punch a hole through you.
> You haven't even looked up.
> It hits you with four tons of steel. The roof behind you is gone.
> Your feet are where you left them.
> It hits you again. A building this time.
> Nothing.
> The drop of ink on your head gets a little bigger.
> Nobody notices. They're cheering for the machine.
> Ten years ago, that drop was the size of a pinhead.
> Every punch you have ever taken is still inside it.
> And tonight, it's full.

## Before any new film: show these first (user's rule)
1. The characters, together, named. 2. How the story flows, in bullet points. 3. A few lit still frames of key moments, made in under 10 minutes. No video until the user says yes. Code: `examples/look_frames.py` (`python3 look_frames.py 1920 1080 4 SHOT OUT 1`, shots cast, fire, ice, sunset, lab, cry, white; all seven take about 3 minutes on 4 cores).

## Draft on the table: "What if your body adapted to everything that tried to kill you?" (not approved yet)
Rule: whatever nearly kills Inky can never hurt him again. Cost: his body removes the feeling too (warmth, taste, pain). The drop changes colour with each adaptation. Loophole: grief nearly kills him, so his body starts removing his love for his young cousin. Villain Dr Hale wants the gift; he lets her have it, and her body removes every feeling she has. Hunters: Kiln (fire), Hush (poison).

## Study: "What If Your Body Adapted to Everything That Tried to Kill You" (18:50, IFNation)

A film the user sent as a model for the story, not the look. In our own words:

- **Shape:** tiny everyday danger (a food allergy at school) → fun → bigger → world famous → strangers try to kill him for views → friend and home lost → takes money for a deadly live show → stops feeling anything → the person he loves is hurt by *his* carelessness → an ordinary, human thing saves them, not the power → small quiet life.
- **The lead's power never solves the last problem.** What does is an object planted in the first minute and glimpsed four or five times.
- **The turn is quiet:** he notices he cannot tell if his mum's hands are warm. After that every fun habit from the first half (jumping off the roof, not reading labels) comes back as something that hurts someone else.
- **Rhythm trick:** pain arrives in one short sentence and leaves in an even shorter one. He varies it about ten times, then breaks it at the climax.
- **Real facts** sit next to the impossible ones (smoke, lightning heat, the death zone).
- Speech is about 160 words a minute, sentences average 8 words, pictures change every 2 to 4 seconds, and most gags get a three-shot build: setup, hit, reaction.
- Ends by asking the viewer whether they would want it.

### Our short version (test film, 1:44, 41 shots)

Same shape, our own events. Dodgeball cracks Inky's head and it heals → chilli → falls through lake ice and breathes water → cousin Sami: "Too easy! Can I do it too?" → live-stream fame → Kiln's fire, lightning → Dr Hale spots the price: heat, cold, then fear are gone → Sami hugs him and he feels nothing → Sami copies him and walks on the ice → Inky pulls him out and is terrified for the first time; his body tries to delete that too and he refuses → "Too easy" → last line: "Your body can forget every pain in the world. You're keeping this one."

Code: `film_scene.py` (engine; args W H SPP SHOT OUT THREADS), `filmacts.py` (acting for each shot), `filmshots.py` (shot list cut to the voice), `film_post.py` (in-between camera frames, impact frame, live overlay, words), `film_sound.py` (effects, score, voice). Draws 12 pictures a second and slides the camera on the frames between.

## Rules the user set (hits film)
- Facts are never shown on a screen or counter: a white chalk drawing forms from dust in the air beside Inky (`chalk()` in `schoolframes.py`).
- Power is shown on his body: hits turn to ink and run down into him, and he gets stronger (`stage=1..4`). The drop on his head never changes size.
- Long stories travel: many different places, not one set. Busy backgrounds with lots of different people.
- Sets added: `h_wide h_lock h_low` hallway, `h_gym`, `y_site`, `n_aren`, `y_mount` avalanche, `n_mark` night market, `n_train` freight yard, `h_flat`, `n_under` below the stadium, `d_roof`.
- Moving example: `punchfilm.py` (hallway punch, 10 short shots). Fast key poses with big wind-ups, every frame drawn, head reacts on the frame the fist lands, 2-frame impact, `Swap` changes a body in one pop (bubble bursts, arm gets bigger), `flow` runs the ink down the face.

## Secret-training stories (every silly chore is a lesson)
A shape that works for long comedy films: one chore for each year of childhood, one short scene a minute.
1. A tiny opening scene that hints why the hero was chosen, then never mentions it until the end.
2. Six or seven chores. Each has a rule, a failure, a time jump and a quiet success. The hero never sees the point.
3. School: the skills show by accident. A friend writes them down and works it out.
4. The reveal takes one word, then a hidden room.
5. A test the hero fails.
6. Real danger that needs every chore again, in order, using the same words as before.
7. The teacher gives up their secret to save the day.
8. A quiet talk that answers the opening scene, then the first easy win, then one last surprise.
Build our own chores, people and jokes on this shape. Never reuse another film's scenes. `examples/action/nana.py` draws a full set of 21 scenes.

## Simple look for family stories (the user's preference)
- Everyone shares five plain body builds (`examples/action/simple.py`): normal shoulders, arms hanging straight, few creases.
- Every person gets their own skin, hair, hair colour, eye shape, eye colour, nose and face width. Never use one person in two roles.
- Outlines are clean and even. No hatching or cracks: keep those for fights.
- No two houses in a street share a shape. `home()` in `examples/action/dad21.py` has eight.
