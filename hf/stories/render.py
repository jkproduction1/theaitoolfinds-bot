import sys, subprocess, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
H=Path(__file__).parent; LEFT=sys.argv[1] if len(sys.argv)>1 else '16'; OUT=Path(sys.argv[2]) if len(sys.argv)>2 else H/'out'; OUT.mkdir(exist_ok=True)
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for s in (1,2,3):
        pg.goto((H/'story.html').resolve().as_uri()+f'?s={s}&left={LEFT}'); pg.wait_for_function("document.title==='ok'"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT/f'Story {s} - {LEFT} left.png'))
    fr=H/'fr'; shutil.rmtree(fr,ignore_errors=True); fr.mkdir()
    pg.goto((H/'story.html').resolve().as_uri()+f'?s=1&left={LEFT}'); pg.wait_for_function("document.title==='ok'"); pg.wait_for_timeout(300)
    for i in range(150):
        pg.evaluate(f"setT({i/30})"); pg.screenshot(path=str(fr/f'f{i:04d}.jpg'),type='jpeg',quality=92)
    b.close()
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',str(fr/'f%04d.jpg'),'-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-movflags','+faststart',str(OUT/f'Story 1 animated - {LEFT} left.mp4')],check=True)
shutil.rmtree(fr); print('done')
