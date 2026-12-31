# Thumbnails and upload text

From looking at 24 top "what if" thumbnails in the genre:
- **One big calm hero** on the left, about half the height is his head and shoulders. He is relaxed while something impossible happens beside him.
- **One threat or victim** on the right that explains the title in a second.
- **Text is 0 to 3 words**, on a real object (a glowing sign) or as two fat lines, white then yellow with a thick black outline.
- Saturated colours, dark cool background, white outline and glow round the hero.
- Check it at 168 px wide before sending. Keep the bottom right corner clear for the time stamp.
- `examples/loose/thumb.py` renders the hero separately and lays him over the scene. `pfp.py` makes the channel picture (no ring).

Upload text: put the search phrase first in the title (under 70 characters), repeat it in the first line of the description, chapters of 10 seconds or more starting at 0:00, tags under 500 characters. Check phrases against YouTube's own search suggestions.

## The preferred thumbnail finish (chosen by the channel owner's references)
Painted glossy cartoon: very thick outlines, hot orange rim light round every character, deep violet, magenta and teal night colours, huge calm Inky with the legends packed round him, scared people small at the edge, 2 words of chunky lettering.
Method: make reference sheets from our own renders (Inky, the cast), give them to an image model with a prompt asking for no text and an empty corner, then add the words with `examples/loose/lettering.py` (Lilita One font). Use only our own characters as references.
