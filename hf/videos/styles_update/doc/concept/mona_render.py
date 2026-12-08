import subprocess, sys, tempfile, time
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).parent; name = sys.argv[1]; out = sys.argv[2]; audio = sys.argv[3] if len(sys.argv) > 3 else None
tmp = Path(tempfile.mkdtemp())
with sync_playwright() as pw:
    b = pw.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto((HERE / f"{name}.html").resolve().as_uri() + "?export=1"); pg.wait_for_function("window.READY===true", timeout=180000)
    dur = pg.evaluate("window.WARP ? window.WARP[window.WARP.length-1][0] : window.DURATION"); n = int(dur * 30); st = pg.locator("#stage"); t0 = time.time()
    for i in range(n):
        pg.evaluate("t => { const W = window.WARP; if (W) { for (let i = 0; i < W.length - 1; i++) if (t <= W[i+1][0]) { const u = (t - W[i][0]) / (W[i+1][0] - W[i][0]); t = W[i][1] + u * (W[i+1][1] - W[i][1]); break; } } window.renderAt(t); }", i / 30); st.screenshot(path=str(tmp / f"f{i:05d}.jpg"), type="jpeg", quality=90)
    b.close(); print("frames", n, f"{time.time()-t0:.0f}s", errs[:3])
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", str(tmp / "f%05d.jpg")]
if audio: cmd += ["-i", audio]
cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20"] + (["-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5"] if audio else []) + ["-shortest" if audio else "-an", out]
subprocess.run(cmd, check=True); print("ok", out)
