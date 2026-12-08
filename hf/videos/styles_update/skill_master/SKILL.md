---
name: viral-styles
description: Build finished 9:16 videos and animations from one typed topic in 15 visual styles (/story, /launchpad, /x-ray, /scale, /paper-collage and more), with MP4 export.
license: Personal and commercial use of outputs; skill files may not be resold or shared. See LICENSE.txt.
---
# Viral Styles Launchpad

This skill builds short vertical videos in code. Find the user's command (or the closest match to what they ask) and follow the
file named next to it, exactly:

- `/story <topic> [| style]` or "make a video about…" → read `story.md` (a finished video: script, scenes, captions, optional voice, MP4)
- `/launchpad` or "set up my account" → read `launchpad.md` (niche, bio, 30 topics, first week, daily auto-build task)
- `/export-mp4 <file.html>` → read `export.md`
- "set this up" / "install this" (first use, the user dropped the package in the chat) → read `SETUP.md`
- "add a voiceover", "set up my voice", "set up automatic voice", a dropped MP3, anything about voice → read `help/voice.md`
- "set up my daily video" / schedule / automatic → read `help/daily.md`
- "help", "how does this work", "what styles are there", "show me the styles" → read `GUIDE.md` and answer from it in short, plain words
- one animation in a style → read `styles/<name>.md`: `/deep-dive`, `/documentary`, `/explain-3d`, `/explode`, `/how-it-works`, `/flat-science`, `/kinetic-type`, `/neon-intro`, `/painted-story`, `/paper-collage`, `/scale`, `/simulate`, `/what-if`, `/x-ray`, `/zoom-in`

Scripts are in `scripts/` (`export.mjs` renders MP4s and stills, `voice.mjs` makes the voiceover). If the user just says hello or
asks what this can do, list the commands above with one example each and suggest starting with `/launchpad` or
`/story why planes don't fly straight | paper-collage`.
