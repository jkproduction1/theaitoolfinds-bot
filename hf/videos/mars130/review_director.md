FAIL (close, two label collisions plus quiet audio)

The structure is right: chat and typing come first and the result plays only after send, with no ghost preview. The 1/3 to 3/3 counter, the series pill, the "Comment MARS" end card and the handle are all there. There is a new visual about every 1.5-3 s and no dead holds. Text sits inside the 70 px margins. There are no fake logos. All claims match the verified facts: <1% oxygen, -80 °F (-62 °C), ~15 s, >5,000 mi, "a long-held hypothesis", 74,897 mi, 9x, 238,855 mi, ~30 ft.

Fixes, most important first:
1. 23.8-24.3 s: the "9x wider than Earth" callout sits under the "True scale / with Claude" title, so both are unreadable. Move the callout above the rings (or to the upper right), or hide the title while it shows.
2. 15.3-15.8 s: the "Rocky core" label touches the "Simulation" title (no gap). Move the label up and to the side of the core.
3. Audio: integrated -21.9 LUFS (peak -2.8 dB, no clipping). That is quiet for IG. Normalize to about -14 LUFS (true peak <= -1 dB) and keep the music/sfx under the voice.
4. 0.0 s: the hook frame shows only "/" in an empty chat. Start typing a few characters in (or open on "/zack-d-films What") so the first frame already shows words.
5. 7.0-7.5 s: the "Frost" callout box butts against the "What if / with Claude" title. Lift it about 40 px.
6. 16.5-17 s: the small note line ("simulation · a long-held hypothesis...") disappears into bright particles. Add a dark scrim behind it.

---
## Round 2

PASS

Checked on fresh frames in /tmp/claude-0/review_mars2/:
- Fix 1 (24 s): the "9x wider than Earth" callout now sits clearly above the "True scale" title. At 23.8 s the gap is tight but nothing overlaps.
- Fix 2 (15.3-15.8 s): "Rocky core" now has a clear gap above the "Simulation" title.
- Fix 5 (7 s): the "Frost" callout is well clear of the "What if" title.
- Fix 6 (16.6 s): the dark scrim covers the bottom; the note line is mostly hidden, as you intended.
- Audio: -15.8 LUFS integrated. This is fine.
- Hook frame 0 is unchanged and accepted under Jan's rule.

No must-fix items remain.
