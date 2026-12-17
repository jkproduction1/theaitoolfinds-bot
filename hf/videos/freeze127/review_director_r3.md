# freeze127 – director review, round 3 (independent)

Video: `hf/videos/freeze127/render/freeze127_final.mp4` (1080x1920, 30 fps, 30.90 s, AAC 48 kHz; byte-identical to `hf/work/freeze127/renders/final.mp4`; r1.mp4 re-rendered 04:17).

What I checked:
- 4 fps contact sheets of the whole video (123 frames).
- Full-res key frames at 0.0 / 14.3 / 15.0 / 15.6 / 16.5 / 17.2 / 17.7 / 18.1 / 18.37 / 23.6 / 26.5 / 29.0 s.
- A 5 fps crop strip of the ship from 16.6 to 18.4 s.
- Per-frame luma of the wake bands in the final, plus a bright-pixel count (lower 2/3 of the frame) per frame.
- Per-frame bright-pixel counts in the source `r1.mp4` at 540x960 (thresholds 60/90/130), and a 60x60-tile one-frame-dip scan.
- Per-frame diff of the whole video, for spikes and static runs.
- ebur128 loudness and true peak, silencedetect (−45 dB, 0.3 s), and the mix RMS every 0.5 s.
- `concept/sim_titanic.html` end-of-scene logic, and the facts on screen.

## Verdict: PASS

All blocking issues from rounds 1 and 2 are fixed. I found no new glitch. The remaining notes are polish, not blockers.

## Round-2 issues: status

| # | Issue | Status |
|---|---|---|
| 1 | Wake flicker 14.6–18.3 s | **Fixed.** Final: the wake-band mean luma (y 1150–1550, 1000–1800 and 600–1150) has no frame outside ±15 % of its neighbours anywhere in 12.8–18.4 s. The bright-pixel count rises smoothly from 174 to 603 and falls smoothly to 96. Source r1.mp4: zero one-frame dips at any threshold. The only tile flagged (frame 85) is the title fading out monotonically (60 → 18 → 5), not a dropout. The only drop in the final is 18.30–18.40, which is the crossfade to chat. |
| 2 | "2 h 40 min later, she was gone" over a ship steaming on | **Fixed (option b).** The ship decelerates to a stop after the hit (`speed()` ramps to 0 by T_HIT+1.6). The porthole rows go out deck by deck (about 16.7–17.6 s), the ship's light fades, and there is a slight bow-down settle while the camera pulls back. By 17.7 s the ship is a dark, stopped silhouette. |
| 3 | Toy-like details | Partly improved, still minor (see note 2 below). |
| 4 | Length 30.9 s vs §3c 16–19 s | Unchanged and accepted: in line with liberty124 (31.7 s) and gate125 (32.3 s). |

## Earlier asks re-verified

- **Turn left on "turn left".** At 14.3 s the heading is about NE. By 15.0 s the bow has swung clearly to port (about N), and the wake curves to the lower left. The berg then slides down the STARBOARD side (15.6 s) and ends up behind the ship (16.5 s). One continuous camera, no cut. ✓
- **Hook from frame 0.** "Why do you get / brain freeze?" is about 90 px, white plus orange, and on screen from frame 0. ✓
- **Andromeda wording.** "It's always there…" → "…your eyes only catch its core". ✓
- **No static holds.** The only near-zero-diff run is 1.07–3.03 s (the hook card with the cursor), which was accepted in round 2. There is no static run anywhere else, and the "6× wider" hold pushes in.
- **Music has no dips.**
  - The mix RMS during the results is −14…−22 dBFS. The lowest point is −22 at 14.0 s, under the VO-free Titanic beat; it is not a hole.
  - The Andromeda block sits at −11…−18.
  - silencedetect finds no silence ≥ 0.3 s. There is a tail fade after 30.0 s.

## Measurements
- Loudness: −14.7 LUFS integrated, true peak −1.3 dBTP, LRA 7.1 LU ✓
- Diff spikes are only at intended transitions: 4.0–4.13 (zoom to full screen), 5.67 (the icy wall flip), 8.5 and 12.8 (chat ↔ result), 18.43, 23.17 and 27.8 (end card). There are no isolated one-frame flashes.

## Facts on screen
- **Flat science.** "Brain freeze starts in your blood vessels": cold hits the roof of your mouth → the vessel squeezes → then floods wide open → a nerve fires → you feel it in your forehead ✓ (Cleveland Clinic, Johns Hopkins).
- **Titanic.**
  - 14 April 1912 · 11:40 PM ✓
  - "Iceberg right ahead!" ✓
  - "Hard a-starboard" = turn left ✓ (a tiller order, so the bow goes to port)
  - Titanic 269 m long ✓
  - The scrape along the starboard side ✓
  - She stopped after the collision ✓
  - 2 h 40 min later (sank about 2:20 am) ✓
- **Andromeda.** 2.5 million light-years ✓; 6× wider than the Moon (6 Moon-sized circles along the galaxy) ✓; "true size, brightened" disclosure ✓.
- **Series and end card.** "Type it, get it #110" on screen from frame 0 and on the end card ✓. "Comment "FREEZE" to get all 3 prompts" ✓, "Follow for a new one every day" ✓, @theaitoolfinds ✓. The end card appears at 27.75 s, before the VO says "Comment" at 27.88 s ✓. The Titanic thumbnail is a clean "Too late" frame ✓.

## Non-blocking notes (taste and polish; do not hold the post)
1. **17.7–18.3 s:** after the lights go out, the white superstructure and buff funnels still read clearly, and the foam texture keeps scrolling in the faded wake. "She was gone" therefore reads as "dark and stopped" rather than "gone". This is acceptable. If there is ever a re-render, dim the superstructure to about 40 % and freeze the wake texture scroll once `speed` reaches 0.
2. **15.6 s:** the two aft funnels still render darker than the forward two (they fall outside the ship light). Same as round 2; minor.
3. The HUD clock stays at "11:40 PM" under "2 h 40 min later". This is logically fine (it is the collision time), but swapping in "2:20 AM" on the c4 beat would be a nice touch.
4. **1.07–3.03 s:** the hook card is static for about 2 s, because the prompt finishes typing by about 1.0 s while the VO runs to 3.2 s. A slow 2–3 % push-in on the hook would remove the only still stretch in the video. Optional.
