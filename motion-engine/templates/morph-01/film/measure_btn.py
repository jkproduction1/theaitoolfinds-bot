import json, sys
from playwright.sync_api import sync_playwright
t0, t1 = float(sys.argv[1]), float(sys.argv[2])
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1920})
    pg.goto(f"file://{__import__('os').getcwd()}/index.html"); pg.wait_for_timeout(800)
    res = pg.evaluate("""([a,b])=>{const tl=window.__timelines.main, o=[]; for(let f=Math.round(a*30);f<=Math.round(b*30);f++){tl.seek(f/30,false);
      const r=document.getElementById('btn').getBoundingClientRect(); const cs=getComputedStyle(document.getElementById('btn'));
      o.push([+(f/30).toFixed(3),Math.round(r.left*10)/10,Math.round(r.top*10)/10,Math.round(r.width*10)/10,Math.round(r.height*10)/10,cs.opacity]);} return o;}""", [t0, t1])
    b.close()
prev=None
for r in res:
    d = "" if prev is None else "  d=" + ",".join(f"{r[i]-prev[i]:+.1f}" for i in range(1,5))
    print(r, d); prev = r
