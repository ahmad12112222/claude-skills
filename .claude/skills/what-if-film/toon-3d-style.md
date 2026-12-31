# Flat people in a soft real world (Blender)

> **Superseded for people.** Use `puppet-style.md` for characters. This file still applies to rooms, houses, cars and props.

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

## People, second version (what fixed them)

- **Ages have their own bodies** (`Person.AGES`: man, woman, kid, small, baby). An adult's head is about a third of their height, a nine-year-old's under 40%, a baby's half. Never scale an adult down to make a child.
- **Arms hang clear of the body** with a sliver of background showing. Legs narrow at the knee, trousers break over the shoe.
- **Hands**: a closed mitten with the thumb in front when hanging; four round fingers when open; a real pointing finger. Never splayed stubs.
- **Shoes are a proper object**: coloured upper, white toe, sole, and a laces hint.
- **Hair is a haircut**: a shell above a drawn hairline (degrees round, degrees up), then one or two big shapes and two or three strand lines. No blobs stuck round a ball.
- Heads, hair and shoes are sculpted once and reused (`once`), which makes each frame about six times quicker.

## Clip method

`one.py` holds a whole scene: one camera table (`PL`), one function per shot, one time table (`SH`). Reuse about 13 cameras for 27 shots. Each room is painted once per camera; only the people are drawn per frame. Shots run 0.8 to 2.4 seconds, always line, then reaction. `one_end.py` lays people over rooms and builds the sound.

## House look (the user's choice)

- **Thick navy outlines** (1.75 times the first version), with thicker face lines and fold lines to match.
- **Glossy finish on everybody**: a soft bloom, one crisp wet highlight and a thin light rim, all in `toon()`.
- **Everyone has their own eye colour** (`eye=`): dark at the top, bright at the bottom, a pupil and two white glints. No two leads share one.
- **A big cast.** 32 people live in `kit.py` (family, street and school, town). Every film adds new ones: pick a hair or hat, a beard, a top, an eye colour. Fill rooms with them; a family is more than three people.
- If somebody new joins a shot, repaint that shot's room, because the room holds their floor shadow.
