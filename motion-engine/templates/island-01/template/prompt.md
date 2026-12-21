# island-01 · locked recipe (Motion Engine) — WIRED: the scene reads only frames/brand.js

**Locked (never touched per customer):** frames/scene.html (layout, the 8 morph states and their times, sizes, spring, motion blur,
light/dark switch, cursor path, camera push), film/render.py, sound/plan.json timings, loudness, safe zones.
**Variable:** one file `brands/<brand>.json` (see `brands/calendly.json`; limits in `template/card.json` "slots", enforced by tools/brand.py).

## Beats (fixed film times) and what the customer's product puts in them
| t | beat | slot |
|---|---|---|
| 0–1 | the moment (two words) + tile counts up | open.word_a, open.word_b, open.number |
| 2.0 | dark widget: a list of 3 things of the day, first one with 2 people + an action | list |
| 3.75 | 4 choices, the cursor hovers and picks one | choice |
| 5.85 | confirmation pill (accent colour) | confirm |
| 7.0 | green action pill | action |
| 7.75 | live bar with 4 icons + 2 people + title + timer | live (icons: mic, cam, screen, end, pin, chat, phone, card, star, check) |
| 10.0 | share pill types itself, button -> done, a toast lands | share |
| 12.75 | the widget becomes the brand pill + tagline | end (name, tagline, optional logo file) |

## Build (agent)
1. Write `brands/<brand>.json` for the customer's product (same fields as calendly.json), then
   `python3 motion-engine/tools/brand.py island-01 brands/<brand>.json` (refuses texts that are too long).
2. Stills of every beat to the customer: `python3 stills.py frames/scene.html <dir> 1.5 2.9 4.95 6.4 7.3 8.6 11.6 14.2`.
3. VO: 7 sentences, one per beat ("vo.text"); voice queue -> mp3; `python3 motion-engine/tools/vo_place.py <take.mp3> 7 <vo.beats> 15 film/assets/vo_<brand>.mp3`.
4. `python3 film/render.py 15` -> set "vo" in film/sound/plan.json -> `film/mix.sh film/renders/<brand>.mp4`.
If the product has no natural "list / choose / confirm / act / share" flow, use another template instead of bending this one.
