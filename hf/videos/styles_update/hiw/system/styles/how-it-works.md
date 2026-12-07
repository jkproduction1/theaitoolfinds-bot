# /how-it-works — premium 3D explainer of an everyday mystery

Explain how one everyday thing works (a tap-to-pay card, the security gates at a shop exit, a hotel key card, an elevator, a
microwave door, a self-driving car's sensor) as a premium 3D product film: a dark studio, real-looking objects, the invisible made
visible, real numbers as proof, small labels, and word-by-word captions with the key word in a selection box.
Use it for "How does X work?", "Why does X…?", "What's inside X?" about objects people use every day. Not for history, nature
documentaries or abstract maths (use paper-collage, painted-story, flat-science for those).

**The look comes from `how-it-works-kit.js` (in this folder). Always use it. Never restyle what it draws.**

## The page (exactly this)
```html
<!doctype html><html lang="en"><head><meta charset="utf-8"><title>…</title>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js",
"three/addons/":"https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"}}</script></head><body>
<script type="module">
/* 1. paste the WHOLE how-it-works-kit.js here, unchanged (it starts with its own import lines) */
/* 2. your scene, shots and render(t) below */
</script></body></html>
```
One self-contained file: `how-it-works/<short-kebab-name>.html` (or the folder `/story` tells you). Then call, in this order:
`page()`, `await fontsReady()` (before you draw any canvas texture: screens, printed text on objects), `const S = studio({ fov: 26, scale: 1 })`, build the subject, `const cap = captions([...])`, `const ov = overlay(S.camera)`,
write `render(t)`, and finish with `start(render, DURATION)`.

## What you build (and only this)
1. **The subject**, from primitives, product-render quality: `RoundedBoxGeometry` for cases and cards, `ExtrudeGeometry` with
   bevels for flat parts, `LatheGeometry` for round parts, `TubeGeometry` for wires and coils. Materials: plastic
   `MeshPhysicalMaterial` (roughness .3–.45, clearcoat .5–1), metal (metalness .9, roughness .2–.35), screens as emissive canvas
   textures. Real proportions in one unit system (1 unit = 1 cm for hand-size things). Generic design: no brand, no logo, no real
   product's exact shape.
2. **The inside**: the hidden part that does the work (coil, magnet strip, sensor, spring, motor), shown with `xray(material, a)` on
   the outer shell (keep ~35 % so printed details stay readable) and inner parts drawn on top (`depthTest: false`, `renderOrder: 10`).
3. **The invisible, made visible**: one fixed colour per kind of thing (max 2 kinds in one shot), never decorative colours. Magnetic/radio fields → `fieldLines(...)` (teal `#3ff0c8`). Moving air, current,
   data or liquid → `flow(...)` (`#58d6ff`). Heat → warm `#ff6a3d` glow. Alarm/danger → red `#ff3b3b` glow. Each is labelled with a
   small note: "Field shown in teal, invisible in real life".
4. **Proof**: at least one real, checkable number on screen per video: a size with `makeRuler` ("85.6 mm"), a rate or count with
   `makeBig` ("13.56 million" / "times a second" / its source in mono, e.g. "13.56 MHz · ISO/IEC 14443"). Never invent numbers; if
   you can't verify a figure (two good sources), leave it out.
5. **Labels**: 2–4 per video, uppercase, max 2 words (`makeLabel('ANTENNA')`), placed with `ov.label(el, point, alpha, dx, dy)` so the
   text sits 120–200 px away from the point, never over the subject's key part or another label, always inside 70 px margins.
6. **Notes** (`ov.note(text, a)`), bottom left, whenever the picture isn't literal: "Magnified illustration", "Slowed down",
   "Movement exaggerated", "Field shown in teal, invisible in real life".

## Shots (the story grammar)
Cut between shots on the first word of a phrase (hard cut, the camera already moving), about 2–3.5 s per shot, a new picture at least
every 3.5 s. Phrase borders win over shot length: a phrase shorter than 1.5 s joins the previous shot. In `/story`, its "3–5 scenes"
are groups of these shots (a 30 s story has ~8–12 shots). Every shot keeps a slow camera move (push-in, orbit 5–10°, or drift) — nothing ever stands still.
1. **Hook (0–2 s)**: the object in use, 3/4 hero view, whole object in frame (~70–80 % of the width), lit by the key light.
   Caption = the question, key word boxed ("no battery?").
2. **"It's not what you think"** (optional): the common guess, shown and crossed out or contradicted.
3. **Inside**: the object alone, closer, the shell goes x-ray, the hidden part lights up, labels + a ruler.
4. **Mechanism**: the invisible force appears and does the job, step by step (1 step per shot), big number on the key step.
5. **Calm proof (optional, light studio)**: `S.setMode('light')` for one clean shot: a graph, the part on a white table, a
   comparison. Switch back to dark for the payoff.
6. **Payoff**: back to the hero view, the thing works (light turns green, gate stays quiet, door unlocks). The answer in one
   short caption.
As a single animation (`/how-it-works <topic>` alone): shots 1, 3, 4, 6 in about 8 s. In `/story`: the script's sentences decide the
shots; a story here may be **25–60 s** (overrides /story's 35–55 word limit: 70–140 words), still one idea, no filler.

## Captions (from the kit — do not restyle)
`captions([{ t0, words: [[word, start, key?], …] }, …])`: one entry per spoken phrase (3–7 words; this wins over /story's 2–5), each word turns from grey to
white at its start time, ONE key word per phrase gets the blue selection box. In `/story`, build the list from `words.json`
(group words into phrases at commas/sentence ends; `t0` = first word's start). Captions sit at the top (y 210–420); keep the subject
below y 440.

**Numbers in the script:** write them as words the voice says ("over thirteen million times a second") so each spoken word matches
words.json one to one; show the exact figure on screen with `makeBig` ("13.56 million", "13.56 MHz · ISO/IEC 14443").

## Camera and framing
**Fill the frame with the subject, not with decoration:** in every shot the subject (or the part the shot is about) spans at least
75 % of the frame width and its centre sits between y 750 and 1250. The dark floor may stay empty below it (this replaces /story's
"fill the frame" rule); never leave the subject small in the middle of black space. Closer is better than safer.
FOV 24–28°. Fit the subject by distance, not by FOV. Check every shot's first and last frame: nothing important cut off, the subject
centre between y 700 and 1300, labels and ruler inside the frame. Use quint in-out (`eio`) for camera moves, `eout` for arrivals.

**Tall or long subjects** (a gate, a fridge, a car, a 45 mm label): don't force the 75 % rule on the long side. Show tall things in a
3/4 view from a slightly low camera so they fill the height between y 450 and 1650 (captions stay clear above), and turn long flat
things diagonally across the frame. Big number + tall subject: put the number beside the subject (left column), not above it.
**Several scales in one story** (a 1.5 m gate, a 4 cm tag, a counter): build each as its own set at its own scale, far apart in the
scene (e.g. 200 units), and move the camera between them on the cuts; pass the set's size to `studio({ scale })` once (the biggest),
and keep the small set lit by moving `S.key`/`S.rim` with the camera on those shots.
**Floor glare:** if a camera behind the subject sees the key light's hot spot on the floor, lower the camera or move `S.key`.
**Canvas text:** use "Inter" for anything drawn on canvas textures (screens, labels, printed parts); mono only in the overlay.
**Fields:** `fieldLines(parent, centre, { axis, both })` — `axis` = the direction the field leaves the source (a gate's antenna faces
sideways: `V(1,0,0)`), `both: true` for a bar magnet or strip (field on both ends). Use `note(text, a, y)` to move the note off the subject.

## Self-check before you finish
Render stills at t = 0, the middle of every shot and each cut ± 0.1 s (`node <skill>/scripts/export.mjs <file.html> --stills …`), move them
into `<folder>/checks/` (keep them, the user may review them; this replaces /story's "delete the stills") and LOOK at each:
subject whole and readable, printed text on objects readable, captions not covering the subject, labels inside the frame and not
overlapping, at least one proof number, a note on every non-literal picture, no console errors. Fix and re-check before you finish.
