# Action scenes that feel like high-budget anime

Measured on a professional opening (23 s): 29 shots, most under a second, about four times the on-screen movement of the story part that follows, two drawn impact frames of 2 to 3 frames each, then sudden quiet on the hero's face.

**Shape:** start mid-blow, make every hit bigger than the last, one moment of silence before the biggest break, the final punch, the aftermath, then a quiet picture that raises a question.

**Shots**
- 0.4 to 1.3 seconds each. The camera travels with the hero. Change side, height and tilt on every cut.
- Keep the hero big (a quarter to a half of the picture). Pull back only for scale.
- He stays calm while the world breaks. Save the first real emotion for the last shot.
- Give speed something to pass: a row of gates, towers, rubble. Far scenery alone looks still.

**Ink**
- Brush speed lines burst from where he is heading, redrawn every second frame, tapered at both ends.
- Impact frames are drawings: white ground, black figure with white lines, then swapped, one red accent, 2 to 3 frames.
- Ink trail goes behind him, never over him. No dark blurred lumps in front of the lens: they hide the good part.

**Destruction:** build everything from blocks (`examples/action/act.py`) so anything can crack, topple or burst. Blocks near the blow fly, the part above falls as one piece. Throw rubble away from the camera and the hero.

**Checks before the full render**
- Look at every third frame of every shot at full size, not only the first, middle and last.
- Fast springs need small time steps or limbs burst to giant size (fixed in `actor.py`).
- Poses must set every limb, or a leg stays up from the pose before.
- Watch for cloth passing right in front of the lens, and for objects between the camera and the blow.

**Sound:** each hit is timed to its impact frame (low drop, crack, rubble). Music stops dead for the silence and again after the last punch.
