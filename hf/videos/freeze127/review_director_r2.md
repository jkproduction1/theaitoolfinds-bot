# freeze127 – director review, round 2 (independent)

Video: `hf/videos/freeze127/render/freeze127_final.mp4` (1080x1920, 30 fps, 30.90 s; identical to `hf/work/freeze127/renders/final.mp4`)

What I checked:
- 4 fps contact sheets of the whole video.
- A 4 fps strip of the Titanic result (12.5–18.5 s) and a 10 fps strip of 15.5–17.9 s.
- Full-resolution frames at 0.5 / 1.0 / 13.0 / 14.2 / 15.0 / 15.6 / 16.3 / 17.2 / 17.9 / 18.2 / 23.2 / 26.8 / 28.5 / 30.5 s.
- Per-frame diff of the whole video, to find spikes and static stretches.
- Per-frame luma of the wake region, in the final video and in the source clip `hf/work/freeze127/assets/r1.mp4`.
- ebur128 loudness, and RMS of the mix every 0.5 s.
- Typing and labels against the word times in `hf/work/freeze127/assets/voice.json`.

## Verdict: FAIL

The Titanic result is much better: the berg is on the bow line, the ship turns to port, it is one continuous camera, and the holds are long enough. But its wake strobes on and off for almost 4 s. That alone blocks the video, and the fix is quick.

## Issues, most severe first

1. **14.6–18.3 s, Titanic: the wake and the Kelvin arms flicker (single-frame dropouts) about 20 times.**
   - Measured as mean luma of the wake band (y 1150–1550). The value drops from ~15–28 to ~6–9 for one frame at 14.63, 14.83, 15.00, 15.07–15.10, 15.17, 15.30, 15.40, 15.87, 16.00, 16.30, 16.87, 17.13, 17.33, 17.43, and then in a stutter of on/off frames at 17.5–18.3.
   - Seen at full resolution: at 16.30 the whole white wake is gone and the sea is pure black. At 16.27 and 16.33 it is back. In the 10 fps strip it alternates at 17.1–18.3.
   - The dropouts are baked into the source clip `r1.mp4` (same pattern), so this is a render bug, not an encoding bug. On a phone it reads as a strobing, glitchy wake on the brightest element in the frame, and it sits in the 2/3 retention slot.
   - Fix: in `concept/sim_titanic.html` the wake ribbons (`ribbon()`: WK and the two ARM meshes) have their vertices rewritten every frame, but their bounding sphere is never recomputed. Set `m.frustumCulled = false` in `ribbon()`, or call `g.computeBoundingSphere()` in `buildWake`. Then re-render r1.mp4 and verify that the wake-band luma has no one-frame dips: there should be no frame below about 70 % of its neighbours. Check the 3D render loop in `render3d.py` as well, so each frame is captured only after `render(t)` has completed.

2. **16.7–18.3 s, the payoff label contradicts the picture: "2 h 40 min later, she was gone" over a ship that sails on, intact, with every light on.**
   - The camera pulls back and the Titanic is still steaming straight ahead past the berg, until the crossfade at 18.3 s.
   - A viewer reads "she was gone" while watching the ship very much there. This is the same kind of label-vs-picture contradiction as the round-1 issue 1, only milder.
   - Fix (any one of these):
     - (a) During the pull-back, fade the ship's lights and dim the ship to black, and let a slow bow-down settle start, so it really is gone by about 18.0 s.
     - (b) Freeze or slow the ship (it stopped after the collision, it did not steam on) and fade out its lights one deck at a time.
     - (c) If neither fits in time, re-word the line to "She sank 2 h 40 min later" and stop the ship's motion.
   - Historically she came to a stop within minutes. A ship cruising on at speed after the hit is also wrong.

3. **13.0–18.3 s, Titanic still reads somewhat toy-like next to the other two results (minor; partly fixed since round 1).**
   - Improved:
     - The water is now navy and the stars are sparse.
     - The berg is smooth and sits on no disc.
     - The wake is a foam ribbon.
     - The footer is legible.
   - Still weak:
     - The superstructure is a flat white box with square deck blocks.
     - The two aft funnels render fully black, while the two forward ones are buff with black tops. On the real ship all four were buff with black tops. This is probably caused by the lights falling off along the deck, but it reads as two different kinds of funnel.
     - The Kelvin arms are thin, wire-like lines with kinks (17.2 s: two hard elbows on the port arm).
     - The centre wake has a hard horizontal seam at about y 1260 (17.2 s) and runs into the berg's edge.
   - Fix:
     - Add fill light on the aft funnels so they read buff.
     - Soften or widen the arms and remove the seam: the alpha ramp should not jump at the segment boundary.
     - Optionally bevel the hull.
   - Not blocking on its own.

4. **Length 30.9 s vs the §3c target of 16–19 s.** Unchanged, and in line with the approved liberty124 (31.7 s) and gate125 (32.3 s). Not blocking.

## Round-1 issues: status

| # | Round-1 issue | Status |
|---|---|---|
| 1 | Berg not dead ahead, no visible port turn, jump cut | **Fixed.** At 12.75–13.75 the berg sits on the bow line, a touch to starboard. From 14.75 to 15.3 the bow visibly swings LEFT (heading NE → N, the wake curves away to the lower left), and the berg ends up along the STARBOARD side. One continuous camera, no cut. The label "Hard a-starboard = turn left" (13.75–15.0) runs slightly ahead of the swing (14.75–15.3); acceptable. |
| 2 | Payoff too short, camera whip / roll | **Fixed.** "Too late: it scrapes the side" holds about 15.25–16.6 (1.35 s). "2 h 40 min later" holds about 16.75–18.3 (1.5 s). A slow pull-back, no roll, no whip (no diff spike in the Titanic block). New problems are in issues 1 and 2. |
| 3 | Toy-like | **Partly fixed**, see issue 3. |
| 4 | No hook for muted viewers | **Fixed.** "Why do you get / brain freeze?" in big type (about 90 px, white plus orange) from frame 0 until 3.0 s, above the typed prompt. |
| 5 | "too faint to see" | **Fixed:** "…your eyes only catch its core". |
| 6 | Static Andromeda hold, music dip | **Fixed.** No static stretch longer than 0.5 s anywhere except 1.07–3.03 (the hook card, which is intended: the cursor and the big question are on screen). The "6× wider" hold has a push-in. The mix RMS in the Andromeda result is about −19…−21 dBFS, the same as the other results; no hole. |
| 7 | Length | Unchanged (see issue 4). |
| 8 | Footer, pill on bow, thumbnail ghost | **Fixed.** The footer is legible on clean navy. The berg pill sits off the berg and the bow. The end-card Titanic thumbnail is a clean "Too late" frame. |

## What passes
- **Sync:**
  - "/flat-science" completes about 1.8 s and "brain freeze" about 2.75 s, against the VO "freeze" at 2.79 s.
  - "/simulate" about 9.75 s against 9.66 s; "iceberg" about 11.5 s against 11.42 s.
  - "Andromeda's" about 20.25 s against 20.14 s; "sky" about 22.0 s against 21.86 s.
  - The results go full screen on "this": 4.05 / 12.8 / 23.2 s. The end card appears at 27.75 s, before "Comment" at 27.88 s.
- **Facts:**
  - Flat-science chain (cold palate → the vessel squeezes, then floods wide open → a nerve fires → felt in the forehead) ✓
  - 14 April 1912 · 11:40 PM ✓
  - "Iceberg right ahead!" ✓
  - Hard a-starboard = turn left ✓ (and now the picture agrees)
  - Titanic 269 m ✓
  - Scrape along the side ✓
  - 2 h 40 min ✓
  - Andromeda about 6× the full Moon's width ✓: the 6 circles have the same diameter as the drawn Moon, about 160 px.
  - 2.5 million light-years ✓
  - "true size, brightened" disclosure ✓
- **Readability:** all headline labels are about 60 px or more, white or yellow on dark, inside the safe margins; the pills are readable.
- **Series and end card:** "Type it, get it #110" (matches `data/series.json` next = 110) from frame 0 and on the end card. "Comment "FREEZE" to get all 3 prompts", the 3-result strip, "Follow for a new one every day", @theaitoolfinds. The keyword matches the VO and post.json.
- **Loudness:** −14.7 LUFS integrated, true peak −1.3 dBFS, LRA 7.1 ✓.
- **Caption (post.json):** a one-line promise first ✓, the series line ✓, the CTA with FREEZE ✓, 3 hashtags ✓.
- The flat-science and Andromeda results look premium; Andromeda is a strong finale.

## To ship
Fix issue 1 (wake flicker) and issue 2 (sinking payoff), re-render r1 and the final, and spot-check 14.5–18.4 s frame by frame. Issue 3 is optional polish.
