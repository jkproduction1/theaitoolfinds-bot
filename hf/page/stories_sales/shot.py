from playwright.sync_api import sync_playwright
import pathlib
d=pathlib.Path(__file__).parent
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
    for n in ["s1","s2","s3"]:
        pg.goto((d/f"{n}.html").as_uri()); pg.wait_for_timeout(500); pg.evaluate("document.fonts.ready")
        pg.screenshot(path=str(d/f"story_{n[1]}.png"))
    b.close()
from PIL import Image
ims=[Image.open(d/f"story_{i}.png") for i in (1,2,3)]
sh=Image.new("RGB",(1650,980),(30,30,30))
for i,im in enumerate(ims): sh.paste(im.resize((540,960)),(i*555,10))
sh.save(d/"sheet.jpg",quality=88)
