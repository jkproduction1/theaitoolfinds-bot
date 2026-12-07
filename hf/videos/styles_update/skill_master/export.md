# /export-mp4 — frame-perfect MP4 export

Export the HTML file the user named (and an optional audio file) to `<same-name>.mp4` next to it.

1. Check the tools: `node --version` (18+), `ffmpeg -version`. If Playwright is missing, run
   `npm i -D playwright && npx playwright install chromium` in a scratch folder (install it yourself; tell the user in one plain sentence what you are adding).
   If ffmpeg is missing, install it yourself (macOS: `brew install ffmpeg`, Windows: `winget install ffmpeg`,
   Linux: the package manager). Only if that fails, say so in one plain sentence.
2. Run the bundled script: `node <this skill folder>/scripts/export.mjs <file.html> [--audio voice.mp3] [--music music.mp3] [--fps 30]
   [--seconds N] [--out file.mp4]`. `--audio` is the voice track at full level; `--music` is mixed quietly under it (or used alone).
   `--stills 0,2.5,5` saves PNG stills at those times next to the HTML instead of a video (for checking the look; delete them after).
   2D animations render at roughly 0.3–0.5 s per frame, 3D at about 2 s per frame on a machine without a GPU.
   If the three.js CDN or Google Fonts can't be reached, the script uses local npm copies when present
   (`npm i three@0.160.0 @fontsource/<font-name>`).
   It opens the page with `?export=1`, waits for `window.READY`, calls `window.renderAt(t)` for every frame, screenshots the
   1080×1920 stage and pipes the frames into ffmpeg (H.264, yuv420p, faststart, ~8 Mbit, AAC audio with a short fade-out).
3. If the page has no `window.renderAt`, add it (it must draw one frame synchronously from t) — or fall back to real-time capture and
   say so.
4. Finish with the output path, its length and size. Tip for the user: post at 1080×1920; leave the bottom ~270 px free of text.

If this runs in a place without a local browser (e.g. a chat app), tell the user to open the HTML file in Chrome full-screen and use a
screen recorder, or run this skill in Claude Code on their computer.
