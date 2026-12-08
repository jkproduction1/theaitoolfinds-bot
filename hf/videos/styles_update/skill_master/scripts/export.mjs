// export.mjs — frame-perfect export of a Viral Styles Launchpad animation to MP4
// usage: node export.mjs <file.html> [--audio voice.mp3] [--music file.mp3] [--stills 0,2.5,5] [--fps 30] [--seconds N] [--out out.mp4]
import { spawn, execSync } from 'node:child_process';
import { createRequire } from 'node:module';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

// find Playwright: current folder, this script's folder, then the global npm folder
function loadPlaywright() {
  const roots = [process.cwd() + '/', import.meta.url];
  try { roots.push(execSync('npm root -g', { encoding: 'utf8' }).trim() + '/'); } catch {}
  for (const r of roots) { try { return createRequire(r)('playwright'); } catch {} }
  console.error('Playwright not found. Run:  npm i playwright && npx playwright install chromium'); process.exit(1);
}
const { chromium } = loadPlaywright();

const args = process.argv.slice(2);
if (!args[0]) { console.error('usage: node export.mjs <file.html> [--music m.mp3] [--fps 30] [--seconds N] [--out o.mp4]'); process.exit(1); }
const opt = (k, d) => { const i = args.indexOf(k); return i > -1 ? args[i + 1] : d; };
const file = path.resolve(args[0]);
const fps = +opt('--fps', 30);
const music = opt('--music', null);
const out = path.resolve(opt('--out', file.replace(/\.html?$/i, '') + '.mp4'));

const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
page.on('pageerror', e => console.error('page error:', e.message));

// Offline fallback: if the three.js CDN or Google Fonts can't be reached (some cloud sandboxes block them), serve local npm copies
// (npm i three@0.160.0 @fontsource/inter @fontsource/jetbrains-mono ...). Online, the real files are used.
const fs = await import('node:fs');
function localPkg(name) {
  const starts = [process.cwd(), path.dirname(new URL(import.meta.url).pathname)], dirs = [];
  for (let d of starts) for (;;) { dirs.push(path.join(d, 'node_modules')); const up = path.dirname(d); if (up === d) break; d = up; }
  try { dirs.push(execSync('npm root -g', { encoding: 'utf8' }).trim()); } catch {}
  for (const d of dirs) { const f = path.join(d, name); if (fs.existsSync(path.join(f, 'package.json'))) return f; }
  return null;
}
const MIME = { '.js': 'text/javascript', '.woff2': 'font/woff2', '.css': 'text/css' };
async function tryNet(route) {
  try { const r = await route.fetch({ timeout: 8000 }); if (r.ok()) { await route.fulfill({ response: r }); return true; } } catch {}
  return false;
}
await page.route(/cdn\.jsdelivr\.net\/npm\/three@[^/]+\/(.*)/, async route => {
  if (await tryNet(route)) return;
  const rel = route.request().url().match(/three@[^/]+\/([^?]*)/)[1], dir = localPkg('three');
  const f = dir && path.join(dir, rel);
  if (f && fs.existsSync(f)) return route.fulfill({ body: fs.readFileSync(f), contentType: MIME['.js'], headers: { 'access-control-allow-origin': '*' } });
  console.error('three.js CDN blocked and no local copy. Run: npm i three@0.160.0'); return route.abort();
});
await page.route(/fonts\.googleapis\.com\/css/, async route => {
  if (await tryNet(route)) return;
  const fams = [...new URL(route.request().url()).searchParams.getAll('family')].map(f => f.split(':')[0]);
  let css = '';
  for (const fam of fams) {
    const slug = fam.toLowerCase().replace(/\s+/g, '-'), dir = localPkg('@fontsource/' + slug);
    if (!dir) { console.error(`font "${fam}" not available offline (npm i @fontsource/${slug}); using fallback`); continue; }
    for (const file of fs.readdirSync(path.join(dir, 'files'))) {
      const m = file.match(/-latin-(\d+)-(normal|italic)\.woff2$/); if (!m) continue;
      css += `@font-face{font-family:"${fam}";font-weight:${m[1]};font-style:${m[2]};src:url(https://fontsource.local/${slug}/${file}) format("woff2")}\n`;
    }
  }
  return route.fulfill({ body: css, contentType: MIME['.css'], headers: { 'access-control-allow-origin': '*' } });
});
await page.route(/fontsource\.local\/([^/]+)\/(.+)/, route => {
  const [, slug, file] = route.request().url().match(/fontsource\.local\/([^/]+)\/(.+)/);
  return route.fulfill({ body: fs.readFileSync(path.join(localPkg('@fontsource/' + slug), 'files', file)), contentType: MIME['.woff2'], headers: { 'access-control-allow-origin': '*' } });
});
const t0 = Date.now();
await page.goto(pathToFileURL(file).href + '?export=1', { timeout: 120000 });
await page.waitForFunction(() => window.READY === true && typeof window.renderAt === 'function', null, { timeout: 120000 });
const dur = +opt('--seconds', await page.evaluate(() => window.DURATION || 6));
const n = Math.round(dur * fps);

// --stills 0,3.2,7 : save PNG stills at those times (for checking the look) instead of a video
const stills = opt('--stills', null);
if (stills) {
  for (const ts of stills.split(',')) {
    const t = +ts;
    await page.evaluate(t => new Promise(r => { window.renderAt(t); requestAnimationFrame(() => requestAnimationFrame(r)); }), t);
    const f = file.replace(/\.html?$/i, '') + `-t${t.toFixed(2)}.png`;
    await page.screenshot({ path: f, clip: { x: 0, y: 0, width: 1080, height: 1920 } });
    console.log('still', f);
  }
  await browser.close(); process.exit(0);
}
const ff = ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-'];
const audio = opt('--audio', null);
const fade = `afade=t=out:st=${Math.max(0, dur - 0.6)}:d=0.6`;
if (audio && music) ff.push('-i', audio, '-i', music, '-filter_complex', `[1:a]apad[v];[2:a]volume=0.05[m];[v][m]amix=inputs=2:duration=longest:normalize=0,${fade}[a]`, '-map', '0:v', '-map', '[a]', '-c:a', 'aac', '-b:a', '192k');
else if (audio) ff.push('-i', audio, '-af', `apad,${fade}`, '-c:a', 'aac', '-b:a', '192k');
else if (music) ff.push('-i', music, '-af', fade, '-c:a', 'aac', '-b:a', '192k');
ff.push('-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '8M', '-bufsize', '16M', '-pix_fmt', 'yuv420p',
        '-movflags', '+faststart', '-t', String(dur), out);
const enc = spawn('ffmpeg', ff, { stdio: ['pipe', 'inherit', 'inherit'] });

for (let i = 0; i < n; i++) {
  await page.evaluate(t => new Promise(r => { window.renderAt(t); requestAnimationFrame(() => requestAnimationFrame(r)); }), i / fps);
  const png = await page.screenshot({ type: 'png', clip: { x: 0, y: 0, width: 1080, height: 1920 } });
  if (!enc.stdin.write(png)) await new Promise(r => enc.stdin.once('drain', r));
  if (i % fps === 0) process.stdout.write(`\rframe ${i}/${n}`);
}
enc.stdin.end();
await new Promise((res, rej) => enc.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg exit ' + c))));
await browser.close();
console.log(`\nsaved ${out} (${(+dur).toFixed(1)}s, ${fps} fps, rendered in ${Math.round((Date.now() - t0) / 1000)}s)`);
