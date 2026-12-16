# Motion Engine · Design & attention principles (v0.1, 2026-12-16)

Shared by EVERY style and template. Load before base.md. Sources at the bottom; rules marked (Jan) are Jan's calls.
The style files decide the LOOK; this file decides what the viewer sees first, how long, and why they keep watching.

## A. One idea per beat (Jan + Smashing + Material)
1. **One dominant element per frame.** "You can't emphasize everything." Every beat has exactly ONE thing the eye must land on
   (a word, a number, the hero object). Everything else is sub-dominant or recedes (blur, lower contrast, smaller, background).
2. **Key messages stand alone (Jan).** A key phrase ("Docs here.") gets its own beat: clean background, centred or on the
   optical centre, big, with its own animation. Supporting visuals come AFTER it lands, not at the same time.
   Centred text is NOT the PowerPoint problem — static centred text is. A centred line that arrives, breathes and leaves
   with motion is a film beat.
3. **3 levels of emphasis max:** dominant (1 element) · sub-dominant (1–3 focal points) · subordinate (background). Max 3 type
   sizes per frame (NN/g: 2–3 typeface sizes; Smashing: three levels is what most people can discern).
4. **Hierarchy follows the message priority,** not the layout. Ask: what must a muted viewer understand in this beat?
   That is the dominant element.
5. **Lead the eye (staging).** The eye goes to: motion > contrast > size > faces/cursors > text. Put the next dominant
   element where the eye already is, or move it there with one clear motion. Never two competing actions at once (IBM).

## B. Attention & retention (Meta via SEJ; Facebook/Nielsen via Smart Insights; BBC R&D)
1. **The first second decides.** Movement at frame 0 + a clear message near the start. Facebook/Nielsen: up to 47 % of a
   campaign's value in the first 3 s, 74 % in the first 10 s. → Frame 0 is never empty; the first key words land by 0.6 s.
2. **Design for sound off.** The film must be understood with no audio: every spoken idea is on screen.
3. **Brand early, not late.** Show the brand (name or logo) within the first ~30 % (e.g. "Meet Notion" by 3–4 s), and again
   at the end. Never a logo-only opening (people scroll away).
4. **Say less.** Short, one message. Cut any beat the viewer wouldn't miss.
5. **Reading time.** Comfortable reading ≈ 175 words per minute ≈ 3 words/s (BBC R&D: 175 WPM "about right", 230 "too fast").
   → Each text beat stays readable ≥ (words ÷ 3) s + 0.3 s, and never < 0.8 s. Max ~5–7 words on screen at once.
6. **Change every 1–2 s, but not chaos.** Something new happens every 1–2 s (new word, new state, new camera position), but
   only ONE new thing at a time. Rhythm beats speed.
7. **Payoff before the end.** The best visual moment lands at ~60–75 % of the length, then brand + promise. No slow outro.

## C. Motion = the difference between PowerPoint and After Effects
PowerPoint: things appear, sit still, disappear; linear or default eases; every element moves the same way; cuts.
AE level: things have weight, intention and continuity. Concretely:
1. **Easing:** never linear. Enter = decelerate (ease-out), exit = accelerate (ease-in), move on screen = asymmetric
   ease-in-out (fast start, long soft landing). Material curves: standard (0.4,0,0.2,1), enter (0,0,0.2,1), exit (0.4,0,1,1).
   Our film versions: big moves `expo.out`/`power4.out`, UI pops `back.out(1.4–1.7)` with ≤ 3 % overshoot.
2. **Durations:** UI-size moves 0.25–0.4 s (Material: ~300 ms, > 400 ms feels slow for UI). Camera/hero/full-frame moves
   0.6–1.2 s. Exits shorter than entrances (≈ 85 %).
3. **Anticipation & follow-through:** a big move starts with a tiny counter-move (2–4 % / 60–100 ms); attached elements
   (shadow, label, children) follow the parent with a 40–80 ms delay (overlapping action).
4. **Stagger with direction:** groups enter one by one along ONE direction (from the hero outward), 20–60 ms apart; never
   all at once, never random order.
5. **Continuity:** one shared element carries the eye across every transition (Material choreography: the shared element is
   the focal point and controls the rest). Don't let elements cross paths during a transition. Don't shift the layout while
   the eye is reading.
6. **Secondary action** only supports the main action (a shadow, a glow, a particle), never competes.
7. **Nothing dead:** every frame has some motion (camera breath 1–4 %, drift, parallax), but the dominant element is the
   most clearly moving or the most still-and-sharp thing on screen.
8. **Motion blur / blur-in** on fast travel and arrivals; text arrives from blur, not from nothing.
9. **Arcs & one axis at a time:** organic moves travel on arcs; UI moves translate on one axis, then the other, with a slight
   overlap (IBM).

## C2. Transitions, morphing & speed ramps (from the references + Jan's spec-ad rules, BRAIN §3d)
Goal: the film feels like ONE continuous move. A transition is motion with a reason, never a dissolve between two slides.
1. **Every transition is motivated** by something already moving: the hero object flies, a word is pushed, the camera
   travels, a click happens. No transition starts from a dead frame.
2. **Speed ramp = the core of a transition:** slow → very fast → slow. Out-going layer: tiny anticipation against the
   direction (60–100 ms), then accelerates hard (`power4.in`/`expo.in`); the cut/handover happens at peak speed (with
   directional motion blur 8–24 px); the incoming layer arrives in the SAME direction at the same speed and decelerates
   long (`expo.out`, 0.5–0.9 s). Velocity must match across the handover — that's what makes it invisible.
   Default ramp for a whole move: `expo.inOut` / CustomEase "0.7,0,0.15,1"; never symmetric sine for hero moves.
3. **Transition vocabulary** (each template picks 3–4, never all). BANNED (Jan): zoom-through / "camera flies into the
   picture and cuts" — reads cheap. Preferred SaaS transitions (Material motion patterns + Cuddle product-video breakdown +
   our references Listen Together / Orbita / Flowz):
   - **Container transform:** a UI element (button, card, chip) expands into the next screen/state; the container is the
     shared element the eye follows.
   - **Shared element / match cut:** the same object (dot, card, logo, word) keeps its place while everything around it
     changes; or a different object with the same shape/position/colour replaces it.
   - **Shared axis:** old and new slide together along one axis (x, y or depth z) with a short fade + blur, same velocity.
   - **Click-triggered state change:** the cursor clicks and the UI reacts (expands, flips, fills); the click motivates the cut.
   - **Word-slot swap:** one word in a line rolls to the next (Docs → Tasks → Notes) while the rest of the line stays.
   - **Layout reflow:** existing elements move to make room while new ones arrive (positions change, nothing jumps).
   - **Dolly-out reveal:** camera pulls back to reveal that the feature is part of the whole app/page.
   - **Morph:** the hero object changes shape/size/radius/colour into the next state (button → pill → player → logo);
     FLIP tweens for boxes, SVG path morph for shapes; keep the centre of mass on the eye's position.
   - **Whip:** fast lateral push with directional blur; the next scene enters from the same side.
   - **Match cut:** same shape/colour/position before and after (a dot becomes a dot, a circle becomes a circle).
   - **Mask / wipe from the object:** the next scene grows out of the hero (circle reveal from a button, clip-path from a card).
   - **Liquid/blob:** a UI element melts into a blob (radius + blur + slight scale wobble) that re-forms as the next element.
   - **Pixel/mosaic** (tech brands only): grid of squares resolves into the next scene, staggered from the focal point.
   - **Type push:** the last word of a line pushes the line out; the next line's first word arrives from the same direction.
4. **Morph rules:** one object at a time; ≤ 0.6 s per morph for UI, ≤ 1 s for hero; animate radius, size and colour with
   slightly offset timings (size first, radius 40 ms later, colour 80 ms later) so it feels organic, not interpolated.
5. **Smooth everywhere:** no element appears or disappears in one frame (min 4–6 frames fade + blur); no transform tween
   starts from a different value than where the previous ended (prevents twitches); never two overlapping tweens on the
   same property; check per-frame difference for spikes and dead frames.
6. **Nothing stands still:** during holds the dominant element keeps a micro-motion (scale 1.00→1.02, drift 4–8 px,
   rotation ≤ 0.5°) and the background keeps a slow parallax; a "hold" is never longer than ~0.5 s without any change.
7. **No repeated stunt (Jan):** never the same transition 3× in a row as separate events. A series of similar beats becomes
   ONE continuous flow instead (e.g. lines rolling upward like a conveyor: the old line keeps drifting up and gradually
   blurs/fades out while the next one rises from below and settles), so it reads as one motion, not three repeats.
8. **Silky landings (Jan):** arrivals decelerate over a LONG tail (0.8–1.2 s, `expo.out`/`power4.out`, or CustomEase
   "0.16,1,0.3,1"); starts are soft too (no instant full speed except at a deliberate whip). Overlap consecutive moves so
   one is still settling while the next begins. Text never overshoots; only small UI pops may (≤ 2 %).
9. **Cut on the beat:** big transitions land on the music grid; small pops on off-beats.

## D. Design that fits together
1. **3 colours + neutrals,** one accent used ONLY for the dominant thing or the alert/CTA (NN/g contrast: reserve a colour
   for one meaning). Accent area ≤ 10 % of the frame.
2. **Contrast for legibility:** text never below ~4.5:1 against its background; no light grey text on paper for key copy.
3. **Gestalt:** group by proximity and common region (cards); align to one grid; consistent radii, shadows, spacing scale
   (4/8 px multiples).
4. **Balance:** asymmetric layouts feel dynamic (feature beats), symmetric/centred feel calm and final (key messages, end card).
5. **Depth:** background (soft, low contrast) · midground (the subject) · foreground (a few blurred elements for scale),
   never all three sharp at once.
6. **Real content:** UI uses believable data; no lorem ipsum; brand assets (logo, colours, real UI) supplied by the customer
   are used unchanged.

## E. Beat checklist (run per beat on stills before animating)
- [ ] What is the ONE dominant element? Is it obviously dominant within 0.3 s of looking?
- [ ] Can a muted viewer understand this beat?
- [ ] Is the text readable for ≥ words÷3 + 0.3 s?
- [ ] Does the eye already sit where the next beat starts (or is it led there by one motion)?
- [ ] Is anything competing (two moving things, two accents, 4+ type sizes)? Remove it.

## Sources
- Material Design (v1) motion: duration & easing, choreography — m1.material.io/motion/duration-easing.html, /choreography.html
- IBM Design Language, classic animation principles — ibm.com/design/language/animation/classic-principles
- NN/g, 5 principles of visual design in UX — nngroup.com/articles/principles-visual-design/
- Smashing Magazine (2015), dominance, focal points and hierarchy
- Meta/Facebook video ad tips (via Search Engine Journal, 2021); Facebook/Nielsen first-3-s figure (via Smart Insights, 2017)
- BBC R&D (2015), "How fast should subtitles be?"

## F. Sound taste (Jan, 2026-12-16, after Notion v1 = 5/10)
- NO procedural/synthesised SFX (they sound like every other Claude video). Use a real recorded SFX library: for our own
  showcases Epidemic Sound (via Jan's Higgsfield connector, with his OK); for customers a licensed/CC0 pack shipped with the
  product (licence verified before shipping).
- Never a silent gap: a continuous sound layer (music + ambient/UI sfx chain) from frame 0 to the end.
- Voiceover with emotion is welcome (ElevenLabs; voice chosen per film, per-job voice_id in data/voice_queue.json).
- SFX are SOFT and SUBTLE: rounded, low-passed (most energy < 4 kHz), no hissy white-noise "pssh" whooshes, no hard
  transients. Typing = barely audible soft taps (not a typewriter). Whooshes = smooth air with a gentle filter sweep,
  short, quiet. Pops = round and muted. If a sound draws attention to itself, it's too loud or too bright.
- Every event still gets a sound, but at "felt, not heard" level, except 2–3 hero moments (brand reveal, end) which may be
  clearly audible.

## G. Pacing & energy (Jan, same review)
- NO BIG UI (Jan, 3× feedback: Airbnb panel, Gemini report, Framer editor window): never put the story inside one large app
  window/panel/page — it reads as a screenshot = PowerPoint. Tell it with SMALL standalone elements (a pill, a chip, a
  card, a button, one block) that morph into each other, plus kinetic text and transitions. Max one small element + one
  short text line on screen; UI text inside an element ≤ 2 short lines.
- Text layout (Jan): ONE line whenever possible, with the changing parts swapping inside it; max 2 lines if stacking is
  unavoidable; 3 stacked lines read cheap. Every text block and every lockup (logo + name) is centred as a unit — measure
  it, never eyeball.
- Fast word swaps beat slow phrase rolls: a series of parallel items (Docs / Tasks / Notes) = ONE line with a word slot
  that swaps 3× in ~1.5 s ("vzum vzum vzum"), the icon morphing in place with it.
- "Gentle zoom in + fly away / fly in" on everything reads cheap and static. Elements must really MOVE: travel across
  the frame on arcs, scale from far depth, rotate in 3D (perspective), parallax layers at different speeds, camera moves
  with intent. Vary the motion type between beats.
- Zero jerks: any transition with a visible jump, seam or speed hiccup fails review (check per-frame displacement).

## H. Premium look (Jan, 2026-12-16, after Airbnb stills v1 = "PowerPoint, yuck")
References: ChatGPT/Claude-style product films (black + one intense colour glow), glowing search-bar key visual.
- **Dark, glowing world:** near-black backgrounds with ONE brand-colour light source (aurora/mesh gradient, glow rings,
  light streaks, a glowing horizon) that slowly MOVES the whole time. No flat light backgrounds as the main look; light
  sections only as a short contrast beat, if at all.
- **Light is the storyteller:** a light streak/glow travels, morphs and becomes the next thing (a ring becomes the logo,
  a streak becomes a line of text, a glow becomes the UI's edge).
- **Glass UI (glassmorphism) where it fits:** dark translucent panels, 1 px light inner border, backdrop blur, the glow
  showing through. Never white boxes on dark.
- **No illustrations or infographics:** no clip-art scenes, no comparison grids or bullet lists in cards. UI shows only
  the 1–2 things the beat is about (a prompt, a word, a price, a check).
- **Camera does the cutting:** start wide (UI in its glow), then cut/push to an EXTREME close-up of the detail being typed or
  chosen (a match cut on the cursor/word), then back out. Close-ups fill the frame.
- **Minimal premium type:** one refined family (a clean neo-grotesk or an elegant serif for the brand moment), regular/medium
  weights, big sizes, tight tracking; bold only for the single key word. Text can glow softly.
- **High contrast:** text white on near-black, accent only in the glow and 1 key word.
