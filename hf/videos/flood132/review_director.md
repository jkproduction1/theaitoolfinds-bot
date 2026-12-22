FAIL

Small fix and re-render needed. Everything else holds up.

Fixes (most important first)
1. 27.0–30.0 s (demo 3, Alaska): two labels sit outside the 70 px side margins. On Instagram the right one goes under the like/comment buttons.
   - The "1,720 ft / 524 m · trees gone below this line" box runs from about x 508 to x 1053, so its right edge is about 43 px past the x 1010 limit. Move it left or make it narrower so the box ends at x 1010 or less.
   - The "Empire State Building / 1,454 ft to the tip" box (28.0–30.0 s) starts at about x 32, so it is about 38 px inside the left limit. Move it to x 70 or more.
   - The headline "The wave ran 1,720 ft (524 m)" spans x 78–1003. It is inside the margins but only just. Keep it that way after any change.

Checked and OK
- Hook: at 0.0 s the frame already shows "What if you got caught in a slot canyon flash flood?" in large type over the chat, and typing starts right away.
- Prompt first, then the result: all 3 demos show the chat and the typed prompt, then send and "Running /…", and only then the result card (about 4.5–5.0, 14.5–15.0 and 24.5–25.0 s). No ghost preview behind the chat. While the next prompt is typed, the card above it is the previous result, which is allowed.
- Counter reads 1/3, 2/3 and 3/3 in the chat scenes. The "Type it, get it #114" pill is on every scene.
- 3 different commands: /zack-d-films, /simulate and /scale.
- End card (30–33 s): "Comment "FLOOD"" with FLOOD in the accent colour, "to get all 3 prompts", a strip of the 3 results, "Follow for a new one every day" and the @theaitoolfinds pill.
- Facts on screen match the allowed list: miles away, 6 inches, Arizona 1997 / 11 ft, Iceland Nov 2023 / 15 km (9 mi) / about 6 hours / evacuated, Alaska 1958 / 90 million tons / 1,720 ft (524 m) / trees gone below the line / taller than the Empire State Building, 1,454 ft to the tip. The drawing is close to scale: the building tip sits below the 1,720 ft line.
- Labels stay on screen about 1.3–1.5 s or more. The shortest is "Alaska, 1958: 90 million tons…" at about 25.4–26.7 s, which is just enough.
- Pacing: something new happens about every 1.5–3 s (typing, the card, each new label and event), with no dead holds.
- Visuals are our own drawings, with no real logos and no copied maps.
- Audio: -16.4 LUFS integrated, true peak -1.4 dBFS, LRA 7 LU, so no clipping. The music bed never drops below -35 dB, so there are no silent holes.

Nits
- Integrated loudness is -16.4 LUFS, just under the -16 to -14 target. Raise it about 1 dB if convenient.
- 25.4–25.7 s: the rock fall is only a few boulders that are gone in about 0.3 s. The "rock hit a bay" moment is hard to see, and the bay does not read as water until the wave appears around 26.4 s. Hold the rockfall longer or make it bigger, and show the water surface earlier.
- 28–30 s: the drawn tower looks like a generic stepped spire, closer to the Burj Khalifa than the Empire State Building. Give it the Empire State Building's stepped Art Deco shape with a shorter mast.
- 15.0–17.0 s: "Grindavik" is missing the accent (should be Grindavík). "fishing town" is true but is not on the approved fact list. Drop it or get it approved.
- 7.0–9.0 s: the labels "Flood wave / mud, logs, rocks" and "You / sunny sky above" (5.5–7.0 s) are explanatory and not on the fact list. They are harmless, but strictly they are extra claims.
- Below the "True scale / with Claude" bar (about y 1815+) there is a faint mono line, "true scale · our reconstruction" (and the same kind of line on /simulate), plus a strip of the raw scene under the bar. It is barely readable and looks like a leftover. Make it readable or remove it.
- /zack-d-films is in use again. Jan asked to give it a break (2026-11-09; it is not banned), so check that it did not appear in the last few videos.

---
## Round 2

PASS

Checked on fresh frames: every 1 s over the whole 33 s, dense 26.5–30.5 s with the x 70 / x 1010 lines drawn on, and full-resolution checks at 15.8 s and 29.0 s. Loudness measured with ebur128.

- Margins, demo 3: fixed. The "1,720 ft / 524 m · trees gone below this line" box now spans about x 458–1001, so it ends inside x 1010. The "Empire State Building / 1,454 ft to the tip" box spans about x 63–597. Only its outer glow edge is about 7 px past the x 70 line; the text starts at about x 92. The headline "The wave ran 1,720 ft (524 m)" stays inside the margins. Nothing overlaps or is cut off.
- Grindavík: the 15.8 s frame at full resolution shows "Grindavík" with the accent. My round 1 note was a mistake caused by the downscaled contact sheet. Withdrawn.
- Rest of the video: the 1 s pass matches round 1. Hook words at 0 s, prompt then result in all 3 demos with no ghost preview, counter 1/3 to 3/3, the #114 pill, all labels readable, and the end card with "Comment "FLOOD"", "to get all 3 prompts" and @theaitoolfinds.
- Audio: measured integrated loudness is -16.0 LUFS (true peak -1.4 dBFS, LRA 6.9 LU), not the -14.5 LUFS the round 2 notes give. That is still inside the -14 to -16 range with no clipping, so it does not block. It looks like the re-normalized audio did not make it into this final.mp4, or it was normalized to a different target. Check that the right audio file was muxed.

Nits (not blocking)
- Pull the Empire State Building box's left edge in to x 72 or more, if it is a one-line change.
- 28–30 s: the yellow leader line from the Empire State Building label points at the middle of the tower (y about 900), not at its tip. It reads better pointing at the tip, since the label says "to the tip".
- Accepted as asked: "fishing town", the tower shape and the rockfall.
