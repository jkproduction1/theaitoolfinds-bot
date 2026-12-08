# /simulate — real physics, real numbers

A cinematic simulation where the motion is **computed, not animated**: gravity tears a comet apart, fragments fall on real orbits, a
plume rises under real surface gravity, an asteroid slows in the atmosphere, a blast front spreads. A clean sci-fi HUD shows the live
numbers from the simulation, and they land exactly on the words the voice says.
Use it for impacts, collisions, orbits, explosions, eruptions, tsunamis, "what would happen if X hit Y" (Shoemaker-Levy 9 and Jupiter,
a Tunguska-size rock over a city, the Moon at half the distance, a bullet vs a cannonball in a vacuum). Not for history stories
(documentary), everyday objects (how-it-works) or body/chemistry (flat-science).

**The look and the physics come from `simulate-kit.js` (in this folder). Always use it. Never restyle what it draws.**

## The page (exactly this)
```html
<!doctype html><html lang="en"><head><meta charset="utf-8"><title>…</title>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js"}}</script></head><body>
<script type="module">
/* 1. paste the WHOLE simulate-kit.js here, unchanged */
/* 2. const WORDS = [...words.json...], SCRIPT = '...' (single animation: your own word list, ~0.35 s per word) */
/* 3. physics (run once at load, store snapshots), scenes, shots, render(t) */
</script></body></html>
```
Order: `page()`, `const S = simStudio()`, build one `THREE.Scene` + camera per place (space near the planet, the comet's own frame, the
limb of the planet, the city from 38 km away…), run the physics once and keep snapshots, `const cap = captions(WORDS, SCRIPT, ['twenty-one', 'sixty', …])`,
then `start(t => { cap(t); hud.clear(); /* pick the shot, update bodies + camera + hud */ S.draw(scene, cam, t, { flash, fade }); }, DURATION)`.
`DURATION` = last word's end + 1.4 s; `fade` = the last 0.6 s.

## What you build (and only this)
1. **The physics first, from real data.** Look up the numbers (NASA fact sheets, JPL, peer-reviewed estimates; two sources) and write
   them with their source in the HTML header comment. Then compute: `leapfrog` for anything moving under gravity (tidal break-up = many
   test particles of a small body on its real orbit; fragments = same orbit shifted by their real arrival times), `ballistic` for plumes,
   ejecta and eruptions (surface gravity of that body), `entry` for anything falling through Earth's air, `sedov` for blast fronts,
   `megatons(m, v)` for energies, `escapeSpeed(body)` for impact speeds. Run it at load (a few seconds is fine), store snapshots, and
   interpolate in `render(t)`. Never keyframe what physics can compute. If the real event is not known precisely, say "estimate".
2. **Bodies:** `planet(canvas, R, { sun, atmo, detail })` with a hand-painted equirectangular canvas (bands, oceans, craters; real
   colours), `decals()` for scars/craters/burn marks that appear over time (`uRev`), `starfield()`, cities as instanced boxes with lit
   windows, water as a shader. Keep real proportions; when something would be invisible at true scale, say so in the note
   ("PARTICLE SIZE EXAGGERATED", "HOLE WIDTH EXAGGERATED").
3. **Particles:** `particles(scene, n, scale, { dust, onTop, maxPx })`. Hot things = glow (additive), colour by temperature (white-hot
   → amber → dark red as they cool); smoke, debris and scars = `dust: true` (normal blend, can be dark), lit from the sun side; flashes
   and fireballs = `onTop: true`. Keep particles small (`maxPx` 20–40) so a crowd reads as structure, not a white blob.
4. **HUD (from the kit):** `hud.phys('REAL GRAVITY · N-BODY', '1,521 PARTICLES · DT 10 S')` says what is computed (top right, every
   shot); `hud.rows([['SPEED', '47.7 km/s', true], …])` 2–4 live values straight from the simulation (amber = the one the voice says);
   `hud.note('JULY 1992 · PARTICLE SIZE EXAGGERATED')` = date/place + honesty; `hud.bar(px, '100 km')` a scale bar computed by projecting
   two points (only when the scene is small enough to need one); `hud.label(1, toScreen(point, cam), 'IMPACT')`.
5. **Proof of scale:** at least one comparison drawn to scale (a dashed circle the size of Earth on a scar, a building next to a
   crater, Manhattan under a blast ring).

## The numbers must agree with the voice
This is the style's whole promise. Whenever the script says a number ("forty thousand kilometres", "sixty kilometres a second",
"twenty-one times"), the HUD shows that value (rounded the same way) **on that word**: map the simulation clock to the word times
(e.g. the closest approach happens at `WORDS[i].start` of "forty"), let a counter reach "21" by the end of the sentence, show the impact
speed when the voice says it. Never let a HUD row contradict the caption; hide a row until its value exists.

## Shots (the story grammar)
A new picture every 2–3.5 s, cut on the first word of a phrase; at each cut a 0.12 s white "data blink" (`flash`). The camera always
moves (slow push, orbit, follow the falling body, pull back to reveal scale). Typical 30 s story (75–90 words):
1) hook: the result (the planet with all its scars, the city with the blast ring) + a counter; 2) the setup in real time (the comet's
close pass, the rock entering the air); 3) the physics doing its thing (break-up, chain, entry glow) with live numbers; 4) the approach
and impact on the spoken speed; 5) the aftermath (plume height, blast radius) with the energy; 6) proof of scale (Earth circle, city
under the ring); 7) a wide closing shot.
As a single animation (`/simulate <topic>` alone): 3–4 shots in about 8–10 s (setup → impact → aftermath + scale), captions written by you.
In `/story`: 75–100 words; the rest of story.md applies except captions, transitions and frame-fill (this style keeps its own).

## Check before you export
Stills at the middle of every shot: is the subject in frame and big enough, do the particles read as structure, does every HUD
number match the caption at that moment, is anything clipped by a planet surface (glows must be `onTop`), is the planet sharp up close.
Fix, then export.
