# The clean look (this is the one the user wants. Use it before any other style note)

The user said the earlier "rich" look did not look like TOI at all. Measured side by side, these were the differences. Style only: the people, places, jokes and stories are always ours.

| Theirs | What we had been doing wrong |
|---|---|
| Plain dark violet ovals for eyes, one small white dot and one tiny one | Big coloured anime eyes with strokes and three highlights |
| Flat pale face with one thin lilac crescent on the left edge | Heavy purple shadow, gold line round the edge, wrinkles, blush, a nose |
| Small simple mouth, brows that are short thick bars close to the eyes | Large mouths, tapered hairy brows |
| Flat strong colours, one wide pale streak on each sleeve | Airbrushed gradients and many fold lines |
| Fat sleeves in two outlined pieces, hoodie with hood, cords and pocket | Thin arms |
| Hands of fat separate fingers, usually clasped in front | Hands hanging or stiff |
| The same navy line everywhere, `1E0B5A` | Thin lines with a glow |
| Camera at an angle: a fence, road or wall runs away into the picture | Flat, head-on, symmetrical |
| People at three depths: somebody's shoulder in front, two in the middle, a crowd behind | Two people on an empty field |
| Smooth knobbly trees, houses filling the sky, long ground shadows, one warm tint over people and place together | Leafy trees, empty sky, people lit differently from the place |

- `examples/clean/toi.py` draws the people (`Toi`). `toif.py` has `Scene`, which puts them on the ground far to near with shadows and one tint. `toim.py` animates them, with `crowded()` for a looping crowd. `fete.py` is the sports field.
- Crowd people are about 1.3 to 1.8 m tall and placed with `proj()`. Mix hair, height and clothes. Never use the same person twice in one picture.
- Keep real-looking close-ups of objects. That part was right.

## Checked against TOI shot by shot (the thousand-years film)
The user wants a TOI frame open next to ours at every step: compare characters before animating, and each scene when it is finished. `examples/clean/thousand/toicmp.py ours.mp4` prints the numbers.

| | TOI | Aim |
|---|---|---|
| Seconds a shot | 1.5 to 1.8 when things are happening | same |
| Frames with something moving | 85 to 98% | 85% or more. Never hold a picture still, even for half a second |
| Biggest moves | whip pans, fast pushes | whips between shots, pushes of 30 to 50% |
| Loudness range | 2.5 LU | 2 to 3: level the voice line by line |
| Music | about 22 dB under the voice | the same |

- **Hands:** three fat fingers and a thumb. **Forearm** a shade darker than the upper arm. **Eyes** round-ish; people with glasses get big eyes that fill the lens.
- **Narrator:** TOI's sits at about 212 Hz with lively pitch and very steady volume. Asking the voice for "calm" drops it an octave, which is wrong. Ask for bright, friendly and quick, then level it. `cut.py` trims each line, lifts it if it sank, and levels it. Use a stock library voice that is similar; never clone him.
- Sets that worked: one strong wall colour, dark wood below, a gold line between, a waxed floor with sun on it, and a clear reason for the light.

## The turning puppet: use `examples/clean/thousand/rig.py` for everybody
The first version of the thousand-years opening got "doesn't look right". Lined up frame by frame with TOI, this was why, and the fix for each:

| What was wrong | What to do |
|---|---|
| The face slid about on a flat disc | The head is a ball. Every feature has a longitude and latitude, so `hy` turns it: 0 front, 60 side, 180 back. Hair is everything above a hairline on that ball |
| Ball on a thin body | Body with arms is 2.5 head-radii wide, sleeves 0.7, hem at 36% of the height, short legs, big shoes and fists |
| A crowd of statues facing us | `busy_()` and `toward()`: chatting, phones, folded arms, backs turned, pointing. Twelve drawings a second, never fewer |
| People looked at things with their eyes only | Turn the head first (`hy`), then the body (`by`), and the eyes a little |
| Brown, grubby skin, dark room | Tint people by 5% at most indoors by day. Light rooms until hardly anything is near black |
| Lines too thin on small people | Line width grows with the square root of size, as his does |

Before animating, pose our people exactly like one of TOI's frames and stack the two pictures. If you can tell which is the cheaper one, it isn't ready.

## The school scene: what matching him took
- **Grade last, against his numbers.** Ours came out brighter, yellower and stronger than his (light .72 against .64, colour .50 against .35). `grade.sh` in the notes: pull the middle down, cool it slightly, saturation .86. Measure with `toicmp.py` before and after.
- **Sets** share one kit, `skul.py`: glazed tiles, checked floor, beams, coats, a street of houses outside every window. Build the wall behind the camera too, hidden except when it is looked at.
- **People behind a counter:** draw them, then put the counter back over their legs from the painting (`front()`).
- **Signs, hands, coins, forms** are drawn live in ink, never modelled. A handprint in stone is a drawn hand with a shadow inside its top edge.
- **Hands beside a talking mouth** stay below the chin and out to the side, or the sleeve covers the face.

## Voices without credits
`kokoro-onnx` (free, runs here) speaks any part. The narrator is a blend, half `am_santa` and half `am_fenrir`, lifted 1.4 semitones: pitch 170, bounce 4.3, steady to 2.7 dB, next to TOI's 195, 4.2, 2.9. Measure with `vm.py`.
- It swallows a soft consonant at the very start of a line: start lines on a vowel or a clear word, never on F, B or H.
- Keep it under 1.34 times speed, and give the line room in the shot instead. Check every line with a speech recogniser.

## Narrator: what the user rejected, and why
- Every `kokoro` voice was called robotic. So were the first `qwen-tts` ones after I closed the gaps, squashed the volume and sped them up to match his numbers. Matching pitch and pace is not the same as sounding human.
- I cannot hear. Never recommend a voice from its description or its numbers. Send it next to the reference and let the user judge.
- Keep the breaths and the uneven volume. Record a whole paragraph in one take, written the way people talk, and change nothing but the overall level.
- Cap `max_new_tokens` (390 is about 30 seconds) or one runaway take holds up the batch.

**The chosen narrator is ElevenLabs "Donovan"** (`SPjFFicitCCHoYP0GJKT`), direction `[excited, playful, bright high voice, fast]`, untouched apart from volume. Fit the picture to him: `donA.py` lengthens shots, lets action run at 90% speed or more, and only follows him exactly where the cuts land on words. `donAs.py` mixes him about 4 dB further in front of the music, with a clean limiter and no squashing. Lines still to record are in `examples/clean/thousand/narrator_to_record.md`.

## Making a long film: the director (examples/clean/thousand/film)
- A scene is a list of **beats**: a spoken line and the shots that cover it. Shot lengths come from the voice files, so new voices re-time the whole film, mouths included. Draw with temporary voices, swap the real ones in later, run again.
- Look at **one still of every shot** (`st.sh sNN`) before drawing a single frame of video. Most faults show there: a hand over an eye, a caption on a face, a prop floating beside a mouth, a crowd standing on a bench.
- Draw order is what makes things real: the train goes behind the boy, the counter in front of the cook, the old outline of a door under the door.
- Anything seen *through* something (a hole, a window) must look away from where the camera is. The view out of the hollow tree must not show the hollow tree.
- People who talk must swing: head turn, dip, lean and hands all ride on how loud the line is. Held props and hands that hold them move together or not at all.
- Every sound is a name in the shot list; `mixs.py` turns names into sounds and the scene's moods into music. Music stops dead for a joke.
