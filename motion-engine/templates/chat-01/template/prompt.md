# chat-01 · locked recipe (Motion Engine)

**Locked:** layout, scene order, timing logic (VO-anchored in build.py), every tween / easing, camera, sound plan, loudness (-14 LUFS),
safe zones (90 px sides, nothing important below y 1500). **Variable:** `brands/opentable.json` fields (name, logo/icon file, colour, texts,
numbers, VO script, voice, music). Keep the same number of items and similar text lengths; shorten copy, never shrink type.
Real logos only as the files the brand/customer supplies, unchanged (only scaled); spec ads on real brands say
"Unofficial spec ad · not affiliated" in the caption. Every number must have a real source.

## Build
1. Fill `brands/opentable.json`-style JSON for the new brand; put the logo file in `brands/`.
2. VO via `data/voice_queue.json` + `voice-samples.yml` (fetch from the videos branch into `film/assets/vo_raw.mp3/.json`).
3. `python3 film/build.py` (writes index.html, vo.mp3, sound/plan.json) -> render (`film/render.sh` or hyperframes) -> `film/mix.sh`.
4. Stills to Jan first, then the film.

## Prompt for a new brand
"Make the chat-01 film for <BRAND> (<website>). Keep everything locked as in prompt.md; fill the brand JSON with the same fields as
`opentable.json`, true to the brand, short and concrete. Send stills of every beat first."
