import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
H=Path(__file__).parent; ts=[float(x) for x in sys.argv[1:]]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.goto((H/"scene.html").resolve().as_uri()); pg.wait_for_function("document.title==='ok'")
    for t in ts:
        pg.evaluate("t=>window.setT(t)",t); pg.wait_for_timeout(60); pg.screenshot(path=str(H/f"s_{t:05.2f}.png"))
    b.close()
ims=[Image.open(H/f"s_{t:05.2f}.png").resize((432,768)) for t in ts]
sh=Image.new('RGB',(442*len(ims),768),(10,10,10)); [sh.paste(im,(i*442,0)) for i,im in enumerate(ims)]; sh.save(H/"sheet.jpg",quality=88)
