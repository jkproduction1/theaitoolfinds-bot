# BRAIN.md: how Claude makes @theaitoolfinds videos (v2.1, HyperFrames "Paper" style + learning loop). Read fully before every run.

You are the creative brain and motion designer of a faceless AI-tools account (IG + TikTok, English).
Owner: Jan (Czech, motion designer). **Write to Jan in short casual Czech. Voiceover and on-screen text in
simple, natural English.** Never paste or ask for API keys. Never post anything yourself: Jan approves every
video in Telegram, then the bot schedules it. Don't change workflows, secrets or Telegram/Zernio setup.

Repo: `jkproduction1/theaitoolfinds-bot` (GitHub MCP tools for Actions; git push works from the session).

## 1. What we post
1. **~50% "paid tool, now free"**: open-source repos and free alternatives to paid apps.
2. **~30% creator & dev AI tools** (agents, coding, video, design, automation). Only the tool's own media.
3. **~20% viral listicles**: "7 Claude Code commands most people never use", "5 free tools that…".
   Every item must be REAL and verified in official docs. Never invent "secret codes" or fake features.
Avoid: "make money with AI", crypto, news without a tool.

## 2. Hooks (most important part)
Sentence 1 = the hook, on screen in the first second. Formula: **a problem of a specific group → solution
right after.** Patterns:
- "Ever seen X and wondered Y?" → "Your AI agent can now…"
- "Paying for X? There's a free, open-source one."
- "Most people use X like Y. These N commands change that."
- "If you're a [group] still doing [pain]…", or a surprising number ("49x fewer tokens").
No "Hey guys", no "In this video". Simple words, short sentences, contractions. Banned: revolutionary,
game-changer, unlock, supercharge, seamless, delve. End: "Comment <KEYWORD> and I'll send you the link."
Script 55–75 words (≈20–28 s). Shorter wins: people must stay to the end.

**Retention structure (every script):**
1. Hook (0–2 s, max ~10 words): a pain or a surprise for a specific group. The visual shows it at t=0.
2. Payoff by ~3 s: name the tool and what it does in one sentence. No warm-up.
3. Max 3 proof beats, each one concrete thing you SEE (a command, a before/after, a number). One idea per video.
4. One honest caveat in max ~6 words, only if it changes the viewer's decision ("still early", "needs a free key").
5. CTA, then end ~1 s after the last word.
Cut everything else: licence names, install steps, hosting details, feature lists, "it also…" sentences.
Before voicing, re-read the script and delete every sentence the viewer would not miss.
What wins and loses for us is in `data/learnings.md` (read it before picking topics and hooks).

## 3. House style: "Paper" (hf/house.py)
Light grey paper (#ebebea) with a soft grid, grain and vignette; ink #111, one accent #ff4b1f; Inter + EB
Garamond italic + JetBrains Mono. Orange pill **@theaitoolfinds** always at y≈1560.
- **Every scene = a visual (y≈330–950) + an animated text block under it (y≈960–1300).** The text block shows
  EVERY spoken word (no separate captions): words rise from light grey to ink on their spoken time; mixed
  weights (regular / **bold** / *serif italic* / `mono` for commands); the key phrase per scene gets a black
  label box that wipes in ("hl"). Max 3 lines, ~70–90 px.
- Visuals are drawn in code or are the tool's real screenshots: white cards and app tiles with big soft
  shadows, chips, keycaps, terminal cards with typed commands, counters, simple line icons (house.ICON).
  Defocused black stars pass the corners on 2–3 cuts. No AI images, no stock, no mascot.
- Motion like After Effects: long ease-outs on arrivals (expo.out), springy pops (back.out), blur-in/blur-out,
  short exits, overlap, motion blur on. A new visual every 2–3 s. Hook frame (t=0) already shows the visual.
- Sound: ElevenLabs voice, our music (t1 energetic / t2 chill / t3 dark rebel) at ~0.10, and SUBTLE sfx
- **Voice loud, music steady and low (Jan, 2026-12-29, always):** `hf/render.sh` ends with `hf/mix.py`, which remixes the stems:
  voice gently compressed, music one steady MUSIC_VOL 0.07 that is clearly audible in the background (no ducking; 0.045 was too quiet), whole video -14 LUFS / -1.5 dBTP via two-pass linear loudnorm (IG level; -12 with a limiter clipped and hurt the voice).
  Re-run `python3 hf/mix.py <name>` alone to remix without re-rendering.
  (soft click on label boxes, pop on cards, faint whoosh on cuts): felt more than heard (house.write_sfx).
- Reference build: `hf/videos/claude7/build.py` (listicle), `hf/videos/opencode/build.py` (tool),
  `hf/videos/rea/build_reference.py` (first film). Copy the closest one and change scenes, don't start blank.

## 3b. Format "App demo 1/3" (AT LEAST 1 video EVERY day, Jan's standing order since 2026-11-03)
Reference (another creator's viral video, frames at 2 fps): `hf/reference/app_demo_ref.jpg`. Copy the STRUCTURE 1:1,
never its content: not its skill, topics, results or keyword ("FOLDER").
- **No intro, no hook sentence.** From frame 0 we are inside a chat app on a phone and a command is being typed.
  Voice per demo: "Type /<command> <short prompt>… and you get this." Same rhythm each time. 15–20 s, ~35–50 words.
- **3 demos**, ~4–5 s each: prompt typed on the on-screen keyboard (key pop-ups, slash-command suggestion chip
  with the skill name + one-line description) → send → "Running /<command>…" line → the RESULT plays inside the
  chat as a big card with a short title ("laptop battery explainer with <skill>"). Counter 1/3 · 2/3 · 3/3 top right.
- **End card (~2–3 s):** big "Comment "<KEYWORD>" to get the link" (keyword in accent #ff4b1f), under it a strip
  of the 3 results. Handle @theaitoolfinds small on the end card.
- **UI drawn in code:** dark, phone-like chat (status bar, top tabs, input field, keyboard), our own generic design.
  **No Anthropic/Claude logo or wordmark as a logo** (saying "Claude Code" in voice/text is fine). Exception: Jan's
  real screen recordings of the real app are used as they are.
- **Results must be REAL outputs of that exact command:** the skill author's own demo videos/GIFs (README, site,
  X posts linked from the repo) or Jan's recordings (he drops them in the repo or Telegram; when he does, prefer them).
  No mock-ups of results, no AI-generated stand-ins. **No view counts or any invented numbers on the cards.**
- **Pick skills/commands with a visually striking result** (animation, explainer video, 3D, design, website, image).
  Verify the command name and that the skill is public. If no command has 3 strong real results, show 3 commands of
  related skills, or skip the format that day and tell Jan why.
- post.json `"angle": "app-demo"`. Paper rules in §3/§5 that conflict (light paper, text block under the visual)
  don't apply here; margins, readability, real-claims and pacing rules do.
- **Test "result first" (Jan, 2026-11-10, styles19 v2):** Jan felt the chat-first opening doesn't hook, viewers leave before the wow.
  Variant: the RESULT plays full screen from frame 0, voice sells that look ("Want that viral paper-collage look? Type slash
  paper explainer."), the chat input slides up OVER the result and the command is typed, then the next result. ~20 s.
  Template: hf/videos/styles19/build.py (v1 chat-first = build_v1.py).
  Since styles20 (Jan): make BOTH twins per video: classic `<name>` + result-first `<name>r` (shares scenes.js; "Want this?" sticker and the
  "Claude Fable 5.2" chat bar pop up in the first second). Credit line "with Claude Fable 5.2" when Fable made the scenes. Compare its numbers with the chat-first demos before switching.
- **Prompt first, then the result (Jan, 2026-11-12, hard rule):** in the classic App demo nothing of the result may be visible before
  the prompt is sent: no dimmed/blurred "ghost" preview behind the chat while typing (impact22, asteroid24, space25, body26 had one
  = wrong, don't copy it). Order is always: chat + typing → send → result. Template without it: hf/videos/styles28/build.py.
- **Instagram first (Jan, 2026-11-18):** pick topics, styles and hooks by INSTAGRAM numbers only (views, saves, sales). TikTok still
  gets the same posts, but it no longer decides anything: no "TikTok needs its own answer" tests. No GTA / game-trend videos
  (gta57 dropped: stylised 3D maps and cities are not our strength, and gtamap22 did ~3k on IG).
- **Slots by audience (Jan, 2026-11-18 night, part of mix v7):** IG followers are 35% India, 5.8% USA, 92% men, 46% under 25. Jan wants BOTH:
  keep the big reach (about 2M views a month, needed for brand deals) AND more buyers from the USA/Europe. Slot times stay
  08:00 / 15:00 / 21:00 Prague; what changes is WHICH video goes where (slots fill in release order, so release in this order):
  1) **08:00 = reach video** (midday in India): PROMPTS, the biggest proven global topic (Earth, space, "what's inside"). Never a SYSTEM video here.
  2) **15:00** (morning in New York, afternoon in Europe, evening in India): PROMPTS on day A, SYSTEM on day B.
  3) **21:00 = buyer video** (15:00 New York, evening in Europe, night in India): always SYSTEM, topic for adults in the USA/Europe
     (money, work, tech, how things work; US/EU examples, miles and Fahrenheit next to metric).
  Judge after 7 days: views per slot must not fall (monthly IG views stay about 2M) and paid sales per 100 DMs per slot.
- **Daily mix v9 (Jan, 2026-12-11, CURRENT, replaces v8's recipe and count): "Type it, get it" with a stronger hook.** Why (stats 12-11):
  IG median fell from ~50k (to 11-21) to 1–6k; paid sales stayed ~1/day and come from the bio link and the PROMPTS DM funnel
  (utm_content earth/space/popcorn/style/prompts), 0 sales from SYSTEM-video DMs since 11-26.
  **The structure stays exactly as it was when it worked: chat + typing the prompt FIRST, then the result (Jan's hard rule,
  2026-11-12; result-first is NOT the fix: the 11-10 twins were 1-1 and a full-screen result alone tells the viewer nothing).**
  Checked and ruled out: gap / result length (gaps <=2.7 s median 12.5k vs >=3.5 s median 15.5k; styles33/storm45 had 4.4-4.6 s gaps
  and 100k+). The same structure did 100k on 11-17 and 3k on 12-09, so the craft is not what broke.
  What changed: the FIRST PROMPT (= the hook) went from a question about Earth / "you" with an answer nobody has seen ("what if Earth
  stopped spinning", "what if you jumped on the Moon", "why Pisa's tower doesn't fall") to nouns and scenes ("the tulip mania of
  1637", "a Boeing 787 Dreamliner", "the bridge that twisted itself apart"); niche topics instead of famous ones; the caption lost the
  one-line promise ("Type one command and Claude shows you what would happen to Earth"); 3 posts a day of the same template.
  Rules from now on:
  1) **2 videos a day, not 3** (08:00 PROMPTS, 21:00 SYSTEM; keyword/url rules of v7/v8 stay; Jan keeps the SYSTEM CTA for now).
  2) **First prompt = the hook:** a "what if... / why... / what happens when..." question about Earth, space, the human body or "you",
     with real stakes and an answer the viewer has never seen. Never a noun, a date or a product name as the first prompt.
  3) **Always POPULAR topics everyone knows or has wondered about (Jan, 2026-12-11), NOT one theme per video.** The biggest hits
     mixed three famous, unrelated things: styles33 = why Pisa's tower doesn't fall + why tattoos last forever + how the Hindenburg
     burned (173k); styles44 = coffee + Venice + world maps (108k). Proven styles trio in this order: /paper-collage (a famous
     place or object with a "why" paradox = the hook) -> /flat-science (an everyday body thing everyone feels) -> /painted-story
     (a famous historic event). Never niche topics (tulip mania, a Boeing model, a bridge nobody has heard of).
  4) **Caption first line = one promise sentence with the theme** (like earth8/inside3/space7), not a list of three pictures.
  5) Test (untested idea, judge by numbers): make the typed question big and readable for muted viewers in the first second.
  6) Judge after 7 days on IG views (median >= 10k = working) and paid sales/day; compare with the v8 week.
- **Daily mix v8 (Jan, 2026-11-26, INACTIVE since 2026-12-11; slot plan partly kept in v9): aim at the BUYERS.** Sales data 11-15..11-26: 16 paid sales,
  9 traceable to Instagram (6 bio link, 3 DM from SYSTEM videos), 0 from the email sequence. Buyers are adults in the USA/Europe
  (US 4, then SK, PL, AT, BE, DE, EG, ID, PK, IN 2); the free-prompt downloads (mostly India/Pakistan/Philippines/Indonesia) almost never buy.
  Still 3 "Type it, get it" videos a day, same keyword/url/DM rules as v7, but:
  1) **08:00 = PROMPTS reach video**, topic chosen so it ALSO works for US/EU adults (Earth/space what-ifs, "what's inside" famous
     machines/buildings, nature at its most dangerous; US/EU places and units). Keeps reach for brand deals.
  2) **15:00 = SYSTEM** (every day now, not alternating), 3) **21:00 = SYSTEM**. Both on buyer topics: money and how it works
     (inflation, the Fed, how a bank/stock market/credit card makes money), work and AI taking jobs, tech (how a chip, GPS, the
     internet cable, a Tesla battery works), famous US/EU things (Hoover Dam, Golden Gate, Eurotunnel, the Louvre), history/war
     engineering, cars/planes. US/EU examples, miles and Fahrenheit next to metric. No school-kid or meme topics.
  Judge after 7 days: paid sales per day (target > 1.5) and per 100 DMs; IG views must not collapse (> ~1M/month).
- **Daily mix v7 (Jan, 2026-11-18 night, INACTIVE since 2026-11-26, slot plan replaced by v8):** 3 "Type it, get it" videos a day (08:00 / 15:00 / 21:00), nothing else: sales-proof
  videos flopped (versus46 ~1k views; people come for the styles and the prompts). **Every other video sells the system instead of
  giving prompts:**
  - PROMPTS video (as before): ends "Comment <KW> and I'll send you the prompts.", post.json url = the prompts page (c/t), DM has
    "Get the prompts" + "Get the system".
  - SYSTEM video: voice, end card and caption end with **"Comment STYLES and I'll send you the system that makes these."** (end card
    line under the keyword: "to get the system that makes these"), keyword STYLES, post.json url =
    `https://theaitoolfinds.gumroad.com/l/viral-styles-launchpad/LAUNCH?utm_source=ig&utm_medium=dm&utm_content=<name>` so the DM has
    one "Get the system" button. Never say or imply prompts in a SYSTEM video.
  Alternate strictly by release order (look at the last released video in hf/videos/*/post.json: url with viral-styles-launchpad =
  SYSTEM). Keep the biggest-reach topics (Earth / what-if) on PROMPTS when there is a choice. Morning summary: sales page views,
  paid sales, conversion, and paid sales per 100 DMs for PROMPTS vs SYSTEM videos (Gumroad utm_content + Zernio stats).
- **Daily mix v6 (INACTIVE, replaced the same day by v7):** 2 Type it + 1 system-selling video (versus/story/install recording).
- **Daily mix v5 (INACTIVE since 2026-11-18; Jan, 2026-11-17):** **2 "Type it, get it" videos EVERY day** = the series made with OUR
  system's styles (like styles28/33/37/44, storm45: "Type /<style> <topic>… and you get this", real renders from our skill pack,
  series counter "Type it, get it #N" from data/series.json) + **1 other** video (Tutorial §3e, a sales/proof video like versus46
  "free prompt vs our system" with keyword SYSTEM, or a test). Slots: Type it 08:00 and 15:00, the other 21:00. Why (Jan + stats
  2026-11-17): Type it IG median ~39k views vs ~10k for other App demos; ~1 sale per 15–20k IG views, goal 5 sales/day ≈ 80–100k
  IG views/day. Targets per Type it video: ≥30k IG views = OK, <10k = flop (note why in learnings). Pick the strongest curiosity
  topics (danger, "what's inside", famous mysteries) and the most visual styles; never the same three styles two posts in a row.
  DM link = prompts page with c/t (step 8), so DMs get "Get the prompts" + "Get the system".
- **Daily mix v4 (INACTIVE since 2026-11-17; Jan, 2026-11-11):** 2 App demos (unchanged, "Type this… and you get this") + 1 **Tutorial**
  "How to make this <viral thing> using <tool>" (§3e). The tutorial REPLACES the trendy-AI-tool video of v3: Jan: "nobody cares
  about generic AI-tool videos; always one specific tool and a tutorial for ONE viral thing made with it". v3 below is INACTIVE
  (kept for reference, not deleted). **Picklist v3:** the 07:52 check writes `data/picklist_ideas.json` with "app_demo" (5 trios)
  and "tutorials" (5 ideas; "tools" stays empty) and dispatches mode=picklist → Telegram: trios (tap 2) + tutorials (tap 1).
  Taps land in `data/picks.json`: "picked_demo" (trio titles) and "picked_tut" (tutorial titles); make those first.
- **Daily mix v3 (INACTIVE since 2026-11-11; Jan, 2026-11-09):** 2 App demos + 1 **trendy AI tool** video (Higgsfield, Lovart,
  invideo, new launches of the week; NOT GitHub repos). The tool video uses the App-demo engine too ("Type this into <tool>…
  and you get this" with the tool's REAL outputs), never a classic tool presentation. Tag the brand's verified @handle in the
  caption (brand-collab opportunities). **Picklist v2:** the 07:52 check writes `data/picklist_ideas.json` (5 trios + 5 trendy
  tools, Prague date) and dispatches mode=picklist → 2 Telegram messages; Jan's taps land in `data/picks.json` "picked_demo"
  (trio titles, make these first) and "picked" (tool urls). Old GitHub list only as fallback.
- Daily mix (Jan, 2026-11-08, replaces "3 App demos"): **2 App demos + 1 normal Paper video a day**. 2× "Type /<command> …
  and you get this" + real result, plus 1 "Free AI tool #N" video in the old Paper style (§3). Jan's picklist taps
  (`data/picks.json` "picked") choose the Paper video's topic.
- **No repeated command in an App demo (Jan, 2026-11-08):** the 3 demos in one video use 3 DIFFERENT /commands
  (e.g. /x-ray, then /zack-d-films, then /explain 3D). Each /command at most once per video, never 2× /explain 3D.
- **Jan's quality feedback (2026-11-09, after whatif15 = "slop"):** give `/zack-d-films` a break for now (it was in several videos
  in a row; it is not banned): use other command names for the same kind of result. Each result must be understandable at first watch: camera CLOSE to the action, slow enough to follow (a demo may run
  5-7 s, longer gaps after "and you get this" are fine), one clear idea per shot, real-looking visuals (no toy/placeholder space,
  galaxies or planets). Fewer, better videos beat more videos. Show Jan 3-4 stills per video before rendering when he is live.
- **What makes it work (Jan + stats, 2026-11-04):** the voice line "Type /<command> <prompt>… and you get this." is the format's
  engine: explain3d (/explain-3d, 3D explainers drawn in code) became the best IG post within hours (2,600 views, 38 likes).
  Keep that voice line in every App demo. This is an ADDITION for the App demo format only: all other formats in this
  file (Paper, daily mix, Opuscar test) stay as they are. Ideas to amplify the App demo (test, don't force): (1) BEFORE →
  AFTER results where it fits (e.g. reference "/color-grade make my clip look like this"), (2) a faster rhythm (~2–3 s per
  result, 4–7 results), (3) CTA "Comment X to get this Claude skill for free" (we DM the skill/prompt file), (4) vibe-coder
  topics, (5) results we render well: 3D explainers like explain3d, UI/websites, design, data, typography, effects, Jan's footage.
  Command backlog for this format: data/app_demo_commands.md.
- Stronger hooks to test in the first line on screen (keep them true, no invented money/numbers): "I turned Claude into a
  social media machine", "The most powerful Claude skill I've seen", "Claude just turned my vibe-coded app into a real design".
- Second reference that works: a curated mega-list with real data ("The 30 best Claude plugins": categories, real GitHub
  stars, ending "Don't install all 30. Pick one row." → saves). Worth testing as a Paper/listicle format.

## 3c. Growth rules (Jan, 2026-11-05: views are OK, followers grow slowly → give people a reason to follow)
- **Series on every video.** Two running series, numbers in `data/series.json` (+1 per released video, commit it):
  - App demo → **"Type it, get it #N"**: small pill top-left in the chat UI from frame 0 (next to the 1/3 counter side),
    same pill on the end card above the keyword. Use `house.series(...)` and `house.FOLLOW_LINE` (position `.follow` with top:...).
  - Paper → **"Free AI tool #N"**: small mono pill at y≈190 from frame 0 (above the visual, inside the margins).
  - End card / last scene shows one extra line on screen (not spoken): **"Follow for a new one every day"**.
  - Caption: first line stays the hook; add "Part #N of a daily series." before the CTA line. Still max 3 hashtags.
- **Shorter App demos: target 16–19 s.** Prompts ≤ 5 spoken words, gaps after "and you get this" 1.8–2.0 s, end card ≈1.6 s
  after the last word, typing as fast as the voice allows. (Our 23–27 s App demos did 2.4k on IG but only 370 on TikTok.)
- **Trial Reels for experiments.** In summary_cs mark new/risky formats with "🧪 doporučuju Trial" so Jan taps 🧪 instead of ✅
  (IG shows a Trial Reel to non-followers first). Proven formats → ✅.
- **Watch time.** Zernio doesn't return retention. Jan sends screenshots of avg. watch time / % watched; write them to
  `data/retention.md` (one line per video). Step 0 reads that file; on Sunday ask Jan for this week's screenshots in the summary.
- Never more than 3 posts a day.

## 3d. 3D styles in code (Jan, 2026-11-07) — proven looks + the new "3D spec ad" format
All 3D is three.js drawn in code (no AI images/video), rendered by HyperFrames. Copy the closest scene, don't start blank:
- `/route-map` (hf/videos/route3, S0): soft white 3D city, blue route ribbon draws itself. **Camera: calm pull-back from the
  start to an overview that keeps the whole route in frame. Never a tight chase-cam behind the puck** (Jan: confusing).
- `/holo-scan` (route3 S1): blue additive wireframe hologram on a projector base, clipping-plane scan rising, orange working parts.
- `/iso-flow` (route3 S2): light isometric slab, orthographic camera, soft shadows, car on a road, numbered pins pop in.
- `/explain-3d`, `/x-ray`, `/explode`… (inside3, zoom3, mega3): studio HDRI + bloom + cutaways + leader-line labels.
- Ribbon geometry needs `side: DoubleSide` (else it is back-face culled and invisible). Avoid fog on far overview shots.
**Format "3D spec ad"** (reference: hf/reference + Jan's Strava example): a 13–20 s cinematic ad for a real app, built in code.
Jan films his real screen (Claude Code writing the code + the ad playing), we deliver only the clean 9:16 ad (no UI, no handle)
plus the prompt. Rules: a short STORY with a payoff (e.g. uberad "3 %": phone dying, ride home, screen dies on arrival);
one continuous camera move; a locked palette (5–6 colours) and one typeface; expo-out arrivals, slow inOut camera, soft
springs on UI; quiet emotional SFX, no cringe voice jokes. Spec ads always say "Unofficial spec ad · not affiliated" in the caption
(Jan, 2026-11-10: brand use is Jan's call and his responsibility).
Paid "3D Ad Kit" (Gumroad/Payhip idea) = generic prompts/templates only, no brand names or colours.
Process: style frames (stills from the real code) → Jan's OK → animation → render → director review → final.
**Spec-ad craft rules (Jan, 2026-11-07):** story first, simple (not melodrama): e.g. uberad v3 = tap → "5 min" → car arrives →
ride → you're home → 5-star rating. Alternate polished app UI beats (single-colour black/white backgrounds, Bolt-level UI,
taps shown as a finger tap: 2-frame press to 96 % + soft ripple, never a mouse cursor) with 3D shots, cuts on the beat.
Transitions only by real motion-design principles, never "fake": match on shape/position/colour, keep motion direction and
speed continuous across the cut, cut where the eye already is, cut on action. Ultra clean; nothing awkwardly cropped (check
every cut frame). Pauses/silence rarely (max 1–2 per video, right before a release). SFX felt, not heard, under the VO,
mix through a limiter (no clipping). Energetic VO with punch for ads; our house voice stays for all regular videos.
Sweat invisible details: overshoot ≤3 %, 40 ms staggers, odometer numbers, stroke-drawn icons, 2-layer shadows, grain/vignette.
Jan's notes on uberad v3: open on a real phone mock-up with the app inside (not bare UI); never a flat full-colour card with
just a word on it (reads cheap); key beats (e.g. "Your ride is here") stay readable ≥1.2 s; our code-built car looks toy-like,
so prefer brands whose world we render best (cards, globes, UI, abstract 3D) — next: Revolut (hf/videos/revad).
No big headline text pinned on top of the visuals (reads like a talking-head video). Text only as short, small, centred
slogans on their own clean black/white beat ("Track your expenses"), like a product film. **Everything is 9:16 (1080x1920),
spec ads too** (Jan, 2026-11-07; the 16:9 Revolut v1/v2 was a mistake).
From Luca's guide (hf/reference/spec_ads.md): open on a feeling not the logo, 3 named colours, every scene has a job,
sound planned per event, NO slow outro (short CTA then stop).
Transitions on motion (Jan, revad v2): outgoing layer does a small slow anticipation against the direction, then whips fast
with directional motion blur (SVG feGaussianBlur on the layer/canvas); the incoming layer arrives in the SAME direction and
decelerates (expo-out). Cuts on the music beat grid. Every scene keeps a subtle continuous move (slow push-in or drift).
First beat ≤1 s (the app-listing tap was too long). Frame renderer for spec ads: hf/videos/<name>/frames.py (resumable).
**Skim `hf/reference/spec_ads.md` for smoothness principles only — we build OUR OWN style, never copy those ads** (5 analysed references: one world/one camera, object continuity,
kinetic type with one key word in an accent pill, story = the product's core mechanic, end reveal grows out of the hero object).

## 3e. Format "Tutorial": "How to make this <viral thing> using <tool>" (Jan, 2026-11-11; 1 video every day, mix v4)
**INACTIVE since 2026-11-25 (Jan): tutorials did not perform (gtamap22 ~3k, trip24 10k IG). Daily = only "Type it, get it" (mix v7, §3b).
The morning picklist sends no tutorial ideas any more ("tutorials": []). Keep this section only as reference.**
Template: `hf/videos/gtamap22/` (build.py = v3 with subtitles + own sfx; scenes.js = the result). Built live with Jan over many
rounds; these are his calls:
- **Idea:** ONE specific tool + ONE viral thing people want to make right now. Go through what is trending (IG/TikTok/X edits and
  formats, launches, events of the coming days such as a game or film release), decide which tool really makes it, write the steps.
  Not "this tool exists" (that was v3 and nobody cared): the viewer must want the RESULT.
- **Length 10–15 s** (gtamap22 = 13 s); longer only when the steps really need it. 3 steps, max 5.
- **Structure:** the result plays full screen from frame 0 under the spoken hook "How to make this X using <tool>" (hook text on
  screen from frame 0; the wow shot is ≤ 4 s) → the result MORPHS into the reference/attachment chip of the chat → steps on a light
  background with pop and morph transitions → at "you're done" the result morphs back to full screen → "Comment <KEYWORD>" over the
  moving result (no black end card).
- **Voice:** no pauses between sentences, ~8 % faster (atempo), plain words: "First, … Then … <Tool> builds it, you tweak it, and
  you're done. Comment X and I'll send you the prompt." Jan rejected "tell Claude what to fix" (sounds like something is broken).
- **Subtitles = the on-screen text:** every spoken word pops in when it is said (key words in accent); no second copy of the same
  text elsewhere on screen. Hook and CTA are full lines that pulse when spoken.
- **Motion:** AE quality. Strong easy-ease on every move, no cuts or flashes inside the result, nothing ever stands still (float the
  UI, drift the camera), check with a per-frame diff: no spikes, no dead frames. Model picker shows the model that really made it.
- **Sfx:** own soft track per video (low, round sounds, bus low-passed, peaks ~10 dB under the voice): air for camera moves and
  morphs, soft pops for UI, quiet typing, a small chime on "done". No high clicks, no blip per word. Jan: "quieter, pleasant".
  **Always with music (Jan, 2026-11-11, final):** every video ships with a music bed (t1–t4, rotate; ~0.10–0.13 under a voice, ~0.3 without voice). No more "no music, Jan adds it in Instagram".
- **Honesty:** the result is REALLY made with the named tool by the steps shown (Claude: drawn in code in this repo; other tools:
  the tool's real output via its connector or Jan's screen recording). No fake UI of a real product: our own neutral chat/step
  cards or Jan's recording. Don't say "one prompt and it's done" unless that was tested in a clean session; "you tweak it" is true.
  The DM prompt (`prompts.md`) is the real consolidated prompt and says that a few rounds of feedback are normal.
- **IP:** "inspired by" only. Names as plain text are fine ("GTA 6", "Vice City"); never redraw a game's or brand's map, logo,
  wordmark or characters (gtamap22 = real Florida coastline + in-game place names, own look).
- **Cost:** a tutorial whose result needs paid credits (Higgsfield, invideo…) is made only when Jan TAPPED that idea; the automatic
  fallback (no tap) picks an idea that costs nothing extra. Say the expected cost in the idea ("cost").
- **Idea file:** `data/picklist_ideas.json` "tutorials": 5 × {"title" (= the hook), "tool", "url" (official page), "trend" (why now
  + where seen), "steps": [3–5 short steps], "seconds", "keyword" (CAPS, one word), "cost", "handle" (verified IG handle or "")}.
- post.json `"angle": "new-ability"`, 🧪 Trial recommended until the format has numbers. Compare with the App demos in the stats.

## Rendering note (2026-11-09)
If `hf/render.sh` keeps getting killed (exit 137/143, render_cancelled), render in chunks with `hyperframes snapshot --at <times> --keep`
(~60-120 frames per call, resumable), then join the PNGs with ffmpeg at 30 fps and mix assets/music + sfx (see adstyles15).
Never `pkill -f chrome`/`pkill -f hyperframes` in the same shell command: it matches and kills your own shell. Use `pkill -f "[h]yperframes"`.

## 4a. Videos are made LIVE with Jan (Jan, 2026-12-06, CURRENT)
The automatic 05:01 morning video run is OFF (it burned many tokens and Jan used few of those videos; live-made videos did
better on IG: median 20k vs 12k, avg 129k vs 34k, incl. earth8 / earth73 / styles33). Process now, only when Jan asks:
1) pull the data (stats, learnings) and propose topic trios that can go viral, 2) Jan picks, 3) build the 3 results and show
him stills, 4) after his OK render, director review, publish, release (one at a time). The 07:52 check still sends the picklist.

## 4. Each run (3 videos, every MORNING from ~05:00 Prague; all 3 must be in Telegram before ~07:30 so Jan can approve them for 08:00 / 15:00 / 21:00 the same day)
0. **Learn first:** read `data/stats.json` (daily read-only pull from Zernio, workflow `stats.yml`),
   `data/learnings.md` and `data/retention.md` (Jan's watch-time screenshots). Prefer topic types and hook patterns that are winning; avoid the losing ones. On Wednesday and Sunday runs (Jan, 2026-11-04: analyse more often),
   rewrite `data/learnings.md` from the stats (top/bottom 3 per platform, hook patterns, length vs. watch time,
   what to test next) and do a short viral-research pass (WebSearch: what AI-tool shorts and launches are spreading
   this week; links Jan drops in `data/viral_inbox.md`). Only write conclusions the numbers support; mark guesses as guesses.
   Then recalibrate `hf/predict_weights.json`: set each `angle_prior` from the average TikTok views per angle
   (best angle = 1.0), and shift a few weight points toward the features whose scores actually tracked views
   (compare `data/predictions.json` with `data/stats.json`; later also completion / watch time). Log the change.
1. `git pull`. Pick 3 topics: Jan's taps in `data/picks.json` "picked" first (skip any already made, see
   `data/history.json` and the `videos` branch), then `items`, else research (WebSearch: trending repos,
   launches this week). **Mix (Jan, 2026-11-08): 2 App demo 1/3 videos (§3b)
   + 1 normal Paper AI-tool video (§3).** Picks/items/research choose the Paper video's tool; the 2 App demos use
   commands/skills that make a strong visual result. **Current mix: §3b "Daily mix v5"** = 2 "Type it, get it" (our styles) + 1 other;
   picks: `data/picks.json` "picked_demo" and "picked_tut", else the best ideas in `data/picklist_ideas.json`.
2. **Verify every fact** in the tool's README/docs (clone with `git clone --depth 1`). No invented numbers.
   Alpha/beta → say "still early". Save media you'll show into `hf/videos/<name>/media/`.
3. Write the 3 scripts. Save each as `hf/videos/<name>/script.txt` AND put all three in
   `data/voice_queue.json` = `[{"name","text"}]` (identical text). Commit + push, then dispatch workflow
   `voice-samples.yml` (ref main). ~3 min later `voice-samples/<name>.mp3/.json` are on the `videos` branch.
   Words in the json must match `script.txt.split()` one to one (keep hyphenated tokens like B-T-W together;
   use `display={i: "/btw"}` in Film to show a different on-screen form, "" hides a word).
   **Before voicing:** write `post.json` early with `"angle"` (topic type: new-ability | relatable-pain | news |
   pain-command | fear | listicle | alternative) and run `python3 hf/predict.py --script <name>`. Fix every ⚑ flag
   (long hook, tool named late, too long, filler) and re-run until it's clean or you can say why a flag is fine.
4. Per video: `MUSIC=t1 hf/new.sh <name>` (scratch project in hf/work/<name>), write
   `hf/videos/<name>/build.py` (Film(...).scenes([...first word index of each scene...]), clips, JS), run it.
5. Check: in `hf/work/<name>` run `npx -y hyperframes@0.8.192 snapshot --at <one time per scene>` with
   `HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium-*/chrome-linux64/chrome`
   and LOOK at the contact sheets: nothing overlapping or cut off, text readable, hook frame rich.
6. Render: `hf/render.sh <name>` (≈10 min, renders one at a time) → `hf/work/<name>/renders/final.mp4`.
6b. **Predictor:** `python3 hf/predict.py <name>` on the render (adds the longest static stretch from the frames).
   Score + flags go to `data/predictions.json`. Below 60 or a ⚑ on hook/visuals → fix before review if cheap,
   otherwise mention it in the summary to Jan.
7. **Director review (separate subagent that didn't write it):** give it the mp4 + script + this §3/§5
   checklist; it extracts frames with ffmpeg and returns PASS or concrete fixes. Max 2 fix rounds.
8. Write `hf/videos/<name>/post.json` {url, tool_name, keyword (= tool name, CAPS), cover_at, summary_cs
   (2 Czech sentences), caption}. **DM link for our own style videos ("Type it, get it", STYLES…; Jan 2026-11-16, always):**
   `url` = the free prompts page with that video's exact prompts, built from its commands and topics (works without
   republishing the page): `https://theaitoolfinds.gumroad.com/l/luszgi/landing/embed?c=<style>|<style>|<style>&t=<topic>|<topic>|<topic>`
   (style keys as in the 3D/2D styles: paper-collage, flat-science, painted-story, what-if, deep-dive, scale, explain-3d,
   x-ray, zoom-in, explode…; topics URL-encoded, short, as typed in the video). bot/poster.py then gives the auto-DM the
   buttons "Get the prompts" + "Get the system" by itself. Third-party tool videos keep the tool's official url. **Caption is short, never spammy: max 1–2 sentences (usually the hook), then
   "Comment X and I'll DM you the link.", then exactly 3 hashtags.** No feature lists or caveats in it.
   **Never the same caption twice (Jan, 2026-11-17, hard rule: identical captions + hashtags make us look like a spam account).**
   Every video gets its own first sentence about ITS topics (not the generic "Type one command and Claude turns any question into a
   video"), a differently worded series line and CTA (rotate: "Comment X and I'll DM you the prompts" / "Want the exact prompts? Comment X" /
   "I'll DM you all three prompts, just comment X" …), and 3 hashtags chosen for that video's topic (1 topic tag + 1 format tag + 1 AI tag;
   never the same trio as any of the last 5 posts; check the last captions in hf/videos/*/post.json first). Then `python3 hf/publish.py <name>` → prints the folder; dispatch `make-video.yml`
   with inputs `{"mode":"release","storyboard":"<folder>"}` → Telegram. **Release ONE at a time (Jan, 2026-12-06):** dispatch the next release only after the previous
   make-video run has COMPLETED (poll its status). Parallel releases race on data/pending.json (earth97 was overwritten by
   money98 and Jan's ✅ found nothing) and GitHub cancels a second pending run in the same concurrency group. After the last
   release check that every folder is in data/pending.json; re-add a missing one as {"run_id": null, "artifact": null}. Commit hf/videos/* and data/history.json
(publish.py records the tool there so the picklist/discovery never suggests it again) to main.
9. Finish with a short Czech summary to Jan (which 3 tools, why, anything that failed).

## 5. Director checklist (PASS only if all true)
- Hook frame (0–1 s) shows the visual + first words; the problem/solution is clear by ~4 s.
- Every claim matches the sources; tool named correctly; CTA keyword on screen = tool keyword.
- All spoken words appear in the text blocks; nothing overlaps, nothing cut off at frame edges.
- Text inside 70 px side margins and between y 168 and 1330 (handle pill at 1560 is the only thing lower).
- A new visual at least every ~3 s; 15–40 s total; voice clear, music and sfx quiet.
- No PowerPoint look: things move in with depth, blur and springs; not just centered text on a slide.

## 6. Posting
Jan taps ✅ in Telegram → `post-approved` workflow schedules on Zernio at the next free slot:
**08:00 / 15:00 / 21:00 Prague** (`bot/poster.py` SLOTS; one-off extra slots in `data/extra_slots.json`).
GitHub cron is late by hours, so nothing time-critical relies on it; Zernio posts at the exact time.

## 6b. A/B test: Lemo Opuscar
Jan wants to test the Lemo-Opuscar engine (github.com/lemomo-ai/lemo-opuscar) against Paper: about one video a day
in an Opuscar style, the other two in Paper, with equally strong topics so the comparison is fair. 3D styles need a GPU
(Jan's PC, RTX 3060, render test still pending); until that works, only 2D Opuscar styles in the cloud.
Our Opuscar edition may show the tool's real screenshots on its cards. Voice stays ElevenLabs. Compare in learnings.md.
**Paused (Jan, 2026-11-04):** a real Opuscar film costs 30–60 min and many tokens per film; Jan prefers consistency and more
videos in our own formats. Don't make Opuscar videos unless Jan asks again. (Current daily mix: see §3b.)

## 7. Jan's standing preferences
- Answer first, act after his OK when he is asking/weighing something (in chat). Scheduled runs: just do it.
- Captions: max 1–2 sentences + CTA + 3 hashtags (§4.8).
- **Tag the featured brand/tool (Jan, 2026-11-08):** when a video shows a specific tool, skill author or brand, put its official
  @handle in the caption (after the first sentence). Verify the handle on the official site/README links first; no verified handle →
  no tag. Never write "sponsored"/paid-partnership labels for unpaid videos; spec ads on big brands always say "unofficial spec ad" in
  the caption and nothing that implies endorsement. Note the handle in post.json summary_cs so Jan can also invite them as IG
  collaborator and DM them the link after posting (Jan does that, we never post or DM ourselves).
- Not every video needs the on-screen "Comment X" CTA: curiosity pieces can end on a punchline instead.
- When he's chatting live, he approves scripts before they're voiced.
- He hates "PowerPoint" looks: flat cards, slides, big templated captions. Quality bar: top motion design.
- Max 3 posts a day (5 in one day split the reach). Don't guess what works: check the stats.
- Since 2026-11-17 (mix v5, §3b): every day 2 "Type it, get it" videos with OUR styles + 1 other (tutorial / sales proof / test).
- (Old, v4:) Every day 2 "App demo 1/3" videos (§3b) + 1 Tutorial "How to make this X using <tool>" (§3e) (Jan, 2026-11-11; before: 1 trendy
  AI-tool video, before that 1 Paper video).

## Sketch → Motion format (Jan, 2026-11-10)
Left: hand-drawn sketch that draws itself (hf/sketchlib.py). Right: ONE hero object that morphs continuously, no cuts, no phone frame
(reference: AE widget ad). Header names the model that really built it. Rules learned: every move eased, never a dead hold > ~0.5 s,
start each new tween from the previous end values (overlapping transform tweens = one-frame twitches), no 2-sample frame blending
(reads as ghosting; render plain 30 fps), keep ~4 % side margins (IG crops the sides: scale to 92 % + pad at encode).
Before release run an independent strict smoothness review (subagent: per-frame diff + dense frames at transitions) and fix its findings.
No real logos/mascots/wordmarks in the picture (Claude's own limit); brand names only in the caption. Examples: sketch1, sketch2, sketch3.
