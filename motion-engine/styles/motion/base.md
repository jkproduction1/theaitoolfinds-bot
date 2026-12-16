# Motion Engine · Style "Motion" · BASE rules (v0.2, 2026-12-16)

Default style of Motion Engine: AE-level 2D/2.5D motion design, built in HyperFrames (HTML + CSS + GSAP → MP4).
These rules apply to EVERY Motion sub-style (saas, app, brand). The sub-style file adds only its story, layout and timing.
Every rule must be visible in the result; if a rule can't be met, say so instead of skipping it.

## Customer flow (keep it this simple)
1. Customer types `/motion <url or product name>` (optional: `· saas|app|brand · 1:1|9:16|16:9 · 10s|15s|20s`).
2. Read the site: name, what it does, who for, the one pain, 2–3 real features, a real proof number, logo, brand colour, font.
   If the customer gave no parameters, ask ALL of them at once in ONE short message, each with a pre-filled default they can
   just accept (Jan): length (15 s), format (9:16 / 1:1 / 16:9), sub-style (suggested), voiceover yes/no, music mood,
   CTA/URL, anything that must or must not appear, logo file + brand colour if not on the site.
3. Pick the sub-style automatically if not given (web service → saas, mobile app → app, no UI / brand film → brand).
4. Write motif + hero object + 3-sentence story, render 3 key stills, show them: the ONLY approval step.
5. Build, render, check every frame against the checklist, fix, re-check. The customer never sees a first attempt.
6. Deliver MP4 with sound. Defaults: 15 s, 1:1, music + sfx, no VO.

## 0a. Density (Jan)
A 15 s film is a whole STORY with tension → turn → release, and something changes every 0.5–0.9 s (≈ 16–22 states
in 15 s, like the references). Slow pacing with few beats = boring = fail. Use a time/progress device (a clock, a counter,
a deadline) to give the story drive.

## 0. What the viewer must feel
"That's exactly my problem… oh, this fixes it… I want it." Calm, premium, effortless. Never loud, never busy.


## 1. Inputs (from the customer or read from their site)
- Product name, one-line what it does, who it's for, the ONE pain it removes, 2–3 real features, a real proof number if any.
- Brand: logo (SVG if possible), 1 brand colour, font if known, real UI screenshots if any.
- Format: 1:1 (default for feed), 9:16, 16:9. Length: 15 s (customer default), 10 s (our showcase videos), 20 s.
- Missing inputs → ask once, briefly. Never invent features, numbers, customers or testimonials.


## 1b. Concept rules shared by all sub-styles (decide BEFORE any code)
1. **One visual motif from the name or the mechanic.** Orbit app → orbits; a delivery app → a route line; a finance app →
   a rising line; a notes app → a page fold. The motif lives in the background from frame 0 and becomes the logo lockup at
   the end. Write it down in one sentence.
2. **One hero object** that travels through the whole film and changes state (a card, a dot, a ring, a chip). The viewer's eye
   follows it; it is never replaced by a different object.
3. **Story:** defined by the sub-style file.
4. Write the VO/caption copy: max 3 sentences, ≤ 30 words for 10 s. Plain words. Every sentence starts a new visual state.
5. Pick 1–2 key words per sentence (the ones that carry meaning) → they get the hand-drawn highlight.


## 3. Composition & layout
- Safe margins 7 % of width on all sides; nothing important outside.
- Load `../principles.md` first (one dominant element per beat, reading time, attention, AE vs PowerPoint motion).
- Key-message beats (Jan): the phrase stands ALONE on a clean background, centred/optical centre, big, with its own
  animation; supporting visuals come after it lands. Feature beats: headline top (left or centre) + the UI/hero below.
  Centred text is fine when it moves; static centred text on a flat slide is the PowerPoint failure.
- Hero/UI area takes ~60 % of the frame below/next to the headline. One focal point at a time.
- Depth: 3 layers always (background motif, mid UI, foreground floating chips/particles), slight parallax between them.
- Never empty frames; never more than 3 UI elements fully readable at once.


## 4. Colour
- Exactly 3 named colours + neutrals, written at the top of the scene file and never changed per scene:
  `bg` (soft gradient of 2 close tints of the brand hue, with a faint radial glow and 2–3 % noise),
  `ink` (very dark tint of the brand hue, never pure black), `accent` (one warm or complementary colour for highlights,
  the alert state and the hero dot). UI cards are near-white with the brand hue at 3–6 % tint.
- Pastel icon tiles may use 3–4 desaturated tints of the palette; never rainbow, never pure saturated primaries.


## 5. Typography
- One sans family (customer font or Inter/Manrope/Plus Jakarta), weights 600 for headline, 400–500 for UI.
- Headline size: 1:1 ≈ 5.2 % of width, 9:16 ≈ 7 %, 16:9 ≈ 3.8 %. Tracking −1 % to −2 %. Line height 1.15.
- **Word-by-word reveal:** each word enters from blur(12px)+opacity 0+y 8px → sharp in 0.35 s, `power3.out`, stagger by the
  spoken rhythm (≈ 0.12–0.2 s per word). Unspoken future words are NOT shown as ghosts.
- **Hand-drawn highlight** on key words: an SVG ellipse or underline in `accent`, slightly imperfect (2 overlapping strokes,
  start and end don't meet), drawn with `strokeDashoffset` in 0.45 s `power2.inOut`, 0.1 s after the word lands.
- When a sentence ends, the whole line blurs out (0.25 s) while the next first word is already arriving (overlap 0.1 s).


## 6. UI design (must look like a real, well-designed product)
- Cards: radius 18–24 px (at 1080 px), 1 px inner border at 6 % ink, 2-layer shadow
  (`0 2px 6px rgba(ink,.06), 0 24px 48px -12px rgba(ink,.18)`). Real-looking content: dates, times, labels, small avatars
  as initials. No lorem ipsum, no fake brand logos of other companies.
- Use real UI screenshots of the customer's product when supplied; otherwise build UI in HTML/CSS (never images of UI).
- Icons: simple 2 px line icons on soft tiles. Numbers in tabular figures.


## 7. Motion rules (the AE part)
- **Nothing ever stands still.** Background motif drifts (rotation 2–4°/s or slow parallax); the whole stage has a slow
  "camera breath" (scale 1.00 → 1.04 over each act, `sine.inOut`).
- Arrivals: `expo.out` 0.5–0.7 s for big moves, `back.out(1.6)` 0.35 s for small pops (overshoot ≤ 3 %).
  Exits: short, 0.2–0.3 s, `power2.in`, with blur(6px). Always overlap the next arrival by ~0.1 s.
- **Object continuity:** the hero object morphs (position, size, radius, colour) from one state into the next with FLIP-style
  tweens; never cut from object A to object B. Transitions are motivated by the hero object's motion (it flies, and the
  next scene is where it lands).
- Stagger groups (calendar cells, list rows) 0.03–0.05 s, from the hero object outward.
- Counters/clocks/times roll like odometers; check marks and lines draw on with strokes.
- Alert state (the pain moment): accent colour + a single soft pulse (scale 1 → 1.06 → 1, 0.4 s), never shaking.
- Motion blur feel: fast moves get a temporary blur(4–8px) in the travel direction during the fastest 30 % of the tween.
- Render at 30 fps (60 fps for 16:9 hero films if asked), no frame blending.


## 9. Sound (planned per event; the model can't hear, so write it down)
- Music: one soft, modern bed (no vocals), ducked −8 dB under VO if there is VO; −14 LUFS integrated final mix, TP −1 dB.
- SFX per event, felt not heard (≈ −24 to −30 dB): soft pop on card arrivals, tiny tick on counters/check marks, airy whoosh
  on hero-object flights, a gentle "chime" on the logo lockup. No clicks on every word.
- VO optional (ElevenLabs): calm, confident; captions are always the on-screen headline, never a second caption track.


## 10. Never (instant fail)
- Centred text on a flat background ("PowerPoint"). Hard cuts between unrelated layouts. Linear easing.
- More than 3 colours + neutrals; neon on pastel; drop shadows that are grey instead of tinted.
- Elements that pop in without easing or stop dead; anything still for > 0.5 s.
- Generic stock-like icons in random colours; emoji; fake reviews, fake numbers, logos of other companies.
- Slow outro or a logo that sits alone for > 1.2 s.


## 11. Done checklist (check on rendered frames, every 0.25 s + every transition)
- [ ] Motif visible at frame 0 and becomes the logo lockup.
- [ ] One hero object followed through all acts; no unmotivated cut.
- [ ] Every spoken/written word appears word by word; key words highlighted (max 2 per sentence).
- [ ] 3 colours only; text inside safe margins; nothing overlaps or is cut off.
- [ ] No frame where nothing moves; no element stops dead.
- [ ] Pain moment is specific (time/number); proof line is real.
- [ ] Mix −14 LUFS, TP ≤ −1 dB; sfx subtle.
- [ ] Length within ±0.3 s of the target; ends ≤ 0.6 s after the last element lands.


## Open questions for Jan
1. VO by default, or silent + music? (current default: no VO)
2. Anything from your AE practice to add (easing curves, typical durations, blur-in, motion blur)?
