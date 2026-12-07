# /paper-collage — the viral paper-collage explainer look

Explain the topic the user gave (text after `/paper-collage`) as a full-screen paper photo-collage.

## The look
- Layered depth: sky, far and near background, a blurred foreground strip; everything looks cut from printed paper (halftone dots,
  slightly desaturated print colours, a white sticker edge and a drop shadow on cut-outs).
- One big cut-out subject, drawn by you in a photo-collage style (shapes + gradients + halftone; no real photos).
- A huge serif headline ("DM Serif Display", fallback Georgia) that sits BEHIND the cut-out, one orange label, hand-drawn marker lines/arrows
  (draw with jittered strokes), and 3 torn cream paper tags taped on, with yellow highlighter on the key word.
- Paper grain over everything, slow parallax between layers, **stop-motion wobble at 12 fps**: cut-outs and tags jitter by ±1.5 px and ±0.3° from a
  seeded noise of `tq = Math.floor(t * 12) / 12` (smooth moves like the parallax stay on real `t`).

## The story (6 s)
Animate the ONE thing the fact is about (a water line falling, a tower tilting, a crowd growing). 0–1 s the scene, 1–4.5 s the
change with the tags arriving one by one, 4.5–6 s the payoff tag + hold with parallax.

## Examples
`/paper-collage why the Dead Sea is disappearing` · `/paper-collage why Pisa's tower doesn't fall` · `/paper-collage why planes don't fly straight`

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
2. Build ONE self-contained file: `paper-collage/<short-kebab-case-name>.html` (from the topic or name). No build step, no npm, no external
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
- **Text:** the headline is the big serif one described in the look (120–200 px, partly behind the subject: at most ~15 % of
  its letters hidden, every word still readable). The 3 torn tags ARE the labels (each with a 2 px leader line to a dot on the point
  it names); the orange label is the payoff line that arrives last. All text is drawn on the canvas.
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
