"""Motion Engine · procedural SFX library (numpy only). 48 kHz stereo float arrays, peak-safe, no harsh clicks.

Every sound = layers + envelopes + filters/pitch sweeps, a little stereo width and a short reverb tail.
Use:  from sfx import render_events;  render_events([(t, "pop", {"pitch": 1.1, "gain": -18}), ...], dur) -> (n, 2) array
"""
import numpy as np

SR = 48000
_rng = np.random.default_rng(7)


# ---------- helpers ----------
def _t(d):
    return np.arange(int(d * SR)) / SR


def env(d, a=0.003, decay=0.1, hold=0.0, curve=1.0):
    """attack (raised-cosine, no click) + optional hold + exponential decay."""
    t = _t(d)
    att = np.where(t < a, 0.5 - 0.5 * np.cos(np.pi * np.clip(t / max(a, 1e-6), 0, 1)), 1.0)
    dec = np.where(t > a + hold, np.exp(-((t - a - hold) / decay) ** curve), 1.0)
    e = att * dec
    k = min(len(e), int(0.004 * SR))  # 4 ms fade-out at the end
    if k > 1:
        e[-k:] *= np.linspace(1, 0, k)
    return e


def onepole_lp(x, fc):
    """one-pole low-pass; fc may be scalar or per-sample array."""
    if np.isscalar(fc):
        from scipy.signal import lfilter
        a = np.exp(-2 * np.pi * fc / SR)
        return lfilter([1 - a], [1, -a], x)
    fc = np.broadcast_to(np.asarray(fc, float), x.shape)
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a[i]) * x[i] + a[i] * acc
        y[i] = acc
    return y


def bandpass(x, f_lo, f_hi, order=4):
    """steep Butterworth band-pass (scalar cut-offs) — keeps noise sounds from turning into broadband hiss."""
    from scipy.signal import butter, sosfilt
    hi = min(f_hi, SR * 0.45)
    return sosfilt(butter(order, [f_lo, hi], btype="band", fs=SR, output="sos"), x)


def band(x, lo=None, hi=None, order=4):
    """final band-limit for any sound (Butterworth HP/LP)."""
    from scipy.signal import butter, sosfilt
    if lo:
        x = sosfilt(butter(order, lo, btype="high", fs=SR, output="sos"), x)
    if hi:
        x = sosfilt(butter(order, min(hi, SR * 0.45), btype="low", fs=SR, output="sos"), x)
    return x


def noise(d):
    return _rng.standard_normal(int(d * SR))


def sweep(f0, f1, d, shape=1.0):
    t = _t(d)
    p = (t / max(d, 1e-6)) ** shape
    f = f0 * (f1 / f0) ** p
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def norm(x, peak=1.0):
    m = np.abs(x).max()
    return x * (peak / m) if m > 0 else x


def stereo(x, width=0.25, pan=0.0, delay_ms=7.0):
    """mono -> stereo with Haas-style width and constant-power pan (-1 L .. +1 R)."""
    d = max(1, int(delay_ms * SR / 1000))
    dl = np.concatenate([np.zeros(d), x[:-d]])
    l = x
    r = (1 - width) * x + width * dl
    ang = (pan + 1) * np.pi / 4
    return np.stack([l * np.cos(ang) * 1.414, r * np.sin(ang) * 1.414], 1) * 0.7071


_IR = {}


def _ir(length, decay):
    key = (length, decay)
    if key not in _IR:
        n = int(length * SR)
        t = np.arange(n) / SR
        irl = _rng.standard_normal(n) * np.exp(-t / decay)
        irr = _rng.standard_normal(n) * np.exp(-t / decay)
        irl = onepole_lp(irl, 5000); irr = onepole_lp(irr, 4500)
        _IR[key] = np.stack([irl, irr], 1) / np.sqrt(n) * 3
    return _IR[key]


def reverb(st, mix=0.18, length=0.6, decay=0.18):
    """short convolution-style room (FFT convolution with an exponentially decaying noise IR)."""
    ir = _ir(length, decay)
    n = len(st) + len(ir)
    out = np.zeros((n, 2))
    for c in range(2):
        out[:, c] = np.fft.irfft(np.fft.rfft(st[:, c], n) * np.fft.rfft(ir[:, c], n), n)
    dry = np.zeros((n, 2)); dry[:len(st)] = st
    return dry * (1 - mix) + out * mix


def db(g):
    return 10 ** (g / 20)


# ---------- sounds ----------
def swish(d=0.32, up=True, pan=0.0):
    """soft airy swish: band-passed noise with a filter sweep."""
    x = noise(d)
    t = _t(d)
    f = np.exp(np.linspace(np.log(700), np.log(4200), len(t))) if up else np.exp(np.linspace(np.log(4200), np.log(700), len(t)))
    y = onepole_lp(onepole_lp(x, f), f) - onepole_lp(x, f * 0.35)
    y = band(y, 250, 7000)
    y *= np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.6
    return reverb(stereo(norm(y), 0.35, pan), 0.15, 0.4, 0.1)


def thump(f=70, d=0.22):
    """tiny low settle thump."""
    s = sweep(f * 1.6, f, d, 0.4) * env(d, 0.004, d * 0.28)
    s += onepole_lp(noise(d), 300) * env(d, 0.002, 0.02) * 0.6
    return reverb(stereo(norm(s), 0.1), 0.08)


def pop(pitch=1.0, d=0.18):
    """soft glassy pop: sine pair falling ~900->620 Hz + soft transient."""
    s = sweep(900 * pitch, 620 * pitch, d, 0.5) * env(d, 0.002, 0.05)
    s += 0.45 * sweep(1800 * pitch, 1240 * pitch, d, 0.5) * env(d, 0.002, 0.025)
    s += 0.25 * onepole_lp(noise(d), 3500) * env(d, 0.001, 0.006)
    return reverb(stereo(norm(s), 0.25), 0.2, 0.5, 0.12)


def tick(pitch=1.0, d=0.05):
    """small mechanical tick (odometer digit)."""
    s = bandpass(noise(d), 1800 * pitch, 6000 * pitch) * env(d, 0.0008, 0.006)
    s += 0.5 * np.sin(2 * np.pi * 2400 * pitch * _t(d)) * env(d, 0.0008, 0.004)
    s = band(s, None, 10000, 2)
    return stereo(norm(s), 0.1)


def key(pitch=1.0, pan=0.0):
    """soft keyboard tick."""
    d = 0.06
    s = bandpass(noise(d), 900 * pitch, 5000 * pitch) * env(d, 0.0008, 0.008)
    s += 0.35 * np.sin(2 * np.pi * 180 * pitch * _t(d)) * env(d, 0.001, 0.012)
    s = band(s, None, 9000, 2)
    return reverb(stereo(norm(s), 0.15, pan), 0.08, 0.3, 0.06)


def dun(d=0.9):
    """low muted 'dun' + slightly dissonant tone (alarm without being an alarm)."""
    s = sweep(98, 82, d, 0.3) * env(d, 0.006, 0.25)
    s += 0.35 * np.sin(2 * np.pi * 233 * _t(d)) * env(d, 0.02, 0.3)
    s += 0.3 * np.sin(2 * np.pi * 247 * _t(d)) * env(d, 0.02, 0.3)  # beating minor second
    s = onepole_lp(s, 1200)
    return reverb(stereo(norm(s), 0.2), 0.25, 0.8, 0.25)


def chime(notes=(1046.5, 1568.0, 2093.0), d=1.6, spread=0.0):
    """clean bright chime: sine partials with long decay (+ tiny shimmer)."""
    t = _t(d)
    s = np.zeros_like(t)
    for k, f in enumerate(notes):
        off = int(spread * k * SR)
        part = np.sin(2 * np.pi * f * t) * env(d, 0.003, 0.35 + 0.15 * k) * (0.8 ** k)
        part += 0.15 * np.sin(2 * np.pi * f * 2.01 * t) * env(d, 0.002, 0.12)
        s[off:] += part[:len(s) - off]
    return reverb(stereo(norm(s), 0.4), 0.3, 1.2, 0.35)


def swell(d=1.0, f=55):
    """soft sub swell (rises, then fades)."""
    t = _t(d)
    s = np.sin(2 * np.pi * f * t) * np.sin(np.pi * t / d) ** 2
    s += 0.25 * np.sin(2 * np.pi * f * 2 * t) * np.sin(np.pi * t / d) ** 3
    return stereo(norm(s), 0.05)


def riser(d=0.5):
    """reversed noise riser."""
    fc = np.linspace(800, 9000, int(d * SR))
    x = band(onepole_lp(onepole_lp(noise(d), fc), fc), 200, 10000)
    e = (_t(d) / d) ** 2.2
    return stereo(norm(x * e), 0.5)


def impact(d=1.0):
    """burst impact: sub boom ~55 Hz + mid thud + paper/card flutter (granular noise)."""
    t = _t(d)
    sub = sweep(90, 48, d, 0.25) * env(d, 0.003, 0.32)
    thud = onepole_lp(noise(d), 700) * env(d, 0.001, 0.05) * 1.2
    fl = np.zeros_like(t)
    for _ in range(46):  # grains of paper flutter
        st = int(_rng.uniform(0.02, 0.7) * SR); gd = _rng.uniform(0.01, 0.04)
        g = bandpass(noise(gd), 1500, 7000) * env(gd, 0.001, gd / 3) * _rng.uniform(0.2, 0.6) * np.exp(-st / SR / 0.35)
        fl[st:st + len(g)] += g[:max(0, len(fl) - st)]
    s = norm(sub) + 0.7 * norm(thud) + 0.45 * norm(fl)
    return reverb(stereo(norm(s), 0.5), 0.22, 1.0, 0.3)


def heartbeat(d=1.2):
    """low heartbeat-like pulse (lub-dub)."""
    s = np.zeros(int(d * SR))
    for t0, a in [(0.0, 1.0), (0.22, 0.7)]:
        b = sweep(62, 44, 0.25, 0.4) * env(0.25, 0.006, 0.07)
        i = int(t0 * SR); s[i:i + len(b)] += a * b[:len(s) - i]
    return stereo(norm(onepole_lp(s, 400)), 0.05)


def roomtone(d=1.5):
    x = band(noise(d), 60, 700) * np.sin(np.pi * _t(d) / d) ** 0.5
    return stereo(norm(x), 0.6)


def zoom_whoosh(d=0.75):
    """big whoosh with doppler-like pitch sweep, ending abruptly at the peak (silence follows)."""
    t = _t(d)
    f = np.exp(np.linspace(np.log(500), np.log(6000), len(t)))
    x = noise(d)
    y = band(onepole_lp(onepole_lp(x, f), f) - onepole_lp(x, f * 0.3), 150, 9000)
    tone = sweep(180, 720, d, 1.6) * 0.35
    e = (t / d) ** 2.4
    k = int(0.012 * SR); e[-k:] *= np.linspace(1, 0, k)
    return stereo(norm((norm(y) + tone) * e), 0.6)


def snap(pitch=1.0, body=1.0):
    """soft magnetic snap: tiny click + low body."""
    d = 0.2
    c = bandpass(noise(d), 2500 * pitch, 9000) * env(d, 0.0005, 0.004)
    b = sweep(160 * pitch, 95 * pitch, d, 0.4) * env(d, 0.002, 0.045) * body
    return reverb(stereo(norm(0.5 * norm(c) + norm(b)), 0.2), 0.15, 0.4, 0.1)


def air(d=0.9, pan=0.0):
    """gentle air movement for camera glides."""
    x = noise(d)
    y = bandpass(x, 220, 1600)
    y *= np.sin(np.pi * _t(d) / d) ** 2
    return stereo(norm(y), 0.7, pan)


def ping(freq):
    d = 0.5
    s = np.sin(2 * np.pi * freq * _t(d)) * env(d, 0.002, 0.11)
    s += 0.2 * np.sin(2 * np.pi * freq * 3 * _t(d)) * env(d, 0.001, 0.03)
    return reverb(stereo(norm(s), 0.3), 0.22, 0.6, 0.18)


def shimmer(d=0.45):
    t = _t(d)
    s = np.zeros_like(t)
    for f in (2637, 3136, 3951, 4699):
        s += np.sin(2 * np.pi * f * t + _rng.uniform(0, 6)) * env(d, 0.02, 0.12) * _rng.uniform(.5, 1)
    s += 0.3 * bandpass(noise(d), 4000, 11000) * env(d, 0.01, 0.08)
    return reverb(stereo(norm(s), 0.6), 0.35, 0.7, 0.2)


def whip(d=0.32, direction=1):
    """fast whoosh panned L->R (direction=1) or R->L."""
    t = _t(d)
    x = noise(d)
    y = bandpass(x, 500, 6500)
    y *= np.sin(np.pi * t / d) ** 1.2
    y = norm(y)
    p = np.linspace(-1, 1, len(t)) * direction
    ang = (p + 1) * np.pi / 4
    st = np.stack([y * np.cos(ang), y * np.sin(ang)], 1)
    return reverb(st, 0.12, 0.4, 0.1)


def echo_thump(f=80):
    return reverb(thump(f, 0.35)[:, :], 0.45, 1.0, 0.35)


SOUNDS = {
    "swish": swish, "thump": thump, "pop": pop, "tick": tick, "key": key, "dun": dun, "chime": chime, "swell": swell,
    "riser": riser, "impact": impact, "heartbeat": heartbeat, "roomtone": roomtone, "zoom": zoom_whoosh, "snap": snap,
    "air": air, "ping": ping, "shimmer": shimmer, "whip": whip, "echo": echo_thump,
}


def render_events(events, dur):
    """events: [(time_s, name, gain_db, kwargs)] -> (n, 2) float array."""
    out = np.zeros((int((dur + 2) * SR), 2))
    for t, name, gain, kw in events:
        s = SOUNDS[name](**kw) * db(gain)
        i = int(round(t * SR))
        if i >= len(out):
            continue
        n = min(len(s), len(out) - i)
        out[i:i + n] += s[:n]
    return out[:int(dur * SR)]
