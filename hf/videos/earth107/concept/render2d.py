"""Stills / video for the 2D canvas scenes (flat-science): python3 render2d.py flat_moon 0.3 2 4.6 | video 2"""
import subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).parent; NAME = sys.argv[1]; args = sys.argv[2:]; video = args and args[0] == "video"
tmp = Path(tempfile.mkdtemp()) if video else HERE
jobs = [(i / 30, tmp / f"f{i:04d}.jpg") for i in range(190)] if video else [(float(a), HERE / f"{NAME}_t{float(a):.2f}.jpg") for a in args]
with sync_playwright() as pw:
    b = pw.chromium.launch(args=["--allow-file-access-from-files"]); pg = b.new_page(viewport={"width": 1080, "height": 1920}); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e))); pg.goto((HERE / f"{NAME}.html").resolve().as_uri())
    pg.wait_for_function("document.title==='ok'", timeout=60000)
    for t, p in jobs: pg.evaluate("t => window.draw(t)", t * 1.32 if video else t); pg.locator("#c").screenshot(path=str(p), type="jpeg", quality=90)
    b.close()
print("frames", len(jobs), errs[:5])
if video:
    m = HERE.parent / "media"; m.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", str(tmp / "f%04d.jpg"), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(m / f"r{args[1]}.mp4")], check=True)
