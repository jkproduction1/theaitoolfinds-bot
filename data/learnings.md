# learnings.md: what works for @theaitoolfinds (rewrite on Wednesday + Sunday runs from data/stats.json)

Last update: 2026-12-06 (Sunday run), stats pulled 2026-12-05. **Instagram decides (Jan, 2026-11-18); TikTok only briefly.**
Mapped by caption first line -> hf/videos/*/post.json. Stats only hold ~21 IG reels since 11-15; most posts from 11-22..12-04
(earth89-tech95 etc.) are NOT in stats.json yet -> unknown, not zero. Stories excluded. Watch time: data/retention.md still EMPTY.

## 2026-12-11 deep dive with Jan (-> BRAIN §3b mix v9)
- IG median ~50k (11-06..11-21) -> 1-6k (11-25..12-10); last week 0.7-3k (styles105 2.6k, styles106 2.9k, earth107 3.1k,
  money110 1.2k, tech109 0.7k; recent posts have only 1-2 days of data).
- Gumroad paid sales 12-01..12-09: 12 (~1/day) despite the views crash. Sources: link in bio + PROMPTS DM funnel (utm_content
  earth/space/popcorn/style/prompts). SYSTEM-video DM links (utm_content=<video name>) = 0 sales since 11-26.
- Guessed causes (not proven, no retention data): identical first frame for 95+ episodes, 3 unrelated topics per video, prompts
  as topics instead of questions, effort shown long (typing) and wow short, length crept to 32-33 s, 3 posts/day.

## Instagram, posted 11-15..12-04 (views / saves / comments)
- Top 3: earth73 236,944 / 7,746 / 3,017 (11-28, PROMPTS, Earth leaves the Sun + deep-sea + whale vs 747, caption opens with the
  3 images) · storm45 120,292 · styles44 106,985.
- Bottom 3: money83 3,961 (SYS) · build84 4,561 (SYS) · glow88 4,889 (PROMPTS).
- **Reach dropped hard after ~11-22:** posts 11-15..11-21 median ~52k; posts 11-23..12-04 median ~5.5k (n=9), with two exceptions
  (earth73 237k, styles92 18k). Whole-account effect, not one slot: PROMPTS and SYSTEM both fell. Cause unknown (guess: posting
  times/3 a day, caption change, IG distribution). Don't blame a single topic for it.
- PROMPTS vs SYSTEM since 11-20: SYSTEM styles60 18.4k, earth72 5.8k, build84 4.6k, money83 4.0k (median ~5.2k) vs PROMPTS
  median ~6.4k excl. earth73. SYSTEM slightly lower, n=4 -> **no conclusion on views; sales per slot still not in stats** (needs
  Gumroad utm_content). Mix v8 (2 SYSTEM a day) starts showing in stats from ~12-07.
- The two outliers both have the strongest single images: Earth leaving its orbit / a whale next to a 747 (earth73) and famous
  disasters + landmarks in explainer styles (styles92: bleeding cut, Krakatoa, Colosseum). Buyer topics (money83 Fed/inflation,
  build84 engineering) stay at ~4-5k so far.

## Predictor (12 IG app demos with stats)
- Spearman vs IG views: visuals +0.66, topic +0.56, length -0.49, pace -0.61, hook -0.24. Small n, one outlier -> weights moved a
  little (visuals 12->16, length 20->18, pace 6->5, hook 5->4). Hot-word regex misses "explosion", "Tunguska" (earth97 scored 59
  for that reason only).

## Hooks / topics (IG)
- Winners stay: Earth what-ifs, space, "what's inside", nature at its most dangerous, famous disasters/landmarks.
- Caption promise line ("Type one command and Claude ...") vs image-first caption: earth73 (image-first, "Earth breaking free of
  the Sun, ...") is the best post since earth8 -> test image-first captions again on PROMPTS posts (guess, n=1).
- Weaker: soft/cute everyday questions; generic "how X works" buyer topics so far at 4-5k (n=2 in stats).

## Older findings, condensed (kept for reference)
- Explainer-style series has the best IG save rate (5.6-6.3% on styles19/28/33); comments 1-2% of views = keyword DMs work at scale.
- Result-first twins (styles19r, planet21r): 1-1, inconclusive; prompt-first is the rule now (Jan 11-12).
- Tutorials (trip24 10k IG, gtamap22 ~3k): below App demos; format inactive since mix v5/v7.
- Paper "pain" posts and generic framing (nature18 9.8k, motion13) stay weak.
- Research leads from 11-15 (unverified): talking-object explainers, crowded Claude prompt-pack niche, Claude Code rule against
  recreating specific games. 2026-11-22: no new web research pass this run (time went to the 3 videos); data/viral_inbox.md not read for new links.

## Test next
1. Image-first caption (3 concrete pictures, like earth73) on the 08:00 PROMPTS post for a week vs the promise line.
2. Buyer SYSTEM topics: keep the strongest visual inside them (danger/famous place/huge machine), not abstract finance charts.
3. Get Gumroad utm_content sales per slot (mix v8 judges by paid sales/day > 1.5, not views).
4. Ask Jan for watch-time screenshots (earth73 + one 5k post) -> data/retention.md.
5. Viral research pass skipped this run (time went to the 3 videos); data/viral_inbox.md has no links.
