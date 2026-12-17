#!/usr/bin/env python3
import glob, os, pathlib
from PIL import Image, ImageDraw, ImageFont
here = pathlib.Path(__file__).parent
d = max(glob.glob(str(here/'s/.hyperframes/artifacts/snapshots/*/')), key=os.path.getmtime)
fs = sorted(glob.glob(d+'/frame-0[0-6]*.png'))
G, FW, FH = 10, 540, 960
sh = Image.new('RGB', (FW*4 + G*3, FH*2 + G), (20, 20, 24))
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
except Exception: font = ImageFont.load_default()
dr = ImageDraw.Draw(sh)
for i, f in enumerate(fs):
    x, y = (i % 4)*(FW+G), (i//4)*(FH+G)
    sh.paste(Image.open(f).convert('RGB').resize((FW, FH), Image.LANCZOS), (x, y))
    dr.rounded_rectangle((x+16, y+16, x+82, y+58), 10, fill=(0, 0, 0))
    dr.text((x+26, y+20), f'B{i+1}', font=font, fill=(255, 255, 255))
sh.save(here/'screen_stills_r3.jpg', quality=92)
print(len(fs), fs)
