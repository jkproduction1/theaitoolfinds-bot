"""Motion Engine · template "Motion · SaaS #1" (saas-01). Built from the Notion v3.1 film Jan approved (2026-12-16).

ONE brand file in, finished film out. Everything visual / motion / sound that made v3.1 good is LOCKED in this file;
the brand file only fills slots (text, logo, 3 colours, icons, UI content, voice, music).

  python3 build.py BRAND.json --script            # validate slots + print the VO script (send it to the voice workflow)
  python3 build.py BRAND.json --vo DIR [--intro]  # DIR has vo_raw.mp3 + vo_raw.json (ElevenLabs word timings)
                                                  # -> out/<slug>/ (index.html, assets, sound/plan.json)
  ./run.sh BRAND.json VO_DIR                      # build + HyperFrames render + mix -> out/<slug>/<slug>.mp4

Story (locked): 1 three scattered tools swap in ONE line -> 2 they rush into one card -> logo -> "<intro> [logo] <name>"
3 the tile grows into the product page (dolly-out) -> 4 camera into the database, the "agent" fills 3 rows, statuses
cascade -> 5 page recedes, closing line, page shrinks into the logo, end lockup + tagline + URL (+ disclaimer).
Timing is anchored to the VO words (never to fixed seconds); pauses between sentences are cut/padded to 0.12–0.25 s.
The build fails loudly when a slot is too long or a beat would break its min/max/reading time, and says what to shorten.
Rules: motion-engine/styles/principles.md. Logo file is used unchanged."""
import json, re, shutil, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent
TPL = json.loads((HERE / "template.json").read_text())
LIM, TR = TPL["limits"], TPL["timing_rules"]
SFX_LIB = HERE.parents[2] / "sound" / "library"


class SlotError(SystemExit):
    pass


def fail(msg):
    raise SlotError("\n✗ TEMPLATE saas-01: " + msg + "\n")


# ---------------------------------------------------------------- brand + slot validation
args = sys.argv[1:]
if not args or args[0].startswith("-"):
    fail("usage: build.py BRAND.json [--script | --vo DIR] [--intro]")
BRAND_P = Path(args[0]).resolve()
B = json.loads(BRAND_P.read_text())
SLUG = re.sub(r"[^a-z0-9]+", "-", B.get("slug", B["name"]).lower()).strip("-")


def chk(cond, msg):
    if not cond: fail(msg)


def words(s):
    return s.split()


def validate(b):
    L = LIM
    chk(len(b["name"]) <= L["name"]["max_chars"], f'name "{b["name"]}" is {len(b["name"])} chars (max {L["name"]["max_chars"]}). Use a shorter brand name.')
    iw = b.get("intro_word", "Meet")
    chk(len(words(iw)) == 1 and len(iw) <= L["intro_word"]["max_chars"], f'intro_word "{iw}" must be 1 word ≤ {L["intro_word"]["max_chars"]} chars (e.g. "Meet").')
    it = b["items"]; Li = L["items"]
    chk(len(it) == Li["count"], f'items: exactly {Li["count"]} scattered tools needed (got {len(it)}).')
    for k, x in enumerate(it):
        chk(len(x["noun"]) <= Li["noun_max_chars"] and len(words(x["noun"])) == 1,
            f'items[{k}].noun "{x["noun"]}" must be 1 word ≤ {Li["noun_max_chars"]} chars (e.g. "Docs").')
        chk(x["icon"] in Li["icons"], f'items[{k}].icon "{x["icon"]}" unknown; use one of {Li["icons"]}.')
        if k < 2:
            chk(len(words(x["phrase"])) == 1 and len(x["phrase"]) <= Li["phrase_max_chars_1_2"],
                f'items[{k}].phrase "{x["phrase"]}" must be ONE word ≤ {Li["phrase_max_chars_1_2"]} chars (it shares the line with the noun). Try "here." / "there.".')
        else:
            n = len(words(x["phrase"])); lo, hi = Li["phrase3_words"]
            chk(lo <= n <= hi and len(x["phrase"]) <= Li["phrase3_max_chars"],
                f'items[2].phrase "{x["phrase"]}" must be {lo}–{hi} words ≤ {Li["phrase3_max_chars"]} chars (it gets its own line).')
    for key in ("beat3_headline", "beat4_headline"):
        Lh = L[key]; lines = b[key]
        chk(Lh["lines"][0] <= len(lines) <= Lh["lines"][1], f'{key}: {Lh["lines"][0]}–{Lh["lines"][1]} lines (got {len(lines)}). Max 2 lines — 3 lines look cheap.')
        for ln in lines:
            s = " ".join(ln)
            chk(len(ln) <= Lh["max_words_per_line"] and len(s) <= Lh["max_chars_per_line"],
                f'{key} line "{s}" is too long ({len(ln)} words / {len(s)} chars; max {Lh["max_words_per_line"]} / {Lh["max_chars_per_line"]}). Split or shorten it.')
    chk(b["beat4_highlight"] in b["beat4_headline"][0], f'beat4_highlight "{b["beat4_highlight"]}" must be a word of the FIRST line of beat4_headline.')
    h5 = b["beat5_headline"]; L5 = L["beat5_headline"]
    chk(L5["words"][0] <= len(h5) <= L5["words"][1] and len(" ".join(h5)) <= L5["max_chars"],
        f'beat5_headline "{" ".join(h5)}" must be {L5["words"][0]}–{L5["words"][1]} words ≤ {L5["max_chars"]} chars (one line).')
    pg, Lp = b["page"], L["page"]
    for f, m in (("workspace", "workspace_max"), ("breadcrumb", "breadcrumb_max"), ("title", "title_max"), ("subtitle", "subtitle_max"), ("db_title", "db_title_max")):
        chk(len(pg[f]) <= Lp[m], f'page.{f} "{pg[f]}" is {len(pg[f])} chars (max {Lp[m]}).')
    chk(len(pg["columns"]) == Lp["columns"] and all(len(c) <= Lp["column_max"] for c in pg["columns"]), f'page.columns: exactly {Lp["columns"]} short labels ≤ {Lp["column_max"]} chars.')
    chk(len(pg["done_rows"]) == Lp["done_rows"], f'page.done_rows: exactly {Lp["done_rows"]} rows [text, initials].')
    chk(len(pg["agent_rows"]) == Lp["agent_rows"], f'page.agent_rows: exactly {Lp["agent_rows"]} rows (the ones the agent fills).')
    for r in [x[0] for x in pg["done_rows"]] + pg["agent_rows"]:
        chk(len(r) <= Lp["row_max_chars"], f'row "{r}" is {len(r)} chars (max {Lp["row_max_chars"]}). Shorten it.')
    for r in pg["done_rows"]:
        chk(len(r[1]) <= Lp["initials_max"], f'initials "{r[1]}" max {Lp["initials_max"]} letters.')
    for f in ("status_todo", "status_done"):
        chk(len(pg[f]) <= Lp["status_max_chars"], f'page.{f} "{pg[f]}" max {Lp["status_max_chars"]} chars.')
    ag = b["agent"]
    chk(len(ag["label"]) <= L["agent"]["label_max"] and len(ag["avatar"]) <= L["agent"]["avatar_max"], f'agent.label ≤ {L["agent"]["label_max"]} chars, agent.avatar 1 letter.')
    tg = b["tagline"]
    chk(len(tg["text"]) <= L["tagline"]["max_chars"], f'tagline "{tg["text"]}" is {len(tg["text"])} chars (max {L["tagline"]["max_chars"]}).')
    chk(L["tagline"]["underline_words"][0] <= tg["underline_words"] <= L["tagline"]["underline_words"][1], "tagline.underline_words must be 1–3.")
    chk(len(b["url"]) <= L["url"]["max_chars"], f'url max {L["url"]["max_chars"]} chars.')
    chk(len(b.get("disclaimer", "")) <= L["disclaimer"]["max_chars"], f'disclaimer max {L["disclaimer"]["max_chars"]} chars.')
    chk((BRAND_P.parent / b["logo"]).exists() or (b.get("logo_fallback") and (BRAND_P.parent / b["logo_fallback"]).exists()),
        f'logo file "{b["logo"]}" not found next to the brand file (and no logo_fallback).')
    for c in ("paper", "ink", "accent", "accent_text", "accent_stroke"):
        v = b.get("colors", {}).get(c)
        chk(v is None or re.fullmatch(r"#[0-9A-Fa-f]{6}", v), f'colors.{c} must be #RRGGBB.')


# ---------------------------------------------------------------- the VO script (tokens with roles)
def script_tokens(b):
    T = []                                            # (word as spoken/written, role)
    it = b["items"]
    for k in range(3):
        T.append((it[k]["noun"] + ("…" if k == 2 else ""), f"n{k}"))
        for j, w in enumerate(words(it[k]["phrase"])):
            T.append((w, f"p{k}_{j}"))
    T.append((b.get("intro_word", "Meet"), "intro")); T.append((b["name"] + ".", "name"))
    for i, ln in enumerate(b["beat3_headline"]):
        for j, w in enumerate(ln): T.append((w, f"h3_{i}_{j}"))
    for i, ln in enumerate(b["beat4_headline"]):
        for j, w in enumerate(ln): T.append((w, f"h4_{i}_{j}"))
    for j, w in enumerate(b["beat5_headline"]): T.append((w, f"h5_{j}"))
    return T


def script_text(b):
    # a period only closes a whole headline sentence (last word of its last line), never each line
    toks = script_tokens(b); out = []
    ends = {f"h3_{len(b['beat3_headline'])-1}_{len(b['beat3_headline'][-1])-1}",
            f"h4_{len(b['beat4_headline'])-1}_{len(b['beat4_headline'][-1])-1}",
            f"h5_{len(b['beat5_headline'])-1}"}
    for w, r in toks:
        if r in ends and not w.endswith((".", "!", "?")): w += "."
        out.append(w)
    return " ".join(out)


validate(B)
TOK = script_tokens(B)
lo, hi = LIM["vo_total_words"]
chk(lo <= len(TOK) <= hi, f"the VO has {len(TOK)} words (allowed {lo}–{hi}). Shorten the headlines.")
if "--script" in args:
    print(script_text(B))
    print("\nvoice queue entry:", json.dumps({"name": f"me_{SLUG}", "text": script_text(B), "voice_id": B.get("voice_id")}, ensure_ascii=False))
    sys.exit(0)
chk("--vo" in args, "missing --vo DIR (folder with vo_raw.mp3 + vo_raw.json). Run with --script first to get the text for the voice.")
VO_DIR = Path(args[args.index("--vo") + 1]).resolve()
INTRO = "--intro" in args
INTRO_DUR = 6.0
OUT = HERE / "out" / SLUG
A = OUT / "assets"
A.mkdir(parents=True, exist_ok=True); (OUT / "sound").mkdir(exist_ok=True)
for f in ["gsap.min.js"] + [p.name for p in (HERE / "assets").glob("*.woff2")]:
    shutil.copy(HERE / "assets" / f, A / f)
for f in ["hyperframes.json", "meta.json", "package.json"]:
    shutil.copy(HERE / f, OUT / f)
_logo_src = BRAND_P.parent / B["logo"]
if not _logo_src.exists():                     # placeholder until the real logo file is dropped in next to the brand file
    _logo_src = BRAND_P.parent / B["logo_fallback"]
    print(f'! logo "{B["logo"]}" missing -> using placeholder {_logo_src.name}')
LOGO = "logo" + _logo_src.suffix
LOGO_AR = 1.0
if _logo_src.suffix.lower() == ".png":
    from PIL import Image
    with Image.open(_logo_src) as _im: LOGO_AR = round(_im.size[1] / _im.size[0], 4)   # h/w
shutil.copy(_logo_src, A / LOGO)
# ---------------------------------------------------------------- BRAND LOOK layer (the craft above/below stays locked)
LOOK_DEF = {"name": "paper-calm", "surfaces": "paper", "energy": "calm", "beat1": "slot", "reveal": "lockup", "motif": "card",
            "logo_layout": "horizontal",
            "type": {"family": B.get("font", "Inter"), "files": {"400": "inter-latin-400-normal", "600": "inter-latin-600-normal", "800": "inter-latin-800-normal"},
                     "w_word": 600, "w_head": 600, "w_ui": 400, "tracking_word": -0.045, "tracking_head": -0.04},
            "ui": {"radius": 1.0, "border": 0, "shadow": "soft"}}
LK = json.loads(json.dumps(LOOK_DEF)); _bl = B.get("look", {})
for k, v in _bl.items():
    if isinstance(v, dict): LK[k].update(v)
    else: LK[k] = v
chk(LK["surfaces"] in ("paper", "solid-brand"), 'look.surfaces must be "paper" or "solid-brand" (dark/gradient: not built yet).')
chk(LK["energy"] in ("calm", "playful"), 'look.energy must be "calm" or "playful".')
chk(LK["beat1"] in ("slot", "pile") and LK["reveal"] in ("lockup", "wipe") and LK["motif"] in ("card", "envelope") and LK["logo_layout"] in ("horizontal", "vertical"),
    'look.beat1 slot|pile, look.reveal lockup|wipe, look.motif card|envelope, look.logo_layout horizontal|vertical.')
chk(not (LK["reveal"] == "wipe" and LK["surfaces"] != "solid-brand"), 'look.reveal "wipe" needs look.surfaces "solid-brand".')
FONT = LK["type"]["family"]
for w, f in LK["type"]["files"].items():
    chk((HERE / "assets" / f"{f}.woff2").exists(), f'font file {f}.woff2 is not bundled in template/assets (only OFL fonts, e.g. from npm @fontsource/*).')
FONT_FACES = "".join(f"@font-face{{font-family:'{FONT}';font-weight:{w};src:url(assets/{f}.woff2)}}" for w, f in LK["type"]["files"].items())
for f in ("vo_raw.mp3", "vo_raw.json"):
    chk((VO_DIR / f).exists(), f"{VO_DIR / f} missing. Generate the voice from the --script text (voice-samples workflow, voice_id {B.get('voice_id')}).")
    shutil.copy(VO_DIR / f, A / f)

# ---------------------------------------------------------------- VO: map tokens -> word timings, normalise pauses
vw = json.loads((A / "vo_raw.json").read_text())
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
chk(len(vw) == len(TOK), f"VO has {len(vw)} timed words but the script has {len(TOK)}. Regenerate the voice from the --script text exactly.")
for (w, r), v in zip(TOK, vw):
    chk(norm(w) == norm(v["word"]), f'VO word "{v["word"]}" does not match script word "{w}" ({r}). Regenerate the voice from the --script text.')
ROLE = {r: i for i, (w, r) in enumerate(TOK)}
last_of = lambda pref: max(i for i, (w, r) in enumerate(TOK) if r.startswith(pref))
BOUND = [last_of("p2_"), ROLE["name"], last_of("h3_"), last_of("h4_")]          # sentence boundaries between beats
targets = B.get("pause_targets", [TR["pause_default_s"]] * 4)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(A / "vo_raw.mp3"), "-f", "s16le", "-ac", "1", "-ar", "44100", "-"], capture_output=True).stdout
a = np.frombuffer(raw, np.int16).astype(float); SRV = 44100


def quiet_point(lo_t, hi_t):
    best, bt, t = 1e18, (lo_t + hi_t) / 2, lo_t
    while t < hi_t:
        k = int(t * SRV); e = float((a[k:k + 441] ** 2).mean())
        if e < best: best, bt = e, t + 0.005
        t += 0.005
    return bt


# plan: for every gap decide the change (+ insert silence / - remove audio) at a quiet point inside the gap
edits = []                                           # (time_in_raw, delta_seconds)
for i in range(len(vw) - 1):
    g = vw[i + 1]["start"] - vw[i]["end"]
    if i in BOUND:
        tgt = targets[BOUND.index(i)]
        chk(TR["pause_min_s"] <= tgt <= TR["pause_max_s"] + 0.001, f"pause_targets must be {TR['pause_min_s']}–{TR['pause_max_s']} s.")
    else:
        tgt = min(g, TR["pause_max_s"])
    d = round(tgt - g, 3)
    if abs(d) < 0.004: continue
    lo_t, hi_t = vw[i]["end"] + 0.02, min(vw[i]["end"] + 0.35, vw[i + 1]["start"] - 0.02)
    if d < 0: lo_t, hi_t = vw[i]["end"] + 0.03, vw[i + 1]["start"] - 0.03 + d          # leave room for the removed span
    c = round(quiet_point(lo_t, max(lo_t + 0.005, hi_t)), 3)
    edits.append((c, d, i))
lead = np.zeros(int(TR["lead_s"] * SRV)); parts, prev = [lead], 0
fade = int(0.01 * SRV)
for c, d, i in edits:
    k = int(c * SRV)
    seg = a[prev:k].copy()
    if len(seg) > 2 * fade: seg[:fade] *= np.linspace(0, 1, fade) if prev else 1; seg[-fade:] *= np.linspace(1, 0, fade)
    parts.append(seg)
    if d > 0: parts.append(np.zeros(int(d * SRV))); prev = k
    else: prev = k + int(-d * SRV)
seg = a[prev:].copy(); seg[:fade] *= np.linspace(0, 1, fade); parts.append(seg)
y = np.concatenate(parts)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SRV), "-ac", "1", "-i", "-", "-ar", "44100", str(A / "vo.mp3")],
               input=np.clip(y, -32768, 32767).astype("<i2").tobytes(), check=True)
W, shift = [], TR["lead_s"]
emap = {i: d for c, d, i in edits}
for j, w in enumerate(vw):
    W.append({"w": w["word"], "s": round(w["start"] + shift, 3), "e": round(w["end"] + shift, 3)})
    shift += emap.get(j, 0.0)
S = [w["s"] for w in W]
sx = lambda r: S[ROLE[r]]
DUR_FULL = round(W[-1]["e"] + TR["end_hold_s"], 2)
DUR = INTRO_DUR if INTRO else DUR_FULL
chk(DUR_FULL <= 15.0, f"the film would run {DUR_FULL:.2f} s (max 15 s). Shorten the VO (fewer headline words) or regenerate it a bit faster.")

# ---------------------------------------------------------------- beat times (anchored to words), checks
P3N = len(words(B["items"][2]["phrase"]))
T = dict(n=[sx(f"n{k}") for k in range(3)], p=[sx("p0_0"), sx("p1_0")], p3=[sx(f"p2_{j}") for j in range(P3N)],
         intro=sx("intro"), name=sx("name"),
         h3=[S[i] for i, (w, r) in enumerate(TOK) if r.startswith("h3_")], h4=[S[i] for i, (w, r) in enumerate(TOK) if r.startswith("h4_")],
         h5=[S[i] for i, (w, r) in enumerate(TOK) if r.startswith("h5_")])
HLI = B["beat4_headline"][0].index(B["beat4_highlight"])
T["hl"] = T["h4"][HLI]
T["exit"] = round(W[BOUND[0]]["e"] - 0.06, 3)
T["rush"] = round(T["exit"] + 0.02, 3)
T["merge"] = round(T["intro"] + 0.05, 3)
T["grow"] = round(W[ROLE["name"]]["e"] + 0.02, 3)
T["dolly"] = round(T["grow"] + 0.3, 3)
T["toDB"] = round(T["h4"][0] - 0.3, 3)
T["cur"] = round(T["hl"] - 0.05, 3)
typd = (T["h5"][0] - 0.18 - T["hl"] - 0.42) / 3
lo_t, hi_t = TR["typing_per_row_s"]
chk(typd >= lo_t, f"beat 4 is too short for the agent to type 3 rows ({typd:.2f} s/row, min {lo_t}). Add words AFTER \"{B['beat4_highlight']}\" in beat4_headline or put the highlight word earlier.")
T["typd"] = round(min(typd, hi_t), 3)
T["rows"] = [round(T["hl"] + 0.02, 3)]
for _k in range(2): T["rows"].append(round(T["rows"][-1] + T["typd"] + 0.04, 3))
T["cas"] = round(T["rows"][2] + T["typd"] - 0.08, 3)
T["casS"] = 0.08; T["casD"] = 0.28
T["back"] = round(T["cas"] + 2 * T["casS"] + T["casD"] - 0.04, 3)
T["toTile"] = round(W[-1]["e"] - 0.1, 3)
T["end"] = round(T["toTile"] + 0.55, 3)
T["dur"] = DUR
b1 = T["exit"] - T["n"][0]
chk(TR["beat1_span_s"][0] <= b1 <= TR["beat1_span_s"][1], f"beat 1 lasts {b1:.2f} s (allowed {TR['beat1_span_s']}). Shorten/lengthen the three item phrases.")
for k in range(2):
    chk(T["n"][k + 1] - T["n"][k] >= TR["item_min_s"], f'item "{B["items"][k]["noun"]} {B["items"][k]["phrase"]}" is on screen only {T["n"][k+1]-T["n"][k]:.2f} s (min {TR["item_min_s"]}). Use a longer phrase.')
chk(T["grow"] - T["intro"] >= TR["lockup_min_s"], f'"{B.get("intro_word","Meet")} {B["name"]}" is on screen only {T["grow"]-T["intro"]:.2f} s (min {TR["lockup_min_s"]}).')
b3 = T["toDB"] - T["grow"]
chk(TR["beat3_s"][0] <= b3 <= TR["beat3_s"][1], f"beat 3 (page reveal) lasts {b3:.2f} s (allowed {TR['beat3_s']}). Shorten/lengthen beat3_headline.")
hold3 = T["h4"][0] - 0.42 - T["h3"][-1]; hold4 = T["h5"][0] - 0.44 - T["h4"][-1]
chk(hold3 >= TR["headline_hold_min_s"], f'"{" ".join(sum(B["beat3_headline"], []))}" leaves only {hold3:.2f} s to read its last word. Shorten beat3_headline.')
chk(hold4 >= TR["headline_hold_min_s"] - 0.001, f'"{" ".join(sum(B["beat4_headline"], []))}" leaves only {hold4:.2f} s to read its last word. Shorten beat4_headline.')

# ---------------------------------------------------------------- locked depth field (labels can be replaced by the brand)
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

if B.get("clutter"):
    chk(len(B["clutter"]) == len(WIN), f"clutter: give exactly {len(WIN)} short labels (or leave it out for the defaults).")
    WIN = [w[:8] + (lab,) + w[9:] for w, lab in zip(WIN, B["clutter"])]
IC = {
    "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
    "task": '<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M8.5 12.5l2.5 2.5 4.5-5"/>',
    "note": '<path d="M5 4h14v11l-5 5H5z"/><path d="M14 20v-5h5M9 9h6"/>',
    "search": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
    "home": '<path d="M4 11l8-7 8 7v9H4z"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="3"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
    "chart": '<path d="M5 19V10M12 19V5M19 19v-7"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 20c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
    "megaphone": '<path d="M4 10v4h3l7 4V6L7 10z"/><path d="M17.5 9.5a3.5 3.5 0 0 1 0 5M7 14l1.2 5h2.3"/>',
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



PG = B["page"]
ROWS = [(r[0], r[1], 1) for r in PG["done_rows"]] + [(r, "", 0) for r in PG["agent_rows"]]


def db_row(k, r):
    txt, own, done = r
    av = f'<span class="av">{own}</span>' if own else f'<span class="av ai" id="av{k}">{B["agent"]["avatar"]}</span>'
    pill = (f'<span class="pill done">{PG["status_done"]}</span>' if done else
            f'<span class="pill ns" id="pl{k}"><b class="pa">{PG["status_todo"]}</b><b class="pb">{PG["status_done"]}</b></span>')
    t = txt if done else f'<span class="tt" id="tt{k}"></span>'
    return f'<div class="row" id="row{k}"><span class="tk">{t}</span><span class="ow">{av}</span><span class="st">{pill}</span></div>'


def hexrgb(h):
    h = h.lstrip("#"); return ",".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


COL = {"paper": "#F7F6F3", "ink": "#191919", "accent": "#EB5A3C"}
COL.update(B.get("colors", {}))
COL.setdefault("accent_text", "#FFFFFF")       # text/icons ON accent fills (cursor tag, agent avatar); use ink for light accents
COL.setdefault("accent_stroke", COL["accent"])  # thin accent strokes on paper (ellipse, underline, caret); darker for light accents
CSS = r"""
__FONTFACES__
:root{--paper:__PAPER__;--ink:__INK__;--acc:__ACC__;--acctx:__ACCTX__;--accst:__ACCST__}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--paper);font-family:'__FONT__',sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--paper)}
.L{position:absolute;inset:0}
#bg{position:absolute;left:-240px;top:-240px;width:1560px;height:2400px;
 background:radial-gradient(40% 24% at 50% 48%,#FFFFFF 0%,rgba(255,255,255,0) 78%),radial-gradient(38% 22% at 15% 85%,#EEEBE5 0%,rgba(238,235,229,0) 70%),radial-gradient(34% 20% at 88% 12%,#EFEDE8 0%,rgba(239,237,232,0) 70%),var(--paper)}
.noise{position:absolute;inset:0;opacity:.05;mix-blend-mode:multiply;pointer-events:none;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3'/></filter><rect width='200' height='200' filter='url(%23n)'/></svg>")}
.ic{stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
#world{position:absolute;inset:0;perspective:1500px;perspective-origin:540px 960px}
.wn{position:absolute;left:0;top:0;will-change:transform,opacity;backface-visibility:hidden}
.card{background:#fff;border-radius:26px;box-shadow:0 0 0 1px rgba(__INKRGB__,.10),0 4px 10px rgba(__INKRGB__,.14),0 46px 90px -24px rgba(__INKRGB__,.62)}
.fg{filter:blur(11px)}
.bar{height:56px;display:flex;align-items:center;gap:9px;padding:0 22px;border-bottom:1px solid rgba(__INKRGB__,.07)}
.bar i{width:13px;height:13px;border-radius:50%;background:#DCD9D3}
.bar b{margin-left:12px;font-weight:600;font-size:28px;color:#3d3b38;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ln{height:16px;border-radius:8px;background:#D9D5CD;margin:22px 28px 0}
.cb{display:flex;align-items:center;gap:16px;padding:20px 26px 0}
.cb span{width:30px;height:30px;border-radius:8px;border:2px solid #C9C6BF;flex:none}
.cb em{display:block;height:14px;border-radius:7px;background:#E7E4DE}
.sticky{background:#F8EDC4;border-radius:8px;box-shadow:0 0 0 1px rgba(__INKRGB__,.05),0 34px 60px -20px rgba(__INKRGB__,.40)}
.stx{padding:34px 30px;font-size:34px;line-height:1.35;color:#3f3b33;font-weight:500}
.tab{height:84px;padding:0 34px;border-radius:42px;background:#fff;display:flex;align-items:center;gap:16px;font-size:30px;font-weight:600;color:#55534f;white-space:nowrap;
 box-shadow:0 0 0 1px rgba(__INKRGB__,.08),0 26px 46px -16px rgba(__INKRGB__,.40)}
.tab.dark{background:#191919;color:#F7F6F3}.tab .ic{width:34px;height:34px}
/* kinetic words (absolutely laid out by JS) */
#halo{position:absolute;left:-60px;top:520px;width:1200px;height:880px;border-radius:50%;
 background:radial-gradient(closest-side,rgba(__PAPERRGB__,.9),rgba(__PAPERRGB__,.6) 55%,rgba(__PAPERRGB__,0));z-index:5}
#K{position:absolute;inset:0;z-index:6}
.wd{position:absolute;left:0;top:0;font-weight:__WWORD__;letter-spacing:__TWORD__em;white-space:nowrap;line-height:1;will-change:transform,filter,opacity}
.wd.soft{color:rgba(__INKRGB__,.62)}
#tile,#mtile{position:absolute;left:0;top:0;background:#fff;box-shadow:0 0 0 1.5px rgba(__INKRGB__,.07),0 4px 10px rgba(__INKRGB__,.08),0 30px 56px -18px rgba(__INKRGB__,.38);overflow:hidden}
#tile{perspective:700px}
.tic{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;backface-visibility:hidden}
.tic svg{width:58%;height:58%}
#mtile{opacity:0;z-index:8}
#mtile img{position:absolute;left:50%;top:50%;width:72%;height:72%;transform:translate(-50%,-50%)}
#sweep{position:absolute;top:-20%;left:0;width:45%;height:140%;background:linear-gradient(100deg,rgba(255,255,255,0),rgba(255,255,255,.95) 50%,rgba(255,255,255,0));transform:translateX(-160%) rotate(12deg);z-index:2}
.chip{position:absolute;left:0;top:0;border-radius:14px;background:#fff;box-shadow:0 0 0 1px rgba(__INKRGB__,.08),0 18px 30px -12px rgba(__INKRGB__,.45);opacity:0;z-index:4}
.chip svg{width:60%;height:60%;margin:20%}
/* page */
#cam2{position:absolute;inset:0;z-index:7}
#page{position:absolute;left:0;top:0;background:#fff;opacity:0;overflow:hidden;
 box-shadow:0 0 0 1px rgba(__INKRGB__,.07),0 4px 12px rgba(__INKRGB__,.07),0 70px 130px -30px rgba(__INKRGB__,.42)}
#pin{position:absolute;left:0;top:0;width:900px;height:1330px}
#phd{position:absolute;left:0;right:0;top:0;height:112px;display:flex;align-items:center;gap:18px;padding:0 40px;border-bottom:1px solid rgba(__INKRGB__,.07)}
#phd img{width:56px;height:56px}
#phd .ws{font-size:32px;font-weight:600}#phd .bc{font-size:30px;color:#8A8884}
.sec{position:absolute;left:44px;right:44px}
.ptitle{font-size:66px;font-weight:600;letter-spacing:-.03em}
.psub{font-size:30px;color:#8A8884;margin-top:8px}
.dcards{display:flex;gap:24px}
.dc{width:256px;height:200px;border-radius:24px;background:#fff;padding:24px;display:flex;flex-direction:column;justify-content:space-between;
 box-shadow:0 0 0 1px rgba(__INKRGB__,.08),0 3px 8px rgba(__INKRGB__,.07),0 26px 50px -22px rgba(__INKRGB__,.35)}
.dc.note{background:var(--tint,#FBF3D6)}
.dc .stl{width:72px;height:72px;border-radius:20px;background:#F2F0EB;display:flex;align-items:center;justify-content:center}
.dc.note .stl{background:rgba(255,255,255,.6)}
.dc .stl svg{width:44px;height:44px}
.dc .sl{font-size:34px;font-weight:600}
.dbt{font-size:52px;font-weight:600;letter-spacing:-.03em}
.row{display:flex;align-items:center;height:110px;border-bottom:1px solid rgba(__INKRGB__,.07);font-size:36px;position:relative}
.row.hd{height:66px;font-size:26px;color:#8A8884}
.tk{width:450px;flex:none;white-space:nowrap}.ow{width:100px;flex:none}.st{flex:1}
.av{display:inline-flex;width:54px;height:54px;border-radius:50%;background:#EDEBE6;font-size:21px;font-weight:600;align-items:center;justify-content:center;color:#555}
.av.ai{background:var(--acc);color:var(--acctx);opacity:0}
.pill{position:relative;display:inline-flex;align-items:center;height:52px;border-radius:26px;font-size:28px;font-weight:600;overflow:hidden;vertical-align:middle;padding:0 20px}
.pill.done{background:var(--ink);color:#F7F6F3}
.pill.ns{background:#EDEBE6;color:#7a7874;width:190px;padding:0}
.pill.ns b{position:absolute;left:0;top:0;width:190px;height:52px;display:flex;align-items:center;justify-content:center}
.pill.ns .pb{background:var(--ink);color:#F7F6F3}
.row.hl{background:linear-gradient(90deg,rgba(__ACCRGB__,.08),rgba(__ACCRGB__,0) 75%)}
.car{display:inline-block;width:3px;height:36px;background:var(--accst);vertical-align:-6px;margin-left:2px}
#agent{position:absolute;left:0;top:0;opacity:0;display:flex;align-items:flex-start;z-index:6}
#agent svg{width:46px;height:46px;fill:var(--acc);stroke:var(--acctx);stroke-width:1.6}
#agent span{margin:36px 0 0 -6px;background:var(--acc);color:var(--acctx);font-size:26px;font-weight:600;padding:6px 14px;border-radius:12px;box-shadow:0 6px 14px -4px rgba(__ACCRGB__,.6)}
/* headlines */
#H{position:absolute;inset:0;z-index:9;pointer-events:none}
.hw{position:absolute;left:0;top:0;font-size:92px;font-weight:__WHEAD__;letter-spacing:__THEAD__em;white-space:nowrap;line-height:1;opacity:0}
.ell{position:absolute;overflow:visible;opacity:0}
.ell path,.ul path{fill:none;stroke:var(--accst);stroke-width:5;stroke-linecap:round}
#tag{position:absolute;left:0;right:0;top:0;text-align:center;font-size:56px;font-weight:500;letter-spacing:-.02em;opacity:0;z-index:9}
.ot{position:relative;display:inline-block;font-weight:600}
.ul{position:absolute;left:-6px;bottom:-24px;width:calc(100% + 12px);height:34px;overflow:visible}
#url{position:absolute;left:0;right:0;text-align:center;font-size:38px;color:#6f6d69;opacity:0;z-index:9}
#lab{position:absolute;left:0;right:0;top:1712px;text-align:center;font-size:24px;color:#9A9894;opacity:0;z-index:9}
"""

CSS = (CSS.replace("__WWORD__", str(LK["type"]["w_word"])).replace("__TWORD__", str(LK["type"]["tracking_word"])).replace("__WHEAD__", str(LK["type"]["w_head"])).replace("__THEAD__", str(LK["type"]["tracking_head"])).replace("__PAPER__", COL["paper"]).replace("__INK__", COL["ink"]).replace("__ACC__", COL["accent"]).replace("__ACCTX__", COL["accent_text"]).replace("__ACCST__", COL["accent_stroke"])
       .replace("__PAPERRGB__", hexrgb(COL["paper"])).replace("__INKRGB__", hexrgb(COL["ink"])).replace("__ACCRGB__", hexrgb(COL["accent"]))
       .replace("__FONT__", FONT).replace("__FONTFACES__", FONT_FACES))

# ---- look CSS (only adds rules; paper-calm adds nothing)
R_ = float(LK["ui"]["radius"]); BW = int(LK["ui"]["border"])
LOOK_CSS = ".sf{position:absolute;inset:0;clip-path:circle(0px at 540px 960px)}\n"
LOOK_CSS += "#env{position:absolute;left:0;top:0;width:380px;height:270px;opacity:0;z-index:8;overflow:visible}\n"
LOOK_CSS += ".stk{position:absolute;left:0;top:0;width:230px;height:230px;border-radius:%dpx;background:#fff;display:flex;align-items:center;justify-content:center;opacity:0;z-index:4}\n.stk svg{width:58%%;height:58%%}\n" % round(52 * R_)
if LK["logo_layout"] == "vertical":
    LOOK_CSS += "#mtile{background:transparent!important;box-shadow:none!important;overflow:visible}#mtile img{width:100%;height:100%;object-fit:contain}#sweep{display:none}\n"
if BW or R_ != 1.0 or LK["ui"]["shadow"] == "hard":
    sh = (f"0 {BW*3}px 0 var(--ink)" if LK["ui"]["shadow"] == "hard" else "0 30px 60px -20px rgba(__INKRGB__,.45)")
    LOOK_CSS += (f".card,.tab,.dc,.chip,.stk,#tile{{border:{BW}px solid var(--ink)!important;box-shadow:{sh}!important}}\n"
                 f".card{{border-radius:{round(26*R_)}px}}.dc{{border-radius:{round(24*R_)}px}}.sticky{{border:{BW}px solid var(--ink);border-radius:{round(14*R_)}px}}\n"
                 f"#page{{border:{BW}px solid var(--ink);box-shadow:0 {BW*4}px 0 var(--ink),0 60px 120px -30px rgba(__INKRGB__,.4)!important}}\n"
                 f".pill.ns{{border:{max(1,BW-1)}px solid var(--ink)}}.dc .stl{{border:{max(1,BW-1)}px solid var(--ink);background:var(--acc)!important}}\n"
                 f".bar{{border-bottom:{max(1,BW-1)}px solid var(--ink)}}.bar i{{background:var(--ink);opacity:.25}}\n")
CSS += LOOK_CSS.replace("__INKRGB__", hexrgb(COL["ink"]))

# ---------------------------------------------------------------- markup (slots)
field = "".join(win_html(wi) for wi in WIN)
IT = B["items"]
P3W = words(IT[2]["phrase"]); P3 = [f"a{2 + j}" for j in range(len(P3W))]
NAME = B["name"]; INTROW = B.get("intro_word", "Meet")
WORDS = ([(f"n{k}", IT[k]["noun"]) for k in range(3)] + [("a0", IT[0]["phrase"]), ("a1", IT[1]["phrase"])] + list(zip(P3, P3W))
         + [("m0", INTROW), ("m1", NAME), ("e1", NAME)])
TINT = IT[2].get("tint")
kin = ('<div id="K">' + "".join(f'<span class="wd{" soft" if i == "m0" else ""}" id="{i}">{t}</span>' for i, t in WORDS) +
       '<span id="tile">' + "".join(f'<span class="tic" id="i{k}">{svg(IT[k]["icon"])}</span>' for k in range(3)) + '</span>'
       f'<span id="mtile"><img src="assets/{LOGO}" alt=""><span id="sweep"></span></span>'
       + "".join(f'<span class="chip" id="c{k}">{svg([IT[0]["icon"], IT[1]["icon"], IT[2]["icon"], "search", IT[0]["icon"], IT[2]["icon"], IT[1]["icon"]][k])}</span>' for k in range(7)) + '</div>')
dcards = "".join(f'<div class="dc{" note" if IT[k].get("tint") else ""}" id="dc{k}"' + (f' style="--tint:{IT[k]["tint"]}"' if IT[k].get("tint") else "")
                 + f'><span class="stl">{svg(IT[k]["icon"])}</span><span class="sl">{IT[k]["noun"]}</span></div>' for k in range(3))
page = ('<div id="cam2"><div id="page"><div id="pin">'
        f'<div id="phd"><img src="assets/{LOGO}" alt=""><span class="ws">{PG["workspace"]}</span><span class="bc">{PG["breadcrumb"]}</span></div>'
        f'<div class="sec" id="sA" style="top:150px"><div class="ptitle">{PG["title"]}</div><div class="psub">{PG["subtitle"]}</div></div>'
        f'<div class="sec dcards" id="sB" style="top:330px">{dcards}</div>'
        f'<div class="sec" id="sC" style="top:590px"><div class="dbt">{PG["db_title"]}</div>'
        '<div class="row hd">' + "".join(f'<span class="{c}">{t}</span>' for c, t in zip(("tk", "ow", "st"), PG["columns"])) + '</div>'
        + "".join(db_row(k, r) for k, r in enumerate(ROWS)) + '</div>'
        f'<div id="agent"><svg viewBox="0 0 24 24"><path d="M4 3l15 7.5-6.2 1.6L10 18.5z"/></svg><span>{B["agent"]["label"]}</span></div>'
        '</div></div></div>')
H3W = [w for ln in B["beat3_headline"] for w in ln]; H4W = [w for ln in B["beat4_headline"] for w in ln]; H5W = B["beat5_headline"]
HW = [(f"h{i}", w) for i, w in enumerate(H3W + H4W + H5W)]
ids = [i for i, w in HW]
H3A = ids[:len(B["beat3_headline"][0])]; H3B = ids[len(H3A):len(H3W)]
o = len(H3W); H4A = ids[o:o + len(B["beat4_headline"][0])]; H4B = ids[o + len(H4A):o + len(H4W)]
HLID = H4A[HLI]; H5 = ids[len(H3W) + len(H4W):]
tw = B["tagline"]["text"].split(); un = B["tagline"]["underline_words"]
tag = ('<span class="ot">' + " ".join(tw[:un]) + '<svg class="ul" viewBox="0 0 400 40" preserveAspectRatio="none"><path id="ulp" d="M6 24 C 90 12, 220 30, 392 14"/></svg></span> ' + " ".join(tw[un:]))
heads = ('<div id="H">' + "".join(f'<span class="hw" id="{i}">{t}</span>' for i, t in HW) +
         '<svg class="ell" id="ell" viewBox="0 0 300 120" preserveAspectRatio="none"><path id="ellp" d="M18 66 C 22 22, 270 10, 286 52 C 298 92, 120 112, 40 92 C 8 82, 10 50, 60 34"/></svg>'
         f'<div id="tag">{tag}</div><div id="url">{B["url"]}</div><div id="lab">{B.get("disclaimer", "")}</div></div>')
SURF = []          # (id, colour) — the timeline decides when each wipes in
if LK["surfaces"] == "solid-brand":
    SURF = [("sf0", COL["accent"]), ("sf1", COL["ink"]), ("sf2", COL["accent"])]
surf_html = "".join(f'<div class="sf" id="{i}" style="background:{c}"></div>' for i, c in SURF)
ENV = ('<svg id="env" viewBox="0 0 380 270"><g stroke="var(--ink)" stroke-width="9" stroke-linejoin="round" stroke-linecap="round">'
       '<rect x="8" y="8" width="364" height="254" rx="34" fill="#fff"/><path d="M20 30 L190 150 L360 30" fill="none"/>'
       '<path d="M20 250 L150 140 M360 250 L230 140" fill="none" opacity=".35"/></g>'
       '<g id="stamp" transform="translate(300 70)"><circle r="56" fill="var(--acc)" stroke="var(--ink)" stroke-width="8"/>'
       '<path d="M-22 2 L-6 18 L24 -16" fill="none" stroke="var(--ink)" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></g></svg>') if LK["motif"] == "envelope" else ""
STK = "".join(f'<span class="stk" id="sk{k}">{svg(IT[k]["icon"])}</span>' for k in range(3)) if LK["beat1"] == "pile" else ""
body = (f'<div class="clip L" data-start="0" data-duration="{DUR}" data-track-index="1">'
        '<div id="bg"></div>' + surf_html + '<div id="cam" class="L"><div id="world">' + field + '</div>'
        '<div id="halo"></div>' + STK + page + kin + ENV + heads + '</div><div class="noise"></div></div>')

JS = r"""
window.__timelines=window.__timelines||{};
const LK=__LK__, LOGO_AR=__LOGOAR__, SURF=__SURF__;
const T=__T__, WIN=__WIN__, ROWS=__ROWS__, DUR=T.dur, P3=__P3__, H3A=__H3A__, H3B=__H3B__, H4A=__H4A__, H4B=__H4B__, HL=__HL__, H5=__H5__, TINT=__TINT__;
const tl=gsap.timeline({paused:true});
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
function bez(x1,y1,x2,y2){const cx=3*x1,bx=3*(x2-x1)-cx,ax=1-cx-bx,cy=3*y1,by=3*(y2-y1)-cy,ay=1-cy-by;
 const X=t=>((ax*t+bx)*t+cx)*t,Y=t=>((ay*t+by)*t+cy)*t,dX=t=>(3*ax*t+2*bx)*t+cx;
 return p=>{if(p<=0)return 0;if(p>=1)return 1;let t=p;for(let i=0;i<8;i++){const d=dX(t);if(Math.abs(d)<1e-6)break;t-=(X(t)-p)/d;t=Math.min(1,Math.max(0,t));}return Y(t);};}
const LAND=bez(0.16,1,0.3,1), GLIDE=bez(0.42,0,0.12,1), OUT=bez(0.5,0,0.9,0.4), ARCX=bez(0.55,0,0.25,1), ARCY=bez(0.3,0,0.15,1), IO=bez(0.65,0,0.2,1);
const set=(t,v,p)=>tl.set(t,v,p);
const PLAY=LK.energy==='playful', PILE=LK.beat1==='pile', WIPE=LK.reveal==='wipe', ENVM=LK.motif==='envelope', VERT=LK.logo_layout==='vertical', SOLID=LK.surfaces==='solid-brand';
const POP=PLAY?'back.out(1.0)':LAND, DM=PLAY?0.85:1, RAD=(LK.ui&&LK.ui.radius)||1;   // playful: ≤ 3.7 % overshoot on objects only, never on text
function wipe(id,t,x,y,d){set('#'+id,{clipPath:`circle(0px at ${x}px ${y}px)`},0);ft('#'+id,{clipPath:`circle(0px at ${x}px ${y}px)`},{clipPath:`circle(2300px at ${x}px ${y}px)`,duration:d||.6,ease:IO},t);}
function ft(t,f,to,p){to=Object.assign({immediateRender:false},to);return tl.fromTo(t,f,to,p);}
const dop=z=>Math.max(.8,Math.min(1,1-(-z-200)/3000));
const end=(t)=>Math.max(.4,DUR-t);

// ===== layout engine: fit font so the widest beat-1 line is ~830 px (≈ 89 % of the safe width) =====
const SAFE=1080*0.86, TARGET=830;
function fsize(ids,F){ids.forEach(i=>$('#'+i).style.fontSize=F+'px');}
const B1=['n0','n1','n2','a0','a1',...P3];
fsize(B1,100);
const w100=i=>$('#'+i).offsetWidth;
const GAP=0.26, TILE=1.02;
const lineW=(ids,tile,F)=>ids.reduce((s,i)=>s+w100(i)*F/100,0)+(tile?TILE*F:0)+GAP*F*(ids.length+(tile?1:0)-1);
const F=Math.floor(Math.min(100*SAFE*0.87/Math.max(lineW(['n0','a0'],PILE?0:1,100),lineW(['n1','a1'],PILE?0:1,100)), 100*SAFE*0.985/lineW(P3,0,100)));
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
const st=(arr)=>arr.filter(i=>!(PILE&&i==='tile')).map(i=>i==='tile'?{id:'tile',w:TS,tile:1}:{id:i,w:ww(i)});
const BY0=(LK.beat1==='pile')?720:960;
const L0=layout(st(['n0','tile','a0']),BY0,F,bl), L1=layout(st(['n1','tile','a1']),BY0,F,bl);
const L2a=layout(st(['n2','tile']),BY0,F,bl);
L1.a0={x:L1.a1.x,y:L1.a1.y,w:L1.a1.w};
if(PILE){['L0','L1','L2a'].forEach(()=>0);}
const BY=PILE?720:960;   // pile variant: the line sits higher, the sticker pile lives below it   // 'here.' slides into the adverb slot of the new line before it swaps
const LH=F*1.18;
const L2b=Object.assign(layout(st(['n2','tile']),BY0-LH/2,F,bl),layout(st(P3),BY0+LH/2,F,bl));
if(PILE){L0.tile=L1.tile=L2a.tile=L2b.tile={x:-999,y:-999,w:TS};}
set('#tile',{width:TS,height:TS,borderRadius:TS*0.26},0);
B1.forEach(i=>set('#'+i,{opacity:0},0));
const P=(id,L)=>({x:L[id].x,y:L[id].y});

// ===== camera breath + background =====
ft('#cam',{scale:1},{scale:1.05,duration:T.rush,ease:'sine.inOut',transformOrigin:'540px 960px'},0);
ft('#cam',{scale:1.05},{scale:0.99,duration:T.name-T.rush,ease:'sine.inOut',transformOrigin:'540px 960px'},T.rush);
ft('#cam',{scale:0.99},{scale:1.02,duration:T.grow-T.name,ease:'sine.inOut',transformOrigin:'540px 960px'},T.name);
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
function glide(id,t,La,Lb,d){if(PILE&&id==='tile')return;ft('#'+id,{x:La[id].x,y:La[id].y},{x:Lb[id].x,y:Lb[id].y,duration:d||.62,ease:LAND},t);}
set('#i1',{rotationX:-90,opacity:0},0); set('#i2',{rotationX:-90,opacity:0},0);
// first state: Docs + tile arrive (frame 0 already moving)
wordIn('n0',T.n[0],L0,true);
set('#tile',{x:L0.tile.x,y:L0.tile.y},0);
if(!PILE) ft('#tile',{y:L0.tile.y+60,opacity:0,scale:.9,filter:'blur(14px)'},{y:L0.tile.y,opacity:1,scale:1,filter:'blur(0px)',duration:.7,ease:LAND},T.n[0]-0.12);
wordIn('a0',T.p[0],L0,false,T.n[1]-0.1);
function flip(k,t){if(PILE)return;ft('#i'+(k-1),{rotationX:0,opacity:1},{rotationX:90,opacity:0,duration:.2,ease:'power2.in'},t-0.3);
  ft('#i'+k,{rotationX:-90,opacity:0},{rotationX:0,opacity:1,duration:.45,ease:LAND},t-0.1);}
// -> Tasks there.
wordOut('n0',T.n[1],L0); wordIn('n1',T.n[1],L1,false,T.n[2]-0.3); glide('tile',T.n[1]-0.1,L0,L1); glide('a0',T.n[1]-0.1,L0,L1,.3); flip(1,T.n[1]);
wordOut('a0',T.p[1],L1); wordIn('a1',T.p[1],L1,false,T.n[2]-0.3);
// -> Notes (single line "Notes ▤"), then it lifts to make room for "somewhere else." (2 lines max)
wordOut('n1',T.n[2],L1); wordIn('n2',T.n[2],L2a,false,T.p3[0]-0.16); glide('tile',T.n[2]-0.1,L1,L2a); flip(2,T.n[2]);
if(TINT&&!PILE) ft('#tile',{backgroundColor:'#FFFFFF'},{backgroundColor:TINT,duration:.5,ease:LAND},T.n[2]);
wordOut('a1',T.n[2],L1);
glide('n2',T.p3[0]-0.16,L2a,L2b,.7); glide('tile',T.p3[0]-0.16,L2a,L2b,.7);
P3.forEach((id,k)=>wordIn(id,T.p3[k],L2b,false,T.exit+0.03*(k+1)));
// pile variant: each item drops in as a chunky sticker and stacks under the line (playful bounce, objects only)
const SK=[[-150,1270,-9],[140,1250,8],[0,1190,-3]];
if(PILE){[0,1,2].forEach(k=>{const [dx,y,r]=SK[k]; const x=540+dx-115, yy=y-115;
  set('#sk'+k,{x:x,y:yy-760,rotation:r*3,opacity:0},0);
  ft('#sk'+k,{y:yy-760,rotation:r*3,opacity:0,scale:.8},{y:yy,rotation:r,opacity:1,scale:1,duration:.62*DM,ease:POP},T.n[k]-0.14);
  ft('#sk'+k,{scaleY:1,scaleX:1},{scaleY:.9,scaleX:1.06,duration:.08,yoyo:true,repeat:1,ease:'power1.out'},T.n[k]-0.14+.5*DM);
  ft('#sk'+k,{rotation:r},{rotation:r+(k%2?2:-2),duration:Math.max(.4,T.exit-T.n[k]),ease:'sine.inOut'},T.n[k]+0.5);
  ft('#sk'+k,{x:x,y:yy,scale:1,opacity:1},{x:540-115,y:960-115,scale:.3,opacity:0,duration:.48,ease:ARCX},T.rush+k*0.03);});}
// line leaves on the shared axis (up) as the windows rush in
['n2',...P3].forEach((id,k)=>{const p=P(id,L2b);ft('#'+id,{y:p.y,opacity:1,filter:'blur(0px)'},{y:p.y-F*1.3,opacity:0,filter:'blur(18px)',duration:.24,ease:OUT},T.exit+k*.02);});
if(!PILE) ft('#tile',{y:L2b.tile.y,opacity:1,filter:'blur(0px)'},{y:L2b.tile.y-F*1.3,opacity:0,filter:'blur(18px)',duration:.24,ease:OUT},T.exit);
ft('#halo',{opacity:1},{opacity:0,duration:.6,ease:'power1.in'},T.exit);

// ===== beat 2: rush -> one card -> logo tile; "Meet [logo] Notion" centred as a unit, ≥ beat-1 size =====
let FM=Math.max(F,Math.floor(F*1.0)); fsize(['m0','m1','e1'],FM);
{ const lw=ww('m0')+TILE*FM+ww('m1')+2*GAP*FM; if(lw>SAFE*0.95){FM=Math.floor(FM*SAFE*0.95/lw); fsize(['m0','m1','e1'],FM);} }  // long names: fit the lockup inside the safe width
const blm=baseline(FM); const TM=Math.round(TILE*FM);
const LM=layout([{id:'m0',w:ww('m0')},{id:'mtile',w:TM,tile:1},{id:'m1',w:ww('m1')}],960,FM,blm);
let MB={x:LM.mtile.x,y:LM.mtile.y,w:TM,h:TM};
if(VERT){ const lh=Math.round(Math.min(620,FM*4.6)), lw=Math.round(lh/LOGO_AR); const top=1010-lh/2;
  MB={x:540-lw/2,y:top,w:lw,h:lh}; const mw=ww('m0'); LM.m0={x:540-mw/2,y:top-FM*1.35}; LM.m1={x:-2000,y:-2000}; }
set('#m0',{x:LM.m0.x,y:LM.m0.y,opacity:0},0); set('#m1',{x:LM.m1.x,y:LM.m1.y,opacity:0},0);
const TX=MB.x+MB.w/2, TY=MB.y+MB.h/2;
const MX=ENVM?540:TX, MY=ENVM?960:TY;     // where the rush converges (the hero object)
const order=WIN.map(w=>[w,Math.hypot(w[2]-540,w[3]-960)]).sort((a,b)=>a[1]-b[1]);
order.forEach(([w,d],k)=>{const [id,kind,x,y,z0,z1,ry,rx]=w; const el=document.getElementById(id); const bw=el.offsetWidth,bh=el.offsetHeight;
  const t0=T.rush+k*0.018, sx=x-bw/2+(x-540)*0.16, sy=y-bh/2+(y-960)*0.12;
  ft(el,{x:sx},{x:MX-bw/2,duration:.48,ease:ARCX},t0); ft(el,{y:sy},{y:MY-bh/2,duration:.48,ease:ARCY},t0);
  ft(el,{z:z1,rotationY:ry*0.7,rotationX:rx*0.7,scale:1},{z:0,rotationY:0,rotationX:0,scale:.32,duration:.48,ease:ARCX},t0);
  ft(el,{opacity:.6},{opacity:0,duration:.14,ease:'power1.in'},t0+.38);});
const M='#mtile';
if(!ENVM){
set(M,{x:TX-170,y:TY-150,width:340,height:300,borderRadius:34,opacity:0,scale:.6},0);
ft(M,{opacity:0,scale:.6},{opacity:1,scale:1,duration:.28,ease:LAND},T.rush+0.26);
ft(M,{x:TX-170,y:TY-150,width:340,height:300,borderRadius:34},{x:MB.x,y:MB.y,width:MB.w,height:MB.h,borderRadius:VERT?0:TM*0.26,duration:.5,ease:LAND},Math.max(T.rush+0.36,T.merge-0.12));
ft('#mtile img',{opacity:0},{opacity:1,duration:.5,ease:LAND},T.merge);
} else {
// hero = envelope: arrives where everything converges, gets stamped, then is SENT (flies off) and the brand colour wipes in from it
set('#env',{x:540-190,y:960-135,opacity:0,scale:.5,rotation:-8},0);
ft('#env',{opacity:0,scale:.5,rotation:-8},{opacity:1,scale:1,rotation:0,duration:.45*DM,ease:POP},T.rush+0.26);
set('#stamp',{opacity:0},0);
ft('#stamp',{scale:1.7,opacity:0,rotation:-20},{scale:1,opacity:1,rotation:0,duration:.32,ease:POP,svgOrigin:'300 70'},T.rush+0.46);
ft('#env',{y:960-135,rotation:0,scale:1},{y:-520,rotation:-14,scale:.55,duration:.44,ease:'power3.in'},T.intro-0.18);
ft('#env',{opacity:1},{opacity:0,duration:.1},T.intro+0.2);
set(M,{x:MB.x,y:MB.y,width:MB.w,height:MB.h,borderRadius:0,opacity:0},0); set('#mtile img',{opacity:1},0);
ft(M,{opacity:0,scale:.72},{opacity:1,scale:1,duration:.5*DM,ease:POP},T.name-0.12);
}
if(WIPE&&SOLID) wipe('sf0',T.intro-0.14,MX,MY,.6);
ft('#m0',{opacity:0},{opacity:1,duration:.1},T.intro-0.1); ft('#m0',{filter:'blur(14px)'},{filter:'blur(0px)',duration:.16,ease:'power2.out'},T.intro-0.1); if(VERT) ft('#m0',{y:LM.m0.y+50},{y:LM.m0.y,duration:.6,ease:LAND},T.intro-0.1); else ft('#m0',{x:LM.m0.x-50},{x:LM.m0.x,duration:.6,ease:LAND},T.intro-0.1);
if(!VERT){ft('#m1',{opacity:0},{opacity:1,duration:.1},T.name-0.1); ft('#m1',{filter:'blur(14px)'},{filter:'blur(0px)',duration:.16,ease:'power2.out'},T.name-0.1); ft('#m1',{x:LM.m1.x+40},{x:LM.m1.x,duration:.6,ease:LAND},T.name-0.1);}
ft('#sweep',{xPercent:-160},{xPercent:260,duration:.9,ease:'power2.inOut'},T.name+0.3);
// drifting chips (parallax) from the merge to the end
const CH=[[140,520,64,.6],[940,600,52,.9],[200,1400,58,.75],[880,1340,72,.5],[520,300,44,1],[660,1640,54,.8],[80,980,46,1.1]];
CH.forEach(([x,y,s,sp],k)=>{ft('#c'+k,{x:x,y:y,width:s,height:s,opacity:0,scale:.6},{opacity:.9,scale:1,duration:.6,ease:LAND},T.merge+0.1+k*0.05);
  ft('#c'+k,{x:x,y:y,rotation:0},{x:x+(x-540)*0.22*sp,y:y-140*sp,rotation:(k%2?10:-10)*sp,duration:end(T.merge),ease:'none'},T.merge+0.1);
  ft('#c'+k,{opacity:.9},{opacity:.35,duration:.6,ease:'power1.inOut'},T.grow);});

// ===== beat 3: tile grows into the page (container transform), dolly-out reveal =====
const PG={x:90,y:500,w:900,h:1330};
set('#page',{x:MB.x,y:MB.y,width:MB.w,height:MB.h,borderRadius:Math.min(MB.w,MB.h)*0.26,opacity:0},0);
set('#pin',{scale:MB.w/PG.w,transformOrigin:'0 0',opacity:0},0);
ft('#page',{opacity:0},{opacity:1,duration:.12,ease:'none'},T.grow);
ft('#page',{x:MB.x,y:MB.y,width:MB.w,height:MB.h,borderRadius:Math.min(MB.w,MB.h)*0.26},{x:PG.x,y:PG.y,width:PG.w,height:PG.h,borderRadius:40*RAD,duration:.85,ease:IO},T.grow);
ft('#pin',{scale:MB.w/PG.w,opacity:0},{scale:1,opacity:1,duration:.85,ease:IO},T.grow);
ft(M,{opacity:1},{opacity:0,duration:.2,ease:'power1.in'},T.grow+0.05);
['m0','m1'].forEach((id,k)=>{const p=LM[id];ft('#'+id,{y:p.y,opacity:1,filter:'blur(0px)'},{y:p.y-120,opacity:0,filter:'blur(16px)',duration:.3,ease:OUT},T.grow+k*0.03);});
// dolly-out: camera starts close on the header and pulls back on an arc
ft('#cam2',{scale:1.32,x:120,y:300},{scale:1.08,x:0,y:-40,duration:1.5,ease:LAND,transformOrigin:'540px 960px'},T.dolly);
ft('#page',{rotation:0},{rotation:0.6,duration:Math.max(.3,T.toDB-T.dolly),ease:'sine.inOut'},T.dolly);
// sections slide into place (shared axis y), staggered
['#sA','#sB','#sC'].forEach((s,k)=>ft(s,{y:90,opacity:0},{y:0,opacity:1,duration:.8,ease:LAND},T.dolly+0.25+k*0.16));
$$('.dc').forEach((c,k)=>ft(c,{y:60,scale:.92,opacity:0},{y:0,scale:1,opacity:1,duration:.7*DM,ease:POP},T.dolly+0.45+k*0.08));
// headline: 2 lines max, centred
const FH=92; const hw=i=>$('#'+i).offsetWidth;
function hline(ids,cy){const tot=ids.reduce((s,i)=>s+hw(i),0)+0.26*FH*(ids.length-1);let x=540-tot/2;const o={};ids.forEach(i=>{o[i]={x:x,y:cy-FH*0.5};x+=hw(i)+0.26*FH;});return o;}
const HA=Object.assign(hline(H3A,250),H3B.length?hline(H3B,360):{});
function hIn(id,s,Lh){const t0=s-0.1;set('#'+id,{x:Lh[id].x,y:Lh[id].y},t0);ft('#'+id,{opacity:0},{opacity:1,duration:.1,ease:'power1.out'},t0);ft('#'+id,{filter:'blur(12px)'},{filter:'blur(0px)',duration:.16,ease:'power2.out'},t0);ft('#'+id,{y:Lh[id].y+50},{y:Lh[id].y,duration:.5,ease:LAND},t0);}
function hOut(id,t,Lh){ft('#'+id,{y:Lh[id].y,opacity:1,filter:'blur(0px)'},{y:Lh[id].y-80,opacity:0,filter:'blur(14px)',duration:.32,ease:OUT},t);}
[...H3A,...H3B].forEach((id,k)=>hIn(id,T.h3[k],HA));

// ===== beat 4: camera arcs into the database; Agent clicks, types, Done cascade =====
const HB=Object.assign(hline(H4A,250),H4B.length?hline(H4B,360):{});
[...H3A,...H3B].forEach((id,k)=>hOut(id,T.h4[0]-0.42+k*0.02,HA));
[...H4A,...H4B].forEach((id,k)=>hIn(id,T.h4[k],HB));
const eb=HB[HL]; { const ew=hw(HL)+68, eh0=FH*1.5, eh=Math.max(eh0,ew/3);   // long highlight words: keep the ellipse's aspect so the stroke never cuts the letters
  set('#ell',{x:eb.x-34,y:eb.y-26-(eh-eh0)/2,width:ew,height:eh},0); }
{ const ew0=hw(HL)+68, eh0=FH*1.5;
  if(ew0/eh0>3){            // long word: build the loop from the measured word box so the stroke never crosses a glyph
    const w=hw(HL), cx=eb.x+w/2, cy=eb.y+FH*0.52, rx=w/2+30, ry=FH*0.5+30, W2=w+120, H2=FH+120, ox=cx-W2/2, oy=cy-H2/2;
    const sg=v=>Math.sign(v)*Math.pow(Math.abs(v),0.5);          // superellipse (n=4): hugs a long word box instead of cutting its corners
    const P=(a,s)=>[(cx-ox)+sg(Math.cos(a))*rx*s,(cy-oy)+sg(Math.sin(a))*ry*s];
    let d='';for(let i=0;i<=46;i++){const a=Math.PI*0.92+i/40*Math.PI*2, s=1+0.03*Math.sin(i*0.7); const [x,y]=P(a,s); d+=(i?' L':'M')+x.toFixed(1)+' '+y.toFixed(1);}
    $('#ell').setAttribute('viewBox',`0 0 ${W2} ${H2}`); $('#ellp').setAttribute('d',d); set('#ell',{x:ox,y:oy,width:W2,height:H2},0);
  } }
const ep=$('#ellp'), EL=ep.getTotalLength(); ep.style.strokeDasharray=EL;
ft('#ell',{opacity:0},{opacity:1,duration:.1},T.hl+0.12); ft(ep,{strokeDashoffset:EL},{strokeDashoffset:0,duration:.45,ease:IO},T.hl+0.12);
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
  ft('#row'+k,{backgroundColor:'rgba(__ACCRGBJS__,0)'},{backgroundColor:'rgba(__ACCRGBJS__,'+(SOLID?0.22:0.08)+')',duration:.2},t0-0.08);
  ft('#row'+k,{backgroundColor:'rgba(__ACCRGBJS__,'+(SOLID?0.22:0.08)+')'},{backgroundColor:'rgba(__ACCRGBJS__,0)',duration:.4},t0+T.typd+0.1);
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
  ft('#pl'+k,{scale:1},{scale:PLAY?1.1:1.06,duration:.12,ease:'power2.out'},T.cas+i*T.casS); ft('#pl'+k,{scale:1.06},{scale:1,duration:.3,ease:LAND},T.cas+i*T.casS+0.12);});
ft('#agent',{opacity:1},{opacity:0,duration:.2},T.back);

// ===== beat 5: page recedes on the shared axis, "All in one place.", page -> logo tile, end lockup =====
[...H4A,...H4B].forEach((id,k)=>hOut(id,T.h5[0]-0.44+k*0.02,HB)); ft('#ell',{opacity:1},{opacity:0,duration:.3},T.h5[0]-0.44);
ft('#cam2',{scale:1.2,x:30,y:-600},{scale:1,x:0,y:0,duration:.85,ease:'power3.out',transformOrigin:'540px 960px'},T.back);
set('#page',{transformOrigin:'0 0'},0);
const PR={x:540-PG.w*0.25,y:1200-PG.h*0.25};   // page recedes to half size, centred under the line
ft('#page',{x:PG.x,y:PG.y,scale:1},{x:PR.x,y:PR.y,scale:.5,duration:.85,ease:'power3.out'},T.back);
ft('#sA',{opacity:0},{opacity:1,duration:.4},T.back+0.45); ft('#sB',{opacity:0},{opacity:1,duration:.4},T.back+0.45);
let FA=Math.round(F*1.0); { const ids=H5; ids.forEach(i=>$('#'+i).style.fontSize=FA+'px'); const tot=ids.reduce((s,i)=>s+hw(i),0)+0.26*FA*(ids.length-1); if(tot>SAFE*0.92){FA=Math.floor(FA*SAFE*0.92/tot);} } 
const hlA=(()=>{const ids=H5;const tot=ids.reduce((s,i)=>s+hw(i),0)+0.26*FA*(ids.length-1);let x=540-tot/2;const o={};ids.forEach(i=>{o[i]={x:x,y:440-FA*0.5};x+=hw(i)+0.26*FA;});return o;})();
H5.forEach((id,k)=>hIn(id,T.h5[k],hlA));
if(SOLID){ wipe('sf1',T.back+0.05,540,1200,.7); H5.forEach(id=>set('#'+id,{color:'__PAPER__'},0)); }
// page shrinks into the logo tile (container transform back), end lockup = tile + "Notion" centred, same size as beat 1
let FE=Math.round(FM*1.18); fsize(['e1'],FE);
{ const lw=TILE*FE+ww('e1')+GAP*FE; if(lw>SAFE*0.9){FE=Math.floor(FE*SAFE*0.9/lw); fsize(['e1'],FE);} }  // end lockup also fits the safe width
const TE=Math.round(TILE*FE); const ble=baseline(FE); const LE=layout([{id:'etile',w:TE,tile:1},{id:'e1',w:ww('e1')}],920,FE,ble);
let EB={x:LE.etile.x,y:LE.etile.y,w:TE,h:TE}; let TAGY=920+FE*0.8;
if(VERT){ const lh=Math.round(Math.min(560,FM*4.2)), lw=Math.round(lh/LOGO_AR); EB={x:540-lw/2,y:860-lh/2,w:lw,h:lh}; LE.e1={x:-2000,y:-2000}; TAGY=860+lh/2+70; }
const EX=EB.x, EY=EB.y, TMm=TM; 
// content stays visible and scales down WITH the card (no blank card), height tightens to a square on the way
ft('#page',{x:PR.x,y:PR.y,scale:.5,height:PG.h,borderRadius:40*RAD},{x:EX,y:EY,scale:EB.w/PG.w,height:PG.w*EB.h/EB.w,borderRadius:PG.w*0.26,duration:.6,ease:IO},T.toTile);
set(M,{x:EX,y:EY,width:EB.w,height:EB.h,borderRadius:VERT?0:EB.w*0.26,scale:1},T.toTile+0.42);
if(SOLID) wipe('sf2',T.toTile+0.36,EX+EB.w/2,EY+EB.h/2,.65);
ft(M,{opacity:0},{opacity:1,duration:.16},T.toTile+0.44); ft('#page',{opacity:1},{opacity:0,duration:.14},T.toTile+0.5);
set('#mtile img',{opacity:1},T.toTile+0.5);
H5.forEach((id,k)=>ft('#'+id,{y:hlA[id].y,opacity:1,filter:'blur(0px)'},{y:hlA[id].y-90,opacity:0,filter:'blur(14px)',duration:.4,ease:OUT},T.end-0.1+k*0.03));
set('#e1',{x:LE.e1.x,y:LE.e1.y,opacity:0},0); if(VERT) set('#e1',{display:'none'},0);
ft('#e1',{x:LE.e1.x+40,opacity:0,filter:'blur(14px)'},{x:LE.e1.x,opacity:1,filter:'blur(0px)',duration:.75,ease:LAND},T.end);
ft('#sweep',{xPercent:-160},{xPercent:260,duration:.9,ease:'power2.inOut'},T.end+0.35);
set('#tag',{y:TAGY},0); ft('#tag',{opacity:0,y:TAGY+40},{opacity:1,y:TAGY,duration:.7,ease:LAND},T.end+0.3);
const up=$('#ulp'),UL=up.getTotalLength(); up.style.strokeDasharray=UL; ft(up,{strokeDashoffset:UL},{strokeDashoffset:0,duration:.5,ease:IO},T.end+0.8);
set('#url',{y:TAGY+110},0); ft('#url',{opacity:0},{opacity:1,duration:.6,ease:LAND},T.end+0.6);
ft('#lab',{opacity:0},{opacity:1,duration:.6},T.end+0.8);
ft('#cam',{scale:1.02},{scale:1.06,duration:end(T.end),ease:'sine.out',transformOrigin:'540px 960px'},T.end);
if(DUR>T.grow) ft('#cam',{scale:1.02},{scale:1.02,duration:Math.max(.01,T.end-T.grow),ease:'none'},T.grow);

tl.to({},{duration:0.001},DUR-0.001);
window.__timelines['main']=tl; tl.seek(0);
"""
JS = (JS.replace("__PAPER__", COL["paper"]).replace("__ACCRGBJS__", hexrgb(COL["accent"])).replace("__LK__", json.dumps(LK)).replace("__LOGOAR__", json.dumps(LOGO_AR)).replace("__SURF__", json.dumps([s[0] for s in SURF])).replace("__T__", json.dumps(T)).replace("__WIN__", json.dumps(WIN)).replace("__ROWS__", json.dumps(ROWS))
      .replace("__P3__", json.dumps(P3)).replace("__H3A__", json.dumps(H3A)).replace("__H3B__", json.dumps(H3B))
      .replace("__H4A__", json.dumps(H4A)).replace("__H4B__", json.dumps(H4B)).replace("__HL__", json.dumps(HLID))
      .replace("__H5__", json.dumps(H5)).replace("__TINT__", json.dumps(TINT)))
doc = ('<!doctype html><html lang="en" data-resolution="portrait"><head><meta charset="UTF-8">'
       '<meta name="viewport" content="width=1080, height=1920"><script src="assets/gsap.min.js"></script>'
       f'<style>{CSS}</style></head><body>\n'
       f'<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-motion-blur="off">\n'
       + body + f'\n</div><script>{JS}</script></body></html>')
(OUT / "index.html").write_text(doc)

# ---------------------------------------------------------------- locked sound design (approved samples only)
E = []
def ev(t, s, g, st=0.0, pan=0.0, dur=None):
    if t < DUR: E.append([round(t, 3), s, g, st, pan] + ([dur] if dur else []))
ev(0.0, "whoosh_soft_a", -14, -3)
ev(T["n"][0] - 0.12, "pop_soft_1", -16, -2)
ev(T["p"][0] - 0.1, "word_flick", -17, 0, 0.1)
for k, (t, st) in enumerate([(T["n"][1], 2), (T["n"][2], -1)]):
    ev(t - 0.1, "word_flick", -15, st, -0.1)
    ev(t - 0.06, "pop_soft_2" if k == 0 else "pop_soft_1", -15, st)      # icon flip lands with the noun
for t, st in [(T["p"][1], 1)] + [(x, [-2, 0, 1][i % 3]) for i, x in enumerate(T["p3"])]:
    ev(t - 0.1, "word_flick", -17, st, 0.12)
for w in WIN:
    if w[0] in ("w2", "w6", "w9", "w11", "w13", "w15"):
        ev(w[9] + 0.15, "pop_soft_2", -28, -5 + (int(w[0][1:]) % 5), (w[2] - 540) / 700)
ev(1.6, "whoosh_soft_a", -24, -6, -0.4); ev(2.7, "whoosh_soft_a", -22, -5, 0.4)
ev(T["rush"] - 0.05, "whoosh_soft_a", -11, -1)
ev(T["rush"] + 0.32, "snap_soft", -13); ev(T["rush"] + 0.42, "snap_soft", -18, 3, 0.2)
ev(T["merge"] + 0.02, "click_soft", -14, -2); ev(T["merge"] + 0.1, "pop_soft_1", -12)
ev(T["intro"] - 0.1, "word_flick", -19, -3, -0.15); ev(T["name"] - 0.1, "word_flick", -19, 2, 0.15)
# beat 3
ev(T["grow"], "whoosh_soft_a", -12, -2)
for k in range(3):
    ev(T["dolly"] + 0.25 + k * 0.16 + 0.35, "snap_soft", -16 - k, k * 2, (k - 1) * 0.3)
ev(T["h3"][0] - 0.1, "word_flick", -20, 1); ev(T["h3"][-1] - 0.1, "word_flick", -20, -1)
# beat 4
ev(T["toDB"], "whoosh_soft_a", -15, -4, 0.2)
ev(T["hl"] + 0.12, "pop_soft_2", -17, 3)                 # ellipse
ev(T["cur"], "pop_soft_1", -18, 4, 0.3)                       # cursor arrives
for k, t0 in enumerate(T["rows"]):
    ev(t0 - 0.1, "click_soft", -12, k)
    ev(t0, "typing_soft", -6, 0, 0.1, T["typd"] + 0.08)       # Jan: typing louder
    ev(t0 + T["typd"], "pop_soft_2", -20, 5)
for i in range(3):
    ev(T["cas"] + i * T["casS"], "ping_done", -13, [0, 3, 5][i], (i - 1) * 0.25)
# beat 5
ev(T["back"], "whoosh_soft_a", -14, -3)
ev(T["h5"][0] - 0.1, "word_flick", -19, 0)
ev(T["toTile"], "whoosh_soft_a", -13, 1)
ev(T["toTile"] + 0.44, "snap_soft", -11); ev(T["toTile"] + 0.5, "pop_soft_1", -12, -2)
ev(T["end"], "word_flick", -18, 2)
ev(T["end"] + 0.8, "pop_soft_2", -18, 4)                       # underline
if LK["beat1"] == "pile":
    for k in range(3): ev(T["n"][k] - 0.14 + 0.5 * (0.85 if LK["energy"] == "playful" else 1), "pop_soft_2", -13, [-3, 0, 2][k])
if LK["motif"] == "envelope":
    ev(T["rush"] + 0.26, "pop_soft_1", -11, -4); ev(T["intro"] - 0.18, "whoosh_soft_a", -12, 3, 0.0)
if LK["surfaces"] == "solid-brand":
    for tt in (T["intro"] - 0.14, T["back"] + 0.05, T["toTile"] + 0.36): ev(tt, "whoosh_soft_a", -20, -6)
E.sort()
_bt = json.loads((HERE.parents[3] / "video/public/music/beats.json").read_text())[B.get("music", "t2")]["beats"]
MUSIC_START = round(min([x for x in _bt if 81 < x < 92], key=lambda x: abs((x - T["intro"]) - 81.1)) - T["intro"], 3)
plan = {"dur": DUR, "music_start": MUSIC_START, "music": B.get("music", "t2"), "vo": "vo.mp3", "T": T, "words": W, "events": E, "sfx_dir": str(SFX_LIB)}
(OUT / "sound" / "plan.json").write_text(json.dumps(plan, indent=0))
print(f"ok {SLUG}: DUR {DUR} s, {len(W)} words, typing {T['typd']} s/row -> {OUT}")
