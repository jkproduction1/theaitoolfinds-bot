"""Notion spec ad v2 (Motion Engine saas-01). VO = ElevenLabs "Sarah" (Jan), SFX = Jan-approved ElevenLabs set only.
python3 build_v2.py [--intro]   -> film/v2/index.html (+ v2/sound/plan.json, v2/assets/vo.mp3)
Beat 1: ONE centred line, slots swap "[Docs ▣] here." -> "[Tasks ☑] there." -> "[Notes ▤] somewhere else." (only this phrase
        breaks to 2 lines), the line re-centres with an animated width reflow; tool windows build pressure in 3D at the edges.
Beat 2: windows rush on arcs into ONE card -> container transform into the logo tile -> "Meet [logo] Notion" (centred unit).
Beat 3: the tile grows into the page (container transform), dolly-out reveal, sections slide in (shared axis).
Beat 4: camera arcs into the tasks database; Agent cursor clicks, types 3 rows, statuses cascade to Done.
Beat 5: page recedes on the shared axis, "All in one place." -> page shrinks into the logo tile -> end lockup + tagline.
Rules: motion-engine/styles/principles.md (G: ONE line, max 2; no zoom-through; silky landings; no silence).
Logo assets/notion.svg used unchanged (Jan-supplied)."""
import json, shutil, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
V2 = HERE / "v3_1"
A = V2 / "assets"
INTRO = "--intro" in sys.argv
INTRO_DUR = 6.0
for f in ["gsap.min.js", "inter-latin-400-normal.woff2", "inter-latin-600-normal.woff2", "inter-latin-800-normal.woff2", "notion.svg"]:
    shutil.copy(HERE / "assets" / f, A / f)
for f in ["hyperframes.json", "meta.json", "package.json"]:
    shutil.copy(HERE / f, V2 / f)

# ---------------------------------------------------------------- VO with breathing gaps
LEAD = 0.25
GAPS = {6: 0.10, 8: 0.05, 12: 0.08, 17: 0.12}   # v3 (Jan): tight, no dead pauses (total pauses 0.2–0.25 s)
vw = json.loads((A / "vo_raw.json").read_text())
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(A / "vo_raw.mp3"), "-f", "s16le", "-ac", "1", "-ar", "44100", "-"], capture_output=True).stdout
a = np.frombuffer(raw, np.int16).astype(float)


def quiet_cut(i):
    lo, hi = vw[i]["end"] + 0.02, min(vw[i]["end"] + 0.35, vw[i + 1]["start"] - 0.02)
    best, bt, t = 1e18, (lo + hi) / 2, lo
    while t < hi:
        k = int(t * 44100); e = float((a[k:k + 441] ** 2).mean())
        if e < best: best, bt = e, t + 0.005
        t += 0.005
    return round(bt, 3)


cuts = [quiet_cut(i) for i in sorted(GAPS)]
filt, parts, prev = [f"anullsrc=r=44100:cl=mono,atrim=duration={LEAD}[l0]"], ["[l0]"], 0.0
for k, (i, c) in enumerate(zip(sorted(GAPS), cuts)):
    filt.append(f"[0:a]atrim={prev}:{c},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono,afade=t=in:d=0.01,"
                f"afade=t=out:st={max(0, c - prev - 0.03):.3f}:d=0.03[a{k}];anullsrc=r=44100:cl=mono,atrim=duration={GAPS[i]}[z{k}]")
    parts += [f"[a{k}]", f"[z{k}]"]; prev = c
filt.append(f"[0:a]atrim=start={prev},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono,afade=t=in:d=0.01[al]"); parts.append("[al]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(A / "vo_raw.mp3"), "-filter_complex", ";".join(filt) + ";" + "".join(parts) +
                f"concat=n={len(parts)}:v=0:a=1[o]", "-map", "[o]", "-ar", "44100", str(A / "vo.mp3")], check=True)
W = []
shift = LEAD
for j, w in enumerate(vw):
    W.append({"w": w["word"], "s": round(w["start"] + shift, 3), "e": round(w["end"] + shift, 3)})
    if j in GAPS: shift += GAPS[j]
S = [w["s"] for w in W]
DUR_FULL = round(W[-1]["e"] + 1.9, 2)
DUR = INTRO_DUR if INTRO else DUR_FULL

# ---------------------------------------------------------------- times (picture + sound share these)
T = dict(docs=S[0], here=S[1], tasks=S[2], there=S[3], notes=S[4], somewhere=S[5], els=S[6], meet=S[7], notion=S[8],
         one=S[9], page=S[10], fr=S[11], everything=S[12], your=S[13], agent=S[14], does=S[15], the=S[16], busy=S[17],
         all=S[18], inn=S[19], onew=S[20], place=S[21])
T["exit"] = round(W[6]["e"] - 0.06, 3)
T["rush"] = round(T["exit"] + 0.02, 3)
T["merge"] = round(T["meet"] + 0.05, 3)
T["grow"] = round(W[8]["e"] + 0.02, 3)                 # tile -> page
T["dolly"] = round(T["grow"] + 0.3, 3)
T["toDB"] = round(T["your"] - 0.3, 3)                # camera arcs into the database
T["cur"] = round(T["agent"] - 0.05, 3)                 # Agent cursor arrives
T["typd"] = 0.36
T["rows"] = [round(T["agent"] + 0.02, 3)]          # v3.1: typing starts with "Agent" so the cascade fits before the recede
for _k in range(2): T["rows"].append(round(T["rows"][-1] + T["typd"] + 0.04, 3))
T["cas"] = round(T["rows"][2] + T["typd"] - 0.08, 3)  # Done cascade overlaps the end of the typing
T["casS"] = 0.08; T["casD"] = 0.28
T["back"] = round(T["cas"] + 2 * T["casS"] + T["casD"] - 0.04, 3)  # page recedes right after the cascade lands
T["toTile"] = round(W[21]["e"] - 0.1, 3)             # page -> logo tile
T["end"] = round(T["toTile"] + 0.55, 3)
T["dur"] = DUR

# ---------------------------------------------------------------- tool windows (depth field, kept to the edges)
WIN = [
    ("w0", "card", 250, 380, -1100, -300, 18, -8, "Launch brief — v7 (final).doc", 0.0),
    ("w1", "tab", 830, 520, -1200, -320, -20, 6, "Meeting notes", 0.05),
    ("w2", "list", 850, 1500, -1000, -220, -16, -10, "Tasks", 0.18),
    ("w3", "sticky", 200, 1470, -900, -180, 20, 8, "where's the deck??", 0.3),
    ("w4", "tab", 300, 220, -1300, -380, 12, 10, "Q3 planning", 0.42),
    ("w5", "card", 880, 250, -1200, -260, -24, -6, "Roadmap (old)", 0.55),
    ("w6", "tabD", 170, 640, -1000, -150, 26, 4, "Notes v3", 0.68),
    ("w7", "card", 890, 1330, -1100, -180, -22, 8, "Wiki — draft", 0.8),
    ("w8", "tab", 540, 1700, -1300, -300, 4, -14, "Sprint 14", 0.92),
    ("w9", "list", 130, 1320, -1000, -90, 28, -4, "To-do", 1.05),
    ("w10", "tabD", 880, 660, -900, -70, -26, 6, "Slack export", 1.18),
    ("w11", "sticky", 830, 1780, -800, -50, -18, -10, "ask Sam re pricing", 1.3),
    ("w12", "card", 220, 1820, -760, -10, 22, -12, "Docs / final / final2", 1.45),
    ("w13", "tab", 760, 150, -760, 0, -14, 14, "Where's the brief?", 1.6),
    ("w14", "card", 120, 300, -600, 60, 30, 6, "Notes", 1.8),
    ("w15", "list", 990, 1520, -600, 80, -30, -6, "Launch checklist", 2.0),
    ("f0", "cardF", -40, 1300, -300, 330, 26, -6, "Docs — copy", 1.2),
    ("f1", "cardF", 1120, 560, -300, 360, -28, 8, "Tasks (2)", 2.0),
    ("f2", "cardF", 980, 1900, -300, 300, -18, -12, "Notes", 2.8),
]
IC = {
    "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
    "task": '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M8.5 12.5l2.5 2.5 4.5-5"/>',
    "note": '<path d="M5 4h14v11l-5 5H5z"/><path d="M14 20v-5h5M9 9h6"/>',
    "search": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
    "home": '<path d="M4 11l8-7 8 7v9H4z"/>',
}
svg = lambda k, c="ic": f'<svg viewBox="0 0 24 24" class="{c}">{IC[k]}</svg>'


def win_html(wi):
    i, kind, x, y, z0, z1, ry, rx, lab, tin = wi
    if kind in ("card", "cardF"):
        cls = "wn card fg" if kind == "cardF" else "wn card"
        inner = (f'<div class="bar"><i></i><i></i><i></i><b>{lab}</b></div><div class="ln" style="width:82%"></div>'
                 '<div class="ln"></div><div class="ln" style="width:58%"></div>')
        return f'<div class="{cls}" id="{i}" style="width:460px;height:300px">{inner}</div>'
    if kind == "list":
        rows = "".join(f'<div class="cb"><span></span><em style="width:{w}%"></em></div>' for w in (70, 55, 80))
        return f'<div class="wn card" id="{i}" style="width:380px;height:290px"><div class="bar"><i></i><i></i><i></i><b>{lab}</b></div>{rows}</div>'
    if kind == "sticky":
        return f'<div class="wn sticky" id="{i}" style="width:300px;height:280px"><div class="stx">{lab}</div></div>'
    dark = " dark" if kind == "tabD" else ""
    return f'<div class="wn tab{dark}" id="{i}">{svg("doc")}{lab}</div>'


ROWS = [("Write release notes", "MK", 1), ("Update pricing page", "JS", 1),
        ("Send recap to sales", "", 0), ("Book launch review", "", 0), ("Share demo video", "", 0)]


def db_row(k, r):
    txt, own, done = r
    av = f'<span class="av">{own}</span>' if own else f'<span class="av ai" id="av{k}">A</span>'
    pill = ('<span class="pill done">Done</span>' if done else
            f'<span class="pill ns" id="pl{k}"><b class="pa">Not started</b><b class="pb">Done</b></span>')
    t = txt if done else f'<span class="tt" id="tt{k}"></span>'
    return f'<div class="row" id="row{k}"><span class="tk">{t}</span><span class="ow">{av}</span><span class="st">{pill}</span></div>'


CSS = r"""
@font-face{font-family:Inter;font-weight:400;src:url(assets/inter-latin-400-normal.woff2)}
@font-face{font-family:Inter;font-weight:600;src:url(assets/inter-latin-600-normal.woff2)}
@font-face{font-family:Inter;font-weight:800;src:url(assets/inter-latin-800-normal.woff2)}
:root{--paper:#F7F6F3;--ink:#191919;--acc:#EB5A3C}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--paper);font-family:Inter,sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--paper)}
.L{position:absolute;inset:0}
#bg{position:absolute;left:-240px;top:-240px;width:1560px;height:2400px;
 background:radial-gradient(40% 24% at 50% 48%,#FFFFFF 0%,rgba(255,255,255,0) 78%),radial-gradient(38% 22% at 15% 85%,#EEEBE5 0%,rgba(238,235,229,0) 70%),radial-gradient(34% 20% at 88% 12%,#EFEDE8 0%,rgba(239,237,232,0) 70%),var(--paper)}
.noise{position:absolute;inset:0;opacity:.05;mix-blend-mode:multiply;pointer-events:none;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3'/></filter><rect width='200' height='200' filter='url(%23n)'/></svg>")}
.ic{stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
#world{position:absolute;inset:0;perspective:1500px;perspective-origin:540px 960px}
.wn{position:absolute;left:0;top:0;will-change:transform,opacity;backface-visibility:hidden}
.card{background:#fff;border-radius:26px;box-shadow:0 0 0 1px rgba(25,25,25,.10),0 4px 10px rgba(25,25,25,.14),0 46px 90px -24px rgba(25,25,25,.62)}
.fg{filter:blur(11px)}
.bar{height:56px;display:flex;align-items:center;gap:9px;padding:0 22px;border-bottom:1px solid rgba(25,25,25,.07)}
.bar i{width:13px;height:13px;border-radius:50%;background:#DCD9D3}
.bar b{margin-left:12px;font-weight:600;font-size:28px;color:#3d3b38;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ln{height:16px;border-radius:8px;background:#D9D5CD;margin:22px 28px 0}
.cb{display:flex;align-items:center;gap:16px;padding:20px 26px 0}
.cb span{width:30px;height:30px;border-radius:8px;border:2px solid #C9C6BF;flex:none}
.cb em{display:block;height:14px;border-radius:7px;background:#E7E4DE}
.sticky{background:#F8EDC4;border-radius:8px;box-shadow:0 0 0 1px rgba(25,25,25,.05),0 34px 60px -20px rgba(25,25,25,.40)}
.stx{padding:34px 30px;font-size:34px;line-height:1.35;color:#3f3b33;font-weight:500}
.tab{height:84px;padding:0 34px;border-radius:42px;background:#fff;display:flex;align-items:center;gap:16px;font-size:30px;font-weight:600;color:#55534f;white-space:nowrap;
 box-shadow:0 0 0 1px rgba(25,25,25,.08),0 26px 46px -16px rgba(25,25,25,.40)}
.tab.dark{background:#191919;color:#F7F6F3}.tab .ic{width:34px;height:34px}
/* kinetic words (absolutely laid out by JS) */
#halo{position:absolute;left:-60px;top:520px;width:1200px;height:880px;border-radius:50%;
 background:radial-gradient(closest-side,rgba(247,246,243,.9),rgba(247,246,243,.6) 55%,rgba(247,246,243,0));z-index:5}
#K{position:absolute;inset:0;z-index:6}
.wd{position:absolute;left:0;top:0;font-weight:600;letter-spacing:-.045em;white-space:nowrap;line-height:1;will-change:transform,filter,opacity}
.wd.soft{color:rgba(25,25,25,.62)}
#tile,#mtile{position:absolute;left:0;top:0;background:#fff;box-shadow:0 0 0 1.5px rgba(25,25,25,.07),0 4px 10px rgba(25,25,25,.08),0 30px 56px -18px rgba(25,25,25,.38);overflow:hidden}
#tile{perspective:700px}
.tic{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;backface-visibility:hidden}
.tic svg{width:58%;height:58%}
#mtile{opacity:0;z-index:8}
#mtile img{position:absolute;left:50%;top:50%;width:72%;height:72%;transform:translate(-50%,-50%)}
#sweep{position:absolute;top:-20%;left:0;width:45%;height:140%;background:linear-gradient(100deg,rgba(255,255,255,0),rgba(255,255,255,.95) 50%,rgba(255,255,255,0));transform:translateX(-160%) rotate(12deg);z-index:2}
.chip{position:absolute;left:0;top:0;border-radius:14px;background:#fff;box-shadow:0 0 0 1px rgba(25,25,25,.08),0 18px 30px -12px rgba(25,25,25,.45);opacity:0;z-index:4}
.chip svg{width:60%;height:60%;margin:20%}
/* page */
#cam2{position:absolute;inset:0;z-index:7}
#page{position:absolute;left:0;top:0;background:#fff;opacity:0;overflow:hidden;
 box-shadow:0 0 0 1px rgba(25,25,25,.07),0 4px 12px rgba(25,25,25,.07),0 70px 130px -30px rgba(25,25,25,.42)}
#pin{position:absolute;left:0;top:0;width:900px;height:1330px}
#phd{position:absolute;left:0;right:0;top:0;height:112px;display:flex;align-items:center;gap:18px;padding:0 40px;border-bottom:1px solid rgba(25,25,25,.07)}
#phd img{width:56px;height:56px}
#phd .ws{font-size:32px;font-weight:600}#phd .bc{font-size:30px;color:#8A8884}
.sec{position:absolute;left:44px;right:44px}
.ptitle{font-size:66px;font-weight:600;letter-spacing:-.03em}
.psub{font-size:30px;color:#8A8884;margin-top:8px}
.dcards{display:flex;gap:24px}
.dc{width:256px;height:200px;border-radius:24px;background:#fff;padding:24px;display:flex;flex-direction:column;justify-content:space-between;
 box-shadow:0 0 0 1px rgba(25,25,25,.08),0 3px 8px rgba(25,25,25,.07),0 26px 50px -22px rgba(25,25,25,.35)}
.dc.note{background:#FBF3D6}
.dc .stl{width:72px;height:72px;border-radius:20px;background:#F2F0EB;display:flex;align-items:center;justify-content:center}
.dc.note .stl{background:rgba(255,255,255,.6)}
.dc .stl svg{width:44px;height:44px}
.dc .sl{font-size:34px;font-weight:600}
.dbt{font-size:52px;font-weight:600;letter-spacing:-.03em}
.row{display:flex;align-items:center;height:110px;border-bottom:1px solid rgba(25,25,25,.07);font-size:36px;position:relative}
.row.hd{height:66px;font-size:26px;color:#8A8884}
.tk{width:450px;flex:none;white-space:nowrap}.ow{width:100px;flex:none}.st{flex:1}
.av{display:inline-flex;width:54px;height:54px;border-radius:50%;background:#EDEBE6;font-size:21px;font-weight:600;align-items:center;justify-content:center;color:#555}
.av.ai{background:var(--acc);color:#fff;opacity:0}
.pill{position:relative;display:inline-flex;align-items:center;height:52px;border-radius:26px;font-size:28px;font-weight:600;overflow:hidden;vertical-align:middle;padding:0 20px}
.pill.done{background:var(--ink);color:#F7F6F3}
.pill.ns{background:#EDEBE6;color:#7a7874;width:190px;padding:0}
.pill.ns b{position:absolute;left:0;top:0;width:190px;height:52px;display:flex;align-items:center;justify-content:center}
.pill.ns .pb{background:var(--ink);color:#F7F6F3}
.row.hl{background:linear-gradient(90deg,rgba(235,90,60,.08),rgba(235,90,60,0) 75%)}
.car{display:inline-block;width:3px;height:36px;background:var(--acc);vertical-align:-6px;margin-left:2px}
#agent{position:absolute;left:0;top:0;opacity:0;display:flex;align-items:flex-start;z-index:6}
#agent svg{width:46px;height:46px;fill:var(--acc);stroke:#fff;stroke-width:1.6}
#agent span{margin:36px 0 0 -6px;background:var(--acc);color:#fff;font-size:26px;font-weight:600;padding:6px 14px;border-radius:12px;box-shadow:0 6px 14px -4px rgba(235,90,60,.6)}
/* headlines */
#H{position:absolute;inset:0;z-index:9;pointer-events:none}
.hw{position:absolute;left:0;top:0;font-size:92px;font-weight:600;letter-spacing:-.04em;white-space:nowrap;line-height:1;opacity:0}
.ell{position:absolute;overflow:visible;opacity:0}
.ell path,.ul path{fill:none;stroke:var(--acc);stroke-width:5;stroke-linecap:round}
#tag{position:absolute;left:0;right:0;top:0;text-align:center;font-size:56px;font-weight:500;letter-spacing:-.02em;opacity:0;z-index:9}
.ot{position:relative;display:inline-block;font-weight:600}
.ul{position:absolute;left:-6px;bottom:-24px;width:calc(100% + 12px);height:34px;overflow:visible}
#url{position:absolute;left:0;right:0;text-align:center;font-size:38px;color:#6f6d69;opacity:0;z-index:9}
#lab{position:absolute;left:0;right:0;top:1712px;text-align:center;font-size:24px;color:#9A9894;opacity:0;z-index:9}
"""

field = "".join(win_html(wi) for wi in WIN)
WORDS = [("n0", "Docs"), ("n1", "Tasks"), ("n2", "Notes"), ("a0", "here."), ("a1", "there."), ("a2", "somewhere"), ("a3", "else."),
         ("m0", "Meet"), ("m1", "Notion"), ("e1", "Notion")]
kin = ('<div id="K">' + "".join(f'<span class="wd{" soft" if i == "m0" else ""}" id="{i}">{t}</span>' for i, t in WORDS) +
       '<span id="tile"><span class="tic" id="i0">' + svg("doc") + '</span><span class="tic" id="i1">' + svg("task") +
       '</span><span class="tic" id="i2">' + svg("note") + '</span></span>'
       '<span id="mtile"><img src="assets/notion.svg" alt=""><span id="sweep"></span></span>'
       + "".join(f'<span class="chip" id="c{k}">{svg(["doc", "task", "note", "search", "doc", "note", "task"][k])}</span>' for k in range(7)) + '</div>')
dcards = "".join(f'<div class="dc{" note" if k == 2 else ""}" id="dc{k}"><span class="stl">{svg(ic)}</span><span class="sl">{lab}</span></div>'
                 for k, (ic, lab) in enumerate([("doc", "Docs"), ("task", "Tasks"), ("note", "Notes")]))
page = ('<div id="cam2"><div id="page"><div id="pin">'
        '<div id="phd"><img src="assets/notion.svg" alt=""><span class="ws">Acme Team</span><span class="bc">/ Launch</span></div>'
        '<div class="sec" id="sA" style="top:150px"><div class="ptitle">Launch wiki</div><div class="psub">Everything for Monday’s launch</div></div>'
        f'<div class="sec dcards" id="sB" style="top:330px">{dcards}</div>'
        '<div class="sec" id="sC" style="top:590px"><div class="dbt">Launch tasks</div>'
        '<div class="row hd"><span class="tk">Task</span><span class="ow">Owner</span><span class="st">Status</span></div>'
        + "".join(db_row(k, r) for k, r in enumerate(ROWS)) + '</div>'
        '<div id="agent"><svg viewBox="0 0 24 24"><path d="M4 3l15 7.5-6.2 1.6L10 18.5z"/></svg><span>Agent</span></div>'
        '</div></div></div>')
HW = [("h0", "One"), ("h1", "page"), ("h2", "for"), ("h3", "everything."), ("h4", "Your"), ("h5", "Agent"), ("h6", "does"), ("h7", "the"),
      ("h8", "busywork."), ("h9", "All"), ("h10", "in"), ("h11", "one"), ("h12", "place.")]
heads = ('<div id="H">' + "".join(f'<span class="hw" id="{i}">{t}</span>' for i, t in HW) +
         '<svg class="ell" id="ell" viewBox="0 0 300 120" preserveAspectRatio="none"><path id="ellp" d="M18 66 C 22 22, 270 10, 286 52 C 298 92, 120 112, 40 92 C 8 82, 10 50, 60 34"/></svg>'
         '<div id="tag"><span class="ot">One tool<svg class="ul" viewBox="0 0 400 40" preserveAspectRatio="none"><path id="ulp" d="M6 24 C 90 12, 220 30, 392 14"/></svg></span> to run your company.</div>'
         '<div id="url">notion.com</div><div id="lab">Unofficial spec ad · not affiliated with Notion</div></div>')
body = (f'<div class="clip L" data-start="0" data-duration="{DUR}" data-track-index="1">'
        '<div id="bg"></div><div id="cam" class="L"><div id="world">' + field + '</div>'
        '<div id="halo"></div>' + page + kin + heads + '</div><div class="noise"></div></div>')

JS = r"""
window.__timelines=window.__timelines||{};
const T=__T__, WIN=__WIN__, ROWS=__ROWS__, DUR=T.dur;
const tl=gsap.timeline({paused:true});
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
function bez(x1,y1,x2,y2){const cx=3*x1,bx=3*(x2-x1)-cx,ax=1-cx-bx,cy=3*y1,by=3*(y2-y1)-cy,ay=1-cy-by;
 const X=t=>((ax*t+bx)*t+cx)*t,Y=t=>((ay*t+by)*t+cy)*t,dX=t=>(3*ax*t+2*bx)*t+cx;
 return p=>{if(p<=0)return 0;if(p>=1)return 1;let t=p;for(let i=0;i<8;i++){const d=dX(t);if(Math.abs(d)<1e-6)break;t-=(X(t)-p)/d;t=Math.min(1,Math.max(0,t));}return Y(t);};}
const LAND=bez(0.16,1,0.3,1), GLIDE=bez(0.42,0,0.12,1), OUT=bez(0.5,0,0.9,0.4), ARCX=bez(0.55,0,0.25,1), ARCY=bez(0.3,0,0.15,1), IO=bez(0.65,0,0.2,1);
const set=(t,v,p)=>tl.set(t,v,p);
function ft(t,f,to,p){to=Object.assign({immediateRender:false},to);return tl.fromTo(t,f,to,p);}
const dop=z=>Math.max(.8,Math.min(1,1-(-z-200)/3000));
const end=(t)=>Math.max(.4,DUR-t);

// ===== layout engine: fit font so the widest beat-1 line is ~830 px (≈ 89 % of the safe width) =====
const SAFE=1080*0.86, TARGET=830;
function fsize(ids,F){ids.forEach(i=>$('#'+i).style.fontSize=F+'px');}
const B1=['n0','n1','n2','a0','a1','a2','a3'];
fsize(B1,100);
const w100=i=>$('#'+i).offsetWidth;
const GAP=0.26, TILE=1.02;
const lineW=(ids,tile,F)=>ids.reduce((s,i)=>s+w100(i)*F/100,0)+(tile?TILE*F:0)+GAP*F*(ids.length+(tile?1:0)-1);
const F=Math.floor(Math.min(100*SAFE*0.87/Math.max(lineW(['n0','a0'],1,100),lineW(['n1','a1'],1,100)), 100*SAFE*0.985/lineW(['a2','a3'],0,100)));
fsize(B1,F);
// baseline + x-height for Inter (measured from the font box): baseline at 0.86em with line-height 1 -> measure via probe
function baseline(F){const p=document.createElement('span');p.className='wd';p.style.fontSize=F+'px';p.innerHTML='x<i style="display:inline-block;width:1px;height:0;vertical-align:baseline"></i>';
  document.body.appendChild(p);const b=p.querySelector('i').getBoundingClientRect().top-p.getBoundingClientRect().top;p.remove();return b;}
const XH=0.546;
const bl=baseline(F);
const ww=i=>$('#'+i).offsetWidth;
// a "line" = items [{id,w,tile}] centred on 540; returns x per item at given centre y (baseline aligned)
function layout(items,cy,Fs,blF){const tot=items.reduce((s,it)=>s+it.w,0)+GAP*Fs*(items.length-1);let x=540-tot/2;const out={};
  const base=cy+XH*Fs/2;                       // x-height axis sits on cy
  items.forEach(it=>{out[it.id]={x:x,y:it.tile?base-XH*Fs/2-it.w/2:base-blF,w:it.w};x+=it.w+GAP*Fs;});return out;}
const TS=Math.round(TILE*F);
const st=(arr)=>arr.map(i=>i==='tile'?{id:'tile',w:TS,tile:1}:{id:i,w:ww(i)});
const L0=layout(st(['n0','tile','a0']),960,F,bl), L1=layout(st(['n1','tile','a1']),960,F,bl);
const L2a=layout(st(['n2','tile']),960,F,bl);
L1.a0={x:L1.a1.x,y:L1.a1.y,w:L1.a1.w};   // 'here.' slides into the adverb slot of the new line before it swaps
const LH=F*1.18;
const L2b=Object.assign(layout(st(['n2','tile']),960-LH/2,F,bl),layout(st(['a2','a3']),960+LH/2,F,bl));
set('#tile',{width:TS,height:TS,borderRadius:TS*0.26},0);
B1.forEach(i=>set('#'+i,{opacity:0},0));
const P=(id,L)=>({x:L[id].x,y:L[id].y});

// ===== camera breath + background =====
ft('#cam',{scale:1},{scale:1.05,duration:T.rush,ease:'sine.inOut',transformOrigin:'540px 960px'},0);
ft('#cam',{scale:1.05},{scale:0.99,duration:T.notion-T.rush,ease:'sine.inOut',transformOrigin:'540px 960px'},T.rush);
ft('#cam',{scale:0.99},{scale:1.02,duration:T.grow-T.notion,ease:'sine.inOut',transformOrigin:'540px 960px'},T.notion);
ft('#bg',{x:0,y:0},{x:-90,y:-80,duration:DUR,ease:'none'},0);

// ===== depth field (edges), calmer behind the text from ~3 s =====
WIN.forEach((w)=>{const [id,kind,x,y,z0,z1,ry,rx,lab,tin]=w; const el=document.getElementById(id);
  const bw=el.offsetWidth,bh=el.offsetHeight, px=x-bw/2, py=y-bh/2, life=T.rush-tin;
  const central=Math.abs(y-960)<420;           // closer to the text band -> quieter
  set(el,{x:px,y:py,z:z0,rotationY:ry,rotationX:rx,opacity:0},0);
  ft(el,{opacity:0},{opacity:dop(z0)*(central?.75:1),duration:.9,ease:'power1.out'},tin);
  const dx=(x-540)*0.16, dy=(y-960)*0.12;      // drift OUTWARD (away from the line)
  ft(el,{z:z0,x:px,y:py,rotationY:ry,rotationX:rx},{z:z1,x:px+dx,y:py+dy,rotationY:ry*0.7,rotationX:rx*0.7,duration:life,ease:'power1.in'},tin);
  if(central) ft(el,{opacity:dop(z0)*.75},{opacity:.45,duration:.8,ease:'power1.inOut'},2.8);
});

// ===== beat 1: one line, slots swap, line re-centres =====
function wordIn(id,s,L,first,yEnd){const p=P(id,L),t0=s-0.1;set('#'+id,{x:p.x,y:p.y},t0);   // s = spoken onset; yEnd = time the word's next y tween starts
  const yd=Math.max(.2,Math.min(.55,(yEnd||99)-t0-0.02));
  ft('#'+id,{opacity:0},{opacity:1,duration:.1,ease:'power1.out'},t0);
  ft('#'+id,{filter:'blur(14px)'},{filter:'blur(0px)',duration:.16,ease:'power2.out'},t0);
  ft('#'+id,{y:p.y+(first?F*0.35:F*0.5)},{y:p.y,duration:yd,ease:LAND},t0);}
function wordOut(id,sNext,L){const p=P(id,L);ft('#'+id,{y:p.y,opacity:1,filter:'blur(0px)'},{y:p.y-F*0.9,opacity:0,filter:'blur(16px)',duration:.2,ease:OUT},sNext-0.3);}   // gone exactly when the next word starts (sNext-0.1)
function glide(id,t,La,Lb,d){ft('#'+id,{x:La[id].x,y:La[id].y},{x:Lb[id].x,y:Lb[id].y,duration:d||.62,ease:LAND},t);}
set('#i1',{rotationX:-90,opacity:0},0); set('#i2',{rotationX:-90,opacity:0},0);
// first state: Docs + tile arrive (frame 0 already moving)
wordIn('n0',T.docs,L0,true);
set('#tile',{x:L0.tile.x,y:L0.tile.y},0);
ft('#tile',{y:L0.tile.y+60,opacity:0,scale:.9,filter:'blur(14px)'},{y:L0.tile.y,opacity:1,scale:1,filter:'blur(0px)',duration:.7,ease:LAND},T.docs-0.12);
wordIn('a0',T.here,L0,false,T.tasks-0.1);
function flip(k,t){ft('#i'+(k-1),{rotationX:0,opacity:1},{rotationX:90,opacity:0,duration:.2,ease:'power2.in'},t-0.3);
  ft('#i'+k,{rotationX:-90,opacity:0},{rotationX:0,opacity:1,duration:.45,ease:LAND},t-0.1);}
// -> Tasks there.
wordOut('n0',T.tasks,L0); wordIn('n1',T.tasks,L1,false,T.notes-0.3); glide('tile',T.tasks-0.1,L0,L1); glide('a0',T.tasks-0.1,L0,L1,.3); flip(1,T.tasks);
wordOut('a0',T.there,L1); wordIn('a1',T.there,L1,false,T.notes-0.3);
// -> Notes (single line "Notes ▤"), then it lifts to make room for "somewhere else." (2 lines max)
wordOut('n1',T.notes,L1); wordIn('n2',T.notes,L2a,false,T.somewhere-0.16); glide('tile',T.notes-0.1,L1,L2a); flip(2,T.notes);
ft('#tile',{backgroundColor:'#FFFFFF'},{backgroundColor:'#FBF3D6',duration:.5,ease:LAND},T.notes);
wordOut('a1',T.notes,L1);
glide('n2',T.somewhere-0.16,L2a,L2b,.7); glide('tile',T.somewhere-0.16,L2a,L2b,.7);
wordIn('a2',T.somewhere,L2b,false,T.exit+0.03); wordIn('a3',T.els,L2b,false,T.exit+0.06);
// line leaves on the shared axis (up) as the windows rush in
['n2','a2','a3'].forEach((id,k)=>{const p=P(id,L2b);ft('#'+id,{y:p.y,opacity:1,filter:'blur(0px)'},{y:p.y-F*1.3,opacity:0,filter:'blur(18px)',duration:.24,ease:OUT},T.exit+k*.02);});
ft('#tile',{y:L2b.tile.y,opacity:1,filter:'blur(0px)'},{y:L2b.tile.y-F*1.3,opacity:0,filter:'blur(18px)',duration:.24,ease:OUT},T.exit);
ft('#halo',{opacity:1},{opacity:0,duration:.6,ease:'power1.in'},T.exit);

// ===== beat 2: rush -> one card -> logo tile; "Meet [logo] Notion" centred as a unit, ≥ beat-1 size =====
const FM=Math.max(F,Math.floor(F*1.0)); fsize(['m0','m1','e1'],FM); const blm=baseline(FM); const TM=Math.round(TILE*FM);
const LM=layout([{id:'m0',w:ww('m0')},{id:'mtile',w:TM,tile:1},{id:'m1',w:ww('m1')}],960,FM,blm);
set('#m0',{x:LM.m0.x,y:LM.m0.y,opacity:0},0); set('#m1',{x:LM.m1.x,y:LM.m1.y,opacity:0},0);
const TX=LM.mtile.x+TM/2, TY=LM.mtile.y+TM/2;
const order=WIN.map(w=>[w,Math.hypot(w[2]-540,w[3]-960)]).sort((a,b)=>a[1]-b[1]);
order.forEach(([w,d],k)=>{const [id,kind,x,y,z0,z1,ry,rx]=w; const el=document.getElementById(id); const bw=el.offsetWidth,bh=el.offsetHeight;
  const t0=T.rush+k*0.018, sx=x-bw/2+(x-540)*0.16, sy=y-bh/2+(y-960)*0.12;
  ft(el,{x:sx},{x:TX-bw/2,duration:.48,ease:ARCX},t0); ft(el,{y:sy},{y:TY-bh/2,duration:.48,ease:ARCY},t0);
  ft(el,{z:z1,rotationY:ry*0.7,rotationX:rx*0.7,scale:1},{z:0,rotationY:0,rotationX:0,scale:.32,duration:.48,ease:ARCX},t0);
  ft(el,{opacity:.6},{opacity:0,duration:.14,ease:'power1.in'},t0+.38);});
const M='#mtile';
set(M,{x:TX-170,y:TY-150,width:340,height:300,borderRadius:34,opacity:0,scale:.6},0);
ft(M,{opacity:0,scale:.6},{opacity:1,scale:1,duration:.28,ease:LAND},T.rush+0.26);
ft(M,{x:TX-170,y:TY-150,width:340,height:300,borderRadius:34},{x:TX-TM/2,y:TY-TM/2,width:TM,height:TM,borderRadius:TM*0.26,duration:.5,ease:LAND},Math.max(T.rush+0.36,T.merge-0.12));
ft('#mtile img',{opacity:0},{opacity:1,duration:.5,ease:LAND},T.merge);
ft('#m0',{opacity:0},{opacity:1,duration:.1},T.meet-0.1); ft('#m0',{filter:'blur(14px)'},{filter:'blur(0px)',duration:.16,ease:'power2.out'},T.meet-0.1); ft('#m0',{x:LM.m0.x-50},{x:LM.m0.x,duration:.6,ease:LAND},T.meet-0.1);
ft('#m1',{opacity:0},{opacity:1,duration:.1},T.notion-0.1); ft('#m1',{filter:'blur(14px)'},{filter:'blur(0px)',duration:.16,ease:'power2.out'},T.notion-0.1); ft('#m1',{x:LM.m1.x+40},{x:LM.m1.x,duration:.6,ease:LAND},T.notion-0.1);
ft('#sweep',{xPercent:-160},{xPercent:260,duration:.9,ease:'power2.inOut'},T.notion+0.3);
// drifting chips (parallax) from the merge to the end
const CH=[[140,520,64,.6],[940,600,52,.9],[200,1400,58,.75],[880,1340,72,.5],[520,300,44,1],[660,1640,54,.8],[80,980,46,1.1]];
CH.forEach(([x,y,s,sp],k)=>{ft('#c'+k,{x:x,y:y,width:s,height:s,opacity:0,scale:.6},{opacity:.9,scale:1,duration:.6,ease:LAND},T.merge+0.1+k*0.05);
  ft('#c'+k,{x:x,y:y,rotation:0},{x:x+(x-540)*0.22*sp,y:y-140*sp,rotation:(k%2?10:-10)*sp,duration:end(T.merge),ease:'none'},T.merge+0.1);
  ft('#c'+k,{opacity:.9},{opacity:.35,duration:.6,ease:'power1.inOut'},T.grow);});

// ===== beat 3: tile grows into the page (container transform), dolly-out reveal =====
const PG={x:90,y:500,w:900,h:1330};
set('#page',{x:TX-TM/2,y:TY-TM/2,width:TM,height:TM,borderRadius:TM*0.26,opacity:0},0);
set('#pin',{scale:TM/PG.w,transformOrigin:'0 0',opacity:0},0);
ft('#page',{opacity:0},{opacity:1,duration:.12,ease:'none'},T.grow);
ft('#page',{x:TX-TM/2,y:TY-TM/2,width:TM,height:TM,borderRadius:TM*0.26},{x:PG.x,y:PG.y,width:PG.w,height:PG.h,borderRadius:40,duration:.85,ease:IO},T.grow);
ft('#pin',{scale:TM/PG.w,opacity:0},{scale:1,opacity:1,duration:.85,ease:IO},T.grow);
ft(M,{opacity:1},{opacity:0,duration:.2,ease:'power1.in'},T.grow+0.05);
['m0','m1'].forEach((id,k)=>{const p=LM[id];ft('#'+id,{y:p.y,opacity:1,filter:'blur(0px)'},{y:p.y-120,opacity:0,filter:'blur(16px)',duration:.3,ease:OUT},T.grow+k*0.03);});
// dolly-out: camera starts close on the header and pulls back on an arc
ft('#cam2',{scale:1.32,x:120,y:300},{scale:1.08,x:0,y:-40,duration:1.5,ease:LAND,transformOrigin:'540px 960px'},T.dolly);
ft('#page',{rotation:0},{rotation:0.6,duration:Math.max(.3,T.toDB-T.dolly),ease:'sine.inOut'},T.dolly);
// sections slide into place (shared axis y), staggered
['#sA','#sB','#sC'].forEach((s,k)=>ft(s,{y:90,opacity:0},{y:0,opacity:1,duration:.8,ease:LAND},T.dolly+0.25+k*0.16));
$$('.dc').forEach((c,k)=>ft(c,{y:60,scale:.92,opacity:0},{y:0,scale:1,opacity:1,duration:.7,ease:LAND},T.dolly+0.45+k*0.08));
// headline: 2 lines max, centred
const FH=92; const hw=i=>$('#'+i).offsetWidth;
function hline(ids,cy){const tot=ids.reduce((s,i)=>s+hw(i),0)+0.26*FH*(ids.length-1);let x=540-tot/2;const o={};ids.forEach(i=>{o[i]={x:x,y:cy-FH*0.5};x+=hw(i)+0.26*FH;});return o;}
const HA=Object.assign(hline(['h0','h1'],250),hline(['h2','h3'],360));
function hIn(id,s,Lh){const t0=s-0.1;set('#'+id,{x:Lh[id].x,y:Lh[id].y},t0);ft('#'+id,{opacity:0},{opacity:1,duration:.1,ease:'power1.out'},t0);ft('#'+id,{filter:'blur(12px)'},{filter:'blur(0px)',duration:.16,ease:'power2.out'},t0);ft('#'+id,{y:Lh[id].y+50},{y:Lh[id].y,duration:.5,ease:LAND},t0);}
function hOut(id,t,Lh){ft('#'+id,{y:Lh[id].y,opacity:1,filter:'blur(0px)'},{y:Lh[id].y-80,opacity:0,filter:'blur(14px)',duration:.32,ease:OUT},t);}
hIn('h0',T.one,HA);hIn('h1',T.page,HA);hIn('h2',T.fr,HA);hIn('h3',T.everything,HA);

// ===== beat 4: camera arcs into the database; Agent clicks, types, Done cascade =====
const HB=Object.assign(hline(['h4','h5'],250),hline(['h6','h7','h8'],360));
['h0','h1','h2','h3'].forEach((id,k)=>hOut(id,T.your-0.42+k*0.02,HA));
hIn('h4',T.your,HB);hIn('h5',T.agent,HB);hIn('h6',T.does,HB);hIn('h7',T.the,HB);hIn('h8',T.busy,HB);
const eb=HB.h5; set('#ell',{x:eb.x-34,y:eb.y-26,width:hw('h5')+68,height:FH*1.5},0);
const ep=$('#ellp'), EL=ep.getTotalLength(); ep.style.strokeDasharray=EL;
ft('#ell',{opacity:0},{opacity:1,duration:.1},T.agent+0.12); ft(ep,{strokeDashoffset:EL},{strokeDashoffset:0,duration:.45,ease:IO},T.agent+0.12);
// camera: page moves up + scales so the DB rows are big (UI text ≥ 28 px * 1.35)
ft('#cam2',{scale:1.08,x:0,y:-40},{scale:1.2,x:30,y:-600,duration:1.1,ease:IO,transformOrigin:'540px 960px'},T.toDB);
ft('#sA',{opacity:1},{opacity:0,duration:.5},T.toDB); ft('#sB',{opacity:1},{opacity:0,duration:.5},T.toDB);
// Agent cursor on an arc to row 2
const rowY=k=>590+66+52+104*k+ (k>=0?66:0);     // approx centre of DB row k inside #pin (relative)
const R=k=>{const r=$('#row'+k);return {x:44+300,y:590+r.offsetTop+52};};
set('#agent',{x:900,y:R(2).y+260,opacity:0},0);
ft('#agent',{opacity:0},{opacity:1,duration:.25},T.cur);
ft('#agent',{x:900},{x:R(2).x+120,duration:.7,ease:ARCX},T.cur); ft('#agent',{y:R(2).y+260},{y:R(2).y-8,duration:.7,ease:ARCY},T.cur);
ROWS.forEach((r,k)=>{if(r[2])return; const t0=T.rows[k-2]; const txt=r[0]; const el=$('#tt'+k);
  if(k>2){ft('#agent',{y:R(k-1).y-8},{y:R(k).y-8,duration:.22,ease:LAND},t0-0.24);}
  ft('#agent',{scale:1},{scale:.9,duration:.06,yoyo:true,repeat:1},t0-0.1);                 // click
  ft('#row'+k,{backgroundColor:'rgba(235,90,60,0)'},{backgroundColor:'rgba(235,90,60,0.08)',duration:.2},t0-0.08);
  ft('#row'+k,{backgroundColor:'rgba(235,90,60,0.08)'},{backgroundColor:'rgba(235,90,60,0)',duration:.4},t0+T.typd+0.1);
  // natural typing: seeded per-character cadence + a tiny pause before the last word
  let seed=k*97+13; const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647;};
  const lastSp=txt.lastIndexOf(' '); const wts=[...txt].map((c,i)=>(0.65+0.7*rnd())*(c===' '?1.4:1)+(i===lastSp+1?2.6:0));
  const cum=[];wts.reduce((s,w,i)=>{cum[i]=s+w;return cum[i];},0); const TOT=cum[cum.length-1];
  const obj={p:0}; ft(obj,{p:0},{p:1,duration:T.typd,ease:'none',onUpdate:()=>{let n=0;while(n<cum.length&&cum[n]<=obj.p*TOT+1e-9)n++;
    el.innerHTML=txt.slice(0,n)+(n<txt.length?'<i class="car"></i>':'');}},t0);
  ft('#av'+k,{opacity:0,scale:.6},{opacity:1,scale:1,duration:.4,ease:LAND},t0+T.typd);
});
// Done cascade
[2,3,4].forEach(k=>set('#pl'+k+' .pb',{yPercent:100},0));
[2,3,4].forEach((k,i)=>{ft('#pl'+k+' .pb',{yPercent:100},{yPercent:0,duration:T.casD,ease:LAND},T.cas+i*T.casS);
  ft('#pl'+k+' .pa',{yPercent:0},{yPercent:-100,duration:T.casD,ease:LAND},T.cas+i*T.casS);
  ft('#pl'+k,{scale:1},{scale:1.06,duration:.12,ease:'power2.out'},T.cas+i*T.casS); ft('#pl'+k,{scale:1.06},{scale:1,duration:.3,ease:LAND},T.cas+i*T.casS+0.12);});
ft('#agent',{opacity:1},{opacity:0,duration:.2},T.back);

// ===== beat 5: page recedes on the shared axis, "All in one place.", page -> logo tile, end lockup =====
['h4','h5','h6','h7','h8'].forEach((id,k)=>hOut(id,T.all-0.44+k*0.02,HB)); ft('#ell',{opacity:1},{opacity:0,duration:.3},T.all-0.44);
ft('#cam2',{scale:1.2,x:30,y:-600},{scale:1,x:0,y:0,duration:.85,ease:'power3.out',transformOrigin:'540px 960px'},T.back);
set('#page',{transformOrigin:'0 0'},0);
const PR={x:540-PG.w*0.25,y:1200-PG.h*0.25};   // page recedes to half size, centred under the line
ft('#page',{x:PG.x,y:PG.y,scale:1},{x:PR.x,y:PR.y,scale:.5,duration:.85,ease:'power3.out'},T.back);
ft('#sA',{opacity:0},{opacity:1,duration:.4},T.back+0.45); ft('#sB',{opacity:0},{opacity:1,duration:.4},T.back+0.45);
let FA=Math.round(F*1.0); { const ids=['h9','h10','h11','h12']; ids.forEach(i=>$('#'+i).style.fontSize=FA+'px'); const tot=ids.reduce((s,i)=>s+hw(i),0)+0.26*FA*3; if(tot>SAFE*0.92){FA=Math.floor(FA*SAFE*0.92/tot);} } const HC=hline(['h9','h10','h11','h12'],520).constructor===Object?(()=>{['h9','h10','h11','h12'].forEach(i=>$('#'+i).style.fontSize=FA+'px');return null;})():null;
const hlA=(()=>{const ids=['h9','h10','h11','h12'];const tot=ids.reduce((s,i)=>s+hw(i),0)+0.26*FA*3;let x=540-tot/2;const o={};ids.forEach(i=>{o[i]={x:x,y:440-FA*0.5};x+=hw(i)+0.26*FA;});return o;})();
hIn('h9',T.all,hlA);hIn('h10',T.inn,hlA);hIn('h11',T.onew,hlA);hIn('h12',T.place,hlA);
// page shrinks into the logo tile (container transform back), end lockup = tile + "Notion" centred, same size as beat 1
const FE=Math.round(FM*1.18), TE=Math.round(TILE*FE); fsize(['e1'],FE); const ble=baseline(FE); const LE=layout([{id:'etile',w:TE,tile:1},{id:'e1',w:ww('e1')}],920,FE,ble);
const EX=LE.etile.x, EY=LE.etile.y, TMm=TM; 
// content stays visible and scales down WITH the card (no blank card), height tightens to a square on the way
ft('#page',{x:PR.x,y:PR.y,scale:.5,height:PG.h,borderRadius:40},{x:EX,y:EY,scale:TE/PG.w,height:PG.w,borderRadius:PG.w*0.26,duration:.6,ease:IO},T.toTile);
set(M,{x:EX,y:EY,width:TE,height:TE,borderRadius:TE*0.26,scale:1},T.toTile+0.42);
ft(M,{opacity:0},{opacity:1,duration:.16},T.toTile+0.44); ft('#page',{opacity:1},{opacity:0,duration:.14},T.toTile+0.5);
set('#mtile img',{opacity:1},T.toTile+0.5);
['h9','h10','h11','h12'].forEach((id,k)=>ft('#'+id,{y:hlA[id].y,opacity:1,filter:'blur(0px)'},{y:hlA[id].y-90,opacity:0,filter:'blur(14px)',duration:.4,ease:OUT},T.end-0.1+k*0.03));
set('#e1',{x:LE.e1.x,y:LE.e1.y,opacity:0},0);
ft('#e1',{x:LE.e1.x+40,opacity:0,filter:'blur(14px)'},{x:LE.e1.x,opacity:1,filter:'blur(0px)',duration:.75,ease:LAND},T.end);
ft('#sweep',{xPercent:-160},{xPercent:260,duration:.9,ease:'power2.inOut'},T.end+0.35);
set('#tag',{y:920+FE*0.8},0); ft('#tag',{opacity:0,y:920+FE*0.8+40},{opacity:1,y:920+FE*0.8,duration:.7,ease:LAND},T.end+0.3);
const up=$('#ulp'),UL=up.getTotalLength(); up.style.strokeDasharray=UL; ft(up,{strokeDashoffset:UL},{strokeDashoffset:0,duration:.5,ease:IO},T.end+0.8);
set('#url',{y:920+FE*0.8+110},0); ft('#url',{opacity:0},{opacity:1,duration:.6,ease:LAND},T.end+0.6);
ft('#lab',{opacity:0},{opacity:1,duration:.6},T.end+0.8);
ft('#cam',{scale:1.02},{scale:1.06,duration:end(T.end),ease:'sine.out',transformOrigin:'540px 960px'},T.end);
if(DUR>T.grow) ft('#cam',{scale:1.02},{scale:1.02,duration:Math.max(.01,T.end-T.grow),ease:'none'},T.grow);

tl.to({},{duration:0.001},DUR-0.001);
window.__timelines['main']=tl; tl.seek(0);
"""
JS = JS.replace("__T__", json.dumps(T)).replace("__WIN__", json.dumps(WIN)).replace("__ROWS__", json.dumps(ROWS))
doc = ('<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8">'
       '<meta name="viewport" content="width=1080, height=1920"><script src="assets/gsap.min.js"></script>'
       f'<style>{CSS}</style></head><body>\n'
       f'<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-motion-blur="off">\n'
       + body + f'\n</div><script>{JS}</script></body></html>')
(V2 / "index.html").write_text(doc)

# ---------------------------------------------------------------- SOUND PLAN (approved samples only): [t, sample, dB, semitones, pan, dur?]
E = []
def ev(t, s, g, st=0.0, pan=0.0, dur=None):
    if t < DUR: E.append([round(t, 3), s, g, st, pan] + ([dur] if dur else []))
ev(0.0, "whoosh_soft_a", -14, -3)
ev(T["docs"] - 0.12, "pop_soft_1", -16, -2)
ev(T["here"] - 0.1, "word_flick", -17, 0, 0.1)
for k, (t, st) in enumerate([(T["tasks"], 2), (T["notes"], -1)]):
    ev(t - 0.1, "word_flick", -15, st, -0.1)
    ev(t - 0.06, "pop_soft_2" if k == 0 else "pop_soft_1", -15, st)      # icon flip lands with the noun
for t, st in [(T["there"], 1), (T["somewhere"], -2), (T["els"], 0)]:
    ev(t - 0.1, "word_flick", -17, st, 0.12)
for w in WIN:
    if w[0] in ("w2", "w6", "w9", "w11", "w13", "w15"):
        ev(w[9] + 0.15, "pop_soft_2", -28, -5 + (int(w[0][1:]) % 5), (w[2] - 540) / 700)
ev(1.6, "whoosh_soft_a", -24, -6, -0.4); ev(2.7, "whoosh_soft_a", -22, -5, 0.4)
ev(T["rush"] - 0.05, "whoosh_soft_a", -11, -1)
ev(T["rush"] + 0.32, "snap_soft", -13); ev(T["rush"] + 0.42, "snap_soft", -18, 3, 0.2)
ev(T["merge"] + 0.02, "click_soft", -14, -2); ev(T["merge"] + 0.1, "pop_soft_1", -12)
ev(T["meet"] - 0.1, "word_flick", -19, -3, -0.15); ev(T["notion"] - 0.1, "word_flick", -19, 2, 0.15)
# beat 3
ev(T["grow"], "whoosh_soft_a", -12, -2)
for k in range(3):
    ev(T["dolly"] + 0.25 + k * 0.16 + 0.35, "snap_soft", -16 - k, k * 2, (k - 1) * 0.3)
ev(T["one"] - 0.1, "word_flick", -20, 1); ev(T["everything"] - 0.1, "word_flick", -20, -1)
# beat 4
ev(T["toDB"], "whoosh_soft_a", -15, -4, 0.2)
ev(T["agent"] + 0.12, "pop_soft_2", -17, 3)                 # ellipse
ev(T["cur"], "pop_soft_1", -18, 4, 0.3)                       # cursor arrives
for k, t0 in enumerate(T["rows"]):
    ev(t0 - 0.1, "click_soft", -12, k)
    ev(t0, "typing_soft", -6, 0, 0.1, T["typd"] + 0.08)       # Jan: typing louder
    ev(t0 + T["typd"], "pop_soft_2", -20, 5)
for i in range(3):
    ev(T["cas"] + i * T["casS"], "ping_done", -13, [0, 3, 5][i], (i - 1) * 0.25)
# beat 5
ev(T["back"], "whoosh_soft_a", -14, -3)
ev(T["all"] - 0.1, "word_flick", -19, 0)
ev(T["toTile"], "whoosh_soft_a", -13, 1)
ev(T["toTile"] + 0.44, "snap_soft", -11); ev(T["toTile"] + 0.5, "pop_soft_1", -12, -2)
ev(T["end"], "word_flick", -18, 2)
ev(T["end"] + 0.8, "pop_soft_2", -18, 4)                       # underline
E.sort()
_bt = json.loads((HERE.parents[3] / "video/public/music/beats.json").read_text())["t2"]["beats"]
MUSIC_START = round(min([x for x in _bt if 81 < x < 92], key=lambda x: abs((x - T["meet"]) - 81.1)) - T["meet"], 3)
plan = {"dur": DUR, "music_start": MUSIC_START, "music": "t2", "vo": "vo.mp3", "T": T, "words": W, "events": E, "sfx_dir": str(V2 / "sfx")}
(V2 / "sound").mkdir(exist_ok=True)
(V2 / "sound" / "plan.json").write_text(json.dumps(plan, indent=0))
print("ok DUR", DUR, "events", len(E), {k: T[k] for k in ("grow", "toDB", "rows", "cas", "back", "toTile", "end")})
