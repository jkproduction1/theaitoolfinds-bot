"""python3 render.py stills t1 t2 ...  -> install_s<i>.jpg + install_sheet.jpg
   python3 render.py video           -> install.mp4 (30 fps, DUR from page)"""
import sys, subprocess, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
H = Path(__file__).parent; PAGE = (H / "install.html").resolve().as_uri()
def run(frames, out):
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--allow-file-access-from-files"]); pg = b.new_page(viewport={"width": 1080, "height": 1920}); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(PAGE); pg.wait_for_function("document.title==='ok'", timeout=60000)
        dur = pg.evaluate("window.DUR")
        for i, t in (frames if frames else [(k, k / 30) for k in range(int(dur * 30))]):
            pg.evaluate(f"draw({t})"); pg.locator("#stage").screenshot(path=str(out(i)), type="jpeg", quality=92)
        if errs: print("errors:", errs)
        b.close()
if sys.argv[1] == "stills":
    ts = [float(x) for x in sys.argv[2:]]
    run(list(enumerate(ts)), lambda i: H / f"install_s{i+1}.jpg")
    ims = [Image.open(H / f"install_s{i+1}.jpg") for i in range(len(ts))]
    sh = Image.new("RGB", (550 * len(ims), 960), (20, 20, 20))
    for i, im in enumerate(ims): sh.paste(im.resize((540, 960)), (i * 550, 0))
    sh.save(H / "install_sheet.jpg", quality=85)
else:
    fr = H / "frames"; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    run(None, lambda i: fr / f"f{i:04d}.jpg")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", str(fr / "f%04d.jpg"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "18", "-movflags", "+faststart", str(H / "install.mp4")], check=True)
