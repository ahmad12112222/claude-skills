# Flat people in a soft real world (Blender)

The look: flat cartoon people with thick navy outlines, standing in sets that are lit and textured like real, cosy 3D. The contrast is the style.

**People** (`examples/toon3d/kit.py`, class `Person`)
- White round head, about 38% of the height. Navy outline. One soft lilac shadow, no light from the room.
- Big half-lidded eyes, navy into violet. Tiny mouth, no nose. Hair, glasses and clothes tell people apart.
- Only a few drawn lines: pockets, two dashes at each elbow and knee.

**World** (`sets.py`)
- No outlines, except on things people use (car, door, telly).
- Every roof tile, brick, blade of grass and leaf is its own piece, with small colour changes.
- Rounded edges, wood grain, warm low sun from the left, slight blur in the distance. White slanting strokes on glass.

**Pacing, measured from a 21-minute film in this style**
- A new shot about every 2.2 seconds; 86% last 1 to 3 seconds. A line about every 1.8 seconds.
- Line, reaction, line. Something changes in every shot. The camera moves in about half of them.

**Moving shots** (`clip.py`, `finish.py`): draw the empty set once per shot, draw only the people for each frame, then lay them over it with a slow push. About 2 to 3 minutes a set and 4 seconds a frame on 4 cores.

Always use our own characters, houses and jokes. Never reuse another channel's cast, sets or lines.
