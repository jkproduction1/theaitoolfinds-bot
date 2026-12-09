import sys, subprocess, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
H = Path(__file__).parent; name, K, TF = sys.argv[1], sys.argv[2], int(sys.argv[3]); N = 190
fr = H / f"frames_{name}"; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
with sync_playwright() as pw:
    b = pw.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920}); pg.set_default_timeout(0)
    pg.goto((H / f"{name}.html").resolve().as_uri() + "?export=1", wait_until="commit"); pg.wait_for_function("window.READY===true", timeout=0)
    for i in range(N):
        pg.evaluate("t => window.renderAt(t)", i / 30); pg.locator("#stage").screenshot(path=str(fr / f"f{i:04d}.jpg"), type="jpeg", quality=92)
    b.close()
med = H.parent / "media"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", str(fr / "f%04d.jpg"), "-frames:v", str(N), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-an", str(med / f"r{K}.mp4")], check=True)
im = Image.open(fr / f"f{TF:04d}.jpg").resize((280, 498)); im.crop((0, 34, 280, 464)).save(med / f"th{K}.jpg", quality=90)
shutil.rmtree(fr); print("done", K)
