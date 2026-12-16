#!/usr/bin/env python3
import glob, pathlib
from PIL import Image
here = pathlib.Path(__file__).parent
import os
d = max(glob.glob(str(here/'s/.hyperframes/artifacts/snapshots/*/')), key=os.path.getmtime)
fs = sorted(glob.glob(d+'/frame-0[0-2]*.png'))
G = 10
sh = Image.new('RGB', (540*3 + G*2, 960), (20, 20, 24))
for i, f in enumerate(fs):
    sh.paste(Image.open(f).convert('RGB').resize((540, 960), Image.LANCZOS), (i*(540+G), 0))
sh.save(here/'chat_test.jpg', quality=92)
print(fs)
