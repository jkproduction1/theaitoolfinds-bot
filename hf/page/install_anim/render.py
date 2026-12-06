"""python3 render.py stills t1 t2 ...  -> install_s<i>.jpg + install_sheet.jpg
   python3 render.py video           -> install.mp4 (30 fps, DUR from page)"""
import sys, subprocess, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
H = Path(__file__).parent; import os
NAME = os.environ.get("PAGE", "install"); PAGE = (H / f"{NAME}.html").resolve().as_uri()
VW, VH = (1920, 1080) if NAME.endswith("_pc") else (1080, 1920)
def run(frames, out):
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--allow-file-access-from-files"]); pg = b.new_page(viewport={"width": VW, "height": VH}); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(PAGE); pg.wait_for_function("document.title==='ok'", timeout=60000)
        dur = pg.evaluate("window.DUR")
        for i, t in (frames if frames else [(k, k / 30) for k in range(int(dur * 30))]):
            pg.evaluate(f"draw({t})"); pg.locator("#stage").screenshot(path=str(out(i)), type="jpeg", quality=92)
        if errs: print("errors:", errs)
        b.close()
if sys.argv[1] == "stills":
    ts = [float(x) for x in sys.argv[2:]]
    run(list(enumerate(ts)), lambda i: H / f"{NAME}_s{i+1}.jpg")
    ims = [Image.open(H / f"{NAME}_s{i+1}.jpg") for i in range(len(ts))]
    w, h = (640, 360) if VW > VH else (540, 960); cols = 3 if VW > VH else len(ims); rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", ((w + 10) * cols, (h + 10) * rows), (20, 20, 20))
    for i, im in enumerate(ims): sh.paste(im.resize((w, h)), ((i % cols) * (w + 10), (i // cols) * (h + 10)))
    sh.save(H / f"{NAME}_sheet.jpg", quality=85)
else:
    fr = H / "frames"; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    run(None, lambda i: fr / f"f{i:04d}.jpg")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", str(fr / "f%04d.jpg"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "18", "-movflags", "+faststart", str(H / f"{NAME}.mp4")], check=True)
