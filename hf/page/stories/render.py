"""python3 render.py <story1|story3> stills t1 t2 ...  -> <name>_s<i>.jpg ;  python3 render.py <name> video -> <name>.mp4"""
import sys, subprocess, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
H = Path(__file__).parent; NAME = sys.argv[1]; PAGE = (H / f"{NAME}.html").resolve().as_uri()
def run(frames, out):
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--allow-file-access-from-files"]); pg = b.new_page(viewport={"width": 1080, "height": 1920}); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(PAGE); pg.wait_for_function("document.title==='ok'", timeout=60000); dur = pg.evaluate("window.DUR")
        for i, t in (frames or [(k, k / 30) for k in range(int(dur * 30))]):
            pg.evaluate(f"draw({t})"); pg.locator("#stage").screenshot(path=str(out(i)), type="jpeg", quality=92)
        if errs: print("errors:", errs)
        b.close()
if sys.argv[2] == "stills":
    run(list(enumerate(float(x) for x in sys.argv[3:])), lambda i: H / f"{NAME}_s{i+1}.jpg")
else:
    fr = H / f"frames_{NAME}"; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    run(None, lambda i: fr / f"f{i:04d}.jpg")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", str(fr / "f%04d.jpg"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "20", "-movflags", "+faststart", str(H / f"{NAME}.mp4")], check=True); shutil.rmtree(fr)
