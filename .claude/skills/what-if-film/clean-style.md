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
- **Still missing:** proper side-on heads. TOI turns people fully sideways; ours only reach three-quarters.
- Sets that worked: one strong wall colour, dark wood below, a gold line between, a waxed floor with sun on it, and a clear reason for the light.
