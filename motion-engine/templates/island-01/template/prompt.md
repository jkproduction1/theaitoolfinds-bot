# island-01 · locked recipe (Motion Engine)

**Locked (never changes per customer):** layout, scene order, timing, every easing curve and spring, camera moves, motion blur,
the sfx plan (only re-timed if the VO moves), loudness (-14 LUFS, TP <= -1), safe zones (90 px sides, nothing important below y 1500).
**Variable (from `brands/<brand>.json`):** brand name, accent colours, all on-screen texts and numbers, the VO script, voice, music track.
Copy fits the limits of the reference brand file (same number of items, similar lengths); if a text is longer, shorten it, never shrink the type.

## Build
1. `frames/scene.html` = the film (window.setT(t), deterministic). Put the brand values in, check stills: `python3 stills.py frames/scene.html <dir> <times>`.
2. VO: add {name, text, voice_id} to `data/voice_queue.json`, dispatch `voice-samples.yml`, fetch `voice-samples/<name>.mp3/.json` from the videos branch.
   Cut ONLY inside measured silences (ElevenLabs word timestamps are ~0.15 s early), place each sentence on its beat: `film/vo.py`.
3. Render: `python3 film/render.py` (real sub-frame motion blur), mix: `film/mix.sh renders/<name>.mp4` (sound/plan.json).
4. Show Jan stills first, then the film. Unofficial spec ad = caption line, never a logo.

## Prompt for a new brand
"Make the island-01 film for <BRAND> (<website>). Keep everything locked as in prompt.md; fill brands/<brand>.json with the same fields as the
reference brand (`calendly.json`), true to the brand, short and concrete; voice Sarah, music as the reference.
Send stills of every beat first."
