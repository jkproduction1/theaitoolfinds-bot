# Voice — walk the user through this, one step at a time, in plain words

The user may not know what ElevenLabs is. Explain it in one sentence: "ElevenLabs is a website that turns text into a natural
voice. It has a free plan." It is our recommended voice.

Rule for both ways: an API key is a password. Never ask for it in the chat, never print it, never read the key file aloud or show
its contents. If the user pastes a key into the chat anyway, tell them to delete that key on ElevenLabs and make a new one.

## Way 2 (recommended, automatic): an ElevenLabs key on their computer
Use this when you run on the user's own computer (Code, the `</>` button at the top of the Claude app).
1. "Open elevenlabs.io and sign up (the free plan is fine to start)."
2. "Click **Developers** in the left menu, then **API Keys**, then create a key. When it asks what the key may do, turn **everything
   on** (it needs Text to Speech and Voices). Copy the key: it is shown in full only once." Optional, say it in one line: they can also
   set a monthly credit limit on the key as a safety net.
3. Create an empty file `elevenlabs-key.txt` in the `viral-videos` folder and open it for them in a plain text editor
   (Windows: `notepad <path>`, Mac: `open -e <path>`). Say: "A small text file just opened. Paste your key into it, save, close it,
   and tell me when you're done." Do not open or print the file yourself.
4. Test it: run `node <this skill folder>/scripts/voice.mjs` on the test video's `script.txt` (it finds the key in that file by
   itself), re-time the scenes to the new `words.json`, export again with `--audio`, and show the video with its voice.
   If the voice call fails, explain the error in one plain sentence (wrong key, no credits, key not allowed for Text to Speech) and
   say what to do. If the key cannot list voices, the script uses the default voice "George" by itself; mention that in one line.
5. Optional voice choice: on ElevenLabs, **My Voices**, the three dots next to a voice, **Copy voice ID**. They can say
   "use voice <id>" (a voice ID is not a secret). Without it the first voice in their library is used.
6. Tell them: "Done. From now on every video gets a voice automatically."
Each new take of a voice uses ElevenLabs credits again.

## Way 1 (in a chat, or if they prefer): their own voice file
1. Show the final script of the video in a code block so it is easy to copy.
2. "Go to elevenlabs.io, open **Text to Speech**, paste the script, pick a voice, press Generate and download the MP3. Then drop the
   MP3 here." Any MP3 works the same way: their own recording, or a voice from another tool.
3. Save it as `voice.mp3` in the story folder and sync the captions to the spoken words: `pip install pocketsphinx` (once), then
   `python3 <this skill folder>/scripts/align.py stories/<name>/voice.mp3 stories/<name>/script.txt`. It writes `words.json`. The
   script text must match what is spoken; if the user changed words, update `script.txt` first. English only. If alignment fails,
   fall back to estimated times and say so.
4. Re-time the scenes to the new `words.json`, export again with `--audio stories/<name>/voice.mp3`, and show the new MP4.
