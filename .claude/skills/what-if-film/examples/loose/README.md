# Loose style (use this look for every new film)

The user rejected flat, simple bodies, stiff poses and plain cities. This is the replacement.

| File | Job |
|---|---|
| `tex.py` | paints wall, road, window, shop and sign textures plus height maps into `tex/` |
| `setb.py NAME W SPP THREADS` | builds a set in Blender with real displacement, renders colour, light, depth, normals and a mirrored camera for planar reflections |
| `comp0.py NAME` | turns that into the drawn picture: stepped light, ink lines, wet mask, glow |
| `sculpt.py`, `cast3.py` | solid sculpted bodies, faces, hair, clothes. Add new people in `cast3.py` |
| `gl3.py` | draws them: one hard shadow edge, even outlines, crease lines, gloss |
| `pose3.py`, `actor.py` | poses, springs, walking, talking, handheld head and body drift |
| `props.py` | ball, car, rocks, glass, dust, rain |
| `film3.py OUT SCALE STEP shots` | the shots. STEP 0 gives six preview frames, 1 every frame (resumes) |
| `timing.py`, `sound3.py`, `sh.py`, `one.py` | cuts and voice times, sound, contact sheet, single frame |

Needs: `pip install bpy moderngl skia-python scikit-image opencv-python OpenEXR` and `libegl1 libgles2 libegl-mesa0 libgl1-mesa-dri`.
Paths at the top of `rig.py`, `setb.py` and `sound3.py` point at a scratch folder: change them.
`sound3.py` borrows helpers from `../lie/sound.py` and the jump film's `sound.py`.

## Rules learned
- Draw every frame at 30 fps. Hold a pose, snap to the next in 3 to 5 frames, settle with a spring. Never one slow drift.
- Something is always alive: head tilt, hands, blink, new mouth or brow every 0.1 to 0.5 s, small handheld camera sway.
- Shots about 1 to 1.6 s. Close-ups blur the set and follow the head (`trk=0`), so the hair is never cut off.
- An actor must stand in front of the set's camera: check the camera position before placing them, or the frame is empty.
- Dust starts on the ground and hides the feet. Floating bands look like clouds.
- Sleeves need arms cut back inside them (`armpart` cut), or skin pokes through.
- String lights go behind a giant's face, not across it.
- Measure before sending (`chk.py`, `shk.py`): still frames 0 to 3%, camera jitter near 2 px. Shake above about 5 px only on a hit.
- Running arms pump at the hip, elbows back. Hands near the face look like a dance.

## Side characters (`folk.py`, the cast to use)
- `PEOPLE` holds one entry each: build, head shape, skin, hair, eyes, clothes. Add a new entry per script, never reuse a face.
- `facetex` paints the face each frame. Left and right brow and lid move apart (`bya`, `baa`, `lida`). `HFACES` has 17 moods.
- Skin is flat and clean, with one hard shadow. Head sculpt stays smooth: no eye sockets, or the face goes muddy.
- Big eyes, visible whites, coloured iris, thick top lash. Shock shrinks the iris, suspicion half shuts the lid and looks sideways.
- Outlines inside the head are pushed back (`push`), or the nose gets a black blob. Glasses throw no shadow (`nosh`).
- Collars and neckbands are clean sheets laid on the chest (`collar`, `neckband`). Cutting them from the sculpt gives ragged edges.
- In a group, everyone reacts at a different moment with a different mood (`folkfilm.py` f1). `folksheet.py x|l` makes the sheets.
- Necks (`neckp`): slim (radius about .035 to .042, big men .060), short, and set back behind the jaw. A neck as wide as the jaw shows a lump beside it.
