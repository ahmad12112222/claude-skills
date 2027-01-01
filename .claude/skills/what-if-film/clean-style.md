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
