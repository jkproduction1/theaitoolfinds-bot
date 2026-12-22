FAIL

Director review: machines133 (final.mp4, 32.1 s, 1080x1920, 30 fps)
Frames: /tmp/claude-0/review_machines/ (sheet0-3 = every 0.5 s, dense0-1 = 0.1-0.3 s around labels and cuts, with 70 px margin guides)

What works: the hook frame at 0.0 s shows the big question "How does CERN's giant collider smash atoms?" and the /explain-3d typing. All three demos follow the hard rule: chat and typing, then send, then "Running /...", then the result. Nothing of the result shows before send; the only card visible during typing is the previous result, marked "done". The counter goes 1/3, 2/3, 3/3. The "Type it, get it #115" series pill is on screen throughout. The end card has Comment "STYLES", "to get the system that makes these", a strip of the 3 results and the @theaitoolfinds handle, and holds 28.5-32.1 s. There are no CERN or Airbus logos, and the cockpit is generic shapes, not copied real UI. Audio is -15.5 LUFS integrated with a true peak of -1.4 dBFS, so no clipping.

## Must fix (most important first)

1. **Two on-screen claims are not in the allowed fact list.**
   - 6.8-8.4 s: "Magnets at -271.3 °C (-456 °F), **colder than space**". Drop ", colder than space" (for example "Magnets at -271.3 °C (-456 °F)"), or get the claim added to the verified list.
   - 14.5-16.6 s: "Inside the nose of the **world's biggest airliner**". Change it to "Inside the nose of the Airbus A380" (or "...the double-deck A380").
   - Borderline, also not listed: 18.0-19.0 s, "Side-sticks **instead of a yoke**". It is true, but if we stay strict, use "Side-sticks, one per pilot".
2. **Labels are on screen too briefly to read (under the ~1.2 s minimum).**
   - 18.4-18.9 s: "Keyboard / pull-out tray" shows for about 0.5 s, then the video cuts to the chat at 19.0. Bring it in about 1 s earlier or push the cut back about 0.8 s.
   - 5.9-6.7 s: "Proton beam / 11,245 laps a second" is readable for about 0.8 s and is fading by 6.8. The 11,245 fact is in tiny subtext, so nobody can read it at that speed. Hold it at least 1.5 s and make "11,245 laps a second" the main line, or put it in the headline.
   - 17.0-18.0 s: the headline "Two pilots, eight big screens" is up for about 1 s. Hold it 1.3-1.5 s.
   - 15.4-16.5 s: the "Cockpit" label is up for about 1 s. Borderline; extend it if you are retiming anyway.
3. **27.0-27.3 s: the "120 ft · 37 m" label slides in from outside the left edge.** It reads "20 ft · 37 m", cut off at x≈0 and outside the 70 px margin. Then the cut to the jumbo-jet comparison leaves it fully readable for only about 1 s (27.4-28.3). Start it inside the margin, or fade it in once it has settled, and give the 120 ft / jet wingspan beat about 0.5 s more before the end card.

## Nits
- 25-28 s: the Wright result is much quieter than the other two (momentary about -33 to -38 LUFS, against about -20 for the CERN and A380 results). The music seems to drop out right before the end card. Keep a quiet music bed under it so the hold doesn't feel dead.
- The 1/3-3/3 counter shows only on the chat screens, not over the full-screen results. Fine for the template, but the format spec says top right.
- The tiny mono source footer ("explain-3d · CERN's LHC, our simplified drawing" and similar) can't be read on a phone. At 17.3-18.8 s the A380 seat also partly covers it. Make it larger or drop it.
- 25.5-27.0 s: the Wilbur figure is cut by the left frame edge as the camera pans. That reads as an accident.
- 0-4.5 s and 10-14 s: the typing stretches are about 4 s each with no new visual. This is acceptable for the format, but faster typing (about 3 s) would tighten it.
- 17.0 s: "eight big screens", but you can't count eight displays in the shot. Fine as long as the text stays, but more distinct screens would help.
