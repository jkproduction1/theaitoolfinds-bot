# /documentary — 2.5D cinematic true-story documentary

A true story told like a premium museum documentary: painted, textured 2D layers placed in real depth and filmed by a moving cinema
camera (parallax), with a real lens (f-stops, focus pulls), film grain, warm and cold light, and serif captions word by word.
Use it for history, mysteries, heists, escapes, disasters, expeditions, famous people's turning points ("June 1962. Three men vanished
from Alcatraz…", "In 1911 the Mona Lisa disappeared…", "The Titanic's last two hours"). Not for "how X works" (use how-it-works),
science (flat-science) or abstract topics.

**The look comes from `documentary-kit.js` (in this folder). Always use it. Never restyle what it draws.**

## The page (exactly this)
```html
<!doctype html><html lang="en"><head><meta charset="utf-8"><title>…</title>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js"}}</script></head><body>
<script type="module">
/* 1. paste the WHOLE documentary-kit.js here, unchanged (it starts with its own import line) */
/* 2. const WORDS = [...words.json...], SCRIPT = '...script text...' */
/* 3. your sets, shot list and render(t) below */
</script></body></html>
```
One self-contained file: `documentary/<short-kebab-name>.html` (or the folder `/story` tells you). Then, in this order:
`page()`, `await fontsReady()`, `const D = docStudio({ fov: 38 })`, paint the sets (`const A = D.set('bay')` …), write `SHOTS`,
`const cam = filmCamera(D, SHOTS, DURATION)`, `const cap = captions(WORDS, SCRIPT)`, then
```js
start(t => { cap(t); ov.clear(); const k = cam.update(t); /* animate the world + typography for shot k */ D.draw(); }, DURATION);
```
`DURATION` = last word's end + 1.2 s. 1 unit = 1 metre everywhere.
**Draw order:** layers don't write depth, so `order` alone decides what covers what. Give every set a clear order from back to
front (sky 0 → far land 1 → buildings/walls 2 → floor/ground 2.5 → fog 4 → people and objects 6–9 → near foreground 10+), and make
sure a back wall doesn't reach below the floor line (it would paint over the floor).

## What you build (and only this)
1. **Sets: one per place, 3–6 per video.** `D.set(name)` returns a group; only the current shot's set is visible, so every set can sit
   around the origin. Each set = **5–8 painted layers at real distances**: sky / far land / the main place / mist or smoke / ground or
   water / people and objects / one very close element (bars, a door frame, a wave crest, a branch) that slides past the lens.
   - Paint every layer on canvas: `fbmCanvas` for skies, rock, plaster, wood, fog, sand and cloth; shapes with `Path2D` and gradients for
     buildings, objects and people; `grainOn`; then **always `painterize(canvas, {...})`** (the brush pass that turns shapes into paint).
   - **The real place, recognisable:** draw the true silhouette and landmarks (Alcatraz: long flat cellhouse with tall barred windows,
     lighthouse and water tower standing on the rock, terraces down to the dock; the Louvre: the Salon Carré, gilded frames, parquet).
     Buildings and towers always stand on the ground (compute their base from the ground line); nothing floats.
   - **Objects lie in 3D:** evidence on a dark wooden table, a vest on the sand, a head on a pillow → `lay(group, canvas, w, x, y, z, rot)`
     (flat plane + contact shadow) seen from above at an angle. Never stand objects up as cut-outs.
   - **Light is painted in:** a lamp pool on the table, a torch spot (`spot`), a window shaft or searchlight (`lightBeam`), fog layers
     (`fogLayer`) between the depths. Night water: `nightWater(group)` (call `.update(t, D.camera, beamHits)` each frame).
2. **People are alive and visible**, painted with `figure()` (real anatomy, clothes, hair, cap, rim light on the lit side). They move a
   little all the time (breathing, bobbing on the waves, a head turning, a paddle stroke). Mostly seen from behind or 3/4, backlit, so
   darkness carries them. Pure black silhouettes only if the user asks for silhouettes. Never photoreal faces of real people, never
   photos, never AI images: everything is painted in code.
3. **Something always moves:** fog drifts, light flickers, water swells, dust floats in beams, objects arrive (coats dropping onto the
   table one by one), the torch spot searches and lands on its subject.

## Shots (the story grammar)
**A new shot every 1.5–3 s**, cut on the first word of a phrase (`t: WORDS[i].start - .12`). A 30 s story ≈ 10–13 shots. Each shot is
one entry in `SHOTS` (see the comment in the kit):
- **The camera never stops.** `keys` = 2–4 positions + look targets; the kit draws one smooth curve through them and keeps moving past
  the ends (start the first key ~0.5 s before the cut, the last ~0.5 s after the shot). Moves: slow push-in, lateral drift past
  foreground layers (parallax), crane down, pull-back reveal. On water add `water: 1` (the camera rises and falls with the swell).
  Never ease in/out per shot, never a static frame.
- **Cuts are hidden in parallax wipes**, chosen per arrival: `'smoke'` (warm interiors, evidence), `'smokeN'` (night exteriors),
  `'bars'` (prisons, cells, pillars, doorways), `'light'` (a searchlight or flash sweeping the lens), or `'none'` (a straight cut while
  the camera keeps moving: use it for about a third of the cuts, especially between shots of the same set, so the film breathes).
  Never the same wipe 3 times in a row. A wipe lasts about half a second and never leaves the screen dark: no frame may be mostly
  black (a dark gap is where viewers scroll away), so prefer `'none'` or `'light'` between two dark shots. A phrase shorter than 1.5 s joins the neighbouring shot (shots of up to 3.5 s are fine then).
- **The lens tells the story:** `N` = f-stop (1.8 for faces/objects, 2.8 for rooms, 4–5.6 for landscapes); `focus` keys pull focus
  during the shot (from the bars to the bed, from the guard to the cell). With `auto: 1` the values are multipliers of the distance to
  what the camera looks at (1 = sharp on the subject; 0.4 → 1 = a rack focus from the foreground to the subject).
- **Order:** 1) hook: the place at its most cinematic + the year (`ov.year`) or place stamp; 2) the people/situation; 3) the key detail
  close-up (the trick, the clue, the weapon, the letter) with a band or a tag; 4) the method / the journey, step by step; 5) the turning
  point; 6) the ending wide, the place swallowed by fog/dark, the final tag ("NEVER FOUND", "STILL MISSING", "1913: FOUND").

As a single animation (`/documentary <topic>` alone): 4–5 shots in about 9 s (place + year → people → key detail → ending), with a
one-line caption per shot written by you (make a `WORDS` list with your own times, ~0.35 s per word).

## Typography (from the kit — do not restyle)
- **Captions:** `captions(WORDS, SCRIPT)` serif italic, word by word, at the top. Keep subjects below y 450.
- **`ov.year(t, '1962', tIn, tLineStart, tOut)`**: huge serif year with a red underline, first shot only.
- **`ov.stamp('SAN FRANCISCO BAY · NIGHT')`**: the mono place/time stamp, almost every shot; never repeat what the caption says.
- **`ov.tag(t, wordStart, 'ALCATRAZ')`**: torn yellow label with red text for a name or the final verdict (max 3 per video, 1–3 words).
- **`ov.band(t, wordStart, 'plaster · paint · real human hair')`**: the red-outlined magnifier band for the key detail (max 1–2).
- **`ov.big(t, tIn, tOut, '50+', 'stolen raincoats')`**: one big number when the script says a number.
- **`ov.note('DRAMATISED')` / `'ILLUSTRATION'`**: on every reconstructed scene. Honest, always.

## Facts
Every date, number, name and place on screen must come from two good sources (FBI, museums, encyclopaedias, major newspapers). Write
numbers in the script as the voice says them ("more than fifty") and show the figure with `ov.big`. If unsure, leave it out.

## Check before you export
Render stills at the middle of every shot and at 3 cut moments (`?t=`). Every shot: the subject readable at phone size, no object
floating, nothing cut off under the captions, people with shoulders/neck/hair (not pills), the light comes from a visible source, the
wipe fully covers the cut, and no frame anywhere is mostly black. Then, if your tools allow it, ask a reviewer (sub-agent) to score the stills against this file; otherwise check them yourself, strictly.
