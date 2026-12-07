// voice.mjs — turn script.txt into voice.mp3 + words.json with ElevenLabs (your own API key, read from the environment)
// usage: ELEVENLABS_API_KEY=... node voice.mjs <script.txt> [--voice <voice_id>] [--model <model_id>]
import fs from 'node:fs';
import path from 'node:path';

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i > -1 ? args[i + 1] : d; };
const file = args[0];
const keyFile = (() => { let d = process.cwd(); for (let i = 0; i < 4; i++) { const f = path.join(d, 'elevenlabs-key.txt'); if (fs.existsSync(f)) return f; d = path.dirname(d); } return null; })();
const key = (process.env.ELEVENLABS_API_KEY || (keyFile ? fs.readFileSync(keyFile, 'utf8') : '')).trim();
if (!file) { console.error('usage: node voice.mjs <script.txt> [--voice <voice_id>] [--model <model_id>]'); process.exit(1); }
if (!key) { console.error('No ElevenLabs key found (elevenlabs-key.txt or ELEVENLABS_API_KEY). See help/voice.md.'); process.exit(1); }
let voice = opt('--voice', process.env.ELEVENLABS_VOICE_ID || null);
if (!voice) { // no voice chosen: use the first voice in your own ElevenLabs library
  const vr = await fetch('https://api.elevenlabs.io/v1/voices', { headers: { 'xi-api-key': key } });
  const list = vr.ok ? ((await vr.json()).voices || []) : [];
  if (list.length) { voice = list[0].voice_id; console.log(`using voice "${list[0].name}" (${voice}). Say "use voice <id>" to choose another.`); }
  else { voice = 'JBFqnCBsd6RMkjVDRZzb'; console.log(`using the default voice "George" (${voice})${vr.ok ? '' : ` because this key cannot list voices (ElevenLabs ${vr.status})`}. Say "use voice <id>" to choose another.`); }
}
const model = opt('--model', 'eleven_multilingual_v2');
const text = fs.readFileSync(file, 'utf8').replace(/\s+/g, ' ').trim();
const dir = path.dirname(path.resolve(file));

const res = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${voice}/with-timestamps?output_format=mp3_44100_128`, {
  method: 'POST',
  headers: { 'xi-api-key': key, 'Content-Type': 'application/json' },
  body: JSON.stringify({ text, model_id: model }),
});
if (!res.ok) { console.error(`ElevenLabs error ${res.status}: ${(await res.text()).slice(0, 300)}`); process.exit(1); }
const data = await res.json();
fs.writeFileSync(path.join(dir, 'voice.mp3'), Buffer.from(data.audio_base64, 'base64'));

// characters -> words (split on spaces), keeping the script's own spelling
const a = data.alignment, words = [];
let cur = '', start = null, end = 0;
for (let i = 0; i < a.characters.length; i++) {
  const ch = a.characters[i];
  if (/\s/.test(ch)) { if (cur) words.push({ word: cur, start, end }); cur = ''; start = null; continue; }
  if (start === null) start = a.character_start_times_seconds[i];
  end = a.character_end_times_seconds[i]; cur += ch;
}
if (cur) words.push({ word: cur, start, end });
fs.writeFileSync(path.join(dir, 'words.json'), JSON.stringify(words.map(w => ({ word: w.word, start: +w.start.toFixed(3), end: +w.end.toFixed(3) })), null, 1));
console.log(`saved voice.mp3 and words.json (${words.length} words, ${end.toFixed(1)} s) in ${dir}`);
