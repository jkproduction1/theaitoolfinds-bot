# /flat-science — glowing flat-vector science

Explain the question the user gave (text after `/flat-science`), e.g. "why onions make you cry".

## The look
- Deep purple background (#1b1240 → #2b1a5e gradient) with a faint network of dots and lines for depth, floating particles.
- Simple rounded shapes in 3 flat tones each (base, shade, highlight), soft glow (`shadowBlur` or additive circles) on everything
  that is active. Accent colours: mint #6ff0c4, pink #ff6fae, yellow #ffd35a.
- Bold white headline with one coloured word; pill labels with a thin leader line.
- A slow camera push-in on the scene (not the text), about 4 %.

## The story (6 s)
Show **cause → effect** in 3 steps with colour and light travelling from one to the next (particles, glowing paths, a pulse).
0–1.2 s the setup, 1.2–4.8 s the three steps (labels pop as each happens), 4.8–6 s the result glows, living hold.

## Examples
`/flat-science why onions make you cry` · `/flat-science how caffeine wakes you up` · `/flat-science why tattoos last forever`

Duration: ~6 s (set `window.DURATION = 6` unless the user asks otherwise).

## 2D tech (canvas)
- One `<canvas width=1080 height=1920>` with a 2D context, drawn completely inside `render(t)` (clear, then paint back to front).
  All text is drawn on the canvas too (no HTML overlay needed).
  Optionally a second offscreen canvas for textures you generate once at start (paper grain, brush strokes, halftone, noise).
- Write tiny helpers: `ease` functions, `lerp`, `clamp`, `seg(t, a, b)` = 0→1 progress between a and b, seeded PRNG.
- Fonts from Google Fonts only (loading rules in the engine section below).
- Draw shapes with paths and gradients, not emoji or clip-art. Shadows via `ctx.shadowBlur` sparingly (it is slow).

## How you work (always)
1. **Plan in 5 lines, show it, then build right away.** Don't wait for approval unless the request is truly ambiguous. The plan:
   the ONE idea, 3–4 beats with times, the headline (max 7 words, one key word), 3–4 labels, and the facts you rely on.
   Facts: well-established textbook / official-source facts only. **Never invent numbers**; if you are not sure of a figure, leave it
   out. Mark anything not to scale or time-lapsed as such ("not to scale").
2. Build ONE self-contained file: `flat-science/<short-kebab-case-name>.html` (from the topic or name). No build step, no npm, no external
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
