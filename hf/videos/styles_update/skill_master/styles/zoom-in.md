# /zoom-in — one continuous zoom into the tiny world

Zoom into the thing the user named (text after `/zoom-in`), e.g. "a snowflake", "a drop of blood", "my phone screen".

## The rule
One **continuous** zoom, no cuts: 3–4 levels (e.g. object → surface → structure → molecule/atom), each level a separate small scene
placed inside the previous one, the camera's distance falling exponentially (`dist = d0 * Math.pow(dEnd / d0, p)`, p from 0 to 1,
with p easing to a brief slow-down at each level) so the zoom feels steady. Set the camera's near/far planes from the distance
every frame (the scene spans many orders of magnitude). Cross-fade each level in as the camera arrives (blur-in), fade the previous out.

## The look
- A scale readout with a small scale bar, bottom-left inside the safe area (mono font): "1 cm" … "100 µm" … "1 nm" — only real
  orders of magnitude for this subject.
- The headline shows for the first ~1.5 s, then fades so it doesn't cover the close-ups.
- Each level gets one label naming what we see. Soft depth-of-field feel: things far from the focus are darker/softer.

## The story (8 s)
- 0–1.2 s the everyday view. 1.2–6.8 s the zoom through the levels (~1.6 s each, short slow-down at each level so it can be read).
  6.8–8 s hold on the smallest level with gentle motion (vibrating molecules, flowing cells).

## Examples
`/zoom-in a snowflake` · `/zoom-in a drop of blood` · `/zoom-in my phone screen until you see pixels`

Duration: ~8 s (set `window.DURATION = 8` unless the user asks otherwise).

## 3D tech (three.js)
- Import map: `"three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js"`,
  `"three/addons/": "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"`.
- Renderer: `antialias: true`, `preserveDrawingBuffer: true`, `outputColorSpace = SRGBColorSpace`,
  `toneMapping = ACESFilmicToneMapping`, exposure ~1.0, size 1080×1920, pixelRatio 1.
- Reflections: `RoomEnvironment` + `PMREMGenerator`. Glow: `EffectComposer` + `RenderPass` + `UnrealBloomPass` (strength 0.4–0.8,
  threshold 0.8) + `OutputPass`; give the composer an MSAA render target (`samples: 4`) for
  clean edges. With shiny metal, lower `envMapIntensity` and light intensity so the solid object doesn't bloom. Call `composer.render()` at the end of `render(t)`.
- `RoomEnvironment` reflections only matter for standard/physical materials; skip them for pure shader scenes.
- Build with care from primitives: `ExtrudeGeometry` with bevels, `LatheGeometry` for round parts, `TubeGeometry` along
  `CatmullRomCurve3` for flows/wires, `InstancedMesh` for many small parts, `MeshPhysicalMaterial` (metal: metalness 1,
  roughness .25–.35; plastic: roughness .45, clearcoat .5). Planets, fire, water, plasma, clouds: small GLSL shaders with fbm noise
  driven by a `uTime` uniform set from `t`. Real proportions, rounded edges, no floating parts, no toy-like blocks.
- Labels: project the 3D anchor with `Vector3.project(camera)` every frame and place the HTML pill + leader line there.
- Framing: perspective camera FOV 24–30°. Fit the whole subject to ~80 % of the frame width in the widest shot; show long
  objects in a 3/4 view so they fit a tall frame and are recognisable in the very first frame.
- Cutaways: prefer cutting the casing open with a clipping plane (`renderer.localClippingEnabled = true`) or removing a wedge over
  stacking several see-through shells (they add up to a milky haze). Add a few ring/edge lines by hand where the shape needs them.
- Bloom washes out big bright surfaces: keep emissive colours of large glowing bodies moderate so they don't look bigger than they are.
- Text and labels live in the HTML overlay (the exporter captures it). If labels need their own column beside the subject, the
  subject may shrink to ~55–60 % of the width and shift to the other side.
- Bloom also washes out white or sunlit objects: keep light intensity modest and albedo slightly grey.
- Ribbons/planes seen from both sides need `side: DoubleSide`. Use `polygonOffset` on shells that sit on top of other surfaces
  (avoids flicker and moiré).

## How you work (always)
1. **Plan in 5 lines, show it, then build right away.** Don't wait for approval unless the request is truly ambiguous. The plan:
   the ONE idea, 3–4 beats with times, the headline (max 7 words, one key word), 3–4 labels, and the facts you rely on.
   Facts: well-established textbook / official-source facts only. **Never invent numbers**; if you are not sure of a figure, leave it
   out. Mark anything not to scale or time-lapsed as such ("not to scale").
2. Build ONE self-contained file: `zoom-in/<short-kebab-case-name>.html` (from the topic or name). No build step, no npm, no external
   images, models or videos. Everything is drawn in code. The only external files allowed are the scripts named in the tech section
   (if any) and Google Fonts.
3. Self-check (below), fix, then finish with 2 lines: how to preview it (`?t=3.2` freezes a moment) and how to export it (the
   `/export-mp4` skill from this pack if installed, otherwise a screen recording).
4. Expect 1–3 rounds of feedback from the user (camera, timing, colours, positions). That is normal: redraw, don't argue.

## The engine (exactly this, so it works first time and exports cleanly)
- Stage: a fixed **1080×1920** (9:16) element. In the normal view it is CSS-scaled to fit the window with a black letterbox. With
  `?export=1` in the URL it is NOT scaled (scale 1, top-left, `body{margin:0;background:#000;overflow:hidden}`), the cursor is
  hidden and the loop does not run (draw frame 0 once on load, or frame `t` if `?t=` is also given).
- Time: ONE pure function `render(t)` (t in seconds) sets and draws EVERYTHING from `t` only, synchronously. No state carried
  between frames, no `Math.random()` inside it (use a seeded PRNG such as mulberry32 when you build the scene). Every frame is
  reproducible.
- Expose `window.DURATION = <seconds>`, `window.renderAt = (t) => render(t)` and set `window.READY = true` when everything is loaded.
- Fonts: load with `<link>`, ALWAYS with a system fallback stack (`"Inter", system-ui, Arial, sans-serif`), and never let them block:
  (inside a `<script type="module">` or an async function)
  `await Promise.race([Promise.all(FONTS.map(f => document.fonts.load(f))), new Promise(r => setTimeout(r, 3000))])` where FONTS
  lists each face you use (e.g. `'900 80px "Inter"'`), then `READY = true`. (`document.fonts.ready` alone is not enough for canvas.)
- Normal view: a `requestAnimationFrame` loop calls `render(((performance.now() - start) / 1000) % DURATION)`. `?t=3.2` freezes on
  one moment. Key `R` restarts.
- Ending: finish on a **living hold** (the final picture stays, slow drift and small motions continue) of 1–1.5 s, then it simply
  cuts back to the start. Don't force things to fly back to the first frame. Anything periodic (rotation, scrolling, flicker) runs a
  whole number of cycles per DURATION; slow one-way motion (a planet turning a few degrees) doesn't need to.
- If your sandbox blocks the CDN or fonts, keep the URLs as specified (they work on the user's machine), test with local copies if
  you can, and tell the user.

## Craft rules (what makes it look premium, not like AI slop)
- **Nothing ever stands still:** a slow camera drift / push-in or a float on every layer, all the time. A "hold" means the framing
  stays while that slow motion continues. This background drift stays small (≤ 4 %); deliberate
  camera moves from the story (push-ins, pull-backs, close-ups) can be as big as the story needs.
- **Easing:** expo-out for arrivals, back-out for small pops (overshoot ≤ 3 %: constant s ≈ 0.9, not the default 1.70158), quint
  in-out for camera moves. Never linear, except continuous rotation or scrolling. Stagger related items by 40–160 ms; for many
  items keep the whole stagger under ~1.2 s.
- **One idea per shot, the subject big and close**, slow enough to follow at first watch. The moving thing must be obvious.
- **The first frame is the hook:** at t = 0 the subject is already on screen and recognisable, and the headline is at least half visible
  (its words start at t = -0.3 s, so the whole headline is in by ~0.6 s). Labels arrive later, when their part of the story happens.
- **Text:** headline at the top (y 170–420), 56–72 px, bold, max 2 lines, words rise in one by one; the key word sits in an accent
  box. Labels: short bold name + small mono sub-line, a 2 px leader line to a dot on the exact point they name. Labels never overlap
  each other or the key part of the subject (sort by y, min 110 px apart); if a label's point leaves the frame, fade the label out.
- **Safe areas:** everything important inside 70 px side margins and between y 160 and y 1650 (social apps put buttons and captions
  over the rest).
- **Honest and original:** no logos, wordmarks, brand fonts, mascots or characters of real companies, games, films or channels. Real
  places and objects are fine in your own drawing style.

## Self-check before you finish
If you can run commands, take real stills with the pack's exporter (`node <this skill folder>/scripts/export.mjs <file.html> --stills 0,2,4`)
and LOOK at them; otherwise walk through the frames in your head. Check 5
moments: 0.0 s, ~25 %, ~50 %, ~75 % and the final hold. The first frame already shows the subject, nothing is cut off by accident (a deliberate close-up may crop the subject), text readable
and not overlapping, the main motion is clearly visible, colours have contrast, nothing floats or clips through something else, no
console errors. Fix every failure before you finish.
