"""Measure hand-over anchors + chosen-row geometry in stage-local coords -> measure.json (then re-run build.py)."""
import json, os
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
T = json.loads((HERE / "sound/plan.json").read_text())["T"]
old = json.loads((HERE / "measure.json").read_text()) if (HERE / "measure.json").exists() else {}
JS = """([t, sel, clear])=>{ const tl=window.__timelines.main; tl.seek(t,false);
  const sv=clear.map(s=>{const e=document.querySelector(s); const v=[e.style.transform,e.style.filter]; e.style.transform='none'; e.style.filter='none'; return [e,v];});
  const r=document.querySelector(sel).getBoundingClientRect(); sv.forEach(([e,v])=>{e.style.transform=v[0]; e.style.filter=v[1];});
  return [r.left+r.width/2, r.top+r.height/2, r.left, r.top, r.width, r.height]; }"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(f"file://{HERE.resolve()}/index.html"); pg.wait_for_timeout(1000)
    pg.evaluate("document.fonts.ready")
    m = lambda t, sel, clear: pg.evaluate(JS, [t, sel, clear])
    n1, n2 = len("cabin by") - 1, len("cabin by a lake") - 1
    aw1 = m(T["cutIn"] - 0.001, f"#typed .c{n1}", ["#stage", "#wide"])
    aw2 = m(T["cutOut"] + 0.001, f"#typed .c{n2}", ["#stage", "#wide"])
    ac1 = m(T["cutIn"] + 0.001, f"#xs .c{n1}", ["#stage", "#xcu"])
    ac2 = m(T["cutOut"] - 0.001, f"#xs .c{n2}", ["#stage", "#xcu"])
    iw = m(T["cutIn"] - 0.001, "#qi", ["#stage", "#wide"])
    ic = m(T["cutIn"] + 0.001, "#xi", ["#stage", "#xcu", "#xi"])
    hero = m(T["cutIn"] - 0.001, "#hero", ["#stage", "#wide"])
    row = m(T["rowtap"] - 0.05, "#row1", ["#stage"])
    xin = m(T["cutIn"] + 0.001, ".xin", ["#stage", "#xcu"])
    b.close()
# icon in the close-up must sit at 5x its wide offset from the anchor glyph
want = [ac1[0] + 5 * (iw[0] - aw1[0]), ac1[1] + 5 * (iw[1] - aw1[1])]
out = dict(aw1=aw1[:2], aw2=aw2[:2], ac1=ac1[:2], ac2=ac2[:2], hero_top=hero[3], row1_top=round(row[3], 1),
           glyph_h=[aw1[5], ac1[5]], xin=[xin[2], xin[3]], xi_dx=round(old.get("xi_dx", 0) + want[0] - (ic[0] + old.get("xi_dx", 0)) + 0, 1),
           xi_dy=round(want[1] - ic[1], 1))
# ic measured with #xi transform cleared -> its untransformed centre; needed translate = want - untransformed
out["xi_dx"] = round(want[0] - ic[0], 1)
(HERE / "measure.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out))
