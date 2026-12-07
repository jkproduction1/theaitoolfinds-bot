"""align.py voice.(mp3|wav) script.txt -> words.json  [{"word","start","end"}] — offline forced alignment (English)."""
import json, re, subprocess, sys, tempfile, wave, os
from pocketsphinx import Decoder
L2P = {'a':'AE','b':'B','c':'K','d':'D','e':'EH','f':'F','g':'G','h':'HH','i':'IH','j':'JH','k':'K','l':'L','m':'M','n':'N','o':'OW',
       'p':'P','q':'K','r':'R','s':'S','t':'T','u':'AH','v':'V','w':'W','x':'K S','y':'IY','z':'Z'}
DIG = [('tion','SH AH N'),('sh','SH'),('ch','CH'),('th','TH'),('ph','F'),('ck','K'),('ee','IY'),('oo','UW'),('ou','AW'),('ai','EY'),('qu','K W'),('ng','NG')]
def crude(w):
    out, i = [], 0
    while i < len(w):
        for g, p in DIG:
            if w.startswith(g, i): out.append(p); i += len(g); break
        else:
            if w[i] in L2P and not (w[i] == 'e' and i == len(w) - 1 and len(w) > 3): out.append(L2P[w[i]])
            i += 1
    return ' '.join(out) or 'AH'
def main(audio, script, out):
    wav = tempfile.mktemp(suffix='.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', audio, '-ar', '16000', '-ac', '1', '-c:a', 'pcm_s16le', wav], check=True)
    shown = re.findall(r"[^\s]+", open(script, encoding='utf-8').read())
    toks = [re.sub(r"[^a-z0-9']", '', s.lower().replace('’', "'")).strip("'") for s in shown]
    pairs = [(s, t) for s, t in zip(shown, toks) if t]
    d = Decoder(samprate=16000)
    for _, t in pairs:
        if d.lookup_word(t) is None:
            base = t[:-2] if t.endswith("'s") else None
            ph = (d.lookup_word(base) + ' Z') if base and d.lookup_word(base) else crude(t.replace("'", ''))
            d.add_word(t, ph, True)
    d.set_align_text(' '.join(t for _, t in pairs))
    w = wave.open(wav); pcm = w.readframes(w.getnframes()); dur = w.getnframes() / 16000; os.remove(wav)
    d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
    segs = [s for s in d.seg() if not s.word.startswith('<') and s.word not in ('(NULL)', 'sil')]
    if len(segs) != len(pairs): sys.exit(f'alignment failed: {len(segs)} of {len(pairs)} words found')
    res = [{'word': s, 'start': round(g.start_frame / 100, 2), 'end': round((g.end_frame + 1) / 100, 2)} for (s, _), g in zip(pairs, segs)]
    json.dump(res, open(out, 'w'), ensure_ascii=False)
    print(f'aligned {len(res)} words, audio {dur:.2f}s -> {out}')
if __name__ == '__main__':
    a = sys.argv[1:]; main(a[0], a[1], a[2] if len(a) > 2 else os.path.join(os.path.dirname(a[0]) or '.', 'words.json'))
