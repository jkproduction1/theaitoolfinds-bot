# Viral Styles Launchpad

Type a topic. Claude builds the video: script, animated scenes, captions, optional voice. The user downloads the MP4 and posts it.

## The commands
| Command | What the user gets |
|---|---|
| `/launchpad` | The account plan: niche, bio, 30 topics, first week, daily auto-build task |
| `/story <topic> \| <style>` | A finished video: script, scenes, word-synced captions, optional voice, MP4 |
| `/export-mp4 <file.html>` | A frame-perfect 1080×1920 MP4 from any animation of this pack |
| `/documentary` `/simulate` `/how-it-works` | New cinematic styles: true-story documentary, real-physics simulation, premium 3D "how it works" |
| `/paper-collage` `/flat-science` `/painted-story` | Single animations in the three illustrated story styles |
| `/explain-3d` `/x-ray` `/scale` `/what-if` `/deep-dive` `/zoom-in` `/explode` | Single 3D animations |
| `/neon-intro` `/kinetic-type` | Intros and promos |

Styles for `/story`: documentary, simulate, how-it-works, paper-collage, flat-science, painted-story, explain-3d, x-ray, scale, what-if,
deep-dive, zoom-in. The user's guide to all 15 styles and to `/story` is `GUIDE.md`.

## Feedback
One to three rounds of feedback are normal. The user says what to change in plain words ("map bigger", "slower", "warmer
colours"). One or two changes per message work best. Make a new MP4 after every change.

## Voice
Without a voice the video has word-synced captions (music can be added in the app they post in). For an AI voiceover, walk the
user through `help/voice.md`: in a chat they drop in an MP3 and the captions are synced to it; on their own computer an
ElevenLabs key makes it automatic.

## Daily auto-build
`/launchpad` writes `launchpad/daily-task.md`. Walk the user through `help/daily.md` to turn it into a scheduled task. Claude then
builds the next video every day; the user picks, downloads and posts.

## Good to know
- Every video is drawn fresh, so results differ each time.
- 2D styles render in 2–5 minutes, 3D styles take longer.
- Music is not included.
- Use real facts only and never invent numbers. Remind the user to check facts before posting.
- No promises of views or followers.

Questions the user has that you cannot solve: they can message @theaitoolfinds on Instagram.
