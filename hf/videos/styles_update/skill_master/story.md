# /story — a finished video from one topic

Turn the topic the user gave (text after `/story`) into a finished vertical video: script → voice (optional) → scenes with captions → MP4.
Work in a new folder `stories/<short-kebab-name>/`. Do the steps in order and don't stop for approval between them unless something
is truly unclear; the user wants a finished video, then gives feedback.
The style is the name after `|` (e.g. `/story why the Titanic sank | documentary`); without one, pick the best fit (Step 2 lists them).
Anything else the user wrote (length, mood, language, what to show first or end on, "use my voice") is a wish: follow it as far as the
style allows, and say in one line if something can't be done.

## Step 1 — Script (save as `script.txt`)
- 35–55 words, plain spoken English (or the user's language), short sentences, contractions. **Exception, `| how-it-works`:** 70–140 words
  (25–60 s) and the shot grammar in `styles/how-it-works.md` (hook question → inside → mechanism step by step → proof number → payoff).
  **Exception, `| documentary`:** 60–100 words (25–40 s), a true story told in time order with dates, places and concrete details the
  viewer can SEE (the year → the place → the people → the key detail → the method → the turning point → the ending); see `styles/documentary.md`.
- Structure: **hook** (a question or a surprising claim, max 9 words) → **3 beats**, each ONE thing the viewer will SEE → **payoff**
  (the answer or twist in one short sentence). No "hey guys", no "in this video", no filler, no call to action unless the user asks.
- Facts: only well-established ones you are sure of (check with a web search if you can). **Never invent numbers.** Round and
  hedge honestly ("about", "millions"). If the topic is a myth or uncertain, say so in the script.
- Split the script into 3–5 scenes at sentence borders and note for each: what is on screen and what moves.

## Step 2 — Voice (optional)
- If the environment variable `ELEVENLABS_API_KEY` is set or a file `elevenlabs-key.txt` exists in the work folder, run
  `node <this skill folder>/scripts/voice.mjs stories/<name>/script.txt` (optional: `--voice <voice_id>`). It writes `voice.mp3` and
  `words.json` (`[{"word","start","end"}]`, seconds) next to the script. Never print, log or copy the key.
- If the user gave their own voice file (dropped an MP3, or put `voice.mp3` in the folder): use it. With no `words.json` next to it,
  make one from the audio with `scripts/align.py` (see `help/voice.md`, way 1).
- No key and no files: skip the voice. Make `words.json` yourself with estimated times (about 2.7 words per second, a 0.25 s pause
  after each sentence) so captions still pace the video. Tell the user at the end how to add a voice (`help/voice.md`).

## Step 3 — Scenes (ONE file: `story.html`)
- Pick the style: the one the user named, else the best fit — `paper-collage` (history, geography, "why is…" documentaries),
  `flat-science` (body, chemistry, how things work inside), `painted-story` (historical events, drama), `documentary` (true stories: history, mysteries, heists, escapes, disasters — cinematic, premium), `simulate` (impacts, collisions, orbits, explosions, "what if X hit Y" — real physics, live numbers), `how-it-works` (how an everyday object or machine works: cards, gates, locks, appliances, cars), `explain-3d` / `x-ray` /
  `scale` / `what-if` / `deep-dive` / `zoom-in` (machines, space, size, hypotheticals). Read `styles/<name>.md` in this skill folder and follow its look, tech and engine rules **exactly**
  (1080×1920 stage, pure `render(t)`, `window.DURATION`, `renderAt`, `READY`, `?export=1`, `?t=`, font loading, safe areas).
- **The story skill overrides the style skill** wherever they differ: ignore the style's own duration, beat times, "plan in 5
  lines", output path, headline and final-message rules. Keep its look, materials, fonts, tech and engine.
- What changes for a story:
  - `DURATION` = end of the last word + 1.2 s. It plays once (no loop rules). Embed `words.json` inline. Caption text comes from
    `script.txt` (with its punctuation), matched to `words.json` by index; if the counts differ, stop and fix that first.
  - **One world, several scenes.** Same palette, same subject, same camera language across scenes; move between scenes with a
    camera move, a wipe in the style's own material (paper slide, brush wipe, glow pulse) or a morph — never a hard cut to black.
    A transition starts ~0.4 s before the scene's first word and is finished by that word. Nothing from a transition may pass
    through the caption zone. If a sentence is shorter than 1.5 s, merge it into the neighbouring scene.
  - Each scene shows exactly what its sentence says, and its key motion happens ON the key word (use the word's time).
  - **Fill the frame.** The picture is full-bleed (0–1920): the main subject sits big in y 180–1160 (at least 80 % of the width),
    and the world continues behind and below the captions (ground, water, foreground objects, texture with detail) — never a flat
    empty band in the lower third.
  - **`simulate` keeps its own captions, HUD and shot grammar** (the kit's `captions()` with amber key words, `hud.*`, a data blink at each cut):
    75–100 words, and every number the voice says must appear in the HUD on that word (see `styles/simulate.md`); skip the caption,
    transition and frame-fill rules below.
  - **`documentary` keeps its own script shape, captions, typography and camera**: its structure (year → place → people → key detail →
    method → turning point → ending, 10–16 shots) replaces the hook/3 beats/payoff and 3–5 scenes; the kit's `captions()` replaces the
    caption rules (write the script so no phrase is a single word); its stamp + note + one tag/band may share the screen (overrides the
    label limit); its parallax wipes and straight cuts replace the transition rules; it fills the frame its own way.
  - **`how-it-works` keeps its own captions** (the kit's `captions()`, built from `words.json`) and its own scene rules; skip the
    caption, frame-fill and transition rules below where they differ from `styles/how-it-works.md` (it cuts between shots on the first word).
  - **Captions replace the style's headline.** Caption zone: y 1220–1500, inside the side margins. Spoken words in phrases of 2–5
    words (never a single orphan word; break at commas and sentence ends), max 2 lines of ~16 characters, bold, 66–74 px, in the
    style's font. Each word pops in at its `start` (rise 14 px, 0.18 s, expo-out; the very first words of the video are already
    visible at t = 0). ONE key word per phrase in the style's accent colour. The backing (paper strip, dark glass pill, parchment —
    whatever fits the style and stays readable over the scene) is drawn **per line and only as wide as the words already shown**,
    growing with them, so there is never an empty box. The phrase stays until the next one replaces it.
  - Besides the captions, keep at most 2 short labels on screen at a time (place names count), in the style's label look, and
    never over the caption zone.
  - Last scene: the payoff picture, then a living hold. No end card, no logo, no "follow" text unless the user asked.
- Self-check with real stills (`node <this skill folder>/scripts/export.mjs story.html --stills <times>`) and LOOK at them: t = 0, the middle of every scene, every scene change ± 0.1 s, the last
  frame. Captions never cover the key part of the picture and never leave the safe area; nothing flashes at scene changes.

## Step 4 — Export
`node <this skill folder>/scripts/export.mjs stories/<name>/story.html --audio stories/<name>/voice.mp3` (leave `--audio` out when
there is no voice; add `--music <file>` if the user gave a music track: it is mixed quietly under the voice). Output:
`stories/<name>/story.mp4`. Delete the still PNGs you made. Then give the user: the MP4, the script, 3 caption ideas for the post (hook sentence + 3 hashtags), and
one line on what to tell you to change.
