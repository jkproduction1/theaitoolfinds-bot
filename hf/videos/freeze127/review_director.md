# freeze127 – director review (independent)

Video: `hf/videos/freeze127/render/freeze127_final.mp4` (1080x1920, 30 fps, 30.70 s, AAC 48 kHz)
Checked: 4 fps contact sheets for the whole video, 6–10 fps strips of the Titanic (12.5–18.0 s) and Andromeda (21.8–27.8 s) results, full-res frames at 1.0 / 2.9 / 5.0 / 7.5 / 13.0 / 14.5 / 15.6 / 16.8 / 26.8 / 28.6 s, per-frame diff (spikes and static stretches), ebur128 loudness, RMS envelope against `hf/work/freeze127/assets/voice.json` word times (whisper is not installed; the envelope matches the json, so the json timings are used). Compared with liberty124 / gate125 renders in `hf/work/*/renders/final.mp4` (31.7 s / 32.3 s).

## Verdict: FAIL (the Titanic result; everything else is close to shippable)

## Issues, most severe first

1. **12.8–17.4 s, Titanic: the scene contradicts its own labels (core mechanic wrong on screen).** At 13.0–15.6 s the bow points NNW and the berg sits clearly off the PORT (left) bow, yet the pill says "Iceberg · dead ahead". Then "Hard a-starboard = turn left" plays (14.2–15.7 s) but the ship does not visibly turn at all: same heading, wake stays straight. A viewer who reads "turn left" sees a ship that, if it turned left, would steer straight into a berg already on its left. At 15.7 s a hard jump cut to the close shot shows the ship pointing straight up with the berg now on the right: on screen this reads as a turn to the RIGHT. Historically the berg was dead ahead or a little to starboard, the bow swung to port and the berg scraped the starboard side.
   Fix: put the berg exactly on the bow line, or a few degrees to starboard. Animate a real port swing of about 20–30° over the "turn left" beat with a curving wake, and keep one continuous camera (no cut) into the close scrape shot, so the berg slides down the starboard side.

2. **16.8–17.4 s, Titanic payoff unreadable and glitchy.** "2 h 40 min later, she was gone" is fully on screen for only ~0.5 s (fades in ~16.85 s, crossfade to chat starts ~17.35 s). It is the payoff line and the most important fact. Meanwhile the camera whips ~70° in about 0.3 s (diff spike at 17.0 s) and the ship ends up lying sideways with its lights hanging below it. It looks like the model is tumbling or capsizing in space, not sinking. "Too late: it scrapes the side" is also only ~1.0 s (15.8–16.8 s), under the ≥1.2 s key-beat rule.
   Fix: give the Titanic block ~1.0–1.5 s more (cut the 1.6 s static hold at the Andromeda end or the dead chat time, see 6), hold "Too late" ≥1.3 s and "2 h 40 min later" ≥1.5 s, and replace the whip with a slow pull-back (or a bow-down settle and fade of the lights). No roll.

3. **12.8–17.4 s, Titanic looks toy-like: violates Jan's "real-looking visuals, no toy" rule (11-09).**
   - The sea is pure black with star dots on it, so sea and sky read as one. The ship looks like it is floating in space.
   - The iceberg is an obvious low-poly faceted rock sitting in a dark round "hole" disc.
   - The wake and the two "bow wave" fins are grey TV-static noise, not foam.
   - The hull is a flat beige pill with blurry white bokeh dots along it.
   - In the close shot (16–17 s) the scale is lost: the berg looks like a snowball next to a model boat.
   - Next to the polished flat-science and Andromeda results it is clearly the weakest of the three, and it sits in the 2/3 retention slot.

   Fix:
   - Give the water a visible surface: a dark navy gradient, a faint horizon glow and a soft specular streak, and only sparse, blurred star reflections.
   - Smooth or subdivide the berg with a soft rim light, and drop the dark disc.
   - Replace the noise wake with a soft white foam ribbon (fading alpha).
   - Turn the porthole bokeh down.

   If this cannot reach the quality of the other two in one round, consider swapping the result rather than shipping it.

4. **0.0–2.8 s, hook for muted viewers (v9 rule 5 not applied).** The frame is the standard chat (the same as liberty124): the top ~55 % of the screen is empty dark gradient and the prompt is ~40 px text in the input field. At 1.0 s only "/flat-sc" is visible. The words "brain freeze" do not appear until ~2.75 s. A muted scroller gets no topic for almost 3 s. v9 rule 5 explicitly asks to test the typed question big and readable in the first second, and the brief named this as the thing to check.
   Fix: show the question big in the empty upper area from frame 0, e.g. "Why do you get brain freeze?" at ~80–90 px, or a large mirrored echo of the typed line. Alternatively type faster so "why you get brain freeze" is complete by ~1.2 s (the VO says "why" at 2.03 s; the typed text may run ahead of the voice).

5. **22.3–24.0 s, Andromeda claim "…just too faint to see" is overstated.** M31's core is a naked-eye object (mag ~3.4) under dark skies. It is the famous "farthest thing you can see with your eyes". What is too faint is its full extent. Astronomy-minded commenters will call this out.
   Fix: "…your eyes only catch its core" or "…too faint to see its full size". This is a label change only. Optionally make the opening smudge slightly visible at 22.3 s (it is nearly invisible now, so the first ~1.5 s of the finale shows almost nothing).

6. **Static and dead stretches.**
   - 25.93–27.50 s: Andromeda "6× wider" holds completely still for 1.6 s (per-frame diff < 0.15), the last thing before the end card.
   - 22.53–23.13 s: static as well.
   - Audio: the music bed drops to about −27…−31 dBFS from 22.5 to 24.7 s (it sits around −21 in the other results), which reads like a hole right after "and you get this" on the finale.

   Fix: add a slow push-in or drift through the hold, trim ~0.6 s of it, and keep the bed level (or put a soft swell under the reveal).

7. **Length 30.7 s vs §3c target 16–19 s.** This is in line with the approved liberty124 (31.7 s) and gate125 (32.3 s), and v9 notes that longer result gaps did not hurt. Not blocking, but the result gaps are 4.65 / 4.86 / 5.28 s; use the time recovered in 6 for issue 2 instead of adding length.

8. **Small text and readability.**
   - Footer "simulate · own reconstruction · time compressed" (y≈1815, ~24 px grey mono) sits on the static-noise wake at 13–17 s and is partly illegible.
   - "scale · true size, brightened" is fine.
   - At 14.5 s the "Iceberg · dead ahead" pill sits on top of the bow.
   - The Titanic thumbnail on the end card (28.6 s) was captured mid-fade with a half-transparent "2 h 40 min" ghost label. Re-grab that thumbnail from a clean frame (e.g. at "Too late").

9. **Minor, flat-science (4.0–8.5 s).** It looks good and is readable. One note: "Brain freeze starts in your blood vessels" is an acceptable simplification (cold on the palate → constrict and dilate → trigeminal nerve → pain referred to the forehead), and the sequence on screen matches the sources. The diff spikes at 4.03–4.13 s (chat to full-screen zoom) and 5.67 s (the icy wall flips bright cyan) are intentional transitions, not flashes. OK.

## What passes
- **Sync:** typing matches the VO in all three demos ("/flat-science" by 1.8 s, "brain freeze" at 2.75 s against VO "freeze" at 2.79 s; "/simulate" ~9.75 s against 9.66 s; "iceberg" ~11.5 s against 11.42 s; "Andromeda's" ~19.75 s against 19.30 s). Each result goes full screen on "this" (4.0 / 12.75 / 22.25 s). The prompt comes first with no ghost preview.
- **Facts checked:**
  - 14 April 1912 · 11:40 PM ✓
  - "Iceberg right ahead!" ✓
  - Hard a-starboard = bow to port / turn left ✓ (the label is correct; the picture is not, see 1)
  - 269 m ✓
  - 2 h 40 min ✓
  - Andromeda 6× the full Moon's width ✓ (circles drawn at the same diameter as the Moon, ~160 px, 6 circles)
  - 2.5 million light-years ✓
- **Series and end card:** "Type it, get it #110" pill from frame 0 and on the end card (= data/series.json next 110). End card: "Comment "FREEZE" to get all 3 prompts" with the keyword in accent, the 3-result strip, "Follow for a new one every day", @theaitoolfinds. The keyword matches the VO and post.json.
- **Loudness:** −14.7 LUFS integrated, true peak −1.2 dBFS, LRA 7.5 ✓ (within ±1 LU of −14, TP ≤ −1).
- **Caption:** the first line is a one-sentence promise with the theme ("Type one line and Claude shows you why ice cream stabs you right in the forehead.") ✓. Series line ✓, CTA "Want the exact prompts? Comment FREEZE." ✓, 3 hashtags (topic / format / AI) ✓. The opener pattern "Type one line and Claude shows you why…" repeats liberty124's first words; it is allowed (own topic), but vary it next time.
- The flat-science and Andromeda results look premium. Andromeda especially is a strong finale.
