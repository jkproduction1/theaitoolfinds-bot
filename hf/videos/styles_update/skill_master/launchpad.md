# /launchpad — set up your video account in one sitting

Help the user set up a faceless short-video account (Reels, TikTok, Shorts) whose videos are built with this pack's `/story` skill.

## Step 1 — Ask once (one message, max 5 short questions; offer examples; accept "you choose")
1. What should the account be about? (a niche, e.g. space, history, the human body, how things work, money basics, your profession)
2. Who is it for, and in which language?
3. How many videos per day do you want to post, and what is your time zone? (1 a day is a good start; more than 3 splits your reach)
4. Voiceover or captions only? (voice needs an ElevenLabs key, see README "Voice")
5. Any topics or tone to avoid?

## Step 2 — Write the plan (folder `launchpad/`)
- `account-plan.md`: 5 account name ideas (check they are not an existing brand you know of), a bio (max 150 characters), 3 content
  pillars, ONE signature visual style from this pack plus one backup (explain why they fit the niche), a series name with numbering
  ("Why it works #1"), a posting rhythm, and the caption pattern (hook sentence, one line of context, 3 hashtags).
- `topics.md`: 30 topics, one per line, as `N. /story <topic> | <style>` (the number, then the full command). Most use the
  signature style; use the backup style only where it clearly fits better. Each topic is a question with a
  well-established, checkable answer and something to SEE. No medical advice, no conspiracy, no living persons, no topics the user
  excluded. Mix the pillars; put the 5 strongest hooks first.
- `first-week.md`: day 1 = build topic 1 with `/story` together with the user, collect feedback on the look and write it into the
  "Account style notes" line of `daily-task.md`; days 2–7 = one
  video a day, what to check in the stats after a week (watch time, saves, which hook won), and when to change the style.
- `daily-task.md`: the text of a scheduled task the user can paste into Claude's scheduled tasks (README "Daily auto-build"). It
  must be fully self-contained because every run starts fresh with no memory:
  ```
  Build today's video(s) for my account with the Viral Styles Launchpad skills.
  START_DATE = <tomorrow's date>. TIME_ZONE = <user's time zone>. VIDEOS_PER_DAY = <n>. VOICE = <yes or no>.
  Account style notes: <signature style, tone, language, things to avoid, look feedback from day 1>.
  Topics (numbered): <all 30 lines from topics.md>
  Rule: d = whole days from START_DATE to today's date in TIME_ZONE (0 on START_DATE). Topic 1 was built by hand on day 1, so
  today's topics start at number 2 + d × VIDEOS_PER_DAY and run for VIDEOS_PER_DAY numbers, wrapping around after 30. For each:
  use the viral-styles skill's /story from start to finish (script, scenes, captions; voice only if VOICE = yes and
  ELEVENLABS_API_KEY is set; self-check with stills; export the MP4). Do not ask me anything; make reasonable choices.
  Deliver: each MP4, its script, a ready-to-paste caption with 3 hashtags, and one line on anything that looked weak.
  If a topic's facts can't be confirmed, don't build it and don't take another one; tell me so I can replace that topic.
  ```
- The series name and number go in the post caption only, never into the video.
- Finish with a short summary (niche, style, series, where the files are) and the next step: "To build your first video, type
  topic 1 without its number: `/story … | …`". Tell the user to search the account names on the platforms before picking one, and
  that the daily task needs this skill enabled where their scheduled tasks run (`help/daily.md`).

## Rules
No promises of followers, views or income. Never invent statistics. The user's niche and voice come first; don't copy another
creator's name, series or format.
