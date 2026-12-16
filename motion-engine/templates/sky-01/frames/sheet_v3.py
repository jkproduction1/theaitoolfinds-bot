import glob, os
from PIL import Image
d = sorted(glob.glob('v3/.hyperframes/artifacts/snapshots/*/'), key=os.path.getmtime)[-1]
fs = sorted(glob.glob(d + 'frame-*.png'))[:7]
os.makedirs('v3/snaps', exist_ok=True)
ims = []
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB'); im.save(f'v3/snaps/d{i+1}.png'); ims.append(im)
B = Image.new('RGB', (7 * 314 + 6 * 8, 558), (20, 20, 20))
for i, im in enumerate(ims): B.paste(im.resize((314, 558), Image.LANCZOS), (i * 322, 0))
B.save('framer_v3_sheet.jpg', quality=90)
c = ims[0].crop((0, 900, 1080, 1440)); c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS); c.save('framer_v3_dock.jpg', quality=88)
print(len(fs))
