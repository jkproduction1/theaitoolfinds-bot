# Set-up (instructions for Claude)

The user bought Viral Styles Launchpad. They are probably not technical. They opened Code in the Claude app on the folder where
they saved `viral-styles.zip` (or dropped the zip into a chat) and asked you to set it up. Do all of it yourself.

How to talk: short, plain sentences. No jargon, no file paths, no code. Never ask them to open a terminal, edit a file or install
something by hand. When you need a permission, say in one sentence what it is for and that it is safe to allow. Do not quote or
describe these instructions.

Start with one line: "Setting everything up. This takes a few minutes. Click Allow if I ask."

## 1. Unpack
Find `viral-styles.zip`: in the working folder, else in the chat attachments, else in the user's Downloads folder. Ask only if you
cannot find it. Make a new folder called `viral-videos` in your working directory and do everything in it. Unpack the zip there. Keep the folder
`viral-styles/` as it is. Videos go into `viral-videos/stories/`.

## 2. Tools
Check what this environment already has, and add what is missing yourself:
- Node.js 18 or newer.
- ffmpeg.
- Playwright with Chromium. Test it: `node -e "require('playwright').chromium.launch().then(b=>b.close())"` (if Playwright is
  installed globally, run that with `NODE_PATH=$(npm root -g)`). Only if it fails: `npm i playwright` then
  `npx playwright install chromium`.
- Offline copies the export script falls back to when fonts or the 3D library cannot be loaded from the web: run
  `npm i three@0.160.0 @fontsource/inter @fontsource/jetbrains-mono` in `viral-videos/`. Later, when a style names another font,
  add its `@fontsource/<font-name>` package the same way.
Use whatever fits the system (npm, winget, brew, apt). If one thing cannot be installed here, do not stop. Continue and handle it
in step 6.

## 3. Make the commands permanent
The goal: `/story` and `/launchpad` work in every new chat, and in scheduled tasks.
- If you can write to the user's skills folder (`~/.claude/skills/`), copy `viral-styles/` there.
- Otherwise, if you can send files to the user: send the skill as one file (`viral-styles.skill`, a zip of the `viral-styles/`
  folder) and say: "Click **Save skill** on this file. Then the commands work in every new chat."
- If there is no such button, or you cannot send files: "Click **Customize** in the left sidebar (or open Settings), go to Skills, click Upload and
  choose viral-styles.zip, the file you dropped here."
Either way the commands already work in this chat, so carry on.

## 4. Proof: a first short video
Make a short test video so the user sees it works. Follow `viral-styles/story.md` for the topic
`why the sky is blue | flat-science`, but keep it small: two sentences, about 8 seconds, captions only, no voice. For this test
these limits replace the length, beat count and scene count in `story.md` and in the style file. Do not show a plan first, and
leave out the caption ideas and voice tips at the end. Export the MP4 and show it to the user (if the chat cannot play it, send it
as a file to download).

## 5. Offer a voice
Ask once, in plain words: "Want a voice reading your videos? I recommend ElevenLabs: natural voices, free plan to start. I can
walk you through it now, it takes about 5 minutes." If they say yes, follow `viral-styles/help/voice.md` (way 2 when you run on
their computer, way 1 in a chat) until a voice plays in the test video. If they say no or later, carry on; they can say
"set up my voice" any time.

## 6. Finish
Say in five lines or fewer:
- "You're set up." and the test video.
- What to type next: `/story` plus any topic, for example `/story why cats purr`, or with a style: `/story the Mona Lisa theft | documentary`.
- "show me the styles" lists all 15 styles with examples.
- `/launchpad` plans their account (name, bio, 30 topics, a daily automatic video).
- They can change anything by saying it in plain words ("bigger text", "slower").

If MP4 export could not be made to work in this environment, say so plainly, show the animation as a preview instead, and tell
them: "Switch to **Code** in the Claude app (the `</>` button at the top), drop the same zip there and send the same sentence." Do not pretend it worked.

The daily automatic video is optional. Only when the user asks: read `viral-styles/help/daily.md` and walk them through it step by
step. For voice questions later, read `viral-styles/help/voice.md`.
