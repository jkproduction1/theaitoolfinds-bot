import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
H = Path(__file__).parent; name = sys.argv[1]; ts = [float(x) for x in sys.argv[2:]]
with sync_playwright() as pw:
    b = pw.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: m.type == 'error' and errs.append(m.text))
    pg.goto((H / f"{name}.html").resolve().as_uri() + "?export=1", wait_until="commit"); pg.wait_for_function("window.READY===true", timeout=180000)
    ims = []
    for i, t in enumerate(ts):
        pg.evaluate("t => window.renderAt(t)", t); p = H / f"{name}_s{i+1}.jpg"; pg.locator("#stage").screenshot(path=str(p), type="jpeg", quality=88); ims.append(Image.open(p))
    b.close(); print("errs", errs[:4])
sh = Image.new("RGB", (550 * len(ims), 960), (20, 20, 20))
for i, im in enumerate(ims): sh.paste(im.resize((540, 960)), (i * 550, 0))
sh.save(H / f"{name}_sheet.jpg", quality=85)
