"""glow-01 film: render frames/scene.html (window.setT) at 30 fps -> renders/raw.mp4 (silent). Resumable chunks.
python3 render.py [dur]"""
import sys, subprocess, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
H = Path(__file__).parent; SC = H.parent / "frames" / "scene.html"
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 15.5; N = int(DUR * 30)
fr = H / "renders" / "frames"; fr.mkdir(parents=True, exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(SC.resolve().as_uri()); pg.wait_for_function("document.title==='ok'")
    for i in range(N):
        p = fr / f"f{i:04d}.jpg"
        if p.exists(): continue
        pg.evaluate("t=>window.setT(t)", i / 30); pg.screenshot(path=str(p), type="jpeg", quality=93)
    b.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(fr / "f%04d.jpg"), "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(H / "renders" / "raw.mp4")], check=True)
print("ok", N)
