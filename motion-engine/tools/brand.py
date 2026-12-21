"""Motion Engine: put one brand into one template.  python3 motion-engine/tools/brand.py <template> <brand.json>
Checks the brand file against the template's limits (template/card.json "slots" + LIMITS below) and writes
templates/<template>/frames/brand.js (window.BRAND = ...). The scene reads ONLY that file, so a brand can never touch the motion."""
import json, sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / "templates"
tpl, bf = sys.argv[1], Path(sys.argv[2])
B = json.loads(bf.read_text())
# max lengths per field path (island-01); add other templates here as they get wired
LIMITS = {"island-01": {"open.word_a": 5, "open.word_b": 5, "list.title_a": 8, "list.title_b": 5, "list.tag": 10, "list.action": 6,
  "list.items.*.title": 16, "list.items.*.sub": 18, "choice.title": 14, "choice.title_b": 10, "choice.meta": 8, "choice.options.*": 5,
  "confirm": 12, "action": 12, "live.title": 24, "share.text": 20, "share.button": 6, "share.done": 9, "share.toast.0": 14, "share.toast.1": 26,
  "end.name": 12, "end.tagline": 40},
 "_counts": {"island-01": {"list.items": 3, "choice.options": 4, "live.icons": 4, "live.people": 2, "list.people": 2}}}
def get(o, path):
    out = [o]
    for k in path.split("."):
        nxt = []
        for x in out:
            if k == "*": nxt += list(x)
            elif isinstance(x, list): nxt.append(x[int(k)])
            else: nxt.append(x[k])
        out = nxt
    return out
err = []
for p, n in LIMITS.get(tpl, {}).items():
    for v in get(B, p):
        if len(str(v)) > n: err.append(f"{p}: '{v}' is {len(str(v))} chars, max {n}")
for p, n in LIMITS["_counts"].get(tpl, {}).items():
    if len(get(B, p)[0]) != n: err.append(f"{p}: needs exactly {n} items")
if err: print("NOT OK, fix the brand file:\n  " + "\n  ".join(err)); sys.exit(1)
out = ROOT / tpl / "frames" / "brand.js"
out.write_text("window.BRAND=" + json.dumps(B, ensure_ascii=False) + ";\n")
print("ok ->", out)
