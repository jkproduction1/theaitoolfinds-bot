import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for n in sys.argv[1:]:
        import pathlib; pg.goto(pathlib.Path(n+'.html').resolve().as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        pg.screenshot(path=n+'.png'); print('ok',n)
    b.close()
